"""Copy the rendered mailers into a clean hand-off folder.

Run:  python mailers/export.py
Writes: new-mailers/*.jpg  (1080 x 1080)
"""
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "assets" / "images" / "mailers"
OUT = ROOT / "new-mailers"

FILES = [
    ("emergency-fund", "01-emergency-and-medical-fund.jpg"),
    ("medical-insurance", "02-medical-insurance.jpg"),
    ("term-insurance", "03-term-insurance.jpg"),
    ("family-asset-register", "04-family-asset-register.jpg"),
    ("nominations-succession", "05-nominations-and-succession.jpg"),
    ("card-safety", "06-credit-and-debit-card-safety.jpg"),
]


def export():
    OUT.mkdir(exist_ok=True)
    for slug, name in FILES:
        src = SRC / f"{slug}.jpg"
        if not src.exists():
            print("missing", src)
            continue
        target = OUT / name
        shutil.copyfile(src, target)
        print(f"{name}  {target.stat().st_size:,} bytes")


if __name__ == "__main__":
    export()
