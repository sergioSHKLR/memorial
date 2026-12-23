## v3ad 12/26 — 2026-12-21

### Added
- **Vertical placement**: per-band nudges (flag → footer) with lock/unlock, Reset / Lock all / Unlock all; saved in plate JSON as `layoutY` / `layoutLock`.

### Changed
- Sidebar: **Portrait** and **Silhouette** are separate groups (silhouette no longer nested under portrait).

## v3ac 12/26 — 2026-12-21

### Added
- Composable silhouettes: era × force part library (characters and equipment, including female service members) with open center behind the portrait; whole-scene presets still available under Silhouette.

## v3ab 12/26 — 2026-12-21

### Changed
- Portrait **Mourning sash** controls: show/hide, label text, font size, letter spacing, label color, satin-center brightness, ridge white, edge darkening, and Reset sash defaults (saved in JSON).

## v3aa 12/26 — 2026-12-21

### Changed
- Portrait sash: radial center darkened (`#6e6e6e`→`#4a4a4a`; ridge peak 0.16→0.09); “In Memoriam” fitted size +5% (then `textLength` keeps width on the sash).

## v3z 12/26 — 2026-12-21

### Changed
- Service member: checkboxes to hide birth–death and/or entry–separation date lines on the plate (values stay in the sidebar).

## v3y 12/26 — 2026-12-21

### Changed
- Plate and Service Summary narrative again names all four DD-214 counters when present: active-duty total (12c, plus 12d when Include prior is on), prior active service, foreign service, and sea service.

## v3x 12/26 — 2026-12-21

### Fixed
- Born / Died (and other sidebar fields) now flush into state on Save JSON; text inputs also listen for `change` (autofill). Load accepts alternate keys `dob`/`DOB`/`dateOfBirth` and `dod`/`DOD`/`dateOfDeath`, and opens the Service member group when dates are present.

## v3w 12/26 — 2026-12-21

### Changed
- Portrait sash “In Memoriam”: font size −10% (7.2→6.48 pt base); center satin/ridge white reduced (ridge peak 0.34→0.16); label fitted with `textLength` on the sash centerline so ends stay on the fabric.

## v3v 12/26 — 2026-12-21

### Changed
- Plate header remembrance lines and portrait moved up 20 px.

## v3u 12/26 — 2026-12-21

### Changed
- Default footer watermark: “Commemorative keepsake, not an official document, not responsible for accuracy or legitimacy.”

## v3t 12/26 — 2026-12-21

### Changed
- Sidebar: removed Page stock group; Footer no longer has tribute lines or City/State. Tribute stays off the plate (`tributeOn` false).

## v3s 12/26 — 2026-12-21

### Changed
- Portrait mourning sash lettering is sentence case: “In Memoriam”.

## v3r 12/26 — 2026-12-21

### Changed
- Portrait mourning sash carries silver “IN MEMORIAM” lettering along the diagonal; plate header drops “IN REMEMBRANCE OF” and keeps the veteran/branch and heavenly-ranks lines.

## v3q 12/26 — 2026-12-21

### Changed
- Portrait mourning sash uses a stronger 3D satin: brighter center highlight, deeper edge blacks, a cross-band ridge sheen, edge darkening against the portrait, and slightly brighter silver edge dashes (same sash shape).

## v3p 12/26 — 2026-12-21

### Changed
- Footer version mark is a QR-sized stacked box (214V / ver. {mark} / {MM/YY}) in the left corner, opposite the QR, on page 1 and page 2+.

## v3o 12/26 — 2026-12-21

### Changed
- Page 1 and page 2+ footers match: `214V · ver.` | sponsor watermark | QR, ink `#9a948a`. Print notes pages keep `page N of M`.

## v3n 12/26 — 2026-12-21

### Changed
- Portrait mourning sash dotted silver edge lines moved inboard ~1/32 in from the satin edges.

## v3m 12/26 — 2026-12-21

### Changed
- Portrait mourning sash uses a center radial charcoal-to-black satin gradient (matches root screenshot), with soft silver edge dashes.

## v3l 12/26 — 2026-12-20

### Changed
- Page 2 visual map no longer numbers In remembrance, Portrait, Dates, Footer watermark, or QR code; those stay on the plate without map badges.
- Removed the page 2 note that began “Numbers refer to the map above…”.

## v3k 12/26 — 2026-12-20

### Changed
- Page-1 service summary drops the last paragraph.
- Header bowed flag enlarged 30% (still clamped inside the 0.25 in margin); remembrance lines nudge down if needed.
- Portrait mourning sash uses a satin black gradient with dotted silver edge lines on both diagonals.
- Plate footer dropped another 10px (total +15px from the prior baseline).

## v3j 12/26 — 2026-12-20

### Changed
- Locked certificate print-stock specs for walk-in and online in `STYLE.md`; Page stock UI hint and README point to them (off-white linen; ~110 gsm walk-in; ~110–160 gsm online).

## v3i 12/26 — 2026-12-20

### Changed
- Header bowed flag replaced from root `flag-bowed.svg` into `assets/folded-flag.svg` (PNG fallback regenerated).

## v3h 12/26 — 2026-12-20

### Changed
- Portrait mourning corner restored to the prior flat black sash (`k(35)`, solid `#000`).
- Bowed flag restored to the prior original `folded-flag.svg` / `.png` (pre–star-completion pass).

## v3g 12/26 — 2026-12-20

### Changed
- Portrait mourning ribbon keeps satin sheen and gold edge only (no gold frame around the portrait).
- Plate footer is one centered watermark line, dropped 5px, in a darker silhouette gray (`#9a948a`).

## v3f 12/26 — 2026-12-20

### Changed
- Bowed flag stars: incomplete / clipped white stars marked in the review screenshot are completed as full five-point stars (clipped to the blue field).

## v3e 12/26 — 2026-12-20

### Changed
- Portrait mourning ribbon redone with stronger satin sheen and a gold edge; portrait gets a gold frame border (reference-style sash + gilt rim).

## v3d 12/26 — 2026-12-20

### Changed
- Plate narrative uses the full service-summary prose (who served, dates, totals, awards). Service Summary is removed from page 2 so it is not duplicated.

## v3c 12/26 — 2026-12-20

### Changed
- Portrait mourning corner is a thicker satin black ribbon with sheen gradients and light/dark edge borders.

## v3b 12/26 — 2026-12-20

### Changed
- Page 1 footer is one subdued watermark line plus QR (no sponsor logo): “Sponsored by {name} | Compiled from provided DD-214, not official, nor responsible for accuracy or legitimacy.”

## v3a 12/26 — 2026-12-20

### Changed
- App version mark uses the awards scheme: `v3a 12/26` (major digit, lowercase minor, month/year).
- Default right footer line 2: “Not an official nor a government document.”
- Plate footer type is slate `#64748b`; sponsor logo draws at 70% opacity.

## 3.3.20 — 2026-12-20

### Changed
- Default right footer line 2 reads “Not an official nor a government document.”

## 3.3.19 — 2026-12-20

### Changed
- Sponsor logo on the plate footer draws at 70% opacity so it matches the quieter slate footer type.

## 3.3.18 — 2026-12-20

### Changed
- Plate footer type uses slate `#64748b` instead of black, so sponsor and right-footer lines sit quieter on the page.

## 3.3.17 — 2026-12-20

### Changed
- Favicon and app icons use a transparent canvas (gold Lucide stroke only). Maskable / apple-touch keep a dark tile for install surfaces.

## 3.3.16 — 2026-12-20

### Changed
- Plate right footer is three editable lines (right-aligned), with sidebar fields for each line. Defaults keep the commemorative disclaimer wording.

## 3.3.15 — 2026-12-20

### Changed
- Plate footer left text is three lines: “Sponsored by:”, the sponsor name, and City, ST. City and state fields are in the Footer sidebar. The disclaimer on the right is right-aligned.

## 3.3.14 — 2026-12-20

### Changed
- App icon fills the canvas edge to edge (no tile padding).

## 3.3.13 — 2026-12-20

### Changed
- App icon is Lucide square-star (gold on slate), replacing the Lucide medal mark.

## 3.3.12 — 2026-12-20

### Changed
- UI sans is Inter. Cinzel and EB Garamond stay on the plate.

## 3.3.11 — 2026-12-20

Patch: smaller footer type.

- **Plate footer:** Montserrat at 7 pt, and no smaller than 6 pt. The mark and the QR guide are 8 pt.
- **Notes footer:** the disclaimer, the version, and the page count are 6 pt.

## 3.3.10 — 2026-12-20

Patch: footer face.

- **Footer:** the QR guide uses Montserrat, the same sans face as the sponsor line and the disclaimer.

## 3.3.9 — 2026-12-20

Patch: footer type and sample sponsor.

- **Plate footer:** Montserrat, 8 pt, and no smaller than 7 pt.
- **Sample:** sponsor is United as 1 Honor Guard, with its logo. The QR link placeholder is “zs”.

## 3.3.8 — 2026-12-20

Patch: plate footer split.

- **Plate footer:** the sponsor fills the left half of the page. The disclaimer and the QR fill the right half. The split is the center of the sheet.

## 3.3.7 — 2026-12-20

Patch: notes title and footer.

- **Page 2 title:** EB Garamond, the same face as the plate. A post-nominal that already names the branch is not repeated, so USN is not followed by United States Navy.
- **Disclaimer:** one shorter line. Commemorative keepsake from the DD-214 provided. Not an official document; we accept no responsibility for its accuracy.
- **Pages 2 on:** that line and the QR repeat in the footer with the version and the page count. Type is 7 pt.

## 3.3.6 — 2026-12-20

Patch: page 1 footer.

- **Plate footer:** three parts, left to right: the sponsor, the keepsake line, and the DD-214 line. Type is 10 pt and does not go below 9 pt.

## 3.3.5 — 2026-12-20

Patch: notes footer.

- **Footer:** the left side reads “214V · ver.” plus the version. The right side reads “page N of M”.

## 3.3.4 — 2026-12-20

Patch: Service Summary count.

- **Service Summary:** the award total again counts every award on the rack, including good conduct. The Good Conduct Medal is not named, and the highest rank is not stated.

## 3.3.3 — 2026-12-20

Minor: plate and notes since 3.2.4. `version.json` moves with `APP_VERSION`.

- **Plate:** 0.25 in margin, no page border, 2×3 portrait with a black ribbon, bowed flag, three-line remembrance header, and the proposal footer. Marble stock is gone. Above the footer: we work from the DD-214 provided to us and accept no responsibility for its legitimacy or accuracy.
- **Notes:** pages after the plate read “page N of M pages”. Back links stay on screen and do not print. The Service Summary is one paragraph, with no Good Conduct Medal and no highest rank.
- **Preview:** one page height by default. Silhouette starts at the light print gray. The sidebar width can be dragged.

## 3.2.4 — 2026-12-16

Patch: header matches reference.

- **Header:** black text, tighter positions (k(68)/k(84)/k(96)), smaller sizes.

## 3.2.3 — 2026-12-16

Patch: header font halved.

- **Header:** title starts at 14pt, branch at 9pt, heavenly ranks at 7pt.

## 3.2.2 — 2026-12-16

Patch: tighter header, photo raised.

- **Header:** title at k(72), branch at k(92), heavenly ranks at k(108).
- **Photo:** raised to k(330).

## 3.2.1 — 2026-12-16

Patch: flag clear of header.

- **Flag:** smaller and higher so it no longer overlaps the title.
- **Header:** title, branch, and heavenly ranks spaced clear of the flag.

## 3.2.0 — 2026-12-16

Minor: header matches reference.

- **Header:** tighter spacing and lighter weight to match the reference SVG.

## 3.1.9 — 2026-12-16

Patch: lighter header.

- **Header:** font weights reduced (500 instead of 600/700) to match the reference.

## 3.1.8 — 2026-12-16

Patch: header clear of photo.

- **Header:** title, branch, and heavenly ranks lines moved up; photo starts lower so they no longer overlap.

## 3.1.7 — 2026-12-16

Patch: silhouette recolor.

- **Silhouettes:** all nine era/domain PNGs recolored from tan to grey.

## 3.1.6 — 2026-12-16

Patch: footer split.

- **Footer:** sponsor name on the left, disclaimer on the right (next to the QR square). Tribute line removed.

## 3.1.5 — 2026-12-16

Patch: header text.

- **Header:** “IN REMEMBRANCE OF” / “A VETERAN OF [BRANCH]” / “NOW IN HEAVENLY RANKS”.
- **Silhouette:** color is baked into the PNG assets. A grey recolor is a separate asset task.

## 3.1.4 — 2026-12-16

Patch: version string and oval placeholder.

- **Placeholder:** oval photo area is now a rectangle.
- **Version:** header shows 3.1.4.

## 3.1.3 — 2026-12-16

Patch: remove remaining oval and border.

- **Photo:** clip changed from ellipse to rectangle.
- **Border:** borderSVG() call removed.

## 3.1.2 — 2026-12-16

Patch: serve builder at root.

- **Root:** `index.html` is now the builder. No redirect.

## 3.1.1 — 2026-12-16

Patch: remove border and stock controls.

- **Border preset:** removed from state.
- **Page stock:** UI section removed.

## 3.1.0 — 2026-12-16

Minor: drop decorative layers.

- **Oval:** portrait frame removed; photo is a plain rectangle.
- **Marble / stock:** paper stock rendering removed from the plate.
- **Silhouette:** kept.
- **Flag:** previous flat SVG remains in the header.

## 3.0.2 — 2026-12-16

Patch: header flag.

- **Flag:** raster folded flag replaced with the approved flat SVG (bowed sides, rounded corners, navy field, white stars).

## 3.0.1 — 2026-12-16

Patch: cleanup and asset collection.

- **Labels:** remaining DD-214 block number references removed from slot definitions.
- **Assets:** Navy marksmanship ribbon SVGs collected from Wikimedia (base, Sharpshooter with S, Expert with E) for rifle and pistol. Not yet wired into the builder.
- **Repo:** loose reference files removed from root; `.gitignore` updated.

# Changelog

Versioning (semantic): bump the **patch** number for fixes, the **minor** number for new features, and the **major** number for layout changes that alter existing plates. The single source of truth is `APP_VERSION` in `build-tools/version.py`; `build-tools/build.py` injects it into the builder (sidebar header, `generator` meta tag, print/PDF title) and `build-tools/make_sw.py` puts it in the service-worker cache name. The version is never printed on the plate; from 1.0.1 it also appears in the footer of page 2 and later pages. Update this file, rebuild (`build.py`, then `make_sw.py`), commit, and tag `vX.Y.Z`.

## 3.0.0 — 2026-12-15

The plate is an In Memoriam certificate. Living-veteran controls, seals, suede, the border editor, service-counter narrative, header insignia, the signature block, and the page-2 QR are gone.

- **Plate:** marble fills the sheet inside the fixed black border. A folded flag sits above “In Memoriam” and one branch line, “Veteran of the United States” plus the branch, which shrinks to fit. The oval stays 2.00 × 3.00 in; the photograph pans and zooms inside it. The family picks one of nine silhouette scenes. Rank, name, optional nickname, and both date ranges shrink to fit. The narrative is only what the family writes. Its box and the decorations box trade height.
- **Decorations:** ribbons assemble at the top in branch order of wear; medals hang below. Ribbons, medals, and devices scale together down to miniature. Rank and warfare art can be added inside that area when asked. The Joint Meritorious Unit Award draws its gold frame.
- **Footer:** the disclaimer is fixed, in a lighter shade. The left mark is the certificate sponsor (logo, or initials for a family member). The QR is on the plate, half an inch, at the lowest error correction.
- **Export:** PDF is the copy that is built. The 300 DPI PNG is a picture of that plate. Page 2 maps the plate and keeps the family’s narrative and award notes.
- **Art:** `assets/marble.webp` is the paper. `assets/silhouettes/` holds the nine cells cut from the low-resolution sheet, with the white knocked out. The vector redraw of those scenes is still later.

## 2.2.5 — 2026-12-15

Patch: the rebuild finds the local Shadowbox checkout and embeds the medal art that checkout actually has.

- **Build path:** `build.py` no longer reads `/workspace/shadowbox-practice/repo`. It uses `SHADOWBOX_ROOT` when that is set, otherwise the `shadowbox` repo next to this one. Image libraries are listed in `build-tools/requirements.txt`; run the script with the repo `.venv`.
- **Medal photos:** miniature medals are taken from `src/art/medals/sheet/<id>.png` (the transparent whole-medal art Shadowbox uses). `public/medals/photo/<id>-front.webp` is still used when those files exist. The previous build left `medals` empty because that photo folder is not in this checkout.
- **Page script:** the scalloped plaque declared `const px` again inside `renderPlate`, which already uses `px` for the portrait. The browser rejected the script, so the page stayed blank. The plaque coordinates now go through the same `k()` scale as the rest of the plate.

## 2.2.4 — 2026-12-15

Patch: plate footer logo and QR squares from United as 1 mock-up.

- **Footer squares:** page 1 now draws a 0.5 in white square bottom-left for the sponsor logo and a matching square bottom-right for the QR code, matching the positions in the attached "united as 1 memorial plaque.svg" (≈0.69 in from left/right edges, ≈10.09 in down). Clean "Sponsor logo" / "QR" placeholders appear when no art or URL is set.
- Print note (page 2): page 1 is single-sided; explanation pages print duplex when they exceed one page.

## 2.2.3 — 2026-12-15

Patch: ribbon fabric weave overlay.

- **Ribbon weave:** drawn ribbons now carry the ribbon fabric weave overlay from the shadowbox repo (assets/ribbons/weave-mask.svg, copied from shadowbox public/ribbons/weave-mask.svg: 15 thin horizontal stripes at 15% black, stretched to each ribbon). It is painted inside the ribbon SVG, above the ribbon colours and sheen and below the devices, so it shows on screen, in the 300 dpi PNG export and in print/PDF. It applies to the page-1 ribbon rack, the unit / ribbon-only ribbons in miniature-medal mode, the page-2 map and the builder's ribbon lists. Miniature medal photos are unchanged, since their ribbons already show fabric. The overlay is embedded in the builder, so it stays offline and needs no external URL.
