# RP111. A normalized three-density test on a single Wilson row

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, working calculation in the same lineage. Independent checks and formal audit open. Continue [CP110](period110.md), [SH110](shear110.md) and [OP110](tensor110.md). All three densities below are evaluated at the *same ordinary observed value*. There is an exact product for the square root of purity. A second product has comparable deficit, with bounded local means and an integrated sampling cost controlled by replication on **sets** of plaquettes. A low physical heat bound is still needed.

## 1. The path identity and the regular denominator

Take the pure isotropic four-dimensional Wilson SU(2) torus with probability Haar, plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$, $\beta\ge2$, spatial side $n\ge4$, $V=n^3$, $N=3V$, even period $B\ge4$. Use the transfer $T$ with temporal integration and half spatial weights, $R=T/\|T\|$, $G_B=\log\operatorname{Tr} R^B$, $\Delta=2G_B-G_{2B}$, $L=e^{\Delta/2}$. Positivity and spectral normalization give $0\le G_B\le\Delta\le2G_B$.

Draw one ordinary row $X$ with law $P(dx)=T^B(x,x)dx/\operatorname{Tr}T^B$. Set $\phi_x=T^{B/2}(x,\cdot)/\sqrt{T^B(x,x)}$. At the current prefix $v$ let $\rho_v$ be the conditional mean under $P$ of the projector onto $\phi_X$ and $c_v=\operatorname{Tr}\rho_v^2$. Use the whole links of CP110 in succession, or any fixed finite sequence of measurable finite splits chosen from past observations. Use conditional density disintegration for exact link pins. Write $p$ for the next short-circle density or mass. In a fresh circle of period $2B$ impose $v$ on **both** opposite rows and let $Q$ denote the joint law on the next two readings, $q$ the marginal and $f(u)=Q(u,u)/q(u)$. Ignore null children. All unrestricted link densities are strictly positive and continuous at finite geometry. For each chosen value $u$ evaluate $p,q,f$ there. In finite splits these are masses, including the conditional probability $f$ to repeat the current child on the other row given the first.

By composing the two halves of each bridge and integrating both unread suffixes,
$$
 Q(u,w)=p(u)p(w)\operatorname{Tr}(\rho_{vu}\rho_{vw})/c_v,\qquad
 q f /p^2=c_{vu}/c_v,\qquad f\ge q.                              \tag{1}
$$
The last inequality follows by Cauchy against $\rho_v$. Equivalently, the common posterior of the two quarter rows is tilted by the **squared** prefix likelihood. Then $q$ and $qf$ are the first and second moments of the same one-reading bridge density. Independent exteriors would erase this variation.

Along the realized path with $m$ readings define
$$
 b_i=\sqrt{q_i/f_i},\qquad D_j=\prod_{i\le j}q_i/p_i,\qquad
 s_i=x_i^2+y_i,\qquad
 x_i=\frac{p_i-q_i}{p_i+q_i+f_i},\qquad y_i=\frac{f_i-q_i}{p_i+q_i+f_i}.
$$
Here $b_i\in(0,1]$, $0\le s_i\le1$ since $0\le y_i\le1$ and $|x_i|\le 1-y_i$. Under $P$ the likelihood ratio $D_j$ is a mean-one martingale, starting at $D_0=1$. It changes the next transition to $q$ at *every* step. This law $W$ needs fresh restricted circles as the prefix changes. Since $c_\varnothing=L^{-2}$, (1) gives
$$
 D_j=L\sqrt{c_{v_j}}\prod_{i\le j}b_i\le L,\qquad
 L^{-1}=E_P\left[\sqrt{c_{v_m}}\prod_{i=1}^m b_i\right].          \tag{2}
$$
For full links $c_{v_m}=1$. For coarsenings the terminal factor must be retained or bounded. The normalized Haar reference cancels out of every $s_i,b_i$.

Put $d=1-L^{-1}$, $r=E_P(1-\sqrt{c_{v_m}})$ and
$$
 A=E_P\min(1,\textstyle\sum s_i),\qquad
 F=1-E_P\prod_i(1-s_i).
$$
Then
$$
 \boxed{\quad (1-e^{-1})A\le F\le A,\qquad
                d\le3A+r,\qquad A\le5d. \quad}                    \tag{3}
$$
First use $1-u\le e^{-u}$ and the union bound for the products. At one reading $1-b\le 1-b^2=3y/(1-x+2y)$. If $x>2/3$ then $3s>1$. Otherwise $y(x-2y)\le x^2/8\le x^2(1-x+2y)$ so $1-b\le3s$. Apply this before averaging (2).

Conversely $y\le(1-b^2)/(1+b^2)=\tanh(-\log b)\le-\log b$. Thus $E_P\min(1,\sum y_i)\le d/(1-e^{-1})$. To control the squared terms, if $L>2$ use $A\le1$. Otherwise stop the bounded martingale at the first $D_j<1/2$ or at the end. Since $L-D_j\ge0$, the probability of any crossing is at most $(L-1)/(L-1/2)\le2d$. Off the crossing event, every denominator in
$$
 x_i=\frac{D_{i-1}-D_i}{D_{i-1}+D_i+D_{i-1} f_i/p_i}
$$
is at least $3/2$ by $f_i\ge q_i$. Hence
$$
 E_P\min(1,\textstyle\sum x_i^2)
 \le 2d+\tfrac49 E_P\sum (D_i-D_{i-1})^2
 = 2d+\tfrac49 (E_P D_m^2-1)\le (2+8/9)d.
$$
This proves (3). The cap matters for a prefix that has become very unlikely under $W$. The upper on $d$ can also use $E_P\sum s_i$ directly. Small mean bias alone misses a common fair bit with $p=q$.

## 2. Reading only the surviving inputs

In the bisection order of [round 110 (6)](sources110-slow.md) omit the output groups from the *sum* defining $A$, keeping their observations in every later prefix. Call this $A_{\rm rem}$. Use all of [SH110 (1)–(6)](shear110.md), group size $M$, accuracy $\delta$ and width $u_0$ as there. Then
$$
 A_{\rm rem}\le5d,\qquad
 d\le 3A_{\rm rem}+C(V/M)\delta^2+C\beta NM u_0(1+\beta N).         \tag{4}
$$
Indeed at a group split let $z=Q_{00}-q_0^2=Q_{11}-q_1^2$ and $h=z+(p_0-q_0)^2$. Summing over the realized child $a$ gives
$$
 \sum_a p_a s_a\le \sum_a (p_a-q_a)^2/p_a+\sum_a z/q_a
            \le C h/[p_0p_1],
$$
using $q_a\asymp p_a$ there and skipping deterministic splits. Under the ordinary path the conditional gain of $U(E)=\|r_E-1\|^2$ of SH110 §3 is exactly $\|r_E\|^2 h/(p_0p_1)$ by the zero weighted increment. Here $r_E$ is the restricted-output likelihood relative to the ordinary output at group entrance, with the frozen quarter-row law. It lies in $1\pm3\delta$ by the uniform comparison. Telescoping within each group costs $C\delta^2$ and there are $O(V/M)$ groups. Finally $1-\sqrt c\le(-\log c)/2$ and the ordinary polar seam estimate of SH110 §4 gives the last term in (4). There is no extrapolation of product densities to the first shared input. Formula (3) for $F$ applies also with just the retained indices and $A_{\rm rem}$ in its first comparison.

In the separate full-link order of [CP110 (3b)](period110.md), $p,q,f$ for each of $n^2+n+1$ early wraps lie within $Ce^{-cn/\beta}$ of one when $n\ge\beta$. The same upper on $s_i$ follows, using $s_i\le1$ if the bound exceeds $1/2$. Thus in (3) one may retain only $2V-n^2-n$ triangles in $A$ at cost $C(n^2+n+1)e^{-cn/\beta}$ in the upper on $d$. Tree links cost zero. The two orders do not combine without a new comparison.

## 3. Replication on a set and a signed product estimate

For the sampling estimate use the CP110 order with the tree, three wrap seeds, then the $2V-2$ triangular links with distinct closing spatial plaquettes. Only their own earlier links enter $H_i(u)=\beta(1-\operatorname{ReTr} U_{p(i)}(v,u)/2)$. Take $b_*=C_0\beta^{3/2}$ to majorize each $p_i,q_i,f_i$ as in CP110 §3. Conditional on the sampled neighbors, the relevant unpinned link density is $k_a(u)=e^{a\cdot u}/\int e^{a\cdot w}dw$ on unit quaternions with $|a|\le6\beta$, so the bound follows from $\int e^{-6\beta(1-\operatorname{Re}w)}dw\asymp\beta^{-3/2}$.

For **any** subset $J$ of those triangular indices let $M_0=C\beta^{6/(BV)}\ge1$. We have
$$
 E_P e^{\sum_{i\in J}H_i/6}\le M_0^{|J|/3},\qquad
 E_P\prod_{i\in J}\sqrt{b_*/p_i}\le (C M_0^{1/6})^{|J|}.           \tag{5}
$$
For the first assertion first take one orientation and weaken the selected couplings to $\beta/2$. In an in-plane direction of length $l$ the partition is $\operatorname{Tr}(A_1\cdots A_l)$ with the actual weakened set of crossing faces at each step. Each $A_j$ is positive semidefinite by the quaternion dot product series and the commuting gauge projection with spatial weights on both sides. In an out-of-plane direction use $A_j=D^{1/2}M_jD^{1/2}$ with $D$ the unmodified transfer and $M_j$ multiplication by the slice change. All operators have finite trace, as in CP110 §2. If $Z(E)$ denotes the partition with the indicated subset of the one orientation, Schatten Hölder gives
$$
 Z(E)/Z(\varnothing)\le\prod_{j=1}^{l}
 \left(Z(E_j^{\rm rep})/Z(\varnothing)\right)^{1/l},
$$
where $E_j^{\rm rep}$ repeats just the $j$-th pattern along this axis. Applying this successively in all four directions preserves earlier repetitions. The final pattern is full or empty according to the original face at the chosen four coordinates. The full one-orientation ratio is bounded by $Z(\beta/2)/Z(\beta)\le M_0^{BV}$ by monotonicity and the tree integral estimate of CP110 (2). Thus for one orientation $E_P e^{\sum H_i/2}\le M_0^{|J|}$. Ordinary Hölder across three spatial orientations proves the first part of (5). This replication compares partitions on the same torus. It gives no independence of faces.

For the second part use Cauchy with the first bound and
$$
 E_P\prod_{i\in J} e^{-H_i/6} b_*/p_i\le C^{|J|}.
$$
Integrate backwards. At a selected index $p_i$ cancels and the integral of $b_*e^{-H_i(u)/6}$ is bounded uniformly in the earlier pins by translated Haar. At each other index integrate its probability. Including any $k$ of the seeds on the left of the second inequality in (5) costs at most the further factor $b_*^{k/2}$ by this same argument with $H_i=0$ on those seeds.

**Local read.** Condition on the full ordinary path. Use three independent streams of coins of probabilities $p/b_*,q/b_*,f/b_*$. As in CP110 §4 each toss uses one independently generated circle and the target link's neighbors to accept with probability $k_a(u)/b_*$. For $p$ restrict the ordinary circle at the earlier pins. For $q$ restrict both opposite rows of a $2B$ circle at the common pins and test the second row. For $f$ additionally pin the first row's current link to $u$, still testing the second. Never impose agreement by waiting for two continuous random variables to coincide.

Choose one of the three streams uniformly afresh on each trial. Let $J_1,J_2$ be the labels of the first two successes, reached after $D$ trials in total. Writing $w=(p+q+f)/(3b_*)$, the waiting times are independent geometric variables of parameter $w$ and independent of the labels. Indeed, for each next success the probability of $k-1$ failures followed by label $p$ is $(1-w)^{k-1}p/(3b_*)$, and likewise for the other labels. The labels are independent with probabilities proportional to $p,q,f$. With $\xi(p,q,f)=(1,-1,0)$ and $\zeta(p,q,f)=(0,-1,1)$ denoting the three label scores, the bounded variable
$$
 U=\xi(J_1)\xi(J_2)+\zeta(J_1)
$$
has mean $s_i$. A single success reused twice would give the wrong square.

Independently choose a positive integer cap $K$ with $\Pr(K\ge j)=j^{-1/2}$. Spend only $\min(K,D)$ trials. Return $Y=\sqrt D\,U$ if the second success is reached, and zero otherwise. Then
$$
 E[Y\mid X]=s_i,\qquad E[Y^2+\min(K,D)\mid X]\le C\sqrt{b_*/p_i}.    \tag{6}
$$
Indeed conditional on $D,J_1,J_2$ the second moment of the read is $\sqrt D\, U^2\le4\sqrt D$, while the expected trial count is at most $2\sqrt D$. Use $ED=2/w$ given $X$ and Jensen. At a finite split use masses with $b_*=1$ and direct child indicators in the three streams. Then the uncapped two successes cost at most $6$ times the number of children on averaging over the ordinary next child. This last count is per split and assumes a generator for the indicated restricted laws. It does not assert a generator of bounded microscopic cost for sheared restrictions.

**Unconditional product price.** For all off-tree links use $k$ independent reads (6) per link averaged as $\bar Y_i$, independently across links conditional on $X$. Set $Z=\prod(1-\bar Y_i)$. With $K_0=V M_0^{1/6}+\sqrt{b_*}$,
$$
 EZ=1-F,\qquad E Z^2\le e^{C K_0/k},\qquad
 E[\text{restricted circle count}]\le C k K_0.                    \tag{7}
$$
Indeed the conditional second moment is at most $\prod_i(1+C\sqrt{b_*/p_i}/k)$ since $(1-s_i)^2\le1$. Expand over subsets and apply (5) to every term, including its seed clause. One-index bounds suffice for the cost. Thus $k=\lceil K_0\rceil$ gives constant second moment at expected $O(K_0^2)$ restricted draws, with no dependence on an assumed heat cap. This is $O(V^2)$ if $\log\beta=O(BV)$ and $\beta^{3/4}=O(V)$. A negative read is allowed. The proposal of product Haar on all free links and acceptance with the unnormalized Wilson weight costs at most $e^{12\beta jV}$ proposals per period-$j$ restricted circle in expectation. This is still exponential. Everything here is in ideal arithmetic. For additive tolerance $h$ and failure probability $\eta$, a second moment upper $C'$ on a read permits $\lceil C'/(\eta h^2)\rceil$ independent complete runs by Chebyshev, including fresh ordinary anchors.

## 4. Keeping a sharp threshold

The constants in (3) do not resolve a threshold near $L^{-1}=1/\sqrt 2$. For a finite complete address (2) itself has a **nonnegative** product implementation. Here we give the details for all off-tree whole links, with the previous three-seed order, $m'=2V+1$. Again condition first on one ordinary path. Race only the $q,f$ streams with equal choices. Each success gives a new Bernoulli label of parameter $z=q/(q+f)\le1/2$ for label $q$. The mean original trial count per label is $2b_*/(q+f)$ independently of the label.

Let $a_j=4^{-j}\binom{2j}{j}$ for $j\ge0$, so $\sum a_j t^j=(1-t)^{-1/2}$ for $0\le t<1$. Generate independent factors $U',V'$ as follows.

* Give the first sequence an independent cap with survival $a_{j-1}$ to trial $j\ge1$. Stop on first label $q$ or exhaustion and return its success indicator $U'$. Equivalently after a failure at $j$ stop with probability $1/(2j)$. The expected label count is $\sum_{j\ge1}a_{j-1}(1-z)^{j-1}=1/\sqrt z$ and $EU'=\sqrt z$.
* On a fresh sequence let $D'$ count labels through the first $f$. Return $V'=\sum_{j=0}^{D'-1}a_j$. Thus $EV'=(1-z)^{-1/2}$ and $E(V')^2\le E(D')^2\le6$ by geometric summation.

The factor $M_i=U' V'$ has mean $b_i$ and second moment at most six. Let $C_i$ count its original trials. Then
$$
 EC_i\le C b_*/q_i,\qquad E[M_i C_i]\le C b_i b_*/q_i
 \qquad\text{conditionally on the path}.                          \tag{8}
$$
Indeed for the first sequence the expected count times its success indicator is bounded by the expected count $EU'/z$. For the second it is bounded after weighting by $E[V'D']\le6\le6 EV'$. Multiply by the independent other factor and the mean trials per label.

Average $k$ independent copies at each link, then form their product $Z_*$ with conditional independence across links. Put $C_*$ equal to the total auxiliary trial count in this paragraph only. By (2), (8) and conditioning on the other factors,
$$
 E Z_*=L^{-1},\qquad E Z_*^2\le e^{6m'/k},\qquad
 E[Z_* C_*]\le C L^{-1} k m' b_* .                               \tag{9}
$$
For the last inequality the within-link diagonal terms use the second bound in (8), the off-diagonal terms use the first. This gives $C k(\prod b_i)\sum b_*/q_i$ conditionally. The change of law $P\prod b_i=L^{-1}W$ makes $E_W[1/q_i\mid v]=1$ by probability Haar. This is a **weighted** cost estimate. The uncensored expectation of the count is only bounded here by $C k m'b_*e^{12\beta}$ from the uniform single-link lower.

If the trial count would exceed $J$, return zero. The censored read has the same second moment upper and bias downward of at most $C L^{-1} k m' b_*/J$, by (9) and nonnegativity. An optional localization improves the additive tolerance price. Return zero also if any triangular $H_i>\ell$ on the ordinary anchor. The total lost mean is at most
$$
       2V M_0 e^{-\ell/2}+
       C L^{-1} k\,[V(1+\ell)^{3/2}+b_*]/J .                         \tag{10}
$$
Indeed the discarded ordinary paths cost at most their probability since the conditional product mean is at most one, so apply CP110 (2). On the remaining paths keep just the current triangular restriction when bounding each term $E_W[1/q_i]$ in (9). Its integral is now the Haar mass of a ball of radius $O(\sqrt{\ell/\beta})$, at most $C\min(1,(\ell/\beta)^{3/2})$. Pay all three seeds separately. Taking $k=m'$ bounds the second moment by $e^6$. A lower confidence bound on the censored expectation also lower bounds $L^{-1}$ without an upward correction. The same sampling procedure needs new independent paths for the quoted Chebyshev guarantee. A relative statistical resolution at exponentially small means can still be expensive.

**A separate exact log estimate.** Following $W$ through whole-link pins, (1) gives pathwise $\Delta=\sum\log(q_i f_i/p_i^2)$. Use [CP110 (5)–(6)](period110.md) at $t=1$ with new auxiliary experiments for the three terms, conditional on the path. There is no smoothing surplus. Each term's trial count in expectation and variance are bounded by $C\sqrt{b_*/z_i}$ for its density $z_i$. For $z=p$ use $W\le LP$ and (5) with one index. For $z=q$ use $E_W\sqrt{b_*/q_i}=E_P[D_{i-1}\int\sqrt{b_*q_i(u)}du]$. Cauchy with weights $e^{\pm H_i/2}$ under $W$ gives at most $C\sqrt{L M_0}$ for a triangle by CP110 (2) and $D_i\le L$. For $z=f$ use $f\ge q$. On seeds the bounds $L\sqrt{b_*}$ suffice by Haar. Hence this unbiased log estimate has expected cost and variance at most $C L(V\sqrt{M_0}+\sqrt{b_*})$ including fresh path generation for the cost. This last bound is useful only with suitable prior control of $L$. Neither (7) nor (10) needs it.

## 5. Physical tests and adverse examples

Along $a\downarrow0$, $S=an\to\infty$, $aB\sim C_{\rm time}\log S$, $C_{\rm time}>0$, for fixed $\alpha>0$ the desired bound $G_B\le S^{-\alpha+o(1)}$ is equivalent to the same bound on $F$ in (3) for full links. This follows from $G_B\le\Delta\le2G_B$ and $d=1-e^{-\Delta/2}$. It also holds with just the retained $F$ in (4) when **both** errors satisfy the same bound. If proved, $1+r_1^B\le e^{G_B}$ for the second eigenvalue gives $r_1^j\le e^{-\alpha D/C_{\rm time}+o(1)}$ for $aj\to D>0$. This tests every centered direction normalized after any wait at that cutoff. For [round 110 (1)](sources110-slow.md) it suffices instead that the exact product mean (2), or a lower on it, be at least $1/\sqrt 2-O(S^{-\alpha})$, since $G_B\le\Delta$. The implications for a matched algebra and its invariant space require the separate hypotheses there.

For the symmetric two-state transfer with normalized spectrum $1,r$ let $u=r^B$ and $\rho=2u/(1+u^2)$. Using counting measure gives $p=q=1/2$, $f=(1+\rho)/2$, $s=\rho/(3+\rho)$, $b=(1+\rho)^{-1/2}$ and $\Delta=\log(1+\rho)$. For $k$ independent copies read in order, all untouched factors cancel in the restricted law. The $b$ products and the $(1-s)$ products take their $k$-th powers, log heat multiplies by $k$, but the largest centered norm remains $r^j$. Direct independent multiplication of noisy readings with relative second moment $1+c$ gives $(1+c)^k$. Averaging $l$ independent reads separately before multiplication reduces that to $(1+c/l)^k$. Such replication costs $kl$ reads and cannot be implemented by pretending one common pair is independent.

A single rate $S^{-2}$ with $r=e^{-a/S^2}$ has $s\to1/4$, $d\to1-1/\sqrt 2$ and centered return tending to one. It passes a growing log allowance. A partial history that reads only an independent factor with rank-one transfer can have every $s_i=0$, with the entire hidden deficit in the omitted terminal factor. At the opposite extreme $\lfloor S^3\rfloor$ independent signs of fixed physical rate $\mu>0$ have $A\le(2/3) S^3e^{-aB\mu}$, passing the inverse-power test if $C_{\rm time}\mu>3+\alpha$. The massless Bose field with the zero oscillator removed has order at least $(S/(aB))^3$ nonzero momenta of energy at most $1/(aB)$, each giving at least $-\log(1-e^{-1})$ to $G_B$. It violates even the growing allowance of [GA30](activation30.md#limits-and-discrimination). None of these comparisons identifies the Wilson spectrum.

The remaining task is to bound the retained sum in (4) under **all earlier measurements**, or the whole-link product (2) at physical periods. The set estimate (5) controls static large deviations and integrated sample prices. It has no decay with physical time and does not supply the needed comparison. The mass gap, nontrivial total match, vacuum uniqueness and any running of the coupling are open.

## 6. Sources and scope of the comparison

Continued [the earlier source record](reading-alpoge.md), [BA109](balance109.md) and [CP110 §6](period110.md). In [Levent Alpöge's outline with Claude](https://alpo.ge/remark.pdf#page=4), p. 1 and p. 4 items 8–10, 12, 14–16, the iterated theta chain of order $\sqrt X$ targets multiplicity, with separate norm, level and divisibility costs. A seesaw gives a common Bessel period but the character average and near orthogonality remain extra steps. The author qualifies this compressed account in p. 3 n. 4. In the [November mirror][nov], TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–41, the proof takes a tower and three rung inputs, alternating the Bessel and intermediate steps before evaluating the even top. DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 82–149 starts with two input normalizations, invokes spanning and decay, and ends with a common finite translate expansion carrying two kernel factors and an additional scalar. Interchanging the two sums only gives zero because the relation holds at **each** translate. Here the common comparison at every prefix gives (2). No cancellation just from repeating the period was assumed.

Separately [Andrew Sutherland's December distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) identify the Alpöge–Anonymous–Claude source version and ERH target. In the [December mirror][dec], M40988.lean 12–16 defines the integrated fourth-power kernel and M29208 18–39 distinguishes full and displaced comparisons with nonnegative bounded shares. In M56340 18–35 and 284–350, w621260 uses five hypotheses and a parameter package. The single-prime bound keeps a separate error sum, multiplies by nonnegative shares and only then uses their unit upper bound on error sums. M62381 21–49, 94–105 and 132–177 uses the added scale input and $m=\lceil\sqrt{x}\rceil$, paying for rounding and powers of $\log x$ with strict slack $\delta<1/2$. M17011 12–86 factors a difference of cubes on $[0,1]$ before integrating against a majorant. M98999 12–109 extends a sum by positivity, separately charging the tail and shift by $12\log(4)X/Z$ and $12\log(4)(X-x')/x'$ for $X=qx$. M13249 24–37 assembles the comparison from further inputs. In (9)–(10) the admissible positive weights and costs of both truncations are instead proved for Wilson. These are selected mirror readings, with no archive comparison, Lean replay or transfer of arithmetic statements to physics.

For the coin experiments see Luis Mendo, [Efficient Estimation of Relative Risk, Odds Ratio and their Logarithms for Rare Events](https://link.springer.com/article/10.1007/s44199-026-00191-w), §2 Algorithm 1, which repeatedly selects a fair stream until success, and [An asymptotically optimal Bernoulli factory for certain functions that can be expressed as power series](https://arxiv.org/pdf/1612.08923#page=5), §2 Algorithm 1, Theorem 2 and (8)–(9). The fractional-power procedure stops after a failed $j$-th toss with probability $a/j$ and has mean count $p^{a-1}$ for a $p^a$ output. Section 4 uses $a=1/2$ and separately pays for the reciprocal root and the original stream draws. For the random cap see CP110 §6 on Lyne et al. No optimality claim.

The targeted default-branch and open-PR searches for Wilson common prefix pinning, heat purity conditioning and transfer plaquette averaging returned no matches. Literature searches on Wilson heat, perimeter estimates and conditioning supplied no heat estimate used here. [Finite checks](period111.py) and [output](PERIOD111.txt) exercise nonconstant finite positive transfers, coarsenings, a smaller center-valued torus, race formulas and controls. These are same-lineage floating point tests, not bounds on Wilson dynamics.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P
