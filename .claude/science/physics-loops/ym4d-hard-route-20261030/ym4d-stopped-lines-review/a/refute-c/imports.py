#!/usr/bin/env python3
# Build the local import graph of the November release from the source headers (read only).
import os,sys,re,pickle
root=sys.argv[1]; out=sys.argv[2]
imp={}
pat=re.compile(r'^\s*(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?([^\s]+)')
n=0
for d,ds,fs in os.walk(root):
    ds[:]=[x for x in ds if not x.startswith('.')]
    for f in fs:
        if not f.endswith('.lean'): continue
        p=os.path.join(d,f)
        rel=os.path.relpath(p,root)[:-5]
        mod=rel.replace(os.sep,'.')
        L=[]; depth=0
        with open(p,encoding='utf-8',errors='replace') as h:
            for line in h:
                s=line.strip()
                if depth>0:
                    depth+=s.count('/-')-s.count('-/'); 
                    if depth<0: depth=0
                    continue
                if s.startswith('/-'):
                    depth+=s.count('/-')-s.count('-/')
                    continue
                if s=='' or s.startswith('--') or s=='module' or s=='prelude': continue
                m=pat.match(line)
                if m:
                    rest=re.split(r'\bimport\b',line)
                    for r in rest[1:]:
                        for w in r.split():
                            if w in('public','meta','all'): continue
                            if w.startswith('--'): break
                            L.append(w.replace('«','').replace('»',''))
                    continue
                break
        imp[mod]=L; n+=1
pickle.dump(imp,open(out,'wb'))
print('files',n)
