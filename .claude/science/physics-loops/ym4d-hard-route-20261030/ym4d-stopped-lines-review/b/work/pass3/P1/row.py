import re,sys
t=open('record/FINISH.md').read().split('\n')
rows={}
for i,l in enumerate(t):
    m=re.match(r'\|\s*(\d+[A-Za-z]*)\s*\|',l)
    if m:
        rows.setdefault(m.group(1),[]).append((i+1,l))
if __name__=='__main__':
    lim=int(sys.argv[1])
    for r in sys.argv[2:]:
        for (n,l) in rows.get(r,[]):
            print('### row',r,'line',n,'len',len(l))
            print(l[:lim])
            print()
