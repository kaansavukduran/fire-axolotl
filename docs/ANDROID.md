# Fire Axolotl Android

[APK indir](https://github.com/kaansavukduran/fire-axolotl/releases/download/v0.6.0-android-preview.1/Fire-Axolotl-0.6.0-preview.1-Android.apk) · [Sürüm, SHA-256 ve kaynak dosyaları](https://github.com/kaansavukduran/fire-axolotl/releases/tag/v0.6.0-android-preview.1)

Android 8 ve üzeri ARM64 ve ARMv7 cihazlar desteklenir. APK'yı telefondan indir. İndirilenler klasöründe **Fire-Axolotl-0.6.0-preview.1-Android.apk → Yükle → Aç** adımlarını izle. Android sorarsa indirdiğin uygulamaya bu kaynaktan yükleme izni ver. Kurulumdan sonra izni kapatabilirsin. Google Play dışında dağıtılan bir önizleme sürümüdür. Güncellemeler elle yüklenir.

## Kullanım

- Üst çubuktaki **+** ile yeni sekme aç. Adres yaz veya Google ile ara. Sekmeler arasında geçmek için üst satırı yana kaydır.
- Açık sayfada **☰ → Yer imi ekle** seçeneğine dokun. Yer imlerine ana ekrandan veya menüden ulaşabilirsin.
- **☰ → Eklentiler** altında uBlock Origin ve Search by Image bulunur. Global Speed için aynı menüde **Mozilla üzerinden Global Speed yükle** seçeneğini kullan. Eklenti sitelerdeki sayfa içeriğine erişebilir. Android için Mozilla tarafından listelenmeyen Temporary Containers ve Multi-Account Containers bu pakete dahil değildir.
- Masaüstündeki Chrome veya Firefox profilini [dışa aktarma kılavuzunu](QUICK_START.md) izleyerek JSON olarak kaydet. Dosyayı güvenli şekilde telefona taşı. Ana sayfadaki **Sekmeleri ve yer imlerini aktar → Dosya seç** düğmesine dokun. Sayıları kontrol et, istediğin veri türlerini işaretle ve **İçe aktar** seçeneğine dokun. Başka bir uygulamanın özel klasörlerine erişim gerekmez.

Telefon tek bir sekme listesi kullanır. Pencere grupları ve sabitleme durumu korunmaz. Klasör adları yer imi başlığına eklenir. Aynı adrese giden yer imleri bir kez kaydedilir. Tek seferde en çok 8 MiB boyutunda dosya ve toplam 300 sekme desteklenir. Yalnızca HTTP ve HTTPS adresleri alınır. Giriş bilgileri, çerezler ve form verileri taşınmaz. Düz metin aktarım dosyası kişisel adresler içerebilir. İşin bitince sil.

Açık sekmeler ve yer imleri cihazdaki uygulama alanına kaydedilir. Sitelerin kendi bağlantıları, seçtiğin arama veya görsel arama sağlayıcıları ve eklentilerin güncelleme istekleri ağ kullanır. Android önizlemesinde masaüstü oyunu ve Firefox Sync arayüzü yoktur.

## Build and verify

Use JDK 21, Gradle 9.9.4, Android SDK Platform 37.2, Build Tools 37.0.0, Python 3.11+ and a network connection for dependency resolution. From the repository root run the commands below. Sign the output using your own key for a personal build. Keep private keys outside Git.

```sh
cd android
gradle assembleRelease
apksigner sign --ks /path/to/your.keystore --out Fire-Axolotl.apk build/outputs/apk/release/FireAxolotl-release-unsigned.apk
apksigner verify --verbose --print-certs Fire-Axolotl.apk
```

The ARM release includes both ARM ABIs. The Android workflow compiles the same application for x86_64 and uses a disposable test key only on the emulator. The app targets Android API 36, minSdk 26. The release signer has SHA-256 fingerprint `c8e8b572ebbf61224c6a4d2c088e41727b1d79d3e34c447e815dcd53ed54ed5e`.

The [GeckoView 162 AAR](https://maven.mozilla.org/maven2/org/mozilla/geckoview/geckoview/162.0.20261218144139/) is pinned by SHA-256 in [android_assets.py](../scripts/android_assets.py). The script creates the app asset overlay for GeckoView, removes model workers, translation runtime and inference backends from the packaged resources and blocks their entry points. The original GeckoView source is available from [Mozilla](https://hg.mozilla.org/releases/mozilla-release/rev/b9752a64d66f3a56ba7c6ae2811da23650f41a50) under MPL 2.0. See [third-party notices](../THIRD_PARTY_NOTICES.md) and [extension source and licenses](ADDONS.md). The Android release includes corresponding sources for the two bundled extensions.
