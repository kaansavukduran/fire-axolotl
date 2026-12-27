# SPDX-License-Identifier: MPL-2.0
"""Assertions for a live Marionette chrome context, including upgraded profiles."""


def check_policy(driver):
    for pref in ['browser.ml.enable', 'browser.translations.enable',
                 'browser.translations.select.enable', 'browser.translations.quickAction.enabled',
                 'browser.tabs.groups.smart.enabled', 'browser.tabs.groups.smart.userEnabled', 'pdfjs.enableAltText',
                 'browser.ml.linkPreview.enabled']:
        assert driver.execute_script('''
            const pref = arguments[0];
            return Services.prefs.prefIsLocked(pref) && !Services.prefs.getBoolPref(pref);
        ''', pref), pref


def check_native(driver):
    check_policy(driver)
    assert not driver.execute_script(
        'return "@mozilla.org/network/protocol/about;1?what=translations" in Cc;')
    result = driver.execute_async_script('''
      const done = arguments[0];
      (async () => {
        const {EngineProcess} = ChromeUtils.importESModule(
          "chrome://global/content/ml/EngineProcess.sys.mjs");
        for (const method of ["getMLEngineParent", "getTranslationsEngineParent"]) {
          try {
            await EngineProcess[method]();
            return method;
          } catch (e) {
            if (!/not included in Fire Axolotl|MLEngine is disabled/.test(e.message)) throw e;
          }
        }
        if (!EngineProcess.areAllEnginesTerminated()) return "inference process";
        for (const uri of [
          "chrome://global/content/ml/MLEngine.worker.mjs",
          "chrome://global/content/ml/transformers.js",
          "chrome://global/content/ml/wllama-module.mjs",
          "chrome://global/content/ml/backends/LlamaCppPipeline.mjs",
          "chrome://global/content/ml/backends/ONNXPipeline.mjs",
          "chrome://global/content/translations/bergamot-translator.js",
          "chrome://global/content/translations/translations-engine.worker.js",
          "resource://gre/actors/MLEngineChild.sys.mjs",
          "resource://gre/actors/TranslationsEngineChild.sys.mjs",
          "chrome://browser/content/aion-runner/AionToolsParent.sys.mjs",
          "chrome://browser/content/aion-runner/AionToolsChild.sys.mjs",
        ]) {
          const response = await fetch(uri).catch(() => null);
          if (response?.ok) return uri;
        }
        return "absent";
      })().then(done, e => done(String(e)));
    ''')
    assert result == 'absent', result
