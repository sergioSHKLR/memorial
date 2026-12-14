
import json,re,base64,os
R='/workspace/shadowbox-practice/repo/public'
HERE=os.path.dirname(os.path.abspath(__file__))
sys_path_added=__import__('sys').path.insert(0,HERE)
from version import APP_VERSION
tpl=open(os.path.join(HERE,'template.html')).read().replace('/*__APP_VERSION__*/',APP_VERSION)
aw=open(os.path.join(HERE,'awards.txt')).read()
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
A=json.load(open('/workspace/shadowbox-practice/repo/src/data/awards.json'))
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
for key,fn in {'DOW':'seal-dept-of-war.png','NAVY':'seal-navy.png','ARMY':'seal-army.png','USMC':'seal-usmc.png','USAF':'seal-usaf.png','USSF':'seal-ussf.png','USCG':'seal-uscg.png'}.items():
    seals[key]=embed_png(fn,box=600)
medals={}
MJ={m['id']:m for m in json.load(open('/workspace/shadowbox-practice/repo/src/data/medals.json'))}
from PIL import Image as _I
for mid in MJ:
    fp=f'{R}/medals/photo/{mid}-front.webp'
    if os.path.exists(fp):
        im=_I.open(fp); medals[mid]={'src':uri(fp),'ar':im.width/im.height,'w':MJ[mid]['w'],'h':MJ[mid]['h'],'pw':im.width,'ph':im.height}
badges={}
import cairosvg,io
from PIL import Image as _PI
for k in ['e4-red','e5-red','e6-red','e6-gold','e7-gold']:
    fp=R+'/incoming/patch-'+k+'.svg'
    if os.path.exists(fp):
        png=cairosvg.svg2png(url=fp,output_height=1300)
        im=_PI.open(io.BytesIO(png)).convert('RGBA'); bio=io.BytesIO(); im.save(bio,'WEBP',lossless=True,quality=100,method=6)
        badges[k]={'src':'data:image/webp;base64,'+base64.b64encode(bio.getvalue()).decode(),'ar':im.width/im.height,'pw':im.width,'ph':im.height}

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
assets={'finished':finished,'awardCats':json.load(open(os.path.join(HERE,'award-categories.json'))),'addressForms':json.load(open(os.path.join(HERE,'address-forms.json'))),'badges':badges,'collarSizes':json.load(open(os.path.join(HERE,'collar-sizes.json'))),'medalDevs':json.load(open(os.path.join(HERE,'medal-photo-devices.json'))),'medals':medals,'medalIds':list(MJ.keys()),'ribbons':ribbons,'devices':devs,'images':imgs,'seals':seals,'preset':{'awards':pres}}
data='const ASSETS='+json.dumps(assets,separators=(',',':'))+';'
out=tpl.replace('/*__DATA__*/',data).replace('String.raw‹AW›',json.dumps(aw))
open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'memorial-shadowbox-builder.html'),'w').write(out)
print(len(out), [ (p['id'],p['dev']) for p in pres][:3], {k:round(v['ar'],3) for k,v in imgs.items()})
