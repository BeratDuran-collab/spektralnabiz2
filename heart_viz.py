"""Zeta biyometrik vitrini için yerel, GLB gerektirmeyen etkileşimli kalp bileşeni."""
from __future__ import annotations

from pathlib import Path
import streamlit.components.v1 as components

ROOT = Path(__file__).parent
COMPONENT_DIR = ROOT / "heart_component"
_component = components.declare_component("spektral_nabiz_heart", path=str(COMPONENT_DIR))


def render_heart(metrics: dict, signal_status: str, is_test_mode: bool = False, is_live: bool = False) -> None:
    """Yalnızca doğrulanmış ölçüm metriklerini bileşene aktarır; bulunmayan veriyi None bırakır."""
    metrics = metrics if isinstance(metrics, dict) else {}
    valid = bool(metrics.get("is_valid") and metrics.get("bpm") is not None)
    bpm = None
    if valid:
        try:
            parsed = float(metrics["bpm"])
            if 25 <= parsed <= 240:
                bpm = parsed
            else:
                valid = False
        except (TypeError, ValueError):
            valid = False
    source = "SENTETİK TEST" if is_test_mode else ("CANLI SENSÖR" if is_live else "VERİ BEKLENİYOR")
    frequency = metrics.get("frequency")
    try:
        frequency = float(frequency) if frequency is not None else None
        if frequency is not None and (frequency <= 0 or frequency > 20000):
            frequency = None
    except (TypeError, ValueError):
        frequency = None

    _component(
        data={
            "bpm": bpm,
            "valid": bool(valid and bpm is not None),
            "hrv_valid": bool(metrics.get("hrv_valid")),
            "source": source,
            "signal_status": str(signal_status or "Bekleniyor")[:120],
            "frequency": frequency,
        },
        key="spektral_nabiz_heart_viewer",
        default=None,
    )
