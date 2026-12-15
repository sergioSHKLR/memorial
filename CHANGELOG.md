# Changelog

Versioning (semantic): bump the **patch** number for fixes, the **minor** number for new features, and the **major** number for layout changes that alter existing plates. The single source of truth is `APP_VERSION` in `build-tools/version.py`; `build-tools/build.py` injects it into the builder (sidebar header, `generator` meta tag, print/PDF title) and `build-tools/make_sw.py` puts it in the service-worker cache name. The version is never printed on the plate; from 1.0.1 it also appears in the footer of page 2 and later pages. Update this file, rebuild (`build.py`, then `make_sw.py`), commit, and tag `vX.Y.Z`.

## 2.2.3 — 2026-12-15

Patch: ribbon fabric weave overlay.

- **Ribbon weave:** drawn ribbons now carry the ribbon fabric weave overlay from the shadowbox repo (assets/ribbons/weave-mask.svg, copied from shadowbox public/ribbons/weave-mask.svg: 15 thin horizontal stripes at 15% black, stretched to each ribbon). It is painted inside the ribbon SVG, above the ribbon colours and sheen and below the devices, so it shows on screen, in the 300 dpi PNG export and in print/PDF. It applies to the page-1 ribbon rack, the unit / ribbon-only ribbons in miniature-medal mode, the page-2 map and the builder's ribbon lists. Miniature medal photos are unchanged, since their ribbons already show fabric. The overlay is embedded in the builder, so it stays offline and needs no external URL.

## 2.2.2 — 2026-12-14

Patch: 3D Department of War seal.

- **Full color:** the Department of War seal is now Sergio's 3D realistic render (assets/seal-dept-of-war-3d.webp, 900 px), matching the 3D branch seals. Its background was already transparent, so no cut-out was needed.
- **Navy tone and Grayscale:** now made from the same 3D render, which matches the branch seals treated the same way better than the flat seal.
- **Outline:** unchanged, uses the mono line art assets/crest-line/DOW.svg made from the flat seal.

## 2.2.1 — 2026-12-14

Patch: Department of War seal supplied by Sergio.

- **DOW seal art:** the builder's Department of War seal is now Sergio's flat full-colour seal (assets/seal-dept-of-war.png, 960 px). Full colour, Navy tone and Grayscale crest styles are made from it at build time (600 px WebP, about the same size as the other seals).
- **DOW mono line art (Outline style):** assets/crest-line/DOW.svg replaces the traced stand-in. It is made from that flat seal: colour regions quantised and traced with potrace, dark regions (navy ring with the lettering knocked out, eagle, wreath) filled and light regions (gold rims, stars, rays, arrows, head) outlined, all in currentColor with an outline of about 2.5 px at the 300 dpi export, so it sits at the weight of the mono branch seals. Lettering stays legible at 1.15 in.
- His realistic 3D DOW render is stored as assets/seal-dept-of-war-3d.webp (900 px) for a possible realistic variant; the builder does not use it yet.

## 2.2.0 — 2026-12-14

Minor: insignia box, rank display (sleeve badge), branch border colours, "Veteran of the United States <Branch>" header, mono crests. Unreleased 2.1.1 is folded in here.

- **Mono outline crests (Outline style):** mono outline versions of Sergio's seal SVGs for NAVY, ARMY, USMC, USAF, USCG, USSF and DHS (assets/crest-line/<KEY>.svg). Every visible shape keeps its path, with no fill and a single stroke in currentColor, 4 px at the 300 dpi export (0.96 pt). Default crest style stays Navy tone, because the 4 px outline is heavy at 1.15 in.
- **Department of War crest:** Sergio did not send a DOW SVG (the SVGs he sent are the six branch seals, one Army duplicate, the DHS seal and layout drawings). Until he does, Outline uses a stand-in traced from the builder's DOW seal PNG: colour regions traced with potrace and their outlines stroked in currentColor, saved as assets/crest-line/DOW.svg. It is darker and closer in weight to the mono branch seals than the old faint edge trace. Replace that file with his art and rebuild.
- **Crest tint:** Outline crests take the outer border colour when it is dark; when the outer line is light or gold (Army, Marine Corps, Air Force, Space Force branch colours) they take the inner line colour if that is dark, otherwise near-black, so they stay legible on cream.
- **Department seal by branch:** Department of War for Army, Navy, USMC, USAF and USSF; DHS for the Coast Guard. A "Department seal" selector (Auto / Department of War / DHS) overrides it. DHS art is Sergio's SVG.
- **Insignia box:** the right 1.6 x 2.4 in box holds the specialty mark (real size, on top), then the warfare / qualification pins stacked below, scaled to fit, plus an optional shoulder cord / aiguillette / fourragère (off by default; upload its art in Imported Graphics, labeled placeholder until then). The decorations area now holds only ribbons, medals and unit awards, so the medals are drawn larger (Auto scale k 0.44 before, 0.57 now, for Sergio's record). A pin slot without art can show a labeled placeholder via "Show a labeled placeholder here when no art is uploaded" in Imported Graphics.
- **Rank display:** new option for the left box. Auto shows the sleeve / rating badge for enlisted (E-1 to E-9) and the collar device for officers and warrant officers; Collar device or Sleeve badge override it. With the sleeve badge, the right box holds the pins (and cord); the specialty mark is left out unless "show specialty with sleeve badge" is on. Navy ET petty officers and chiefs use the real rating badges from the shadowbox repo (Sergio's CPO ET badge: 1.34 in wide, about 41% of the real 3 1/4 in). Other branches and Navy grades use enlisted sleeve insignia copied from Sergio's nametag repo (assets/sleeve/, see SOURCE.txt). Grades that wear no sleeve insignia show a "No sleeve insignia at this grade" note. Page 2 explains the sleeve badge.
- **Border colours per branch** (from Sergio's colourway drawings): Coast Guard red #cc0000 / blue #1155cc; Marine Corps gold #bf9000 / red #cc0000; Army gold #bf9000 / black #000000; Air Force light gray #cccccc / blue #1155cc; Space Force light gray #cccccc / dark blue #073763; Navy keeps navy #16263b / gold #c9a23f; All black is now #000000 / #000000. "Branch colours" and Auto pick by branch.
- **Border weight:** both lines are now 4.0 layout units = 12.5 px at 300 dpi = 3 pt, as in his drawings (before: outer 7 px, inner 3.5 px). This changes existing plates.
- **Header:** new Header layout "IN MEMORIAM / Veteran of the United States <Branch> / motto" and a living wording preset "Veteran of the United States <Branch>".

## 2.1.0 — 2026-12-14

Minor: new portrait and header options, crest styles. (Builds on the unreleased 2.0.0 certificate.)

- **In Memoriam portrait:** with In Memoriam on, the portrait is a 2.6 x 3.1 in oval with a thin black rule (width control, default 1.25 pt, 0.5 to 3 pt). The satin band is removed. With In Memoriam off the portrait stays the 2 x 3 in rectangle. The flanking rank and specialty boxes stay at real size and follow the portrait edges.
- **Photo position:** in both shapes, drag the photo on the page-1 preview to pan, use the mouse wheel or the Photo zoom slider (1 to 4x) to zoom, double-click or Reset / Fit to refit. The photo always covers the frame (no empty edges). Zoom and offset are saved in the JSON file, and print, PDF and the 300 dpi PNG use the same crop. The drag overlay and its hint are builder-only and never printed.
- **Header wording:** the opening line is now an editable field with wording presets. Default is chosen by the In Memoriam switch: "In Memoriam" (on) or "Proudly Served in the" (off); other presets "A Tribute to a Veteran of the" and "Veteran of the". The Auto button returns to the switch default. None of the presets uses "honor", "service" or "grateful", so the closing line is not repeated. Old files with "In Honor of Faithful Service in the" move to the new default.
- **Header layout:** Auto (In Memoriam: opening line large over the branch name; living: opening line small over a large branch name), or force either layout.
- **Crest style:** Full color, Navy tone (new default), Grayscale, or Outline. Variants of the real seals are made at build time. Outline uses line art when supplied: drop DOW.svg, NAVY.svg (also ARMY, USMC, USAF, USSF, USCG; .png/.webp) into assets/crest-line/ and rebuild, or upload art per side in the builder. Until then Outline is an edge trace of the real seal. Custom uploaded seals are shown as-is.
- Border default unchanged (Auto: black for In Memoriam, branch colors for living).

## 2.0.0 — 2026-12-14

Major: page 1 is redesigned, so existing plates render differently.

- **Flat certificate page 1 (Sergio's layout):** the faux shadowbox (suede mat, bevels, awards stage) is replaced by a flat certificate on cream stock, following Sergio's drawing (layout.svg, 816 x 1056 at 96 px/in). Header: Department of War seal, "IN HONOR OF FAITHFUL SERVICE IN THE" / branch / motto, branch seal (1.15 in circles). Row: rank box | 2 x 3 in photo | specialty box (boxes 1.6 x 2.4 in, vertically centred, 0.25 in gaps, no panels). Then the rank and full name, the nickname/callsign in italics, life dates (when entered) and service dates; the condensed narrative; the decorations; the closing line and sponsor line.
- **Flanks at real size:** the rank box shows the collar device at its official size when the record matches a rule in collar-sizes.json (Navy CPO anchor 1.00 in), otherwise at the size set in Imported Graphics. The specialty box shows the rating/specialty mark only (practice ET mark 0.92 in; no official size published). ESWS now appears only in the decorations. Missing artwork shows a labeled placeholder. The ET mark uses a new higher-contrast finished raster (finished/rating-strong.png).
- **Decorations:** miniature medals in precedence order (real medal photos; labeled outline placeholders when art is missing or its devices do not match the record), unit/ribbon-only awards as a small ribbon row, the primary warfare pin above and the others below. Auto picks the largest scale and balanced row layout (Table 5-3-1 style, short row on top) that fits the space. A "Ribbon rack" mode is kept. New **Decorations scale** slider with an Auto reset, measured against true miniature size (2.25 in from the top of the ribbon to the bottom of the medal) and clamped so page 1 never overflows.
- **Narrative / decorations split:** one shared slider with an Auto reset (builder only, never printed), clamped so the narrative fits at 9 pt or more and the decorations keep their minimum size. The narrative picks the largest size from 12 to 9 pt that fits its block.
- **Border:** two-line notched double rule with outer and inner width and colour controls and presets: All black (default when In Memoriam is on) and Branch colours (default when living; from the existing branch data, e.g. Navy navy + gold, Army rifle green + gold, Coast Guard blue + scarlet). The In Memoriam switch picks the preset; choosing a preset or colour overrides it.
- **In Memoriam band:** shorter (about 30% shorter across the corner than the round-3 mockup) and still clipped to the photo opening.
- **Closing line:** new default "On behalf of a grateful community, we honor his/her selfless service to our country.", with a Pronoun control (his / her / their) that replaces "his/her". Saved files with the old default get the new one.
- **Page 2:** the numbered map is the new page 1 automatically; numbering follows the plate's reading order. The QR with "Scan with Smartphone for Digital Copy" stays on page 2. FORM 214V and the version stay on page 2+ only.
- The v1 page-1 controls (backing, suede, bevel and mat styles, stage height, cutout size, pin layout, frame and outline) are hidden; their saved values are kept but no longer used.
- Fix: the 300 dpi PNG export now embeds the local web fonts (font URLs are resolved against fonts/fonts.css).

## 1.1.0 — 2026-12-14

- **Two-stripe mat bevel (default):** every cutout (portrait, right badge/collar cutout, awards stage and both round seal windows) now has one 21 px beveled mat edge lit from the top left: four plain mat-colour faces with mitered seams and a thin black outline, two stripes painted into the mat in the branch accent colours (main stripe about a third in from the outer edge, thin stripe near the inner edge, 3 px of mat between), then a per-face shade mask drawn over the stripes (top white 10%, left white 7%, bottom black 14%, right black 28%). Circles use the same order with a radial mask lit from the top left. The bevel width is unchanged, so the 2 x 3 in layout does not move.
- New **Bevel style** control (Two-stripe / Classic gold), stripe on/off for the thin stripe, color pickers with "Use branch colors", and width sliders (main 4 to 8 px, thin 2.5 to 5 px; never below 1 pt / 0.6 pt). The bevel only widens beyond 21 px if the widths ever need it. Classic gold keeps the earlier rendering.
- **QR (page 2):** Center Mark, Module Style and Frame Style dropdowns removed. The QR is always Classic Crisp modules, no center mark, Archival Colophon frame. Older saved files with other QR options load cleanly and fall back to this. The folded-flag artwork is no longer embedded.
- **QR caption:** the default is now "Scan with Smartphone for Digital Copy" (still editable). A saved file with the old default gets the new one; a custom caption stays.
- **In Memoriam sash:** clipped to the photo opening (inside the bevel), re-centred on the clipped corner, and made thicker (76 px) with a larger label so it fits with padding.

## 1.0.1 — 2026-12-14

- **Form 214V:** page 2 and every later explanation page now carry a small form identifier in the bottom margin, "FORM 214V" at the left and the version (v1.0.1) at the right. Page 1 (the plate) stays clean. The footer is drawn with CSS page margin boxes, so it never collides with the explanations or the pagination.
- **Condensed page-1 summary:** no longer repeats the rank, full name, branch or service dates, which are already shown in the heading, the dates line and the header. It starts with the service length, using the short rank and last name, for example "Chief Schickler's service totals twenty years, eight months and one day, …". The full page-2 summary is unchanged.
- **Cutouts 2:3:** the portrait and right cutouts are 2:3 (2 × 3 in) instead of 4:5. Auto prefers 2.00 × 3.00 in and grows proportionally on lighter records. The minimum vertical gaps were reduced from 0.25 in to 0.18 in so Sergio's preset reaches 2 × 3, and compact mode no longer lowers the footer.
- **Header:** the title line ("In Honor of Faithful Service in the") and the motto are larger (about +37% and +32%); the branch name stays the largest line.
- Version rule: the version may also print in the page-2+ footer.

## 1.0.0 — 2026-12-14

First tagged release of the Memorial Shadowbox Builder.

- **Page 1, three columns:** portrait cutout, a centered column with the bold rank / full name heading, service dates and the plain-language service summary, and the rating-badge (or collar + rating) cutout. Cutout size is Auto (largest that fits) or Manual; seal clearance and the 10.5 in page limit are enforced.
- **Title line:** an editable, switchable dedication line above the branch name, default "In Honor of Faithful Service in the" (the default is the `DEFAULT_TITLE` constant in the template). Header order: title, branch name, motto.
- **Realistic insignia finish (default) or Flat:** collar devices and warfare pins get a metal finish, and Navy rating badges an embroidery finish, rendered at 300 dpi by `build-tools/finish_svg.py` (Pillow / numpy / scipy / cairosvg). The finished rasters are cached in `build-tools/finished/` and embedded in the single-file builder, so the app stays offline-capable. Your own uploaded art is never altered.
- **Warfare pins:** "Above & below" (default: primary centered above the ribbons, secondary below; 1 pin above only; 3 pins = two above and one below) or "Side by side above". If above & below cannot fit the page, the builder falls back to side by side automatically and says so. The ribbon window hugs the rack.
- **Signature line is off by default** (toggle plus name, title and date fields); the closing tribute and the "Prepared by" sponsor line stay.
- **Page 2:** numbered map and key in reading order (including the title line and the pins above / below the ribbons), plain-language explanations for every element, working ← Back links, all links internal.
- **Service summary** in plain language, on page 1 and page 2.
- **Rating badges:** Navy E-4 to E-7 patches, red or gold by Good Conduct count; none for officers and warrant officers.
- **Awards:** ribbon rack at actual size with devices, optional medal photos (split / medals-only modes), per-branch precedence.
- **Branch heritage suede, cutout mats with bevel accent lines**, branch and Department of War seals, DD-214 data entry, save / load JSON, 300 dpi PNG and vector PDF export.
- **Installable PWA:** manifest, icons, vendored fonts and an offline service worker.
