"""Render a thumbnail made in HTML to a 1280x720 PNG, plus a 168x94 copy for the feed-size check.
Run: python3 render.py thumb.html [out.png]   (python on Windows)
Needs Google Chrome, Chromium or Edge. Pillow makes the small copy (pip install pillow).
"""
import os, re, shutil, subprocess, sys, tempfile
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote

for stream in (sys.stdout, sys.stderr):  # Windows consoles can not print emoji without this
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8", errors="replace")

# in CSS text: a comment, url(...) with matching quotes, or a plain string (so url( inside one is ignored)
CSS = re.compile(r"""/\*.*?\*/|url\(\s*(?:"((?:\\.|[^"\\\n])*)"|'((?:\\.|[^'\\\n])*)'|([^"'\s)][^)]*?))\s*\)|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'""", re.S | re.I)


class Links(HTMLParser):
    """Collects the pictures and files a page points at. Comments and script bodies are not looked at."""
    def __init__(self):
        super().__init__()
        self.found, self.in_style = [], False

    def css(self, text):
        for m in CSS.finditer(text):
            url = next((g for g in m.groups() if g is not None), None)
            if url is not None:
                self.found.append(re.sub(r"\\(.)", r"\1", url))

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if value and name == "style":
                self.css(value)
            elif value and tag in ("img", "source", "image") and name in ("src", "href", "xlink:href"):
                self.found.append(value)
        self.in_style = tag == "style"

    def handle_endtag(self, tag):
        if tag == "style":
            self.in_style = False

    def handle_data(self, data):
        if self.in_style:
            self.css(data)


def missing_files(src):
    page = Links()
    page.feed(src.read_text(encoding="utf-8", errors="replace"))
    page.close()
    missing = []
    for m in (u.strip() for u in page.found):
        if not m or re.match(r"(?i)(https?:|data:|file:|blob:|//|#|%23|var\()", m):
            continue
        if not (src.parent / unquote(m.split("?")[0].split("#")[0])).exists():
            missing.append(m)
    return missing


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
    if not src.is_file():
        sys.exit("No such file: %s" % src)
    if out.suffix.lower() != ".png":
        out = out.with_name(out.name + ".png")
    missing = missing_files(src)
    if missing:
        sys.exit("%s points at files that are not there: %s" % (src.name, ", ".join(missing)))
    out.parent.mkdir(parents=True, exist_ok=True)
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
