# Spektral Nabız — TÜBİTAK 2204-A (Streamlit)

ESP32 + EKG + OLED → Firebase → Streamlit sitesi → BPM/HRV analizi → frekans ve günlük yaşam önerisi. Sesli asistan: **Zeta**.

## Dosyalar
| Dosya | Görev |
|---|---|
| `app.py` | Giriş noktası: doğrulama, Zeta, gezinme |
| `layout.py`, `sections/` | Banner, sol panel, altbilgi; Analiz / Raporlar / bilgi sayfaları |
| `team.py` | Ekip, görev tanımları, Atatürk sözü |
| `zeta_nlu.py` | Zeta'nın komut anlama motoru (fiil × nesne çözümleme, yazım hatası toleransı) |
| `zeta_assistant.py` | Komut yürütme, onay akışı, sesli yanıt (ElevenLabs → tarayıcı sesi yedeği), isteğe bağlı LLM yedeği |
| `zeta_component/index.html` | Mikrofon, alkış algılama, sürekli dinleme, animasyonlu panel |
| `zeta_chat.py`, `zeta_chat_service.py` | Ayrı Zeta Sohbet ekranı, akışlı yanıt, otomatik araştırma ve güvenli fallback |
| `zeta_research.py`, `zeta_context.py` | Niyete göre kaynak taraması ve yalnızca özetlenmiş EKG oturum bağlamı |
| `heart_viz.py`, `heart_component/` | Harici GLB indirmesi gerektirmeyen, sürükleyerek döndürülen prosedürel 3D kalp sahnesi ve biyometrik HUD |
| `emotion_visuals.py` | Türkçe fizyolojik durum küreleri ve model çıktısı sınırlarının gösterimi |
| `zeta_player/index.html` | Rerun sırasında kesilmeyen kalıcı Zeta ses oynatıcısı |
| `sections/admin.py` | Yalnızca allowlist'teki geliştiricilere açık panel |
| `recommendations.py` | EKG sonucundan durum, frekans ve günlük yaşam önerisi |
| `content.py` | Bilimsel metinler, frekans rehberi, Zeta sunum metinleri |
| `ecg_processing.py` | Taban çizgisi giderme, R tepesi, BPM/SDNN/RMSSD |
| `auth.py`, `mailer.py` | Firebase e-posta/şifre girişi, e-posta doğrulama, Gmail SMTP |
| `record_manager.py`, `database.py`, `ui_state.py` | Kayıtlar, Firebase, kalıcı arayüz ayarları |
| `tests/` | `bash tests/run_all.sh` |

## Kurulum
Python 3.10 veya üzeri gerekir. Gizli ayarlar önce Streamlit Secrets içinden, yoksa aynı isimli ortam değişkenlerinden okunur.
1. `pip install -r requirements.txt`
2. `.streamlit/secrets.toml.example` → Streamlit Cloud *Settings → Secrets* alanına gerçek değerlerle yapıştırın. `AUTH_SIGNING_SECRET` için uzun ve rastgele bir değer belirleyin.
3. Firebase Authentication içinde **E-posta/Şifre** yöntemini etkinleştirin; *Authorized domains* listesine `uygulamaniz.streamlit.app` ekleyin. Google OAuth bu sürümde kapalıdır.
4. Dağıtımdan sonra uygulamayı **Reboot** edin.

## Giriş yöntemi
Kullanıcı, hesap oluşturma ve yönetici girişi yalnızca e-posta/şifre ile çalışır. Google OAuth kodu ve geri dönüş adresi bu sürümden kaldırılmıştır. Firebase Authentication içinde E-posta/Şifre yöntemini etkinleştirin.

## Üç geliştirici için Admin girişi
1. Üç geliştirici için Firebase Authentication'da ayrı hesap oluşturun ve e-posta adreslerini doğrulayın. E-posta/şifre yöntemiyle hesap oluşturup e-posta adresini doğrulayın.
2. Streamlit Cloud → Settings → Secrets bölümündeki `ADMIN_EMAILS` listesine bu üç hesabın e-posta adresini ekleyin.
3. Uygulamada yalnızca **Admin** adlı sekmeyi kullanın. E-posta/şifre girişi Firebase Authentication ile doğrulanır. Şifre, her geliştiricinin kendi Firebase hesabı şifresidir; uygulama parolayı saklamaz ve ayrıca ortak bir admin şifresi yoktur. Admin yetkisi yalnızca doğrulanmış ve allowlist içinde bulunan e-posta hesabına verilir.
4. Admin hesabı sol menüde **Geliştirici Paneli** sayfasını görür. Sayfa ayrıca sunucu tarafında rol kontrolü yapar. Secrets içindeki admin e-posta listesinden çıkarılan hesap, sonraki uygulama çalıştırmasında admin yetkisini kaybeder.

`ADMIN_EMAILS` örneği:
```toml
ADMIN_EMAILS = [
  "berat@example.com",
  "cagdas@example.com",
  "ecrin@example.com",
]
```

## E-posta doğrulama ve Gmail
- **Gmail yapılandırılmışsa** (`SMTP_USER`, `SMTP_APP_PASSWORD`): hesap açılınca adrese **kendi Gmail hesabınızdan** (gönderen: *Spektral Nabız <hesabınız@gmail.com>*) 6 haneli doğrulama kodu gider; kod siteye girilir. Doğrulama sunucu sırrıyla imzalanarak kaydedilir, istemci sahte üretemez. Doğrulanmadan siteye girilemez.
- **Gmail yapılandırılmamışsa** Firebase bağlantısı kullanılır (gönderen `noreply@…firebaseapp.com` olur; bu adres Firebase'in kendi kısıtıdır, kodla değiştirilemez).
- Doğrulanmış ilk girişte Gmail'den marka uyumlu *hoş geldiniz* e-postası gider.
- **Şifre sıfırlama** e-postası yalnızca Firebase'in kendi bağlantısıyla çalışabildiği için Firebase'den gelir. Gönderen adını/konu/metni Firebase Console > Authentication > Templates > *Password reset* bölümünden (kalem simgesi) Türkçe ve resmi hâle getirin.
- Realtime Database kurallarında kullanıcı geçmişi/profili yalnızca kendi UID'sinden okunup yazılmalıdır. Eski ortak `/gruplar/{group_id}` ESP32 yolu uygulama tarafında yalnızca admin oturumlarına açıldı; Firebase Rules tarafında da yalnızca üç geliştirici UID'sini okuyacak şekilde izin verilmelidir. ESP32 yazma izinlerini herkese açmayın. Tam kural örneği ve cihaz yolu notları için `SECURITY_AUDIT.md` dosyasına bakın.
- E-posta/şifre girişinde profil fotoğrafı yoksa baş harfli metalik daire gösterilir.

## Bulut kaydı hatası (düzeltildi)
Kayıt anahtarlarından biri `/` içeriyordu (Firebase anahtarlarında `. $ # [ ] /` yasak), bu yüzden Firebase kaydı reddediyordu. Anahtar `Grup Adı` oldu ve kayıtlar yazılmadan önce yasak karakterlerden arındırılıyor. Başka bir sorun olursa ekranda artık Firebase'in gerçek hata gövdesi görünür (ör. kural reddi).

## Tema ayarı
`.streamlit/config.toml` dosyasının, `streamlit run` komutunun çalıştığı **depo kökünde** durması gerekir. Zip'teki `spektral_nabiz_final/` klasörünü olduğu gibi yüklerseniz dosyalar bir alt klasörde kalır; içindekileri depo köküne taşıyın. Gümüş renkler yine de CSS ile zorlanır.

## Zeta
- Mikrofonu etkinleştir → **iki alkış** → Zeta kapatana kadar **sürekli dinler**; komuttan sonra veya anlayamazsa alkışa dönmez. "Mikrofonu kapat" (düğme ya da sesle) → yeniden açınca iki alkış beklenir. "Alkışsız başlat" düğmesi alkış beklemeden dinletir.
- Komutlardan sonra *"Komut algılandı. …yapıyorum"*; anlaşılmazsa *"Komutu algılayamadım, lütfen tekrar söyleyiniz."*
- Konuşma algılama ve komut dinleme akışı, çalışan V2 ZIP'indeki sürekli `SpeechRecognition` döngüsüne geri alındı. Zeta yanıt verirken gelen kendi sesini komut olarak değerlendirmez; yanıt sonrasında dinlemeyi sürdürür. Chrome/Edge'in Web Speech servisi internet bağlantısı gerektirir. Mikrofon izni HTTPS üzerinden verilmiş olmalı.
- Sağ ve sol gümüş dalga çizgileri tam görünümde ve kompakt sayfa görünümünde gösterilir. Mikrofon sesi yükseldikçe ve Zeta konuşurken dalgaların genliği/parlaklığı artar.
- Ekip: *proje katılımcıları hakkında bilgi ver*, *projeyi yapanlar*, *görevlendirmeleri söyle*, *Berat Duran kimdir* (sitenin altında da yazar).
- Öneriler parça parça: *günlük yaşam önerilerini söyle*, *nefes önerisini söyle*, *frekans gerekçesini söyle*, *duygu durumumu söyle*, *BPM'imi / SDNN'imi / RMSSD'imi söyle*, *tümünü söyle*. *Bana öneri ver* yalnızca kısa özet verir.
- *Tony Stark bunu bir mağarada yapabildi* → Zeta konuşmadan `assets/audio/tony_stark.mp3` dosyasını çalar. Ses, sayfa yenilemelerinde iframe'i yeniden oluşturulmayan kalıcı bir bileşende oynatılır. Dosyayı değiştirmek için aynı adla üzerine yazın. (Kamuya açık yayında kullanım hakkını kontrol edin.)
- Örnek komutlar: *test sinyali modunu aç/aktifleştir/başlat/kapat/durdur*, *canlı akışı otomatik yenile*, *veriyi şimdi çek*, *raporlara git*, *grubun adını Ali yap*, *ölçümü bitir ve sonraki veriye geç*, *bana öneri ver*, *önerilen frekansı çal*, *kendini anlat*, *siteyi anlat*, *bana siteyi ve kendini anlatır mısın*, *veri tabanından siteye aktarılan şeyi anlat*, *hangi frekans hangi duyguya etki ediyor*, *kayıtları sil* (onay ister).
- ElevenLabs üretimi, V2'de kullanılan doğrudan `ELEVENLABS_API_KEY` / `ELEVENLABS_VOICE_ID` Secrets adlarıyla tekrar uyumlu hâle getirildi; alternatif isimler ve `[elevenlabs]` TOML bölümü de desteklenir. Cache anahtarı metin, Voice ID, model ve API anahtarı parmak izine bağlıdır.
- Ses duyulmuyorsa: Zeta panelinin altındaki **"Zeta · yazıyla komut ve ses tanılama"** bölümünde API anahtarı/Voice ID varlığı ve hata nedeni görünür. `ELEVENLABS_API_KEY` ve `ELEVENLABS_VOICE_ID` (alternatif yazımlar: `ELEVEN_LABS_API_KEY`, `ELEVEN_LABS_VOICE_ID`) değerlerini Streamlit Secrets'te tanımlayın ve uygulamayı Reboot edin. Voice ID'nin aynı ElevenLabs hesabına ait ve API ile kullanılabilir olduğundan emin olun. `401` anahtar/izin, `404` Voice ID, `402` plan/erişim, `429` kota/servis yanıtıdır. ElevenLabs başarısızsa tarayıcının Türkçe sesi yedek olarak denenir.
- `ANTHROPIC_API_KEY` tanımlarsanız kural tabanlı motorun anlamadığı cümleler güvenli bir niyet listesine eşlenir (isteğe bağlı, gerçek anahtarla ayrıca denenmelidir).

## Zeta V5 – sohbet, otomatik araştırma ve 3D BioCore

- **Zeta Sohbet** sol menüye ayrı bir görünüm olarak eklendi. Serbest yazışma, Türkçe Markdown yanıtları, sohbet temizleme, hızlı başlangıçlar ve kopyalanabilir Markdown yanıtı içerir.
- Zeta, sorunun güncellik/bilimsel/teknik araştırma gerektirip gerektirmediğini kendi değerlendirir; kullanıcıya araştırma tik kutusu veya manuel araştırma anahtarı gösterilmez. Araştırma gerekiyorsa önce Brave Search, anahtarı yoksa Tavily kullanılır. Arama API anahtarı tanımlanmamışsa durum açıkça gösterilir ve uygulama güvenli fallback ile devam eder.
- Genel sohbet için Anthropic Messages API kullanılır ve yanıtlar SSE üzerinden akıtılır. Varsayılan model `claude-haiku-4-5-20251001`; `ANTHROPIC_MODEL` ile değiştirilebilir. Sağlayıcının güncel model kimliklerini resmi belgelerinden kontrol edin.
- **Gizlilik sınırı:** Arama sağlayıcısına yalnızca kullanıcının sorusu gönderilir. Ham EKG örnekleri, Firebase token'ı, UID, ad veya e-posta sohbet/arama API'sine aktarılmaz. Kullanıcı EKG/ölçüm bağlamına ilişkin soru sorarsa Zeta'ya yalnızca özet BPM/SDNN/RMSSD, kalite ve sentetik/canlı kaynak bilgisi aktarılır. Anthropic anahtarı yapılandırılmışsa bu özetler Anthropic API'sine gönderilir; bu kurulum tamamen yerel/çevrimdışı LLM değildir.
- API anahtarı yoksa sohbet çökmez; proje tanıtımı ve sınırlı günlük yaşam fallback metinleri çalışır. Kapsamlı genel sohbet ve canlı araştırma için anahtarlar gereklidir.
- Ana Analiz ekranına Zeta BioCore 360° model görüntüleyicisi eklendi. Sürükleme, yakınlaştırma, otomatik dönüş, dış anatomi/iç kesit/yüksek detay seçimi, spektral canvas dalgaları, canlı veri HUD'u ve ilk açılış intro animasyonu bulunur. Model dosyaları yerel klasörde varsa yerelden yüklenir; yoksa kaynak CDN yedeği denenir. İnternet bağlantısı veya yerel GLB dosyaları gerekir.
- Dış anatomi ve iç kesit modelleri CC0 1.0 olarak yayımlanan Mint modelleridir. Yüksek detay seçeneği Grab3D sayfasında CC0 olarak sunulan 800k üçgen/4K modeldir. Tam kaynak ve dosya yerleştirme talimatı `heart_component/assets/models/README.md` içindedir. Bu varlıkların hiçbiri mikroskobik kılcal damar ağı ya da tüm yapıları ayrılabilir anatomik katmanlar olarak garanti etmez; ekran bu eksikleri varmış gibi etiketlemez.
- 3D kalbin BPM vurgusu sadece görsel senkronizasyondur; gerçek sistol/diyastol simülasyonu değildir. Test sinyali ayrı “SENTETİK TEST” etiketiyle gösterilir; veri yoksa BPM/Frequency `N/A` olur.
- Duygu küreleri Türkçedir. Mevcut öneri motoru doğrudan duygu sınıflandırıcısı olmadığı için görünüm “fizyolojik örüntü/uyarılma eğilimi” olarak adlandırılır; Mutlu/Üzgün sınıfları için model çıktısı bulunmadığı açıkça gösterilir.

### Yeni Zeta anahtarları
`.streamlit/secrets.toml.example` dosyasına eklendi:

```toml
ANTHROPIC_API_KEY = "sk-ant-..."
ANTHROPIC_MODEL = "claude-haiku-4-5-20251001"
BRAVE_SEARCH_API_KEY = "YOUR_BRAVE_SEARCH_API_KEY"
# Alternatif arama sağlayıcısı
TAVILY_API_KEY = "tvly-..."
```

`BRAVE_SEARCH_API_KEY` ve `TAVILY_API_KEY` seçeneklerinden biri yeterlidir. İkisi de boşsa otomatik araştırma anahtarı olmadığı belirtilir; Zeta genel bilgisi/yanıtı için Anthropic anahtarı ayrıca gerekir. Gerçek anahtarları ZIP'e veya GitHub'a koymayın.

### Çalıştırma ve test

```bash
pip install -r requirements.txt
streamlit run app.py
```

Mevcut ve eklenen otomatik kontroller:

```bash
bash tests/run_all.sh
```

Canlı ESP32/AD8232 bağlantısı bu ZIP'te donanım firmware'i bulunmadığı için fiziksel sensörle uçtan uca doğrulanamaz. Mevcut Firebase veri sözleşmesi korunmuştur: kullanıcıya ait `/users/{uid}/groups/{group_id}` altında `samples`, tercihen `fs` ve `seq`/`timestamp` içeren paket beklenir. ESP32 yazılımının bu paketi göndermesi ve Firebase Rules yetkileri ayrıca test edilmelidir.

## Güvenlik
- CORS ve XSRF koruması açık, statik dosya sunumu kapalı, kullanıcıya teknik traceback gösterimi kapalıdır. Dinamik HTML alanları kaçışlanır; gizli değerler arayüzde gösterilmez.
- Kullanıcı kayıtları `/users/{uid}/subject_records` ve profiller `/users/{uid}/profile` yolunda tutulur. Normal kullanıcı yalnızca kendi UID yolunu okur. ESP32 hâlâ eski `/gruplar/{group_id}` yoluna yazıyorsa bu canlı akış admin hesabında çalışır; normal kullanıcıların canlı veriyi görmesi için ESP32 tarafı da kullanıcı/cihaz UID’sine özel `/users/{uid}/groups/{group_id}` yoluna ve kimlik doğrulamasına geçirilmelidir. ESP32 kaynak kodu bu ZIP içinde olmadığı için donanım tarafındaki geçiş burada yapılamadı.
- Genel kullanım için ziyaretçi/istek kotası veya rate limit eklenmedi. Kimlik doğrulama kodunun hatalı deneme koruması yalnızca hesabı korumak içindir.
- Güvenlik yapılandırması, Firebase Rules örneği ve yapılması gereken depo taramaları `SECURITY_AUDIT.md` içinde. ZIP paketinde `.git` klasörü olmadığı için eski Git commit geçmişi bu teslimatta taranamadı.

## Önemli
- Zeta'nın kural tabanlı motoru ve öneri etiketleri araştırma prototipidir; tıbbi tanı değildir. Frekans eşleşmeleri deneysel hipotezdir (bkz. *Proje & Bilimsel Notlar*).
- Kaynakçayı jüriden önce orijinallerinden doğrulayın.
- Logo: yeni logoyu `assets/logo.png` ve `zeta_component/logo.png` üzerine kopyalayın.


## Zeta analiz bağlamı ve duygu sınıflandırma (V5.1)
- Dosya analizi ve canlı analiz aynı `zeta_analysis_context` oturum nesnesini üretir. `zeta_active_analysis` geriye dönük uyumluluk için korunur.
- Zeta Sohbet her yanıt öncesinde bu aktif özeti bağlama ekler; ham örnekler, Firebase token'ı ve UID modele gönderilmez.
- `emotion_classifier.py` varsa `models/emotion_classifier.joblib` modelini kullanır. Model yoksa mevcut `recommendations.py` anahtarlarından yalnızca sınırlı fizyolojik eğilim yedeği üretir. Bu yedek Mutlu/Üzgün tahmin etmez ve güven yüzdesi üretmez.
- Bu ZIP'te eğitilmiş duygu modeli veya öznel duygu etiketli eğitim verisi yoktur. Gerçek model eğitimi için `pip install -r requirements-ml.txt` ve `python train_emotion_model.py --input emotion_labeled.csv` komutlarını kullanın. CSV sütunları ve etikete ilişkin bilimsel koşullar `models/README.md` içinde açıklanmıştır.
- EKG'den spektral frekans bandı/PSD analizi mevcut değil; bağlam yalnızca öneri motorunun atadığı deneysel `recommended_hz` değerini aktarır. Bu değer ölçülmüş EKG frekans bandı değildir.


## V5.2 düzeltme notları
- Zeta sohbet avatarları geçerli emojiye sabitlendi; geçmiş kayıtları doğrulanıyor ve araştırma/yanıt hataları sohbet ekranını çökertmeden gösteriliyor.
- Google OAuth rotası ve giriş düğmesi kaldırıldı; normal ve yönetici erişimi e-posta/şifre ile sınırlı. Eski e-posta doğrulama imzaları, eski istemci sırrı mevcutsa uyumluluk için doğrulanmaya devam eder.
- Kalp sahnesi uzak GLB dosyalarına ve model indirme servislerine bağlı değil. Canvas üzerinde prosedürel, döndürülebilir 3D görselleştirme oluşturulur. Bu bir klinik anatomi modeli değildir; görsel/araştırma arayüzüdür.
- Altı duygu küresi ayrı gezegen dokusu ve ayrı renk paleti kullanır. Aktif sınıfta vurgu belirginleşir; sınıflandırıcı veri üretmediğinde duygu tahmini yapılmaz.
- Araştırma sorusu daha anlaşılır dile çekildi; kaynakça `content.py` içindeki `REFERENCES_MD` sabitinden tek başına güncellenebilir.
- Sesli komut, mevcut sürümde tarayıcının Web Speech / SpeechRecognition desteğine bağlıdır; Chrome/Edge ve mikrofon izni gerekir. Bu, PyWebView veya çevrimdışı STT uyumluluğu garantisi değildir.
