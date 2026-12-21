# AM127. Relative matching from a thin adjoint record and one interior bit

21 December 2026 UTC. Working argument for pure isotropic four-dimensional Wilson SU(2), probability Haar and cost $\beta h_p=\beta(1-\operatorname{ReTr} U_p/2)$. Uses [AC125 §§2–4](match125.md) and [FD126 §1](match126.md), including the arbitrary-pin estimate [PX114i (1)](pins114i.md). These inputs and this argument await independent checks. No framework or empirical assumption.

## 1. What to compare

Use any two laws $P_0,P_1$ on a common box, with the ordinary Wilson specification there at the **same** coupling. Remote pins or exterior laws may differ. Examples include two Gibbs laws or a Gibbs law and an embedded box of an ordinary periodic cube. Work in their equal mixture $P$ retaining the label $J$. Let $X$ consist of the links of $Q_{n-1}$, $Q_j=[-j,j]^4$. Take $R=Dn$ with the sufficiently large fixed even ratio of AC125. Use

* the adjoint record $B$ of the closed collar $[n,R]$,
* the adjoint record $A$ of the closed collar $[2R,2R+K]$,
* the full exterior $Y$ of $Q_{3R}$ including $J$.

Allow room through $Q_{4R}$, sufficiently large $\beta$ and $n$, and a sufficiently large integer $K\le R/4$. All radii are lattice radii. Records may be exact or use the gauge orbit cells of [PO125 §2](posterior125.md) of quotient chord diameters $a_B,a_A$, independently on the two collars. Write $N_i$ for their respective link counts, $q_i=C\beta N_i a_i\le1$, zero at exact precision.

On the thin collar let $H$ mean that some connected set of exactly $K$ faces has $\sum h_p\ge K/2$, using common three-cubes for adjacency. Define, using the **untilted mixture**,
$$
 \rho=C R^3 K e^{-c\beta K},\qquad \eta=e^{-c\beta R},\qquad
 d=\sqrt{\rho+\eta},\qquad
 h(B,A)=P(H\mid B,A),\qquad D_* = 1_{\{h(B,A)\le d\}} .
$$
Take $d<1/2$. Once the conditional table is fixed the evaluation uses only adjoints. The event $H$ itself uses the actual lifts in defining the table. Keep $A$ on success and a single null symbol on failure. The computation of the bit still uses the **thick inner collar**.

For the success submeasures $\nu_j(da)=P_j(A\in da,D_*=1)$, if $\nu_0\le M\nu_1$ with $M\ge1$, then
$$
 \boxed{\quad E_0 W(X)\le M E_1 W(X)
   + C(1+M)(d+q_A) E_P W(X)\quad}                       \tag{1}
$$
for every nonnegative integrable $W$. In particular at bounded $M$ and vanishing errors absorb the mixture term for a relative comparison. No lower bound on either input probability enters. This reduces the comparison of thick distributions in FD126 to a smaller family of masses. It does not prove those masses match.

## 2. Charging the posterior before dropping the inner data

For any prescribed connected $K$-set the cost event in $H$ has probability at most $e^{-c\beta K}$ given $X$. Use the fixed boxes of FD126 (3), with side $l$ fixed large first and then $K$ sufficiently large compared with $l$. A traversal meets $O(K/l)$ boxes, all padded boxes miss $X$, and the color and exponential moment estimates there apply unchanged. There are at most $C R^3K C_1^K$ choices by a rooted walk. Thus $P(H\mid X)\le\rho$, decreasing $c$ as needed.

Draw two conditionally independent copies $U,V$ given $B,A$ in the mixture. Use the relative lift curvature on $B$ and let $E_B$ be a crossing between its walls. Then
$$
 P(E_B\mid X(U))\le\eta,\qquad
 E[W(X(U))1_{H(V)}]\le(\eta+ e^{q_B}\rho) E_P W .             \tag{2}
$$
For exact records the first is AC125 (1) with the extra common outer record $A$. That record is fixed under both exchanges. In the one-field cost estimate after dropping the restrictions one recovers the original mixture marginal, so FD126 (3) suffices without a separate face-moment hypothesis. Off $E_B$, the exact exchange across $B$ interchanges the inputs while leaving the thin collar of $V$ unchanged. Drop the restrictions and use $P(H\mid X)\le\rho$ on $V$ for the second inequality. The diagonal term on $E_B$ costs $\eta$.

Here and below the following details justify the cell variant. Within each orbit cell align the two fields to a common representative by vertex gauges and identify the lifts by nearest chord. Choose measurably, for example using the first sufficiently close gauge from a countable dense set and allowing twice the diameter. Extend each gauge by identity off its collar vertices. At fixed actual adjoints in the cells this is a fixed change of integration variables. The unobserved links at the collars transform by Haar translations and the lift references are counting measures. Keep the actual aligned adjoints fixed and run the sign permutations and open interior swaps of AC125 using the relative sign cochain in these coordinates. For a zero diameter orbit use a measurable choice of an exact aligning gauge, or work with the exact links directly.

On replacing the paired lifts by lifts of the common representative, every incident half trace changes by $O(a_i)$. Hence the exchange likelihood bound gains at most $e^{q_i}$ including the before and after weights of both fields. Conditional normalizers are unchanged. The selected cut $T$ of AC125 still has total paired cost at least $(2-Ca_B)|T|$ and each individual cost on $T$ is unchanged by the cut exchange. Consequently at least one copy has cost at least $|T|/2$ there. In the branch involving $V$ transfer $W(X(U))$ onto $V$ by AC125 (4) at cost $e^{24\beta k+q_B}$, where $k\le\epsilon |T|$ is that cut's filling size. Apply FD126 (3) after dropping the restrictions in each branch and sum $C_2^t$ choices at size $t\ge R/2$, taking $\epsilon$ small before $D$. This gives (2) also for cells. The exchanges keep the individual cell coordinates fixed on $B$, and never change the remote label or $A$.

The left expectation in (2) equals $E_P[W h(B,A)]$. Thus
$$
 P(D_*=0\mid X)\le e d,\qquad
 P(H\mid A,D_*=1)\le d .                                      \tag{3}
$$
The first bound uses $q_B\le1$ and Markov. The second follows by averaging on success. The two conditions have different roles. An unconditional bound on $P(H)$ alone does not imply the first one for this posterior test.

## 3. A second pair on the small record

Now use independent copies given only $A,D_*=1$, integrated against the success **subprobability**. Both marginals are $P$ restricted to success. A relative sign crossing $E_A$ on the thin collar implies $H(U)$ or $H(V)$. Take $K$ consecutive distinct faces on a crossing path. On each, the two costs sum to at least $2-Ca_A$ even in the cell version. For $i=U,V$ this gives
$$
 E_{\rm pair}[W(X(i))1_{E_A}]\le(\rho+d)E_P W.                 \tag{4}
$$
Use $P(H\mid X)\le\rho$ for the same copy and the second part of (3) for the other.

Off the crossing exchange the open interiors across the thin collar by [AC123 §1](match123.md). In aligned coordinates the two thick records $B$ **interchange**, since they are strictly inside the thin wall and away from the aligning gauges. Both copies have the same thin record $A$. Therefore the success restrictions hold after the exchange, even with a discontinuous posterior threshold. The likelihood price is at most $e^{q_A}$. With $\Gamma_a=P(X\in\cdot\mid A=a,D_*=1)$ this proves
$$
 \int W\,d\left|P_{X,A,Y,D_*=1}-
                 P_{A,Y,D_*=1}\Gamma_A\right|
    \le [2(\rho+d)+e^{q_A}-1] E_P W .                          \tag{5}
$$
Here the subscript $D_*=1$ denotes restriction, with no renormalization. Test the difference by any function bounded in modulus by $W(X)$. The second law uses $X(V),A,Y(U)$ and the first $X(U),A,Y(U)$. On the crossing use (4) twice. On its complement change variables in one term and charge the likelihood change against the first marginal. This is the variation measure without a half. Testing the two values of $J$ separately, using (3) and then comparing $\int\Gamma_a W\,d\nu_j(a)$ proves (1).

For a single law omit $J$ and set $QF=1_{\{D_*=1\}}\Gamma_A F$. By Cauchy applied to the variation in (5),
$$
 |E_P[(F(X)-QF)G(Y)]|\le C\sqrt{d+q_A}\,\|F\|_2\|G\|_2 .        \tag{6}
$$
Indeed the $Y$ marginals agree on success so the $|G|^2$ integral against variation is at most twice its raw mean. For failure use (3) and ordinary Cauchy. The map $F\mapsto 1_{\{D_*=1\}}E(F\mid A,D_*)$ is an orthogonal projection in raw space.

## 4. Which phases can the thin walls distinguish?

For two infinite Gibbs laws at the same fixed sufficiently large $\beta$, let $n\to\infty$, take $K=\lceil C_\beta\log R\rceil$ with $C_\beta$ sufficiently large, and inverse-power meshes with $q_A\to0$. With TV the supremum over events,
$$
 \lim_n {\rm TV}(P_{0,A},P_{1,A})={\rm TV}(P_0,P_1).              \tag{7}
$$
There is **no extra bit** in (7). In fact (5) at $W=1$ and (3) show that each $P_{j,X}$ differs by $O(d+q_A)$ in TV from $\int \Gamma_a P_{j,A}(da)$, extending $\Gamma$ arbitrarily on null success cells. Thus the thin TV bounds the inner TV up to vanishing error and cannot exceed the full TV. The inner TV tends to full TV by approximating any event in mixture probability by finite cylinders. The thin walls have $O(n^3\log^2 n)$ bits and can escape on any subsequence. In particular two jointly translation-ergodic stationary laws with positive limiting overlap on such a subsequence coincide. Distinct laws have different expectations of some bounded cylinder, whose spatial averages under all four translations converge in second norm to those distinct constants by the mean ergodic theorem. This forces TV one.

For **relative** matching at moving cutoff the same deletion does not follow from the probability inequalities. Consider abstract phases with $X=Y$ Bernoulli of mass $p_j=s^{2+j}$ for $j=0,1$, $s\downarrow0$. Given $X=1$ set $B=H=0$, and given $X=0$ set $B=H$ Bernoulli of mass $s$. Set $A=X\lor B$. The inner posterior is $B$, so $D_*=1-B$ at threshold $\sqrt s$ and both inequalities (3) hold with $\rho=s,\eta=0$. Equation (5) has zero error since on success $A=X$. The two thin masses compare within $1+O(s)$ in both directions, yet the rare input ratio is $1/s$. The success measures detect that ratio. This is an obstruction to an inference from the estimates, without claiming such a hidden channel for Wilson.

## 5. Rare returns and limits

On [MP112 §§1,4](match112.md)'s volume-first phase with dyadic inverse spacing $m$, $c'\log m\le\beta\le m^b$, $n\asymp m$, any inverse-power tolerance in (5)–(6) is available with $K$ a sufficiently large **constant** and inverse-power meshes. The output costs $O(m^3\log m)$ bits. Evaluating the bit can read $O(m^4\log m)$ bits. A direct enumeration of the conditional table may involve $\exp(O(m^4\log m))$ cells. For a cell of mixture probability $u>0$ independent exact mixture draws need $1/u$ trials in expectation per accepted sample. Estimating its failure probability to absolute error $v>0$ at error probability $\delta$ by the accepted indicators costs $\lceil \log(2/\delta)/(2v^2)\rceil$ independent accepted samples by Hoeffding. This does not classify cells arbitrarily close to the threshold. No exact phase sampler or efficient evaluation follows. For (1) at $M=1+o(1)$ in both directions all pairings of words raw bounded in second norm on the same window match by Cauchy. The label must refer to laws at the same coupling.

For a rare input event $L$ of mass $p>0$, take the success record event
$$
 D_\alpha=\{D_*=1,\ \Gamma_A(L)\ge\alpha\},\qquad
 P(D_\alpha)\le p/\alpha,\quad 0<\alpha<1 .
$$
On the complement the projected normalized indicator has squared raw norm at most $\alpha$, by integrating the posterior. Translate the entire box far enough into the future by a **fixed** physical wait that its reflection lies in $Y$. In the reflected norm the error between $[1_L/\sqrt p]$ there and $[1_{D_\alpha}\Gamma_A(L)/\sqrt p]$ is at most $C(d+q_A)^{1/4}+\sqrt\alpha$ by (6) with the reflected residual. Write $r_L(t)=P(\theta L\cap\tau_t L)/p$ for this placement and any additional nonnegative integer time shift $t$, and similarly for $D_\alpha$, using zero for a null event. Then
$$
 r_{D_\alpha}(t)\ \ge\
 \alpha\left[\sqrt{r_L(t)}-C(d+q_A)^{1/4}-\sqrt\alpha\right]_+^2 .
$$
Indeed apply the square root of the positive transfer power to the two vectors. It contracts their difference. Remove the posterior factors by positivity of the underlying joint probability and use the upper $p/\alpha$ for the new mass. Thus a fixed surviving rare return forces a return on the smaller record. This estimate alone loses the lower at late times for a fixed $\alpha$.

On the common fixed-window Gram limit of [MA63 §4](match63.md), (6) places every sufficiently delayed generator in the adjoint span. Forward translates of these reports generate a reducing subspace, and injectivity of $e^{-TH}$ gives totality by [AC125 §5](match125.md). This keeps the simple vacuum and nonconstant moving vector on their original inputs. Include all replacements and rational translates for a countable extraction. Late waits follow the limit. The time transfer retains both spatial half-weights and all temporal integrations with actual Perron normalization. No uniform inverse of a delay, positive physical edge, uniqueness of Gibbs phases or interacting identification is proved.

**Controls and reading.** A visible separating state passes (5) with zero error for a fixed positive rate, rates tending to zero or a static state. A hidden static bit with positive mass $p\to0$ forces order-one relative error on its rare event. In [AC123b §4](extension123.md) a posterior conditioned on a rare label can be large under a squared input despite a small unweighted failure probability. The first exchange in (2) is what excludes this inference here. Compare Jain, Pham and Vuong, [Proposition 4.1, (4.1)–(4.2)](https://arxiv.org/pdf/2604.10902#page=6), who couple tilted and restricted binary laws using the same random pins and a common endpoint. Here the two changes of conditioning use Wilson exchanges and the mixture posterior. No spectral independence result is assumed. [Finite checks](match127.py) test the two projections, posterior obstruction and rate controls. Next compare success submeasures on the same coupling or bound their rare returns, retaining the interior bit.
