/* SPDX-License-Identifier: MPL-2.0 */
import {CustomizableUI} from 'moz-src:///browser/components/customizableui/CustomizableUI.sys.mjs';
import {ContextualIdentityService} from 'resource://gre/modules/ContextualIdentityService.sys.mjs';
import {SessionStore} from 'resource:///modules/sessionstore/SessionStore.sys.mjs';

// Clean up only the short-lived containers owned by pre-0.6 native buttons.
// The signed Temporary Containers extension manages all new ones.
const IDS = 'fireaxolotl.temporaryTabs.ids';
export function cleanTemporary() {
  if (!Services.prefs.prefHasUserValue(IDS)) return;
  let ids;
  try { ids = JSON.parse(Services.prefs.getStringPref(IDS)); } catch { return; }
  if (!Array.isArray(ids)) return;
  const open = new Set();
  for (const window of Services.wm.getEnumerator('navigator:browser')) {
    for (const tab of window.gBrowser?.tabs || []) open.add(Number(tab.getAttribute('usercontextid')));
  }
  const keep = ids.filter(id => {
    if (!Number.isSafeInteger(id) || id <= 0) return false;
    if (open.has(id)) return true;
    try { ContextualIdentityService.remove(id); return false; } catch { return true; }
  });
  if (keep.length) Services.prefs.setStringPref(IDS, JSON.stringify(keep));
  else Services.prefs.clearUserPref(IDS);
}

export function applyLayout(window) {
  const defaults = Services.prefs.getDefaultBranch('');
  const {placements} = JSON.parse(defaults.getStringPref('browser.uiCustomization.state'));
  Services.prefs.setBoolPref('sidebar.verticalTabs', false);
  Services.prefs.setStringPref('browser.toolbars.bookmarks.visibility', 'never');
  Services.prefs.setBoolPref('browser.download.autohideButton', false);
  window.setToolbarVisibility(window.document.getElementById('PersonalToolbar'), false);
  CustomizableUI.beginBatchUpdate();
  try {
    for (const [area, items] of Object.entries(placements)) {
      for (let [index, id] of items.entries()) {
        CustomizableUI.addWidgetToArea(id, area, index);
      }
    }
    for (const id of ['firefox-view-button', 'alltabs-button', 'aion-new-temporary-tab']) {
      CustomizableUI.removeWidgetFromArea(id);
    }
  } finally {
    CustomizableUI.endBatchUpdate();
  }
}

export function register(window) {
  if (!window.gBrowser || !Services.prefs.prefHasUserValue(IDS)) return;
  SessionStore.promiseAllWindowsRestored.then(cleanTemporary).catch(console.error);
  window.gBrowser.tabContainer.addEventListener('TabClose', () => Services.tm.dispatchToMainThread(cleanTemporary));
}
