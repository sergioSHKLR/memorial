# Memorial Shadowbox Builder

Single-file web app that builds an In Memoriam certificate plate for a deceased service member and exports it as a PDF (300 dpi PNG is secondary). The DD-214 is source data only; the app does not recreate the form.

## Use it

Open `index.html` in a browser (or the site root). It is standalone and works offline. Enter the member’s data or load the practice preset, then Print / Save PDF.

## Plate (current)

- Fixed header: IN MEMORIAM / Veteran of the United States [Branch]
- Folded flag above the heading
- One era/branch silhouette
- Oval portrait with double black rule
- Rank box | oval | specialty box
- Narrative extracted from the DD-214
- Ribbons with medals below
- Sponsor mark (left) and QR code (right) in the footer
- Plain or cream paper in the preview; print and the PNG leave the stock off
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

Upstream assets are pinned in `build-tools/sources.lock.json`. After changing a sha, run `python3 sync_sources.py`, then `build.py` and `make_sw.py`. `build.py` reads the vendored copy in `assets/vendor/` (`SHADOWBOX_ROOT` still overrides it). Requires the packages in `build-tools/requirements.txt` (use a virtual environment).

## Shared award catalog

`build-tools/ribbon-catalog.json` is a pinned offline snapshot of the shared 150-ribbon Awards catalog. `build.py` embeds it in `index.html`; it does not request the Awards repository or preview server at runtime. Memorial-specific category and narrative metadata remain in `award-categories.json` and are merged by stable catalog ID.

The catalog supplies canonical IDs, names, precedence and ribbon recipes. `UNM` remains explicitly pending and renders as pending because no universal United Nations mission ribbon recipe is defined. Imported JSON v2 rack entries preserve unknown IDs and their devices without guessing a catalog match.

## Version

`build-tools/version.py` holds `APP_VERSION`. Record every release in `CHANGELOG.md`. The version appears in the builder header and on page 2+; it is never printed on the plate.
