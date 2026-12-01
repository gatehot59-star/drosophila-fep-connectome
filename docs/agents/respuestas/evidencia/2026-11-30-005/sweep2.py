# sweep2.py - barrido de Kaggle (dos cuentas) buscando el motor DBC3 original.
# Solo lectura sobre Kaggle. Nunca imprime tokens.
# Uso:  python3 sweep2.py --selftest
#       python3 sweep2.py <credenciales.json> <directorio_de_salida>
# credenciales.json: lista de objetos con username y token.
import json,urllib.request,urllib.parse,urllib.error,sys,time,re,base64,gzip,zlib,io,zipfile,os,hashlib,tarfile
SIG=[b'dbc3_motor',b'DBC3_Weights',b'DBC3_State',b'DBC3_Result',b'dbc3_step',b'dbc3_state_reset',b'dbc3_param_count',
     b'DBC3_HM',b'DBC3_DIN',b'DBC3_DOUT',b'dbc3_block',b'dbc3_swarm']
CSIG=[b'#ifndef',b'#include',b'typedef struct']
B64RUN=re.compile(rb'((?:[A-Za-z0-9+/]{32,}={0,2}(?:\\n|\\r|[\s"\',])*)+)([A-Za-z0-9+/]{1,31}={0,2})?')
SEP=re.compile(rb'\\n|\\r|[\s"\',]')
FNAME=re.compile(r'''(?:writefile\s+|open\(\s*f?['"]|Path\(\s*f?['"])([\w./{}-]+\.(?:h|c|hpp|cpp|ino|cc))\b''')
CAND=re.compile(r'\.(h|c|hpp|cpp|ino|cc|zip|tar|gz|tgz|7z|bin)$|dbc3|motor|dualbrain|guardian|swarm',re.I)

def scan(b,depth=0,tag=''):
    hits=set()
    for p in SIG:
        if p in b: hits.add(tag+p.decode())
    if depth>0:
        for p in CSIG:
            if p in b: hits.add(tag+'C:'+p.decode())
    n=len(re.findall(rb'dbc3',b,re.I))
    if n: hits.add(tag+'dbc3x%d'%n)
    if depth<3:
        for m in B64RUN.finditer(b):
            core=SEP.sub(b'',m.group(1)); tail=m.group(2) or b''
            if len(core)<120: continue
            seen=set()
            for s in ((core,core+tail) if tail else (core,)):
                s=s.rstrip(b'=')
                s=s[:len(s)-(1 if len(s)%4==1 else 0)]
                try: d=base64.b64decode(s+b'='*(-len(s)%4))
                except Exception: continue
                outs=[d]
                for wb in (47,-15):
                    try:
                        dd=zlib.decompressobj(wb).decompress(d)
                        if dd: outs.append(dd)
                    except Exception: pass
                for dd in outs:
                    k=hashlib.md5(dd).digest()
                    if k in seen: continue
                    seen.add(k)
                    hits|=scan(dd,depth+1,tag+'b64>')
                    hits|=scan_archive(dd,depth+1,tag+'b64>')
    return hits

def scan_archive(d,depth,tag):
    hits=set()
    if d[:2]==b'PK':
        try:
            z=zipfile.ZipFile(io.BytesIO(d))
            for n in z.namelist():
                if CAND.search(n): hits.add(tag+'zipname:'+n)
                try: hits|=scan(z.read(n),depth+1,tag+'zip:'+n+'>')
                except Exception: pass
        except Exception: pass
    if d[:2]==b'\x1f\x8b' or d[257:262]==b'ustar':
        try:
            t=tarfile.open(fileobj=io.BytesIO(d))
            for m in t.getmembers():
                if CAND.search(m.name): hits.add(tag+'tarname:'+m.name)
                if m.isfile() and m.size<30_000_000:
                    try: hits|=scan(t.extractfile(m).read(),depth+1,tag+'tar:'+m.name+'>')
                    except Exception: pass
        except Exception: pass
    return hits

def nbtext(src):
    # si es ipynb, junta fuentes y salidas de celdas en texto plano
    try:
        j=json.loads(src)
        if not isinstance(j,dict) or 'cells' not in j: return src
    except Exception: return src
    out=[]
    for c in j.get('cells',[]):
        s=c.get('source','')
        out.append(''.join(s) if isinstance(s,list) else str(s))
        for o in c.get('outputs',[]) or []:
            t=o.get('text')
            if t is not None: out.append(''.join(t) if isinstance(t,list) else str(t))
            dd=o.get('data') or {}
            for k,v in dd.items():
                if k.startswith('text'): out.append(''.join(v) if isinstance(v,list) else str(v))
    return '\n'.join(out)

def selftest():
    hdr=b'#ifndef DBC3_MOTOR_H\n#include <math.h>\ntypedef struct { float w[7560]; } DBC3_Weights;\nstatic void dbc3_step(void){}\n'
    import random; rr=random.Random(7)
    big=hdr+b'static const float W[]={'+b','.join(('%.6ff'%rr.uniform(-1,1)).encode() for _ in range(400))+b'};\n'
    ok=True
    def chk(name,cond):
        nonlocal ok
        print('SELFTEST',name,'PASS' if cond else 'FAIL'); ok=ok and cond
    # 1 texto plano
    chk('plano', 'dbc3_step' in scan(b'x = 1\n'+hdr))
    # 2 base64 continuo
    e=base64.b64encode(hdr*4)
    chk('b64', any(h.endswith('dbc3_step') and h.startswith('b64>') for h in scan(b'P="'+e+b'"')))
    # 3 base64 gz partido en lineas dentro de ipynb (\\n literales y comillas)
    g=base64.b64encode(gzip.compress(big)).decode()
    lines=[g[i:i+76] for i in range(0,len(g),76)]
    nb=json.dumps({'cells':[{'cell_type':'code','source':['B = """\n']+[l+'\n' for l in lines]+['"""\n'],'outputs':[]}]})
    chk('ipynb_gz_crudo', any('dbc3_step' in h for h in scan(nb.encode())))
    chk('ipynb_gz_texto', any('dbc3_step' in h for h in scan(nbtext(nb).encode())))
    # 4 zip en base64
    bio=io.BytesIO(); z=zipfile.ZipFile(bio,'w'); z.writestr('src/dbc3_motor.h',hdr); z.close()
    hz=scan(b'Z="'+base64.b64encode(bio.getvalue())+b'"')
    chk('zip', any('zipname:src/dbc3_motor.h' in h for h in hz) and any('dbc3_step' in h for h in hz))
    # 8 zip partido en lineas dentro de ipynb
    bz=base64.b64encode(bio.getvalue()).decode(); lz=[bz[i:i+64] for i in range(0,len(bz),64)]
    nbz=json.dumps({'cells':[{'cell_type':'code','source':['Z = """\n']+[l+'\n' for l in lz]+['"""\n','import os\n'],'outputs':[]}]})
    chk('ipynb_zip_crudo', any('zipname:src/dbc3_motor.h' in h for h in scan(nbz.encode())))
    chk('ipynb_zip_texto', any('zipname:src/dbc3_motor.h' in h for h in scan(nbtext(nbz).encode())))
    # 9 zlib partido en lineas en script .py
    zl=base64.b64encode(zlib.compress(big)).decode(); ll=[zl[i:i+60] for i in range(0,len(zl),60)]
    py=('DATA = (\n'+''.join('    "'+l+'"\n' for l in ll)+')\nprint(1)\n').encode()
    chk('py_zlib_partido', any('dbc3_step' in h for h in scan(py)))
    # 10 tar.gz en base64
    tb=io.BytesIO(); t=tarfile.open(fileobj=tb,mode='w:gz'); ti=tarfile.TarInfo('pkg/dbc3_motor.h'); ti.size=len(big); t.addfile(ti,io.BytesIO(big)); t.close()
    ht=scan(b'T="'+base64.b64encode(tb.getvalue())+b'"')
    chk('targz', any('tarname:pkg/dbc3_motor.h' in h for h in ht) and any('dbc3_step' in h for h in ht))
    # 5 negativo: base64 de ruido y texto sin firma
    noise=base64.b64encode(os.urandom(3000))
    hn=scan(b'N="'+noise+b'"\nprint(1)\n')
    chk('negativo', not any(any(p.decode() in h for p in SIG) for h in hn))
    # 6 negativo C: cabecera ajena en base64 no dispara firma DBC3 pero si marca C
    other=b'#ifndef X_H\n#include <stdio.h>\ntypedef struct {int a;} X;\n'*8
    ho=scan(b'O="'+base64.b64encode(other)+b'"')
    chk('c_ajeno', any('C:#include' in h for h in ho) and not any('dbc3' in h.lower() for h in ho))
    # 7 nombres de archivo
    chk('fname', set(FNAME.findall("%%writefile dbc3_motor.h\nopen('out/test_swarm.c','w')"))=={'dbc3_motor.h','out/test_swarm.c'})
    print('SELFTEST', 'TODO_PASS' if ok else 'HAY_FAIL'); return ok

if len(sys.argv)>1 and sys.argv[1]=='--selftest':
    sys.exit(0 if selftest() else 1)

CRED=sys.argv[1]; ROOT=sys.argv[2]
for d in ('src','out','files'): os.makedirs(ROOT+'/'+d,exist_ok=True)
A=json.load(open(CRED)); TOK={a['username']:a['token'] for a in A}
def get(u,path,raw=False,auth=True,full=None,**q):
    url=full or ('https://www.kaggle.com/api/v1/'+path+('?'+urllib.parse.urlencode(q) if q else ''))
    last=None
    for attempt in range(5):
        try:
            req=urllib.request.Request(url,headers={'Authorization':'Bearer '+TOK[u]} if auth else {})
            b=urllib.request.urlopen(req,timeout=60).read()
            return b if raw else json.loads(b)
        except urllib.error.HTTPError as e:
            last=e
            if e.code in (429,500,502,503,504): time.sleep(6*(attempt+1)); continue
            raise
        except Exception as e:
            last=e; time.sleep(4)
    raise RuntimeError('reintentos agotados: '+repr(last)[:120])
def P(*a):
    print(*a); sys.stdout.flush()

ks=[]
for u in TOK:
    n0=len(ks)
    for page in range(1,40):
        r=get(u,'kernels/list',group='profile',user=u,pageSize=100,page=page)
        if not r: break
        ks+=[dict(u=u,slug=k['ref'].split('/')[1],dt=(k.get('lastRunTime') or '')[:10],title=k.get('title') or '',raw=k) for k in r]
        if len(r)<100: break
    P('LISTA',u,len(ks)-n0)
json.dump(ks,open(ROOT+'/kernels.json','w'))
PRI=re.compile(r'dbc3|nurona|esp32|dualbrain|guardian|swarm|motor|titan',re.I)
ks.sort(key=lambda k:(0 if k['dt'].startswith('2026-02') else (1 if PRI.search(k['slug']+k['title']) else 2),k['dt'],k['slug']))
P('KERNELS',len(ks))
for i,k in enumerate(ks):
    u,slug=k['u'],k['slug']; line=[]; base=u+'__'+slug
    ln=nf=-1
    try:
        fp=ROOT+'/src/'+base+'.json'
        if os.path.exists(fp): d=json.load(open(fp))
        else:
            d=get(u,'kernels/pull',userName=u,kernelSlug=slug); json.dump(d,open(fp,'w'))
        src=(d.get('blob') or {}).get('source') or ''
        ln=len(src)
        h=scan(src.encode('utf-8','replace'))|scan(nbtext(src).encode('utf-8','replace'))
        if h: line.append('SRC:'+','.join(sorted(h))[:600])
        wf=sorted(set(FNAME.findall(src)))
        if wf: line.append('ESCRIBE:'+','.join(wf)[:300])
    except Exception as e:
        line.append('PULL_ERR:'+repr(e)[:100])
    try:
        fp=ROOT+'/out/'+base+'.json'
        if os.path.exists(fp): o=json.load(open(fp))
        else:
            o=get(u,'kernels/output',userName=u,kernelSlug=slug)
            files=list(o.get('files') or []); tok=o.get('nextPageToken'); pg=0
            while tok and pg<30:
                o2=get(u,'kernels/output',userName=u,kernelSlug=slug,pageToken=tok)
                files+=list(o2.get('files') or []); tok=o2.get('nextPageToken'); pg+=1
            o['files']=files; json.dump(o,open(fp,'w'))
        names=[f.get('fileName','') for f in (o.get('files') or [])]
        nf=len(names)
        cc=[f for f in (o.get('files') or []) if CAND.search(f.get('fileName',''))]
        if cc: line.append('SALIDAS:'+','.join(f.get('fileName','') for f in cc[:25]))
        lg=(o.get('log') or '').encode('utf-8','replace')
        hl=scan(lg)
        hl={x for x in hl if not x.startswith('b64>C:')}
        if hl: line.append('LOG:'+','.join(sorted(hl))[:400])
        for f in cc[:40]:
            fn=f.get('fileName',''); url=f.get('url')
            if not url: continue
            dst=ROOT+'/files/'+base+'/'+fn
            try:
                if not os.path.exists(dst):
                    os.makedirs(os.path.dirname(dst),exist_ok=True)
                    b=get(u,None,raw=True,auth=False,full=url)
                    if len(b)>60_000_000: line.append('GRANDE:'+fn); continue
                    open(dst,'wb').write(b)
                else: b=open(dst,'rb').read()
                hf=scan(b,1)|scan_archive(b,1,'')
                hf={x for x in hf if any(p.decode() in x for p in SIG) or 'dbc3' in x.lower() or 'name:' in x}
                if hf: line.append('ARCH['+fn+' md5='+hashlib.md5(b).hexdigest()[:10]+' %dB]:'%len(b)+','.join(sorted(hf))[:500])
            except Exception as e:
                line.append('DL_ERR['+fn+']:'+repr(e)[:80])
    except Exception as e:
        line.append('OUT_ERR:'+repr(e)[:100])
    P(i,u[:5],slug,k['dt'],'src=%d files=%d'%(ln,nf),' || '.join(line) if line else '-')
P('KERNELS_FIN')
for u in TOK:
    try:
        ds=[]
        for page in range(1,20):
            r=get(u,'datasets/list',user=u,page=page)
            if not r: break
            ds+=r
            if len(r)<20: break
        json.dump(ds,open(ROOT+'/datasets_'+u+'.json','w'))
        P('DATASETS',u,len(ds))
        for d in ds:
            ref=d.get('ref') or ''
            try:
                fl=get(u,'datasets/list/'+ref)
                fs=fl.get('datasetFiles') or []
                names=[f.get('name','') for f in fs]
                cc=[n for n in names if CAND.search(n)]
                P('DS',ref,(d.get('lastUpdated') or '')[:10],'files=%d'%len(names),('CAND:'+','.join(cc[:30])) if cc else '-')
            except Exception as e:
                P('DS',ref,'ERR',repr(e)[:100])
    except Exception as e:
        P('DATASETS_ERR',u,repr(e)[:100])
P('FIN_TOTAL')
