# Round 66. Conditional forces, heat differences and the limits of the comparison

18 December 2026 UTC. Pushed input a7f89a80bb63c7961d1cd36b08481064cf1c6677. Rules and science on main 8b11ae2bb95e641494fe75ed83d108ee712fa3a9. Work through [d28befc](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/d28befc1d66aa74a434ab2d0166439b8bfd8609c). Provider OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. One writer. Working proofs, no independent reader or formal audit. No framework axiom, empirical input or priority claim. The [contract](../../../../.claude/science/physics-loops/ym4d-gap-20261215/GOAL.md) remains open.

## Handoff

Use the ordinary isotropic SU(2) Wilson action with half traces. The temporal period for the four pins is $2B=4d$, the spatial side is $s$, and $N=3s^3$. In the notation of [FL64](flow64.md) and [PA66](pair66.md) let
$$
 \delta=I(A;Y\mid X,Z)/N,\qquad G_p=\log\operatorname{Tr}(T/\|T\|)^p,
 \qquad J=\log(2\beta).
$$
Here $X,Y,Z$ are the rows at $0,d,B$, and $A$ includes the outgoing temporal links. Distinguish two lengths.

1. **Direct pressure and force calculation.** Set $\epsilon_*=\beta^{-1/3}J^{2/3}$, $M_*=\lfloor\alpha\epsilon_*^{-1/4}\rfloor$ for sufficiently small absolute $\alpha$. For even $s\ge C\beta^{4/3}J^5$ and $B,\beta\to\infty$ with $B^4\epsilon_*\to0$, the results give
$$
 \frac{B^3(2G_B-G_{2B})}{s^3}\to\frac{\pi^2}8,\quad
 \frac{B^4 j(0)}\beta\to\frac{\pi^2}4,\quad
 B^4\delta\to\frac{\pi^2}{16},\quad
 \frac{B^4(G_B-G_{B+2})}{s^3}\to\frac{2\pi^2}5 .
$$
   [CB66](cubic66.md) extends the pressure and force calculation of [round 65](sources65.md) by retaining the cubic interaction. Its crucial estimate is (5) with the true distribution of the root transports. [AC66](arc66.md) cancels two correlated Gaussian residuals and squeezes the one-step charge between longer intervals on the same circle. [HD66](drop66.md) controls the loss in log heat. At all $B\ge M_*$, [CU66](current66.md) and [MO66](modes66.md) give
$$
    c M_*^{-4}e^{-CB/M_*}\le\min\{j(0)/\beta,\delta\},\quad
    \delta\le C/(BM_*^3),\quad
    j(0)/\beta\le C\min\{M_*^{-4},(BM_*^3)^{-1/2}\}.
$$
   The lower prefactors are uniform. [CF66](floor66.md) shows that even the optimal side in this family of full axial Gaussian comparisons costs at least $c\beta^{-1/3}$ per vertex in relative entropy. The four shifts exploit the noncommutativity of the horizontal plaquette. This does not bound the cost after projecting onto a few modes.
2. **Long-period rate test.** For fixed $0<\sigma<1$, [LC66](local66.md) uses [W10](ward10.md)'s local Ward estimate separately. Take the largest dyadic $m$ with $C_0 m^6\log^2(2m)\le\beta$, and $R$ the dyadic ceiling of $m^{1+\sigma}$. For even $p,s\ge C R$,
$$
              (G_p-G_{p+2})/s^3\ge c(pR^3)^{-1} e^{-Cp/m}.
$$
   The signed pressure has the lower without $1/p$. The same lower up to constants survives the fixed-radius [BX64](boxes64.md) subtraction for sufficiently large $\beta$ and then sufficiently large periods. On **every** local limit at this fixed coupling a gauge-invariant scalar in a box of width $4m$ has positive weight bounded below in $[c/m,C/m]$. On jointly diverging even sizes any exponential upper on $j(0)$ or $\delta$ has lattice rate at most $C/m$. The argument for these two rates uses [DE64](detect64.md) and PA66 and gives no prefactor uniform in coupling at this larger length. A proposed inverse physical spacing for the endpoint obligation must therefore grow at least as fast as $\beta^{1/6}J^{-1/3}$. It could be much larger.

The last section of LC66 excludes a unique-vacuum gapped reconstruction retaining its specific grid of centered correlations at dyadic inverse spacings tending to infinity with $m^6\log^2(2m)/\beta\to0$. CB66 also extends the whole-array coupling in [WG65](window65.md) in its specified volume-first limits. Neither identifies a total interacting field space, phase or physical scale.

## Which upper estimates failed

The first question from round 65 concerned a variance at fixed pins. [TW66](twist66.md) proves a lower $c\beta^2 s/B^2$ in a coherent direction for $s^2 B^3 J\le c'\beta$. At the identity initial row the prediction itself vanishes. [DR66](direction66.md) perturbs the holonomy and proves that the lower holds on a positive-probability open set in the direction of the true prediction, too. For $s\asymp\beta^{3/10}$ and $B\asymp\beta^{1/10}$ it exceeds any fixed multiple of $\beta^2$. The exceptional sets can be very rare. TW66 (6) gives exponential tails for a direction fixed before observing the active starting links. The example leaves the full weighted average and the large-side regime open.

A second attempt used paired changes of the starting row at fixed coupling. PA66 controls an extensive set of odd predictions and proves
$$
  (d-k)N\delta\le 2(G_{2k}-G_{2B}),\qquad 1\le k<d .
$$
In particular the heat difference with $k=d-1$ detects every local positive energy by PA66 (6), even if the heat per site has a persistent term. [OR66](ordered66.md) proves an upper $C\delta(1+\log_+(1/\delta))^3$ for the normalized force with a spatial prefix including the active link. The Jacobian is triangular there. Requiring every site to see the entire row destroys that argument. OR66 §4 gives a failure of recovery for general gradient fields. MO66 handles a set of overlapping directions by paying for all derivatives together, but (3) there has not been proved for the actual full prediction. The spatially averaged entropy is still bounded above only algebraically. The heat slope in HD66 also has only an algebraic upper. Log convexity propagates a short signal to a long **lower**. It cannot propagate the upper in that direction.

## Next decision

One cycle of the selected work is complete. The first priority is an upper on $(G_{B-2}-G_{2B})/s^3$ at fixed coupling. This target avoids any time-independent residual heat. Test a signed expansion of the difference **before** bounding connected terms. For $S=T/\|T\|$ the exact identity is $G_{B-2}-G_{2B}=\log(1+\operatorname{Tr}[S^{B-2}(1-S^{B+2})]/\operatorname{Tr}S^{2B})$. The insertion removes exactly invariant vectors and suppresses very slow ones. It does not eliminate a continuum of positive energies near zero. A decisive test is whether shared bulk terms can be subtracted on both periods while retaining a bound on the logarithm proportional to $s^3$, uniform for $B\gg m$ above. Absolute estimates that restore the full pressure can reintroduce the persistent term. Require a positive rate at fixed coupling and the calibrated lower on that rate. The older signed pressure and endpoint obligations remain distinct.

For a second route, use the actual averaged variance with the true predictor as weight. Neither a uniform bridge estimate nor a test with adaptive directions replaced by prescribed ones suffices. On the construction side the principal open issue is still finding a nontrivial, total choice of fields and a common scaling with a unique vacuum. Requests to check the new inputs are in the [active part](../../../../.claude/science/physics-loops/ym4d-gap-20261215/parts/gap.md). No PR or merge.

## Search and reproduction

The local search covered four-pin, outgoing and conditional force, endpoint rate, pin variance, Wilson bridge and thermal pressure on the branch and the relevant main research trees. The open-PR search used YM4D, mass gap, Wilson, force variance, thermal pressure, four-pin and conditional force. [PR 10132](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/tree/5a3a0e2ec0c58003a5a5d5dd0ad3be802dd3b8b1/.claude/science/physics-loops/ym4d-hard-route-20261030/library) was among the leads. No PR supplies a proof input here. The external screen covered the [Jaffe–Witten formulation, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), the [Schrödinger functional, §5](https://arxiv.org/pdf/hep-lat/9207009#page=33) for the boundary comparison in TW66, [lattice purity criteria](https://rstation.ai/problems/yang_mills/papers/4), [SU(2) spectral bounds](https://arxiv.org/abs/2611.11534) and possible residual entropy. These were comparisons, with no outside gap or uniqueness assertion imported.

The eleven finite controls and logs are adjacent to their proofs. Run each lower-case script from this directory with Python 3.12.8, NumPy 2.4.1 where used, assertions on and warnings as errors. Use the repository preflight and numeric lock, low priority and one thread. The full round replay matched the committed outputs byte for byte at nice 10, with reported peak resident set below 120 MB. The first explicit priority adjustment was denied and the process already had nice 10, verified inside each run. The system timing command could not read the kernel clock rate, so resident set was checked inside Python. The initial PA66 positive control used the adverse perturbation sign and failed. Reversing the free trial sign gave a positive test. The incorrect adjoint order remains a negative control. A high-load preflight delayed the cubic test until it passed. The numeric lock was released. The scripts check finite algebra, signs, powers and quadratures. They do not verify the Wilson proofs. Earlier rounds were not replayed.

[Twist](TWIST66.txt) · [direction](DIRECTION66.txt) · [paired](PAIR66.txt) · [ordered](ORDERED66.txt) · [slope](DROP66.txt) · [current](CURRENT66.txt) · [modes](MODES66.txt) · [arc](ARC66.txt) · [cubic](CUBIC66.txt) · [floor](FLOOR66.txt) · [local](LOCAL66.txt)
