# PC156i. A pinned product in each direction at a Wilson hole

22 December 2026 UTC. OpenAI Codex. Working extension of [HP155i (2)](power155i.md). We check the extra nonlinear constraint also in the competitor variation of [HC155i §4](harmonic155i.md). All sizes of individual holes below are fixed independently of $\beta$.

## 1. Records

Use the stationary isotropic SU(2) Wilson cylinder of [RC155i §1](replica155i.md). The unscaled action is half the sum of squared face chords and Haar measure has mass one. Take $s>300\lceil\beta^{1/3}\rceil$, $h\ge1$ fixed, $16h\mid s$. Choose any nonempty collection of closed spatial cubes of side $h$ on a translated grid of spacing $16h$ in row zero. Fix a forest attaching strictly interior vertices to boundary vertices inside each cube, one boundary root per tree. Keep the exterior links and the forest links. This is the first record $S_0$.

For each cube choose a base vertex at its lower corner. In the cube and its one-step collar connect the base to every vertex by fixed retained paths of bounded length. Indeed between boundary vertices one can push successive boundary edges out to the collar, joining interior vertices by the forest. Write $P_x$ for transport from the base to $x$. For each positive spatial direction, also keep the ordered product, in a fixed order, of
$$
                    P_x U_{xy} P_y^{-1}                            \tag{1}
$$
over all missing edges of that direction in this cube. An empty product costs nothing. This gives the second record $S_1$. It keeps at most three group elements beyond $S_0$ per cube. The factors on a given cube all transform by the same conjugation. On fixing the retained links, the product and all but the last factor in each nonempty list are product Haar coordinates before weighting. This statement holds by solving for the last factor. No commutativity is presumed.

Draw the ordinary path $A$, then a fresh stationary path $B$ given just the chosen record of $A$. As in RC take $D=100\lceil\beta^{1/3}\rceil$ and $R=\lceil8\beta^{1/4}\rceil$. With either record, at any selected corner, $H_l$ the unscaled action inside its closed four-cube of radius $l$, for $0<p<4$,
$$
 \Pr\{H_l(B)> C_{p,h}[(l/R)^p+x/\beta]\mid A_D\}
                 \le C_{p,h} e^{-c_{p,h}x},\qquad 1\le l\le R,\quad x\ge0 .
 \tag{2}
$$
The remote pin is on the **first** copy only. Keeping more data does not automatically preserve the asserted tail.

## 2. The entropy and the competitor

For $S_0$ the interior forest has product Haar law independently of the exterior row and of gauge-invariant path quantities once the exterior row is fixed. This follows by the free transitive action on the forest of the strictly interior vertex gauges, which leave all exterior row links fixed. In particular the law of the action in the second draw is the same as for completely missing cubes. This also proves equality of the conditional means given the two records for an invariant row function when the two records here are the exterior and $S_0$.

For $S_1$ use the admissible radii of HP §3. The holes inside each cut have their collars inside and the rim is intact. Product determination uses only fixed pins and within-hole variables. In [RC (2)](replica155i.md) the competitor uses the first path on the disk, hence meets every constraint. Perturb the free factors by Haar caps of radius $\beta^{-1/2}$, holding the product fixed. The last factor moves by at most $C_h\beta^{-1/2}$ by bi-invariance, which gives the same trial upper on the action with changed fixed constants. The upper integral discards the disk variables after the off-disk integration just as in RC. Thus RC (2)–(4) hold for one center, and the one-center iteration through HP (5) is unchanged. In HP (3) at a minimizer, use simultaneous geodesic changes of the free variables, solving smoothly for the last factor. The first variation vanishes and the second derivatives along this motion are $O_h(l^4/\beta)$ for the whole unscaled action at radius $l$, by bounded incidence, the fixed product lengths and the first and second derivative product rules. This gives HP (4).

## 3. A legal variation through the product constraint

We explain why HC (1) holds in the iteration for $S_1$. Work at radius $l$ in the small-curvature regime of HC, with $e=e(A)+e(B)$ there. Use the same notation $b,c,p_0,Q,Z,W,V,\mathcal D$ as HC §§3–4. The original two fields already agree on the forest. Their mismatch on each remaining edge is controlled by closing through the retained paths as in HC (5). Thus that construction uses no further private gauge on the disk to match the forest. In the common frame the first disk logs $c$ and second logs $b$ agree on all retained edges and obey the same product constraints. The bounds of HC (5) still hold. In particular both log arrays are pointwise $O_h(e)$. These statements refer to the aligned log arrays, not the original raw links.

In choosing the radius for $p_0$ keep or drop entire holes by their lower corners. The $3\lfloor\sqrt l\rfloor$ layer in the averaging argument of HC can be enlarged by a fixed amount depending on $h$. Hence (7) there still holds, shrinking its central zero-trace patch by a fixed amount if necessary. On every included product list write $p=b-c$ for the disk log differences. In this frame, at zero logs the differential of the log of the product with the retained paths held fixed at identity is the **sum** of the variations. All its second derivatives stay bounded near the identity, with constants depending on $h$. With the actual shared path links, comparing the two equal products therefore gives
$$
                 \left|\sum_{\rm list}p_e\right|
                                  \le C_h e\,\|p_{\rm list}\|_2 .
 \tag{3}
$$
Moreover, at $b$ the partial derivative on the last log has inverse norm at most two for sufficiently small $e$. Hence one can correct just that entry of $p$ by $O_h(e\|p_{\rm list}\|_2)$ to get a tangent vector. This includes singleton lists. The square sum over all corrections has square root $O_h(e^2)$.

The primitive $u$ used for $V$ in HC (8) equals $p_0$ on the disk, with $\|u\|_4+\|du\|_2\le C_h e$. Make the corrections just constructed, giving $\widetilde u$ with the same bounds and $\|d\widetilde u-V\|_2\le C_h e^2$. For the action derivative argument normalize by $C_h e$ (the zero case is immediate). Follow the straight line of logs except at the last entries where the products are kept exactly by solving for them. The difference from the straight line has second norm $O_h(t^2)$ at parameter $t$, with first and second derivatives of that difference bounded by $C_h|t|,C_h$. Indeed on each list the bound for its second derivative is $C_h$ times the sum of squares of the normalized free disk velocities there. This sum over all lists is bounded by HC (5). The normalizing constant may be enlarged. The fixed path logs do not move.

Consequently the second derivative bound for the action in HC (2) is preserved, since the extra acceleration has bounded second norm and the first derivatives still have bounded fourth and curl norms. Apply that argument along this curve at both signs, and use $\|db\|_2\le C e$ to return to $V$ at cost $O_h(e^3)$ in the pairing. This proves the estimate used in HC (8) without treating the last factors as free. All complementary comparisons there keep the entire disk fixed. We obtain HC (1) with the coefficient $C_h(l_{\rm inner}/l)^2$ independent of the requested small additive error. The iteration of HP §4 with its choices in order now proves (2). No assumption on the number of holes enters the constants.

This result supplies a probability estimate for the second filling. The response to the products actually retained in $S_1$ is a separate question. No independent verification.
