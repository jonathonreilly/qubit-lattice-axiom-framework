#!/usr/bin/env python3
# usage: row.py N [start] [len]   prints row N of FINISH.md
import sys,re
p="(SSD)/Mac Storage/Work/Codex/ym4d/review-a/record/FINISH.md"
n=sys.argv[1]
start=int(sys.argv[2]) if len(sys.argv)>2 else 0
ln=int(sys.argv[3]) if len(sys.argv)>3 else 6000
with open(p,encoding='utf-8',errors='replace') as f:
    for i,l in enumerate(f,1):
        if re.match(r'\|\s*'+re.escape(n)+r'\s*\|',l):
            print("LINE",i,"LEN",len(l))
            print(l[start:start+ln])
