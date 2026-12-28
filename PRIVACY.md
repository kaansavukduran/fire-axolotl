# Veri akışları / Data flows

Fire Axolotl 0.6 yerel model motorlarını ve eski yardımcı eklentiyi içermez. Önceki profil dosyaları elle silinmez.

## Android önizlemesi

Açık sekmeler ve yer imleri cihazdaki uygulama alanına kaydedilir. İçe aktarmak için seçtiğin JSON dosyasındaki adresler ve yer imleri cihazda okunur. Siteleri açtığında o sitelere, adres çubuğundan arama yaptığında Google'a, görsel araması yaptığında seçtiğin sağlayıcıya istek gider. Eklentiler filtre listelerini güncelleyebilir. Global Speed kurulumu kullanıcı isteği üzerine Mozilla Add-ons üzerinden başlar. [Android kılavuzu](docs/ANDROID.md)

## Masaüstü

153.7 derlemesinin yeni profilinde yerel HTTP kontrol isteği ve ardından 30 saniyelik normal yeni sekme örneği alındı. Bilinen telemetri/çalışma/sponsor uçlarına girişim görülmedi. Buna karşılık Mozilla Remote Settings ve varlık sunucuları, sistem eklentisi güncelleme kontrolü, bağlantı kontrolü, ülke belirleme ve push hizmetleri ile uBlock Origin filtre listelerine bağlantı girişimleri görüldü. Bunlar korunmuş arka plan işlevleridir; **Mozilla'ya hiç bağlantı yok** iddiası kullanılmaz. Test girişimleri saptar; isteklerin teslim edildiğini veya sonraki zamanlanmış trafiğin bulunmadığını kanıtlamaz. Ham HTTP günlükleri profil/başlık bilgisi içerebildiği için yayımlanmaz; raporda yalnızca sınırlandırılmış, sorgu parametreleri çıkarılmış uçlar bulunur. İlk yayın raporunun adres listesi HTTP yanıt başlıklarındaki URL referanslarını da içerir; her kayıt gerçek bağlantı girişimi değildir. Yeni denetim yalnızca kanalın `uri=` alanlarını sayar; yanıt başlığında ilan edilen raporlama adresinden veri gönderildiği sonucu çıkarılmaz.

The installed-build network gate samples startup/new-tab attempts for 30 seconds and verifies its recorder with a real local canary. It is bounded evidence, not a complete traffic audit or a zero-contact guarantee. Security, settings, connectivity and component/filter services can still connect in the background.

Arama seçtiğin sağlayıcıya gider. Mevcut önizleme, upstream arama yapılandırmasını ve örneğin Google'ın `client=firefox-b-e` parametresini korur; bu ortaklık parametresinin varlığı gizlenmez ve bağımsız bir sağlayıcı anlaşması yapıldığı iddia edilmez. Mozilla/arama sağlayıcılarıyla hizmet ve dağıtım koşullarının bağımsız ürün için doğrulanması açık iştir. Arama motorunu yerel arama ayarlarından değiştirebilirsin. / Search uses the selected provider and inherited upstream configuration, including public provider partner parameters. Independent-product service/distribution arrangements remain unvalidated.

`browser/policies.json` ve varsayılan tercihler, kullanım telemetrisi, Firefox çalışmaları, sponsorlu öneriler, özel reklam ilişkilendirmesi ve otomatik çökme raporu gönderimini kapatır. Temel telemetri ve sponsorlu içerik tercihleri kilitlenir. Paket, ilkeleri normal `distribution/policies.json` yolundan yükler. Firefox'un ayarlarda yönetim ilkesi gösterebilmesi bu projenin yerel gizlilik yapılandırmasından kaynaklanır; uzaktaki bir kuruluşla bağlantı kurulması anlamına gelmez. / The shipped local policy disables telemetry, studies, sponsored recommendations, private ad attribution and automatic crash submissions. The native policy indicator reflects local configuration, not a remote organization connection.

Mozilla hesabı ve Sync korunur ve isteğe bağlıdır. Kullanıcı giriş/eşitleme başlattığında kimlik doğrulama ve seçilen eşitleme verileri Mozilla hizmetlerine iletilir; sunucular bağlantı metaverilerini görebilir. Güvenlik listeleri, dil paketi indirmeleri ve güncellemeler de ağ bağlantıları gerektirebilir. Telemetriyi kapatmak, bu seçilen işlevlerin hiçbir sunucuyla konuşmadığı anlamına gelmez. / Optional account/Sync, security services, language downloads and updates still need network connections and expose normal connection metadata. They are separate from telemetry and advertising collection.

## Sekmeler ve yer imleri

Profil araması tarayıcı seçildiğinde başlar. Önizleme seçilen dosyaları yerel olarak okur. İçe aktarma mevcut yer imlerine ekleme yapar ve yeni pencerelerde siteleri açar. Bu sitelere normal ağ istekleri gidebilir. Sync açıksa eşitlenen veri türleri hesabına da yansıyabilir. Kaynak çerezleri, parolalar ve form verileri kopyalanmaz. Açık adresler hassas sorgular veya bağlantılar içerebilir. JSON dışa aktarımı düz metindir. Özel tut ve işin bittiğinde sil.

[Beş eklentinin](docs/ADDONS.md) kendi izinleri ve veri akışları vardır. Global Speed ilk bağlantılı açılışta Mozilla Add-ons üzerinden alınır. Search by Image ile arama yaparken seçtiğin sağlayıcı görsel veya bağlantı alabilir. Geçici sekmeleri Temporary Containers yönetir. Yeni sekme oyunu paket içinden çalışır.

Profiles are discovered on selection. Preview reads local files. Importing opens websites in new windows and adds bookmarks, which may sync if enabled. Plain-text exports can contain private URLs. Cookies, passwords and form data are excluded. Extensions have their own permissions and network behavior.
