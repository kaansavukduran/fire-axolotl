# 0.5 kaynak doğrulaması

Mozilla ESR 153.9.0esr kaynak arşivi, test tarayıcısı ve 102 ek dilin SHA-512 değerleri doğrulandı. uBlock Origin 1.78.2 yeniden derlendi ve 666 dosya eşleşti. Kaynak yaması aynı ağaçta tekrar uygulanabilir. Standart Firefox'ta çalışan Aion testleri, bağımsız Windows ve Linux motor derlemelerinden ayrı değerlendirilir.

[28 Node ve 52 Python kontrolü](https://github.com/kaansavukduran/fire-axolotl/actions/runs/52185969471) ile [36 gerçek Firefox senaryosu](https://github.com/kaansavukduran/fire-axolotl/actions/runs/52185969506) geçti. Bu testlere yerel model tercihlerinin kilitli olması ve hizmet seçilmediğinde taslağın korunması dahil.

Aşağıdaki yerel çeviri sonuçları eski sürümlere aittir. Yeni sürümde kurulum testleri yerel motorun bulunmadığını denetler.

# 0.3.1 · Mutlu arkadaşlar varsayılan arka planı

Yalnızca varsayılan görsel, varlık makbuzu ve yama sürümü bilgileri değişti. Aynı ormanda Aion, kurt, kuzu ve baykuş normal/gülümseyen ifadelerle birlikte yer alır. Gerçek Türkçe yeni sekmede bütün karakterlerin kontrollerin dışında kaldığı görsel olarak doğrulandı. Görselin hash kontrolü geçti; yeni davranış testi eklenmedi.

Paketleme kaydı `fba6d2aec65b0e5f415d79bf53892510a0975694`. [Windows kurulum/yayın](https://github.com/kaansavukduran/fire-axolotl/actions/runs/42899517402) ve [Linux kurulum/yayın](https://github.com/kaansavukduran/fire-axolotl/actions/runs/42899523587) mevcut88 senaryoyu, yerel/çevrimdışı çeviriyi ve Windows0.3.0→0.3.1 gerçek Setup veri/araç çubuğu korumasını başarıyla geçti. Önceki sürümler korunur; eski sonuçlar aşağıdadır.

# Aion0.3 doğrulaması

[Windows kurulum/yayın](https://github.com/kaansavukduran/fire-axolotl/actions/runs/42892753032) ve [Linux kurulum/yayın](https://github.com/kaansavukduran/fire-axolotl/actions/runs/42892758797) başarılı. Paketleme kaydı `b6f39f35ccdb2ff7f00b0fb790c0f22ba41745b9`;153.7 motorları aynı sabit kaynaklardan korunur.

- Her kurulu üründe **70 mevcut +9 araç +9 yeni sekme =88 senaryo**, ayrıca gerçek yerel/çevrimdışı EN→TR çıkarımı geçti.
- Yeni9: üst/arama/yer imleri varsayılanı, paketli arka plan, gizle/geri getir ve yeniden açma, gerçek Vercel düğmesi, iki ayrı geçici çerez alanı, yalnızca sahip olunan son alanın temizliği, gerçek duvar kağıdı ayarı, dar pencere ve gerçek restartta kişisel düzenin korunması.
- Her iki CI kurulumunda normal ağ/TLS ile yeni sekme kontrolleri geçti. Buluttaki ayrı yerel kontrolde sadece sentetik profile sağlanan proxy/CA kullanıldı; ürün güvenliği değiştirilmedi. Vercel kontrolü gerçek gezinmeyi doğrular; tüm Godot oynanışını Firefox'ta sınadığı iddia edilmez. Her yayın canlı build.json/HTML eşleşmesini ayrıca denetler. Linux yayın denetiminde canlı oyun0.7.0 /a538d77aa9f43a53 idi.
- Windows gerçek0.2→0.3 Setup yükseltmesi NSS parola, yer imi, konteyner, kelime, PNG, dil/font/sekme/rekoru korudu. Önceki profilde kaldırılmış indirme düğmesi de geri eklenmedi; yeni varsayılanlar kişisel araç çubuğunun üstüne yazmadı. Yeni native çeviri bağlantısı da çalıştı.
- Türkçe Görünüm ekranındaki **Önerilen üst düzeni uygula** düğmesi yerelde gerçek tıklamayla sınandı; üst/arama/yer imleri dönerken bağımsız font tercihi korundu. Gerçek TR ve dar ekran görüntüleri [UI_PREVIEW](UI_PREVIEW.md) içinde.
- 27 Node +39 Python ve kaynak/izin/varlık kontrolleri geçti. İki yeni Node kontrolü: yalnızca sahip olunan geçici alanların temizliği/hata geri alma ve sıradan sitenin oyun köprüsünü kullanamaması/sabit URL/kaynak konteyneri.

İmzalı otomatik güncelleme, Authenticode, gerçek hesap Sync ve özellik eşlemesindeki diğer açıklar sürer. Aşağıdaki kayıtlar önceki aşamalardır.

# Aion 0.2 doğrulaması · 2026-11-10

- [Windows kurulum/yayın](https://github.com/kaansavukduran/fire-axolotl/actions/runs/42881924559) ve [Linux kurulum/yayın](https://github.com/kaansavukduran/fire-axolotl/actions/runs/42881930851). Paketleme kaydı `bde5110227ae29ef054d8471f72b01ed6918d5f4`; aynı 153.7 motor pinleri korunur.
- Her platformda 70 mevcut senaryo, ayrıca **9 gerçek araç senaryosu** geçti: geniş yerel popup, normal düğmeyle tam sekme açma, kaynak sekmeye video işlemi, kişisel/iş çerez ayrımı, gerçek sağ tık konteyner/seçili metin menüleri, yerel çeviri açma, klavye, TR/EN ve OpenDyslexic/%200 dar görünüm; sıradan sitenin ayrıcalıklı aracı açamaması.
- Her iki kurulu tarayıcı kendi normal ağ/TLS ayarlarıyla dil modelini indirdi: **Hello world → Merhaba dünya**. Ardından tarayıcı çevrimdışına alınıp yeni bir metinle **Good morning → Günaydın** doğrulandı. Sohbet modeli veya önceden indirilmiş çeviri modeli paketlendiği iddia edilmez. Bu iki sentetik örnek tüm dillerin kalitesini veya her web sitesini doğrulamaz.
- Windows gerçek önceki 153.7/Aion0.1 Setup → Aion0.2 Setup yükseltmesini geçti. Sentetik parola, yer imi, konteyner, kelimeler, özel PNG ve tercihler korundu; aynı profilde yeni yerel çeviri köprüsü de çalıştı. Bu, elle Setup yükseltmesidir; MAR/otomatik güncelleme değildir.
- `npm test`: 25 Node + 39 Python kontrolü. `npm run check`: JavaScript, manifest/izinler ve 129 TR/EN anahtarı. Yeni native köprü yalnızca kendi Aion sayfasından sabit yerel çeviri adresini açar; çağıran URL/kod/dosya yolu veremez. Yeni WebExtension izni eklenmedi; TLS, süreç kum havuzu ve dış eklenti imza kontrolleri korunur.
- Kamuya açık dosya doğrulaması ve özel kaynak yedeğinin geri okuma makbuzları çalışma alanında tutulur. Aynı SHA-256'lı değişmeyen büyük motor kaynakları önceki tam doğrulamayla eşleştirilir; değişen yayın dosyaları yeniden indirilip hashleri karşılaştırılır. Profiller ve ham ağ kayıtları yayınlanmaz.

İmzalı otomatik güncelleme/Authenticode, gerçek hesap Sync, kalan hizmet erişimi ve [özellik eşlemesindeki](FEATURES.md) açıklar sürer. Aşağıdaki 0.1 ve 153.6 kayıtları tarihseldir.

# Önceki 0.1 / 153.7 doğrulaması · 2026-11-10

- [Windows x64 yayın ve kurulum](https://github.com/kaansavukduran/fire-axolotl/actions/runs/42849921106) ve [Linux yayın ve kurulum](https://github.com/kaansavukduran/fire-axolotl/actions/runs/42849928004) başarılı. Her kurulu üründe **11 açılış + 4 süreç yeniden başlatma + 34 entegrasyon + 11 oyun + 10 dil = 70 senaryo** geçti.
- Windows tam motor derlemesi [42828049949](https://github.com/kaansavukduran/fire-axolotl/actions/runs/42828049949), kaynak `a6560b7fe2a42d7602001d11641e722ac087d297`. Linux tam motor derlemesi [42827574889](https://github.com/kaansavukduran/fire-axolotl/actions/runs/42827574889), kaynak `ec13e3f64fe973ead7f2b14381e2d3a08c7e1bd6`. Her iki paketleme kaydı `0759fae4b09e5cf27f709a1496eea3a23d1c33df`; motor yeniden derlenmeden yalnızca doğrulanmış UI/dil katmanı uygulanır ve tüm değişmeyen dosyalar kontrol edilir.
- 103 resmî dilin yerel varlığı, bağımsız dil kimlikleri, DE/JA/AR/TR/EN normal seçici geçişi, Arapça RTL ve gerçek süreç yeniden başlatmalarında sekme/font/oyun rekorunun korunması geçti. Aion'un yeni metinleri TR/EN ile sınırlıdır.
- Windows gerçek offline Setup temiz kuruldu; kurulu **80 dosya** ZIP ile eşleşti. Microsoft imzaları/hashleri, CRT import kapanışı ve gerçek XUL'u app-local CRT ile yükleyen statik test geçti. Sistem CRT/güvenlik dosyaları değiştirilmedi. Kaldırma profili ve varsayılan tarayıcı seçimini korudu.
- Gerçek eski 153.6 Setup → yeni 153.7 Setup aynı kurulum dizinine uygulandı. Sentetik NSS parola, yer imi, konteyner, kelime, özel PNG, dil, sekme konumu, font, rekor ve Unicode işaret dosyası korundu. Bu test gerçek hesaba ait veri kullanmaz ve imzalı MAR/otomatik güncelleme değildir.
- Linux AppImage çalıştırma ve iki paketin dosya karşılaştırması, gerçek `.deb` kurulumu ve kurulu tarayıcı testleri geçti. Yayımlanmış tüm dosyaların sunucu SHA-256 özetleri, ZIP CRC ve tam kaynak akışının özeti ayrıca indirildikten sonra doğrulandı.
- Ağ kaydı yerel HTTP kontrol isteğiyle doğrulandı; 30 saniyelik yeni profil/yeni sekme örneğinde bilinen Mozilla telemetri/çalışma/sponsor uçları görülmedi. İlk yayın raporunun URL listesi yanıt başlığındaki adresleri de içerebilir; listedeki her URL gerçek bağlantı girişimi sayılmaz. Ayrı salt okunur [42854557684](https://github.com/kaansavukduran/fire-axolotl/actions/runs/42854557684) Windows ve Linux üzerinde geçti; aynı yayımlanmış hashli dosyalar yalnızca `nsHttp uri=` kanal kayıtlarından yeniden değerlendirildi. Ham günlükler/profiller yayımlanmaz. Bu örnek tüm gezinme veya zamanlanmış trafik denetimi değildir.
- Yerel 153.7 tarayıcıda gerçek SearchService varsayılan motoru, arama düğmesinin yerelleştirilmiş metni ve gerçek tıklama/klavye ile adres çubuğuna odak/yazı devri doğrulandı. Gerçek kullanıcı sorgusu gönderilmedi. Upstream arama ortaklık parametreleri korunur; bağımsız hizmet anlaşmaları doğrulanmış değildir.

İmzalı otomatik güncelleme, Authenticode, gerçek hesap/Sync ve CDM/Safe Browsing hizmet erişimi, canlı servis video kalite bağdaştırıcıları, Aion metinlerinin tüm dillere çevirisi ve [özellik eşlemesindeki](FEATURES.md) açıklar sürüyor. Bu geliştirici önizlemesi kararlı günlük kullanım veya virüs bağışıklığı sertifikası değildir. Aşağıdaki sonuçlar **153.6 tarihsel kayıtlarıdır**.

# Tarihsel Windows x64 ön sürümü · 2026-11-10

- [Sürüm](https://github.com/kaansavukduran/fire-axolotl/releases/tag/v0.1.0-dev.20261110-windows); motor kaynağı `9d564dced55dc4816cc4aeb57387ba1643f007ed`, paketleme/etiket hedefi `535b6e2a5279bfb7037f20dbda98e0d5afc42b14`.
- Motor run 42791204074; değiştirilmemiş motor girdileri ve kesin ZIP/Setup/source özetleriyle başarılı native yeniden doğrulama 42808841079. Native 11 açılış + 4 restart + 34 entegrasyon + 11 oyun + 5 dil senaryosu geçti.
- Gerçek temiz NSIS kurulumu [42810293175](https://github.com/kaansavukduran/fire-axolotl/actions/runs/42810293175) içinde yapıldı. Bütün kurulu paket dosyaları güncel ZIP ile eşleşti. Kurulu programda aynı 65 senaryo, bağımsız profil kökü ve devre dışı default-agent doğrulandı. Kaldırma, profil verisini ve varsayılan tarayıcı seçimini korudu.
- İlk yayın denemesinde taslak yeni oluşturulduktan sonra liste okuması gecikti; yalnızca yayın işi yeniden koştu. Son akış başarılı, 14 asset sunucu SHA-256 özetleriyle yayımlandı. Gelecek yayınlarda taslak kimliği doğrudan oluşturma API yanıtından alınır.
- Authenticode imzası, otomatik güncelleyici, gerçek Windows 10/11 insan testi, gerçek hesap Sync/CDM/Safe Browsing hizmet erişimi ve diğer diller henüz tamamlanmadı. Testler kötü amaçlı yazılımlardan bağışıklık garantisi değildir.

# Doğrulama / Validation

2026-11-09, Europe/Istanbul. Geliştirici önizlemesi; güvenlik sertifikasyonu veya kararlı sürüm değildir.

## Yayımlanan kurulumlar / Published installers

[v0.1.0-dev.20261109](https://github.com/kaansavukduran/fire-axolotl/releases/tag/v0.1.0-dev.20261109) Linux x86_64 ön sürümü yayımlandı. [Yayın akışı 42682284085](https://github.com/kaansavukduran/fire-axolotl/actions/runs/42682284085) başarılı: 29 birim/gerileme testi, gerçek AppImage açılışı ve iki paketin native dosya eşleşmesi için 4 kontrol; Ubuntu 24.04 üzerinde gerçek `.deb` kurulumu ardından 11 açılış ve 4 süreç yeniden başlatma senaryosu.

Native kaynak `0f94fea2429d578015acc0a6494fe8c2dbd5223a`, paketleme kaynağı/etiket `92e30af0ac76f6aafbd322f9c78b0e68926af98f`. Native CI `42666129157` ayrıca tam derleme, 11 açılış, 34 entegrasyon ve 4 yeniden başlatmayı geçti. Release içindeki `release-manifest.json`, `release-validation.json` ve `SHA256SUMS` yayımlanan dosyalara aittir. Aşağıdaki eski yerel derleme özetleri CI dosyalarının özeti olarak kullanılmamalıdır.

The actual Linux prerelease installers passed the publication workflow. Automatic updates are disabled; native chrome is en-US and Aion is TR/EN. Other platforms, all locales, real-account Sync and live protection/DRM service verification remain incomplete.

## Geçen kontroller / Passed

- `npm run check`: JavaScript sözdizimi, manifest/izinler, 111 arayüz çeviri anahtarı, karakter dosya özetleri ve animasyon sınırları.
- `npm test`: **19 Node + 9 Python**, toplam **28** birim/gerileme testi. Yetkili UI göndereni, şüpheli URL, konteyner sahipliği, çeviri izni, altyazı, PNG/grid, görsel arama, kaynak pini, tekrarlanabilir XPI ve kaynak katmanı geçişleri.
- Firefox **153.6.0esr** tam motor derlemesi tamamlandı. Ürün kimliği `{75450dd9-387d-4289-8b23-7ad6609fa530}`, adı `FireAxolotl`; bağımsız profil ve uygulama kaynakları kullanılıyor.
- `tests/native_smoke.py`: **11** senaryo. Yeni profilde üst sekmeler/koyu tema; kurulum gerektirmeyen etkin Aion ve uBO; gizlilik ilkeleri; Safe Browsing ve imza doğrulama tercihleri; hesap yeteneği; derlenmiş proxy düzeltmesi; dört karakter; gerçek üst/sol/sağ düzen; yerel OpenDyslexic; Hesap/Sync bölümünden ayrı Görünüm ayarları.
- `tests/gecko_e2e.py`, **compiled-fork** modu: **34** senaryo, gerçek bağımsız ikili üzerinde. Geçici eklenti kurulmadı ve yerel ürün kodu enjekte edilmedi. Gerçek istek engelleme, konteyner, kelime defteri, çevrimdışı ayarlar, TR/EN, font/ölçek, dar ekranda %200, gerçek video izni/hızı/çözünürlüğü, çift altyazı ve video öğesinin kendi tam ekranı, yerel görsel menüsü, font/site tercihi, araç çubuğu ve karakter içe/dışa aktarma test edildi.
- `tests/native_restart.py`: **4** senaryo. Tam tarayıcı süreci kapatılıp aynı ayrı profille açıldı; seçilmiş sol sekmeler, font, Places yer imi, dil, konteyner, kelime defteri ve IndexedDB'deki kişisel PNG korunup yeniden çizildi. Bu, iki sürüm arasında imzalı güncelleme testi değildir.
- Aynı **34** entegrasyon senaryosu ayrı upstream Firefox test düzeneğinde de geçti. Bu mod, Aion'u geçici kurar ve yerel kaynakları test belgesine ekler; native testlerin yerine geçmez.
- uBlock Origin **1.76.0** resmî paket özeti ve Git kaynakları sabitlendi. Tam ilgili kaynak arşivinden yeniden üretim, **665** dosyada eşleşti. Mozilla imzaları ve öneri makbuzu kaynak karşılaştırmasının dışındadır; manifest JSON olarak karşılaştırılır. Ayrıntılar [COMPONENTS.md](COMPONENTS.md).
- `scripts/check_upstream.py`: kontrol anında ESR ve uBO sürüm/özet pinleri güncel.
- `mach package` ile gerçek Linux x64 `.tar.xz` üretildi. `verify_native_package.py` ürün kimliğini, tam gizlilik ilkesini, uBO envanterini, GPL bildirimini ve ilgili kaynak arşivinin özetini doğruladı. Arşiv ayrı klasöre çıkartıldı; oradaki ikili yeni profilde aynı **11** native smoke senaryosunu geçti. AppImage/.deb veya imzalı otomatik güncelleme değildir.
- Derlenen ürünün kaynak kaydı: `0f94fea2429d578015acc0a6494fe8c2dbd5223a`. Linux arşivi **115236228 bayt**, SHA-256 `c6315a0f745f33ada02523a96dc52f3110dd241f1fd7a40b5cd497421501c4e2`.
- Tam uygulanmış motor kaynak arşivi **1024371110 bayt**, SHA-256 `1c5385b89ad52b362ae5dc9abcd5b4ad8411c67034ad91b37a70dcc876a957a0`. Akışla taranan **511062** girdi içinde commit makbuzu, paket manifesti, Aion/uBO ve lisanslar doğrulandı; derleme nesneleri dışarıda tutuldu.
- Özel Drive aktarımında tarayıcı iki, tam motor kaynağı on bir kayıpsız parçaya ayrıldı. Bütün parçalar Drive'dan geri okunup boyut/SHA-256 ile karşılaştırıldı. Yeniden birleştirme özeti özgün arşivle eşleşti. Kaynak ZIP/Git bundle yedeği bu büyük motor arşivinden ayrıdır ve ayrıca doğrulandı.

Native smoke, integration and process-restart tests use the real independently compiled fork. Raw reports are generated under `work/native-test-artifacts/` and `work/native-e2e-artifacts/`; browser profiles remain outside published evidence. Screenshots: [UI_PREVIEW.md](UI_PREVIEW.md).

## Test ortamının sınırları / Test environment

`remote.prefs.recommended=false`: WebDriver'ın Safe Browsing/izleyici koruması gibi hizmetleri kapatan toplu test tercihleri uygulanmaz. Önceki 21/33 senaryoluk koşular bu ayrımı içermiyordu; ürün güvenliğinin kanıtı olarak kullanılmamalıdır. Güncel native koşular etkin güvenlik tercihlerini ayrıca doğrular. `dom.file.createInChild=true`, yalnızca Marionette'in yerel dosya seçme testleri için ayrı otomasyon profillerinde açılır; ürün varsayılanı olarak dağıtılmaz. TLS doğrulaması veya tarayıcı süreç kum havuzu kapatılmadı.

Recommended automation preferences are opted out because they disable security services. Only Marionette's file-input capability is enabled in isolated test profiles. Neither TLS verification nor process isolation is disabled. The approved outer execution path is needed because the nested command sandbox cannot start Firefox children.

Testler yerel/sentetik içerikle çalışır. Görsel arama URL'si çevrimdışı açılır; gerçek görsel bir sağlayıcıya gönderilmez. Safe Browsing ve hesap tercihinin açık olması hizmetin gerçek ağda çalıştığını kanıtlamaz. Ortamda bazı Mozilla ağ çağrıları başarısız olmuştur; bağımsız ürün hizmet erişimi ayrıca doğrulanmalıdır.

## Açık işler / Remaining verification

İmzalı uygulama içi güncelleme ve MAR üzerinden veri koruma; macOS/ARM/mobil paketler; yeni Aion metinlerinin diğer dillere çevirisi; gerçek Mozilla hesabı/Sync; Safe Browsing/CDM hizmet erişimi; canlı YouTube/Netflix kalite davranışı; dış HTTPS çeviri hizmetiyle uçtan uca işlem; bütün iframe oynatıcıları; ekran okuyucuyla insan testi; bağımsız güvenlik/ağ incelemesi. Eksik özellikler [FEATURES.md](FEATURES.md) içinde saklanır.

Signed upgrades, other platforms, complete locales, actual account/service access, live streaming adapters, external translation, all-frame support, human accessibility review and independent security review remain pending. Passing tests does not certify a browser as malware-proof.

Actions sonuçlarını ilgili commit'in çalıştırmalarından kontrol et. Workflow dosyasının bulunması, başarıyla tamamlandığı anlamına gelmez.

## 0.4 tam yerel oyun · 2026-11-11

Küçük bağımsız runner yerine Aion Endless Run 0.12.0 tam Godot web çıktısı paketlendi. Son production build `7967f676d171a832`, Git kaynağı `5e74cd0bb0dd133ca14ed96712bb03c4cd9a0678`; Vercel production deployment metadatası bu Git commit'ini doğruladı. Önceki gözlenen build ile son build arasındaki Git değişiklikleri yalnızca belgeler/kanıtlar ve ek doğrulama testidir; oyun kodu/çizimleri değişmemiştir. Yine de son production PCK/WASM/JS dosyaları yeniden alındı ve son pakette 11 senaryo tekrar oynandı.

Yerel gerçek153.7/0.4 tarayıcıda, normal güvenlik ve grafik ayarlarıyla 11 tam oyun ve9 yeni sekme senaryosu geçti: çevrimdışı ilk açılış, tam production sürüm/build, ayrı non-system principal/üst belgeye erişim engeli/boş tarayıcı veri izinleri, dört gerçek karakter düğmesi, Boşluk zıplama, Esc duraklama, kurt eğilme hareketi, gerçek ayarlarda dil geçişi, çevrimdışı animasyonlu çarpışma sonucu, IndexedDB kaydı, tam ekran ve gerçek süreç yeniden başlatması. Yeni sekme testleri Gizle düğmesinin yokluğunu, Görünümden kapatma/geri getirmeyi, dar pencereyi ve gerçek geçici konteyner temizliğini denetledi. Oyun state'i test JavaScript'iyle değiştirilmedi. Linux headless WebGL2 desteklemediği için normal Firefox, yerel sanal X ekranında çalıştırıldı; sandbox/TLS/WebGL engelleme tercihleri kapatılmadı.

27 JavaScript ve52 Python kaynak/güvenlik kontrolü geçti. Yeni arşiv kontrolleri hash uyumsuzluğu, farklı çalıştırılabilir byte'lar, path traversal, simge bağlantısı, yinelenen üyeler ve beklenmeyen CSP değişikliklerini reddeder. Aynı gün önce karşılaşılan Windows allowlist yol biçimi farkı `as_posix()` ile düzeltildi.

Paketli oyun bileşeni [başarılı yayımlama](https://github.com/kaansavukduran/fire-axolotl/actions/runs/42929353047) ile sabit GitHub arşivine alındı. Açık indirme bağlantısından84763969 byte'ın tamamı tekrar okunarak SHA-256 `497812edb536f80cf2ba47bfc52c8cad616534770e4528e761b6b056b7e68ba1` doğrulandı. Her arşiv üyesi ayrıca PIN.json'daki kendi boyut/hash kaydıyla denetlenir. Oyun tarayıcı çalışma sırasında Vercel'e bağlanmaz.

Windows/Linux kurulum paketi doğrulamaları bu yerel sonuçlardan ayrıdır; yayın sonuçları aşağıdadır. Tüm seviyeler, gerçek hesaplar veya her grafik kartı sınanmış değildir.

Windows'taki ilk tam oyun denemesi (42929904143) normal grafik varsayılanlarında `AllowWebgl2:false` ile durdu; bu sonuç geçer oyun testi sayılmadı. Hosted sanal kartın kısıtını ayırmak için yalnızca silinebilir CI profilinde Microsoft CPU WARP seçen ayrı test eklendi. `webgl.angle.force-warp` ve yalnızca WebGL2 feature-status tercihi bu profile aittir; ürün tercih dosyası değiştirilmedi. Test gerçek renderer adının yazılım/Microsoft çizicisi olduğunu da doğrular. Windows fiziksel GPU/varsayılan sürücü uyumluluğu bu fixture ile doğrulanmış sayılmaz.

Ayrı [Windows native oyun denemesi](https://github.com/kaansavukduran/fire-axolotl/actions/runs/42932119312) 11 senaryoyu başarıyla tamamladı. Gerçek WebGL2 renderer `ANGLE (Microsoft, Microsoft Basic Render Driver Direct3D11 vs_5_0 ps_5_0), or similar` olarak raporlandı; test profili CPU-only WARP kullanıyordu. Bu deneme korunmuş native motor + yeni kaynak katmanıdır; Setup kurulum/yükseltme akışının yerine sayılmaz.

Windows kurulu oyun, dil ve yeni sekme kontrolleri 42932124036 akışında geçti. Ardından eklediğimiz fazla katı build etiketi kontrolü, web yükleyicisi güncellendiği için yayını durdurdu. Bu sonuç yayın başarısı sayılmadı. Git karşılaştırması `03fd1f4a400345847da7b0b471272ec75602a62a` değişikliğinin yalnızca web boot/update/worker, belgeler ve testlerden oluştuğunu; scripts/scenes/assets/project/export girdilerinin değişmediğini gösterdi. Yerel oyun kendi yükleyicisini kullandığı için denetim bu kaynak eşitliğini açıkça kaydedecek şekilde düzeltildi. Sürüm, oyun kodu/görselleri, bilinmeyen dosya, runtime kaynağının docs içine taşınması, eksik/truncated/diverged karşılaştırma hâlâ yayını durdurur. PCK byte'larının farklı olması gizlenmez; dağıtılan pin `7967f676d171a832` olarak kalır. Erken kaynak denetimi paketlemeden önce de çalışır.

Web-host değişikliği kabul edilmeden önce güncel build.json içindeki motor JavaScript/WASM, audio-worklet ve splash/icon dosyalarının SHA-256 ve boyutlarının paketli pinlerle aynı olduğu da denetlenir. Motor değişikliği veya doğrulanamayan metadata yeni snapshot gerektirir. `tests/` ya da `docs/` altına eklenen çalıştırılabilir Godot girdileri (.gd/.tscn vb.) non-runtime sayılmaz. Bu ek fail-closed kontroller kaynak testlerinde kapsanır.

### Yayımlanmış 0.4 paketleri

[Windows Setup yayını ve tüm kurulum kontrolleri](https://github.com/kaansavukduran/fire-axolotl/actions/runs/42934962799), paketleme commit `d6df3f71d9c0abe44f816d3e9a4c02d9b1a5a903`. [Linux AppImage/.deb yayını](https://github.com/kaansavukduran/fire-axolotl/actions/runs/42929510589), paketleme commit `45f82937e84e2de7ecebc51ae18b1cf35ca249d4`. Her iki kurulu pakette 88 native senaryo, gerçek EN→TR çıkarım ve model yüklendikten sonra internet kapalıyken yeni metin çevirisi, ağ canary/varsayılan telemetri örneklemesi geçti. Windows oyun senaryoları yukarıdaki açık CPU WARP fixture sınırına tabidir.

Windows'ta gerçek önceki0.3.1 Setup →0.4.0 Setup yükseltmesi sentetik NSS parola, yer imi, konteyner, kelime, PNG karakter, font/dil/sekme, eski rekor ve özel araç çubuğu düzenini korudu. Aynı kurulum dizini kullanıldı ve varsayılan tarayıcı seçimi korundu. Authenticode ve imzalı otomatik güncelleme hâlâ yoktur.

Windows Setup SHA-256: `c53cc4ee2f28cf2489f2b854c7fb6554e333c01fcc31672472ee2e080037c048`. Windows ve Linux yayınlarındaki her değişen açık dosya tamamen tekrar okunarak SHA-256/boyut doğrulandı. Değişmeyen büyük motor kaynağı gibi dosyalar yalnızca daha önce tam okunmuş aynı SHA/boyut kanıtıyla eşlendi. SHA256SUMS, yayın asset listesi ve release-manifest bağları karşılaştırıldı; kaynak ZIP CRC kontrolü geçti. Ham kanıtlar [evidence-v04](evidence-v04) içindedir.

Yayın etiketi doğrulanmış kaynak commit'ine sabitlendi. Test işi başarılı kaldı; GitHub entegrasyonunun taslak oluşturma403 hatası yetkili hesapla aynı commit için boş taslak oluşturularak çözüldü. Sadece yayın işi tekrarlandı; test edilmiş ikili dosyalar değiştirilmedi ve eski yayınların üzerine yazılmadı.
