# Fire Axolotl 0.6 · İlk kullanım

Bu kılavuz 0.6 kaynak derlemesi içindir. 0.4 kurulum dosyaları bu seçenekleri içermez.

## Görünüm ve eklentiler

1. Tarayıcıyı internet bağlantısıyla aç. Adres çubuğuna `about:addons` yaz ve **Eklentiler** bölümünü aç. Global Speed ilk bağlantılı açılışta kurulur. [Beş eklentinin kurulum biçimleri](ADDONS.md) ayrı listelenir. Yerleşik uBlock Origin'i araç çubuğundaki kalkanından kontrol edebilirsin.
2. Yeni profilde sekmeler üstte, arama kutusu adres alanının sağındadır. Yer imleri çubuğu gizlidir. **Ctrl+Shift+B** ile açabilirsin. Sayfa yakınlaştırması değişmez.
3. Eski bir profil kullanıyorsan **☰ → Ayarlar → Görünüm → Önerilen üst düzeni uygula** seçeneğini kullan. Önceki ayarlar düzeninde aynı bölüm **Genel** altındadır. Kendi araç çubuğunu düzenlemek için **Araç çubuğunu özelleştir** düğmesine bas.

## Chrome veya Firefox'tan aktar

1. **☰ → Ayarlar → Görünüm → Sekmeleri ve yer imlerini aktar** bölümünde **Google Chrome** veya **Mozilla Firefox** seç.
2. İstediğin profili seç. Listede yoksa **Profil klasörü veya aktarım dosyası seç** düğmesine bas. Chrome'da `chrome://version` sayfasındaki **Profil Yolu**, Firefox'ta `about:support` sayfasındaki **Profil Klasörü** doğru klasörü gösterir. Birden çok profile ait ana klasör yerine tek profilin klasörünü seç.
3. **Pencereler ve açık sekmeler** ile **Yer imleri ve klasörler** ayrı ayrı seçilebilir. **Önizle** düğmesine bas. Tarihi ve sayıları kontrol et. Dosya kilitliyse veya liste güncel değilse aşağıdaki canlı aktarımı kullan.
4. **İçe aktar** düğmesine bir kez bas. Yeni pencerelere ve **Ctrl+Shift+O** ile açılan yer imi kitaplığına bak. Mevcut pencereler ve yer imleri korunur. Tekrar içe aktarırsan aynı kayıtlar birden çok kez eklenebilir.

Tarayıcı en son yazılmış desteklenen oturum dosyasını okur. Web adresleri, sıralama, sabit sekmeler, seçili sekme ve yer imi klasörleri taşınır. Yalnızca HTTP ve HTTPS adresleri alınır. Gizli pencereler, çerezler, parolalar, form içerikleri, sekme geçmişi, sekme grupları, konteyner kimlikleri ve tarayıcı içi sayfalar aktarılmaz. Sitelerde yeniden giriş gerekebilir. Aktarılan siteler normal profilde açılır. İncelediğin kaynağa güvendiğinden emin ol.

## Açık tarayıcıdan canlı aktarım

Chrome oturumu şifreliyse, henüz diske yazılmadıysa veya Firefox dosyaları kilitliyse bu yolu kullan. Yardımcı yalnızca kaynak tarayıcıda geçici olarak çalışır. Fire Axolotl içine kurulmaz.

1. [Kaynak arşivini](https://github.com/kaansavukduran/fire-axolotl/archive/refs/heads/main.zip) indirip çıkar. `tools/session-export` klasörünü bul.
2. Aktarılacak profili açık bırak. Chrome'da `chrome://extensions` → **Geliştirici modu → Paketlenmemiş öğe yükle** ile bu klasörü seç. Firefox'ta `about:debugging#/runtime/this-firefox` → **Geçici eklenti yükle** ile klasördeki `manifest.json` dosyasını seç.
3. Eklentiler menüsünde **Fire Axolotl Export → Bu profili dışa aktar** düğmesine bas. JSON dosyasını bilgisayarına kaydet. Araç sekmelerini ve yer imlerini yalnızca bu düğmeye bastığında okur.
4. Fire Axolotl'da kaynak olarak **Sekme ve yer imi dosyası (.json)** seç. İndirdiğin dosyayı seçip **Önizle → İçe aktar** adımlarını izle.
5. İşin bitince yardımcıyı kaynak tarayıcıdan kaldır. Açtığın geliştirici modunu kapat. Dosya özel bağlantıları içerebilir. Paylaşma ve artık gerekmiyorsa sil.

## English

Go to **Settings → Appearance → Import tabs and bookmarks** (General in the older layout). Choose Chrome or Firefox, select a profile or browse to its folder, select the data types and preview the counts and timestamp. Import opens new windows and appends bookmarks. Repeating an import can create duplicates. Only HTTP(S) pages are included. Private windows, sign-in state, history and tab groups are excluded.

For a live snapshot, load `tools/session-export` unpacked in the source Chrome profile or load its manifest as a temporary Firefox extension. Click **Fire Axolotl Export → Export this profile**. Select **Tabs and bookmarks file (.json)** in Fire Axolotl, choose the downloaded file and preview it before importing. Remove the helper and delete the private export when finished.
