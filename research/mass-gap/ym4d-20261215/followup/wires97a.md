# WM97a. How many prescribed Wilson links can carry the distant information?

19 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-tensor64. Same-family working argument, independent verification open. No framework premise. Uses [CB66](cubic66.md), [SI94](signed94.md), [DT96](detours96.md), [PC96](percolation96.md) and [TH96](threshold96.md) as argued inputs.

Take their ordinary isotropic pure SU(2) Wilson torus of even spatial side $s$, period $4d$, probability Haar and weight proportional to the exponential of $\beta$ times the sum of plaquette half traces. Write $V=s^3$, $S=V/d^3$, $J=\log(2\beta)$, $L=\lceil(\beta J)^{1/3}\rceil$, $\epsilon_*=\beta^{-1/3}J^{2/3}$, $\lambda=\sqrt\beta$. Take space first or $s\ge C\beta^{4/3}J^5$, then joint $\beta,d\to\infty$, $d^4\epsilon_*\to0$. Observe a prescribed subset of the next spatial row, transported to the starting frame by the time links as in PC96. Call this list $M$ and $R$ the two complete spatial rows at $\pm d$. Masks may be random independently of the fields, with flags given. Use natural logarithms.

1. For every $\delta>0$ there is a deterministic mesh using at most $C_\delta V/d$ links with
$$
   \liminf I(R;M)/S\ \ge\ c_*-\delta,\qquad c_*=9\pi^2/1024.       \tag{1}
$$
   For mesh spacing $r\to\infty$, $r^2=o(d)$ the cost is $O(V/r^2)$ and $I(R;M)/S\to c_*$. The same conclusions hold after adding starting readings $U_h=\sqrt h X_0+N$ with independent standard Gaussian noise in four real coordinates per link. At bounded $h$ they hold for $I(R;M\mid U_h)$ by PC96 (4).
2. Conversely assume also $d^8J^4\epsilon_*\le 1$, for instance $d=\beta^{a+o(1)}$ with $0<a<1/24$. Uniformly over all such preassigned masks of expected size $k$, and bounded $h\ge0$,
$$
             I(R;M,U_h)\ \le\ C k/d^2+o(S).                        \tag{2}
$$
   Thus on this smaller window the minimum number for any fixed fraction strictly between zero and one of the leading information has order $V/d$. This does not cover adaptive queries.

Randomizing the mesh by a uniform spatial translation and a permutation of axes preserves its information and makes all edge marginals equal. Independent bonds of the same marginal carry $o(S)$, by monotonicity and TH96 at any fixed probability strictly below the bond threshold. This rules out extrapolating that vanishing to arbitrary field-independent masks using even identical single-edge marginals. A uniformly random location of one mesh is one shared choice. A fresh choice for each edge changes the experiment.

## 1. A deterministic mesh and test space

Partition each complete open tile of CB66 along each axis into integer intervals of vertices of lengths in $[r,2r]$. A vertex maps to the triple of first vertices of its intervals. Call this map $\pi$. Observe every axial line inside the tile whose two transverse coordinates are first vertices. This costs at most $CV/r^2$ links. For an internal edge $e=(v,w)$ use the straight observed path from $\pi(v)$ to $\pi(w)$, possibly empty. Let $D$ take signed linear sums on these paths. PC96 §1 gives the joint law with $R$ of the same mask on raw row one, since $U_h$ is absent for this lower bound.

Fix $0<b<B_0<\infty$ and large $K$. Group consecutive intervals into lengths between $Kd$ and $3Kd$, possible eventually by accumulating until $Kd$ and merging a short final group. These products are cells. In all estimates $r^2\le d$. Use the transverse band $B$ of DT96, $b\le d\omega\le B_0$, including the three colours. In each tile impose zero trace on every edge running between cells, defining $E\subset B$. As in DT96 §1 the loss is $O_{B_0}(S/K)$ dimensions. Each test $f\in E$ is divergence free within each cell. It stays so under cellwise colour matrices of norm at most one. Denote the changed test by $f'$ and set it to zero on seams. Restrict $D$ to internal cell edges, with zero seam output.

Let $A$ denote those internal cell edges with a nonempty observed path. Uniformly in the colour matrices,
$$
     \|1_A f'\|^2\le C_{B_0}r^{-1}\|f\|^2,
     \qquad \|D^* f'\|\le C_{B_0}r\|f\| .                          \tag{3}
$$
Here and below edge norms count the positive orientations once. For any scalar sequence $u$ on an interval and any set $T$ of positions separated by at least $r$ in an interval of length at least $r$,
$$
  \sum_{j\in T}|u_j|^2\le C(r^{-1}\|u\|^2+\|u\|\|\nabla u\|).
$$
Compare each value with the mean square in an adjacent interval of length $r$ and sum the variation of $|u|^2$, with bounded overlap. This proves the first inequality by applying the row estimate to $f$ along the edge direction, since first differences on $B$ cost $O(B_0/d)$ in norm. Each nonempty path has length at most $2r$, and each wire edge occurs in at most $4r^2$ paths. Cauchy gives the second inequality.

## 2. The error of the wire current

Put $g=(D^*-I)f'$, a transverse flow on the tiles. Indeed pairing $D^* f'$ with a gradient pairs $f'$ with the gradient of the pulled-back vertex function. Let $\mathcal L$ be DT96's component edge Laplacian, diagonal in the open product sine and cosine basis, with eigenvalues $2\cosh\omega-2$. We claim
$$
  \langle g,\mathcal L^{-1}g\rangle\le C_{B_0} r^3\|f\|^2,\qquad
  \langle g,\mathcal L^{-1/2}g\rangle\le C_{B_0} r^2\|f\|^2.          \tag{4}
$$

Join each vertex to its representative by a coordinate path, using the same increasing axis order for all vertices and the same connector at every occurrence of a vertex. On each edge, adding these connectors with opposite endpoint signs to the observed path and subtracting the original edge makes a closed walk. For an edge outside $A$, the two connector paths differ by one coordinate step and commuting it through at most $6r$ other steps. The resulting face strip has width one in the original edge direction. For an edge in $A$, include the long representative step. The loop fills by commuting coordinate runs in a box of side $O(r)$, with at most $Cr^2$ faces. There are a bounded number of runs, so multiplicity on any face of a walk is bounded. In this face matrix $W$ every column has absolute sum at most $Cr^2$. For ordinary edges the width-one strip fixes the original edge-direction coordinate and leaves $O(r^2)$ transverse choices. For edges in $A$ their edge-direction coordinate is an interval endpoint, with only boundedly many such endpoints nearby. All steps are inside their cell. The connectors cancel against $f'$.

Thus $g=\operatorname{curl}^* W^*f'$ and Cauchy by columns gives
$$
  \|W^* f'\|^2 \le Cr^2\big(r\|f'\|^2+r^2\|1_Af'\|^2\big)
                      \le C_{B_0}r^3\|f\|^2 .
$$
The open curl in the product basis has norm at most the square root of the corresponding eigenvalue on each mode by exterior multiplication. This proves the first inequality of (4), and the second on $\omega\le1/r$ by comparison.

For the rest take dyadic shells $t<\omega\le2t$, $t\ge1/r$. For a vector $u$ in the shell, restriction to wire edges has norm at most $C(t+1/r)\|u\|$. Use the one-dimensional sampling estimate first in one transverse direction and then in the other. Restriction in the first leaves the second frequency bound unchanged, as is seen by expanding in the second coordinate alone. Summation in the longitudinal direction is unrestricted. By duality and (3), the squared shell projection of $D^*f'$ is at most $C_{B_0}r^2t^2\|f\|^2$. The shell contribution of the difference to the second form is at most $C_{B_0}(r^2t+1/t)\|f\|^2$. The top frequency is bounded, so the geometric sums prove (4).

Under the CB66 Gaussian at fixed temporal roots $H$, only the transverse row matters against $g$. By TH96 (4) and the formula preceding it, the covariance is bounded by $C(\mathcal L^{-1/2}+d^{-1}\mathcal L^{-1})$ on that space. Consequently projecting the discrepancy $(D-I)a^1/\sqrt d$ on $E$, after any of the above cellwise matrices, costs at most
$$
                  C_{B_0}(r^2/d+r^3/d^2)                          \tag{5}
$$
in covariance operator norm. Here $a^1$ denotes the scaled spatial logs in the original large-tile tree gauge. The squared norm in true expectation costs (5) times $O_{B_0}(S)$, also for the maximum over $\exp(O(S))$ fixed choices, by the Gaussian entropy estimate of DT96 §4 and $D(P\Vert Q)=o(S)$. Replacing the repeated occurrences of each wire by independent copies would change this covariance.

## 3. Products, rotations and information

Work on the coarse lattice of representatives inside each cell, with an increasing-axis tree from its first corner. The observer multiplies the reported links on the tree and gauges every representative step using that tree. In the large-tile frame let $T_v$ be the tree product to $\pi(v)$, and $U_e$ the product along the reported path for $e$. The observer has
$$
      b_e=\lambda\operatorname{Im}(T_v U_e T_w^{-1})
$$
up to one colour rotation per cell. Put $b_e=0$ on seams. Empty paths give zero since $T_v=T_w$.

Write $\ell=3\lceil Kd\rceil$. In true fourth norm $\|T_v-1\|_4\le C\ell\sqrt L/\lambda$ and $\|U_e-1\|_4\le Cr\sqrt L/\lambda$ by DT96 §3. Also
$\|T_v-T_w\|_4\le Cr(\ell+\sqrt L)/\lambda\le C r\sqrt L/\lambda$.
To see this, the coordinate tree loop with the representative step fills with $O(r\ell)$ elementary faces by sliding this step. Each face chord costs $C/\lambda$ in fourth norm by DT96. Include the chord of $U_e$. With $z_v=\lambda\operatorname{Im} T_v$, the identity
$$
 T_vU_eT_w^{-1}-1=(T_v-T_w)T_w^{-1}+T_v(U_e-1)T_w^{-1}
$$
and the one-path expansion give, on $A$,
$$
 \|b_e-(Da^1)_e-z_v+z_w\|_2
        \le C(r\ell+r^2)L/\lambda .
$$
Indeed the scaled linearization of $U_e$ alone costs $Cr^2L/\lambda$ by summing products of two log lengths. The potential cancels separately on each cell. By (3) the squared norm of the projected remainder after division by $\sqrt d$ is bounded in expectation by
$$
    \frac{C_{B_0}}{rd}\,\frac{V}{r}\,(r\ell L/\lambda)^2
                         \le C_{B_0,K} S d^4\epsilon_* =o(S).
$$
This estimate also holds for all the cellwise colour choices simultaneously, by the deterministic Cauchy bound.

Send the correction rotations to operator accuracy $K^{-2}$ at cost $C S\log(2K)/K^3$ nats as in DT96 §4. The error acting on $a^1$ costs $C_{B_0}S/K^2+o(S)$ in expected squared projected norm in units of $\sqrt d$, by DT96 (4), with the maximum over the vertices of the entrywise matrix boxes as there. For the error acting on $(D-I)a^1$ the same vertex argument uses (5). The number of choices is at most $2^{9}$ per cell. Thus the reconstructed $\Pi_E a^1/\sqrt d$ has mean squared error at most
$$
       C_{B_0}S(K^{-2}+r^2/d+r^3/d^2)+o(S).
$$
The leading constant is independent of $K$. The unknown rotations were charged as a message and were not included in $M$.

Apply PC96 (2) with its auxiliary normal of variance $0<\xi\le1$. Its use of the first root rotation costs an additional $o(S)$ by the mixed faces, and $I(H;R,M)=o(S)$ by the raw-row comparison there. The conditional information of the noisy test uses the same band, losing at most $C_{b,B_0}(\xi+K^{-1})S+o(S)$ by PC96 §2. Consequently the lower bound for $I(R;M)/S$ is the band integral of PC96 at zero less
$$
 C_{b,B_0}(\xi+K^{-1})+C\log(2K)/K^3+
 C_{B_0}\xi^{-1}(K^{-2}+r^2/d+r^3/d^2)+o(1).
$$
Choose the band, then a small fixed $\xi$, large fixed $K$, and finally $r=\lfloor c\sqrt d\rfloor$ with a sufficiently small fixed $c>0$ for (1). For $r^2=o(d)$ the limiting lower reaches $c_*$ by the same choices. The upper with or without $U_h$ is PC96 (3) by including the full incident step. Every choice uses one field history and the same mask on the whole band.

## 4. A noisy observation bound for arbitrary masks

We now prove (2). Condition on a deterministic mask of size $k$ first. We can average an independent uniform spatial translate of the entire mask, disclosed to the observer, **without changing** the answer, by translation invariance. For every fixed edge the probability of being sampled is at most $k/V$. This averaging is used on one-coordinate costs and traces only.

Put $D_0=\lceil d^2 J\rceil$. Split every complete tile into rectangular cells of sides between $D_0$ and $2D_0$, possible under the extra hypothesis. Let $M_0$ denote the selected links internal to these cells. Adding all remaining selections at the end costs
$$
      C k J (D_0^{-1}+L/s)\le C k/d^2 .
$$
Indeed average the number of omitted positions and use TH96 §1's six-staple bound, with the other readings and $R$ present.

For the internal list, add independent ambient normal noises of covariance $\eta I_4/\beta$ on each reported quaternion, $\eta=d^{-2}$. Write $M_0'$ for the result. The information lost given $U_h$ is at most $Ck\eta$. To prove this, normalize each noisy vector to unit length, discarding its length. The resulting channel is independent right multiplication at each reported link by a random unit quaternion $q$ with conjugation-invariant law, $E|q-1|^2\le C\eta/\beta$, by orthogonal invariance and the elementary bound on normalization relative to a unit input. The information loss for this less informative list is bounded by the increase of conditional entropy given $(U_h,R)$ since entropy given $U_h$ also increases, by concavity and Haar invariance. The increase given $(U_h,R)$ equals the mean divergence of the rotated conditional distribution to its mixture. It is at most the mean divergence to the original conditional distribution.

Lift that last comparison to the whole Wilson history. With the temporal transports fixed, right rotations on transported links are right rotations on the underlying row by conjugates, leaving $(U_h,R)$ fixed. They preserve product Haar, also as transformations on the whole history, since only these underlying spatial links move. The divergence for a fixed rotation list is the expected decrease of the Wilson log weight. Averaged over independent rotations, each affected plaquette half trace is multiplied by $(E\operatorname{Re}q)^p$ with $1\le p\le4$, by independence, conjugation invariance and multilinearity, including inverses. The absolute value of the signed change averaged over rotations is at most $C\eta/\beta$ for each fixed original configuration. There are at most $6k$ affected faces. This proves the loss bound by data processing. The argument requires no conditional independence of the input links.

## 5. Removing gradients without giving the true frame to the observer

In each cell of the time-one tile chart write $a=a^1$ on its internal edges. Use the graph gradient $(\nabla z)_{vw}=z_w-z_v$ and the mean-zero potential
$$
 z=(\nabla^*\nabla)^+\nabla^*a+\zeta,\qquad u=a-\nabla z .
$$
In each cell and colour independently, $\zeta$ is an auxiliary centered normal of covariance $(\nabla^*\nabla)^+$ independent of the clean fields. Thus $u$ is the orthogonal projection onto the cell cycles plus **independent white noise on the gradient subspace**, since $\nabla(\nabla^*\nabla)^+\nabla^*$ is precisely the complementary orthogonal projection. This noise is kept hidden. It avoids a small conditional eigenvalue when restricting the resulting field to an arbitrary subset. The estimates below are on the true field with these auxiliary draws.
$$
 \sup_v\|z_v\|_4\le C D_0\sqrt L ,\qquad
 \sup_e\|(\nabla z)_e\|_4\le C\log(2D_0)\sqrt L .                \tag{6}
$$
Here the inverse with superscript $+$ kills constants.

For detail, reflect the box evenly in each endpoint half-step, periodically with doubled side lengths. Extend a component on parallel edges oddly in its own axis, zero across the reflection wall, and evenly in the others. The extended divergence agrees with the even extension. On the doubled torus the inverse on mean-zero data is the integral of the heat operator. The first and second differences of its convolution kernel have first norms at most $C(1+t)^{-1/2}, C(1+t)^{-1}$ respectively through $t=D_0^2$. Indeed in one dimension periodize the line heat kernel with Fourier multiplier $e^{-4t\sin^2(p/2)}$. For its first difference $b$ at $t\ge1$, Parseval gives $\|b\|_2^2\le Ct^{-3/2}$ and $\sum n^2|b_n|^2\le Ct^{-1/2}$ by differentiating the multiplier including $e^{ip}-1$. Cauchy with weights $1+n^2/t$ gives $\|b\|_1\le Ct^{-1/2}$. Use the trivial bound two at smaller times, products across axes and convolution of two half times for second differences. After $D_0^2$ the first norms for order $m=1,2$ are at most $C D_0^{-m}e^{-ct/D_0^2}$ by summing the absolute Fourier multipliers, since the nonzero index $j$ costs at most $C(|j|/D_0)^m e^{-ct |j|^2/D_0^2}$. Integration gives the indicated row-sum bounds, and DT96 §3 gives the deterministic-input part of (6). For the added Gaussian the potential has standard deviation at most $C D_0$ by the first nonzero box eigenvalue, and its edge gradient has standard deviation at most one by the projection formula. This suffices in fourth norm.

Bring the transported row into its large-tile gauge by a vertex rotation in the starting frame, as in TH96 §1. Apply also the cell gauges $\exp(z_v/\lambda)$ and transform the starting row by the same gauges. Denote the resulting rows by $Y^g,X^g$. The transformation may use unobserved fields. A **fresh** independent Haar gauge on all starting vertices restores the exact joint observation law, jointly with $R$, by gauge invariance. Rotating the noises too preserves their conditional law. Thus the information of the noisy experiment is bounded above by that before this fresh scrambling. In the latter experiment adding the starting readings to $M'_0$ in its transformed frame costs at most
$$
 \tfrac h2 E\sum_e |X^g_e-1|^2
       \le C h V (D_0^2 L/\beta+1/L+L/s)=o(S).
$$
Compare with normals centered at the flat field as in TH96 (3). The internal tile estimate uses (6), the mixed plaquette chord and the original tile bound, also across cell boundaries. Use the diameter on tile seams and the fringe. The smaller window in (2) suffices for this error.

For an internal edge the scaled ambient error satisfies
$$
 E\,|\lambda(Y^g_e-1)-u_e|^2
                 \le C D_0^2\log^2(2D_0)\,L^2/\beta,              \tag{7}
$$
identifying $u_e$ with an imaginary quaternion. Indeed write the product as $e^{z_v/\lambda} e^{a_e/\lambda} e^{-z_w/\lambda}$. In the part with the middle factor replaced by one, subtract the first order difference. The remaining scaled norm is bounded by $C(|z_v|+|z_w|)|z_v-z_w|/\lambda$, by integrating the exponential derivative from $z_w$ to $z_v$ and using the bounded second derivative of the quaternion exponential. The part with the middle difference costs $C(|a_e|+|z_v|+|z_w|)|a_e|/\lambda$ after subtraction. Use fourth norms and (6). Estimating the two gauge factors separately to second order would cost another power of the cell length.

## 6. Cost per edge

In the comparison experiment on $Q$ observe $u_e$ plus ambient normal noise of covariance $\eta I_4$ on the selected internal edges. Use the actual marginal law of the roots $H$ and the same mask. Under the true law observe $\lambda(Y^g_e-1)$ with the same noise. On the joint coordinates including $R$ and $H$ the divergence to the comparison is at most
$$
  o(S)+C k\eta^{-1} D_0^2\log^2(2D_0)\epsilon_*
                \le o(S)+C k/d^2
$$
by CB66 (2), (7) and the Gaussian shift formula. By the AC66 (3) input of SI94 the root charge $I(R;H)$ is $o(S)$.

Use the clean comparison coordinates for $R$ as in SI94 §1, retaining tree and unused variables, so the comparison conditioning uses the full linear pins. On the true law the chart and its inverse hold off null sets. At fixed roots the conditional covariance of the transverse row given $R$ is at least $c I$ by TH96 §2. Its reduction from the marginal covariance, denoted by $A_1\ge0$, has trace at most $C V/d^2$ by the shell sum of TH96 (4). Per tile one sums $C e^{-cd\omega}(\omega^{-1}+d^{-1}\omega^{-2})$ with frequencies comparable to $|j|/L$ and bounded multiplicities. The observation before adding ambient noise is $T a^1-B_1\nabla\zeta$, where $T=B_1 P_0$, $P_0$ projects onto the direct sum of the cell cycles, a subspace of tile transverse flows, and $B_1$ restricts to selected internal coordinates. Write $w_\eta$ for Gaussian information with ambient noise of covariance $\eta I_4$ on each selection, and $w_0$ for information before that noise. Both keep the independent hidden gradient. For $w_0$ consider just the imaginary coordinates. The covariance given $R$ dominates
$$
     c T T^*+B_1(I-P_0)B_1^*\ \ge\ \min(c,1) I
$$
on the retained imaginary coordinates, where $I-P_0$ is understood on the internal edge space. The covariance reduction is $T A_1 T^*$ since $\zeta$ is independent and not observed. Thus data processing, the determinant formula and $\log(1+x)\le x$ give
$$
       w_\eta\le w_0\le C\operatorname{Tr}\big[T A_1 T^*\big].              \tag{8}
$$

Average over the initial uniform translation of the mask. Positivity, $E B_1^*B_1\le (k/V)I$ on internal edges and $P_0^2=P_0$ give $E w_\eta\le C k/d^2$. Keep $\eta>0$ for the finite shift divergence in (7) and §6. As in TH96 §3, the centered conditional Gaussian log likelihood ratio for the noisy comparison has log moment at $1/2$ at most $C w_\eta$. This follows by summing $-\tfrac12\log(1-\rho^2/4)$ over the canonical correlations $\rho$. The true conditional information is bounded by the true expectation of that log ratio plus the joint divergence, by dropping both marginal divergences. The entropy inequality bounds this expectation by $Cw_\eta$ plus twice the divergence. Average and include the earlier costs to obtain (2). The estimates are linear in mask size, so field-independent mixtures follow. In particular the auxiliary $\zeta$ is integrated out before this likelihood comparison. Revealing it would invalidate the covariance lower in (8).

**A bound on the entire joint window.** If only $d^4\epsilon_*\to0$ is given, take $D_0=\lceil\epsilon_*^{-1/4}\rceil$ and $\eta=J\epsilon_*^{1/4}$ in §§4–6. Then
$$
 I(R;M,U_h)\le C k(d^{-2}+J\epsilon_*^{1/4})+o(S).                 \tag{9}
$$
Indeed $D_0=o(L)$, $\eta=o(1)$ and the seam, noise and nonlinear displacement prices per selected link are bounded respectively by $CJ/D_0+CJL/s$, $C\eta$ and $C D_0^2\log^2(2D_0)\epsilon_*/\eta$. All are $O(J\epsilon_*^{1/4})$. The starting-reading cost stays $o(S)$ since $d^3D_0^2L/\beta=O(d^3\epsilon_*^{3/2}/J)=o(1)$ and $d^3(1/L+L/s)=o(1)$. The Gaussian trace still costs $Ck/d^2$. Under the stronger hypothesis of (2), $J\epsilon_*^{1/4}\le d^{-2}$, recovering its order.

## 7. Interpretation and limits

The comparison uses the actual norm-one transfer $P=T_{\rm Wilson}/\|T_{\rm Wilson}\|$ with both spatial half weights. The conditional Gaussian law retains the temporal tile roots and the seam, normalization and root costs of the named earlier inputs. In particular the full-information upper uses $I(R;X_0,A)=I(R;X_0)+O(S/d)$ for the actual incident step $A$ by the IC94 and CB66 pressure estimate. No independent replicas of the Wilson field enter the proof. The shared path occurrences and the same root rotations are essential.

For a proposed pressure upper by sparse observations, this is an obstruction at the indicated scales. A positive fraction already fits on a fraction of order $1/d$ of row edges. Even there an upper on the observed part would still need an upper on the omitted conditional information. An error $o(S)$ allows polynomial late signals. The estimates cannot be taken to arbitrarily late periods at each fixed coupling. The contribution $O(Vd\epsilon_*)$ alone loses the needed scale. The next test is whether a fixed-coupling counterpart to (2) has a coefficient tending to zero per prescribed link, and whether the remaining conditional information for one such mesh admits a simultaneous time estimate. Success would need to control both terms on that same law.

For each fixed $\delta$, (1) only needs the wires internal to the proof's cells of side lengths between $Kd$ and $3Kd$. Delete all intercell links after fixing $K$ for the desired accuracy. The reconstructed vectors and upper cost are unchanged. Every connected observed component can therefore have diameter $O_\delta(d)$, with no spanning component after taking space first. Uniformly translating and permuting axes still matches the single-link probabilities of an independent mask carrying $o(S)$. Global percolation is unnecessary in this class of masks.

For comparison the nonzero Bose modes of energies $2\pi|j|/s$ at period $4d$ give at least a positive constant times $S$ in log heat by counting $0<|j|\le s/(8\pi d)$ after space first. Such a massless scale is compatible with a $V/d^3$ bound. One extra independent two-state factor of energy $s^{-2}$ adds at most $\log 2$ to log heat, leaves every Wilson-list information unchanged when the reading ignores the factor, and has unit limiting norm ratio after every wait at each fixed time increment. Neither observation comparison supplies GA30's physical logarithmic-period bound or the zero-energy exclusion. The positive physical exponent, all-wait contraction on the full matched orthogonal complement, nontrivial matching, totality and vacuum remain open.

## 8. Source checks and finite replay

Reused [reading-openai.md](reading-openai.md), [GA30](activation30.md) and the branch handoff at 2b4985f. Inspected the following passages of the OpenAI preprints directly in the authors' [source repository at d8a83e95](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints), without relying on mirrors. These connections suggested the comparison of placements. No spectral-point, arithmetic or prime-counting claim is imported.

* [Euclidean geometry, intro.tex 12–100](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L12-L100) distinguishes a shared label from separate binary wires through the mean width formula. [curvature.tex 95–162](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L95-L162) fixes both center displacements in one realization before increasing the power. Here all duplicated paths share the actual edge. The error calculation takes their adjoint sum before squaring.
* [Arithmetic tensor geometry, 432–479](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L432-L479) counts crossing labels once in the flattened identity blocks. [2085–2117](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2085-L2117) repeats probes to limit distance loss simultaneously. A rank bound for these wires misses both the covariance of repeats and the conditional denominator in (8).
* [Adelic comparison, 368–505](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L368-L505) charges local savings to the common height, with trace multipliers chosen across embeddings. [Simultaneous comparison, 682–725](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L682-L725) starts from a common sequence of fields, and [957–995](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L957-L995) iterates the two off-diagonal estimates with the same scale. Here the common cost is instead an explicitly evaluated real-law divergence and each matrix choice is paid before the limit.
* [Dedekind zeta application, 5813–5858](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L5813-L5858) counts the cost of choosing activation positions. [6069–6138](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6069-L6138) chooses the clause after lowering and facet before lowering, retaining a common original sector. In (1)–(2) the prescribed positions and whole mask translation are independent of the data. Choosing a mesh after seeing the field is outside (2).

Targeted searches on main and open PRs for Wilson sparse-grid transverse sampling returned no matching result. A literature query for lattice Wilson sparse transverse reconstruction returned action reviews. Polyanskiy and Wu's [information percolation](https://arxiv.org/abs/1806.04195) addresses channel comparison with erasure. Our difference at equal marginals uses correlated placements and the actual resolved field. No priority inference.

[Exact replay](wires97a.py), [output](WIRES97A.txt). Run with Python 3, assertions enabled, no dependencies. Enumerate oriented cell plaquettes to test the adjoint and divergence, deliberately remove a step, compare a square-plus-pendant incidence inverse to a hand cycle projection over the rationals, test all nonempty restrictions and compute the independent sign multipliers. A shared sign gives one on four links instead of $81/256$. These tests do not check the thermodynamic estimates or constitute independent review.
