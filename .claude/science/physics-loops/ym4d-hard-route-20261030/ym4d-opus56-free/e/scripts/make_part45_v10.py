import io
src = io.open('work/v9-part4-5.md', encoding='utf-8').read()
def rep(old, new, count=1):
    global src
    n = src.count(old)
    assert n == count, (n, old[:90])
    src = src.replace(old, new)

# ---------- 4.1 ----------
rep("""int_0^infty t^{z-1} [1 - theta_4^4] dt = 8 Gamma(z)(1 - 2^{1-z})(1 - 2^{2-z}) zeta(z) zeta(z-1). The left side is analytic for
Re z > 0, so the formula holds at z = 2 as a limit: 8 * (1/2) * log 2 * pi^2/6 = (2 pi^2/3) log 2. QED
""", """int_0^infty t^{z-1} [1 - theta_4^4] dt = 8 Gamma(z)(1 - 2^{1-z})(1 - 2^{2-z}) zeta(z) zeta(z-1). The left side is analytic for
Re z > 0, so the formula holds at z = 2 as a limit: 8 * (1/2) * log 2 * pi^2/6 = (2 pi^2/3) log 2. QED

**Proposition W2 (PROVED; found by Referee F).** F*/16 is a torus datum as well. It is scale invariant and has the same gap pi sqrt(3)/D on a cube of side D.

*Proof.* The energies w_k depend only on the numbers |k_i + 1/2|, and these are never 0. So the modes come in groups of sixteen: eight choices of signs and two species. Hence
e^{F*/16} = e^{-T E_0/16} prod_{k in N_0^3} (1 + e^{-T w_k}), the trace over a Fock space with one fermionic mode for each k in N_0^3. It is symmetric in the four sides because F* is. QED

There is an exact version on lattice sides: Z(L) = prod_{0 <= j_i < L_i} sum_i (2 - 2 cos(pi (j_i + 1/2)/L_i)). For each choice of the time axis it equals prod_k (e^{T E_k} + e^{-T E_k}), because prod_{0 <= j < T} (2 cosh E - 2 cos(pi (j+1/2)/T)) = 2 cosh(TE).
(I checked both forms numerically, work/scripts/ceilings_one_sixteenth.py.)
""")

# ---------- 4.2 ----------
i = src.index("### 4.2 Values, and what follows")
j = src.index("### 4.3 Weaker lattice inputs")
src = src[:i] + """### 4.2 Values, and what follows

For a scale-invariant datum the left sides of the criteria are the same at every scale. (work/scripts/weyl_datum.py and ceilings_one_sixteenth.py; Referees B and F computed the same numbers with their own programs.)

| Criterion | Threshold on file | F*/16 (PROVED) | Weyl fermion F* | Two vacua (F = log 2; row 705) |
|---|---|---|---|---|
| (E0) 16F(D^4) - F((2D)^4) | 0.01 | **0.433** | 6.931 | 10.397 |
| (E1) 2F(D,(2D)^3) - F((2D)^4) | 0.01 | **0.166** | 2.657 | 0.693 |
| (E2) excited sum S(M;(2M)^3) | 0.02; in 4.4: 0.024, and 0.0275 for even M | **0.0890** | 2.911 | 1 |
| (E3) 2F(T,(2T)^3) - F((2T)^4) | 1/18; 0.064 for T >= 12 (run 2456; re-derived in 4.4) | **0.166** | 2.657 | 0.693 |
| (E4) (3/2)F(2u,(3u)^3) - F((3u)^4) | 1/120; 1/84 in 4.4 | **0.0399** | 0.639 | 0.347 |
| excited sum S(2d;(3d)^3) | 0.0086 in 4.4 | **0.0300** | 0.604 | 1 |
| excited sum on the symmetric box, S(b;b^3) | none | **0.0044** | 0.0732 | 1 |

For the excited sum S(a;(ra)^3) the datum F*/16 gives 0.0044, 0.0113, 0.0183, 0.0300, 0.0890, 0.195, 0.371 at r = 1, 1.2, 4/3, 1.5, 2, 2.5, 3. It stays below the two-vacua value 1 up to r = 3.87. (Row 705 has 0.32, 0.58, 1.15 at r = 1, 1.2, 1.5 from the compact Gaussian, GUIDE. My first version used F* only.
The better datum is the referee's.)

*Consequence (PROVED).* A theorem of the form "one-box value at most c implies a gap that does not shrink with the size of the box", with a proof that uses only the facts listed in 4.1, cannot have c at or above the (unrounded) value in bold: F*/16 has these facts and this one-box value at every scale, and its gap on a cube of side D is pi sqrt(3)/D.

*So one-box criteria with a single light level are nearly finished.* The thresholds in 4.4 are within a factor of 3 to 4 of the bold values. In a dilute gas of strings and glueballs with remembered masses (GUIDE, work/scripts/guide_sizes.py) the largest side that is needed for SU(2) is now about 3.4 in units of 1/sqrt(sigma), for S(2d;(3d)^3).
With the best possible threshold it would be about 3.1. Other shapes give nearly the same (guide_sizes_shapes.py): 3.3 for side/time = 4/3, where 4.4 has the threshold 0.0045, and 3.9 for side/time = 2. For Phi(D) <= 1/100 the largest side 2D is about 6.4, and 5.0 at best. The deconfinement length is about 1.4 in these units. So better criteria of this kind can save about ten percent in the size. They cannot make the box weakly coupled.

""" + src[j:]

# ---------- 4.3: introduction and table ----------
rep("""Phi(D) <= 1/100 says that one state, the vacuum, carries nearly the whole partition function of a box. That is more than a gap needs. The record has several weaker inputs of the same kind. I found
them only after 4.1 and 4.2 were written.""", """Phi(D) <= 1/100 says that one state, the vacuum, carries nearly the whole partition function of a box. A gap in every vacuum sector needs less: several states may be light, as long as their number stays bounded. The record has several inputs of this kind. I found
them only after 4.1 and 4.2 were written.""")
rep("""| explicit | nobody (its arithmetic: Lean). I read the statement only |""", """| explicit | me: re-derived in 4.4; its two finite certificates replaced by a direct computation |""")
rep("""| run 2453, Theorem 499 (line 17243); row 2466, (61) |""", """| run 2453, Theorem 479 (line 16633) with Theorem 142 | on **one** cube of side N at most B levels are active at one time x <= (1-eta)N, and at time N the part beyond r levels is small | exists for each r, B, eta | Referee F re-derived both, no error |
| run 2453, Theorem 499 (line 17243); row 2466, (61) |""")
rep("""however many levels are active | eps absolute, not computed | rows 2468, 2475 |""", """however many levels are active | eps absolute, not computed | row 2468: holds after correction |""")
rep("""| followup/joint9.md in _astra-thread | the neutral trace on the cube of side n at a time u <= eta n exceeds 1 by at most 1/4 | eta absolute, not computed | nobody |""", """| row 2466, (22) and (63) | on **one** cube, d R (1+log R)^L < c, where d is a defect made of three partition functions and R counts the active levels | c, L absolute, not computed | nobody |
| followup/polynomial.md, (C1) | on **one** cube, D <= (2H)^{-A}, with D and H of the same kind | A absolute, not computed, perhaps very large | nobody |
| followup/joint9.md in _astra-thread | the neutral trace on the cube of side n at a time u <= eta n exceeds 1 by at most 1/4 | explicit for even n: eta = 1/640 (followup/scalar140p.md) | nobody. I read the statements only |""")
rep("""FINISH.md does not mention the rows of run 2456, and the list of inputs in cmtev-skeleton-r1.md (lines 88 to 95) does not contain them. They look the most convenient to me: one box of a moderate shape, any fixed number of light levels, and no
knowledge of the top eigenvalue. So I re-derived them.""", """FINISH.md does not mention the rows of run 2456, and the list of inputs in cmtev-skeleton-r1.md (lines 88 to 95) does not contain them. They are convenient: one box of a moderate shape, any fixed number of light levels, and no
knowledge of the top eigenvalue. So I re-derived them. (Theorem 479 of run 2453 is close: the test of Theorem FL below implies its two hypotheses, with N = 2n, x = n, B = 2m, r = m. So part (ii) for cubes, and Corollary C with the test of Theorem FL, also follow from run 2453 alone. New in run 2456 are part (i), boxes of bounded shape, and another proof.)""")
rep("""(m+1)! e_{m+1}(w) is the probability that m+1 independent draws from the distribution w are all different.""", """(m+1)! e_{m+1}(w) is the probability that m+1 independent draws from the distribution w are all different (this reading is also in run 2453, after (430)).""")
rep("""C and c > 0 depend only on m, and C' on m and R_0. So on every large box at most m levels lie below an energy of order 1/n.""", """C and c > 0 depend only on m, and C' on m and R_0. So on every large box of bounded shape (longest side at most R_0 times the shortest) at most m levels lie below an energy of order 1/n.""")

# ---------- 4.3: proof wording ----------
rep("""(7) *delta_a <= eps_m implies (i) and (ii).* Let also K_m eps_m <= 1/2, and a_j = 2^j a. Then delta_{a_j} <= 2^{-2^j}. By (0) and (5), c_{a_j} - f = sum_{k>=j} (c_{a_k} - c_{a_{k+1}}) <= C_m a_j^{-4} 2^{-gamma 2^j}.""", """(7) *delta_a <= eps_m implies (i) and (ii).* Let also eps_m <= d_m and K_m eps_m <= 1/2, and a_j = 2^j a. Then delta_{a_j} <= min(eps_m, 2^{-2^j}). By (0), and by (5) at the scales a_k with d = min(eps_m, 2^{-2^k}), c_{a_j} - f = sum_{k>=j} (c_{a_k} - c_{a_{k+1}}) <= C_m a_j^{-4} 2^{-gamma 2^j}.""")
rep("""- *The limit is again a trace.* Let B in [1,infty)^3, and let grid points B_b tend to B.""", """- *The limit is again a trace.* Let B in [1,infty)^3, and let grid points B_b in [1,infty)^3 tend to B.""")

# ---------- Corollary C ----------
rep("""Fix one infinite-volume limit of the construction, as in 3.6, an integer m, and R > 0. Suppose that for arbitrarily large sides P of its sequence, and for each of them for arbitrarily small spacings a, the test of Theorem FL (or of Corollary N)
holds at the coupling beta(a,P) for some n >= N_m with na <= R. Then every vacuum sector of this limit has a gap, with a common lower bound.""", """Fix one infinite-volume limit of the construction, as in 3.6, an integer m, and a length rho > 0. Suppose that for arbitrarily large sides P of its sequence, and for each of them for arbitrarily small spacings a of its sequence, the test of Theorem FL (or of Corollary N)
holds at the coupling beta(a,P) for some n >= N_m with na <= rho. Then every vacuum sector of this limit has a gap, with a common lower bound.""")
rep("""*Proof.* Let e^{-aE_i} be the eigenvalues of the transfer operator on the box P^3 divided by its norm, 0 = E_1 <= E_2 <= .... Take P -> infty through sides with the test, and for each P a spacing a with the test that is so small that the two- and four-point functions used below are close to their limits a -> 0 at this P. By (ii), sum_{i>m} e^{-PE_i/2} -> 0 for P -> infty, and E_i >= g for i > m with some g > 0 that depends only on m and R.""", """*Proof.* (P is a length here, not the operator in the proof of Corollary N, and a is the spacing.) Let e^{-aE_i} be the eigenvalues of the transfer operator on the box P^3 divided by its norm, 0 = E_1 <= E_2 <= .... Fix a countable dense set of times. Take P -> infty through sides with the test, and for the j-th side a spacing a with the test that is so small that the two- and four-point functions used below, at the first j times, are within 1/j of their limits a -> 0 at this P. By (ii), sum_{i>m} e^{-PE_i/2} -> 0 for P -> infty, and E_i >= g for i > m with some g > 0 that depends only on m and rho.""")

# ---------- after Corollary C ----------
rep("""The converse fails: for k degenerate vacua, Z = k e^{fV}, the test with m = k holds at every scale, while Phi = 15 log k at every scale. So the inequality in the brief can be replaced by a strictly weaker one:

> **(FL-crux)** At one fixed physical size, for arbitrarily small spacing, all but a fraction kappa_m of the partition function of the box n x (2n)^3 is carried by m levels. Here m may be any fixed number, and kappa_m > 0 depends only on m. By Corollary N it is enough to ask this of the mean of Z over the temporal twists.
""", """For m >= 2 the converse fails: for k degenerate vacua, Z = k e^{fV}, the test with m = k holds at every scale, while Phi = 15 log k at every scale.
For m = 1 nothing is gained: e_2(w) = (1 - e^{-phi})/2 with the fold phi, so the test is the fold test (E3), and by (ii) and step (7) it is equivalent to Phi <= 1/100 up to a fixed factor in the size. So, as a condition on torus arrays, the inequality in the brief can be replaced by a strictly weaker one, and the gain is that several vacua, or a bounded number of light levels, are allowed:

> **(FL-crux)** For one m and one physical size rho: for arbitrarily large sides P of the construction, and for each of them for arbitrarily small spacing a, there is n >= N_m with na <= rho such that at the coupling beta(a,P) all but a fraction kappa_m of the partition function of the box n x (2n)^3 is carried by m levels. Here kappa_m > 0 depends only on m. By Corollary N it is enough to ask this of the mean of Z over the temporal twists.
""")
i = src.index("*Ceilings.* By Proposition W at aspect 2, eta_m must be below")
j = src.index("*What it does not do.* eta_m and N_m come from a compactness argument")
src = src[:i] + """*Ceilings (PROVED; Referee F).* The datum F*/16 of Proposition W2 is scale invariant and gapless. Its values at aspect 2 show that eta_m must be below 0.0765, 1.4e-3, 5.2e-8, 3.9e-19 for m = 1, 2, 4, 8, and kappa_m in (FL-crux) below 0.082, 0.021, 0.011, 0.0033. (I repeated this computation. F* itself gives only 0.465, 0.137, 4.9e-3, 6.2e-7.
m + 1 exact vacua violate (ii), not (i), and give (m+1)^{-(m+1)}.)

*Is it easier to satisfy? Probably not (GUIDE).* In the gas model of 4.2 I computed the side 2n at which e_{m+1}(w) falls below these ceilings: 3.5, 3.7, 3.8, 3.8, 4.0 in units of 1/sqrt(sigma) for m = 1, 2, 3, 4, 8 (work/scripts/guide_fl_sizes.py). So if SU(2) has the spectrum that everybody expects, allowing more levels does not make the box smaller.
What Theorem FL gives is logical room: a proof need not exclude degenerate vacua or a few very light states first.

""" + src[j:]
rep("""*What it does not do.* eta_m and N_m come from a compactness argument and are not computed.""", """*What it does not do.* eta_m and N_m come from a compactness argument and are not computed (for m = 1 explicit values are in 4.2 and 4.4).""")
rep("""And the dynamical difficulty is untouched: at a physical size of order one I have no bound on the number of active levels that does not grow with the number of sites, and in a small box, where the
coupling is weak, the test fails because the number of active levels grows as the box shrinks.""", """And the dynamical difficulty is untouched. At a fixed physical size the number of active levels should stay bounded when the spacing goes to zero. For SU(2) run 2456 derives such a bound, (496) (line 9259), from inputs that are not refereed. But nothing known brings e_{m+1}(w) below eta_m, and in a small box, where the
coupling is weak, the test fails because the number of active levels grows as the box shrinks.""")

# ---------- Corollary N: explicit tests for one level ----------
i = src.index("**Corollary N")
j = src.index("*Proof.*", i)
stmt = src[i:j].rstrip('\n')
src = src[:i] + stmt + "\n(For k = 1 there are explicit constants on file, but they need the neutral trace with a long side as the time too: opus56-free-b.md, section 10, 2 max_j log N_j(D,(2D)^3) - log N(2D) <= 1/300 for one D >= 3. Corollary N needs only the short side.)\n\n" + src[j:]

# ---------- 4.4 and 4.5 ----------
sec44 = io.open('work/sec4-4.md', encoding='utf-8').read().strip('\n') + '\n\n' + io.open('work/sec4-5.md', encoding='utf-8').read().strip('\n') + '\n\n'
k = src.index("## 5. The comparison with the two-dimensional chiral model")
src = src[:k] + sec44 + src[k:]
io.open('work/v10-part4-5.md', 'w', encoding='utf-8').write(src)
print(len(src))
