base = "(SSD)/Mac Storage/Work/Codex/ym4d/opus-free-d/work/new/"
def rd(n):
    with open(base+n, encoding="utf-8") as f: return f.read()
def wr(n,s):
    with open(base+n,"w",encoding="utf-8") as f: f.write(s)
def sub(s,old,new):
    c = s.count(old)
    assert c==1, (c, old[:80])
    return s.replace(old,new)
s = rd("appB.md")
s = sub(s, " In words: in units of level zero the gap is at most s^{-1/11}; in lattice units the correlation length of the isotropic theory is at least s^{1/11} d_N, in every volume.\n",
" In words: in units of level zero the gap is at most s^{-1/11}; in lattice units the correlation length of the isotropic theory is at least s^{1/11} d_N, in every volume. The same holds in infinite volume: if, for fixed N, a sequence of the laws P_Lam converges on local functions as Lam fills Z^4, then the transfer operator that belongs to the limit has spectrum in [exp(-s^{-1/11}/d_N), 1] on the orthogonal complement of the vacuum vector.\n")
s = sub(s, " (The vector psi is gauge invariant and even under all flips, as F^ is local. So the bound holds for the gap in the flip-even sector, too.)",
" For an infinite-volume limit with N fixed, <psi, T^{t d_N} psi> is the limit of the covariances of F at the heights -h and h + t, which satisfy (a) for every Lam; the rest is the same.\n"
" (The vector psi is gauge invariant and even under all flips, as F^ is local. So the bound holds for the gap in the flip-even sector, too.)")
wr("appB.md", s)
s = rd("sec7.md")
s = sub(s, "7. In Corollary 9.2 nontriviality is not shown, and the doubling step of the brief is an input.",
"7. In Corollary 9.2 nontriviality is not shown (it is since round 19, by Theorem 12), and the doubling step of the brief is an input.")
wr("sec7.md", s)
print("ok")
