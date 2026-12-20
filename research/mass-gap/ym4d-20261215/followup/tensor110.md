# OP110. Purity from one ordinary Wilson row

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working proof with independent checking open. Continue [BA109](balance109.md) and [HA108](agreement108.md). The choice of child changes. One ordinary row now supplies the entire sequence of addresses. The local factors in (3) are bounded and depend on the **integrated** squared prediction in BA109 (5). There is an exact product, with a signed unbiased implementation of bounded second moment. Whether the product stays large at the required physical scales remains open.

## 1. The ordinary path and its multiplicative correction

Use the isotropic pure four-dimensional Wilson SU(2) law with probability Haar, plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$, $\beta\ge2$, finite periodic spatial side $n\ge4$, $N=3n^3$ spatial links, even time period $B=2d\ge4$. Write $T$ for the symmetric transfer with both half spatial weights and all temporal links integrated, $R=T/\|T\|$, $G_b=\log\operatorname{Tr}R^b$, $\Delta=2G_B-G_{2B}$. The transfer is positive semidefinite by the dot product series on unit quaternions and commuting gauge projection. Its positive kernel has simple Perron eigenvalue. Thus $G_B\le\Delta\le2G_B$.

Take an anchor $X$ from the initial row law $\nu(dx)=T^B(x,x)dx/\operatorname{Tr}T^B$. Put $\phi_x=T^d(x,\cdot)/\sqrt{T^B(x,x)}$, $\Pi_x=|\phi_x\rangle\langle\phi_x|$. For a cell $v$ set $\rho_v=E_\nu[\Pi_X\mid v]$, $c_v=\|\rho_v\|_{HS}^2$ and $d_v=-\log c_v$. Each $\Pi_x$ has trace and squared Hilbert–Schmidt norm one. Transfer composition gives $\rho_\varnothing=T^B/\operatorname{Tr}T^B$, $c_\varnothing=e^{-\Delta}$.

Order the three spherical angles of each link as in BA109. At the current rectangle $v$ split the next scheduled angle at the median of three **fresh** independent draws from $\nu$ restricted to $v$. Follow the child containing $X$. The address and chosen thresholds are the only observations of the anchor in deciding subsequent splits. Conditional on this history the anchor still has law $\nu$ restricted to the current rectangle. Indeed a fresh threshold does not change its conditional law, then revealing the child restricts it. This induction is also valid if the next angle and the stopping rule depend on this history.

At a fixed split write $p=t$ for the lower-child probability under this conditional law, $p_0=p$, $p_1=1-p$. On a fresh period-$2B$ circle restrict both opposite rows to $v$ and let $I,I'$ be their respective child labels. The table is
$$
 Q_{ab}=p_a p_b\langle\rho_{va},\rho_{vb}\rangle_{HS}/c_v .
$$
In fact the opposed joint density relative to $\nu\otimes\nu$ before restriction is $e^\Delta\langle\phi_x,\phi_y\rangle^2$. Put
$$
 h_v(t)=E[(1_{I=0}-t)(1_{I'=0}-t)],\qquad
 J_v=\int_0^1h_v(t)\,dt,\qquad s_v=6J_v .
$$
Here the threshold is the $t$ quantile of the next angle under $\nu$ on $v$. Given both quarter rows the two bridge midpoints are independent, with the common restriction to $v$. The quarter-row law has the **squared** restriction likelihood. If $F_Z(t)$ is the conditional probability of the lower cell given those quarter rows, $h_v(t)=E_Z(F_Z(t)-t)^2$. Thus $0\le s_v\le2$. Indeed Jensen bounds the integral at each $Z$ by the mean of $\int_0^1(1_{u\le t}-t)^2dt=(u^3+(1-u)^3)/3\le1/3$ for a random conditional quantile $u$. A common fair bit at $t=1/2$ can have $h_v=1/4$ even when both marginals agree with the reference.

Expanding the table gives the exact variance increment
$$
 \sum_b p_b c_{vb}-c_v
 =p(1-p)\|\rho_{v0}-\rho_{v1}\|_{HS}^2
 =\frac{c_v h_v(t)}{t(1-t)}.                                       \tag{1}
$$
In the last step $c_v h_v$ is the squared norm of $E_\nu[(1_0-t)\Pi_X\mid v]$. The sample median quantile has density $6t(1-t)$ by counting one draw on each side. With $V_i$ the prefix after $i$ splits, the conditional expectation **before** the next median is
$$
 E[c_{V_{i+1}}\mid\mathcal F_i]=c_{V_i}(1+s_{V_i}).               \tag{2}
$$
Here $\mathcal F_i$ is the observed history just specified, excluding the unobserved part of $X$. Put $P_i=\prod_{l<i}(1+s_{V_l})^{-1}$. Then $P_i c_{V_i}$ is a martingale in $[0,1]$. For any almost surely finite stopping time $D$ for this history, bounded convergence after deterministic truncation gives
$$
 \boxed{\quad e^{-\Delta}=E[P_D c_{V_D}],\qquad
  1-e^{-\Delta}=E[1-P_D]+E[P_D(1-c_{V_D})].\quad}                 \tag{3}
$$
Also $1-e^{-\Delta}=E\sum_{i<D}c_{V_i}s_{V_i}+E(1-c_{V_D})$ by ordinary telescoping and monotone convergence. Jensen gives $\Delta\le E\sum_{i<D}\log(1+s_{V_i})+E d_{V_D}$. Individual expected log decreases for this path can have either sign. For example, take the two conditional mean projectors to be a pure state and the uniform mixture on 100 orthogonal states perpendicular to it, with weights $1/5,4/5$. The weighted log child purity is $-(4/5)\log100<\log(29/625)$, the log parent purity.

The product gives a second exact test at large log heat. Write $A=\sum_{i<D}\log(1+s_{V_i})$. If $d_{V_D}\le b$ pathwise then for any $u>0$
$$
 e^{-b-u}\Pr(A\le u)\le e^{-\Delta}\le \Pr(A\le u)+e^{-u}.         \tag{4}
$$
Thus for $H\ge1$, $b=O(H)$, $G_B=O(H)$ is equivalent to the existence of fixed constants $C,C'>0$ with $\Pr(A\le C H)\ge e^{-C'H}$. For necessity take $u=\Delta+\log 2$ and enlarge the threshold. The result concerns a set of **ordinary** paths, possibly of small probability. A bound on the mean of $A$ is sufficient and may be far more restrictive.

## 2. A finite angular remainder

For deterministic depth $k$ per angle let $M=3Nk$. At any split of an interval of length $l$ with geometric fraction $r$ to the left, the conditional mean squared new length is $l^2[tr^2+(1-t)(1-r)^2]\le l^2\max(t,1-t)$. Its mean over the median is at most $(11/16)l^2$ by integrating $6t(1-t)$. For terminal lengths $l_j$ we have
$$
 E\sum_j l_j^2\le6\pi^2 N(11/16)^k.
$$
The initial lengths are $\pi,\pi,2\pi$ per link. Comparing conditional mean squares uses the ordinary anchor, regardless of later correlations.

For completeness, for any terminal box let $H$ denote product Haar normalized on that box, $\lambda=d\nu/dx$ and $g(x)=\phi_x(y)\phi_x(z)$. A unit-speed angular variation differentiates $\log T^d(x,y)$ by at most $3\beta$, from four half spatial faces and one temporal face at the endpoint. Positive integration preserves this bound. Thus $\log\lambda$ and $\log g$ have derivative bounds $6\beta,12\beta$. Under $H$ a log function with coordinate ranges $a_j$ satisfies $\log H(e^f)\le H(f)+\sum a_j^2/8$ by exposing independent coordinates and integrating the tilted variance bound $a_j^2/4$ for each martingale difference. Apply this above and Jensen below to get
$$
 \frac{H(\lambda g^2)H(\lambda)}{H(\lambda g)^2}
 \le\exp(117\beta^2\textstyle\sum l_j^2).
$$
The two upper ranges are $30\beta l_j$ and $6\beta l_j$. Integrate in $y,z$ and use $\|\Pi_x\|_{HS}=1$ to get $d_v\le117\beta^2\sum l_j^2$. Consequently
$$
 0\le1-e^{-\Delta}-E[1-P_M]\le E d_{V_M}
 \le702\pi^2\beta^2 N(11/16)^k=:\tau .                            \tag{5}
$$
This is additive in the purity, and also bounds the terminal term in the Jensen upper for $\Delta$. For (4) use the pathwise stopping rule of §3.

There is a useful bounded equivalent of (5). With $U=\sum_{i<M}s_{V_i}$ one has
$$
 \tfrac12 E\min(1,U)\le1-e^{-\Delta}\le E\min(1,U)+\tau.           \tag{6}
$$
Indeed $1-P_M\ge U/(1+U)$ by expanding the positive product and $1-P_M\le\min(1,U)$ by telescoping. This keeps a long series of poorly predicted splits on a rare path from incurring more than unit loss there. The single-link route [CP110](period110.md) instead exposes continuous link values and estimates a conditional trace.

## 3. Unbiased estimation with a bounded second moment

Stop each angle when its length is at most $1/(20\beta N)$. This gives $d_{V_D}\le117\cdot3/(400N)$ by §2. Put $m=3N\lceil\log_2(40\pi\beta N)\rceil$, $a_0=13/81$. A central median ($t\in[1/3,2/3]$) has probability $13/27$ and then the geometrically shorter child has anchor probability at least $1/3$. Designate one in a tie. Each such success at least halves the interval. By conditioning on the past, the success indicators dominate independent Bernoulli trials of parameter $a_0$ until stopping. One construction draws a fresh uniform at each step to realize the conditional success probability, then fills in the remaining data conditionally. Thus $D$ is dominated by the time for $m$ successes and
$$
 ED\le m/a_0,\qquad ED^2\le[m^2+m(1-a_0)]/a_0^2 .                \tag{7}
$$

Condition on the **completed** path and generate independent auxiliary experiments. At each visited prefix one fresh restricted $B$ circle supplies a uniform quantile threshold through its angle, without computing that quantile. Draw $I,I'$ jointly as in §1 and use two more independent restricted $B$ circles for indicators $U_1,U_2$ below that same threshold. Then
$$
 L=6(1_{I=0}-U_1)(1_{I'=0}-U_2)\in[-6,6],\qquad E L=s_v.
$$
No path threshold or anchor is reused. The following signed reciprocal estimate is adapted from the random series in §5. For a fresh average $\overline L$ of 18 independent reads put $Y=(2-\overline L)/3$. Then $E Y=(2-s_v)/3$ and $E Y^2\le(4+36/18)/9=2/3$. Independently choose $J\ge0$ with $\pi_j=\Pr(J=j)=(1-r)r^j$, $r=5/6$, and return
$$
 W=\frac{1}{3\pi_J}\prod_{i=1}^J Y_i,\qquad
 E W=\frac1{1+s_v},\qquad E W^2\le\frac1{9(1-r)}\sum_{j\ge0}
                  ((2/3)/r)^j=10/3 .                              \tag{8}
$$
The factors are independent. The second moment proves integrability, and the mean follows by the geometric series. Average $D$ independent $W$'s at each of the $D$ visited splits, using independent experiments across splits. The product of the averages has conditional mean $P_D$ and second moment at most $(1+10/(3D))^D\le e^{10/3}$, with empty product one. Taking just one noisy factor at each step need not have this bound.

For a final independent multiplier draw two restricted $B$ circles with initial rows $x,x'$ in the terminal box. In their last temporal transitions exchange only the destination spatial rows, keeping all temporal links. Use the ratio $W_s$ of modified to original weights. The two destination spatial factors cancel. The two temporal costs per link change in sum by at most twice $\beta$ times the sum of that link's angular lengths. Thus $|\log W_s|\le3/10$. By composition
$$
 E[W_s\mid V_D=v]=
 \frac{\int_{v\times v}T^B(x,x')T^B(x',x)\,dx\,dx'}
      {(\int_v T^B(x,x)\,dx)^2}=c_v.
$$
Multiplying gives a signed read $Z$ with
$$
 E Z=e^{-\Delta},\qquad E Z^2\le e^{10/3+3/5}.                    \tag{9}
$$
Expected restricted period-$B$ and $2B$ counts are at most $3+3ED+270ED^2$ and $90ED^2$, respectively, including the anchor. Indeed $E J=5$ in (8). For additive tolerance $h$ and failure probability $\eta$, $\lceil e^{10/3+3/5}/(\eta h^2)\rceil$ independent reads suffice by variance. Relative precision at tiny purity can be exponentially expensive in $\Delta$. Each restricted circle can be generated in ideal arithmetic by proposing independent Haar links with the stated angular restrictions on the indicated rows and accepting the unnormalized Wilson weight. At period $b$ the expected count is at most $e^{12\beta b n^3}$ by counting all plaquettes. [BA109 §3](balance109.md) gives a transfer grid alternative with a spatially exponential setup. There is no polynomial cost assertion for Wilson sampling.


## 4. First angles, replication and the physical interval

At every visited split, for every prescribed reference quantile $t$,
$$
 s_v\ge2 h_v(t)^{3/2}.
$$
Indeed if $F_Z(t)-t=d>0$, the error at $t+u$ is at least $d-u$ for $0\le u\le d$ by monotonicity. A negative error is treated to the left. Integrate the square over this interval and then use Jensen on $|F_Z(t)-t|^3$. There is also a finite simultaneous upper. Put $s_v^{[r]}=(6/r)\sum_{j=1}^{r-1}h_v(j/r)$. Then
$$
 s_v\le2s_v^{[r]}+8/r^2,\qquad
 s_v^{[r]}\le2s_v+8/r^2 .                                        \tag{10}
$$
On $[a,b]$ of grid length $1/r$, bound the positive error by the positive part at $b$ plus $b-t$, the negative part by the negative part at $a$ plus $t-a$. Square with factor two and integrate. For the reverse bound use the positive error at $a$ bounded by that at $t$ plus $t-a$ and the negative part at $b$ bounded by that at $t$ plus $b-t$. Sum the resulting inequalities. Each interior endpoint contributes its two squared parts once, and both outer endpoint errors vanish almost surely. Thus in (6) the $M$ integrated biases can be tested on a common quantile grid up to constant factors and additive $8M/r^2$. These are conditional population quantiles at each cell. Equations (8)–(9) avoid their computation.

**Many distinct Wilson plaquettes.** Pick vertex-disjoint oriented spatial plaquettes, for example $(1,2)$ squares starting at even first and second coordinates on an even spatial torus, giving $n^3/4$ choices. Use just one median-of-three split of the class angle $\arccos(\operatorname{ReTr}U_p/2)$ for each successively, following the same anchor. These cells concern loop products. Their conditional angle laws are nonatomic with full support, since one closing link can be integrated using Haar translated by the other three and all weights are strictly positive. Equations (1)–(3) apply verbatim to the resulting **partial** history. If desired one may reveal each product's axis on the two-sphere after its angle test, at zero purity cost in this history. A gauge at its base vertex conjugates that product arbitrarily while leaving the other products alone. It preserves $\Pi_x$ as a function of the row by independent endpoint gauge invariance of the transfer. Averaging this gauge makes the axis uniform independently of $\Pi_x$ and the angle data. This assertion is restricted to the stated records. It need not survive prior fixing of connecting links.

Let $H_i=h_{V_i}(t_i)$ use any quantile chosen from the past before that median, including the largest bias among a finite set. For any $z>0$ and integer $k\ge1$ one has
$$
 \Pr(\#\{i:H_i\ge z\}\ge k)
 \le (1+(2k z^{3/2})^{-1})(1-e^{-\Delta}).                         \tag{11}
$$
Indeed (3) bounds $E[1-P_D]$ above by $1-e^{-\Delta}$, whereas on the event the lower is $2kz^{3/2}/(1+2kz^{3/2})$ for the integrand. Thus a population lower on this ordinary-prefix event can reject a proposed purity margin. The estimate uses no independence across locations. Taking every threshold on the empty history would give a different test. In particular conditioning only on one of the quarter rows can miss a parity of two independent fair signs.

**All surviving directions.** In the fixed-depth construction take $a\downarrow0$, $S=an\to\infty$, $aB\sim C_*\log S$, $0<C_*<\infty$. For $\alpha>0$, take $\tau\le S^{-\alpha}$ in (5). The upper
$$
                 E\min(1,U)\le S^{-\alpha+o(1)}                   \tag{12}
$$
is then equivalent to the same upper on $1-e^{-\Delta}$, or on $G_B$. Let $r_1$ be the second eigenvalue of $R$. Since $1+r_1^B\le e^{G_B}\le e^\Delta$, (12) gives
$$
       \|R^j|_{\mathrm{Perron}^{\perp}}\|=r_1^j
          \le \exp(-\alpha D_0/C_*+o(1)),\qquad aj\to D_0>0 .
$$
This includes every centered survivor renormalized after any wait at that cutoff. In contrast, a positive margin in [round 109 (1)](sources109-slow.md) can be tested directly with (3) or (5), keeping the error inside the available margin. Its matched conclusion needs the additional convergence and totality hypotheses there. Equation (4) with $H=S^{\delta+o(1)}\ge1$, $0\le\delta<1$, also tests the weaker growing allowance in [GA30](activation30.md#limits-and-discrimination) with its own remaining hypotheses.

There is an exact rate test without a multiplicity hypothesis if long periods can be taken **first at each cutoff**. At fixed $n,\beta,B$ let $F(B)=\limsup_{k\to\infty}E\min(1,U)$ in (6). Then
$$
                \lim_{B\to\infty,\ B\ \mathrm{even}}F(B)^{j/B}=r_1^j .
$$
Indeed $1-e^{-\Delta}\le F(B)\le2(1-e^{-\Delta})$ and the nonleading power sum lies between $r_1^B$ and $r_1^{B-2}\operatorname{Tr}R^2$ for $B>2$. Squeeze using $G_B\le\Delta\le2G_B$, treating $r_1=0$ separately. This gives no uniform interchange of the time and cutoff limits.

**Adverse controls.** For independent copies with product observations and the copies read in turn, all untouched factors cancel in each $Q$. The $P_D$ multiply and the log losses add. Centered norm is unchanged, by decomposing the tensor power into constant and perpendicular factors. In (9) directly multiplying $b$ independent noisy reads only bounds the relative second moment by $(e^{10/3+3/5+2\Delta})^b$. Averaging $m$ reads separately before multiplying instead gives at most $(1+e^{10/3+3/5+2\Delta}/m)^b$. For a Bernoulli test of success probability $\gamma^{2b}$, variance alone allows $\lceil\gamma^{-2b}/(\eta\xi^2)\rceil$ groups for relative tolerance $\xi$ at failure probability $\eta$. None of these replications turns a shared set of Wilson quarter rows into independent trials.

For Bose energies $\sqrt{\mu^2+|2\pi k/S|^2}$, $\mu>0$, one has $G_B=O((1+S/(aB))^3e^{-\mu aB/2})$ by the bound $(\mu+|2\pi k/S|)/2$, summing geometric tails and using $-\log(1-z)\le2z$ for small $z$. This passes the spectral version of (12) if $C_*\mu/2>3+\alpha$. At zero mass remove the zero oscillator. At least order $(S/(aB))^3$ modes with $0<E\le1/(aB)$ each contribute at least $-\log(1-e^{-1})$ to $G_B$, violating even GA30's allowance. A single extra two-level direction at energy $S^{-2}$ passes a growing allowance but forces $1-e^{-\Delta}\to1/2$ on its own and $r_1^j\to1$. Conversely order $e^S$ independent signs of fixed positive relaxation rate pass the fixed-time norm test while breaking (12) through multiplicity. These are spectral checks outside Wilson theory.

**Decision.** Estimate the probability in (4) or the truncated sum in (6) on an actual running. Test (11) first with earlier loop restrictions retained. The summed coarse bias, total physical matching, simplicity of the continuum vacuum and a physical mass gap remain open.

## 5. Direct readings and limits

I checked these original OpenAI TeX passages at d8a83e95f2784780115951f4e26343f0de305676 after [BA109 §5](balance109.md). This was a targeted reading, with no mirror, version comparison, formal replay or audit of arithmetic claims.

* [Euclidean geometry, width 57–128](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L57-L128). For exposed tag data with width at least the height, a stated gap threshold and polynomial control of log copy count in the height, the proof weights the discarded terms above a cap on error positions before summing by the binomial theorem. In (6) a cap is supported by the product itself. Simply deleting repeated errors in a sum would require an additional estimate.
* [Arithmetic tensor geometry 2373–2459](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2373-L2459). Assuming a modular spectral flat, the real or complex correlation result for nonzero Frobenius cosine uses signs canceling on consistent labels and common permutations to project onto one line. The proof pays $\lceil\epsilon^{-2}\gamma^{-2b}\rceil$ trials. Its simultaneous corollary first amplifies tests separately so that a union of supports does not multiply every individual price. The independent averaging costs here are calculated in §§3–4.
* [Adelic comparison 3436–3530](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L3436-L3530). Complete mask pairs away from the hub contribute readings from a single basis to the cut rank. After Fourier transformation the construction with a jointly adapted basis splits a frequency at the crossing in the reversed ordering. Individual shares do not supply a joint reading. In (1) the two midpoints have to share the same quarter rows.
* [Simultaneous comparison 3744–3822](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L3744-L3822). Piecewise affine temperatures are refined at crossings before comparing masks. The reverse supply through finite abelian homomorphisms uses joint injectivity after restriction to each piece. In (10) the quantile grid is common for the pair under one conditioning.
* [Dedekind application 3501–3594](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L3501-L3594). The finite cyclic knowledge rules use nonnegative normalized increments and termwise persistence under extensions. The last step of the maximum rule adds free shares centrally and projects to one choice for a left inverse without division in characteristic $q$. Our log increments can be negative. Only the stated conditional correction in (2) supports the product law.

For (8) see Sarat Babu Moka, Dirk P. Kroese and Sandeep Juneja, [Unbiased Estimation of the Reciprocal Mean for Non-negative Random Variables, Winter Simulation Conference 2019, p. 404, §1, (1)](https://www.informs-sim.org/wsc19papers/035.pdf#page=1). They display the independent random-index product for the reciprocal of a nonnegative variable's mean and credit Blanchet et al. Here the input $1+\overline L$ can be signed. The direct second-moment calculation validates the series, and the replication count depends on the observed depth. No optimality or asymptotic normality result is used. The separate Alpöge and Alpöge–Anonymous–Claude mirror limitations remain as in [BA109 §5](balance109.md). No mirror result is used here.

[Finite checks](tensor110.py) and [output](TENSOR110.txt) test the identities, replication and adverse examples. These checks give no independent or asymptotic verification.
