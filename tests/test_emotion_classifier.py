import sys
sys.path.insert(0, ".")
from emotion_classifier import classify_emotion

valid = {
    "is_valid": True, "bpm": 72, "hrv_valid": True, "sdnn_ms": 40,
    "rmssd_ms": 42, "duration_s": 90, "recommendation_key": "calm",
    "recommended_hz": 432,
}
result = classify_emotion(valid, model_path="models/definitely_missing.joblib")
assert result["label"] == "Sakin"
assert result["method"] == "fizyolojik_kural_yedegi"
assert result["confidence"] is None

no_data = classify_emotion({"is_valid": False}, model_path="models/definitely_missing.joblib")
assert no_data["label"] is None and no_data["confidence"] is None

unsupported = classify_emotion({**valid, "recommendation_key": "unknown"},
                                model_path="models/definitely_missing.joblib")
assert unsupported["label"] is None
print("Duygu sınıflandırıcı kural yedeği / veri yok güvenliği: OK")
