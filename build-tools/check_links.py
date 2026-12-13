
import re,zlib,sys
d=open(sys.argv[1],'rb').read()
links=len(re.findall(rb'/Subtype\s*/Link',d)); dests=set(re.findall(rb'page-1-plate|page-2-top|exp-\d+',d))
for m in re.finditer(rb'stream\r?\n(.*?)endstream',d,re.S):
    try: t=zlib.decompress(m.group(1))
    except Exception: continue
    links+=len(re.findall(rb'/Subtype\s*/Link',t)); dests|=set(re.findall(rb'page-1-plate|page-2-top|exp-\d+',t))
print('Link annotations:',links,'| named destinations:',len(dests),'| has page-1-plate:',b'page-1-plate' in dests,'| external URIs:',len(re.findall(rb'/URI',d)))
