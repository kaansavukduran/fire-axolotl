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
    driver.save_screenshot(str(artifacts / 'toolbar.png'))
    line = next(s for s in (ROOT / 'browser/preferences/fire-axolotl.js').read_text().splitlines() if 'uiCustomization.state' in s)
    defaults = json.loads(json.loads(line.split(', ', 1)[1][:-2]))['placements']
    actual = driver.execute_script("""
        const ui=ChromeUtils.importESModule('moz-src:///browser/components/customizableui/CustomizableUI.sys.mjs').CustomizableUI;
        return Object.fromEntries(['TabsToolbar','nav-bar'].map(area=>[area,ui.getWidgetIdsInArea(area)]));
    """)
    print(actual, flush=True)
    print(driver.execute_script("""return Services.prefs.getDefaultBranch("").getStringPref("browser.uiCustomization.state","missing")"""), flush=True)
    for area, items in defaults.items():
        assert [i for i in actual[area] if i in items] == items, area
        for item in items:
            assert driver.execute_script("return !!document.getElementById(arguments[0])?.getBoundingClientRect().width", item), item
        record('Visible ordered controls in ' + area)
    assert driver.execute_script("return ZoomManager.zoom") == 1
    record('Default page zoom remains 100%')
