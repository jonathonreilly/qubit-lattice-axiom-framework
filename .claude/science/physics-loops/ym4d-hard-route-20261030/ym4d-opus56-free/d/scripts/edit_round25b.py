import sys, os
base = "(SSD)/Mac Storage/Work/Codex/ym4d/opus-free-d/work/new/"
def rd(n):
    with open(base+n, encoding="utf-8") as f: return f.read()
def wr(n,s):
    with open(base+n,"w",encoding="utf-8") as f: f.write(s)
def sub(s,old,new):
    c = s.count(old)
    assert c==1, (c, old[:80])
    return s.replace(old,new)

# ---------- appendix B ----------
s = rd("appB.md")
s = sub(s, "(A single N would do if it is large enough; but the convergence has no rate, so one cannot say how large.) It gives no way to make Phi small. An earlier version called this a weakening of the crux; referee R objected, rightly.",
"It gives no way to make Phi small. An earlier version called this a weakening of the crux; referee R objected, rightly.\n\n"
"**Corollary 9.3 (one cutoff is enough, but not effectively; PROVED from the same inputs).** Fix the calendar, B and s. There are a number N_0 and numbers k*(N), N >= N_0, with k*(N) -> infinity for N -> infinity, such that the following holds. If Phi(k s d_N; beta^(N)) <= 1/200 for ONE N >= N_0 and ONE integer k with 1 <= k <= k*(N), then Phi_inf(k) < 1/100, and the conclusions of Corollary 9.2 hold: a gap for ALL large cutoffs, and a unique limit with a gap.\n\n"
"*Proof.* Let K >= 1. By Corollary 9.2 the finitely many sequences N -> Phi(k s d_N; beta^(N)), k <= K, converge. So there is a number N(K) with |Phi(k s d_N; beta^(N)) - Phi_inf(k)| <= 1/400 for all k <= K and all N >= N(K); take the N(K) increasing in K, with N(K) >= K. Put N_0 = N(1), and let k*(N) be the largest K with N(K) <= N. If 1 <= k <= k*(N), then N >= N(k*(N)), so Phi_inf(k) <= 1/200 + 1/400 < 1/100. []\n\n"
"How to read Corollary 9.3. The hypothesis of the brief is a bound for infinitely many cutoffs at one physical size. It implies the one of Corollary 9.3: if Phi(k s d_N; beta^(N)) <= 1/100 for infinitely many N, then by your doubling step Phi <= 0.007 at 2k and <= 0.0035 at 4k for these N, and 4k <= k*(N) for the large ones. In Corollary 9.3 one cutoff is enough, and the box may even be large in physical units, up to k*(N) s. But N_0 and k*(N) come from a convergence without a rate. For a given N nobody can say whether N >= N_0, or which k are allowed, so the corollary cannot be applied to a computation or to an estimate at one coupling. It shows what a rate would be worth, not more. (F36) in Section 8 says what is missing for a rate, and why even a good one would not reach the crux.")
s = sub(s, "3. *Qualitative.* The proof gives no rate. With rates in (CONV) and in (B.18) it would give one.",
"3. *Qualitative.* The proof gives no rate. With rates in (CONV) and in (B.18) it would give one. The release has none, see (F36) in Section 8.")
wr("appB.md", s)

# ---------- section 8 ----------
s = rd("sec8.md")
s = s.rstrip("\n") + "\n" + (
"- **(F36)** Two cutoffs with a rate (round 19). NOT CARRIED OUT; blocked by an ultraviolet estimate that does not exist, and of limited value for the crux.\n"
"  *Aim.* Corollary 9.3 with an explicit k*(N): then ONE bound Phi <= 1/200 at one coupling, in a box whose physical size may grow with the inverse lattice spacing, would give the gap for all large cutoffs. This is what Theorem T of the record wants to do; its premise (A1) is the comparison of two cutoffs.\n"
"  *What a rate on the one small cube X would give (ARGUED).* Suppose (CONV) held with d_TV <= C(B,s) d_N^{-kappa} for the laws of U_m for N and all N' > N. Lemma B.10 loses a factor exp(C L k^3) (the traces of the cross-section), so it would give k*(N) of the order (log d_N)^{1/3}. A better transfer to large boxes seems possible: work at a level M = N^sig, 0 < sig < 1, with the pair (U_M, zeta); average over the seeds zeta cell by cell; and treat the dependence on U_M by a reflection trick without probability: if a sum of local terms that respects the symmetries is at most de in absolute value on ALL good fields of the box that has the side s in one direction, then it is at most 4 k de on all good fields of the box with the side ks (glue the halves of the arcs to their mirror images, as in the identity (B.15)). This needs a decoupling of far regions in the renormalisation step which holds for every good field U_M, not only on average, and an expansion in clusters of flags. I expect that it would give k*(N) = exp((log d_N)^{1-eps}) for every eps > 0.\n"
"  *A mistake of mine on the way.* I first thought that at a level M = eta N there are no flags on the whole box, so that no clusters are needed. This is false: H_M = exp((log log b_M)^2) grows more slowly than every power of b_M, so the density exp(-H_M^{1/6}) of the flags is far larger than d_M^{-4}.\n"
"  *What stops it.* The release proves that its one-step maps converge for N -> infinity and gives no rate: the statements on the dependence on N in `FullVolume/Glide`, `FullVolume/Auvi`, `FullVolume/Artes` and `FullVolume/Train` that I found are limits. Explicit are only the contraction factors for two histories with the SAME one-step maps, and those for differences of the Gaussian data. No statement compares different periods at the same bare coupling either. So the rate would have to be proved from the beginning.\n"
"  *Why it would not reach the crux.* Even k*(N) = d_N^kappa would only relax the crux to a bound exp((1 + kappa) c beta) for the correlation length, c the exponent of asymptotic freedom. No upper bound of any kind for the correlation length is known at large beta. A rate makes the target larger; it does not give a way to hit it.\n"
)
wr("sec8.md", s)

# ---------- section 0 ----------
s = rd("sec0.md")
s = sub(s, "| Theorem 9, Corollaries 9.1, 9.2 | From one cube to larger boxes", "| Theorem 9, Corollaries 9.1 to 9.3 | From one cube to larger boxes")
s = sub(s, "For the crux this gives only: if Phi <= 1/100 - eps along some sequence of cutoffs, then the gap holds for ALL large cutoffs |",
"For the crux this gives only: if Phi <= 1/100 - eps along some sequence of cutoffs, then the gap holds for ALL large cutoffs; and a bound Phi <= 1/200 at ONE cutoff would do, if it is larger than a number N_0 that the proof does not give (Corollary 9.3) |")
s = sub(s, "so if the bound holds with a margin along some sequence of cutoffs, the gap holds for all large cutoffs (Corollary 9.2; for the bound 1/100 it uses your doubling step). How to get the bound is as open as before.",
"so if the bound holds with a margin along some sequence of cutoffs, the gap holds for all large cutoffs (Corollary 9.2; for the bound 1/100 it uses your doubling step). One sufficiently large cutoff is enough (Corollary 9.3), but nobody can say how large, because the convergence has no rate. How to get the bound is as open as before.")
wr("sec0.md", s)

# ---------- section 9 ----------
s = rd("sec9.md")
s = sub(s, "This is the weakest form of the crux that I know, and I have no idea how to prove it.",
"This is the weakest form of the crux that I know, and I have no idea how to prove it. (For the comparison of two cutoffs, Corollary 9.3 gives a version without a rate. A rate would need an ultraviolet estimate that the release does not contain, see (F36).)")
wr("sec9.md", s)
print("ok")
