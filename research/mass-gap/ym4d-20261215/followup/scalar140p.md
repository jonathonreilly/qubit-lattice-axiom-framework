# PS140. One Wilson cube through the ordinary pressure

21 December 2026 UTC. Working implication on [P9.3](plateau9.md), [SC138 §1](single138.md), [PC140 §§1–2](period140p.md), [G4 (1)](four138.md) and [EC140](envelope140.md). Pure isotropic Wilson SU(2) in four dimensions, probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$ at fixed $0<\beta<\infty$, both spatial half weights, all time links and gauge projection. Divide each periodic rectangle's transfer by its own ordinary Perron root to form $R_B$. Use $P_0$ averaging the eight spatial flat signs and $\theta(t;B)=\operatorname{Tr}P_0R_B^t-1$.

For even $n$ and integer $4\le M\le n/640$ a sufficient condition is
$$
                          \theta(M;n^3)\le 1/4 .                         \tag{1}
$$
It implies $\theta(2n;B)<4^{-9}/2$ for **every** integer rectangle with sides in $[n,12n]$. Thus [EC140 (1)](envelope140.md) applies at side $2n$. This uses the temporal powers of a single row of rectangles to control the bulk correction first. No additional spatial shapes need to be tested. At minimum aspect the sufficient spatial side in SC138 was more than 200 times larger. The subsequent time and rate change. The physical input (1) remains open.

## 1. A pressure estimate with two fixed spectators

For spatial lengths $a,b,c$ let $p(a,b,c)$ be the ordinary log top per spatial site. This is the ordinary periodic pressure per spacetime site with the time length sent to infinity first. It is symmetric and nonincreasing in each argument. Write $\infty$ in any slot for its limit and $p_*=p(\infty,\infty,\infty)$. Indeed [P9](plateau9.md) gives
$$
 D(a;b,c):=p(a,b,c)-p(\infty,b,c)
           =\frac{\kappa(a;b,c)}{abc}\ge0,\qquad
                  aD(a;b,c)\text{ nonincreasing in }a.
$$
Here $\kappa$ is the ordinary log top after its linear asymptote is removed, with spectators now displayed. This also proves monotonicity of $p$ at finite lengths. The limits commute by taking infima, with a lower bound from the bounded action. The inequalities extend to infinite spectators by taking limits in $D$, without multiplying by an infinite length. See also [TP65 §1](pressure65.md) for the bulk convention.

Take $4\le s<n$, $r=s/n$, $K=n\kappa(s;n,n)$ and $\delta_n=p(n,n,n)-p_*$. Then
$$
       0\le n^4\delta_n\le [1+(1-r)^{-1}+(1-r)^{-2}] K .              \tag{2}
$$
Indeed, with $c=n$ or $\infty$,
$$
 \begin{aligned}
 D(s;\infty,c)
 &\le p(s,n,c)-p(\infty,\infty,c)\\
 &=D(s;n,c)+D(n;\infty,c)\\
 &\le D(s;n,c)+rD(s;\infty,c).
 \end{aligned}
$$
So sending each spectator to infinity costs a factor at most $(1-r)^{-1}$ in $D(s;\cdot,\cdot)$. Telescope $\delta_n$ as the sum of $D(n;n,n),D(n;\infty,n),D(n;\infty,\infty)$. Bound each by $r$ times its value at $s$ in the first slot. Now $n^4 rD(s;n,n)=K$, proving (2). Monotonicity of the *difference* in the spectator variables is never assumed.

## 2. Returning to the normalized neutral trace

Let $W_0(t;B)$ denote the raw time partition averaged over the eight electric twists and $g(t;B)=\log(1+\theta(t;B))$. At any integer $t\ge n$ and rectangle $B$ with each side at least $n$,
$$
        g(t;B)\le g(t;n^3)+t |B|\delta_n .                            \tag{3}
$$
Indeed, in a step increasing a spatial length by $l$ with spectators $b,c$, [P9.3](plateau9.md) bounds the ratio of **raw** projected partitions by $\exp(l t b c\,p(t,b,c))$. The largest crossed exponent, with the bulk factor restored, is the ordinary log top on $(t,b,c)$. This step uses positivity of every surviving magnetic moment. Its pressure is at most $p(n,n,n)$ since all three arguments are at least $n$. Sum the log bound over three steps to get $t(|B|-n^3)p(n,n,n)$. In each box $\log W_0(t;B)=t|B|p(B)+g(t;B)$. Subtract the actual moving tops to get (3), using $p(B)\ge p_*$. There is no volume monotonicity assumption on $g$.

## 3. Paying for one row only

Fix the spectators $n,n$. With $x=y/n-1$, [SC138 (2)](single138.md) and (1) give
$$
  \theta(M;y)\le1.25\exp(1.61\cdot .078\cdot640/639)-1<.4176
                \qquad (0\le x\le.078).
$$
At $t=jM$ the short end $x=0$ costs at most $4^{-j}$ by powering. At the long end $x=b$ use $u$ in the table. Apply [PC140 (2)–(3)](period140p.md) with $b=\lfloor Bn\rfloor/n$, $d=\lfloor Dn\rfloor/n$, $W=j/640$ and the strict test at $A=a$. In both formulas replace $2Eh$ by $E(4^{-j}+u)$, retaining $h=u$ elsewhere. Indeed $U_0$ and $U_b$ each enter the curvature upper once. Only the long end enters the Cauchy lower and the final secant. All earlier points are covered by powering on the previous interval.

| $j$ | $B$ | $D$ | $L$ | $u$ | $a$ | Excess through $x=L$ |
|---|---|---|---|---|---|---|
|11|.078|.018|.615|.0000674|.56|.044|
|27|.615|.125|3|.00047|.256|.15|

The [rational calculation](scalar140p.py) includes the floor losses $1/n\le1/2560$, strict inequalities, and a failed lower with only the leading term. Thus at $27M$ the two ends $n,4n$ have excess at most $.15$, and at $270M$ at most $h=.15^{10}<10^{-7}$. Use the second estimate in [G4 (1)](four138.md) with $N=n$ and time $270M\le n/2$ to get
$$
       n\kappa(540M;n,n)\le (5/2) h .
$$
With $s=540M$, $r\le27/32$, (2) yields $n^4\delta_n<7\cdot10^{-7}$. At $t=n$ formula (3) gives $g(n;B)\le4^{-640}+12^3\cdot7\cdot10^{-7}$ throughout the claimed range. The square of the exponential minus one, meaning $(\exp(g(n;B))-1)^2$, is below $4^{-9}/2$. Powering on each fixed box proves the claim.

The only new dynamical input requested from the next step is still (1). Pressure transfer and all powering are deterministic. Each raw factor in any replica realization of a product uses an independent integration. Exact controls and the failed common-period attempt are discussed below.

## 4. Two shapes at nearly the four-box aspect

There is a shorter application of (2)–(3) independent of the two-secant calculation. For even $n$, integer $4\le M\le n/30$, assume only
$$
             \theta(M;n,n,n),\qquad\theta(M;n,n,4n)\ \le 1/4 .        \tag{4}
$$
Then $\theta(4n;B)<4^{-9}/2$ on every rectangle with sides in $[n,24n]$, hence EC140 at side $4n$. The largest tested volume is $4n^3$, compared with $64n^3$ at the same $n$ for G4. This also changes one of the two shapes in TW139a.

Indeed at $x=13M$ the two excesses are at most $4^{-13}<10^{-7}$. The second estimate of G4 (1) at $N=n$ gives $K\le(5/2)4^{-13}$ at $s=26M$. In (2) take $(1-r)^{-1}\le15/2$. Thus (3) gives
$$
  g(n;B)\le 4^{-30}+24^3(5/2)4^{-13}\,[1+15/2+(15/2)^2]<.034.
$$
Apply $(e^{.034}-1)^4<4^{-9}/2$. [Exact checks](scalar140p.py) show that simply replacing 30 by 29 in this budget fails. This does not rule out sharper estimates.

On [EC140 §3](envelope140.md)'s assumptions take $n/m\to D_*>0$ finite, $m$ dyadic, spacing $1/m$, and use precisely the [AP138](application138.md) first finite crossing and its motion and coupling inputs. Put $j=2$ under (1), $j=4$ under (4) and $\alpha=\log(4^9/7^6)$. Then EC140 gives a centered neutral eigenvalue bound $\exp(-\alpha/(jn))$ on spatial cubes of every side at least $2jn$, uniqueness of the translation-invariant Gibbs law at each passing coupling, and edge at least $\alpha/(jD_*)$ on the indicated common strictly buffered completion. First take space to infinity at fixed coupling, then common fixed-window limits. The operator norm bound acts on every normalized nonzero survivor of every prior wait. No finite charged-sector gap, identification with an interacting continuum theory, uniqueness across refinements or extension to an enlarged Hilbert space is established.

## 5. A common period, replica prices and controls

An attempted alternative was to continue the difference $z(t,y)^2-z(2t,y)$ in the crossed length $y$. In the time reading it is $e^{2t\kappa(y)}[2\theta(t;y)+\theta(t;y)^2-\theta(2t;y)]$. The square needs two independent copies with separate electric sign averages. The subtracted term uses one circle of double length. The crossed representation is signed, with weights $1/16$ for ordered pairs and $-1/4$ for single levels. Positivity of its second differences is unavailable from this description. For example the lists giving $z(t,y)=1$, $z(2t,y)=3/4+2^{-y}/4$ give a nonnegative difference with strictly negative second differences. This is only a failure of an inference from the two positive lists and ordering of their squares. It does not satisfy all Wilson lower bounds. [SP136 (4)–(7)](slope136.md) charges a polynomial cost to annihilate leading terms and uses additional tail inputs. Those inputs were unavailable here. Equations (2)–(3) instead keep exactly the volume cost after normalizing each box.

For either test one may use the two-pair comparison in [EC140 §4](envelope140.md) at $z=1/4$, with the corresponding requirements on periods and reconstruction error. On each tested shape the sufficient purity threshold is $17/25$. Use a fixed positive margin in the lower limit for finite reconstructions. For complete antipodes at even $M$, the entrywise root of the joint density is $B=(P_0R^{M/2})/\sqrt{1+\theta(M)}$, with the projection averaged separately on each arc. Thus the largest squared singular weight is $p=1/(1+\theta(M))$. For nonnegative weights summing to one the purity is at most $p$ if $p\le1/2$ and at most $p^2+(1-p)^2$ otherwise. The bounded swap score of [FD138 §2](lifts138.md) needs **two independent** record pairs at the same period and shape. With exact scores and $H$ shapes, $\lceil\log(2H/\eta)/(2u^2)\rceil$ independent trials per shape give additive error $u$ with total failure probability at most $\eta$ by Hoeffding and a union bound. This costs twice as many independent circles per shape. It does not supply a sampler or evaluations of the probability ratios. Naive rejection against probability Haar and independent uniform twists for one projected circle costs at most $e^{12\beta M|B|}$ proposals in expectation by the face bound. The same estimate applies separately to each independent copy. Further score integration costs are distinct.

For the symmetric two-state half-period transfer $J=rI+(1-r)vv^T$, $0<r<1$, $v=(1,N)/\sqrt{1+N^2}$, the rare letter has stationary mass $1/(1+N^2)$. The normalized vector proportional to $(N,-1)$ survives each normalized wait and loses the same fraction $1-r$ on the next half-period. The thermal excess is $r^2$ and the independent two-pair mean is $(1+r^4)/(1+r^2)^2$. This passes at $r=1/3$, meets the threshold at $1/2$ and fails as $r\to1$, even with arbitrarily large $N$. Reusing a single draw in both positions gives one. The [exact checks](scalar140p.py) enumerate both pairs from the squared kernel. For a zero-deleted gapless mode with neutral energy at most $4\pi/n$, the contribution at $M\le n/30$ is already at least $e^{-4\pi/30}>1/4$. Conversely a fixed massive mode passes at sufficiently long physical time and a finite collection does too by summing its exponential weights. These are spectral controls. Neither a hidden nonneutral letter nor an added sector absent from the tested space is excluded by a neutral test.

## 6. Sources and decision

The branch search used [P9](plateau9.md), [SP136](slope136.md), the four- and six-box arguments and the saved [Alpöge](reading-alpoge.md) and [OpenAI](reading-openai.md) records. Main and open PR searches for Wilson transfer neutral thermal moments and common period Wilson theta and a literature search for finite-size thermal trace criteria supplied no further input used in (2)–(4).

* Levent Alpöge's [November outline](https://alpo.ge/remark.pdf), page 3 footnote 4 and page 4 items 8–10, 12 and 14–16, separates an approximately square-root number of lifts, multiplicity, per-lift costs, a divisibility lower and a common Bessel period with further averaging. In the [November mirror][nov], Formalism/ThetaLiftIndependence/Statement.lean 10–45 gives weighted composition with the product of denominators. Under Development/AbelianVarietyTheory/Proofs, TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–41 assumes tower existence and three rung hypotheses, while DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 82–149 keeps two constants, proves rapid decay at both stages and interchanges the finite common support. No arithmetic lift or divisibility lower is imported. A shared period permits a comparison of the same integrals, without creating independent copies.
* Separately for December, Andrew Sutherland's [source inventory](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [project-zeros account](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) identify the Alpöge–Anonymous–Claude distribution. In the [December mirror][dec], M40988 lines 12–30 defines the integrated profile, M29208 lines 16–60 fixes nonnegative shares and a displaced cutoff, M71675 lines 15–50 requires simultaneous distance and weighted arithmetic bounds and M56340 lines 284–328 sums the singleton estimates against the nonnegative shares. M62381 lines 20–112 retains strict slack before rounding a square root, M98999 lines 46–109 pays separately for the discarded tail and displacement. These were selected readings without archive comparison or Lean replay.
* The separate OpenAI [Euclidean comparison][eu] distinguishes one shared variable from three independent wires. The [arithmetic comparison][at] charges the placements of errors as well as their magnitudes under an additional modular premise. Here the powers of a fixed spectrum are deterministic, while the bounded exchange statistic uses independent field draws. No tensor or arithmetic theorem is needed in (2).

**Decision.** Prefer (4) when two periodic shapes can be treated, and (1) if only a single cube law is accessible. At the actual finite crossing the required upper still has to exclude a slow neutral direction of arbitrarily small stationary mass. Estimate the two-pair mean on those very laws or bound the projected excess directly. The earlier trial with the common doubled difference would become useful if its negative crossed tail had a relative estimate.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P
[eu]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L55-L102
[at]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2013-L2064
