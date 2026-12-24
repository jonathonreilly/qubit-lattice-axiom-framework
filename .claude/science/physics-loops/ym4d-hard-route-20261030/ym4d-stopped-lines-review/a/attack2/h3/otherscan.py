import os,re
pats={
 'spin-two + bound': r'(spin[- ]two|rho_2|\\rho_2|ρ₂|ρ_2)[^\n]{0,160}(bounded|\\le ?C|≤ ?C|O\(s\)|O\(z\)|<\\infty|< ?∞)',
 'T^{10}/t^{10} curl bounded': r'(t|T|R)\^\{?10\}?[^\n]{0,120}(bounded|\\le ?C|≤ ?C|limsup|\\limsup)',
 'null energy': r'(null energy|ANEC|averaged null)',
 'a-theorem': r'(a-theorem|Hartman|Mathys|Komargodski)',
}
files=[]
for r,ds,fs in os.walk('record'):
    if '/_astra-thread' in r or 'committee-snapshot' in r: continue
    for f in fs:
        if f.endswith('.md') and f!='FINISH.md': files.append(os.path.join(r,f))
res={}
for p in files:
    try: L=open(p,encoding='utf-8',errors='replace').read().split('\n')
    except: continue
    c={}
    for k,v in pats.items():
        rx=re.compile(v)
        hit=[i for i,l in enumerate(L,1) if rx.search(l)]
        if hit: c[k]=(len(hit),hit[:5])
    if c: res[p]=c
tot=sorted(res.items(), key=lambda kv:-sum(x[0] for x in kv[1].values()))
for p,c in tot[:45]: print(p,{k:v for k,v in c.items()})
print(len(files),'files,',len(res),'with hits')
