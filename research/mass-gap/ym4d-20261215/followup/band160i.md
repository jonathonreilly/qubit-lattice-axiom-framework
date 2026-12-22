# MG160i. Small gauges in a band under a surface entropy budget

22 December 2026 UTC. OpenAI Codex. Working argument using [SQ160i (6)](pressure160i.md), [AR160i (1)](area160i.md) and [PA160i](pinned160i.md). We will apply this to both ordinary and rare-event conditionings. The powers are chosen for a strict saving, without optimizing.

## 1. Goals

Write $m\ge\beta^{49/100}$, $\beta\to\infty$. Fix a four-dimensional band inside a cube of side $O(m)$ and a surrounding region containing its $c m$ neighborhood, $c>0$ fixed. Suppose the law on this larger region has density at most $\exp(Cm^3)$ against the ordinary stationary infinite-volume Wilson SU(2) law obtained as a limit of periodic even cubes. Only the finite restriction is compared. Then on the band there is a gauge with link chords $a_e=|1-U_e|$ in that gauge such that
$$
                         E\sum a_e^4\le C' m^4\beta^{-1.48}.         \tag{1}
$$
The constants may depend on the geometry and the density constant. The comparison will be used in the middle of the two conditioned configurations of AR §3. We need the power of $\beta$ **in addition** to the order of the band volume.

Here is a second assertion, entirely deterministic. On a rectangle of aspect at most three in the notation of PA, with given boundary links of chords $a_e$ and unscaled cell action $H$ for a particular filling, there exists a gauge fixed on the boundary for which
$$
        \sum_{\rm tile}|1-U_e^{g}|^4
            \le C\log^C(2+t)\left(1+H+\sum_\partial a_e^3\right).    \tag{2}
$$
The sum on the right uses tangential boundary links. The additive one will be used only on exceptional tiles. No bound on a tree path product is needed.

## 2. A covering and averaging argument

We give details of the assembly used in both statements. On a four-dimensional grid, call a vertex a center at scale $l=1,2,4,\ldots,B$ if all coordinates are multiples of $l$, with $B$ dyadic. For a rectangle use clipped patches, keeping centers inside the rectangle, in coordinates from its lowest corner. In that case take $B$ comparable to the shortest side divided by 100, with small bounded rectangles handled directly for (2). For (1) use full patches meeting the required neighborhood. At each center test the closed patch of maximum radius $8l$. For (1) pass if some gauge has fourth power sum of chords at most one. For (2) pass if the sum of the face energies on the patch and the cubed prescribed chords on its portion of the true boundary is at most
$$
                      \epsilon_t=c_0(1+\log(2+t))^{-K} .
$$
Here $K$ is a sufficiently large absolute constant, then $c_0$ small. A single face or link is in a bounded number of patches per scale. In particular this family for (2) has at most $C\epsilon_t^{-1}(H+\sum_\partial a_e^3)$ failures per scale.

On each passing clipped patch in (2) choose a local frame which equals one at all vertices on the true boundary and has link-chord fourth norm at most $(1+\log(2+t))^{-K'}$ times a small constant, for any fixed required $K'$ by choosing $K$ first large enough. Here is a verification. Begin with the free gauge of PA §2. Patch aspect is bounded (each length between $8l$ and $16l$), so its log fourth norm and curl second norm are $O(\sqrt{\epsilon_t})$. Its transition to the required frame on the true faces has third gradient norm $\le C(\epsilon_t^{1/3}+\sqrt{\epsilon_t})$ by the free trace bound. If those faces are nonempty they form a connected union of full patch faces, at most one in each direction. Extend the transition by the averaging proof of [RC118 (5)](rare118.md), now from just this union. At distance $h$ from it there are at least $c h^3$ contributing vertices in the radius-$2h$ patch, with constants for bounded aspect. For $h$ small compared with $l$ each contributing face piece enlarged to radius $5h$ is a rectangle of side lengths comparable to $h$, and any two such pieces meet at a ridge of comparable area. For larger $h$ take the entire union. Thus the first-norm Poincaré and normalization arguments are unchanged. Depth layers lie in a bounded number of coordinate planes, so the overlap count $C h^3$ at fixed depth and the logarithm in the fourth power there suffice. The extended transition gives the asserted local frame. For a patch meeting the boundary use this choice even if its smaller support misses the boundary.

Take all passing patches. Permit also all unit patches without a test, using the identity frame if the test fails. Give each a nonnegative weight equal to $l$ up to distance $2l$ and decreasing linearly to zero at $3l$. At every point some weight is positive. For each vertex let $L$ be the largest passing or allowed scale with center within $2l$. The number of vertices in the band (or rectangle) with $L=l<B$ is bounded by $C l^4$ times the number of failures at scale $2l$, since an available center within $2(2l)$ always exists there.

Use every center at the top scale that passes. At any smaller scale keep a passing (or allowed unit) center exactly when some vertex within distance $2l$ has no passing center within $2l'$ at **any** strictly larger scale $l'$. For a vertex realizing $L=l$ its witness at $l$ is kept, and the maximum weight is at least $L$. Each kept center below the top lies within $6l$ of a failed center at scale $2l$. Thus the total number kept is bounded by a constant times the top count plus the sum of failure counts. Also
$$
                         \sum_x L(x)^{-4}
            \le C(\text{top count}+\text{sum of failures}) .         \tag{3}
$$
For (1) one need use only vertices of the band and their neighbors as witnesses and centers up to distance $10B$ from the band. For (2) at most a constant number of top centers are needed.

Write $w_j(x)$ for the retained weights, $W_x=\max_j w_j(x)\ge L(x)$, $g_j(x)$ the local unit quaternion frames in the convention $|g_j(x)-U_{xy}g_j(y)|=a_{j,e}$. Let $\xi_j$ be independent uniform quaternions in the **solid** unit four-ball. For (1) use the normalized direction of
$$
                   V_x=\sum_j w_j(x) g_j(x)\xi_j .
$$
For (2), with $d_x$ the distance to the true boundary, use the normalized direction of
$$
         V_x=\sum_j g_j(x)\big(w_j(x)+\min(w_j(x),d_x)\xi_j\big).
$$
This preserves the boundary exactly. Put $J_0=1+\log(2+B)$. The sum of weights is $\le C J_0 W_x$ and there are at most $C J_0$ terms. For (1), conditional on all but a maximum weight draw the density of $V_x/W_x$ is bounded by an absolute constant. For (2) the bound is $C J_0^4$ if $d_x\ge c W_x/J_0$ with fixed $c>0$.

In the remaining case of (2), $|V_x|\ge W_x/2$ deterministically for sufficiently small $c$ and sufficiently accurate local frames. At $d_x=0$ this holds by construction. Otherwise the random terms cost at most $C J_0 d_x$ and the deterministic terms with scale $\le d_x$ together cost $O(d_x)$ by the geometric series. Every larger contributing patch contains a common nearest boundary vertex and all frames there equal one. Between any two such patches the frame ratio has fourth gradient norm bounded by the sum of their small chord norms, by the edge equations. Their intersection is a rectangle of bounded aspect with sides comparable to the smaller radius, containing both the vertex and that boundary point, by the spare margin between radii $3l$ and $8l$. The oscillation bound of BG §2 hence puts all these frames within $1/10$ of each other at the vertex by choice of $K'$. Unit exceptions have already been counted among scales $\le d_x$. Taking a component along the maximum weight frame proves the bound.

For either construction the difference $|V_x-U_{xy}V_y|/W_x$ is at most
$$
         u_e=C J_0/L(x)+C\sum_{j:w_j(x)>0} a_{j,e}
$$
by bounded first differences of the weights and the boundary cutoff. Patches used on either end exist on both. For unit directions the chord is at most $\min(2,2u_e W_x/|V_x|)$. Zero averages are null events or excluded above. Integrating its fourth power gives at most $C J_0^C u_e^4$ by the density bound near zero and $u_e\ge c/B$. In fact $\int_{u_e}^1 r^{-1}dr$ is the borderline integral for $u_e<1$. Hölder in the patch sum, (3), and the bounded fourth power sum on each retained patch now give a frame with
$$
          \sum_e a_e^4\le C J_0^C
                       (\text{top count}+\text{sum of failures}).    \tag{4}
$$
This proves (2). For (1) one may take a measurable minimizer of the total fourth power sum, by compactness as in PA §3.

## 3. Paying for failures under the changed law

For (1) take $B$ dyadic in $[\beta^{0.38}/2,\beta^{0.38}]$. For each scale color centers by their coordinate residues in units of $l$ modulo 32, using a bounded number of colors. For a fixed color the tests are in separate cells of step $32l$, with space on all sides. Denote a failed test by $E_j$. Under the stationary reference $P$,
$$
             P(\text{all } E_j,\ j\in S)
                    \le \exp(-c_1\beta^{0.992}|S|)                   \tag{5}
$$
for every finite subset of that color and scale at sufficiently large $\beta$.

Indeed the site chessboard proof of [TL114i §2](tilt114i.md) on the cell grid bounds this probability by the fully marked probability on a $64l$ comparison cube raised to $|S|/16$, times $\exp(CJ|S|)$, $J=\log\beta$. To spell out the sizes, use even multiples of the cell step with a dyadic number of cells on each axis. The mark is reflection invariant about the cell center, as inversion of a link preserves chord length and the gauge minimization is equivariant. Repeated site Cauchy gives the product of homogeneous moments to reciprocal cell count, as in TL, first adding a positive constant to the mark and then removing it. The fully marked log partition per site is bounded above by that at two cells per side, by the alternating slab trace inequality of [TP158i §3](tile158i.md) with no blank. The unmarked log pressure per site differs from the comparison pressure by $O(J/(64l)^4)$ by SQ (1) and [AX158i (4)–(5)](extend158i.md). For a stationary infinite-volume reference one can take a periodic limit along powers of two so every fixed dyadic cell step divides the sizes eventually. Boundaries of event sets need no continuity assertion since the finite-dimensional Wilson marginals converge against bounded Borel tests on a fixed interior box along this limit. Indeed integrating any such test against the finite conditional density gives a continuous function of the enclosing pins by uniform continuity of the density. Use this choice of reference throughout. Alternatively the doubling and deletion argument of TL gives the same comparison.

On the comparison cube a single failed event already requires the exceptional set of SQ (6) with $d=1/100$. On its complement the ordered powers in SQ §4 remove the background on the free patch with fourth norm $o(1)$, and all signs are removable. This proves (5), since $1-3d/4>0.992$.

For $n_l$ tests in the band neighborhood of a given color, let $N_l$ count failures and set $v=c_1\beta^{0.992}/2$. Expand the product of $1+(e^v-1)1_{E_j}$ using (5). Then $\log E_P e^{v N_l}\le n_l e^{-v}$. Under the changed law $Q$, Jensen and the density hypothesis imply
$$
                  E_Q N_l\le (C m^3+n_l e^{-v})/v .
$$
Summing over scales and colors, (4) gives
$$
 E_Q\sum a_e^4\le C(1+\log\beta)^C
             \left(m^4/B^4+m^3\beta^{-0.992}+m^4 e^{-v}\right).
$$
With $m\ge\beta^{0.49}$ the strict power margin absorbs the log powers, proving (1).
