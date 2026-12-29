# Attack on (SB): does D_tw stay low between its two ends?

Session of 28 December 2026 (Claude Opus 5.6). Labels: PROVED, CITED, ARGUED, GUIDE, GUESS, FAILED.

**Summary (written at the end; the log of the work follows).** (SB) for SU(2) stays OPEN. New:
- *Theorem A (PROVED).* The low value of D_tw at weak coupling is special to SU(2), SU(3), SU(4). With Wilson's action and the best twist of the cube it is -9.56, -10.7, -8.7 for n = 2, 3, 4, but +3.6 for SU(5) and > 26 for all n >= 6. So (SB) is false for SU(n), n >= 5, and the weak form D_tw <= 12 is false for n >= 6. An argument that would also work for SU(5) cannot prove (SB) for SU(2), even if it assumes the gap; one that would work for SU(6) cannot prove the weak form.
- *Theorem B (PROVED).* On the cube of the brief the smaller number D <= D_tw, which is all that the programme needs, is low at both ends of the coupling axis for every SU(n), and for large n it is as high as one likes in between, for Wilson's own action. So "low at both ends" is not a reason. The constants depend on the size of the box. One loophole is left, for arguments about D_tw itself (section 2, Scope).
- *Theorem C (PROVED).* In two dimensions, in the continuum at fixed physical size, the same happens for SU(n) with n large and the smallest twist, while for SU(2) the analogue of (SB) is a theorem; the proof uses that the levels that are odd under the centre alternate with the even ones.
- *Theorem D (PROVED, given the one-box theorem).* The cube is not the best box. On N^3 x 2N the same programme has twice the threshold (.308), starts at -19.7 for SU(2), and its weak-coupling end is low for all n <= 19.
- *A smaller premise (section 4.3).* (SB) is needed only where the twist is cheap. This version, (SB*), is not touched by Theorem A. With Lemma 2 it reduces for SU(2) to one question about the levels that are even under the centre.

## 0. Log

- 0.1 Opened the folder. Reading drafts/push/README.md (items 18, 31, 32, 33), 2692.md section 4a, 2695-now.md, 2696-now.md.
- 0.2 Read: push/README.md (33 items), 2692.md sections 0, 1, 4a, 5, 6, and the summaries of 2695-now.md and 2696-now.md. Nothing checked by me yet. Next: new-tools.md section 4 (the one-box theorem), then a search of record/FINISH.md for earlier work on D_tw along beta at a fixed ratio of sizes.
- 0.3 Read new-tools.md section 4 (one-box theorem) line by line: the axis exchange (10), the shifted traces (11), the sector inequality (14) and the table are consistent; I use the theorem as stated (P_*(s) >= 6/7 at one s >= 4 gives a(2^j s) <= A_0 (39/40)^(2^j - 1)). Read 2695-now.md sections 35 to 41 (comparison after summing all labels to one global electric number also fails).
- 0.4 First observation on the brief: the three SPACE doublings in D_tw are not readings of a positive operator. The twist sits in the planes that contain the doubled axis, so they are of the kind 2 log Tr(C A) - log Tr(C A^2) with a sign C. That is why the sum can be -9.56 at all. To be written out in section 1.
- 0.5 Long think, no computation. Lines dropped, with the reason:
  (a) d/dbeta D_tw = 96 N^4 (u_tw(N) - u_tw(2N)) and D_tw'' = 16 Var_N - Var_2N (u = mean plaquette). A difference of two convex functions; the only bounds that hold in general are of size N^4, and the one-plaquette actions of 2690, Theorem K, obey the same equation with D_tw >= 15 log m at isolated couplings (ARGUED; what is proved there is p >= log m). No barrier from this alone.
  (b) Gibbs variational principle with a trial state glued from the torus at two opposite slices: gives S(N) <= mutual information of the two slices, i.e. the known equivalence (README item 14).
  (c) Raising the threshold .154 with (SB) at all sizes: the one-box theorem only controls the reading at aspect 1/2, so D >= .154 is what follows; no factor 15 for free (I first believed there was one: wrong).
- 0.6 NEW LEAD: SU(2) Yang-Mills at theta = pi as a test world. Same links, same perturbation theory, same centre, same reflection positivity. Sketch: partition functions with odd Pfaffian of the twist vanish there, hence Z_tw <= Z_0/2 at every N and beta, hence F >= log 2 always, hence no cold box ever. Searching the record for it before spending time.
- 0.7 theta = pi is ON FILE (drafts/positivity.md, Theorem A: no cold box at theta = pi, even sides; Theorem C). Only a small remark is left for the split of the brief: at theta = pi premise (V) fails at every even N and every beta (F >= log 2, two lines from positivity.md (R) and (1.1)), while nothing there contradicts (SB). To be written as a remark, not as the result.
- 0.8 NEW LEAD: pure SU(n) itself as the test. For n large there is a window of WEAK 't Hooft coupling in which the untwisted box carries O(n^2) (free gluons) while a centre twist can be hidden in commuting flux at a cost of lower order in n. Then D for a twisted box is about +c n^2 in the window although it is low at both ends. If this can be proved, "low at both ends, so low in between" is false inside pure Yang-Mills theory with Wilson's action, and a proof of (SB) must use the number 2. Checking the record first.
- 0.9 Read 2667.md 2.9 (untwisted torus at large n, ARGUED) and tangles.md sections 20 to 23, 30 (slabs R^2 x T^2 with minimal flux, PROVED on fixed fibres: the gap is lost at weak coupling). So the MECHANISM is on file. Not on file, as far as the search shows: any statement about the numbers of the brief (P, D, D_tw) for SU(n), i.e. on closed boxes, with the values at both ends.
- 0.10 PLAN for Theorem 1 (SU(n), Wilson's action, lambda = 2 n^2/beta, box fixed, constants uniform in n):
  * Upper bound, exact: a set of 3M-1 plaquettes of the torus L^4 (M = L^4) that collapses onto two plane tori T_12, T_34 gives Z_0(L^4) <= c_0^(3M-1) (sum_r (c_r/c_0)^(L^2))^2, c_r the character coefficients of the plaquette weight (2D Yang-Mills on a torus). To be checked by program: the elimination order.
  * Lower bound for the twisted box: hide the twist in constant commuting flux (cost about n/lambda per plane for the minimal twist), let the block of n-1 (or n-K) colours that does not see it fluctuate freely; the four constant modes there have size lambda^(1/4) and not lambda^(1/2).
  * Result: P and D are >= c n^2 log(1/lambda) - C n^2 - C' n/lambda. So they are high for C/n <= lambda <= lambda_0, and low for beta -> 0 and beta -> infinity.
- 0.11 Second small statement, for premise (V): at theta = pi, F(N) >= log 2 at every even N and beta.
- 0.12 Computed (work/weakend.py, reproduces the table of 2692.md for SU(2): -17.55, -15.33, -12.86, -10.75, -10.16, -9.81): the brief's own number at beta = infinity for SU(n). Lowest value of 15 S over ALL twists of the three space planes: n=2: -9.56, n=3: -10.74, n=4: -8.75, n=5: +3.58 (and +14.44 for the twist (1,1,1)), n=6: +26.5, n=7: +60, n=8: +102. So the low end at weak coupling is a fact about n = 2, 3, 4. This becomes Theorem A; the plan 0.10 becomes Theorem B; exact 2D Yang-Mills becomes Theorem C.
- 0.13 Read 2692.md Proposition 4 again. The definition of (SB) there is "for all s >= s_0, beta >= beta_1", for P, for D(N) = 16 log Z_tw(N^4) - log Z_0((2N)^4), or for D_tw >= D. Theorem A below concerns D_tw (the number of the brief); Theorem B concerns already the smaller number D.
- 0.14 Checks: work/checks.py (exact one-plaquette integral of SU(n), n = 2..6, lies below the bound used in Theorem B, margin 1.4 to 21), work/collapse.py (elimination order of 3M-1 plaquettes for L = 2,3,4,6; Theorem B uses 3M-3), work/ym2d.py (exact 2D Yang-Mills).
- 0.15 Added a statement on cheap twists: exact 2D Yang-Mills shows that "a cheap twist makes the box cold" is also false for large n (Theorem C (vi)); Lemma 2 shows where the number 2 enters for SU(2).
- 0.16 Asked how to repair the programme for n >= 5. A box with a longer time works: Theorem D (section 4b), N^3 x 2N, threshold 2 log(7/6), low weak end for n <= 19. Checked on finite lattices (work/longbox_lattice.py). This is also a better box for SU(2).
- 0.17 REFEREE (one fresh subagent; it got sections 1 to 3 without the log and wrote its own programs, work/referee/). Verdict: Theorems A and C hold, Theorem B holds after one repair. Repaired here: (1) in Theorem B (a) the limit of D for beta -> infinity is an upper bound "<=", not "=" (for n = 2 there is an extra log log beta); (2) I had claimed that Theorem B excludes every combination of group-blind properties for D_tw; it does so for D, and for D_tw a loophole remains, now stated under "Scope"; (3) for SU(5) the weak form fails at large N only for some twists, so the sentence on the weak form now names SU(6); (4) in two dimensions the number is the analogue of D^w_tw and needs a small twist angle; and several small constants. It confirmed the table of Theorem A from its own programs, the count of the flat fields by Monte Carlo integration on one site, the one-plaquette bound, the ordering of the plaquettes and the table of Theorem C. (One of its runs used 650 MB for a short time, above the limit of the brief.) Lemma 2, sections 4 and 4b (Theorem D) and section 5 were written after it had started and have been checked only by me.

---

## 1. Theorem A: on large cubes the weak-coupling end is low only for n = 2, 3, 4

**Setting.** G = SU(n), Wilson's action beta (1 - (1/n) Re tr U_p) on every plaquette of the torus N^4, the cube twisted by m = (m_1,m_2,m_3) in Z_n^3 in the three space planes ((23), (31), (12)), gcd(m_1,m_2,m_3,n) = 1. Z_tw(N^4) = n^{-3} sum over k in Z_n^3 of Z[(m;k)] = the trace of T^N over the states without electric centre flux. D_tw(N;beta) = 16 log Z_tw(N^4) - log Z_tw((2N)^4). For n = 2, m = (1,1,1) this is the number of the brief.

**Theorem A (PROVED; the entries for n <= 6 use the evaluation of explicit convergent sums).**
(i) For every N >= 2 the limit D_tw(N;infinity) of D_tw(N;beta) for beta -> infinity exists, and D_tw(N;infinity) -> 15 S_n(m) for N -> infinity, where

    S_n(m) = V + log( n^{-2} sum_{chi} prod_{q} |1 - chi(q) e^{-2 pi |q|}|^{-2} ),      V = pi^{-2} sum_{v in Z^3, v != 0} ( n^2 1[v in Z m + n Z^3] - 1 ) / |v|^4.

Here q runs over P_m without Z^3, P_m = { q in (1/n) Z^3 : n q.m = 0 mod n }, and chi over the n^2 characters of the finite group P_m/Z^3.
(ii) S_n(m) >= 2 n^2/pi^2 - 2 log n - 3.702 for all n and m. So 15 S_n(m) >= 35 for all n >= 7.
(iii) The lowest value of 15 S_n(m) over all m is

| n | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|
| min over m | -9.56 | -10.74 | -8.75 | **+3.58** | **+26.5** | +60.1 | +102 |
| m | (1,1,1) | (1,1,1) | (1,1,2) | (1,1,2) | (1,2,3) | (1,2,3) | (1,2,4) |
| m = (1,1,1) | -9.56 | -10.74 | -4.55 | **+14.44** | +49.4 | +96.9 | +155 |

**Corollary (PROVED).** *For SU(n), n >= 5, statement (SB) for D_tw is false for every such twist: for every large N there is beta(N) with D_tw(N;beta) > .154 for all beta >= beta(N). For n >= 6, and for n = 5 with m = (1,1,1), already the weak form D_tw <= 12 is false in the same sense.*

All of this happens in pure Yang-Mills theory with Wilson's own action, one coupling, links only, a positive transfer matrix, reflection positivity in all planes, a translation invariant action and one isolated non-degenerate twisted vacuum. (The twisted cube itself keeps all rotations, up to charge conjugation, only for n = 2, m = (1,1,1).) The mass gap is expected for SU(5) as much as for SU(2). So:
**no argument that would work for SU(5) as well can prove (SB) for SU(2), and none that would work for SU(6) can prove the weak form, not even an argument that takes the gap, confinement or asymptotic freedom for granted.** The value -9.56 is not a structural fact but a count of gluons.

**Proof.**
*1. Fixed N, beta -> infinity.* Z[(m;k)] is an integral over a compact manifold of exp(-beta x smooth function >= 0). The minimum 0 is attained iff there are Omega_1,...,Omega_4 in SU(n) with commutators given by the twist, which for gcd(m,n) = 1 means k.m = 0 mod n. If k.m != 0 mod n then Z[(m;k)] is exponentially small against the others. Let k.m = 0. Then (Omega_i) generates an irreducible group modulo the centre (the commutator form on Z_n^3 has rank 2 and radical Z m; its projective irreducible representations have dimension n), and up to conjugation all solutions are the n^4 multiples of one of them by elements of the centre; these fall into n^2 classes under conjugation, each with the stabiliser Z_n. su(n) (complexified) is spanned by the n^2 - 1 matrices Gamma_c = Omega_1^{c_1} Omega_2^{c_2} Omega_3^{c_3}, c in Z_n^3/Zm, c != 0; Ad Omega_i multiplies Gamma_c by exp(2 pi i s_i/n) with s = c x m (up to a sign convention), and Ad Omega_4 by exp(2 pi i c'.s/n) with c' x m = k. The map c -> s is a bijection of Z_n^3/Zm onto {s mod n: s.m = 0}, because a primitive m can be moved to (0,0,1) by SL_3(Z_n). So s != 0 for c != 0: there is no zero mode, the flat fields are isolated modulo gauge and the Hessian transversal to the orbit is the lattice Laplacian with three polarisations. Laplace's method gives

    Z[(m;k)] = (1 + o(1)) n E(beta)^{N^4} prod_{(s,p)} (hat p^2)^{-1},      E(beta) = [ v_n (pi lambda/n)^{(n^2-1)/2} ]^3,  lambda = 2n^2/beta,

(n^2 classes, weight 1/n each; v_n the Haar density at 1; exponent -1 = 1/2 from the volume of the gauge orbit - 3/2 from the three polarisations), the product over all s != 0 and p in (2 pi/N)(Z_N^4 + (s, c'.s)/n), hat p^2 = sum 4 sin^2(p_mu/2). The factor E^{N^4} cancels in D_tw. As k runs over the n^2 solutions of k.m = 0, s -> exp(2 pi i c'.s/n) runs over all characters of the group of the s. The product over p_4 is prod (hat p^2) = exp(N w) |1 - chi(s) e^{-N w}|^2 with 4 sinh^2(w/2) = sum_{i<=3} 4 sin^2(p_i/2). Hence

    log Z_tw(N^4) = N^4 log E + sigma(N) + o(1),   sigma(N) = - N sum_{s,p} w(p) + log( n^{-2} sum_chi prod_{s,p} |1 - chi(s) e^{-N w(p)}|^{-2} ),        (1.1)

and D_tw(N;infinity) = 16 sigma(N) - sigma(2N).
*2. N -> infinity.* By Poisson's formula N sum_{s,p} w(p) = N^4 sum_{v in Z^3} w^(N v) chi_m(v), with chi_m(v) = sum_{s != 0} exp(2 pi i s.v/n) = n^2 1[v in Zm + nZ^3] - 1 and w^(x) = (2 pi)^{-3} int w(p) e^{ip.x} dp. w is smooth on the momentum torus except at p = 0, where w = |p| + O(|p|^3) with homogeneous terms, so w^(x) = - pi^{-2} |x|^{-4} + O(|x|^{-6}). The term v = 0 is proportional to N^4 and cancels in 16 sigma(N) - sigma(2N); the others tend to -V. In the second term N w(2 pi (k + s/n)/N) -> 2 pi |k + s/n|, with the summable bound N w >= c |k + s/n| on the Brillouin zone. This gives (i), since 16 - 1 = 15.
*3. (ii).* The bracket [...] - 1 in V is >= -1, so V >= - pi^{-2} sum_{v != 0} |v|^{-4} = -16.5323/9.8696 = -1.6751. All terms of the character sum are positive; keep chi = 1 and use -2 log(1-x) >= 2x: the logarithm is >= -2 log n + 2 sum_q e^{-2 pi |q|}. P_m is a lattice of covolume n^{-2} (the index of Z^3 in it is n^2), and the Fourier transform of e^{-2 pi |q|} is pi^{-2} (1+|v|^2)^{-2} > 0, so sum over P_m of e^{-2 pi|q|} >= n^2/pi^2 (the term v = 0 of Poisson's formula). The part over Z^3 is 1 + 6 e^{-2 pi} + 12 e^{-2 pi sqrt 2} + ... <= 1.0131. Together S >= 2n^2/pi^2 - 2 log n - 2.0262 - 1.6751. This grows with n for n >= 3 and is 2.33 at n = 7. 
*4. (iii).* work/weakend.py: V from an Ewald sum, the character sum with |k_i| <= 3 (all omitted terms are of order e^{-6 pi}). All m with gcd(m,n) = 1 were taken modulo permutations, signs and units, which do not change S. The formula (1.1) on finite lattices gives for n = 2 the known table (-17.55, -15.33, -12.86, -10.75, -10.16, -9.81 for N = 2, 3, 4, 6, 8, 12), and for n = 5, m = (1,1,1): 84.4, 60.8, 38.8, 22.4, 18.3, 16.7 for N = 2, 3, 4, 6, 8, 10, limit 14.44. QED

*In words.* All n^2 - 1 gluons have to share the momenta that one twist provides. These momenta form the lattice P_m, of density n^2, so the lightest gluon has momentum <= 2 pi x 1.13 n^{-2/3}/L (Hermite's constant in three dimensions) and the box contains of the order of n^2 light oscillators. For n = 2, 3, 4 the Casimir energy (at least -1.68) still wins on large cubes; for n >= 5 the heat wins. (On small cubes SU(4) is hot too: at least +22 for N = 2 and +9 for N = 3, computed by the referee.)

---

## 2. Theorem B: low at both ends and arbitrarily high in between, for Wilson's action itself

Theorem A leaves a way out: an argument could take the low value at the weak end as an input. Theorem B closes it for the smaller number D(N;beta) = 16 log Z_tw(N^4) - log Z_0((2N)^4) <= D_tw(N;beta) of 2692, which is low at both ends for EVERY n and is all that the programme needs, and for D_tw in a box with twists in all six planes. For D_tw of the neutral states it does not close it; see "Scope" below.

**Setting.** SU(n), Wilson's action, d = n^2 - 1, lambda = 2n^2/beta ('t Hooft's coupling). So the weight of a plaquette is exp(-(n/lambda) |U_p - 1|_HS^2) <= 1. For a twist w = (w_{mu nu}) mod n in the six planes let Z[w](N^4) be the partition function with U_p replaced by e^{2 pi i w_{mu nu}/n} U_p on the N^2 plaquettes with x_mu = x_nu = 0 of each plane, and kappa_w = sum_{mu<nu} (1 - cos(2 pi w_{mu nu}/n)). D^w = 16 log Z[w](N^4) - log Z_0((2N)^4), D^w_tw = 16 log Z[w](N^4) - log Z[w]((2N)^4).

**Theorem B (PROVED).** *Let n >= 2, N >= 2, 0 < lambda <= 1. Then*

    D^w_tw(N;beta) >= D^w(N;beta) >= 6.5 (n^2-1) log(1/lambda) - 280 N^4 n^2 - 32 N^2 kappa_w n^2/lambda.                (2.1)

*(a) The cube of the brief for SU(n), m = (1,1,1), neutral states:*

    D_tw >= D >= 6.5 (n^2-1) log(1/lambda) - 280 N^4 n^2 - 48 log n - 192 pi^2 N^2/lambda.                               (2.2)

*At lambda = 1/n the right side is 6.5 n^2 log n (1 + o(1)) for n -> infinity at fixed N. At the ends, for every n and N: D -> 0 for beta -> 0, and D <= -((n^2-1)/2) log beta + O(1) -> -infinity for beta -> infinity.* (For n = 2 there is a further -log log beta, because the integral over the constant modes diverges logarithmically; found by the referee.)
*(b) n = K^2 and w_{mu nu} = K for all mu < nu (one twist, all states without projection):*

    D^w_tw >= D^w >= 6.5 (n^2-1) log(1/lambda) - 280 N^4 n^2 - 384 pi^2 N^2 n/lambda,                                    (2.3)

*whose right side is 3.25 n^2 log n (1 + o(1)) at lambda = n^{-1/2}. At the ends D^w_tw -> 0 for beta -> 0, and for beta -> infinity D^w_tw -> delta(N,K), a number that is bounded uniformly in N and K and tends to 0 for N -> infinity, uniformly in K.* (Evaluation, work/delta.py: delta(N,2) = -9.6, -7.9, -4.3, -1.4, -.68, -.27, -.15 for N = 2, 3, 4, 6, 8, 12, 16; delta(N,8) = -14.6, -9.6, -5.2 for N = 2, 3, 4. All computed values with N >= 2 are negative, because G(M) of Step 5 increases over all computed M from 2 to 32; for K -> infinity they are -14.8, -9.7, -5.2, -.88 for N = 2, 3, 4, 8. PROVED is only that delta is bounded.)

So for every N and every number A there is an n and a weak coupling at which the number exceeds A, while it is low at both ends of the coupling axis, for the same theory and the same box.

**Proof.** l = log(1/lambda) >= 0.

*Step 1 (the big box, upper bound): Z_0(L^4) <= lambda^{(d/2)(3 L^4 - 3)} for L >= 2.*
(1a) *There are 3L^4 - 3 plaquettes of the torus L^4 that can be ordered so that each one contains a link that lies in none of the earlier ones.* Write sites as (y,z), y in directions 1, 2, z in directions 3, 4, both in S = (Z/L)^2, let tau be a spanning tree of the graph S (nearest neighbours), rooted at 0, and order S so that parents come before children. Start with the plane tori T_12 = {z = 0} and T_34 = {y = 0}, one plaquette left out of each. The remaining 2(L^2 - 1) plaquettes can be ordered: going backwards, a hole in a connected plane torus can be enlarged plaquette by plaquette through a link that borders the hole, and this link lies in no other remaining plaquette of the plane. Then, for z = the elements of S other than 0 in their order, for all y in S and i = 1, 2, add the plaquette spanned by the direction i at y and the tree edge from the parent of z to z; its new link is ((y,z),i). (2 L^2 (L^2-1) plaquettes.) Then, for y != 0 in their order and all links (z,a), a = 3, 4, of S that are not in tau, add the plaquette spanned by the tree edge from the parent of y to y and the link (z,a); its new link is ((y,z),a): the plaquettes added before contain links in the directions 3, 4 only over tree edges, at y = 0, or at y's treated earlier. ((L^2 - 1)(2L^2 - (L^2 - 1)) = L^4 - 1 plaquettes.) The sum is 3L^4 - 3. (Checked by program for L = 2, 3, 4, 6.)
(1b) Drop all other weights (they are <= 1) and integrate the new links in the reverse order. Each integral gives c_0 = int_{SU(n)} exp(-(n/lambda)|U-1|_HS^2) dU. So Z_0(L^4) <= c_0^{3L^4-3}.
(1c) c_0 <= lambda^{d/2}. Let U have the eigenvalues e^{i theta_j}, theta_j in (-pi,pi], sum theta_j = 2 pi k, |k| <= n/2. On the part with a given k write U = e^{2 pi i k/n} e^{ia}, a hermitian and traceless. In these coordinates Haar's measure is v_n J(a) da with J = prod_{i<j} [sin(x_ij/2)/(x_ij/2)]^2 <= 1, x_ij the differences of the eigenvalues of a, da for the metric tr a^2, and v_n = prod_{k=1}^{n-1} k! / (n^{1/2} (2 pi)^{(n^2+n-2)/2}) (the inverse volume of SU(n), CITED: Macdonald). Since |e^{i theta}-1| >= (2/pi)|theta| on [-pi,pi], |U-1|_HS^2 >= (4/pi^2)(tr a^2 + 4 pi^2 k^2/n), hence c_0 <= (sum_k e^{-16 k^2/lambda}) v_n (pi^3 lambda/(4n))^{d/2}. Let R(n) = log prod_{k<n} k! - [ (1/2) n^2 log n - (3/4) n^2 + (1/2) n log 2 pi ]. Then R(2) = -.224, and R(n+1) <= R(n) for n >= 2: with g(x) = x log x - x, convex, the bracket grows by int_n^{n+1} g + (1/2) log 2 pi >= g(n+1/2) + (1/2) log 2 pi, and log n! <= n log n - n + (1/2) log(2 pi n) + 1/(12 n), so with u = 1/(2n) the difference is <= 1/2 + u/6 - (1/2)(1+u)(1-u/2) = -u/12 + u^2/4 <= 0. So

    log c_0 <= -(d/2) l - .644 n^2 + .60 <= -(d/2) l.                                                                       (2.4)

*Step 2 (the small box, lower bound): log Z_0(N^4) >= - (d/2)(3N^4 - 1) l - 17.5 N^4 n^2.*
(2a) Haar{ |U-1|_op <= r } >= (1 + 4 pi/r)^{-d}. Every U in SU(n) is e^{ia} with a hermitian, traceless, |a|_op <= 2 pi: if sum theta_j = 2 pi k > 0, at least 2k of the theta_j are positive; subtract 2 pi from k of these (k < 0 in the same way). The ball of radius 2 pi in the normed space of these a, of dimension d, is covered by (1 + 4 pi/r)^d balls of radius r; |e^{ia}-e^{ib}|_op <= |a-b|_op; all balls of radius r in SU(n) have the same measure.
(2b) Choose the maximal tree of the links (x,mu) with x_mu != N-1 and x_nu = 0 for nu < mu, and set its N^4 - 1 links to 1. Of the other 3N^4 + 1 links single out the four links l_mu = ((N-1)e_mu, mu). For H_1,...,H_4 in SU(n) with |H_mu - 1|_op <= rho < 1 let W_mu be the principal N-th root of H_mu (unitary, |W_mu - 1|_op <= rho), h_x = W_4^{x_4} W_3^{x_3} W_2^{x_2} W_1^{x_1} for 0 <= x_mu < N, and V_{(x,mu)} = h_x W_mu h_{x+mu}^{-1}. Then V = 1 on the tree, V = H_mu on l_mu, and det V = 1 on every link (the powers of det W_mu cancel, or add up to det W_mu^N = det H_mu = 1). V is a gauge transform (in U(n)) of the constant field W, so |V_p - 1|_op = |W_mu W_nu - W_nu W_mu|_op = |(W_mu-1)(W_nu-1) - (W_nu-1)(W_mu-1)|_op <= 2 rho^2.
(2c) Integrate only over U with U_{l_mu} = H_mu, |H_mu - 1|_op <= rho = lambda^{1/4}/8^{1/2}, and |U_l - V_l(H)|_op <= r = lambda^{1/2}/8 for the other 3N^4 - 3 links. There |U_p - 1|_op <= 4r + 2 rho^2 = (3/4) lambda^{1/2}, so the action is <= 6N^4 (n^2/lambda)(9/16) lambda = 3.375 N^4 n^2. By (2a) and lambda <= 1 the two kinds of balls have measures >= (36.6 lambda^{-1/4})^{-d} and >= (101.6 lambda^{-1/2})^{-d}. So log Z_0(N^4) >= - d l (1 + (3N^4-3)/2) - d (4 log 36.6 + (3N^4 - 3) log 101.6) - 3.375 N^4 n^2, which is the claim. (The four constant modes have the size lambda^{1/4} and not lambda^{1/2}, because their action is quartic. This gives the 3N^4 - 1 in place of 3N^4 + 1.)

*Step 3 (the twist is hidden at a price that does not grow like n^2).* Let F_w = log(Z_0(N^4)/Z[w](N^4)). Z[w]/Z_0 is the mean, in the ensemble without twist, of exp(-(beta/n) sum_p [ (1 - cos theta_p) Re tr U_p + sin theta_p Im tr U_p ]), p over the twisted plaquettes, theta_p = 2 pi w_{mu nu}/n. By Jensen's inequality, <Im tr U_p>_0 = 0 (complex conjugation of all links) and Re tr U_p <= n, F_w <= beta N^2 kappa_w = 2 n^2 N^2 kappa_w/lambda.

*Step 4.* By Steps 1 (L = 2N), 2, 3: D^w = 16 log Z_0(N^4) - 16 F_w - log Z_0((2N)^4) >= (d/2) l [ -16(3N^4 - 1) + 48N^4 - 3 ] - 280 N^4 n^2 - 32 n^2 N^2 kappa_w/lambda, and the bracket is 13. D^w_tw >= D^w is Z[w]((2N)^4) <= Z_0((2N)^4): Z[w] = Tr(C_k T_m^{2N}) <= Tr T_m^{2N} (T_m is self-adjoint, so its even power is >= 0; C_k is unitary and commutes with T_m) removes the twists of the three planes that contain the axis read as time, and this is done for three axes in turn. 
(a) kappa_w <= 6 pi^2/n^2 for w = ((1,1,1); k = 0), and Z_tw = n^{-3} sum_k Z[(m;k)] >= n^{-3} Z[(m;0)], since all Z[w] are integrals of positive functions; Z_tw <= Z_0. (b) kappa_w = 6(1 - cos(2 pi/K)) <= 12 pi^2/n.

*Step 5 (the ends).* beta -> 0: all weights tend to 1, all logarithms to 0. beta -> infinity in (a): log Z_tw(N^4) = -(3/2) d N^4 log beta + O(1) by Theorem A, Step 1, and log Z_0((2N)^4) >= -(d/2)(48N^4 - 1) log beta - O(1) by Step 2, so D <= -(d/2) log beta + O(1).
beta -> infinity in (b): the flat fields are the Omega_mu with commutators e^{2 pi i eps_{mu nu}/K}, eps = the antisymmetric matrix with +1 above the diagonal. Pf(eps) = 1 - 1 + 1 = 1, so eps is unimodular, the commutator form on Z_K^4 is non-degenerate, its irreducible representation has dimension K^2 = n: the flat field is unique up to conjugation and factors in Z_n, n^4/n^2 = n^2 classes with stabiliser Z_n, and su(n) is spanned by Gamma_c, c in Z_K^4, c != 0, with the momenta shifted by 2 pi (eps c)_mu/(K N). As eps is invertible, the momenta of all colours together are the momenta of the torus (KN)^4 without those of N^4, each once. As in Theorem A, log Z[w](N^4) = N^4 log E + log n - [Lam(KN) - Lam(N)] + o(1), Lam(M) = sum over p != 0 on the torus M^4 of log hat p^2, so with G(M) = 16 Lam(M) - Lam(2M) - 30 log M

    delta(N,K) = 15 log n - [16 Lam(KN) - Lam(2KN)] + [16 Lam(N) - Lam(2N)] = G(N) - G(KN).

Lam(M) = I M^4 + 2 log M + c + o(1) for M -> infinity (heat kernel on the torus: log x = int (e^{-t} - e^{-tx}) dt/t; the term 2 log M = log M^2 comes from the missing zero mode and the diffusive time M^2). So G is bounded and converges, and delta(N,K) is bounded and tends to 0 for N -> infinity uniformly in K. QED

**Size of n.** The proof needs log n > 43 N^4 or so, an astronomically large n: constants per site are not tuned. This is a weakness of the proof and says nothing on where the effect sets in. In two dimensions (Theorem C) everything can be summed: the number becomes positive for n = 5 and passes .154 for n = 6.

**Credit.** The mechanism is known for the twisted Eguchi-Kawai model (one site): with the minimal symmetric flux the centre symmetry breaks at large n (Teper and Vairinhos, arXiv:0710.3337; Azeyanagi et al., arXiv:0711.1925; Gonzalez-Arroyo and Okawa, arXiv:1005.1981, who take the flux k proportional to n^{1/2} to avoid it; numerical and semiclassical work, CITED from abstracts and search results, not read in full), and for slabs R^2 x T^2 in this project (tangles.md). New here, as far as I know, are the statements about the numbers D and D_tw on closed boxes, the proof with constants uniform in n, and the values at both ends.

**Reason.** By definition 16 F(N) - F(2N) = D_0(N) - D_tw(N): *(SB) says that the twist costs at least the heat.* The heat D_0 counts the light oscillators and grows like n^2 - 1. The price of a centre twist is at most beta (1 - cos(2 pi w/n)) per twisted plaquette. For SU(2) the factor 1 - cos pi = 2 is the largest possible and there are three gluons. For a small angle 2 pi w/n the factor is of order w^2/n^2 and there are n^2 - 1 gluons. 

**Scope: what the examples share with SU(2) and what they do not.** In (a), the number D for SU(n) on the cube of the brief has all the group-blind properties of the number D for SU(2): Wilson's action, one coupling, links only, a positive transfer matrix, reflection positivity in every plane, exchange of axes for Z_0, log-convexity of the neutral trace and of Z_0 in the time, convexity of log Z in beta, and low values at both ends of the coupling axis. So none of these properties, and no combination of them, gives (SB) for D, hence none gives it for D_tw >= D. *A proof has to use something that fails for these n.* One such thing is the value of D_tw at the weak end: by Theorem A it is low only for n <= 4. In (b) D_tw is low at both ends too, but Z[w] is there a trace with phases, and the referee found that it is not log-convex in the time. **So there is a loophole: no example here excludes an argument that uses at the same time the low value of D_tw at the weak end and the positivity of the neutral trace.** An example in pure SU(n) cannot come from n -> infinity on a fixed box, because positive twisted traces are then hot at the weak end (on large cubes by Theorem A (ii); on small lattices by evaluation of (1.1), for example +317 and +181 for n = 8 and N = 2 and 4). On boxes N^3 x tau N with tau of the order n^{2/3} log n the weak end is low, and the free energy of the untwisted vacuum (15 x 1.675 tau n^2) should beat the price of the twist in between (ARGUED at one loop; the constants per site in the proof of Theorem B are too large for this). With other one-plaquette actions for SU(2) there is an example on file, 2690, Theorem K: m almost degenerate neutral levels on the twisted cube. It is PROVED for the reading in the time, p >= log m; that D_tw is high there as well is ARGUED.

In particular *an equation in beta or N for these numbers whose form does not depend on n cannot exclude the way up to 12 and back*: for SU(n) the way up exists.

---

## 3. Theorem C: the same in a continuum theory that can be summed exactly (two dimensions), and why it is true there for SU(2)

Yang-Mills theory on a torus of area A in two dimensions, group SU(n), twist w: with a = g^2 A/2 and C_2(fundamental) = (n^2-1)/(2n),

    Z_w(a) = sum_r e^{-a C_2(r)} e^{2 pi i w |r|/n}   (r the irreducible representations, |r| their class mod n; CITED: Migdal, Witten).          (3.1)

With the heat-kernel action the same formula holds on every lattice of the area A, so nothing here depends on a cutoff; transfer matrix, reflections and exchange of axes are as in four dimensions. The energy of the vacuum is 0. Doubling both sides multiplies a by 4, so the number of the brief is D_w(a) = 4 log Z_w(a) - log Z_w(4a).

**Theorem C.** *(i) (PROVED) For SU(2), w = 1: D_1(a) <= 0 for every a > 0. The same holds with Wilson's action on every lattice N_1 x N_2 and every beta. So in two dimensions (SB) is a theorem for SU(2), with 0 in place of .154.*
*(ii) (PROVED) For all n and gcd(w,n) = 1 the number is low at both ends: D_w -> -3 log n for a -> 0, D_w -> 0 for a -> infinity.*
*(iii) (PROVED) For n >= 5, D_1(a) > 0 for all large a.*
*(iv) (PROVED) For every x > 0, lim_{n -> infinity} D_1(x/n) = 4 log phi(x) - log phi(4x) >= 3 log phi(x), phi(x) = prod_{j>=1} (1 - e^{-jx/2})^{-2}. The right side tends to infinity for x -> 0. So sup_a D_1(a) -> infinity for n -> infinity.*
*(v) (evaluation of (3.1), work/ym2d.py) The maximum of D_1 over all areas:*

| n | 2, 3, 4 | 5 | 6 | 7 | 8 | 10 | 12 | 16 | 20 | 24 |
|---|---|---|---|---|---|---|---|---|---|---|
| max D_1 | below 0 | .054 | **.276** | .616 | 1.035 | 2.03 | 3.17 | 5.70 | 8.43 | 11.3 |

*With the best twist in place of w = 1 (w near n/2, or n/3) it stays below 0 for all n in the table except n = 6, where w = 1 is the only twist.*

**Lemma 1 (PROVED).** *Let x_0 >= x_1 >= ... >= 0 tend to 0, f convex and continuous on [0,x_0], f(0) = 0, both sums absolutely convergent. Then f( sum_k (-1)^k x_k ) <= sum_k (-1)^k f(x_k).*
Proof. Let s_k = x_k - x_{k+1} + x_{k+2} - ..., so 0 <= s_k <= x_k. The numbers x_k - x_{k+1} + s_{k+2} = s_k and x_{k+1} have the same sum as x_k and s_{k+2} and lie between these two. So f(s_k) + f(x_{k+1}) <= f(x_k) + f(s_{k+2}), that is f(s_k) <= f(x_k) - f(x_{k+1}) + f(s_{k+2}). Iterate; s_k -> 0. QED

**Corollary (PROVED).** *Let T >= 0, T^t of trace class for the t considered, C = C* = C^{-1}, CT = TC, and let the levels interlace: the eigenvalues of T in decreasing order belong to C = +1, -1, +1, -1, .... Then 2 log Tr(C T^t) - log Tr(C T^{2t}) <= 0 for all t with Tr C T^t > 0: every signed reading is cold.*

**Proof of Theorem C.** (i) r = j = k/2, C_2 = j(j+1), the phase is (-1)^k, x_k = e^{-a k(k+2)/4} decreases. Lemma 1 with f(x) = x^4: Z_1(a)^4 <= Z_1(4a). For Wilson's action Z_1 = c_0^A sum_k (-1)^k (c_k/c_0)^A, A the number of plaquettes, and c_k ~ I_{k+1}(beta) decreases in k.
(ii) a -> infinity is clear. a -> 0: Z_w(a) is the integral over (A,B) in SU(n)^2 of the heat kernel at A B A^{-1} B^{-1} e^{2 pi i w/n}. The solutions of A B A^{-1} B^{-1} = e^{-2 pi i w/n} form one orbit under conjugation, with the stabiliser Z_n. On the colour Gamma_c the linearised commutator is (a,b) -> (1-beta_c) a - (1-alpha_c) b and the infinitesimal conjugation is phi -> ((1-alpha_c) phi, (1-beta_c) phi), alpha_c, beta_c the phases, not both 1; both maps have the same norm (|1-alpha_c|^2 + |1-beta_c|^2)^{1/2}, so the determinants cancel, and with normalised Haar measures Z_w(a) -> 1/n. Then D_w -> 4 log(1/n) - log(1/n). (n = 2: 1 - 1 + 1 - ... = 1/2.)
(iii) The two fundamental representations have the lowest Casimir operator. D_1(a) = 8 cos(2 pi/n) e^{-a C_2(f)} (1 + o(1)), and cos(2 pi/n) > 0 exactly for n >= 5.
(iv) Let r have the Dynkin labels a_1,...,a_{n-1}. C_2 = (1/2)(r,r) + (r,rho) >= sum_j a_j j(n-j)/2 >= (n/4) sum_j a_j min(j,n-j). So Z_0(x/n) <= prod_{j>=1} (1 - e^{-xj/4})^{-2} for all n. For fixed labels b_j = a_j, b'_j = a_{n-j}, j <= J, all other labels 0, C_2/n -> (1/2) sum_j j (b_j + b'_j). By dominated convergence Z_0(x/n) -> phi(x). For the twist: if the class of r is t mod n, |t| <= n/2, then C_2(r) >= C_2 of the antisymmetric tensor of rank |t| = |t|(n-|t|)(n+1)/(2n) >= |t| n/4 (r dominates the minuscule weight of its class). So 1 - cos(2 pi t/n) <= 2 pi^2 t^2/n^2 <= 32 pi^2 C_2^2/n^4, and with y^2 e^{-y/2} <= 16/e^2: 0 <= Z_0(x/n) - Z_1(x/n) <= (32 pi^2/n^4)(n^2/x^2)(16/e^2) Z_0(x/(2n)) = O(n^{-2}). So Z_1(x/n) -> phi(x), Z_1(4x/n) -> phi(4x), and phi decreases. log phi(x) ~ (2 pi^2/3)/x for x -> 0. QED

*(vi) (PROVED) A cheap twist does not make the box cold either: in (iv) the price of the twist F(x/n) = log(Z_0/Z_1) tends to 0 while D_1(x/n) tends to 4 log phi(x) - log phi(4x), which is as large as one likes.* (Example, by evaluation: n = 32, x = 7.75: F = .0009 and D_1 = .169 > .154.) Proof: Z_0(x/n) and Z_1(x/n) both tend to phi(x) > 1.

*What Theorem C adds.* The constants of Theorem B depend on N. Here the counterexample sits at a fixed physical size in the continuum, for n = 6,...,24 by evaluation and for all large n by proof. In two dimensions the only plane contains the time, so D_w is the analogue of the number D^w_tw of Theorem B (b), a trace with phases, and not of the neutral trace. It needs a small twist angle: with the best twist the number stays low for all n in the table except n = 6. For SU(2) the theorem shows a property that is *sufficient* for a low number: the levels that are odd under the centre alternate with the even ones. *In four dimensions the corresponding property is the inequality (13) of 2692, X_+ <= X_- + .07 for the weights X_+ and X_- of the even and the odd excited levels. It compares the even with the odd levels and is not a property of either.*

---

## 4. What follows for (SB), and a better question

(Notation: (SB) is "D_tw(N;beta) <= log(7/6) - eta for all large N and all beta >= beta_1"; F(N) = log(Z_0/Z_tw)(N^4); D_0(N) = 16 log Z_0(N^4) - log Z_0((2N)^4).)

**4.1 What is excluded (PROVED by the examples of Theorems A and B).** A proof of (SB) or of the weak form D_tw <= 12 for SU(2) cannot consist of statements that hold for all SU(n) with an isolated twisted vacuum. Such statements are: Wilson's action with one coupling, links only, T >= 0, reflection positivity in every plane, exchange of axes, log-convexity in the time, convexity of log Z in beta, |Z[w]| <= Z_0, the value 0 at beta = 0, the value -infinity of D at beta = infinity, and also the mass gap, confinement and asymptotic freedom, if SU(n) has them. (The loophole is named under "Scope" in section 2.) "Following the number along beta" at a fixed ratio of sizes is such a kind of argument unless n = 2 enters it as a number. Concretely, one of these two steps has to be made with numbers:
- *At small physical size* the proof must produce the one-loop value for n = 2, with an error below 9.7 and uniformly in the cutoff. For n = 5 the same step gives +3.6 or more, for n >= 6 more than 26. (2692, Proposition 4 (e), does this for SU(2) relative to a cited construction.)
- *At intermediate size* it must use that the centre acts by -1, that is, 1 - cos(2 pi w/n) = 2 against n^2 - 1 = 3 gluons.

**4.2 The brief asks: is the weak form easier than (H) (p < .89)?** *No.* p is the reading 2 log Tr T^t - log Tr T^{2t} = - log sum w^2, w the Boltzmann weights at the time t = side. In a scale invariant world whose light states do not feel the centre, D_tw = 15 S with S = - sum w log w (the mean energy vanishes on the symmetric box by the exchange of axes, so log Z is the entropy), and S >= p always. So there D_tw <= 12 implies p <= .8 < .89 (PROVED under these assumptions): the weak form is at least as strong as (H) in the worlds that both are aimed at. Its advantage is another one: it does not need the light states to be free. For worlds that feel the centre neither implies the other. In addition the weak form is false for SU(n), n >= 6 (Theorem A), so it cannot come from an argument that is blind to the group.

**4.3 Is (SB) too much? A smaller premise.** The route of the brief needs the bound only on the one box where the twist is cheap:

> (SB*) There are f_0 > 0, N_0, beta_1 such that for N >= N_0, beta >= beta_1: F(N;beta) <= f_0 implies D_tw(N;beta) <= log(7/6) - 16 f_0.

(SB*) and "F(N;beta) <= f_0 for one N >= N_0" give D_0(N) = D_tw(N) + 16F(N) - F(2N) <= log(7/6), hence the gap c/N at this beta, as before (PROVED, given the one-box theorem). At the weak end (SB*) is empty, since F(N;beta) -> infinity for beta -> infinity (by Step 5 of Theorem B). So the examples of Theorems A and B do not touch it (for B this is ARGUED: F should be of order 1/lambda there), and the perturbative region with its number -9.56 disappears from the problem. This is why I propose (SB*) in place of (SB). It is still not group-blind: by Theorem C (vi) it is false in two dimensions for SU(n), n large, w = 1, where a twist by a small angle is cheap although closed flux strings are light. For SU(2) this cannot happen, by the following small statement, in which the number 2 enters:

**Lemma 2 (PROVED).** *Let q_i(N) be the total Boltzmann weight, on the untwisted cube N^3 at the time N, of the levels with electric flux e_i != 0 in the direction i. Then (1 - cos(2 pi/n)) q_i(N) <= F(N) for SU(n), m = (1,1,1). For SU(2): q_i(N) <= F(N)/2.* Proof: Z_tw <= Z[(m;0)] <= Z[one twisted plane] (all Z[(m;k)] <= Z[(m;0)]; then the twists of the two planes through one axis are removed by reading this axis as time). By the symmetry of the cube the last number is Tr(C_i T^N) = Tr T^N sum_e p(e) cos(2 pi e_i/n), p(e) the weight of the flux e. So e^{-F} <= 1 - (1 - cos(2 pi/n)) q_i, and 1 - e^{-F} <= F. QED

So for SU(2) a cheap twist means that all odd levels are heavy, while for n large it means nothing of the kind. For SU(2), (SB*) comes down to: *no light even level on a box on which all odd levels are heavy*, "no neutral state below the scale of the flux". Compact U(1) in three dimensions violates it at intermediate sizes L (the flux of the twist spreads and its price falls like 1/(e^2 L), long before the photon feels its mass; ARGUED), so the four-dimensional non-abelian dynamics has to enter exactly here.

**4.4 GUIDE for SU(2), where the number should be low.** With single closed flux sheets (sign -1 in the three space planes, 0 in the planes with the time because of the projection on neutral states) and free glueballs with measured masses (m(0++) = 3.75, m(2++) = 5.6 in units of sqrt(sigma), from memory) work/guide_su2.py gives D_tw = -14, -2.5, -.30, -.023, -8e-4, +4e-5 at L sqrt(sigma) = 1.5, 2, 2.5, 3, 3.5, 4. So D_tw should come up to 0 from below and be positive only beyond L sqrt(sigma) = 3.7, by at most about 1e-4 in the scaling region. The reason is again the sign -1: the first excitations that a growing beta (a shrinking box) brings in are odd. For w = 1 and n >= 5 the same sheets enter with 2 cos(2 pi/n) > 0.

---

## 4b. Theorem D: a better box. N^3 x 2N in place of the cube

Theorem A shows that the CUBE is the wrong box for n >= 5: at the time N the light gluon pairs are still hot. A box that is twice as long in the time direction repairs this, and it is also better for SU(2). Let

    D_tw^{(2)}(N;beta) = 16 log Z_tw(N^3 x 2N) - log Z_tw((2N)^3 x 4N),     D_0^{(2)} the same with Z_0,     F^{(2)}(N) = log( Z_0/Z_tw )(N^3 x 2N),

N the sides of the three twisted space directions, Z_tw the trace over the neutral states. As before D_0^{(2)}(N) = D_tw^{(2)}(N) + 16 F^{(2)}(N) - F^{(2)}(2N).

**Theorem D.** *(i) (PROVED for every compact gauge group and T >= 0) D_0^{(2)}(N) >= 2 p_0(N), p_0(N) = 2 log Z_0(N x (2N)^3) - log Z_0((2N)^4). So, given the one-box theorem, D_0^{(2)}(N;beta) <= 2 log(7/6) = .308 at one N >= 4 gives one vacuum and a gap >= c/N at this beta. In the same way a box with k of its four sides equal to 2N (k = 0, 1, 2, 3) and the others equal to N has the threshold 2^k log(7/6).*
*(ii) (PROVED, given the one-box theorem) If there is no gap at beta, then D_tw^{(2)}(N;beta) > .308 - 16 F^{(2)}(N;beta) for all N >= 4. One free photon that does not feel the centre has D^{(2)} >= 50.2 at every value of its coupling, one Goldstone boson >= 25.1.*
*(iii) (Laplace asymptotics as in Theorem A, PROVED; evaluation of the sums) At the weak-coupling end, with the twist m whose momentum lattice P_m has the longest shortest vector,*

| n | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 12 | 16 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cube | -9.56 | -10.7 | -8.7 | +3.6 | +26 | +102 | +210 | +345 | +700 | | | |
| N^3 x 2N | **-19.7** | -25.0 | -30.2 | **-31.9** | -34.5 | -37.6 | -38.4 | -37.8 | -26.9 | -12.6 | -2.4 | +8.9 |

*(limit N -> infinity; on finite lattices for SU(2): -41.0, -34.2, -27.6, -22.4, -21.0, -20.2 for N = 2, 3, 4, 6, 8, 12). So on this box the weak-coupling end is low for every SU(n) with n <= 19.*
*(iv) (as (iii)) For SU(2), m = (1,1,1), the other boxes (space; time) of (i): (N,N,2N; 2N) has the weak end -27.7 and the threshold .617, (N,2N,2N; 2N) has -26.0 and 1.233.* So the strong form of the brief can be asked with 1.233 in place of .154. (Honest comparison: per reading, -26.0/8 = -3.25 with the threshold log(7/6), this is as good as the number P of 2692, which starts at -3.3, and not better. The gain is for the numbers with all four sides doubled, in which the volume term cancels.)
*(v) (PROVED relative to the construction [F] of 2672, as Proposition 4 (e) of 2692, whose box formula is stated for all sides k_i s_*) For SU(2) the values of (iii), (iv) hold at one small fixed physical size for every cutoff.*

Proof. (i) Four sides (N,N,N,2N). Doubling the second and the third side: Z_0(N^3 x 2N)^4 >= Z_0(N, 2N, 2N, 2N) =: a, by Tr Y^{2N} <= (Tr Y^N)^2 for Y >= 0, twice. And Z_0((2N)^3 x 4N) = Tr T^{4N} <= (Tr T^{2N})^2 = c^2, c = Z_0((2N)^4). So D_0^{(2)} >= 4 log a - 2 log c = 2 p_0(N). For k sides 2N: Z_0(box)^{2^{3-k}} >= a and Z_0(2 box) <= c^{2^k}, so D_0 >= 2^{k+1} log a - 2^k log c. 
(ii) The first part is (i) and F^{(2)} >= 0. Photon: log Z = 2 V_1 + thermal part + log of the sums over electric and magnetic fluxes; V_1 = pi^{-2} sum' |v|^{-4} = 1.6751 for the two polarisations; the thermal part and the flux sums (each >= 1) contribute >= 0. So S >= 3.350 and D = 15 S >= 50.2. Goldstone boson: one polarisation, S >= V_1 = 1.6751; the zero mode contributes >= 0.
(iii) Theorem A, Steps 1 and 2 with the time 2N: 15 [ 2V + log( n^{-2} sum_chi prod_q |1 - chi(q) e^{-4 pi |q|}|^{-2} ) ]. work/shapes.py, longbox_n.py; finite lattices: longbox_lattice.py. QED

*What this gives.* The programme of the brief, "(SB) + cheap twist => gap", works word for word with N^3 x 2N, with twice the threshold (.308), twice the depth at the weak end (-19.7) and a larger height of the massless worlds (photon 50.2 in place of 32.9, Goldstone 25.1 in place of 12.7), so the weak form becomes D_tw^{(2)} <= 25. And its premise is no longer refuted by the weak-coupling end for SU(5),...,SU(19). Theorem B holds for this box too (the same counting with 32 N^4 in place of 16 N^4 sites gives the same bracket 13, with other constants per site), so for n -> infinity at fixed N the number is still high in between: the need for n in the proof is not removed, it is only moved from n = 5 to larger n. Also at the weak end no box of bounded shape works for all n: with the time tau N the bound of Theorem A (ii) reads S >= 2 n^2/(pi^2 tau^3) - 2 log n - C(tau), which grows with n (PROVED, same proof).

---

## 5. Side results

**5.1 The cheap twist (V) needs the theta angle to be away from pi (PROVED, given positivity.md, section 1: (1.1), evenness in theta, and reflection positivity at theta = pi).** *For SU(2) at theta = pi, F(N;beta) >= log 2 for every even N and every beta.* Proof: Z_tw is the mean over k in Z_2^3 of Z[((1,1,1);k)], with Pf = k_1+k_2+k_3. By (1.1) and evenness the four terms with odd Pf vanish at theta = pi, and the other four are <= Z_0. So Z_tw <= Z_0/2. QED. At theta = 0 the same splitting gives e^{-F(N)} <= (1 + r)/2, r = (sum of the four odd terms)/(sum of the four even terms), so r >= 2 e^{-F(N)} - 1, and r must be close to 1 (or larger) if F is to be small: *a cheap twist needs the half-integer sectors of the topological charge with their full weight.* So (V) separates theta = 0 from theta = pi, while nothing known there contradicts (SB). An argument for (V) that does not see theta is wrong.

**5.2 The number is not a sum of positive readings (PROVED).** The doubling of the time in D_tw is a reading of a positive operator and >= 0. The three doublings of space sides are readings 2 log Tr(C A) - log Tr(C A^2), A >= 0, C the flip that belongs to the twist planes through this axis. This is how the sum can be -9.56. By the corollary of Lemma 1 such a reading is <= 0 whenever the levels interlace.

**5.3 A sum rule for the whole axis (PROVED).** Let u_N(beta) be the mean of 1 - (1/n) Re tr over the (twisted) plaquettes in the neutral ensemble on N^4, so that d log Z_tw(N^4)/d beta = - 6 N^4 u_N(beta). Then D_tw(N;beta) = 96 N^4 int_0^beta (u_2N - u_N) d beta', and by Theorem A

    96 N^4 int_0^infinity (u_2N - u_N) d beta = D_tw(N;infinity) = -12.86 (N = 4), -10.16 (N = 8), -> -9.56 for SU(2),    and -> +3.58 or more for SU(5).

So the mean action per plaquette of the twisted boxes differs between the sizes N and 2N in the average with a sign that depends on the group. For fixed N the integral converges since D_tw(N;beta) has a limit. This is the equation in beta that the brief asks for. By Theorem B it has no sign and no bound that holds for all n.

## 6. The tests of the brief

1. *Weakly coupled compact U(1) in four dimensions.* Theorems A, B and C make no claim of a gap, so they cannot wrongly give one. For (SB*) + (V): in the Coulomb phase the flux of the twist can spread, but in four dimensions its price stays of order beta at every size (ARGUED), so (V) is the step that fails and (SB*) is empty.
2. *Compact U(1) in 3D:* (V) holds from the size 1/e^2 on, and (SB) and (SB*) both fail between this size and the inverse photon mass. It shares positivity, links and one coupling with SU(2); it is the reason why (SB*) needs non-abelian input. Theorem C (i) does not apply to it: in two dimensions the levels of U(1) are q^2 with q and -q degenerate, so they do not interlace. *Abelian Higgs in 3D without monopoles* (charge 2, so that a twist is defined): in the Coulomb phase as in the last case at all sizes, (SB) and (SB*) fail; in the Higgs phase a vortex has a price per length and (V) fails. *Softly broken N = 2 SU(2):* between the mass of the W and the scale of confinement there is a photon, so (SB) fails there; the twist costs about 1/e^2 until the monopoles condense, so (SB*) says nothing about this range. This theory has scalars and fermions and is not in the class of Theorems A and B. (All ARGUED.)
3. *Continuum.* Theorem A is a statement about beta -> infinity at fixed N, followed by N -> infinity, inside the range "all large N, beta >= beta_1" of (SB). That the same numbers hold at one small fixed physical size for SU(n) is ARGUED (for SU(2) it is relative to the construction [F] of the record). Theorem B is a lattice statement at fixed N with n -> infinity; its continuum version is ARGUED. Theorem C is in the continuum at fixed physical size with no cutoff dependence.
4. *Circularity.* No gap, no decay and no flow through couplings of order one is assumed anywhere.
5. *Not another equivalent form.* Theorems A to C are proofs that a class of arguments cannot work, with the reason. (SB*) is a premise, not a result; I claim for it only that it suffices, that it is weaker than (SB), and that Theorems A and B do not refute it.

## 7. Hostile reading of my own text

- *First step towards the gap that does not follow:* any upper bound for the heat of SU(2) between the two ends. (SB), its weak form, (SB*) and the version of (SB) on N^3 x 2N are all open. Nothing here bounds the weight of the light EVEN levels of SU(2) at any beta above the strong-coupling region.
- *The loophole.* Theorems A and B do not exclude an argument for D_tw that uses together the low weak end (true for n <= 4 only) and the positivity of the neutral trace. Such an argument uses n through the value -9.56; whether it can exist is open. For other one-plaquette actions Theorem K of 2690 speaks against it (PROVED for the reading p in the time, ARGUED for D_tw).
- *Theorem A* is Laplace's method at fixed N. It refutes (SB) as it is written ("all large N, beta >= beta_1"), not a version restricted to physically large boxes; (SB*) is such a version. That the value 14.44 (or 3.58) for SU(5) holds at a fixed small physical size is ARGUED.
- *Theorem B* has constants per site; n must be larger than exp(43 N^4). For a fixed n it does not exclude that D is low for all N larger than some N_0(n). In two dimensions this gap is closed by Theorem C, in four dimensions it is not.
- *"No argument that works for SU(5) can prove (SB)"* is a statement of logic. It does not say that a proof for SU(2) is hard: a proof may use n = 2 at any place.
- *Theorem D* rests on the one-box theorem of new-tools.md, section 4, which I read line by line but did not prove again. It has not been refereed. Per reading its box is not better than the number P of 2692.
- *Tables:* double precision, no interval arithmetic. The margins (3.58 against .154, 26.5 against 12) are far larger than the errors; the table of Theorem A was recomputed by the referee.
- *4.4* is a GUIDE with masses from memory, and the sign and size of D_tw between the ends for SU(2) are not proved anywhere.
- *Novelty:* the search covered this folder and three web searches. The mechanism behind Theorem B is known (see Credit).

RESULT: PARTIAL (new statement: for SU(n) with Wilson's action the number D_tw of large twisted cubes has a low weak-coupling end only for n = 2, 3, 4, so (SB) is false for n >= 5 and D_tw <= 12 is false for n >= 6, and the smaller number D, low at both ends for every n, is arbitrarily high in between for large n; hence no argument that would also work for these n can prove (SB)) - next step: work on the box N^3 x 2N (threshold .308, weak end -19.7) and prove the bound only where the twist is cheap, by comparing the light even levels of SU(2) with the odd ones on that one box.
