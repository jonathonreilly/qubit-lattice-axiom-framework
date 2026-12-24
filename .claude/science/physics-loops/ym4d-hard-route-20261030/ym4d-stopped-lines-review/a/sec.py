"""usage: sec.py file            -> outline with char offsets
          sec.py file a b        -> characters a..b
          sec.py file line A B   -> lines A..B with numbers"""
import sys,re
p=sys.argv[1]
s=open(p,encoding='utf-8',errors='replace').read()
if len(sys.argv)==2:
    off=0
    for i,l in enumerate(s.split('\n'),1):
        if re.match(r'^#{1,5} ',l): print(i,off,l[:170])
        off+=len(l)+1
    print('total chars',len(s),'lines',s.count('\n')+1)
elif sys.argv[2]=='line':
    a,b=int(sys.argv[3]),int(sys.argv[4])
    for i,l in enumerate(s.split('\n'),1):
        if a<=i<=b: print(f'{i}: {l}')
else:
    a,b=int(sys.argv[2]),int(sys.argv[3]); print(s[a:b])
