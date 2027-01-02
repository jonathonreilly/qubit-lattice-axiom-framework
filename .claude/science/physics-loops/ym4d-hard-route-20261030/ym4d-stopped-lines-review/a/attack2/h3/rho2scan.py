import os,re,sys
roots=['record/library','_astra-thread','record/committee-Y','record/ym4d-plan-2498']
pat=re.compile(r'(\\?rho_\{?2\}?|ρ₂|ρ_2|spin-two (?:spectral|measure|density|weight))[^\n]{0,160}?(\\le(?:q)?\s*C|≤\s*C|O\(z\)|O\(s\)|O\(b\^?2\)|bounded (?:above|by)|linear(?:ly)? bound|finite ceiling)',re.I)
skip=('stopped-lines','review','refute-','sweep','cross.md')
n=0;hits=0
for root in roots:
    for d,_,fs in os.walk(root):
        for f in fs:
            if any(s in f for s in skip): continue
            if not f.endswith(('.md','.txt','.tex','.lean','.json','.jsonl')): continue
            p=os.path.join(d,f)
            if os.path.getsize(p)>3e7: continue
            n+=1
            for i,l in enumerate(open(p,encoding='utf-8',errors='replace'),1):
                m=pat.search(l)
                if m:
                    hits+=1
                    if hits<=60: print(p+':'+str(i),'...',l[max(0,m.start()-60):m.end()+120].replace('\n',' '))
print('files',n,'hits',hits)
