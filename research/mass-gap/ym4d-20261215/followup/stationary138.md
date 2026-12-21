# ST138. A strict loss for two stationary Wilson records and the action needed to connect rows

21 December 2026 UTC. Working argument on the supplied model, same family, independent verification open. The loss is exponentially small in spatial volume. Matching obstructions concern uniform bounds on classical action and on the pointwise stationary density at short lag.

## 1. Statement

Use the four-dimensional isotropic Wilson SU(2) action, probability Haar and the finite spatial torus of [FB137](band137.md). Write $S(X)=\sum_p |1-X_p|^2/2$ for the spatial action without coupling on a row. Here $|1-U|^2/2=1-\operatorname{ReTr}(U)/2$ in unit quaternions. For $\beta\ge1$, side $s\ge16$ and $V=s^3$ set
$$
 H=\lfloor\min(\beta^{1/4},s/16)\rfloor,\qquad
 \delta=\exp(-C\beta V/H^3).
$$
For a sufficiently large absolute $C$, on the full centered invariant row space and hence on the neutral part,
$$
 \|P^{2H}\|\le1-\delta,\qquad
 \boxed{\quad r(u)\le (1-\delta)^{q/(2H)},\qquad q=u-2W+1\ge1.\quad}       \tag{1}
$$
Here $P$ is the stationary transfer and $r$ uses both actual FB137 records, including flags, pins and independent local coins. In particular the negative log of the lower bound on $1-r$ at $q\ge2H$ costs at most $C V\beta^{1/4}$ when $s\ge16\beta^{1/4}$. A direct cut with no preparation can cost order $\beta V$. The proof first localizes *squared eigenfunctions*, then connects every two allowed rows. Unbounded readings and hidden levels count.

## 2. What a slow level can see

Write $A(X)=e^{-\beta S(X)/2}$ and use temporal gauge before projecting. Let $D$ be product convolution on the $3V$ links by
$$
 d(U)=z^{-1}e^{-\beta |1-U|^2/2},\qquad z\asymp \beta^{-3/2}.
$$
The estimate follows by integrating a spherical cap and the Gaussian tail with radial volume of order $r^3$ near one. The operator $T=ADA$ commutes with spatial gauge projection $\Pi$. The physical transfer before Perron division is proportional to $T\Pi$. Integration of the time links gives exactly this projection at each step. The factor $z^{3V}$ cancels in the division. $D$ is positive semidefinite by the nonnegative tensor power series of $\exp(\beta x\cdot y)$ for unit quaternions. The continuous kernel of $T$ is strictly positive. Its positive unit Perron vector $\psi$ is invariant by uniqueness. Thus the two operators have the same top $\rho$, and
$$
             e^{-C_0V}\le\rho\le1.
$$
Indeed, test $T$ before projection on the normalized indicator that every link is in a ball of radius $\beta^{-1/2}$ about one. Every spatial and temporal face on that pair costs at most a constant including coupling. The single remaining ball volume per link cancels the power in $z$. The upper uses Markov contraction.

If $\phi$ is any invariant Haar-unit eigenfunction of $T$ with eigenvalue at least $\rho/2$, then for $E=\{S\le K V/\beta\}$,
$$
 \|1_{E^c}\phi\|_2\le 2e^{C_0 V-KV/2}\le 1/10                         \tag{2}
$$
for fixed large $K$. Apply the left multiplier $A$ last. This holds also for $\psi$. Bounding the kernel gives $\|\psi\|_\infty\le e^{C V\log(2\beta)}$. An ordinary tail bound for $\psi^2$ alone would leave rare states uncontrolled.

## 3. A simultaneous frame on a curved row

We prove the following geometric estimate. A row $X$ with $S(X)\le K V/H^4$ can be taken, up to gauge, to the identity row in $H$ time steps with all time links one and total unscaled action at most $C_K V/H^3$, including the two whole end rows.

Write $F(x)=\sum_{p\text{ based at }x}|1-X_p|^2$ for the three positive coordinate faces, and $F(B)=\sum_{x\in B}F(x)$. Use lattice sup balls. Take $R_x$ the largest integer $1\le r\le H$ with $r F(B_r(x))\le1$, and use 1 if none qualifies. It changes by at most one per unit of sup distance by ball inclusion. We have
$$
            \sum_x R_x^{-4}\le C(V/H^4+S(X)).                        \tag{3}
$$
For $R_x<H$ greedily select disjoint $B_{R_x+1}(x)$ in increasing radius, discarding intersecting balls. A selected center of radius $r=R_x+1$ has mass $>1/r$. Discarded centers assigned to it at radii in $[2^k r,2^{k+1}r)$ lie within $2^{k+2}r$, hence cost at most $C/(2^k r)$ altogether. Sum over $k$ including the selected center and use disjointness.

Take independent standard real four-dimensional Gaussians $\xi_z$. Let $w_x(z)$ be the nonnegative tent $(1-32\,d(x,z)/R_x)_+$ normalized in counting second norm. Put
$$
 G_x=\sum_z w_x(z)U_{xz}\xi_z,\qquad
 \sigma_{xy}^2=E|G_x-X_{xy}G_y|^2
$$
where $U_{xz}$ transports from $z$ to $x$ along the path below. Each $G_x$ is standard. The *same* sources occur at adjacent sites. We claim
$$
                  \sum_{e=xy}\sigma_e^4\le C(V/H^4+S(X)).             \tag{4}
$$

For $R_x$ below an absolute constant the trivial bound is paid by (3). Otherwise adjacent weight vectors differ in second norm by $C/R_x$, since each unnormalized difference is $O(1/R_x)$ on $O(R_x^3)$ sites and the norms are comparable to $R_x^{3/2}$. For the transport difference use the common weights $\min(w_x,w_y)$ and pay the residual in second norm. In a common coordinate lift, go from $x$ to $z$ through
$$
 x+\lfloor i(z-x)/R_x\rfloor,\qquad 0\le i\le R_x,
$$
rounding each coordinate down and taking coordinate steps in fixed order between consecutive points. The path from $y$ uses its own $R_y$. Extend the shorter list by its endpoint. Corresponding positions are at bounded distance because $|R_x-R_y|\le1$ and the displacements are at most $R_x/32+1$. Connect them in fixed coordinate order, initially by the edge $xy$ and finally by a trivial path. Each successive small loop costs in chord distance at most $C\sqrt{F(B_c(p_i))}$ around the first path position $p_i$, for an absolute integer $c$. Indeed commute coordinate steps by unit plaquettes then cancel inverses. All loop lengths are bounded and unitary transport preserves chord distance. Telescope the connectors.

For $i$ in a dyadic group $r\le 1+i<2r$ a specified position has squared weight mass at most $C/r^3$ since at most $C(R_x/r)^3$ roots round to it and each squared weight is at most $C/R_x^3$. This covers the initial and padded endpoint positions. Consequently, by the triangle inequality in second norm over the roots,
$$
 \sigma_e\le C/R_x+C\sum_{r\le 2R_x\ {\rm dyadic}}
             \big[F(B_{\min(C' r,\,R_x/4)}(x))/r\big]^{1/2}.          \tag{5}
$$
In fact each of the $O(r)$ positions costs at most the square root of $C/r^3$ times the indicated mass under the root average. The support restriction follows from the tent, taking $R_x$ sufficiently large. Independent Gaussian coefficients translate the squared transport errors into the same second norm up to an absolute factor.

Group the centers by $R\le R_x<2R$ dyadically. Every mass inside (5) is at most $1/R$ and uses only centers $y$ with $R/2\le R_y\le3R$. Write $F_R$ for their total mass. For fixed $r$, the sum over this group of the **fourth powers** of the corresponding square roots is at most $C r F_R/R$. Indeed replace one mass by $1/R$, sum the other with multiplicity $O(r^3)$ and divide by $r^2$. Minkowski in fourth norm and the geometric sum of $(r/R)^{1/4}$ bound the fourth power for the group by $C F_R$, apart from the first term paid by (3). The bands defining $F_R$ overlap a bounded number of times. This proves (4).

## 4. Varying the duration of each link

Rotate by the unit quaternions $g_x=G_x/|G_x|$ and write $Y_e=g_x^{-1}X_e g_y$. Let $a_x=\min(1,|G_x|)$, $d_e=|G_x-X_e G_y|$ and choose $a_e=a_x$ at the original positive tail of each edge. Set, at integer $0\le k\le H$,
$$
 b_e(k)=(1-k/(H a_e))_+^4,\qquad Y_e(k)=\exp(b_e(k)\log Y_e).
$$
Use any shortest quaternion logarithm and inverse links on reverse traversals. Almost surely all $a_e$ are positive. We have $|\log Y_e|\le C d_e/a_e$. The sum of squared increments of $b_e$ is at most $4/(H a_e)$ by monotonicity and the Lipschitz bound. The temporal cost is thus at most $C\sum_e d_e^2/(H a_e^3)$.

For a spatial face $p$ put $D_p=\sum_{e\subset p}d_e$, $a_*=\min_{x\in p}a_x$. Along each edge $|a_x-a_y|\le d_e$. Compare all four exponents with the common $b_*=(1-k/(H a_*))_+^4$. On $k\ge1$ the difference is bounded by $4D_p/a_e$ on $k<Ha_e$ and zero later. For the common exponent the chord of the product from one is at most
$$
 |1-Y_p|+C\sum_{e\subset p}|\log Y_e|^2
$$
by Taylor expansion in the common parameter from zero, using the value at one to eliminate the linear coefficient. The common product is exactly one after $Ha_*$. Thus the sum over $k=1,\ldots,H$ of squared face chords is at most
$$
            CH\left(|1-X_p|^2+\sum_{e\subset p}D_p^4/a_e^3\right).
$$
The initial face costs just $|1-X_p|^2$. The duration factor saves a power of the small Gaussian radius.

For any discrepancy $d_f$ and any $a_e$, Gaussian regression on $G_x$ at the tail of $e$ gives $E[d_f^j\mid G_x]\le C_j\sigma_f^j(1+|G_x|^j)$ for $j=2,4$. This follows by decomposing the joint Gaussian into its linear conditional mean and independent residual, both with covariance bounded by the original covariance. The inverse third moment of the radius is finite in dimension four. Its inverse fourth moment diverges. Taking expectations, the total action is at most
$$
 C\left(H S(X)+H\sum_e\sigma_e^4+H^{-1}\sum_e\sigma_e^2\right)
                     \le C_K V/H^3                                      \tag{6}
$$
by (4) and Cauchy. Some realization achieves the bound. Using one fixed duration without the factor $a_e$ would leave a divergent fourth inverse moment in this proof.

## 5. The normalized transition and the limits

Concatenate (6) for $X,Y\in E$ in opposite directions. We can choose the gauge representatives independently in the kernel of $T^{2H}\Pi$. Fix the first one. Integrate intermediate links in balls of radius $\beta^{-1/2}$ about this history and the final vertex rotations in such balls about the selected rotations. Perturbation costs at most twice the initial action plus $O(VH)$ after multiplying by $\beta$, by bounded incidence and the chord triangle inequality. The intermediate volume $(c\beta^{-3/2})^{3V(2H-1)}$ is paid by $z^{-6HV}$ up to $e^{O(VH)}$. The final rotations cost at most $O(V\log(2\beta))$ in negative log. Only one projection is required because $T$ commutes with $\Pi$. Since $\rho\le1$ and $H+\log(2\beta)\le C\beta/H^3$, the stationary kernel relative to $\pi=\psi^2\,dX$ obeys
$$
       p_{2H}(X,Y)=\frac{(T^{2H}\Pi)(X,Y)}
                         {\rho^{2H}\psi(X)\psi(Y)}
                 \ \ge\ \exp(-C\beta V/H^3),\qquad X,Y\in E.            \tag{7}
$$

Let $f=\phi/\psi$ be a centered unit stationary eigenfunction of eigenvalue $\lambda\ge1/2$. Then (2) gives
$$
 \tfrac12\int_{E^2}(f(X)-f(Y))^2\,d\pi(X)d\pi(Y)
 =\pi(E)\int_E f^2\,d\pi-\left(\int_E f\,d\pi\right)^2
 \ge (0.99)^2-10^{-4}.
$$
Apply (7) to this part of the Dirichlet form to bound $1-\lambda^{2H}$ below by $\delta$ after enlarging $C$. Smaller levels are automatic by positivity of the spectrum. Compactness gives the norm bound. Conditioning each disjoint strip on its nearest row gives the intervening $P^q$ between two centered invariant contractions as in [FB137 §4](band137.md). This proves (1) directly, with no additive error from reconstruction. In particular
$$
 \|P^u P^j f\|_2\le (1-\delta)^{u/(2H)}\|P^j f\|_2,\qquad j\ge0,
$$
on the indicated centered space even if the waited norm is tiny. This step uses no finite multiplicity or boundedness of the test functions.

The bound for the physical edge is $-m\log(1-\delta)/(2H)$. At fixed coupling it collapses on taking space first. At $s/m$ bounded below by a positive constant and $m,\beta\to\infty$ it also collapses, even when the FB137 widths fit and $u/m\to A>0$. There is no implication for another phase or for a nontrivial interacting matched completion. The stationary estimate is not the projected circle affinity of [RR137](records137.md). In actual observations one true strip pair with independent coins gives the product for a prescribed pair of readings. The supremum has no sampling bound here. For $k$ independent stationary copies the ordinary centered product transfer has the same norm, since its tensor spectrum has at least one excited factor. The pointwise lower in (7) instead multiplies on $E^k$ and its log cost grows by $k$. Conflating the two bounds loses information. Gaussian frame draws in (6) are auxiliary choices in a deterministic comparison and require shared sources throughout each row.

## 6. A cost that cannot be reduced by lengthening this bridge

Here $H$ is any positive integer. For $s\ge16H$ take constant links in the three directions
$$
       \exp(\mathbf i\theta),\quad\exp(\mathbf j\theta),\quad 1,
          \qquad \theta=2\arctan(1/(2H)).
$$
Then $S=2V\sin^4\theta\le 2V/H^4$, and every translated $H\times H$ square in directions one and two has chord from identity $2\sin^2(H\theta)\ge c_*>0$. Both identities follow by quaternion multiplication and $4/5\le H\theta\le1$. These rows belong to $E$ at $\beta=H^4$ if $K\ge2$.

In **any** history to a pure gauge, denote the vector of these $V$ loop chords on slice $t$ by $l_t$. Let $D_t$ be the unscaled sum of temporal face actions from $t$ to $t+1$. For arbitrary temporal links,
$$
       \|l_t\|_2^2\le C H^4 S(X_t),\qquad
       \|l_{t+1}-l_t\|_2^2\le C H^2 D_t.                              \tag{8}
$$
Telescope across each spatial area or temporal perimeter and apply Cauchy. Holonomies may be conjugated without changing chords. Each spatial face enters at most $H^2$ areas, each temporal face at most $2H$ perimeters. If $\|l_t\|_2$ halves within $H$ steps, telescoping the second estimate costs at least $cV/H^3$ in temporal action. Otherwise the first $H$ rows cost that much in spatial action, allowing the initial half weight. Thus the order in (6) is sharp for a worst-case absolute action bound, over all durations and gauges. This does **not** bound the loss from above. The Perron denominator can compensate large costs and the exceptional rows need not carry an excited state.

**The actual stationary density at short lag.** Set $\beta=H^4$, $s\ge16H$ and $t=\lfloor\eta H\rfloor$. There are absolute $\eta,c,C>0$ such that for all large $H$,
$$
             e^{-C VH}\ \le\ \inf_{E\times E}p_t\
                         \le\ e^{-c VH}.                              \tag{9}
$$
This also holds for the kernel averaged over the eight flat signs at one end. For the lower take $\lfloor t/2\rfloor$ in place of $H$ in (6) and hold the identity for the spare step if necessary. The action budget after multiplication by $\beta$ is $C_\eta V H$ and the rest of (7) applies.

For the upper first use the **absolute** kernel bound in the proof of (7) at $2H$, before dividing by $\psi(X)\psi(Y)$. For $X\in E$,
$$
 \psi(X)=\int\frac{(T^{2H}\Pi)(X,Z)}{\rho^{2H}}\psi(Z)\,dZ
 \ge e^{-C VH}\int_E\psi(Z)\,dZ\ge e^{-C' VH},
$$
using (2) and the supremum bound. These constants do not depend on $\eta$. Now take $X$ as above and $Y$ flat. No spatial estimate is needed. By the temporal part of (8), every trajectory between them pays at least $c V/(tH^2)$ in unscaled temporal action. Keep half this cost in the exponent, drop the spatial weights, and integrate the rest at coupling $\beta/2$. Each temporal factor pays $z_{\beta/2}/z_\beta=O(1)$ per link. Integrate $t-1$ steps by Markov normalization and bound the final step by $(C\beta^{3/2})^{3V}$. All choices of final gauge and flat signs obey the same bound, since the square loops are contractible. Including $\rho^{-t}$ and the two Perron denominators now gives
$$
       \log p_t(X,Y)\le -c\beta V/(tH^2)+C(tV+V\log(2\beta)+VH).
$$
Choose a sufficiently small fixed $\eta$, independently of the lower in (9). Both endpoints are strictly inside the action cutoff for $K>2$, so continuity also gives the upper on the essential infimum. This rules out a larger order of uniform minorization on this whole set at that lag. It gives no such obstruction at a physical period or for an integrated flow.

A reversible bit with stationary weights $(p,1-p)$ and transition $\lambda I+(1-\lambda)\Pi_{\rm const}$ has exact two-strip correlation $\lambda^q$ for whole strips and arbitrary $p>0$ below one. With $u/m\to A$, $W=o(m)$, $\lambda=1-1/m$ gives a positive limiting loss while $\lambda=1-1/m^2$ gives none, even for $p=2^{-m}$. Tensoring the latter with the former leaves returns of visible functions unchanged. Both behaviors pass a volume-exponentially weak estimate like (1). This falsifies any inference of a uniform gap from the scale of (1) alone.

**Next estimate.** Compare the *normalized* flow across the positive and negative parts of a slow eigenfunction. Seek a lower independent of volume at physical time by charging only the **excess** cost over the two stationary continuations, retaining the conditional normalizations. The all-row absolute action approach has the explicit barrier (8), and (9) also prices short-lag uniform minorization. Neither a uniform contraction nor vacuum uniqueness in a matched continuum follows.

## 7. Sources and tests

* Compare Afonso Bandeira, Amit Singer and Daniel Spielman [§3.1, Lemmas 3.1–3.3 and (3.1)](https://web.math.princeton.edu/~amits/publications/OdCheeger.pdf). Their partial synchronization rounds with a common threshold and charges a weighted edge difference. Their full normalization requires control of norm imbalance. We need a complete frame on every vertex, without a uniform scalar graph gap. The moving endpoint of (6) charges each edge only for its active duration. No connection spectral estimate is assumed.
* Continuing [the two distinct Alpöge readings](reading-alpoge.md), Levent Alpöge's [outline](https://alpo.ge/remark.pdf) p. 1 and p. 4 items 8–10, 12 and 14–15 separates multiplicity from the price of each stage. The caution in p. 3 footnote 4 applies. For the December project with an anonymous collaborator and Claude see [the distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's target report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). In the unofficial mirror [M40988 lines 12–30][phi] uses the fourth-power cutoff in an integrated profile. [M62381 lines 21–60][scale] pays for integer rounding with a strict exponent margin after the square-scale input. We use that elementary cutoff directly in §4. Its bounded slope and finite support suffice. The scale $H$ instead comes from spatial curvature and (8). These readings did not include a Lean replay or archive comparison.
* In OpenAI's [Adelic comparison, lines 14350–14404][bins], random binning charges squared conditional masses, followed by corrections of a vanishing fraction of labels. In (4) independence likewise prices squared coefficients, but changing labels on a rare set would require (2) on the *eigenstate*. The [Gaussian cut formula, lines 6991–7084][code] concerns ranks of abelian code tensors. It gives no such weighted estimate on an SU(2) transfer. No arithmetic claim is a premise.
* Main code and open PR searches for Wilson conductance, approximate tensorization, gauge interpolation and connection Laplacian supplied no additional input. The connection PR hit was the recovery index #10172. Compare [LP25 §2](lift25-phase.md) on Cheeger cuts and the thermal square law. [Finite controls](stationary138.py) exercise path geometry, schedules, the noncommuting example, rare labels and the normalization. They do not verify the general inequalities or a continuum limit.

[phi]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L12-L30
[scale]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L21-L60
[bins]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14350-L14404
[code]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7084
