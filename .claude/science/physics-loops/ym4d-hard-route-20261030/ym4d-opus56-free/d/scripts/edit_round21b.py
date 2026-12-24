# Cross-references for Section B.13, entry (F35), log of round 14. Run once, from the base folder.
import io
def rd(p): return io.open(p,encoding='utf-8').read()
def wr(p,t): io.open(p,'w',encoding='utf-8').write(t)
def edit(path, pairs):
    t=rd(path)
    for i,(a,b) in enumerate(pairs):
        n=t.count(a)
        assert n==1, (path,i,n,a[:90])
        t=t.replace(a,b)
    wr(path,t)
S0='work/new/sec0.md'; A='work/new/appB.md'; S5='work/new/sec5.md'; S7='work/new/sec7.md'; S8='work/new/sec8.md'; S9='work/new/sec9.md'
t=rd(S0)
a="This is node T4 of Route T for small s, for the blocked fields; the limits of the renormalised local fields are OPEN |"
assert t.count(a)==1
t=t.replace(a,"This is node T4 of Route T for small s, for the blocked fields; for the renormalised local fields see Theorem 10 |")
row="| Proposition 7.4, Corollaries 7.6, 8.4 |"
assert t.count(row)==1
t=t.replace(row,"| Theorem 10 | The renormalised local fields of the release, tr F^2 among them, on the same thin twisted torus: their correlation functions are bounded uniformly in the cutoff at separated points, converge along subsequences, and their truncated functions decay at the rate m_1 = log(50/13)/(8s), uniformly in the cutoff. This is node N4 (T4) of the record for small s in the form in which it is stated there | PROVED FROM CITED THEOREM R, the remark on the least period and (FB), the bounds of the release on periodic cubes (Section B.13). NOT shown: that the limits do not depend on the subsequence, and that these fields are not constants |\n"+row)
wr(S0,t)
edit(A,[
("(one of them, (CONV), is used for uniqueness in B.12)", "(one of them, (CONV), is used for uniqueness in B.12; and its bounds for local fields, (FB), in B.13)"),
("That their limits exist is not shown here.)", "Their limits, along subsequences, are the subject of B.13.)"),
("the connection with the renormalised local fields of the release, whose correlation functions converge at fixed volume, on periodic cubes.",
 "uniqueness and nontriviality of the limits of the renormalised local fields (B.13)."),
])
edit(S9,[
("Rotation invariance and the connection with renormalised local fields are open.",
 "Theorem 10 on the renormalised local fields uses (FB), the bounds of the release at separated points on periodic cubes, which I also transcribed from the source; it gives limits along subsequences only, and it does not show that the limit fields are not constants. Rotation invariance is open."),
("and Corollaries 8.2 and 9.1 a unique continuum limit of the blocked fields; the limits of the renormalised local fields (part of T4) are open.",
 "Corollaries 8.2 and 9.1 a unique continuum limit of the blocked fields, and Theorem 10 limits of the local fields along subsequences. (Side questions, see (F35): whether the latter are unique and not constants.)"),
])
t=rd(S8)
assert "(F35)" not in t
t=t.rstrip("\n")+"\n"+"""- **(F35)** Uniqueness and nontriviality of the local fields in Theorem 10 (NOT CARRIED OUT; both are ultraviolet questions and say nothing about the gap).
  *Uniqueness.* One would compare the means E[O_N(x) | U_m] at a fixed level m for different N on the thin torus. On periodic cubes the release has their convergence. To carry it over one needs Lemma B.8 with a weight: the decoupling of far regions for the unbounded functions G_j = E[O_N(x) | U_j], whose size on fields with flags grows like a power of d_j. The error eps_j of Lemma B.8 is far smaller than any power of 1/d_j at late levels, but the flags themselves are not that rare. So one needs first moments of |G_j| from the polymer expansion with absolute values. I expect two or three pages.
  *Nontriviality.* The normalisation of the release fixes the coefficient of tr F^2 at a level r_4 with J >= 7, which lies above d_m = B^{300}. So the explicit law at level zero, which gave Corollary 8.2 (d), is of no use, and one has to compute a two-point function of plaquettes at the late level r_4, with lattice coupling b_m, in a box with more than B^{1200} sites. Soft arguments did not do it: positivity, the flux sectors, and the positive kernel of the limit are all compatible with a constant field. A one-sided comparison should be enough: the conditional mean of tr F^2 at x differs by a multiple of 1/b_m between two events on the other side of a plane, one with nearly flat fields near x and one with a constant curvature M b_m^{-1/2} (ARGUED).
"""
wr(S8,t)
t=rd(S5)
a="(Corollary 9.1 in Section B.12, which uses in addition that the blocked fields converge on the periodic cube, a part of the release)."
assert t.count(a)==1
t=t.replace(a,"(Corollary 9.1 in Section B.12, which uses in addition that the blocked fields converge on the periodic cube). Theorem 10 in Section B.13 treats the renormalised local fields, along subsequences.")
wr(S5,t)
t=rd(S7).rstrip("\n")+"""

**Round 14, on Section B.12.**

Theorem 9 with Corollaries 9.1 and 9.2 (uniqueness of the continuum limit) was added after referee Q's report.

*Referee R* (files in `work/refR/`; a fresh subagent, asked for the first step of B.12 that does not follow, for the reading of (CONV) in the source, and for false consequences). Verdict: no failing step. His points, all accepted and repaired:
1. The one serious point is a claim, not a step: Section 0 and B.12 said that the crux is "needed for one large cutoff only" and called this weaker than what the brief asks for. The convergence has no rate, so no cutoff can be known to be large enough, and the usable hypothesis is the one of the brief. What is gained is on the side of the conclusion. The text now says this.
2. Section 0 said "all boxes", "every fixed physical size", and gave the result as an abstract implication. It is proved for the boxes of Theorem 9 and for the sizes ks, on the trajectories of the release.
3. Theorem R and (CONV) were cited from two different existence theorems; they are needed for the same histories. The structure `Jewel` of the release contains both; I checked this in the source.
4. The status of (CONV) for the periods used here (read off the proof, not a statement of the release) was not in Section 0.
5. "Do not distinguish the groups" is true of the statement of Theorem 9 but not of the proof, which uses the lower bound for twisted boxes.
6. "Unique" means: no subsequence is needed for one calendar. Independence of the blocking scheme is not shown.
7. In Corollary 9.2 nontriviality is not shown, and the doubling step of the brief is an input.
8. The Claim needs the reflection invariance of BOTH laws, which was not said. His counterexample without it: a lazy random walk on Z/10 and its tilt by e^{c.step} have the same law on loops of length 8, but for c = 1 and k = 2 the left side of (B.17) is 3.53.
9. Several small omissions (positivity of the limit density, 0 < de < 1, b_X depends on N) and two stale sentences.
His tests: that a rule obeying (B.13) which sums to zero on all short loops does so on all long ones, exactly, modulo a prime, on 48 chains (and that this fails without the reflection clause, through the winding number); the four bridges with random states inside the halves (4.9 million cases); (B.14) for k = 2, 3, 4 (15 000 cases) and (B.16) (300 000 cases, attained); no violation. For U(1) no false gap follows.
Not checked by him: nothing was compiled; Theorem R, the proofs of B.3 to B.8 and most of Section 5.3; the doubling step of the brief was taken from the record.
"""
wr(S7,t)
print("ok")
