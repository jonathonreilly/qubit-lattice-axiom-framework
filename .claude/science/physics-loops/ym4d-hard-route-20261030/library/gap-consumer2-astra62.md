# Repo search

FINISH row 2139, research text at `41fda3406`. The search of `origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141` for the row names, once-used complementary links, sphere-to-ball and raised-link walk terminology returned no hits. The direct source in this checkout is Claude Fable's `library/gap-consumer-fable-2138.md`, §4 Theorem C. It bounds the unstopped walk remainder by $A_n(\beta)$ and leaves exponential summability and the covariance estimate open.

On the same five refs, searches for Brydges–Fröhlich, random-walk representations, Simon–Lieb, strong-coupling shell estimates, and Wilson/strong-coupling terms near `4/5`, `0.8`, `43/50` and `7/10` gave these hits on main (`8b11ae2bb95`), under `research/mass-gap/`.

- `library/gap-seed-limit.md:246–258`, Theorem L, gives exponential decay on dyadic cylinders and specified tori if $S(n;(2n)^3)<1/5041$. `library/gap-seed-shape.md:332` gives a recursion assuming a strong-coupling seed bound and the doubling and shape theorems. Neither supplies a seed value at $4/5$.
- `library/gap-crux-fp.md:139` poses the gauge analogue of Simon–Lieb. `library/gap-skeleton-max-b.md:78,150` asks for infinite-volume clustering at one coupling and for entry into a uniformly clustering class of effective actions. `library/gap-kappa-order.md:132` reports a mean plaquette of $0.1925$ at $0.8$. These give no bound on the shell cumulant.
- `library/prior/gap-prior.md:176,210` records a strong-coupling implication from a convergent character expansion and separately cites clustering from a truncated-Hamiltonian gap. Neither gives the required quantitative Wilson bound. `ROWS.md:29` and `library/prior/gap-crux-lit-nonab.md:132,263` are a literature brief and bibliographic hits on gauge and Higgs methods.

The earlier `library/prior/repo-search-2026-11-08.md` concerns other obligations. The target-specific prior file is absent. No competing assignment for this walk was located in `library/open-registry.md`.

**CITED.** Carbon (agy), row 2016, and Neon (agy), row 2105, give the four-colour construction. Rows 2116–2119 build and check the two-colour graph and full KP through $7/10$ on even tori with every period at least six. Row 2135 supplies conditional single-link damping, checked in row 2136. Row 2137 treats the pole in the normalized staple response. Row 2138 keeps the joint partition-function ratio. Ethan Sussman and Levent Alpoge, with Claude and Codex, give the Wilson probability, cumulant identity and GL3–GL4 in `YM4_sketch_500.tex:239–271,284–293,326–359,2195–2239` at `31a47c543775`. See `library/sa-index/chunk-01.md`, `chunk-02.md` and `obligations.md`. CA-I, `theorem_0_complete_account_raw_I.tex:447–466,2705–2710`, uses trace normalized to one and expressly leaves clustering out of its Theorem 0. Balaban's RG estimates are credited via `library/lit-balaban.md`. No estimate from those papers enters the calculation below.

The follow-up five-ref searches for finite-memory local times, walk visit-factor penalties, raised partition-function ratios and shell link radii, and for covering-tree/Bethe-lattice local times, visit factorials and cavity recursions for returning excursions, returned no hits.

## Falsifier fixed before computation

The target at $\beta=4/5$ is $|\operatorname{Cov}_\Lambda(F,H)|\le C\|F\|_\infty\|H\|_\infty e^{-m d}$ for bounded local gauge-invariant observables at support distance $d$. The rate $m>0$ is uniform over all even rectangular four-tori with every period at least 26. The prefactor may depend on the support shapes, independently of their placement and the periods. First check the Haar moments, the one-bond eigenvalues and the conditional one-link mean. Then independently reconstruct the walk sum through depth eight. A pass requires a proved exponential bound with constants uniform in the torus, followed by a proof for truncated correlations. A finite-depth ratio is diagnostic only. If a certified asymptotic rate of the chosen majorant is at least one at $4/5$, record its strict convergence threshold and apply K3 to that style. A failed upper estimate alone leaves the actual rate open.

For a root $v$ in the six-regular selected-link graph, row 2138 uses
$$
A_{n,\Lambda}=\left(\frac{\beta}{2}\right)^n
\sum_{\omega=(v=s_0,\ldots,s_n)}
\frac{u^{\max(d_2,d_3)}}{\prod_y(k_y+1)!},\qquad u=u(6\beta).
$$
Here $k_y=\#\{0\le i<n:s_i=y\}$ and $d_c$ counts complementary links of colour $c$ appearing exactly once among the $n$ plaquettes, with traversals counted with multiplicity. All estimates below hold for every root.

**PROVED (normalizations, by hand).** Write $x=\tfrac12\operatorname{tr}U$. Haar class density is $2\sqrt{1-x^2}/\pi$. Its even moments satisfy $M_0=1$, $M_{2j}/M_{2j-2}=(2j-1)/(2j+2)$ by integrating the derivative of $x^{2j-1}(1-x^2)^{3/2}$. Thus $M_2=1/4$ and $M_{10}=(1/4)(3/6)(5/8)(7/10)(9/12)=21/512$. The uniform four-ball adds the independent radial density $4s^3$, giving $1/6$ for one coordinate's second moment. GL3 with $k=2l$ divided by its constant-mode value gives $r_k=I_{k+1}(\beta)/I_1(\beta)$, $r_0=1$. In the fundamental channel $\chi_1=2x$ and the normalized mean is $H'(a)/H(a)=I_2(a)/I_1(a)$ for $H(a)=\mathbb E e^{a x}=2I_1(a)/a$. Its slope at zero is $M_2=1/4$. As a dimension check, $\chi_2=4x^2-1$ takes the value $3$ at the identity. Its normalized quadratic coefficient is $(4M_4-M_2)/(2\cdot3)=1/24$ since $M_4=1/8$, agreeing with $I_3(\beta)/I_1(\beta)\sim\beta^2/24$. The conditional field has norm at most $6\beta$, and differentiation of the tilted mean gives a variance, so the bound uses $u(6\beta)=I_2(6\beta)/I_1(6\beta)$. The visit factorial is $2$ for one step and $4$ for two steps. At depth two the six returns have $d=0$ and the thirty continuations have $d=2$ because different elementary squares through a shared link share no other link. Hence $A_1=6(\beta/4)u$, $A_2=(\beta/4)^2(6+30u^2)$.

## Independent depth-eight reproduction

**ARGUED (exact external diagnostic).** `ym4d-consumer2/recount.py` starts from the even and odd endpoints of a selected link of axis $i$. Its two adjacent neighbours at the even endpoint have axis $i\mathbin{\mathrm{xor}}1$, the two at the odd endpoint have axis $i\mathbin{\mathrm{xor}}2$, and the parallel neighbours are its translates along $i\mathbin{\mathrm{xor}}3$ (row 2116). The four corners recover the plaquette. Counting occurrences in the full prefix gives the two singleton counts. For roots of both selected colours, the resulting integer $(n,d,P)$ histograms agree entrywise with the respective row-2138 file at every depth $1,\ldots,8$. All coordinates used lie within $n+2$ of the root in each axis, so a period of 26 cannot identify distinct lifted links at these depths. The one-step and two-step polynomials above fix the first denominators and powers independently. The Bessel bounds here use the Haar series with a positive exponential-tail enclosure. The file `ym4d-consumer2/recount.out` gives all four couplings and outward integer endpoints. Row 2138 printed its two bounds rounded to nearest at nine decimal places, which accounts for one-unit differences in the last printed place. At $4/5$ the following pairs are in units of $10^{-9}$.

| $n$ | Lower | Upper |
|---:|---:|---:|
| 1 | 850547423 | 850547424 |
| 2 | 842859099 | 842859100 |
| 3 | 742816019 | 742816020 |
| 4 | 683792472 | 683792473 |
| 5 | 613896536 | 613896537 |
| 6 | 560795287 | 560795288 |
| 7 | 508403830 | 508403831 |
| 8 | 464809007 | 464809008 |

The run used the machine numeric lock and single-thread settings. The host denied the request to lower the process priority. These counts are outside the Lean kernel and supply no asymptotic premise.

## Choice of asymptotic test

Lift each directed walk from its starting vertex to the six-regular covering tree of its graph component. Keep the entire departure local time on the tree, including returns arbitrarily far back in the walk. Keep $u^{d}$ on the physical torus. This upper bound drops exactly the visit identifications lost upon lifting. Its companion with $u=1$ is submultiplicative by splitting a walk on the tree. The test will use the exponential rate of these sums. For the named observable inequality, even a convergent remainder still needs a neutral shell estimate.

**PROVED (the falsifier).** Write $z=\beta/2$. Denote the undamped tree sum by $T_n(z)$ and the lifted sum with physical damping by $B_{n,\Lambda}$. Merging local times increases the denominator because $(a+b+1)!\ge(a+1)!(b+1)!$. Lifts from a fixed root are in bijection with walks downstairs. Thus $A_{n,\Lambda}\le B_{n,\Lambda}\le T_n$. The same factorial inequality, applied at a time cut, and transitivity of the tree give $T_{n+m}\le T_n T_m$. If $M_\Lambda$ is the number of physical links then $B_{n,\Lambda}\ge u^{M_\Lambda}T_n$ at positive coupling. Therefore on *every* fixed allowed torus $B_{n,\Lambda}^{1/n}$ tends to the tree rate $\rho=\inf_{n\ge1}T_n^{1/n}$, which is also its volume-uniform rate. Existence of the limit follows by writing $n=jm+r$ in the submultiplicative bound and then taking the infimum over $m$.

For simple random walk on the tree let $L_i$ count earlier occurrences of the site at time $i$. Then
$$
T_n=(3\beta/2)^n\,\mathbb E\prod_{i=0}^{n-1}(1+L_i/2)^{-1}.
$$
The probability of ever returning after departure is $1/5$. Indeed the distance walk takes its inward step with probability $1/6$, and $5^{-j}$ is harmonic at distances $j\ge1$. Starting at one and stopping at zero or $m$ gives $(5^{-1}-5^{-m})/(1-5^{-m})$ for hitting zero first. Let $m$ tend to infinity. By restarting at each return, the expected number of positive-time returns is $1/4$. Consequently $\mathbb E\sum_iL_i=\sum_{j=1}^{n-1}(n-j)\Pr(X_j=X_0)\le n/4$. Bernoulli's inequality gives $1+k/2\le(3/2)^k$, and Jensen's inequality for the exponential yields
$$
\rho(\beta)\ \ge\ (3\beta/2)(2/3)^{1/4}.
$$
At $4/5$ the fourth power of the right side is $864/625>1$. This is an asymptotic K3 for the covering-tree comparison even with every physical singleton retained. The comparison loses returns around nontrivial cycles of $G$. For the original sum on a fixed finite graph with $V$ selected vertices, factorial balancing gives $P\ge[(\lfloor n/V\rfloor+1)!]^V$, so its fixed-volume $n$th-root limit is zero. This illustrates why the tree lower bound cannot establish divergence of the original volume-uniform sum.

## Exact threshold of the comparison

**PROVED (tree enumeration).** Put
$$
D_z(t,s)=\sum_{a\ge0}\frac{(z^2ts)^a}{(a!)^2},\qquad
f_z(t)=1+\int_0^1 (1-s)\,\partial_s D_z(t,s)\, f_z(s)^5\,ds .
\tag{1}
$$
Take the least solution obtained by iterating from $1$. The operator that advances one edge along the unique simple path from the tree root to the final site is
$$
(K_z h)(t)=5z\int_0^1D_z(t,s)(1-s) f_z(s)^4h(s)\,ds.
\tag{2}
$$
Both equations keep the factorial for *all* departures from the same tree vertex.

Root the tree. An edge off the simple path to the final site has $a$ traversals in each direction. An edge on that path has $a$ returning traversals in each direction and one additional outward traversal. At a nonroot vertex let $t_0\ge1$ be its total arrivals from its parent, let $a_j$ be the returning excursions to child $j$, and put $M=\sum_j a_j$. Order the $M$ child calls and distribute them across the $t_0$ successive visits from the parent. There are $(M+t_0-1)!/[(t_0-1)!\prod_j a_j!]$ choices. At a vertex on the simple path its final nonreturning exit occurs after these calls. Specifying these lists at every occupied vertex reconstructs the walk by executing the calls in order. There is no extra ordering or symmetry factor for multiple visits to one child.

Except at the endpoint the vertex has $M+t_0$ departures. After division by its visit factorial the local counting factor is
$$
\frac{1}{(t_0-1)!\prod_j a_j!}\int_0^1 s^{M+t_0-1}(1-s)\,ds .
$$
At the endpoint there is one fewer departure and the same formula loses $1-s$. Count the root as one initial arrival from a fictitious parent and allow six children there. For an ordinary branch entered $a\ge1$ times and returned from each time, its mass $F_a$ includes every step departing within the branch, including its returns to the parent. With $F_0=1$ the preceding count gives
$$
F_a=\frac{z^a}{(a-1)!}\int_0^1 s^{a-1}(1-s)f_z(s)^5\,ds,\qquad
f_z(t)=\sum_{a\ge0} \frac{(zt)^a}{a!}F_a.
$$
This is (1). Finite-depth branches give its successive iterations, and all finite walks occur at finite depth. For $a$ returning entries and one final entry put $t_0=a+1$. At an endpoint the summed weight in the variable $t$ is
$$
g_0(t)=\int_0^1D_z(t,s)f_z(s)^5\,ds .
$$
At any preceding vertex choose the continuing child in five ways. Its $a_j$ earlier returns and final entry have one joint subtree weight. The other four children contribute $f_z^4$. Thus the weight with endpoint at depth $j$ in an entered branch is $g_j=K_z^j g_0$. The root boundary condition gives the *complete* length-generating series
$$
\sum_{n\ge0}T_n(z)=\int_0^1 f_z(s)^6\,ds+
6z\int_0^1(1-s) f_z(s)^5\sum_{j\ge0}(K_z^j g_0)(s)\,ds.
\tag{3}
$$
The first term counts walks returning to the root. All series here have nonnegative terms, so the rearrangements also hold with infinite total mass. As a small check, one excursion at the root contributes $6z^2/4$ and a simple two-step path contributes $30z^2/4$. Their sum is $T_2$.

**PROVED (radius).** For $0\le z\le37/100$, (1) is a uniform contraction on $1\le f(t)\le1+t/8$ in the supremum norm. Indeed $(1+s/8)^5\le1+s$ by convexity and $(9/8)^5<2$. The Bessel derivative is bounded by $z^2t/(1-z^2/2)$ by successive term ratios. Hence the increment in (1) is at most $t\,(2/3)z^2/(1-z^2/2)<t/8$. The Lipschitz bound is $5(9/8)^4 z^2/[2(1-z^2/2)]<2/3$, using $z^2<7/50$ and $(9/8)^4<13/8$. Uniform convergence of the iterates makes $f_z$ continuous in $z$ in that norm.

Write $q(z)$ for the asymptotic multiplier of (2). It can be determined with two-sided bounds without a spectral theorem. For $z>0$, put $a_j=\inf_t K_z^j1(t)$ and $b_j=\sup_t K_z^j1(t)$. Positivity gives supermultiplicativity of $a_j$ and submultiplicativity of $b_j$. Since $1\le D_z(t,s)\le(1-z^2)^{-1}<2$, $b_j\le2a_j$ for $j\ge1$. Thus $a_j^{1/j}\le q\le b_j^{1/j}$, with both sides converging to $q$ and $q^j/2\le K_z^j1(t)\le2q^j$. Finite iterates bracket $q$ within a multiplicative $2^{1/j}$, uniformly in the stated interval. This proves continuity, with $q(0)=0$. Monotonicity of (1) and the factor $z$ in (2) give $q(z')\ge (z'/z)q(z)$ for $z'>z>0$. In (3), $1\le g_0\le2(9/8)^5<4$. The series is finite exactly when $q(z)<1$ on this interval, including divergence at equality.

At $z=37/100$ the random-walk lower bound gives $\rho(2z)>1$ since $(111/100)^4(2/3)>1$. Therefore there is a unique $z_*$ in this interval with $q(z_*)=1$. The positive length series in (3) has its first singularity at $z_*$. Its radius gives
$$
\boxed{\displaystyle \rho(\beta)=\frac{\beta}{\beta_*},\qquad
 \beta_*=2z_*,\quad q(z_*)=1,\qquad \rho(\beta)<1\ \Longleftrightarrow\ 0\le\beta<\beta_* .}
\tag{4}
$$
To see the rate directly, the radius of the power series (3) in $z$ is $z_*$, and the limit of $T_n(1)^{1/n}$ is the inverse radius. Equations (1)–(2) involve functions of **one real variable** on a fixed interval. They determine the cutoff independently of a long-walk simulation or a limit of the original $A_n$. Every rational below the cutoff passes this comparison. Strictness implies there is no largest passing rational.

### Hand enclosure and uniform constants

**PROVED.** In the inequalities below each terminating decimal denotes an exact rational. The comparison threshold satisfies
$$
0.71402<\beta_*<0.715 .
\tag{5}
$$
In particular $71/100$ is the largest passing value on row 2138's hundredth grid. On every allowed torus the following bounds hold at $\beta=357/500=0.714$.
$$
A_{n,\Lambda}(\beta)\le 100000(35700/35701)^n,\qquad
\sum_{n\ge0}A_{n,\Lambda}(\beta)<100000 .
\tag{6}
$$

For the lower endpoint in (5) take $z=.35701$, $x=z^2<.12747$, and the positive test polynomials
$$
p=1+.0721s+.00165s^2,\qquad h=1+.04495s+.00075s^2.
$$
Write $J_k(P)=\int_0^1s^k(1-s)P(s)\,ds$, so $J_k(s^i)=1/[(k+i+1)(k+i+2)]$. On $[0,1]$ the binomial formula gives
$$
p^5\le P=1+.361s+.061s^2+.007s^3,\qquad
p^4h\le W=1+.3334s+.0516s^2+.0054s^3.
$$
For the first bound, with $c=.0721$, $d=.00165$ and $w=c+d<.074$, the sum of coefficients of degree at least three is at most $10(2cd+d^2)+10w^3+5w^4+w^5<.007$. The same expansion gives $p^4\le1+.2884s+.0378s^2+.00311s^3$. Multiplying by $h$ and using $s^j\le s^3$ for $j\ge3$ gives $W$.

In the right side of (1) with input $p$, the linear coefficient is at most $.12747 J_0(P)=.12747\cdot .5656<.0721$. Bound the entire remaining power series by a multiple of $t^2$. The quadratic term and the tail starting at degree three contribute at most
$$
\frac{.01625}{2}(.2001)+\frac{.00208}{12}\frac{.104}{1-.128/12}<.00165 .
$$
Here $x^2<.01625$, $x^3<.00208$, $J_1(P)<.2001$, $J_2(P)<.104$. The ratio after degree three is at most $x/12$ by (1). Thus $f_z\le p$ by iteration from one.

For (2) use $J_0(W)<.56014$, $J_1(W)<.19722$, $J_2(W)<.102$ and $J_3(W)<.063$, all obtained by the monomial integral above. The constant term is at most $1.78505\cdot .56014<.9999$. The linear coefficient is at most $1.786\cdot .1275\cdot .19722<.04494$. The quadratic contribution including all higher powers is bounded by
$$
1.786\left[\frac{.01625}{4}(.102)
  +\frac{.00208}{36}\frac{.063}{1-.128/16}\right]t^2<.000747t^2 .
$$
The linear and quadratic bounds are below $.9999$ times the corresponding coefficients of $h$, so $K_z h\le.9999h$ and $q(z)<1$. In (3) we have $g_0\le4h$, $h<21/20$, $f_z^6<3$, and $6z\int(1-s)f_z^5ds<6z$. The series is less than $3+6z\cdot4(21/20)/(1-.9999)<100000$. All terms are positive and homogeneous of degree $n$ in $z$, which proves (6).

For the upper endpoint in (5) set $z=.3575$ and take $p=1+.072s+.0016s^2$, $h=1+.0448s+.00072s^2$. We have $x>.1278$ and $x^2>.01632$. The first two nonconstant coefficients on the right of (1) at $p$ are at least
$$
.1278(1/2+.36/6+.05984/12)>.072,\qquad
(.01632/2)(1/6+.36/12)>.0016 .
$$
Iteration from this subsolution stays in the contraction interval and gives $f_z\ge p$. Now $p^4h\ge1+.3328s+.051s^2$. The first three coefficients of $K_z h$ exceed the corresponding ones of $1.0001 h$. For the constant use $1.7875(1/2+.3328/6+.051/12)>1.0001$. For the next two use $1.7875\cdot .1278(1/6+.3328/12+.051/20)>.0449$ and $(1.7875\cdot .01632/4)(1/12+.3328/20)>.000725$. Positivity gives $q(z)>1$. Together (4)–(5) give a hand enclosure for the asymptotic rate per walk step at $4/5$,
$$
\frac{160}{143}<\rho(4/5)<\frac{40000}{35701}.
$$

For any $0<\beta<\beta_*$ the constants can also be specified directly from (1)–(4). Take $z'=(\beta+\beta_*)/4$ and $C=3+48z'/(1-q(z'))$. Equation (3), $g_0\le4$ and $K_{z'}^j1\le2q(z')^j$ give $A_{n,\Lambda}(\beta)\le C[\beta/(2z')]^n$ uniformly. For plaquette couplings $\beta t_p$ with $0\le t_p\le1$, each walk gains a product of $t_p$ factors, the even-convex radius comparison still applies, and complementary fields have norm at most $6\beta$. The same upper bound follows.

## What happens at the shell

**PROVED (decoupling and the first local return).** Give physical links graph distance by joining any two in a common elementary plaquette. Let the supports of two bounded local gauge-invariant observables $F,H$ be at distance $d$. For large $d$, take $r=\lfloor d/2\rfloor$ and multiply the radii of all selected links at distances $r-1,r,r+1$ from the support of $F$ by $t\in[0,1]$. Write $X_p=x_v\cdot R_{vw}x_w$ for the unscaled plaquette half-trace, $a_p\in\{0,1,2\}$ for the number of scaled selected links in $p$, and $\lambda_p=t^{a_p}$ (one if $a_p=0$). Every plaquette touching layer $r$ loses its interaction at $t=0$, since its two selected links lie in the indicated three layers. No plaquette can jump across layer $r$. The remaining action is a sum of interior and exterior actions on disjoint link sets. Product Haar integration therefore gives independent Gibbs laws and independent Haar variables on unused layer links. This also cuts paths around the periodic boundary because the distance is the torus distance.

At $t=0$ the covariance is zero. Differentiating the bounded finite-volume integrals gives the exact identity
$$
\operatorname{Cov}_1(F,H)=
\beta\int_0^1\sum_{p:a_p>0}a_p t^{a_p-1}\,
\kappa_t(F,H,X_p)\,dt .
\tag{7}
$$
At a fixed $t$ put $G=(F-\mathbb E_tF)(H-\mathbb E_tH)$, so the summand is $\operatorname{Cov}_t(G,X_p)$. The shell is separated from both supports and $G$ is independent of the selected variable $x_v$ as a function of that coordinate. Applying row 2138's integration by parts to $x_v$ gives
$$
\kappa_t(F,H,X_p)=\frac{\beta}{4}\frac{Z_t^{e_v}}{Z_t}
\sum_{q\ni v}\lambda_q\big[
 \mathbb E_t^{e_v}(Y_{pq}G)-\mathbb E_t^{e_v}(Y_{pq})\,\mathbb E_tG\big],
\quad Y_{pq}=(R_{vw}x_w)\cdot(R_{v w_q}x_{w_q}).
\tag{8}
$$
Here only $v$ has its one-site law raised to the four-ball. The choice $q=p$ already stops at the other selected link $w$ of that plaquette. Its $Y_{pp}=|x_w|^2=1$. Let $H_0(b),H_1(b)$ be the sphere and ball means of $\exp(b x_1)$ and put
$$
b_v=\beta\left|\sum_{q\ni v}\lambda_q R_{v w_q}x_{w_q}\right|,\qquad
g_v=H_1(b_v)/H_0(b_v).
$$
Integrating $x_v$ first shows that the unnormalized marginal after raising $v$ is the original unnormalized marginal times $g_v$. In particular $Z_t^{e_v}/Z_t=\mathbb E_t g_v$. The $q=p$ contribution in (8) is exactly
$$
\frac{\beta}{4}\lambda_p\,\operatorname{Cov}_t(G,g_v).
\tag{9}
$$
This term has one walk step at every separation $d$. At $t=1$ the six staples can all align, or three can have each sign by choosing the six parallel middle links in the staples and setting all side links to the identity. The resulting $b_v$ are $6\beta$ and zero. At zero $g_v=1$, while $H_1(b)<H_0(b)$ for $b>0$ by averaging $H_0(sb)$ over the four-ball radius $s<1$. Continuity preserves this difference on neighborhoods of the two configurations and for $t$ sufficiently close to one. Both neighborhoods have positive Wilson probability. Raising the law therefore leaves a genuine local scalar insertion after centering. Gauge invariance alone gives $\mathbb E_t[x_v F]=0$ for a gauge-invariant $F$ by the centre transformation at one physical endpoint. It leaves (9) invariant.

**ARGUED (scope of the failure).** For paths that continue outside the other insertions, (6) controls the long remainder. It gives only a distance-independent bound on the one-step term (9). A cancellation with the other $q$ or a decay estimate for its changed-measure covariance would require a further argument. No lower bound on the physical truncated correlation follows from (9). Thus even on the interval where (6) proves summability, this shell calculation supplies no clustering coupling.

## Arithmetic replay and disposition

**ARGUED (independent finite check of the tree formula).** `ym4d-consumer2/check_tree.py` expands (1)–(3) as formal power series and separately enumerates walks as reduced words in six involutions. Both give the length coefficients $1,3,9,51/2,289/4,811/4,4553/8$ through order six. At order three the count by hand is $36/12+180/8=51/2$ according as the second step returns or continues. At order four the only possible earlier departures at the same vertex are returns at lag two. Two successive immediate-reversal indicators are independent Bernoulli variables of parameter $1/6$ under simple random walk, giving $3^4(1-1/18)^2=289/4$. These checks test the endpoint factorial in (3).

**ARGUED (fine enclosure, kernel replay pending).** The degree-five rational polynomial tests in `ym4d-consumer2/tree_rate.py` give $0.71417877<\beta_*<0.71417878$ in external exact arithmetic. `tree_rate.out` records the endpoint witnesses. For an upper test, replace the omitted powers of $t$ by $t^5$ and bound the tail including degree five by that coefficient divided by $1-z^2/30$ in (1), or $1-z^2/36$ in (2). These ratios follow from the factorial denominators and $s,t\le1$. A lower test discards higher degrees. The polynomials have nonnegative coefficients, constant term one, and $p(1)\le9/8$. Comparing with (1) gives the cavity enclosure by contraction. Comparing all coefficients in (2) with the positive test $h$, strictly at the constant term, gives $q<1$ or $q>1$.

`ym4d-consumer2/TreeThreshold.lean` specifies four closed integer tests at those two rational endpoints. They multiply the witness polynomials, integrate their coefficients with denominator $32!$, clear the positive denominators and check the cavity and spine comparisons. Its intended trusted base is the Lean 4.36.0 kernel, `Init` and ordinary reduction of `decide`. Replay from the lane with `lean -j1 -M 1500 ym4d-consumer2/TreeThreshold.lean`. The compiler was unavailable here, so the fine decimal enclosure has no kernel receipt. Equations (4)–(9), the coarse interval (5) and the $4/5$ falsifier each have a written proof independent of that file. The tree enumeration and the Wilson covariance are outside the four Lean statements.

**CITED (yardstick).** Rows 2116–2119 give full KP through $7/10$ for bare Wilson SU(2) on all-even rectangular four-tori with periods at least six. The new remainder estimate includes the requested subfamily with periods at least 26. It establishes summability for one open-link expansion inside the coupling band. The strong clustering endpoint stays at $7/10$, and the weak endpoint stays existential. The K3 applies only to replacing physical departure counts by covering-tree counts and bounding the partition-function ratio by one. The exact physical counts and that ratio can still give a smaller rate. This author calculation has no cross-provider check or scientific status.

RESULT: Killed by the prescribed asymptotic test at beta = 4/5 (K3, covering-tree majorant). Volume-uniform exponential clustering remains unproved and unrefuted, with no new certified clustering beta or torus family. On every all-even four-torus with all periods at least 26 the original remainder is exponentially summable for every beta below the exact comparison cutoff (4), including beta = 357/500 with (6). The neutral shell covariance (9) remains open.
