# NS110. Testing the vacuum in finitely many symmetry sectors

20 December 2026 UTC. Working argument on the inputs of [PE55](period55.md), [MA63](match63.md) and [MI107](mixtures107.md). Same family, no independent verification. No measured running, framework axiom or claim of an unconditional physical gap.

## 1. A bound for every whole product

Use isotropic four-dimensional pure Wilson SU(2), probability Haar, plaquette exponent $\beta$ times half trace at $0<\beta<\infty$. First take a stationary infinite-volume Gibbs mixture $\mu=\int\mu_i\,d\rho(i)$ at that coupling. Assume on its jointly translation-ergodic components the reflection, swap, transfer and symmetry inputs of [PH70 §1](phase70.md) and MA63, including invariance under spatial signed coordinate permutations. Retain PE55 §1, including its entropy estimate for the entire inner history. These are proof inputs.

Separately, on an even periodic spatial cube of side $s\ge8$ use infinite stationary time, with row law $\pi$, raw path law $P_s$ and positive time transfer $R$ divided by the **actual** Perron value $\lambda_s$. Thus $R1=1$. Write
$$
 d=\log\lambda_s-s^3p,\qquad \eta=1-e^{-d},\qquad
 0\le d\le14G_s(s/2)/s,\qquad G_s(t)=\log\operatorname{Tr}R^t,
$$
with $p$ the infinite-volume log partition per site. The last comparison is PE55 (1). Upper bounds on $d$ can be used throughout, including the two-side variant of [VM108 §1](median108.md).

Restrict to gauge-invariant rows invariant also under flat center twists. Write $V_y$ for spatial translation by $y\in(\mathbb Z/s)^3$. Use the cubic group $K$ of 48 signed permutations about the midpoint of the inner half-side cube, including the lattice shifts that fix that midpoint. These symmetries preserve the neutral space, commute with $R$ and conjugate translations in the natural way. Index characters by $q\in(\mathbb Z/s)^3$ with angle $2\pi q/s$. Let $g_0$ be the infimum of the unit quadratic form of $I-R$ at momentum zero, fixed by $K$, orthogonal to constants. For $q\ne0$ let $g_q$ be the analogous loss in momentum $q$ fixed by its stabilizer in $K$, without a centering condition. Use complex spaces and loss one for an empty space. At each finite $s,\beta$ the losses are positive by compactness and simplicity of the Perron vector.

Take any local gauge-invariant complex reading $F$ of widths at most even $w\ge2$, possibly an entire product. After translation it fits in $[0,w]$ in time. Write $c_i=\mu_i F$, $b_i^2=E_i|F|^2$, with $B^2=\mu|F|^2<\infty$. Define
$$
 \mathcal Q=\{-1,0,1\}^3,\qquad h_q=2^{-\#\{k:q_k\ne0\}},
 \qquad
 \Gamma_1=1-\frac{2\eta}{g_0}
       -\sum_{q\in\mathcal Q\setminus\{0\}}h_q\min(1,4\eta/g_q).
                                                                  \tag{1}
$$
For $w\le s/16$,
$$
 \boxed{\quad
 [\Gamma_1-30\sqrt{wd}]_+\, |c_i-c_j|
     \le C(b_i+b_j)\,\frac ws .\quad}                            \tag{2}
$$
For a single-row reading omit $30\sqrt{wd}$. In particular if $\gamma=\Gamma_1-30\sqrt{wd}>0$, the variance of phase means is at most $C' B^2(w/s)^2/\gamma^2$ by integrating the squared bound over two independent labels and halving. Only the cubic scalar and three nonzero momentum orbits occur. No lower bound on the losses outside them is required in (1). The pressure cost $d$ remains common to all sectors. The separate sufficient comparison (6) below can do better when some first harmonics are slow.

## 2. The placement distribution

Choose a PE55 extension $\widehat\mu_i$ for each phase reproducing the entire time history of links strictly inside the spatial half-side box $C$ at every time. Average the extensions over $K$. They still reproduce those histories by the phase symmetries. The forward entropy bound relative to the stationary transition starting with the extension's own initial row survives by convexity in the pair of measures. The endpoint versions follow by stationarity as in PE55. Thus the nonnegative row root $\ell_i=\sqrt{d\widehat\mu_{i,0}/d\pi}$ has unit norm, is neutral and $K$-fixed, and
$$
 \langle\ell_i,R^t\ell_i\rangle\ge e^{-td},\qquad
 \|u_i-\ell_i(X_0)\|_{L^2(P_s)}\le\sqrt{wd},
 \qquad u_i=\sqrt{d\widehat\mu_{i,[0,w]}/dP_{s,[0,w]}} .           \tag{3}
$$
The second inequality follows by Jensen for log applied to the square-root affinity in the forward entropy comparison. For a row reading take $u_i=\ell_i$ on the row. We use extensions for two phases at a time. No measurable choice of extensions over phase labels is needed.

Use normalized counting in $y$. For the real orbit vector $x(y)=(V_y\ell_i)(X_0)$ define
$$
 f_{i,q}=\frac{\operatorname{avg}_y e^{-2\pi\mathrm i q\cdot y/s} x(y)^2}
                     {\|x\|_2},\qquad f_{i,0}=\|x\|_2,
$$
with zero value for $x=0$. These functions are neutral, have momentum $q$ and are fixed by its stabilizer. The map for $q=0$ is 1-Lipschitz. For the other maps take the real projection in any complex unit direction. This gives $\langle x,Dx\rangle/\|x\|$ with real diagonal contraction $D$. At nonzero $x$ the gradient is $2Dv-\langle v,Dv\rangle v$, $v=x/\|x\|$, of squared norm $4\|Dv\|^2-3\langle v,Dv\rangle^2\le4$. Integrate on the segment, using continuity through zero, and maximize over directions to get Lipschitz constant two.

The Dirichlet form equals half the stationary squared change in one step. Apply these Lipschitz bounds to the two orbit vectors of consecutive rows and use (3) at $t=1$. Hence $f_{i,0}$ is nonnegative of unit norm with loss at most $\eta$, and $\|f_{i,q}\|^2\le\min(1,4\eta/g_q)$ for $q\ne0$. The constant projections of $f_{i,0}, f_{j,0}$ each have squared norm at least $1-\eta/g_0$. Cauchy on their orthogonal remainders gives inner product at least $1-2\eta/g_0$ (trivial for $\eta/g_0\ge1$). It follows that
$$
 \sum_{q\in\mathcal Q}h_q\langle f_{i,q},f_{j,q}\rangle\ge\Gamma_1 .
$$
This real sum pairs opposite frequencies. Replace the row roots by the path roots $u_i,u_j$ in the same formula, writing $F_{i,q},F_{j,q}$ for the resulting maps. The change in the sum is at most $(2+4\cdot7)\sqrt{wd}$ by (3), translation invariance, Lipschitz continuity and norms at most one. Here $\sum h_q=8$.

For each path let $p_i(y)=(V_yu_i)^2/F_{i,0}^2$, a density with respect to normalized counting, taking density one if the denominator vanishes. Set
$$
 b(y-z)=\prod_{k=1}^3(1+\cos(2\pi(y_k-z_k)/s)).
$$
The new sum is exactly
$$
 T=\int F_{i,0}F_{j,0}\,b(y-z)\,d\nu,\qquad
 d\nu=dP_s\,p_i(y)p_j(z)\,\frac{1}{s^6}
                                                                  \tag{4}
$$
with summation in $y,z$. This follows by expanding $b$ in its 27 characters. In particular $T\ge0$. The placements are conditional draws on the **same** path. They need not be uniform in a given configuration. The weight vanishes whenever either box just misses the other in some direction.

## 3. Pricing adaptive overlap

Let $L_k=s/2-\operatorname{dist}_s(y_k,z_k)$ be the intersection lengths of the two shifted half-side boxes, using cyclic distance. Then $b\le C\prod_k (L_k/s)^2$ by $1-\cos u\le u^2/2$. On $\min L_k<32w$ the contribution to $|c_i-c_j|T$ is at most $C(b_i+b_j)(w/s)^2$ by Cauchy. Otherwise choose the largest dyadic integer $r_k\le L_k/4$, so $4r_k\le L_k<8r_k$ and $r_k\ge4w$. On each coordinate circle lay out full grid intervals of length $r_k$ from the origin, leaving at most one shorter remainder. Every overlap arc of length at least $4r_k$ contains a full interval, also through the seam. Choose the first such interval in a fixed order and use their product $D$. Use the open interior to place readings, so all links are strictly inside both records.

For each possible $D$ fix $N_D\ge c\prod_k(r_k/w)$ copies of the reading with lattice stride $w$ in each spatial coordinate and let $U_D$ be their mean. For every **fixed** $D$ contained in the corresponding record,
$$
 E_{V_y\widehat\mu_i}|U_D-c_i|^2\le C b_i^2 N_D^{-2/3}.           \tag{5}
$$
Here a translated law has root $V_yu_i$ and record $C+y$, choosing translation signs accordingly. Indeed [MA63 (1)](match63.md) integrated in the time angle bounds the centered tangential density by $C b_i^2/\|p\|_\infty$ at stride $w$. The squared averaging multiplier is at most one and has Haar integral $1/N_D$. Split at radius $N_D^{-1/3}$ to obtain (5). The same holds for $j,z$.

The selected box can depend on both placements. To bound $\int b F_{i,0}^2|U_D-c_i|^2\,d\nu$ on the good placements, fix $y$ and sum over **all** possible grid boxes contained in $C+y$. For each one discard the condition on $z$ after bounding $b\le C\prod(r_k/s)^2$ on its selection event. The conditional $p_j$ integrates to one. Now $F_{i,0}^2p_i(y)=(V_yu_i)^2$ and (5) applies. There are at most $\prod(s/r_k)$ choices at fixed dyadic lengths. Thus this integral is bounded by
$$
 C b_i^2\sum_{\bf r}\prod_k (r_k/s)^2(s/r_k)(w/r_k)^{2/3}
 \le C' b_i^2(w/s)^2 ,
$$
since $\sum_{r\le s,\ r\ {\rm dyadic}}(r/s)^{1/3}=O(1)$. Interchange $i,j$ for the other error. In (4) write $c_i-c_j=(c_i-U_D)+(U_D-c_j)$ and apply Cauchy to each term with measure $b\,d\nu$. Both $\int b F_{i,0}^2\,d\nu$ and the corresponding integral for $j$ are at most eight. This proves (2). Applying (5) directly to an adaptively chosen box without the summation would leave a gap.

## 4. A second estimate with the actual low momentum count

There is a different useful trade. Define for any integer $t\ge2$
$$
 L=\eta+\sum_{q\ne0}(\eta-g_q)_+,\qquad
 a_*=\max\left\{e^{-td-G_s(t)},
       \frac1{2(1+\#\{q\ne0:g_q<2\eta\})}\right\}.
$$
Then
$$
 \boxed{\quad [a_*(1-2L/g_0)-2\sqrt{wd}]_+ |c_i-c_j|
        \le C(b_i+b_j)\,w/s .\quad}                                \tag{6}
$$
Again omit the square root for row readings. There is no penalty in $L$ for $g_q\ge\eta$.

Indeed put $a_{iq}=\|\Pi_q\ell_i\|^2$ for the momentum projections. Since every $\langle\ell_i,V_y\ell_i\rangle\ge0$, Fourier inversion gives $a_{iq}\le a_{i0}=:a_i$. Decompose the first bound of (3) into momenta and bound each sector norm of $R^t$ by its trace to get $e^{-td}\le a_i e^{G_s(t)}$. At $\eta>0$ at most half the weight can lie at nonzero momenta with $g_q\ge2\eta$ by the loss bound. This gives $a_i\ge a_*$. At $\eta=0$ Perron simplicity gives $\ell_i=1$.

Writing $z_i=|\langle1,\ell_i\rangle|^2/a_i$, the one-step loss gives
$$
 a_i g_0(1-z_i)+\sum_{q\ne0}g_q a_{iq}\le\eta,
 \qquad g_0(1-z_i)\le L
$$
by subtracting $\eta\sum_{q\ne0}a_{iq}$ and using $a_{iq}\le a_i$. The normalized projected vectors have nonnegative constant coefficients. As in §2 their overlap is at least $1-2L/g_0$. Therefore the **uniform** average of $\langle\ell_i,V_y\ell_j\rangle$ is at least $a_*(1-2L/g_0)$ when the latter is positive. Passing to path roots costs at most $2\sqrt{wd}$. For each fixed shift $y$ with all $L_k\ge32w$ use the overlap mean in (5) with $N\ge c\prod_k(L_k/w)$ and Cauchy on $(c_i-U)+(U-c_j)$ against $u_i V_yu_j$. The resulting bound is $C(b_i+b_j)N^{-1/3}$. The uniform average of this power is $O(w/s)$ by summing $L^{-1/3}$ in each coordinate. The other shifts have fraction $O(w/s)$. This proves (6).

## 5. Limits and adverse tests

Take $m=1/a\to\infty$ with $s/m\to\infty$, one common running, volume first at each coupling. Suppose the matched reflected returns at **fixed positive physical delays** and the total generating family including constants of [MI107 §2](mixtures107.md) are given, with bounded integrated raw second moments and fixed physical support classes. For every such class take $w=O(m)$ covering the whole generator. If the larger left coefficient of (2),(6) divided by $w/s$ tends to infinity, the integrated phase variance tends to zero. MI107 (1)–(2), with the late time limit taken after matching, and totality give a simple vacuum. For instance $md\to0$ and $\liminf\Gamma_1>0$ suffice. This uses no uniform integrability for the vacuum claim. Positive-energy exclusion via [MC107 (1) or (8)](match107x.md) still needs its own heat, clipping and other inputs.

* With $md\to0$, (1) tolerates $\eta/g_0\le1/8$ and $\eta/g_q\le1/112$ on the indicated nonzero orbits, irrespective of a much smaller loss in momentum $(2,0,0)$ or a nontrivial cubic representation at zero. This separates the numerical test from the single full-neutral loss comparison of VM108. It does not imply such a Wilson spectrum exists. In (6), bounded $G_s(s/2)$ gives $a_*$ bounded below at $t=s/2$ and $md\to0$. If all nonzero $g_q\ge\eta$, only $\limsup 2\eta/g_0<1$ is then needed.
* The projection cannot ignore all nonzero momenta without a placement comparison. On a circle a root supported on one translate and another supported half a period away both have identical orbit norms. Their only relative shift with overlap has $1+\cos=0$. A symmetric two-state chain with flip probability $p<1/2$ and permanently pinned extensions costs $d=-\log(1-p)$ with $g_0=2p$. This attains the zero scalar margin while the two means differ.
* A hidden sign can be absent in two individual readings and present in their product, as in PV109 §5. Testing every needed product remains essential. A massless spectral measure $E e^{-E}dE$ has a simple vacuum after adjoining one constant and centered return $(1+T)^{-2}$ on this vector. A positive difference at two finite delays and simplicity alone do not yield a gap. The massless Bose control in MC107 §4 violates the separate strict subcubic heat criterion.

The tests here bound static multiplicity only via actual finite Wilson quantities. No required small pressure cost, sector margins, nonstatic witness or nontrivial total matching on a physical sequence has been proved. Next estimate the neutral scalar and first three momentum orbits with their stabilizers on the same side used for $d$. [Finite checks](neutral110.py) and [output](NEUTRAL110.txt) concern the algebra and overlap geometry only.
