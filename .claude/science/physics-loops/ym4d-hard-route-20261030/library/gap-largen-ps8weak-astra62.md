# Repo search

FINISH 1744, checkout `f3815dd38`. I searched `origin/main` (`8b11ae2bb`) and `pr/10114, pr/10133, pr/10134, pr/10141` (`f76f6c649, 89faef229, 1e70c7211, c73ad7b17`). The broad terms were *planar loop equation*, *master loop equation*, *planar uniqueness*, *bulk transition* and *Gross–Witten–Wadia* (first 42 hits). The narrower search for PS8w, weak-branch tracial uniqueness, a planar pressure jump, SU/U pressure comparison and a weak-coupling plaquette spectral gap returned no hits. The targeted prior file is absent. The November 8 digest concerns cuts, backgrounds and witnesses in the fixed-rank proof. No competing owner appeared in the registry search. The PS ladder assigns PS8w to 1744. Row 1740 owns the literature survey.

- **CITED.** On main, `docs/BETA6_PLAQUETTE_CLOSURE_NOTE_2026-05-29.md:347` leaves the coupled master-field resolvent open for dimension above two. The fixed-rank crossover note, `docs/BETA6_DELTA_ANALYTIC_CLASS_FRONTIER_NOTE_2026-05-30.md:195–196`, describes crossover through rank four and first-order behaviour in the larger ranks studied. Main's `research/mass-gap/library/prior/gap-tests-lit.md:41–45` identifies Lucini, Teper and Wenger, §10 and Table 16, as bulk measurements for ranks 5 through 12. A persistent planar slope jump is **GUESSED**. [Survey, part (b)](prior/gap-tests-lit.md)
- **CITED.** Row 1720 proves uniqueness through β = 19/200, existence at each positive coupling, and two exact solutions *if* the periodic pressure has unequal one-sided slopes. Its block displacement estimate also forces each oriented plaquette mean of a translation-invariant physical Wilson limit to be real and nonnegative. Row 1722 §4 tests all positive tracial loop functions, with no symmetry or Gibbs hypothesis. Its one-plaquette uniqueness includes the weak side. [Row 1720](gap-largen-gpu-build-astra62.md), [row 1722](gap-largen-ps7-fable.md)
- **CITED.** The Sussman–Alpoge outline with Claude and Codex, supplied revision `31a47c543775`, index chunk 01 and source lines 442–469, gives subsequential Gibbs states at fixed parameters and leaves uniqueness open even there. CA-I lines 80–84 allow the blocking constant to depend on rank. The outline index and its obligations have no entry for the amended planar equations. [Outline index](sa-index/README.md)
- **CITED.** On `pr/10114`, `.claude/science/toe-ruleset-20261021/agents/ym4d-existence/EXISTENCE.md` §11.6 records Chatterjee's leading free energy for U on boxes at fixed rank. It argues for a mean-plaquette bound by a secant. Its rank is fixed in that limit. The bounds here hold uniformly in rank on periodic boxes. Row 1717 §7 proposes homogeneous flux from a boundary. Check 1721 §6 leaves a small-residual 4D construction open. Row 1734 gives the exact centre-shift tail. Method searches on all five refs for a Maxwell loop-equation residual, a plaquette Hilbert transform, empirical defect concentration and a commutator test returned no direct match. The broader flux search hit the finite-clock magnetic sectors in `docs/NATIVE_ZERO_PENALTY_L4_DELAYED_SPLITTING_NOTE_2026-09-08.md:62` and the fixed-rank twist survey request in `research/mass-gap/ROWS.md:78`. These concern different observables. [Flux proposal](gap-largen-ld-build-fable.md), [weak-phase check](gap-largen-ps-tool-fable-check-astra62.md), [centre shifts](gap-largen-vort-fable.md)

## Result and work plan

**PS8w remains open at fixed finite coupling.** Equation (10) selects exact tracial solutions that approach the flat field on every fixed loop. Equations (1)–(5) show why this endpoint does not give a uniform uniqueness test. Condition (11) would give two exact solutions at one finite coupling. Its unresolved input is a vanishing plaquette spectral mass in a specified tilted measure. All proofs below are hand arguments by the author. This research text grants no status.

1. Locate prior work, check the row assignment, and match the ladder definitions and outline entries to their source lines.
2. Identify an uncovered weak-branch route. Test it against positivity, the centre equation, and the order of the limits. Check which step distinguishes SU(N) from U(N).
3. State what the argument proves and what it leaves open. Update this file after each step.

## A test of continuation from infinite coupling

**PROVED.** Fix $0<\phi<\pi/2$ and let $c=\cos\phi$. For every $\beta\ge1$ there are two translation-invariant normalized positive tracial loop functions $w_+$ and $w_-$ on $\mathbb Z^4$. They satisfy (C) exactly. For each length bound $h$, all their normalized (P) residuals on loops of length at most $h$ are at most $K(h,c)/\beta$, uniformly in the edge and the box. On a positively oriented plaquette they differ by

$$
 |w_+(p)-w_-(p)|=2\sin\phi\,e^{-1/(4\beta c)}.
 \tag{1}
$$

Use row 1720's conventions. A tracial loop function has $w(l)=\tau(u_l)$, with unitary link variables, adjoints for reverse links, and a normalized positive trace. Write $\|X\|_2^2=\tau(X^*X)$ and, for matrices, $\operatorname{tr}=N^{-1}\operatorname{Tr}$. For an edge visited $n$ times by $l$, let $\sigma_x=\pm1$ be the sign of visit $x$. Cut before a forward traversal and after a reverse traversal. Two cuts give the complementary loops $l_{xy},l_{yx}$. Write each of the six incident faces $p$ starting along $e$. Insert $p^{-1}$ or $p$ at the cut to get $l^-_{x,p}$ or $l^+_{x,p}$. The original equations are

$$
 \begin{aligned}
 \text{(P)}\quad w(l)+\frac1n\sum_{x\ne y}\sigma_x\sigma_y
       w(l_{xy})w(l_{yx})
 &=\frac{\beta}{2n}\sum_x\sigma_x\sum_{p\ni e}
       [w(l^-_{x,p})-w(l^+_{x,p})],\\
 \text{(C)}\quad \beta\sum_{p\ni e}\operatorname{Im}w(p)&=0 .
 \end{aligned}
$$

The trial fields below have commuting links. The 16-step test in (6) detects their finite-coupling defect.

**The Gaussian field.** Give each positively oriented edge $(x,\mu)$ a real centred jointly Gaussian variable $A_\mu(x)$, with covariance $\delta_{\mu\nu}G(x-y)$. Here $G$ has Fourier multiplier $1/\omega(k)$ on the unit lattice, with $\omega(k)=\sum_\mu |e^{ik_\mu}-1|^2$. Integrate on $[-\pi,\pi]^4$ with normalized Lebesgue measure. The multiplier is nonnegative and integrable since it grows as $|k|^{-2}$ at zero. It gives consistent finite Gaussian laws on the countable edge set. Set $g=G(0)$. For a finite real edge current $j$, write $A_j=\sum j(e)A_e$, $V_j=E A_j^2$, and $K(j,k')=E A_j A_{k'}$ for a second current $k'$.

Write $j_l$ for the signed traversal count of a loop $l$, and $b_p=j_p$. The two identities we need are

$$
 V_{b_p}=\tfrac12,\qquad
 \sum_{p\ni e}K(j_l,b_p)=j_l(e).
 \tag{2}
$$

For the first, the integrand is $(|t_\mu|^2+|t_\nu|^2)/\omega$, with $t_\mu=e^{ik_\mu}-1$. Symmetry gives $1/4$ for each summand. For the second, let $d$ take edge fields to oriented face sums. On edge cochains $d^*d$ has symbol $\omega I-tt^*$. A closed current has zero lattice divergence, so $t^*\widehat j_l=0$. Thus $d^*dG j_l=j_l$. Its $e$ entry uses precisely the six orientations above. This is the lattice Maxwell projection in the outline of Sussman and Alpoge with Claude and Codex, lines 1735–1762. The countable-lattice integral here needs only their symbol. [Index, chunk 02](sa-index/chunk-02.md)

Choose edge angles $a_\nu(x)=\phi\sum_{\mu<\nu}x_\mu$. Their positive oriented curl is $\phi$ on every $(\mu,\nu)$ face, $\mu<\nu$. In the commutative tracial algebra of bounded random variables with trace $E$, set

$$
 u_{x,\nu}=\exp\!\left(i a_\nu(x)+iA_\nu(x)/\sqrt{\beta c}\right),\qquad
 w(l)=e^{i\langle a,j_l\rangle}\exp[-V_{j_l}/(2\beta c)].
 \tag{3}
$$

Change $a$ to $-a$ for the other state. Translation changes $a$ by a constant edge field whose integral on a closed path is zero. At $e$ there are three pairs of opposing face angles. Each has the same damping $r=e^{-1/(4\beta c)}$. This proves (C) and (1).

**The unscaled equation.** Use the plus state. The calculation for the minus state replaces each background angle by its negative. Put $j=j_l,\ t=j(e),\ n=n_e,\ s=(\beta c)^{-1}$. At a split with ordered visits $x\ne y$, the two child currents $j_1,j_2$ add to $j$, including for opposite signs. Their trace product divided by $w(l)$ is $e^{sK(j_1,j_2)}$. In a deformation at either visit, commutativity gives current $j\pm b_p$. If $F_p=\langle a,b_p\rangle=\pm\phi$ and $k_p=K(j,b_p)$, the deformation side divided by $w(l)$ equals

$$
 \frac{\beta t r}{n}\sum_{p\ni e}
 \left[c\sinh(s k_p)-i\sin F_p\cosh(s k_p)\right].
 \tag{4}
$$

This follows by subtracting the trace ratios $r e^{-iF_p+s k_p}$ and $r e^{iF_p-s k_p}$, with the factor $\beta/2$. The constant imaginary terms cancel. The linear real terms give $r t^2/n$ by (2). On the other side of (P), the parent and signed splits have constant term $1+n^{-1}\sum_{x\ne y}\sigma_x\sigma_y=t^2/n$.

For $h\ge 1$ write $B=g h^2$, $M=h\sqrt{g/2}$. Then $|K(j_1,j_2)|\le B$ and $|k_p|\le M$, by covariance Cauchy–Schwarz and $\|j_l\|_1\le h$. Restore the factor $w(l)$ in the residual. The exponents in $|w(l_1)w(l_2)|$ and $|w(l)|$ are nonpositive and differ by $sK(j_1,j_2)$. Since the exponential is 1-Lipschitz there, the $n(n-1)$ split terms cost at most $h sB$ after division by $n$. The change $1-r\le s/4$ costs at most $hs/4$. In (4), use $|\sinh x-x|\le |x|^3e^{|x|}/6$ and $|\cosh x-1|\le |x|^2e^{|x|}/2$. The factor $|w(l)|r e^{s|k_p|}$ is at most one because $2|k_p|\le V_j+V_{b_p}$. With $\beta\ge1$ and $|t|\le n$, one can take

$$
 K(h,c)=\frac{hB}c+\frac{h}{4c}+\frac{M^3+3M^2}{c^2}.
 \tag{5}
$$

The bounds apply before any cyclic reduction, also to paths with repeated edges. The Gaussian expectation defines an exact positive trace.

**Consequence for PS8w.** Choose $\epsilon<\sin\phi$ and include a plaquette among the comparison loops. No single choice of test length, box size and positive defect tolerance gives (PS′) simultaneously at all sufficiently large $\beta$. Indeed for any such choice take $\beta$ large enough that (5) meets the tolerance and (1) exceeds $2\epsilon$. Both fields pass on every box, and no common centre can be $\epsilon$-close to both. Even a real plaquette centre rules out each individual trial once $r\sin\phi>\epsilon$. This is a restriction on the order of the quantifiers in a continuation proof. PS8w asks for each fixed finite $\beta$, where the tests may depend on $\beta$.

## A finite-coupling test on two faces

**PROVED.** Let $p,q$ be coordinate plaquettes based at the same site, using the $12$ and $34$ planes, respectively. In *every* exact positive tracial solution at $0<\beta<\infty$, their holonomies $P,Q$ obey

$$
 1-|w(q)|^2\ \ge\ \frac1{1+6\beta},\qquad
 \|PQ-QP\|_2\ \ge\
 \frac{2/(1+6\beta)}
 {\sqrt{6\beta+2/(1+6\beta)}+\sqrt{6\beta}} .
 \tag{6}
$$

At an edge $e$, let $Y_e=\sum_{r\ni e}(u_r-u_r^*)/(2i)$, based at the start of $e$. Row 1720's force identity gives $\beta\|Y_e\|_2^2=\sum_{r\ni e}\operatorname{Re}w(r)\le6$. Also $\tau(Y_e)=0$ by (C). Take the singleton row at the first edge of $q$. It gives $w(q)=-i\beta\tau((Q-w(q)1)Y_e)$. Trace Cauchy–Schwarz gives $|w(q)|^2\le6\beta(1-|w(q)|^2)$. This proves the first bound. [Force identity](gap-largen-gpu-build-astra62.md)

Next use $l=pqp^{-1}q^{-1}$ and mark the first edge of $p$. The two visits have opposite signs. Their split traces are conjugates with product $|w(q)|^2$, since one arc is conjugate to $q$ and the other is $q^{-1}$. Put $x=\|PQ-QP\|_2=\|u_l-1\|_2$. The two cyclic rotations at the cuts are unitary conjugates of $u_l$, hence each has distance $x$ from $1$. Their difference in the signed deformation row costs at most $\beta(2x)\|Y_e\|_2/2$. Thus

$$
 1-|w(q)|^2
 \le 1-\operatorname{Re}w(l)+\big|w(l)-|w(q)|^2\big|
 \le x^2/2+\sqrt{6\beta}\,x .
$$

Solving this quadratic gives (6). For either Gaussian trial in (3), all holonomies commute. Its two rotations are both the identity, so (P) on this 16-step loop has residual exactly $1-|w(q)|^2=1-e^{-1/(2\beta c)}$. A finite-coupling flux solution must have noncommuting fluctuations.

In fact the rate is sharp in order among commuting trials. Suppose all needed (P),(C) residuals are at most $\delta\le1/8$ and $P,Q$ commute. The commutator row gives $1-|w(q)|^2\le\delta$. Summing the six plaquette residuals at the first edge of $q$ as in the force identity gives $\beta\|Y_e\|_2^2\le6(1+\delta)$. Its centre defect gives $\beta|\tau(Y_e)|\le\delta$. The row for $q$ and trace Cauchy–Schwarz now give $\sqrt{1-\delta}\le |w(q)|\le2\delta+\sqrt{6\beta(1+\delta)\delta}$. Since $\sqrt{1-\delta}-2\delta\ge1/2$, one has $\delta\ge1/(27\beta)$.

**Spectral width in an exact solution. PROVED.** Let $\mu$ be the trace spectral measure of a plaquette $P$, or of any loop holonomy with a singleton edge. Use normalized angle measure $dm=d\theta/(2\pi)$. Then $\mu=\rho\,dm$ and

$$
 \int\rho^3\,dm\le1+18\beta,\qquad
 \mu(I)\le(1+18\beta)^{1/3}m(I)^{2/3}.
 \tag{6a}
$$

Rotate the loop to start at its singleton edge. For an inverse traversal use the reversed loop and reflect its spectral measure. Write its holonomy as $U$. For the $k$-th power of the loop the $k$ equal cuts split it into powers $j,k-j$, each $1\le j<k$ occurring once after the row is divided by $k$. Let $m_k=\tau(U^k)$, $y_k=\tau(U^kY_e)$. Then $m_k+\sum_{j=1}^{k-1}m_jm_{k-j}=-i\beta y_k$. The signed real measure $\nu(E)=\tau(1_E(U)Y_e)$ has total zero by (C). For $|z|<1$, set $H=1+2\sum_{k\ge1}m_kz^k$ and $H_\nu=2\sum_{k\ge1}y_kz^k$. Summing the rows gives $H^2=1-2i\beta H_\nu$. This uses the power-series method of row 1722 with the actual six-face force retained. [One-plaquette power series](gap-largen-ps7-fable-check-astra62.md)

Write $R=\operatorname{Re}H>0$, $J=\operatorname{Im}H$. Taking imaginary parts gives $RJ=-\beta\,\operatorname{Re}H_\nu$. Both real parts are integrals of the same positive Poisson kernel $K_z(U)=\operatorname{Re}[(1+zU)/(1-zU)]$, against $\mu,\nu$, respectively. Weighted trace Cauchy–Schwarz gives $|\tau(K_z Y_e)|^2\le R\,\tau(K_zY_e^2)$. Hence $R J^2\le\beta^2\tau(K_zY_e^2)$. Average around any circle $|z|=r<1$. The kernel average is $I$, and the mean real part of $H^3$ is $1$. Consequently the mean of $R^3$ is at most $1+3\beta^2\|Y_e\|_2^2\le1+18\beta$. As $r\uparrow1$, weak compactness in $L^3$ and convergence of Poisson integrals against continuous tests identify the density of $\mu$ (with angle reflected for the above power-series convention). Lower semicontinuity gives the first inequality, then Hölder gives the second. An arc carrying a fixed positive mass must thus have angular width at least a constant times $\beta^{-1/2}$ for $\beta\ge1$. This estimate supplies no empty arc.

## The pressure for the two groups

**PROVED.** Let $N\ge3$. Use normalized Haar measures on a periodic four-dimensional box of side at least three. Write $p_G(\beta)=(N^2 P)^{-1}\log Z_G(\beta)$, where $P$ counts unoriented plaquettes. At every finite coupling,

$$
 |p_{SU(N)}(\beta)-p_{U(N)}(\beta)|
 \le |\beta|\,[1-\cos^4(\pi/N)] \le 2\pi^2|\beta|/N^2 .
$$

Put $c=\cos(\pi/N)$. For any unit phase $a$, there is a random $N$-th root $z$ of unity with $E z=ca$. The regular polygon with those vertices contains the disc of radius $c$. For edge phases $a=(a_e)$, let $Z(a,b)$ be the SU integral at coupling $b$, evaluated on the links $a_e V_e$. Write $S(V)=N\sum_p\operatorname{ReTr}V_p$. Choose the $z_e$ independently. Each face has four distinct links, so $E_z S(zV)=c^4 S(aV)$, also for the inverse orientations. Jensen and SU Haar invariance give

$$
 Z(a,c^4 b)\le Z(1,b).
$$

Using roots with means $c\overline{a_e}$ on the links $a_eV_e$ gives $Z(1,c^4 b)\le Z(a,b)$. Average both inequalities over independent uniform circle phases $a_e$. A uniform scalar phase times a Haar SU matrix is Haar U. This gives $Z_U(c^4 b)\le Z_{SU}(b)$ and $Z_{SU}(c^4 b)\le Z_U(b)$. Both normalized pressures are 1-Lipschitz since $|\operatorname{Re\,tr}U_p|\le1$. Comparison at $b=\beta$ proves the bound. The last estimate uses $1-c^4\le4(1-c)\le2(\pi/N)^2$. Row 1709's one-link SU/U Haar comparison supplies the phase decomposition. The polygon average here gains a second power of $1/N$ and applies to the whole periodic action. [One-link comparison, Theorem 20](gap-largen-build-astra62.md)

Thus on *the same* sequence of ranks and sides, every subsequential planar pressure for either group is also the pressure for the other. Any one-sided slope jump has the same size and location. This comparison needs no interchange of derivatives and limits. In the finite-rank equations SU projects onto traceless generators and has a discrete centre shift. U admits a continuous shift. Once (C) is imposed, (P),(C) are literally the same equations on the same tracial class at every coupling. A difference in their finite-rank connected response remains possible.

## A pressure bound on the weak side

**PROVED.** For any locally uniform subsequential limit $p$ of the periodic pressures as rank and side both tend to infinity, and all $\beta\ge1$,

$$
 -A \le p(\beta)-\beta+\tfrac14\log\beta \le B,\qquad
 A=8+\tfrac12\log\pi,\quad B=\tfrac14\log(2\pi^2).
 \tag{7}
$$

The coefficient $1/4$ is per unoriented plaquette in four dimensions. The bounds are uniform over the choice of subsequence. The proof compares at fixed $\beta$ before taking $\beta$ large. The pressures are equi-Lipschitz and vanish at zero, so any diverging sequence has a further subsequence with a locally uniform limit on the whole positive axis.

It suffices to use U by the preceding comparison. Write $V=L^4$, $P=6V$, and $D(U)=1-\operatorname{Re\,tr} U$. Subtracting $\beta$ from the normalized pressure replaces the action by $-N^2\beta\sum_p D(U_p)$. Gauge the temporal links to the identity except at the last time slice. They form a forest. For each value of its links a vertex gauge sets them to one, and left and right translations preserve Haar measure on the other links. There are $m=(3+1/L)V$ links left. This is the forest used in the lane's earlier one-form test. [Temporal gauge and eigenangle measure](gap-largen-loopeq-build-astra62.md)

For $0<a\le1$, Haar U has probability at least $a^{N^2}$ that all eigenangles lie in $[-\pi a,\pi a]$. In the Haar angle integral, put $\theta_i=a x_i$. The Jacobian gives $a^N$. Each Vandermonde distance gains a factor at least $a$, since $\sin(at)\ge a\sin t$ for $0\le t\le\pi$. There are $N(N-1)/2$ squared distances. Use $a=1/(\pi\sqrt\beta)$ on every remaining link. Its operator distance from one is at most $\beta^{-1/2}$. Telescoping the four factors gives $D(U_p)\le8/\beta$. Hence

$$
 p_{U,N,L}(\beta)-\beta\ \ge\ -8-(m/P)\log(\pi\sqrt\beta).
$$

For the upper bound, retain only temporal plaquettes away from the seam. Their number is $m'=3(1-1/L)V$. All discarded deficits are nonnegative. For each spatial bond their products are the successive differences of an independent Haar chain of spatial link matrices. Integrating from the end of each chain gives

$$
 p_{U,N,L}(\beta)-\beta\ \le\ (m'/P)\,N^{-2}\log z_N(\beta),
 \qquad z_N=E_{\rm Haar}e^{-N^2\beta D(U)} .
$$

In the Haar angle density the denominator relative to $d\theta_1\cdots d\theta_N$ is $N!(2\pi)^N$. Use $1-\cos\theta\ge2\theta^2/\pi^2$ and $|e^{ix}-e^{iy}|\le|x-y|$. Put $y_i=\sqrt\beta\,\theta_i$ and extend the integral to $\mathbb R^N$. The change of scale gives $\beta^{-N^2/2}$. In the remaining integral bound each $|y_i-y_j|^2$ by $2\pi^2\exp[(y_i^2+y_j^2)/\pi^2]$, using $(y_i-y_j)^2\le2(y_i^2+y_j^2)$. The Gaussian left over is $\exp[-(N+1)\sum_i y_i^2/\pi^2]$. Its integral divided by $N!(2\pi)^N$ is at most one. Thus $z_N\le(2\pi^2/\beta)^{N^2/2}$. Both $m/P$ and $m'/P$ tend to $1/2$. This proves (7).

In particular, with $D_0=2(A+B)+\tfrac12\log 2$ and $\beta\ge2$, every such pressure satisfies

$$
 0\le p'_+(\beta)-p'_-(\beta),\qquad
 1-D_0/\beta\ \le\ p'_-(\beta)\le p'_+(\beta)
 \ \le\sqrt{\frac{6\beta}{1+6\beta}} .
 \tag{8}
$$

For the lower bound, use the secant from $\beta/2$ to $\beta$ in (7). For the upper bound, take differentiability points decreasing to $\beta$. Finite pressure derivatives there converge to the limiting derivatives by convexity. Row 1720 selects an exact solution whose real plaquette mean is at least each limiting mean, and (6) bounds it. The upper bound follows by right continuity of the right derivative. In particular the maximal possible jump at a large coupling is $O(1/\beta)$. Formula (7) alone would not justify differentiating its bounded remainder.

## What a Wilson configuration gives at fixed coupling

**PROVED.** On periodic boxes, or at an interior edge with fixed exterior, the empirical traces $w_U(l)=\operatorname{tr}U_l$ have exponentially small probability of any fixed local (P) or (C) defect as $N\to\infty$. This holds for SU and U at every fixed finite positive $\beta$. It concerns defects of the equations evaluated on *one configuration*, where split terms are products of that configuration's traces. The individual loop traces need not concentrate about a common value.

Use an orthonormal basis of generators with inner product $-\operatorname{Tr}XY$. At the marked edge let ${\cal L}_e f=\sum_a(\partial_a^2 f+(\partial_a S_\beta)\partial_a f)$, with $S_\beta=N\beta\sum_p\operatorname{ReTr} U_p$. For a loop of length at most $h$ visiting $e$ a total of $n\ge1$ times, set $H=-{\cal L}_e w_U(l)/(Nn)$. Row 1708's trace contraction, applied before integration, gives $H=R$ for U, where $R=w_U(l)-F_0^e(w_U)(l)$ is the normalized (P) residual. For SU it gives

$$
 H=R-\frac{t^2}{N^2 n}w_U(l)-i\frac{t}{n}w_U(l)\,C_e,\qquad
 C_e=\beta\sum_{p\ni e}\operatorname{Im}w_U(p),\quad t=j_l(e).
 \tag{9}
$$

The identity uses the traces of the observed links. [Edge contractions, Lemma 1](gap-largen-build-fable.md)

Take $f=\operatorname{Re}w_U(l)$ and $H_f=\operatorname{Re}H$, or take both imaginary parts. A word with $v$ visits has directional derivative of modulus at most $v/\sqrt N$ in a unit generator direction, by trace Cauchy–Schwarz for each insertion. This bounds the real gradient norm since it holds in every unit direction. Consequently $\|\nabla_e f\|\le n/\sqrt N$ and

$$
 \|\nabla_e H_f\|\le B_h/\sqrt N,\qquad
 B_h=2h^2+12\beta(h+4).
$$

Indeed the parent and the $n-1$ total absolute split coefficients cost at most $nh$. Each split product has total child length at most $h$. The deformations cost at most $6\beta(h+4)$. The two SU corrections cost at most $h^2$ and $6\beta(h+1)$. This proves the claimed constant.

Haar integration by parts gives, for $s\ge0$,

$$
 E[H_f e^{sH_f}]
 =\frac{s}{Nn}E[e^{sH_f}\langle\nabla_e f,\nabla_e H_f\rangle]
 \le \frac{s B_h}{N^2}E e^{sH_f}.
$$

Integration in $s$, also for $-f$, and Markov's inequality give $\Pr(|H_f|\ge x)\le 2\exp[-N^2x^2/(2B_h)]$. For (C), use row 1734's centre shift by $-d$ at one link. Its action gain divided by $N^2$ is at least $C_e\sin d-6\beta(1-\cos d)$, and the exponential of the gain has mean one. For fixed $x>0$, choose $0<d<\pi/2$ with $6\beta(1-\cos d)<x\sin d/2$. Both signs of this shift are available in U. For SU use the nearest $2\pi k/N$, which keeps a strict positive gain at large rank on the appropriate tail $\pm C_e\ge x$. Thus both centre tails are at most $\exp[-c(\beta,x)N^2]$ for some $c(\beta,x)>0$. Equation (9) now gives the claim for $R$. All constants are independent of volume and exterior. [Centre-shift identity, Lemma V1](gap-largen-vort-fable.md)

**Consequence for LD at finite rank. PROVED as an implication.** Suppose a (PS′) test at this $\beta>0$ uses tolerance $0<\delta\le1$, at most $M\ge1$ marked rows and centre tests in total, and parent lengths at most $h\ge1$. It promises accuracy $\epsilon$ on the target loops. Put

$$
 x=\delta/4,\qquad u=\min(1/2,x/(24\beta)),\qquad
 a=\min\!\left(x^2/(2B_h),ux/4\right).
$$

Take $N\ge3$ with $2\pi/N\le u,\ h/N^2\le x,\ N^2 a\ge2\log(6M)$. Use a centre shift with angle $d\in[u,2u]$. Such an SU shift exists by the mesh bound. Now $d\le1$, $3\beta d\le x/4$. On $C_e\ge x$ the gain divided by $N^2$ is at least $dx/2-3\beta d^2\ge ux/4$. Use the inverse for the other tail. If the real and imaginary components of $H$ each have magnitude at most $x$ and $|C_e|\le x$, equation (9) gives $|R|\le(\sqrt2+2)x<\delta$. A union bound gives probability at most $6M e^{-aN^2}$ for failure of any test, with every exterior allowed. A passing configuration is itself tracial and hence has the promised accuracy $\epsilon$. Row 1717's Lemma D then gives probability at most $e^{-aN^2 k/2}$ that all $k$ separated cubes are bad. This rank cutoff spends $\log M$ on the number of tests. Row 1717's source-selection cutoff spends $M^2$ but has a different rate in the tolerances. The present implication still needs a (PS′) test at the chosen coupling. [Separated-cube conditioning](gap-largen-ld-build-fable.md)

**Fixed-coupling coexistence test.** Let $N,L\to\infty$ at one fixed $\beta>0$. Each weak limit in law of all empirical word traces is supported on exact positive tracial solutions. Indeed the countable product of closed unit discs is compact metrizable. Positivity on word polynomials, the unitary relations and cyclicity pass to the limit. The tracial GNS representation realizes the link unitaries. The finite-coordinate residuals are continuous. The tail bound puts their limiting law at zero, simultaneously for the countably many rows. The same proof works after conditioning on any events of probability at least $\exp[-o(N^2)]$, since each bad-row probability is then at most $\exp[-cN^2+o(N^2)]$.

In particular, if two closed, disjoint intervals of a fixed real loop observable each have probability $\exp[-o(N^2)]$ or greater along sequences at the same coupling, conditioning on each produces two distinct exact solutions. The sequences may differ. A variance bounded below for a fixed loop along one sequence also suffices, by taking a subsequential law with that variance. These tests require neither a pressure derivative nor factorization of the unsourced law. The finite-rank measurements in the survey give no such lower probability bound along diverging ranks and sides.

**An exact family approaching the flat field.** For each fixed $\beta\ge2$, choose any empirical trace limit law along periodic U boxes, passing to a subsequence with a pressure limit. Every plaquette has the same mean real trace under this law. By the left secant estimate in (7), that mean is at least $1-D_0/\beta$, including at a corner of the pressure. Indeed the finite slope at $\beta$ is at least the finite secant from $\beta/2$, and both endpoint values converge. Every fixed loop $l$ on $\mathbb Z^4$ has a filling with $a_l<\infty$ plaquettes. To obtain one, commute adjacent steps in different coordinate directions until inverse steps cancel. Each commutation inserts a conjugate plaquette or its inverse. Telescoping the unitary word and squaring gives, in each sampled trace, $1-\operatorname{Re} w(l)\le a_l\sum_{p\ {\rm in\ filling}}(1-\operatorname{Re}w(p))$, counting multiplicity. Thus its mean is at most $D_0 a_l^2/\beta$.

Enumerate the loops as $l_j$, $j\ge1$. The nonnegative sum of $2^{-j}(1-\operatorname{Re}w(l_j))/(1+a_{l_j}^2)$ has mean at most $D_0/\beta$. Some exact solution $w^{\mathrm{flat}}_\beta$ in the full-measure solution set has sum at most $2D_0/\beta$. For this *one* choice at each coupling, every fixed $l_j$ obeys

$$
 1-\operatorname{Re}w^{\mathrm{flat}}_\beta(l_j)
 \le 2^{j+1}D_0(1+a_{l_j}^2)/\beta .
 \tag{10}
$$

In particular $w^{\mathrm{flat}}_\beta(l)\to1$ on every fixed loop as $\beta\to\infty$, using $|1-W|^2\le2(1-\operatorname{Re}W)$. The constants depend on the enumeration. The construction selects exact states separately at each coupling. Translation invariance holds for the law used in the selection. Invariance of each selected state, reality of its plaquette trace and continuity in $\beta$ remain unproved. The selected family therefore does not supply the centre required by (PS′). The threshold $2$ comes from the pressure secant.

For a fixed plaquette of this exact family, an arc about zero of width $O_\eta(\beta^{-1/2})$ carries mass $1-\eta$, for each $0<\eta<1$. Indeed $1-\cos\theta\ge2\theta^2/\pi^2$ on $[-\pi,\pi]$, so (10) and Markov's inequality give the assertion. Bound (6a) supplies a lower bound of the same order on the width of any arc carrying that mass. A fixed fraction of the spectrum concentrates on this scale. A hard edge for its entire support would require more.

## A finite-coupling route to two solutions

**PROVED as an implication.** A spectral test on one $12$-plaquette suffices for two exact solutions at the *same* coupling. The auxiliary positive measure below has nonzero mean flux in that plane. The unresolved step is to show that a specified part of its plaquette spectral measure vanishes in the joint limit.

Set $\phi=\pi/32$, $b=\sin\phi$. Fix a smooth periodic real $f$ with $f(\theta)=\theta$ for $|\theta|\le\pi/2$ and $|f|\le\pi$. For instance multiply $\theta$ by a smooth cutoff equal to one on this arc and zero for $|\theta|\ge3\pi/4$. On positive $12$-plaquettes take the single-eigenangle potential $v(\theta)=\cos\theta+b f(\theta)$. Denote the face potential by $v_p$, equal to $v$ in this plane and $\cos$ in the other five orientations. Integrate U links with weight $\exp[N\beta\sum_p\operatorname{Tr}v_p(U_p)]$, using spectral calculus for angle functions. On tori with $64\mid L$, the scalar link angles $a_2(x)=\phi x_1$, $a_1=a_3=a_4=0$ define a periodic background. It puts the positive $12$-faces at $\phi$ and all other faces at zero.

For all sufficiently large fixed $\beta$, it suffices that one sequence $N,L\to\infty$ satisfies the spectral condition

$$
 E_v\,\operatorname{tr}|f'(U_{p_{12}(0)})-I|^2\ \longrightarrow\ 0 .
 \tag{11}
$$

**Separation.** The scalar $v$ has a unique maximum at $\phi$. On the central arc $v'=-\sin\theta+b$ changes sign there. Off the arc $v\le\pi b<1=v(0)$. Choose a closed arc $J$ with $\phi$ in its interior and $\sin\theta\ge3b/4$ throughout. Set $d(\theta)=v(\phi)-v(\theta)$, $\kappa=\inf_{\theta\notin J}d(\theta)>0$. Let $d_p=d$ on $12$-faces and $d_p(\theta)=1-\cos\theta$ on the other faces. Put $\eta=\kappa b/200$. By continuity choose $a\in(0,1)$ small enough that if all four link matrices differ from their scalar backgrounds by at most $\pi a$ in operator norm, then every eigenangle of their face has $d_p\le\eta$. This follows by telescoping the four factors. The Haar cap bound used in (7) costs at most $4N^2 L^4\log(1/a)$ on all links, since scalar multiplication preserves U Haar measure. Shift each face potential by its maximum. Convexity with value zero at zero coupling gives

$$
 \frac1{6L^4}\sum_p E_v\operatorname{tr}d_p(U_p)
 \le \eta+\frac{2\log(1/a)}{3\beta}.
$$

Choose $\beta$ so the second term is at most $\eta$. By translation invariance and nonnegativity, the expected loss on a $12$-plaquette is at most $12\eta$. Its expected spectral mass outside $J$ is at most $12\eta/\kappa=3b/50$. Each positive $12$-plaquette therefore has $E_v\operatorname{Im\,tr}U_p\ge 3b/4-2(3b/50)>b/2$, uniformly in rank and side.

**Transfer of the equations.** Only the $12$-faces occur in the added term $N\beta b\sum_{p\parallel12}\operatorname{Tr}f(U_p)$. At an edge in direction 1 or 2 its derivative has two signed, conjugated angular derivatives $f'(U_p)$, with coefficient $N\beta b$. For $\operatorname{Tr}U_p^k$, cyclicity combines the $k$ derivative insertions and inverse crossings reverse the sign. The Fourier series for a smooth $f$ and its first derivative converge absolutely. The two incident $12$-faces contribute opposite signs, so the identity parts cancel exactly. At edges in directions 3 and 4 the added force is zero.

Write $T_e=\sum_{p\ni e,\,p\parallel12}\|f'(U_p)-I\|_{2,\operatorname{tr}}$, using positive face orientations. For a real or imaginary loop trace $F$ with $n$ visits, the change in $-{\cal L}_e F/(Nn)$ has modulus at most $\beta b T_e$ by the gradient bound above. Condition (11) and translations give $E_v T_e\to0$. With $R_F$ the corresponding original U residual, integrate by parts in the tilted law against $R_F$. The unchanged Haar second derivative, the bound on $\nabla R_F$, and $|R_F|\le h+6\beta$ give

$$
 E_v R_F^2 \le B_h/N^2+(h+6\beta)\beta b\,E_v T_e .
$$

For the centre row differentiate in the phase $U_e\mapsto e^{is}U_e$ at zero. The original log weight has derivative $-N^2 C_e$, and the added derivative divided by $N^2$ has modulus at most $\beta b T_e$. Using $C_e$ as the test, its derivative has modulus at most $6\beta$, and $|C_e|\le6\beta$. Thus $E_v C_e^2\le6\beta/N^2+6\beta^2 b E_v T_e$. Every empirical subsequential limit now satisfies the **original** (P),(C) almost surely. Its expected imaginary plaquette mean is greater than $b/2$ by the uniform separation. Select a solution with positive imaginary plaquette mean. Complex conjugation gives a distinct exact solution of the original equations at this $\beta$.

**A rank-one test in the tilted law. PROVED.** At edge $e$ define the Hermitian matrix $D_e$ by the derivative of the log weight in the direction $U_e\mapsto e^{itX}U_e$. At $t=0$ this derivative is $N\beta\operatorname{Tr}(XD_e)$ for Hermitian $X$. Put $C_v=\max(1,\sum_{k\in\mathbb Z} k^2|\widehat v_k|)$ to include the untilted faces. For every exterior and $s>0$,

$$
 \Pr_v(\|D_e\|_{\rm op}\ge2s)
 \le 2\exp\{N[2\log 9-\beta s^2/(12C_v)]\}.
$$

Take $X=uu^*$ for a fixed unit vector. Each $k$-th Fourier term of one incident face has at most $k^2$ second derivative terms, with trace of modulus at most one. Each contains at least one rank-one projection and all other factors have operator norm at most one. Thus the second derivative of the log weight has modulus at most $6N\beta C_v$ at every $t$. On $u^*D_eu\ge s$ the shift $t=s/(6C_v)$ gains at least $N\beta s^2/(12C_v)$ in the log weight. Its exponential has mean one by Haar invariance. The inverse shift covers the lower tail. A $1/4$-net of the complex unit sphere has at most $9^{2N}$ points by packing disjoint radius-$1/8$ balls inside the radius-$9/8$ ball. A Hermitian matrix has norm at most twice the largest absolute quadratic form on this net, by approximating a unit eigenvector. The bound follows.

Taking $s^2=12C_v(2\log9+1)/\beta$ bounds the operator norm of the *sum* of the six forces by $2s$ outside a set of probability at most $2e^{-N}$. To test what this says about one face, use two diagonal scalar blocks. Assign fractions $1-\xi,\xi$ of the colours the constant $12$-face angles $\phi,\psi$, respectively, with zero angles on every other orientation. Use the periodic link construction above in each block. Choose a rational multiple $\psi$ of $2\pi$ with $f'(\psi)\ne1$, a rational $0<\xi<1$, and compatible ranks and periods. Opposite faces at each edge cancel in each colour, so $D_e=0$ everywhere. The loss per $12$-face is $\xi d(\psi)$ and its leakage is $\xi|f'(\psi)-1|^2$. Choose $\xi$ small enough to meet a prescribed positive loss bound. Keeping it fixed as rank grows leaves positive leakage. This configuration tests the deterministic inference from the two bounds. Its probability in the tilted ensemble remains undetermined by this argument.

**Test of the power rows. PROVED.** Even a mean loss $O(1/\beta)$ and all the single-plaquette power rows with a force of the allowed size permit full spectral support when the other five faces have yet to be identified. Take $\theta=\phi+Z/\sqrt\beta$ modulo $2\pi$ with $Z$ a standard real Gaussian. Its smooth density $\rho$ is everywhere positive. Its mean loss $E d(\theta)$ is at most $\|d''\|_\infty/(2\beta)$ by Taylor's theorem at $\phi$. Its moments are $m_k=e^{ik\phi-k^2/(2\beta)}$. Form $H$ as in (6a) and set $y(\theta)=-\operatorname{Im}H(e^{-i\theta})/\beta$. This is a real scalar force. Its $\rho\,dm$ mean vanishes by taking the imaginary part of the circle mean of $H^2$. With $d\nu=y\rho\,dm$, the analytic function $H^2+2i\beta H_\nu$ has zero imaginary part on the boundary and value $1$ at zero. It equals $1$, so every power row holds for this chosen force.

The decreasing Gaussian sum gives $2\sum_{k\ge1}e^{-k^2/(2\beta)}\le\sqrt{2\pi\beta}$ by integration. Hence $\|y\|_\infty\le\sqrt{2\pi/\beta}$, and $\int\rho^3\,dm\le(1+\sqrt{2\pi\beta})^2$. Taking the real part of the circle mean of $H^3$ yields $\beta\int y^2\rho\,dm=(\int\rho^3\,dm-1)/(3\beta)<6$ for $\beta\ge1$. Yet the mean of $|f'-1|^2$ is strictly positive since a periodic $f$ cannot have derivative one everywhere. The four-dimensional equation also specifies the force through the six incident holonomies. Neither the power rows with an unspecified force nor the energy estimate proves (11). If (11) holds, its two solutions need not be equilibrium states of the original Wilson pressure. Latent heat would still require its own proof.

## Ladder update

| Rung | Result of row 1744 |
|---|---|
| PS8w, exact weak-side solution | **PROVED**, author only. For each $\beta\ge2$ the selection (10) gives an exact solution approaching the flat field loop by loop as $\beta$ grows. Uniqueness at any fixed weak coupling remains open. |
| PS8w, continuation from the flat field | **PROVED.** No fixed finite test length and positive tolerance work on the entire large-$\beta$ tail at a fixed small plaquette accuracy. The flux trials differ by (1). Their residual on the 16-step commutator is known exactly. |
| PS8w, coexistence | **PROVED as an implication.** The one-plaquette spectral test (11) at one sufficiently large finite coupling gives two exact solutions, separated by an imaginary plaquette trace. **ARGUED** as a route. The required zero leakage is open. The two-interval empirical probability test gives a separate sufficient condition. |
| Planar pressure | **PROVED.** SU and U have the same subsequential periodic pressure along matched sequences. Equation (8) bounds each possible weak-side slope jump. A nonzero jump remains **GUESSED**. |
| LD5 / LD4 and PS9 | **PROVED as an implication.** A (PS′) test with $M$ rows now gives (LD) with a rank-squared cutoff logarithmic in $M$. A common centre at fixed weak coupling and the fixed-rank connected response remain open. |

No numerical estimate or Lean computation enters these arguments. They have no independent check.
