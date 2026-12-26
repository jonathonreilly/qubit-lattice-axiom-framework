# CP192. Vanishing conditional information with persistent prediction

26 December 2026 UTC. Working obstruction to dropping prediction from [IP191](offset191.md) on the basis of axial reflection positivity, local interactions, coordinate symmetry and matching of the observed words. This is a family of spin models on the actual logarithmic circles, with size-dependent couplings and a growing alphabet. It has no Wilson gauge action. A diagonal reflection test distinguishes it.

## 1. What a code costs at a common pin

In IP191 notation, let $D$ be a finite code made from the field, independent of the private coins given the field. Allow estimates $d_i=d_i(X_0,D)$. In any one ordering,
$$
 \frac1n\sum_i E(F_i-P_i)^2
 \le \frac1n\sum_i E(F_i-d_i)^2+\frac{2I(D;S\mid X_0)}n
 \le \frac1n\sum_i E(F_i-d_i)^2+\frac{2H(D\mid X_0)}n .             \tag{1}
$$
Indeed Jensen first replaces $P_i$ by $p_i$ on the left. The enlarged prediction $p'_i=E(S_i\mid X_0,D,S_{<i})$ also predicts $F_i$ by coin independence. Split the squared error by orthogonal projection. Its residual costs at most $E(F_i-d_i)^2$. The sum of $E(p'_i-p_i)^2$ costs at most twice the conditional information by binary Pinsker and the chain rule. Thus vanishing distortion at sublinear code entropy forces $e$ to approach the root mean square of the marks. This necessary test for small prediction applies to Wilson as well.

This extends [AX42 §§3–4](critic42.md) to a common pin, all sign strengths and a finite thermal construction. Compare Hong Jun Jeon and Benjamin Van Roy, [Information-Theoretic Foundations for Machine Learning, v5](https://arxiv.org/pdf/2407.12288v5#page=22), §§5.1–5.2, Definition 16 and the upper proof of Theorem 17, pp. 22–23. Their chain splits sequential log loss using a surrogate with no extra next-output information given parameter and history. Here the parameter is the field, the design is fixed, the pin is given throughout, and the projection argument proves (1) directly. No prediction lower theorem is imported.

## 2. A local spin control

Let $L$ tend to infinity through even integers, $m=\lceil\log L\rceil$, $n_0=2j$, $n_1=n_2=n_3=s=mL$, $j=\lfloor C_*m\log L\rfloor$, $C_*>0$. Write $V=2js^3$, $R=\lceil(\log L)^2\rceil$, $J=\lfloor\tfrac12\log_2\log L\rfloor$, $\gamma_h=w_h=2^{-h}$, $q_h=e^{-\gamma_h/m}$. For every
$$
 1\le h\le J,\quad 1\le k\le R,\quad d=0,1,2,3,\quad b\in\{2j,s\}
$$
take an independent nearest-neighbor Ising spin field $\sigma_{hkdb}$ on the full four-torus. In the exponent the coefficient of the spin product on each edge parallel to $d$ is $(b/V)\operatorname{atanh}q_h$, on all others $V^2$. The same local rule applies to all axes under relabeling $d$. The rectangular geometry distinguishes time. Every axial transfer is positive definite and entrywise positive by tensoring the two-spin crossings $e^{Kuv}$ for $K>0$, then conjugating by the diagonal half weights. This gives axial bond reflection positivity. Conditioning on the two cuts gives axial site positivity.

Let $G$ be the event that every edge transverse to each component's own direction is unbroken in that component. Comparing with all plus gives
$$
 p=P(G^c)\le 8RJ\,2^V e^{-2V^2}.
$$
On $G$ the components are independent cyclic strings in their own coordinates with transfer ratios
$$
 q_{hdb}=\tanh\big((b/n_d)\operatorname{atanh}q_h\big).
$$
Indeed each string bond is repeated $V/n_d$ times. For a string of length $N$ and ratio $q$, the correlation at lag $l$ is $(q^l+q^{N-l})/(1+q^N)$ by diagonalizing the crossing.

Take full rows in IP191, $r=a=\lfloor j/4\rfloor$, $g=\lfloor j/2\rfloor$. Adjoining the event label gives
$$
 Q\le h_2(p)+8pRJs^3\log 2+I(X_r;X_{r+g}\mid X_0,G=1)=o(1),       \tag{2}
$$
where $h_2$ is binary entropy in nats. In the last term $X_0$ knows every spatial string. A time string of type $b=2j$ has joint density relative to three independent fair signs at the three cuts
$$
  \frac{\prod_{i=1}^3(1+q_h^{l_i} u_i u_{i+1})}{1+q_h^{2j}},
 \quad (l_1,l_2,l_3)=(r,g,2j-r-g),\quad u_4=u_1 .
$$
Its divergence to this product bounds the conditional information and is $O(e^{-c\sqrt{\log L}})$ since $l_i\ge c'j$ and $\gamma_h\ge1/\sqrt{\log L}$. For $b=s$ the time string has $1-q_{h0s}\le2e^{-c L/\log L}$. Its information costs at most the entropy of the mismatch at $r$ with the pin, of probability at most $r(1-q_{h0s})/2$ by the adjacent correlation. Both bounds remain vanishing after summing $RJ$ copies.

Even $\log\operatorname{Tr}T^{2a}\le O(RJs)=L^{1+o(1)}$ for the Perron-normalized time transfer. With the same couplings on the shorter circle, the all-plus weight bounds the bare Perron power from below by the diagonal Rayleigh quotient. Each component contributes a partition ratio to all plus at most $2^s+2^V e^{-2V^2}$. At most $s$ string signs remain free without a broken transverse edge.

## 3. A scalar read and both outcomes

One can select $b=n_d$ locally with vanishing error. For axis $d$ at site $z$ average the two disagreement indicators with $z\pm e_d$ of spins $\sigma_{1kd,2j}$, then average over $k$. Choose $b_d(z)=2j$ if the result is at most $1/4$, and $s$ otherwise. On $G$ the conditional mean tends to zero for $d=0$, and to $1/2$ for $d>0$ since $(2j/s)\operatorname{atanh}q_1\to0$. Independence in $k$ and Chebyshev give error $O(1/R)$ per site. Use the scalar rule
$$
 A(z)=\sin\left(\sum_{h,k}\sqrt{w_h/R}
                   \prod_{d=0}^3\sigma_{hkd,b_d(z)}(z)\right).
$$
It respects coordinate permutations with the field labels permuted and has radius one. The simultaneous flip of every component of one direction preserves the selector and centers $A$.

For fixed physical cylinders one may therefore work on $G$ with the ideal choices. The independent summands inside the sine have maximal magnitude $O(R^{-1/2})$. The cyclic correlation formula, the summable tail of $w_h$ and the bounded triangular-array central limit theorem give a limit $\sin Y(z)$, with $Y$ centered Gaussian of covariance
$$
 C(\|z-z'\|_1)=\sum_{h\ge1}w_h e^{-\gamma_h\|z-z'\|_1}.
$$
This proves matching for bounded continuous cylinders at all fixed physical separations. Axial positivity passes to these tests. Continuity gives strong continuity on the reflected completion by raw second-norm continuity and density. Time clustering follows by vanishing cross covariances of the Gaussian blocks, so the vacuum is simple on this **observed** completion. Component observables outside it can have static sectors.

The return of the scalar at physical lag $t$ is $K(t)=e^{-1}\sinh C(t)$ by the Gaussian characteristic function. Its positive exponential series contains each $\gamma_h$ with weight at least $e^{-1}w_h$. Hence the observed edge is zero. A backward difference of stride $u>0$, divided by two, retains these weights times $(1-e^{-u\gamma_h})^2/4$ in the reflected return. Conversely take one fixed rate $\gamma>0$ with weight one throughout. This gives observed gap exactly $\gamma$. Centered exponentials of finite linear forms in $Y$ have reflected returns $O(e^{-\gamma t})$ by the Gaussian formula. Their span is dense in the centered Gaussian completion by uniqueness of Fourier transforms on finite cylinders. Gaussian axial positivity follows also by keeping the sum before sine in the same finite-cylinder limit. The spectral bound passes to the observed subspace, and the linear term of $K$ attains the rate.

In both examples use $F=A$ or $F=(A-\tau_{-\lfloor mu\rfloor}A)/2$, where $\tau$ shifts in time. Put the latest center at $r-1$ to fit the selector. Given $X_0$, record at one spatial point the $RJ$ time-string signs of type $2j$ at each of the one or two center times. Off $G^c$ these determine every ideal mark by the spatial strings displayed at the pin. The distortion per site is $O(p+1/R)$ with arbitrary bounded outputs on failed selections. Thus for the IP191 spatial list $n=L^{3+o(1)}$ and every ordering,
$$
 \frac1n\sum_i E(F_i-P_i)^2\le O(p+1/R)+4RJ\log(2)/n=o(1).
$$
In particular $e^2$ tends to $K(0)$ or $(K(0)-K(u))/2>0$, respectively. Raw long time averages vanish in the successive limits by clustering. Adjoining a further observed independent Ising field of coupling $V^2$ in every direction gives a centered static sign in the limit without changing (2), by the same bad-event estimate. Thus zero must be tested separately even with a positive observed band edge.

## 4. The missing symmetry test

Coordinate interchange symmetry alone holds for the limiting scalar law. Diagonal **positivity** fails even in two spatial directions. In the indicated pair of coordinates take $p_i=(i+1,i)$, $i=0,1,2$, and let $\theta$ swap them. Every entry of $E[A(p_i)A(\theta p_j)]$ in the limit equals $K(2)$ except the two extreme off-diagonals $K(4)$. The coefficients $(1,-2,1)$ give $2(K(4)-K(2))<0$. This separates the example from constructions with diagonal reflection positivity. It leaves open the corresponding inference with that extra hypothesis, in particular the actual uniform prediction estimate for Wilson.

[Finite checks](code192.py) compare small spin enumerations, common-pin prediction and the three-point test. No independent check or continuum inference from computation.
