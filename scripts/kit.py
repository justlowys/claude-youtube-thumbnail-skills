"""The repeat work of a thumbnail job, one command each.

  python3 kit.py start <video, or the folder with it> <work folder>
      checks the tools, prints the title and transcript files and the style table,
      and makes <work>/frames.png (the video), <work>/frames/ (full size) and <work>/styles.png (every sample)
  python3 kit.py rivals "search words" <work folder> [--pick 1,4,6]
      downloads 3 YouTube thumbnails for that search, with their titles, into <work>/rivals/
  python3 kit.py check <work folder> "Video title" a.html b.html ...      (best first)
      renders each, then writes <name>-check.png: full size, and below it the feed row at 168 px next to the rivals.
      Also writes <work>/index.html. Notes come from a comment in each html: <!-- NOTE style | words and source | open problem -->
"""
import html, json, math, os, platform, re, shutil, subprocess, sys, textwrap, urllib.parse, urllib.request
from pathlib import Path

sys.dont_write_bytecode = True
for stream in (sys.stdout, sys.stderr):  # Windows consoles can not print emoji without this
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8", errors="replace")
KIT = Path(__file__).resolve().parent.parent
VIDEO = {".mp4", ".mov", ".mkv", ".webm", ".m4v", ".avi"}
TEXTS = {".txt", ".md", ".srt", ".vtt"}

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    sys.exit("Pillow is missing. Run: python3 -m pip install pillow (add --user --break-system-packages if pip refuses)")


def font(size):
    for f in ["/System/Library/Fonts/Supplemental/Arial.ttf", r"C:\Windows\Fonts\arial.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if Path(f).exists():
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def grid(items, cols, w, h, out):
    """items: (picture path, label)"""
    sheet = Image.new("RGB", (cols * (w + 8), math.ceil(len(items) / cols) * (h + 30)), "white")
    d = ImageDraw.Draw(sheet)
    for i, (p, label) in enumerate(items):
        x, y = (i % cols) * (w + 8), (i // cols) * (h + 30)
        d.text((x + 4, y + 4), label, fill="black", font=font(18))
        im = Image.open(p).convert("RGB")
        im.thumbnail((w, h))
        sheet.paste(im, (x, y + 28))
    sheet.save(out)


def start(src, work):
    src, work = Path(src).resolve(), Path(work).resolve()
    if not src.exists():
        sys.exit("Not found: %s" % src)
    if src.is_file() and src.suffix.lower() in TEXTS:
        sys.exit("%s is a transcript or notes file, not a video. Run start with the video file, or with the folder that holds it." % src.name)
    (work / "frames").mkdir(parents=True, exist_ok=True)
    folder = src if src.is_dir() else src.parent
    videos = [src] if src.is_file() else sorted(f for f in src.iterdir() if f.suffix.lower() in VIDEO)
    texts = sorted(f for f in folder.iterdir() if f.suffix.lower() in TEXTS)
    for t in texts:
        text = t.read_text(encoding="utf-8", errors="replace")
        print("=== %s\n%s" % (t.name, text[:6000]))
        if len(text) > 6000:
            print("[CUT: only the first 6000 of %d characters are shown. Read the rest in %s]" % (len(text), t))
    if not texts:
        print("NO TITLE OR TRANSCRIPT FILE in %s. Ask the user for the title and the transcript." % folder)
    print("=== styles\n" + (KIT / "styles/STYLES.md").read_text(encoding="utf-8", errors="replace"))
    samples = [(p, p.parent.name) for p in sorted((KIT / "styles").glob("*/sample.jpg"))]
    grid(samples, 4, 400, 225, work / "styles.png")
    print("saved", work / "styles.png")
    if not videos:
        print("NO VIDEO in %s. Ask the user for the video or some frames or photos." % folder)
        return
    if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
        sys.exit("ffmpeg is missing. Mac: brew install ffmpeg. Windows: winget install ffmpeg. Linux: apt install ffmpeg")
    if len(videos) > 3:
        print("NOTE: %d videos found, only the first 3 are used: %s. Not used: %s" % (
            len(videos), ", ".join(v.name for v in videos[:3]), ", ".join(v.name for v in videos[3:])))
    items = []
    for n, v in enumerate(videos[:3], 1):
        bad = "%s could not be read as a video. Give a video file (mp4, mov, mkv, webm), or the folder with it." % v.name
        try:
            info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,codec_name",
                                              "-of", "json", str(v)], capture_output=True, encoding="utf-8", errors="replace", check=True).stdout)
            dur = float(info["format"]["duration"])
            # ffmpeg reads plain text as an "ansi" picture, so that is not a video either
            if not any(s.get("codec_type") == "video" and s.get("codec_name") != "ansi" for s in info["streams"]):
                sys.exit(bad)
            before = len(items)
            for i in range(24):
                t = dur * (i + 0.5) / 24
                out = work / "frames" / ("v%d-%07.1fs.jpg" % (n, t))
                r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(v), "-frames:v", "1", "-q:v", "2", str(out)],
                                   capture_output=True)
                if r.returncode == 0 and out.exists():
                    items.append((out, out.name))
        except (subprocess.CalledProcessError, KeyError, ValueError):
            sys.exit(bad)
        if len(items) == before:
            sys.exit(bad)
        if len(items) - before < 24:
            print("NOTE: only %d of 24 frames could be read from %s" % (len(items) - before, v.name))
    grid(items, 4, 400, 225, work / "frames.png")
    print("saved", work / "frames.png", "(full size frames in %s)" % (work / "frames"))


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "thumbnail-kit/1.0", "Accept-Language": "en", "Cookie": "CONSENT=YES+1"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def search(q):
    """[(video id, title, length)] from YouTube's results page, or from yt-dlp if the page changed."""
    found = []
    try:
        page = get("https://www.youtube.com/results?search_query=" + urllib.parse.quote(q)).decode("utf-8", "replace")
        data = json.JSONDecoder().raw_decode(page[page.index("ytInitialData = ") + 16:])[0]

        def walk(o):
            if isinstance(o, dict):
                v = o.get("videoRenderer")
                if v:
                    found.append((v["videoId"], "".join(r["text"] for r in v["title"]["runs"]),
                                  v.get("lengthText", {}).get("simpleText", "")))
                for x in o.values():
                    walk(x)
            elif isinstance(o, list):
                for x in o:
                    walk(x)
        walk(data)
    except Exception as e:
        print("YouTube page could not be read (%s)" % e)
    if not found and shutil.which("yt-dlp"):
        r = subprocess.run(["yt-dlp", "--encoding", "utf-8", "--flat-playlist", "--print", "%(id)s\t%(title)s\t%(duration_string)s", "ytsearch8:" + q],
                           capture_output=True, encoding="utf-8", errors="replace")
        found = [tuple(l.split("\t")) for l in r.stdout.splitlines() if l.count("\t") == 2]
    return found[:8]


def rivals(q, work, pick):
    out = Path(work).resolve() / "rivals"
    saved = out / "search.json"
    old = json.loads(saved.read_text(encoding="utf-8", errors="replace")) if saved.exists() else {}
    found = [tuple(v) for v in old.get(q, [])] or search(q)
    wrong = [i for i in pick if not 0 < i <= len(found)]
    if found and wrong:
        sys.exit("--pick %s is not in the results. This search has %d, so use numbers 1 to %d. Nothing was saved. "
                 "Run it again without --pick to see the numbered list." % (",".join(map(str, wrong)), len(found), len(found)))
    out.mkdir(parents=True, exist_ok=True)
    if found:
        saved.write_text(json.dumps(dict(old, **{q: found})), encoding="utf-8")
    if not found:
        sys.exit("No search results. Save 3 rival thumbnails as %s/1.jpg 2.jpg 3.jpg and their titles, one per line, in %s/titles.txt" % (out, out))
    chosen = [found[i - 1] for i in pick] if pick else found[:3]
    for i, (vid, title, length) in enumerate(found, 1):
        print("%d. %s (%s)%s" % (i, title, length, "   <- used" if (vid, title, length) in chosen else ""))
    for i, (vid, title, length) in enumerate(chosen, 1):
        (out / ("%d.jpg" % i)).write_bytes(get("https://i.ytimg.com/vi/%s/mqdefault.jpg" % vid))
    (out / "titles.txt").write_text("\n".join(c[1] for c in chosen) + "\n", encoding="utf-8")
    print("saved", out, "(not the right niche? run again with other words, or --pick numbers)")


def cell(sheet, pic, title, x, y):
    im = Image.open(pic).convert("RGB").resize((168, 94), Image.LANCZOS)
    sheet.paste(im, (x, y))
    d = ImageDraw.Draw(sheet)
    d.rounded_rectangle((x + 134, y + 78, x + 165, y + 91), 3, fill="black")
    d.text((x + 138, y + 79), "12:40", fill="white", font=font(10))
    d.multiline_text((x, y + 100), "\n".join(textwrap.wrap(title, 27)[:3]), fill="black", font=font(12))


def head_cut(png):
    """One line on whether the head is cut. Always says something."""
    if platform.system() != "Darwin":
        return "NOT RUN, this check needs a Mac. Look at the full size picture."
    if not shutil.which("swift"):
        return "NOT RUN, swift is not installed (xcode-select --install). Look at the full size picture."
    r = subprocess.run(["swift", str(KIT / "scripts/headtop.swift"), str(png)], capture_output=True, encoding="utf-8", errors="replace")
    top = (r.stdout.strip().splitlines() or [""])[-1]
    if r.returncode == 0 and top == "none":
        return "no face found"
    if r.returncode == 0 and top == "nomask":
        return "NOT RUN, a face was found but no person outline. Look at the full size picture."
    try:
        top = float(top)
    except ValueError:
        why = (r.stderr.strip().splitlines() or ["swift could not read the picture"])[-1]
        return "NOT RUN, the check failed (%s). Look at the full size picture." % why
    return "%s (head top at %.1f%% of the height)" % ("PASS" if top >= 0.02 else "FAIL, the head is cut or touches the top", top * 100)


def check(work, title, files):
    from render import render
    work = Path(work).resolve()
    riv = work / "rivals"
    titles = (riv / "titles.txt").read_text(encoding="utf-8", errors="replace").splitlines() if (riv / "titles.txt").exists() else []
    others = list(zip(sorted(riv.glob("*.jpg")), titles))[:3]
    if len(others) < 3:
        print("WARNING: fewer than 3 rival thumbnails. Run kit.py rivals first, or the side by side check is not done.")
    cards = []
    for f in map(Path, files):
        png = f.resolve().with_suffix(".png")
        render(f, png)
        sheet = Image.new("RGB", (1280, 900), "white")
        sheet.paste(Image.open(png).convert("RGB"), (0, 0))
        for i, (p, t) in enumerate([(png, title)] + others):
            cell(sheet, p, t, 290 + i * 184, 735)
        sheet.save(png.with_name(png.stem + "-check.png"))
        print("check sheet", png.with_name(png.stem + "-check.png"))
        print("  head cut:", head_cut(png))
        note = re.search(r"<!--\s*NOTE\s+(.*?)-->", f.read_text(encoding="utf-8", errors="replace"), re.S)
        rel = lambda p: html.escape(urllib.parse.quote(Path(os.path.relpath(p, work)).as_posix()))
        cards.append('<h2>%d. %s</h2><p>%s</p><img src="%s" width="640"> <img src="%s" width="168">' % (
            len(cards) + 1, html.escape(f.stem), html.escape(" ".join(note.group(1).split())) if note else "",
            rel(png), rel(png.with_name(png.stem + "-168.png"))))
    (work / "index.html").write_text('<!doctype html><meta charset="utf-8"><title>Thumbnail options</title><body style="font:16px sans-serif;margin:16px">'
                                     "<h1>%s</h1>%s" % (html.escape(title), "".join(cards)),
                                     encoding="utf-8", errors="replace")
    print("saved", work / "index.html")


if __name__ == "__main__":
    a = sys.argv[1:]
    pick = []
    if "--pick" in a:
        i = a.index("--pick")
        pick = [int(n) for n in a[i + 1].split(",")]
        del a[i:i + 2]
    if len(a) == 3 and a[0] == "start":
        start(a[1], a[2])
    elif len(a) == 3 and a[0] == "rivals":
        rivals(a[1], a[2], pick)
    elif len(a) >= 4 and a[0] == "check":
        check(a[1], a[2], a[3:])
    else:
        sys.exit(__doc__)
