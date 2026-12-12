# V5.1 — Zeta analiz bağlamı ve duygu sınıflandırma altyapısı

## Değiştirilen dosyalar
- `zeta_context.py`: standart analiz bağlamı normalizasyonu, tarih/kaynak/HRV/ritim notu/frekans/duygu alanları; ham sinyal dışarı aktarılmaz.
- `zeta_chat.py`: aktif analiz özeti artık her Zeta yanıtında modele bağlam olarak eklenir; eski anahtar kelime filtresi sohbet akışından kaldırıldı.
- `zeta_chat_service.py`: LLM anahtarı yokken de aktif EKG özeti varsa sayısal oturum özetiyle sınırlı fallback.
- `file_analysis.py`: dosya analizinde sınıflandırıcı çalıştırılır ve standart Zeta bağlamı güncellenir.
- `sections/analysis.py`: canlı/sentetik analizde aynı sınıflandırıcı ve standart bağlam kullanılır.
- `emotion_visuals.py`: sınıflandırıcı sonucunu yöntem bilgisiyle görselleştirme.
- `README.md`, `tests/run_all.sh`.

## Yeni dosyalar
- `emotion_classifier.py`: eğitilmiş model -> fizyolojik kural yedeği -> veri yok sıralaması.
- `train_emotion_model.py`: altı Türkçe sınıf için gerçek öznel etiketli CSV'den eğitim.
- `requirements-ml.txt`: isteğe bağlı scikit-learn/joblib bağımlılıkları.
- `models/README.md`, `models/emotion_training_template.csv`.
- `tests/test_emotion_classifier.py`.

## Bilimsel ve veri sınırları
- Model dosyası ve gerçek etiketli eğitim veri seti ZIP'te yoktur; eğitilmiş model olarak sunulmaz.
- Fallback, mevcut `recommendations.py` durum anahtarlarını sınırlı fizyolojik eğilim etiketlerine eşler. Mutlu/Üzgün sınıfları için tahmin üretmez.
- Kural modunda güven yüzdesi yoktur. Eğitilmiş model `predict_proba` sağlıyorsa maksimum sınıf olasılığı raporlanır.
- `recommended_hz`, öneri motorunun deneysel önerisidir; spektral EKG frekans analizi değildir.
- Zeta'ya yalnızca türetilmiş özet veriler eklenir. Ham EKG örnekleri, UID ve Firebase token'ı sohbet sağlayıcısına gönderilmez.
- Dosya analizi sonuçları hâlâ Firebase'e kalıcı kaydedilmez; bu geliştirme yalnızca aktif oturum bağlamını ve sınıflandırmayı entegre eder.
