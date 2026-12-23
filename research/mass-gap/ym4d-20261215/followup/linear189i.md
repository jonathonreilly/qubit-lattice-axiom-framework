# LW189i. A sharp linear upper on the short-period Wilson window, uniform over row fields

23 December 2026 UTC. OpenAI Codex. Working proof following [SW189i](window189i.md). We keep all possible extra information in a row observation when passing to the Gaussian field. The argument uses reflection positivity **after** pinning a finite number of Gaussian coordinates at two cuts. No convergence to a function of the limiting Gaussian row is assumed for the optimizing fields.

## 1. Claim

Take exactly the Wilson sizes, coupling limit, unit ball of row fields and measure $\eta_{R,W}$ of SW §1, with the same scientific inputs. For any sequence of these fields every weak limit is absolutely continuous with density bounded by an absolute constant. In particular
$$
 \boxed{\quad
 c h \ \le\ \liminf_{R\to\infty}\sup_W\eta_{R,W}([-h,h])
 \ \le\ \limsup_{R\to\infty}\sup_{W,z}\eta_{R,W}([z-h,z+h])
 \ \le\ C h
 \qquad(0<h\le1).\quad}                                             \tag{1}
$$
The lower uses SW (3) and monotonicity. Tightness uniformly in the fields follows from SW (5) with [HM188i (1)](moment188i.md) at two fixed lags on either side of the midpoint. Thus weak-limit domination proves the last inequality by subsequences, first taking converging centers or centers escaping to infinity. In particular the scaled contribution of **exact** equality tends to zero even with the supremum inside the limit. There is no finite-size remainder of order $h$ claimed at arbitrarily small $h$. This is consistent with [EQ189i](equal189i.md).

We prove the density bound. The argument consists of extracting the fields of the two observations, separating finitely many frequency bands by a small change of law, proving positivity of the residual two-time kernels and estimating a symmetrized frequency sum.

## 2. What a hidden row observation can know about the Gaussian field

Work on a converging subsequence of the measures. Use the Gaussian transverse potential $A$ of SW §3 on the period-four circle. Its real spatial Hilbert space is the transverse subspace of Fourier $L^2(d^3p/(2\pi)^3)$ with three independent colours and the reality condition at $p,-p$. The positive frequency operator $\Omega$ multiplies by $|p|_2$. In time the covariance is $(-\partial_t^2+\Omega^2)^{-1}$, meaning its pairings on smooth tests or on frequency annuli. A row of $A$ generates exactly the Gaussian magnetic slice algebra. On annuli this follows by inverting the transverse multiplier $|p|_2^2$ in [AR186i (4)](rotation186i.md), and annuli exhaust the reading space by [SF186i §2](signed186i.md).

Extract jointly the bounded vectors $M(t)$ which are limits of the selected row multiplier transported from scaled time $t$ to zero on the time line at the spatial origin. Use dyadic rational times in $(-2,2)$, and the Gaussian field on the whole circle. For example assign $t$ the lattice time $t m_R$ with $m_R=2^{b_R}\lfloor R/2^{b_R}\rfloor$, $b_R\to\infty$ slowly enough that $2^{b_R}=o(R)$. Each finite list is eventually integral, time differences add exactly and reflection about zero is exact. For positive differences up to four include also the corresponding positive-time labels on the cover. We need no identification of the **multipliers** at two approximations to the same point modulo four. Use tightness and diagonal extraction on countably many generating readings, then second-norm approximation for the Gaussian variables. AR (1), (4)–(5) identify the two Gaussian endpoint slices at $\pm2$ in the common frame. Indeed the winding tends to identity, and the displacement in scaled time from the true endpoint tends to zero.

These joint laws have the following properties.

1. Simultaneously shifting the Gaussian readings and a pair of labels within the indicated lift preserves their joint law. Re-rooting the transported observations at the translated temporal origin rotates the common frame. The connecting temporal line, if its endpoints differ on the torus, is Haar in the adjoint group independently of quantities expressed in the new frame, by a gauge change at the old origin. The new list is already invariant under a common rotation by a gauge change at its root. On the cover any extra complete windings tend to identity by AR (1), using second-moment convergence on fixed slice tests. Stationarity now follows from the ordinary lattice translations and additivity above.
2. Time site reflection positivity holds for tests on the positive half built from these vectors and Gaussian slices, with reflection acting by $t\mapsto-t$. Before taking limits use paths from the origin in each half separately. Conditional on the two cutting rows the halves are reflected independent copies by the Wilson density. Products and bounded continuous functions of finite lists therefore pass the inequality to the limit. Extend by raw second-norm approximation. Functions of the common Gaussian boundary at 0 and 2 can be included on both sides, taking the two limiting versions just described.
3. For $s<t$, $0<t-s<4$, and components $a,b$,
$$
 E[M_a(s)M_b(t)\mid A]
      =E[M_a(s)M_b(t)\mid A(s),A(t)].                              \tag{2}
$$
Here the conditioning on the left includes the **entire** Gaussian path. In particular it includes the readings of the two-sided predictions. We give details because hidden variables in the full Wilson rows cannot be discarded by a weak convergence argument.

In the exact two-form realization of AR and SF, the Gaussian directions orthogonal to the two pin algebras are generated by $dh$ for smooth one-forms supported away from those two times, compact in space. This is the annular $H^1_0$ argument of SF §2 translated to the two cuts. Apply AR (3) to such a direction, multiplying by the two transported row entries. The varied physical links avoid both rows, even for the rounded times. The derivatives of the two transporting temporal lines cost $O_h(\beta^{-1/2})$ as in SW (9). All other errors are the same as there with a bounded characteristic function in place of the second reading, using its bounded derivative. For any finite linear reading $G$ and such a residual direction $D$ this gives in the limit, with $B=M_a(s)M_b(t)$,
$$
             E[B D e^{iG}]=i\,E[DG]\,E[B e^{iG}].
$$
Extend by second-norm density. Taking $G=G_{\rm pin}+vD$ gives the Gaussian characteristic function equation in $v$ with the initial value $E[B e^{i G_{\rm pin}}]$. Use arbitrary linear combinations for $D$. This proves (2) by Fourier uniqueness. It also proves the assertion for any fixed finite set of Gaussian readings and then for their generated algebra. No regularity of the row fields in the free links was used.

By SW (5)–(6), for dyadic $0<\tau<4$ the transform of the limiting measure at $\tau-2$ equals
$$
       -E[(M(0)\cdot Y(0))(M(\tau)\cdot Y(\tau))],                \tag{3}
$$
where $Y$ is SW (6), with any fixed $0<d<\min(\tau,4-\tau)/3$. In this section and below positive times past two may equivalently be treated by shifting the pair into $(-2,2)$. This is a statement about a **pair** at a specified difference. Products converge by the second-norm approximations and boundedness.

## 3. A finite independent collection of frequencies

First restrict (6) of SW to an annulus $\epsilon\le |p|_2\le B_0$, with $0<\epsilon<B_0<\infty$. Partition the radii there into intervals $I_j$ of maximum length $\delta$, numbering $O_{\epsilon,B_0}(1/\delta)$. In each and each colour take the single unit vector proportional to
$$
                  \mathbf1_{I_j}(|p|_2)\pi_p e_i .
$$
Let its unnormalized norm be $b_j$ and its squared frequency average $\omega_j^2$ (the expectation of $|p|_2^2$ in the unit vector). Denote the finite-rank projection by $Q$. Suppress repeated colour indices. Replace $\Omega^2$ on the annulus by
$$
 \Omega_*^2=Q\Omega^2 Q+(I-Q)\Omega^2(I-Q).
$$
The change has Hilbert–Schmidt norm $O_{\epsilon,B_0}(\sqrt\delta)$ since each off-block column has norm $O_{B_0}(\delta)$ and there are $O_{\epsilon,B_0}(1/\delta)$ columns. Both operators are bounded below by $\epsilon^2$ there. Keep the original complement of the annulus unchanged.

On the **joint** law multiply by the normalized density proportional to
$$
       \exp\left(-\tfrac12\int_0^4
              \langle A(t),(\Omega_*^2-\Omega^2)A(t)\rangle\,dt\right).
                                                                    \tag{4}
$$
This is a finite spatial quadratic form integrated in time. Its normalized density tends to one in second norm for each fixed annulus as $\delta\to0$. To check this, expand in a real orthonormal temporal Fourier basis. At frequency $u$ the covariance-normalized change of precision is
$$
 (u^2+\Omega^2)^{-1/2}(\Omega_*^2-\Omega^2)(u^2+\Omega^2)^{-1/2}.
$$
The sum of squared Hilbert–Schmidt norms is $O_{\epsilon,B_0}(\delta)$ by summing $(u^2+\epsilon^2)^{-2}$. For fixed partition the sum of trace norms is finite by finite spatial rank and summing $(u^2+\epsilon^2)^{-1}$. Diagonalize each change on its range. For eigenvalue $v$ the normalized factor on a standard normal $Z$ is $\sqrt{1+v}\exp(-v Z^2/2)$. The log of its second moment is $O(v^2)$ uniformly once all $|v|\le1/4$. Thus the product converges in second norm and has the asserted limit. The same computation identifies the changed covariance by completing the square and identifies the product with (4) by truncation. The exponent can also be split over the two halves using ordinary time integration of the finite list of square-integrable Gaussian processes.

Under the changed law the selected modes are independent of their complement. After normalizing each to variance one they form a finite real vector $X$ of independent periodic Gaussian processes with correlations
$$
   c_j(\tau)={\cosh((\tau-2)\omega_j)\over\cosh(2\omega_j)}.
$$
The index $j$ now includes colour $a_j$. The annular prediction is approximated by
$$
 Y_a^*(t)=\sum_{j:a_j=a} l_j D_j(t),\qquad
 l_j=b_j\sqrt{\frac{\coth(2\omega_j)}{2\omega_j}},\qquad
 D_j(t)=\omega_j\,\frac{X_j(t+d)-X_j(t-d)}{\sinh(d\omega_j)} .        \tag{5}
$$
Indeed before changing law the same formula, with $X_j$ divided by the new standard deviation when formed from the old field, replaces $r/\sinh(dr)$ by its value at $\omega_j$ on that interval. The second-norm error tends to zero by uniform continuity on the annulus. The fourth norms of these linear Gaussian approximations stay bounded there. Hence changing law in (3) with this replacement costs $o(1)$ by Cauchy and boundedness of $M$. The discarded annular tails in the original (3) vanish on exhausting frequencies by the finite variance of SW (6) at each fixed $d>0$.

## 4. A positive kernel for the information left over

Write $E_*$ for the changed law. It still has properties 1 and 2 of §2. In particular (4) factors as a positive function on one half times its reflection, up to normalization. For unbounded factors truncate the half functions first and use domination by the integrable product in the reflected pairings of bounded tests. Property (2) also persists since only the law of the full Gaussian field was changed. Integrating over the independent complement now gives
$$
 E_*[M_a(s)M_b(t)\mid X(\cdot)]
                    =K_{t-s}^{ab}(X(s),X(t)).                      \tag{6}
$$
The pair distributions of the finite $X$ have everywhere positive densities against two independent standard Gaussian laws $\gamma$. Thus $K_\tau$ is a well-defined matrix kernel modulo $\gamma\otimes\gamma$ null sets. Pointwise it has nuclear norm at most one by conditioning a rank-one matrix of vectors of norm at most one.

For any finite list of positive dyadic times $t_i<2$ the operator matrix
$$
                    [K_{t_i+t_j}]_{ij}\ \succeq\ 0                  \tag{7}
$$
on copies of $\mathcal L=L^2(\gamma;\mathbb R^3)$, with **product** reference measure in each kernel. To see this use reflection positivity for sums of $M(t_i)\cdot h_i(X(t_i))$, with arbitrary bounded multipliers of the Gaussian boundary pair $X(0),X(2)$ on both halves. Conditional on this boundary, the two Gaussian halves are independent reflected bridges, by the periodic Green kernel or the local quadratic precision. At each $0<t_i<2$ the conditional distribution has strictly positive density $p_i^b$ relative to $\gamma$, at boundary value $b$. Substituting (6) gives the positivity test with the two weights $p_i^b(x)p_j^b(y)$. On compact sets in boundary and argument their reciprocals are bounded by the Gaussian formulas. Divide the tests by the corresponding density, restricting to a compact boundary set of positive probability and compact argument supports. Remove the argument truncations by boundedness of the kernels and density. This proves (7). Reflection and stationary pair laws make the kernels self-adjoint.

In particular each $K_\tau$ is positive with trace at most one. Indeed compress to step functions on a finite partition in the Gaussian variables with all three colours. Its trace sums integrals of the matrix trace on each diagonal cell square divided by the mass of the cell. The pointwise nuclear bound gives at most one in total. Increase partitions through a generating sequence.

For use below (7) gives a positive trace-class operator measure $\rho$ with
$$
        K_\tau=\int e^{(\tau-2)\xi}\rho(d\xi),
        \qquad \int e^{v\xi}\operatorname{Tr}\rho(d\xi)\le1
                          \quad(-2<v<2) .                           \tag{8}
$$
Only dyadic $\tau\in(0,4)$ is needed. Here is an elementary construction. Compress to the first $N$ basis vectors, $N$ a power of two, and make Gram vectors $V_k h$ for $-N+1\le k\le N-1$ with pairings $\langle h,K_{2+(k+l)/N}g\rangle$. On the span for $|k|\le N-2$ define the shifted form using $2+(k+l+1)/N$. It is positive by (7) at half-mesh shifted times and well defined on the quotient since it pairs the one-step shifted vectors in the larger space against the unshifted ones, and is symmetric. Its positive representing matrix $T$ sends $V_k$ to $V_{k+1}$ for $-N+2\le k<N-2$. Use the spectral measure between $V_0$ vectors at $\xi=N\log\lambda$ for positive eigenvalues of $T$. This gives all required compressed moments for $|N(\tau-2)|<2(N-2)$ integral. Indeed $V_k=T^{k+N-2}V_{-N+2}$ and the strict inequality removes a possible null contribution. The trace bounds at fixed dyadic exponents of either sign give tightness and uniform integrability at smaller exponents. Extract on countably many matrix entries. Positivity and sums of the diagonal bounds give the operator measure and trace bound by increasing finite projections. Interpolation gives the trace inequality between dyadic exponents. This proves (8).

## 5. The frequency sum and its uniform bound

Write $\Lambda=\operatorname{Tr}\rho$. With respect to $\Lambda$ use the square root of the positive matrix of densities in a real orthonormal basis to express (8) by Gram vectors. More explicitly, the countable entry densities are positive as a matrix almost everywhere by rational testing, with sum of diagonal entries one. They define a positive trace-one operator there. The columns of its square root, indexed by colour $a$ and orthonormal Hermite polynomial, are the coefficients of a Hilbert-space valued function $H^a(x,\xi)$ in Gaussian second norm. Then $K_\tau^{ab}(x,y)$ is the integral of the inner products of $H^a(x,\xi),H^b(y,\xi)$ with the weight in (8). At degree $m$ use symmetric coefficients $H^a_{j_1\ldots j_m}$ so that the corresponding polynomial is
$$
    {1\over\sqrt{m!}}\sum_{j_1,\ldots,j_m}H^a_{j_1\ldots j_m}
                  :X_{j_1}\cdots X_{j_m}: .
$$
Colons denote Wick products, the coefficients of $\exp(z\cdot X-|z|^2/2)$ under differentiation at zero. The sum of squared coefficient norms over all ordered lists, all $m$ and all colours is one almost everywhere in $\xi$.

Put
$$
              \nu_j={\delta_{\omega_j}+\delta_{-\omega_j}
                              \over 2\cosh(2\omega_j)} .
$$
The changed version of (3) with (5) is the transform at $\tau-2$ of the following positive measure. At $x=\xi+\sum_{i=0}^m x_i$ put the weights
$$
 \boxed{\quad
  4\sum_{m\ge0}\ \sum_{j_0,\ldots,j_m}
    {1\over m+1}
    \left\|\sum_{i=0}^m l_{j_i} x_i
      H^{a_{j_i}}_{j_0\ldots\widehat{j_i}\ldots j_m}(\xi)\right\|^2
             \,d\Lambda(\xi)\prod_{i=0}^m d\nu_{j_i}(x_i) .
 \quad}                                                             \tag{9}
$$
The hat omits one index. In particular the measure does not depend on the auxiliary lag $d$ within its permitted range.

For verification, at a given mode the three cross covariances of $(D(0),D(\tau))$, $(D(0),X(\tau))$, $(X(0),D(\tau))$ are respectively $-4\omega^2 c(\tau),-2c'(\tau),2c'(\tau)$ by (5). At its own time $D$ is independent of $X$. The transform of $\nu$ is $c$, and multiplication by $x$ gives $c'$. In the Wick expansion the two $D$ variables either pair together, leaving equal degrees paired across, or each pairs with an opposite Hermite factor, leaving degree $m-1$ at each end. In the latter case there are $m^2(m-1)!/m!=m$ after normalization. The overall minus sign makes both coefficients positive before the signed frequency factors. These are precisely the diagonal and off-diagonal terms from expanding (9), by permutation of the ordered lists. This reasoning first applies to finite degrees. For fixed partition and $\tau$ strictly inside the circle the joint density of $X(0),X(\tau)$ relative to product Gaussians, multiplied by any fixed polynomial, is in second norm. This follows by diagonalizing each two-by-two covariance with eigenvalues strictly between zero and two. The conditional second product of the two $D$'s is polynomial of degree at most two. Thus truncating both Hermite indices of the kernel converges in the desired pairing by Cauchy. The complete degree sums in (9) are nonnegative, justifying passage to the limit.

To estimate (9) set $w_j=\min(1,\omega_j^2)$. Cauchy with these weights bounds the squared sum by
$$
   \left(\sum_i w_{j_i}\right)
       \sum_i {l_{j_i}^2 x_i^2\over w_{j_i}}
                  \|H^{a_{j_i}}_{j_0\ldots\widehat{j_i}\ldots j_m}\|^2 .
$$
After summation every choice of $i$ costs the same, removing the divisor $m+1$. Use $i=0$. For an interval $I$ first integrate $x_0$ and sum its label, leaving the other frequencies fixed. For each colour separately,
$$
 \sup_y\sum_{j:a_j=a}{l_j^2\omega_j^2\over w_j}\nu_j(I-y)
                         \le C(|I|+\delta).                         \tag{10}
$$
Indeed assume $\delta\le\min(1,\epsilon/2)$. Then $b_j^2\le C\omega_j^2 |I_j|$ by radial integration. The full summand before restriction is at most $C |I_j|$ since
$\omega^3\coth(2\omega)/(\min(1,\omega^2)\cosh(2\omega))$
is bounded through zero and infinity. Only intervals meeting the translated target or its negative contribute. End intervals add at most $4\delta$.

Now $\nu_j(\mathbb R)=\operatorname{sech}(2\omega_j)\le e^{-c w_j}$. Thus $(1+\sum_{i=1}^m w_{j_i})$ times the product of all remaining masses is bounded independently of $m$. The squared coefficients sum to one and $\Lambda$ has mass at most one. This proves the bound $C(|I|+\delta)$ on (9), with no logarithm or dimension factor. The weights near zero in Cauchy matter here. Charging a full unit per excitation could lose uniformity at very small frequency.

The same computation gives uniform exponential moments at every $|v|<2$. Multiply the measures by $e^{v x}$ before integration. The remaining masses are now $\cosh(v\omega_j)/\cosh(2\omega_j)\le e^{-c_v w_j}$. In (10) for the whole line the radial envelope becomes bounded near zero and at most $C_v(1+\omega)^3 e^{-(2-|v|)\omega}$ for $\omega\ge1$. Its interval sum with lengths is bounded since $\delta\le1$. Use the exponential trace bound in (8).

Finally let the annuli exhaust momentum space, choosing the mesh small enough on each that the errors in §3 vanish on an increasing list of dyadic transform arguments, one admissible $d$ per argument. Tightness and the exponential moments give subsequential limits of (9) with those transforms. They agree with (3), hence identify the original limiting measure by uniqueness as in SW §4. On open intervals the bound $C|I|$ passes by lower semicontinuity. This proves (1).

## 6. Scope and possible failure points

Search extended the [189i prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round189i.md) to Hermite degrees, conditional bridges, Gaussian changes of precision, positive time kernels and the frequency sum. The Gaussian approximation, charge transport and conditional score estimates here are the earlier Wilson arguments named above. The moment and density arguments are given explicitly. Independent verification is needed in particular at the cuts in (7), for the free-link differentiation behind (2), and for using a different finite-rank change of law at each resolution without a uniform pointwise limit of the row multipliers.

At the short periods the volume can already be arbitrarily large. What cannot be done here is send the period to infinity at one fixed coupling, or exchange the short-period limit with the small-window limit at an exponential resolution. Linear small-window weight in this order of limits does not establish or refute a physical mass gap.
