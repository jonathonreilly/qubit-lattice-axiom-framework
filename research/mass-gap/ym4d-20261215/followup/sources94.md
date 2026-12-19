# Round 94 handoff. The signed incident test and the scale of heat loss

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63, no separate model attestation. Continued 8bd47b6cd0b0, lease 0ac405fae18b. [Prior, exercise and test record](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round94.md) 87094e01a and 61adc1f0d. One lead cycle, one integration writer. No framework premise. All new arguments await independent verification.

**The continuum mass gap remains open.** None of the 13 open items in the [part](../../../../.claude/science/physics-loops/ym4d-gap-20261215/parts/gap.md) is closed. The signed comparison proposed in [round 93](sources93.md) admits a summable error at every coupling. Its main term can now be evaluated on increasing periods in the weak-coupling range below. There is also an obstruction to putting independent heat before a full Wilson step.

## All periods at fixed parameters

Use ordinary isotropic four-dimensional pure Wilson SU(2), product probability Haar, log weight $\beta>0$ times the plaquette half traces, $s\ge8$ even, $V=s^3$, $N=3V$ spatial links. In the signed test take period $4d$, $d\ge4$, central row $X$, full rows $R$ at $\pm d$, and $A,C$ the two neighboring steps including the intervening temporal links. The display $U$ is sampled from $X$ alone. Write $G_j$ for log trace at power $j$ of the norm-one transfer.

* [IC94](incident94.md) 9ee60f025. Put $q_j=I(X_1;X_j\mid X)$. On the actual circle
$$
 \begin{split}
 D(U)&=I(A;C\mid U)-I(A;C\mid U,R)\\
     &=I(X;R\mid U)+q_{4d-1}-2I(X;R\mid A,U),\\
 0\le I(X;R\mid A,U)&\le q_{d+1}\le
               (G_m-G_{4d})/(d-m),\qquad 2\le m<d .
 \end{split}
$$
  The error from dropping the last two terms is $o(V/d)$ after space first at fixed coupling. The same bound holds for total downward variation under successive degradations. The dyadic sum of $d\sup_U |D(U)-I(X;R\mid U)|$ is at most $12G_2$ at fixed side. The temporal links must be dealt with before conditioning on the display.
* [TG94](gauge94.md) 4663998bd. For $\beta\ge2$ and every integer period at least four, the mean minimum sum of squared spatial link chords from identity after vertex gauges is comparable with $V(\beta^{-1}+s^{-2})$ both ways. Keep the arbitrary time holonomy in a spatial rectangle test. Time components in the residual come from the cutoff only. Center symmetry requires the size correction.
* [HC94](capacity94.md) da81d81cb. Above any positive heat time $\tau$ the two integrated forces in FR62 and CI62 are each at most $C(\beta^{-1}+s^{-2})/(e^{4\tau}-1)$ per link, with the actual geometric tilt and two-period observations. This uses the unit-sphere generator $\Delta$. Combine with the earlier late bound where stronger. The corresponding bound for $I(U_\tau;R)/V$ and $G_{4d}\le I(X;R)\le 2G_d-G_{4d}$ show that vanishing of the signed density for every fixed positive heat time is equivalent to zero pressure residual after space first. Neither is established at general fixed coupling.
* [NS94](simulation94.md) 190f3cffe. If $m$ links of $X$ are heated at fixed positive time and all others given exactly, the affinity of $(X,A)$ with $(X,\widetilde A)$ for **any** simulation of the full step from this display is at most $(1-c_{\beta,\tau})^m$. On exposing successive transported links the hidden backward face remains. Complexifying an input great circle and using many output directions controls its effect even after selection by the earlier outputs. The estimate leaves open comparisons that keep only the distant signal.

## Which heat durations contribute at weak coupling?

Take $\beta,d\to\infty$ with $d^4\beta^{-1/3}\log^{2/3}(2\beta)\to0$, even $s\ge C\beta^{4/3}\log^5(2\beta)$ or space first. Use $B=2d$ for the short circle, $4d$ for the long one, $S=V/d^3$, and $\tau=td/\beta$ for the heat time. These durations are observation noise, distinct from the physical time separation.

* [CH94](chart94.md) e83041e78. Extend the CB66 comparison to the actual heated transverse coordinates at any fixed $t>0$ with entropy price $o(S)$. Keep the changed tree products until the full change of variables has been made. Only then project away gradients. Vanishing of the mixed quadratic term in expectation is needed at this tile size.
* [SI94](signed94.md) 4ca1a61ca. Uniformly in $t\ge0$, $I(U_\tau;R)/S=F(t)+o(1)$ and $D(U_\tau)/S=9\pi^2/1024-F(t)+o(1)$, with the explicit strictly decreasing $F$ there. For fixed positive $\tau$ this leaves **all** of $9\pi^2/1024$ in the signed term. A uniform $o(V/d^3)$ in this range would be false. SI94 (2) also gives the $3/128$ coefficient on a growing part of the tail.
* [FP94](profiles94.md) c8f76ef8c. The alternating force integral of OP86 and the partly heated opposite-pair information on the short circle have the same leading profile. In FR62 the portion above $\tau$ is $o(S)$ whenever $t\to\infty$. In CI62 a fixed compact interval of strictly positive scaled durations captures at least $47/81-\delta$ of the full pressure integral eventually, for any fixed $\delta>0$ with a suitable interval. Thus its median has order $d/\beta$. This uses the information of the two adjacent pairs on the long circle as a positive summand of the measure. The other $34/81$ is unlocated by this calculation. The latter summand has vanishing **absolute density** at fixed coupling and long period by FP94 (1), which gives no relative rate when the pressure vanishes.

## Failures and next test

* Knowing the Gaussian comparison cost for two laws separately does not bound the difference of their log densities on data from just one of them. Keep the two terms in FP94 (1) separate. For the missing fraction test QU85's hidden-bridge change at the larger tile size. A direct absolute estimate on the first nonlinear term of the noisy chart loses the needed power of the coupling.
* The infinite past in two-slab (1207)–(1209) cannot be dropped by ordinary reflection. Moving the separating plane by one unit would add an infinite list to the conditioning. The positive rank construction of FC73 keeps the finite face entropy tests from settling this alone.
* **Priority.** At fixed finite $\beta>0$ estimate the growth in heat time of $I(X;R\mid U_t)/V$. Its derivative is the mean squared difference per site of the two display scores with and without the labels. Test a bound on its integral through $T$ by a pressure-drop error tending to zero after space first plus $C_{\beta,T}$ times the integral of the information density itself. Require this through every intermediate endpoint in $[0,T]$ for every fixed $T$. IC94 permits the signed density in the latter integral. The small-heat allowance of NP93 survives at fixed time and cannot be added once per restart. Restrict the comparison to label dependence, since simulating the whole step fails by NS94. See the prior §9 for quantifiers and stop tests. A physical exponential rate, unique vacuum, total fields and nontrivial continuum identification would still be needed.

## Controls and operations

Controls 75502dfe9 are finite diagnostics. No historical suite replay, Monte Carlo, independent review, formal audit or verification of the continuum inputs.

* [Ring](checks94/circle.py) and [output](checks94/CIRCLE.txt). Eight rings from two positive finite transfers with an additional transported sign, 72 signed and 40 pressure displays. The identities passed at $10^{-11}$. Omitting one cost produced maximum error $0.03190094$, dropping the short-pair normalization $1.566768$.
* [Rotations](checks94/rotation.py) and [output](checks94/ROTATION.txt). A four-sheet cover and explicit cochain difference agreed within $2\cdot10^{-14}$. Reversing the time rotation gave error $5.21$. A finite difference Jacobian on one square agreed with the Haar factor ratio within $10^{-8}$.
* [Modes](checks94/modes.py) and [output](checks94/MODES.txt). Nine noncommuting circles and 135 principal subsets, direct inverse and minor checks within $10^{-9}$. First radial quadrature failed for the tail constant, retained in prior §8. Simpson integration at 768 and 1536 nodes passed the unchanged $10^{-10}$ threshold on all four constants.
* Python 3.12.8, NumPy 2.4.1, bytecode off, warnings as errors, one thread for each of OpenBLAS, OMP, MKL, NumExpr and vecLib. Extra nice increment denied on the first ring run, existing priority verified at nice 10 there and on all runs. Peak reported bytes 27918336 for ring, 34734080 for rotations, 33357824 for final modes. Each final script gave matching stdout twice. Numeric preflight passed, lock released. Logs beside the temporary checkout named circle94 and rotation94 with suffixes a,b and modes94 with a,diag,b,c, each with .out and .log.
* First pull in the supplied sparse checkout failed writing FETCH_HEAD. Used a separate writable sparse checkout of the same remote branch for the required rebase pulls and pushes. The live lease and recent history carried the same assigned identifier. Left the supplied checkout unchanged. Doctor matches main 8b11ae2bb95e641494fe75ed83d108ee712fa3a9 with model freshness notices. Main, settings and standing unchanged. No PR.
