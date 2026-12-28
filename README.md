# Fire Axolotl

## İndir

| Cihaz | Kurulum dosyası | Sürüm |
| --- | --- | --- |
| Android telefon | **[APK indir](https://github.com/kaansavukduran/fire-axolotl/releases/download/v0.6.0-android-preview.1/Fire-Axolotl-0.6.0-preview.1-Android.apk)** · 170 MiB | 0.6.0 önizleme · Android 8 ve üzeri, ARM64 veya ARMv7 |
| Windows 64 bit | [Setup.exe indir](https://github.com/kaansavukduran/fire-axolotl/releases/download/v0.4.0-dev.20261111-windows/fire-axolotl-0.4.0-dev.20261111.1-windows-x86_64-Setup.exe) | 0.4 · Eski sürüm |
| Linux 64 bit | [Ubuntu / Debian .deb indir](https://github.com/kaansavukduran/fire-axolotl/releases/download/v0.4.0-dev.20261111-linux/fire-axolotl-0.4.0-dev.20261111.1-linux-amd64.deb) · [AppImage indir](https://github.com/kaansavukduran/fire-axolotl/releases/download/v0.4.0-dev.20261111-linux/fire-axolotl-0.4.0-dev.20261111.1-linux-x86_64.AppImage) | 0.4 · Eski sürüm |

**Telefonda** APK'yı indir, İndirilenler'den aç ve **Yükle → Aç** adımlarını izle. Android izin isterse yalnızca indirdiğin uygulamaya bu kaynaktan yükleme izni ver. Kurulumdan sonra izni kapatabilirsin.

**Bilgisayarda** 0.4 paketleri eski motoru kullanır ve 0.6'daki değişiklikleri içermez. Günlük kullanım için önerilmez.

[Tüm sürümler](https://github.com/kaansavukduran/fire-axolotl/releases) · [Android kurulumu ve sekme aktarımı](docs/ANDROID.md) · [Bilgisayarda kurulum ve aktarım](docs/QUICK_START.md)

## Android 0.6.0

GeckoView tabanlı Android önizlemesi açık sekmeleri ve yer imlerini cihazda saklar. uBlock Origin ve Search by Image kurulu gelir. Global Speed'i **☰ → Eklentiler** bölümünden yükleyebilirsin. Temporary Containers ve Multi-Account Containers yalnızca masaüstü sürümünde bulunur.

## Masaüstü 0.6.0 · Firefox ESR 153.9.0esr

<img src="branding/icon-256.png" width="112" height="112" alt="Fire Axolotl">

Fire Axolotl bağımsız bir tarayıcıdır. Mozilla ile resmî bir bağı yoktur. Aşağıdaki özellikler masaüstü kaynak sürümüne aittir.

[Kurulum ve aktarım kılavuzu](docs/QUICK_START.md) · [Eklentiler ve sürümleri](docs/ADDONS.md) · [Derleme](docs/BUILD.md)

- **Yeni profil** koyu renk geçişli üst çubuk, yatay sekmeler, ayrı arama alanı, ekran görüntüsü ve yakınlaştırma düğmeleriyle açılır. Sayfa yakınlaştırması değişmez. Mevcut profilde **Ayarlar → Görünüm → Önerilen üst düzeni uygula** seçeneğini kullanabilirsin.
- **Eklentiler** arasında uBlock Origin, Temporary Containers, Firefox Multi-Account Containers ve Search by Image pakete dahildir. Global Speed ilk çevrimiçi açılışta Mozilla Add-ons üzerinden otomatik kurulur. Eski Fire Axolotl / Aion eklentisi çıkarıldı. Bağımsız yeni sekme oyunu, dil seçenekleri, yazı tipleri ve tarayıcı ayarları korundu.
- **Ayarlar → Görünüm → Sekmeleri ve yer imlerini aktar** bölümünde Chrome veya Firefox profilini seç. Son kaydedilen pencereleri ve yer imi klasörlerini önizle. Açık tarayıcıdan güncel kopya almak için [isteğe bağlı dışa aktarma aracı](tools/session-export) kullanılabilir. Çerezler ve parolalar taşınmaz.
- Yerel yapay zekâ motorları ve cihazda çeviri çıkarıldı. Firefox'un güvenlik, eklenti imzası denetimi ve isteğe bağlı Sync özellikleri korunur.

**English** · Independent Firefox ESR desktop source build. See [Quick start](docs/QUICK_START.md) for profile selection, preview and live session export. Four extensions ship locally. Global Speed installs automatically from Mozilla Add-ons on the first online launch. The old companion and local inference backends are removed. Historical 0.4 downloads still use the older engine.

## Geliştirici kontrolleri

```sh
npm run check
npm test
npm run package
```

Son komut beş imzalı eklenti paketini indirip kimliklerini, sürümlerini ve SHA-256 özetlerini doğrular. Tarayıcı derlemesi aşağıdaki adımlarla yapılır.

## Firefox kaynağından derleme / Build from Firefox source

[Derleme ve platform durumu / Build and platform status](docs/BUILD.md) dosyasını izle. İndirilen kaynak doğrulanır, ardından yerel ayarlar, oyun ve doğrulanmış bileşenler `omni.ja` içindeki Firefox yerleşik modül sistemine eklenir. Eklenti imza doğrulaması kapatılmaz.

```sh
python3 scripts/fetch_source.py
python3 scripts/prepare_source.py work/upstream/firefox-153.9.0
cd work/upstream/firefox-153.9.0
./mach bootstrap --application-choice browser --no-system-changes
./mach build
./mach run
./mach package
```

Kaynak ve kurulum dosyası aynı şey değildir. İmzalı güncelleyici, Windows/macOS/Android/iPhone paketleri ve iki gerçek sürümle güncelleme testi tamamlanmadan kararlı sürüm yayımlanmayacak. / Source preparation is not a browser binary. Stable releases require signed updates, platform installers and a real two-version upgrade test.

## Güvenlik, gizlilik ve lisanslar / Security, privacy and licenses

- [Güvenlik modeli / Security model](SECURITY.md)
- [Veri akışları / Data flows](PRIVACY.md)
- [Lisanslar ve marka sınırları / Licensing and branding](docs/LICENSING.md)
- [Üçüncü taraf bildirimleri / Third-party notices](THIRD_PARTY_NOTICES.md)
- [Son doğrulanan devir noktası / Handoff](FORGE.md)
- [Doğrulama sonuçları ve sınırlar / Validation results and limits](docs/VALIDATION.md)

Yeni kaynak kodu MPL-2.0 lisanslıdır. Üçüncü taraf bileşenlerin lisansları korunur. Projenin ücretsiz dağıtılması, açık kaynak lisanslarının izin verdiği ticari kullanımı yasaklamaz. Tarayıcıya “virüs bulaşmaz” veya “hiç veri göndermez” garantisi verilmez.

New source code is under MPL-2.0. Third-party components retain their licenses. Free distribution does not prohibit commercial uses permitted by open-source licenses. No claim of absolute malware protection or zero network communication is made.
