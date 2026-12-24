base = "(SSD)/Mac Storage/Work/Codex/ym4d/opus-free-d/work/new/"
def rd(n):
    with open(base+n, encoding="utf-8") as f: return f.read()
def wr(n,s):
    with open(base+n,"w",encoding="utf-8") as f: f.write(s)
def sub(s,old,new):
    c = s.count(old)
    assert c==1, (c, old[:90])
    return s.replace(old,new)
s = rd("sec0.md")
s = sub(s, "One sufficiently large cutoff is enough (Corollary 9.3), but nobody can say how large, because the convergence has no rate.",
"At each size k s one sufficiently large cutoff is enough (Corollary 9.3), but nobody can say how large, because the convergence has no rate.")
wr("sec0.md", s)
print("ok")
