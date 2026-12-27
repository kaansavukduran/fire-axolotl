# SPDX-License-Identifier: MPL-2.0
"""Run with selenium, AION_FIREFOX_BINARY and AION_GECKODRIVER; never disable the browser sandbox."""
import json
import os
import base64
import shutil
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from urllib.parse import urlparse, parse_qs
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from native_no_local_ai import check_policy
from gecko_controls import choose_option, capture_screenshot

ROOT = Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0, str(ROOT / 'scripts'))
from desktop_addons import stage
from desktop_checks import check_addons, check_toolbar, check_transfer
NATIVE = bool(os.environ.get('AION_NATIVE_BINARY'))
ARTIFACTS = ROOT / ('work/native-e2e-artifacts' if NATIVE else 'work/test-artifacts')
ARTIFACTS.mkdir(parents=True, exist_ok=True)
options = Options()
original_binary = Path(os.environ.get('AION_NATIVE_BINARY') or os.environ['AION_FIREFOX_BINARY']).resolve()
runtime_copy = original_binary.parent if NATIVE else ROOT / 'work/policy-test-runtime'
if not NATIVE:
    if not (runtime_copy / original_binary.name).is_file():
        shutil.copytree(original_binary.parent, runtime_copy, dirs_exist_ok=True)
    (runtime_copy / 'distribution').mkdir(exist_ok=True)
    shutil.copyfile(ROOT / 'browser/policies.json', runtime_copy / 'distribution/policies.json')
    stage(runtime_copy / 'distribution', fixture=True)
    pref = runtime_copy / 'browser/defaults/preferences/fire-axolotl.js'
    pref.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / 'browser/preferences/fire-axolotl.js', pref)
options.binary_location = str(runtime_copy / original_binary.name)
options.add_argument('-headless')
options.accept_insecure_certs = False
options.set_preference('extensions.installDistroAddons', True)  # Undo geckodriver's test-only override.
options.set_preference('remote.prefs.recommended', False)
# Exercise normal animation and reduced motion explicitly in this test profile;
# Windows CI can inherit an OS preference that disables animations by default.
options.set_preference('ui.prefersReducedMotion', 0)
# Marionette's uploadFiles uses File.createFromFileName in its privileged
# content actor. Opt into this one automation capability, not the recommended
# preference bundle that also disables browser security services.
options.set_preference('dom.file.createInChild', True)
downloads = ARTIFACTS / 'downloads'
downloads.mkdir(exist_ok=True)
options.set_preference('browser.download.folderList', 2)
options.set_preference('browser.download.dir', str(downloads))
options.set_preference('browser.helperApps.neverAsk.saveToDisk', 'application/json')
options.set_preference('browser.download.alwaysOpenPanel', False)
options.set_preference('browser.shell.checkDefaultBrowser', False)
options.set_preference('datareporting.policy.dataSubmissionEnabled', False)
driver = webdriver.Firefox(options=options, service=Service(os.environ['AION_GECKODRIVER'], service_args=['--allow-system-access'], log_output=str(ARTIFACTS / 'geckodriver.log')))
wait = WebDriverWait(driver, 20)
results = []

FIXTURE = b'''<!doctype html><meta charset="utf-8"><title>Aion test fixture</title>
<style>body{font:18px system-ui;background:#eef4ff;padding:2rem}video{width:640px;max-width:100%;display:block}canvas{display:none}</style>
<h1>Aion synthetic video fixture</h1><p id="selected">Hello Aion</p><button id="start">Start test video</button><button id="fullscreen-video">Fullscreen video</button>
<video src="/video.webm" controls muted loop></video><img id="search-image" src="/image.png" alt="Aion test image" width="48" height="48">
<script>document.getElementById('fullscreen-video').onclick=()=>document.querySelector('video').requestFullscreen();document.getElementById('start').onclick=async()=>{const v=document.querySelector('video');const t=v.addTextTrack('subtitles','English','en');t.addCue(new VTTCue(0,3600,'Hello Aion'));t.mode='showing';await v.play();};</script>'''


class FixtureHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        special = {
            '/blocking-fixture.html': b'<!doctype html><title>Blocking fixture</title><script src="/allowed-script.js"></script><script src="/blocked-script.js"></script><h1>Normal page</h1>',
            '/allowed-script.js': b'window.normalScriptRan=true;',
            '/blocked-script.js': b'window.blockedScriptRan=true;',
        }
        if self.path == '/blocked-script.js':
            self.server.blocked_requests += 1
        files = {'/video.webm': ROOT / 'tests/fixtures/video.webm', '/image.png': ROOT / 'branding/icon-48.png'}
        body = files[self.path].read_bytes() if self.path in files else special.get(self.path, FIXTURE)
        content_type = 'video/webm' if self.path == '/video.webm' else 'image/png' if self.path == '/image.png' else 'application/javascript' if self.path.endswith('.js') else 'text/html; charset=utf-8'
        self.send_response(200); self.send_header('Content-Type', content_type); self.send_header('Cache-Control', 'no-store'); self.send_header('Content-Length', str(len(body))); self.end_headers(); self.wfile.write(body)
    def log_message(self, *_args):
        pass


server = ThreadingHTTPServer(('127.0.0.1', 0), FixtureHandler)
server.blocked_requests = 0
Thread(target=server.serve_forever, daemon=True).start()


def record(name):
    results.append(name)
    print('PASS', name, flush=True)


try:
    wait.until(lambda d: d.window_handles)
    driver.switch_to.window(driver.window_handles[-1])
    driver.switch_to.new_window('tab')
    # Exercise the policy regression in the actual Gecko module/API. This is
    # an isolated resource alias, not a replacement of the installed runtime.
    patch = json.loads((ROOT / 'browser/native/service-request-proxy.json').read_text())
    driver.set_context('chrome')
    module_source = driver.execute_async_script('fetch("resource://gre/modules/ServiceRequest.sys.mjs").then(response=>response.text()).then(arguments[0]);')
    # Windows source preparation writes CRLF; compare the same code on both OSes.
    module_source = module_source.replace('\r\n', '\n')
    if NATIVE:
        assert patch['new'] in module_source and patch['old'] not in module_source
        assert driver.execute_script('return Services.appinfo.ID;') == '{75450dd9-387d-4289-8b23-7ad6609fa530}'
        proxy_result = driver.execute_async_script('ChromeUtils.importESModule("resource://gre/modules/ServiceRequest.sys.mjs").ServiceRequest.logProxySource({proxyInfo:{}}, "aion-test").then(()=>arguments[0]({ok:true}), error=>arguments[0]({error:String(error)}));')
    else:
        assert module_source.count(patch['old']) == 1
        local_module = ARTIFACTS / 'ServiceRequest.sys.mjs'
        local_module.write_text(module_source.replace(patch['old'], patch['new'], 1))
        driver.set_context('chrome')
        proxy_result = driver.execute_async_script('''
          const [path, done] = arguments;
          const handler = Services.io.getProtocolHandler('resource').QueryInterface(Ci.nsIResProtocolHandler);
          const directory = Cc['@mozilla.org/file/local;1'].createInstance(Ci.nsIFile);
          directory.initWithPath(path);
          handler.setSubstitution('aion-service-test', Services.io.newFileURI(directory));
          ChromeUtils.importESModule('resource://aion-service-test/ServiceRequest.sys.mjs').ServiceRequest
            .logProxySource({proxyInfo:{}}, 'aion-test').then(()=>done({ok:true}), error=>done({error:String(error)}))
            .finally(()=>handler.setSubstitution('aion-service-test', null));
        ''', str(ARTIFACTS))
    assert proxy_result == {'ok': True}, proxy_result
    record('Patched Gecko ServiceRequest accepts the real active-policy dictionary without a proxy fallback exception')
    driver.set_context('content')
    from fetch_components import PIN as UBLOCK_PIN
    driver.set_context('chrome')
    chrome_css = (ROOT / 'browser/native/aion-chrome.css').read_text()
    for font_name in ['OpenDyslexic-Regular.otf', 'OpenDyslexic-Bold.otf', 'Lexend.ttf']:
        encoded = base64.b64encode((ROOT / 'browser/native/fonts' / font_name).read_bytes()).decode()
        chrome_css = chrome_css.replace('chrome://browser/content/aion-fonts/' + font_name, 'data:font/otf;base64,' + encoded)
    if not NATIVE:
        driver.execute_script("const style=document.createElementNS('http://www.w3.org/1999/xhtml','style');style.textContent=arguments[0];document.head.append(style);" + (ROOT / 'browser/native/aion-chrome.js').read_text(), chrome_css)
    check_addons(driver, record)
    check_toolbar(driver, record, ARTIFACTS)
    driver.set_context('content')
    blocking_url = f'http://127.0.0.1:{server.server_port}/blocking-fixture.html'
    driver.get(blocking_url)
    assert driver.execute_script('return window.normalScriptRan && window.blockedScriptRan')
    ublock_id = UBLOCK_PIN['id']
    driver.set_context('chrome')
    ublock_uuid = driver.execute_script("return JSON.parse(Services.prefs.getStringPref('extensions.webextensions.uuids'))[arguments[0]]", ublock_id)
    driver.set_context('content')
    driver.get(f'moz-extension://{ublock_uuid}/1p-filters.html')
    wait.until(lambda d: d.execute_script('return !!document.querySelector(".CodeMirror")?.CodeMirror'))
    # First launch compiles the real bundled filter lists. Give that work time
    # on a four-core host that is also compiling Firefox; do not skip the lists.
    driver.set_script_timeout(120)
    driver.execute_async_script('vAPI.messaging.send("dashboard", {what:"getLists"}).then(()=>arguments[0](true));')
    driver.set_script_timeout(30)
    driver.refresh()
    wait.until(lambda d: d.execute_script('return typeof self.hasUnsavedData === "function" && self.hasUnsavedData() === false;'))
    if not driver.find_element(By.CSS_SELECTOR, '#enableMyFilters input').is_selected():
        driver.find_element(By.CSS_SELECTOR, '#enableMyFilters input').click()
    rule = f'|http://127.0.0.1:{server.server_port}/blocked-script.js$script'
    driver.execute_script('document.querySelector(".CodeMirror").CodeMirror.setValue(arguments[0]);', rule + '\n')
    wait.until(lambda d: d.find_element(By.ID, 'userFiltersApply').is_enabled())
    driver.find_element(By.ID, 'userFiltersApply').click()
    WebDriverWait(driver, 120).until(lambda d: not d.find_element(By.ID, 'userFiltersApply').is_enabled())
    driver.set_script_timeout(120)
    driver.execute_async_script('vAPI.messaging.send("dashboard", {what:"reloadAllFilters"}).then(()=>arguments[0](true));')
    driver.set_script_timeout(30)
    stored_filters = driver.execute_async_script('vAPI.messaging.send("dashboard", {what:"readUserFilters"}).then(arguments[0]);')
    assert stored_filters['enabled'] and rule in stored_filters['content'], stored_filters
    before = server.blocked_requests
    driver.get(blocking_url)
    state = driver.execute_script('return {normal: window.normalScriptRan === true, blocked: window.blockedScriptRan === true};')
    assert state == {'normal': True, 'blocked': False}, state
    assert server.blocked_requests == before, 'The blocked request must not reach the local server'
    record('Official hash-pinned uBlock Origin blocks a real script request while the normal page still runs')
    driver.set_context('chrome')
    assert driver.execute_script("return Services.policies.getActivePolicies().DisableTelemetry") is True
    assert driver.execute_script("return Services.prefs.getBoolPref('datareporting.healthreport.uploadEnabled')") is False
    assert driver.execute_script("return Services.prefs.prefIsLocked('datareporting.healthreport.uploadEnabled')") is True
    assert driver.execute_script("return Services.prefs.getBoolPref('identity.fxaccounts.enabled')") is True
    assert driver.execute_script("return Services.policies.isAllowed('fxaccounts')") is True
    assert driver.execute_script("return Services.prefs.getBoolPref('browser.newtabpage.activity-stream.showSponsored')") is False
    check_policy(driver)
    record('Shipped policies lock local inference and model-backed tools off')
    record('Shipped privacy policy disables telemetry and sponsored content while preserving Mozilla account capability')
    check_transfer(driver, record, NATIVE, f'http://127.0.0.1:{server.server_port}')
    driver.set_context('content')
    driver.get('about:preferences')
    wait.until(lambda d: d.find_element(By.ID, 'mainPrefPane'))
    # Upstream Firefox does not contain our chrome resources. Supply only those
    # local resources to the harness; exercise the real native preferences/UI.
    native_script = (ROOT / 'browser/native/aion-layout.js').read_text()
    markup = (ROOT / 'browser/native/aion-layout.inc.xhtml').read_text()
    messages = json.loads((ROOT / 'browser/native/aion-en.json').read_text())
    harness = '''
      const markup = '<root xmlns="urn:aion-test" xmlns:html="http://www.w3.org/1999/xhtml">' + arguments[0] + '</root>';
      const parsed = new DOMParser().parseFromString(markup, 'application/xml');
      function importNode(node) {
        if (node.nodeType === Node.TEXT_NODE) return document.createTextNode(node.textContent);
        const element = node.prefix === 'html' ? document.createElementNS('http://www.w3.org/1999/xhtml', node.localName) : document.createXULElement(node.localName);
        for (const attr of node.attributes) element.setAttribute(attr.name, attr.value);
        for (const child of node.childNodes) if ([Node.ELEMENT_NODE, Node.TEXT_NODE].includes(child.nodeType)) element.append(importNode(child));
        return element;
      }
      const group = importNode(parsed.documentElement.firstElementChild);
      document.getElementById('mainPrefPane').prepend(group);
      const messages = arguments[1];
      const fetch = async () => ({json: async () => messages});
    ''' + native_script
    if not NATIVE:
        # Restrict discovery in the source harness to the synthetic test profile.
        # The selection, preview, import and writes still run through the real UI.
        folder = ROOT / 'work/ui-transfer'
        folder.mkdir(exist_ok=True)
        (folder/'Bookmarks').write_text(json.dumps({'roots':{'other':{'children':[{'name':'Preview demo','url':'https://example.invalid/ui-bookmark'}]}}}))
        harness = harness.replace('chrome://browser/content/aion-runner/', 'resource://ax-transfer-test/')
        harness = harness.replace('await api().profiles(source.value)', json.dumps([{'path':str(folder),'label':'Test User'}]))
        driver.execute_script(harness, markup, messages)
    driver.execute_async_script('window.gotoPref(Services.prefs.getBoolPref("browser.settings-redesign.enabled", false) ? "appearance" : "general").then(()=>arguments[0](true));')
    wait.until(lambda d: d.find_element(By.CSS_SELECTOR, '[data-aion-l10n="tabLayout"]').text == 'Tab layout')
    assert driver.find_element(By.ID, 'aionLayoutGroup').is_displayed()
    driver.execute_async_script('window.gotoPref("sync").then(()=>arguments[0](true));')
    assert not driver.find_element(By.ID, 'aionLayoutGroup').is_displayed()
    driver.execute_async_script('window.gotoPref(Services.prefs.getBoolPref("browser.settings-redesign.enabled", false) ? "appearance" : "general").then(()=>arguments[0](true));')
    assert driver.find_element(By.ID, 'aionLayoutGroup').is_displayed()
    record('Aion native layout controls stay in their own section and remain hidden in Account/Sync')
    for side in ['left', 'right', 'top']:
        choose_option(driver, 'aion-tab-position', side)
        driver.set_context('chrome')
        wait.until(lambda d: d.execute_script('return gBrowser.tabContainer.getAttribute("orient")') == ('horizontal' if side == 'top' else 'vertical'))
        if side != 'top':
            def physical_side(d):
                return d.execute_script('const tabs=gBrowser.tabContainer.getBoundingClientRect(); const content=gBrowser.selectedBrowser.getBoundingClientRect(); return tabs.x < content.x ? "left" : "right";')
            wait.until(lambda d: physical_side(d) == side)
        driver.set_context('content')
        record(f'Native {side} tab position through the {"compiled" if NATIVE else "injected source"} control and real browser layout')
    assert driver.find_element(By.ID,'ax-source').is_displayed()
    assert not driver.find_element(By.ID,'ax-run').is_enabled()
    record('Import available in preferences and requires a preview')
    if not NATIVE:
        choose_option(driver,'ax-source','chrome')
        wait.until(lambda d:d.find_element(By.ID,'ax-preview').is_enabled())
        assert 'Test User' in driver.find_element(By.ID,'ax-profile').text
        driver.find_element(By.ID,'ax-tabs').click()
        driver.find_element(By.ID,'ax-preview').click()
        wait.until(lambda d:d.find_element(By.ID,'ax-run').is_enabled())
        assert 'bookmarks 1' in driver.find_element(By.ID,'ax-status').text
        driver.find_element(By.ID,'ax-tabs').click()
        assert not driver.find_element(By.ID,'ax-run').is_enabled()
        driver.find_element(By.ID,'ax-tabs').click()
        driver.find_element(By.ID,'ax-preview').click()
        wait.until(lambda d:d.find_element(By.ID,'ax-run').is_enabled())
        driver.find_element(By.ID,'ax-run').click()
        wait.until(lambda d:'Import complete' in d.find_element(By.ID,'ax-status').text)
        assert not driver.find_element(By.ID,'ax-run').is_enabled()
        driver.set_context('chrome')
        assert driver.execute_async_script("""ChromeUtils.importESModule('resource://gre/modules/PlacesUtils.sys.mjs').PlacesUtils.bookmarks.fetch({url:'https://example.invalid/ui-bookmark'}).then(b=>arguments[0](b?.title));""") == 'Preview demo'
        driver.set_context('content')
        record('Profile and data selection, preview invalidation and confirmed bookmark import through Settings')
    preferences_handle = driver.current_window_handle
    choose_option(driver, 'aion-browser-font', 'opendyslexic')
    driver.set_context('chrome')
    wait.until(lambda d: d.execute_script('return document.documentElement.dataset.aionFont') == 'opendyslexic')
    assert 'OpenDyslexic' in driver.execute_script('return getComputedStyle(gURLBar.inputField).fontFamily')
    assert driver.execute_async_script("document.fonts.load('16px OpenDyslexic').then(fonts=>arguments[0](fonts.length));") > 0
    record('Native toolbar and address field use OpenDyslexic through the saved preference')
    driver.set_context('content')
    for mode, expects_dark in [('0', True), ('1', False)]:
        choose_option(driver, 'aion-website-theme', mode)
        driver.switch_to.new_window('tab')
        driver.get(f'http://127.0.0.1:{server.server_port}/')
        assert driver.execute_script("return matchMedia('(prefers-color-scheme:dark)').matches") == expects_dark
        assert driver.execute_script('return getComputedStyle(document.body).backgroundColor') == 'rgb(238, 244, 255)'
        assert driver.execute_script('return getComputedStyle(document.body).fontFamily') == 'system-ui'
        driver.close(); driver.switch_to.window(preferences_handle)
    record('Independent site color preference changes media queries while preserving site CSS and fonts')
    choose_option(driver, 'aion-website-theme', '2')
    driver.set_context('chrome')
    driver.execute_async_script("ChromeUtils.importESModule('resource://gre/modules/AddonManager.sys.mjs').AddonManager.getAddonByID('firefox-compact-dark@mozilla.org').then(theme=>theme.enable()).then(()=>arguments[0](true));")
    driver.set_context('content')
    driver.switch_to.new_window('tab'); driver.get(f'http://127.0.0.1:{server.server_port}/')
    wait.until(lambda d: d.execute_script("return matchMedia('(prefers-color-scheme:dark)').matches"))
    assert driver.execute_script('return getComputedStyle(document.body).backgroundColor') == 'rgb(238, 244, 255)'
    driver.close(); driver.switch_to.window(preferences_handle)
    record('Automatic website preference follows dark browser theme without forced site recoloring')
    customize = driver.find_element(By.ID, 'aion-customize-toolbar')
    driver.execute_script("arguments[0].scrollIntoView({block:'center',behavior:'instant'})",customize)
    customize.click()
    driver.set_context('chrome')
    wait.until(lambda d: d.execute_script('return document.documentElement.hasAttribute("customizing")'))
    driver.execute_script('gCustomizeMode.exit()')
    record('Native toolbar editor opens from the new preferences control')
finally:
    (ARTIFACTS / 'results.json').write_text(json.dumps({'mode': 'compiled-fork' if NATIVE else 'stock-firefox-fixture', 'passed': results}, ensure_ascii=False, indent=2) + '\n')
    driver.quit()
    server.shutdown()
