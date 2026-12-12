# Spektral Nabız V5 – Zeta sohbeti ve biyometrik 3D deneyim

## Korunan mevcut sistemler
- Streamlit uygulama giriş noktası, kimlik doğrulama, Firebase kullanıcı kayıtları, mevcut ESP32/Firebase paket okuma yolu, EKG analiz algoritması, canlı grafikler, kayıt geçmişi ve sesli komut bileşeni kaldırılmadı veya yeniden yazılmadı.
- Canlı EKG için `samples`, `fs`, `seq`/`timestamp` paketi ve mevcut kullanıcıya özel Firebase yolu aynen korundu.

## Eklenenler
- Sol navigasyonda ayrı **Zeta Sohbet** alanı.
- Otomatik araştırma kararı ve Brave/Tavily arama adaptörleri; manuel araştırma checkbox'ı yok.
- Anthropic Messages API için SSE streaming; API anahtarı/kota/ağ hatalarında Türkçe fallback.
- Analiz oturumundan Zeta'ya yalnızca türetilmiş metrikleri taşıyan bağlam katmanı; ham EKG ve kimlik bilgileri aktarılmaz.
- 360° GLB anatomik görüntüleyici; otomatik dönüş, zoom/pinch, dış anatomi/iç kesit/yüksek detay seçenekleri, spektral dalgalar, ölçüm HUD'u ve ilk açılış intro animasyonu.
- Türkçe fizyolojik durum küreleri; mevcut motorun duyguyu doğrudan sınıflandırmadığı açıkça yazılır.
- Metalik sohbet kartları, lacivert kullanıcı mesajı, sinematik geçişler, mobil düzen ve reduced-motion desteği.

## Model varlıkları
- Mint Anatomical Human Heart: CC0 1.0, 18.534 üçgen.
- Mint Heart Cross Section Model: CC0 1.0, 19.710 üçgen.
- Grab3D Human Heart High Detail: sayfada CC0, 800.000 üçgen / 4K.
- Kaynak sayfalar ve model klasörüne kopyalama talimatı `heart_component/assets/models/README.md` içindedir. Ağ erişimi varsa CDN yedeği kullanılır. Gerçek kılcal damar ağı ve ayrılabilir anatomik katmanlar kaynak modellerde garanti edilmez.

## Yapılandırma
- Serbest sohbet için `ANTHROPIC_API_KEY` gerekir.
- Otomatik web araştırması için `BRAVE_SEARCH_API_KEY` veya `TAVILY_API_KEY` gerekir.
- Yeni ayarların örneği `.streamlit/secrets.toml.example` dosyasındadır.

## Test sınırları
- Streamlit/Plotly olmayan ortamda mevcut Python smoke, NLU, EKG, auth ve güvenlik testlerine ek olarak yeni araştırma, veri minimizasyonu, emotion label ve kalp bileşeni kontrolleri eklenmiştir.
- Gerçek Streamlit tarayıcı görünümü, API anahtarıyla Anthropic/Brave canlı çağrısı ve fiziksel ESP32/AD8232 ölçümü bu ortamda gerçekleştirilemedi.
