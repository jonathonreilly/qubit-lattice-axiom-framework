import os,re,sys
from collections import deque
root=sys.argv[1]; start=sys.argv[2]; targets=sys.argv[3:]
prev={start:None}; q=deque([start]); n=0
while q:
    m=q.popleft(); p=os.path.join(root,m.replace('.','/')+'.lean')
    if not os.path.exists(p): continue
    n+=1
    with open(p,encoding='utf-8') as f:
        for line in f:
            s=line.strip()
            if s.startswith('import '):
                for d in s[7:].split():
                    if d not in prev: prev[d]=m; q.append(d)
            elif s and not s.startswith(('--','/-','public','module')) and 'import' not in s: 
                if not s.startswith('import'): break
print('modules reached from',start,':',n)
for t in targets:
    if t in prev:
        path=[]; x=t
        while x: path.append(x); x=prev[x]
        print(t,'REACHED in',len(path)-1,'steps')
    else: print(t,'not reached')
