// SPDX-License-Identifier: MPL-2.0
package org.fireaxolotl.browser;

import android.app.*;
import android.content.*;
import android.graphics.*;
import android.graphics.drawable.GradientDrawable;
import android.net.Uri;
import android.os.*;
import android.text.*;
import android.view.*;
import android.view.inputmethod.*;
import android.webkit.URLUtil;
import android.widget.*;
import org.json.*;
import org.mozilla.geckoview.*;
import java.io.*;
import java.nio.file.Files;
import java.util.*;
import java.util.function.Consumer;

public final class BrowserActivity extends Activity {
    private static GeckoRuntime runtime;
    private static final int PICK=1, SAVE=2;
    private static final String RELEASES="https://github.com/kaansavukduran/fire-axolotl/releases";
    private final ArrayList<Tab> tabs=new ArrayList<>();
    private final LinkedHashMap<String,String> marks=new LinkedHashMap<>();
    private Tab current;
    private GeckoView view;
    private LinearLayout root, tools, strip, home;
    private HorizontalScrollView row;
    private EditText address;
    private ProgressBar progress;
    private ImageButton back, forward, refresh;
    private FrameLayout body;
    private SharedPreferences state;
    private Extensions addons;
    private boolean fullscreen;
    private InputStream download;
    private int dp(int v){return Math.round(getResources().getDisplayMetrics().density*v);}
    private void note(int id){Toast.makeText(this,id,Toast.LENGTH_SHORT).show();}
    private LinearLayout box(boolean vertical) {
        LinearLayout layout=new LinearLayout(this);
        layout.setOrientation(vertical?LinearLayout.VERTICAL:LinearLayout.HORIZONTAL);
        layout.setGravity(Gravity.CENTER_VERTICAL);
        return layout;
    }
    private GradientDrawable pill(int color, boolean selected) {
        GradientDrawable bg=new GradientDrawable();
        bg.setCornerRadius(dp(26)); bg.setColor(color);
        if(selected) bg.setStroke(dp(1),0xffffb392);
        return bg;
    }
    private TextView label(String s,int size) {
        TextView item=new TextView(this);
        item.setTextColor(0xfff4efff); item.setTextSize(size); item.setText(s);
        item.setGravity(Gravity.CENTER_VERTICAL);
        item.setPadding(dp(14),0,dp(12),0);
        item.setSingleLine(); item.setEllipsize(TextUtils.TruncateAt.END);
        return item;
    }
    private ImageButton button(LinearLayout parent,int icon,int desc,Runnable task) {
        ImageButton b=new ImageButton(this);
        b.setBackgroundResource(android.R.drawable.list_selector_background);
        b.setImageResource(icon); b.setContentDescription(getString(desc));
        b.setOnClickListener(v->task.run());
        parent.addView(b,dp(46),dp(48));
        return b;
    }

    @Override public void onCreate(Bundle saved) {
        super.onCreate(saved);
        state=getSharedPreferences("profile",MODE_PRIVATE);
        if(runtime==null) {
            File config=new File(getFilesDir(),"browser.yaml");
            try {
                String prefs="prefs:\n  browser.ml.enable: false\n  browser.translations.enable: false\n"
                    +"  datareporting.healthreport.uploadEnabled: false\n  toolkit.telemetry.enabled: false\n";
                Files.write(config.toPath(),prefs.getBytes(java.nio.charset.StandardCharsets.UTF_8));
            } catch(IOException e){ throw new IllegalStateException(e); }
            runtime=GeckoRuntime.create(getApplicationContext(),new GeckoRuntimeSettings.Builder()
                .configFilePath(config.getPath()).remoteDebuggingEnabled(false)
                .globalPrivacyControlEnabled(true).translationsOfferPopup(false).build());
        }
        createView();
        addons=new Extensions(this,runtime);
        try {
            JSONObject entries=new JSONObject(state.getString("bookmarks","{}"));
            Iterator<String> keys=entries.keys();
            while(keys.hasNext()){String url=keys.next(); if(Transfer.web(url)) marks.put(url,entries.getString(url));}
            JSONArray pages=new JSONArray(state.getString("tabs","[]"));
            for(int i=0;i<pages.length() && tabs.size()<300;i++){
                String url=pages.optString(i);
                tabs.add(new Tab(Transfer.web(url)?url:""));
            }
        }catch(JSONException ignored){}
        if(tabs.isEmpty())tabs.add(new Tab(""));
        show(tabs.get(Math.max(0,Math.min(tabs.size()-1,state.getInt("selected",0)))),true);
        if(saved==null)handle(getIntent());
        if(Build.VERSION.SDK_INT>=33) getOnBackInvokedDispatcher().registerOnBackInvokedCallback(
            android.window.OnBackInvokedDispatcher.PRIORITY_DEFAULT,this::navigateBack);
    }

    private void createView() {
        root=box(true);
        root.setBackgroundColor(0xff17151f);
        root.setOnApplyWindowInsetsListener((v,insets)->{
            if (Build.VERSION.SDK_INT>=30) {
                Insets safe=insets.getInsets(WindowInsets.Type.systemBars()|WindowInsets.Type.displayCutout()|WindowInsets.Type.ime());
                v.setPadding(safe.left,safe.top,safe.right,safe.bottom);
                return WindowInsets.CONSUMED;
            }
            v.setPadding(insets.getSystemWindowInsetLeft(),insets.getSystemWindowInsetTop(),insets.getSystemWindowInsetRight(),insets.getSystemWindowInsetBottom());
            return insets.consumeSystemWindowInsets();
        });
        if(Build.VERSION.SDK_INT>=30)getWindow().setDecorFitsSystemWindows(false);
        tools=box(true);
        tools.setBackground(new GradientDrawable(GradientDrawable.Orientation.LEFT_RIGHT,new int[]{0xff37324f,0xff412a39,0xff482a27}));
        root.addView(tools,-1,-2);
        LinearLayout top=box(false);tools.addView(top,-1,dp(48));
        row=new HorizontalScrollView(this);row.setHorizontalScrollBarEnabled(false);
        strip=box(false);row.addView(strip);
        top.addView(row,new LinearLayout.LayoutParams(0,-1,1));
        button(top,R.drawable.ic_add,R.string.new_tab,()->open(""));
        button(top,R.drawable.ic_menu,R.string.menu,this::menu);
        LinearLayout nav=box(false);nav.setPadding(0,dp(2),0,dp(2));
        nav.setBackgroundColor(0x52090213);tools.addView(nav,-1,-2);
        back=button(nav,R.drawable.ic_back,R.string.back,()->{if(current.back)current.session.goBack();});
        forward=button(nav,R.drawable.ic_next,R.string.next,()->{if(current.forward)current.session.goForward();});
        address=new EditText(this);
        address.setBackground(pill(0xff1c1723,false));address.setTextColor(Color.WHITE);
        address.setTextSize(15);address.setHintTextColor(0xffc0b8d5); address.setSingleLine();
        address.setHint(R.string.address);address.setContentDescription(getString(R.string.address));
        address.setPadding(dp(14),0,dp(12),0);address.setSelectAllOnFocus(true);
        address.setInputType(InputType.TYPE_CLASS_TEXT|InputType.TYPE_TEXT_VARIATION_URI);
        address.setImeOptions(EditorInfo.IME_ACTION_GO|EditorInfo.IME_FLAG_NO_EXTRACT_UI);
        address.setOnEditorActionListener((v,action,key)->{
            if(key!=null && key.getAction()!=KeyEvent.ACTION_DOWN)return true;
            String url=Transfer.address(address.getText().toString());
            if(url.isEmpty()){ note(R.string.blocked);return true; }
            keyboardOff();go(url);return true;
        });
        address.setOnFocusChangeListener((v,focus)->{if(!focus && current!=null)update();});
        nav.addView(address,new LinearLayout.LayoutParams(0,dp(42),1));
        refresh=button(nav,R.drawable.ic_reload,R.string.reload,()->{if(current.session!=null)current.session.reload();});
        progress=new ProgressBar(this,null,android.R.attr.progressBarStyleHorizontal);
        progress.setProgressTintList(android.content.res.ColorStateList.valueOf(0xffffbb93));
        tools.addView(progress,-1,dp(3));
        body=new FrameLayout(this);root.addView(body,new LinearLayout.LayoutParams(-1,0,1));
        view=new GeckoView(this);body.addView(view,-1,-1);
        home=box(true);home.setGravity(Gravity.CENTER_HORIZONTAL);
        home.setPadding(dp(22),dp(38),dp(22),dp(32));
        ScrollView scroller=new ScrollView(this);scroller.addView(home);body.addView(scroller,-1,-1);
        root.setFocusableInTouchMode(true);root.requestFocus();
        setContentView(root);
    }
    private void keyboardOff() {
        root.requestFocus();
        getSystemService(InputMethodManager.class).hideSoftInputFromWindow(address.getWindowToken(),0);
    }
    private void homeItem(int icon,String title,Runnable run) {
        TextView b=label(title,16);b.setBackground(pill(0xff302b43,false));
        b.setCompoundDrawablesRelativeWithIntrinsicBounds(icon,0,0,0);b.setCompoundDrawablePadding(dp(12));
        b.setOnClickListener(v->run.run());
        LinearLayout.LayoutParams lp=new LinearLayout.LayoutParams(-1,dp(54));lp.topMargin=dp(12);
        home.addView(b,lp);
    }
    private void renderHome(){
        home.removeAllViews();
        ImageView logo=new ImageView(this);logo.setImageResource(R.drawable.axolotl);home.addView(logo,dp(92),dp(92));
        TextView title=label("Fire Axolotl",28);title.setTypeface(Typeface.DEFAULT_BOLD);home.addView(title,-2,dp(56));
        homeItem(R.drawable.ic_search,getString(R.string.search),()->{
            address.requestFocus();getSystemService(InputMethodManager.class).showSoftInput(address,0);
        });
        homeItem(R.drawable.ic_star,getString(R.string.marks),this::bookmarks);
        homeItem(R.drawable.ic_add,getString(R.string.import_action),this::pick);
        int count=0;
        for(String url:marks.keySet()){
            if(++count>5)break;
            homeItem(R.drawable.ic_next,marks.get(url),()->go(url));
        }
    }
    private void update(){
        if(!address.hasFocus()){
            address.setText(current.url);address.setSelection(0);
        }
        back.setEnabled(current.back); forward.setEnabled(current.forward);
        refresh.setEnabled(current.session!=null);
        for(ImageButton b:new ImageButton[]{back,forward,refresh})b.setAlpha(b.isEnabled()?1f:.4f);
        progress.setProgress(current.percent);progress.setVisibility(current.percent<100?View.VISIBLE:View.INVISIBLE);
    }
    private void renderTabs(){
        strip.removeAllViews();
        for(Tab tab:tabs) {
            LinearLayout cell=box(false);
            cell.setBackground(pill(tab==current?0xff17151f:0x36e5daff,tab==current));
            LinearLayout.LayoutParams lp=new LinearLayout.LayoutParams(dp(172),dp(40));lp.leftMargin=dp(6);
            strip.addView(cell,lp);
            tab.label=label(tab.name(),14);
            tab.label.setOnClickListener(v->show(tab,true));cell.addView(tab.label,new LinearLayout.LayoutParams(0,-1,1));
            button(cell,R.drawable.ic_close,R.string.close,()->close(tab));
            if(tab==current)row.post(()->row.smoothScrollTo(cell.getLeft()-dp(6),0));
        }
    }
    private void persist(){
        JSONArray urls=new JSONArray();
        for(Tab t:tabs)urls.put(Transfer.web(t.url)?t.url:"");
        state.edit().putString("tabs",urls.toString()).putInt("selected",tabs.indexOf(current)).apply();
    }
    private void open(String url){
        if(tabs.size()>=300){note(R.string.too_many);return;}
        Tab t=new Tab(url);tabs.add(t);show(t,true);
    }
    private void go(String url){
        if(!Transfer.web(url)){note(R.string.blocked);return;}
        current.url=url;current.title="";
        if(current.session==null)show(current,true);
        else {current.session.loadUri(url);update();persist();}
    }
    private void show(Tab t,boolean load){
        keyboardOff();
        if(view.getSession()!=null){
            runtime.getWebExtensionController().setTabActive(view.getSession(),false);
            view.releaseSession();
        }
        current=t;
        boolean blank=load && t.url.isEmpty() && t.session==null;
        ((View)home.getParent()).setVisibility(blank?View.VISIBLE:View.GONE);
        view.setVisibility(blank?View.GONE:View.VISIBLE);
        if(blank)renderHome();
        else{
            boolean fresh=t.session==null;
            if(fresh)t.bind();
            if(fresh && load)t.session.open(runtime);
            view.setSession(t.session);
            if(t.session.isOpen())runtime.getWebExtensionController().setTabActive(t.session,true);
            if(fresh && load)t.session.loadUri(t.url);
        }
        update();renderTabs();persist();
    }
    private void close(Tab tab){
        int index=tabs.indexOf(tab);
        if(index<0)return;
        tabs.remove(index);
        if(tabs.isEmpty())tabs.add(new Tab(""));
        if(current==tab)show(tabs.get(Math.min(index,tabs.size()-1)),true);
        else {renderTabs();persist();}
        if(tab.session!=null)tab.session.close();
    }
    GeckoSession child(){
        if(tabs.size()>=300)return null;
        Tab tab=new Tab("");tabs.add(tab);show(tab,false);
        return tab.session;
    }
    private final class Tab implements GeckoSession.NavigationDelegate,GeckoSession.ProgressDelegate,GeckoSession.ContentDelegate {
        String url,title="";
        GeckoSession session;
        boolean back,forward;
        int percent=100;
        TextView label;
        Tab(String initial){url=initial;}
        String name(){return !title.isEmpty()? title : url.isEmpty()?getString(R.string.new_tab):Uri.parse(url).getHost();}
        void bind(){
            session=new GeckoSession(new GeckoSessionSettings.Builder().useTrackingProtection(true).build());
            session.setNavigationDelegate(this);session.setContentDelegate(this);session.setProgressDelegate(this);
        }
        void changed(){if(current==this)update();}
        @Override public void onLocationChange(GeckoSession s,String location,List<GeckoSession.PermissionDelegate.ContentPermission> perms,Boolean gesture){
            if(Transfer.web(location)){url=location;persist();changed();}
        }
        @Override public void onCanGoBack(GeckoSession s,boolean can){back=can;changed();}
        @Override public void onCanGoForward(GeckoSession s,boolean can){forward=can;changed();}
        @Override public GeckoResult<GeckoSession> onNewSession(GeckoSession s,String uri){
            return Transfer.web(uri)?GeckoResult.fromValue(child()):null;
        }
        @Override public void onTitleChange(GeckoSession s,String text){
            title=text==null?"":text;if(label!=null)label.setText(name());
        }
        @Override public void onProgressChange(GeckoSession s,int value){percent=value;changed();}
        @Override public void onPageStop(GeckoSession s,boolean success){percent=100;changed();}
        @Override public GeckoResult<String> onLoadError(GeckoSession s,String uri,WebRequestError error){
            if(current==this)note(R.string.failed);
            return GeckoResult.fromValue("data:text/html;charset=utf-8,"+Uri.encode("<meta name=viewport content='width=device-width'><body style='font:20px sans-serif;background:#181621;color:white;padding:12%'>"+getString(R.string.failed)));
        }
        @Override public void onFullScreen(GeckoSession s,boolean full){
            if(current==this){fullscreen=full;tools.setVisibility(full?View.GONE:View.VISIBLE);}
        }
        @Override public void onCloseRequest(GeckoSession s){if(tabs.size()>1)close(this);}
        @Override public void onExternalResponse(GeckoSession s,WebResponse response){save(response);}
    }

    private void menu(){
        PopupMenu menu=new PopupMenu(this,tools.getChildAt(0),Gravity.END);
        action(menu,R.string.new_tab,()->open(""));
        if(Transfer.web(current.url)){
            action(menu,marks.containsKey(current.url)?R.string.unstar:R.string.star,()->{
                if(marks.remove(current.url)==null){marks.put(current.url,current.name());note(R.string.saved);}
                else note(R.string.removed);
                saveMarks();
            });
            action(menu,R.string.share,()->startActivity(Intent.createChooser(
                new Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_TEXT,current.url),null)));
        }
        action(menu,R.string.marks,this::bookmarks);
        action(menu,R.string.import_action,this::pick);
        action(menu,R.string.extensions,addons::menu);
        action(menu,R.string.about,()->new AlertDialog.Builder(this).setTitle(R.string.about)
            .setMessage(R.string.details).setPositiveButton(R.string.releases,(d,i)->open(RELEASES))
            .setNegativeButton(android.R.string.cancel,null).show());
        menu.show();
    }
    private void action(PopupMenu menu,int title,Runnable run){
        menu.getMenu().add(title).setOnMenuItemClickListener(item->{run.run();return true;});
    }
    private void saveMarks(){state.edit().putString("bookmarks",new JSONObject(marks).toString()).apply();}
    private void bookmarks(){
        if(marks.isEmpty()){note(R.string.empty);return;}
        String[] urls=marks.keySet().toArray(new String[0]);
        new AlertDialog.Builder(this).setTitle(R.string.marks)
            .setItems(marks.values().toArray(new String[0]),(dialog,i)->go(urls[i])).show();
    }
    private void pick(){
        new AlertDialog.Builder(this).setTitle(R.string.import_action).setMessage(R.string.import_help)
            .setPositiveButton(R.string.pick,(d,i)->startActivityForResult(new Intent(Intent.ACTION_OPEN_DOCUMENT)
                .addCategory(Intent.CATEGORY_OPENABLE).setType("*/*"),PICK))
            .setNegativeButton(android.R.string.cancel,null).show();
    }
    private void preview(Transfer transfer){
        LinearLayout items=box(true);items.setPadding(dp(20),dp(12),dp(20),0);
        CheckBox pages=new CheckBox(this),links=new CheckBox(this);
        pages.setText(getString(R.string.tabs_count,transfer.urls.size()));
        links.setText(getString(R.string.marks_count,transfer.bookmarks.size()));
        for(CheckBox b:new CheckBox[]{pages,links}){
            boolean enabled=b==pages?!transfer.urls.isEmpty():!transfer.bookmarks.isEmpty();
            b.setChecked(enabled);b.setEnabled(enabled);items.addView(b);
        }
        new AlertDialog.Builder(this).setTitle(R.string.import_action).setView(items)
            .setNegativeButton(android.R.string.cancel,null)
            .setPositiveButton(R.string.import_go,(d,i)->{
                int n=pages.isChecked()?transfer.urls.size():0;
                if(n+tabs.size()>300){note(R.string.too_many);return;}
                int before=marks.size();
                if(links.isChecked()) {
                    for(String[] mark:transfer.bookmarks)marks.putIfAbsent(mark[0],mark[1]);
                    saveMarks();
                }
                if(n>0){
                    int first=tabs.size();
                    for(String url:transfer.urls)tabs.add(new Tab(url));
                    show(tabs.get(first+transfer.selected),true);
                } else if(current.url.isEmpty())renderHome();
                Toast.makeText(this,getString(R.string.import_ok,n,marks.size()-before),Toast.LENGTH_LONG).show();
            }).show();
    }
    private void save(WebResponse response){
        if(download!=null || response.body==null){note(R.string.download_error);return;}
        download=response.body;
        String name=URLUtil.guessFileName(response.uri,response.headers.get("content-disposition"),response.headers.get("content-type"));
        startActivityForResult(new Intent(Intent.ACTION_CREATE_DOCUMENT).addCategory(Intent.CATEGORY_OPENABLE)
            .setType("application/octet-stream").putExtra(Intent.EXTRA_TITLE,name),SAVE);
    }
    @Override protected void onActivityResult(int code,int result,Intent data){
        super.onActivityResult(code,result,data);
        Uri uri=result==RESULT_OK && data!=null ? data.getData() : null;
        if(code==PICK && uri!=null){
            new Thread(()->{
                try(InputStream in=getContentResolver().openInputStream(uri)){
                    Transfer transfer=new Transfer(in);
                    runOnUiThread(()->{if(!isFinishing()&&!isDestroyed())preview(transfer);});
                }catch(Exception | StackOverflowError e){runOnUiThread(()->note(R.string.bad_file));}
            }).start();
        } else if(code==SAVE && download!=null){
            InputStream bodyStream=download;download=null;
            new Thread(()->{
                try(InputStream in=bodyStream){
                    if(uri==null)return;
                    try(OutputStream out=getContentResolver().openOutputStream(uri,"wt")){
                        byte[] buffer=new byte[65536];
                        for(int n;(n=in.read(buffer))!=-1;)out.write(buffer,0,n);
                    }
                    runOnUiThread(()->note(R.string.downloaded));
                }catch(Exception e){runOnUiThread(()->note(R.string.download_error));}
            }).start();
        }
    }
    private void handle(Intent intent){
        if(Intent.ACTION_VIEW.equals(intent.getAction())){
            String url=intent.getDataString();
            if(Transfer.web(url))open(url);else note(R.string.blocked);
        }
    }
    @Override protected void onNewIntent(Intent intent){super.onNewIntent(intent);setIntent(intent);handle(intent);}
    private void navigateBack(){
        if(fullscreen)current.session.exitFullScreen();
        else if(address.hasFocus())keyboardOff();
        else if(current.back)current.session.goBack();
        else if(tabs.size()>1)close(current);
        else moveTaskToBack(true);
    }
    @Override public void onBackPressed(){navigateBack();}
    @Override protected void onStop(){persist();super.onStop();}
    @Override protected void onDestroy(){
        addons.close();
        view.releaseSession();
        for(Tab t:tabs)if(t.session!=null)t.session.close();
        super.onDestroy();
    }
}
