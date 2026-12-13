# Memorial Shadowbox Builder

An interactive, single-file web app for building a **Memorial Shadowbox** keepsake for a service member: a visual tribute plate (branch and Department seals, name, rank insignia, rating mark and warfare devices, photo, service counters, ribbon rack and medals) followed by plain-language explanation pages with internal "Back" links, all exported as a self-contained PDF. Optionally, it can also help reproduce a clean DD-214 page from redacted member data.

## Use it

Just open **`memorial-shadowbox-builder.html`** in any modern browser (double-click the file). It is fully standalone and works offline: all graphics, logic and the PDF engine are embedded, and nothing is uploaded anywhere. Enter the member's data, or click **Load Practice Preset** to see a worked example, then export the PDF.

`index.html` simply redirects to the builder so the folder can be served as-is (for example with GitHub Pages).


## Included graphics (`assets/`)

`assets/` holds the full-resolution original PNGs (transparent backgrounds):

- `seal-dept-of-war.png` — Department of War seal, the default **left** seal on the plate.
- `seal-navy.png`, `seal-army.png`, `seal-usmc.png`, `seal-usaf.png`, `seal-ussf.png`, `seal-uscg.png` — branch seals. The default **right** seal follows the Branch selector; uploading a file in the Right seal slot overrides it, and Clear restores the built-in seal.
- `folded-flag.png` — folded memorial flag (apex up, blue star field), used in the Flag-Capped Colophon and Triangular Flag-Case QR treatments.

`build.py` embeds crisp resized copies (600 px, WebP with alpha) of these files into the single-file builder, so the originals stay untouched and the builder remains standalone.

## Rebuild it

`build-tools/` contains the sources used to produce the single-file builder:

| File | Purpose |
| --- | --- |
| `build-tools/template.html` | The builder source with placeholders for embedded assets and the award list. |
| `build-tools/awards.txt` | Award/ribbon catalog and plain-language descriptions. |
| `build-tools/build.py` | Inlines the graphics and award data into the template and writes `memorial-shadowbox-builder.html`. |
| `build-tools/check_links.py` | Checks an exported PDF for internal link annotations, named destinations, and the absence of external URIs: `python3 build-tools/check_links.py file.pdf`. |

To rebuild:

```sh
python3 build-tools/build.py
```

Note: `build.py` reads its template, award list and `../assets` relative to its own folder, but still reads the ribbon, device, insignia and portrait graphics and `src/data/awards.json` from the shadowbox asset repository using absolute local paths (`/workspace/shadowbox-practice/repo/...`). That asset repository is not included here, so adjust the paths at the top of `build.py` to point at your copy of the assets (Python 3 with Pillow is required for some image dimensions).
