"""
Reusable Headless Chromium WebGL GPU Renderer for Google Colab (Tesla T4 verified).
Auto-wires /usr/lib64-nvidia/libEGL_nvidia.so.0 via 10_nvidia.json if missing,
silences harmless ConnectionResetError/BrokenPipeError during <audio> prefetch,
and encodes frame-exact MP4 via FFmpeg.
"""
import argparse, http.server, os, socketserver, subprocess, threading, time
from pathlib import Path
from playwright.sync_api import sync_playwright

def ensure_colab_nvidia_egl():
    nv_lib = Path("/usr/lib64-nvidia/libEGL_nvidia.so.0")
    vendor_dir = Path("/usr/share/glvnd/egl_vendor.d")
    icd = vendor_dir / "10_nvidia.json"
    if nv_lib.exists():
        vendor_dir.mkdir(parents=True, exist_ok=True)
        if not icd.exists():
            icd.write_text('{"file_format_version":"1.0.0","ICD":{"library_path":"/usr/lib64-nvidia/libEGL_nvidia.so.0"}}')
        os.environ["__EGL_VENDOR_LIBRARY_FILENAMES"] = str(icd)
        ld = os.environ.get("LD_LIBRARY_PATH", "")
        if "/usr/lib64-nvidia" not in ld:
            os.environ["LD_LIBRARY_PATH"] = f"/usr/lib64-nvidia:{ld}" if ld else "/usr/lib64-nvidia"

def serve_dir(root_dir):
    class QuietHandler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(root_dir), **kwargs)
        def log_message(self, *args): pass
        def copyfile(self, source, outputfile):
            try:
                super().copyfile(source, outputfile)
            except (BrokenPipeError, ConnectionResetError):
                pass
    httpd = socketserver.TCPServer(("127.0.0.1", 0), QuietHandler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, httpd.server_address[1]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--html", default="index.html")
    ap.add_argument("--audio", default="")
    ap.add_argument("--width", type=int, default=1080)
    ap.add_argument("--height", type=int, default=1920)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--out", default="output_gpu.mp4")
    args = ap.parse_args()

    ensure_colab_nvidia_egl()
    root = Path(args.html).resolve().parent
    httpd, port = serve_dir(root)
    url = f"http://127.0.0.1:{port}/{Path(args.html).name}"

    with sync_playwright() as p:
        flags = [
            "--use-gl=angle", "--use-angle=gl-egl",
            "--enable-webgl", "--enable-gpu-rasterization",
            "--ignore-gpu-blocklist", "--no-sandbox",
        ]
        browser = p.chromium.launch(headless=True, args=flags)
        page = browser.new_page(viewport={"width": args.width, "height": args.height})
        page.goto(url, wait_until="networkidle", timeout=60000)
        page.evaluate("() => document.body.classList.add('capture')")
        dur = float(page.evaluate("() => window.TOTAL_DURATION || 30.0"))
        total = int(round(dur * args.fps))
        cmd = ["ffmpeg", "-y", "-f", "image2pipe", "-vcodec", "png", "-r", str(args.fps), "-i", "-"]
        if args.audio and Path(args.audio).exists():
            cmd += ["-i", args.audio, "-map", "0:v:0", "-map", "1:a:0", "-c:a", "aac", "-b:a", "192k", "-ar", "48000"]
        cmd += ["-t", f"{dur:.2f}", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", args.out]
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
        t0 = time.time()
        for fi in range(total):
            page.evaluate(f"() => window.seekFrame({fi / args.fps:.6f})")
            proc.stdin.write(page.screenshot(type="png"))
            if (fi + 1) % 120 == 0 or fi == total - 1:
                print(f"  {fi+1}/{total} ({(fi+1)/args.fps:.1f}s) elapsed={time.time()-t0:.1f}s", flush=True)
        proc.stdin.close(); proc.wait(); browser.close()
    httpd.shutdown()
    print(f"DONE: {args.out}", flush=True)

if __name__ == "__main__":
    main()
