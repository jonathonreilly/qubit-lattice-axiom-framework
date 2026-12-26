import re,glob,io,os
B="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record/"
log=io.open(B+"FINISH.md",encoding="utf-8",errors="replace").read().split("\n")
fs=sorted(glob.glob(B+"ym4d-exercise-1208/committee-snapshot/*/brief*"))
for f in fs:
    d=f.split("/")[-2]; b=f.split("/")[-1]; key=d+"/"+b
    rows=[(i+1,l) for i,l in enumerate(log) if key in l]
    out=[]
    for i,l in rows:
        m=re.match(r"\| (\d+[A-Za-z]*) \|",l); r=m.group(1) if m else "L%d"%i
        st="DONE" if re.search(r"DONE|Ended 20|RESULT",l) else "??"
        k=l.find(key); held="HELD" if re.search(r"held|not dispatched|not run|hold",l[max(0,k-300):k+300]) else ""
        o=re.search(r"Output (?:is )?(library/[\w\-./]+\.md)",l); of=o.group(1) if o else ""
        out.append("%s %s %s %s"%(r,st,held,of if of and not os.path.exists(B+of) else ""))
    if not any(" DONE " in x and "HELD" not in x for x in out):
        print(key,"|","; ".join(out) if out else "no row")
