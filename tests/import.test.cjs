// SPDX-License-Identifier: MPL-2.0
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const api = import('../browser/native/aion-runner/import-data.sys.mjs');
function ints(...items) {
  const out = Buffer.alloc(4*items.length);
  items.forEach((i,k)=>out.writeInt32LE(i,4*k));
  return out;
}
function record(cmd, ...data) {
  const bytes = Buffer.concat([Buffer.from([cmd]), ...data]);
  const size = Buffer.alloc(2);
  size.writeUInt16LE(bytes.length);
  return Buffer.concat([size,bytes]);
}
function nav(id, index, value) {
  return record(6,ints(12+value.length,id,index,value.length),Buffer.from(value));
}
const header = Buffer.concat([Buffer.from('SNSS'),ints(3)]);
test('Chrome replay preserves selection, tab order and pinning, ignores closed windows and tabs',async()=>{
  const {readChrome}=await api;
  const input=Buffer.concat([header,record(0,ints(2,5)),record(0,ints(2,6)),record(0,ints(2,7)),
    record(0,ints(3,8)),record(2,ints(5,1)),record(2,ints(6,0)),
    nav(5,0,'https://old.test'),nav(5,1,'https://second.test'),nav(6,0,'https://first.test'),
    nav(7,0,'https://closed.test'),nav(8,0,'https://gone.test'),record(7,ints(5,1)),
    record(12,ints(6,1)),record(255),record(16,ints(7)),record(17,ints(3)),record(8,ints(2,1)),record(20,ints(2))]);
  const result=readChrome(input);
  assert.equal(result.length,1);
  assert.deepEqual(result[0].tabs.map(t=>t.entries[0].url),['https://first.test/','https://second.test/']);
  assert.ok(result[0].tabs[0].pinned && result[0].focused);
  assert.equal(result[0].selected,2);
  assert.throws(()=>readChrome(input.subarray(0,input.length-1)));
  assert.throws(()=>readChrome(Buffer.concat([Buffer.from('SNSS'),ints(5)])));
});
test('Firefox sanitizes active entries and drops private, invalid and privileged addresses',async()=>{
  const {cleanWindows,webAddress}=await api;
  for (const url of ['chrome://browser/','javascript:alert(1)','https://name:pw@site.test','about:config','data:,foo','file:///secret']) assert.equal(webAddress(url),null);
  const result=cleanWindows([{isPrivate:true,tabs:[{url:'https://private.test'}]},
    {selected:2,tabs:[{url:'about:newtab'},{index:1,entries:[{url:'https://valid.test',formdata:'secret'}, {url:'https://past.test'}],userContextId:5}]}],1);
  assert.deepEqual(result,[{focused:true,selected:1,tabs:[{entries:[{url:'https://valid.test/'}],index:1,pinned:false}]}]);
});
test('Bookmark roots, separators, duplicate URLs and Turkish names survive',async()=>{
  const {bookmarkTrees,statistics}=await api;
  const trees=bookmarkTrees([[{name:'İş',children:[{url:'https://example.org'},{type:3},{url:'https://example.org'},{url:'javascript:bad'}]}]]);
  assert.deepEqual(statistics({trees,windows:[]}),[0,0,2]);
  assert.equal(trees[0].children[0].title,'İş');
  assert.equal(trees[0].children[0].children[1].type,3);
});
if (fs.existsSync('work/chrome-fixture/sample.bin')) {
  test('Actual Chrome CI session or explicit unsupported encrypted format', async()=>{
    const {readChrome}=await api;
    const bytes=fs.readFileSync('work/chrome-fixture/sample.bin');
    if (bytes.readInt32LE(4)===5) {
      assert.throws(()=>readChrome(bytes),/Unsupported/);
      console.log('Encrypted format, requires user export');
      return;
    }
    const windows=readChrome(bytes);
    assert.deepEqual(windows[0].tabs.map(t=>new URL(t.entries[0].url).pathname),['/first','/second']);
    assert.equal(windows[0].selected,2);
  });
}
test('Live export uses only the current profile and strips private windows, sensitive fields and bookmarklets',async()=>{
  const vm=require('node:vm');
  let click, blob, reads=0;
  const action={addEventListener:(_,fn)=>click=fn};
  const page={getElementById:()=>action,createElement:()=>({click(){}})};
  class OutputURL extends URL { static createObjectURL(data) { blob=data;return 'blob:local'; } }
  const browser={
    i18n:{getUILanguage:()=> 'tr'},
    windows:{getAll:async()=>{
      reads++;
      return [{incognito:true,tabs:[{url:'https://private.test'}]},
        {focused:true,tabs:[{url:'chrome://settings'},{url:'https://ok.test',pinned:true,active:true,title:'secret'}]}];
    }},
    bookmarks:{getTree:async()=>[{children:[{id:'1',children:[{title:'İş',children:[{url:'javascript:bad'},{url:'https://ok.test',title:'Örnek'}]}]}]}]}
  };
  vm.runInNewContext(fs.readFileSync('tools/session-export/export.js','utf8'),{URL:OutputURL,browser,document:page,Blob,setTimeout:()=>{}});
  assert.equal(reads,0);
  await click();
  const json=await blob.text();
  assert.doesNotMatch(json,/private|secret|javascript:|chrome:/);
  const data=JSON.parse(json);
  const {cleanWindows,bookmarkTrees,statistics}=await api;
  assert.equal(data.format,'axolotl-transfer-1');
  assert.deepEqual(statistics({windows:cleanWindows(data.windows),trees:bookmarkTrees(data.groups)}),[1,1,1]);
  assert.equal(data.windows[0].tabs[0].pinned,true);
});
