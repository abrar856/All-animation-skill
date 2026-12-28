# Colab GPU Runner (Tesla T4 Verified)

Run any Three.js / WebGL `index.html` exposing `window.TOTAL_DURATION` and `window.seekFrame(t)`:

```python
!pip -q install playwright && playwright install chromium
!python colab_gpu_runner/render_gpu.py --html index.html --audio audio.wav --out out.mp4
from google.colab import files
files.download("out.mp4")
```

Remember to click **Runtime -> Disconnect and delete runtime** after downloading so you don't burn free GPU quota.
