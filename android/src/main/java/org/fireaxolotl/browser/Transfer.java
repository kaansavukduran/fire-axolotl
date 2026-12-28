// SPDX-License-Identifier: MPL-2.0
package org.fireaxolotl.browser;

import android.net.Uri;
import org.json.*;
import java.io.*;
import java.net.URI;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;

/** Only web locations and titles cross the boundary from an export. */
final class Transfer {
    final ArrayList<String> urls = new ArrayList<>();
    final ArrayList<String[]> bookmarks = new ArrayList<>();
    int selected;
    private int items;

    static boolean web(String input) {
        if (input == null || input.length() > 65536 || input.indexOf('\\') != -1) return false;
        try {
            URI url = new URI(input);
            return ("https".equalsIgnoreCase(url.getScheme()) || "http".equalsIgnoreCase(url.getScheme()))
                && url.getHost() != null && url.getRawUserInfo() == null;
        } catch (Exception invalid) { return false; }
    }

    static String address(String text) {
        String value = text.trim();
        if (value.isEmpty()) return "";
        if (web(value)) return value;
        if (!value.contains(" ") && (value.contains(".") || value.startsWith("localhost"))
                && web("https://" + value)) return "https://" + value;
        if (value.matches("^[a-zA-Z][a-zA-Z0-9+.\\-]*:.*")) return "";
        return "https://www.google.com/search?q=" + Uri.encode(value);
    }

    Transfer(InputStream source) throws Exception {
        ByteArrayOutputStream bytes = new ByteArrayOutputStream();
        byte[] buffer = new byte[8192];
        for (int n; (n=source.read(buffer))!=-1;) {
            if (bytes.size()+n > 8*1024*1024) throw new IOException();
            bytes.write(buffer,0,n);
        }
        JSONObject root = new JSONObject(bytes.toString(StandardCharsets.UTF_8.name()));
        if (!"axolotl-transfer-1".equals(root.getString("format"))) throw new IOException();
        JSONArray windows = root.getJSONArray("windows");
        for (int i=0; i<windows.length(); i++) {
            JSONObject window = windows.getJSONObject(i);
            if (window.optBoolean("incognito") || window.optBoolean("isPrivate")) continue;
            JSONArray tabs = window.getJSONArray("tabs");
            for (int j=0; j<tabs.length(); j++) {
                JSONObject tab=tabs.getJSONObject(j);
                String url=tab.optString("url");
                if (!web(url) || tab.optBoolean("incognito") || tab.optBoolean("isPrivate")) continue;
                if (tab.optBoolean("active") && (window.optBoolean("focused") || i==0)) selected=urls.size();
                urls.add(url);
            }
        }
        JSONArray groups=root.getJSONArray("groups");
        for(int i=0;i<groups.length();i++) collect(groups.getJSONArray(i),"",0);
        if (urls.isEmpty() && bookmarks.isEmpty()) throw new IOException();
    }

    private void collect(JSONArray group,String folder,int depth) throws Exception {
        if (depth>40) throw new IOException();
        for(int i=0;i<group.length();i++) {
            if (++items>20000) throw new IOException();
            JSONObject item=group.getJSONObject(i);
            String url=item.optString("url");
            String title=item.optString("title",url);
            if(title.length()>256) title=title.substring(0,256);
            if (item.has("children")) collect(item.getJSONArray("children"),folder+title+" / ",depth+1);
            else if (web(url)) bookmarks.add(new String[]{url,folder+title});
        }
    }
}
