# Memorial Shadowbox Builder

Single-file web app that builds an In Memoriam certificate plate for a deceased service member and exports it as a PDF (300 dpi PNG is secondary). The DD-214 is source data only; the app does not recreate the form.

## Use it

Open `index.html` in a browser (or the site root). It is standalone and works offline. Enter the member’s data or load the practice preset, then Print / Save PDF.

## Plate (current)

- Fixed header: Veteran of the United States [Branch] / Now in heavenly ranks; “In Memoriam” on the portrait mourning sash
- Folded flag above the heading
- One era/branch silhouette
- Oval portrait with double black rule
- Rank box | oval | specialty box
- Narrative extracted from the DD-214
- Ribbons with medals below
- Sponsor mark (left) and QR code (right) in the footer
- Plain or cream paper in the preview; print and the PNG leave the stock off
- Locked print stock (walk-in and online): see `STYLE.md` — off-white linen, ~110 gsm walk-in / ~110–160 gsm online
- Scalloped plaque background

## Sidebar

All sections start collapsed. Labels use plain data names.

- Branch
- Certificate border, decorations and layout
- Member and nameplate
- Service counters
- Imported graphics
- Ribbon rack builder
- Tribute and sponsor
- Page 2+ explanations
- Digital archive QR
- Frame, print and export

## Assets

`assets/` holds the source graphics the build embeds:

- `folded-flag.svg` — header flag (`folded-flag.png` is the fallback)
- `united-as-1-honor-guard.png` — sample sponsor mark
- `silhouettes/` — nine era/branch crops
- `collar/` — officer collar devices
- seals and ribbons (kept for the build; seals are not drawn on the current plate)

## Rebuild

```sh
cd build-tools
python3 build.py
python3 make_sw.py
```

`build.py` reads ribbon and medal assets from a local Shadowbox checkout (`SHADOWBOX_ROOT` or the sibling `shadowbox` repo). Requires the packages in `build-tools/requirements.txt` (use a virtual environment).

## Version

`build-tools/version.py` holds `APP_VERSION`. Record every release in `CHANGELOG.md`. The version appears in the builder header and on page 2+; it is never printed on the plate.
