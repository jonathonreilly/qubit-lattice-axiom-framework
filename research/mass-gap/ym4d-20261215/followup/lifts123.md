# TL123. Multiscale replication on one Wilson four-cube

21 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working argument, same lineage. No independent check, empirical input or framework axiom. The heat and matching bounds remain open.

## 1. A finite inequality

Use [TL122](lifts122.md) on ordinary isotropic pure four-dimensional Wilson SU(2), probability Haar, plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$, spacing $1/m$, dyadic $m$, periodic side $s=m^{12}$, $S=s/m$. Use the full transfer $R$ including both magnetic halves and all time links divided by its own Perron value. Set $Z_j=\operatorname{Tr}R^j$, $Z_j^0=\operatorname{Tr}P_0R^j$ for the flat-center average $P_0$. Use
$$
 B_j=\min(2 I_j,4\log Z_{2j})\le4(\log8+\log Z_{2j}^0)
$$
where $I_j$ is the mutual information in nats of two complete rows at lag $j$ on the ordinary four-cube. By [TC114 (7)](tensor114.md) and [MC113 (3)](match113.md), $B_j$ bounds the dependence of any two complete slabs separated by gaps at least $j$ on both sides, including readings with separate private coins. Only the full ordinary law is sampled.

Take axes $i,x,y,z$ with time $i$. For a real local gauge-invariant $|F|\le1$ in a fixed physical box take $X=(F-\tau_{q e_z}F)/2$ with fixed dyadic stride $q/m$ enclosing $F$. Fix a ladder of integers
$$
 p_0<p_1<\cdots<p_k=s/64,\qquad H_p=\lfloor s/(64p)\rfloor,\quad
 M=H_{p_0},\quad N=H_v,\qquad
 D=\sum_{j<k}\frac{B_{p_j}}{H_{p_{j+1}}^2}.
$$
Take $2\le d,v,p_0\le s/128$ larger than all widths of $X$. Use the short array of $n=M^2N$ positions at pitches $4p_0,4p_0,4v$ in $x,y,z$ respectively. In the common time slab of width $h$ let $N_E(W)^2$ be the zero-gap reflected sum restricted to inner energies at most $E$. With $K_W$ its marked kernel as in MC113 (5), the unrestricted gap-$d$ sum is
$$
 c_d(W)=Z_s^{-1}\sum_{a,b}|(K_W)_{ba}|^2 r_b^d r_a^{s-2h-d},
 \qquad E_b=-m\log r_b.
$$
Here $r_b$ are the eigenvalues of $R$, and a zero eigenvalue has infinite energy. In particular $c_d(W)\ge e^{-dE/m} N_E(W)^2$. We claim
$$
 \boxed{N_E(X)\le\sqrt{A+4D/N}
       +\left(2e^{2dE/m} B_d/(M^2N)\right)^{1/4}},\qquad
 A\le q^2\left((2v)^{-2}+(s-2h_z-2v)^{-2}\right).             \tag{1}
$$
Here $h_z$ encloses $X$ in $z$. The final count $M^2N$ pays **no loss of positions** for any of the longer pitches.

## 2. Change two pitches through a third axis

A record at one transverse location is a $z$ line of $N$ signs with means given by the translated $X$, using conditionally independent coins given the field. For any set of distinct transverse axes from $i,x,y$, give each axis $a$ a pitch $4u_a$ and $H_{u_a}$ positions starting at zero. Write $h(\mathcal A)$ for Shannon entropy of the resulting array divided by the number of lines $n_{\mathcal A}=\prod_a H_{u_a}$. The empty set gives the entropy of one line. The letter $h$ with an argument always denotes entropy. The orientation of the mark stays fixed.

Adding a previously unused axis $b$ with pitch $4p$ gives
$$
 0\le h(\mathcal A)-h(\mathcal A,b_p)
 \le \frac{H_p-1}{H_p}\frac{B_p}{n_{\mathcal A}}.              \tag{2}
$$
Multiply by $H_p n_{\mathcal A}$. The difference becomes the sum of the mutual informations of each copy with all its predecessors by the entropy chain and translation invariance. Both gaps are sufficient, since every span is less than $s/8$ including mark widths. No conditioning on the other copies is added to the slab inequality.

For an old pair $a_p,b_p$, the free axis $c$, and a larger $u$, compare with $a_u,c_u$. Insert $b_p$ into $a_u,c_u$, drop $a_u$, insert $a_p$, then drop $c_u$. By (2),
$$
 h(a_u,c_u)-h(a_p,b_p)
 \le \frac{B_p}{H_u^2}+\frac{B_p}{H_p H_u}
 \le 2\frac{B_p}{H_u^2}.                                      \tag{3}
$$
In the first insertion there are $H_u^2$ distinct lines per copy. In the second there are $H_pH_u$. Dropping an axis can only increase the normalized entropy. There is never more than one pitch in the same direction at a time. All low-dimensional laws are genuine marginals with the same origin and coins. Start with $x,y$, reuse the freed axis at each step and finish at two singleton axes. Thus the relative entropy to the product of the short array's line marginals is
$$
 M^2[h(\varnothing)-h(x_{p_0},y_{p_0})]\le 2M^2D.               \tag{4}
$$
The intermediate copies along time occur only in this entropy comparison. None enter the time support of a vector in (1).

For clarity, let $L_b$ be the signs of the short array ordered with $z$ last, $p_b^*$ the predictor given the entire earlier list, and $l_b$ the predictor given only its earlier line. Then $\sum_b E(p_b^*-l_b)^2\le4M^2D$ by (4), the binary entropy chain and Pinsker. Reflection at a plane $v$ before the current mark in $z$ gives $E l_b^2=E X_b l_b\le\sqrt{A E l_b^2}$ with $A=c_{2v}^{(z)}(X)$ bounded by [EP113 (3)](endpoint113.md). Put $P_b=E[p_b^*\mid\text{field}]$, $W_b=X_b-P_b$. Conditional projection and Jensen give $E W_b^2\le1$, $n^{-1}\sum_b E P_b^2\le A+4D/N$. With $Y$ the opposite real array across time gap $d$, each reflected $W_b'$ is a function of $Y$. Condition on $Y,L_{<b}$ and use binary Pinsker and Cauchy to obtain
$$
 \sum_b c_d(W_b)=\sum_b E[(L_b-p_b^*)W_b']
       \le\sqrt{2n I(L;Y)}\le\sqrt{2n B_d}.
$$
Apply the direct sum triangle inequality with normalized counting to $X_b=W_b+P_b$, using $N_E(P_b)^2\le E P_b^2$ and translation invariance. This proves (1) with the original denominator and every outer level.

## 3. Consequence at the physical scale

Use [NZ119 §§2–5](neutral119.md) with its stated symmetry, diagonal, pressure and bounded buffered matching inputs. Keep $Z^0_{s/4}\to1$ for those comparisons. On the **same sequence** suppose
$$
 2d/m\sim C\log S,\quad B_d\le S^{\delta+o(1)},\quad 0\le\delta<3,
 \quad p_0/m=S^{o(1)}\to\infty,\quad D=o(S).                  \tag{5}
$$
The choice $p_0=d$ is allowed if it satisfies the ladder condition. Take $v=\lceil m\min(\log S,\sqrt{S/(1+D)})\rceil$. Then $D/N\to0$, $A\to0$ and $M^2N=S^{3+o(1)}$. Equation (1) excludes all differenced inner weight through each $0\le E<g=(3-\delta)/C$. In particular the ground outer contribution gives the stationary cylinder bound since $Z_s\le8 Z^0_s$. Outside $|p_z|\le\eta$ divide off the difference multiplier of modulus at least $\sin(\eta/2)$, where $p_z$ is the stride angle. For a centered mark use raw contraction and the vanishing strip of NZ119 §4 inside, taking refinement before $\eta\downarrow0$. NZ119 §3 identifies fixed-window products in the volume-first laws. With their common Gram limit and positive buffer, spectral approximation in the bounded time contraction and density give simple vacuum and
$$
 \frac{\|e^{-(w+t)H}u\|}{\|e^{-wH}u\|}\le e^{-gt}
 \quad(t>0,\ w\ge0)
$$
on every nonzero centered survivor of the indicated completion. Any positive limiting overlap below $g$, however small, contradicts the vanishing projection. This does not cover a disappearing vector renormalized after cutoff-dependent waits. Motion, the heat bounds, interacting identification and totality in a larger theory remain open.

* With $p_0=d$, $U=\max(d,T)$ and final singleton pitch, $D\le B_d/H_U^2+B_U$ (omit a redundant rung). If $T=mS^{a+o(1)}$, $0\le a<1$ and $\limsup Z_T^0<2$, the late comparison follows by powering and $B_U=O(1)$. Thus $\delta<3-2a$ gives the full $(3-\delta)/C$ even in TL122's last two ranges. At the exponent boundary use the actual little-oh in (5).
* Doubling the pitch, clipping the last step to $s/64$, suffices if $\sum_{j<k}(p_j/s)^2 B_{p_j}=o(S)$. For example $B_p\lesssim1+S^\delta(d/p)^\gamma$ at these lags suffices for $\gamma>\max(0,\delta-1)$ by a geometric sum. The late comparison remains separate. This option allows many intermediate costs before any one of them is sublinear.
* For raw second norm at most one and amplitude $J_m\ge1$, the finite estimate applies with $D,B_d$ multiplied by $J_m^2$ and the same $A$ using signs of means $X_b/J_m$ and residuals $X_b-J_mP_b$. Relative comparison of rare marks with volume-first stationary laws does not follow.

**Optimal cost within (3).** For $p_0=d$ define a single weighted sum
$$
 Q=s^{-2}\left(d^2 B_d+\sum_{p=d}^{s/64-1}p B_p\right).
$$
Then
$$
           2048 Q\le\inf_{\rm ladders}D\le D_{\rm doubling}
                     \le 262144 Q.                               \tag{6}
$$
Indeed $B_p$ decreases by TC114 (7) and trace monotonicity. Each interval $[p_j,p_{j+1})$ contributes at most $p_{j+1}^2 B_{p_j}$ before division by $s^2$, and the first interval's upper also covers the extra $d^2B_d$. Use $H_u\le s/(64u)$. Conversely $H_u\ge s/(128u)$ and $p_{j+1}\le2p_j$ on doubling. Each $p_j^2 B_{p_j}$ after the first is at most four times the preceding interval sum, since $p_j=2p_{j-1}$ for $j<k$. This proves (6) without optimizing an unknown sequence of pitches. Under the early power in (5) only
$$
               \sum_{p=d}^{s/64-1} p B_p=o(m^2 S^3)
$$
remains for this part. It is enough to replace $B_p$ by $\log Z^0_{2p}$ in this last little-oh, since the added constant costs $O(s^2)$. Equation (6) is a limit on the particular upper bound $D$, with no converse for the Wilson gap. Compare [CR62 §1](critic62.md), which uses the exterior of a box in a volume-first law and can take the auxiliary size unbounded at fixed coupling.

## 4. Costs and adverse controls

The auxiliary arrays in (2) cost at most $N M^3$ coin readings per array on one field for the ladders of (5), at most $4k+1$ arrays using even separate coins. They give no iid sample count. If all $H$ copies of a fair bit are equal, the loss in (2) at one line is $(1-1/H)\log2$, despite the single marginal having full entropy. The final predictor is still on just $n=M^2N$ signs. As in TL122, a uniform-index read of the mean residual return uses one field and independent rejection samples conditional on the two private prefixes. Subtract the two accepted index readings from their respective original values and multiply the differences. Given the original field the two subtracted readings average independently to the coin-averaged predictors. For each side the expected number of full proposals at index $b$ is the number of positive prefixes, at most $2^{b-1}$. Thus at most $1+2(2^n-1)/n$ full draws in expectation suffice per read. Its modulus is at most four for unit-bounded marks, so $16/(\eta\epsilon^2)$ independent reads rounded up suffice for additive error $\epsilon$ and failure probability $\eta$ by Chebyshev. Full-field Haar rejection costs at most $e^{12\beta s^4}$ proposals in expectation per exact draw under exact real arithmetic. These costs do not estimate the entropy supremum or prove the hypotheses.

Here is a strict separation of price tests on positive transfers outside Wilson theory. Take independent symmetric two-state chains of physical rates $2^{-l}$, with $\lfloor S^2 2^{-3l/2}\rfloor$ copies at each $0\le l\le\lfloor(3/4)\log_2 S\rfloor$. The one-step eigenvalues are $1,e^{-2^{-l}/m}$ and all charges are trivial. With $u=p/m\ge1$ the log heat at $2p$ is at most $C_1 S^2 u^{-3/2}$ by summing $2^{-3l/2}e^{-2u2^{-l}}$ on either side of $\log_2 u$. At $s/4$ the log heat tends to zero by exponential decay even at the smallest rate. For $1\le u\le S^{3/4}$ the single level $l=\lfloor\log_2 u\rfloor$ gives a matching lower for $B_p$. Its circle correlation is $(r^p+r^{s-p})/(1+r^s)\ge e^{-2}$, so each copy contributes at least $e^{-4}/2$ in information by Pinsker and a positive constant to log heat. At $d/m\sim(C/2)\log S$, the doubling test passes with $\delta=2,\gamma=3/2$. A single intermediate $U$ cannot have both $B_d/H_U^2=o(S)$ and $B_U=o(S)$, since the first forces $U/m\le S^{1/2+o(1)}$. The smallest sign still survives every fixed wait without limiting loss. This example has no four-axis reflection and replication geometry as required here.

As further controls, the massive gas of TL122 at mass $1/C$ passes with $\delta=2$ and $T=\lceil m\log^2 S\rceil$, whereas its zero-deleted massless gas fails the early power by the modes $0<|k|\le S/\log S$. A separate reversible two-state reset of stationary mass $p$ on one state and rate $S^{-2}$ adds at most $\log2$ to early log heat and forces $Z^0_{s/4}\ge1+e^{-1/(4S)}$ if neutral. The centered indicator has squared overlap $p(1-p)$ with the unit eigenfunction. Any fixed $0<p<1$ exposes this mode. As $p\to0$ the overlap of every unit-bounded reading with this eigenfunction is at most $2\sqrt{p(1-p)}$ by conditioning on the sign, though the normalized eigenfunction still loses no limiting norm at fixed delay. The trace test is sufficient and may reject sectors invisible to bounded local limits.

[Finite diagnostics](lifts123.py) test the entropy order, repeated bits, conditioning and the price controls. No Wilson numerical estimate.

## 5. Reading and decision

Reused [the source record](reading-alpoge.md) and TL122. Read Levent Alpöge's [November outline](https://alpo.ge/remark.pdf) pp. 1, 3–4, especially items 8–10, 12, 14–16. It separates multiplicity, the norm and divisibility cost of each lift, and the common Bessel period. In the [unofficial November mirror](https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src) see Formalism/ThetaLiftIndependence/Statement.lean 10–74 for the middle weights and product of denominators. Under Development/AbelianVarietyTheory/Proofs, DecoratedLatticeProofs/IteratedThetaUnfoldingOfWeilDatumDescent.lean 15–16 uses a double step and rank-zero Fubini. TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–41 uses two moves and an even top. DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 81–149 keeps the two factors, decay hypotheses and a common finite support through the interchange.

Separately read the [December Alpöge–Anonymous–Claude source listing](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). In the [unofficial December mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P), M40988 8–34 and M29208 15–61 define the integral and shares. M71675 81–109 specifies joint auxiliary data, M56340 291–328 bounds each singleton before weighting, M62381 21–56 uses strict exponent slack and ceiling, M98999 55–112 pays separately for the tail and displacement. M13249 24–37 and M80051 10–12 identify parts of the assembly. No archive comparison, Lean replay or arithmetic theorem enters (1). Here each change of pitch has its own paid information term. The common measure is the ordinary four-cube, and the final period and mark remain unchanged. [GA30](activation30.md) instead pays for growing products and collisions.

Main code and open-PR searches for Wilson total correlation planes, Wilson entropy replicas time, Wilson separated array and a general search on Wilson slab information and reflection positivity yielded no estimate used here. Test the dyadic weighted sum first on actual calibrated rows, keeping the late neutral trace and the moving witness on the same sequence. Reopen on failure of either marginal comparison in (3), the angular strip, or the use of a common law across the ladder.
