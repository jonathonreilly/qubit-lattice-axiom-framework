# QR301. Finite Wilson dimension forced by every near-vacuum sector

30 December 2026 UTC. Working argument using [Seed, transfer conventions and (2)–(3)](../parts/seed.md) and [HS300 §2](switch300.md). [Exact finite controls](count301critic.py). Same-family, independent verification open.

## 1. A rank comparison including all invisible states

Use ordinary isotropic four-dimensional Wilson SU(2), probability Haar, $\beta\ge1$, spatial torus of side $s\ge4$, and the stationary transfer $P$ normalized by its true Perron vector and eigenvalue. Count the eigenvalues in $[z,1]$ with multiplicity by $n(z)$ on the whole physical row space or in any one fixed electric character. Put $N=\lfloor s/2\rfloor^3$. There is an absolute $c\in(0,1)$ such that, for $1\le j\le N$,
$$
 \boxed{\displaystyle n(c^j)\ \ge\
      \tfrac12\binom Nj n(\sqrt{1-4^{-j}/4}).}                      \tag{1}
$$
With a different price, if $\log(j+1)\le A\beta$ for any fixed $A>0$, then
$$
 \boxed{\displaystyle n((j+1)^{-C_A j})\ \ge\
      \tfrac18\binom Nj n(1/2).}                                    \tag{2}
$$
In particular the seed count is amplified by the dimension of the *entire* indicated subspace. The argument uses no disjoint supports for the input vectors, lower overlap, basis of positive vectors or assumption on how long any vector has already waited. The spectral thresholds on the left are lattice thresholds.

## 2. One estimate for both prices

Take the $N$ spatial plaquettes in Seed with one distinguished link per face, no two distinguished links in any elementary face. Set $A_i=\cos(k\theta_i)$ with $\cos\theta_i$ the half trace, $F_J=\prod_{i\in J} A_i$ for all subsets of size $j$. Work on open temporal-gauge rows $Z,X,Y$ at consecutive times as in HS300. The integral on invariant observables is unchanged. Given $Z,Y$ and the nondistinguished links of $X$, the distinguished variables are independent, with each plaquette holonomy density proportional to $e^{h\cdot q}$ on $S^3$, $|h|\le6\beta$. Suppose the conditional variances of $A_i$ are at least $l$ and their conditional second moments at most $u$.

Use the notation of Seed with the letter $v$ in place of its $u$. The two-row density is $v(X)K(X,Y)v(Y)$ relative to Haar, with $K$ the product of central probability convolutions. Then $\pi=vKv$ is the row density and $\mathcal D f=K^{1/2}(vf)$ satisfies $\mathcal D^*\mathcal D=P$ on the chosen invariant sector, where adjoints return to this sector. We use the cost
$$
 \|K^{-1/2} F_J K(vg)\|_2\le C_k^j
$$
for every row unit $g$ in this sector. Seed (2) extends to the possibly signed $vg$ by bounding the **continued kernel** in absolute value before integration against $|vg|$ at both ends. The resulting unweighted squared norm $\|K^{1/2}(v|g|)\|^2\le1$ by contraction on the full space. Apply Seed (3) as there. If $k\le C\sqrt\beta$, $C_k$ is absolute for fixed $C$. If $k\le C_A\sqrt{\beta\log(j+1)}$ in (2) then $C_k\le (j+1)^{C'_A}$. Indeed put $w=1+k/\sqrt\beta$. In the degree boxes of width $\lceil\sqrt\beta\rceil$ there are $O(w)$ choices per link, and each adjacent multiplier comparison over $O(w\sqrt\beta)$ degrees costs in log at most $C(w^2+w r)$ on input box index $r$ by the recurrence in Seed. Thus the tilt parameter there can be $a=Cw$. The continued kernel costs per link at most $\beta(\cosh(4a/\sqrt\beta)-1)\le C_A w^2$ in log. This proves the two bounds including the $4j$ links.

Let $g_a$ be an orthonormal basis of the input band $P\ge z>0$. Make a map $U$ from a Euclidean space of dimension $D=\binom Nj n(z)$ to path second norm with columns $F_J(X)g_a(Y)$. Then $U^*U\succeq l^j I$. Indeed, conditional on the exterior just specified, project onto the mutually orthogonal products of the centered $A_i$ of order $j$. Each other subset misses a factor. After the projection, integrate the conditional lower using orthonormality on $Y$.

Let $B=E[U\mid X]$ columnwise. Its columns are $F_J P g_a$ and belong to the same sector. Reversibility gives the precise cost
$$
 \|U-B\|_{\rm HS}^2
 =\tfrac12\sum_{J,a}E F_J(X)^2|g_a(Y)-g_a(Z)|^2
 \le D u^j(1-z^2).
$$
The equality uses two conditionally independent arms given $X$. For the inequality first condition on the exterior, which retains both arms' endpoint values. Integrating then uses $\langle g_a,P^2 g_a\rangle\ge z^2$. The inverse-cost vectors above are columns of a map $C$ with $B=\mathcal D^* C$ by the two-row density. For $\Pi=1_{[\lambda,1]}(P)$, $0<\lambda<1$, this gives $\|(I-\Pi)B\|_{\rm HS}^2\le \lambda D C_k^{2j}$. The two errors are orthogonal. Restrict $U-\Pi B$ to the kernel of $\Pi B$ to obtain
$$
     (D-n(\lambda))_+ l^j
        \le D\{u^j(1-z^2)+\lambda C_k^{2j}\}.                         \tag{3}
$$
For (1) take $k=\lceil C_0\sqrt\beta\rceil$ as in Seed's trial space, $l=1/4$, $u=1$ and $\lambda=c^j$ with $4c C_k^2\le1/4$.

## 3. The common half band

For (2) one can choose $k\le C_A\sqrt{\beta\log(j+1)}$ so both $\cos(k\theta)$ and $\cos(2k\theta)$ have conditional means bounded in modulus by $1/(100j)$ uniformly. To verify this, write the normalized density in angular variables proportional to
$\sin^2\theta\exp(a\cos\theta+v\cdot n\sin\theta)$, $n\in S^2$, $a^2+|v|^2\le36\beta^2$. After averaging $n$ use the full circle by symmetry. Shift the periodic entire integrand for frequency $k$ by $it$, $0<t\le1$. The absolute integral divided by the normalizer is at most
$$
 e^{-kt+6\beta(\cosh t-1)}(1+C\beta\sinh^2 t).
$$
Indeed $|\sin(\theta+it)|^2=\sin^2\theta+\sinh^2t$. The tilted mean of $\csc^2\theta$ is $O(\beta)$ by the $C\beta^{3/2}$ Haar density cap from Seed and integration on the two angular caps of radius $1/\sqrt\beta$, using the trivial pointwise bound elsewhere. Take $t=\min(k/(12\beta),1)$, giving $C\exp[-c\min(k^2/\beta,k)]$ after absorbing the polynomial. The same bound holds at $2k$. Thus $k$ the ceiling of a sufficiently large constant times $\sqrt{\beta\log(j+1)}+\log(j+1)$ works.

Take $l=(1-3/(100j))/2$ and $u=(1+1/(100j))/2$ by the double-angle identity. Then $l^j\ge0.97\,2^{-j}$ and $u^j\le1.02\,2^{-j}$. With $z=1/2$ and $\lambda C_k^{2j}\le 2^{-j}/32$, (3) gives (2).

**Consequence and limit.** A second near-unit level, however rare, forces a proportional set of extra directions at the stated thresholds in the sense of (3). For fixed $j$ and $z\to1$ the factor $1/2$ of (1) can be replaced by any fixed number below one by decreasing $c$. Equivalently each upper on the full finite count bounds the near-vacuum count after division by this multiplicity. At physical lag $M\asymp m$ these extra directions can contribute only a vanishing guaranteed amount through $\lambda^M$ on polynomial spatial sides. A product with a static sign doubles both counts. Thus the comparison cannot exclude such a sign by itself. To use this for unselected simplicity one needs a count upper on the same scale or a family with much smaller inverse costs at physical lags. Neither a physical edge nor matching follows. No new external result is used.
