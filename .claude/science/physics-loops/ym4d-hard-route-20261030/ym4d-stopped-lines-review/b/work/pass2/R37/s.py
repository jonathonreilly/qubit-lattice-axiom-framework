# usage: python3 -I s.py [-m MAX] [-w WIDTH] [-g GLOBSET] REGEX
# searches record files with context around each match; GLOBSET: lib, fin, big, all
import sys,re,glob,os
a=sys.argv[1:]
MAX=60;W=160;G='all';ic=re.I;skip=[]
while a and a[0].startswith('-'):
    o=a.pop(0)
    if o=='-m': MAX=int(a.pop(0))
    elif o=='-w': W=int(a.pop(0))
    elif o=='-g': G=a.pop(0)
    elif o=='-c': ic=0
    elif o=='-x': skip.append(a.pop(0))
pat=re.compile(a[0],ic)
R='record/'
big=[R+'ym4d-fresh-attack-astra63/build.md',R+'ym4d-method-transfer-astra63/transfer.md',R+'ym4d-method-transfer-1214-astra63/transfer.md',R+'ym4d-fresh-attack-b-astra63/build.md',R+'ym4d-two-slab-astra63/solution.md',R+'ym4d-two-slab-b-astra63/solution.md',R+'ym4d-cube-attack-astra63/solution.md',R+'ym4d-link-cov-astra63/solution.md']
sets={'fin':[R+'FINISH.md'],'big':big,'lib':sorted(glob.glob(R+'library/*.md'))}
other=[]
if G in('all','oth'):
    for root,d,f in os.walk('record'):
        if root.startswith('record/library'): continue
        for x in f:
            p=os.path.join(root,x)
            if x.endswith(('.md','.txt')) and p not in big and p!=R+'FINISH.md': other.append(p)
    other.sort()
sets['oth']=other
files={'all':sets['fin']+sets['big']+sets['lib']+other,'lb':sets['fin']+sets['lib']}.get(G) or sets[G]
n=0;cnt={};seen=set()
for p in files:
    if any(s in p for s in skip): continue
    try: t=open(p,errors='replace').read()
    except Exception as e: continue
    ln=0
    for i,l in enumerate(t.split('\n'),1):
        ms=list(pat.finditer(l))
        if not ms: continue
        cnt[p]=cnt.get(p,0)+1
        key=l[max(0,ms[0].start()-60):ms[0].end()+60]
        if key in seen: continue
        seen.add(key)
        if n<MAX:
            n+=1
            m=ms[0]
            s=max(0,m.start()-W);e=min(len(l),m.end()+W)
            row=''
            if p.endswith('FINISH.md'):
                r=re.match(r'\| (\d+) ',l); row='[row %s]'%r.group(1) if r else ''
            print(f"{p[7:]}:{i}{row}: …{l[s:e]}…" + (f"  (+{len(ms)-1})" if len(ms)>1 else ''))
print('--- files:',len(cnt),'lines:',sum(cnt.values()),'shown',n)
if sum(cnt.values())>n:
    for p,c in sorted(cnt.items(),key=lambda x:-x[1])[:40]: print('   ',c,p[7:])
