# Two finite comparisons for the positive edge of a fixed Wilson family

21 December 2026 UTC. Same-lineage working proofs and finite controls. No independent review, transitive source validation, formal replay or empirical input. Neither a mass gap nor its absence is established for the interacting construction. The general group problem remains open.

## 1. A test using only ordinary periodic integrals

Use one November run in [MP142 §§1,7–8](match142.md). Keep its isotropic Wilson SU(2) action, probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$ per positive face, coupling $\beta(N,p)$, inverse spacing $m=m_N$, period $L=L_p$ and side $s=mL$ divisible by four. Write $P(t,x)$ for the raw partition function with lengths $t,x,s,s$ at this very coupling, $P=P(s,s)$. The ordinary transfer on $s^3$ includes both spatial half weights, temporal links and gauge projection. Write $R$ for the transfer divided by the actual Perron value $\lambda$ and $Z(t)=\operatorname{Tr}R^t$. Thus $P(t,s)=\lambda^t Z(t)$. Auxiliary shapes change neither the hierarchy nor its coupling.

Choose $B$ divisible by eight, $B/(m\log L)\to C\in(0,\infty)$, $r=\lfloor s/B\rfloor$, $v=(2r-1)B$, $h=s/2$. Take
$$
 A=\frac{P(B,s)P(v,s)}{P(rB,s)^2},
 \qquad G=\frac{P(h,s)P(h,3s)}{P^2}.                                    \tag{1}
$$
Each comparison matches total four-volume and number of components. A common bulk exponential and a constant multiplicity cancel. Both ratios are at least one by the argument below and log convexity in the time length.

**Sufficient condition.** Use MP142's separated word, train, phase, reconstruction and covariance hypotheses. Take mesh limits first at each fixed period, then a common increasing period extraction. On arbitrarily fine meshes of each selected period suppose, for fixed $D<\infty$ and $0\le a<1$,
$$
              \log A\le(D+o(1))\log L,\qquad \log G\le L^{a+o(1)} .     \tag{2}
$$
Require the same pairs for both. Then every reconstructed phase on that hierarchy has lower positive spectral edge at least $3(1-a)/C$. The simple phase vacuum and nontriviality use [MV144](match144.md)'s separate inputs. For every centered phase vector and $t,u\ge0$ this gives
$$
       \|e^{-(u+t)H_\chi}w\|\le e^{-3(1-a)t/C}\|e^{-uH_\chi}w\| .
$$
On the ordinary completion this applies off the **whole** invariant space. A nonconstant invariant is not excluded. Neither bound (2) is established here.

### A finite-volume version of the shape cost

For the [diagonal estimate](rect145.md) one may avoid both Perron values. Let $P$ be the raw cube partition and $P_h(z)$ the raw partition with time length $s/2$, one spatial length $z$ and the other two still $s$. Define
$$
 \Gamma=\frac{\sqrt{P_h(s)P_h(3s)}}{P},\qquad
 H=\frac{Z(s)^{1/4}Z(s/3)^{3/4}}{Z(s/2)}.
$$
The total four-volumes match in $\Gamma$. The combination $H$ is invariant under a common shift in the energy and uses $s/3$ only in spectral calculus. Both are at least one. For $H$ use log convexity. For $\Gamma$, dropping the diagonal closing gives an upper on $P$, and dropping the resulting axial translation gives the further upper $P_h(2s)\le\sqrt{P_h(s)P_h(3s)}$. In the other direction, $\Gamma\le\lambda_h^sP_h(s)/P=e^\Delta Z(s/2)/Z(s)$ in the notation of that note.

In the spatial Cauchy estimate of its §2 retain $\operatorname{Tr}T_h^{3s}=P_h(3s)$ exactly. The short marked factor there is at most $C_H\lambda^{s/2}Z(s)^{1/4}Z(s/3)^{3/4}=C_H P_h(s)H$. Consequently each ordinary doubled-width integral at this step is at most $C_H P\Gamma\sqrt H$, even with the adjacent copies. The same bound survives the initial time Cauchy. Thus one may replace the prefactor $e^\Delta Z(s/3)/Z(s)$ in the complex-displacement estimate by $\Gamma\sqrt H$ throughout.

Under [TC145 (1)–(2)](ten145.md) with $A_r\le L^{D+o(1)}$, recenter as there. By convexity and $Z'(s)=Z'(v)$,
$$
 Z'(s)\le Z'(s/2),\quad Z'(s/3)\le Z'(B),\qquad
 H\le[Z'(B)/Z'(s)]^{3/4}\le L^{3D/4+o(1)} .
$$
It suffices that $\log\Gamma\le L^{a+o(1)}$, $0\le a<1$, along the same increasing periods and arbitrarily fine meshes. Use $1+\log\Gamma+\tfrac12\log H+\log L$ in the interpolation, obtaining $J\le L^{-3k(1-a)+o(1)}$ for each retained assignment. TC145 (4) now requires $D+CkE<3k(1-a)$, giving the phasewise edge $3(1-a)/C$ after its delayed estimate. All hypothesis tests here use raw finite integrals, including the balanced $A_r$ where the Perron powers cancel. No upper on either required Wilson cost has been proved.

Here $A_r=A$ and $\Gamma^2=G$. The multiplier $\Gamma\sqrt H$ enters once, since the reciprocal Schatten exponents add to one. The real-grid estimate still uses the original cube with time Cauchy before spatial grouping. In (4) of TC145 retain the shifted inner power in the delayed weighted Cauchy inequality. Merely bounding that power by one can fail. Exclude the extra shifted and partial bins as in the diagonal note. Their $O_k(1/N_{\rm bin})$ probability costs the same order for the diagonal return at each fixed wait by the first-axis slot bound. The equal-slot lower MP142 (15) and its parity split survive sending the bin count to infinity after the cutoff limits. With any fixed stride one may first give the word an extra fixed future buffer $\delta$ for the auxiliary tilted shifts. Its limiting return at $t$ is the original one at $t+2\delta$, preserving every finite energy. For each $E<3(1-a)/C$ choose sufficiently large **fixed** even $k$ before all limits. The filtered return at that rate passes to every phase and the full physical spectral exclusion by MP142 §7. This last step requires the indicated boundary, totality and boost inputs.

## 2. A Wilson estimate for the two changes of gluing

The ratios in (1) admit the same measurement procedure. We bound its **actual relative second moment** on the two Wilson graphs. This also identifies an extensive obstruction to direct reweighting even if (2) holds.

Take either ratio $\rho=A$ or $G$. Use the same vertex set, and one Haar variable per vertex and positive direction. The old graph gives the denominator, the new graph the numerator. A positive edge retains its variable at its origin, even if the destination changes. The actions $S_0,S_1$ are sums of positive plaquette costs on these two gluings. All lengths used below are at least three. Let $M$ count the changed faces, indexed by origin and unordered axis pair.

* For $A$, the time intervals have lengths $B,(r-1)B,rB$. Change the successor permutation of the three intervals from $(12)(3)$ to $(1)(23)$. All three time interfaces change, so $M=9s^3$.
* For $G$, tile the time and first spatial plane of two old cubes into eight squares of side $h$, retaining the two spectator periods. In each old cube the four tiles form a two-by-two torus. For the new gluing make the time permutation the identity on tiles and the spatial permutation a two-cycle and a six-cycle. The new periods are exactly $(h,s)$ and $(h,3s)$. Here $4s^3\le M\le24s^3$. Every time seam changes at least its faces with one specified spectator, and at most three faces start at each seam site per seam direction.

A face changes precisely when at its base at least one of its two successor vertices changes. Its normalized real trace on the **other** law has mean zero. For example, if the $i$ successor changes, apply a vertex gauge sign at the endpoint of the $i$ edge in the law being sampled. In the other face word this flips that edge but the next edge starts at a different vertex. No other endpoint can coincide with this one. The base, the two single increments and the double increment have different residual coordinates modulo the tile sizes, or modulo $B$ in time and $s$ in space for the first construction. This argument works in both directions, including corners.

More quantitatively let $X$ be the sum of the $M$ normalized traces of these other-law words. For either endpoint law $i$, any nonnegative gauge-invariant integrable $W$ of that law and any real $q$,
$$
        E_i[W e^{qX}]\le E_i W\,\exp(385q^2M/2).                        \tag{3}
$$
Indeed insert independent uniform vertex signs. With links fixed, each word is a coefficient of modulus at most one times a nonconstant sign character. Supports have size at most eight and each vertex meets at most eight incident links of the sampling graph, each used in at most six face words of the other graph. Thus the support intersection graph admits a greedy coloring with at most $1+8\cdot48$ colors. Within each color the characters are independent with mean zero. Use $\cosh x\le e^{x^2/2}$ within colors and Hölder across colors, then integrate the unchanged weight. The signs here sample a gauge orbit, not independent Wilson fields.

Write $D_0=S_0-S_1$, $F(u)=\log\int e^{-S_0+uD_0}\,dU$ with normalized product Haar. Draw one **independent exact** configuration $U_j$ at each tilt $u=j/N$, $0\le j<N$, and put $Y=\prod_j e^{D_0(U_j)/N}$. With $\delta=1/N$,
$$
 E Y=\rho,\qquad
 V(\delta):=\log(EY^2/\rho^2)=F(1+\delta)-F(1)-F(\delta)+F(0).       \tag{4}
$$
Each second-moment ratio is the second difference of $F$ in the exponent. They telescope because the steps are equal. Compare Daniel Štefankovič, Santosh Vempala and Eric Vigoda, [§2, (5)](https://www.cs.rochester.edu/u/stefanko/Publications-new/C18.pdf), read at pp. 2–3. The one-step identity there is for discrete Gibbs weights. The proof by integration here needs only bounded actions at each finite cutoff. No adaptive schedule theorem is imported.

For $0<\delta\le1/4$ we obtain
$$
 (2\beta-6)\delta M-\tfrac{385}{2}\beta^2\delta^2 M
       \le V(\delta)\le 2\beta\delta M+\tfrac{385}{2}\beta^2\delta^2 M.      \tag{5}
$$
In fact let $S_i^*$ be the cost of the $M$ changed faces in their own law. Then under law zero, $D_0=S_0^*-\beta M+\beta X$. Jensen gives $F(\delta)-F(0)\ge-\beta\delta M$. For the upper apply (3) with $W=e^{\delta S_0^*}$, then [TM138 (1)](tails138.md) on both components to get
$$
 F(\delta)-F(0)\le-\beta\delta M-M\log(1-2\delta)+385\beta^2\delta^2M/2 .
$$
Use $-\log(1-2\delta)\le4\delta$. Under law one, $D_0=\beta M-\beta X-S_1^*$. The same face bound gives $E_1 S_1^*\le2M$ by differentiating at zero. Jensen and (3) bound $F(1+\delta)-F(1)$ below by $(\beta-2)\delta M$ and above by $\beta\delta M+385\beta^2\delta^2M/2$. This proves (5).

In particular the leading cost is $2\beta M/N$ for $\beta\to\infty$ and $\beta/N\to0$, without any presumed size of $\rho$. For every $N\ge1$ and $\beta\ge12$, convexity makes $V$ nondecreasing. Apply (5) at $\min(1/N,1/(385\beta))$ and use $|F'|\le2\beta M$ to obtain
$$
       M\min(\beta/N,1/385)\le V(1/N)\le4\beta M/N .                  \tag{6}
$$
Thus bounded relative second moment for this procedure requires and, up to a constant, is achieved by order $\beta s^3$ independent exact draws as $s\to\infty$. A single direct switch costs exponential relative second moment in the area. At $N\ge4\beta M$, averaging $\lceil(e-1)/(\xi\epsilon^2)\rceil$ independent sweeps suffices for relative error $\epsilon$ with failure probability at most $\xi$ by Chebyshev. Obtaining one exact configuration need not be easy. At intermediate tilts the action is a convex combination of two Wilson costs on the same variables. For $n$ vertices, exact-real rejection from product Haar costs at most $e^{12\beta n}$ proposals in expectation per configuration. No mixing-time bound or computational feasibility is asserted.

This is also a warning about a possible analytic proof of (2). The derivative $F'(0)$ is at most $-(\beta-2)M$, while $F'(1)$ is at least $(\beta-2)M$. The desired small area under $F'$ needs cancellation. Bounding each absolute derivative by a local staple estimate loses that mechanism. No upper on the integral of the required precision follows from (5).

Indeed on each endpoint interval of width $\delta_0=1/(385\beta)$, the log partition falls by at least $M/1540$ going inward when $\beta\ge16$. At zero use the bound on $F(\delta)-F(0)$, and at one interchange the two laws. Thus the integral of $|F'|$ costs at least $M/770$ even when the signed integral is small.

## 3. Decision and reversal

* The prior [four-mark question](sources144.md) now has the conditional Wilson bound in §1. [AX145](crit145.md) rules out deriving it from axial positivity, relative heat and bounded separated returns alone. In its colored-chain control the unnormalized integral is $d_t d_x d_s^2$. Then $A\le2$ while $\log G=s\log(m+1)+O(1)$, since $\log d_n=n\log(m+1)+O(1)$. This model fails diagonal positivity. Do not delete the closing translation in the Wilson comparison.
* Prefer (2) on one fixed November family with $C$ allowed to depend on it. This removes an absolute multiplicity bound and a chosen energy origin. The massless Bose shell in [TC145 §5](ten145.md) gives $\log A\gtrsim_C(L/\log L)^3$ for every fixed $C$, whereas the independent massive two-level comparison passes the first test for $CM>3$. A single slow bit or a common static factor still passes that test. Failure at every $C$ would retire this sufficient route on the family, without inferring a physical zero edge.
* **Next estimate.** Compare $F'(u)+F'(1-u)$ after integrating common vertex signs and interior links. Its integral from zero to one half is exactly $\log\rho$. For $A$ there are only three changed time interfaces, with interval lengths $B,(r-1)B,rB$. Test whether the short arc still transmits a summed cost larger than $O(\log L)$ across the paired conditional laws. The finite bound (3) on each endpoint does not extend to the whole interpolation. Separately seek the dyadic sum [TC145 (8)–(9)](ten145.md). The positive-density plaquette comparison costs $O(l)$ after tree coordinates, still too much at full volume. If $G$ is too large, retain [TH145 §§3–5](theta145.md)'s translated thermal measure test on the same $A$. It gives the phase edge $3/C$ if the limiting density has a divergent inverse moment. A Haar component bounded below defeats this criterion.
* Keep [DS145 (1)–(6)](out145.md) separate. For ordinary simplicity seek tightness in one spatial direction of the integrated posterior response at one fixed wait for each word. For the joint gap and simplicity question, test the relative fraction in strips of width $b\sqrt T$ at arbitrarily late waits. The sharp massive control uses whitening, which is not available as a spatially local operation in the Wilson proof.
* The previous gated crossing remains a different calibration. The finite-window obstruction of [PN144](wp144a.md) permits a later success on one run.

## 4. Evidence and dependencies

The November source clauses remain imported. Targeted rereading at [c1bb5a5](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean) included Comparators/Existence/Solution.lean 27–75, Solution/PointReturns.lean 290–330, YM/Source/Construction.lean 70–117, YangMills/CutoffTrajectory.lean 30–41 and YangMills/VacuumReconstruction.lean 50–149. Fixed-period compact separation, the order of extracting a hierarchy and the finite-grade implementation in DS145 matter. The source record in [TC145 §6](ten145.md) covers the five OpenAI readings including the Dedekind application. [TH145 §7](theta145.md) distinguishes Alpöge's original outline, the November lift mirror and the December project-zeros modules. The first method preserves one list under all cyclic powers and the second one measure across all spatial characters. Neither supplies (2).

The main-branch and open-PR searches for annealing and Wilson seam variance returned no matching argument. The branch at 8374c46b4 had both round 59 results and their controls. Run the Python companions crit145, rect145, out145, ten145, theta145 and [sources145](sources145.py) with Python 3 and flags -B -W error. They exercise finite identities and adverse controls only.
