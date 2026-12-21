# TL124. One past for all periods in a moving Wilson phase

21 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same-family working argument. No independent verification, empirical premise or framework axiom. The heat estimates below remain open.

## 1. A lag estimate with a common list of weights

Use ordinary pure isotropic four-dimensional Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$ per plaquette. Choose a stationary translation-ergodic Gibbs law $\mu$ with the positivity and symmetry inputs of [MA63](match63.md) as in [MP112 §1](match112.md). At the same coupling use an auxiliary periodic spatial side $s\ge8$, even, full axial transfer $R=T_s/\lambda_s$ with both spatial halves and all temporal links, divided by its actual Perron value. Use [PE55 (1)–(2)](period55.md), with infinite-volume pressure $p_\infty$ and
$$
 d_s=\log\lambda_s-s^3p_\infty,\qquad
 0\le s d_s\le14\log\operatorname{Tr}R^{s/2}.
$$
The phase is chosen at fixed cutoff before refinement. The spatial torus need not converge to this phase.

For each axial direction take one stationary extension $\widehat\mu$ of PE55 matching the entire path in the interior of its half-side spatial cell. Write $\pi$ for the stationary Perron row probability, $l^2\pi$ for the extension's row law with $l\ge0$, and $X_j$ for complete rows. Use flat and gauge invariance of the extension. In $L^2(\pi)$ write $R$ also for its conjugate by multiplication by the positive unit Perron function, so that the constant is fixed. Let $\mathcal A$ be the sigma algebra of gauge-invariant records in the inner cell through time zero, including the last row. Each record is neutral since flat cuts can be gauged away on that cell. In $L^2(\pi)$ take a real orthonormal eigenbasis $\phi_b$ of the flat-neutral positive-eigenvalue space, $R\phi_b=r_b\phi_b$, with $r_0=1$, $\phi_0=1$. Define
$$
 h_b=\left\|E_{\widehat\mu}
  [\phi_b(X_0)/l(X_0)\mid\mathcal A]\right\|_2^2\le1,
 \qquad
 G_j=\max_{\rm axes}\log\left(1+\sum_{b>0}h_b r_b^{2j}\right).
$$
Use zero for the ratio on $l=0$. The bound follows by cancellation of the row density before projecting. Bases and weights may vary by direction. The sums do not depend on basis within a level. In particular $G_j\le\log Z^0_{2j}$ for $Z^0_t=\operatorname{Tr}P_0R^t$ and $P_0$ the average over eight spatial flat-center signs.

For **any** finite past record $A$ in this algebra, at any depth, and a record $B$ in the same inner cell on $[j,j+w]$, with separate private coins, $j\ge1$, one has
$$
 \boxed{ I_\mu(A;B)\le G_j+(2j+w)d_s. }                         \tag{1}
$$
Here information is in nats. There is no pressure term proportional to the depth of $A$. The weights are fixed before choosing any of the periods or marks.

**Proof.** Under the extension the expected relative entropy of a single transition (including its temporal data) given the preceding $k$ transitions and their rows, against the stationary transition out of its current row, is nondecreasing in $k$. This uses stationarity and convexity under conditional mixing. Its first $n$ terms sum to at most $nd_s$ by the entropy chain and PE55 (2), so every term is at most $d_s$. Consequently, given $A,X_0$, comparing the next $j$ steps with the actual stationary dynamics costs at most $j d_s$ in mean, even for randomized $A$. This follows by averaging the finite-past bounds, with independent private coins. The same statement for the $w$ steps given $A,X_j$ costs at most $wd_s$.

Write $b_a(x)=\Pr(A=a\mid X_0=x)$, $u_a=\int b_a l^2\,d\pi$. In the first comparison, change the starting density $l(X_0)^2$ at fixed kernel $b_a(X_0)$ to $l(X_0)l(X_j)$. The expected log correction is zero by equal marginals. The logarithms are integrable since $D(l^2\pi\Vert\pi)<\infty$ from PE55, and $x\log x$ is bounded below. Project to $(A,X_j)$. The true joint law $P$ has entropy at most $jd_s$ against the subprobability
$$
 Q(a,dy)=l(y)R^j(l b_a)(y)\,\pi(dy).
$$
For $M=\mathcal L(A)\otimes l^2\pi$, Jensen on $Q^2/(PM)$ in density notation gives
$$
 I(A;X_j)\le 2D(P\Vert Q)+\log\int(dQ/dM)^2\,dM .
$$
Omit zero-probability letters. The integral is at most
$$
 \sum_a\frac{\|R^j(l b_a)\|_2^2}{u_a}
 =\sum_b r_b^{2j}\|E[\phi_b(X_0)/l(X_0)\mid A]\|_2^2
 \le e^{G_j}.
$$
Indeed the columns $l b_a$ are neutral by the joint symmetries, and observing $A$ is a channel from $\mathcal A$. Even the ground term need only be at most one. Finally the second transition comparison bounds the information between $A$ and the following $w$ steps conditional on $X_j$ by $wd_s$, by splitting off the entropy of their true conditional law given $X_j$. Projection and private randomization prove (1). Take finite partitions for general records. For a finite letter depending on an infinite past, use increasing finite histories and martingale convergence of conditional letter probabilities. The information of a finite letter and its entropy are continuous under this approximation. Only the stationary reference is presumed Markov.

## 2. A direct estimate on the selected law

Write $s=m^{12}$, $S=s/m$ for dyadic inverse spacing $m$. The finite estimate also works at any sufficiently large even side divisible by 64. For a real centered gauge-invariant future mark $F$ with raw second norm at most one, $|F|\le J$, $J\ge1$, take an even enclosing width $w\ge2$ in all four coordinates. Let
$$
  w\le d=p_0<\cdots<p_k=s/64,\quad w\le v\le s/128,\quad
  H_p=\lfloor s/(64p)\rfloor,\quad M=H_d,\quad N=H_v,\qquad
  B_p=G_p+3p d_s,\quad D=\sum_{i<k}B_{p_i}/H_{p_{i+1}}^2.
$$
For $H=-m\log R_\mu$ in the volume-first reflected space with normalized positive axial evolution,
$$
 \boxed{\ \|1_{[0,E]}(H)[F]\|
 \le \sqrt{C_0(1+v/w)^{-2}+4J^2D/N}
       +\left(2J^2e^{2dE/m} B_d/(M^2N)\right)^{1/4}.\ }       \tag{2}
$$
There is no late trace margin, tilted comparison, or hypothesis of matching rare probabilities between two laws.

Use [TL123 §§1–2](lifts123.md) with **undifferenced** signs of means $F/J$ on the original phase. Keep $N$ entries at pitch $4v$ per spatial line and $M^2$ lines on two axes at pitch $4d$. At insertion of a new axis of pitch $4p$, take $A$ to be every preceding copy and $B$ the next copy, width at most $w$ along that axis. Their transverse spans are below $s/8$ and a single translation places them inside the fixed half-side cell. End the past $p$ steps before $B$, leaving any extra space unused. By (1) the entropy per line decreases by at most $B_p/n$ if there were $n$ lines before insertion. Deleting an axis increases entropy per line. To compare the old pair $a_p,b_p$ with $a_u,c_u$, $u>p$, start at the latter, insert $b_p$, drop $a_u$, insert $a_p$, drop $c_u$. The loss is at most $2B_p/H_u^2$. This comparison uses time only as an extra axis in the entropy argument. Telescoping to two singleton axes costs at most $2D$ per line.

For the short spatial array let $p_i^*$ predict sign $L_i$ from all predecessors in line order, and $l_i$ from earlier signs on its own line. Entropy relative to independent line marginals is at most $2M^2D$, hence $\sum E(p_i^*-l_i)^2\le4M^2D$ by the chain rule and Pinsker. By [AR60 §1](array60.md), reflection a distance $v$ before each site gives $J^2 E l_i^2$ bounded by the single spatial reflected return of $F$ at gap $2v$. This is at most $C_0(1+v/w)^{-2}$ by [MA63 (2)](match63.md), uniformly even for rare raw units. The two predictor increments are orthogonal.

Set $P_i=J E[p_i^*\mid\text{field}]$, $W_i=F_i-P_i$. Jensen and conditional projection give $E W_i^2\le1$. The opposite real array $Y$ across time gap $d$ determines the reflected $W_i'$. By (1) and the binary information chain,
$$
 \sum_i\langle[W_i],R_\mu^d[W_i]\rangle
 =J\sum_i E[(L_i-p_i^*)W_i']
 \le J\sqrt{2M^2N I(L;Y)}\le J\sqrt{2M^2N B_d}.
$$
Indeed condition on $Y$ and the earlier signs and apply Cauchy and Pinsker. Restrict the positive form to the band, use raw contraction for $P_i$ and the triangle inequality over sites with normalized counting. This proves (2). No count of independent fields comes from these positions.

## 3. One weighted test without a late trace margin

Assume along the same phase calibration that $2d/m\sim C\log S$, $C>0$, and
$$
 J^2 B_d\le S^{\delta+o(1)},\qquad
 J^2\left[s d_s+s^{-2}\left(d^2G_d+\sum_{p=d}^{s/64-1}pG_p\right)\right]=o(S),
 \qquad 0\le\delta<3.                                             \tag{3}
$$
Take the doubling ladder clipped at $s/64$. By [TL123 (6)](lifts123.md) on decreasing $G_p$ and $\sum_i p_i^3=O(s^3)$ the second input gives $J^2D=o(S)$. Choose $v=\lceil m\min(\log S,\sqrt{S/(1+J^2D)})\rceil$. Then $v/w\to\infty$ for each fixed physical box, $J^2D/N\to0$ and $M^2N=S^{3+o(1)}$. Thus (2) vanishes for every $E<(3-\delta)/C$, including zero. A sufficient version for bounded marks replaces every $G_p$ by $\log Z^0_{2p}$ and drops the explicit pressure test in the brackets. Indeed $s d_s\le14(\log8+\log Z^0_{s/2})$ by the twist comparison of [NZ119](neutral119.md) and the latter log heat is controlled by the final fixed fraction of the lag sum.

Take the closed span of the tested positive-buffer generators and the constant in the Gram completion of MA63 §4, volume first at each coupling, fixed-window refinement next, waits last. Continuous spectral cutoffs in $e^{-H}$ and density give a simple vacuum and norm ratio at most $e^{-(3-\delta)t/C}$ for every nonzero centered survivor over any further physical $t>0$. For fixed amplitude bounds per family this includes bounded readings and families with uniformly integrable raw squares by clipping. It does not assert a rate on the larger raw second-norm completion without additional control. This detects every fixed positive limiting overlap in the stated space however small. It does not authorize rescaling a disappearing output after growing cutoff-dependent waits. MP112 (1) supplies a moving bounded mark on its own premises at $\beta_m^{\rm ph}$ if (3) holds there. No motion transfers between calibrations by this argument.

For a growing amplitude cap apply (3) with a common $J=J_m$, allowing fixed factors for individual families. A centered normalized indicator of mass $a\le1/2$ costs at most $J^2=1/a$. The pressure *then* cannot automatically be dropped. Nor does an arbitrary rare event become cheap by making it a label. If the extension equals its stationary reference and the past sees a Bernoulli coordinate exactly, its unit eigenfunction has $h_b=1$ for every nonzero stationary mass. If instead a tensor factor is independent and entirely unobserved, every eigenfunction centered in that factor has $h_b=0$. The same weights apply at every lag. This separation is useful even though no such factorization of the Wilson theory is assumed.

## 4. Slow bands and adverse controls

The same weights permit a test on populations rather than a search over useful periods. For $x>0$ let
$$
 K(x)=\max_{\rm axes}\sum_{0<-m\log r_b\le x} h_b .
$$
Set $L(t)=\sup_{x>0}\{\log(1+K(x))-tx\}$, which is nonnegative by $x\downarrow0$. Then
$$
                 L(2p/m)\le G_p\le L(p/m)+\log2 .                \tag{4}
$$
The lower bound retains one interval. For the upper integrate the count for each axis against $(2p/m)e^{-2px/m}dx$ and bound $1+K(x)$ by $e^{L(p/m)+(p/m)x}$. This is a common multiplicity estimate. It would be incorrect to replace $K(x)$ by the number of distinguishable random samples of a mark.

In particular for bounded marks and the early and pressure inputs of (3), the weighted sum there is small **if and only if**
$$
                  \int_{2d/m}^{S/64} t L(t)\,dt=o(S^3).           \tag{5}
$$
For sufficiency charge $d\le p\le 2d$ at $G_d$ costing $O((d/m)^2 G_d)=o(S^3)$ after dividing the numerator by $m^2$. For larger $p$ use the preceding mesh interval in (5) and monotonicity of $L$. The additive constant costs $O(S^2)$. For necessity use the lower bound on intervals $[2p/m,2(p+1)/m]$ up to $S/64$.

For a concrete sufficient envelope, assume $0<\alpha<1$, $\alpha/(1-\alpha)>\max(0,\delta-1)$ and
$$
 \log(1+K(x))\le o(S)+S^{\delta(1-\alpha)+o(1)}x^\alpha,
 \qquad 0<x\le (m/d)(1+G_d)
$$
uniformly. For $t\ge3d/m$ larger $x$ contribute at most zero to $L(t)$ by (4) at $p=d$. Maximizing the remaining scalar power gives $L(t)\le o(S)+O_\alpha(S^{\delta+o(1)}t^{-\alpha/(1-\alpha)})$. Integrate, charging the initial interval at $G_d$. This proves (5), without a required lower bound on any individual positive eigenenergy. A test only on a very low band is insufficient for this argument. Discarding levels above $x$ by the initial period alone costs $\exp(G_d-2(p-d)x/m)$ before taking the log.

**Controls.** In the following auxiliary spectra use all weights one unless specified. They test the prices outside Wilson theory.

* Take $C=1$ and $S^3$ independent binary levels of physical energy one, with product transfer. Add $1+\lfloor\log S\rfloor$ independent neutral binary levels of energy $S^{-2}$. Then $G_d=S^{2+o(1)}$ and $G_p\le S^3 e^{-2p/m}+O(\log S)$, giving (5) and the heat part of (3) with $\delta=2$. The late log heat at period $s/2$ diverges. This separates the price from both the late margin of TL123 and the sublinear early test of AR60. A slow sign readable as a local observable in the selected law would violate MA63 (2) at growing distance. These auxiliary spectra do **not** demonstrate that every such sign disappears on a torus.
* A spatially constant centered sign times a stationary unit Ornstein–Uhlenbeck variable of rate one can have decaying time correlation and perfect spatial prediction. For the mark at a given time its spatial reflected return is one, so it violates the spatial bound used in (2). For a bounded version use the sign of the Gaussian. A visible stationary rare binary mode of energy $S^{-2}$ also violates the time bound, even for an arbitrarily small fixed mass, by normalizing the indicator. Deleting a collapsed component solely because its early log heat is bounded is unjustified.
* For the massive Gaussian gas of [TL122](lifts122.md) at mass $1/C$, taking all weights one, $G_d=S^{2+o(1)}$ and $G_{2d}\le S^{1+o(1)}$. More directly $G_p\le C_1 S^3 e^{-2p/(Cm)}$ for $p\ge d$ by the shell sum there. Thus the weighted test passes. The zero-deleted massless gas fails the early power since $\gtrsim(S/\log S)^3$ modes have exponent bounded above. If a whole independent gas is unobserved, (1) instead charges zero for its nonconstant tensor factors. No massless visible sector is removed by this bookkeeping.

[Finite diagnostic](lifts124.py) uses exact rational path probabilities and floating log comparisons. Two independent interleaved binary chains give a stationary extension with memory, compared with a different biased Markov reference. The conditional information in the positive-width slab after the first row is strictly positive for one of the cases, so one cannot simply assert conditional independence there. The script tests the column expansion by direct summation, visible and hidden rare events, and the price examples. It estimates no Wilson integral.

## 5. Sources and decision

Reused [the reading record](reading-alpoge.md). In Levent Alpöge's [November outline](https://alpo.ge/remark.pdf) pp. 1, 3–4 items 8–10, 12, 14–16 the lift length gives multiplicity while normalization, a common Bessel period and averaging require separate arguments. In the [unofficial November source mirror](https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src), Formalism/ThetaLiftIndependence/Statement.lean 10–45 includes the middle weights and product of denominators. Under Development/AbelianVarietyTheory/Proofs, DecoratedLatticeProofs/IteratedThetaUnfoldingOfWeilDatumDescent.lean 15–16 invokes double unfolding and rank-zero Fubini, TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–41 uses two successive moves and the even top, and DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 90–149 keeps both factors, decay and a common finite support before interchanging sums.

Separately consulted the December Alpöge–Anonymous–Claude [original distribution listing](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). In the [unofficial December mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P), M40988 12–28 and M29208 18–58 specify integrated comparisons and shares. M56340 291–328 weights singleton inequalities, M62381 21–57 uses strict slack and rounding, M98999 56–109 separates displacement and tail, M13249 24–37 joins inputs. Selected file reads only, no archive comparison or Lean replay. Here the substantive common object is the projection of each normalized eigenfunction on one actual past before summing over periods. No arithmetic hypothesis contributes to a Wilson estimate.

Main code and open-PR searches for Wilson entropy period, mutual information rare, and entropy volume density, and general searches on Wilson replica periods and Markov bridge information supplied no further estimate used here. Compare PE55 §2 for equal-width records and [GA30](activation30.md) for growing products. Prioritize an upper on (5) together with the early price and the pressure on the same MP112 phase calibration. If only a small subset of levels is visible, bound their projected weights before using neutral heat. Failure of the PE55 extension or the MA63 infrared inputs would invalidate this phase argument. The upper bounds, a general unbounded completion at polynomial auxiliary side, and interacting identification remain open.
