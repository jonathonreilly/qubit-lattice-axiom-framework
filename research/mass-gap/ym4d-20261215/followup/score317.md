# PS317. A bounded polynomial test on two ordinary Wilson circles

31 December 2026 UTC. Working argument with [finite controls](score317.py). Use [PC317](positive317.md) to pass from a normalized heat estimate to one linear expectation of a bounded polynomial optimized over an explicit class. No marginalized kernel evaluation is required to **read a fixed polynomial**. We prove an adverse lower on the true Wilson law at growing early lags, and a reverse estimate at the physical aspect. Section 4 removes the pointwise constraint and uses the full Gram of the odd polynomial space. The physical upper and the construction remain open.

## 1. The comparison

Use isotropic four-dimensional pure SU(2), probability Haar and $\beta(1-\operatorname{Tr}U_p/2)$ per positive face. Write $R=T/\|T\|$ on the full invariant row space, with both half actions and integrated temporal links. Put $Z_j=\operatorname{Tr}R^j$. Take inverse spacing $m$, $\beta\ge a\log m$ for fixed $a>0$, even period $b$ with $b/m\to B>0$, and spatial side $s=2b$. All the following expectations use **two independent ordinary period-$b$ circles** at the same side and coupling.

For integer lag $d$ keep fixed-width time windows consisting of the links internal to rows $[-w,w]$ and $[d-w,d+w]$ on each circle, including all spatial links there. Require $2w<\min(d,b-d)$. Let $\tau$ exchange just the second windows between the circles. For $K>1$ consider real gauge-invariant polynomials $H$ on the four records with degree at most $C\beta$ in **each** link, satisfying on every assignment of the records
$$
              K^{-1}\le H\le K,\qquad H\,H^\tau\ge1,\qquad
              H^\tau=H\circ\tau .
$$
Allow arbitrary sums and products within this degree. Define
$$
             D_d=\sup_H(1-E H).
$$
At fixed cutoff this is a finite-dimensional bounded optimization with a pointwise constraint. The coefficients need not be positive or small. The constraints and the **whole** expectation are essential.

For each fixed $M>0$ choose fixed $w,C$ sufficiently large, depending on $a,M$ and an upper bound on $b/m$. For every fixed $K>1$ and all sufficiently large $m$,
$$
 \boxed{\quad
 1-\frac{Z_{2b}}{Z_b^2}-\frac1K-2K m^{-2M}
       \ \le\ D_{b/2}\ \le\ 8\,(Z_{b-4w}-1).\quad}                  \tag{1}
$$
In particular take $K=20$, $M=1$. A Wilson upper $D_{b/2}\le .15$ would imply $Z_{2b}/Z_b^2\ge .79$ eventually. Conversely, on [SD311](drift311.md) and [UD311 (1)](unique311.md), if that ordinary purity seed holds at **some** fixed physical size, then $D_{b/2}$ becomes as small as desired by taking a sufficiently large fixed multiple of that size at the same coupling. Indeed use UD311 at time $b-4w$, side $2b$, which is at least twice that time. Its bound for $\log Z_{b-4w}$ tends uniformly to zero as the fixed multiple is increased after taking the cutoff upper limit. This reverse estimate uses the heat propagation, not just the first excited energy.

## 2. The polynomial lower via a positive common operation

Let $P_0$ be the joint probability of the four central rows and $Q_0=P_0^\tau$ its reassignment. With respect to Haar use the same letters for densities. Write $\mathcal A_d=\int\sqrt{P_0Q_0}$. For $d=b/2$ a single pair of rows has density $R^{b/2}(x,y)^2/Z_b$. The four factors left after taking the square root and the swap form a cycle of length $2b$, giving $\mathcal A_{b/2}=Z_{2b}/Z_b^2$ exactly. No spatially selected sector was discarded.

On the central rows set
$$
       h=\max(K^{-1},\min(K,\sqrt{Q_0/P_0})).
$$
Since the densities are positive, $h^\tau=1/h$ and
$$
 E_{P_0}h-\mathcal A_d
       =\tfrac12\int(\sqrt{hP_0}-\sqrt{Q_0/h})^2
       \le 1/K .
$$
On either clipped set the squared integrand is at most the larger density divided by $K$. Elsewhere it vanishes.

Apply one local operation (PC317 §1, all $k$ levels) at **each spatial link of the four central rows**, with translated identical orders on corresponding rows. Omit the initial large-box filling of PC317 §2. The starting reading already depends only on those rows. The combined operation $V$ on readings is positive and sub-Markov. By [LC317 §4](critic317.md) and PC317 (1), each old variable ceases to be unresolved when its update is reached, unless this happened earlier. All newly introduced dependence on resolved links is polynomial, of degree $O_k(\beta)$ per update, and each link meets only $O_k(1)$ supports. Take $w$ large enough for the local cubes and margins and take $m$ large enough for them to embed. The four families of updates have disjoint supports, so $V$ commutes with the swap. They act on a joint reading, which need not factor. The periodic path law has exactly the local conditional specifications used in PC317. Its integrated deficit is at most $12s^3(3p)^k\le m^{-2M}$ for a fixed large $k$, with the local $p=e^{-c_0\beta}$. Its column sums in this law are at most one.

Complete to a unital positive operator on the central readings by
$$
          \mathcal V h= Vh+(1-V1)\int h\,d\mathrm{Haar}
$$
with independent Haar central rows. This completion is used only for bounded tests. It commutes with $\tau$, so $H=\mathcal V h$ satisfies $H H^\tau=(\mathcal V h)(\mathcal V(1/h))\ge1$ by Cauchy. It is gauge invariant, polynomial on the windows, and in the stated interval. The formulas hold pointwise, or by continuity since the real path law has full support. The column deficit bound and the added term give $E H\le E_{P_0}h+2K m^{-2M}$. Thus
$$
                D_d\ge1-\mathcal A_d-1/K-2K m^{-2M}.                 \tag{2}
$$
This proof uses the exact ratio to establish the existence of a witness. The test class and the expectation in §1 do not use that ratio.

## 3. Cost of keeping the extra rows

For any admissible score let $P$ be the actual law of the four windows, $Q=P^\tau$. The pointwise arithmetic-geometric mean inequality gives
$$
       EH=\tfrac12\int (HP+H^\tau Q)\ \ge\ \int\sqrt{P Q} .
$$
Here densities may be taken with respect to product Haar. The affinity may decrease upon seeing the rest of the windows. To control this for $d=b/2$ let $\psi>0$ be the true unit Perron vector, and let $\sigma$ be the stationary probability on one open window of length $2w$ with density given by its raw internal Wilson weight (half spatial plaquette costs at both endpoint rows), divided by $\|T\|^{2w}$ and multiplied by $\psi$ at both endpoint rows. These endpoints each have marginal $\psi^2$ relative to Haar. The connector length is $u=b/2-2w$. For rows $x,y$ write
$$
                 k(x,y)=R^u(x,y)/(\psi(x)\psi(y)).
$$
Relative to $\sigma\otimes\sigma$ the two windows on one period-$b$ circle have square-root density
$$
             g=\sqrt{k(X_+,Y_-)k(Y_+,X_-)/Z_b},
$$
where the subscripts indicate the initial and final rows in time order ($-$ then $+$). The two $k$ factors need not be independent. Each factor has squared distance $Z_{2u}-1$ from one in this reference law by the Hilbert–Schmidt norm of $R^u-|\psi\rangle\langle\psi|$. The geometric mean of nonnegative numbers is between them, so
$$
      \|\sqrt{Z_b}\,g-1\|_2^2\le2(Z_{2u}-1).
$$
Since $\|g\|_2=1$ and $\sqrt{Z_b}\ge1$, replacing that scalar by one decreases the left side. The two-circle square-root densities in $\sigma^{\otimes4}$ are $G=g\otimes g$ and $G^\tau$. Hence
$$
  1-\int\sqrt{P Q}
   =\tfrac12\|G-G^\tau\|_2^2
   \le2\|G-1\|_2^2\le4\|g-1\|_2^2\le8(Z_{2u}-1),
$$
giving (1). In particular the cost of keeping all extra links in these windows is charged against a heat period shorter by just $4w$ lattice units.

## 4. A single real Gram matrix without pointwise constraints

There is also a test with no unknown pointwise inequality. Take the entire real span $\mathcal L$ of gauge-invariant **antisymmetric** polynomials in the same windows and degrees, $F^\tau=-F$. Define
$
       J_d=\sup_{F\in\mathcal L,\ E F^2>0}
                  (EF)^2/E F^2,\qquad \sup\varnothing=0 .
$
With the same $M,w,C$ as above,
$
   1-\mathcal A_d-2m^{-2M}\le J_d,\qquad
   J_{b/2}\le16(Z_{b-4w}-1).                                         \tag{4}
$
Indeed for any swap pair $P,Q$ let $v=(P-Q)/(P+Q)$, zero where the sum vanishes. For odd $F$, integrating against $(P+Q)/2$ gives $E_P F=\langle F,v\rangle$ and $E_P F^2=\|F\|^2$. Thus the unrestricted optimum equals
$
 j=\tfrac12\int(P-Q)^2/(P+Q)
      \in [1-\operatorname{Aff}(P,Q),\ 2(1-\operatorname{Aff}(P,Q))],
$
by factoring through square roots. Apply this to the whole windows for the upper and use §3. For the lower take the central $v$ of $P_0,Q_0$, so $E_{P_0}v=E_{P_0}v^2=j_0$. Use $F=Vv$ with the original sub-Markov operation in §2. This is an odd polynomial with $|F|\le1$, $EF\ge j_0-m^{-2M}$ by the column deficit, and $EF^2\le j_0$ by raw contraction. For $j_0>m^{-2M}$ divide to get $J_d\ge j_0-2m^{-2M}$, while otherwise the assertion is trivial.

For a basis modulo null functions let $G_{ij}=E F_i F_j$ and $u_i=E F_i$ under the **actual** law. Then $J_d=u^\top G^{-1}u$. At the midpoint the single matrix inequality
$
                     G-5uu^\top\succeq0                              \tag{5}
$
would suffice for the $.79$ seed at large $m$. Indeed (5) gives $J_{b/2}\le .20$. It works also on redundant lists without inverting $G$. Conversely at an early lag (3)'s inputs force $J_d\ge1-C'e^{-c'(s/d)^3}-2m^{-2M}$, and the rare and massless controls below force failure at the midpoint. For the latter use the same Bernstein approximation on the bounded odd $v$, preserving oddness and converging in both moments. A single small eigenvalue of $G$ with tiny but proportionate projection of $u$ matters. No truncation by a numerical rank threshold is justified.

## 5. Failure cases, cost and limits

**Early-lag Wilson falsification.** Use the inputs of [ES314 (1)](short314.md) at the same parameters. Given the first two pins, the two opposite readings are independent, so $\mathcal A_d=E_{\nu^2}c_d^2$ in the notation there. For $2w<d\le c\sqrt\beta$, $\min(s,b)\ge C' d$ and the disjoint windows above, (2) gives the actual lower
$$
              D_d\ge 1-1/K-2K m^{-2M}-C'e^{-c'(s/d)^3}.               \tag{3}
$$
At logarithmic running this excludes the $.15$ upper even at diverging lags of order $\sqrt\beta$ with sufficiently small coefficient. This is adverse evidence on the **same** polynomial class. The physical period is outside that range.

**A massless control.** Consider a real free periodic massless Bose field on a spatial cube of physical side $2B$, with the zero oscillator removed. Keep just the six independent real oscillators from the first three opposite momentum pairs. The other modes are immaterial. Each of these six has frequency $\pi/B$. On a thermal circle of period $B$ the crossed affinity of the four central readings for one oscillator is
$$
         \frac{(1-e^{-\pi})^2}{1-e^{-2\pi}}=\tanh(\pi/2)
$$
by the same trace calculation, with normalized levels $e^{-\pi j}$, $j=0,1,\dots$. Equivalently the circle law of the two coordinates is Gaussian, with correlation $\operatorname{sech}(\pi/2)$. In [Andreas Wipf's Mehler formula, p. 14](https://www.tpi.uni-jena.de/qfphysics/homepage/wipf/lectures/reviews/badhonnef_19.pdf#page=14) set the oscillator mass and Planck unit to one. At half period the exponent is proportional to $-[(x^2+y^2)\cosh(\pi/2)-2xy]$. Squaring the kernel leaves the correlation unchanged. Alternatively take this Gaussian description as the definition of the control. Orthogonal sum and difference of the two copies leave the sum pair unchanged while reversing the correlation of the difference pair. For unit marginal variances and opposite correlations $\pm r$, the square root product of densities is $(2\pi\sqrt{1-r^2})^{-1}\exp[-(x^2+y^2)/(2(1-r^2))]$, of integral $\sqrt{1-r^2}$. For six oscillators the affinity is $\tanh(\pi/2)^6<.61$. A compact-coordinate version of the bounded polynomial test itself fails here. Use $\arctan(\sqrt{\pi/B}\,x)/\pi+1/2$ for each such oscillator coordinate $x$. The same clipped central ratio in these coordinates is continuous on the open cube, and we can set it to one if any coordinate is on the boundary. Apply the product Bernstein operator of equal degree $N$ in all coordinates, that is, average the reading on independent binomial proportions with parameters the given coordinates. It is positive, unital and swap equivariant, so retains the pointwise constraint. It converges at each interior point by the binomial variance bound and continuity. Hence by dominated convergence, even **central** polynomials of sufficiently large fixed degree have score $1-EH>.30$ at $K=20$. This comparison fixes the compactification and coordinates. No identification of a Fourier mode with a Wilson link is being made. A nonconstant globally bounded polynomial on an uncompactified real coordinate would be impossible.

A rare two-state sector gives a distinct control. For a normalized transfer $P+\lambda(I-P)$, $P$ the projection on the square root of any positive two-state probability, the central clipped witness is already multilinear on the signs, with its constraints on sign assignments. If $\lambda=e^{-1/m^2}$ then $\mathcal A_{b/2}\to1/2$ and the test fails even if one stationary probability vanishes arbitrarily fast. The centered norm ratio over $m$ further steps is $e^{-1/m}$ after any prior wait. If $\lambda=e^{-1/m}$ instead, (1)'s upper argument gives $D_{b/2}\le8e^{-(b-4w)/m}$, small at sufficiently large fixed $B$.

**Independent cost.** For a predeclared $H$, Hoeffding's inequality or variance at most $(K-K^{-1})^2/4$ bounds the independent pair budget. For error $\epsilon$ and failure probability $\delta$ the variance bound gives $\lceil(K-K^{-1})^2/(4\epsilon^2\delta)\rceil$ independent pairs of ordinary circles. The same two circles can be exchanged for the other orientation. No new independent pair results. This budget excludes generation, polynomial evaluation and selection. In particular it does not test the supremum at that price. With $N$ links in the four windows and $L=\lfloor C\beta\rfloor$, the ambient real polynomial dimension is at most $r=\binom{L+4}{4}^N$. A sup-norm $\epsilon/4$ net of the class of size at most $(1+8K/\epsilon)^r$ follows by packing disjoint radius-$\epsilon/8$ balls in its span. A union bound for the net with accuracy $\epsilon/2$ controls the supremum up to $\epsilon$, at potentially exponential cost in the original volume. No low complexity assumption on the maximizing score has been made.

**Decision and next estimate.** At one fixed sufficiently large $B$, test (5) on the full odd space, or bound the mean of every feasible $H$ below by $.85$ on two ordinary Wilson circles with $K=20$. Unlike a test on chosen packets this includes arbitrary multi-link correlations. Rule out any proof that also applies at the early lags of (3). On the stated SD311 propagation inputs a passing upper gives
$\|R^{j+k}v\|\le e^{-c k/b}\|R^j v\|$
for every centered vector, integer wait and increment on every larger periodic cube at that cutoff. Use stationary time first, then spatial limit at fixed cutoff, then convergence of centered positive-delay Grams on a total interacting match including constants. Decrease the earlier delay to zero last using strong continuity. These limits, the strict upper and the unselected vacuum remain obligations. The work here tests a route for the supplied SU(2) action only.
