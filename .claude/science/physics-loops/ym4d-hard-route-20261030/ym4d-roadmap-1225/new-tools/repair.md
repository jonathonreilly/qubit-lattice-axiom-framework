#### 10.2 PROVED — repairing a proposal costs a macroscopic change

The notes on [fiber repair](_tools/tools/fiber-repair.md), [weighted thinning](_tools/tools/weighted-thinning.md) and [projective packing](_tools/tools/projective-packing.md) suggested two escapes. One could correct the output a little on every link, or select a correction from a continuum of possible rules. The following test handles both. It also allows **flow after the move**. Only elementary covering and action estimates are needed.

Use §5 at physical lags, more generally under (17), or with raw distinct slices. Fix l, an upper bound on polynomial degree, and positive constants \(\epsilon,\delta\). Each candidate pattern assigns to each spatial link a map satisfying (15) whose four real components are restrictions of real polynomials of that degree or less. On at least \(\epsilon V\) edges require \(\Delta(f_e)\ge\delta\). Give patterns the metric \(\max_e\sup_g |f_e(g)-f'_e(g)|\). Allow any measurable data-dependent or randomized choice from a prescribed menu satisfying, with net centers in the menu,
\[
          \log N(h)\le C V+b_V\log(1/h),\qquad
                    b_V=o(V),\quad 0<h<1.                             \tag{38}
\]
Here \(N(h)\) is the size of a covering at distance h. This includes the entire discrete menu of §6 subject to the change count, and, for example, continuous fitting of a fixed number of common polynomials with completely arbitrary assignment to links. Indeed the restrictions lie in a fixed-dimensional normed space after quotient by polynomials vanishing on the domain, and have sup norm one. Disjoint balls of radius \(h/2\) in the unit ball enlarged by \(h/2\) give covering size at most \((1+2/h)^{\dim}\) for each map. Cover tuples at half tolerance and in each occupied cell keep a feasible representative for that assignment. There are only exponentially many assignments for a fixed number of maps.

Let U denote the proposed output, W a genuine target, both allowed the **prior** spatial flows of §6. There are positive constants a, c and H independent of the cutoff (depending on the fixed bounds and (38)) such that for all sufficiently large V
\[
 \Pr\{S_{\rm sp}(U)\le tV\}\le\exp(HV-cV\log(1/t))
 \quad(0<t<1),                                                       \tag{39}
\]
and, in **every coupling** of proposed and target fields, at all sufficiently large β and V,
\[
 \Pr\left\{\inf_\gamma V^{-1}\sum_{e=vw}
              |U_e-\gamma_v W_e\gamma_w^{-1}|^2\le a\right\}
                              \le e^{-c'V}.                          \tag{40}
\]
The infimum allows arbitrary site gauges. This is a lower bound on the actual size of a field repair, even if no common part of the two laws is retained.

**Proof.** For any fixed eligible pattern pack \(k\ge c_\epsilon V\) test faces as in §5.1. Equations (19) and (22) give a common positive power and constants for every touched test face. The degree is fixed, the lower bound on the mean comes from \(\delta\), and the conditional upper density cost is bounded by (17). The conditional argument applies after any fixed prior flows, as in §6. Use a \(\sqrt t\)-net of patterns. If the event in (39) holds, the nearest representative has, on at least half of **its own** packed faces, chord defect at most \(C_\epsilon\sqrt t\). Indeed the chosen output has sum of squared face chords \(2S_{\rm sp}(U)\), so at least half of any such k faces have squared chord at most \(4tV/k\). Changing the pattern increases each chord by at most \(4\sqrt t\). Sum the small-value probability over all subsets of at least half of the faces, bounding their number by \(2^k\). The product bound on each fixed subset follows by the conditioning of §6. This costs at most \(\exp(C' V-c'' V\log(1/t))\) per net point, with larger constants for t bounded away from zero. By (38) the additional coefficient \(b_V/2\) on \(\log(1/t)\) is absorbed in \(c'' V\), proving (39).

By the triangle inequality for the vector of face chords, telescoping each product and using bounded incidence,
\[
  \big|\sqrt{2S_{\rm sp}(U)}-\sqrt{2S_{\rm sp}(W)}\big|
                        \le C\left(\sum_e|U_e-W_e|^2\right)^{1/2}.
\]
The same holds after any site gauge change on W. Choose small fixed t so (39) is exponentially small in V. By (24) the probability that the target action exceeds \(tV/4\) is at most \(\exp(CV-\beta tV/24)\). Outside these two events the chord inequality gives (40) on taking a sufficiently small. This uses no independence between U and W.

**Postprocessing by spatial flow.** If \(\phi_\tau\) is the §2 spatial flow, then
\[
       S_{\rm sp}(\phi_\tau U)\ge e^{-C_1\tau} S_{\rm sp}(U).
\]
Indeed the gradient of a single plaquette with respect to one edge has norm at most \(|1-U_p|\), since multiplication and inversion act by isometries and the tangent projection kills the radial vector at \(U_p\). Sum squares using bounded incidence to get \(\|\nabla S_{\rm sp}\|^2\le C_1 S_{\rm sp}\), and integrate the energy derivative. Even a data-dependent stopping time with \(C_1\tau\le(\log\beta)/4\) therefore leaves the output and target with affinity at most \(\exp(-c_2 V\log\beta)\). Test whether the postprocessed action is at most \(V/\sqrt\beta\). For the output this would require \(S_{\rm sp}(U)\le V\beta^{-1/4}\), of the asserted small order by (39). For the target the complementary probability is at most \(\exp(CV-V\sqrt\beta/6)\) by (24). Sum the two square roots by Cauchy–Schwarz. This last conclusion concerns detecting the result of the flow, without requiring Lipschitz inversion of the whole flow. It leaves open long postprocessing, corrections of macroscopic size, and genuinely interacting spatial proposals outside (38).

