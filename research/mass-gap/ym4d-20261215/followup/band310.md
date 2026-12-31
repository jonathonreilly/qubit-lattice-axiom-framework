# FB310. Two finite Wilson records retain the heat test and the late signal

31 December 2026 UTC. Same-family working argument, [exact finite checks](band310.py). No independent or formal verification. This changes the readings in [DW309](double309.md). There are no exact opposite rows or high-precision chord observations. The price is a band of consecutive rows on each side.

## 1. Statement

Use ordinary four-dimensional isotropic pure Wilson SU(2), probability Haar, $\beta\ge2$, positive-face action $\beta(1-\operatorname{Tr}U_f/2)$ and periodic spatial side $s\ge4$. In spatial Haar write $R$ for the row transfer with both spatial halves, temporal links integrated and the actual Perron root divided out. Write $P$ for its stationary Markov version, $Z_t=\operatorname{Tr}R^t$, $G_t=\log Z_t$ and $D_t=2G_t-G_{2t}$. In particular $G_t\le D_t\le2G_t$.

Inside a band of $b\ge2$ temporal steps transport each spatial row to the first by the actual temporal links. Record the cells of all $N=3s^3$ spatial quaternions on each of its $b+1$ rows. Use one fixed finite Borel partition of the unit three-sphere with positive Haar cells of chord diameter at most $r$. For example take Voronoi cells at a maximal $r/2$-separated net, of size $O(r^{-3})$ by disjoint spherical caps. Set
$$
 q=14\beta r^2/4<1,\qquad
 \Delta=N\beta r^2\, q^{b-2}/(1-q).
$$
On the ordinary period-$t$ torus with $t$ even, $d=t/2-b\ge1$, read two such bands separated by $d$ unobserved steps on either side. Write $p_{zw}$ for their joint mass. Set
$$
 A=\sum_{z,z',w,w'}\sqrt{p_{zw}p_{z'w'}p_{zw'}p_{z'w}} .
$$
Then
$$
 \boxed{\,D_t\le-\log A+2\Delta.\,}                                  \tag{1}
$$
In stationary time take any real unit $v$ in the row space, $M\ge1$, $f=P^M v$, $Q=\|f\|^2$. For the **same** single-band reading $Z$ beginning at row $X_0$,
$$
 \boxed{\ E\operatorname{Var}(f(X_0)\mid Z)
       \le e^\Delta\,\frac{b}{2M}(1-Q).\ }                          \tag{2}
$$
This includes $v=P^u v_0/\|P^u v_0\|$ for every $u\ge0$ with nonzero denominator. Neither an amplitude cutoff nor a lower bound on the overlap is imposed.

At $r=1/(4\sqrt\beta)$, $q=7/32$. Take $b=2+\lceil 5\log(s)/\log(32/7)\rceil$ for $\Delta=O(s^{-2})$. On $s=2t,\ t/m\to A_0>0$ at inverse spacing $m\to\infty$, the resolution per link is independent of $s$ at fixed $\beta$ and the band has vanishing physical width. On this cube $-\log A\le\log(50/41)-\epsilon$ for fixed $\epsilon>0$ would give [OR263 (1)](orbit263.md), conditional on its scale propagation, hence a fixed fractional loss over a fixed physical interval on the whole finite-side vacuum complement for all larger sides and all waits. For (2) itself at $M/m\to A_0$ one needs $\log s=o(m)$ to infer a vanishing error with this choice. Do not apply that inference in a volume-first limit. For [GA30.5](activation30.md#limits-and-discrimination) with $L=s/m\to\infty$, $t/m\sim C_*\log L$, this $b=o(t)$, and $-\log A\le L^{\delta+o(1)}$, $0\le\delta<1$, would suffice for its heat premise.

## 2. A uniform conditional estimate

In temporal gauge the open band has kernel $L_z(u,v)$ from its first to its last row, including masks on the end rows and integration over internal rows in their cells. Use $S$, the unprojected transfer with both spatial halves and the **same** divisor as $R$, for its steps. Its kinetic factor is the product of $\exp[-\beta(1-x\cdot y)]$. Simultaneous vertex changes commute with $S$, so with the Haar gauge projection $\Gamma$, $R=\Gamma S=S\Gamma$. In particular $\sum_z L_z=S^b$ and the neighboring $R^d$ factors restore the projections. This is an exact change of variables. Successive changes at the later rows along each open temporal path set all internal time links to identity and preserve the spatial action and Haar measure. The integrated external connectors are invariant under endpoint gauge changes. In stationary time the two exterior Perron factors are invariant as well. The recorded variables are in this common frame only within each band.

On its rectangular support, for every $z$,
$$
 \left|\log\frac{L_z(u,v)L_z(u',v')}{L_z(u,v')L_z(u',v)}\right|
 \le\Delta.                                                        \tag{3}
$$
Indeed fix the two end rows, leaving $b-1$ internal rows. In a single interior conditional density, changing one other link in its own cell changes the log weight by a function of oscillation at most $\beta r^2$ per common face. This follows by multilinearity on quaternions, norm preservation under conjugation and multiplicativity of the quaternion norm. Each link has at most twelve other spatial incidences and two temporal neighbors. If two probability densities have log ratio of oscillation $a$, their variation distance is at most $\tanh(a/4)\le a/4$. Bound the positive excess of their density ratio over one by the chord on its range $[l,h]$, then maximize $(h-1)(1-l)/(h-l)$ subject to $h/l\le e^a$, with identical laws trivial. Thus the matrix $C$ of conditional influences has row sums at most $q$.

Compare the interior laws with left boundary $u,u'$ and the same right boundary. Resample one uniformly chosen link in both configurations by maximal coupling of its two conditionals. Start from any coupling of the two Gibbs laws. The marginals are stationary. The vector of disagreement probabilities after a step is bounded by
$$
 [(1-1/n)I+C/n]p+e/n,
$$
where $p$ is the previous vector, $n=N(b-1)$ and $e$ is one on the first internal row and zero elsewhere. This follows by changing the differing neighbors one at a time. Iteration gives a limiting upper $(I-C)^{-1}e$ since $q<1$. Each last-row component is at most $q^{b-2}/(1-q)$ by temporal distance. This is the finite single-site comparison of Dobrushin. Compare Rebeschini and van Handel, [Corollary 2.6 and §3.1](https://arxiv.org/pdf/1308.4117#page=8), with discrete disagreement cost and the convergent matrix series. The derivation here requires no regularity at cell boundaries.

Interpolate linearly in the last kinetic field from $v$ to $v'$ with fixed interior cells. The same influence bound holds throughout, since only unary terms change. The derivative of the log integral is the mean of $\beta\sum_e x_e\cdot(v'_e-v_e)$ on the last internal row, apart from endpoint-only terms which cancel between the two left boundaries. Each summand has oscillation at most $\beta r^2$. Couple as above and integrate to get (3). There is no claim of Dobrushin contraction **without** the records.

## 3. Exchange the repeated labels

Write $H=R^d$ and $W(z,w)=\operatorname{Tr}(L_z H L_w H)=Z_t p_{zw}$. In the four independent integral factors for $W(z,w)W(z',w')W(z,w')W(z',w)$, each of the four formal labels occurs twice. At each repeated label switch the two outgoing end rows between its two copies, retaining the incoming end rows. Formula (3) costs at most $e^\Delta$ per switch. The connectors are unchanged. The two-step cycles on labels become two four-step cycles, with orders $(z,w,z',w')$ and $(z,w',z',w)$. This remains true when some labels have equal values, since occurrences are distinct. Thus the square root of the original product is at most $e^{2\Delta}$ times the geometric mean of the two new cyclic traces. Summation and Cauchy give $e^{2\Delta}Z_{2t}$, since summing each trace fills the ordinary doubled circle. Divide by $Z_t^2$ to prove (1). The argument also permits two widths with charges $\Delta_0+\Delta_1$ and the same integer connector length between each successive pair of bands. A retained exact raw row has width and charge zero, by fixing that row identically in its two occurrences.

For (2), condition on $Z=z$ in the stationary band. The joint law of the endpoints has density proportional to $\Omega(u)L_z(u,v)\Omega(v)$ with the unit positive Perron function $\Omega$. By integrating (3) against a second pair, it dominates $e^{-\Delta}$ times the product of its own endpoint marginals. Thus the conditional squared difference of $f$ at the ends dominates $e^{-\Delta}$ times the sum of its two conditional variances. After averaging the variances agree by reversal of the band in the common frame with the same partition at each time. Since $f$ is invariant, its values there are its ordinary values. Finally
$$
 E(f(X_0)-f(X_b))^2=2\langle f,(I-P^b)f\rangle
 \le (b/M)(1-Q)
$$
by $x^{2M}(1-x^b)\le b(1-x^{2M})/(2M)$ for $0\le x\le1$. This proves (2).

## 4. Discrimination and remaining cost

The finite tensor with entries $\sqrt{p_{zw}}$ has squared Hilbert-Schmidt norm one and fourth Schatten power $A$. Its entries require the actual normalized joint law. A permutation of the labels on one side preserves the test, while using unweighted support alone gives the same answer for every strictly positive law. On $k$ independent whole pairs the affinity is $A^k$ and the log error in (1) is $2k\Delta$. The same labels copied repeatedly carry only their original affinity. For independent pair masses $a=p_{zw}p_{z'w'}$ and swapped masses $c=p_{zw'}p_{z'w}$ the read $2\sqrt{ac}/(a+c)$ under their equal mixture has mean $A$, variance at most $A$. Thus $\lceil1/(\zeta\epsilon^2 A)\rceil$ independent mixture draws suffice at relative error $\epsilon$ and failure probability $\zeta$ by Chebyshev, assuming exact masses and sampling. Evaluating those masses is a separate cost.

An independent sign with energy $g$ adds $\log((1+x)^2/(1+x^2))$ to $D_t$, $x=e^{-gt/m}$. At $gt/m\to0$ this tends to $\log 2$. At fixed $g>0$ and large physical period it tends to zero. Dropping the sign from both records can leave $A=1$ while (1) fails with small error. Such a sign violates the conditional comparison (3) if preserved across the band. In the massless Bose control with nonzero energies $2\pi|j|/L$, the cube $0<|j|_\infty\le L/(12t/m)$ gives $D_t\ge G_t\gtrsim(L/\log L)^3$ at GA30.5, inconsistent with (1) and a sublinear log cost. These controls assert no Wilson cell structure for the comparison models.

**Decision.** The fine residues within these cells cannot by themselves support a late unit at compact aspect ratio. The labels can still preserve a nearly static direction of arbitrarily small mass. Estimate $-\log A$ for the full table, including rare labels, or bound directly the returned norm on the recorded subspace. A bound on typical conditional probabilities does not suffice. The physical Wilson bound, simple unselected vacuum and nontrivial total interacting match are open.
