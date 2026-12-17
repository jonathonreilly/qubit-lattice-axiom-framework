# FW43. A full heat obstruction from windings spread across a strip

17 December 2026 UTC. Lead43 with the additional reflection arguments of fancheck43 and spread43, OpenAI GPT-6.3 Astra max. Exploratory proof on [AR28.1](arithmetic28.md), [FK36 §1](fock36.md), [CW36 §§2,5](charge36.md) [TR42 (1)](tensor42.md) and the companion [FC43](fancheck43.md). No small-plaquette, continuum or empirical input. This tests the **full** fixed-aspect condition in [LF43](lift43.md), leaving the neutral comparison open.

## 1. Target and order of limits

Use the isotropic pure four-dimensional Wilson SU(2) action $\beta\sum_p(1-\operatorname{Re}U_p)$, half trace and probability Haar. At even spatial side $n$ take infinite time first, $R$ the physical transfer normalized by its actual Perron value, $\pi$ the stationary slice law and $Z_t=\operatorname{Tr}R^t$ with no flat projection. For each fixed $0<\epsilon<1/2$, as $\beta,n\to\infty$ with
$$
                            n\le\beta^{3/2-\epsilon},
$$
one has the unconditional lower bound
$$
                      \boxed{\ \liminf Z_{n/2}\ge8.\ }             \tag{1}
$$
The proof in §§2–5 first establishes eight slow directions on any such sequence **with bounded** $Z_{n/2}$, including the vacuum. All seven other directions have distinct nonzero flat electric charges. A dichotomy suffices for (1). The companion circle argument in [FC43](fancheck43.md) removes the heat hypothesis **also for the directions**, as specified below.

In particular, if the unsmoothed first crossing obeys the [RH41](rh41.md) lower bound $\liminf\beta_m/m>0$, no growing even spatial seed $n=O(m)$ at those couplings passes LF43 (3) at spacing $a=1/m$. Here $n$ is the **auxiliary** seed side. The matching volume and the larger balanced side of LF43 (4) need not be in this range. This does not exclude a full seed at another tuning, a neutral seed or an interacting local limit. The states below wind all the way around a cutoff box.

## 2. Path control with a bounded heat price

Fix $Z_{n/2}\le C_0$ for the proof. Write $Q$ for the ordinary $n^4$ periodic Wilson law, used as an auxiliary measure. For a rectangle with positive integer sides $a_1,a_2\le n/4$ and holonomy $U_\square$,
$$
         \|1-U_\square\|_{L^{2p}(Q)}
                    \le C_{p,C_0}\sqrt{a_1 a_2/\beta}               \tag{2}
$$
whenever $a_1\le\beta$, for each fixed integer $p\ge1$. Read the second axis as time and use temporal gauge over these $a_2$ steps. The chord is the distance between the two open products along the first axis at the two ends. For one quaternion coordinate the symmetric kernel restricting their difference in modulus to be at least $t$ has normalized operator norm at most $4\exp[-c t^2\beta/(a_1 a_2)]$ by the endpoint bound in the proof of CW36 (8). This uses its **ungauged** crossing with a projected return. The ordinary remaining transfer power with the singlet projector has trace norm $Z_{n-a_2}$ at the same normalization. The absolute trace over $Z_n$ therefore costs at most $C_0$ times the endpoint bound. The top is unchanged on gauge projection by positivity and invariance. Sum the four tails and integrate. This proof is on a single periodic field, with no conditional independence of neighboring strips.

Choose a width parameter
$$
 b=\left\lfloor\min(n/8,\beta^{1/2-\epsilon/2})\right\rfloor .
$$
Partition the positive half of the winding axis $x$ into intervals of integer lengths $l\in[b,2b]$ (split the remainder between the intervals), reflecting to obtain the other half. Work initially at $z=t=0$ with the unused spatial coordinates denoted by $y,z$. Over each positive interval take the paths of $l$ horizontal links at successive $y$ heights
$$
                   h_j(u)=\lfloor u\min(j+1,l-j)\rfloor,
                   \quad 0\le j<l,\quad 0\le u<1,
$$
joined at the internal vertices by vertical links. The endpoints are on the axis since $h_0=h_{l-1}=0$. Every vertical change has size at most one. Each path has length at most $2l$, has no repeated link, and different intervals use disjoint link sets. The reflected half paths are traversed backwards. The parameter average below is an exact finite convex combination, since the paths change at finitely many rational values.

For the path product $P_u$ and straight product $P_0$, (2) gives
$$
                  \|P_u-P_0\|_{2p,Q}
                       \le C_{p,C_0} b\log(2b)/\sqrt\beta .        \tag{3}
$$
Indeed replace all heights on an interval by its minimum and recurse by bisection down to single steps, raising each child to its minimum. The initial minimum is zero. Each raise sweeps a rectangle of length at most the parent length and height at most that length by the Lipschitz bound on the heights. At shared endpoints vertical parts cancel by retracing, including at the ends of the entire interval. The norm price is bounded by the sum of rectangle chords by bi-invariance. At each generation the sum of the parent lengths counted twice is at most $2l$. All used side lengths are at most $n/4$ and eventually below $\beta$.

Let $Y=\int_0^1P_u\,du$. Keep an exact unit version $V=Y/|Y|$ with $P_0$ at zero, and the polynomial version
$$
 U=Y\sum_{j=0}^{p-1}\frac{\binom{2j}{j}}{4^j}(1-|Y|^2)^j .
$$
Both transform at their endpoints by the true gauge action. On each interval they also pick up the same sign at a flat seam, since the paths have the same endpoints and relative homology. We have $|U|\le1$ and $|U-V|\le(1-|Y|^2)^p$. The coefficients of the inverse square root are decreasing, so the tail after multiplication by $|Y|$ is bounded by $(1-|Y|^2)^p$, including zero by continuity of the bound. Since $1-|Y|^2\le\int |P_u-P_0|^2du$, (3) gives for the half traces $f,f^\circ$ of the full winding products of $U,V$, respectively,
$$
   Q|f-f^\circ|\le C_{p,C_0}(n/b)
          (b\log(2b)/\sqrt\beta)^{2p}=o(1)                         \tag{4}
$$
by fixing, for example, $p>3/\epsilon$. The limit uses $n\le\beta^{3/2-\epsilon}$. Both functions are bounded by one. TR42 (1) gives $\pi |f-f^\circ|\le \sqrt{Z_n Q |f-f^\circ|^2}=o(1)$. The polynomial is used in the gradient estimate. The unit version is used for a norm floor.

## 3. All derivatives on the genuine crossing

For each segment write $p_e$ for the fraction of its paths using unoriented link $e$. The sums obey
$$
                     \sum_e p_e^2\le C\log(2b).
$$
At horizontal position $j$ each link has probability at most $1/\min(j+1,l-j)$, with total one. At an internal vertical column, using the link between heights $k,k+1$ requires the smaller of the two adjacent heights to equal $k$. The same probability bound holds using the smaller of the neighboring positive integers in the height formula, and total usage is at most one there. Sum the harmonic series. Merely averaging parallel paths with long common end segments would not give this estimate.

Extend polynomials to ambient real quaternion coordinates, keeping conjugation for inverses. Uniformly on unit links the nonempty derivative sum on one segment satisfies
$$
 S_U=\sum_{\alpha\ne0}\frac{\beta^{-|\alpha|}}{\alpha!}
                           |\partial^\alpha U|^2
            \le C_p\left(\frac{\log(2b)}\beta+
                          \frac{b^2}{\beta^2}\right).              \tag{5}
$$
For the first derivatives the polynomial map on $|Y|\le1$ has bounded derivative depending only on $p$, and the derivative of $Y$ costs at most $p_e$ per coordinate. For higher orders expand $U$ into products of paths and their quaternion conjugates, using $|Y|^2=Y\bar Y$. Absolute coefficient sum is at most $C_p$ after the parameter integrals. Each word has length $O_p(b)$ and uses each link at most $2p$ times. In the sum of squares over ordered derivatives of order $j$ for one such word, each ordered coordinate list has at most $(2p)^j$ nonzero assignments to distinct occurrences; their norms are at most one. There are at most $(C_p b)^j$ lists. The multi-index sum equals the ordered sum divided by $j!$. Minkowski for the weighted square norm, followed by the exponential series from $j=2$ and $b/\beta=o(1)$, proves the second term of (5). In particular repeats in the polynomial normalization are charged.

The undifferentiated term on a segment costs at most one in squared norm. Segment link sets are disjoint. Multiplying the derivative sums, using multiplicativity of the quaternion norm before taking the half trace, gives the nonempty sum on $f$ at most
$$
 D=\exp\left[C_p(n/b)\left(\frac{\log(2b)}\beta+
                          \frac{b^2}{\beta^2}\right)\right]-1 ,
             \qquad D\log n=o(1).                                  \tag{6}
$$
For $b\asymp n$ this follows from $n=O(\beta^{1/2})$. Otherwise the two powers are at most $\beta^{-\epsilon/2}$ times logs and $\beta^{-3\epsilon/2}$. For the sum of $z$ translates with coefficients $a_z$ the bound is $D\sum|a_z|^2$, because every nonempty derivative is confined to one translate. This is a pointwise derivative sum on each slice. Every translate can use the same continuous weights, with no independent path sampling.

## 4. One transverse spatial axis is enough

Write $f_j$ for the $j$th translate along $z$ of the winding in the $xy$ plane, $F=n^{-1}\sum_{j=0}^{n-1} f_j$. On the ordinary torus, either $z$ or time can be the transfer axis without splitting a single detour. For any unit Fourier sum along the other axis the adjacent mean squared increment is at most $D$, by (6) and the Gram pair calculation AR28.1 with the positive return of FK36 §1. For a complex sum, split real and imaginary parts. The sum of squared coefficients is one and the cost is imposed **before** integration. On the infinite-time stationary chain the same calculation in time gives
$$
                 \langle F,(1-R)F\rangle_\pi\le D/(2n).            \tag{7}
$$

On the $n\times n$ transverse torus, let $C(z,t)=Q(f_0 f_{z,t})$. For a nonzero frequency in either axis $j$, the **unnormalized** Fourier coefficient satisfies
$$
                 0\le\widehat C(k)\le D/(1-\cos k_j).
$$
Indeed this is [CW36 (3)](charge36.md) in two transverse dimensions. The positive transfer expansion of the layer Fourier sum pairs eigenvalues with ratio $r\in[0,1]$. Constant modes drop out at nonzero frequency. For each other pair the Fourier weight divided by its one-step mean squared increment is
$$
 \frac{(1+r)(1-r^n)}{2(1-r^{n-1})((1-r)^2+4r\sin^2(k_j/2))}
                      \le \frac1{2\sin^2(k_j/2)} .
$$
Use $1-r^n\le(1+r)(1-r^{n-1})$ and the lower bound $(1+r)^2\sin^2(k_j/2)$ on the last denominator factor. Thus
$$
             Q|f_0-F|^2\le C D(1+\log n) =o(1).                    \tag{8}
$$
Indeed only frequencies with nonzero $z$ component occur in this norm, with normalization $n^{-2}$. There are $O(j)$ centered frequency pairs at maximum absolute residue $j$, and the better directional bound costs $C D n^2/j^2$. This logarithm is the price for spending one spatial axis on spreading. By TR42 (1) at the slice, boundedness and $Z_n\le C_0$, (8) implies $\pi|f_0-F|^2=o(1)$. The same conclusion holds for the difference between $F$ and $f^\circ$ by (4). In particular this reasoning does not take a spatial direction to infinity before time.

## 5. The seven products

Use $f_x^\circ$ detouring in positive $y$, $f_y^\circ$ in positive $z$ and $f_z^\circ$ in positive $y$, all based at the origin, and the corresponding $F_i$ averaging along the one unused spatial axis. For any such unit construction along $i$, let $A$ be its first-half unit product. The whole holonomy is $A(\theta_i A)^{-1}$ for site reflection in the plane at zero, since the opposite half is the reversed reflected prescription. The two halves meet also at $n/2$. For a bounded nonnegative $G$ supported on the positive half in $i$,
$$
   \pi[(f_i^\circ)^2 G\,\theta_iG]\ \ge\ \tfrac14\pi[G\,\theta_iG]
                                           \ \ge\ \tfrac14(\pi G)^2.  \tag{9}
$$
Indeed $4(f_i^\circ)^2=1+\operatorname{Tr}\operatorname{Ad}(A(\theta_i A)^{-1})$. The trace is the sum of entrywise products of the real adjoint matrix and its reflection. Apply site reflection positivity separately to each entry times $G$, then reflection Cauchy with one. This works first on finite time circles by conditioning on both planes of tangential links, then on the stationary slice. Gauge invariance of an individual entry is not needed.

Put $G=(f_z^\circ)^2$ on $0\le y\le n/2$. Its mean is at least $1/4$ by (9) with constant test in $z$. In the $y$ reflection use $G\le1$ to insert its reflected copy at a lower cost, obtaining
$$
 \pi[(f_y^\circ)^2(f_z^\circ)^2]\ge\tfrac14(\pi G)^2\ge1/64.
$$
Both remaining windings are supported on $x=0$. Their product of squares can be inserted as $G\theta_x G$ by taking its square root on that plane. Thus the expected product of all three squares is at least $1/256$. No product of marginal lower bounds would justify this conclusion. Every subproduct of squares is pointwise at least the full product. The same expectations with $F_i$ in place of $f_i^\circ$ differ by $o(1)$ by bounded telescoping. This step uses both the unit comparison and the one-sided geometry.

For $\varnothing\ne S\subseteq\{x,y,z\}$ write $B_S=\prod_{i\in S}F_i$. The three center flips give different characters on these products. They are centered, mutually orthogonal with any power of $R$ inserted, and eventually $\|B_S\|_2^2\ge1/512$. From (7) and the elementary squared difference bound on products of at most three unit-bounded terms, $\langle B_S,(1-R)B_S\rangle\le9D/(2n)$. The same normalized loss bound $d_*=2304D/n$ holds for every nonzero vector in their span. Thus for every such $v$, every integer wait $j\ge0$ and additional interval $k\ge1$,
$$
  \frac{\langle v,R^{j+k}v\rangle}{\langle v,R^jv\rangle}
       \ge(1-d_*)^k,\qquad Z_k\ge1+7(1-d_*)^k.                   \tag{10}
$$
This uses spectral Jensen and monotonicity under the wait as in CW36 (2). Taking $k=n/2$ gives (1) on bounded-heat subsequences. Every violating subsequence would have such a bound, proving (1) in full generality.

## 6. Removing the heat assumption

The following variant gives (7), the seven norm floors and (10) throughout the range in §1. Use an auxiliary ordinary $n^3\times u$ torus with integer $u\ge n$ and apply FC43 (1) along the even spatial detour axis to each rectangle of §2. Thus (2) holds with $C_{p,C_0}$ replaced by $C_p\sqrt{\log(2\beta)}$ even when the heat is large. The same replacement in (3), with its power $2p$ paid in (4), keeps the error $o(1)$ uniformly in $u$. There is no change to the derivatives or (7). In §4 let each frequency pair factor use the period of its selected axis, either $n$ or $u$. In the $1/(nu)$ normalized sum with nonzero spatial frequency let $x$ be the maximum absolute residue divided by its corresponding side, taking the maximum **after** division. Then $x\ge1/n$ and the fraction below $y\ge1/n$ is at most $9y^2$. Thus $D/(8x^2)$ sums with that normalization to at most $D[4+18\log(n/2)]/8$. At each fixed $n,\beta$, send $u$ to infinity first in these two bounds on bounded slice errors. This gives both comparisons in $\pi$ directly, without using TR42. The norm argument of §5 applies unchanged.

## 7. Discrimination

The disjointness needed for (7) is among translations of a **single** family. The different winding directions need not have disjoint supports in the product estimate. For $a\downarrow0$ with $an$ bounded below in §1, (10) gives ratios tending to one for fixed positive physical increments after every wait. It also gives seven distinct sectors with physical bottom at most $-a^{-1}\log(1-d_*)=O(D/(an))$. If retained by a matching they cannot be silently dropped. They need not survive as states in a local construction at diverging $an$. Under the same hypotheses the lower bound by eight in (1) concerns $k=n/2$, with (10) covering other periods as specified. The proof uses the ordinary torus at the same spatial side, before passing to stationary expectations.

The test does not inspect the neutral complement. In particular LF43's full $d_n=-\log(Z_n/Z_{n/2}^2)$ is at least $\log Z_{n/2}$, so its full small-collision-deficit seed fails here. A charged state or any fixed number of them need only cost a constant in the log heat allowed by GA30. A two-state Markov bit with fixed positive physical energy has ratio bounded strictly below one at a fixed increment. An extra independent sign of energy $o(1/(an))$ passes (10) for sufficiently small energy but cannot be witnessed by words that ignore it. The massless free gas in GA30 fails the separate short heat estimate. None of these controls supplies the actual Wilson norm or derivative comparisons.

The third dimension lost from CW36's infrared integral and the higher derivatives generated by normalization both have to be paid. Taking a single straight path in each interval gives a first-order cost of order $n/\beta$, no longer small through this range. Leaving the individual path average unnormalized gives only the first power of its norm defect by this comparison, inadequate after many intervals. Choosing $b$ of order $\sqrt\beta$ loses the slack in (3). Next improve the high moments of a detour or make its normalization stable at larger widths, and separately test neutral heat at the original calibration.

Targeted main and open-PR searches for winding detours and smearing returned no matching result, and a literature search on SU(2) Polyakov smearing and reflection positivity led back to the infrared comparison in [CW36](charge36.md). See its original source record for the distinction between unspread Polyakov loops and heat estimates. The [diagnostic](fan43.py) and [log](FAN43.txt) check exact small path geometry, norm defects, exponents and controls. They do not test the Wilson limit. All path averages are deterministic. Independent statistical estimates of a reading in $[-1,1]$ would have absolute RMS error at most $N^{-1/2}$ on $N$ independent exact histories. A common set of translated lines on one field is not such a sample.
