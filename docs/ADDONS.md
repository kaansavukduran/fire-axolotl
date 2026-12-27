# Fire Axolotl · Masaüstü eklentileri / Desktop extensions

Yeni profilde ilk açılışta dört eklenti internet olmadan kullanılabilir. Global Speed ilk bağlantıda Mozilla Add-ons üzerinden otomatik kurulur. Çevrimdışı başladıysan bağlandıktan sonra tarayıcıyı yeniden aç. Eklentileri yönetmek için adres çubuğuna `about:addons` yaz. Global Speed'i devre dışı bırakabilirsin. Firefox'un normal kurulum ilkesi bu eklentinin kaldırılmasını sınırlar.

| Eklenti / Add-on | Sürüm | Paketleme / Delivery |
| --- | --- | --- |
| [Temporary Containers](https://addons.mozilla.org/firefox/addon/temporary-containers/) | 1.9.2 | Mozilla signed XPI, MIT, original notices in LICENSE and vendor files |
| [Firefox Multi-Account Containers](https://addons.mozilla.org/firefox/addon/multi-account-containers/) | 8.4.1 | Mozilla signed XPI, MPL 2.0 |
| [Search by Image](https://addons.mozilla.org/firefox/addon/search_by_image/) | 8.5.3 | Mozilla signed XPI, GPL 3.0 |
| [uBlock Origin](https://addons.mozilla.org/firefox/addon/ublock-origin/) | 1.78.2 | Built-in, GPL, corresponding source and original signed package included |
| [Global Speed](https://addons.mozilla.org/firefox/addon/global-speed/) | 3.4.128 | Automatic Mozilla Add-ons installation on first connected startup, all rights reserved |

The original packages keep their authors' permissions and notices. Firefox verifies distribution XPI signatures. Firefox checks the Global Speed ID and signature using its ExtensionSettings policy. The Global Speed binary is not redistributed. These are the initial versions. Firefox may update installed extensions.

See `addons.json` for the SHA-256 values, Mozilla URLs and original source revisions. The application includes the Search by Image source archive (including build scripts and lockfile), Multi-Account Containers source and its separate translation submodule in `distribution/sources`. Unpack containers-locales.tar.gz into src/_locales in the Multi-Account Containers source tree, stripping its top directory. Each source archive contains the upstream license. Refer to each project's build instructions. Mozilla signing is separate. See the uBlock Origin source archive for its own license and reproduction steps.

The five extensions have access to websites and browser data under their respective manifests. Image searches can send the selected image or its URL to the provider you choose. Container extensions can access cookies, tabs and requests. Global Speed can interact with media on pages. No previous Aion companion preferences or vocabulary are transferred to these extensions.
