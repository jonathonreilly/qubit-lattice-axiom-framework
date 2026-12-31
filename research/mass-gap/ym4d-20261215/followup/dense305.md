# DB305. All orientations in a growing Wilson box

31 December 2026 UTC. Working argument given the joint rectangle upper [PR176i (1)](perimeter176i.md), the free Green estimates of [W10](ward10.md) and [TA305 §§1–3](arms305.md). Compare [WH304 §§2–3](wilson304.md) and [UL304](uniform304.md). [Finite controls](dense305.py). A fresh same-family reading challenged the common root, correction of the derivative, exterior pins and square tilt. No independent or formal verification.

## 1. A bound for the full local channel

Use the stationary isotropic pure four-dimensional SU(2) Wilson law, notation, probability Haar, integrated time links, spatial halves and actual Perron normalization of TA305. Take $\beta$ sufficiently large, $R=\lfloor\beta^{1/6}\rfloor$, periodic spatial side $s\ge 100R$, and $d=32R$. On row zero take $K\ge1$ cubes of vertices of side $\ell$ steps, $1\le\ell\le\beta^{1/10}$, with cyclic maximum-coordinate distances at least $12R$ between lower corners. Let $B$ read **every spatial link** internal to these cubes. Plaquettes can share edges and all relative orientations are retained. Let $\mathcal E$ fix all links except those internal to the spacetime cubes of radius $4R$ about these corners. Put
$$
                    \delta=K(\ell^5\beta^{-1/2}+\ell^9\beta^{-1}).
$$
Then
$$
 \boxed{\quad
 E[g(X_{-d})h(X_d)H^2(\mathcal L(B\mid\mathcal E),\pi_B)]\le C\delta
       \quad (g,h\ge0,\ \|g\|_2=\|h\|_2=1).
 \quad}                                                           \tag{1}
$$
Consequently for all real centered raw units $F(B)$ and all row units $v$, TA305 gives
$$
 \boxed{\quad
 \|P^d F\|_2^2\le C\delta,\qquad
 H^2\big((\lambda_v)_{B,\mathcal E},\ \pi_B\otimes(\lambda_v)_{\mathcal E}\big)
                    \le C(\delta+D_d(v)).
 \quad}                                                           \tag{2}
$$
Here $\lambda_v$ has density $|v(X_0)|^2$ and $D_d(v)=\langle v,(I-P^d)v\rangle$. No lower bound on the original overlap or probability enters. In particular at $\beta\asymp\log m$, inverse spacing $m\to\infty$, $M/m\to A>0$, $s\ge2M$, (2) bounds the squared prediction at $M$ uniformly, and the squared projection on $P\ge e^{-E/m}$ by $C\delta e^{2Ed/m}$. For $K=1$ every $\ell=o(\beta^{1/10})$ works. For separated **traces only** TA305 has a better exponent.

## 2. All loops in one frame

All moment bounds $O_q$ below use the **unnormalized** measure $w\,d\Pr$, $w=g(X_{-d})h(X_d)$, including $w=1$. In any chart of radius $6R$, the chord of each coordinate rectangle of longer side $u$ has $q$-norm $O_q(\sqrt{u/\beta})$ by the alternating trace proof of TA305 §3. The present margins fit even after the PR176i thickening. No spatial symmetry of the end weights is needed.

Work first in one chart. Use coordinate-ordered tree paths from its center to $x$ with products $G_x$. For an edge $e:x\to y$ and a face $f$ based at $x$, use quaternions and put
$$
 Q_e=G_x U_eG_y^{-1},\qquad A'_e=\sqrt\beta\,\operatorname{Im} Q_e,\qquad
 W_f=\sqrt\beta\,\operatorname{Ad}_{G_x}\operatorname{Im} U_f .
$$
All paths to the small spatial cube stay inside it. Its $k\le C\ell^3$ nontree links are called chords. For each chord $a$ put $Z_a=A'_a$ and let $J_a$ be the signed edge vector of its rooted loop. Moving the extra step past each later run fills this loop by a signed face array $p_a$ with $\|p_a\|_1\le C\ell$, $\partial^*p_a=J_a$, where $\partial$ is the cubical exterior derivative. Use $\Delta=\partial^*\partial+\partial\partial^*$ on the infinite lattice. Define the $k$ by $k$ matrix
$$
                      C_{ab}=\langle J_b,\Delta^{-1}J_a\rangle.
$$
Its least eigenvalue is at least $1/16$ since the Laplacian multiplier is bounded by $16$ and the rows $J_a$ restricted to nontree edges are the identity. The Green quadratic form is finite in four dimensions.

Given the exterior, the tree links are independent Haar, independent of the rooted chords. Indeed gauge transformations at cube vertices with the root fixed act transitively and freely on tree values and leave the rooted chords unchanged. No fixed exterior link touches these vertices. This determines the conditional tree law by Haar invariance. One common reference for the raw links is obtained from a Gaussian of covariance $\Sigma=C\otimes I_3$ on $Z$ by using the positive real part of $Q_a$ when $|Z_a|<\sqrt\beta$, a fixed unit quaternion otherwise, and then adding the Haar tree.

Sorting an appended step uses a bounded number of rectangles, giving $|1-Q_e|=O_q(\sqrt{R/\beta})$ in the chart and $O_q(\sqrt{\ell/\beta})$ on the spatial cube. Also $W_f=O_q(1)$. Quaternion product expansion gives $W-\partial A'=O_q(R/\sqrt\beta)$ per face and $O_q(\ell/\sqrt\beta)$ inside the small cube. A tree edge has $A'=0$, so
$$
                   Z_a-\langle p_a,W\rangle=O_q(\ell^2/\sqrt\beta).   \tag{3}
$$

## 3. Force in the common frame

For a unit face $f$ of a filling, use the potentials and cutoff of WH304 §2,
$$
 h_f=\chi_R\partial^*\Delta^{-1} f,\qquad l_f=\chi_R\partial\Delta^{-1}f,
       \qquad b_f=f-\partial h_f-\partial^*l_f,
$$
centered at $f$. The cutoff is one through radius $R$ and zero past $2R$. Both potentials are bounded by $C(1+r)^{-3}$ at distance $r$ and have first norm $O(R)$. The annular remainder and its differences of order $j\le2$ are bounded by $C R^{-4-j}$ by W10's Green difference estimate and the cutoff product rule.

For imaginary basis vector $i$, let $D_i(h)$ vary each $U_e$ by left generator $h(e)\operatorname{Ad}_{G_x^{-1}}i/\sqrt\beta$. This field is divergence free for product Haar. If the path to the tail uses the link itself, it ends with its inverse and the variation becomes a fixed right rotation in that link. Otherwise it is a fixed left rotation there. For the full action $S$,
$$
                D_i(h_f)S-W_f^i=O_q(R^{-3/2}+R^{3/2}/\sqrt\beta).
                                                                    \tag{4}
$$
Here one common root is used even when $f$ is displaced. Moving a force insertion around one face costs $O_q(\sqrt{R/\beta})$ by the rooted link and face bounds and Hölder. The transported six-face cube identity gives $\partial W=O_q(\sqrt{R/\beta})$ per cube, using the same bounded transports and products of two unscaled face errors before multiplication by $\sqrt\beta$ as in [NR288 §2](return288.md). Pair these errors with the first norms of $h_f,l_f$. For $\langle b_f,W\rangle$, sum $W$ over any plane rectangle of side lengths $O(R)$ in the support box. Replacing it by $\partial A'$ costs $O_q(R^3/\sqrt\beta)$. The boundary sum differs from the scaled imaginary part of the boundary product by that same order, by summing products of two chord deviations over $O(R^2)$ pairs. The scaled boundary holonomy costs $O_q(\sqrt R)$. Two prefix summations by parts in the face plane cost the first norm of the mixed difference of $b_f$, at most $C R^{-2}$ summed over all planes. This proves (4) without changing the tree.

Set $h_a=\sum_f p_a(f)h_f$, $D_{ai}=D_i(h_a)$. By (3)–(4),
$$
                   D_{ai}S-Z_a^i=O_2(\ell\beta^{-1/4}).              \tag{5}
$$

## 4. Correct every derivative without a squared multiplicity loss

For any chord $b:x\to y$ write $\alpha=h_a(G_x)+h_a(b)$, $\gamma=h_a(G_y)$, using signed sums along paths. Then $|\alpha|+|\gamma|\le C\ell$ by summability of the inverse cube on each axial run. Also $\alpha-\gamma=C_{ab}$ since all chord paths lie in the uncut core of every filling face and $\partial^*$ commutes with the Green operator. At $Q_b=q_b+u_b$ with real and imaginary parts separated,
$$
 \sqrt\beta\,D_{ai}Q_b=\alpha i Q_b-\gamma Q_b i,\qquad
 D_{ai} Z_b=C_{ab} q_b i+(\alpha+\gamma)i\times u_b .                 \tag{6}
$$
The first identity follows by inserting on every tree prefix, including inverse steps. The second illustrates why varying an independent color at each face would change the matrix.

Correct (6) by a field $V_b$ varying only the bare link $b$, with left generator $\operatorname{Ad}_{G_x^{-1}}r_b/\sqrt\beta$. Take
$$
 r_b=(q_b I+[\,\cdot\,\times u_b])^{-1}
                  (C_{ab}i-D_{ai}Z_b)
$$
for $q_b\ge 1/2$, smoothly cutting it to zero before $q_b=1/4$. This inverse has bounded norm and derivatives there by its symmetric part. The correction acts on no other chord coordinate. Write $L_{ai}=D_{ai}+\sum_b V_b$. Thus $L_{ai} Z_b=C_{ab}i$ wherever all $q_b>1/2$.

In every fixed moment norm, $r_b=O_q(\ell^{3/2}/\sqrt\beta)$ and $|\operatorname{div} V_b|\le C\ell/\sqrt\beta$ since only the $b$ derivative occurs. Each ordinary scaled link force has bounded fourth norm by its six face moments. Hence $T_b=V_b S-\operatorname{div}V_b$ costs $O_2(\ell^{3/2}/\sqrt\beta)$. Two different $T_b,T_c$ are orthogonal under $w$ if no face contains both links. Indeed conditioning on the other links gives independent single-link Gibbs kernels and the two centered divergences each depend only on their own remaining link. The tree contains neither chord. This argument uses the original law **before** any coordinate cutoff. Face incidence is bounded, so
$$
 \sum_{a,i}E[w\,|L_{ai}S-\operatorname{div}L_{ai}-Z_a^i|^2]
   \le Ck(\ell^2\beta^{-1/2}+k\ell^3/\beta)
   \le C(\ell^5\beta^{-1/2}+\ell^9/\beta).                            \tag{7}
$$

## 5. Square roots of the actual conditional densities

Write $r=(a,i)$ for a joint index and $B_r=L_r S-\operatorname{div}L_r-Z_r$ in this paragraph. Use $\chi=\prod_b\eta(q_b)$ with smooth $0\le\eta\le1$, zero through $1/2$ and one from $3/4$. Write $E_*$ for expectation given $\mathcal E$, and $\rho\,dz$ for the conditional image of $\chi^2$ times the path probability under $Z$. This is a smooth compactly supported subdensity inside the positive chart, by changing the bare chord variables with tree and remaining links fixed. For each smooth test $\varphi$, integration by parts inside the chart gives
$$
 \int (\Sigma\nabla\varphi)_r\rho\,dz
        = E_*[(\chi^2(Z_r+B_r)-2\chi L_r\chi)\varphi(Z)].
$$
The root paths involved stay inside the radius-$4R$ interior. No derivative hits the exterior. Thus for the centered Gaussian density $\phi$ of covariance $\Sigma$,
$$
 \int \big|\Sigma\nabla\log(\rho/\phi)\big|^2\rho\,dz
       \le 2\sum_r E_*[\chi^2 B_r^2+4|L_r\chi|^2] .                   \tag{8}
$$
Indeed on the positive density set use conditional Cauchy on each fiber of $Z$ with factors $\chi$ and $\chi B_r-2 L_r\chi$. There is no lower bound on a fiber mass. The omitted mass $E[w(1-\chi^2)]$ is $O_N(k(\ell/\beta)^N)$ for every fixed $N$ by the chord moments. Each $|L_r\chi|\le C k\ell/\sqrt\beta$ is supported where some $q_b\le3/4$, so the same probability estimate absorbs the summed cutoff cost in (7), for example with $N=10$.

For completeness the Gaussian variance of $u=\sqrt{\rho/\phi}$ is at most $\int\nabla u^\top\Sigma\nabla u\,\phi$. Indeed rotate two independent such Gaussian inputs $X,Y$ and differentiate $E[u(X)u(tX+\sqrt{1-t^2}Y)]$ for $0<t<1$. Gaussian integration by parts leaves the paired gradients with matrix $\Sigma$. Cauchy and integration from zero to one prove the estimate. One may first use $\sqrt{\rho/\phi+\xi}$ with $\xi>0$ and pass down to zero by (8), since the positive-density gradient integrals dominate those of the regularizations and the gradient of a smooth nonnegative density vanishes at its zeros. The variance is bounded by four times the left side of (8) since $\Sigma^{-1}\le16I$. If $m_*=\int\rho\le1$ then
$$
 H^2(\rho\,dz,\phi\,dz)=\operatorname{Var}_\phi u+(1-E_\phi u)^2
                  \le 2\operatorname{Var}_\phi u+1-m_* .
$$
Map back to the chords and restore the Haar tree. The uncut law differs from the cut submeasure by squared Hellinger cost at most $1-m_*$ since the latter is dominated by the former. Together with (7)–(8) this bounds the expected squared distance to the stated reference by $C(\ell^5\beta^{-1/2}+\ell^9/\beta)$ under $w$.

The separate interiors have independent conditional kernels given $\mathcal E$. Multiply affinities to sum the squared costs as uppers. At $w=1$ convexity compares $\pi_B$ to the same product reference. The triangle inequality and $Ew\le1$ now give (1).

## 6. Consequences for the first reveal and limitations

In [RC304](reveal304.md) let each row first reveal a spanning tree extending the coordinate tree of **one** such cube, then reveal the entire list of its chords as a single block. At any lag $b\ge d$ the maximal correlation of the first two blocks of chords conditional on the tree histories is at most
$$
                  C(\ell^5\beta^{-1/2}+\ell^9/\beta)^{1/2}.          \tag{9}
$$
Indeed separate gauge changes of the two rows fixing the respective cube roots act transitively on their whole tree values and preserve the two lists of rooted chords. Hence the lists have their unconditional joint law even given the two trees. Passing between each list and the bare chord block is a bijection with those values fixed. Use (2) against even the entire opposite row. This does not extend automatically to several **connected by observed paths** because the root changes can no longer all be fixed. Nor does it bound a maximum over subsequent cycle histories.

A product sign independent of the chart at any energy $E\ge0$ preserves (1) by TA305 §4. Even a sign completely encoded across a finite row can evade the conclusion outside this chart class. On fair bits resample the entire row given its total parity after evolving that parity by an independent refresh with retention $r$. Every proper subset is independent of parity under the stationary marginal. Its prediction after one step vanishes, yet the final bit given the other bits at both ends has correlation in absolute value $r$. This reversible positive semidefinite comparison admits all integer roots on the same classes and distinguishes fixed $r=e^{-A}$ from $r\uparrow1$. It lacks the Wilson specification.

**Decision.** Retain (9) as the initial comparison, retiring the restriction to isolated traces. Neither a sum of first-window estimates nor a worst-prefix assertion is justified. Next bound conditional prediction after the neighboring cycles have been pinned, with the **same** squared state controlling any exceptional positions. Test a partition into multiple disjoint interior reveals before connecting their roots. The all-wait physical margin, ordinary compact heat, nontrivial total interacting match and unselected vacuum remain open.
