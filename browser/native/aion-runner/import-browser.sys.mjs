/* SPDX-License-Identifier: MPL-2.0 */
import {bookmarkTrees, cleanWindows, readChrome, roots, statistics} from './import-data.sys.mjs';

const join = (...parts) => PathUtils.join(...parts);
const dirs = path => IOUtils.getChildren(path).catch(() => []);
const dir = key => Services.dirsvc.get(key, Ci.nsIFile).path;

export async function profiles(browser) {
  const found = [];
  if (browser === 'chrome') {
    const {ChromeMigrationUtils} = ChromeUtils.importESModule('resource:///modules/ChromeMigrationUtils.sys.mjs');
    const base = await ChromeMigrationUtils.getDataPath('Chrome');
    if (!base) return [];
    const state = await ChromeMigrationUtils.getLocalState('Chrome',base).catch(() => null);
    for (const path of await dirs(base)) {
      const id = PathUtils.filename(path);
      if (!/^(Default|Profile [0-9]+)$/.test(id)) continue;
      const name = state?.profile?.info_cache?.[id]?.name;
      found.push({path,label:name ? name + ' (' + id + ')' : id, last:id === state?.profile?.last_used});
    }
    return found.sort((a,b) => Number(b.last)-Number(a.last));
  }
  if (browser !== 'firefox') return [];
  const os = Services.appinfo.OS;
  const bases = os === 'WINNT' ? [join(dir('AppData'),'Mozilla','Firefox','Profiles')] :
    os === 'Darwin' ? [join(dir('ULibDir'),'Application Support','Firefox','Profiles')] :
    [join(dir('Home'),'.mozilla','firefox'),join(dir('Home'),'.config','mozilla','firefox'),
      join(dir('Home'),'snap','firefox','common','.mozilla','firefox'),
      join(dir('Home'),'.var','app','org.mozilla.firefox','.mozilla','firefox')];
  for (const base of bases) {
    for (const path of await dirs(base)) {
      if (path !== PathUtils.profileDir && (await IOUtils.exists(join(path,'places.sqlite')).catch(()=>false) ||
          await IOUtils.exists(join(path,'sessionstore-backups')).catch(()=>false))) {
        found.push({path,label:PathUtils.filename(path)});
      }
    }
  }
  return found;
}

async function readFile(path, compressed = false, binary = false) {
  const limit = 128 * 1024 * 1024;
  if ((await IOUtils.stat(path)).size > limit) throw Error('File too large');
  if (compressed) {
    const header = await IOUtils.read(path, {maxBytes:12});
    if (new DataView(header.buffer,header.byteOffset,header.length).getUint32(8,true) > limit) throw Error('Session too large');
  }
  return binary ? IOUtils.read(path) : IOUtils.readJSON(path, {decompress: compressed});
}

async function session(path, chrome) {
  const paths = chrome ? [
    ...(await dirs(join(path,'Sessions'))).filter(file => /^Session_[0-9]+$/.test(PathUtils.filename(file))),
    join(path,'Current Session'),join(path,'Last Session')
  ] : [
    join(path,'sessionstore.jsonlz4'),
    ...['recovery.jsonlz4','recovery.baklz4','previous.jsonlz4'].map(file => join(path,'sessionstore-backups',file))
  ];
  const candidates = [];
  for (const file of paths) {
    const info = await IOUtils.stat(file).catch(() => null);
    if (info?.type === 'regular') candidates.push({file, time:info.lastModified});
  }
  const latest = candidates.sort((a,b) => b.time-a.time)[0];
  if (!latest) throw Error('Missing session');
  const data = await readFile(latest.file,!chrome,chrome);
  const windows = chrome ? readChrome(data) : cleanWindows(data.windows,data.selectedWindow-1);
  return {windows,time:latest.time};
}

async function firefoxBookmarks(path) {
  const {Sqlite} = ChromeUtils.importESModule('resource://gre/modules/Sqlite.sys.mjs');
  const db = await Sqlite.openConnection({path:join(path,'places.sqlite'),readOnly:true});
  try {
    const rows = await db.execute(`SELECT b.id, b.parent, b.type, b.guid, b.title, p.url
      FROM moz_bookmarks b LEFT JOIN moz_places p ON p.id = b.fk
      WHERE b.type IN (1,2,3) ORDER BY b.parent, b.position LIMIT 200001`);
    if (rows.length > 200000) throw Error('Too many bookmarks');
    const groups = new Map(), rootIds = new Map();
    for (const row of rows) {
      const [id,parent,type,guid,title,url] = ['id','parent','type','guid','title','url'].map(k=>row.getResultByName(k));
      if (roots.includes(guid)) rootIds.set(guid,id);
      if (!groups.has(parent)) groups.set(parent,[]);
      groups.get(parent).push({id,type,title,url});
    }
    for (const group of groups.values()) {
      for (const item of group) if (item.type === 2) item.children = groups.get(item.id) || [];
    }
    return bookmarkTrees(roots.map(guid=>groups.get(rootIds.get(guid))));
  } finally {
    await db.close();
  }
}

export async function preview(browser, path, tabs, bookmarks) {
  if (!['chrome','firefox','file'].includes(browser) || !path || path === PathUtils.profileDir) throw Error('Invalid source');
  const result = {windows:[], trees:[], missing:[]};
  const file = browser === 'file' ? await readFile(path) : null;
  if (browser === 'file' && file?.format !== 'axolotl-transfer-1') throw Error('Invalid file');
  if (tabs) {
    try {
      if (file) result.windows = cleanWindows(file.windows);
      else Object.assign(result,await session(path,browser === 'chrome'));
    } catch { result.missing.push('tabs'); }
  }
  if (bookmarks) {
    try {
      if (file) result.trees = bookmarkTrees(file.groups);
      else if (browser === 'chrome') {
        const {roots:r} = await readFile(join(path,'Bookmarks'));
        result.trees = bookmarkTrees([r.bookmark_bar?.children,r.other?.children,r.synced?.children]);
      } else result.trees = await firefoxBookmarks(path);
    } catch { result.missing.push('bookmarks'); }
  }
  result.counts = statistics(result);
  return result;
}

export async function transfer(snapshot) {
  const {PlacesUtils} = ChromeUtils.importESModule('resource://gre/modules/PlacesUtils.sys.mjs');
  const {BrowserWindowTracker} = ChromeUtils.importESModule('resource:///modules/BrowserWindowTracker.sys.mjs');
  const {SessionStore} = ChromeUtils.importESModule('resource:///modules/sessionstore/SessionStore.sys.mjs');
  for (const tree of snapshot.trees) await PlacesUtils.bookmarks.insertTree(tree);
  let active;
  for (const {tabs,selected,focused} of snapshot.windows) {
    const args = Cc['@mozilla.org/supports-string;1'].createInstance(Ci.nsISupportsString);
    args.data = 'about:blank';
    const win = await BrowserWindowTracker.promiseOpenWindow({private:false,args});
    if (win.gBrowser.tabs.length !== 1 || win.gBrowser.currentURI.spec !== 'about:blank') throw Error('Window in use');
    SessionStore.setWindowState(win, JSON.stringify({windows:[{tabs,selected}]}),true);
    if (focused) active = win;
  }
  active?.focus();
}
