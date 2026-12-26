# mentions of a note in files that my report does not cite yet: python3 mentions.py ROW [width] [maxperfile]
import os,re,sys
sys.path.insert(0,'work/pass2/R36')
notes={2257:'cmteh-fluxbridge-opus',2259:'cmteh-opencrux-fable',2261:'cmtei-boxgap-astra62',2262:'cmtei-boxgap-fable',2271:'cmtei-neutralslice-opus',2277:'cmtei-periodicflux-astra62',2281:'cmtej-neutralprop',2297:'cmtej-checkneutralprop-astra62',2288:'cmtej-replica-response',2293:'cmtej-compact-block',2294:'cmtej-signed-stiffness',2309:'cmtel-cylinder-splitting',2312:'cmtel-wallrunning',2317:'cmtel-checkwallrunning-opus',2322:'cmten-infrared-stress'}
k=int(sys.argv[1]); w=int(sys.argv[2]) if len(sys.argv)>2 else 300; m=int(sys.argv[3]) if len(sys.argv)>3 else 6
only=sys.argv[4] if len(sys.argv)>4 else None
rep=open('work/pass2/R36.md').read()
r=re.compile(re.escape(notes[k])+r'(?![\w-])|\b%d\b'%k)
skip=re.compile(r'FINISH\.md|ROW_INDEX|/brief-|BRIEF-|/index\.md|prompt\.txt|question\.txt|dispatch-queue|REPORT_INDEX')
for d,_,fs in os.walk('record'):
    for f in sorted(fs):
        if not f.endswith(('.md','.txt')): continue
        p=os.path.join(d,f)[7:]
        if skip.search(p) or notes[k] in p: continue
        if only:
            if only not in p: continue
        elif f in rep: continue
        L=open('record/'+p,errors='replace').read().split('\n')
        hs=[(i+1,l) for i,l in enumerate(L) if r.search(l)]
        # keep real mentions of the row (not numbers in tables of data)
        hs=[(i,l) for i,l in hs if notes[k] in l or re.search(r'(?i)\brows?\b|\|\s*\**%d'%k,l)]
        if not hs: continue
        print('##',p,len(hs))
        for i,l in hs[:m]:
            j=r.search(l).start(); a=max(0,j-w//3)
            print('   L%d: %s'%(i,l[a:a+w]))
