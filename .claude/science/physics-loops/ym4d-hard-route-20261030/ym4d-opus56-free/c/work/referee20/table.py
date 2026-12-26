import re,glob
rows={}
for fn in sorted(glob.glob("res*.txt")+glob.glob("scan8.txt")):
    for l in open(fn):
        m=re.match(r"L (\d+) b (\S+) (hot|cold|half) nt (\d+) nm (\d+) nor (\d+) seed (\d+)  e (\S+) \+- (\S+)  sd\(e\) (\S+)  C=4L\^4var (\S+)",l)
        if m:
            L,b,st,nt,nm,nor,sd,e,er,s,C=m.groups()
            rows.setdefault(int(L),[]).append((float(b),st,int(nt),int(nm),int(nor),e,er,s,C))
for L in sorted(rows):
    print("\n### L = %d\n"%L); print("| b | start | therm. + meas. sweeps (x overrel.) | e | error | sd(e) | 4L^4 var(e) |"); print("|---|---|---|---|---|---|---|")
    for r in sorted(rows[L],key=lambda r:(r[0],{"hot":0,"half":1,"cold":2}[r[1]])): print("| %.4f | %s | %d + %d (x%d) | %s | %s | %s | %s |"%r)
