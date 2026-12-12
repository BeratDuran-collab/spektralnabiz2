"""Gerçek öznel duygu etiketleriyle altı sınıflı model eğitimi.

CSV zorunlu sütunları: bpm, sdnn_ms, rmssd_ms, duration_s, recommended_hz, emotion.
emotion değerleri emotion_classifier.LABELS içindeki Türkçe etiketlerden biri olmalıdır.
Sentetik/demo EKG veya fizyolojik kural çıktıları duygu etiketi yerine kullanılmamalıdır.
"""
from __future__ import annotations

import argparse
from pathlib import Path
from typing import Sequence

import pandas as pd

FEATURES = ["bpm", "sdnn_ms", "rmssd_ms", "duration_s", "recommended_hz"]
LABELS = ["Heyecanlı", "Sakin", "Mutlu", "Üzgün", "Stresli", "Nötr"]


def train(input_csv: str, output_path: str) -> dict:
    """Etiketli CSV'den scikit-learn pipeline eğitir ve joblib paketi kaydeder."""
    from sklearn.impute import SimpleImputer
    from sklearn.pipeline import Pipeline
    from sklearn.preprocessing import StandardScaler
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.model_selection import train_test_split
    from sklearn.metrics import classification_report
    import joblib

    frame = pd.read_csv(input_csv)
    required = FEATURES + ["emotion"]
    missing = [column for column in required if column not in frame.columns]
    if missing:
        raise ValueError(f"Eğitim CSV'sinde eksik sütunlar: {', '.join(missing)}")
    frame = frame[required].dropna(subset=["emotion"])
    frame["emotion"] = frame["emotion"].astype(str).str.strip()
    unknown = sorted(set(frame["emotion"]) - set(LABELS))
    if unknown:
        raise ValueError(f"Geçersiz duygu etiketleri: {unknown}")
    counts = frame["emotion"].value_counts()
    missing_labels = sorted(set(LABELS) - set(counts.index))
    if missing_labels:
        raise ValueError("Altı sınıflı model için eksik gerçek duygu etiketleri var: " + ", ".join(missing_labels))
    if counts.min() < 4:
        raise ValueError("Her duygu sınıfı için en az dört gerçek, öznel olarak etiketlenmiş örnek gerekir; daha fazlası tercih edilir.")
    X, y = frame[FEATURES], frame["emotion"]
    stratify = y if counts.min() >= 2 else None
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=stratify
    )
    pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median", keep_empty_features=True)),
        ("scale", StandardScaler()),
        ("classifier", RandomForestClassifier(n_estimators=300, class_weight="balanced",
                                               random_state=42, min_samples_leaf=2)),
    ])
    pipeline.fit(X_train, y_train)
    report = classification_report(y_test, pipeline.predict(X_test), zero_division=0)
    target = Path(output_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump({"model": pipeline, "features": FEATURES, "labels": LABELS,
                 "training_rows": int(len(frame)), "warning": "Araştırma prototipidir; klinik tanı modeli değildir."}, target)
    return {"path": str(target), "rows": len(frame), "report": report}


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="Gerçek etiketli CSV")
    parser.add_argument("--output", default="models/emotion_classifier.joblib")
    args = parser.parse_args(argv)
    result = train(args.input, args.output)
    print(f"Model kaydedildi: {result['path']} ({result['rows']} kayıt)")
    print(result["report"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
