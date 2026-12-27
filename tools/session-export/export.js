/* SPDX-License-Identifier: MPL-2.0 */
'use strict';
const api = globalThis.browser || chrome;
const tr = api.i18n.getUILanguage().startsWith('tr');
const save = document.getElementById('save');
const output = document.getElementById('status');
if (!tr) {
  document.documentElement.lang = 'en';
  document.getElementById('help').textContent = 'Save web addresses from open tabs and bookmarks as JSON. The file may contain personal data. Keep it private and delete it after importing.';
  save.textContent = 'Export this profile';
}
function address(value) {
  try {
    const url = new URL(value);
    if (/^https?:$/.test(url.protocol) && !url.username && !url.password) return url.href;
  } catch {}
  return null;
}
function children(items = []) {
  return items.flatMap(item => {
    const title = item.title || '';
    if (item.children) return [{title,children:children(item.children)}];
    if (item.type === 'separator') return [{type:3}];
    const url = address(item.url);
    return url ? [{title,url}] : [];
  });
}
save.addEventListener('click',async () => {
  save.disabled = true;
  try {
    const wins = await api.windows.getAll({populate:true,windowTypes:['normal']});
    const windows = wins.filter(w => !w.incognito).map(w => ({
      focused:w.focused,
      tabs:w.tabs.filter(t => !t.incognito && address(t.url)).map(t => ({
        url:address(t.url), pinned:t.pinned, active:t.active
      }))
    })).filter(w => w.tabs.length);
    const [root] = await api.bookmarks.getTree();
    const groups = [[],[],[],[]];
    for (const folder of root.children) {
      const target = {'bookmarks-bar':0,bookmarks_bar:0,other:1,mobile:2}[folder.folderType] ??
        ({1:0,2:1,3:2,toolbar_____:0,unfiled_____:1,mobile______:2,menu________:3})[folder.id];
      if (folder.unmodifiable || target === undefined) continue;
      groups[target] = groups[target].concat(children(folder.children));
    }
    const data = JSON.stringify({format:'axolotl-transfer-1',windows,groups});
    const link = document.createElement('a');
    link.href = URL.createObjectURL(new Blob([data],{type:'application/json'}));
    link.download = 'Fire-Axolotl-transfer.json';
    link.click();
    setTimeout(()=>URL.revokeObjectURL(link.href),30000);
    output.textContent = tr ? 'İndirilen dosyayı Fire Axolotl ayarlarından seç.' : 'Choose the downloaded file in Fire Axolotl settings.';
  } catch {
    output.textContent = tr ? 'Kaydedilemedi. Sekme ve yer imi izinlerini kontrol et.' : 'Export failed. Check tab and bookmark permissions.';
  } finally { save.disabled = false; }
});
