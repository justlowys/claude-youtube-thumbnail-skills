"""Render a thumbnail made in HTML to a 1280x720 PNG, plus a 168x94 copy for the feed-size check.
Run: python render.py thumb.html [out.png]
Needs Google Chrome, Chromium or Edge. Pillow makes the small copy (pip install pillow).
"""
import os, shutil, subprocess, sys, tempfile
from pathlib import Path

def chrome():
    for c in [os.environ.get("CHROME", ""), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              "/Applications/Chromium.app/Contents/MacOS/Chromium", "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
              r"C:\Program Files\Google\Chrome\Application\chrome.exe", r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"]:
        if c and Path(c).exists(): return c
    for n in ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome", "msedge"]:
        if shutil.which(n): return shutil.which(n)
    sys.exit("No Chrome found. Install Google Chrome, or set CHROME to its path.")

def render(src, out):
    src, out = Path(src).resolve(), Path(out).resolve()
    with tempfile.TemporaryDirectory() as prof:
        subprocess.run([chrome(), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--user-data-dir=" + prof, "--virtual-time-budget=4000", "--window-size=1280,720",
                        "--screenshot=" + str(out), src.as_uri()], check=True, capture_output=True)
    try:
        from PIL import Image
        im = Image.open(out).convert("RGB")
        if im.size != (1280, 720): im = im.crop((0, 0, 1280, 720)); im.save(out)
        im.resize((168, 94), Image.LANCZOS).save(out.with_name(out.stem + "-168.png"))
        im.save(out.with_suffix(".jpg"), quality=88)
    except ImportError:
        print("Pillow missing: no 168 px copy made. Run: pip install pillow")
    print("saved", out)

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    render(a[0], a[1] if len(a) > 1 else Path(a[0]).with_suffix(".png"))
