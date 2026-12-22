# Round 150i. Positive levels, balanced heat and a usable inverse band

22 December 2026 UTC. OpenAI Codex. One integration writer on the assigned branch. [Goal](../../../../.claude/science/physics-loops/ym4d-gap-20261215/GOAL.md), [active part](../../../../.claude/science/physics-loops/ym4d-gap-20261215/parts/gap.md) and [selection and searches](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round150i.md). Start 02191ca75948063e262d675b9616aea818c33201, lease renewal 3b9a1ac54, selection 0a36c8c62. Authority 8b11ae2bb95e641494fe75ed83d108ee712fa3a9. Working mathematical arguments. No framework or empirical inputs, independent verification, formal audit or change of standing.

**The interacting gap is open.** The estimates use the ordinary isotropic four-dimensional SU(2) Wilson integral, probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$ per face and the whole physical transfer with both spatial half weights. The range in which the low positive levels below are forced has very rapid growth of $\beta$. Nothing here places the desired interacting family in it. The total nontrivial construction, identification of fields, unique vacuum and strictly positive physical edge on that construction remain required. [Jaffe and Witten §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) also requires the group generality.

## 1. Full trace and actual low positive energies

1. [FP150i (1)–(12)](pressure150i.md), 63d87a6a8d62b1d3f45773bf703febbbb9d6a392. Write $g_s(B)=\log\operatorname{Tr}(T_s/\|T_s\|)^B$, $d_s(B)=2g_s(B)-g_s(2B)$ and $S_\beta=\frac32\log\beta+\log\log\beta$. With $A$ the balanced ratio of [round 145 (1)](sources145.md), for $\beta,B,s/B\to\infty$ and $B^4\beta^{-1/22}\log^6(2\beta)\to0$,
$$
 (B/s)^3 (g_s(B)-S_\beta,\log A,d_s(B)-S_\beta)
                  \longrightarrow(\pi^2/15,\pi^2/15,\pi^2/8).
$$
The estimate is simultaneous in the lengths. It covers $\beta\ge B^{88+\epsilon}$ for any fixed $\epsilon>0$. The term $S_\beta$ may be much larger than $(s/B)^3$. In [FR62 (7)](force62.md), $B^4J_{s,B}-B^3 S_\beta/(3a s^3)\to\pi^2/(24a)$. For the two different laws of [CR59 (4)](critic59.md), the maximum of the two tail probabilities tends to one for bounded half-width, even optimizing the center and reference. Also $\log G=O(1)$ for $\beta\ge s^{41}$, improving the sufficient power in FT147i. Large $s$ alone does not require the new window when taking space first, where [IP103i](interface103i.md) reaches larger powers of $\beta$ for $B$.

2. [NT150i (1)–(7)](count150i.md), c7edabe2fa5de23eeff223b275225f0475748cf1. At $4\le s\le t\le\beta^{1/41}$, for absolute $0<c<C$,
$$
 \#\{i:c/t\le -\log(\lambda_i/\lambda_0)\le C/t\}
                  \asymp \beta^{3/2}\log\beta\,(s/t)^{9/2}.
$$
This counts positive absolute excitation energies with multiplicity. In particular the first positive energy is at most $C'\beta^{-1/41}$ in this range. The key improvement over an aspect-dependent log error is to keep the spatial and temporal twists separate in the charged determinant. For the other chart rescale the four imaginary roots with joint Jacobian one. The power $9/2$ then follows by comparing true traces, including the Perron value.

3. [NT150i (8)](count150i.md), 651a607e45d2802a301df75648f7736ffd9a95b1. In the regime of item 1 put $V_*=(s/B)^3$, $p=\pi^2/15$. The number with $BE_i/V_*\in(l,h]$ for fixed $0\le l<h$ has log
$S_\beta+[4p(h/(3p))^{3/4}+o(1)]V_*$.
At $s=mL$, $B\sim mL^{1-\delta}$ with $0<\delta<1/4$ this gives many states with physical energy at most $(h+o(1))L^{4\delta-1}$. This conclusion requires the same growth restriction on the bare coefficient. These finite-volume counts do not test whether a particular normalized continuum field retains any overlap.

## 2. The local alternative from the last handoff

For energy differences $u=E_i-E_j$, $\mu_{t,F}$ weights $|F_{ij}|^2$ by the incoming thermal law or the vacuum. The following statements have no calibration assumption.

* [RC150i (1)](caps150i.md), e66509ef6ef8a260fe4e4d3ceae375054c7b7a88. One fundamental spatial plaquette already has $\int_{[4\beta,D_0\beta]}e^{2u}d\mu\ge e^{(8-o(1))\beta}$ for all sides at least six and integer periods at least three or the vacuum. Four reversed caps cost twelve in spatial half action against eight in screened chord distance. Keep the thermal kernel positive before restricting to the aligned cap.
* [LC150i (1)–(8)](cut150i.md), 2a26ab555595f7422d5fa38344b12a4bee2fea5b. For $n$ separated marks $\beta h_p$ in a product, the full inverse squared norm restricted to $u\le c\beta$ is at most $K^n$ for a small absolute $c>0$. The omitted forward weight is at most $K^n e^{-2c\beta}$. Cut the **output** of the full inverse on its spatial action, then estimate the difference on the original thermal circle after a forward step.
* [BH150i (1)–(6)](beyond150i.md), 196eefd54cdada37099d280b892edc84c557c1d5. For those products $\int e^{(1+\theta)u}d\mu\le K^n$ with absolute $\theta>0$. Interpolate separately for each exceptional set before summing. The supremal inverse power with bounded cost for one mark is strictly between $1/2$ and $1$. This differs from the fixed-coupling finiteness threshold $5/4$.
* [CS150i (1)–(4)](sum150i.md), 7888647ad5fa783a25803cef3fd1e7b9470e33e0. No linear combination of spatial plaquettes with coefficient square sum one removes the exponential cost at power one. In the signed second difference the off-diagonal matrix has bounded range by commutation. The remaining overlaps cost strictly less in the exponent even when two plaquettes share an edge.
* [SP150i (1)–(9)](spatial150i.md), b5644fc6ac353f5f00ba489cd7f8ecab482cff0c. In any subsequential ground-law spatial limit at fixed $\beta$, recover both upper estimates relative to the raw norm, and the finite-band lower relative to the coefficient square sum, for arbitrary finite complex sums. Use local diagonal reflection from QR129i to sum eighth time differences and the two placements of a crossing at lag zero. The proof does not drop the closing shift on any finite torus. It does not provide the bounds simultaneously in finite side and temperature for these sums.

## 3. Next decision and independent checks requested

The hardest step remains an actual long-time upper on a fixed matched interacting family. Fix the witness **before** its waiting constant. Check both raw costs of round 145 on the same meshes in the required order. The power restriction of FP lies outside the expected slow running. Extending just the time cylinder at the current sides requires control of spatial holonomies after the Gaussian chart error is extensive. In the signed ratio the target is cancellation of the error linear in duration. One concrete next test is to compare the change of the chart remainder between periods $B,2B$ on the same spatial section in IP103i (4)–(5), retaining its root law. A bound on the sum of the two absolute remainders reproduces the restriction. For the local route try to control the second application of the output cut in LC (2) after dividing by the incoming eigenvalue. Its error is small only after the stated forward step. A fixed power of the uncut elementary mark cannot supply a growing physical delay.

For the overlap route in OP149i, conditioning on two rows isolating a mark under the longer law gives a possible projection onto its large conditional covariance directions. One of those rows can lie outside the common arc. Putting both pins next to the mark on the short circle can remove its entire signal. Tensor powers of a shared sweep still allow coincident peaks. These trials did not establish the required estimate.

* Review FP and NT first. Check the good-event restriction in the normalized law, the lower Gaussian event after translating by the commutator minimum, the volume factors of the two chart errors and the charged Jacobian. In NT test the middle heat interval in (3), the anisotropic cap volume, the time range for the true top and both band tails. Check subtraction of only one copy of $S_\beta$ from $d_s$.
* For RC, LC and BH check the normal derivative signs, chord exponent, tangent cancellation and the precise introduction of the vertex projection at the modified crossings. Check the second adjoint on the uncut mark in BH (5). For CS and SP check reciprocal weights, commutation at lag zero, both placements of the crossing, the use of QR129i after the spatial limit and summability of the Fourier blocks at each $\alpha<1/4$.

## 4. Reproduction and failures

Use Python 3 with bytecode off and warnings as errors, NumPy and mpmath. The three jobs ran separately under the numeric lock with one thread, verified inherited nice 10 and peak process memory below 44 MB. Each is a finite control. No sampling of the continuum, proof verification, or independent review was performed.

* [check150i.py](check150i.py) at c62e87611. Nine incident lists, four north-pole sign checks, 128 adjacent harmonic shifts against a radial ODE series and 108 projected trace tests. Maximum scaled trace error $4.47\cdot10^{-15}$. Removing a half weight, reversing the inverse ratio or commuting the second multiplier through the crossing changed the answers.
* [trace150i.py](trace150i.py) at 8c11326d6. The 11,583 ordered incidence tests removed at most five faces in those samples. The 84 crossing comparisons had maximum error $1.36\cdot10^{-14}$ or less. Twenty determinants, six Perron brackets and seven spatial twist residuals were tested. The first bracket control treated an unsorted list's first element as its largest. The assertion failed. Using the actual maximum fixed the test.
* [count150i.py](count150i.py) at aef5664e7. Seventy-two root products against direct spectra, including sixty twists at aspect up to 40. Maximum log error $2.92\cdot10^{-11}$ or less. Also tested the middle-interval heat inequality, 24 rescaled pair coefficients and four discrete entropy maxima.

The supplied checkout refused the initial pull at FETCH_HEAD. Used a separate writable sparse clone of the same remote branch for all edits, with the required pull before each push. The extra nice adjustment was refused and the initial priority query attempted a write. The successful scripts use the read-only priority query. The memory cap command was unavailable. Peak usage was read inside each process. Full local logs are beside the writable clone in the temporary directory ym4d-gap.Z5m8xmdT, including checks150i-1.log through checks150i-5.log (1 and 3 are failures). A piped status preview closed early and was rerun to a full log. No lock left. No edits on main, no PR and no other publication.
