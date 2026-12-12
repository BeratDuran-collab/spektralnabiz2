import sys
sys.path.insert(0, '.')
from zeta_context import build_session_context, should_attach_context

ctx = build_session_context({'zeta_active_analysis': {
    'source': 'ESP32 / Firebase canlı akış', 'signal_status': 'Firebase bağlantısı aktif',
    'is_valid': True, 'hrv_valid': True, 'bpm': 74.2, 'sdnn_ms': 35.1,
    'rmssd_ms': 28.4, 'duration_s': 90, 'quality': 'Analiz ön kontrolleri geçti',
    'recommendation': 'Dengeli', 'recommended_hz': 741, 'synthetic': False,
}})
assert 'BPM: 74.2' in ctx and 'RMSSD: 28.4 ms' in ctx and 'ham sinyal değil' in ctx
assert 'ANTHROPIC_API_KEY' not in ctx and 'access_token' not in ctx.lower()
assert 'samples' not in ctx.lower()
assert should_attach_context('Az önceki EKG analizime göre öneri ver')
assert not should_attach_context("Python'da liste nasıl sıralanır?")

empty = build_session_context({})
assert 'özeti bulunmuyor' in empty

print('Zeta oturum bağlamı / veri minimizasyonu: OK')
