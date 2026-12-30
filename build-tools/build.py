
import json,re,base64,os,sys
try:
    import PIL,numpy,cairosvg
except ImportError:
    sys.exit('Missing image libraries (Pillow, numpy, cairosvg). From this repo:\n  python3 -m venv .venv && .venv/bin/pip install -r build-tools/requirements.txt\n  .venv/bin/python build-tools/build.py')
ASSET_DIR_PRE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE=os.path.dirname(os.path.abspath(__file__))
sys_path_added=__import__('sys').path.insert(0,HERE)
from version import APP_VERSION
tpl=open(os.path.join(HERE,'template.html')).read().replace('/*__APP_VERSION__*/',APP_VERSION)
aw=open(os.path.join(HERE,'awards.txt')).read()
catalog_path=os.path.join(ASSET_DIR_PRE,'assets','vendor','awards','ribbon-catalog.json')
if not os.path.isfile(catalog_path): catalog_path=os.path.join(HERE,'ribbon-catalog.json')
catalog=json.load(open(catalog_path))
records=catalog['records']
if len(records)!=150 or len({r['id'] for r in records})!=150:
    sys.exit('Shared ribbon catalog must contain 150 unique records.')
pending=[r['id'] for r in records if r['recipe_status']=='pending']
if pending!=['unm']:
    sys.exit('Shared ribbon catalog pending IDs changed unexpectedly: '+','.join(pending))
def ar_svg(p):
    s=open(p).read(4000)
    m=re.search(r'viewBox="([\d.\-]+)[ ,]+([\d.\-]+)[ ,]+([\d.]+)[ ,]+([\d.]+)"',s)
    if m: return float(m.group(3))/float(m.group(4))
    w=re.search(r'width="([\d.]+)',s);h=re.search(r'height="([\d.]+)',s)
    return float(w.group(1))/float(h.group(1))
def uri(p):
    ext=p.rsplit('.',1)[1]; mt={'svg':'image/svg+xml','webp':'image/webp','png':'image/png','jpg':'image/jpeg','jpeg':'image/jpeg'}[ext]
    return 'data:'+mt+';base64,'+base64.b64encode(open(p,'rb').read()).decode()
# Practice record (text, dates and rack only; no artwork or photograph).
pres=json.load(open(os.path.join(HERE,'sample-record.json'),encoding='utf-8'))['awards']
imgs={}
# Built-in seals: crisp resized copies (with alpha) of the full-res originals in ../assets
import io
ASSET_DIR=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'assets')
# Sample portrait (MSG Roy P. Benavidez field portrait) used by the sample preset.
_spp=os.path.join(ASSET_DIR,'sample-portrait.jpg')
if os.path.exists(_spp):
    from PIL import Image as _SP
    _im=_SP.open(_spp)
    imgs['samplePhoto']={'src':uri(_spp),'ar':_im.width/_im.height}
hgp=os.path.join(ASSET_DIR,'honor-guard.png')
if os.path.exists(hgp):
    from PIL import Image as _HG
    _im=_HG.open(hgp)
    imgs['honorGuard']={'src':uri(hgp),'ar':_im.width/_im.height}
def embed_png(name,width=None,box=None,quality=92):
    from PIL import Image
    im=Image.open(os.path.join(ASSET_DIR,name)).convert('RGBA')
    bb=im.getchannel('A').getbbox()
    if bb: im=im.crop(bb)
    w,h=im.size
    if box: sc=box/max(w,h)
    else: sc=width/w
    im=im.resize((max(1,round(w*sc)),max(1,round(h*sc))),Image.LANCZOS)
    buf=io.BytesIO(); im.save(buf,'WEBP',quality=quality,method=6)
    return {'src':'data:image/webp;base64,'+base64.b64encode(buf.getvalue()).decode(),'ar':im.width/im.height}
seals={}
# DOW: Full colour uses Sergio's 3D render (2.2.2); the flat seal stays the source of the mono line art.
for key,fn in {'DOW':'seal-dept-of-war-3d.webp','NAVY':'seal-navy.png','ARMY':'seal-army.png','USMC':'seal-usmc.png','USAF':'seal-usaf.png','USSF':'seal-ussf.png','USCG':'seal-uscg.png'}.items():
    seals[key]=embed_png(fn,box=600)
if os.path.exists(os.path.join(ASSET_DIR,'seal-dhs.svg')):
    seals['DHS']={'src':'data:image/svg+xml;base64,'+base64.b64encode(open(os.path.join(ASSET_DIR,'seal-dhs.svg'),'rb').read()).decode(),'ar':1.0}
# ---- crest treatments (v2.1.0): navy single tone, grayscale and a traced outline, all made from the real seal art.
# Line art supplied by Sergio can be dropped into assets/crest-line/<KEY>.svg|png (KEY = DOW, NAVY, ARMY, USMC, USAF, USSF, USCG) and is embedded as 'sealLine'.
import numpy as np
from PIL import Image as _CI, ImageFilter as _CF
def _webp_uri(im,q=90):
    b=io.BytesIO();im.save(b,'WEBP',quality=q,method=6);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
def crest_variants(fn,box=600):
    im=_CI.open(os.path.join(ASSET_DIR,fn)).convert('RGBA');bb=im.getchannel('A').getbbox()
    if bb: im=im.crop(bb)
    sc=box/max(im.size);im=im.resize((max(1,round(im.width*sc)),max(1,round(im.height*sc))),_CI.LANCZOS)
    arr=np.asarray(im).astype(float);al=arr[...,3]/255;lum=0.299*arr[...,0]+0.587*arr[...,1]+0.114*arr[...,2]
    ink=np.array([0x1f,0x2f,0x48]);paper=np.array([0xf6,0xf0,0xe2]);out={}
    g=lum*0.62+128*0.38;out['gray']={'src':_webp_uri(_CI.fromarray(np.dstack([g,g,g,al*255*0.72]).clip(0,255).astype('uint8'))),'ar':im.width/im.height}
    L=np.asarray(_CI.fromarray(lum.astype('uint8')).filter(_CF.MedianFilter(3))).astype(float)/255;L=np.clip((L-0.08)/0.84,0,1)**0.9
    col=ink[None,None,:]*(1-L[...,None])+paper[None,None,:]*L[...,None]
    out['navy']={'src':_webp_uri(_CI.fromarray(np.dstack([col,al*255*0.85]).clip(0,255).astype('uint8'))),'ar':im.width/im.height}
    Ls=_CI.fromarray((lum*al+246*(1-al)).astype('uint8')).filter(_CF.GaussianBlur(1.2));e=np.asarray(Ls.filter(_CF.FIND_EDGES)).astype(float)
    am=_CI.fromarray((al*255).astype('uint8'));se=np.asarray(am.filter(_CF.FIND_EDGES)).astype(float);E=np.clip((np.maximum(e,se)-18)/60,0,1)
    inner=np.asarray(am.filter(_CF.MinFilter(5))).astype(float)/255;E=E*np.maximum(inner,(se>40))
    out['outline']={'src':_webp_uri(_CI.fromarray(np.dstack([np.full_like(E,ink[0]),np.full_like(E,ink[1]),np.full_like(E,ink[2]),E*255]).clip(0,255).astype('uint8')),q=92),'ar':im.width/im.height}
    return out
sealTone={}
for key,fn in {'DOW':'seal-dept-of-war-3d.webp','DHS':'seal-dhs.png','NAVY':'seal-navy.png','ARMY':'seal-army.png','USMC':'seal-usmc.png','USAF':'seal-usaf.png','USSF':'seal-ussf.png','USCG':'seal-uscg.png'}.items():
    sealTone[key]=crest_variants(fn)
sealLine={}
_LD=os.path.join(ASSET_DIR,'crest-line')
if os.path.isdir(_LD):
    for key in ['DOW','DHS','NAVY','ARMY','USMC','USAF','USSF','USCG']:
        for ext in ('svg','png','webp'):
            fp=os.path.join(_LD,key+'.'+ext)
            if os.path.exists(fp):
                if ext=='svg': ar=ar_svg(fp)
                else: _i=_CI.open(fp);ar=_i.width/_i.height
                sealLine[key]={'src':uri(fp),'ar':ar}
                if ext=='svg' and 'currentColor' in open(fp,encoding='utf-8').read(): sealLine[key]['tint']=True
                break
import cairosvg,io
from PIL import Image as _PI
sleeve={}
_SD=os.path.join(ASSET_DIR,'sleeve')
if os.path.isdir(_SD):
    for _f in sorted(os.listdir(_SD)):
        if _f.endswith('.svg'):
            _k=_f[:-4].replace('_e-','-e')
            _fp=os.path.join(_SD,_f)
            try:
                _png=cairosvg.svg2png(url=_fp,output_height=900);_im=_PI.open(io.BytesIO(_png)).convert('RGBA');_bb=_im.getchannel('A').getbbox();sleeve[_k]={'src':uri(_fp),'ar':_im.width/_im.height,'empty':_bb is None}
            except Exception as _e: print('sleeve fail',_f,_e)

def knockout_edge_white(path,max_w=900,thresh=236):
    # Drop only the white that touches the picture edge, so flag stripes and stars stay.
    im=_PI.open(path).convert('RGBA')
    arr=np.array(im)
    h,w=arr.shape[:2]
    rgb=arr[...,:3].astype(np.int16)
    near=(rgb[...,0]>=thresh)&(rgb[...,1]>=thresh)&(rgb[...,2]>=thresh)
    from scipy import ndimage
    labels,_n=ndimage.label(near)
    edge=set(labels[0,:].tolist())|set(labels[-1,:].tolist())|set(labels[:,0].tolist())|set(labels[:,-1].tolist())
    edge.discard(0)
    if edge:
        arr[...,3]=np.where(np.isin(labels,list(edge)),0,arr[...,3])
    im=_PI.fromarray(arr)
    bb=im.getchannel('A').getbbox()
    if bb: im=im.crop(bb)
    if im.width>max_w:
        sc=max_w/im.width
        im=im.resize((max_w,max(1,round(im.height*sc))),_PI.LANCZOS)
    buf=io.BytesIO(); im.save(buf,'WEBP',quality=90,method=6)
    return {'src':'data:image/webp;base64,'+base64.b64encode(buf.getvalue()).decode(),'ar':im.width/max(1,im.height)}
_flag_svg=os.path.join(ASSET_DIR,'folded-flag.svg')
if os.path.isfile(_flag_svg):
    flag={'src':uri(_flag_svg),'ar':ar_svg(_flag_svg)}
else:
    flag=knockout_edge_white(os.path.join(ASSET_DIR,'folded-flag.png'))
SIL_ORDER=[
 ('ceremony','Ceremony band (default)'),
 ('ww2-ground','World War II · Ground'),('kv-ground','Korea / Vietnam · Ground'),('gulf-ground','Gulf War to today · Ground'),
 ('ww2-naval','World War II · Naval'),('kv-naval','Korea / Vietnam · Naval'),('gulf-naval','Gulf War to today · Naval'),
 ('ww2-air','World War II · Air'),('kv-air','Korea / Vietnam · Air'),('gulf-air','Gulf War to today · Air')]
silhouettes=[]
for _sid,_label in SIL_ORDER:
    _fp=os.path.join(ASSET_DIR,'silhouettes',_sid+'.png')
    if not os.path.isfile(_fp): continue
    _im=_PI.open(_fp)
    silhouettes.append({'id':_sid,'label':_label,'src':uri(_fp),'ar':_im.width/max(1,_im.height)})
print('silhouettes',len(silhouettes),'flag',round(flag['ar'],3),flush=True)
award_cats=json.load(open(os.path.join(HERE,'award-categories.json')))
catalog_category_map={
 'personal decorations':'personal','unit awards':'unit','campaign/service':'campaign',
 'campaign':'campaign','service':'campaign','good conduct':'conduct','marksmanship':'marksman',
 'foreign':'foreign','foreign/international':'foreign','unknown':'campaign'
}
for r in catalog['records']:
    local=award_cats['awards'].get(r['id'])
    if not local:
        cat=r['category'].lower()
        cat=catalog_category_map.get(cat,catalog_category_map.get(cat.replace(' medals',''), 'campaign'))
        award_cats['awards'][r['id']]={'cat':cat,'stars':'repeat' if r['recipe_status']=='available' else 'none'}
# Decorations-band insignia (assets/insignia): ESWS and EXW pins.
insignia={}
_ID=os.path.join(ASSET_DIR,'insignia')
for _k,_f in {'esws':'esws.svg','exw':'exw.svg'}.items():
    _fp=os.path.join(_ID,_f)
    if os.path.isfile(_fp):
        try:
            _png=cairosvg.svg2png(url=_fp,output_height=600);_im=_PI.open(io.BytesIO(_png)).convert('RGBA');_bb=_im.getchannel('A').getbbox()
            _W,_H=_im.size
            insignia[_k]={'src':uri(_fp),'ar':_W/_H,'box':[round(_bb[0]/_W,4),round(_bb[1]/_H,4),round(_bb[2]/_W,4),round(_bb[3]/_H,4)] if _bb else [0,0,1,1]}
        except Exception as _e: print('insignia fail',_f,_e)
# Sample-preset badges (MSG Roy P. Benavidez): Combat Infantryman Badge, Master Parachutist Badge,
# Vietnam Jump Wings and the Special Forces crest, plus the Naval Aviator wings kept with the insignia.
_nav=os.path.join(ASSET_DIR,'insignia','naval-aviator.png')
if os.path.isfile(_nav):
    _im=_PI.open(_nav)
    insignia['navalAviator']={'src':uri(_nav),'ar':_im.width/_im.height}
badges={}
for _k,_f in {'cib':'cib.png','mpb':'mpb.png','vnjw':'vnjw.png','sfCrest':'sf-crest.png'}.items():
    _fp=os.path.join(ASSET_DIR,'badges',_f)
    if os.path.isfile(_fp):
        _im=_PI.open(_fp)
        badges[_k]={'src':uri(_fp),'ar':_im.width/_im.height}
# Navy rates. To add a rate, add one entry here with finished art for each pay grade it exists for.
# File paths are relative to assets/. fit="ink" fits the visible artwork; fit="full" places the whole canvas.
NAVY_RATES=[
 {'code':'ET','name':'Electronics Technician',
  'legacyTitle':r'electronics technician|\bET(?:[123]|C|CS|CM)?\b',
  'art':{'E-7':{'file':'insignia/usn-e7-et.svg','fit':'ink',
    'explanation':"The Electronics Technician (ET) rating mark, in the eagle's silver, sits in the rating-mark space between the rocker and the chevrons, under the eagle."}}},
 {'code':'SO','name':'Special Warfare Operator',
  'art':{'E-7':{'file':'samples/kyle/cpo-so-rank.webp','fit':'full',
    'explanation':"The Special Warfare Operator (SO) rating mark, an anchor crossed by a flintlock pistol and a trident, sits in the rating-mark space between the rocker and the chevrons, under the eagle."}}},
]
def _load_rate_art(entry):
 _fp=os.path.join(ASSET_DIR,entry['file'])
 if not os.path.isfile(_fp):
  print('rate art missing',entry['file']);return None
 _ink=entry.get('fit','ink')=='ink'
 if _fp.lower().endswith('.svg'):
  if _ink:
   _im=_PI.open(io.BytesIO(cairosvg.svg2png(url=_fp,output_height=600))).convert('RGBA')
   _W,_H=_im.size;_ar=_W/_H
  else:
   _W,_H=1,1;_ar=ar_svg(_fp);_im=None
 else:
  _im=_PI.open(_fp).convert('RGBA');_W,_H=_im.size;_ar=_W/_H
 _out={'src':uri(_fp),'ar':_ar,'explanation':entry.get('explanation','')}
 if _ink:
  _bb=_im.getchannel('A').getbbox()
  _out['box']=[round(_bb[0]/_W,4),round(_bb[1]/_H,4),round(_bb[2]/_W,4),round(_bb[3]/_H,4)] if _bb else [0,0,1,1]
 return _out
rates=[]
for _r in NAVY_RATES:
 _entry={k:v for k,v in _r.items() if k!='art'}
 _entry['art']={}
 for _g,_a in _r.get('art',{}).items():
  _loaded=_load_rate_art(_a)
  if _loaded:_entry['art'][_g]=_loaded
 rates.append(_entry)
# Sample records for the "Sample record" picker. SOC Christopher S. Kyle (U.S. Navy): saved builder
# state (images stripped) plus his supplied raster art, embedded so the sample works offline.
_kyle_dir=os.path.join(ASSET_DIR,'samples','kyle')
_kyle_state=json.load(open(os.path.join(HERE,'samples','kyle.json'),encoding='utf-8'))['state']
def _sample_img(p):
    from PIL import Image as _SI
    _im=_SI.open(p)
    return {'src':uri(p),'ar':_im.width/_im.height}
samples={'kyle':{'state':_kyle_state,
    'photo':_sample_img(os.path.join(_kyle_dir,'portrait.jpg')),
    'trident':_sample_img(os.path.join(_kyle_dir,'seal-trident-gold.webp'))}}
# ETC Sergio Schickler (U.S. Navy), restored from the former sample preset.
samples['schickler']={'state':json.load(open(os.path.join(HERE,'samples','schickler.json'),encoding='utf-8'))['state'],
    'photo':_sample_img(os.path.join(ASSET_DIR,'samples','schickler','portrait-2025.webp')),
    # Sergio's JCSE shield (shadowbox insignia/jcse-device.svg), given the silver rim and cell walls of the metal badge.
    'unit':{'src':uri(os.path.join(ASSET_DIR,'samples','schickler','jcse-metal.svg')),
            'ar':(lambda v:v[2]/v[3])([float(x) for x in re.search(r'viewBox="([^"]+)"',open(os.path.join(ASSET_DIR,'samples','schickler','jcse-metal.svg'),encoding='utf-8').read()).group(1).split()])}}
# Final metal collar rank pins (assets/collar-pins, nametag collar/ at f21e59c). Embedded so the plate stays self-contained.
# Each entry: src, ar (embedded viewBox aspect), ink (visible-art box as fractions of the embedded viewBox).
# Navy chief pins carry transparent margins: their embedded copy gets a viewBox cropped to the visible art (files unchanged).
collar_pins={}
_CPD=os.path.join(ASSET_DIR,'collar-pins')
_CP_CROP={'usn_e7_chief','usn_e8_senior_chief','usn_e9_master_chief'}
if os.path.isdir(_CPD):
    for _f in sorted(os.listdir(_CPD)):
        if not _f.endswith('.svg'): continue
        _k=_f[:-4]
        if _k.endswith('_facing_right'): continue
        _fp=os.path.join(_CPD,_f)
        try:
            _txt=open(_fp,encoding='utf-8').read()
            _m=re.search(r'viewBox="([\d.\-]+)[ ,]+([\d.\-]+)[ ,]+([\d.]+)[ ,]+([\d.]+)"',_txt)
            _vx,_vy,_vw,_vh=(float(v) for v in _m.groups())
            _im=_PI.open(io.BytesIO(cairosvg.svg2png(url=_fp,output_width=2000))).convert('RGBA')
            _bb=_im.getchannel('A').getbbox();_W,_H=_im.size
            _ink=[_vx+_bb[0]/_W*_vw,_vy+_bb[1]/_H*_vh,_vx+_bb[2]/_W*_vw,_vy+_bb[3]/_H*_vh]
            _src=_txt
            if _k in _CP_CROP:
                _pad=0.004*max(_ink[2]-_ink[0],_ink[3]-_ink[1])
                _cx0=max(_vx,_ink[0]-_pad);_cy0=max(_vy,_ink[1]-_pad);_cx1=min(_vx+_vw,_ink[2]+_pad);_cy1=min(_vy+_vh,_ink[3]+_pad)
                _nv=[_cx0,_cy0,_cx1-_cx0,_cy1-_cy0]
                _src=_txt.replace(_m.group(0),'viewBox="%s"'%' '.join('%.2f'%v for v in _nv),1)
                _src=re.sub(r'\swidth="[^"]*"','',_src,count=1);_src=re.sub(r'\sheight="[^"]*"','',_src,count=1)
                _vx,_vy,_vw,_vh=_nv
            _box=[(_ink[0]-_vx)/_vw,(_ink[1]-_vy)/_vh,(_ink[2]-_vx)/_vw,(_ink[3]-_vy)/_vh]
            collar_pins[_k]={'src':'data:image/svg+xml;base64,'+base64.b64encode(_src.encode('utf-8')).decode(),'ar':_vw/_vh,'ink':[round(v,4) for v in _box]}
        except Exception as _e: print('collar pin fail',_f,_e)
print('collar pins',len(collar_pins),flush=True)
assets={'collarPins':collar_pins,'rates':rates,'samples':samples,'insignia':insignia,'sleeve':sleeve,'awardCats':award_cats,'ribbonCatalog':catalog,'addressForms':json.load(open(os.path.join(HERE,'address-forms.json'))),'collarSizes':json.load(open(os.path.join(HERE,'collar-sizes.json'))),'images':imgs,'seals':seals,'sealTone':sealTone,'sealLine':sealLine,'preset':{'awards':pres},'silhouettes':silhouettes,'flag':flag}
# Ribbon faux-fabric weave: horizontal grosgrain stripes from assets/ribbons/weave-mask.svg, inlined into every ribbon.
_wv=open(os.path.join(ASSET_DIR,'ribbons','weave-mask.svg'),encoding='utf-8').read()
_wvb=[float(v) for v in re.search(r'viewBox="([^"]+)"',_wv).group(1).split()]
_wvd=''.join(re.findall(r'<path fill="#000000" fill-opacity="0.15" d="([^"]+)"',_wv))
_wvd=re.sub(r'(?<=z)m',' M',_wvd); _wvd='M'+_wvd[1:]
assets['weave']={'w':_wvb[2],'h':_wvb[3],'d':_wvd}
VENDOR_DIR=os.path.join(ASSET_DIR_PRE,'assets','vendor')
_vm=json.load(open(os.path.join(VENDOR_DIR,'manifest.json')))
assets['vendor']={k:_vm[k] for k in ('sources','branchCodes','ranks','streamers')}
assets['badges']=badges
_core=open(os.path.join(VENDOR_DIR,'streamer','streamer-core.js'),encoding='utf-8').read()
assert '</script' not in _core.lower()
tpl=tpl.replace('/*__STREAMER_CORE__*/',_core)
data='const ASSETS='+json.dumps(assets,separators=(',',':'),ensure_ascii=False)+';'
out=tpl.replace('/*__DATA__*/',data).replace('String.raw‹AW›',json.dumps(aw))
open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'index.html'),'w').write(out)
print(len(out), [ (p['id'],p['dev']) for p in pres][:3], {k:round(v['ar'],3) for k,v in imgs.items()})
