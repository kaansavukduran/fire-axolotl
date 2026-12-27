/* SPDX-License-Identifier: MPL-2.0 */
// Never pass a foreign session, principal or serialized form data to Gecko.
export function webAddress(value) {
  if (typeof value !== 'string' || value.length > 65536) return null;
  try {
    const url = new URL(value);
    if (['http:', 'https:'].includes(url.protocol) && !url.username && !url.password) return url.href;
  } catch {}
  return null;
}

export function cleanWindows(windows, active = -1) {
  const result = [];
  let count = 0;
  for (const [i, win] of windows.entries()) {
    if (win.isPrivate || win.incognito || win.closed || win.isPopup) continue;
    const tabs = [];
    let selected = 1;
    for (const [j, tab] of win.tabs.entries()) {
      if (tab.isPrivate || tab.incognito || tab.closed) continue;
      const entry = tab.entries ? tab.entries[(tab.index ?? tab.entries.length) - 1] : tab;
      const url = webAddress(entry?.url);
      if (!url) continue;
      if (++count > 3000) throw Error('Too many tabs');
      tabs.push({entries: [{url}], index: 1, pinned: tab.pinned === true});
      if (tab.active || j + 1 === win.selected) selected = tabs.length;
    }
    if (tabs.length) result.push({tabs, selected, focused: win.focused === true || i === active});
  }
  if (result.length > 100) throw Error('Too many windows');
  return result;
}

// Chromium components/sessions/core/session_service_commands.cc. Replay only
// the navigation and window metadata needed to reconstruct currently open tabs.
export function readChrome(bytes) {
  const data = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength);
  if (data.getUint32(0) !== 0x534e5353) throw Error('Not SNSS');
  const version = data.getUint32(4, true);
  if (![1, 3].includes(version)) throw Error('Unsupported session version');
  const windows = new Map(), tabs = new Map(), decoder = new TextDecoder('utf-8', {fatal:true});
  const get = (map, id) => {
    if (!map.has(id)) map.set(id, {});
    return map.get(id);
  };
  const tab = id => get(tabs, id);
  let active, complete = version === 1;
  for (let p = 8; p < data.byteLength;) {
    const size = data.getUint16(p, true);
    const command = data.getUint8(p + 2);
    p += 3;
    if (!size || p + size - 1 > data.byteLength) throw Error('Incomplete record');
    const payload = new DataView(bytes.buffer, bytes.byteOffset + p, size - 1);
    const int = (offset = 0) => payload.getInt32(offset, true);
    switch (command) {
      case 255: complete = true; break;
      case 0: tab(int(4)).window = int(); get(windows, int()); break;
      case 2: tab(int()).position = int(4); break;
      case 6: {
        // base::Pickle header, tab id, navigation index, length-prefixed URL.
        const length = int(12);
        if (length < 0 || 16 + length > payload.byteLength) throw Error('Invalid URL length');
        const history = tab(int(4)).history ??= new Map();
        history.set(int(8), decoder.decode(bytes.subarray(p+16, p+16+length)));
        break;
      }
      case 7: tab(int()).index = int(4); break;
      case 8: get(windows, int()).selected = int(4); break;
      case 9: get(windows, int()).type = int(4); break;
      case 12: tab(int()).pinned = !!payload.getUint8(4); break;
      case 16: tabs.delete(int()); break;
      case 17:
        windows.delete(int());
        for (const [key, value] of tabs) if (value.window === int()) tabs.delete(key);
        break;
      case 20: active = int(); break;
      case 5: case 11: case 24: {
        const t = tab(int());
        const start = command === 11 ? 0 : int(4);
        const count = command === 5 ? Infinity : command === 11 ? int(4) : int(8);
        if (start < 0 || count < 0) throw Error('Invalid range');
        const kept = new Map();
        for (const [key, url] of t.history || []) {
          if (key < start) kept.set(key, url);
          else if (key >= start + count) kept.set(key-count, url);
        }
        t.history = kept;
        if (t.index >= start + count) t.index -= count;
        else if (t.index >= start) t.index = Math.max(0, start - 1);
        break;
      }
    }
    p += size - 1;
  }
  if (!complete) throw Error('Incomplete initial state');
  for (const win of windows.values()) win.tabs = [];
  for (const t of tabs.values()) {
    const win = windows.get(t.window);
    if (!win || win.type > 1 || !t.history) continue;
    const url = t.history.get(t.index ?? Array.from(t.history.keys()).at(-1));
    win.tabs.push({url, position:t.position, pinned:t.pinned, active:t.position === win.selected});
  }
  return cleanWindows(Array.from(windows, ([id, win]) => ({
    focused: id === active, tabs: win.tabs.sort((a,b) => a.position - b.position)
  })));
}

// Use only these four Places roots. Never accept a target GUID from a file.
export const roots = ['toolbar_____', 'unfiled_____', 'mobile______', 'menu________'];
export function bookmarkTrees(groups) {
  let count = 0;
  function convert(items, depth) {
    if (depth > 80) throw Error('Invalid folder tree');
    const children = [];
    for (const item of items || []) {
      if (++count > 200000) throw Error('Too many items');
      const title = String(item.title ?? item.name ?? '').slice(0,4096);
      if (Array.isArray(item.children)) children.push({type:2,title,children:convert(item.children,depth+1)});
      else if (item.type === 3) children.push({type:3});
      else {
        const url = webAddress(item.url);
        if (url) children.push({type:1,title,url});
      }
    }
    return children;
  }
  return roots.map((guid, i) => ({guid,children:convert(groups[i],0)})).filter(tree => tree.children.length);
}

export function statistics({windows, trees}) {
  const links = items => items.reduce((n,i) => n + (i.type === 2 ? links(i.children) : Number(i.type === 1)), 0);
  return [windows.length, windows.reduce((n,w) => n + w.tabs.length,0), trees.reduce((n,t) => n + links(t.children),0)];
}
