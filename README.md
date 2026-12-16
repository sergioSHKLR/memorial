# Memorial Shadowbox Builder

An interactive, single-file web app for an **In Memoriam** certificate: a folded flag, the branch line, an oval portrait, one silhouette, a narrative extracted from the DD-214, ribbons with medals below them, a sponsor mark, and a QR code, followed by a page that maps the plate. The preview shows marble stock. The print and the PNG leave that texture off, because the certificate is printed on marble paper. The copy that gets built is a PDF. A 300 DPI PNG of the plate is secondary. It does not recreate a DD-214. The family can add a line after a page 2 award description.

## Use it

Just open **`memorial-shadowbox-builder.html`** in any modern browser (double-click the file). It is fully standalone and works offline: all graphics, logic and the PDF engine are embedded, and nothing is uploaded anywhere. Enter the member's data, or click **Load sample rack** to see a worked rack, then use **Print / Save PDF**.

`index.html` simply redirects to the builder so the folder can be served as-is (for example with GitHub Pages).


## Included graphics (`assets/`)

`assets/` holds the full-resolution original PNGs (transparent backgrounds). As of 3.0.0 the certificate draws the folded flag, the marble texture, and the nine silhouette crops. The seals stay in this folder so the build can still find them; they are not drawn on the plate.

- `seal-dept-of-war.png` — Department of War seal. Not used on the current plate.
- `seal-navy.png`, `seal-army.png`, `seal-usmc.png`, `seal-usaf.png`, `seal-ussf.png`, `seal-uscg.png` — branch seals. Kept for the build; not drawn on the current plate.
- `folded-flag.png` — folded memorial flag (apex up, blue star field), centered above the heading. The build knocks out only the white that touches the picture edge, so the stars and stripes stay.

`build.py` embeds crisp resized copies (600 px, WebP with alpha) of these files into the single-file builder, so the originals stay untouched and the builder remains standalone.


## Colors, mat styles and insignia

- **Color picker:** every color control (suede backing, secondary mat, mat color, stripes) uses the Google Docs/Sheets preset palette: the 10-column grid of grays and base colors plus light 3/2/1 and dark 1/2/3 rows. A Custom option (native color input) follows the presets. Branch default colors that are not presets show as the current custom color.
- **Mat style:** Solid, 1 Stripe or 2 Stripes (section 1b). Each stripe is inlaid between thin white bands (white / color / white), runs around the mat border with mitered corners, and has a width control in inches. Stripe colors default to the branch primary and secondary. The plate layout shifts inward so stripes never touch the seals, cutouts or bevels.
- **Insignia labels:** the rank window is for collar devices only, for every branch: enlisted collar rank, chief petty officer anchors and officer collar insignia. The specialty window, its placeholder text and the Page 2 wording follow the branch and the Personnel category (enlisted, warrant, officer): ratings for Navy and Coast Guard, branch/MOS, occupational or specialty badges for the other branches. The Marine Corps has no rating mark, so its specialty cutout is hidden unless a graphic is loaded (Specialty cutout: Auto / Always show / Hide). Only rank insignia graphics that exist in the shadowbox repo are embedded (Navy chief anchor and ET mark); everything else shows a labeled placeholder until you upload artwork.
- **v2.1.0:** In Memoriam oval portrait with a black rule, drag/zoom photo positioning, editable header wording, crest styles (line art goes in assets/crest-line/). See CHANGELOG 2.1.0.
- **Page 1 layout (v2.0.0, flat certificate):** see CHANGELOG 2.0.0. Header with both seals, rank box | 2 x 3 in photo | specialty box, name block, narrative, decorations (miniature medals, unit ribbons, warfare pins) with Auto scale and split controls, closing and sponsor lines, inside a notched two-line border with presets. The notes below describe the v1 layout.
- **Page 1 layout:** branch heading and motto, then the name block (rank and name, callsign, dates) and the service counters, then one row with the rank cutout on the left, the 2 × 2 in photo centered and the specialty cutout on the right, then the awards stage. The two cutouts stay separate suede or ivory windows (Match Suede still switches them). They are about 1.50 in tall, centered vertically beside the 2 in photo, and as wide as the space beside it allows, up to 2.75 in: about 2.29 in on a solid mat, 2.07 in with 1 stripe and 1.99 in with 2 stripes. The devices inside are scaled to fit with a comfortable margin, about 1.11 in tall for the practice Chief anchor and ET mark (the same size as in the earlier 2.75 × 1.25 in cutouts). When the specialty is hidden (Marine Corps auto) the photo stays centered and only the rank window shows at its left. Name and counter lines at corner-seal level are width-limited so they never touch the seals. This leaves the awards stage about 1 in taller, so a 20-ribbon rack prints at true size (1.375 × 0.375 in) on every mat style.


## Ribbon size

Ribbons default to **Actual size (1⅜ × ⅜ in)** on the printed Letter page, 3 per row, with no gap between ribbons in a row or between rows. The **Ribbon size** control also offers **Fit to plate**, and the builder shows the printed size in inches next to it. When the 20-ribbon practice rack would not otherwise fit at actual size, the plate tightens its vertical spacing instead of shrinking the ribbons. If a rack still cannot fit (for example the practice rack with a striped mat), the ribbons are scaled down only as a last resort and the builder shows a warning next to the control; nothing is added to the plate. Saved JSON files from earlier versions open at actual size.

## Rebuild it

`build-tools/` contains the sources used to produce the single-file builder:

| File | Purpose |
| --- | --- |
| `build-tools/template.html` | The builder source with placeholders for embedded assets and the award list. |
| `build-tools/awards.txt` | Award/ribbon catalog and plain-language descriptions. |
| `build-tools/build.py` | Inlines the graphics and award data into the template and writes `memorial-shadowbox-builder.html`. |
| `build-tools/version.py` | `APP_VERSION` (semantic version): shown in the builder header and print/PDF title, and in the service-worker cache name. Never printed on the plate; from 1.0.1 it also appears at the bottom right of page 2 and later pages, opposite the form identifier "FORM 214V". Patch = fixes, minor = features, major = layout changes that alter existing plates. Record every release in `CHANGELOG.md` and tag it. |
| `build-tools/finish_svg.py` | Renders flat SVG insignia at 300 dpi with a metal or embroidery finish (the Realistic insignia finish). `build.py` calls it and caches the rasters in `build-tools/finished/`; they are regenerated only when the SVG, the script or its parameters change. Needs Pillow, numpy, scipy and cairosvg. |
| `build-tools/check_links.py` | Checks an exported PDF for internal link annotations, named destinations, and the absence of external URIs: `python3 build-tools/check_links.py file.pdf`. |

`build.py` exists because the file you open is one self-contained HTML page. The script reads `template.html`, the award list, and `assets/`, then inlines the Shadowbox ribbons, devices, insignia, portrait, medal art, and `src/data/awards.json` so the page works offline with nothing else beside it. You do not run it to use the builder. You run it after the template or that art changes.

It finds the Shadowbox checkout on its own: `SHADOWBOX_ROOT` if that variable is set, otherwise the `shadowbox` directory next to this repo. Pillow, numpy, scipy, and cairosvg are required (`build-tools/requirements.txt`).

```sh
python3 -m venv .venv
.venv/bin/pip install -r build-tools/requirements.txt
.venv/bin/python build-tools/build.py
python3 build-tools/make_sw.py
```

## Form 214V

The keepsake is numbered **Form 214V**. Page 2 and every later explanation page show "FORM 214V" at the bottom left and the app version at the bottom right. Page 1 (the plate) carries no form number or version.
