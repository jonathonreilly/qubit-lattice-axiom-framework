# PL321. Positive local Wilson pins for a proposed continuum match

31 December 2026 UTC. Same-lineage working deduction with [finite controls](matching321.py). Use the supplied four-dimensional isotropic SU(2) Wilson law, probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face. The annulus input is [SH229 §1](shell229.md) including its heat premise, in the form [PS237 §3, (7) and smaller enlargement](polynomial237.md). Unlike the singular-vector list there, the list here consists of actual boundary conditions. In a spectral test the same list indexes both conditional row draws and reflected vectors. No empirical or independent verification is claimed.

## 1. One positive mixture before choosing any phase

For a closed four-cube of lattice radius $r$ let $X$ be its whole link record and $S_a$ the tangential links at radius $a$. Take $\beta\ge2$, any growing $h\le r$, $b=\lfloor h^{14/17}\rfloor$, $L=\lfloor h/b\rfloor$, $d=Lb+2$, $Y=S_{r+2d}$. Fix $c>0$ and write $\xi=e^{-c\beta r^3}$. There are $N$ values $z_i$ of $S_{r+d}$, with positive probability weights $\alpha_i$, such that
$$
 \log(1+N)\le C_c\beta r^3 h^{-3/17},\qquad
 \left|\log\frac{d\sum_i w_i(y)p_i}{dp_y}(x)\right|\le\xi.           \tag{1}
$$
Here $p_y$ is the true normalized filling law of $X$ given $Y=y$, and $p_i$ its true filling law given $S_{r+d}=z_i$. All bounds hold for every $x,y$. The same rule works for every Wilson DLR law and on tori enclosing the cube with its incident faces. The weights $w_i(y)$ use finite fillings alone.

**Proof.** For $a<a'$ write $K_{a,a'}(v,u)$ for the probability density of $S_a=u$ given $S_{a'}=v$ against product Haar. Disjoint inside and outside faces given the intervening surface imply composition of these kernels in radius. Every such kernel in the displayed annulus lies in $[e^{-D},e^D]$, $D=C\beta r^3$, since varying the inner links affects at most $C r^3$ faces, including in the normalized filling. These are continuous densities by compact integration of the positive Wilson weights.

Put $A(z,u)=K_{r,r+d}(z,u)$ and $B(y,z)=K_{r+d,r+2d}(y,z)$. For each, remove a unit layer at either end so that the intervening kernel $T$ has width $Lb$. By PS237 (7) and its smaller enlargement,
$$
              \log\sum_j s_j(T)^{2/L}\le C\beta r^3 h^{-3/17}.
$$
Indeed the radii are comparable to $r$. The two endpoint and Haar norm changes cost $O(\beta r^3/L)$ in this log sum. Each width-$b$ factor in SH229 (3b) contributes at most $C\beta br^2+C\log(1+\beta)r^3 b^{-3/14}$ after the geometric mean. Truncate $T$ below singular value $\exp(-M\beta r^3)$, with $M$ sufficiently large depending on $c$. The log of one plus the retained rank costs at most the same order, because $2M\beta r^3/L$ is allowed. Restoring both unit layers makes the pointwise error at most $e^{2D-M\beta r^3}$ by testing the operator error against their columns and rows in Haar second norm. The restored finite sums $A_0,B_0$ have continuous real factors. Increase $M$ so the errors are at most $\xi/32$ relative to $A,B$.

Choose a positive probability quadrature exact on all products of the middle factors of $A_0,B_0$. The vector of integrals lies in the compact convex hull of their joint range. Removing affine dependencies gives a list of size at most one plus the product of the ranks, as in [PC312 §2](positive312.md). This proves the size bound. By positivity and the two relative errors,
$$
 \left|\log\frac{\sum_i\alpha_i B(y,z_i)A(z_i,u)}
                       {\int B(y,z)A(z,u)\,dz}\right|\le\xi/2.
$$
Integrating in $u$ gives $|\log g(y)|\le\xi/2$ for $g(y)=\sum_i\alpha_i B(y,z_i)$. Set $w_i(y)=\alpha_i B(y,z_i)/g(y)$. These are gauge invariant on $Y$, since vertex gauges there extend by identity on the disjoint middle surface and the integrated links can be changed accordingly. Filling $X$ inside $S_r$ given $u$ is common to all terms, proving (1).

For any exterior law, attach a random label $I$ with probabilities $w_i(Y)$. The law of $Y$ and all exterior links given $I=i$ differs in log density by at most $\xi$ from the **actual** law given $S_{r+d}=z_i$. Indeed the latter tilt is proportional to $B(Y,z_i)$, the former to $B(Y,z_i)/g(Y)$. Use the continuous disintegration just given, even at a specified pin. This statement concerns the exterior only. Conditioning must retain the original mixture of phases reweighted by the pin.

## 2. The whole missed subspace from a finite matrix

Use [MC239 §§1–2](match239.md) and [SH229 §§2–3](shell229.md) for the unselected buffered construction and its reflection, cone and low-energy inputs. Take stationary time with both spatial half actions, integrated time links and actual Perron divisor on each periodic spatial side. Then take the local spatial limit at fixed inverse spacing $m$, then a common free ultralimit $\omega$ on the chosen tuning $\beta\asymp\log m$. Use all raw second-norm bounded families with positive physical buffers. Fix an integer $K\ge4$, $r=\lceil Km\rceil$, $h=\lfloor r/\log r\rfloor$, and an inner near-face separation $n=2\lceil K^2m/2\rceil$ between a cube and its time reflection. The enlarged cubes remain separated by $n-4d$ steps, with $(n-4d)/m\to K^2$. Thus the rule has $\log(1+N)=o(m^3)$ and costs vanishing physical width.

Let $B_X$ send a raw reading of $X$ to its reflected vector and $B_{\rm out}$ do the same for the enlarged cube. Use the actual law, $a_i=Ew_i(Y)>0$, and the column map
$$
 U_i=[w_i(Y)/\sqrt{a_i}],\qquad
 M_{ij}=(U^*U)_{ij}=\frac{E[w_i(Y)w_j(\theta Y)]}{\sqrt{a_i a_j}} .
$$
Here $\theta Y$ denotes the reflected counterpart with time links reversed. Use the reflected list there. For **every** orthogonal projection $Q$ on the reflected space,
$$
 \boxed{\quad
 \|QB_X\|\le e^{\xi/2}\|QU\|+e^\xi-1,\qquad
 \|QU\|\le\|QB_{\rm out}\| .
 \quad}                                                           \tag{2}
$$
For the second inequality, the raw map $v\mapsto\sum_i v_i w_i(Y)/\sqrt{a_i}$ is contractive by conditional Jensen. Also $U\sqrt a=\Omega$, the unit constant. For the first, the conditional mean of a raw unit $f(X)$ given $Y$ represents the same reflected vector because every reflected test is exterior. Replace that mean by $\sum_i w_i(Y)p_i f$ at raw second-norm cost at most $e^\xi-1$ by (1) applied to $|f|$ and conditional Jensen. The coefficient vector $\sqrt{a_i}\,p_i f$ has squared norm at most $\sum_i a_i p_i|f|^2\le e^\xi$. This works on rare normalized events with no inverse probability. Apply it to a whole word satisfying the raw norm premise. The estimate applies after every additional delay by contractivity, without separately normalizing tiny outputs.

Let $W$ be a proposed closed limiting span containing the constant and invariant under every time semigroup element. Take countably many buffered representative families spanning it, with linearly independent finite prefixes after discarding limiting dependencies, and repeat the final span in the finite case. Raw second norms may be uniformly bounded separately for each family. With $V_J$ the cutoff column map of a prefix, write $G_J=V_J^*V_J$, $C_J=V_J^*U$ and set
$$
 \lambda_K(W)=\lim_{J\to\infty}\lim_\omega
       \lambda_{\max}(M-C_J^*G_J^{-1}C_J).
$$
Use the inverse only on the large set where it exists, for each **fixed** $J$. The residual matrix is $U^*QU$ for projection off this prefix. It needs no inverse of the growing pin Gram. For $W=\mathbb C\Omega$ the tested value is the second eigenvalue of $M$, padded by zero. Then
$$
 \boxed{\quad
 \inf\operatorname{spec}(H|_{W^\perp})
       =\lim_{K\to\infty}-K^{-2}\log\lambda_K(W).
 \quad}                                                           \tag{3}
$$
Use $+\infty$ for empty spectrum and $-\log0$. Totality is equivalent to zero at unbounded $K$. A missed invariant gives $\liminf_K\lambda_K(W)>0$. Without one, $\lambda_K(W)=O(K^{-2})$. For $W=\mathbb C\Omega$ a second invariant even gives $1-O(K^{-2})$ as a lower bound.

**Proof.** At fixed $K$ the iterated limit is the supremum of squared limiting distances to $W$ for all unit coefficient families of $U$. One direction follows by finite projection. Conversely let the prefix tend to infinity sufficiently slowly along $\omega$ that its inverse exists and its maximal value is at least $\lambda_K(W)-o_\omega(1)$. Intersect the finitely many requisite good sets through each integer $j$ and impose $m\ge j$ as in MC239 §2. Maximizers at that prefix have at least the same distance to every fixed earlier span. The raw representatives are contractions in the enlarged cube. Retain any fixed positive physical buffer $a<K^2/2$ and put the remaining delay on $W^\perp$, reducing by self-adjointness. This bounds $\lambda_K(W)$ by $e^{-(K^2-2a)g}$ for the indicated edge $g$, then let $a$ decrease to zero. If there is no missed invariant, the positive-energy part alone bounds the squared distance. The $O(K^{-2})$ estimate is [MT200 (6a)](match200.md) as applied in SH229 §3 with enlarged width $O(Km)$.

If $g<E<\infty$, some raw-normalized buffered generator has squared weight $w>0$ below $E$ in $W^\perp$ by totality. Keep its original buffer in the reading and embed it after an extra delay $n/2$ in the inner cube for every large $K$. Equation (2) gives $\lambda_K(W)\ge w e^{-EK^2}$. A missed invariant uses its own weight instead, with exponential factor one. For the constant alone, SH229 §3 gives the stronger lower by spatial averaging in the inner cube, and (2) transfers it. This proves (3) and the totality assertion. A collapsing sign and a simple-vacuum gapless spectrum require separate controls.

**A nonstatic test with the same list.** Use the same $Y,w,a$ at enlarged near-face separations $n-4d$ and $2n-4d$. Denote the corresponding matrices by $M(n),M(2n)$. The difference is $U^*(I-R^n)U$ for the positive normalized reflected transfer $R$ at this cutoff. Put
$$
 \lambda_K^+=\lim_\omega\lambda_{\max}(M(n)-M(2n)).
$$
Then (3) holds with $\lambda_K^+$ and the bottom on the orthogonal complement of the entire kernel. Indeed (2) used only that $Q$ was a contraction, so apply it with $(I-R^n)^{1/2}$. The upper uses the buffered delay after taking the cutoff limit, since $1-e^{-K^2 H}$ kills the kernel. For any $E$ above a finite positive-sector bottom there is a generator with weight $w>0$ in some $[\epsilon,E]$, $\epsilon>0$. Its lower is $w e^{-EK^2}(1-e^{-\epsilon K^2})$. Thus a positive value for some fixed $K$ detects a nonstatic state. For specifically marked words, the same coefficients in (2) preserve their entire reflected Gram up to $O(\xi)$ entrywise for raw unit words, by Cauchy. One can place separate enclosing cubes and apply the vector replacement to each word, retaining its buffer. This provides neither the actual marked limits nor an interacting field identification.

## 3. Conditional draws without a least-label penalty

Draw labels independently given the two reflected $Y$ records, with the indicated probabilities on each. Put $P_{ij}=\Pr(I'=j\mid I=i)$. Then
$$
 M_{ij}=\sqrt{P_{ij}P_{ji}} .                                       \tag{4}
$$
Indeed the joint mass $a_i P_{ij}$ is symmetric. For row $i$ it suffices to draw the true field conditional on the **one** middle pin $z_i$ and sample the opposite label from its outer record. The resulting row $\widetilde P_i$ differs in log probabilities by at most $\xi$ from $P_i$, by §1, since the opposite record lies in the exterior. Exact conditioning on a specified pin means the canonical continuous tilt, not waiting to see that pin in a sample. On finite spatial sides first use the stationary law. The conditional probabilities converge in the local spatial limit at fixed cutoff because they are ratios of expectations of bounded continuous local functions with positive denominator. This does not bound how large a side is needed.

From $s$ independent such draws per row, let $\widehat P$ be the empirical row table and $\widehat M_{ij}=\sqrt{\widehat P_{ij}\widehat P_{ji}}$. At failure probability at most $\zeta\in(0,1)$,
$$
 \|\widehat M-M\|
 \le e^\xi-1 + 2\sqrt{N\log(2N^2/\zeta)/s}.                        \tag{5}
$$
Indeed the population change in (4) is dominated entrywise in absolute value by $(e^\xi-1)M$. For a stochastic table $T$ use the isometry $A_T e_i=\sum_j\sqrt{T_{ij}}\, e_i\otimes e_j$. Compressing the swap gives its symmetric matrix (4) even if $T$ is not reversible. The norm error in the compression is at most twice the largest Euclidean row error of the square roots by the disjoint first indices. For one empirical frequency $\hat p$ of parameter $p$,
$\Pr(|\sqrt{\hat p}-\sqrt p|>u)\le2e^{-su^2}$.
Optimizing the exponential moment $(1-p+p e^t)^s$ at a tail threshold $q$ gives exponent $sD(q\Vert p)$ for binary relative entropy, at least $s(\sqrt q-\sqrt p)^2$ by applying $-\log x\ge1-x$ to the square roots of the two likelihood ratios. Deterministic endpoints are immediate. A union bound proves (5). The empirical matrix need not be positive semidefinite. The ordered eigenvalue error still obeys (5) by the variational principle. Use two such tables for the difference, adding their errors and failure bounds.

**Removing the pin bias.** With exact evaluations, accept the middle-pin draw with probability $e^{-\xi/2}/g(Y)$ before sampling the other label. This probability lies in $[e^{-\xi},1]$, and the accepted tilt is exactly the one given $I=i$ by §1. Fresh independent attempts cost at most $e^\xi$ in expected count per accepted draw. With this version remove the term $e^\xi-1$ in (5) and the pin bias below. The filling error (1) remains.

For a fixed candidate prefix with bounded representative marks $F_j$,
$$
                (C_J)_{ji}=\sqrt{a_i}\, E[\theta F_j\mid I=i],
$$
including conjugation in the reflection. These conditional expectations use the same exterior draws with bias bounded by $(e^\xi-1)\|F_j\|_\infty$. Use additional ordinary unconditioned draws for $G_J$ and $a$. For $0<\eta<1$,
$O_J(N\eta^{-2}\log(2N(J+1)^2/\zeta))$ independent draws **per row**, and the same number of ordinary draws, suffice for operator error $O_J(\eta+\xi)$ in the projected matrix at failure probability $\zeta$, for sufficiently small $\eta+\xi$ on the set with bounded prefix inverse. Indeed the same frequency bound gives Euclidean error $O(\eta)$ on $\sqrt a$. Bounded sample means for the prefix Gram and the conditional means have simultaneous entry error $O_J(\eta)$ by the exponential moment estimate for bounded variables and a union bound. For example, rescale a real coordinate to $[0,1]$, use convexity to majorize the moment by the Bernoulli moment of the same mean, and use $|\sqrt q-\sqrt p|\ge|q-p|/2$. Treat imaginary parts separately. Multiplying each column of conditional means by $\sqrt{a_i}$ makes their squared errors summable at cost $\sum_i a_i=1$. The inverse perturbation identity on the fixed prefix completes the estimate. Constants may depend on that prefix and conditioning. The population statement in (2) has no bounded-mark restriction.

For fixed tolerances and $J$, the logarithm of this total independent draw count is $o(m^3)$. This counts $Ns$ independent conditional experiments, with the stated expected overhead if rejection is used. It supplies no cost bound for producing the pin list, evaluating the weights, sampling the unselected pinned field, or resolving exponentially small margins with fixed absolute tolerance. Shared samples for a data-selected list require new uniform estimates or independent validation. At the population level enlarging a separation costs no additional approximation error. The finite sample guarantee is for each prescribed experiment and does not apply simultaneously over unbounded choices of delays.

## 4. Discrimination and sources

For a reset chain with prior $(1-p,p)$ and retention $\rho^n$, exact labels give (4) with eigenvalues $1,\rho^n$ for every $0<p<1$, even as $p\to0$. At $\rho=e^{-\mu/m}$ the limiting second value is $e^{-\mu K^2}$. For $\mu>0$ this gives a positive edge, while $\mu\to0$ gives a second invariant. All uniformly bounded centered readings of the rare bit have vanishing norm as $p\to0$. Retaining a second, observed factor and discarding this one gives identical readings there in both cases. For the increasing independent reset bits of MC239 §4 at energies $1/j$ with the $K$ record seeing the first $K$, the second value is $e^{-K}$. The union of the finite records is dense by construction and their reducing centered parts have no invariant, while the edge is zero. These are abstract comparisons, not Wilson claims.

Compared [PS237 §3](polynomial237.md), [MC239 §§1–4](match239.md), [AP233 §1](pins233.md), [PC312 §2](positive312.md) and [SB320 §§4–6](bridges320.md). Unlike a rule spanning the spatial row, (1) uses only a local annulus with a prior-independent choice of pins. GitHub main and open PR searches for “Szegedy discriminant”, “positive shell cubature” and “Wilson hidden vacuum” gave no matching argument in the returned results. No novelty inference. For (4) see Mario Szegedy, [*Spectra of Quantized Walks and a $\sqrt{\delta\epsilon}$ rule*](https://arxiv.org/pdf/quant-ph/0401053), §4 Definition 2 and the Gram calculation after (3), §6 display (6). For the swap and detailed balance compare Pedro C. S. Costa, Mauro E. S. Morales, Dong An and Kaur Kristjuhan, [*Adiabatic tracking and geometric schedules for classical and quantum Gibbs-state preparation*](https://arxiv.cnoctave.top/pdf/2610.06268), mirror copy §IX p. 22, (124)–(129), using the transposed stochastic convention. The argument above derives the compression directly. No quantum runtime or adiabatic input is used.

**Decision.** Bound the second eigenvalue of (4) away from one along unbounded $K$ for vacuum simplicity, and compare the residual matrix (3) with the same proposed physical words at successive cutoffs. The Wilson upper, nonzero interacting match, totality of that specified family and physical edge are open. A positive edge here would refer to the full buffered limit on the stated inputs. It would not assert uniform loss on every independently normalized cutoff survivor at arbitrarily late waits.
