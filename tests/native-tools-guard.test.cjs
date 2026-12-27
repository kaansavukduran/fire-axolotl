// SPDX-License-Identifier: MPL-2.0
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');

test('Aion has no local translator or privileged translation actor', () => {
  for (const side of ['Parent', 'Child']) {
    assert.equal(fs.existsSync('browser/native/aion-runner/AionTools' + side + '.sys.mjs'), false);
  }
  for (const file of ['native/aion-chrome.js', 'extension/popup.html', 'extension/popup.js',
                      'extension/settings.html', 'extension/_locales/en/messages.json',
                      'extension/_locales/tr/messages.json']) {
    assert.doesNotMatch(fs.readFileSync('browser/' + file, 'utf8'),
      /native-translation|AionTools|OpenTranslator|about:translations|localTranslation|nativeTranslation/i);
  }
});

test('local inference is excluded from desktop builds and locked off on upgrade', () => {
  assert.match(fs.readFileSync('browser/mozconfig', 'utf8'), /^ac_add_options --without-onnx-runtime$/m);
  const {policies} = JSON.parse(fs.readFileSync('browser/policies.json', 'utf8'));
  assert.deepEqual(policies.Preferences['browser.ml.enable'], {Value: false, Status: 'locked'});
  for (const feature of ['Translations', 'SmartTabGroups', 'PDFAltText', 'LinkPreviewKeyPoints', 'SmartWindow']) {
    assert.deepEqual(policies.AIControls[feature], {Value: 'blocked', Locked: true});
  }
});
