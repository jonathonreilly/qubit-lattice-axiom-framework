#!/usr/bin/env python3
# print log rows by number (first table column) ; usage: row.py N [M] [maxlen]
import sys,re
a=int(sys.argv[1]); b=int(sys.argv[2]) if len(sys.argv)>2 else a
mx=int(sys.argv[3]) if len(sys.argv)>3 else 6000
with open('record/FINISH.md',encoding='utf-8',errors='replace') as f:
    for i,l in enumerate(f,1):
        m=re.match(r'\|\s*(\d+)([a-z]?)\s*\|',l)
        if m and a<=int(m.group(1))<=b:
            print('--- line %d len %d'%(i,len(l)))
            print(l.rstrip('\n')[:mx])
