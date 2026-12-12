# Spektral Nabız V5.1 — Zeta bağlamı ve duygu sınıflandırma raporu

## Değiştirilen dosyalar
- `zeta_context.py`: `build_analysis_context()` ile standart bağlam; zaman, kaynak, BPM, HRV, kalite/ritim notu, öneri/frekans ve duygu sonucu. `build_session_context()` güvenli, özet metin üretir. Ham sinyal ve UID metne dahil edilmez.
- `zeta_chat.py`: her kullanıcı sorusundan önce aktif analiz bağlamı hazırlanıp yanıt servisine verilir; eski anahtar kelime filtresi sohbet kararından çıkarıldı.
- `zeta_chat_service.py`: API anahtarı yoksa aktif geçerli EKG özeti için ölçülü yerel fallback yanıtı; ölçüm yoksa veri uydurmayan yanıt.
- `file_analysis.py`: dosya analizinin ardından sınıflandırma yapılır, `zeta_active_analysis` ve `zeta_analysis_context` güncellenir.
- `sections/analysis.py`: canlı/test analizinde aynı bağlam ve sınıflandırıcı kullanılır; duygu görseli sınıflandırıcı sonucunu gösterir.
- `emotion_visuals.py`: model sınıfı ile fizyolojik kural eğilimini ayırır.
- `tests/run_all.sh`, `README.md`.

## Yeni dosyalar
- `emotion_classifier.py`: varsa `models/emotion_classifier.joblib` yükler; hata/yoklukta fizyolojik kural yedeğine döner.
- `train_emotion_model.py`: gerçek öznel duygu etiketli CSV'den altı sınıflı scikit-learn RandomForest pipeline eğitir.
- `requirements-ml.txt`: isteğe bağlı ML bağımlılıkları.
- `models/README.md`, `models/emotion_training_template.csv`.
- `tests/test_emotion_classifier.py`.

## Modelin gerçek durumu
Bu teslimatta eğitilmiş `.joblib` modeli ve gerçek etiketli eğitim verisi yoktur. Bu nedenle eğitilmiş model aktif değildir. Mevcut sınıflandırıcı, model dosyası bulunduğunda otomatik yükler; aksi durumda yalnızca mevcut `recommendations.py` anahtarlarından sınırlı fizyolojik eğilim eşleştirmesi yapar. Fallback `Mutlu` veya `Üzgün` üretmez ve güven yüzdesi vermez. Eğitilmiş model olasılık döndürürse bu değer kalibre edilmemiş sınıf olasılığı olarak etiketlenir.

## Eğitim
1. Katılımcının aynı zaman aralığında kendi bildirdiği duygu etiketleriyle veri hazırlayın. Sentetik EKG veya mevcut kural motorunun etiketleri gerçek duygu etiketi yerine kullanılmamalıdır.
2. CSV sütunları: `bpm,sdnn_ms,rmssd_ms,duration_s,recommended_hz,emotion`.
3. Altı Türkçe etiketin tamamı bulunmalı; her sınıfta en az dört örnek gerekir. Bilimsel sonuç için bu asgari sınır yeterli değildir; daha büyük, dengeli ve katılımcı bazında ayrılmış veri önerilir.
4. `pip install -r requirements-ml.txt`
5. `python train_emotion_model.py --input emotion_labeled.csv`
6. Model `models/emotion_classifier.joblib` konumuna kaydedilir ve sonraki uygulama çalıştırmasında otomatik yüklenir.

## Gerçek veri / sınırlamalar
- Gerçek BPM, SDNN, RMSSD ve kalite bilgisi mevcut EKG işlemcisinden gelir; HRV geçerliliği mevcut kalite koşullarına bağlıdır.
- `recommended_hz`, mevcut öneri motorunun deneysel önerisidir. Projede bağımsız FFT/PSD veya EKG spektral bant analizi bulunmadığından ölçülmüş frekans bandı olarak sunulmaz.
- Zeta bağlamına yalnızca özet metrikler aktarılır; ham örnekler, Firebase token'ı ve UID sohbet sağlayıcısına gönderilmez.
- Zeta sohbeti her yanıt öncesi aktif analiz özetini bağlama ekler. Ancak aktif analiz `st.session_state` içindedir; geçmiş Firebase kayıtlarının tümü otomatik taranıp modele eklenmez.
- Dosya analiz sonuçları bu değişiklikte Firebase'e kalıcı kaydedilmedi; dosya analizi oturum bağlamını günceller.
- Bu bir araştırma prototipidir, tıbbi tanı/duygu tanısı değildir.

## Testler
`bash tests/run_all.sh` başarıyla tamamlandı: mevcut NLU, auth, güvenlik, ECG, araştırma, Zeta bağlamı, duygu görselleştirme, yeni sınıflandırıcı ve uygulama smoke testleri geçti. Eğitim hattı gerçek veri ve `requirements-ml.txt` bağımlılıkları sağlanmadığı için gerçek model eğitimi olarak çalıştırılmadı.
