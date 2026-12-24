# compare the modules that row 2456 names as inputs (transfer.md 14421-14460 and 16560-16590) in the two releases,
# after removing comments, imports, #print and set_option lines
import os,re
A='_releases/OpenAI-YM-20261028'; B='_releases/OpenAI-YM-20261104/lean'
def code(p):
    s=open(p,encoding='utf-8',errors='replace').read()
    out=[];d=0
    for tok in re.split(r'(/-|-/)',s):
        if tok=='/-': d+=1
        elif tok=='-/': d=max(0,d-1)
        elif d==0: out.append(tok)
    s=''.join(out); s=re.sub(r'--[^\n]*','',s)
    s='\n'.join(l for l in s.split('\n') if not re.match(r'\s*(import|#print|set_option)\b',l))
    return re.sub(r'\s+',' ',s).strip()
L='''YM/Spec/Closed YM/Phase/Mixture YM/Euclid/Null YM/Heat/Lift YM/Euclid/Lift YM/Euclid/Words YM/Euclid/Stress YM/Euclid/Differential YM/TraceExtension/Centered YM/OS/Schwinger YM/OS/Slabs YM/OS/Dynamics
YM/Hilbert/Kolmogorov YM/EveryPhase/Pack YM/EveryPhase/Projection YM/Next/BOUNDARY/Core YM/Fields/Spectrum YM/Ground/Spectrum YM/Nonperturbative/HeadlineSpec YM/Spectral/Frequencies YM/Spectral/Projection
YM/TraceExtension/WilsonTrace YM/TraceExtension/Endpoint YM/TraceExtension/Atlas/Global YM/TraceExtension/Prom/Zoom/Running YM/Euclid/Comparator YM/Pert/FirstTarget YM/Pert/Position/Four YM/Independent/Core'''.split()
for m in L:
    a,b=os.path.join(A,m+'.lean'),os.path.join(B,m+'.lean')
    if not os.path.exists(a): print(m,'not in October'); continue
    if not os.path.exists(b): print(m,'not in November'); continue
    print(f'{m:45s}','same code' if code(a)==code(b) else 'DIFFERS')
# whole directories used by the short-distance comparison
for d in ['YM/TraceExtension/Atlas','YM/TraceExtension/Prom/Zoom','YM/Push/STRESS_FLUX','YM/TraceExtension']:
    n=k=0;bad=[]
    for r,ds,fs in os.walk(os.path.join(A,d)):
        for f in fs:
            if f.endswith('.lean'):
                rel=os.path.relpath(os.path.join(r,f),A); q=os.path.join(B,rel); n+=1
                if os.path.exists(q) and code(os.path.join(A,rel))==code(q): k+=1
                else: bad.append(rel)
    print(d,k,'of',n,'same;',bad[:12])
