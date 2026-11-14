"""Download latin WOFF2 subsets used by the IRAH awareness mailers."""
import re
import pathlib
import urllib.request

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

OUT = pathlib.Path(__file__).resolve().parents[1] / "assets" / "fonts"
OUT.mkdir(parents=True, exist_ok=True)

REQUESTS = [
    ("Playfair Display", "https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;500;600;700&display=swap"),
    ("Playfair Display Italic", "https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@1,400;1,500&display=swap"),
    ("Inter", "https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap"),
]

for family, url in REQUESTS:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    css = urllib.request.urlopen(req, timeout=40).read().decode("utf-8")

    # Split into (comment-block, @font-face) pairs and keep only the latin block.
    blocks = re.findall(r"/\*\s*([a-z-]+)\s*\*/\s*(@font-face\s*\{[^}]+\})", css)
    for subset, block in blocks:
        if subset != "latin":
            continue
        weight = re.search(r"font-weight:\s*(\d+)", block).group(1)
        src = re.search(r"url\((https://[^)]+\.woff2)\)", block).group(1)
        slug = family.lower().replace(" ", "-")
        name = f"{slug}-{weight}.woff2"
        dest = OUT / name
        if not dest.exists():
            data = urllib.request.urlopen(
                urllib.request.Request(src, headers={"User-Agent": UA}), timeout=40
            ).read()
            dest.write_bytes(data)
        print(f"{name}  {dest.stat().st_size:,} bytes")
