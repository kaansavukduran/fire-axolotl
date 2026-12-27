/* SPDX-License-Identifier: MPL-2.0 */
(() => {
  'use strict';
  if (globalThis.AionChrome) return;
  const theme = 'extensions.activeThemeID';
  const preference = 'fireaxolotl.ui.font';
  const fonts = {opendyslexic: 'OpenDyslexic,system-ui,sans-serif', lexend: 'Lexend,system-ui,sans-serif', sans: 'Arial,Helvetica,sans-serif', serif: 'Georgia,serif'};
  const controller = {
    observe() {
      const font = Services.prefs.getStringPref(preference, 'system');
      const root = document.documentElement;
      root.toggleAttribute('data-axolotl-dark', Services.prefs.getStringPref(theme, '') === 'firefox-compact-dark@mozilla.org');
      if (Object.hasOwn(fonts, font)) {
        root.dataset.aionFont = font;
        root.style.setProperty('--aion-ui-font', fonts[font]);
      } else {
        delete root.dataset.aionFont;
        root.style.removeProperty('--aion-ui-font');
      }
    },
    init() {
      const toolbar = () => {
        try {ChromeUtils.importESModule('chrome://browser/content/aion-runner/toolbar.sys.mjs').register(window);}
        catch (error) {console.error('Aion toolbar initialization failed', error);}
      };
      if (window.gBrowserInit?.delayedStartupFinished) toolbar();
      else {
        const ready = subject => {
          if (subject !== window) return;
          Services.obs.removeObserver(ready, 'browser-delayed-startup-finished');
          toolbar();
        };
        Services.obs.addObserver(ready, 'browser-delayed-startup-finished');
        window.addEventListener('unload', () => {try {Services.obs.removeObserver(ready, 'browser-delayed-startup-finished');} catch {}}, {once:true});
      }
      Services.prefs.addObserver(preference, controller);
      Services.prefs.addObserver(theme, controller);
      controller.observe();
      try {ChromeUtils.importESModule('chrome://browser/content/aion-runner/AionRunnerParent.sys.mjs').register();}
      catch (error) {console.error('Aion runner registration failed', error);}
      window.addEventListener('unload', () => {Services.prefs.removeObserver(preference, controller); Services.prefs.removeObserver(theme, controller);}, {once: true});
    }
  };
  globalThis.AionChrome = controller;
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', () => controller.init(), {once: true});
  else controller.init();
})();
