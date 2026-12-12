"""Duygu görselleştirmeleri; model çıktısı olmayan sınıflar özellikle pasif gösterilir."""
from __future__ import annotations

from html import escape


EMOTIONS = ["HEYECANLI", "SAKİN", "MUTLU", "ÜZGÜN", "STRESLİ", "NÖTR"]
_SUPPORTED = {
    "excited": "HEYECANLI",
    "calm": "SAKİN",
    "stress": "STRESLİ",
    "high_arousal": "STRESLİ",
    "balanced": "NÖTR",
    "low_energy": "NÖTR",
}
_EMOTION_SLUGS = {
    "SAKİN": "calm", "MUTLU": "happy", "ÜZGÜN": "sad",
    "STRESLİ": "stress", "HEYECANLI": "excited", "NÖTR": "neutral",
}


def render_emotion_visual(recommendation, emotion_result=None) -> str:
    active = _SUPPORTED.get(getattr(recommendation, "key", ""))
    predicted = (emotion_result or {}).get("label") if isinstance(emotion_result, dict) else None
    cards = []
    for name in EMOTIONS:
        is_active = name == active
        is_predicted = bool(predicted and name.casefold() == predicted.casefold())
        state = ("MODEL SINIFI" if (is_predicted and emotion_result.get("method") == "egitilmis_model")
                 else "FİZYOLOJİK EĞİLİM" if is_predicted
                 else "AKTİF EĞİLİM" if is_active
                 else ("MODEL ÇIKTISI YOK" if name in ("MUTLU", "ÜZGÜN") else "PASİF"))
        slug = _EMOTION_SLUGS.get(name, "neutral")
        cards.append(
            f'<div class="sn-emotion-item {"is-active" if (is_active or is_predicted) else ""}" data-emotion="{slug}">'
            f'<div class="sn-emotion-sphere" aria-hidden="true"><i></i><b></b></div>'
            f'<div class="sn-emotion-name">{escape(name)}</div>'
            f'<div class="sn-emotion-state">{state}</div></div>'
        )
    current = escape(predicted or getattr(recommendation, "label", "Durum belirlenemedi"))
    confidence = escape(str((emotion_result or {}).get("confidence") if (emotion_result or {}).get("confidence") is not None else "raporlanmıyor"))
    basis = escape(str((emotion_result or {}).get("method") or getattr(recommendation, "basis", "Veri yok")))
    return (
        '<section class="sn-emotion-panel">'
        '<div class="sn-emotion-head"><div><div class="sn-micro-label">BIOMETRIC STATE VISUALIZATION</div>'
        '<h3>Fizyolojik durum küreleri</h3></div>'
        f'<div class="sn-emotion-current"><span>MEVCUT KATEGORİ</span><b>{current}</b><small>Güven etiketi: {confidence} · {basis}</small></div></div>'
        f'<div class="sn-emotion-grid">{"".join(cards)}</div>'
        '<p class="sn-emotion-note">Bu çıktı duygu tanısı değildir. Kural yedeği yalnızca fizyolojik örüntü gösterir; Mutlu/Üzgün ancak gerçek öznel duygu etiketleriyle eğitilmiş model varsa tahmin edilir.</p>'
        '</section>'
    )
