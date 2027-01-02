# find every file-like token in the snapshot and test whether it exists at the stated place
import re,os,sys
p='work/attack2/h8/review-snapshot.md'
T=open(p,encoding='utf-8').read().split('\n')
idx={}
for base in ('record','work','_releases','_astra-thread'):
    for d,ds,fs in os.walk(base):
        for f in fs:
            idx.setdefault(f,[]).append(os.path.join(d,f))
seen={}
tok=re.compile(r'`([^`]+)`')
for i,l in enumerate(T,1):
    for m in tok.finditer(l):
        s=m.group(1).strip()
        if re.search(r'\.(md|txt|lean|py|c|log|patch|jsonl|pdf|tsv|out)$',s) or s.endswith('/') or '/' in s:
            seen.setdefault(s,[]).append(i)
def cand(s):
    out=[s,'record/library/'+s,'record/'+s,'work/'+s,'work/attack2/'+s,'_releases/OpenAI-YM-20261104/lean/'+s]
    return out
for s,ls in seen.items():
    ok=[c for c in cand(s) if os.path.exists(c)]
    if ok: 
        print('OK  ',s,ls[:6],'->',ok[0]); continue
    b=os.path.basename(s.rstrip('/'))
    print('MISS',s,ls[:6],'by name:',idx.get(b,[])[:4])
