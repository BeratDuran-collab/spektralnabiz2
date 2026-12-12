# Duygu modeli

`emotion_classifier.joblib` dosyası bu klasöre `train_emotion_model.py` ile üretilir.
Bu ZIP'e eğitilmiş model dahil değildir; mevcut kaynakta eğitim veri seti bulunmadı.

Eğitim verisi `bpm,sdnn_ms,rmssd_ms,duration_s,recommended_hz,emotion` sütunlarını içermelidir.
`emotion` yalnızca katılımcının aynı zaman aralığında kendi bildirdiği Türkçe sınıf olmalıdır:
Heyecanlı, Sakin, Mutlu, Üzgün, Stresli, Nötr.

Sentetik sinyale veya `recommendations.py` çıktısına bakarak duygu etiketi atamayın.
Bunlar bağımsız doğrulama verisi değildir. Her sınıfta en az dört örnek zorunludur;
bilimsel değerlendirme için çok daha büyük, dengeli ve katılımcı bazında ayrılmış veri gerekir.
