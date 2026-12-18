# PE62. A logarithmic heat estimate from noisy Wilson rows

18 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-period62. Same-lineage working argument from [e4bcd773](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/e4bcd773), [PE60](period60.md) and [PE61](period61.md). No empirical or framework input, independent verification or claim of priority.

**Decision.** Estimate the probability of small accumulated prediction change on **one path** by (2). Both endpoint errors are now on the log scale, even when the affinity itself is exponentially small. At low precision the gauge estimate removes the $Nu^6$ remainder of PE60 (6). A flat replacement already pays at least order $Nu^4/\beta^2$ on the actual marginal. The middle estimate on the joint law is open.

## 1. Ordinary Wilson rows and full heat

Use the periodic isotropic four-dimensional pure SU(2) Wilson law with probability Haar and density proportional to $\exp(-\beta\sum_p H_p)$, $H_p=1-\tfrac12\operatorname{ReTr}U_p$, $\beta\ge2$. Let spatial side $n\ge8$ and time period $M\ge4$ both be even. Put $N=3n^3$, $V=Mn^3$, and $G=\log\operatorname{Tr}R^M$ for the full symmetric transfer with temporal integration, spatial half weights and $R=T/\|T\|$. Use its positivity and Perron properties as in [GA30](activation30.md). For the weak observations use the subset argument of [RC55 §3](rare55.md) with the partition estimate of [TT61 §5](tensor61.md).

Under $P$ let $X,Y$ be the actual spatial rows at $0,M/2$. Under $Q$ take the same two marginals independently. Read $X$ exactly, and $D_t=tY+W_t$ with independent standard Brownian motion on the $4N$ quaternion coordinates. Set
$$
 b_t=E_P[Y\mid X,D_t]-E_Q[Y\mid D_t],\qquad
 J=\int_u^S |b_t|^2dt,\qquad B=E_Q e^{-J/4},\qquad F=-\log B.
$$
The first conditional regenerates all missing links on a single circle pinned at $X$. The second uses a whole circle without this pin. Both use the *same* $D_t$. There are absolute $c,C,u_0>0$ such that for $0\le u\le u_0$ and $S\ge C\beta$,
$$
 \boxed{\quad F/6\ \le\ G\ \le\ 8 F+
 C N\left[u^4\left(\beta^{-2}+e^{-cn}\right)+(\beta/S)^2\right].\quad} \tag{1}
$$
The fixed-$u$ estimate permits any number of locally weak fields. It does not assert that their aggregate is negligible.

In particular for a growing allowance $h\to\infty$, $F=O(h)$ iff for some fixed $d>0$,
$$
                     Q(J\le d h)\ \ge\ e^{-d h}.                    \tag{2}
$$
Indeed $B\ge e^{-dh/4}Q(J\le dh)$ and $B\le Q(J\le dh)+e^{-dh/4}$. One may mix deterministic choices of $u,S$ **independent of the data** with uniform error bounds in (1), taking $-\log E B$ by the same two bounds on each $B$. A choice after seeing the path requires another estimate.

**Proof of the comparison.** Let $A$ be the raw affinity $\int\sqrt{dP\,dQ}$ and $A_S$ the affinity on $X,D_S$. The square root of the joint density is the kernel $K=T^{M/2}/\sqrt{\operatorname{Tr}T^M}$. Its norm is $\lambda=e^{-G/2}$, and the unit square root $h$ of either marginal satisfies $h(x)=\|K(x,\cdot)\|_2\ge\lambda\phi(x)$ for its nonnegative unit Perron vector $\phi$. Thus $\lambda^3\le A=\langle h,Kh\rangle\le\lambda$ by pointwise positivity and the norm. In particular even a level supported on a very rare stationary set counts.

Write $r_t=dP_{X,D_t}/dQ_{X,D_t}$. Conditional Brownian bridges contribute no likelihood. Under $Q$,
$$
 r_t=\exp(L_t-[L]_t/2),\qquad
 dL_t=b_t\cdot(dD_t-E_Q[Y\mid D_t]dt),\quad d[L]_t=|b_t|^2dt.
$$
The innovation is Brownian by its conditional mean and bracket. The formula follows by Itô on each log likelihood relative to the centered Brownian law, an average of $\exp(D_t\cdot Y-t|Y|^2/2)$ before the log. The signals are bounded, so the stochastic exponentials at finite $S$ have mean one. Write $\mathcal E(aL)=\exp(aL-a^2[L]/2)$ and use $\Delta L$ for the increment on $[u,S]$ with bracket $J$. Then
$$
 B=E_Q\!\left[(\sqrt{r_S})^{1/2}\mathcal E(-\Delta L)^{1/4}r_u^{-1/4}\right]
 \le A_S^{1/2}(E_Q r_u^{-1})^{1/4}.
$$
Conversely $\sqrt{r_S}=\mathcal E(2L_S/3)^{3/4} e^{-[L]_S/12}$, so $A\le A_S\le(E_Q e^{-[L]_S/3})^{1/4}\le B^{1/4}$. The lower bound of (1) follows. For the upper we prove
$$
 \log E_Q r_u^{-1}\le CN u^4(\beta^{-2}+e^{-cn}),\qquad
 A_S\le A^{1/2}\exp(CN(\beta/S)^2).                                  \tag{3}
$$
This use of Hölder prices the endpoints multiplicatively. An additive affinity error of inverse polynomial size could consume the entire signal in (2).

## 2. Weak observations and the cost of curvature

For a deterministic row $v$, form $Z_f=g_i v_f g_j^{-1}$ on each edge $f=ij$ with independent Haar vertex frames. Write $\mu_{v,t}$ for the law of $tZ+W_t$ and $m_v(d)$ for the posterior mean of $Z$ at $d$. Its frame density is proportional to $\exp(\sum d_f\cdot Z_f)$ since the lengths are fixed. For two rows let $\nu_t$ be the probability proportional to $\mu_{v,t}^2/\mu_{w,t}$ in density notation. Applying the preceding stochastic exponential identity to the two orbits and differentiating the second moment gives
$$
 \frac{d}{dt}\log\int\frac{\mu_{v,t}^2}{\mu_{w,t}}
 =E_{\nu_t}\|m_v(D)-m_w(D)\|^2 .                                    \tag{4}
$$
At zero the moment is one. At every edge the conditional density of $D_f$ given the rest under $\nu_t$ is a centered Gaussian of covariance $tI_4$ tilted by a function whose log gradient has norm $\le3$, by differentiation of the two orbit likelihoods. Thus conditional moments of $|D_f|^k$ are $\le C_k t^{k/2}$ for $0<t\le1$, comparing the tilt to its value at zero times $e^{\pm3|D_f|}$. This uniform conditional bound permits products over distinct edges without assuming independence.

We claim that under **any** field law with these conditional bounds, for $t\le u_0$,
$$
 \|(m_v(D)-m_{\mathbf1}(D))_e\|_{L^2}
 \le C t^{3/2}\left(e^{-cn}+\sum_p e^{-c\,{\rm dist}(e,p)} H_p(v)\right) . \tag{5}
$$
Here the sum is over the spatial plaquettes, and $\mathbf1$ denotes identity pins. Distances are in the cubic graph.

*Connectivity.* For fixed fields $d$ scaled by $0\le a\le1$ take two independent frame samples. Expand each edge weight as $e^{-|d_f|}+(e^{a d_f\cdot Z_f}-e^{-|d_f|})$ and mark the second term as open. Given the frames, the union of the two open sets has independent edge marks of probabilities at most $\min(1,4|d_f|)$. The covariance of two functions bounded by one on disjoint vertex sets is at most twice the probability of a connection. Indeed use half the product of the two copy differences. On disconnection, swapping the copies and their marks on all union components meeting the first set preserves the weight and reverses that product. Closed edges crossing the swap carry only the constant terms.

For a joint cumulant of at most six edge functions bounded by one, let $R_0$ be the maximum distance from the initial vertex of the first edge to another initial vertex. If $R_0>24$ split the list in two groups separated by vertex distance at least $R_0/6-2$, using components of the graph joining initial vertices at distances $<R_0/6$. This graph cannot be connected. Replacing every mixed moment in the finite partition formula by the product across the split gives zero cumulant by independence. Hence the absolute cumulant is bounded by $C$ times the connection probability just estimated. Sum over simple paths of length $l\ge R_0/6-2$. Each conditional connection bound along such a path has field $L^4$ norm at most $(C\sqrt t)^l$ by the conditional moment bound, with at most $12\cdot6^l$ paths from the supports. Taking $u_0$ small proves an $L^4$ bound $Ce^{-cR_0}$, also for smaller distances by boundedness. The same proof allows field-dependent local functions normalized to be bounded by one at each fixed field.

*Cancellation.* Gauge the pins using shortest paths from the initial vertex of $e$, and write the new pins as $\exp A_f$, $|A_f|=\theta_f\le\pi$. At distance at most $R_0<n/8$, the two root paths and the edge make a contractible walk. Commuting coordinate steps and erasing inverse pairs expresses its holonomy as at most $C(R_0+1)^2$ conjugated plaquettes within distance $C(R_0+1)$. The group distance triangle inequality and $\theta^2\le C(1-\cos\theta)$ give
$$
 \max_f\theta_f^2\le C(R_0+1)^4\!\sum_{{\rm dist}(e,p)\le C(R_0+1)} H_p(v)
$$
for edges in that ball. The orbit law is unchanged by gauging. Interpolate the pins by $\exp(\rho A_f)$, $0\le\rho\le1$. The first $\rho$ derivative of the posterior mean at zero vanishes for every $d$, since simultaneous conjugation of all pins leaves the orbit law unchanged and the conjugation average of every imaginary quaternion is zero.

In the field variable $a$, the mean at $ad$ through degree two is $a d_e/4$ for all unit pins. At zero field an odd incidence at any vertex kills a moment by a center switch. The only two-edge contribution repeats $e$, with Haar covariance $I_4/4$, and there are no triangles. Apply Taylor's formula twice in $\rho$ and three times in $a$ with integral remainders. To see all terms, write $U=\sum d_f\cdot Z_f$. The third $a$ derivative is the joint cumulant of $Z_e,U,U,U$. Each $\rho$ derivative differentiates one entry or appends $a\,\partial_\rho U$, by differentiating the log generating function. Expanding the sums therefore gives at most six entries, two powers of pin angles bounded by the maximum squared, and three to five explicit factors $|d_f|$. For each edge tuple the $L^2$ bound is at most
$C t^{3/2} e^{-cR_0}\max\theta_f^2$
by the cumulant bound and Hölder, including repeated fields. There are $O((R_0+1)^{15})$ tuples up to this distance. Sum the bound with the preceding curvature estimate, using $\pi^2$ at $R_0\ge n/8$ and reducing $c$. This proves (5).

Apply (5) to both pins in (4), square by weighted Cauchy, sum over $e$ and integrate. The resulting log moment is at most
$$
 C u^4\left(Ne^{-cn}+\sum_p [H_p(v)^2+H_p(w)^2]\right).
$$
Given $X$, the product-law row is a mixture of the first orbits with ordinary thermal pins $v$. The one-circle row is a mixture of second orbits with pins $w$ conditioned on $X$. This uses the separate gauge symmetry at the second time. Average the **moment** using convexity of $(x,y)\mapsto x^2/y$ and conditionally independent pins. Averaging $X$ restores ordinary thermal marginals to both. 

In RC55's subset argument one can use an absolute per-plaquette constant. For the **unnormalized** partition including the constant action terms, TT61 §5 gives
$\mathcal Z(\beta)=\beta^{-9V/2+3/2}(\log\beta)e^{O(V)}$
for $\beta\ge2$ with absolute constants. Thus $\mathcal Z(\beta/2)/\mathcal Z(\beta)\le e^{CV}$ for $\beta\ge4$, and for $2\le\beta\le4$ by $0\le\sum H_p\le12V$. The same four layer Hölder inequalities in RC55 give $E\exp[(\beta/12)\sum_{p\in A} H_p]\le e^{C|A|}$ for every subset, even at arbitrarily large $\log\beta/V$.

For $0\le a\le1$, $e^{aH_p^2}-1\le Ca\beta^{-2}e^{\beta H_p/12}$ by $H_p\le2$. Expanding over subsets gives $E\exp(a\sum H_p^2)\le \exp(CNa/\beta^2)$ on the spatial row. Cauchy between the two pin lists, shrinking $u_0$ if needed, proves (3) at the low end.

**Sharp cost of this reference.** For the ordinary noisy marginal $\mu_t$ and $0<t\le1$,
$$
 \log\int\mu_t^2/\mu_{\mathbf1,t}\ \ge\ D_{\rm KL}(\mu_t\Vert\mu_{\mathbf1,t})
 \ \ge\ cNt^4/\beta^2.                                             \tag{6}
$$
Choose a positive fraction of vertex-disjoint elementary squares of one orientation. On each take the scalar part of the oriented product of $\psi(D_f/\sqrt t)$, $\psi(x)=x e^{-|x|^2/2}$, using conjugation on reversed edges. The result is bounded by one. Gaussian integration gives conditional mean $(\sqrt t\, e^{-t/4}/8)^4(1-H_p)$ before averaging pins. The reference squares are independent. Under Wilson, $E H_p\ge c/\beta$ by conditioning on the other links of a single edge. Its spherical tilt has strength $r\le6\beta$. The expected projection is largest in the tilt direction and increases with $r$ by the variance derivative. At $r=6\beta$ the density of $z=r(1-\cos\theta)$ is proportional to $e^{-z}\sqrt{z(2-z/r)}$ on $[0,2r]$, so $E z\ge c$ by restricting to $[1,2]$. Pinsker on each square, entropy against a product and Jensen prove (6). This is a loss for a fixed flat reference, with no lower bound on dependence between the two physical rows.

## 3. Strong observations and six groups of rotations

Normalize each quaternion of $D_S$ to unit length. The resulting row is $Y$ with independent right rotations having law $(1+Z/\sqrt S)/|1+Z/\sqrt S|$ for a standard four-dimensional Gaussian $Z$. Call the smoothed raw laws $P',Q'$. The same operation on the full underlying circle or pair of circles will be used before taking marginals. Define $D_k(g,f)=\int (g/f)^k f$ for densities and integer $k\ge2$. These moments decrease under any common channel, by conditional Jensen.

At one rotated link the conditional density is $p(y)\propto e^{r a\cdot y}$ on the unit sphere with $|a|=1$, $r\le6\beta$. Let $A_i$ average that rotation on densities. For $2\le k\le66$ and $S\ge C\beta$,
$$
          \|A_i p/p-1\|_{L^k(p)}\le C r/S,\qquad
          D_k(A_i p,p)\le \exp[C(\beta/S)^2].                       \tag{7}
$$
Extend PE60 (7) as follows. For the rotation $g$ of angle $\theta$, let $y'=yg^s$, $0\le s\le1$, and $z=r(1-a\cdot y')$. Then
$$
 |\partial_s^2 p(y')|\le r\theta^2(1+2z)p(y'),\qquad
 \log[p(y')/p(y)]\le r\theta^2/2+\theta\sqrt{2rz}
 \le z/[2(k-1)]+C_k r\theta^2 .
$$
These follow from the tangent projection of $a$ and the geodesic formula. Change variables to $y'$ in the $k$-th moment. The ratio to power $k-1$ costs only $e^{z/2+C'_k r\theta^2}$. The remaining radial moment $E_p(1+2z)^k e^{z/2}$ is bounded by the density used in (6) for $r\ge1$, and by bounded support otherwise. Taylor's linear term averages to zero by inversion symmetry. Since $\theta\le\pi|Z|/\sqrt S$ by the chord bound, the integrated remainder costs $C_k r/S$. This includes $r=0$ by constancy. Conditional centering of $A_i p/p-1$ removes the linear term of the binomial expansion, proving (7).

Color each spatial link of $Y$ by direction and parity of the sum of its starting coordinates. Even side ensures that no plaquette contains two links of the same color. Conditional on the rest, the links of one color have a product law. Thus applying that color alone to the original full density $f$ costs $D_k(A_{\rm color} f,f)\le e^{CN(\beta/S)^2}$. For successive densities $f_i$ after the first $i$ colors, $f_0=f$, commutation and data processing bound $D_k(f_i,f_{i-1})$ by the same price. Cauchy gives
$$
 D_k(f_i,f_0)\le D_{2k}(f_i,f_{i-1})^{1/2}D_{2k-1}(f_{i-1},f_0)^{1/2}.
$$
Starting at $k=2,i=6$ needs orders at most $66$. Projecting to the rows, both $D_2(P',P)$ and $D_2(Q',Q)$ cost at most $e^{CN(\beta/S)^2}$. Finally
$$
 A_S\le A(P',Q')\le A^{1/2}D_2(P',P)^{1/4}D_2(Q',Q)^{1/4}
$$
by data processing and Hölder. This finishes (3) and (1). In particular the upper needs only polynomial terminal precision even to compare exponentially small overlaps.

**Trade constants for a larger interval.** The coefficient $8$ in (1) may be replaced by **any fixed $\kappa>2+\sqrt2$** with $C,c,u_0$ depending on it. Indeed for fixed integer $k\ge1$ the same log price in (3) controls $E_Q r_u^{-k}$. Use the convex perspective $x^{k+1}/y^k$ in the pin averaging. The multiplier in (4) is now $k(k+1)/2$ by Itô, and the conditional log tilt gradient bound is $2k+1$. At the other end choose any fixed integer $j\ge2$. Start the six-color recursion at $j$, using (7) up to order $2[1+32(j-1)]$, which requires only a larger fixed $C$. Hölder then gives $A_S\le A^{1-1/j}[D_j(P',P)D_j(Q',Q)]^{1/(2j)}$.

For $0<a<2-\sqrt2$ choose $k$ large enough that $b=1-a-a/(2k)>0$ and $a/4+a^2/(8b)\le1/4$. Such a choice exists since $a^2<2(1-a)^2$. Then
$$
 B\le E_Q[(\sqrt{r_S})^a\,\mathcal E(-a\Delta L/(2b))^b\,(r_u^{-k})^{a/(2k)}]
 \le A_S^a(E_Q r_u^{-k})^{a/(2k)} .
$$
The coefficient is $2/[a(1-1/j)]$, approaching $2+\sqrt2$ from above. No uniform endpoint constants as $a,j$ approach their limits are claimed.

## 4. Common observations and replication price

There is an unbiased nonnegative estimator with second moment at most $eB$. Put $l=S-u$, $a=\max(N,N^2 l)$. Given one outer $Q$ pair, generate Poisson points of intensity $a$ on $[u,S]$ independently of the observations. Read $D$ with the same underlying $Y$ and independent Brownian increments in time order. At each point make two independent pairs $(Y_1,Z_1),(Y_2,Z_2)$ of fresh posterior draws, the first entry with both $X,D_t$ and the second with only $D_t$. Use independent completions throughout, conditional on the common data. Put
$$
 \xi_t=(Y_1-Z_1)\cdot(Y_2-Z_2)/4,\qquad
 \widehat B=\prod_t (1-\xi_t/a).
$$
Each score has absolute value at most $N$ and conditional mean $|b_t|^2/4$. Expanding the Poisson probabilities given the continuous outer path gives conditional first moment $e^{-J/4}$ and second moment
$\exp[-J/2+\int_u^S E(\xi_t^2\mid X,D_t)\,dt/a]\le e^{1-J/2}$.
Using the same pair twice would pay conditional variance even at independence. New outer paths per point would exponentiate a mean, losing (2).

For $B\ge B_0>0$, $\lceil e/(B_0\eta\epsilon^2)\rceil$ independent trials suffice by Chebyshev for relative error $\epsilon$ and failure probability $\eta$. Each trial has two ordinary draws and $4al$ posterior draws in expectation. In the real-draw convention of [PE57 §3](period57.md) each costs at most $O(V)e^{69\beta\max(n,M)^3}$. Pin $X$ where required, use the unary spherical proposals of PE57 for $D_t$, then bisect all nonsingleton sides recursively. Assign links to their initial sites. A cell of maximal side $b$ has at most $24 b^3$ crossing faces, allowing two cuts per direction and three other directions. Accept the joined children with those Wilson factors in $[e^{-2\beta},1]$ or restart them. Along a descending branch the cubes of maximal sides sum to at most $(27/19)\max(n,M)^3$ since each side halves with rounding. This gives the stated bound by the geometric restart cost and a tree of $O(V)$ nodes. Generate Poisson times in order by exponential spacings. This price can be prohibitive even before the factor $1/B_0$.

## 5. Scaling, hidden directions and exact controls

Write $L$ for physical spatial side in fixed units. At $aM\sim C_*\log L$ the estimate of (2) with $h=L^{\delta+o(1)}$ and the error in (1) of order $h$ supplies the log heat input for GA30 when $0\le\delta<1$. Use $M=2u_{\rm GA30}$. For example choose $u\le \min(u_0,\sqrt\beta(h/N)^{1/4})$ and $S\ge C\beta\max(1,\sqrt{N/h})$. On the separate volume-first hypotheses of [AR60](array60.md) use its auxiliary cube $n$, spacing $1/m$, $L=n/m$ and $M=2u_{\rm AR60}$. With its last crossing, positivity, support, matching and $\beta+m^3\beta^{1/4}=o(\log L)$ inputs this would give the whole stated centered raw second-norm completion the rate $(3-\delta)/C_*$. Thus for its evolution $U$,
$$
 \frac{\|U(\tau)U(w)f\|}{\|U(w)f\|}\le e^{-(3-\delta)\tau/C_*}
$$
at every wait $w\ge0$, increment $\tau>0$ and nonzero denominator on that complement. The extension is by the spectral bound on the entire matched space. GA30 by itself uses differences and has a separate vacuum obligation.

At $n=4M$, $aM$ bounded above, $M\to\infty$, a separate sufficient seed is $\limsup F<\log(1+1/\sqrt{44})/(2+\sqrt2)$ with $u\to0$ and vanishing error in (1). Choose one fixed $\kappa$ inside the strict margin. Then $\operatorname{Tr}R^{2M}-1\le(e^G-1)^2\le1/44$, allowing [HD54 (1)](hard54.md) at period $2M$ with its fixed-coupling enlargement and separate limit hypotheses. An extra eigenvalue tending to one over $M$ steps forces $\liminf F\ge(\log2)/8$ here. At logarithmic duration, a single independent bit with energy $L^{-2}$ adds at most $\log 2$ to $G$ and can survive (2). Its spatially constant normalized centered reading violates AR60's vanishing spatial return. More explicitly a stationary two-state process with excited eigenvalue $z$ per half-period and rare equilibrium mass $\epsilon$ has thermal rare mass $[\epsilon+(1-\epsilon)z^2]/(1+z^2)$, by taking the diagonal of its squared transition. This tends to $1/2$ as $z\to1$ even if $\epsilon\to0$. Dropping the hidden state on its stationary price can erase the only obstruction.

**Harmonic control, including the path integral.** For a single non-Wilson oscillator take the stationary standard Gaussian transition of correlation $z=e^{-\tau E/2}\in(0,1)$ over half the physical period $\tau$. The Hermite generating function diagonalizes it with eigenvalues $z^k$, $k\ge0$. Squaring the symmetric kernel against its two stationary measures gives a Gaussian pair with correlation $\rho=2z/(1+z^2)$ by completing squares. Rescale both marginals to variance one. For the full integral $u=0,S\to\infty$,
$$
 G=-\log(1-z^2),\qquad
 B=(y(s)+y'(s))^{-1/2},\quad s=-\log(1-\rho^2),\quad
 y''=y'+y/2,\quad y(0)=1,\quad y'(0)=0.                               \tag{8}
$$
Indeed under $Q$, $D_t/(1+t)$ is Brownian at $h=t/(1+t)$, independently of $X$, by its Gaussian covariance. Gaussian regression gives $b_t=\rho(X-\rho D_t/(1+t))/[(1+t)(1-\rho^2h)]$. Thus $J=\int_0^{\rho^2}(X-W_v)^2(1-v)^{-2}dv$ with a standard Brownian $W$. At time $r=-\log(1-v)$ the process $(X-W_v)/\sqrt{1-v}$ has diffusion coefficient one and drift half its value. The expectation of the exponential of minus a quarter of its integrated square over duration $s$, started at $x$, is $y(s)^{-1/2}\exp[-x^2 y'(s)/(2y(s))]$. Substitution in the backward equation verifies it by Itô with bounded stopped values, since $y\ge1$ and $y'\ge0$. Average over standard normal $X$ to obtain (8).

Independent modes multiply $B$. For massless energies $2\pi |j|/L$ with $j\in\mathbb Z^3\setminus\{0\}$ at $\tau=C_*\log L$, order $(L/\tau)^3$ modes have $\tau E\le1$, each with $F$ bounded below by a positive constant. For $E=\sqrt{g^2+|2\pi j/L|^2}$, $g>0$, (8) gives $F=O(z^2)$ per mode as $z\to0$, hence in total $F=O_\epsilon((L/\tau)^3 e^{-(g-\epsilon)\tau})$ for $0<\epsilon<g$ by $E\ge g-\epsilon+c_\epsilon |2\pi j/L|$ and geometric sums. Finite products followed by monotone limits suffice. These controls distinguish the requested orders directly on the path test. The Wilson endpoint estimates have not been used on these oscillators.

**Next test.** On the actual pair of independent circles, bound the lower tail in (2) for the signed difference of posterior means on the remaining interval. A more localized target is a set of $X$ of probability $\ge e^{-dh}$ on which $Q(J\le dh\mid X)\ge e^{-dh}$. This suffices after doubling $d$, and (2) conversely supplies such a set with probability and conditional threshold at least $e^{-dh}/2$ by averaging. Retain the earlier observations even for $t$ near $S$. Equation (6) rules out globally charging all weak-precision changes to an identity orbit beyond its volume budget. Neither a middle upper, a last crossing nor nontrivial matching has been established.

## 6. Source checks and scope

I followed [the saved Alpöge record](reading-alpoge.md) separately from the OpenAI papers. In Levent Alpöge's [November account with Claude](https://alpo.ge/remark.pdf), pp. 1, 3 n. 4 and 4 items 8–10, 12, 14–16, the proposed roughly $\sqrt X$ definite-unitary lifts create multiplicity. Norm and level prices, divisibility, a seesaw producing one Bessel period across characters, and further averaging past a $2/3$ barrier are distinct parts of that outline. The author warns about the precision of the account.

I followed the **unofficial November mirror** further into two exchanges of integration. [IteratedThetaUnfoldingOfDoubleStepLastTwoSteps, 27–43][it] requires DoubleStep and LastLaw. The step passes the contracted test and remaining regularity to induction. For the last case, [DoubleLiftPeriodRankZeroFubiniCompactQuotient, 20–50, 89–128, 136–159][last] removes the rank-zero flag term by testing columns and using unit volume. The triple exchange assumes bounded continuous factors on three finite restrictions with second-countable Borel spaces. The invocation supplies finite fundamental volumes by cocompactness and bounds both Weil factors. In [DoubleStepEqTwoThetaColumnLifts, 27–52, 81–144][pair], the core bound uses a compact image and rational substitution. The exchange uses restricted finite measures, a continuous integrand and a product bound. The last contraction then invokes product compatibility for the supplied Weil data. [UnfoldingsOfChain, 23–28][chain] assembles these laws. These checks explain the common integration variables. They do not derive a uniform norm budget over all chains or the full character-independence argument.

The **December Alpöge–Anonymous–Claude** [distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's verification report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) concern separate projects. The latter records Lean 4.34.1 and Mathlib d13f23b7. ExtendedRiemannHypothesisProvedB asserts that for each number field there is an entire extension of $(s-1)\zeta_F(s)$ from $\Re s>1$ with every zero in $\Re s>0$ on $\Re s=1/2$.

In the **unofficial December mirror** I traced the common-prime step in [M05796, 28–57, 96–121][d1] through the following dependencies.

* The Galois field host supplies selected places over the allowed primes, and the whole averaging support must lie there, [M33057, 14–28, 41–53][d2]. The injection at M05796:41–44 retains the factor $\#D$ in the weighted exceptional price. M05796:106 needs the **sum** of two prices strictly below one.
* [M04735, 48–76][d3] requires nonnegative weights supported on primes at least seven, mass one, $\Lambda>0$ and weights $\le\log p/\Lambda$. [M60972, 31–55][d4] adds the exceptional weights by a pointwise indicator inequality then finite induction. [M51302, 32–94][d5] uses nonnegativity and a positive threshold for the log-weighted Markov bound. Its stronger averaging lemma selects a good prime of cost $\le B/(1-\epsilon)$ from a nonnegative cost of weighted mean $\le B$ when the exceptional mass is at most $\epsilon<1$.
* [M51302, 101–165][d5] constructs log weights on $[x,4x]$ for $x\ge10^6$. [M52725, 11–101][d6] uses two Chebyshev bounds, $x^{1/8}\ge5$ and a split at $\lfloor x\rfloor$ to supply $\Lambda\ge x$. This mass construction alone does not enforce the field host's allowed-prime condition.

The analogues used here are conditioning on a common display, retaining the cost of a change of law, and accounting for *all* replicated factors. The arithmetic results are not premises of (1). Neither mirror was byte-compared with official archives, no Lean replay was made, and no dependence of the final theorem on every auxiliary lemma is asserted.

For related methods see Yu. M. Kabanov, R. Sh. Liptser and A. N. Shiryaev, [Lemma 3.3, Theorem 3.1 and §6](https://link.springer.com/content/pdf/10.1007/BF00366270.pdf#page=7) on Hellinger processes, and Alberto Gandolfi, [Theorem 3.1 and Corollary 3.2](https://arxiv.org/pdf/1804.04247#page=12) on covariance by two-copy connectivity. Here the Gaussian exponential comparisons and the continuous-frame swap were derived directly. The branch record and earlier PE60–61 were searched for overlap. Default-branch code and open PR searches for “Wilson Hellinger bracket”, “Wilson gauge disagreement percolation”, “Wilson Gaussian cluster affinity”, “Wilson colored smoothing”, “Wilson gauge orbit Rényi” and “Wilson martingale Hellinger score” returned no matches.

Run [period62.py](period62.py) with Python 3 and NumPy for the accompanying algebraic and floating-point checks. It sums the scalar square response over a finite quaternion subgroup exactly, checks the six moment comparisons on a binary ring and the conditional Poisson moments on two intervals, and compares (8) with Gaussian determinants at two meshes. The subgroup reproduces the relevant second moment, with no identification of the full Haar law. No simulation of Wilson heat or conclusion from a fit enters.

[it]: https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/IteratedThetaUnfoldingOfDoubleStepLastTwoSteps.lean#L27-L43
[last]: https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/DoubleLiftPeriodRankZeroFubiniCompactQuotient.lean#L20-L159
[pair]: https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/DoubleStepEqTwoThetaColumnLifts.lean#L27-L144
[chain]: https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/UnfoldingsOfChain.lean#L23-L28
[d1]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M05796.lean#L28-L121
[d2]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M33057.lean#L14-L53
[d3]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M04735.lean#L48-L76
[d4]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M60972.lean#L31-L55
[d5]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M51302.lean#L32-L165
[d6]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M52725.lean#L11-L101
