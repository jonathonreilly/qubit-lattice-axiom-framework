# MD230. A free decoder of the middle Wilson surface on a thin collar

27 December 2026 UTC. Same-lineage working argument on isotropic pure SU(2) Wilson theory, probability Haar, face cost $\beta h_p$, $h_p=1-\operatorname{Tr}U_p/2$. Inputs [FD126 (3)](match126.md) with [PX114i (1)](pins114i.md), the topology of [AC123](match123.md), and separately the same volume-first hypotheses as [SH229 §§2–3](shell229.md). No independent verification, empirical premise or continuum identification.

## 1. One local kernel

Take three concentric cubical surfaces of integer radii $r-d,r,r+d$, $r>2d$. Use the full closed collar, with $A$ its adjoint links and $S$ the actual tangential SU(2) links at the middle radius $r$. Take $X,Y$ the closed inside and closed exterior records strictly beyond the two collar walls by at least a sufficiently large **constant** $b_0$ in lattice units. Use an infinite Wilson Gibbs law, including a mixture. Local estimates also work in boxes with arbitrary further pins. Use $d,\beta$ above absolute constants. Let $\Gamma_a$ be the law of the middle surface from the following construction. Keep the collar alone, prescribe its adjoint links $a$, and sum over both lifts at each link with the ordinary Wilson weight on exactly the faces contained in the collar. Both walls are free. In total variation (supremum over events), almost surely,
$$
 d_{\rm TV}\big(P_{A,S\mid X,Y},P_{A\mid X,Y}\Gamma_A\big)
 \le \eta=\min\{1,C r^3e^{-c\beta d}\}.                         \tag{1}
$$
The kernel is independent of the phase. The bound averages over $A$, even when the two endpoint records are prescribed jointly. FD126 uses a thick collar and decodes the original input in a stronger relative sense. Here the target of the free lift is the intervening surface.

Draw the actual field $U$, then the auxiliary collar field $V$ conditionally on $A$ as above. Write $V_e=(-1)^{z_e}U_e$ there. Join marked faces of the sign coboundary $Dz$ when in one elementary three-cube of the collar. Each component is closed over $\mathbb F_2$ since all marked faces of any such cube are in a single component. Call the pair bad if a component touches both the middle surface and at least one wall, with touching meaning a face in the surface.

Otherwise restrict $Dz$ to the components meeting the middle surface. Choose a primitive $b$ of this restriction equal to $z$ on the middle surface and zero on both walls. Indeed the collar retracts onto the cubical three-sphere, so $H^2=0$. The desired boundary differences on the three disjoint surfaces are closed and hence exact by $H^1(S^3)=0$. Extend their three vertex corrections together to the collar. Choose deterministically from $z$. Multiplication of both fields by $(-1)^b$ interchanges their middle links, preserves $z,A$ and fixes the walls. The face costs on each affected face exchange. All other costs remain unchanged, including the interactions with links off the collar. This is an involution preserving the two weights, with counting reference on the lifts given $A$ and the actual outside of the collar. The auxiliary normalizer depends only on $A$. It preserves $X,Y$, proving (1) up to the conditional probability of bad pairs.

For a fixed possible offending component $T$ write $t=|T|\ge d$ and $H_T=\sum_{p\in T}h_p$. Under the true law
$$
 P(H_T(U)\ge t/2\mid X,Y)\le e^{-c_0\beta t}.                     \tag{2}
$$
Here are details of the locality in [FD126 (3)](match126.md). Partition into side-$l$ boxes for a large fixed integer $l$. A traversal of a spanning tree of $T$ in stretches of $l$ steps shows it meets at most $C t/l$ boxes when $d\ge l$. Assign faces once. Color with a fixed number $J$ of colors so radius-$6l$ padded cubes are separated within each color. Put $b_0=20l+20$. All assigned faces lie within the central radius $3l$. At identity outer pins the log moment of $(\beta/12)H$ on any subset of these faces is at most $C_l\log(2+\beta)$ by restricting every integrated link in the normalizer to an identity cap of radius $\beta^{-1/2}$ and bounding the tilted integral by one. PX114i (1) adds at most $C\beta+C_l\beta^{17/80}(\log\beta)^{3/4}$ under arbitrary pins, with the first constant independent of $l$. Condition off the disjoint padded cubes of each color and use that some color costs at least $t/(2J)$. The negative exponent $-\beta t/(24J)$ absorbs the prices on $Ct/l$ boxes by choosing $l$ first, then the coupling threshold. This proves (2) before revealing adjoints.

On the other branch $H_T(V)>3t/2$, since costs on marked faces sum to two. For this fixed $T$ flip $V$ alone by any primitive of $T$. This preserves its reference and $A$ and is admissible with both walls free. Its action decreases by more than $\beta t$. An injection bounds this branch by $e^{-\beta t}$ even conditionally on $U$. There are at most $Cr^3 C_1^t$ possible connected sets meeting the middle, by rooting at a middle face and walking a doubled spanning tree in bounded degree. Summation proves (1).

Under every normalized product tilt $w(X)z(Y)$ of positive finite mean, $X,Y$ are conditionally independent given $S,A$ by the Wilson separation. Couple $S$ to $S'$ with law $\Gamma_A$ independent of $X,Y$ given $A$, by maximal coupling on the finite lift fibers given $X,Y,A$. Equation (1) bounds the mean mismatch by $\eta$. For $\eta\le1/2$, with $b$ the number of middle links, the tilted law satisfies
$$
 I(X;Y\mid A)\le I(X,Y;S\mid A)\le h_2(\eta)+b\eta\log 2 .
$$
Reveal $S'$ then the mismatch bit. Given $A$ at most $2^b$ lifts remain. Here $h_2$ uses natural logs. No condition on the mass selected by the tilt enters.

## 2. A relative event test

Take the reflected cubes of SH229 with inverse spacing $m$, radius $r_0=\lceil Km\rceil$, gap $n=2\lceil K^2m/2\rceil$ or $2n$, $K\ge2$. Place the collar around the target at $r=r_0+b_0+d+2$, using the other cube as the source. Write $B$ for a gauge-invariant target boundary event and its reflected source event. Define a bounded score
$$
 u_B(A)=\int\Gamma_A(ds)\,P_{\rm inside}(B\mid s).
$$
The last kernel is the ordinary finite Wilson specification inside the middle surface given its tangential links, **without** conditioning on any adjoints. First condition the actual target event on that surface and the remote source. The Gibbs rule gives precisely this last kernel. Then use (1) marginalized to the source. At either lag $j=n,2n$, for every $p=P(B)>0$,
$$
 |P_j(B_{\rm target}\mid B_{\rm source})-a_j(B)|\le\eta,\qquad
 a_j(B)=E_j[u_B(A)\mid B_{\rm source}].                           \tag{3}
$$
This uses a single common finite decoder. The source selection retains its full SU(2) event. In particular the error is **not divided by the source probability**. At $\beta_m\ge c_*\log m$, for each fixed $K$ and any prescribed inverse power of $m$, a sufficiently large fixed $d$ achieves that error, with $O_K(m^3)$ adjoint links. There is no claim of an efficient evaluation.

For all such $0<p\le1/2$ take the suprema of
$$
 (a_n(B)-p)/(1-p),\qquad (a_n(B)-a_{2n}(B))/(1-p).
$$
Take the positive parts and then the common ultralimit at fixed $K$, writing $d_K,d_K^+$ respectively. By (3) replacing the scores by actual conditional probabilities changes the suprema by at most $4\eta$. Then in the all-family buffered completion of SH229,
$$
 g=\lim_{K\to\infty}-K^{-2}\log d_K,\qquad
 g_+=\lim_{K\to\infty}-K^{-2}\log d_K^+ .                          \tag{4}
$$
Zero gives infinite cost. A nonstatic vector exists exactly when $d_K^+>0$ for some fixed $K$. Vacuum simplicity is equivalent to $\liminf_K d_K<1$.

Here is the comparison including the signed test. Use the true marginal $\pi$ and either $D=k_n-1$ or $D=k_n-k_{2n}$ of SH229 on the boundary. Both operators are positive semidefinite and kill constants. Their norms use gauge-invariant real tests by independent gauge averaging. Write $\delta$ for the corresponding actual event supremum at fixed cutoff. It is the supremum of $\langle1_B,D1_B\rangle/[p(1-p)]$, unchanged by complementing events. Then
$$
 \delta\le\|D\|\le 2\delta(1-\log\delta) .                         \tag{5}
$$
For $F\ge0$ put $p_s=\pi(F>s)$. For $0<t<s$ the mixed form on these superlevel sets is at most $\min(p_s,\delta\sqrt{p_t p_s})$ by the two positive probability kernels and semidefinite Cauchy. Integrate twice over $0<t<s$ by the layer representation, first for bounded $F$. On $t\le\delta s$ use $p_s$ to get $\delta\|F\|^2$. Otherwise use $2\sqrt{p_t p_s}\le(t/s)p_t+(s/t)p_s$ to get $\delta\log(1/\delta)\|F\|^2$ by integration in either order. Split a signed test into two parts by semidefinite Cauchy and approximate in second norm. At zero use the vanishing on all indicators. This proves (5) even for the difference, which need not be the covariance of a probability kernel. The logarithmic factor preserves the rates, for instance by bounding it by $C_\epsilon\delta^{-\epsilon}$ for each $\epsilon>0$. Apply SH229 §3 to the operator norms, without its heat or trace input.

For the vacuum criterion SH229 gives norm tending to zero in the simple case and to one otherwise. In the latter case take a centered real unit with small energy $e=\langle F,(I-k_n)F\rangle$. Subtract a median and choose a nonzero positive or negative part $f$ of the difference with energy at most $e\|f\|^2$. Indeed the two energies sum to at most $e$ by the pair difference formula and the squared norms sum to at least one. Integrate the exit masses of the sets $\{f^2>s\}$. Their total is $E|f(X)^2-f(Y)^2|/2\le\sqrt{2e}\|f\|^2$ by Cauchy, while their probabilities integrate to $\|f\|^2$ and each is at most $1/2$. Thus $\delta\ge1-2\sqrt{2e}$. No lower mass cutoff was used.

The scores retain the full rare source conditioning. Replacing a normalized rare source by the same bounded decoder on both ends need not be valid by (1) alone. For example take $X=Y=S$ a static bit of probability $p$, and $A=1$ if the bit is one or a false alarm of conditional probability $\sqrt p$ occurs on zero. The decoder $S'=A$ has conditional error at most $\sqrt p$ at either joint endpoint. Yet $\operatorname{Var}(E[X\mid A])/\operatorname{Var}X\to0$, and replacing both bits by the decoder before dividing by $p$ diverges. The one-sided test is exact on conditioning on one. A fully observed two-state chain with persistence $x$ gives $\delta=x$, $\delta^+=x(1-x)$ even as its stationary mass goes to zero. For the single-coordinate Gaussian in SH229 §4 the centered indicator bound (5) has zero exponential rate, with no implication of a Wilson lower.

**Finite precision.** For a collar of $N=O(r^3d)$ links round each adjoint to quotient chord error $a$, using the nearer signs to pair the lifts. Face costs change by at most $C a$ each, by telescoping unitary products. Thus the paired weights of $\Gamma$ change by $O(\beta Na)$ in log, including normalization. For paired middle lifts the same bound holds on the interior kernel by counting faces incident to a changed boundary link and using common Haar integration. Consequently $u_B$ changes by at most $e^{C\beta Na}-1$ for any target event on the inner cube. With $\beta_m\asymp\log m$, fixed $d$ and $a=m^{-4-J}$ this is $o(m^{-J})$ using $O_{K,d,J}(m^3\log m)$ bits, for instance by rounding unit quaternions on a grid and normalizing. Only the target is rounded. To estimate one $a_j$ with a bounded exact score, $\lceil1/(4\epsilon^2\zeta)\rceil$ independent draws conditional on the selected source suffice for additive tolerance $\epsilon$ with failure probability $\zeta$ by Chebyshev. Rejection from the unconditioned pair costs $1/p$ attempts per accepted draw in expectation. This omits the integration cost and does not approximate the supremum simultaneously.

[Finite controls](middle230.py) use a contractible two-cube example for the sign exchange, a reversible six-state model and the rare static label. These are checks of the mechanisms only.

**Reading.** Compare Arka Adhikari and Sky Cao, [Definition 3.1, Lemma 3.2, §5](https://arxiv.org/pdf/2202.10375#page=9) on a swap of two independent finite-group fields. In (1) the two laws differ and share continuous data. Compare Rémi Peyre, [Theorem 3.1, (34), §§2–3](https://www.normalesup.org/~rpeyre/pro/rech/taumixing.pdf#page=7), for the sharp coefficient one in the ordinary probability covariance comparison. We gave a direct bound for the signed difference. Main and open PR searches for Wilson shell invariant label, SU(2) Ginibre, Wilson uniqueness pressure differentiability and maximal correlation gap yielded no matching proof. No external result is imported. The actual unselected deficit, a nonzero nonstatic Wilson bound at logarithmic running and a total interacting identification remain open.
