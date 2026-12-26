import os,re,collections,sys
sys.path.insert(0,'work/t18')
A='_releases/OpenAI-YM-20261028'; B='_releases/OpenAI-YM-20261104/lean'
def code(p):
    s=open(p,encoding='utf-8',errors='replace').read()
    out=[];d=0
    for tok in re.split(r'(/-|-/)',s):
        if tok=='/-': d+=1
        elif tok=='-/': d=max(0,d-1)
        elif d==0: out.append(tok)
    s=''.join(out); s=re.sub(r'--[^\n]*','',s)
    return re.sub(r'\s+',' ',s).strip()
tot=collections.Counter(); per=collections.defaultdict(collections.Counter); diff=collections.defaultdict(list)
for r,ds,fs in os.walk(os.path.join(A,'YM')):
    for f in fs:
        if not f.endswith('.lean'): continue
        rel=os.path.relpath(os.path.join(r,f),A); top='/'.join(rel.split('/')[:2]); q=os.path.join(B,rel)
        k='missing' if not os.path.exists(q) else ('same' if code(os.path.join(A,rel))==code(q) else 'changed')
        tot[k]+=1; per[top][k]+=1
        if k!='same': diff[top].append(rel+' '+k)
print(dict(tot))
for t in ['YM/OS','YM/Euclid','YM/Hilbert','YM/Phase','YM/Spec','YM/Heat','YM/Nonperturbative','YM/Spectral','YM/TraceExtension','YM/Pert','YM/EveryPhase','YM/Independent','YM/Fields','YM/Ground','YM/OPE','YM/Contacts','YM/Extraction','YM/Next']:
    print(t,dict(per[t]),diff[t][:8])
