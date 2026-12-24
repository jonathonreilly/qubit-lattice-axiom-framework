import re,sys
path="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record/FINISH.md"
lo,hi,cut=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
with open(path,encoding='utf-8',errors='replace') as f:
    for i,l in enumerate(f,1):
        m=re.match(r'^\|\s*(\d+)\s*\|\s*(.*?)\|',l)
        if not m: continue
        k=int(m.group(1))
        if not(lo<=k<=hi): continue
        body=l[m.end():].strip().rstrip('|').strip()
        # find best start
        idx=-1
        for pat in (r'RESULT',r'VERDICT',r'\*\*Ended',r'DONE 20',r'\bDONE\b',r'Ended 20',r'done'):
            ms=[x.start() for x in re.finditer(pat,body)]
            if ms:
                idx=ms[0]; break
        s=body[idx:] if idx>=0 else body
        print(f"{k} {m.group(2).strip()} :: {s[:cut]}")
