from pathlib import Path
html = Path("heart_component/index.html").read_text(encoding="utf-8")
assert 'id="scene"' in html and "canvas.getContext('2d'" in html
assert "pointerdown" in html and "pointermove" in html and "addEventListener('wheel'" in html
assert "requestAnimationFrame(loop)" in html
assert "360° ETKİLEŞİMLİ" in html
assert "DIŞ ANATOMİ" not in html and "İÇ KESİT" not in html
assert "model-viewer" not in html and ".glb" not in html and "3D model yüklenemedi" not in html
assert "BPM ile senkron parlaklık vurgusu" in html
assert "anatomik kasılma simülasyonu değildir" in html
assert "sn_biocore_intro" not in html or "BIOMETRIC SYSTEM INITIALIZING" in html
print("GLB bağımsız etkileşimli kalp / 360° sürükleme / N/A veri güvenliği: OK")
