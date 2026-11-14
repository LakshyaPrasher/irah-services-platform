# IRAH Awareness Mailers — source

The six *Financial Journey* mailers shown in **Insights & Awareness** on the
website are generated, not hand-painted images: `build.py` holds the copy in
structured blocks, `mailer.css` holds the design system, and `render.py`
rasterises each page to a 1080 × 1080 JPEG.

| File | Output | Topic |
| --- | --- | --- |
| `emergency-fund.html` | `assets/images/mailers/emergency-fund.jpg` | Emergency & Medical Fund |
| `medical-insurance.html` | `assets/images/mailers/medical-insurance.jpg` | Medical Insurance |
| `term-insurance.html` | `assets/images/mailers/term-insurance.jpg` | Term Insurance |
| `family-asset-register.html` | `assets/images/mailers/family-asset-register.jpg` | Family Asset Register |
| `nominations-succession.html` | `assets/images/mailers/nominations-succession.jpg` | Nominations & Succession |
| `card-safety.html` | `assets/images/mailers/card-safety.jpg` | Credit & Debit Card Safety |

`mailers/original/` keeps the six original mailer images (the versions that
pre-dated this rebuild) for reference and comparison.

## Live motion

Opening one of the HTML files directly (or any card in `mailer-preview.html`)
plays the guide: sections rise in sequence, the photograph drifts slowly, and
the engraved guide numeral moves behind the content. `render.py` screenshots a
copy with `class="export"` on `<html>`, which freezes every animation, so the
exported JPGs stay deterministic.

## Design system

- **Canvas** 1080 × 1080 (square, matching the site's 1:1 guide thumbnails).
- **Type** Playfair Display (headlines, pull quotes) + Inter (everything else),
  self-hosted in `assets/fonts`. Card titles are 16.2 px at 700, body copy
  14.2 px at 500 — deliberately bold so the guides read on a phone.
- **Palette** navy `#0B1B33` / `#13294B`, gold `#B4884A` and `#D8BE8C`,
  ivory paper `#FAF7F0`, muted ink `#57627A`.
- **Photography** one real photograph per guide in
  `assets/images/mailers/photos/`, graded warm and cropped to a 4:3 hero panel.
  All six are Pexels-licensed (free for commercial use, no attribution
  required): photo IDs 12955547, 7653094, 18394079, 7841421, 8428067, 29205862.
- **Icons** the line-icon set from the original mailers (bank, trend, house,
  shield, lock, calendar, target, key, card, globe, sliders, cart…) returns as
  gold chips on every card, on every rule in card-safety, and in the goal strip.
- **Content** every section of the originals is carried over — the two annual
  moves in 02, the why/considerations/keep-in-mind/note structure in 03, the six
  asset categories and "why it matters" in 04, all twelve checkpoints in 05, and
  all fourteen rules in 06 (grouped A–D).
- **Structure** masthead → rule → hero with photograph and guide badge →
  principle strip with the key figure → icon cards → goal/time-frame strip →
  navy footer. Band values are roman for legibility.

## Rebuild

```bash
python mailers/build.py     # writes the six .html files
python mailers/render.py    # headless Chrome at 2x, downsamples to 1080px JPG
python mailers/check.py     # dev check: reports body slack for each page
```

`render.py` needs Chrome or Edge installed. Fonts are already vendored;
`fetch_fonts.py` re-downloads the latin WOFF2 subsets if they are ever lost.
Photographs live in `assets/images/mailers/photos/`; swap a file and re-render.

Open `mailer-preview.html` in the repo root to see all six live. The finished
JPGs are also collected in `new-mailers/` (clean names, plus photo credits) for
sharing; `render.py` refreshes that folder automatically.
