import re,sys
# print rows by number from FINISH.md
path="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record/FINISH.md"
rows={}
with open(path,encoding='utf-8',errors='replace') as f:
    for i,l in enumerate(f,1):
        m=re.match(r'^\|\s*(\d+)\s*\|',l)
        if m:
            rows.setdefault(int(m.group(1)),[]).append((i,l.rstrip('\n')))
if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="stat":
        ks=sorted(rows); print(len(ks),ks[0],ks[-1])
        print([k for k in range(1924,2441) if k not in rows][:50])
        print(sum(len(l) for k in range(1924,2441) for _,l in rows.get(k,[])))
    else:
        cut=int(sys.argv[2]) if len(sys.argv)>2 else 100000
        for a in sys.argv[1].split(','):
            if '-' in a:
                lo,hi=map(int,a.split('-')); r=range(lo,hi+1)
            else: r=[int(a)]
            for k in r:
                for ln,l in rows.get(k,[]):
                    print(f"[L{ln}] {l[:cut]}")
                    print()
