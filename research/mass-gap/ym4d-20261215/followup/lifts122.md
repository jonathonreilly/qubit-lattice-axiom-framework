# TL122. Three lag choices on the ordinary Wilson four-cube

21 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same-lineage working argument. No empirical input or independent assessment. Compare [GA30](activation30.md), [MC113 §§2–3](match113.md), [EP113 (2)–(4)](endpoint113.md), [TC114 (7)](tensor114.md), [NZ119 §§2–5](neutral119.md) and [NC120](match120.md). The useful change to EP113 is to charge each spatial split at its own lag while reflecting the final array at a shorter lag, all in one law. No constraint from a lift of a zeta function is assumed.

## A bound with different prices for planes and lines

Use ordinary isotropic pure four-dimensional Wilson SU(2), probability Haar, action $\beta(1-\operatorname{ReTr}U_p/2)$ per face. Take dyadic $m$, spacing $1/m$, $s=m^{12}$, $S=s/m$, with full transfer $R$ integrating temporal links, both magnetic halves, divided by its own Perron value. Write $Z_j=\operatorname{Tr}R^j$, $G_j=\log Z_j$, $Z_j^0=\operatorname{Tr}(P_0R^j)$ for the spatial flat-center projection, and $I_j=I(X_0;X_j)$ in nats between complete rows of the **ordinary** four-cube $P$ of side $s$. For $2\le j\le s/4$ put
$$
 B_j=\min\{2I_j,4G_{2j}\}.
$$
TC114 (7), MC113 (3) give $I(A;D)\le B_j$ for two complete slabs with both gaps at least $j$, including their separately randomized readings. In particular $B_j\le4(\log 8+\log Z^0_{2j})$ by the nonnegative closing twists. A neutral trace used in this inequality does not change the sampling law.

Take a real bounded local gauge-invariant mark $F$ normalized by $|F|\le1$, fixed physical widths, and $X=(F-\tau_{q e_z}F)/2$ at fixed dyadic stride $q=wm$ enclosing $F$. Choose orthogonal axes $i,x,y,z$ with $i$ for time. Lay out $M_x M_y M_z=n$ translates in one time slab of width $h=O(m)$, pitch $4t_x,4t_y,4v$ respectively, $M_k=\lfloor s/(64t_k)\rfloor$ with $t_z=v$. Take each pitch parameter and time gap $d$ in $[2,s/128]$ larger than every support width of $X$. Write $N_E(W)$ for the square root of the zero-gap reflected sum in MC113 (5) on this common time slab restricted to inner energies $E_b=-m\log r_b\le E$. Then
$$
 N_E(X)\le
 \left[A+\frac{2B_{t_x}}{M_y M_z}+\frac{2B_{t_y}}{M_z}\right]^{1/2}
 +\left(\frac{2e^{2dE/m} B_d}{n}\right)^{1/4},
 \qquad
 A\le q^2\{(2v)^{-2}+(s-2h_z-2v)^{-2}\}.                    \tag{1}
$$
Here $h_z$ is the width in $z$ including the difference. EP113 (3) gives the displayed bound for the return $A$ across the plane $v$ before $X$ in direction $z$.

Indeed, conditional on the one field, sample independent signs $L_b$ of means $X_b$ in lexicographic order $x,y,z$. Use $p_b=E[L_b\mid L_{<b}]$ and $l_b$ with only the earlier signs of that same $z$ line. Entropy against the product of line marginals is at most $M_x B_{t_x}+M_xM_y B_{t_y}$. First compare planes to their predecessors across $t_x$, then lines to preceding lines in each separate plane marginal across $t_y$. The entire grid spans less than $s/8$, leaving both required gaps. Binary Pinsker and the entropy chain bound $\sum E(p_b-l_b)^2$ by twice this price. The two prediction increments are orthogonal. Averaging the line coins at fixed field and reflecting at $v$ gives $E l_b^2=E X_b l_b\le\sqrt{A E l_b^2}$.

Put $P_b=E[p_b\mid\text{field}]$, $D_b=X_b-P_b$. Jensen and conditional projection give $E D_b^2\le E(X_b-p_b)^2\le1$. Record the real reflected array $Y$ across time gap $d$, which gives every reflected $D_b'$ by the same deterministic coin averages. Then
$$
 \sum_b c_d(D_b)=\sum_b E[(L_b-p_b)D_b']
 \le\sqrt{2n I(L;Y)}\le\sqrt{2nB_d}.
$$
Condition on $Y,L_{<b}$ and apply Cauchy and binary Pinsker in the chain for $I(L;Y)$. Only the source side uses signs. Since $c_d(W)\ge e^{-dE/m}N_E(W)^2$ termwise, the direct sum triangle inequality over positions with normalized counting, $N_E(P_b)^2\le E p_b^2$ and translation invariance prove (1). The positive outer powers at zero gap are $r_a^{s-2h}/Z_s$. At gap $d$ they are $r_a^{s-2h-d}/Z_s$. None are replaced by a new partition.

## Application including zero

Suppose $2d/m\sim C\log S$, $B_d\le S^{\delta+o(1)}$, and $Z^0_{s/4}\to1$ on one coupling sequence. Put $v=d$. For $t_x,t_y$ of sizes $m S^{a_x+o(1)},m S^{a_y+o(1)}$ with both $a_k\in[0,1)$ and $t_k\ge d$, assume
$$
 B_{t_x}=o(M_yM_z),\quad B_{t_y}=o(M_z),\qquad
 \delta<3-a_x-a_y.
$$
Then (1) vanishes for every $E<(3-a_x-a_y-\delta)/C=g$. A sufficient concrete choice in addition to the early price is $\limsup Z_T^0<2$ at $T=m S^{a+o(1)}$, $0\le a<1$. This implies $Z^0_{s/4}-1\le (Z_T^0-1)^{s/(4T)}\to0$. Write $T'=\max(d,T)$, rounding to integers. The best applicable row below can be used.

| Condition | $t_x$ | $t_y$ | $Cg$ |
|---|---|---|---|
| $\delta<1$ | $d$ | $d$ | $3-\delta$ |
| $\delta<2-a$ | $d$ | $T'$ | $3-a-\delta$ |
| $\delta<3-2a$ | $T'$ | $T'$ | $3-2a-\delta$ |

The charge $B_{T'}=O(1)$ pays once per plane or line. Even the last line only needs $B_{T'}=o(S/\log S)$ along with separate late matching. A first-level lower of order $S^{-a}$ alone does not imply this price. The table concerns bounded readings.

Use NZ119 §§2–5 on its stated symmetry, comparison, pressure and completion hypotheses. Only its late trace input is needed for those comparisons and for the raw momentum strips. Indeed $s(1-r_*)\to\infty$ follows from $Z^0_{s/4}\to1$ and $Z_{s/4}\le8Z^0_{s/4}$ controls the remainder in (3) there. The matching and strip arguments there precede their use of the early input. In time direction $i$, the ground outer term in (1) bounds the corresponding stationary squared projection of $X$ divided by $Z_s$, which is bounded above. Outside a fixed strip $|p_z|\le\eta$ divide off the difference multiplier, whose modulus there is at least $\sin(\eta/2)$. Inside use contraction by raw norm and the vanishing strip of NZ119 §4 for centered $F$ on the stationary law. Take refinement first and then $\eta\downarrow0$. This excludes inner weight through every $0\le E<g$, including the origin. Take stationary volume limits at fixed cutoff, then a common fixed-window Gram limit in refinement. NZ119 §3 identifies these bounded local products with the stationary cylinder ones. The fixed positive time buffer gives strong continuity. Approximate continuous functions of $e^{-H}$ by polynomials and pass to the closed centered span. This gives simple vacuum on the stated completion, and for every nonzero centered survivor after any wait $w'\ge0$ in that limit,
$$
 \|e^{-(w'+t)H}u\|/\|e^{-w'H}u\|\le e^{-gt}\qquad(t>0).
$$
There is no estimate for a sequence renormalized after diverging cutoff-dependent waits. Nontriviality, the Wilson prices and an interacting total completion remain open.

## Draws, power and controls

One can estimate the **sum divided by $n$** of $c_d(D_b)$ directly, without assuming access to the posterior kernels. Draw one full $P$ field and take a uniform site number $k=1,\ldots,n$ in the fixed order. On each side draw its private $(k-1)$-sign prefix. For each prefix independently propose fresh ordinary fields with fresh prefix signs until an identical prefix occurs. Return the corresponding proposed real $X_k$ or reflected $X_k'$ as predictor. Given the initial field, each predictor has mean $P_k$ or $P_k'$. Subtract from the two actual readings and multiply. Independent coins and proposals across the two sides are essential, as the two conditional means must be multiplied. The read has modulus at most four. At a prefix of probability $p>0$ the expected inner proposal count is $1/p$. Averaging gives at most $2^{k-1}$ per side, hence at most $1+2(2^n-1)/n$ exact full-field draws per independent read. Under exact Haar and real arithmetic, direct rejection of a full field costs in expectation at most $e^{12\beta s^4}$ proposals, each using $4s^4$ Haar links and $6s^4$ faces, since $0\le\sum_p\beta(1-\operatorname{ReTr}U_p/2)\le12\beta s^4$. Add at most $O(n)$ private coin tosses and mark evaluations per accepted proposal. With $k_0$ independent reads the variance of their average is at most $16/k_0$. Additive error $\epsilon$ with failure probability at most $\eta$ costs $k_0\ge16/(\eta\epsilon^2)$ by Chebyshev. This prices one fixed mark, not the inputs $B_j$ or a supremum over observables. The grid points in (1) are never treated as independent paths.

For a control outside Wilson theory, take independent Gaussian oscillator coordinates indexed by spatial momenta $2\pi k/S$, $k\in\mathbb Z^3$, energies $E_k=\sqrt{h^2+|2\pi k/S|^2}$, omit zero for $h=0$, and use each real mode once. For a finite mode truncation take the stationary unit Gaussian Markov step of correlation $r_k=e^{-E_k/m}$. Gaussian integration of the Hermite generating function gives eigenvalues $r_k^l$ for $l\ge0$. The ordinary periodic Gaussian covariance at separation $j$ is proportional to $r_k^j+r_k^{s-j}$ by summing the geometric images of the stationary covariance (equivalently invert the circulant quadratic form). Thus
$$
 G_{2d}=-\sum_k\log(1-r_k^{2d}),\qquad
 I_d=-\tfrac12\sum_k\log\left[1-
 \left(\frac{r_k^d+r_k^{s-d}}{1+r_k^s}\right)^2\right].
$$
The formulas pass by summing positive terms. At $h=1/C$ both are $S^{2+o(1)}$ and $Z_{\lceil m\log^2 S\rceil}\to1$. For the upper use $E_k\ge h+c_h\min(|k/S|^2,|k/S|)$ and sum by shells, for the lower take $|k|\le S/\sqrt{\log S}$. The test permits this volume exponent, attaining $g=1/C$ with $a=0$, while the earlier $o(S)$ price fails. At $h=0$ both prices are at least $c(S/\log S)^3$ by retaining $0<|k|\le S/\log S$. The additional neutral symmetric two-state sign of rate $S^{-2}$ adds at most $\log2$ to either early price, but makes $Z_{s/4}^0\ge1+e^{-1/(4S)}$. Even after tensoring with the massive case a centered sign survives every fixed delay without limiting loss. These are controls of the estimates, not four-dimensional Wilson counterexamples.

[Finite self-check](lifts122.py) uses rational predictor identities, floating-point entropy bounds and gapped and hidden sign controls. It does not test a Wilson integral.

## Primary texts and comparison

Read Levent Alpöge's [November outline](https://alpo.ge/remark.pdf) p. 1 and p. 4 items 8–10, 12, 14–16. It separates the length of a theta-lift chain for multiplicity, the norm and divisibility costs, a common Bessel period by seesaw and averaging across characters. The text is an outline. In the [unofficial November mirror](https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src), Formalism/ThetaLiftIndependence/Statement.lean lines 10–45, 59–74 retain the middle weight in composition and the product of denominators under the subring and integrality hypotheses. Formalism/SharpRestriction/Divisibility/IsotypicCorollary.lean 21–33 includes the small-level rank in the input. In Development/AbelianVarietyTheory/Proofs, DecoratedLatticeProofs/IteratedThetaUnfoldingOfWeilDatumDescent.lean 15–16 uses double unfolding and rank-zero Fubini. TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–41 needs both rung moves and the even top. DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 90–149 keeps both scalar factors, proves decay and uses a common finite support before interchanging sums.

Separately read the [December source listing](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) for Alpöge–Anonymous–Claude and [Andrew Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), especially its stated ERH target. In the [unofficial December mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src), Statements/ExtendedRiemannHypothesis and ExtendedRiemannHypothesisProvedB give the number-field formulation and identify the target with P/M80051 w012975. Under P, M40988 12–28, M29208 18–39 and 50–58 define the integrated weight, nonnegative shares and two comparison scales. M56340 291–328 proves a singleton inequality before multiplication by those shares. M71675 81–109 records a joint auxiliary construction among the hypotheses for M62381 21–49, which spends strict exponent slack and rounds up the square root. M98999 58–109 pays for truncation and displacement separately. M13249 24–37, M58923 and M87040 give the conditional passage to right-half-plane nonvanishing. These are selected readings without archive comparison or Lean replay.

Here the common measure is exactly $P$. The two spatial comparisons are priced separately before the normalized direct sum. No independent sampling benefit, arithmetic rank gain or divisibility cancellation is postulated. GA30 and FA112 use products at many locations. EP113 already changes the last pitch while charging both other directions at the early price. TC114 changes the price to ordinary row information. NC120 uses words in separated slabs and controls much larger amplitudes on its domain. Equation (1) instead pays a separate price per axis while keeping the final short temporal gap. Default-branch code and open-PR searches for Wilson unequal pitches, Wilson separated planes and anisotropic predictor returned no matches. A general search on Wilson reflection positivity, separated slabs and mutual information supplied no estimate used here. No priority claim.
