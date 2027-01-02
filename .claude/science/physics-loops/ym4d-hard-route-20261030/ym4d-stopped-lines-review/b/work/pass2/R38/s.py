# usage: s.py [-i] [-w N] [-m MAX] [-x exclude,exclude] [-p pathfilter] REGEX
import re,sys,os,argparse
ap=argparse.ArgumentParser()
ap.add_argument('-i',action='store_true'); ap.add_argument('-w',type=int,default=150)
ap.add_argument('-m',type=int,default=60); ap.add_argument('-x',default=''); ap.add_argument('-p',default='')
ap.add_argument('-c',action='store_true',help='counts per file only'); ap.add_argument('-k',type=int,default=3,help='max per file')
ap.add_argument('rx')
a=ap.parse_args()
rx=re.compile(a.rx, re.I if a.i else 0)
ex=[e for e in a.x.split(',') if e]
tot=0; shown=0
for root,ds,fs in os.walk('record'):
    ds.sort()
    for f in sorted(fs):
        if not f.endswith('.md') or f.startswith('._'): continue
        p=os.path.join(root,f)
        if any(e in p for e in ex): continue
        if a.p and not re.search(a.p,p): continue
        try: t=open(p,errors='replace').read()
        except Exception: continue
        ms=list(rx.finditer(t))
        if not ms: continue
        tot+=len(ms)
        if a.c: print(len(ms),p); continue
        last=-10**9; n=0
        for m in ms:
            if m.start()-last<a.w: continue
            last=m.start(); n+=1
            if n>a.k: break
            shown+=1
            if shown>a.m: continue
            ln=t.count('\n',0,m.start())+1
            s=t[max(0,m.start()-a.w):m.end()+a.w].replace('\n',' / ')
            print(f"{p}:{ln}: {s}\n")
print('TOTAL',tot,'shown',min(shown,a.m))
