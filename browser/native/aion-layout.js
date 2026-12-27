/* SPDX-License-Identifier: MPL-2.0 */
(() => {
  'use strict';
  const prefs = ['sidebar.verticalTabs', 'sidebar.position_start', 'layout.css.prefers-color-scheme.content-override', 'fireaxolotl.ui.font', 'fireaxolotl.newtabGame.enabled', 'fireaxolotl.newtabGame.language', 'fireaxolotl.newtab.wallpaper'];
  let initialized = false;
  async function initialize() {
    const group = document.getElementById('aionLayoutGroup');
    if (!group || initialized) return;
    initialized = true;
    const category = Services.prefs.getBoolPref('browser.settings-redesign.enabled', false) ? 'paneAppearance' : 'paneGeneral';
    group.dataset.category = category;
    // Keep the native pane heading and controls before our additional group.
    // The preferences search/category machinery manages the group's visibility.
    function placeGroup() {
      const pane = Array.from(document.querySelectorAll('setting-pane')).find(element => element.name === category);
      if (pane && pane.nextElementSibling !== group) pane.after(group);
    }
    placeGroup();
    document.addEventListener('paneshown', placeGroup);
    let locale, messages, localizationRequest = 0;
    async function localize() {
      const request = ++localizationRequest;
      const language = /^tr(?:-|$)/i.test(Services.locale.appLocaleAsBCP47) ? 'tr' : 'en';
      const response = await fetch(`chrome://browser/content/preferences/aion-${language}.json`);
      const translated = await response.json();
      if (request !== localizationRequest) return;
      locale = language;
      messages = translated;
      group.querySelectorAll('[data-aion-l10n]').forEach(element => {element.textContent = messages[element.dataset.aionL10n].message;});
    }
    await localize();
    // Discovery starts only when the user chooses a source. Changing any
    // selection invalidates the snapshot so only previewed data is imported.
    const field = id => document.getElementById('ax-' + id);
    const source = field('source'), profile = field('profile'), browse = field('browse');
    const tabs = field('tabs'), marks = field('bookmarks'), run = field('run'), preview = field('preview');
    const status = field('status');
    const msg = key => messages[key].message;
    const api = () => ChromeUtils.importESModule('chrome://browser/content/aion-runner/import-browser.sys.mjs');
    let choices = [], snapshot = null, busy = false;
    function updateControls() {
      for (const element of [source,tabs,marks]) element.disabled = busy;
      profile.disabled = busy || !choices.length;
      browse.disabled = busy || !source.value;
      preview.disabled = busy || !choices[profile.selectedIndex] || !(tabs.checked || marks.checked);
      run.disabled = busy || !(snapshot?.windows.length || snapshot?.trees.length);
    }
    function invalidate() {
      snapshot = null;
      status.textContent = '';
      updateControls();
    }
    function list(items) {
      choices = items;
      profile.replaceChildren(...items.map((item, index) => new Option(item.label,String(index))));
      invalidate();
    }
    function task(button, event, action) {
      button.addEventListener(event,async () => {
        if (busy) return;
        busy = true;
        updateControls();
        status.textContent = msg('importWait');
        try { await action(); }
        catch {
          snapshot = null;
          status.textContent = msg(button === run ? 'importPartial' : 'importError');
        } finally {
          busy = false;
          updateControls();
        }
      });
    }
    for (const element of [profile,tabs,marks]) element.addEventListener('change',invalidate);
    task(source,'change',async () => {
      list([]);
      if (!source.value || source.value === 'file') return;
      list(await api().profiles(source.value));
      if (!choices.length) status.textContent = msg('importMissing');
    });
    task(browse,'click',async () => {
      invalidate();
      const picker = Cc['@mozilla.org/filepicker;1'].createInstance(Ci.nsIFilePicker);
      const file = source.value === 'file';
      picker.init(window.browsingContext,msg('importBrowse'),file ? Ci.nsIFilePicker.modeOpen : Ci.nsIFilePicker.modeGetFolder);
      if (file) picker.appendFilter('JSON','*.json');
      if (await new Promise(resolve => picker.open(resolve)) === Ci.nsIFilePicker.returnOK) {
        list([{path:picker.file.path,label:picker.file.leafName}]);
      }
    });
    task(preview,'click',async () => {
      snapshot = await api().preview(source.value, choices[profile.selectedIndex].path, tabs.checked, marks.checked);
      const lines = [msg('importSummary').replace(/\{([0-2])\}/g, (_, i) => snapshot.counts[i])];
      if (snapshot.time) lines.push(new Date(snapshot.time).toLocaleString(locale));
      if (snapshot.missing.includes('tabs')) lines.push(msg('importNoTabs'));
      if (snapshot.missing.includes('bookmarks')) lines.push(msg('importNoMarks'));
      if (snapshot.windows.length || snapshot.trees.length) lines.push(msg('importConfirm'));
      status.textContent = lines.join('\n');
    });
    task(run,'click',async () => {
      const plan = snapshot;
      snapshot = null;
      await api().transfer(plan);
      status.textContent = msg('importDone') + ' ' + msg('importSummary').replace(/\{([0-2])\}/g, (_, i) => plan.counts[i]);
    });
    const select = document.getElementById('aion-tab-position');
    function sync() {
      const vertical = Services.prefs.getBoolPref(prefs[0], false);
      // sidebar.position_start is relative to text direction; labels mean physical sides.
      const start = Services.prefs.getBoolPref(prefs[1], true);
      const rtl = Services.locale.isAppLocaleRTL;
      select.value = !vertical ? 'top' : start !== rtl ? 'left' : 'right';
      document.getElementById('aion-website-theme').value = Services.prefs.getIntPref(prefs[2], 2);
      document.getElementById('aion-browser-font').value = Services.prefs.getStringPref(prefs[3], 'system');
      document.getElementById('aion-newtab-game').checked = Services.prefs.getBoolPref(prefs[4], true);
      document.getElementById('aion-newtab-wallpaper').checked = Services.prefs.getBoolPref(prefs[6], true);
    }
    select.addEventListener('change', () => {
      // Preference observers can synchronously refresh the select mid-change.
      const position = select.value;
      if (!['top', 'left', 'right'].includes(position)) return;
      if (position !== 'top') {
        Services.prefs.setBoolPref('sidebar.revamp', true);
        Services.prefs.setBoolPref(prefs[1], (position === 'left') !== Services.locale.isAppLocaleRTL);
      }
      Services.prefs.setBoolPref(prefs[0], position !== 'top');
      document.getElementById('aion-layout-status').textContent = messages.saved.message;
    });
    document.getElementById('aion-website-theme').addEventListener('change', event => {
      const value = Number(event.target.value);
      if ([0, 1, 2].includes(value)) Services.prefs.setIntPref(prefs[2], value);
      document.getElementById('aion-layout-status').textContent = messages.saved.message;
    });
    document.getElementById('aion-browser-font').addEventListener('change', event => {
      if (['system', 'opendyslexic', 'lexend', 'sans', 'serif'].includes(event.target.value)) Services.prefs.setStringPref(prefs[3], event.target.value);
      document.getElementById('aion-layout-status').textContent = messages.saved.message;
    });
    document.getElementById('aion-customize-toolbar').addEventListener('click', () => {
      Services.wm.getMostRecentWindow('navigator:browser')?.gCustomizeMode.enter();
    });
    document.getElementById('aion-newtab-game').addEventListener('change', event => {
      Services.prefs.setBoolPref(prefs[4], event.target.checked);
      document.getElementById('aion-layout-status').textContent = messages.saved.message;
    });
    document.getElementById('aion-newtab-wallpaper').addEventListener('change', event => {
      Services.prefs.setBoolPref(prefs[6], event.target.checked);
      document.getElementById('aion-layout-status').textContent = messages.saved.message;
    });
    document.getElementById('aion-apply-layout').addEventListener('click', () => {
      ChromeUtils.importESModule('chrome://browser/content/aion-runner/toolbar.sys.mjs').applyLayout(Services.wm.getMostRecentWindow('navigator:browser'));
      document.getElementById('aion-layout-status').textContent = messages.saved.message;
    });
    const observer = {observe: sync};
    const localeObserver = {observe: () => localize().then(sync).catch(console.error)};
    prefs.forEach(pref => Services.prefs.addObserver(pref, observer));
    Services.obs.addObserver(localeObserver, 'intl:app-locales-changed');
    window.addEventListener('unload', () => {
      prefs.forEach(pref => Services.prefs.removeObserver(pref, observer));
      Services.obs.removeObserver(localeObserver, 'intl:app-locales-changed');
      document.removeEventListener('paneshown', placeGroup);
    }, {once: true});
    sync();
    group.dataset.aionReady = 'true';
  }
  const observer = new MutationObserver(() => {
    if (document.getElementById('aionLayoutGroup')) {
      observer.disconnect();
      initialize().catch(console.error);
    }
  });
  observer.observe(document.documentElement, {childList: true, subtree: true});
  initialize().catch(console.error);
})();
