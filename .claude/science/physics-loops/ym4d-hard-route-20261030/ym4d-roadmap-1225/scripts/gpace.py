#!/usr/bin/env python3
# Prints "GO|WAIT line used" for the Google weekly allowance (agy usage), see run.zsh.
import subprocess,re,time,calendar,pathlib
Q=pathlib.Path(__file__).resolve().parent; W=7*86400; now=time.time()
o=subprocess.run(["agy","usage"],capture_output=True,text=True,timeout=120).stdout
w=re.search(r"Gemini Models\s+Weekly Limit Remaining\s+(\d+)%\s+(\S+)?",o); h=re.search(r"Gemini Models\s+Five Hour Limit Remaining\s+(\d+)%",o)
if not w: print("WAIT no reading"); raise SystemExit
u=100-int(w[1]); r=calendar.timegm(time.strptime(w[2],"%Y-%m-%dT%H:%M:%SZ")) if w[2] else now+W
t0,u0=r-W,4.
f=Q/"pace.from"
if f.exists():
    a,b=map(float,f.read_text().split())
    if a>=t0: t0,u0=a,b
line=u0+(97-u0)*max(0,now-t0)/(r-t0)
print("GO" if u<=line and int(h[1])>=20 else "WAIT", f"line {line:.1f} used {u} five-hour left {h[1]}")
