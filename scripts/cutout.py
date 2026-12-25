"""Cut the person out of a video frame. Run: python3 cutout.py frame.jpg person.png   (python on Windows)
On a Mac (14 or newer) it uses Apple Vision (cutout.swift). Elsewhere it uses rembg (pip install "rembg[cpu]").
Use frames of the real person from the real video. Never send a real person's face to an image generator.
"""
import platform, subprocess, sys
from pathlib import Path
if len(sys.argv) != 3 or not Path(sys.argv[1]).is_file():
    sys.exit("Run: python3 cutout.py frame.jpg cut.png   (the first file must exist)")
src, out = sys.argv[1], sys.argv[2]
Path(out).parent.mkdir(parents=True, exist_ok=True)
if platform.system() == "Darwin":
    r = subprocess.run(["swift", str(Path(__file__).with_name("cutout.swift")), src, out])
    if r.returncode == 0: sys.exit(0)
    if r.returncode == 2: sys.exit("No person or clear object found in %s. Pick a frame where the subject stands out from the background." % src)
try:
    from rembg import remove
except ImportError:
    sys.exit('Install rembg first: pip install "rembg[cpu]"')
Path(out).write_bytes(remove(Path(src).read_bytes()))
print("saved", out)
