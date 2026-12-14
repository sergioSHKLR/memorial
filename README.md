# Memorial Shadowbox Builder

An interactive, single-file web app for building a **Memorial Shadowbox** keepsake for a service member: a visual tribute plate (branch and Department seals, name, rank insignia, rating mark and warfare devices, photo, service counters, ribbon rack and medals) followed by plain-language explanation pages with internal "Back" links, all exported as a self-contained PDF. Optionally, it can also help reproduce a clean DD-214 page from redacted member data.

## Use it

Just open **`memorial-shadowbox-builder.html`** in any modern browser (double-click the file). It is fully standalone and works offline: all graphics, logic and the PDF engine are embedded, and nothing is uploaded anywhere. Enter the member's data, or click **Load Practice Preset** to see a worked example, then export the PDF.

`index.html` simply redirects to the builder so the folder can be served as-is (for example with GitHub Pages).


## Included graphics (`assets/`)

`assets/` holds the full-resolution original PNGs (transparent backgrounds):

- `seal-dept-of-war.png` — Department of War seal, the default **left** seal on the plate.
- `seal-navy.png`, `seal-army.png`, `seal-usmc.png`, `seal-usaf.png`, `seal-ussf.png`, `seal-uscg.png` — branch seals. The default **right** seal follows the Branch selector; uploading a file in the Right seal slot overrides it, and Clear restores the built-in seal.
- `folded-flag.png` — folded memorial flag (apex up, blue star field). Kept in the repository but no longer embedded since v1.1.0 (the QR uses a single Archival Colophon frame).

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

To rebuild:

```sh
python3 build-tools/build.py
```

Note: `build.py` reads its template, award list and `../assets` relative to its own folder, but still reads the ribbon, device, insignia and portrait graphics and `src/data/awards.json` from the shadowbox asset repository using absolute local paths (`/workspace/shadowbox-practice/repo/...`). That asset repository is not included here, so adjust the paths at the top of `build.py` to point at your copy of the assets (Python 3 with Pillow is required for some image dimensions).

## Form 214V

The keepsake is numbered **Form 214V**. Page 2 and every later explanation page show "FORM 214V" at the bottom left and the app version at the bottom right. Page 1 (the plate) carries no form number or version.
