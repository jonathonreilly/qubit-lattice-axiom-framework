# RL307. Successive rungs in an open Wilson ladder

31 December 2026 UTC. Working argument given [QS306 (3)](score306.md), [DB305 §§3–5](dense305.md), [TA305 §§1–3](arms305.md) and their inputs, in particular the joint rectangle upper [PR176i (1)](perimeter176i.md). [Exact finite tests](critic307.py). Same lineage, no independent check, empirical input or formal verification.

## 1. The full sum

Use stationary pure isotropic four-dimensional Wilson SU(2), probability Haar and $\beta(1-\operatorname{Tr} U_p/2)$ once per face. The row kernel $P$ uses both spatial halves, integrated temporal links and the actual Perron transform. Retain temporal links in Gibbs calculations. Set $L=\lfloor\beta^{1/5}\rfloor$, $d=64L$ for sufficiently large $\beta$. On the target row take two straight parallel rails of $n\ge1$ edges one step apart and the $n+1$ single rungs between them. Require periodic spatial side $s\ge 200L+2n$.

Let $X$ be the whole row $M\ge d$ steps earlier. For **every** real row unit $v(X)$ disclose just the two rails, then all rungs, recording the changes $\Delta_j$ in the conditional prediction of $v$ as each rung is added. The order of the rungs may depend on previous answers and independent randomness. Then
$$
 \boxed{\quad
 E\sum_{j=0}^n|\Delta_j|^2\le C(n\beta^{-3/5}+n^2/\beta).
 \quad}                                                        \tag{1}
$$
This includes any $P^u f/\|P^u f\|_2$ with $u\ge0$ integral and positive norm. It tends to zero for $n=o(\sqrt\beta)$, including at $M/m\to A>0$, $\beta\asymp\log m$, $s\ge2M$ with $m$ the inverse spacing. No assertion is made at a worst pinned prefix, for a winding ladder, for interleaved source questions or for extra target readings.

Write $B$ for all ladder links. Orthogonality gives the left side as the squared norm of $E[v\mid B]-E[v\mid\text{rails}]$. The latter prediction on the forest is constant by gauge symmetry at the target vertices independently of $X$. It therefore suffices by duality and contraction to bound $\|P^d F(B)\|_2^2$ by the right side for every centered ladder unit $F$.

## 2. Coordinates and force

Thierry Lévy, [The master field on the plane, Proposition 4.2, (81) and proof of Proposition 5.11, pp. 52–53, 63–64](https://arxiv.org/pdf/1112.2452#page=53), changes tree generators to face lassos by triangular products starting at dual leaves. A shortest-path dual tree bounds the multiplicities by counting crossed dual edges. Here choose the dual star with every face joined directly to the exterior across its lower edge. Every lasso is a single tree generator. This transfers the coordinate choice only. Independence of planar Yang–Mills face holonomies is unavailable.

Orient rails to the right and rungs down. Take the upper rail and **all** rungs as tree, regardless of disclosure order. Write $G_x$ for its product from the upper left to vertex $x$. For face $b=0,\ldots,n-1$ take its lower edge $e_b:x_b\to y_b$. Then
$$
 Q_b=G_{x_b}U_{e_b}G_{y_b}^{-1}=q_b+u_b,\qquad Z_b=\sqrt\beta\,u_b
$$
uses the rooted plaquette in quaternion coordinates with $u_b$ imaginary. Denote the oriented face by $f_b$, starting downward at the upper left corner of that face, and its signed boundary by $J_b=\partial^* f_b$. Put $C_{ab}=\langle J_b,\Delta^{-1}J_a\rangle$ using the infinite lattice edge Laplacian. Since the lower-edge submatrix is the identity and $\Delta\le16I$, $C\ge I/16$.

Take as exterior $\mathcal E$ every link except those internal to the union of radius-$8L$ spacetime cubes about the upper left face corners. Conditional on this exterior the tree values are independent Haar and independent of all $Q_b$ by the gauge argument of DB305 §2. Put the target at time zero. In the next bounds use the unnormalized measure with weight $w=g(X_{-d})h(X_d)$ for arbitrary nonnegative row units. All fixed moment estimates for each local chart still apply by TA305 §3. In particular $\|1-Q_b\|_p\le C_p/\sqrt\beta$. The long prefix acts by conjugation and does not change this norm.

For face $a$ use $h_a=\chi_L\Delta^{-1}J_a$ with the translated QS306 cutoff. Use its exact tree variation $D_{ai}$ for an imaginary unit basis vector $i$. In detail take the **local** root at the upper left of face $a$, paths ordered longitudinally then transversely, then along the other axes. Prepend to every path the upper rail from the common root to that local root. At link $e$ with tail $x$ the left generator is $h_a(e)\operatorname{Ad}_{G_x^{-1}}i/\sqrt\beta$ with these extended paths. On the ladder this is precisely the original tree after canceling backtracks. The field has zero Haar divergence. Off the upper rail the extra prefix cannot hit the differentiated link, so the local tree proof applies. On the upper rail the reduced path to the tail omits that link. Pointwise $D_{ai}S$ is the corresponding rotated linear combination of the three local-root forces, with the same rotation as $Z_a$. Thus QS306 (3) gives
$$
                 \|D_{ai} S-Z_a^i\|_2\le C_0\beta^{-3/10}.           \tag{2}
$$
Only the force is rotated in this invocation. No small-error bound on a path of length $n$ is assumed.

## 3. Correcting all later rotations

Write $\alpha=h_a(G_{x_b})+h_a(e_b)$ and $\gamma=h_a(G_{y_b})$ for signed sums on the tree paths and the edge. Then $|\alpha|+|\gamma|\le C_0$ by inverse-cube summability along a line. The shared prefix cancels in $c_{ab}=\alpha-\gamma=\langle J_b,h_a\rangle$. Hence
$$
 \sum_b |c_{ab}-C_{ab}|^2\le C_0 L^{-5}.
$$
Indeed the difference vanishes through distance $L-O(1)$ and is $O((1+|a-b|)^{-3})$ beyond by the potential bound. By inserting variations along the tree as in DB305 (6),
$$
 D_{ai} Z_b=c_{ab}q_b i+(\alpha+\gamma)i\times u_b .
$$
The sum $\alpha+\gamma$ need not decay. Omitting it would remove a real color rotation.

For each $b$ add a variation $V_b$ on $e_b$ alone, left generator $\operatorname{Ad}_{G_{x_b}^{-1}}r_b/\sqrt\beta$ with
$$
 r_b=(q_b I+[\,\cdot\,\times u_b])^{-1}(C_{ab} i-D_{ai} Z_b)
$$
on $q_b\ge1/2$, smoothly switching to zero before $1/4$. Then $L_{ai}=D_{ai}+\sum_b V_b$ has $L_{ai} Z_b=C_{ab}i$ on the common positive chart. Uniformly
$$
 \|r_b\|_4\le C_0(|C_{ab}-c_{ab}|+\beta^{-1/2}),\qquad
 |\operatorname{div}V_b|\le C_0/\sqrt\beta .
$$
The inverse and its first derivatives are bounded on the support. The six-face scaled link force has bounded fourth norm by TA305. Thus $T_b=V_b S-\operatorname{div}V_b$ has second norm at most $C_0(|C_{ab}-c_{ab}|+\beta^{-1/2})$.

No two lower edges share a plaquette. Given every other spacetime link the lower edges have independent one-link Gibbs laws. Each $T_b$ depends only on its own remaining edge and is centered by integration by parts. The weight is fixed under this conditioning. Before applying any chart cutoff, add the squared norms and use (2) to obtain
$$
 \sum_{a,i} E[w|L_{ai} S-\operatorname{div}L_{ai}-Z_a^i|^2]
  \le C_0 n(\beta^{-3/5}+L^{-5}+n/\beta).                          \tag{3}
$$

## 4. Passing to the true prediction

It suffices to take $n\le\sqrt\beta$ by orthogonality. Use the product cutoff $\chi=\prod_b\eta(q_b)$ of DB305 §5 and let $\rho$ be the conditional subdensity of $Z$ with multiplier $\chi^2$ given $\mathcal E$. The bare lower edges are private coordinates, so this is smooth inside the positive charts and vanishes near their boundaries. For $\phi$ the centered Gaussian with covariance $\Sigma=C\otimes I_3$, DB305 (8) bounds the expected integral of $|\Sigma\nabla\log(\rho/\phi)|^2\rho$ under $w$ by twice (3) plus $8\sum_{a,i} E[w|L_{ai}\chi|^2]$. The derivatives cost $O(n/\sqrt\beta)$ each and are supported where some $q_b\le3/4$, of weighted mass $O_N(n\beta^{-N})$ at every fixed $N$. This absorbs the derivative cost and the cut mass.

By the Gaussian variance argument of DB305 §5 and $\Sigma^{-1}\le16I$, the weighted squared Hellinger cost to the Gaussian is bounded by the right side of (1). Map back using the positive real part with fixed fallback off chart and add independent Haar tree links. Restore the omitted mass by domination. At $w=1$ convexity compares the stationary ladder law to this same reference. Triangle and $Ew\le1$ give TA305 (1) with this order of cost. Its two-arm argument, using the independent opposite continuations given the central full row, yields the desired bound on $\|P^d F(B)\|_2^2$. In particular there is no concentration price on the original source square.

## 5. Tests and decision

For odd $n$ take sign links and let the label be the product of alternating face signs starting with face zero. It contains every rung exactly once. Give the positive label any mass $0<p<1$ and use the uniform law in each class. Refresh the label with retention $e^{-E/m}$ per step and resample uniformly in its class. This is positive semidefinite and reversible. Until the last rung the label is independent of the disclosed values. The normalized centered source label after any wait therefore assigns exactly $e^{-2EM/m}$ to the last increment, even as $p\downarrow0$. This has a fixed physical deficit at fixed $E>0$, none for $E=2\pi m/s$ as $s/m\to\infty$, and an extra invariant at $E=0$. All violate (1) at $n=o(\sqrt\beta)$ and fixed physical lag. These comparisons lack the Wilson Gibbs factors.

**Decision.** Remove the open isolated ladder in this length range from the unresolved charge. The shared top-prefix rotations cost $n^2/\beta$ by this proof. Seek cancellation via transport along both rails and then test the addition of a pinned endpoint connection. Full physical loss, GA30.5, interacting total identification and unselected vacuum simplicity remain open.
