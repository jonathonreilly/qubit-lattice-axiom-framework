# DG193. A one-sided test of prediction and the diagonal seam

26 December 2026 UTC. Working argument on [IP191](offset191.md)'s pure Wilson SU(2) circles. The estimate tests whether prediction carries a **difference** of correlations. It allows arbitrarily large static prediction. The necessary Wilson upper bounds and matching remain open.

## 1. A residual measured against a later word

Write $H=2j$ for the circumference in links. Keep $r,g,Q,n$ and the private signs, $P_i,D_i$ of IP191. A real gauge-invariant $|F|\le1$ has temporal span $w$, fits in $[r-w,r]$ with $w\le r$, and is translated at the $n$ spatial centers. Let $x$ be displacement on one spatial axis and
$$
 C(t,x)=E F_i\,\tau_{t,x}F_i,\qquad
 P(t,x)=n^{-1}\sum_i E P_i\,\tau_{t,x}F_i,\qquad
 q=\min(1,2Q/n).
$$
For $w<t\le w+g$ and $r+g\le j$,
$$
 |C(t,x)-P(t,x)|\le q^{(t-w)/(2g)}.                                  \tag{1}
$$
Indeed [IP191 (3)–(4)](offset191.md) gives $n^{-1}\sum_i B_{D_i}(2g)\le q$ and $n^{-1}\sum_i B_{D_i}(0)\le1$. Log convexity bounds the same average at $2(t-w)$ by $q^{(t-w)/g}$. Reflect in the row $r+t-w$, immediately before the later insertion. The first and second marks lie in opposite half circles. Reflection Cauchy in direct sum has the preceding average as its first squared norm and a second squared norm at most one by raw Cauchy. This uses the two copies of the residual only in its **own** square. Replacing the later insertion by a second predictor would not have this support property. The exponent in (1) uses the entire empty gap.

## 2. A finite reflection comparison

Let $F$ be symmetric under both time and spatial reflections about its center and under the swap of those axes. Use an even common span $w$ in those two axes, padding if necessary. Require $N\ge4$ even, $A$ a multiple of $N$, $b=2A/N$,
$$
 w<A-b,\qquad A+b\le w+g,\qquad 6A<\min(H,s).
$$
Write
$$
 K_d(U)=\tfrac12\{U(A+d,A-d)+U(A-d,A+d)\},\qquad
 J(U)=K_0(U)-K_b(U).
$$
Only nonnegative times occur in $J(P)$. Define the finite penalty
$$
 \epsilon=\max(0,-\lambda_{\min}[(K_{(i-k)b}(C))_{0\le i,k\le N}]).
$$
This is the symmetric part of the diagonal reflected form for marks at $(A+ib,ib)$, with reflection in $t=x$. The supports lie on one side because $A>w$. The two periods need not agree. Define $\Delta_F=B_F(2A-w)-B_F(3A-w)$. Then
$$
 \boxed{\quad 0\le\Delta_F\le
  2N^2\left\{J(P)+\epsilon+2q^{(A-b-w)/(2g)}\right\}.\quad}          \tag{2}
$$

For the proof, the matrix plus $\epsilon I$ is Gram. The squared distance between its extreme vectors is at most $N$ times the sum of the $N$ adjacent squared distances. Thus
$$
 K_0(C)+\epsilon-K_{2A}(C)\le N^2[J(C)+\epsilon].
$$
The pair at index separation $N/2$ gives $K_A(C)\le K_0(C)+\epsilon$. Axial reflection Cauchy at separation $3A$ gives
$$
 K_{2A}(C)=\tfrac12[C(3A,-A)+C(-A,3A)]
 \le\tfrac12[C(3A,0)+C(0,3A)] .
$$
One can reflect through a bond for odd separation. Alternatively apply Cauchy directly in the transfer formula for translated insertions. On either axis the centered-distance correlation decreases between $2A$ and $3A$. In [IP191 (4)](offset191.md) the insertion is symmetric, so the expression is log convex and symmetric in the center distance about half of the corresponding period. Hence
$$
 \tfrac12\Delta_F\le K_A(C)-K_{2A}(C)\le N^2[J(C)+\epsilon].
$$
Finally (1) gives $J(C)\le J(P)+2q^{(A-b-w)/(2g)}$. No exchange symmetry of the **law** is used. If $\epsilon$ is not known small on the actual rectangular circles it must be retained. An infinite-volume diagonal-positive limit of the relevant reflected products suffices at fixed physical $A/m,N$. Axial positivity or diagonal positivity on a separately selected Wilson law does not supply this. Compare [VE64](vertex64.md) and [PX51 §2](prefix51.md).

## 3. All marks by two independent fields

For a general real mark of the same support bound, split into four parity parts $F_\sigma$ by the commuting axial reflections at the center. Each has modulus at most one. For one such part $G$, let $R$ swap the two axes locally. Take two independent copies of the original circle. On that product use
$$
                   W=\tfrac12(G\otimes G+RG\otimes RG).
$$
It has both axial symmetries and the swap, including when a factor is odd. Predict **one** sign with mean $W$ at each site, using the joint pin and the joint history. The product law has conditional information $2Q$. Its diagonal penalty uses the $W$ correlations. It vanishes in a matched limit with diagonal reflection positivity on all the constituent one-copy marks, since the tensor product of positive forms is positive. No interchange of the copies is in this reflection.

On the finite rectangle,
$$
               \Delta_W\ \ge\ \tfrac14\Delta_G^2.                   \tag{3}
$$
Use the real transfer basis of IP191, $Z=\operatorname{Tr}T^H$, and set
$$
 f_{uv}=Z^{-1/2}\lambda_u^{(H-2w)/2}(M_G)_{uv},
 \qquad h_{uv}=Z^{-1/2}\lambda_u^{(H-2w)/2}(M_{RG})_{uv}.
$$
Each insertion transposes to itself up to a sign. The squared entries therefore agree in reverse order before weighting. Grouping the two orders in $\Delta_G$ gives
$$
 \Delta_G=\sum_{\lambda_u>\lambda_v>0}d(E)|f_{uv}|^2,\qquad
 E=\log(\lambda_u/\lambda_v),\qquad
 d(E)=e^{-(2A-w)E}(1-e^{-AE})(1-e^{-(H-5A)E}).
$$
Equal eigenvalues cancel and zeros contribute nothing because both gaps are positive. For $W$ use the product basis. Each paired contribution is nonnegative. Retain only orders with both energy differences positive. There $d(E_1+E_2)\ge d(E_1)d(E_2)$, by each factor. Thus $4\Delta_W$ dominates the squared norm of $f'\otimes f'+h'\otimes h'$ with primes denoting restriction to positive differences and multiplication by $\sqrt{d(E)}$. Its cross term is twice a real inner product squared. This proves (3), without relating a state in one copy to a chosen energy in the other.

Even if matching is supplied for $F$ only, the thermal returns obey
$$
        \Delta_F\le4\sum_\sigma\Delta_{F_\sigma}
                    +O(A/(H-3A-w)).                                \tag{4}
$$
In the unpaired sum for $F$ discard the nonpositive orders and use $|\sum_\sigma z_\sigma|^2\le4\sum_\sigma |z_\sigma|^2$. For each parity part restoring the discarded orders costs at most
$\sup_{E>0} e^{-(H-3A-w)E}(1-e^{-AE})\le A/[e(H-3A-w)]$
since $\sum |f_{uv}|^2=B_G(0)\le1$. This also specifies why ordinary, potentially asymmetric, marks cannot simply be declared to have decreasing returns on the finite circle.

## 4. Physical inference

Use the circles, translates and limit order of IP191 §2. Suppose $Q\le L^{\delta+o(1)}$, $0\le\delta<3$, and set $\gamma=(3-\delta)/C_*$. Fix $N$ and $A/m\to a$, $w/m\to w_*$, with $a(1-2/N)>w_*$. For the scalar in (2), or for each of the product tests in §3, assume
$$
           \limsup [J(P)+\epsilon]\le0                              \tag{5}
$$
for every sufficiently large **fixed** $a$. It suffices to take an unbounded sequence of such $a$ common to the finitely many parities. Then
$$
 \limsup\Delta_F\ \le\ 4N^2 \exp[-\gamma((1-2/N)a-w_*)]
$$
for the scalar. For arbitrary marks (3)–(4) give the same form with prefactor $64N$ and exponent divided by two. The factor two in the product information has no effect on the power of $L$. More generally a positive upper $D_N e^{-\eta a}$ in (5) replaces $\gamma(1-2/N)$ in these decay rates by its minimum with $\eta$. An error merely tending to zero as $a$ grows does not establish an edge.

Suppose the fixed-time reflected returns on this same trajectory match a nonnegative strongly continuous Hamiltonian. The limiting difference equals
$$
 \int e^{-(2a-w_*)E}(1-e^{-aE})\,d\nu_F(E).
$$
Any positive mass in a closed interval $[u,v]$ with $0<u\le v$ gives a lower bound $\nu_F([u,v])e^{-(2a-w_*)v}(1-e^{-au})$. With (5) for arbitrarily large fixed even $N$, this excludes $(0,\gamma/2)$ on the scalar, and $(0,\gamma/4)$ on arbitrary marks. This detects even tiny weight and a sequence of bands accumulating at zero. On a total matched family it gives the corresponding norm contraction after every wait on the complement of the entire kernel, by spectral projection and density. The zero atom cancels identically. To conclude simplicity also requires e.g. vanishing large-time returns of centered matched generators. This argument supplies neither (5) nor the information upper, nontrivial matching, totality or that zero test.

## 5. What the sign condition distinguishes

A constant prediction correlation can satisfy (5) with large prediction norm. So can any prediction with $P(t,x)$ a nonnegative mixture of $e^{-\alpha t-\xi x}$ at the three central positive displacements, up to vanishing errors and with vanishing seam. Indeed the symmetric average at offsets $\pm b$ multiplies each central value by $\cosh((\alpha-\xi)b)\ge1$. No such representation is assumed for a Wilson field.

Conversely a spin construction with **actual** correlations of this product form extended by absolute values in both coordinates, and exact diagonal positivity, cannot have any visible dynamics in the two directions. The first Gram inequality gives $K_0(C)-K_{2A}(C)\le0$. Yet its left hand side is
$$
 \tfrac12\int e^{-A(\alpha+\xi)}
         (2-e^{-2A\alpha}-e^{-2A\xi})\,d\mu\ge0 .
$$
Only the joint zero rate survives. With a seam the integral including the half is at most $(N^2-1)\epsilon$. This covers arbitrary nonnegative mixtures rather than a prescribed spectrum. Independent reversible axial strings with positive transfers and arbitrary common scalar site read have such correlations on infinite axes by expanding the read in the product eigenbasis, with the other coordinates held fixed. Instantaneously erased modes vanish at the separated displacements. On finite cyclic strings the analogous ordered-pair expansion has nonnegative weights and **signed** exponents on the interior, still enough for the cosh inequality. This does not establish any prediction representation for general local actions. In particular the control of [CP192](code192.md) has positive dynamics and violates diagonal positivity. An independent static sign preserves diagonal positivity, has zero prediction difference and adds a vacuum. A massless free field already fails the information premise as in IP191.

Benjamin Lees and Lorenzo Taggi, [Site-monotonicity properties for reflection positive measures](https://arxiv.org/pdf/2002.12666#page=8), Theorem 2.1 and §4, Lemma 4.1, (4.1)–(4.7), compare reflected two- and four-point placements. Their proof applies reflection Cauchy to products with a small parameter and cancels the same-side terms at second order. Here the Gram distance argument uses a tangent chain at one diagonal cut and charges the negative part explicitly. No theorem there is used for a thermal seam or conditional prediction. [Finite diagnostic](diagonal193.py). Same-family working argument, no independent check.
