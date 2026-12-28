// SPDX-License-Identifier: MPL-2.0
package org.fireaxolotl.browser;

import android.app.AlertDialog;
import android.widget.Toast;
import org.mozilla.geckoview.*;
import java.util.*;

final class Extensions implements WebExtension.ActionDelegate, WebExtension.TabDelegate {
    private final BrowserActivity owner;
    private final GeckoRuntime runtime;
    private final WebExtensionController controller;
    private final Map<String,WebExtension.Action> actions=new HashMap<>();
    private final List<WebExtension> installed=new ArrayList<>();
    private final String[] ids={"uBlock0@raymondhill.net","{2e5ff8c8-32fe-46d0-9fc8-6b8986621f3c}","{f4961478-ac79-4a18-87e9-d2fb8c0442c4}"};
    private final String[] names={"uBlock Origin","Search by Image","Global Speed"};
    private final Set<String> failed=new HashSet<>();
    private boolean speed,request;

    Extensions(BrowserActivity owner,GeckoRuntime runtime){
        this.owner=owner;this.runtime=runtime;
        controller=runtime.getWebExtensionController();
        controller.setPromptDelegate(new WebExtensionController.PromptDelegate(){
            @Override public GeckoResult<WebExtension.PermissionPromptResponse> onInstallPromptRequest(
                WebExtension extension,String[] permissions,String[] hosts,String[] collection){
                boolean allowed=request && ids[2].equals(extension.id);
                return GeckoResult.fromValue(new WebExtension.PermissionPromptResponse(allowed,false,false));
            }
        });
        controller.ensureBuiltIn("resource://android/assets/ublock-origin/",ids[0]).accept(this::attach,e->{android.util.Log.e("Axolotl","Extension initialization",e);failed.add(ids[0]);});
        controller.ensureBuiltIn("resource://android/assets/search_by_image/",ids[1]).accept(this::attach,e->{android.util.Log.e("Axolotl","Extension initialization",e);failed.add(ids[1]);});
        controller.list().accept(list->{
            for(WebExtension extension:list)if(extension.id.equals(ids[2]))attach(extension);
        });
    }
    private void attach(WebExtension extension){
        if(owner.isDestroyed())return;
        installed.add(extension);
        if(extension.id.equals(ids[2]))speed=true;
        extension.setActionDelegate(this);extension.setTabDelegate(this);
    }
    @Override public void onBrowserAction(WebExtension extension,GeckoSession session,WebExtension.Action action){
        if(session==null)actions.put(extension.id,action);
    }
    @Override public GeckoResult<GeckoSession> onNewTab(WebExtension source,WebExtension.CreateTabDetails details){
        return GeckoResult.fromValue(owner.child());
    }
    @Override public GeckoResult<GeckoSession> onTogglePopup(WebExtension source,WebExtension.Action action){
        GeckoSession popup=new GeckoSession();
        popup.open(runtime);
        GeckoView pane=new GeckoView(owner);pane.setSession(popup);
        AlertDialog dialog=new AlertDialog.Builder(owner).setView(pane).create();
        dialog.setOnDismissListener(d->{pane.releaseSession();popup.close();});
        dialog.show();
        dialog.getWindow().setLayout(-1,owner.getResources().getDisplayMetrics().heightPixels*3/4);
        return GeckoResult.fromValue(popup);
    }
    @Override public GeckoResult<GeckoSession> onOpenPopup(WebExtension source,WebExtension.Action action){
        return onTogglePopup(source,action);
    }
    void menu(){
        String[] labels=names.clone();
        for(int i=0;i<ids.length;i++){
            if(failed.contains(ids[i]))labels[i]+=" · "+owner.getString(R.string.addon_error);
            else if(!actions.containsKey(ids[i]))labels[i]+=" · "+owner.getString(R.string.pending);
        }
        if(!speed && !request)labels[2]=owner.getString(R.string.install_speed);
        new AlertDialog.Builder(owner).setTitle(R.string.extensions).setItems(labels,(dialog,i)->{
            if(i==2 && !speed && !request)installSpeed();
            else if(actions.containsKey(ids[i]))actions.get(ids[i]).click();
        }).show();
    }
    private void installSpeed(){
        new AlertDialog.Builder(owner).setTitle(R.string.install_speed).setMessage(R.string.speed_help)
            .setNegativeButton(android.R.string.cancel,null).setPositiveButton(R.string.approve,(d,i)->{
                request=true;
                controller.install("https://addons.mozilla.org/firefox/downloads/file/5474766/global_speed-3.4.128.xpi")
                    .accept(extension->{request=false;attach(extension);menu();},error->{
                        request=false;Toast.makeText(owner,R.string.addon_error,Toast.LENGTH_LONG).show();
                    });
            }).show();
    }
    void close(){
        controller.setPromptDelegate(null);
        for(WebExtension ext:installed){ext.setTabDelegate(null);ext.setActionDelegate(null);}
    }
}
