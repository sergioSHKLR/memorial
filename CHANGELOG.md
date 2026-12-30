## v3k 12/26

- Living/Deceased switch under Service member, saved with the plate. Deceased stays the default. Living opens with “IN HONOR OF”, shows service dates only, explains the folded flag as an honour for service, and uses a title and file name for a living veteran. Switching keeps all typed entries.
- New sample record: “ETC Sergio Schickler · U.S. Navy”, loaded as Living, with his awards, ESWS and EXW insignia, four campaign streamers and the Navy chief collar rank pin.
- Optional third heading line, “NOW IN HEAVENLY RANKS”, under Plate heading. It is off by default, can be reworded, and is saved with the plate and in the page link. It is never shown for a living veteran.
- Battle streamers: when two campaigns have two streamers each, each campaign’s pair stays on one side. The higher-precedence campaign is on the viewer’s left, and phases run in chronological order.
- New optional upload, “Unit insignia (below rank)”, empty by default. The ETC Sergio Schickler sample shows the metal JCSE shield there.
- ETC Sergio Schickler sample: new portrait from 26 May 2025, replacing the 2019 profile photograph.

## v3j 12/26

- Keepsake footer: the version now shows without its date (“ver. 3j”). The builder header and this changelog keep the month and year.
- Ribbons: the gray outline added earlier is removed; ribbons have no outline. The pending-ribbon placeholder keeps its own border, and the gold unit-citation frames are unchanged.
- New builder toggle “Faux fabric ribbons” under Decorations, off by default (older saves and samples stay off). When on, the grosgrain weave is drawn over the ribbon colours and under the stars, frames and devices, on both stripe-drawn and repo-art ribbons, in the preview, the explanation pages and the PDF.
- New builder toggle “Space between ribbons” next to it, on by default (older saves and samples keep today's spacing). Turned off, ribbons sit flush side to side and row to row, at the same true-scale size, with short top rows still centred. It is a manual choice.
- Rank insignia: for enlisted grades E-2 to E-9 of the Army, Marine Corps, Air Force, Space Force and Navy (E-4 to E-9), the rank position now shows one metal collar rank pin instead of the sleeve or rating badge, chosen by branch, pay grade and rank title. Each enlisted rank device, including the earlier enlisted art still used for the Coast Guard, Navy E-2 and E-3 and all E-1, fits inside a 1.5 × 1.5 in box with its aspect kept, and the decorations group closes up around it. A rank image supplied by the user, and officer and warrant devices, stay as before. The rank explanation for the pins describes the collar rank insignia and says it is shown larger than actual size.
- SOC sample: the Global War on Terrorism Expeditionary streamer is turned off, leaving his four Iraq campaign streamers, two on each side. The ribbon stays.
- The “Load sample rack” button is removed. Samples load only from the “Sample record” drop-down, which still asks before replacing unsaved entries.

## v3i 12/26

- Gold, bronze and silver stars: the odd/even shading is replaced by real directional light from the top left, 36° above horizontal. Each of the ten facets gets its own flat color from its Lambertian N·L on a dark-to-light ramp for its metal, so the two sides of every point differ and the upper-left facets are lightest. Kyle's gold keeps base #c9a449 and highlight #e6cf85, with a darker shadow #7d5f1c; bronze stays in the dark oak-leaf family (#8a5225 to #3a2009).
- “V”, oak leaf clusters and “E” devices: simple flat light/shadow bevel under the same top-left light, same silhouettes and sizes. Outlines on these devices are thin and a darker shade of their own metal.
- Ribbons: the dark outline is removed; ribbons stay flat. Ribbons with white outer stripes (such as the Bronze Star) get a light-gray hairline (#c4c4c4) so they still read on the white page.
- Block “E”: the bevel shift was scaled wrongly, which left a stray bright block on the middle arm. The Battle and Expert E now have one clean silver bevel lit from the top left, and the small E inside the wreathed E uses the same bevel.
- Gold SEAL Trident: the near-black lines of the existing artwork are now dark gold (#5f4a14), shaded by darkness so anti-aliased edges stay smooth. The gold fills and transparency are unchanged.
- Ribbons with a white or near-white outer stripe now get the light-gray hairline on every white edge, including when only one side is white.
- Navy Rate drop-down under Pay grade in Rank insignia: None, ET (vector) and SO (raster). It shows for Navy E-4 and up; a pay grade without finished badge art keeps the plain rank and shows a note. The SOC sample uses Rate SO.
- Portrait feather slider (0–100%, default 0). Above 0 the frame and white backing are removed so no rectangle shows around the softened photograph; 0 is unchanged.
- Radial silhouette fade now runs from 100% at the center to 0 at the outer left and right, centered on the ground line: the upper half reaches 0 well above the heads, so the heads stay visible, and the lower half reaches 0 at the bottom of the curtain. The thin hairlines at the left and right ends of the curtain are removed.
- Print tip: removed from the keepsake PDF and shown beside the Print / Save PDF button in the builder.
- SOC sample: “USN” removed after the name.
- Page 2: “A note on military decorations” now comes between the map and key and the Narrative, so the note and the Narrative sit together on page 2.

## v3h 12/26

- New “Sample record” drop-down under the sidebar buttons: MSG Roy P. Benavidez · U.S. Army, or SOC Christopher S. Kyle · U.S. Navy. The list is data-driven so later samples (Police, Fire, EMS) can be added.
- The SOC sample loads his full record: dress-blues portrait, CPO rating badge with the SO mark, gold SEAL Trident, 12 ribbons, five campaign streamers with Iraq phase names, narrative and Gulf-era ground silhouette.
- Loading a sample asks for confirmation first if the current plate has unsaved edits. The first load is unchanged (blank plate), and “Load sample rack” still loads the Benavidez sample.
- The SOC sample matches the finished Kyle keepsake: muted gold stars (#c9a449, highlight #e6cf85), dated and correctly matched Iraq campaign phase explanations, and the laser-print note at the end of the explanation pages.

## v3f 12/26

- Ribbon faux-fabric weave restored on every drawn ribbon.
- Rank art synced to nametag v.1i (Navy chief badges: gold chevrons and rocker, silver eagle).
- One battle streamer per campaign star; choosing a phase adds it after the campaign name instead of replacing it.
- Faceted bronze, gold and silver stars; redrawn oak leaf clusters; block and wreathed E devices.
- The decorations band now follows the narrative; streamers run the full height of the band.
- Removed the Sponsor type dropdown under Footer.
- Removed the gray border from the version and QR squares.
- Sample rack: National Defense Service Medal now uses its own ribbon (it was drawing the Navy Distinguished Service Medal).
- The Navy “E” Ribbon on the sample rack now uses its catalog recipe instead of a placeholder.

## v3e 12/26

- Removed the Page stock section (the page is always white).
- The narrative can be edited in the sidebar; Reset to auto restores the DD-214 summary. Saved in the plate JSON.
- Page 1 plate rebuilt to match the reference certificate: white header, gray lower panel, silhouette band with clear flanks, rectangular portrait with In Memoriam corner ribbon, narrative and decorations boxes, version stamp, footer line and QR square.
- Rank insignia moved into the decorations box.
- Ported from local-wip: vertical placement controls (layoutY / layoutLock), mourning sash controls (defaults match the reference), and the bowed folded flag.
- Removed the one-off medal and ribbon art from shadowbox; every award is drawn from the awards recipe catalog.
- Each tool-backed sidebar section shows the pinned tool version.
- Nothing is vendored from shadowbox any more: devices are flat SVG shapes, the sample record is text only, and ribbon weave, sheen and finished insignia renders are gone.
- Decorations box: rank device left of the ribbons, warfare and rating uploads to the right, battle streamers hanging vertically on both edges, pointed grommet end up.
- Narrative and decorations box outlines show only with Guides on; Guides are now off by default.
- Sidebar cleanup: removed the helper paragraphs under Branch, Service member, rank art, silhouette Opacity, the narrative split, Footer and Page 2 notes.
- Rank insignia: removed the show/hide checkbox and the Use automatic button; the rank device always sits left of the ribbons in the decorations box, and the portrait flanks stay clear.
- Removed the duplicate Pay grade field from Narrative; the pay grade comes from the Rank insignia selector.
- Footer: removed the tribute line controls and the City and State fields. Page 2 notes: removed the service summary checkbox.
- Removed the Export section (guides checkbox and Pages selector). Printing always makes the plate and explanations, with guides off; saved plates that had guides on now open with guides off.
- App title uses Inter; the header reads “Memorial Shadowbox Builder v3e 12/26” and the browser tab title drops “300 DPI”.

## v3b 12/26 — 2026-12-20

### Changed
- Page 1 footer is one subdued watermark line plus QR (no sponsor logo): “Sponsored by {name} | Compiled from provided DD-214, not official, nor responsible for accuracy or legitimacy.”

## v3d 12/26

- Pinned upstream sources in `build-tools/sources.lock.json`; `build-tools/sync_sources.py` vendors nametag ranks, the awards ribbon catalog, shadowbox artwork and a generated `streamer-core.js` into `assets/vendor/`. Builds no longer need a sibling shadowbox checkout.
- Rank insignia load automatically from service branch and pay grade (enlisted, warrant, officer), shown beside the portrait, with a manual override.
- Flat battle streamers for Block 13 campaign awards, with a picker and a page 2 explanation.
- Service worker caches the vendor files; rank art is cached in the background.
- Fixed: the builder stopped at load on v3c (blank plate) because the catalog's diagonal AFCA ribbon recipe has no stripe list. AFCA now shows as not yet drawn.
- The “← Back” links now appear in the printed PDF (they were hidden by the print style).
- Shadowbox artwork and sample data move to the current pinned commit (portrait, sample award notes, badge art).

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
## v3c 12/26 — 2026-12-21

### Changed
- Embedded the pinned 150-record shared Awards ribbon catalog, including 149 confirmed recipes.
- Kept `UNM` explicitly pending and preserved unknown saved rack IDs/devices without silent filtering or cross-ID substitution.
