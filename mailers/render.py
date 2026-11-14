"""Render the mailer HTML sources to PNG (2x), then downsample to 1080x1080 JPGs.

Run:  python mailers/render.py
Needs a local Chrome or Edge install (headless screenshot).
"""
import pathlib
import subprocess
import sys
import tempfile

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "mailers"
DEST = ROOT / "assets" / "images" / "mailers"
DEST.mkdir(parents=True, exist_ok=True)

CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium",
]
CHROME = next((p for p in CANDIDATES if pathlib.Path(p).exists()), None)
if not CHROME:
    raise SystemExit("No Chrome/Edge found for headless rendering.")

SLUGS = [
    "emergency-fund",
    "medical-insurance",
    "term-insurance",
    "family-asset-register",
    "nominations-succession",
    "card-safety",
]

profile = pathlib.Path(tempfile.gettempdir()) / "irah-mailer-chrome"
profile.mkdir(exist_ok=True)

for slug in SLUGS:
    # Render a copy with motion disabled so the capture is deterministic.
    source = (SRC / f"{slug}.html").read_text(encoding="utf-8")
    html = SRC / f"_render-{slug}.html"
    html.write_text(
        source.replace('<html lang="en">', '<html lang="en" class="export">'),
        encoding="utf-8",
    )

    png = profile / f"{slug}.png"
    if png.exists():
        png.unlink()
    cmd = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        "--no-first-run",
        "--no-default-browser-check",
        "--disable-extensions",
        "--force-device-scale-factor=2",
        "--window-size=1080,1080",
        "--virtual-time-budget=6000",
        "--allow-file-access-from-files",
        f"--user-data-dir={profile / 'ud'}",
        f"--screenshot={png}",
        html.as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    html.unlink(missing_ok=True)
    if not png.exists():
        print("FAILED", slug, res.returncode, res.stderr[-800:])
        continue

    im = Image.open(png)
    if im.size != (2160, 2160):
        print(f"NOTE {slug}: rendered at {im.size}")
    im = im.convert("RGB").resize((1080, 1080), Image.LANCZOS)
    out = DEST / f"{slug}.jpg"
    im.save(out, "JPEG", quality=90, optimize=True, progressive=True, subsampling=0)
    print(f"{slug}: {out.stat().st_size:,} bytes")

# keep the hand-off folder in sync with the latest renders
subprocess.run([sys.executable, str(SRC / "export.py")], check=False)
