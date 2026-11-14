"""Dev helper: report body slack and headline height for each mailer.

Run:  python mailers/check.py
A negative slack means content collides with the goal strip.
"""
import pathlib
import re
import subprocess
import tempfile

SRC = pathlib.Path(__file__).resolve().parent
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
    raise SystemExit("No Chrome/Edge found for headless checks.")

SLUGS = ["emergency-fund", "medical-insurance", "term-insurance",
         "family-asset-register", "nominations-succession", "card-safety"]

PROBE = """<script>
  document.fonts.ready.then(() => {
    const m = document.querySelector('.body');
    const last = m.lastElementChild.getBoundingClientRect();
    const band = document.querySelector('.band').getBoundingClientRect();
    document.documentElement.setAttribute('data-slack', Math.round(band.top - last.bottom));
    document.documentElement.setAttribute('data-h1', document.querySelector('.hero h1').scrollHeight);
  });
</script>"""

profile = pathlib.Path(tempfile.gettempdir()) / "irah-mailer-check"
profile.mkdir(exist_ok=True)

for slug in SLUGS:
    tmp = SRC / f"_check-{slug}.html"
    src = (SRC / f"{slug}.html").read_text(encoding="utf-8")
    tmp.write_text(src.replace("</body>", PROBE + "\n</body>"), encoding="utf-8")
    out = subprocess.run([
        CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
        "--window-size=1080,1080", "--virtual-time-budget=6000",
        "--allow-file-access-from-files",
        f"--user-data-dir={profile / 'ud'}", "--dump-dom", tmp.as_uri(),
    ], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120).stdout
    tmp.unlink()
    slack = re.search(r'data-slack="(-?\d+)"', out)
    h1 = re.search(r'data-h1="(\d+)"', out)
    print(f"{slug:24s} slack {slack.group(1) if slack else '?':>5s}px   h1 {h1.group(1) if h1 else '?'}px")
