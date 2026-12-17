# CP47. A plane average on a circle with one short side

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lagcritic47. Same-family working argument for [the rectangular comparison](rect47.md). The inputs are [CE43 §§2–3](cone43.md), [DT40 §2](diagonal40.md) and [GA30.3](activation30.md). The probability here is the ordinary periodic law. Neither a stationary replacement on the short side nor a second short side enters.

## 1. Finite estimate

Use the isotropic four-dimensional Wilson SU(2) theory with half trace, probability Haar, $\beta>0$. Take periods $(2n,2n,p,2n)$ in $(0,x,y,z)$, with $n,p$ even. Let $Q$ denote the full periodic probability, $B=(2n,p,2n)$, $\lambda_B$ the true time Perron value and $R_B$ the ordinary physical time transfer divided by $\lambda_B$. Put
$$
 Z_i(B)=\operatorname{Tr}R_B^i,\qquad
 D_B=Z_n(B)^2/Z_{2n}(B)\ge1,\qquad L=n/m .
$$
Take $m\to\infty$, $L\to\infty$, $d$ even with $d/m$ bounded above and away from zero. Take $p>2d+2$. Let $F$ be any real gauge-invariant reading of modulus at most one with link endpoints in $[0,d]\times[-d,d]^3$. Average $N\ge1$ translates at time zero in the $x,z$ plane to give $G$. Require pairwise cyclic maximum-norm distances in that plane at least $c m$ for fixed $c>0$. For all sufficiently large cutoffs and every integer $d\le\ell\le n$,
$$
 \boxed{\displaystyle Q\,|G-U_0^\ell G|^2
           \le C D_B\frac{1+\ell/m}{N}.}                         \tag{1}
$$
Here $U_0$ shifts by one time step. The constants depend only on $c$ and the support bounds. In particular with $N\gtrsim L^2$, the probability of a change of size at least $\delta>0$ is $O_\delta(D_B/L)$ uniformly through half the circle. The $p=6j$ choice in the rectangular argument fits. All copies use one field.

## 2. Two eighth-order stencils on the plane

Let $h=8d$, $M=2n/h$, which need not be integral. Reflect about time $d/2$, reversing the relevant links. For the even and odd parts $G_\pm$ of $G$ write
$$
 C_\pm(s)=Q[G_\pm U_0^sG_\pm].
$$
Both functions are even in the integer lag by stationarity. Every fixed symmetric Laurent stencil $\mathcal L$ with a zero of order at least eight at one costs
$$
          |\mathcal L(C_\pm)|\le C_{\mathcal L} D_B/N,             \tag{2}
$$
where the monomial of degree $i$ reads $C_\pm(ih)$. The stencil acts on the raw correlation including contact.

Here are details on the rectangle. Choose the larger separation of two sites, in axis $v=x$ or $z$, and denote its cyclic distance by $a$. Both diagonal projections $t\pm v$ have this same separation before time shifts. In the two-level transfer the plane split and its private normal per crossing plaquette are unchanged by the spectator periods $p,2n$. Indeed the two oriented paths with common ordered endpoints give unit quaternions $s,r$ and
$e^{\beta s\cdot r}=e^{-\beta}\mathbb E[e^{\sqrt\beta X\cdot s}e^{\sqrt\beta X\cdot r}]$
for a standard four-dimensional normal $X$. Reflection fixes the endpoints and gives a half transfer times its adjoint. Bounded slab kernels are dominated by unmarked powers. The closing tangential translation is unitary. Without this shift the trace has periods $2n(e_0\mp e_v),n(e_0\pm e_v)$ in the selected directions. Read in time, remove the resulting translation from a positive trace and read along $v$ to bound the doubled length by a square. With $\mathcal Z$ denoting raw partitions, the upper bound is
$$
 \mathcal Z(n,4n,p,2n)
 \le\mathcal Z(n,2n,p,2n)^2=\lambda_B^{2n} Z_n(B)^2 .
$$
Here columns are permuted if $v=z$. The actual denominator is $\lambda_B^{2n} Z_{2n}(B)$. This is the source of $D_B$.

For $a\gg h$ the displacement argument of CE43 (3)–(5) now applies. In detail, moving one marked slab varies the adjacent empty powers by opposite complex displacements of radius $c'a$ in transfer steps. Choose $c'$ small. Rounding centers to adjacent even levels and padding to width $w=O(h)$ leaves real gaps greater than $2w$. For the largest dyadic $q\le n/w$, reserve $n/q-w<w$ after each insertion. GA30.3 for the padded insertions and Schatten Hölder for the remaining powers cost the plain trace once, since the real displacements cancel. The closing unitary is kept for the marked trace. This gives the holomorphic bound $D_B$. Factor the stencil as $(1-U_0^h)^8$ times fixed shifts. Resolve $U_0^h$ as the product of the two diagonal shifts of $h/2$ steps. Expand by $1-AB=(1-A)+A(1-B)$, retaining at least four differences along one diagonal and expanding the others as ordinary translates. Fixed translates preserve a constant fraction of the separation for sufficiently large $a/h$. Cauchy and integration of the retained derivatives give $C D_B(h/a)^4$. For smaller separation use boundedness. Thus each pair costs at most $C D_B(1+a/m)^{-4}$. By planar packing the number of partners within distance $2^i m$ is $O(2^{2i})$ for $i\ge0$. Sum dyadically and divide by $N^2$ to prove (2).

## 3. Keep the diagonal terms and the contact

Let $K_\pm$ be the width-$d$ insertions of $G_\pm$ normalized by $\lambda_B^d$, in stationary coordinates. Time reflection makes $K_\pm^*=\pm K_\pm$. For $d\le s\le n$,
$$
 Z_{2n}(B)C_\pm(s)
   =\operatorname{Tr}(K_\pm R_B^{s-d}K_\pm R_B^{2n-s-d}).
$$
At $s=d$ the identity in the gap integrates over one shared boundary slice. At $s=0$ we use **no** such formula. For $s>d$, expansion in time eigenstates makes $\pm C_\pm(s)$ a positive sum of terms
$$
                 z^{s/h}+z^{M-s/h},\qquad 0<z\le1.              \tag{3}
$$
Indeed for positive eigenvalues $\alpha\ge\beta'$ take $z=(\beta'/\alpha)^h$, with coefficient $|(K_\pm)_{12}|^2\alpha^{2n}/[(\alpha\beta')^d Z_{2n}(B)]$ for a pair of distinct indices and half the coefficient for an identical index. Zero eigenvalues, if present, contribute only at $s=d$ and then with the same sign. Therefore $\pm C_\pm(s)$ are nonnegative and nonincreasing from $d$ through $n$. The paired representation retains the reverse traversal of the circle, even at almost equal eigenvalues.

For the even part abbreviate $C=C_+$ and put $D_i=C(ih)-C(2ih)$. By (3) each difference has factor
$z^i(1-z^i)(1-z^{M-3i})$.
Thus $D_i\ge0$ and $D_{2i}\le2D_i$ for $i=1,2,4$ at large $M$. As in CE43 (6),
$$
 1400D_1\le4096D_1-1344D_2+84D_4-D_8\le C' D_B/N .
$$
For the last inequality symmetrize each lag. The constant term vanishes in every difference, and vanishing of the next three even moments follows from the roots $4,16,64$ of $4096-1344X+84X^2-X^3$. Hence (2) applies. For any integer $2h\le s\le n$, put $u=s/h$. The factor in $C(h)-C(s)$ is
$$
 z(1-z^{u-1})(1-z^{M-u-1})
 \le (u-1) z(1-z)(1-z^{M-3}).
$$
This also covers $z=1$ with both sides zero. For $d\le s\le2h$ use monotonicity to get $C(h)-C(s)\le D_1$.

Finally take the eighth-order stencil
$$
 T_\pm=Q|(1-U_0^h)^4G_\pm|^2
    =70 C_\pm(0)+2\sum_{i=1}^4(-1)^i\binom8{4+i} C_\pm(ih)
    \le C' D_B/N .
$$
For the odd part the off-contact sum is nonnegative by pairing consecutive terms of decreasing absolute value, so $70 C_-(0)\le T_-$. For the even part subtract $C(h)$ at every lag, including zero. The coefficients sum to zero. Each off-contact difference has magnitude at most $3D_1$, proving $70(C(0)-C(h))\le T_++C''D_1$. Now
$Q|G_+-U_0^\ell G_+|^2=2(C(0)-C(\ell))\lesssim D_B(1+\ell/h)/N$.
The odd contribution is at most $4C_-(0)$. Combining by the squared triangle inequality proves (1).

This reasoning uses the ordinary positive transfer in each selected direction. Telescoping the raw fourth difference before the spectral calculation would lose the linear lag cost. The estimate supplies no heat upper at the crossing. I used the [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round47.md) and the listed proofs. A main code and open PR query for “Wilson plane average diagonal time difference” returned no hits. A targeted literature screen on Wilson reflection positivity and finite time differences produced no additional input. For a finite check I used exact rational arithmetic with $d=2,4,6$, $h=8d$, $n=18h+3,21h+8$ (parity is irrelevant to the scalar test), and $C(s)=a^{s-d}+a^{2n-s-d}$ for $a=0,1/2,99/100,1,99999/100000$, $0^0=1$. Both stencil moment tests, the $1400D_1$ lower bound, the odd off-contact sign and all 18,795 lag comparisons $C(h)-C(s)\le\max(1,s/h-1)D_1$, $d\le s\le n$, passed. Independent verification remains open.

[Finite scalar controls](plane47.py) · [output](PLANE47.txt).
