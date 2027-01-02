# check that every  L<number> "quote"  in R15.md is a verbatim substring of that line of the note named in the section header
# header form:  ### 2080 | library/gap-phi-engine-astra62.md     (path under record/)
# later-work citations:  `library/x.md` L12 "quote"   are checked against that file
import re,io,sys
B="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/"
md=io.open(B+"work/pass2/R15.md",encoding="utf-8").read().split("\n")
cache={}
def lines(p):
    if p not in cache:
        cache[p]=io.open(B+"record/"+p,encoding="utf-8").read().split("\n")
    return cache[p]
cur=None;ok=bad=0
for n,s in enumerate(md,1):
    m=re.match(r"^### \d+ \| (\S+\.md)",s)
    if m: cur=m.group(1); continue
    if s.startswith("## "): cur=None
    for m in re.finditer(r"(?:`([^`]+\.md)` )?L(\d+)(?:-(\d+))? \"([^\"]+)\"",s):
        f=m.group(1) or cur
        if f is None: print("no file",n,m.group(0)[:80]); bad+=1; continue
        try: L=lines(f)
        except Exception as e: print("no open",n,f); bad+=1; continue
        a=int(m.group(2)); b=int(m.group(3) or a)
        txt=" ".join(x.strip() for x in L[a-1:b])
        q=m.group(4)
        parts=[p.strip() for p in q.split(" ... ")]
        good=all(p in txt for p in parts)
        if good: ok+=1
        else:
            bad+=1
            hits=[i for i in range(1,len(L)+1) if parts[0][:40] in L[i-1]]
            print("BAD line",n,f,a,b,"|",q[:90],"| found at",hits[:5])
print("ok",ok,"bad",bad)
