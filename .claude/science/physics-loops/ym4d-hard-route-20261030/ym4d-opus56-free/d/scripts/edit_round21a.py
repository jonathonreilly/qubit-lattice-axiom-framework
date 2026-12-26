# Repairs after referee R (Section B.12). Run once, from the base folder.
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
A='work/new/appB.md'; S0='work/new/sec0.md'
edit(S0,[
("From one cube to all boxes: if the blocked fields converge on ONE small periodic cube as the cutoff is removed, they converge on every untwisted torus and on every thin twisted torus, at the same bare couplings, and in the infinite base of the thin torus. So the continuum limit of Corollaries 8.2 to 8.4 is unique, and lim_N Phi exists at every fixed physical size: on these trajectories the crux is needed for one large cutoff only, not for a sequence | PROVED FROM CITED THEOREM R and (CONV), the convergence on one cube, which is part of the same release (Section B.12). It gives no bound for Phi |",
 "From one cube to larger boxes, on the trajectories of the release: if the blocked fields converge on the small periodic cube of side s as the cutoff is removed, they converge at the same bare couplings on the untwisted tori with sides in s Z, on the thin tori of side 2s with the twist (1,0), and in their infinite base. So for a fixed calendar, B and s the limits of Corollaries 8.2 to 8.4 exist without passing to a subsequence, and lim_N Phi exists at every physical size ks. For the crux this gives only: if Phi <= 1/100 - eps along some sequence of cutoffs, then the gap holds for ALL large cutoffs | PROVED FROM CITED THEOREM R, the remark on the least period and (CONV), the convergence on the small cube (Section B.12). The release states (CONV) for its own calendars; for the periods used here I read it off its proof. It gives no bound for Phi |"),
("the same two inputs and one more clause of Theorem R, on the blocking kernels. This is node T4",
 "the same two inputs and one more clause of Theorem R, on the blocking kernels; for the whole sequence of cutoffs also (CONV), see Theorem 9. This is node T4"),
("Lemma B.10 and Theorem 9 are about convergence, not about a gap, and do not distinguish the groups.",
 "Theorem 9 is about convergence, not about a gap, and its statement does not refer to the group (the proof given here is for SU(2): it uses the lower bound for twisted boxes, Step 2 (b) of Section 5.3)."),
("and by Corollary 9.1 the limit is unique.",
 "and by Corollary 9.1 the limit exists without passing to a subsequence."),
("For the isotropic crux the only weakening is formal: on the trajectories of the release Phi has a limit at every fixed physical size, so the bound is needed for one sufficiently large cutoff instead of a sequence (Corollary 9.2). How to get the bound is as open as before.",
 "For the isotropic crux the hypothesis is not weakened. What is new is on the side of the conclusion: on the trajectories of the release Phi has a limit at every physical size ks, so if the bound holds with a margin along some sequence of cutoffs, the gap holds for all large cutoffs (Corollary 9.2). How to get the bound is as open as before."),
])
edit(A,[
# item 8
("(This sentence is used only in B.11.)", "(This sentence is used only in B.11 to B.13.)"),
("Corollary 8.2 uses in addition that the kernels of different N agree up to the couplings (third sentence of (R1); Remark 6 in B.11 says how to do without it).",
 "Corollary 8.2 and Lemma B.9 use in addition that the kernels of different N agree up to the couplings (third sentence of (R1); Remark 6 in B.11 says how to do without it in Corollary 8.2)."),
# item 2
("This section proves: if the blocked fields converge on the one periodic cube X for the whole sequence N -> infinity, they converge on all boxes and in the infinite base. The convergence on X is part of the release:",
 "This section proves: if the blocked fields converge on the one periodic cube X for the whole sequence N -> infinity, they converge on the boxes of Theorem 9 and in the infinite base. (This is not an abstract implication. The proof also uses the third sentence of (R1), the convergence of the couplings beta_m, the reverse rules of B.9 with Lemma B.8, and the trace bounds of Section 5.3.) \"Unique\" means that no subsequence is needed, for one fixed calendar, B and s. That different calendars or different blocking kernels lead to the same theory is not shown. The convergence on X is part of the release:"),
# item 3
("For the periods of Lemma B.0 I read off from the proof (`freakFare`, `offers`) that it works for every calendar that satisfies the list Z. This is a remark on the source, of the same kind as Z.minLength = 0.)",
 "For the periods of Lemma B.0 I read off from the proof (`freakFare`, `offers`) that it works for every calendar that satisfies the list Z and the condition `AsDivisors` (every integer divides arbitrarily late periods; true for the periods 4(M' + i + 1)). This is a remark on the source, of the same kind as Z.minLength = 0; the list Z that belongs to `freakFare` has minLength 0 for the same reason, which referee R followed through the source.\n Theorem R and (CONV) are needed for the same histories. They hold together: the structure `Jewel` in `FullVolume/Finale/Program.lean` has, for one run, the field `actual`, whose part `wilson` is the property `Selected` from which Theorem R is read, and the field `curves`, which is `Winter`. So take the histories of B.1 from there.)"),
# item 7
("and om_N, now for four infinite directions, converges for the whole sequence to a theory with a gap.\n",
 "and om_N, now for four infinite directions, converges for the whole sequence to a theory with a gap. (Not shown: that this theory is not trivial, the analogue of (d) of Corollary 8.2. The number 1/100 comes from the doubling step of the brief, Phi(2D) <= 70 Phi(D)^2, which is checked in Lean in your record and is used here as an input; with Theorem 1 alone one needs 1/1000.)\n"),
# item 1
("What Corollary 9.2 says about your crux: on these trajectories the estimate Phi <= 1/100 at one physical size is needed for one sufficiently large cutoff only, not for a sequence of cutoffs. Precisely: for every k and every eps > 0 there is N_0 such that Phi(k s d_N; beta^(N)) <= 1/100 - eps for ONE N >= N_0 implies Phi_inf(k) < 1/100. This is weaker than what the brief asks for, but it gives no way to make Phi small, and N_0 is not computed.",
 "What Corollary 9.2 says about your crux: the hypothesis is the one of the brief, up to a margin. If Phi(k s d_N; beta^(N)) <= 1/100 - eps for infinitely many N, then the gap holds for all large N and not only along this sequence, and the limit is unique. (A single N would do if it is large enough; but the convergence has no rate, so one cannot say how large.) It gives no way to make Phi small. An earlier version called this a weakening of the crux; referee R objected, rightly."),
# item 13 (a)
("Let mu_inf(Y; dW) be the conditional law in the limit. Then\n",
 "Let mu_inf(Y; dW) be the conditional law in the limit. (By (B.2) the density of U_M on X lies between two positive numbers that do not depend on N. So the limit law has a positive density with respect to the reference measure of B.9 (c), and mu_inf(Y; .) is determined for almost all Y in the sense of this measure. On other boxes, and under lam, the data Y have a density with respect to it too; so exceptional sets do not matter there either.) Then\n"),
# item 12
("By the Cauchy-Schwarz inequality int K_h^R(x,c) K_h^R(x',c) dc <= R^2 M g(x) g(x').",
 "As K_h^R(x,c) <= R g(x) g(c) and int g^2 = M, int K_h^R(x,c) K_h^R(x',c) dc <= R^2 M g(x) g(x')."),
# item 13 (b)
("Let t_* = d_TV(rho_N, rho_N') on Lam_0 and de = t_*^{1/2}; t_* -> 0.",
 "Let t_* = d_TV(rho_N, rho_N') on Lam_0 and de = t_*^{1/2} (any small number if t_* = 0); t_* -> 0, so de < 1 for large N, N'."),
# item 9
("If N and N' are exchanged, D and kk change their signs, and A becomes 1/A.",
 "If N and N' are exchanged, D and kk change their signs, and A becomes 1/A. (Step 2 holds for N' in place of N, because P_N' is Wilson's law in its own variables (U_N', xi) and so is invariant under ta and th acting on these. This symmetry of both laws is needed: a lazy random walk on Z/10 and its tilt by e^{c.step} have the same law on the loops of length 8, but (B.17) fails for them at k = 2. Found by referee R.)"),
# item 13 (c)
("(c_X may depend on N)", "(c_X and b_X may depend on N, the latter through h_0)"),
# item 10
("F(U_M) = F, read as a function of U_N, is K_{M,N}F, which lives in a slab whose width does not depend on N. So by the proof of Lemma 1.4 (iii) |a_N(j) - om_N(F)| <= const th_1^{2^j} with th_1 < 1 and const independent of N.",
 "The conditional mean of F(U_M) given U_N is K_{M,N}F, which lives in a slab whose width does not depend on N. So, if j is so large that 2^j s is at least 8s and larger than this width, the proof of Lemma 1.4 (iii) gives |a_N(j) - om_N(F)| <= const th_1^{2^j} with th_1 < 1 and const independent of N."),
# item 5
("4. *U(1).* Lemma B.10 and Theorem 9 are statements about convergence, not about a gap, and do not distinguish the groups. The gap in Corollary 9.1 comes from Theorem 7, which fails for U(1) at Step 2 (b).",
 "4. *U(1).* Lemma B.10 holds for every group. Theorem 9 is about convergence, not about a gap, and its statement does not refer to the group; but the proof given here is for SU(2), because it uses the trace bounds of Section 5.3 and with them the lower bound for Z^{10}. The gap in Corollary 9.1 comes from Theorem 7, which fails for U(1) at Step 2 (b)."),
# item 11
("5. *Checks.* Every inequality in the proof of Lemma B.10 on random finite chains with a flip, with rules that are a coboundary plus rare terms (script `work/scripts/check_soft_transfer.c`): 58 800 inequalities, no violation. The identity (B.15) with the closing sig on 400 random loops, to 3e-15 (script `work/scripts/check_junction_identity.py`).",
 "5. *Checks.* The estimates in the proof of Lemma B.10 (the four bridges, the densities, the junctions, and the final bound for k = 2; the terms with la and eta not one by one) on random finite chains with a flip, with rules that are a coboundary plus rare terms (script `work/scripts/check_soft_transfer.c`): 58 800 inequalities, no violation. The identity (B.15) with the closing sig on 400 random loops, to 3e-15 (script `work/scripts/check_junction_identity.py`). Referee R tested (B.14) for k = 2, 3, 4 in 15 000 cases, (B.16) in 300 000 (it is attained) and the four bridges in 4.9 million, without a violation. The final bound (B.14) loses so much that no such test says anything about its constants."),
])
print("ok")
