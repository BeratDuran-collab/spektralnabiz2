import sys
sys.path.insert(0, '.')
from types import SimpleNamespace
from emotion_visuals import render_emotion_visual

html = render_emotion_visual(SimpleNamespace(key='excited', label='Heyecanlı / enerjik', confidence='orta', basis='BPM 96 · RMSSD 42 ms'))
for label in ('HEYECANLI', 'SAKİN', 'MUTLU', 'ÜZGÜN', 'STRESLİ', 'NÖTR'):
    assert label in html
assert 'is-active' in html and 'MODEL ÇIKTISI YOK' in html
for slug in ('calm', 'happy', 'sad', 'stress', 'excited', 'neutral'):
    assert f'data-emotion=\"{slug}\"' in html
assert 'duygu tanısı değildir' in html

print('Duygu küreleri Türkçe etiket / sınırlılık metni: OK')
