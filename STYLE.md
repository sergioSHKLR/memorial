# Memorial plate style

## Certificate print stock (locked)

US Letter (8.5 × 11 in). Print the plate PDF at **actual size** with **background graphics on**. The plate keeps a **0.25 in** margin (Office Depot letter unprintable edge). Preview Plain/Cream is screen-only; print and PNG leave stock off so real paper shows through.

### Shared stock (both paths)
| Spec | Lock |
|------|------|
| Color | Off-white / natural / ivory / cream (not stark white) |
| Surface | Light **linen** or light laid certificate texture |
| Finish | Uncoated or light vellum — laser/toner compatible |
| Avoid | Heavy emboss, inkjet-only packs, bright optical-white bond, glossy photo |

Warm off-white matches silhouette `#DAD4CA` better than cool gray or pure white.

### Walk-in (Office Depot / retail letter laser)
| Spec | Lock |
|------|------|
| Weight | **~100–120 gsm** (about **28–32 lb** text/bond) |
| Target | **~110 gsm** off-white linen, laser-rated |
| Ceiling | Stay at or under the machine’s listed text weight; many walk-ups refuse cover stock |
| Feed | Single Letter sheets; no card-path unless the counter confirms it |
| Settings | Actual size, no “fit to page,” one-sided |

### Online print (upload / web-to-print)
| Spec | Lock |
|------|------|
| Weight | **~110–160 gsm** preferred; **~170–200 gsm** (≈65 lb cover) only if the product page lists laser/digital Letter certificate or cover stock |
| Product | “Certificate,” “linen,” or “resume/certificate” Letter — not photo paper |
| Color mode | As uploaded (RGB PDF is fine for these vendors); do not soft-proof to stark white |
| Bleed | None required — art is already inset 0.25 in |
| Proof | Order one sheet first when trying a new SKU |

### Why this range
The silhouette curtain is a large light warm field (~15% coverage at 100% brightness). Too light a stock or cool white makes it vanish; too heavy or heavily textured stock prints that field blotchy on retail lasers.

## Medal and ribbon guide

## Ribbons
- Use Wikimedia hex values as the source of truth for stripe colors.
- Suspension ribbon: same colors, same proportions, scaled to the medal width.
- No gradients, no opacity, no texture. Flat fills only.

## Metals
| Metal | Fill | Use |
|---|---|---|
| Gold | `#c9a227` | Most medals |
| Silver | `#c0c0c0` | Silver medals |
| Bronze | `#8b6914` | Bronze medals |

## Relief
- Inboard lines: darkened metal, not black.
- Gold relief: `#8a7010`
- Silver relief: `#808080`
- Bronze relief: `#5c4a0e`
- Stroke width: `0.5` (at medal scale)
- Opacity: `1` (solid)

## Devices
- Same metal fills as above.
- No separate shading. A single darker stroke (`0.3` width) for definition.

## Consistency
- Every medal in a batch uses the same metal fills and relief colors.
- No per-medal lighting or texture variation.
