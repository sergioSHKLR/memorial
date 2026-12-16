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
