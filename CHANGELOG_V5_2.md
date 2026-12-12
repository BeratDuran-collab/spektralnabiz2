# Spektral Nabız V5.2 — hata düzeltmeleri ve görselleştirme

## Uygulanan değişiklikler
- `zeta_chat.py`: geçerli emoji avatarları (`🧑`, `⚡`), sohbet geçmişi doğrulaması, kaynak listesi temizliği ve otomatik araştırma/yanıt akışında kontrollü hata yönetimi.
- `auth.py`: Google OAuth başlatma ve geri dönüş işleme yolları kaldırıldı; e-posta/şifre akışı korundu. Yeni `AUTH_SIGNING_SECRET` desteklenir; eski e-posta doğrulama imzaları eski imza sırrı hâlâ Secrets'te bulunuyorsa doğrulanabilir.
- `heart_viz.py`, `heart_component/index.html`: harici GLB indirmeleri, çoklu model butonları ve eksik GLB uyarıları kaldırıldı. Yerel Canvas tabanlı etkileşimli prosedürel 3D kalp sahnesi, sürükleyerek döndürme, tekerlek/iki parmakla yakınlaştırma, EKG dalga çizgileri, spektral zemin ve veri varsa ölçüm HUD'u eklendi. Değer yoksa `N/A` gösterilir.
- `emotion_visuals.py`, `styles.py`: altı duygu küresi ayrı renk ve kıtasal yüzey dokusuyla döner; etkin sınıfın çevresinde renk uyumlu vurgu olur.
- `content.py`: araştırma sorusu sadeleştirildi ve kaynakça `REFERENCES_MD` adlı bağımsız sabite ayrıldı.
- `database.py`, `app.py`, `sections/reports.py`, `file_analysis.py`, `zeta_assistant.py`: geçmiş kayıt okuma hataları görünür hâle getirildi; bulut silme başarısızsa yerel kayıtlar korunur; metin olarak okunan CSV sayı sütunları desteklenir.
- `sections/admin.py`, `.streamlit/secrets.toml.example`, `README.md`, `SECURITY_AUDIT.md`, `DEPLOYMENT_CHECKLIST.md`: e-posta-only giriş ve yeni proje davranışıyla eşitlendi.
- Anthropic varsayılan model kimliği, sağlayıcının aktif model listesinde gösterilen `claude-haiku-4-5-20251001` olarak güncellendi.
- Regresyon testleri güncellendi.

## Doğrulama
- `python -m compileall` başarılı.
- `node --check` ile kalp bileşeninin JavaScript sözdizimi kontrolü başarılı.
- `bash tests/run_all.sh` tüm test ve smoke kontrollerinde başarılı.

## Bilinen sınırlar
- Kalp, 360° etkileşimli prosedürel bir görselleştirmedir; gerçek anatomik doğruluğu onaylanmış tıbbi 3D model değildir.
- Bu paket canlı okul donanımı üzerinde test edilmedi. Mevcut ESP32/AD8232 veri akışının Firebase bağlantısı ve gerçek sensör sinyali ayrıca cihazla doğrulanmalıdır.
- Tarayıcı STT Chrome/Edge Web Speech API'sine bağlıdır; PyWebView/offline STT çözümü ayrıca entegre edilmelidir.
- Anthropic/Brave/Tavily gibi dış servisler mevcut kodun yapılandırmasına bağlı olarak çalışır; bu düzenleme onları yerel/offline modele dönüştürmez.
