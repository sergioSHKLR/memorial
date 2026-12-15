# Changelog

Versioning (semantic): bump the **patch** number for fixes, the **minor** number for new features, and the **major** number for layout changes that alter existing plates. The single source of truth is `APP_VERSION` in `build-tools/version.py`; `build-tools/build.py` injects it into the builder (sidebar header, `generator` meta tag, print/PDF title) and `build-tools/make_sw.py` puts it in the service-worker cache name. The version is never printed on the plate; from 1.0.1 it also appears in the footer of page 2 and later pages. Update this file, rebuild (`build.py`, then `make_sw.py`), commit, and tag `vX.Y.Z`.

## 2.2.4 — 2026-12-15

Patch: plate footer logo and QR squares from United as 1 mock-up.

- **Footer squares:** page 1 now draws a 0.5 in white square bottom-left for the sponsor logo and a matching square bottom-right for the QR code, matching the positions in the attached "united as 1 memorial plaque.svg" (≈0.69 in from left/right edges, ≈10.09 in down). Clean "Sponsor logo" / "QR" placeholders appear when no art or URL is set.
- Print note (page 2): page 1 is single-sided; explanation pages print duplex when they exceed one page.

## 2.2.3 — 2026-12-15

Patch: ribbon fabric weave overlay.

- **Ribbon weave:** drawn ribbons now carry the ribbon fabric weave overlay from the shadowbox repo (assets/ribbons/weave-mask.svg, copied from shadowbox public/ribbons/weave-mask.svg: 15 thin horizontal stripes at 15% black, stretched to each ribbon). It is painted inside the ribbon SVG, above the ribbon colours and sheen and below the devices, so it shows on screen, in the 300 dpi PNG export and in print/PDF. It applies to the page-1 ribbon rack, the unit / ribbon-only ribbons in miniature-medal mode, the page-2 map and the builder's ribbon lists. Miniature medal photos are unchanged, since their ribbons already show fabric. The overlay is embedded in the builder, so it stays offline and needs no external URL.
