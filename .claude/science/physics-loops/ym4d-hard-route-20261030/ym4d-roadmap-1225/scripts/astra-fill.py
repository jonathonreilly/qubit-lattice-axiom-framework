#!/usr/bin/env python3
# fill.py MACHINE FLOOR CAP DEADLINE START_USE START_TIME: keeps enough Astra sessions running that the week's allowance is used by DEADLINE (epoch). Owner 2026-12-26.
# Jobs: lines "row folder" in fill.txt beside this file. A lane is started (fill-lane.sh row folder) when the projection falls short, at most two every 8 minutes, never above CAP sessions or below FLOOR MB of usable memory. Ends when the file "full" no longer holds.
import sys,time,subprocess,os,glob,re
P=os.path.dirname(os.path.abspath(__file__)); m=sys.argv[1]; floor,cap,dl,u0,t0=map(float,sys.argv[2:7])
def sh(c): return subprocess.run(c,shell=True,capture_output=True,text=True).stdout
def use():
    b=None
    for f in glob.glob(os.path.expanduser('~/.codex/sessions/*/*/*/rollout-*.jsonl')):
        if time.time()-os.path.getmtime(f)>3600: continue
        for l in open(f,errors='ignore').read()[-400000:].splitlines():
            g=re.search(r'"used_percent":([0-9.]+),"window_minutes":10080,"resets_at":(\d+)',l); t=re.search(r'"timestamp":"([^"]+)"',l)
            if g and t and (b is None or t[1]>b[0]): b=(t[1],float(g[1]),int(g[2]))
    return b
def mem():
    s=sh('vm_stat'); pg=int(re.search(r'page size of (\d+)',s)[1]); v=lambda k:int(re.search(k+r':\s+(\d+)',s)[1])
    return (v('Pages free')+v('Pages inactive')+v('Pages speculative'))*pg/2**20
sess=0.; last=time.time()
while time.time()<dl:
    n=int(sh("pgrep -f 'bin/codex exec -m gpt-6.3-astra' | wc -l")); full=float(open(P+'/full').read()); b=use(); now=time.time()
    sess+=n*(now-last)/3600; last=now
    if b and abs(b[2]-full)>3600: print('reset seen',b,flush=True); break
    u=b[1] if b else u0; rate=(u-u0)/sess if sess>.7*n and u>u0+2 else (0.9 if m=='mini' else 2.8)
    hrs=max(.2,(dl-now)/3600); want=1.15*(100-u)/hrs/max(rate,.2); M=mem(); add=0
    if u<98 and n<cap and M>floor and n<want:
        jobs=[l.split() for l in open(P+'/fill.txt') if l.strip()]
        for r,f in jobs:
            if add>=min(2,want-n,cap-n): break
            try: os.mkdir(P+'/.fill-'+r)
            except FileExistsError: continue
            subprocess.Popen(['zsh',P+'/fill-lane.sh',r,f],stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,start_new_session=True); add+=1
    print(time.strftime('%FT%TZ',time.gmtime()),f'use {u} sessions {n} rate {rate:.2f}/session-hour want {want:.1f} memory {M:.0f} MB started {add}',flush=True); time.sleep(480)
print('ended',flush=True)
