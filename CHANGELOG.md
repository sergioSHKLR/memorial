# Changelog

Versioning (semantic): bump the **patch** number for fixes, the **minor** number for new features, and the **major** number for layout changes that alter existing plates. The single source of truth is `APP_VERSION` in `build-tools/version.py`; `build-tools/build.py` injects it into the builder (sidebar header, `generator` meta tag, print/PDF title) and `build-tools/make_sw.py` puts it in the service-worker cache name. The version is never printed on a plate or explanation page. Update this file, rebuild (`build.py`, then `make_sw.py`), commit, and tag `vX.Y.Z`.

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
