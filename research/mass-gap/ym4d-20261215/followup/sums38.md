# SU38. What a collection of separated rectangular loops can see

16 December 2026 UTC. OpenAI GPT-6.3 Astra at max, sums38. Working argument with finite diagnostics. Lead37 integrated after additional same-family reading by dncheck38, both OpenAI GPT-6.3 Astra at max. Same family, no independent or formal verification. The Wilson action, Gaussian observation, calibration and any continuum identification are supplied specifications. No physical value is inferred from a measured coupling.

## 1. An estimate on every slow input

Use the ordinary isotropic four-dimensional Wilson SU(2) Perron cylinder, even spatial side $n\ge4$, $\beta\ge2$, $a=1/m$, and true normalized physical transfer $R$, $H=-m\log R$. Let $X$ be the spatial links. Use the [TH37 §1](theta37.md) observation
$$
 A(X)=\mathbb E g(X+G/\sqrt z),\qquad z=\beta/m,\qquad |g|\le1
$$
with independent standard real Gaussian coordinates for the unit quaternions. Require $A$ gauge invariant. The links **used by $g$** form $K$ vertex-disjoint rectangular boundaries with side lengths $a_i\le s_i<n$. The function $g$ may couple all the loops and may normalize its read links as in [PA37](pairs37.md). Define $c=A(\boldsymbol 1)$ on the flat identity array, $D_i=|1-U_{\partial i}|^2$, $p_i=2(a_i+s_i)$ and $P_E=1_{[0,E]}(H)$. Then
$$
 |A(X)-c|^2 \le C\sum_i (zD_i/p_i)^2,\qquad
 \|(A-c)P_E\|^2\le C e^{E/m}\sum_i(a_i/m)^2.                     \tag{1}
$$
The second norm is operator norm with multiplication on the left. It uses [RA37 (1)](angle37.md). For every unit $f=P_E f$, the same squared upper bound holds on $R^j f/\|R^j f\|$ for **every** $j\ge0$. Neither the size of its support nor the denominator is charged. The estimate concerns the insertion on a slow input. It gives no relative estimate after one normalizes the small output itself.

For the pointwise proof orient each loop cyclically. Reversing links is an orthogonal operation on ambient quaternion data. If the ordered holonomy has angle $\theta\in[0,\pi]$, let $h$ be a $p$th root with angle $\theta/p$ for that loop. Choose any axis for a central holonomy. Gauge all the links of this cycle to $h$ by $b_{j+1}=h^{-1} b_j X_j$, $b_0=1$. The gauges close since $h^p=\prod_j X_j$. Then conjugate each whole cycle independently by Haar. Disjoint vertices allow the gauges simultaneously. Gauge invariance of the **mean** $A$ suffices. Thus its difference to $c$ is bounded by testing $g$ between two product observation laws, mixed shifts and identity, with no independence hypothesis on the Wilson fields.

For one loop whiten and subtract the identity mean. The shift $d$ consists of $p$ copies of $\sqrt z(h-1)$ after random conjugation. With $u=zD/p$ one has
$$
 \|d\|^2\le z\theta^2/p\le (\pi^2/4)u,\qquad
 \|\mathbb E d\|^2=zp(1-\cos(\theta/p))^2\le C u^2/(zp).
$$
The last factor would be harmful for $z$ tiny. For now assume $zp\ge1$ on each loop. The Gaussian density ratio has squared centered norm $\mathbb E\exp(d\cdot d')-1$ for independent conjugations. The linear term is $\|\mathbb E d\|^2$. The rest is bounded by $C u^2$ for $u\le1$. Tensorizing the one-plus-divergences and using Cauchy gives the first bound when $\sum_i u_i^2\le1$. Otherwise use $|A-c|\le2$. The **small-$z$ qualification is removed below**. For the second estimate at $zp_i\ge1$, the positive exponential in RA37 bounds $\|R^{1/2}D_i^2 R^{1/2}\|$ by $C(a_i s_i/\beta)^2$. Compress by $R^{-1/2}P_E$ on either side. This gives (1).

To cover all $z$, keep the above construction on $zp_i\ge1$. On a remaining loop $zp<1$, average the observation means over **independent vertex gauges** at both the identity and actual array. Both Gaussian mixtures have density at least $e^{-zp/2}$ against the zero-mean noise by Jensen, after whitening. Their difference vanishes to first order in $\theta$ at zero by conjugation. Here is a bound with the necessary powers of $p$. For one component choose $h=\cos(\theta/p)+J\sin(\theta/p)$ with a fixed unit imaginary $J$. Write the law of the whitened mixture relative to zero noise as the Gaussian exponential averaged over the vertex gauges. In its degree-$k$ Hermite component the squared norm of the difference equals
$$
 \frac{z^k}{k!}\left\|\mathbb E_b[(bX)^{\otimes k}-(b\boldsymbol1)^{\otimes k}]\right\|^2 .
$$
Here $bX$ means the transformed array and $X$ is the constant $h$ array. This identity also follows by expanding the Gaussian density pairing $e^{d\cdot d'}$. For any ordered tuple of $k$ edge labels omitting even one edge, the tensor term vanishes identically since the remaining forest can be gauged to identity. The averaged tensor on a specified list is even in $\theta$ by a common conjugation reversing $J$. Its second derivative has norm at most $k^2/p^2$ by the product rule. Thus summing the $p^k$ lists gives squared difference at most
$$
 C\theta^4 p^{-4}\sum_{k\ge p}(zp)^k k^4/k! \le C\theta^4 z^2/p^2
$$
since $p\ge4$ and $zp<1$. The lower density bound converts this to chi-square against the identity mixture. These additional independent gauge choices on the small loops do not alter either expected read. This proves (1) throughout. A fixed-axis comparison without conjugation can instead have a first order $u$ cost in the squared norm of the likelihood difference.

For a fixed number of ordered insertions of such means with arbitrary nonnegative transfer powers between them, replacing each by its flat constant costs at most the sum of the square roots of the corresponding operator bounds on $P_E$. Telescope from the right, so every factor to the right is a scalar or a power of $R$. For example this controls the two-time product of [SE37](sensitivity37.md) even on normalized slow inputs when $\sum_i a_i^2=o(m^2)$ and $E$ is fixed. The noise is used in defining each mean separately. A common draw reused across distinct readings would be a different observable.

## 2. Full-sized loops at the same calibration

Take the [CE37 §1](coexist37.md) sides and the first crossing of PA37 (P3) under its stated inputs, so $c_q m^3\le\beta\le m^{18}$. Suppose $s_i\le C_0m$. In the actual stationary law,
$$
 \|A-c\|_2^2\ \le C (\log(2m))^b K m^{-1/2}                       \tag{2}
$$
for some fixed $b$. This includes loops whose two sides both have fixed positive physical sizes. It need not hold in an arbitrary endpoint density.

Indeed use the reduced-scale fourth moment of [CT34 §6](collar34.md), lines 116–123, on the ordinary torus with even time period at least $n$, then let that period tend to infinity with cutoff fixed. Write $\lambda=\sqrt\beta$, $v$ the dyadic floor of a small constant times $\min(n,\sqrt\lambda)$. Then $v\gtrsim_q m^{3/4}$. With logarithmic factors suppressed, each rectangle of longer side $s\le v$ has $\|\lambda(1-U)\|_4\lesssim\sqrt s$. For $s>v$ tile it by at most $C(s/v)^2$ smaller rectangles. The large chord is at most the sum of the small ones by successive joins, conjugation and unitary invariance. Consequently
$$
 \|z D_i/p_i\|_2 \lesssim m^{-1}\max(1,(s_i/v)^3)\lesssim_q m^{-1/4}.
$$
This is the subdivision used in [H37 (4)](heat37.md). Apply the pointwise bound in (1). No independent Wilson samples or rectangular tail under a tilted law have been used. The same estimate, up to a fixed factor, holds for fixed products and their space or time averages of coefficient absolute sum at most one by telescoping in the raw stationary norm. In particular for $K=O(m^{1/2-\varepsilon})$ every such bounded word loses its centered norm in the limit, including the shared-rate test. This loss cannot establish a gap. The PA37 crossing itself retains a filtered excitation and uses an overlapping three-dimensional network, outside this geometry. Equation (2) also leaves open unbounded magnifications of the vanishing reads, jointly observed dense transverse sheets and unsmoothed Wilson loops.

### 2a. Shared vertices and shared edges

The following addition is due to dncheck38. Allow any arrangement of $K$ coordinate rectangles of side lengths at most $C_0m$. Split their union at corners, intersections and endpoints of collinear overlaps, identifying duplicate links. There are $S=O(K^2)$ straight paths after splitting, each of length at most $C_0m$. Suppose $SC_0m<n$. On the same CE37 law,
$$
 \|A-c\|_2^2 \le C(\log(2m))^b S^{10} m^{-1/2}.                     \tag{2a}
$$
In particular every **fixed** finite arrangement, or $K=O(m^{1/40-\epsilon})$, still becomes constant in the raw stationary norm. The stronger disjoint bound (2) should be kept where applicable.

First average the observation function over all site gauges. This keeps the same convolution at physical arrays, since the Gaussian noise is isotropic and $A$ is gauge invariant there. The ambient convolution $B$ is now gauge invariant everywhere. Its Hessian has operator norm at most $Cz$ by Gaussian integration against the centered quadratic of two unit projections. At the identity each edge gradient is radial by simultaneous conjugation. The central flip at one endpoint reverses that edge gradient by covariance, and moves at most six links by at most two each. Thus its magnitude is at most $Cz$ by the Hessian bound. For complex readings apply this separately to both parts. Since $\mathrm{Re}(X_e-1)=-|X_e-1|^2/2$, Taylor gives
$$
 |A(X)-c|\le Cz\sum_e |X_e-1|^2
$$
in every gauge, with no dimension cost.

Choose a minimum spanning forest of the split graph with path lengths as weights. Gauge each tree path to identity. For a remaining path of length $\ell$ its fundamental cycle traverses only tree paths of length at most $\ell$, by exchange in a minimum tree. With endpoint gauges fixed, distribute the residual path holonomy as an $\ell$th root on its links by the internal recursion of §1. Its Taylor charge is bounded by $Cz|1-U_{\rm cycle}|^2/\ell$. This holds simultaneously since internal vertices are disjoint. The cycle lifts to a closed path in the cover by the bound on total length. Sort its at most $S$ signed segments by axes, keeping segments unmerged. Each adjacent exchange costs a conjugated rectangular holonomy with sides at most $\ell$ and the final path reduces to identity. The chord is at most the sum of at most $S^2$ such chords even if the rectangles intersect. The fourth-moment estimate in §2 bounds the second norm of this path's charge by
$$
 C(\log(2m))^b S^4 m^{-1}\max(1,(\ell/v)^3)
 \le C(\log(2m))^b S^4m^{-1/4}.
$$
Summing over paths then squaring, allowing $b$ to increase, gives (2a). This does not extend to the dense network used for the crossing. No statement about the normalized remainder follows.

## 3. A conditional use of transverse loops at two times

There is a geometric way of extending a one-time exclusion if nontrivial *distributional* transverse operators can be matched. This section names additional hypotheses. None follows from (1)–(2).

Take a positive-energy reconstruction with translations in time and one longitudinal coordinate, joint generators $(H,P)$ with $|P|\le H$, vacuum $\Omega$ and unitary boosts along this coordinate transforming the generators as a Lorentz pair. Assume $\Omega$ is invariant under these translations and boosts. Allow operators $A,B$ extended in the common transverse plane, scalar under this boost at the origin. Their dependence on longitudinal position may be distributional. Fix $M>0$. Assume the following.

* At equal time all products of the two transverse insertions smeared separately in the longitudinal variable with disjoint compact supports have zero vacuum-to-band matrix elements for $0<H<M$. It suffices that these product vectors are norm limits of one-time readings on a span with that exclusion, for example the one in TH37 §3 under its open information or heat input. Coefficients can grow in this *second* approximation after the cutoff limit. A diverging coefficient inside the original cutoff sequence needs separate control.
* For a dense test class of external vectors $v$ in each compact subband $0<d\le H\le E<M$, also requiring the same restrictions for their small boosts and the translations used in the argument, the scalar pair matrix elements are continuous at spacelike longitudinal separations and obey boost covariance there. Equal-time smearing tests above are their distributional restrictions. For each fixed $x$ the matrix element with the second insertion translated by $(t,x)$ is the continuous boundary value on spacelike intervals of
$$
 f_v(z,x)=\langle \xi_v,(1+H)^{2r}e^{-izH+ixP}\eta\rangle,\quad
 \operatorname{Im}z<0,
$$
where $\xi_v=(1+H)^{-r}A^*v$ and $\eta=(1+H)^{-r}B\Omega$ are Hilbert vectors for some finite $r$. This is one sufficient energy bound. Assume the Euclidean separated pair vectors being tested have these matrix elements at $z=-it$, $t>0$. Use translates of the first insertion as well, or move them to the external vector.

Then every such Euclidean pair has no spectral weight in $(0,M)$. Indeed fix $x\ne0$. A boost of rapidity $\alpha=\operatorname{arctanh}(t/x)$ up to sign sends the separation to equal time. The boosted external energy lies in $[e^{-|\alpha|}d,e^{|\alpha|}E]$ by the cone condition. For an open interval about $t=0$ this lies strictly inside $(0,M)$. Equal-time vanishing under separated test functions and continuity give pointwise vanishing there, including after the boost. The displayed function is holomorphic by spectral calculus. Schwarz reflection over that interval of zero boundary values and the identity theorem give zero everywhere in the lower half-plane. Strong continuity in $x$ there gives $x=0$ as well. Test all compact subbands and use density. This also applies to a closed span of such pairs and their time translates. For every vector in this span orthogonal to the entire kernel, with nonzero denominator, the return ratio over every physical interval $D>0$ is at most $e^{-MD}$ after any wait.

A bounded boost-invariant operator right on the transverse plane would already send the vacuum to energy zero. Indeed the finite joint spectral measure of that vector would be invariant under scaling each light-cone coordinate by all positive factors. Disjoint geometric intervals force each coordinate to vanish almost surely. This explains the distributional qualification. Nor can a general three-dimensional spatial mark be boosted into the same equal-time family. The argument uses only one boost and one free longitudinal displacement. It does not independently adjust three or more insertion times, nor remove new invariant vectors.

## 4. Sources and falsification

In Andrew V. Sutherland's edition of Levent Alpöge and collaborators' source at [91ea0fd9](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14), read all six standalone statements in the Fermat curves and octic group, both consequences of abc and classical abc. In project 12 under `src/P/DiophantineApplications/PlaneOcticHeights/`, `NotOrHc.lean` 166–226 first excludes a zero coordinate, accounts for all three complementary pairings and retains the exceptional degree-eight case. `RevertCondition.lean` 333–363 and 424–485 normalizes to last coordinate $-32$, uses the dyadic valuation against a square and separates the zero-coordinate case. `MixedExponentBounds.lean` 92–111 applies the rational exception test before bounding terms. In project 11 under `src/P/AbcPolynomialMethod/SubspaceTheoremEstimates/`, `SingletonNonemptyCard.lean` 70–108 removes singleton zeros and eliminates one coordinate, and `ComputableCondition2.lean` 21–79 spends the rescaled slack in the large-height case. Project 05 `src/P/AbcPolynomialMethod/TowerConstants/AbcStatementTower.lean` 12–15 and 32–40 instantiates the ten consequences. Project 15 `src/Main.lean` 5–8 invokes the framework identity. These are scoped readings without Lean replay. The transferable question was which signs or paired terms survive after averaging. Here conjugating a cycle reverses its imaginary part while its real shift survives. No arithmetic statement supplies a physical premise.

Searches of the branch record, open PRs for Wilson Gaussian holonomy and transverse boosts, and literature on Gaussian orbit recovery and relativistic analyticity did not identify a matching Wilson bound. For the general low-signal mixture setting see Anya Katsevich and Afonso S. Bandeira, [Likelihood Maximization and Moment Matching in Low SNR Gaussian Mixture Models](https://arxiv.org/abs/2006.15202). The needed Gaussian identity and one-variable analytic continuation are given above.

For a falsification of extrapolation, the controlled sign dynamics of [SE37](sensitivity37.md) can hide an arbitrarily weak common rate on a visible field. One simple version has a fair sign $Z$ switching at rate $h/2$, and a visible independent-at-stationarity sign flipping at rate $(2+\rho Z)/2$, $0\le\rho<1$. The one-time centered visible subspace has its spectral measure above one, by the two-by-two generator with diagonal $2,2+h$ and off-diagonal $\rho$. The visible product at lag one has a component in $Z$ equal to the off-diagonal entry of the exponential of the negative of this matrix. It vanishes at $\rho=0$ and is nonzero otherwise. An isolated $h>0$ is gapped. Independent copies with $h_j=2^{-j}$ and a sum of their centered pair words weighted by $2^{-j}$ give positive masses accumulating at zero. A fixed-interval ratio then tends to one by exponential tilting, even though every centered visible equal-time cylinder has energies above one by tensorization. Neither example supplies boost covariance. [Finite diagnostics](sums38.py) and [output](SUMS38.txt) cover the gauge recursion, forest cancellation on a four-element subgroup, fixed-axis perturbation, pure subdivision powers and isolated versus accumulating positive rates. No simulation of the Wilson limit.
