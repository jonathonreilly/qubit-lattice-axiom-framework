#!/usr/bin/env python3
"""s.py REGEX [-w WIDTH] [-m MAXPERFILE] [-t TOTAL] [-p PATHREGEX] [-x EXCLUDEPATHREGEX] [-i]
Search .md/.txt under record/, print file:line and a window of characters around each hit."""
import re,sys,os,argparse
ap=argparse.ArgumentParser()
ap.add_argument('rx'); ap.add_argument('-w',type=int,default=220); ap.add_argument('-m',type=int,default=6)
ap.add_argument('-t',type=int,default=120); ap.add_argument('-p',default=None); ap.add_argument('-x',default=None)
ap.add_argument('-i',action='store_true'); ap.add_argument('-l',action='store_true',help='files only with counts')
a=ap.parse_args()
rx=re.compile(a.rx, re.I if a.i else 0)
root='record'
skip=re.compile(r'(nodeweights|/data/|packets|bridges\d|/guide/|\.log$|/node|census|/out/)')
tot=0; files=[]
for d,_,fs in os.walk(root):
    for f in fs:
        if not (f.endswith('.md') or f.endswith('.txt')): continue
        p=os.path.join(d,f)
        if skip.search(p): continue
        if a.p and not re.search(a.p,p): continue
        if a.x and re.search(a.x,p): continue
        files.append(p)
files.sort()
for p in files:
    n=0
    try: fh=open(p,encoding='utf-8',errors='replace')
    except Exception: continue
    cnt=0
    for i,line in enumerate(fh,1):
        for m in rx.finditer(line):
            cnt+=1
            if a.l: continue
            if n>=a.m: break
            s=max(0,m.start()-a.w//2); e=min(len(line),m.end()+a.w//2)
            print(f"{p[7:]}:{i}: …{line[s:e].strip()}…"); n+=1; tot+=1
            if tot>=a.t: print('TOTAL LIMIT'); sys.exit()
            break
    if a.l and cnt: print(cnt,p[7:])
