# 0.5 · Firefox ESR 153.9.0esr

`kaansavukduran/fire-axolotl` deposunda 0.4 sonrası kaynak değişikliği. ONNX, llama.cpp ve Bergamot derleme yolları ile Aion çeviri köprüsü kaldırıldı. HTTPS hizmeti isteğe bağlı kaldı. uBlock Origin 1.78.2 kaynak eşleşmesi ve 103 dilin kataloğu doğrulandı. Yeni motor için eski 153.7 paketlerini kullanma. Önceki sürümlerin etiketleri ve yayın kayıtları korunur. Windows yükseltme testi 0.4 kurulumundan başlar.

# 0.3.1 · Mutlu Aion ve arkadaşları

Windows `v0.3.1-dev.20261110-windows`, Linux `v0.3.1-dev.20261110-linux`; paketleme kaydı `fba6d2aec65b0e5f415d79bf53892510a0975694`. Başarılı yayın akışları Windows42899517402, Linux42899523587. Mevcut88 senaryo, gerçek çeviri/çevrimdışı çıkarım ve Windows0.3.0→0.3.1 profil/özel araç çubuğu koruması geçti.

Yeni varsayılan görselde Aion, kurt, kuzu ve baykuş birlikte mutlu/normal ifadelerle aynı ormanda durur. Dört karakter masaüstü kontrollerinin solunda kalır; gerçek Türkçe tarayıcı görüntüsü UI_PREVIEW'dedir. Çalışan oyun ve araç davranışları değiştirilmedi. Eski dosya/etiketler, kullanıcı WIP'leri ve motor önbelleği korunur. Kaynak ZIP/tam Git/etiket ve doğrulama makbuzu onaylı özel Drive hedefine yedeklenir; geri okuma durumu çalışma alanındaki makbuzda tutulur. Önceki aşamalar aşağıdadır.

# 0.3.1 arka plan düzeltmesi · yayın öncesi

Kullanıcı esneyen tek Aion yerine aynı orman ortamında Aion, kurt, kuzu ve baykuşu normal, mutlu/güler yüzlü hallerinde istedi. Yeni orijinal PNG üretildi; karakterler sol tarafta ve kontrollerin dışında kalır. Sadece varsayılan görsel/varlık makbuzu ve yama sürüm bilgileri değişir. Önceki yayınlar korunur. Windows0.3.0→0.3.1 gerçek yükseltmesi ve mevcut88 senaryo yayın kapısıdır.

# Aion0.3 yayımlandı

Windows `v0.3.0-dev.20261110-windows` ve Linux `v0.3.0-dev.20261110-linux`; paketleme kaydı `b6f39f35ccdb2ff7f00b0fb790c0f22ba41745b9`. Başarılı kurulum/yayın Windows42892753032, Linux42892758797. Her kurulu üründe88 senaryo ve gerçek yerel/çevrimdışı çeviri geçti. Windows0.2→0.3 gerçek Setup yükseltmesinde profil ve kişisel araç çubuğu korundu.

Yeni sekme Aion arka planı, görünür oyun geri getirme, tıklamayla canlı Endless Run, yerleşik tek tıklamalı geçici sekme ve yeni profil üst/arama/yer imleri düzeni tamamlandı. Eski profil önerilen düzeni açık düğmeyle uygular. Canlı oyun geliştirme sırasında0.6'dan0.7'ye ilerledi; yayın kontrolü0.7.0 /a538d77aa9f43a53'ü doğruladı. Bağlantı güncel yayını izler; paketli küçük oyun ayrı çevrimdışı seçenektir. Oyun projesi bu görevde değiştirilmedi.

Kaynak/profil WIP ve motor önbellekleri korunur. Kaynak ZIP/tam Git/etiket ve doğrulama makbuzu önceden onaylanmış özel Drive hedefine ayrıca yedeklenir; geri okuma sonucu çalışma alanındaki makbuzda tutulur. Eski büyük binary staging klasörleri tamamlandı sayılmaz. İmzalı otomatik güncelleme/Authenticode, gerçek Sync ve diğer FEATURES açıkları sürer.

Aşağıdaki bölümler tarihsel kayıttır.

# Aion0.3 yeni sekme çalışması · yayın öncesi

Kapsam: esneyen Aion arka planı, gizli mini oyunu yeni sekmeden geri açma, güncel `aion_endless_run` Vercel bağlantısı, tek tıklamalı yerleşik Yeni geçici sekme düğmesi ve yeni profilde üst sekmeler/ayrı arama/yer imleri çubuğu. Yetkili kaynak `/workspace/work/fire-axolotl-locale`, dal `codex/native-locale-repair`. Önceki yayımlanmış0.2 dosya/etiketleri korunur.

Aion referansı sahibinin Drive ana karakter görselidir; yeni orijinal esneme/orman görseli OpenAI ile üretildi. Fotoğraf veya Firefox logosu kopyalanmadı. Dosya ve hash kaydı `WALLPAPER-PROVENANCE.json` içinde. Arka plan Görünüm'den kapatılabilir. Nova yan widgetları dar ekranda korunarak alt alta yerleşir.

Canlı oyun `https://aionendlessrun.vercel.app/`; 0.6.0 /4c7089f959d79ef2 build.json ve HTML TLS ile doğrulandı. Oyun yalnızca tıklamayla yeni sekmede açılır, kaynak konteyneri korunur. Önceki küçük çevrimdışı oyun ayrı etiketlidir. Her yayın canlı oyun metadata kontrolünden geçer; paketli mini oyunun tam Godot oyunu olduğu iddia edilmez.

Yeni geçici sekme üçüncü taraf eklenti kopyası değildir; aynı tek tıklama işi yerleşik, taşınabilir araç çubuğu düğmesiyle sunulur. Ayrı sahiplik listesi, son sekme temizliği, hata geri alma ve oturum geri yüklemesi sonrası artık alan temizliği vardır. Kalıcı/başka alanlara dokunulmaz. Yeni profil varsayılan CUI24 yerleşimi kullanıcı kayıtlı tercihinden düşük önceliktedir. Eski profilde önerilen düzen açık düğmeyle uygulanır.

Yerel gerçek tarayıcıda9 yeni sekme kontrolü geçti: gizle/geri getir, gerçek Vercel gezinmesi, iki ayrı geçici çerez alanı, yalnızca son ilgili alanın temizlenmesi, duvar kağıdı kontrolü, dar ekran, gerçek restartta kişisel düzenin korunması. Bulut dış HTTPS testi yalnızca sentetik profilde ortam CA/proxy'sini kullanır; ürün TLS/imza/kum havuzu değişmez. Mevcut11 oyun senaryosu da gerçek tarayıcıda tekrar geçti. Kurulu Windows/Linux ve0.2→0.3 gerçek Setup yükseltmesi yayın kapısıdır. Yeni0.3 henüz yayımlandı denmez.

Aşağıdaki aşamalar tarihsel kayıttır.

# Aion 0.2 · geniş araçlar, konteyner menüsü ve yerel çeviri

Windows `v0.2.0-dev.20261110-windows` ve Linux `v0.2.0-dev.20261110-linux`; paketleme kaydı `bde5110227ae29ef054d8471f72b01ed6918d5f4`. Test/yayın Windows42881924559, Linux42881930851. Her kurulu üründe70 mevcut +9 araç senaryosu, gerçek EN→TR ve yeni metinle çevrimdışı çıkarım geçti. Windows0.1→0.2 gerçek Setup yükseltmesi verileri ve yeni native çeviri köprüsünü korudu.

Kullanım: Aion → Çeviri → Cihazda çeviri aracını aç; ilk kullanımda dil modelleri indirilir. Konteyner oluştur/seç veya sayfa/bağlantıya sağ tıkla → Konteynerde aç. Geniş ekranda aç, başlangıçtaki web sekmesini koruyan tam sekme araç alanını açar. Taslak ve alan seçimi yalnızca oturumda tutulur. Ayrı sohbet modeli paketlenmez.

Gerçek Linux0.2 ekranları UI_PREVIEW, ayrıntılı doğrulama VALIDATION, açık işler FEATURES/ROADMAP içindedir. İmzalı otomatik güncelleme/Authenticode ve gerçek Sync hesabı doğrulaması açık kalır. Orijinal kullanıcı WIP'leri ve motor nesne önbelleği korunur. Özel Drive'da417 kaynak ZIP/tam Git yedeğinin11 dosyası geri okunup doğrulandı; son dokümantasyon/etiket kaynak yedeği ve makbuzları ayrıca hazırlanır. Eski büyük binary yedek klasörleri staging durumundadır; tamamlandı sayılmaz.

Aşağıdaki bölümler önceki aşamaların tarihsel kaydıdır.

# Aion0.2 araç UX çalışması · yayın öncesi

Yetkili kaynak `/workspace/work/fire-axolotl-locale`, dal `codex/native-locale-repair`, uzak `kaansavukduran/fire-axolotl/main`. Orijinal çalışma ağacındaki kullanıcı WIP'leri korunur.

760px açılır panel, Çeviri/Konteyner/Video görevleri, tam sekme çalışma alanı, kaynak sekme bağlamı ve oturumluk taslak eklendi. Sağ tık menüsünde kalıcı/geçici konteyner ve seçili metin girişi bulunur; görsel arama menüsü diğer menüleri silmez. Native çeviri bağlantısı yalnızca kendi Aion sayfasından sabit about adresini açar. Yeni izin eklenmedi. Aion sürümü0.2.0; engine153.7 korunur.

Yerelde34 mevcut entegrasyon senaryosu geçti. Gerçek toolbar genişliği760px, geniş çalışma alanı, kişisel/iş çerez ayrımı ve native çeviri açılışı doğrulandı. Gerçek EN→TR model çıkarımı Merhaba dünya ve internet kapalı yeni metin Günaydın sonucunu verdi; yerel testte sadece sentetik profile ortamın sağladığı TLS proxy/CA uygulandı. Ürünün TLS ayarı değiştirilmedi. Genişletilmiş9 araç senaryosu ve gerçek kurulum akışları0.2 yayınından önce zorunludur.

Yeni sürüm hedefleri Windows `v0.2.0-dev.20261110-windows`, Linux `v0.2.0-dev.20261110-linux`. Native engine run/source pinleri korunur; yalnızca incelenmiş kendi UI kaynakları, aynı kimlik/izinlerle Aion manifest sürümü ve kayıt güncellenir. Windows önceki153.7/Aion0.1 Setup → Aion0.2 yükseltmesinde veriler ve native çeviri bağlantısı ayrıca doğrulanır. Henüz yeni yayın tamamlandı denmez. Aşağıdaki bölümler tarihseldir.

# Güncel devir · ESR 153.7 · 2026-11-10

Windows x64 `v0.1.0-dev.20261110-windows.1` ve Linux `v0.1.0-dev.20261110-linux.1` yayımlandı. Her kurulu üründe 70 senaryo, Windows app-local CRT doğrulaması, gerçek eski Setup → yeni Setup veri koruyan yükseltmesi ve kaldırma geçti. Native Windows run 42828049949, Linux run 42827574889; paketleme/yayın Windows 42849921106, Linux 42849928004. Yayımlanmış paketleme kaydı `0759fae4b09e5cf27f709a1496eea3a23d1c33df`. 103 resmî native dil paketli; ek Aion metinleri TR/EN.

Bütün açık kullanıcı istekleri [ROADMAP](docs/ROADMAP.md) ve [FEATURES](docs/FEATURES.md) içinde kalır. İmzalı otomatik güncelleme/Authenticode, gerçek hesap Sync ve bağımsız hizmet erişimi tamamlanmadı. Eski 153.6 dosyaları üzerine yazılmadı; tarihsel sürüm notlarında uyarıldı. Güncel kurulumlar ve gerçek ekran görüntüleri README/UI_PREVIEW'dedir.

Yayın sonrası ağ kanıtı iyileştirmesi yalnızca testleri değiştirir: HTTP yanıt başlıklarındaki URL'ler bağlantı girişimi sayılmaz, `nsHttp uri=` alanları ayrılır. `network-review.yml` run 42854557684 sabit SHA-256 ile aynı yayımlanmış Windows/Linux dosyalarında başarılı oldu. Ham HTTP günlükleri/profiller yayınlanmaz. Bu sınırlı yeni sekme örneği sıfır Mozilla bağlantısı veya tam ağ denetimi iddiası değildir.

Kaynak ZIP/Git bundle ve tam sürüm dosyaları kullanıcının önceden onayladığı özel Drive klasörlerine yedeklenir; geri okuma makbuzları çalışma alanında tutulur. Henüz geri okunmamış yüklemeler tamamlandı sayılmaz. Orijinal kullanıcı WIP'leri, kaynak ağacı ve motor nesne önbellekleri korunur; yalnızca testin ürettiği sentetik profiller ve hashli arşivden geri oluşturulabilen QA kopyası için disk temizliği yapıldı.

Aşağıdaki bölümler önceki turların **tarihsel kayıtlarıdır**; güncel sürüm iddiası olarak kullanılmamalıdır.

# 103 dilin kurulu üründe ilk doğrulaması

- Üçüncü akış42847255103, AR'nin gerçek Apply/Restart seçimini ve Arapça açılışını gerçekleştirdi; test yeniden başlayan normal yeni sekmede Görünüm etiketi beklediğinden durdu. Önce Görünüm sayfasına gitme sırası düzeltildi. Gerçek derlenmiş153.7 runtime ve aynı103dil/UI katmanında yerelde bütün10 dil kontrolü, AR RTL ve TR/EN tekrar restartları geçti. Zorunlu kısa ağ örneklemesi de gerçek HTTP canary yakalamasıyla geçti. Bunlar ayrı çalışma alanı testleri; final kurulum/yayın akışı tekrar tamamlanmalıdır.

- İkinci paketleme42844003532'de DE ve JA normal seçiciden geçti. AR, upstream'in `intl.multilingual.liveReloadBidirectional` kapalıyken yön değişiminde yeniden başlatma istemesi nedeniyle anında geçiş bekleyen testte durdu. Test gerçek `Uygula ve yeniden başlat` düğmesini kullanır; yalnızca test oturumunun otomatik quit'i kısa süre durdurulur, gerçek locale pref'i yazıldıktan sonra WebDriver aynı profili kapatıp yeniden açar. Ürün tercihi/bidir güvenlik veya UI davranışı değiştirilmez. RTL→TR dönüşü de aynı normal akıştan gider.

- Linux153.7 motoru42827574889 başarılı. İlk103dilli gerçek AppImage/deb akışı42840814021 kurulum, AppImage4, native11, restart4, entegrasyon34 ve oyun11 kontrollerini geçti. Dil testi bütün103 kaydın yerleşik ve etkin olduğunu doğruladı; Almanca native seçim gerçekleşti.
- Ardından Aion'un ek Görünüm etiketleri için beklenen İngilizce fallback yerine Türkçe seçildiği görüldü. aion-layout.js, yalnızca Türkçe native locale için TR; diğerleri için EN kullanacak şekilde düzeltildi. Firefox'un103 dil çevirileri korunur, Aion'a özgü metinler TR/EN sınırındadır. Arapça RTL/restart ve kalan dil/ağ kontrolleri geçmeden yayın yok. Motor yeniden derlenmez; incelenebilir UI katmanı yeniden paketlenir.

# Gerçek çevrimdışı Windows sürüm yükseltme testi

- İlk yayımlanmış153.6 Setup SHA-256 ile sabitlenir; yeni ve ayrı test kurulum dizinine kurulur. Taze sentetik profilde native parola/Places yer imi, Türkçe, sekme/font/oyun rekoru ve normal Aion UI üzerinden konteyner/kelime/kişiselPNG oluşturulur. Gerçek kullanıcı hesabı veya parolası kullanılmaz.
- Aynı kurulum dizinine yeni153.7 Setup uygulanır, her kurulu dosya kesin nativeZIP ile tekrar karşılaştırılır. Aynı profil yeni motorla açılarak tüm sentetik veriler ve default-browser seçimi denetlenir. Son kaldırmada veri/varsayılan seçim korunması da zorunludur. Bu, MAR veya otomatik güncelleme testi değildir.
- Windows yayın akışı bu kanıtı zorunlu tutar. Bu kayıt anında gerçek Windows denemesi henüz koşmadı. Linux153.7 motoru42827574889 başarılı; 103dilli paketleme/kurulum42840814021 başladı.

# Varsayılan ağ örneklemesi için yayın kapısı

- İlk kurulum kabuğunun da harici x86 VC runtime gerektirmemesi denetlendi: önceki gerçek Setup PE'si yalnızca kernel32/oleaut32/shell32/user32 kullanıyor. Yeni SFX ve iç NSIS programı normal/gecikmeli importlarında herhangi bir Visual C++ CRT isterse paketleme durur; bu iki doğrulama yayın makbuzuna eklenir. Sistem Microsoft bileşenleri kaldırılmaz/değiştirilmez.

- Kurulu 153.7 ürününde taze sentetik profille nsHttp günlükleri örneklenir; yerel HTTP canary isteğinin hem sunucuya ulaşması hem tarayıcı günlüğünde görünmesi zorunludur. Ardından 30 saniye normal yeni sekme izlenir. TLS, önerilen otomasyon tercihlerini kapatma ve ürün güvenlik politikaları değiştirilmez; güvensiz sertifika kabul edilmez.
- Bilinen telemetri/studies/sponsor uçlarına HTTP başlatma girişimi veya çalışmayan günlük yakalama yayını durdurur. Güvenlik/hizmet uçları ayrı tutulur. Rapor sorguları ve uzun URL kimliklerini atar; ham günlükler özel çalışma dizinindedir ve yayın kanıtına alınmaz. Bu sınırlı örnekleme sonraki zamanlanmış trafik/hesap/gerçek kullanıcı gezintisini veya başarılı ağ teslimini doğrulamaz.
- Yerel sınıflandırıcı için üç gerileme eklendi. Gerçek 153.7 ağ örneklemesi kurulum akışında koşmadan başarılı denmez. 103 dil kaynak overlay çalıştırması 42834629329 geçti; iki motor derlemesi devam ediyor.

# Resmî 103 dil kataloğu ve incelenebilir veri katmanı

- ESR153.7 SHA512SUMS içinde Linux-x86_64/win64 katalogları aynı 103 dil/özet kümesine sahip. en-US motorda; 102 özgün imzalı XPI indirildi, SHA-512/CRC/manifest/bağımsız ID ve kaynak-only izin denetiminden geçti. localization.json native adları ve kesin sürümleri içerir. `update_localization_pins.py` elle çalıştırılan yeniden inceleme tarifidir; sessiz yükseltme yapmaz.
- Bütün 102 türetme yerelde sınandı: manifesto ve iki marka kaynağı dışında her kaynak baytı, author ve telif yorumları korunur. Fluent dilbilgisi nitelikleri tutulur; resmî imzalar yalnızca değiştirilmemiş özgün XPI'larda kalır. `experiment_apis`, script/yetki ve güvensiz locale kimliği reddedilir. Derlenmiş kullanıcı metinlerinin Aion'a özgü kısmı hâlâ TR/EN.
- Windows'un mevcut UI/veri katmanı genişletildi; Linux native tar için aynı sınırlı omni.ja katmanı eklendi. Linux çalıştırılabilir dosyaları, kip/UID/GID/zaman ve symlink hedefleri korunur; sadece listelenen browser/omni.ja değişir. Tam motor arşivine ek `fire-axolotl-localization-source.zip` 102 özgün kaynak, MPL, katalog ve türetme betiklerini verir. Native motor yeniden derlenmeden incelenebilir kaynak veri katmanı olarak uygulanır.
- Kurulu ürünün dil testi 10 senaryoya çıkarıldı: bütün103 kaydın mevcut/yerleşik olması, DE/JA/AR seçimi, Arapça RTL gerçek restart, TR/EN ve font/sekme/rekor koruması. İki platformda kurulu70 senaryo zorunlu. Bu kayıt anında gerçek native153.7 derlemeleri sürüyor; 103 dilin kurulu ürün doğrulaması henüz tamamlanmadı. Kaynak matrisi ve 22 Node +35 Python testleri geçti.

# ESR 153.7 güvenlik güncellemesi

- Kaynak overlay/idempotence ve uBO karşılaştırması 42827568627 üzerinde geçti. Linux native 42827574889/ec13e3f; Windows native 42828049949/a6560b7. Önceki ec13 Windows denemesi yalnızca test aracı ağı nedeniyle başarısızdı; yeni deneme izole kontrollerle başlar.
- İki paketleme yapılandırması bu kesin kaynak/run'lara bağlanır; eski motor reuse/validation alanları Windows'tan çıkarılır. Her iki motorun başarılı tamamlanması ve gerçek kurulu üründe 65 senaryo hâlâ zorunludur. Windows CRT/modül/profil/kaldırma kapıları korunur. Linux AppImage/deb sürümleri yeni release.json sürümünden üretilir; eski yayımlanmış etiketler değiştirilmez. Linux taslak oluşturma yanıtı doğrudan ID kaynağıdır.

- Windows ilk 153.7 denemesi 42827565818, mevcut yayın-provenance birim testinin yeni güncellik kapısına gerçek ağ çağrısı yapıp ortak CI GitHub kotasına takılmasıyla durdu; motor indirilmedi/derlenmedi. Birim testindeki harici güncellik kapısı artık izole edilir, ayrıca başarısız güncellik kontrolünün artifact işlemlerinden önce yayını reddettiği test edilir. Gerçek yayın/schedule kontrolü GitHub için yalnızca kendi Actions token'ını kullanabilir; kontroller atlanmaz. Linux/source ec13 derlemeleri aynı motor kaynaklarıyla devam eder.

- Resmî sürüm kontrolü 153.7.0esr bildirdi. 42825922166 Windows düzeltme yayını, henüz paketleme aşamasındayken iptal edildi; .1 etiketi/yayını oluşturulmadı. Eski 153.6 varlıkları tarihsel kayıt olarak korunur, güncel motor diye önerilmez.
- Kaynak SHA-512 ve tr/en-US test paketleri resmî 153.7 SHA512SUMS ile sabitlendi; Türkçe XPI indirildi ve özeti/manifest sürümü doğrulandı. uBO 1.76.0 resmî digest güncel. Windows CRT/Microsoft imzaları ve pwsh profil düzeltmesi yeni motora taşınır.
- Windows ve Linux yayın ön kontrolü/yayın anında resmî ESR/uBO güncellik kapısı zorunlu. Ağ hatası veya yeni sürüm yayını durdurur. Altı gerileme senaryosu eklenir. Kaynak kökü artık indirilip doğrulanan arşivden Actions ortamına aktarılır; workflow içinde eski sürüm dizini sabitlenmez.
- Özel klasör 1CT1EBUmJ10cpfkO6auWe1QcXx0Q6E7Eq, `staging-esr153.6-runtime-20261110-yayin-iptal` olarak yeniden adlandırıldı. İçindeki önceki kaynaklar ve doğrulanmış yedekler korunur; yeni 153.7 kaynağıyla aynı dosya adları altında karıştırılmaz.
- Sonraki zorunlu iş: tam 153.7 source overlay/idempotence, Windows ve Linux native derleme/test; yeni kesin SHA/run pinleri; gerçek kurulum testi ve kaynaklarıyla yeni yayın. İmzalı otomatik güncelleme, bütün diller ve gerçek hizmet doğrulaması hâlâ ayrı açık işlerdir.

# Windows test aracının PowerShell seçimi

- Fallback denemesi 42823588972 başarılı: gerçek xul.dll tüm pinli uygulama-yerel CRT dosyalarıyla yüklendi, PreferSystem32 korunarak. 42823901036 gerçek Setup kurulumu/dosya karşılaştırması, aynı fallback ve native 11 açılış kontrolünü geçti; profil denetimi Windows PowerShell 5'in pwsh modül yolundaki imza modülünü açamaması nedeniyle durdu. Yayın yapılmadı.
- Profil aracı kolektörle aynı pwsh sürümünü seçer. İmza, System32 konumu, sürüm ve yerel hash denetimleri aynen zorunludur. Küçük fallback akışına gerçek process imza/profil denetimi de eklendi; tam paketleme yeniden çalışmadan önce bu test geçmelidir.

# CRT fallback doğrulaması ve Firefox System32 tercihi

- İlk CRT paketi 42819455725 kuruldu ve native smoke geçti. Profile testi System32 kullanımını reddetti. Kaynak incelemesi (LauncherProcessWin.cpp EnablePreferLoadFromSystem32IfCompatible) Firefox'un uyumlu eşit/yeni sistem runtime'ını güvenlik amacıyla tercih ettiğini doğruladı. Bu davranış değiştirilmez; sistem kopyası seçilmişse konum, geçerli Microsoft imzası ve asgari sürüm kontrol edilir.
- Statik CRT ile derlenen bağımsız yükleyici probe'u eklendi. Probe'un kendisinde dinamik VC CRT importu olmamalı; PreferSystem32 mitigation etkin kalır. Gerçek xul.dll, pinli uygulama-yerel CRT dosyaları önceden tam yoldan yüklenerek açılır; process'te tüm runtime modüllerinin yerel dosya/hashleri doğrulanır. Sistem dosyaları silinmez/yeniden adlandırılmaz, güvenlik azaltılmaz.
- windows-runtime-fallback.yml bu probe'u önce korunmuş gerçek Windows paketinde dener. Aynı probe kurulu yeni Setup'ta zorunlu yayın kapısıdır. Bu, temiz Windows 10/11 insan testinin yerine geçen bir sertifika değildir; uygulama-yerel CRT'nin gerçek binary importlarını çözebildiğine dair denetimdir.

# Windows düzeltme paketi: app-local CRT

- Yeni hedef v0.1.0-dev.20261110-windows.1; eski release/etiket ve dosyalar korunur. Aynı derlenmiş motor 9d564dc ve başarılı native validation 42808841079 kullanılır. Değişiklik paketleme bileşenidir.
- İmzalı Microsoft Visual C++ x64 14.44.35211.0 runtime dosyaları, windows-runtime.json SHA-256/sürüm/boyut pinleriyle VS2022 dağıtılabilir CRT klasöründen değiştirilmeden alınır. Windows-runtime-audit run 42816806440 bütün imzaları Valid olarak doğruladı. Orijinal REDIST.txt, Microsoft notice ve bileşenin MPL olmadığına dair dağıtım notu uygulamaya eklenir.
- windows_runtime.py PE normal/gecikmeli importlarını denetler; eksik/değişmiş CRT'yi ve hatalı x86/x64 yerleşimini reddeder. Native dosyalar değiştirilmez; runtime ekleme makbuzu ayrı tutulur. SFX her ek bileşende güncel ZIP'i yeniden paketler; iç NSIS setup değişmez.
- Kurulu process'in MSVCP140/VCRUNTIME140/VCRUNTIME140_1 modüllerini uygulama klasöründen, pinli hashlerle yüklemesi yeni zorunlu kapıdır. Önceden kurulu sistem CRT'sine sessiz fallback testten geçemez.
- 22 Node + 22 Python kontrolü geçti. Yeni temiz kurulum/65 senaryo/kaldırma ve gerçek modül yolu testi Windows yayın akışında koşmalıdır. Yayın tamamlanmadan düzeltme hazır sayılmaz.

# Son bağımlılık denetimi: Windows CRT

- Yayımlanmış ZIP'teki 40 PE dosyası incelendi. Ana exe/mozglue/xul dahil dosyalar msvcp140.dll, vcruntime140.dll, vcruntime140_1.dll; ONNX ayrıca msvcp140_1.dll içe aktarıyor. Bu DLL'ler ZIP'te yok. CI makinesinde kurulu olduklarından önceki testler yokluklarını ortaya çıkarmadı. Eski release notuna ve README'ye bilinen gereksinim eklendi; yayımlanmış dosya ve etiketler değiştirilmedi.
- windows-runtime-audit.yml, VS2022 x64 Microsoft.VC143.CRT dağıtılabilir klasörünü, sürüm/hash/Microsoft imzalarını ve lisans dosyalarını inceler. Microsoft'un resmî VS2022 redistribution listesi, VC/redist altındaki dağıtılabilir dosyaların değiştirilmeden uygulamayla dağıtımını koşulları dahilinde listeler; debug_nonredist kullanılmaz.
- Ayrı bir düzeltme sürümü hazırlanmalı: imzalı, sabit özetli app-local CRT; lisans/dağıtım bildirimi; PE import kapanışı ve kurulu process'te CRT yükleme konumları doğrulanmalı. Önceki release üzerine yazılmaz.

# Windows geliştirici ön sürümü yayımlandı

- **Yayımlandı:** [https://github.com/kaansavukduran/fire-axolotl/releases/tag/v0.1.0-dev.20261110-windows](https://github.com/kaansavukduran/fire-axolotl/releases/tag/v0.1.0-dev.20261110-windows), Pre-release, Latest değildir. Kaynak/etiket `535b6e2a5279bfb7037f20dbda98e0d5afc42b14`; motor `9d564dced55dc4816cc4aeb57387ba1643f007ed`.
- Başarılı native yeniden doğrulama 42808841079 ve kurulum/yayın 42810293175. Native ve kurulu üründe 65'er senaryo geçti; bütün kurulu dosyalar eşleşti, bağımsız profil ve veri koruyan kaldırma doğrulandı. 14 asset, SHA-256 ve tam ilgili kaynaklar yayımlandı. Otomatik güncelleme ve Authenticode yok.
- Yayın ilk taslak oluşturma sonrası liste gecikmesinde durdu; yalnızca publish işi tekrar koşularak tamamlandı. Gelecekte oluşturma yanıtındaki kesin ID kullanılır; yayımlanmış asset/etiketler korunur.
- Özel Windows sürüm yedeği, indirmeler/özetler ve geri okuma sonuçları çalışma alanındaki doğrulama makbuzlarıyla takip edilir.
- Sıradaki ürün işleri: imzalı otomatik güncelleme, gerçek hizmet/Sync doğrulaması, tüm diller ve FEATURES.md açıkları. Bu ön sürüm bütün kullanıcı isteklerinin tamamlandığı anlamına gelmez.

# Kurulum doğrulayıcısında native ZIP seçimi

- Windows validation 42808841079 bütün 65 senaryoyu geçti: 11 açılış, 4 restart, 34 integration, 11 oyun, 5 dil. Motor/source 42791204074/9d564dc korunur.
- İlk paketleme run 42809410052: kendi Aion SFX kabuğu başarıyla derlendi, gerçek Setup kurup native exe/uninstaller üretti. Dosya doğrulayıcısı kaynak ZIP'lerini de native ZIP saydığı için durdu. Native ZIP artık sürümün kesin STEM adı ve newtab-ui-overlay.json içindeki SHA-256 ile seçilir; bütün kurulu dosyaların karşılaştırması korunur.
- Sonraki yayın çalıştırması güncel main'den manuel başlatılmalıdır. Test edilmiş native dosyalar yeniden derlenmez. Aynı başarılı validation pinleri korunur. Kurulu program/kaldırma testleri geçmeden yayın yok.

# Güncel başarılı test kapısı hedefi: Windows yeniden doğrulama

- Motor ve kaynak run 42791204074, kaynak SHA 9d564dced55dc4816cc4aeb57387ba1643f007ed olarak korunur. Testler [42808841079](https://github.com/kaansavukduran/fire-axolotl/actions/runs/42808841079) üzerinde, 6ca1932d36605aa327ea005c2474aa8f0cae1ec4 doğrulama kaynaklarıyla yeniden koşar. Workflow ID 413213938; path windows-revalidate.yml. Yayın başarılı doğrulama SHA/run’ını ve aynı ZIP/Setup/source hashlerini zorunlu tutar.
- Yayın indiricisi native payload ve tam kaynağı 42791204074’ten, test kanıtını 42808841079’dan alır. Motor girdileri değişmemiştir. Doğrulama tamamlanmadan Windows hazır/yayımlandı denmez.

# Derlenmiş Windows paketinin ayrı yeniden doğrulaması

- 42791204074: gerçek NSIS installer, 11 açılış ve 4 restart başarılı. Windows OS hareket azaltma tercihi açıkken E2E animasyon beklediği için 434. satırda durdu. Test profili normal hareketi 0, azaltılmış hareketi 1 ile ayrı ve açıkça doğrular; ürün/OS tercihi değiştirilmez.
- `windows-revalidate.yml` sabit 42791204074/9d564dc paketini ve kaynaklarını indirir. `windows_revalidate.py` depo/dal/commit/workflow, başarılı compile/package/installer/source adımları, değişmemiş motor girdileri, native paket güvenliği ve tam kaynak makbuzunu denetler. 11/4/34/11/5 testleri bu gerçek pakette yeniden koşar. Motor yeniden derlenmez.
- Yayın yalnızca başarılı, kesin SHA/ID ile sabitlenen yeniden doğrulama çalıştırmasını kabul eder. İndirilen ZIP, Setup ve motor kaynağının özetleri bu çalıştırmanın makbuzuyla birebir eşleşmelidir. Kaynak/paket eski build run’ından, başarılı test kanıtı yeni doğrulama run’ından gelir. Kurulu Windows paketinin ayrı testleri de zorunlu kalır.

# Güncel Windows run: 42791204074

- Native kaynak `9d564dced55dc4816cc4aeb57387ba1643f007ed`; [42791204074](https://github.com/kaansavukduran/fire-axolotl/actions/runs/42791204074). CRLF testi ve gerçek installer artifact yolu düzeltildi; JSON ve üç artifact pini bu yeni çalıştırmaya eşlendi.
- 42772444157 başarısız tarihsel kayıttır; native 11 ve restart 4 geçmesine rağmen integration başlangıcında durduğundan yayıma uygun değildir. Yeni run ve kurulu Windows kontrolleri tamamlanmadan Setup hazır sayılmaz.

# Windows CRLF doğrulaması ve installer artifact yolu

- Native run 42772444157: derleme/paketleme, 11 ilk açılış ve 4 gerçek yeniden başlatma geçti. Entegrasyon başlangıcındaki kaynak karşılaştırması Windows CRLF nedeniyle durdu. Artifact 13745750409 içindeki gerçek root omni.ja modülünde düzeltilmiş kodun bulunduğu, LF normalize edilince eski kodun bulunmadığı doğrulandı. Test yalnızca CRLF→LF normalizasyonu ekler; kod ve davranış denetimleri korunur.
- Upstream packager.mk make-package hedefi Windows installer'ı zaten üretir. Önceki artifact glob'u eski install/sea yoluna bakıp installer'ı kaçırıyordu. Doğru dosya dist/*.installer.exe; dosya sayısı/boyutu paketleme sonrası ayrıca doğrulanır. XPT yardımcı ZIP'i native tarayıcı ZIP'i olarak yüklenmez.
- Tam kaynak artifact 13745107512 bu denemede testlerden önce korunmuştur. Yeni native run, yayın JSON ve artifact pinleriyle eşlenmeden yayımlanamaz. Eski başarısız run yayın için kabul edilmez.

- Son yerel doğrulama: snapshot yardımcısıyla native smoke 11 geçti. Dil seçicisi için yalnızca görünürlük beklemek yeterli değildi; test artık UI.init sonrası render edilen sürüm alanını bekler. Ürün verileri/izinleri değiştirilmez.

# Güncel Windows doğrulama çalıştırması

- Native kaynak `a56d740acf86f57fd6892234c29ce9a2e12debf7`; [run 42772444157](https://github.com/kaansavukduran/fire-axolotl/actions/runs/42772444157). 42729988254 ilk motor paketini üretti fakat screenshot testinde başarısız oldu; yayın için kabul edilmez.
- Yayın JSON ve üç artifact indirme pini yeni run’a eşlendi. Tam başarılı native testler ve gerçek Setup kurulumu geçmeden yayın yapılamaz. Nesne cache anahtarı korunur; gizlilik, TLS, sandbox ve imza denetimleri değiştirilmedi.

# Windows derleme sonrası ekran görüntüsü hatası

- Run 42729988254 motoru ve ZIP/native NSIS paketini başarıyla üretti. Native smoke ilk 7 kontrolü geçti; yan panel açıldıktan sonraki screenshot, Windows headless compositor `Unable to capture screenshot` hatasıyla durdu. Bu nedenle run başarısız ve yayın yapılmadı. Native payload artifact 13731801476 korundu; D:/o cache 1659208500 bayt olarak başarıyla kaydedildi.
- Ekran görüntüsü yardımcısı yalnızca bu belirli yakalama hatasında en çok 3 kez, 250ms arayla dener. Kalıcı ve ilgisiz hatalar yine testi durdurur. İki hata davranış testi ayrı Selenium ortamında koşar; ürünün güvenlik ayarları değiştirilmez.
- Tam ilgili kaynak arşivi artık testlerden önce saklanır. Sonraki test hatasında motor kaynağı kaybolmaz. Yeni native çalıştırma en-US/tr ve sağ sekme düzeltmesi dahil güncel main kaynaklarını kullanır. Yayın pinleri yeni run başladıktan sonra onun kesin SHA/ID'sine eşlenmelidir.

# Native Türkçe dil desteği / Native Turkish localization

- Native arayüz için en-US ve sabit özetli Türkçe dil kaynakları paketlenir; `intl.locale.requested` varsayılanı boş bırakılarak işletim sistemi tercihi izlenir. Kullanıcının dil seçimi değiştirilmez. Diğer Firefox dillerinin dağıtımı henüz tamamlanmadı.
- Dil paketinin eski denemesindeki `default_locale` alanı langpack şemasınca reddediliyordu. Düz metin ad/açıklama ve bağımsız kimlikle düzeltildi. Özgün çeviriler/atıflar korunur; değiştirilmiş türevde Mozilla imzaları taşınmaz. Harici paket imza denetimleri açık kalır. Kaynak XPI + MPL + türetme betiği/pin/marka kaynakları ayrı `fire-axolotl-localization-source.zip` içinde dağıtılır.
- Gerçek derlenmiş Linux forkunda native Ayarlar seçicisi TR→EN ve iki gerçek süreç yeniden başlatma dahil 5 senaryoyu geçti. Dil, dikey sekmeler, OpenDyslexic ve oyun rekoru korundu. Özel Görünüm etiketleri canlı dil değişimine uyar.
- Doğrudan üst→sağ sekme seçiminde eşzamanlı pref gözlemcisi seçim kutusunu sıfırlayabiliyordu. İşlem başında seçilen konum saklanır; bu yol native dil/persistans testinde doğrulandı.
- Windows paketleme aynı derlenmiş motorun yalnızca browser/omni.ja veri kaynaklarını günceller: çeviri verisi, katalog girdisi ve tek OS-dil varsayılanı. Motor, ilkeler ve mevcut Aion/imzalı uBO korunur. Kaynak farkı koruyucusu yalnızca incelenen kaynak hazırlama ve tercih eklemelerini kabul eder. Kurulu Windows'ta 5 native dil senaryosu yeni zorunlu yayın kapısıdır.
- 22 Node + 18 Python kontrolü geçti. Yeni katmanda önceki native smoke 11 geçti; son entegrasyon/oyun sonuçları ayrı kaydedilir. Native Windows 42729988254 derlemesi devam ediyor; Setup henüz üretilmedi. Native workflow değiştirilmedi, yeni motor derlemesi başlatılmadı.

# Aion yeni sekme oyunu / Aion new-tab game

- Görünüm yerleşimi: Lit `setting-pane.name` özelliği HTML niteliğine yansıtılmadığından eski `[name=...]` seçicisi paneli bulamıyordu. JS özelliğiyle seçilir; özel grup artık native Görünüm panelinden sonra yerleşir. Gerçek forkta sıralama ve 11 native smoke geçti; installed smoke bu sıralamayı da denetler. Sekme/font/gizlilik işlevleri korunur. Boşluk basılı tutulurken tekrarlanan olaylar da sayfayı kaydırmaz.
- Güncel native kaynak `7bbc53a6a388476ecd9c3e4a795f75bf834a2196`; [Windows çalıştırması 42729988254](https://github.com/kaansavukduran/fire-axolotl/actions/runs/42729988254) kısa kök ve cache ile başlatıldı. Yayın JSON ve üç artifact indirme pini bu run’a eşlendi. Bu kayıt sırasında derleme sürüyor; Windows Setup henüz yok. Önceki 5d/427099 derlemesi başarısız tarihsel kayıttır.

- Son gözden geçirmede gerçek bir klavye zıplamasıyla engel aşıldı ve kazanılan rekor yeni sekmede korundu. Arama kutusu kapalıyken oyun görünür; kullanıcının tamamen boş yeni sekme seçimi korunur. `native_runner.py` artık 11 senaryoyu geçti; kurulu Windows yayın kapısı da 11 ister. Son yerel birim toplamı 22 Node + 16 Python; önceki 11 native smoke + 4 restart da oyun katmanıyla geçti.
- Windows çalıştırması 42709930229, 117m derleme sonunda `goog_cc_scream_network_controller_gn/...obj` için "No rule to make target" hatası verdi; ZIP/Setup üretilemedi. Uzun Windows kökünün göreli nesne yollarıyla birleşmesi incelendi. Sonraki kaynak `D:/s/firefox-153.6.0`, nesneler `D:/o`; uzun kaynak/çıktı kökleri kaldırıldı. Tam birim sonuç henüz yeni çalıştırmadan bekleniyor.
- Native workflow dosyası main'e değişince kontrollü olarak yeni motor derlemesi başlar; yayın ön kontrolü yalnızca tam sabitlenen başarılı main/manual veya main/push çalıştırmasını kabul eder. Yeni run başladıktan sonra `windows-release.json` ve artifact indirme pinlerini onun kesin kaynak SHA/run ID'sine güncelle. Başarısız eski run ile yayın yapılamaz.
- Yeni native denemede tamamlanmış/yarım nesneler `actions/cache` ile saklanır; cache kaydı başarısız olsa da derlenmiş ve test edilmiş paketi geçersiz kılmaz. Kaynak/çıktı kökü sabit kalır. Oyun native kaynakta zaten aynıysa kaynak katmanı ve ZIP değişmeden korunur; dış SFX yeniden markalanırken iç 7z/NSIS yükü de korunabilir.
- Kullanıcının Aion ana referansı ve paftasından uygulama için özgün piksel pafta üretildi: `browser/native/aion-runner/aion-runner.png`, 6 sütun × 8 satır, 48 kare. PNG değiştirilmeden saklanır; kaynak/özet `PROVENANCE.json` içinde. Google Dino kodu veya varlıkları kullanılmadı.
- Firefox'un mevcut araması ve kısayolları korunur; normal `about:newtab` / `about:home` sayfasına ayrı kart eklenir. Başlat, Boşluk/dokunma, Esc, sekme geçişinde duraklatma, buz/ateş/kül, yerel rekor, gizle, native Görünüm ayarlarında göster/TR/EN/rekor sıfırlama var. Başka eklentinin yeni sekmesine müdahale edilmez; web sayfalarına aktör yüklenmez.
- Gerçek yayımlanmış Linux motorunun ayrı kopyasına yalnızca `browser/omni.ja` arayüz kaynakları uygulandı. `tests/native_runner.py` normal tarayıcıda 9 senaryoyu geçti. Görüntüler `docs/screenshots/aion-runner-*.png`; taslak/maket değildir. 22 Node ve 16 Python kontrolü beklenen güncel toplamdır; son çalıştırmayı kayıtla doğrula.
- `runner_overlay.py` motor/politika/yerleşik eklenti değişikliklerini reddeder; kaynak hazırlama betiğinde yalnızca 3 kaynak kopyalama satırını kabul eder. Değişen her arayüz kaynağı ve değişmeden kalan native dosyalar hash ile denetlenir. Windows ZIP ve Setup aynı arayüz yükünü kullanmalı; kurulu oyunun 9 testi yayın öncesi zorunludur.
- Windows SFX kabuğu [42723028131](https://github.com/kaansavukduran/fire-axolotl/actions/runs/42723028131) ile VS 2022 üzerinde başarıyla derlendi. LZMA SDK 18.05 kaynak/atfı korunur, Aion simgesi ve kendi ürün adı kullanılır. Oyun için 7z arşivi tekrar paketlenir; iç native NSIS setup.exe değiştirilmez. Kurulum testi bütün kurulu dosyaları güncel ZIP ile karşılaştırır.
- Shell GitHub kimliğinin süresi doldu; bağlı GitHub uygulaması kullanılabilir. Yeni kaynak gönderimini bu uygulamanın blob/tree/commit/ref API'siyle tamamla; `source-sync.yml` ürettiği tam Git bundle'ını indirip yerel dalı ve per-push Drive yedeğini kesin commit'e eşle. Ana motor derlemesini yeniden başlatma.

# Windows geliştirmesi / Windows development

- Driver Booster / WinOptimizer tarama, onarma ve sürücü güncelleme talepleri kullanıcı tarafından yanlış proje olarak geri çekildi; tarayıcı kapsamına dahil değildir.
- Dış 7z kurulum kabuğundaki Firefox simgesi tespit edildi. `windows_sfx.py`, paketteki kamu malı LZMA SDK kaynağından Aion simgeli kendi kabuğumuzu derler; native 7z yükünün tamamını değiştirmeden korur. İlgili SDK kaynağı ve özet makbuzu ayrıca dağıtılır. Windows'ta gerçek derleme/kurulum sonucu henüz bekleniyor; motor çalıştırması iptal edilmez.
- Güncel hedef: Windows x64 için gerçek tam motor derlemesi ve kullanıcı hesabına kurulan çevrimdışı `Setup.exe`. Linux ön sürümü korunur; Windows dosyası mevcut olduğu varsayılmaz.
- `native-windows.yml`, Windows Server 2022 üzerinde doğrulanmış MozillaBuild 4.2.1, sabit geckodriver ve aynı Firefox kaynak katmanını kullanır. Defender dışlaması eklenmez; TLS, tarayıcı kum havuzu ve eklenti imzaları kapatılmaz.
- Derlenen ZIP, sonraki paketleme/test hatasında motoru yeniden derlemek gerekmemesi için ayrı artifact olarak saklanır. Gerçek Windows'ta 11 ilk açılış, 4 yeniden başlatma ve 34 entegrasyon kontrolü zorunludur.
- Windows kullanıcı kurulumu kendi uygulama/dizin/kaldırma kimliğini kullanmalı; Firefox profilini taşımamalı, kendini varsayılan tarayıcı yapmamalı ve kaldırmada kullanıcı profillerini silmemeli.
- Authenticode sertifikası ve imzalı güncelleme kanalı henüz yoktur. Yalnızca açıkça etiketlenmiş geliştirici Pre-release çıkarılabilir. `Setup.exe` üretimi ve temiz kurulum doğrulanmadan Windows hazır denmez.
- Windows'ta Git satır sonları hem kök depoda hem uBO/uAssets kaynak indirmesinde korunur; npm test keşfi Windows komut satırına uyarlandı. Yerelde 19 Node + 14 Python kontrolü geçti.
- `windows-preview-release.yml` yalnızca sabitlenmiş, başarılı main/manual native çalıştırmasının dosyalarını kullanır. Kurulum paketi ve tüm native dosya özetleri, Başlat kısayolu, ayrı varsayılan profil, 11/4/34 kurulu program senaryosu ve veri koruyan kaldırma geçmeden yayın işi başlamaz.
- Native bootstrap artık MozillaBuild giriş kabuğunda çalışır; sessiz configure hatalarının tanısı `windows_mach.py` ile korunur. Dev Drive önerisi CI'da kapalıdır; güvenlik hizmetleri kapatılmaz.
- Windows default-agent ilke okuyucusunun JSON anahtarındaki büyük/küçük harf hatası kaynak katmanında düzeltildi. `DisableDefaultBrowserAgent` gönderilir; gerçek Windows servisindeki `agentDisabled()` kurulum testinde doğrulanmalıdır.
- Son native kaynak: `5d48bca1cda33484c4346bc1f22ff9831314f19a`; [Windows çalıştırması 42709930229](https://github.com/kaansavukduran/fire-axolotl/actions/runs/42709930229). Sonucu bağlantıdan denetle; bu kayıt yazılırken native build sürüyordu.
- `MOZ_AUTOMATION`, VCS içermeyen doğrulanmış kaynak arşivlerini reddettiği için bu geliştirici derlemesinde kullanılmaz. Bootstrap `--no-system-changes` ve `--no-interactive` ile çalışır.
- Native NSIS kurulum/kaldırma ping çağrıları, dış anketler ve launcher telemetri kaydı kapatıldı. SFX açılış başlığı da Fire Axolotl. İlgili kaynak yaması gerçek upstream NSIS dosyalarının ayrı kopyasında iki kez uygulanarak denetlendi.
- Başarılı native çalıştırma, Windows temiz kurulum/yayın akışını otomatik başlatır. Akış yalnızca yukarıdaki kaynak/run pinini kabul eder; native kaynak sonradan değişmişse yayın durur. Authenticode ve otomatik güncelleme hâlâ tamamlanmadı.

# Yayımlanan Linux ön sürümü / Published Linux preview

- **Yayımlandı:** [v0.1.0-dev.20261109](https://github.com/kaansavukduran/fire-axolotl/releases/tag/v0.1.0-dev.20261109), 2026-11-09 19:28 UTC. Pre-release; Latest/kararlı değildir.
- Paketleme commit'i ve etiket hedefi `92e30af0ac76f6aafbd322f9c78b0e68926af98f`; native kaynak `0f94fea2429d578015acc0a6494fe8c2dbd5223a`.
- [Yayın akışı 42682284085](https://github.com/kaansavukduran/fire-axolotl/actions/runs/42682284085) başarılı: 29 birim/gerileme, 4 AppImage/paket eşleşmesi, gerçek `.deb` kurulumu, kurulu programda 11 açılış ve 4 yeniden başlatma kontrolü. Native derleme ayrıca 34 entegrasyon senaryosunu geçti.
- 15 gerçek indirme dosyası: AppImage, `.deb`, native `.tar.xz`, tam motor/paketleme/destek kaynakları, lisans ve test makbuzları. Sunucu SHA-256 özetleri yayın öncesinde denetlendi.
- Doğrudan yerel asset yüklemesinin HTTP 401 engeli, yalnızca yayın işi için yetkili Actions kimliği kullanılarak çözüldü. Önceki yedekler korundu.
- Otomatik güncelleme kapalı, native arayüz en-US, Aion TR/EN. Diğer platformlar, diller, gerçek Sync/hizmet erişimi ve özellik eşlemesindeki açıklar devam ediyor.

## Yayın hazırlığının kaydı / Publication staging record

- Dal: `main`; native tarayıcı kaynağı `0f94fea2429d578015acc0a6494fe8c2dbd5223a`.
- İlk hedef: `v0.1.0-dev.20261109`, yalnızca Linux x86_64 geliştirici önizlemesi. Kararlı/Latest değildir; otomatik güncelleyici kapalıdır.
- Native GitHub çalıştırması `42666129157` tam derleme, 11 ilk açılış, 34 entegrasyon, 4 yeniden başlatma ve paket denetimini başarıyla tamamladı.
- Yeni paketleme için 29 birim/gerileme kontrolü ve gerçek AppImage girişinden 4 kurulum kontrolü yerelde geçti. AppImage Aion/uBO'yu etkin yerleşik bileşen olarak açtı; TR Aion ayarları ve iki paketin native dosya eşleşmesi doğrulandı.
- `.deb` temiz kurulumu ve kurulu programdan native testler, `Publish tested Linux developer preview` akışının zorunlu yayın kapısıdır. Bu aşamalar geçmeden Release yayımlanmaz.
- `release.json` kaynak commit/run/tag pinlerini; `linux-packaging.json` paketleme araçları ve runtime/kitaplık kaynak özetlerini tutar. Runtime/kitaplık lisansları paketlerde, ilgili kaynaklar ayrı destek arşivinde korunur.
- Yayın akışı yalnızca tamamlanmış, doğru depoya ait main/manual native çalıştırmasını kabul eder. Paketleme ve yayımlama işleri ayrıdır. Yalnızca yayımlama işi contents:write alır; eski yayımlanmış sürüm ve varlıklar değiştirilmez.
- Türkçe native kaynak denemesi PR #1'de ayrı kalır ve bu pakete girmez. Aion TR/EN, native tarayıcı en-US. Diğer işletim sistemleri ve özellik eşlemesindeki açıklar devam eder.
- Yayın akışı main'e gönderildikten sonra elle çalıştırılmalı; gerçek sonuç ve Release URL'si kontrol edilmeden yayın tamamlandı denmez. Her push ve yayımlanan sürüm için özel Drive yedeği gerekir.

# Fire Axolotl devir noktası / Handoff

- Depo: https://github.com/kaansavukduran/fire-axolotl
- Dal: `main`
- Tarih: 2026-11-09, Europe/Istanbul
- Aşama: gerçek bağımsız Linux x64 geliştirici derlemesi açılıyor; günlük kullanım için kararlı sürüm yok.
- Bu dosyayı içeren commit, ilgili kaynak kaydıdır. Güncel kullanıcı isteği sırası [docs/ROADMAP.md](docs/ROADMAP.md) içinde.

## Kapsam

Ücretsiz gerçek Firefox forku; Aion markası, gömülü araçlar, koyu tarayıcı, kullanıcı seçimine bağlı üst/sol/sağ sekmeler, bağımsız site tercihi ve fontlar, diller/Sync, güvenli güncelleme. Yeni profilde sekmeler **üstte** olmalı. Seçilmiş sol/sağ düzen başlangıçta sıfırlanmaz.

Yanlışlıkla başka uygulamaya ait spor/beslenme/RPG menüsü istekleri durduruldu; o projede kod değişikliği veya push yapılmadı. Kullanıcı yalnızca uygun karakter fikrinin tarayıcıya alınmasını istedi.

## Uygulanan ve doğrulanan

Firefox ESR 153.6.0esr tam kaynak derlemesi tamamlandı. Ayrı `FireAxolotl` kimliği, BrowserGlue başlangıç kaydı ve WebDriver tarayıcı ailesi tanıması düzeltildi. Etkin ilke sözlüğünü dizi sayan upstream ServiceRequest hatası düzeltildi. Yerel ayarlar Görünüm'e yerleştirildi; Hesap/Sync'e taşmıyor.

Aion ve resmî uBlock Origin 1.76.0 native yerleşik olarak otomatik yükleniyor. uBO sürüm/hash/Git alt kaynakları sabit, GPL tam ilgili kaynak arşivi mevcut; yeniden üretimde 665 dosya eşleşti. Konteynerler, video hızı/çözünürlüğü, VTT/SRT çift altyazı ve video öğesinin kendi tam ekranında çizim, seçili metin çeviri akışı, görsel sağ tık araması, kelime defteri, görünüm/font/ölçek, isteğe bağlı ilerleme/yedek var.

İsteğe bağlı karakter yan panelinde Aion/kuzu/kurt/baykuş bütün gövde resim dizileri var. Kullanıcı yerel PNG kare şeridi ekleyebilir, durdurabilir, silebilir ve ayrı karakter yedeğini geri alabilir. İşletim sisteminin hareket azaltma tercihi korunur. ChatGPT Pet koleksiyonundaki kullanıcıya ait Aion yalnızca okundu; koleksiyon değiştirilmedi.

Kontroller: `npm run check`; 19 Node + 9 Python testi; gerçek derlenmiş forkta 11 native smoke + 34 entegrasyon + 4 süreç yeniden başlatma senaryosu; ayrıca upstream test düzeneğinde 34 senaryo geçti. Ayrıntılar [docs/VALIDATION.md](docs/VALIDATION.md). Otomasyonun güvenlik hizmetlerini kapatan toplu tercihleri uygulanmaz; yalnızca dosya girdisi için gereken Marionette tercihi ayrı test profillerinde açılır.

## Çalışma alanı

- Kaynak: `/workspace/work/upstream-source/firefox-153.6.0`
- Native ikili: `obj-fire-axolotl/dist/bin/fire-axolotl`
- İlk tam derleme logu: `/workspace/work/mach-build.log` (175m57s, başarılı)
- Son native derleme logu: `/workspace/work/mach-remote-family-build.log`
- Paket logu: `/workspace/work/mach-package-with-policy.log`
- Native raporlar: depo `work/native-test-artifacts/`, `work/native-e2e-artifacts/`
- Otomasyon profilleri: depo `work/native-test-profiles/`; bunları yayımlama.

Önemli paketleme düzeltmesi: upstream, `distribution/*` dosyalarını yalnızca BUILT_BY_MOZILLA için paketliyordu. Kendi paket manifestimiz gizlilik ilkesini ve bileşen kaynaklarını açıkça dahil eder. Çalışma dizininde ilkenin bulunması tek başına dağıtım arşivinin doğru olduğunu kanıtlamaz. `scripts/verify_native_package.py` bunu denetler.

Kaynak katmanı veya commit değişince makbuzu yenile ve yalnızca gerekli artımlı derlemeyi çalıştır. Aynı kaynak ağacında rakip build başlatma. Tam uygulanmış kaynak arşivi, nesne/cache dizinlerini dışarıda bırakır. Eksik/yarım arşivi dağıtma.

## Kalan sıradaki işler

1. **Tamamlandı:** Linux ön sürümü AppImage/`.deb`, tam ilgili kaynaklar ve özetlerle yayımlandı. Yukarıdaki yayın kaydı günceldir; aşağıdaki eski yerel arşiv özetleri ayrı doğrulama kaydıdır.
2. Yerelleştirme: bütün Firefox dilleri hedeflenir; mevcut native deneme paketi en-US, Aion TR/EN. Dil paketlerini ve çalışma anında değiştirmeyi bağımsız kimlikle doğrula.
3. Mozilla hesabı/Sync, Safe Browsing ve CDM hizmet erişimi: tercih/ilke testinden ayrı gerçek davranış denetimi gerekli. Ortamda bazı Mozilla ağ istekleri başarısız; çalışıyor varsayma.
4. Projeye ait imzalı güncelleme hizmeti, MAR sertifikaları, kanal/mimari, iki gerçek sürümle veri koruma ve bozuk imza/kesik indirme testleri. `--disable-updater` ile kararlı sürüm çıkarma.
5. [docs/FEATURES.md](docs/FEATURES.md) açıklarını sırayla tamamla. Bitwarden/DeepL eşdeğerliği, Netflix kalite, tüm iframe'ler ve QR henüz tamamlanmış değildir.
6. Diğer platformlar ve bağımsız güvenlik/erişilebilirlik incelemesi. Sahte Setup.exe, .dmg, APK veya iPhone paketi üretme.

## Git ve yedek

Her başarılı push sonrası `python3 scripts/backup.py`: kaynak ZIP, bütün erişilebilir Git geçmişi bundle'ı ve UTC/İstanbul tarihli commit makbuzu. Kullanıcının özel proje klasörüne yükle; geri indirip SHA-256, ZIP CRC ve git bundle doğrula. Önceki yedekleri koru; gizli anahtarları dahil etme.

Hedef: https://drive.google.com/drive/folders/1hQIvdaWDiM0I1c77mkUEhYhdOCqTbdmw (ebeveyn `1cZxRqTob2e53E6ilMkND782KhIwXnMVJ`). Yalnızca sahip izni ve paylaşılmamış durum yeniden kontrol edildi.
