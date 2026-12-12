# Spektral Nabız V5 — Uygulama ve Test Raporu

## Genel durum

Bu teslimat, mevcut Streamlit/Python projesinin üzerinde hazırlanmıştır. Orijinal Firebase kimlik doğrulaması, kullanıcı veri izolasyonu, EKG işleme, öneri motoru, canlı grafik ve Zeta'nın mevcut sesli komut bileşenleri korunmuştur. Yeni özellikler ayrı modüller olarak eklenmiştir. Proje React/Vite tabanına dönüştürülmemiştir.

## Değiştirilen mevcut dosyalar

- `app.py` — ayrı **Zeta Sohbet** sayfasının rotası eklendi.
- `layout.py` — mevcut sayfa adları korunarak sol navigasyona küçük Material ikonları eklendi.
- `ui_state.py` — Zeta Sohbet görünümü navigasyona eklendi.
- `styles.py` — metalik tema üzerine sayfa geçişleri, sohbet mesaj kartları, duygu küresi stilleri ve reduced-motion desteği eklendi.
- `sections/analysis.py` — mevcut EKG işleme/veri çekme zincirine dokunulmadan 3D kalp vitrini ve fizyolojik eğilim görselleştirmesi bağlandı; Zeta'ya özet oturum metrikleri kaydediliyor.
- `file_analysis.py` — dosya analizinden çıkan özet metrikler Zeta oturum bağlamına ekleniyor.
- `.streamlit/secrets.toml.example` — sohbet modeli ve otomatik araştırma anahtarları belgelendi.
- `README.md` — V5 mimarisi, kurulum, gizlilik ve donanım sınırlılıkları eklendi.
- `tests/run_all.sh` — yeni test dosyaları test akışına eklendi.
- `tests/test_zeta_context.py` — aktif analiz bağlamı ve veri minimizasyonu kontrolü eklendi.

## Eklenen dosyalar

- `zeta_chat.py` — ayrı sohbet ekranı, geçmiş, hızlı başlangıçlar, kopyalanabilir yanıt ve otomatik araştırma durumları.
- `zeta_chat_service.py` — Anthropic Messages API üzerinden yanıt akışı, Türkçe sistem yönergesi ve hata/kota fallback'i.
- `zeta_research.py` — soru niyetine göre otomatik Brave/Tavily araması ve kaynak temizleme.
- `zeta_context.py` — aktif EKG oturumundan yalnızca özet BPM/SDNN/RMSSD ve kalite bilgisini seçici aktarma.
- `emotion_visuals.py` — Türkçe fizyolojik eğilim küre kartları; doğrulanmış duygu modeli bulunmayan sınıfları pasif gösterme.
- `heart_viz.py`, `heart_component/index.html` — fare/dokunmatik kontrolü, zoom, otomatik dönüş, açılış animasyonu, spektral dalga ve veri HUD'u olan 3D model görüntüleyici.
- `heart_component/assets/models/README.md` — model dosyalarının kaynak, lisans ve yerel dosya adları.
- `tests/test_zeta_research.py`, `tests/test_emotion_visuals.py`, `tests/test_heart_component.py` — yeni modüller için kontrol testleri.
- `CHANGELOG_V5.md` — V5 değişiklik özeti.

## Veri akışı ve Zeta

Mevcut canlı veri yolu korunur: ESP32/AD8232 verisinin Firebase'e mevcut veri sözleşmesiyle yazılması, `sections/analysis.py` tarafından alınması ve `ecg_processing.py` üzerinden BPM/HRV analizi yapılması gerekir. Yeni kalp görüntüsü aynı analiz sonucunu kullanır; ikinci bir biyometrik veri merkezi veya sahte BPM üretmez.

Zeta Sohbet ayrı bir görünüm olarak eklenmiştir. Araştırma kararı otomatik verilir; arayüzde araştırma checkbox'ı veya manuel araştırma anahtarı yoktur. Araştırma sağlayıcısına yalnızca soru metni gönderilir. EKG'ye özel bir soru sorulduğunda sohbet modeline ham örnekler/UID/token yerine türetilmiş oturum özeti gönderilir. Bu özet Anthropic API'ye gidebildiğinden, Anthropic anahtarı yapılandırılmış dağıtım tamamen yerel/çevrimdışı değildir.

## 3D kalp modeli: kaynak, lisans ve eksikler

- Dış anatomi için **Mint – Anatomical Human Heart**, CC0 1.0; kaynak açıklamasında yaklaşık 18.534 üçgen.
- İç kesit için **Mint – Heart Cross Section Model**, CC0 1.0; kaynak açıklamasında yaklaşık 19.710 üçgen.
- Opsiyonel yüksek detay dış model için **Grab3D – Human Heart**, kaynak sayfasında CC0 olarak sunuluyor; yaklaşık 800.000 üçgen ve 4K doku.

GLB ikili dosyaları bu geliştirme ortamında ağa erişim olmadığı için ZIP'e gömülemedi. Görüntüleyici önce yerel dosyaları arar; bulunmazsa kaynak CDN bağlantılarını kullanır. İnternet erişimi yoksa veya CDN'ler engelliyse model görüntülenemez. Çevrimdışı kullanım için `heart_component/assets/models/README.md` içindeki üç dosya adını kullanarak GLB dosyalarını indirip belirtilen klasöre koyun.

Bu kaynaklar mikroskobik kılcal damar ağını, bütün koroner ven dallarını veya dört odacığın tümünü ayrılabilir katmanlar olarak garanti etmez. Eksik anatomik detaylar varmış gibi etiketlenmez. Kalp animasyonunda BPM yalnızca görsel parlaklık/vurgu zamanlamasını etkiler; fizyolojik sistol-diyastol simülasyonu değildir.

## Duygu küreleri

Görüntüler CSS tabanlı metalik küre efektidir; bağımsız WebGL/Three.js geometrisi değildir. Mevcut `recommendations.py` bir duygu sınıflandırıcısı değil, BPM/HRV'den deneysel fizyolojik uyarılma kategorisi üretir. Bu nedenle Heyecanlı/Sakin/Stresli/Nötr kartları mevcut kural çıktısına göre işaretlenir; Mutlu/Üzgün için doğrulanmış model çıktısı olmadığı açıkça gösterilir. Güven skoru mevcut öneri motorunun düşük/orta etiketiyle sınırlıdır.

## Gerekli ayarlar

`.streamlit/secrets.toml.example` dosyasını `.streamlit/secrets.toml` olarak kopyalayın ve mevcut Firebase/OAuth/SMTP/ElevenLabs değerlerini koruyarak kendi anahtarlarınızı girin:

- Genel sohbet: `ANTHROPIC_API_KEY`; model için `ANTHROPIC_MODEL` isteğe bağlıdır.
- Otomatik web araştırması: `BRAVE_SEARCH_API_KEY` veya `TAVILY_API_KEY`.
- Gerçek anahtarları GitHub'a veya ZIP'e eklemeyin.

## Kurulum ve çalıştırma

```bash
python -m venv .venv
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Otomatik testler:

```bash
bash tests/run_all.sh
```

Yeni Python paketi eklenmedi; `requirements.txt` mevcut bağımlılıkları korur.

## Test sonucu ve doğrulanamayan noktalar

- `bash tests/run_all.sh`: başarılı.
- `python -m py_compile *.py sections/*.py tests/*.py`: başarılı.
- 3D görüntüleyicinin JavaScript dosyası `node --check` ile kontrol edildi: başarılı.
- Uygulama smoke test'i Streamlit stub'larıyla başarılı.
- Bu çalışma ortamında Streamlit kurulu olmadığı için gerçek tarayıcıda sayfa görüntüsü, kullanıcı etkileşimi ve tam uygulama açılışı görsel olarak doğrulanamadı.
- ZIP içinde ESP32/AD8232 firmware'i ve cihaz bulunmadığından gerçek sensör → Firebase → uygulama hattı fiziksel cihazla uçtan uca test edilmedi. Mevcut Firebase veri sözleşmesi korunmuştur.
- PyWebView masaüstü kabuğu bu teslimata dahil değildir; uygulama mevcut haliyle Streamlit uygulamasıdır.
- Gerçek GLB modeller ZIP'e gömülü değildir; yerel model dosyaları kurulmalı veya internet üzerinden CDN'ye erişilmelidir.
