# usage: python3 -I s.py SET REGEX [BEFORE AFTER MAXPERFILE MAXTOTAL]
# SET: big = large run files; later = notes of the later committees and runs; all = every note; lib = record/library/*.md (not prior)
# prints file, line number and a short context; reading aid for batch R08 only
import re,sys,io,os,glob
R="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record/"
st=sys.argv[1]; rx=re.compile(sys.argv[2],re.I)
b=int(sys.argv[3]) if len(sys.argv)>3 else 100
a=int(sys.argv[4]) if len(sys.argv)>4 else 200
mpf=int(sys.argv[5]) if len(sys.argv)>5 else 3
mt=int(sys.argv[6]) if len(sys.argv)>6 else 40
big=[R+x for x in ["ym4d-fresh-attack-astra63/build.md","ym4d-fresh-attack-astra63/plan.md","ym4d-method-transfer-astra63/transfer.md","ym4d-method-transfer-1214-astra63/transfer.md","ym4d-fresh-attack-b-astra63/build.md","ym4d-fresh-attack-b-astra63/plan.md","ym4d-two-slab-astra63/solution.md","ym4d-two-slab-b-astra63/solution.md","ym4d-cube-attack-astra63/solution.md","ym4d-link-cov-astra63/solution.md"]]
big=[x for x in big if os.path.exists(x)]
lib=sorted(glob.glob(R+"library/*.md"))
cy=sorted(glob.glob(R+"committee-Y/*"))+sorted(glob.glob(R+"committee-Y/*/*"))
cy=[x for x in cy if os.path.isfile(x)]
plans=sorted(glob.glob(R+"ym4d-plan-*/*"))
plans=[x for x in plans if os.path.isfile(x) and x.endswith((".md",".txt"))]
later=[x for x in lib if not os.path.basename(x).startswith("gap-") and not re.match(r"[a-c][0-9]",os.path.basename(x))]
sets={"big":big,"lib":lib,"later":later+big+cy+plans,"all":lib+big+cy+plans+[R+"FINISH.md"],"log":[R+"FINISH.md"],"cy":cy+plans,"prior":sorted(glob.glob(R+"library/prior/*.md"))}
files=sets.get(st) or [R+st]
tot=0; hitfiles={}
for f in files:
    n=0
    try: fh=io.open(f,encoding="utf-8",errors="replace")
    except Exception as e: continue
    for i,l in enumerate(fh,1):
        for m in rx.finditer(l):
            n+=1; hitfiles[f]=n
            if n<=mpf and tot<mt:
                tot+=1
                s=l[max(0,m.start()-b):m.end()+a].replace("\n"," ")
                print(f.replace(R,""),"L%d:"%i,"..."+s+"...")
print("---- files with hits:",len(hitfiles))
print("; ".join(os.path.relpath(f,R)+"="+str(c) for f,c in list(hitfiles.items())[:60]))
