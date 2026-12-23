
import json,re,base64,os,sys
def shadowbox_root():
    # Ribbons, devices, insignia, the portrait, and award data live in the shadowbox repo.
    # SHADOWBOX_ROOT overrides; otherwise the pinned vendor copy, then ../shadowbox.
    memorial=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    env=os.environ.get('SHADOWBOX_ROOT','').strip()
    cands=[os.path.abspath(env)] if env else []
    cands.append(os.path.join(memorial,'assets','vendor','shadowbox'))  # pinned copy from sync_sources.py
    cands.append(os.path.abspath(os.path.join(memorial,'..','shadowbox')))
    for c in cands:
        if os.path.isfile(os.path.join(c,'src','data','awards.json')) and os.path.isdir(os.path.join(c,'public','ribbons')):
            return c
    sys.exit('Shadowbox checkout not found. Set SHADOWBOX_ROOT to that repo, or place it next to this one as ../shadowbox.\nTried:\n  '+'\n  '.join(cands))
try:
    import PIL,numpy,cairosvg
except ImportError:
    sys.exit('Missing image libraries (Pillow, numpy, cairosvg). From this repo:\n  python3 -m venv .venv && .venv/bin/pip install -r build-tools/requirements.txt\n  .venv/bin/python build-tools/build.py')
ROOT=shadowbox_root()
R=os.path.join(ROOT,'public')
print('shadowbox',ROOT,flush=True)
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
def inner(p):
    s=open(p).read()
    s=re.sub(r'<\?xml.*?\?>','',s)
    m=re.search(r'<svg[^>]*>(.*)</svg>',s,re.S); s=m.group(1)
    s=re.sub(r'<clipPath.*?</clipPath>','',s,flags=re.S)
    s=s.replace(' clip-path="url(#p.0)"','')
    # drop invisible junk paths
    s=re.sub(r'<path fill="#000000" fill-opacity="0.0"[^>]*/>','',s)
    # keep the root <svg> paint defaults: stroke-only paths must not fall back to a black fill
    return '<g fill="none" stroke="none" stroke-linecap="square" stroke-miterlimit="10">'+s+'</g>'
def seamless(s):
    # abutting stripe rectangles leave hairline anti-alias seams; a same-colour 0.35 unit stroke closes them
    return re.sub(r'<path fill="(#[0-9a-fA-F]{6})" d=',lambda m:'<path fill="'+m.group(1)+'" stroke="'+m.group(1)+'" stroke-width="0.35" stroke-linejoin="miter" d=',s)
ids=['jscm','ncm','arcom','jsam','nam','aam','jmua','nmuc','navy-e','ngcm','ndsm','acm','icm','gwotsm','hsm','ssdr','osr','nato','rifle','pistol']
ribbons={i:seamless(inner(f'{R}/ribbons/{i}.svg')) for i in ids}
# Ribbon weave overlay (shadowbox repo public/ribbons/weave-mask.svg, copied to assets/ribbons/weave-mask.svg).
# Embedded once as an SVG <pattern> and painted over every drawn ribbon, above the colours and below the devices.
_wv=open(os.path.join(ASSET_DIR_PRE,'assets','ribbons','weave-mask.svg')).read()
_wv=re.sub(r'<!--.*?-->','',_wv,flags=re.S)
_wvb=re.search(r'viewBox="([^"]+)"',_wv).group(1)
_wvi=re.search(r'<svg[^>]*>(.*)</svg>',_wv,re.S).group(1)
_wvi=re.sub(r'<clipPath.*?</clipPath>','',_wvi,flags=re.S).replace(' clip-path="url(#p.0)"','')
_wvi=re.sub(r'<path fill="#000000" fill-opacity="0.0"[^>]*/>','',_wvi)
weave={'vb':' '.join(_wvb.split()),'inner':_wvi}
devs={os.path.splitext(f)[0]:inner(f'{R}/devices/{f}') for f in os.listdir(R+'/devices')}
def ar_svg(p):
    s=open(p).read(4000)
    m=re.search(r'viewBox="([\d.\-]+)[ ,]+([\d.\-]+)[ ,]+([\d.]+)[ ,]+([\d.]+)"',s)
    if m: return float(m.group(3))/float(m.group(4))
    w=re.search(r'width="([\d.]+)',s);h=re.search(r'height="([\d.]+)',s)
    return float(w.group(1))/float(h.group(1))
def uri(p):
    ext=p.rsplit('.',1)[1]; mt={'svg':'image/svg+xml','webp':'image/webp','png':'image/png'}[ext]
    return 'data:'+mt+';base64,'+base64.b64encode(open(p,'rb').read()).decode()
imgs={}
for k,p in {'navySeal':'case/navy-dept-seal.svg','collar':'insignia/collar-chief.svg','rating':'insignia/et-symbol.svg','esws':'insignia/esws.svg','exw':'insignia/exw.svg','portrait':'case/portrait-chief.webp'}.items():
    fp=R+'/'+p; ar=ar_svg(fp) if fp.endswith('.svg') else None
    if ar is None:
        from PIL import Image; im=Image.open(fp); ar=im.width/im.height
    imgs[k]={'src':uri(fp),'ar':ar}
A=json.load(open(os.path.join(ROOT,'src','data','awards.json')))
pres=[]
for a in A:
    d={}
    for dv in a['devices']:
        k=dv['kind']; m=dv['metal']; n=dv['count']
        if k=='star': key={'bronze':'starB','silver':'starS','gold':'starG'}[m]
        elif k=='oak': key={'bronze':'oakB','silver':'oakS'}[m]
        elif k=='letter': key='battleE' if dv.get('style')=='battle' else 'expertE'
        d[key]=d.get(key,0)+n
    pres.append({'id':a['id'],'dev':d,'count':a['count'],'note':(a['name']+(' — %d awards'%a['count'] if a['count']>1 else '')+'. '+a['explanation']+' '+a.get('deviceExplanation','')).strip()})
# Built-in seals: crisp resized copies (with alpha) of the full-res originals in ../assets
import io
ASSET_DIR=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'assets')
ua1p=os.path.join(ASSET_DIR,'united-as-1-honor-guard.png')
if os.path.exists(ua1p):
    from PIL import Image as _UA
    _im=_UA.open(ua1p)
    imgs['ua1']={'src':uri(ua1p),'ar':_im.width/_im.height}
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
medals={}
MJ={m['id']:m for m in json.load(open(os.path.join(ROOT,'src','data','medals.json')))}
# Same preference as shadowbox src/lib/shadowbox/model.ts: the transparent sheet PNG is the whole medal.
# Older checkouts used public/medals/photo/<id>-front.webp; that name is still accepted when the file is present.
MEDAL_FILE={'jscm':'JSCM.webp','ncm':'NC.webp','arcom':'AC.webp','jsam':'JSAM.webp','nam':'NAM.webp','aam':'AAM.webp','ngcm':'GCM.webp','ndsm':'NDSM.webp','acm':'ACM.webp','icm':'ICM.webp','gwotsm':'GWOT-SM.webp','hsm':'HSM.webp','pistol':'PISTOL.webp','rifle':'RIFLE.webp'}
def medal_raster(mid):
    cands=[os.path.join(ROOT,'src','art','medals','sheet',mid+'.png')]
    name=MEDAL_FILE.get(mid)
    if name:
        cands+=[os.path.join(ROOT,'src','art','medals','cut',name),os.path.join(ROOT,'src','art','medals',name)]
    cands.append(os.path.join(R,'medals','photo',mid+'-front.webp'))
    front=(MJ[mid].get('front') or '').lstrip('/')
    if front:
        cands+=[os.path.join(ROOT,front),os.path.join(R,front)]
    for fp in cands:
        if os.path.isfile(fp) and os.path.getsize(fp)>0: return fp
    return None
from PIL import Image as _I
missing_medals=[]
for mid in MJ:
    fp=medal_raster(mid)
    if not fp:
        missing_medals.append(mid); continue
    im=_I.open(fp); medals[mid]={'src':uri(fp),'ar':im.width/im.height,'w':MJ[mid]['w'],'h':MJ[mid]['h'],'pw':im.width,'ph':im.height}
print('medals missing '+','.join(missing_medals) if missing_medals else 'medals %d'%len(medals), flush=True)
badges={}
import cairosvg,io
from PIL import Image as _PI
for k in ['e4-red','e5-red','e6-red','e6-gold','e7-gold']:
    fp=R+'/incoming/patch-'+k+'.svg'
    if os.path.exists(fp):
        png=cairosvg.svg2png(url=fp,output_height=1300)
        im=_PI.open(io.BytesIO(png)).convert('RGBA'); bio=io.BytesIO(); im.save(bio,'WEBP',lossless=True,quality=100,method=6)
        badges[k]={'src':'data:image/webp;base64,'+base64.b64encode(bio.getvalue()).decode(),'ar':im.width/im.height,'pw':im.width,'ph':im.height}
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

# ---- finished ("Realistic") insignia: finish_svg.py renders each flat SVG at 300 dpi with a metal / embroidery finish.
# Results are cached in build-tools/finished/ (committed) and only regenerated when the SVG, finish_svg.py or the parameters change.
import sys,hashlib
sys.path.insert(0,HERE)
FIN_DIR=os.path.join(HERE,'finished');os.makedirs(FIN_DIR,exist_ok=True)
_FS=open(os.path.join(HERE,'finish_svg.py'),'rb').read()
def finished_asset(name,svgpath,kind,**kw):
    if not os.path.exists(svgpath):return None
    key=hashlib.sha256(_FS+open(svgpath,'rb').read()+json.dumps([kind,kw],sort_keys=True).encode()).hexdigest()[:16]
    png=os.path.join(FIN_DIR,name+'.png');meta=os.path.join(FIN_DIR,name+'.json');stamp=os.path.join(FIN_DIR,name+'.key')
    if not(os.path.exists(png) and os.path.exists(meta) and os.path.exists(stamp) and open(stamp).read()==key):
        import finish_svg
        print('finishing',name,flush=True)
        finish_svg.finish(svgpath,png,kind,kw.get('metal','auto'),kw.get('width_in'),kw.get('height_in'))
        open(stamp,'w').write(key)
    m=json.load(open(meta));im=_PI.open(png).convert('RGBA');bio=io.BytesIO();im.save(bio,'WEBP',lossless=True,quality=100,method=6)
    return {'src':'data:image/webp;base64,'+base64.b64encode(bio.getvalue()).decode(),'aw':m['art_w'],'ah':m['art_h'],'pad':m['pad'],'w':m['w'],'h':m['h']}
finished={}
for nm,rel,kind,kw in [('collar','insignia/collar-chief.svg','metal',dict(metal='auto',height_in=1.017)),
        ('esws','insignia/esws.svg','metal',dict(metal='silver',width_in=2.3)),
        ('exw','insignia/exw.svg','metal',dict(metal='silver',width_in=2.3))]+[('badge-'+k,'incoming/patch-'+k+'.svg','embroidery',dict(height_in=3.2)) for k in ['e4-red','e5-red','e6-red','e6-gold','e7-gold']]:
    f=finished_asset(nm,R+'/'+rel,kind,**kw)
    if f:finished[nm]=f
# v2.0.0: higher-contrast finished ET rating mark (cached raster, see finished/rating-strong.json)
_rp=os.path.join(FIN_DIR,'rating-strong.png')
if os.path.exists(_rp):
    _m=json.load(open(os.path.join(FIN_DIR,'rating-strong.json')));_im=_PI.open(_rp).convert('RGBA');_b=io.BytesIO();_im.save(_b,'WEBP',lossless=True,quality=100,method=6)
    finished['rating']={'src':'data:image/webp;base64,'+base64.b64encode(_b.getvalue()).decode(),'aw':_m['art_w'],'ah':_m['art_h'],'pad':_m['pad'],'w':_m['w'],'h':_m['h']}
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
assets={'sleeve':sleeve,'finished':finished,'awardCats':award_cats,'ribbonCatalog':catalog,'addressForms':json.load(open(os.path.join(HERE,'address-forms.json'))),'badges':badges,'collarSizes':json.load(open(os.path.join(HERE,'collar-sizes.json'))),'medalDevs':json.load(open(os.path.join(HERE,'medal-photo-devices.json'))),'medals':medals,'medalIds':list(MJ.keys()),'ribbons':ribbons,'weave':weave,'devices':devs,'images':imgs,'seals':seals,'sealTone':sealTone,'sealLine':sealLine,'preset':{'awards':pres},'silhouettes':silhouettes,'flag':flag}
VENDOR_DIR=os.path.join(ASSET_DIR_PRE,'assets','vendor')
_vm=json.load(open(os.path.join(VENDOR_DIR,'manifest.json')))
assets['vendor']={k:_vm[k] for k in ('sources','branchCodes','ranks','streamers')}
_core=open(os.path.join(VENDOR_DIR,'streamer','streamer-core.js'),encoding='utf-8').read()
assert '</script' not in _core.lower()
tpl=tpl.replace('/*__STREAMER_CORE__*/',_core)
data='const ASSETS='+json.dumps(assets,separators=(',',':'))+';'
out=tpl.replace('/*__DATA__*/',data).replace('String.raw‹AW›',json.dumps(aw))
open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'index.html'),'w').write(out)
print(len(out), [ (p['id'],p['dev']) for p in pres][:3], {k:round(v['ar'],3) for k,v in imgs.items()})
