import re,sys,json
p='record/FINISH.md'
rows={}
order=[]
with open(p,encoding='utf-8',errors='replace') as f:
    for ln,line in enumerate(f,1):
        m=re.match(r'^\|\s*\**(\d+)[a-z]?\**\s*\|',line)
        if m:
            n=int(m.group(1))
            rows.setdefault(n,[]).append((ln,line.rstrip('\n')))
            order.append((n,ln))
if __name__=='__main__':
    a=sys.argv[1:]
    if a and a[0]=='stat':
        ns=sorted(rows)
        print(len(ns),ns[0],ns[-1])
        big=[n for n in ns if n>=2441]
        for n in big:
            for ln,l in rows[n]:
                print(n,ln,len(l),l[:200].replace('\n',' '))
    else:
        lo=int(a[0]);hi=int(a[1]) if len(a)>1 else lo
        for n in range(lo,hi+1):
            for ln,l in rows.get(n,[]):
                print(f'=== ROW {n} (line {ln}, {len(l)} chars)')
                print(l)
                print()
