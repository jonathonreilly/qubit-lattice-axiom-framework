# CL140. Exact Wilson purity from two finite collision probabilities

21 December 2026 UTC. Working argument on [MR140 §§1–2](match140m.md), [DF138 §§1–3](discrete138.md) and [EC140 §§1,3–4](envelope140.md). No independent verification, empirical premise or framework input. The physical probability comparison remains open.

## 1. Two circles or one longer circle

At a fixed positive coupling take a finite even spatial rectangle of volume $V$ in four-dimensional pure isotropic Wilson SU(2), probability Haar, plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$. Use both spatial half actions, temporal-link integrations, gauge projection and this box's actual Perron divisor. With $R$ the normalized transfer and $P_0$ the eight-sign spatial average, write
$$
             Z_t=\operatorname{Tr}P_0 R^t=1+\theta(t).
$$
Use an exactly separating countable strip record on $[0,d]$ as in MR140, including all auxiliary symbols needed for that factorization. Fix a **single rule** for the strip and use it in the **same forward orientation** at every placement. Keep the strip rule identical when the period changes. Use independent coins in distinct strips. Fix any finite set $G$ of letters of positive total mass on the projected circle of period $M>d$. Compare these two events.

* With probability denoted $D$, two independent projected $M$ circles have the same strip letter in $G$. Use one strip and one projection seam in its complementary gap on each circle.
* With probability denoted $C$, a single projected $2M$ circle has the same letter in $G$ on two strips with starts $M$ apart. Use a projection seam in **each** of the two gaps of length $M-d$.

A projection seam averages the unnormalized integrals over its sign, with the complete integral normalized afterwards. This prescription also fixes the conditional law of a label. Only summation of the entire unmarked integral permits replacing two seams by one without further hypotheses. Reject any overflow, even a double overflow. Then
$$
 \boxed{\quad
    \frac{D}{C}=\frac{Z_{2M}}{Z_M^2}=S_2,\qquad
    1\ge C\ge D\ge \frac{\nu_M(G)^2}{|G|} .\quad}                    \tag{1}
$$
Here $\nu_M$ is the one-strip projected marginal, and $S_2$ is EC140's purity of the squared singular weights on the **complete** antipodal law. For that identification take even $M$ with the indicated projection on both arcs. Its positive amplitude is $P_0 R^{M/2}/\sqrt{Z_M}$. There is no approximation error in (1), even when $G$ misses a substantial fraction of the projected law.

**Proof.** In stationary row coordinates, with stationary measure $\pi$, Markov transfer $P$ and $K=P_0 P^{M-d}$, write $S_b$ for the unnormalized strip kernel with letter $b$, so $\sum_b S_b=P^d$. By [MR140 (2)](match140m.md) each $S_b$ has rank at most one. Let $w_b=\operatorname{Tr}(S_b K)$. Cyclic integration gives
$$
   \nu_M(b)=w_b/Z_M,\qquad
   \Pr_{2M}(b,b)=\operatorname{Tr}(S_b K S_b K)/Z_{2M}
                  =w_b^2/Z_{2M}.
$$
The last equality is the trace identity for a rank-one operator, valid without symmetry. Summing over $b\in G$ gives the equality of ratios. Positivity of the spectrum gives $Z_{2M}\le Z_M^2$ and Cauchy gives the last bound. More generally, for $k$ independent copies of the same period and a single circle of length $kM$, the ratio of the all-equal-in-$G$ probabilities is $Z_{kM}/Z_M^k$. For unequal periods use the corresponding gaps and obtain $Z_{\sum_i M_i}/\prod_i Z_{M_i}$ since the marked rank-one factor is common. The equal-period collision floor in (1) uses equal marginals.

## 2. A bounded test with no conditional draws

On the inputs of DF138 take $8\mid M$, $M>4d$ and the same admissible $h$ and $d=1+\lceil K_a h^2\log(2\beta)\rceil$ as in MR140 §2. Place the seam opposite the single strip. Its marginal is unchanged by using two seams in the unmarked gap, so the projected-circle code bound applies. Take $G$ to be the set of valid strings of length at most
$$
 L=\left\lceil\eta^{-1} C_a V\log^2(2\beta)/h^2\right\rceil
$$
for $0<\eta<1$ fixed. The DF138 upper constant suffices. Then $\nu_M(G)\ge1-\eta$ and $|G|\le 2^L$. No coding tail at period $2M$ enters. In particular (1) only needs letter equality on this finite list and the two laws. Neither a table of string probabilities nor a posterior of a selected rare letter is required.

Assume exact independent draws from the stated laws for the following sampling statements. A fair coin chooses the $C$ or the $D$ experiment. Repeat with new independent trials until a collision in $G$. Return one if the trial was $D$, zero otherwise. With $N$ the number of trials and $H$ the return,
$$
         E H=\frac{D}{C+D}=\frac{S_2}{1+S_2},\qquad
         E N=\frac2{C+D}\le \frac{|G|}{(1-\eta)^2}.                  \tag{2}
$$
Indeed the success probability is $(C+D)/2$ and the one-trial probability of a successful $D$ is $D/2$. Each trial uses at most two independent circle draws. A fixed-budget sign test against a prescribed threshold $b$ is also exact in expectation. Return $b$ if no collision occurs by trial $J\ge1$. The difference of this mean from $b$ equals
$$
       (EH-b)\big[1-(1-(C+D)/2)^J\big].
$$
At $J=\lceil 2^L/(1-\eta)^2\rceil$ the factor is at least $1-e^{-1}$. In either case $O(\delta^{-2}\log(2/\zeta))$ independent outputs suffice for additive error $\delta$ with failure probability at most $\zeta$ by the bounded-variable exponential inequality. For four simultaneous boxes use $\zeta/4$ per box. A numerical confidence bound is not a proof of the sign.

For an **unbiased estimate of $S_2$ itself**, draw independent $C$ trials until the first success, including it, and count successes of an independent $D$ sequence on precisely those trials. For the count $U$ the geometric trial count has mean $1/C$ and second factorial moment $2(1-C)/C^2$. Thus
$$
         E U=S_2,\qquad E U^2=S_2+2(1-C)S_2^2\le3 .
$$
The expected number of paired trials is at most $|G|/(1-\eta)^2$. This output is unbounded. All costs count independent draws and omit the work of generating Wilson configurations and computing the exact separator with its coins. At $h\asymp(\beta/\log(2\beta))^{1/8}$ when admissible, $L=O_a(1+V\beta^{-1/4}\log^{9/4}(2\beta))$. On polynomially bounded diverging coupling with $M\asymp m$, taking the minimum with a small multiple of $m^{1/5}$ still gives $L=o(V)$ for $V\asymp m^3$. Thus these draw bounds are subexponential in $V$ at fixed accuracy. There is no claim of polynomial complexity.

## 3. The EC140 sign, and a stationary alternative

At an even shortest side $n$ take the four sorted spatial shapes with sides $n,6n$, recomputing both probabilities in each. Let $0<z<1$ obey $z^{n/M}\le4^{-9}$ with $M\le n$. The sufficient test is
$$
       D>\tau C,\qquad \tau=\frac{1+z^2}{(1+z)^2},
       \qquad\text{or equivalently}\qquad EH>\frac{\tau}{1+\tau}.    \tag{3}
$$
Indeed the largest normalized weight is $p=1/Z_M$. If $p\le1/2$ then $S_2\le1/2$. Otherwise $S_2\le p^2+(1-p)^2$ implies $p>1/(1+z)$ under (3). Thus $\theta(M)<z$ and powering gives EC140 (1). For $n=32M$, $z=67/100$ the threshold on $EH$ is $14489/42378$. For $n=9M$, $z=1/4$ it is $17/42$. These are sufficient conditions, potentially stronger than the underlying trace test.

There is also an exact test of that trace itself if one uses the stationary cylinder. With $q$ the stationary letter law take $D'$ to be the agreement probability in $G$ of one stationary and one independent projected $M$ strip. Take $C'$ to be the agreement in $G$ of the two stationary strips of MR140 (1) at $p=M-d$ with the intervening independent flat flip. Then for $M>2d$,
$$
          C'=Z_M D',\qquad C'\ge q(G)^3/|G| .                        \tag{4}
$$
The first identity follows from $C'=\sum_{b\in G} q_b w_b$. To see the floor put $J=P_0P^{M-2d}$ and $X_{bc}=\operatorname{Tr}(S_b S_c^* J)$. These are symmetric and nonnegative by kernel positivity and symmetry of $J$. Since $\sum_c S_c^*=P^d$, one has $\sum_c X_{bc}=w_b$. Restricting both indices to $G$ and using arithmetic-geometric means yields
$$
   C'\ge\sum_{b,c\in G}\sqrt{q_bq_c}X_{bc}
        =\left\|J^{1/2}\sum_{b\in G}\sqrt{q_b}S_b\right\|_{\rm HS}^2
        \ge\left(\sum_{b\in G}q_b^{3/2}\right)^2
        \ge q(G)^3/|G|.
$$
Test the kernel operator between constants for the penultimate inequality. DF138 supplies the stationary mean length too. With $q(G)\ge1-\eta$, the fair trial using $C',D'$ has expected cost at most $2|G|/(1-\eta)^3$ trials and mean $1/(2+\theta(M))$. Hence the direct requirement $\theta(M)\le z$ is exactly $C'\le(1+z)D'$ or mean at least $1/(2+z)$. All collisions here use the forward code. The orientation-hidden variant in MR140 §3 need not give rank-one letters.

At the CQ111 first finite crossing use the same couplings at the four tests, with $n/m\to D_*\in(0,\infty)$, and retain every AP138 calibration and motion input of EC140 §3. If the signs hold eventually, take space first at each cutoff as there. Its comparison with the ordinary $m^{12}$ four-cube and then the common strictly buffered Gram refinement give a simple vacuum, nonzero centered part and centered norm ratio at most $e^{-T\alpha/D_*}$ at every physical increment $T>0$ after any prior wait, where $\alpha=\log(4^9/7^6)$. The signs, totality in a larger theory and interacting field identification remain open.

## 4. A rare signal survives the ratio

Use a neutral two-state transfer of stationary mass $a$ on state one and centered eigenvalue $\lambda$, with an exact midpoint record and $G=\{0\}$. Writing $x=\lambda^M$, one gets
$$
     D=\frac{(1-a+ax)^2}{(1+x)^2},\qquad
     C=\frac{(1-a+ax)^2}{1+x^2}.
$$
For $a=2^{-m}$, $M\asymp m$, $\lambda=1-m^{-2}$, the omitted state is invisible in stationary sampling in the limit, yet $D/C\to1/2$ and (3) fails. Even the common letter alone carries the change of the two normalizers. For $\lambda=1-c/m$, $M/m\to A>0$, $cA>\log(1/z)$, the single excited level passes eventually. If the record instead ignores the bit entirely, both collisions always succeed and the inferred purity is incorrectly one. The constant record is not separating in that model. Reusing the same projected circle in the two independent slots also gives the wrong $D$. Appending an independent uniform fresh letter on $r$ symbols and retaining every such extension divides both probabilities by $r$. This witnesses the possible linear draw cost of the race in the number of retained letters.

**Decision.** For EC140 first seek a lower on two independently drawn $M$-circle agreements relative to the $2M$ agreement at the same coupling. The comparison is of actual normalized probabilities. Smallness of one of them by itself has no implication. Use (4) if stationary cylinders are accessible and the purity condition loses too much.

**Search and tests.** Default-branch code and open PR searches for Wilson Bernoulli race and purity collisions yielded no substitute. Sebastian M. Schmon, Arnaud Doucet and George Deligiannidis, [Algorithm 2 and Proposition 2](https://proceedings.mlr.press/v89/schmon19a/schmon19a.pdf#page=4), give the Bernoulli race for nonnegative weights factored as known prefactors times accessible Bernoulli probabilities, crediting Dughmi et al. for equal prefactors. The inputs in (2) are the two equality events, with neither probability presumed known. [Exact controls](collision140m.py) test projection, asymmetry, the collision floor and the stated adverse cases. Same-family tests only.

## 5. Just the smaller geometry with both orientations

For the one-geometry test of [CP140 §§1–2](common140p.md), take $n=2M$ and use only the torus $M\times n^3$. Write $B_0,C_0$ for CP140's raw $B,C$ on the two choices of time, keeping the projected weights in each. Use independent labels with the same mixed law as there, so $p=\Pr(B)=B_0/(B_0+C_0)$ after weighting the initially fair choices **before** normalization. The target on the $B$ copies involves
$$
                 S=Z_{2M}/Z_M^2
$$
in the spatial $n^3$ box, with the $M$ axis as time. The longer circle in this expression need never be drawn.

On a $B$ copy take two **identically oriented** strips beginning $M/2$ apart with a projection in each complementary gap. Use $8\mid M$, $M>4d$ and the §2 code, writing $u_{ab}$ for the two-letter law and $L_{ab}=\sqrt{q_a/q_b}\,A_{ab}(M/2-d)$ in MR140 notation. Letters of zero stationary probability are null here too. For the finite set $G$ write $H_{ab}=\sqrt{u_{ab}}$ on $G\times G$. Then
$$
          u_{ab}=L_{ab}L_{ba}/Z_M,\qquad
                T=\operatorname{Tr}H^4\le S .                         \tag{5}
$$
Indeed each summand of $Z_M^2 T$ is the geometric mean of the two directed products around a four-cycle of labels. Bound it by their arithmetic mean and sum over the retained labels. The directed products are nonnegative. Summing each orientation over **all** letters gives $Z_{2M}$ by MR140 §1. This is a lower bound on complete-row purity, even for asymmetric inserts and even if the common-letter restriction loses mass. It uses exact conditional separation before restriction.

There is a bounded score for a further lower bound with no probability table. Given two independent $B$ copies with ordered letter pairs $(a,b),(c,e)$, return $U_*=0$ for any overflow, and otherwise $U_*=1$ if $b=e$. If $b\ne e$, use the following independent draws, all from the one small projected $B$ geometry.

1. Draw until obtaining a pair in $\{(a,b),(a,e)\}$. Separately draw until obtaining one in $\{(c,b),(c,e)\}$.
2. If the two resulting second letters coincide, repeat step 1 with fresh draws. At the first distinct pair, return 2 for the assignment opposite to the original ordered pair of second letters, and zero for the same assignment.

For the unordered choice of two distinct columns $b,e$ and the **ordered** row indices $a,c$, put $A=u_{ab}$, $B'=u_{ae}$, $C'=u_{cb}$, $D'=u_{ce}$. On this orbit the two outer assignments have conditional probabilities $q'=AD'/(AD'+B'C')$ and $1-q'$. The redraw has exactly these probabilities independently, since the two separate denominators cancel at acceptance. Zero-mass orbits never enter. With $f=2\sqrt{q'(1-q')}$ the mean score is $f^2$. For singleton columns set $f=1$, and for overflow set $f=0$. The mean of $f$ is exactly $T$, by summing the products of four roots in (5). Therefore
$$
           2T-1\le E[U_*\mid BB]\le T\le S.                        \tag{6}
$$
This replaces the continuous swap score only **in expectation**. An arbitrary merging of letters before the comparison need not preserve (5).

The mean number of extra $B$ draws on a distinct-column orbit is
$$
            \frac{A+B'+C'+D'}{AD'+B'C'} .
$$
In fact the expected draws per attempt are $1/(A+B')+1/(C'+D')$ and its success probability is $(AD'+B'C')/((A+B')(C'+D'))$. The renewal identity gives the quotient even if cost and success are dependent. Multiply by the outer probability $AD'+B'C'$ before summing. Each entry is charged at most $2|G|(|G|-1)$ times, so the mean extra cost given $BB$ is at most $2|G|^2$. Rare conditional events are not individually cheap. If only mixed draws are available, get each further $B$ draw by waiting for its label. The factor $1/p$ is paid only after the initial $BB$ event of probability $p^2$. Thus the unconditional expected cost is at most $2+2|G|^2$ mixed draws.

Use $\tau=1-1/400000$ and the bounded score
$$
       Z_*=1_{BB}(15U_*-\tau)-7\tau 1_{\text{different labels}} .
$$
The **open** inequality $EZ_*\ge0$ implies CP140 (4), since
$$
      EZ_*\le p^2[15S-\tau(1+14C_0/B_0)] .
$$
The factor fourteen keeps the two possible orders of the different labels. Stopping the redraw after $J$ additional mixed draws and returning zero for an unfinished $U_*$ further lowers the expected score by at most $60|G|^2/J$ by Markov's inequality. The same sign suffices under this cap. The expected cost and precision assertions concern exact independent mixed draws and exact strip computation. No shared sample can simulate the opposite assignment. The common sign gives EC140 at shortest side $2n$ under CP140's hypotheses. At its first finite crossing and $M/m\to T_*>0$ the resulting centered lower edge on the stated completion is $\alpha/(4T_*)$. No claim of an observed or proved sign is made.

**Qualification.** The untruncated forward-letter purity lower in (5) is asymptotically exact if $Z_{M-2d}-Z_M=o(1)$. Indeed $\|L\|_{\rm HS}^2\le Z_{M-2d}$ by DS138 (4) including the constant, and $\operatorname{Tr}L^2=Z_M$. Therefore $\|L-L^*\|_{\rm HS}^2\le2(Z_{M-2d}-Z_M)$. The entrywise geometric mean of $L$ and $L^*$ differs from $L$ by at most this distance in Hilbert–Schmidt norm. After division by $\sqrt{Z_M}$ the full root matrix and the normalized $L$ thus differ by $o(1)$, with bounded second norms. Telescope their fourth traces and use Hilbert–Schmidt Cauchy. Cutting to $G$ loses an additional $o(1)$ in this comparison if the circle overflow probability goes to zero. This sufficient earlier heat condition is not needed for (5) or (6). The second lower in (6) can still have a loss controlled by $1-T$.

**Ordinary specialization.** Take $P_0=I$ throughout and recompute the strip law on the untwisted $M\times(2M)^3$ torus. The same exact separation and (5)–(6) hold with no orientation mixture or flip. For even $M\ge64$ in this strip regime, $E U_*\ge .997$ suffices for [OC140 (3)](ordinary140.md). The capped expectation suffices too. This version detects the charged directions as well.
