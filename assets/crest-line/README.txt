Drop line-only crest art here, then rebuild (build-tools/build.py, then make_sw.py).
File names: DOW.svg (left crest), NAVY.svg, ARMY.svg, USMC.svg, USAF.svg, USSF.svg, USCG.svg (right crest). .png and .webp also work.
They are used by Crest style > Outline. The builder also accepts an upload per side (sidebar section 1), which overrides these files.
Until art is supplied, Outline shows an edge trace of the full-color seal as a stand-in.

2.1.1: NAVY, ARMY, USMC, USAF, USCG, USSF are mono outline versions of Sergio's SVGs (currentColor stroke, 4 px at 300 dpi). DHS.svg added (mono outline of Sergio's DHS seal). DOW line art not supplied yet.
Originals are kept in /workspace/crests-mono/orig; conversion script /workspace/crests-mono/mono.py.

2.2.0: DOW.svg is a stand-in, not Sergio's art. No DOW SVG was among his files. It was traced from assets/seal-dept-of-war.png (colour regions + potrace, outlines in currentColor) to sit closer to the weight of the mono branch seals than the old faint edge trace. Replace it with his DOW art and rebuild. Script: /workspace/crests-mono/dow/.

2.2.1: DOW.svg is now mono line art made from the flat full-colour DOW seal Sergio supplied (assets/seal-dept-of-war.png). Dark regions (navy ring, eagle, wreath) are filled and light regions (gold rims, stars, rays, arrows, eagle head) are outlined, all in currentColor. Script: /workspace/crests-mono/dow2/mono.py. assets/seal-dept-of-war-3d.webp is Sergio's realistic 3D DOW render (stored for a possible realistic variant, not used by the builder).
