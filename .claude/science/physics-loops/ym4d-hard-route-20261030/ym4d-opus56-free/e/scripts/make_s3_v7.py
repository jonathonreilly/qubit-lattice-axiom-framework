import io,sys
src=io.open('work/section3-draft.md',encoding='utf-8').read()
def rep(old,new,cnt=1):
    global src
    n=src.count(old)
    if n!=cnt: sys.exit('expected %d, found %d: %r'%(cnt,n,old[:90]))
    src=src.replace(old,new)

# 3.0
rep('''- *Mine:* the check, the shorter proof, a last step that gives the interval (0, 1/(2R)) on the whole Hilbert space where the record has
  (0, 1/(4R)), Corollary 3 (stability), and the version of Appendix A, which uses translations only.
''','''- *Mine:* the check, the shorter proof, a last step that gives the interval (0, 1/(2R)) on the whole Hilbert space where the record has
  (0, 1/(4R)), the form with one distance (Corollary 2, a small sharpening of the record's (AS.3)), the stability statement (Corollary 4), and the
  version of Appendix A, which uses translations only. The hypotheses for Yang-Mills were located by the record's section AR; I checked them again in the
  release (3.5).
''')

# corollaries
start=src.index('**Corollary 2.** H has a gap if and only if')
end=src.index('### 3.3 Proof, part 1')
new='''**Corollary 2 (one distance is enough).** By (N) there is C >= 1 with S(t) <= C(1+t^{-2d}). Put a = L/(L-4). There are c, c' > 0, depending only on C and L (and on alpha,
chi), such that: if S(t_0) <= c t_0^{-8a} for **one** t_0 >= 1, then H has no spectrum in (0, c' t_0^{-a}). If moreover t^8 S(t) <= C_0 for all t <= t_0, then S(t_0) <= c_0 t_0^{-8}
is enough, for any t_0 > 0, and the interval is (0, c_0'/t_0), with c_0, c_0' > 0 depending only on C_0 and L.

*Proof.* S is nonincreasing. Put R = b t_0^a with b = (2e C^{1/2}/eps_L)^{1/(L-4)}. For t <= t_0 use (1+R/t)^{-L} <= (t/R)^L and S(t)^{1/2} <= C^{1/2}(1+t^{-d}): as L > d and t_0 >= 1, the
quotient in Corollary 1, with its factor R^4, is at most 2 C^{1/2} R^{4-L} t_0^L = 2 C^{1/2} b^{4-L} = eps_L/e. For t >= t_0 it is at most R^4 S(t_0)^{1/2}, and this is at most eps_L/e when
c = (eps_L/e)^2 b^{-8}. So c' = 1/(2b). In the second case put lam = min(1, (eps_L/(e C_0^{1/2}))^{1/(L-4)}) and R = t_0/lam. For t <= t_0 the bound is C_0^{1/2} (t/R)^{L-4} <= C_0^{1/2} lam^{L-4} <= eps_L/e, and
for t >= t_0 it is lam^{-4} t_0^4 S(t_0)^{1/2}. So c_0 = lam^8 (eps_L/e)^2 and c_0' = lam/2. QED

**Corollary 3 (a power law decides).** H has a gap if and only if t^8 S(t) -> 0 as t -> infinity.

*Proof.* A gap m gives S(t) <= S(1) e^{-m(t-1)} for t >= 1. Conversely, let t^4 S(t)^{1/2} <= eta for t >= t_0 >= 1. For t >= t_0,
R^4 S(t)^{1/2}/(1+R/t)^L <= eta (R/t)^4/(1+R/t)^L <= eta. For t < t_0 it is at most 2 C^{1/2} R^{4-L} t_0^L, which tends to 0 as R -> infinity. So the left side of Corollary 1 is at most eta for large R, and eta is arbitrary. QED

So if one two-point function decays faster than in a conformal theory, then everything decays exponentially.

**Corollary 4 (stability).** Let a family of theories satisfy the setting with the same C and d. Let the parameter live in a topological space, and let S_s(t) be upper semicontinuous at s = s_0 for each fixed
t > 0. If the theory at s_0 has a gap, then there are m > 0 and a neighbourhood of s_0 in which every theory has no spectrum in (0,m).

*Proof.* S_{s_0}(t) decays exponentially, so S_{s_0}(t_0) < c t_0^{-8a} for some t_0 >= 1. This strict inequality persists for s near s_0. Use Corollary 2. QED

**Corollary 5 (mixtures; compare the record's (AS.3)).** Let theories i satisfy the setting with the same C and d, let mu be a probability measure on them for which i -> S_i(t) is measurable, and S'(t) = int S_i(t) dmu(i).
If S'(t_0) <= (c/2) t_0^{-8a} for one t_0 >= 1, then a set of measure at least 1/2 of these theories has no spectrum in (0, c' t_0^{-a}).

*Proof.* By Markov's inequality S_i(t_0) <= c t_0^{-8a} on a set of measure at least 1/2. Use Corollary 2. QED

**Corollary 6 (the record's (AS.1)).** If there is no gap, then int_1^T t^8 S(t) dt/t >= c_1 log T - C_1 for all T >= 1, with c_1 > 0 depending only on L.

*Proof.* Put Z(t) = t^8 S(t). For t >= R the quotient R^8 S(t)/(1+R/t)^{2L} is at most Z(R). For t in [R 2^{-k-1}, R 2^{-k}] it is at most 2^8 2^{-(2L-8)k} Z(R 2^{-k-1}). By Corollary 1 the sum
of these bounds exceeds (eps_L/e)^2 for every R. Integrate with dR/R over [1,T]. The arguments below 1 cost O(1), since Z(t) <= C t^{8-2d} there up to a constant and L > d. QED

'''
src=src[:start]+new+src[end:]

# 3.5
start=src.index('### 3.5 What it gives for Yang-Mills')
s35='''### 3.5 What it gives for Yang-Mills, and where the attack stops

*Does Yang-Mills satisfy the setting?* Yes, if the release of 4 November 2026 is correct (_releases/OpenAI-YM-20261104/lean, below "lean/"). I read the statements and the way they are put
together. I did not compile the code, and I did not read the proofs of its renormalization-group estimates. The polynomial bound (N) is not in the public theorem, whose growth
constants depend on the number of fields. It is in the internal record from which the public theory is built, as the record's section AR says.

| Hypothesis | Where |
|---|---|
| (S): spectrum in the cone, unique vacuum, Poincare group | YangMills/Wightman.lean, W0 and W2; for every vacuum sector: YangMills/VacuumReconstruction.lean, line 94 |
| (G): adjoints, common dense domain, locality | Wightman.lean, W1 and W3. The common domain is invariant under translations, hence a core for every power of H, and with (N) for every field all relations extend to DD |
| (N): ||e^{-rH} phi(0) e^{-rH}|| <= C r^{-A} for 0 < r <= 1, for every field phi | YM/OS/Slabs.lean, line 111 (AllCopy, with one insertion); proved in YM/OS/Halves.lean, line 122, from the cell bounds (YM/Next/PHASE/Seats.lean, line 119); carried by the selected sector in YM/Phase/Mixture.lean, line 144; for **every** sector with the same constants in YM/EveryPhase/Pack.lean, lines 95 and 196 |
| (Q): charges of translations and rotations, with the cutoffs used here | VacuumReconstruction.lean, line 65 (implements) |
| the public theory is made from this record | Comparators/Existence/Solution.lean, line 60 |

*The crux in this form.* The infinite-volume limit of the construction is a mixture of vacuum sectors, and its two-point function S'(t) is the limit of the functions of the periodic boxes. By Corollary 5 the
mass gap (in at least half of the sectors) follows from one inequality for one number:

> **(VT-crux)** For one infinite-volume limit of the construction there is one distance t_0 >= 1 with S'(t_0) <= (c/2) t_0^{-8a}, where S' is the two-point function of T_{0j} at Euclidean time distance t_0.

Compared with the crux in the brief: it asks nothing about the number of states in a box, it keeps the separation in time, no vacuum sector has to be selected, and it lives in the continuum, so the cutoff is gone. It has two
costs. The threshold is far too small for any numerical check: the proof gives about exp(-C K^3 log K), where K is the constant 2C_L of Lemma 6, which I did not compute. And it needs the continuum theory as input.

*Tests.* The proof works word for word for U(1), for a product with a massless factor and for a Coulomb phase of an adjoint Higgs theory. There t^8 S(t) tends to a positive constant and the condition fails at every distance. In
Yang-Mills t^8 S(t) starts, at short distance, near its value for three free gluons, and that is above the threshold. So **the whole difficulty is now the statement that t^8 S(t) becomes small at some distance.** Perturbation theory says
that it starts to decrease (Anselmi, hep-th/9702056: the central function c(g) points in the expected infrared direction to two loops, abstract read). Nothing I know, in the record or outside, bounds it at order-one coupling. **I do not have
that input, so the attack stops here.** The input is strictly weaker on its face than what the versions J, 1019 and CXXVII need (an operator norm on all low-energy states). But by Corollary 3 it is equivalent to the gap in the end.

*How to read it (ARGUED).* Theorem VT is for relativistic theories what the inequalities of Simon and Lieb are for Ising-type models: once one correlation function falls below a fixed fraction of its scale-invariant value, it decays exponentially.
Also, t^8 S(t) is a stiffness, the response of the vacuum to a slow local rotation. The proof of the gap in the 2D O(4) model has two halves: a one-loop term makes the stiffness against a twist fall from scale to scale, and a small stiffness implies decay.
Theorem VT is the four-dimensional analogue of the second half. The first half is missing. The stiffness here is of order one and constant for free fields, and its perturbative decrease stays of order one.

*What a finite computation could do (ARGUED).* S'(t_0) is a limit of lattice expectation values. If all sectors have a common gap m, the inequality holds strictly at a finite t_0, of order (1/m) log(1/eps_L). So one lattice together with an effective bound
on its distance to the limit would prove the gap. I saw no such effective bound, and the distance is out of reach in practice.

*What Corollary 4 adds.* The set of parameters with a gap is open, in any family of relativistic theories with a common ultraviolet bound and a continuous two-point function. For example: if the claimed gap of N = 1 super Yang-Mills holds and the theory with a small gluino mass fits the
setting, a gap survives for small gluino mass (conditional on both). To reach pure Yang-Mills by such a path one also needs that the set is closed, and that is the crux again.

*Remarks.*
1. No bound on the number of low states is needed. The number still enters through the constants of the theory, for instance in N(E).
2. A gapless theory in this setting cannot have a stress tensor that fades out in the infrared (Corollary 6). This is the contrapositive and is PROVED here in the setting.
3. On a lattice with continuous time only time translations have a local generator. On the Wilson lattice the generator is minus the log of the transfer matrix, which has no known local density. So neither the theorem nor its proof applies there directly.
4. The record continues from AQ to GD (another 11,000 lines, unrefereed; I read AR to AU, BC, BD, the end of GC and GD, the headings and the checkpoint file). Under further assumptions it derives what a gapless alternative must look like on long windows of
   scales: either a limit with divergent normalisation or a four-dimensional conformal theory with a stress tensor. Its own verdict is that nothing in the reconstruction excludes either.
'''
src=src[:start]+s35
io.open('work/section3-v7.md','w',encoding='utf-8').write(src)
print(len(src))
