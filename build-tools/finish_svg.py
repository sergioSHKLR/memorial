#!/usr/bin/env python3
"""finish_svg.py - give flat vector insignia a physical finish (prototype).

  metal       : height map from the alpha edge distance (+ interior contrast), lit from the plate's light
                (top, slightly left - same as the ribbon sheen and the mat bevel shadows in template.html),
                mapped through a gold / silver / brass gradient, with fine grain and a soft drop shadow.
  embroidery  : satin-stitch thread texture whose direction follows each fill (line-integral convolution of noise
                along the local stroke-crossing direction), anisotropic thread sheen, raised pillow edge,
                dark stitch gaps at color borders, soft drop shadow.

Usage:
  python3 finish_svg.py in.svg out.png --finish metal --metal auto|gold|silver|brass --height-in 1.017
  python3 finish_svg.py in.svg out.png --finish embroidery --height-in 3.0
Output is a transparent RGBA PNG at 300 dpi, padded so the shadow is not clipped; out.json records the pad
(px at 300 dpi) so a layout can place the art's real box exactly.
"""
import argparse, io, json, math, os
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
import cairosvg

DPI = 300
# light: from the top, a little from the left (ribbon sheen is top-down, mat shadows fall down, recess shadows sit top+left)
LIGHT = np.array([-0.30, -0.78, 0.55], dtype=np.float32); LIGHT /= np.linalg.norm(LIGHT)
SHADOW_DIR = np.array([0.30, 0.78]) / np.linalg.norm([0.30, 0.78])   # opposite of the light's xy

PALETTES = {
 'gold':   [(0,(34,21,5)),(.16,(96,66,14)),(.34,(160,118,32)),(.52,(214,166,58)),(.70,(240,205,108)),(.86,(255,234,165)),(1,(255,250,225))],
 'silver': [(0,(20,22,26)),(.18,(62,66,74)),(.38,(122,128,138)),(.58,(180,186,195)),(.76,(220,224,230)),(.90,(243,245,248)),(1,(255,255,255))],
 'brass':  [(0,(28,17,5)),(.18,(86,54,16)),(.38,(142,95,34)),(.58,(190,140,58)),(.78,(224,183,98)),(1,(248,226,156))],
}

def gradient_map(v, pal):
    xs = np.array([p[0] for p in pal], dtype=np.float32)
    cols = np.array([p[1] for p in pal], dtype=np.float32)
    out = np.empty(v.shape + (3,), dtype=np.float32)
    for c in range(3):
        out[..., c] = np.interp(v, xs, cols[:, c])
    return out

def render(svg, width_in=None, height_in=None, ss=2):
    data = open(svg, 'rb').read()
    kw = {}
    if height_in: kw['output_height'] = int(round(height_in * DPI * ss))
    elif width_in: kw['output_width'] = int(round(width_in * DPI * ss))
    png = cairosvg.svg2png(bytestring=data, **kw)
    return np.asarray(Image.open(io.BytesIO(png)).convert('RGBA'), dtype=np.float32) / 255.0

def pad_to(img, pad):
    return np.pad(img, ((pad, pad), (pad, pad), (0, 0)), mode='constant')

def normals_from_height(h, strength):
    gy, gx = np.gradient(h)
    n = np.dstack([-gx * strength, -gy * strength, np.ones_like(h)])
    n /= np.linalg.norm(n, axis=2, keepdims=True)
    return n

def lambert(n):
    return np.clip((n * LIGHT).sum(axis=2), 0, 1)

def drop_shadow(alpha, ss, size_in=0.028, blur_in=0.018, opacity=0.40):
    """soft cast shadow (offset away from the light) + tight contact shadow"""
    d = size_in * DPI * ss; s = blur_in * DPI * ss
    off = SHADOW_DIR * d
    def shifted(a, o):
        return ndi.shift(a, (o[1], o[0]), order=1, mode='constant')
    soft = ndi.gaussian_filter(shifted(alpha, off), s) * opacity
    tight = ndi.gaussian_filter(shifted(alpha, off * 0.18), s * 0.22) * (opacity * 0.9)
    return np.clip(1 - (1 - soft) * (1 - tight), 0, 1)

def composite_over_shadow(rgb, alpha, shadow, shadow_rgb=(0.10, 0.07, 0.03)):
    # straight-alpha 'over' of art on its shadow
    sh = np.dstack([np.full_like(alpha, shadow_rgb[0]), np.full_like(alpha, shadow_rgb[1]), np.full_like(alpha, shadow_rgb[2])])
    a_out = alpha + shadow * (1 - alpha)
    num = rgb * alpha[..., None] + sh * (shadow * (1 - alpha))[..., None]
    out = num / np.maximum(a_out[..., None], 1e-6)
    return np.dstack([np.clip(out, 0, 1), np.clip(a_out, 0, 1)])

def auto_metal_weights(rgb, alpha):
    """per-pixel: warm saturated yellow -> gold, brownish -> brass, grey/white -> silver"""
    mx = rgb.max(axis=2); mn = rgb.min(axis=2); sat = (mx - mn) / np.maximum(mx, 1e-4)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    warm = np.clip((r - b) / 0.25, 0, 1)
    gold = np.clip((sat - 0.28) / 0.25, 0, 1) * warm
    return gold  # remainder is silver

def lum_of(rgb):
    return 0.299 * rgb[..., 0] + 0.587 * rgb[..., 1] + 0.114 * rgb[..., 2]

# ----------------------------------------------------------------------------------------------- metal
def finish_metal(rgba, ss=2, metal='auto', bevel_in=0.020, relief=1.0, grain=0.035, shadow=True):
    a = rgba[..., 3]
    rgb = rgba[..., :3]
    # unpremultiplied colour is already straight alpha from cairosvg
    inside = a > 0.5
    dist = ndi.distance_transform_edt(inside)
    R = bevel_in * DPI * ss
    t = np.clip(dist / R, 0, 1)
    dome = np.sqrt(1 - (1 - t) ** 2)                       # rounded bevel profile
    lum = lum_of(rgb)
    lumf = np.where(inside, lum, np.nan)
    mean_l = np.nanmean(lumf) if inside.any() else 0.5
    lum_f = np.where(inside, lum, mean_l)
    detail = lum_f - ndi.gaussian_filter(lum_f, 10 * ss)     # interior lines / tone changes become engraved relief
    big = ndi.gaussian_filter(a.astype(np.float32), 0.11 * DPI * ss)          # broad pressed-plate convexity
    h = dome * 1.0 * relief + detail * 0.55 * relief + big * 9.0 * relief
    # fine surface noise
    rng = np.random.default_rng(7)
    h += ndi.gaussian_filter(rng.standard_normal(h.shape).astype(np.float32), 0.8 * ss) * 0.004
    h = ndi.gaussian_filter(h, 0.9 * ss)
    n = normals_from_height(h, strength=2.4 * R / 6.0 * 0.5 + 0.0)
    lam = lambert(n)
    flat = LIGHT[2]
    # 'studio' environment reflection: bright overhead strip, dark floor
    env = 0.5 + 0.5 * (-n[..., 1] * 0.85 - n[..., 0] * 0.45)
    env = np.clip(env, 0, 1)
    sm = lambda x, a, b: np.clip((x - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((x - a) / (b - a), 0, 1))
    band = 0.17 * sm(env, 0.56, 0.60) - 0.14 * sm(env, 0.34, 0.38) + 0.10 * sm(env, 0.78, 0.82)   # hard-edged studio reflections
    lamn = np.clip(lam / flat, 0, 1.7)
    v = 0.08 + 0.46 * lamn + 0.36 * env + band
    H = (LIGHT + np.array([0, 0, 1], dtype=np.float32)); H /= np.linalg.norm(H)
    spec = np.clip((n * H).sum(axis=2), 0, 1) ** 90
    v = v + 0.75 * spec
    # grain + faint mottling (aged surface)
    g1 = ndi.gaussian_filter(rng.standard_normal(h.shape).astype(np.float32), 0.55 * ss)
    g2 = ndi.gaussian_filter(rng.standard_normal(h.shape).astype(np.float32), 18 * ss)
    v = v + grain * g1 / (g1.std() + 1e-6) * 0.38 + 0.014 * g2 / (g2.std() + 1e-6)
    v = np.clip(v, 0, 1)
    if metal == 'auto':
        w = auto_metal_weights(rgb, a)
        dk = (lum_f < 0.28) | ~inside                      # outlines / voids take the metal of their nearest fill
        _, (iy, ix) = ndi.distance_transform_edt(dk, return_indices=True)
        w = w[iy, ix]
        col = gradient_map(v, PALETTES['gold']) * w[..., None] + gradient_map(v, PALETTES['silver']) * (1 - w[..., None])
    else:
        col = gradient_map(v, PALETTES[metal])
    col = np.clip(col / 255.0, 0, 1)
    # keep a hint of the original tone so dark linework stays dark
    dark = np.clip((0.30 - lum_f) / 0.30, 0, 1) * (lum_f < 0.30)
    col = col * (1 - 0.62 * dark[..., None]) 
    alpha = a
    if shadow:
        sh = drop_shadow(alpha, ss)
        return composite_over_shadow(col, alpha, sh)
    return np.dstack([col, alpha])

# ------------------------------------------------------------------------------------------ embroidery
def lic(noise, vx, vy, L, mask):
    H, W = noise.shape
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    acc = noise.copy(); wsum = np.ones_like(noise)
    for sgn in (1.0, -1.0):
        x = xx.copy(); y = yy.copy()
        px = np.full_like(xx, sgn); py = np.zeros_like(yy)
        for i in range(1, L + 1):
            dx = ndi.map_coordinates(vx, [y, x], order=1, mode='nearest')
            dy = ndi.map_coordinates(vy, [y, x], order=1, mode='nearest')
            flip = (dx * px + dy * py) < 0
            dx = np.where(flip, -dx, dx); dy = np.where(flip, -dy, dy)
            x = x + dx; y = y + dy; px, py = dx, dy
            w = 1.0 - i / (L + 1.0)
            acc += w * ndi.map_coordinates(noise, [y, x], order=1, mode='nearest'); wsum += w
    return acc / wsum

def finish_embroidery(rgba, ss=2, pitch=3.0, relief=1.0, shadow=True, sat=0.80, gain=0.14):
    a = rgba[..., 3]; rgb = rgba[..., :3]
    inside = a > 0.5
    rng = np.random.default_rng(11)
    # --- regions: colour borders (stitch gaps) + outer edge
    edge = np.zeros_like(a, dtype=bool)
    for c in range(3):
        gx = ndi.sobel(rgb[..., c] * a, axis=1); gy = ndi.sobel(rgb[..., c] * a, axis=0)
        edge |= np.hypot(gx, gy) > 0.55
    edge |= ~ndi.binary_erosion(inside, iterations=1)
    interior = inside & ~edge
    dist = ndi.distance_transform_edt(interior)
    # --- thread direction: across the stroke (gradient of the smoothed distance map), orientation-averaged
    ds = ndi.gaussian_filter(dist, 2.5 * ss)
    gy, gx = np.gradient(ds)
    s = 7.0 * ss
    jxx = ndi.gaussian_filter(gx * gx, s); jyy = ndi.gaussian_filter(gy * gy, s); jxy = ndi.gaussian_filter(gx * gy, s)
    theta = 0.5 * np.arctan2(2 * jxy, jxx - jyy)
    weak = (jxx + jyy) < 1e-4                      # flat interiors (no gradient): fall back to ~25 degrees
    theta = np.where(weak, math.radians(62), theta)
    vx = np.cos(theta).astype(np.float32); vy = np.sin(theta).astype(np.float32)
    # --- thread texture: anisotropic noise (line-integral convolution along the thread direction)
    noise = ndi.gaussian_filter(rng.standard_normal(a.shape).astype(np.float32), 0.30 * pitch * ss / 2.0)
    noise = (noise - noise.mean()) / (noise.std() + 1e-6)
    thr = lic(noise, vx, vy, int(round(22 * ss)), inside)
    thr = (thr - thr[inside].mean()) / (thr[inside].std() + 1e-6)
    # thread ends: occasional breaks perpendicular to the thread
    brk = ndi.gaussian_filter(rng.standard_normal(a.shape).astype(np.float32), 1.0 * ss)
    brk = lic(brk, -vy, vx, int(round(2 * ss)), inside); brk = (brk - brk.mean()) / (brk.std() + 1e-6)
    thr = thr + 0.15 * brk
    # --- raised relief: pillow per region + thread ridges
    R = 0.030 * DPI * ss
    t = np.clip(dist / R, 0, 1)
    pillow = np.sin(t * math.pi / 2) ** 0.8
    h = (pillow * 1.0 + 0.045 * thr) * relief
    h = ndi.gaussian_filter(h, 0.7 * ss)
    n = normals_from_height(h, strength=3.2 * ss / 2)
    lam = lambert(n)
    shade = np.clip((lam / LIGHT[2]) ** 0.9, 0.45, 1.45)
    # --- anisotropic thread sheen: threads reflect most when they run across the light's plane
    thL = math.atan2(LIGHT[1], LIGHT[0])
    sheen = np.abs(np.sin(theta - thL)) ** 1.5            # 0..1
    sheen = 0.78 + 0.5 * sheen                            # 0.78 .. 1.28
    # --- colour
    lumf = lum_of(rgb)
    base = rgb.copy()
    # tone down saturated thread colours (the flat fill reads too bright and neon once lit):
    # pull saturation toward luma by (1-sat) and dim saturated fills by up to 'gain'; whites and greys are left alone
    chroma = rgb.max(axis=2) - rgb.min(axis=2)
    lumc = lumf[..., None]
    base = lumc + (base - lumc) * (1.0 - (1.0 - sat) * np.clip(chroma / 0.35, 0, 1))[..., None]
    base = base * (1.0 - gain * np.clip(chroma / 0.6, 0, 1))[..., None]
    tex = 1.0 + 0.10 * np.clip(thr, -2.2, 2.2)                                # thread fibre contrast
    col = base * (shade * sheen * tex)[..., None]
    # specular gloss on rayon (stronger on bright fills)
    Hh = (LIGHT + np.array([0, 0, 1], dtype=np.float32)); Hh /= np.linalg.norm(Hh)
    spec = np.clip((n * Hh).sum(axis=2), 0, 1) ** 40 * (0.10 + 0.18 * np.abs(np.sin(theta - thL)))
    col = col + spec[..., None] * 0.9
    # stitch gaps: dark fine line at every colour border
    gapd = ndi.distance_transform_edt(~edge)
    gap = np.exp(-(gapd / (1.1 * ss)) ** 2)
    col = col * (1 - 0.40 * gap[..., None])
    col = np.clip(col, 0, 1)
    alpha = a
    if shadow:
        sh = drop_shadow(alpha, ss, size_in=0.030, blur_in=0.020, opacity=0.42)
        return composite_over_shadow(col, alpha, sh)
    return np.dstack([col, alpha])

# ------------------------------------------------------------------------------------------------- cli
def finish(svg, out, finish_kind, metal='auto', width_in=None, height_in=None, ss=2, pad_in=0.12, shadow=True, sat=0.80, gain=0.14):
    rgba = render(svg, width_in, height_in, ss)
    pad = int(round(pad_in * DPI * ss))
    rgba = pad_to(rgba, pad)
    if finish_kind == 'metal':
        res = finish_metal(rgba, ss, metal, shadow=shadow)
    else:
        res = finish_embroidery(rgba, ss, shadow=shadow, sat=sat, gain=gain)
    im = Image.fromarray((res * 255 + 0.5).astype(np.uint8), 'RGBA')
    if ss != 1:
        # premultiplied downsample to avoid dark fringes
        arr = res.copy(); arr[..., :3] *= arr[..., 3:4]
        pm = Image.fromarray((arr * 255 + 0.5).astype(np.uint8), 'RGBA').resize((im.width // ss, im.height // ss), Image.LANCZOS)
        a = np.asarray(pm, dtype=np.float32) / 255.0
        rgb = a[..., :3] / np.maximum(a[..., 3:4], 1e-6)
        im = Image.fromarray((np.dstack([np.clip(rgb, 0, 1), a[..., 3]]) * 255 + 0.5).astype(np.uint8), 'RGBA')
    im.save(out)
    w0 = (rgba.shape[1] - 2 * pad) // ss; h0 = (rgba.shape[0] - 2 * pad) // ss
    json.dump({'pad': pad // ss, 'art_w': w0, 'art_h': h0, 'w': im.width, 'h': im.height, 'dpi': DPI, 'finish': finish_kind, 'metal': metal},
              open(os.path.splitext(out)[0] + '.json', 'w'))
    return im

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('svg'); ap.add_argument('out')
    ap.add_argument('--finish', choices=['metal', 'embroidery'], required=True)
    ap.add_argument('--metal', choices=['auto', 'gold', 'silver', 'brass'], default='auto')
    ap.add_argument('--width-in', type=float); ap.add_argument('--height-in', type=float)
    ap.add_argument('--ss', type=int, default=2, help='supersampling factor (default 2)')
    ap.add_argument('--no-shadow', action='store_true')
    ap.add_argument('--sat', type=float, default=0.80, help='embroidery: colour saturation kept (1 = unchanged)')
    ap.add_argument('--gain', type=float, default=0.14, help='embroidery: dimming applied to saturated fills')
    a = ap.parse_args()
    if not (a.width_in or a.height_in): ap.error('give --width-in or --height-in (physical size at 300 dpi)')
    finish(a.svg, a.out, a.finish, a.metal, a.width_in, a.height_in, a.ss, shadow=not a.no_shadow, sat=a.sat, gain=a.gain)

if __name__ == '__main__':
    main()
