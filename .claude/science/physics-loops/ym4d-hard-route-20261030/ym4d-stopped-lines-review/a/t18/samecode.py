# my own comparison of the two releases, file by file, for the modules named as inputs in row 2456 (transfer.md 14421-14460)
import os,re,sys,collections
A='_releases/OpenAI-YM-20261028'; B='_releases/OpenAI-YM-20261104/lean'
def code(p):
    s=open(p,encoding='utf-8',errors='replace').read()
    # nested block comments
    out=[];d=0
    for tok in re.split(r'(/-|-/)',s):
        if tok=='/-': d+=1
        elif tok=='-/': d=max(0,d-1)
        elif d==0: out.append(tok)
    s=''.join(out)
    s=re.sub(r'--[^\n]*','',s)
    return re.sub(r'\s+',' ',s).strip()
names=sys.argv[1:]
idx=collections.defaultdict(list)
for r,ds,fs in os.walk(A):
    for f in fs:
        if f.endswith('.lean'): idx[f[:-5]].append(os.path.relpath(os.path.join(r,f),A))
for n in names:
    for rel in idx.get(n,[]):
        q=os.path.join(B,rel)
        if not os.path.exists(q): print(f'{rel:60s} not at this path in November'); continue
        print(f'{rel:60s}','same code' if code(os.path.join(A,rel))==code(q) else 'CODE DIFFERS')
