import io,re,sys
f=sys.argv[1]; out=sys.argv[2]
L=io.open(f,encoding="utf-8",errors="replace").read().split("\n")
R=[]
pat=re.compile(r"\*\*[^*]{0,60}?(Theorem|Lemma|Proposition|Corollary|Test|Criterion|Estimate)\s+([0-9A-Za-z.'′]+)\s*(\([^)]{0,200}\))?")
for i,l in enumerate(L,1):
    if l.startswith("#"): R.append("%d # %s"%(i,l.lstrip("# ").strip()[:150])); continue
    if not l.lstrip().startswith("**"): continue
    m=pat.search(l[:400])
    if m and m.start()<6: R.append("%d %s %s %s"%(i,m.group(1)[:4],m.group(2),(m.group(3) or l[m.end():m.end()+130]).strip()))
io.open(out,"w",encoding="utf-8").write("\n".join(R)+"\n")
print(len(R),sum(len(x) for x in R))
