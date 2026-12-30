# AV291. Complete vertex stars and a covariance test for the stationary Wilson vacuum

30 December 2026 UTC. Working argument on [MC290 §§1–5](critic290.md). [Finite controls](altern291.py). Same lineage. No independent check or empirical input.

## 1. Six links in either row

Use the ordinary isotropic four-dimensional Wilson SU(2) pair of MC290, with unit quaternions, spatial side $s\ge4$, $\beta\ge1$, probability Haar, both spatial halves, integrated temporal links and the true Perron divisor. Use the stationary endpoint, or the square root of the ordinary period-$j$ marginal, $j\ge2$, as there. In the common frame the density is proportional to $b(X)b(Y)\exp(\beta X\cdot Y)$, with $b$ vertex invariant. Write $D=(X+Y)/2$, $Z=D+N/(2\sqrt\beta)$ with independent standard Gaussian $N$, $v(D)=E[g(Z)\mid D]$, and $\Delta=E\operatorname{Var}(g(Z)\mid D)$.

For the stars $A$ of **all** vertices, each consisting of the six incident spatial links, one has
$$
 \sum_A \left[E\operatorname{Var}(v(D)\mid X_{-A},Y)
           +E\operatorname{Var}(v(D)\mid X,Y_{-A})\right]
     \le C(1+\beta)^C e^{23\beta/10}\Delta .                       \tag{1}
$$
The direct six-link version of MC290 (8) costs exponent $3\beta$. These are complete conditional redraws, including relative orientations. No prior on shapes within a star is assumed.

For stationary $P$ and any centered invariant unit survivor $u=P^w f_0/\|P^w f_0\|$ after any integer wait $w\ge0$ with nonzero denominator, use $f=P^M u$, $g=E[f(X)\mid Z]$, $L=1-\|f\|^2$. Then
$$
 \Delta\le\|f\|^2-\langle f,Pf\rangle\le L/(2M),
 \qquad E|f(X)-v(D)|^2\le L/(2M).
$$
Indeed $X,Y$ are iid given $Z$, while $Z$ uses only $D$ given the pair. Hence $E|f(X)-g|^2=\|f\|^2-\langle f,Pf\rangle=E|f(X)-v(D)|^2+\Delta$. Use $(1-x)x^{2M}\le(1-x^{2M})/(2M)$ on $[0,1]$.

On [UV235 §1](outside235.md) with $\beta/\log m\to11/(3\pi^2)$, $M/m\to A_0>0$, (1) costs $m^{-1+253/(30\pi^2)+o(1)}L$. Even $\lfloor m^{0.14}\rfloor$ sweeps, interleaving the rows in any fixed order, change $f(X)$ by $o(L)$ in **mean square** on a stationary pair, uniformly in the side and wait. Indeed for successive orthogonal conditional projections $P_i$, $v_i=P_iv_{i-1}$, $v_0=v$, the decorrelation $d=\langle v,v-v_n\rangle$ is at most
$(\sum_i\|(I-P_i)v\|^2)^{1/2}(\|v\|^2-\|v_n\|^2)^{1/2}$ by telescoping, and the second squared factor is at most $2d$. Apply this in the required order or reverse order. The mean squared change is $2d$. Count each star in each row at most the indicated number of times, then transfer from $v$ to $f$ at the two stationary endpoints. No assertion about independent sweeps of a marginal row is used.

## 2. The orbit overlap

Condition on $X_{-A},Y$ and orient the $k=6$ incident links outwards, conjugating incoming quaternions in both rows and in the noise. The central vertex acts by simultaneous left multiplication on the $x_i$. Conditional on the orbit, its variable $q$ is Haar tilted by $\exp(\beta k a\operatorname{Re}q)$, $0\le a\le1$, upon choosing an orbit representative $x$ maximizing $x\cdot Y_A=ka$. This follows from the linearity of $q\mapsto(qx)\cdot Y_A$ and invariance of $b$. A representative with one prescribed link fixed first gives Haar disintegration. For another orbit choose $x'$ and $b_*$ similarly. Put $z=x\cdot x'/k$. Then
$$
 a+b_*\le\sqrt{2+2z}.
$$
Compare the two **observation laws** on $Z_A$ after integrating each orbit variable. Their common mass is at least
$$
           c(1+\beta)^{-C}\exp[-(23/60)k\beta].                     \tag{2}
$$

To see this, rotate $x,x'$ by $e^{I\alpha},e^{-I\gamma}$, with $I$ a unit imaginary quaternion. The sign of $I$ can make the new normalized dot product at least $z\cos(\alpha+\gamma)$. The exponent cost divided by $k\beta$ is at most
$$
 \max\{a(1-\cos\alpha), b_*(1-\cos\gamma)\}
                 +[1-z\cos(\alpha+\gamma)]/4 .                       \tag{3}
$$
Indeed cap radii $(1+\beta)^{-1}$ around the rotations cost the first term up to polynomial factors by their volume and the bounded angular slopes divided by $k\beta$. The two normal means differ by half the difference of the rotated inputs. Their overlap is $2\Phi(-\sqrt\beta\,|d-d'|)$ by the bisecting plane, giving the second term up to polynomial factors even throughout the caps. Here $\Phi$ is the standard normal cdf. Integrate the smaller cap mass times the lower bound for any two such normals by concavity of the pointwise minimum. This accounts for the **larger** of the two angular costs.

If $z\ge-1/2$ use zero angles, costing at most $3/8$. Otherwise put $w=\sqrt{(1+z)/2}$, $q_0=-z=1-2w^2$, $\cos\theta=w/q_0$. Choose $\alpha+\gamma=2\theta$ with the maximum in (3) at most $p=(a+b_*)(1-\cos\theta)/2$. Indeed if either field is at most $p/2$ it permits the whole angle. Otherwise the allowed angles sum to at least $2\theta$ by convexity of $x\mapsto\arccos(1-p/x)$ for $x>p/2$ (derivative $-\sqrt p/(x\sqrt{2x-p})$). The cases $p=0$ are immediate. Thus (3) costs at most
$$
 w(1-\cos\theta)+(1+q_0\cos(2\theta))/4
       =w-\frac{w^4}{1-2w^2}<23/60 .
$$
On $[0,1/2]$ this last function is concave by its power series. Its tangent at $233/500$ has positive slope and value below $23/60$ at $1/2$. This proves (2).

Average $g$ over the noise on $-A$ at fixed exterior, obtaining a function $G$ of $Z_A$. For each $x$ write $h_A$ for its variance in the noise on $A$ alone. The mean is $v$. Along an orbit the squared gradient of $v$ in $q$ is at most $k\beta h_A$ by Gaussian differentiation and projection on first Hermites. The tilted three-sphere has Poincaré constant bounded by an absolute constant uniformly in the tilt by [AR290 §5](angular290.md), using the unimodal radial density and the round two-sphere inequality. Thus on each orbit $\operatorname{Var}G\le(1+Ck\beta)E h_A$. For any two orbit output laws, the common mass times the squared difference of their means is at most twice the sum of their variances, by integrating against their common part. Average and apply total variance to bound $\operatorname{Var} v$ at the fixed exterior by $C(1+\beta)^C e^{23\beta/10} E h_A$. Bounded $g$ suffices by truncation in $L^2$. At fixed $D$ the centered conditional averages defining $h_A$ are orthogonal for disjoint stars in the Gaussian product. Color the vertices greedily with at most seven colors and exchange rows to get (1).

## 3. A different estimate for the unselected vacuum

Use the stationary Wilson pair. Reveal $Y_t^*=tD+B_t$ for $0\le t\le T=4\beta$, with independent standard Brownian motion. The final datum divided by $T$ is exactly the channel of §1. Write $E_t$ for posterior expectation and $\mu_t$ for the posterior pair. Its positive density relative to the original pair is proportional to
$$
                 \exp(Y_t^*\cdot D-t|D|^2/2).
$$
The residual crossing coefficient is $\beta-t/4$. Let $L_t$ be the **unrestricted** round gradient operator of the pair in this law. No joint gauge restriction is put on a tilted law. For $J_t a=a\cdot(D-E_tD)$, with deterministic measurable cutoff $r_t>0$, put
$$
 K_t=\|J_t^*\mathbf1_{[0,r_t]}(L_t)J_t\|,\quad
 H_t=\int_0^t k_l\,dl ,
$$
where $k_t\ge0$ is a deterministic integrable budget. For bounded real $u(D)$, put $\delta=E\operatorname{Var}_T u$. For measurable deterministic $0<\eta_t\le1$,
$$
 \boxed{\quad
 \operatorname{Var}u\le e^{H_T}\delta\left[
  1+\int_0^T (1+\eta_t^{-1})e^{H_t-H_T}
    \left(\frac1{r_t}+\frac{T-t}{2r_t^2}\right)dt\right]
 +\|u\|_\infty^2 \int_0^T e^{H_t} E[((1+\eta_t)K_t-k_t)_+]\,dt .
 \quad}                                                           \tag{4}
$$
One may replace $(1+\eta_t)K_t$ in the excess by its minimum with $\|J_t^*J_t\|$, the ordinary posterior covariance norm. The bracket in (4) includes **all** the discarded levels. There is no dimension factor.

On UV235 take $k_m=(\log m)/T\to3\pi^2/44>2/3$ and use
$$
 r_t=e^{-(T-t)/4},\qquad \eta_t=e^{-(T-t)/12}/50,\qquad k_t=(1+\eta_t) k_m .
$$
Then $e^{H_T}=O(m)$ because $\int_0^T\eta_t dt\le12/50$. For any $k_t\ge5/8$ the bracket is bounded by an absolute constant, since $1+\eta_t^{-1}\le51e^{(T-t)/12}$ and $5/8-1/2-1/12>0$. Thus the single estimate
$$
      \int_0^{4\beta} e^{k_m t} E[(K_t-k_m)_+]\,dt=o(1)               \tag{5}
$$
in stationary time, spatial volume first at each mesh, then refinement, gives [MC290 (6)](critic290.md) with a common coefficient. On the total match with uniformly integrable squares, constants and convergence of fixed physical time Grams including zero specified there, this implies a simple vacuum and a positive edge. For simplicity alone it is enough for every $\epsilon>0$ to choose budgets with bracket times $e^{H_T}$ at most $C_\epsilon m$ and final integral without $\|u\|_\infty^2$ at most $\epsilon$ eventually. Indeed (4) gives precisely the defect estimate used in MC290 (6)–(7). These are sufficient tests. A fixed multiplicative slack below $k_m$ in the threshold of (5) would be too strong by (7).

### Proof

Write $V_t=\operatorname{Var}_t u$. Differentiation of the posterior gives
$$
               -(E V_t)'=E|\operatorname{Cov}_t(u,D)|^2 .           \tag{6}
$$
For example average the posterior mean squared in the observation density. The prior compactness gives the likelihood $F=E\exp(y\cdot D-t|D|^2/2)$ and its analogue $F_u$ with $u$ inserted. Both solve the backward heat equation. Integrate $F_u^2/F$ against the centered heat kernel at time $t$. Its derivative is the integral of $F|\nabla(F_u/F)|^2$ against that kernel by the product rule, and the gradient is the stated covariance. The Gaussian tails pay for the differentiations at positive time. Bounded convergence at zero follows by scaling the centered Gaussian.

Let $g_T=E_Tu$, $s_t(D)=E[g_T\mid Y_t^*,D]$. The remaining observation is $Y_t^*+(T-t)D+\sqrt{T-t}\,N'$ with fresh standard Gaussian. In posterior norm and gradient form $\mathcal E_t$,
$$
 E\|u-s_t\|_t^2\le\delta,\qquad
 E\mathcal E_t(s_t)\le(T-t)\delta/2,\qquad
 \mathcal E_t(J_ta)\le1/2\quad (|a|=1).
$$
Indeed $E|u-g_T|^2=\delta$ pays for both the squared prediction error and the residual Gaussian variance. First Hermites bound the squared Euclidean gradient in $D$ by $T-t$ times this conditional variance. The two half derivatives to the spheres cost a combined factor $1/2$.

Put $Q=\mathbf1_{(r_t,\infty)}(L_t)$. The covariance against any unit $a$ is bounded in absolute value by
$$
 \sqrt{K_t V_t}+\frac{\|u-s_t\|_t}{\sqrt{2r_t}}
       +\frac{\sqrt{\mathcal E_t(s_t)}}{\sqrt2\,r_t}
$$
by splitting the high term into $u-s_t$ and $s_t$ against $QJ_ta$ and using the spectral bound on each high component. The estimate is simultaneous in $a$. Square with weights $1+\eta_t,1+1/\eta_t$ between the first and remaining terms, and a factor two within the latter. Alternatively bound the entire square by $\|J_t^*J_t\|V_t$. Since $V_t\le\|u\|_\infty^2$, use (6), multiply by $e^{H_t}$ and integrate to obtain (4). All fixed-cutoff tilted forms are smooth positive on a compact manifold. The spectral projections are measurable, for example by conjugating with the square root density to a fixed Laplacian plus a continuously varying bounded potential and using bounded Borel approximation.

At $t=0$ the full covariance norm is at most $1/4$ in the actual pair. Distinct links have zero cross covariance by a central flip at an unshared endpoint. Haar vertex action makes each one-link covariance scalar of trace at most one. This first bound alone does not control the weighted integral (5).

## 4. A forced excess and controls

There is an actual lower counterpart on the nonstatic Wilson readings of [UV235 §3 (5)–(6)](outside235.md), given its history, approximation, geometry and limit inputs. In the stationary order there, for some constants $c,C_0>0$,
$$
 \liminf_m\liminf_{s\to\infty}
 \int_0^{4\beta}e^{k_m t}E[(K_t-k_m+C_0/T)_+]\,dt\ \ge c              \tag{7}
$$
at $r_t=e^{-(T-t)/4}$. This charges **projected** covariance, including a possible thin initial layer. Fix a sufficiently late but fixed stage and one centered buffered column in UV235 (6). On the stationary cylinders let $f$ be its row prediction. There are constants $B,c_0,a_0>0$ independent of the refinement and sufficiently large side, with $\|f\|_\infty\le B$, $\|f\|^2\ge c_0$ and $f=P^{\lfloor a_0 m\rfloor}f_*$ for a bounded row prediction $\|f_*\|_\infty\le B$. The norm lower follows already on the indicated $[1,2]$ band and the free time buffer supplies $a_0$. Hence $\|f\|^2-\langle f,Pf\rangle=O(1/m)$ by §1. Take $u=E[f(X)\mid D]$. Then $E[u\mid Z]=E[f(X)\mid Z]$, so $\operatorname{Var}u\ge\langle f,Pf\rangle$ and $\delta\le\|f\|^2-\langle f,Pf\rangle$. Use (4) with the same $\eta_t$ as in (5) and $k_t=(1+\eta_t)(k_m-C_0/T)$. For each fixed $C_0>0$ this exceeds $5/8$ eventually. The first term costs at most a constant independent of $C_0$ times $e^{-C_0}$ by the bracket bound and $\int\eta_t dt\le12/50$. Choose $C_0$ so large this is less than $c_0/4$. The second term is at most a constant times $B^2$ times the integral in (7). In particular replacing $k_m$ inside the positive part of (5) by $k_m/(1+\eta)$ for any **fixed** $\eta>0$ fails even with the unchanged weight. No all-family identification enters. This is an obstruction to the stronger budget, not to (5).

* **Massive and massless controls.** Take independent stationary Gaussian modes as in [BD289 §6](bond289.md), correlations $q_i=e^{-E_i/m}$ and $v_i=\operatorname{Var}D_i=q_i/[2\beta(1-q_i)]$. The conditional variances of $D_i$ are $v_i/(1+t v_i)$. The corresponding pair gradient levels are $(1+t v_i)/(2v_i)$, by diagonalizing in the orthonormal sum and difference. Thus $K_t$ takes the maximum of those variances whose levels are at most $r_t$, or zero. At $E_i\ge h>0$, choose $v=[2\beta(e^{h/m}-1)]^{-1}$, $k_t=(1+1/T)v/(1+tv)$, $\eta_t=1/T$, $r_t=T^2$. Then the excess vanishes, $e^{H_T}=(1+Tv)^{1+1/T}=O_h(m)$ and the bracket is bounded by $1+(1+T)(1/T+1/(4T^2))$. This tests the variable budget, while the constant in (5) misses the Gaussian initial peak. With one $E_i=1/m$, the centered clipped variable $u=\max(-1,\min(1,D_i/\sqrt{v_i}))$ has fixed positive variance, yet $\delta\le1/(Tv_i)=O(m^{-2})$ by applying the same clipping to the noisy observation. This defeats any of the stated weak budgets with arbitrarily small defects. Both estimates also follow directly for the Gaussian channel, where the same proof of (4) uses Gaussian integrals. The first Hermite survives after normalization at every finite wait with the same one-step ratio.
* **Persistent hidden sign.** In [CB290 §6](compact290.md) change the sign weight from $e^{-\sqrt N}$ to one, keeping the stationary pair and its altered spatial action, at $s=2M$ and the same running. The two equal-sign sectors have equal mass, the total probability of opposite signs is exponentially small in $N$ since $J/A$ is bounded below one, and the plaquette sums have the indicated signs except with exponentially small probability by the independent plaquette bound there. Hence $f(X)$ equal to the sign of that sum is centered by symmetry, has variance one and $\langle f,Pf\rangle\ge1-e^{-cN}$. With $u$ as in (7), $\delta\le e^{-cN}$ and $\operatorname{Var}u\to1$. This satisfies the local upper (1), including the star sweeps, and fails the weak covariance test even with variable budgets. By the eigenvalue principle an invariant eigenfunction retains its ratio at every finite wait. The small minority in the original CB290 example alone would not force failure of a bounded defect test. No replacement of the spatial Wilson weight is made in (1), (4) or (7).

## 5. Why the global operator test (5) itself fails in the volume-first order

[Additional finite controls](altern291extra.py).

The obstruction in (7) can be strengthened using spatially rare observation events. On spatial sides tending to infinity through powers of two, for the actual stationary Wilson pair, uniformly in $T-1\le t\le T$, one has
$
   \liminf_{\beta\to\infty}\liminf_{s\to\infty}
          \inf_{T-1\le t\le T}\Pr\{K_t\ge 1\}=1,\qquad r_t=e^{-(T-t)/4}.  \tag{8}
$
Thus (5) fails by integration over the last unit along these sides. This rules out a global posterior norm bound with that threshold in this order. It does not produce a persistent physical state.

### Fixed local costs

For every fixed $\epsilon>0$, any elementary plaquette has probability at most $C_\epsilon e^{-c_\epsilon\beta}$ of chordal distance above $\epsilon$ from identity on these stationary cylinders at large $\beta$. First take time circumference also a power of two at least four, and write $V$ for the number of spacetime sites. In reflection through two opposite vertex planes, the reflected open halves are conditionally independent copies given the tangential plane links, by assigning each plaquette to a half or to the plane. Cauchy bounds the probability of an event in the closed first half by the square root of the probability of the event together with its reflection.

Starting with the plaquette event, double along an axis containing an edge of the plaquette by reflecting the occupied interval about its terminal vertex plane, repeating until the circle is covered. Each step fits the current closed interval into a closed half and doubles its number of unit intervals. Likewise for the other edge direction. In either remaining direction put the single occupied plane at the midpoint of a length-two interval, and double that interval by the same procedure. Occupied planes stay at odd offsets from its ends. Thus $V/4$ distinct plaquettes are marked, each having the same bad threshold, and the original probability is at most the probability of all the marks to power $4/V$. The cost of these marks is at least $\beta\epsilon^2 V/8$. The partition function is at least $\exp[-C V\log(1+\beta)]$ by putting every link within $\beta^{-1/2}$ of identity. Take time to infinity at each spatial side using the stationary Perron limit. The result includes time plaquettes, of chord distance $|X_e-Y_e|$ in the transported frame. Consequently any fixed off-cut observation $Y_t^*/t$ is within fixed tolerance of the true $X_e$ except with exponentially small probability, by the Gaussian tail and $D=(X+Y)/2$.

### Erasing a finite cut costs polynomial comparison after averaging

Let $A$ consist of every spatial link crossing the boundary of a fixed $4\times4\times4$ vertex cube, $n=|A|=96$. Let $F_A$ be $|Y^*_{t,A}|\le h$ with fixed small $h>0$. Given the entire pair its probability is bounded below by
$
 p_0=\Pr\{|B_{t,A}|\le h\}\exp[-tn/2-h\sqrt n]>0
$
since $|D_A|\le\sqrt n$. For events $B$ involving only $X$ and observations off $A$ we claim
$
                 \Pr(F_A\cap B)\le C(1+\beta)^C p_0\sqrt{\Pr(B)} .    \tag{9}
$
One cannot just compare the two densities pointwise on the pair.

Condition only on $Y^*_{t,-A}$. The conditional crossing coefficients are $\beta$ on $A$ and $\beta-t/4\ge0$ off $A$, besides identical one-row factors. Remove the crossing on $A$, writing its weight before removal as
$W=\exp[-\beta |X_A-Y_A|^2/2]$.
The normalized removed law $Q$ is a mixture of iid pairs. Indeed the remaining nonnegative crossing is a positive mixture of identical product factors by the Gaussian exponential identity, with one-row normalizations absorbed into the mixture. Partition the compact $A$ coordinates into at most $C(1+\beta)^C$ sets of diameter at most $\beta^{-1/2}$ by a net. In every iid component put both endpoints in the same cell and both in $B$ (read $B$ on either row with the same observation). Cauchy over cells, then Jensen over components, give with $\ell=c(1+\beta)^{-C}$
$
 Q[W]\ge\ell,\qquad Q[W1_{B(X)}]\ge\ell\, Q[B(X)]^2 .
$
Given $X,Y$, the erasure probability is at most
$C p_0\exp[t |X_A-Y_A|^2/8]$, by $|D_A|^2=n-|X_A-Y_A|^2/4$ and the bound on the observation radius. Multiplication by $W$ cancels this growth since $t\le4\beta$. Thus the conditional joint probability costs at most
$C p_0 Q[B(X)]/Q[W]\le C p_0\ell^{-1}\Pr(B\mid Y^*_{t,-A})^{1/2}$.
Average and use Jensen. This proves (9). The event used for the comparison cannot use the true second row as well.

### Finding and using a good face

Take the sixteen parallel links on the positive first-coordinate face, oriented outwards. Neighboring face links $X_i,X_j$ bound a spatial plaquette whose other two edges are off the cut. Choose a spanning tree of this face grid. Using the observed off-cut edges $Y_t^*/t$ normalized to unit quaternions, transport each of the sixteen links along the tree to the frame of one root link. Each transport $U_i$ is a real orthogonal map given by left and right multiplications. On a square take $a$ the transverse link from the inner endpoint of $i$ to that of $j$, and $b$ from the outer endpoint of $i$ to that of $j$, inverting if necessary. Then $|X_i-a X_j b^{-1}|=|X_i b X_j^{-1}a^{-1}-1|$. Use the observation substitutes for $a,b$ in the transports. For a fixed tree the triangle inequality along its edges and the preceding local estimates give
$
 \Pr(B_A)\le C e^{-c\beta},\qquad
 B_A=\left\{\left|4^{-1}\sum_{i=1}^{16} U_i X_i\right|^2<15\right\}.
$
Indeed each transported value differs from the root by at most the path length times the maximum sum of a plaquette and two normalized edge errors per step. These may be taken smaller than any fixed positive tolerance at the stated cost. The event itself involves only the first row and the off-cut observations. Normalize zero observations arbitrarily.

Pack $N\to\infty$ disjoint such cuts. Given the pair the erasures are independent, each with probability at least $p_0$, so with probability tending to one at fixed $\beta$ at least $N p_0/2$ occur. This holds uniformly over the last unit of times since the infimum of $p_0$ there is positive at fixed $\beta$. The expectation of the sum of $1_{F_A}\mu_t(B_A)$ is at most $C N p_0 e^{-c'\beta}$ by (9) and conditional expectation. Thus except with probability $O(e^{-c'\beta})+o_s(1)$ some erased cut has posterior bad probability at most $1/100$, by Markov. The choice uses only the observations.

At such a cut set $H(X)=4^{-1}\sum U_iX_i$, with $|H|\le4$. We have $E_t|H(X)|^2\ge 15(99/100)$. The full posterior is also a mixture of iid pairs by the nonnegative residual crossing, so $E_t H(X)\cdot H(Y)\ge0$. Simultaneous center flips in both rows at every cube vertex change signs only on the cut. This preserves the prior and the quadratic tilt, negates $H$ and changes the linear exponent by at most $2h\sqrt n$. Hence $|E_t H(D)|\le2(e^{2h\sqrt n}-1)$, which can be made less than $1/4$ once and for all. Thus
$
 \|J_t^*J_t\|\ge\frac14\operatorname{Tr}\operatorname{Cov}_t H(D)
 \ge \tfrac14\left[\tfrac{15}{2}\tfrac{99}{100}-\tfrac1{16}\right].
$
Here the four rows of the linear map $H$ are orthonormal. The part discarded in $K_t$ has norm at most $1/(2r_t)\le e^{1/4}/2$ by the same gradient bound as in §3. The difference exceeds one. This proves (8). No assertion follows at a fixed aspect before the spatial limit, where the very rare erasures need not occur.

### Arbitrarily large projected covariance

In fact for every fixed $L<\infty$, (8) holds with $K_t\ge L$. Repeat the proof with any fixed integer side $d\ge4$ for the inner cube, $6d^2$ cut links and $d^2$ on the chosen face. Normalize its sum by $1/d$ and set the bad threshold for the squared norm to $15d^2/16$. The tree has fixed finite length, so all angular tolerances and $h$ can be chosen after $d$. All costs in (9) are polynomial in $1+\beta$ for this fixed $d$. The four rows of the sum still have unit norm and are orthogonal. The projected lower becomes
$
                 \tfrac14\left[(15d^2/32)(99/100)-1/16\right]-e^{1/4}/2 .
$
Choose $d$ before either limit. This argument gives no rate for $d$ growing at a prescribed side. It also explains the role of the unrestricted directions. The near sign symmetry used in the lower is a simultaneous vertex gauge of the original fields. A gauge-invariant physical signal cannot distinguish the two signs by itself.

## Sources and decision

Brice Huang, Sidhanth Mohanty, Amit Rajaraman and David X. Wu, [§6, Lemmas 6.4, 6.6 and 6.10, especially proof of 6.10](https://arxiv.org/pdf/2411.09075v2#page=29), use the covariance norm along stochastic localization. With identity driving matrix and stopping on exceeding $K$ before $T$ with probability at most $p$, the posterior resampling form is the expected posterior variance. Their proof bounds this below by $e^{-TK}$ times original variance minus $p$ times squared oscillation, by comparison with the stopped variance. The spin glass application needs additional model-specific hypotheses. We use no such estimate here. Equation (4) controls the discarded eigenspaces by smoothing with the remaining observation and integrates the expected positive part. Formula (3) uses the output decomposition within an orbit and the Gaussian overlap on two caps directly. Searches of main and open PRs for Wilson vertex star, Wilson Gaussian mixture overlap, Yang Mills conditional gauge orbit and Wilson posterior covariance Gaussian returned no matches. Compare [GS290](gauge290.md) for the different single-link estimate. The finite diagnostics check the angle cost, the posterior split, budget constants and adverse controls. No Wilson sampling.

**Decision.** Retire the global criterion (5) for the stationary volume-first order. Test the actual covariance against each bounded matched reading in (6), retaining the same projected decomposition and charging the prevalence of erased surfaces instead of selecting the worst surface anywhere on a large side. The obstruction is to a sufficient estimate only.
