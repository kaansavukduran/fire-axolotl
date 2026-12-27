# SPDX-License-Identifier: MPL-2.0
import json
from pathlib import Path
from selenium.webdriver.support.ui import WebDriverWait

ROOT = Path(__file__).resolve().parents[1]
ADDONS = json.loads((ROOT / 'addons.json').read_text())['addons']


def check_addons(driver, record):
    ids = [item['id'] for item in ADDONS.values()] + ['aion@fire-axolotl.browser']
    state = []
    def ready(d):
        state[:] = d.execute_async_script("""
          const [ids, done] = arguments;
          ChromeUtils.importESModule('resource://gre/modules/AddonManager.sys.mjs').AddonManager
            .getAddonsByIDs(ids).then(list=>done(list.map(a=>a && [a.id,a.version,a.isActive,a.isBuiltin,a.signedState])));
        """, ids)
        return all(item and item[2] for item in state[:-1])
    try:
        WebDriverWait(driver, 60).until(ready)
    finally:
        print('Desktop extensions', state, flush=True)
    assert not state[-1]
    record('Retired companion is absent')
    for name, result in zip(ADDONS, state):
        assert result[0] == ADDONS[name]['id'] and (result[3] or result[4] > 0), result
        record('Active signed or built-in extension ' + name)
    return state


def check_toolbar(driver, record, artifacts):
    driver.set_window_size(1850, 900)
    paint = driver.execute_script("""
      const css = selector => getComputedStyle(document.querySelector(selector));
      return [css('#navigator-toolbox').backgroundImage,css('.tabbrowser-tab[selected] .tab-background').borderTopLeftRadius,
        css('#urlbar .urlbar-background').borderTopLeftRadius,document.getElementById('PersonalToolbar').collapsed];
    """)
    print('Toolbar appearance',paint,flush=True)
    assert 'linear-gradient' in paint[0] and paint[1:3] == ['18px','18px'] and paint[3], paint
    record('Dark gradient, pill tabs, rounded address field and hidden bookmarks bar')
    from gecko_controls import capture_screenshot
    capture_screenshot(driver, str(artifacts / 'toolbar.png'))
    line = next(s for s in (ROOT / 'browser/preferences/fire-axolotl.js').read_text().splitlines() if 'uiCustomization.state' in s)
    defaults = json.loads(json.loads(line.split(', ', 1)[1][:-2]))['placements']
    actual = driver.execute_script("""
        const ui=ChromeUtils.importESModule('moz-src:///browser/components/customizableui/CustomizableUI.sys.mjs').CustomizableUI;
        return Object.fromEntries(['TabsToolbar','nav-bar'].map(area=>[area,ui.getWidgetIdsInArea(area)]));
    """)
    print(actual, flush=True)
    for area, items in defaults.items():
        assert [i for i in actual[area] if i in items] == items, area
        for item in items:
            assert driver.execute_script("return !!(document.getElementById(arguments[0])?.getBoundingClientRect().width || (arguments[0]==='new-tab-button' && document.getElementById('tabs-newtab-button')?.getBoundingClientRect().width))", item), item
        record('Visible ordered controls in ' + area)
    assert driver.execute_script("return ZoomManager.zoom") == 1
    record('Default page zoom remains 100%')


def check_transfer(driver, record, native, base):
    """Use isolated synthetic profiles. Exercise Gecko IO, Sqlite, Places and SessionStore."""
    import tempfile
    import sqlite3
    import struct
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder)
        def command(code, *args, tail=b''):
            payload = struct.pack('<B'+'i'*len(args),code,*args)+tail
            return struct.pack('<H',len(payload))+payload
        url = (base + '/sample').encode()
        (path/'Sessions').mkdir()
        (path/'Sessions/Session_12').write_bytes(b'SNSS'+struct.pack('<i',3)+
            command(0,1,21)+command(2,21,0)+command(6,12+len(url),21,0,len(url),tail=url)+
            command(7,21,0)+command(12,21,1)+command(255))
        (path/'Bookmarks').write_text(json.dumps({'roots':{'bookmark_bar':{'children':[{'name':'Çalışma','children':[{'name':'Local','url':base+'/bookmark'}]}]}}}))
        db = sqlite3.connect(path/'places.sqlite')
        db.executescript("""CREATE TABLE moz_places(id INTEGER, url TEXT);
          CREATE TABLE moz_bookmarks(id INTEGER, parent INTEGER,type INTEGER,guid TEXT,title TEXT,fk INTEGER,position INTEGER);
          INSERT INTO moz_bookmarks VALUES(1,0,2,'menu________','Menu',NULL,0),(2,1,1,'test________','Saved',1,0);""")
        db.execute('INSERT INTO moz_places VALUES(1,?)',(base+'/saved',))
        db.commit()
        db.close()
        original = driver.current_window_handle
        result = driver.execute_async_script("""
            const [path,dir,base,done]=arguments;
            (async()=>{
              let uri = 'chrome://browser/content/aion-runner/';
              if(dir) {
                const handler=Services.io.getProtocolHandler('resource').QueryInterface(Ci.nsIResProtocolHandler);
                const root=Cc['@mozilla.org/file/local;1'].createInstance(Ci.nsIFile);
                root.initWithPath(dir);
                handler.setSubstitution('ax-transfer-test',Services.io.newFileURI(root));
                uri='resource://ax-transfer-test/';
              }
              const api = ChromeUtils.importESModule(uri+'import-browser.sys.mjs');
              const session = {windows:[{tabs:[{entries:[{url:base+'/page'},{url:'about:config'}],index:1},{entries:[{url:'file:///private'}]}]},{isPrivate:true,tabs:[{url:base+'/private'}]}]};
              await IOUtils.writeJSON(PathUtils.join(path,'sessionstore.jsonlz4'),session,{compress:true});
              const fx=await api.preview('firefox',path,true,true);
              const ch=await api.preview('chrome',path,true,true);
              const file=PathUtils.join(path,'transfer.json');
              await IOUtils.writeJSON(file,{format:'axolotl-transfer-1',windows:[{tabs:[{url:base+'/file'}]}],groups:[]});
              const portable=await api.preview('file',file,true,false);
              const places=ChromeUtils.importESModule('resource://gre/modules/PlacesUtils.sys.mjs').PlacesUtils.bookmarks;
              if(await places.fetch({url:base+'/bookmark'})) throw Error('Unexpected preview side effect');
              await api.transfer(ch);
              const mark=await places.fetch({url:base+'/bookmark'});
              const folder=await places.fetch(mark.parentGuid);
              return [fx.counts,ch.counts,portable.counts,mark.title,folder.title,folder.parentGuid];
            })().then(done,e=>done([String(e),e.stack]));
        """,folder,None if native else str(ROOT/'browser/native/aion-runner'),base)
        print('Transfer result',result,flush=True)
        assert result[:3] == [[1,1,1],[1,1,1],[1,1,0]], result
        record('Read Firefox compressed session and read-only Places, excluding private tabs')
        record('Read Chrome SNSS and bookmarks and portable JSON')
        assert result[3:] == ['Local','Çalışma','toolbar_____']
        record('Preview is read-only and import preserves bookmark ancestry')
        driver.switch_to.window(original)
        driver.set_context('chrome')
        WebDriverWait(driver,15).until(lambda d:d.execute_script("""
            for (const win of Services.wm.getEnumerator('navigator:browser')) {
              if (win !== window && win.gBrowser?.selectedTab?.pinned && win.gBrowser.currentURI.spec===arguments[0]) {
                win.close();
                return true;
              }
            }
            return false;
        """,base+'/sample'))
        record('Imported pinned tab in a separate Firefox window without replacing the source window')
