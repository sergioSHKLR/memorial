#!/usr/bin/env python3
"""Stamp visible-on-screen, non-printing "<- Back" pills onto Pages 2+ of an exported memorial PDF.

Usage: python3 build-tools/stamp_backlinks.py INPUT.pdf OUTPUT.pdf

The builder's Chrome export already carries invisible internal back-links on Pages 2+:
each explanation card header (and the Page 2 watermark map) links to the plate anchor
"page-1-plate". Chrome cannot draw something on screen that is omitted from print, so this
post-processor adds, for every card-header back-link, a pair of annotations on the same
pill rectangle:
  * a /Subtype /Stamp with /F 64 (bit 7 ReadOnly set; bit 3 Print, bit 2 Hidden and bit 6
    NoView clear) and /AP /N drawing a vector "<- Back" pill (rounded box, drawn arrow,
    Helvetica-Bold "Back"). Stamp appearances are drawn on screen by Chrome PDFium, Preview,
    Safari, Firefox PDF.js, Acrobat and PyMuPDF, unlike appearances on Link annotations,
    which most of those viewers ignore. Because Print is clear it never prints.
  * a /Subtype /Link with /F 0, /Border [0 0 0] and /A << /S /GoTo /D [page1 /Fit] >>, added
    AFTER the stamp so it is on top for hit-testing and clicking the pill jumps to Page 1.
Both carry /Name /Vet2VetBackPill so re-runs strip earlier pills (including the older
Link-with-appearance pills marked /MemorialBackPill) instead of duplicating them.
The large watermark-map back-link (taller than CARD_MAX_HEIGHT) gets no pill.
Requires pypdf.
"""
import sys
from pypdf import PdfReader, PdfWriter
from pypdf.generic import (
    ArrayObject, DictionaryObject, FloatObject, NameObject, NumberObject,
    DecodedStreamObject, IndirectObject, TextStringObject,
)

BACK_DEST = "page-1-plate"
STAMP_MARK = "/MemorialBackPill"  # older Link-with-appearance pills
PILL_NAME = "/Vet2VetBackPill"
CARD_MAX_HEIGHT = 35.0  # pt; card header links are ~16.6 pt tall, the map link ~390 pt

# Pill geometry, matching the builder's .exp .back style (7.5pt bold, padding 1px 7px, 1px border).
FONT_SIZE = 7.5
PAD_X = 5.25          # 7px
BORDER = 0.75         # 1px
PILL_H = 12.82        # measured builder pill height (17.09px)
ARROW_W = 6.0
ARROW_GAP = 2.6
RADIUS = 9.0 * 0.75   # 9px, capped at half height
FILL = (0xFF / 255, 0xFD / 255, 0xF8 / 255)   # #fffdf8
STROKE = (0xD6 / 255, 0xC7 / 255, 0xA1 / 255) # #d6c7a1
TEXT = (0x7A / 255, 0x5D / 255, 0x1F / 255)   # #7a5d1f

# Helvetica-Bold advance widths (per 1000 units) for the letters used.
HELV_BOLD = {"B": 722, "a": 611, "c": 556, "k": 611}


def text_width(s, size=FONT_SIZE):
    return sum(HELV_BOLD[ch] for ch in s) * size / 1000.0


def pill_size():
    w = BORDER + PAD_X + ARROW_W + ARROW_GAP + text_width("Back") + PAD_X + BORDER
    return w, PILL_H


def rounded_rect_path(x, y, w, h, r):
    k = 0.5523 * r
    x2, y2 = x + w, y + h
    return " ".join([
        f"{x + r:.3f} {y:.3f} m",
        f"{x2 - r:.3f} {y:.3f} l",
        f"{x2 - r + k:.3f} {y:.3f} {x2:.3f} {y + r - k:.3f} {x2:.3f} {y + r:.3f} c",
        f"{x2:.3f} {y2 - r:.3f} l",
        f"{x2:.3f} {y2 - r + k:.3f} {x2 - r + k:.3f} {y2:.3f} {x2 - r:.3f} {y2:.3f} c",
        f"{x + r:.3f} {y2:.3f} l",
        f"{x + r - k:.3f} {y2:.3f} {x:.3f} {y2 - r + k:.3f} {x:.3f} {y2 - r:.3f} c",
        f"{x:.3f} {y + r:.3f} l",
        f"{x:.3f} {y + r - k:.3f} {x + r - k:.3f} {y:.3f} {x + r:.3f} {y:.3f} c",
        "h",
    ])


def appearance_stream(writer):
    w, h = pill_size()
    r = min(RADIUS, h / 2)
    inset = BORDER / 2
    cy = h / 2
    ax0 = BORDER + PAD_X
    ax1 = ax0 + ARROW_W
    head = 2.3
    tx = ax1 + ARROW_GAP
    # Vertically centre the cap height (~0.72 em) of the text.
    ty = cy - FONT_SIZE * 0.36
    ops = [
        "q",
        f"{FILL[0]:.4f} {FILL[1]:.4f} {FILL[2]:.4f} rg",
        f"{STROKE[0]:.4f} {STROKE[1]:.4f} {STROKE[2]:.4f} RG",
        f"{BORDER:.3f} w",
        rounded_rect_path(inset, inset, w - BORDER, h - BORDER, r - inset),
        "B",
        f"{TEXT[0]:.4f} {TEXT[1]:.4f} {TEXT[2]:.4f} RG",
        "0.9 w 1 J 1 j",
        f"{ax0:.3f} {cy:.3f} m {ax1:.3f} {cy:.3f} l",
        f"{ax0 + head:.3f} {cy + head:.3f} m {ax0:.3f} {cy:.3f} l {ax0 + head:.3f} {cy - head:.3f} l",
        "S",
        "BT",
        f"{TEXT[0]:.4f} {TEXT[1]:.4f} {TEXT[2]:.4f} rg",
        f"/HelvB {FONT_SIZE} Tf",
        f"{tx:.3f} {ty:.3f} Td (Back) Tj",
        "ET",
        "Q",
    ]
    stream = DecodedStreamObject()
    stream.set_data("\n".join(ops).encode("ascii"))
    font = DictionaryObject({
        NameObject("/Type"): NameObject("/Font"),
        NameObject("/Subtype"): NameObject("/Type1"),
        NameObject("/BaseFont"): NameObject("/Helvetica-Bold"),
        NameObject("/Encoding"): NameObject("/WinAnsiEncoding"),
    })
    stream.update({
        NameObject("/Type"): NameObject("/XObject"),
        NameObject("/Subtype"): NameObject("/Form"),
        NameObject("/FormType"): NumberObject(1),
        NameObject("/BBox"): ArrayObject([FloatObject(0), FloatObject(0), FloatObject(round(w, 3)), FloatObject(round(h, 3))]),
        NameObject("/Resources"): DictionaryObject({
            NameObject("/Font"): DictionaryObject({NameObject("/HelvB"): writer._add_object(font)}),
            NameObject("/ProcSet"): ArrayObject([NameObject("/PDF"), NameObject("/Text")]),
        }),
    })
    return writer._add_object(stream), w, h


def dest_page_index(reader, dest):
    """Resolve a link annotation's target page index (0-based) or None."""
    d = dest.get("/Dest")
    if d is None and "/A" in dest:
        a = dest["/A"].get_object()
        if a.get("/S") == "/GoTo":
            d = a.get("/D")
    if d is None:
        return None
    if isinstance(d, ArrayObject):
        ref = d[0]
        if isinstance(ref, IndirectObject):
            for i, p in enumerate(reader.pages):
                if p.indirect_reference and p.indirect_reference.idnum == ref.idnum:
                    return i
        try:
            return int(ref)
        except Exception:
            return None
    name = str(d)
    try:
        named = reader.named_destinations
    except Exception:
        named = {}
    nd = named.get(name) or named.get(name.lstrip("/"))
    if nd is None:
        return None
    return reader.get_destination_page_number(nd)


def is_back_link(reader, annot):
    if annot.get("/Subtype") != "/Link":
        return False
    d = annot.get("/Dest")
    if d is not None and str(d).lstrip("/") == BACK_DEST:
        return True
    return dest_page_index(reader, annot) == 0 and "/AP" not in annot and d is not None


def main(src, dst):
    reader = PdfReader(src)
    writer = PdfWriter(clone_from=reader)
    if len(writer.pages) < 2:
        sys.exit("PDF has no Pages 2+; nothing to stamp.")
    page0 = writer.pages[0].indirect_reference

    # Drop pills from an earlier run.
    removed = 0
    for page in writer.pages:
        annots = page.get("/Annots")
        if not annots:
            continue
        keep = ArrayObject()
        for ref in annots.get_object():
            o = ref.get_object()
            if STAMP_MARK in o or str(o.get("/Name", "")) == PILL_NAME:
                removed += 1
            else:
                keep.append(ref)
        page[NameObject("/Annots")] = keep

    ap_ref, pw, ph = appearance_stream(writer)
    stamped = []
    for pi in range(1, len(writer.pages)):
        page = writer.pages[pi]
        annots = page.get("/Annots")
        if not annots:
            continue
        for ref in list(annots.get_object()):
            a = ref.get_object()
            if not is_back_link(reader, a):
                continue
            x0, y0, x1, y1 = [float(v) for v in a["/Rect"]]
            x0, x1 = min(x0, x1), max(x0, x1)
            y0, y1 = min(y0, y1), max(y0, y1)
            if (y1 - y0) >= CARD_MAX_HEIGHT:
                continue  # watermark map
            cy = (y0 + y1) / 2
            rect = [x1 - pw, cy - ph / 2, x1, cy + ph / 2]
            rect_arr = lambda: ArrayObject([FloatObject(round(v, 3)) for v in rect])
            goto = lambda: DictionaryObject({
                NameObject("/S"): NameObject("/GoTo"),
                NameObject("/D"): ArrayObject([page0, NameObject("/Fit")]),
            })
            # 1) Visible, read-only, non-printing stamp that draws the pill.
            stamp = DictionaryObject({
                NameObject("/Type"): NameObject("/Annot"),
                NameObject("/Subtype"): NameObject("/Stamp"),
                NameObject("/Rect"): rect_arr(),
                NameObject("/F"): NumberObject(64),
                NameObject("/Name"): NameObject(PILL_NAME),
                NameObject("/Border"): ArrayObject([NumberObject(0), NumberObject(0), NumberObject(0)]),
                NameObject("/AP"): DictionaryObject({NameObject("/N"): ap_ref}),
                NameObject("/Contents"): TextStringObject("Back to the plate"),
            })
            # 2) Invisible link on top of the stamp so a click returns to Page 1.
            link = DictionaryObject({
                NameObject("/Type"): NameObject("/Annot"),
                NameObject("/Subtype"): NameObject("/Link"),
                NameObject("/Rect"): rect_arr(),
                NameObject("/F"): NumberObject(0),
                NameObject("/Name"): NameObject(PILL_NAME),
                NameObject("/Border"): ArrayObject([NumberObject(0), NumberObject(0), NumberObject(0)]),
                NameObject("/A"): goto(),
                NameObject("/Contents"): TextStringObject("Back to the plate"),
            })
            page_annots = page["/Annots"]
            if isinstance(page_annots, IndirectObject):
                page_annots = page_annots.get_object()
            for obj in (stamp, link):  # stamp first, link after = link on top
                page_annots.append(writer._add_object(obj))
            stamped.append((pi + 1, [round(v, 2) for v in rect]))
    with open(dst, "wb") as f:
        writer.write(f)
    from collections import Counter
    per_page = Counter(p for p, _ in stamped)
    print(f"pill size {pw:.2f} x {ph:.2f} pt; removed earlier pills: {removed}; stamped {len(stamped)} pills: "
          + ", ".join(f"page {p}: {n}" for p, n in sorted(per_page.items())))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
