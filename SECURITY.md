# Güvenlik / Security

Fire Axolotl şu anda geliştirici önizlemesidir. Bağımsız kurulum, güvenli güncelleme ve güvenlik denetimi tamamlanmadan günlük kullanım için önerilmez. / Fire Axolotl is a developer preview. Independent installation, secure updating and security review must be completed before everyday use.

## Korunan sınırlar / Preserved boundaries

- Firefox kaynak motoru, işlem yalıtımı, site yalıtımı, TLS sertifika doğrulaması, izleyici koruması ve indirme korumaları temel alınır. Motor güvenlik korumalarını kapatan bir tercih eklenmez. / Preserve upstream process/site isolation, TLS verification, tracking and download protections.
- Telemetri/sponsor kapatma ilkeleri hesapları, Sync'i veya zararlı site listelerini kapatmaz. Yerel ilke dosyası gerçek Firefox üzerinde yüklenip kontrol edildi; hesap özelliğinin kullanılabilir kaldığı doğrulandı. Gerçek kullanıcı hesabıyla giriş/eşitleme henüz test edilmedi. / Privacy policy preserves account capability and security services; real account login/sync remains untested.
- Üçüncü taraf eklentilerinin ve dil paketlerinin imza doğrulaması açık kalır. [Eklenti izinleri ve dağıtım yöntemi](docs/ADDONS.md) kurulan pakete göre değişir.
- Aktarma işlemi yalnızca yerel ayarlardan, kaynak seçildikten ve önizleme onaylandıktan sonra çalışır. Oturum dosyasındaki betikler, form verileri ve güvenlik kimlikleri geri yüklenmez. Yalnızca desteklenen web adreslerinden yeni sekmeler oluşturulur. Bilinmeyen veya şifreli oturum biçimlerinde kaynak tarayıcıdan dışa aktarma gerekir.

## Sınırlar / Limits

Konteynerler bir VPN değildir. Geçici konteynerin temizlenmesi indirilen dosyaları ve geçmişi silmez. Reklam/izleyici koruması tam zararlı yazılım koruması anlamına gelmez. Sitelerin bütün video oynatıcıları ve DRM sistemleri desteklenmez. / Containers are not a VPN; temporary cleanup does not erase downloads/history. Blocking is not complete malware protection. Site players and DRM support vary.

Safe Browsing, CDM/Widevine, Sync ve diğer Mozilla/üçüncü taraf hizmetlerinin bağımsız ürün üzerindeki erişim, anahtar, lisans ve çalışma koşulları sürümden önce doğrulanmalıdır. Tercihin açık olması hizmetin sorunsuz çalıştığının kanıtı değildir. / Service access, keys, licensing and actual behavior must be verified for an independent product; enabled preferences do not prove functionality.

## Sürüm kapısı / Release gate

Geliştirme yapılandırması güncelleyiciyi kapatır; Mozilla'nın güncellemesini bağımsız ürüne yanlışlıkla kurmak çözüm değildir. Kararlı paketler; projeye ait imzalama, güncelleme hizmeti ve eski sürümden veri koruyarak yükseltme testi tamamlanmadan yayımlanmamalıdır. / Stable packages are blocked until project signing, update hosting and a data-preserving upgrade test are complete.

Gizli veri içeren güvenlik raporlarını herkese açık issue olarak paylaşmayın. Depoda özel güvenlik bildirimi etkinleştirilirse GitHub Security → Report a vulnerability yolunu kullanın. / Do not put sensitive reports in public issues. Use GitHub private vulnerability reporting if enabled for this repository.
