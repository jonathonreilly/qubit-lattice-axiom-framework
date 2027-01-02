# which files mention a note of the batch: python3 who.py  -> per note: file, count
import os,re
notes={2257:'cmteh-fluxbridge-opus',2259:'cmteh-opencrux-fable',2261:'cmtei-boxgap-astra62',2262:'cmtei-boxgap-fable',2271:'cmtei-neutralslice-opus',2277:'cmtei-periodicflux-astra62',2281:'cmtej-neutralprop',2297:'cmtej-checkneutralprop-astra62',2288:'cmtej-replica-response',2293:'cmtej-compact-block',2294:'cmtej-signed-stiffness',2309:'cmtel-cylinder-splitting',2312:'cmtel-wallrunning',2317:'cmtel-checkwallrunning-opus',2322:'cmten-infrared-stress'}
pat={k:re.compile(re.escape(v)+r'(?![\w-])|\b(?:row|rows|Row|Rows)\b[^.\n]{0,80}?\b%d\b'%k) for k,v in notes.items()}
hits={k:{} for k in notes}
for d,_,fs in os.walk('record'):
    for f in fs:
        if not f.endswith(('.md','.txt')): continue
        p=os.path.join(d,f)
        try: t=open(p,errors='replace').read()
        except Exception: continue
        for k,r in pat.items():
            if notes[k] in t or str(k) in t:
                n=sum(1 for _ in r.finditer(t))
                if n: hits[k][p[7:]]=n
for k in notes:
    print('##',k,notes[k])
    for p,n in sorted(hits[k].items()):
        if notes[k] in p: continue
        print('  ',n,p)
