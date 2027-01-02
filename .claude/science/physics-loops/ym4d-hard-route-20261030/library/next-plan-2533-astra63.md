> **Expert prompt · Tadeusz Bałaban, imagined by the planner.** Build a scale-by-scale test of whether the actual four-dimensional gauge measure loses memory across a fixed physical distance. Make it pay for every scale and survive removal of both cutoffs. Formal cancellations miss rare fields, spectral reformulations can assume the gap, and bare strong coupling loses the continuum. Find the first place the real measure beats a gapless comparison, prove it there, and say exactly what still separates it from Clay.

**Owner action now — none.** Everything needed to start is available, including the staged outside notes. No cost or new account.

**Question audit · ARGUED.** Keep Clay. The short version omits the identification that makes this a theory of *pure Yang–Mills*. The planning defect is asking again for a small long-distance answer without a measured starting advantage or a law for its evolution. Ask instead **can we follow the same stress fluctuation from an arbitrarily short, controlled physical distance until its decay cannot turn back?** Start with an observable whose perturbative correction has a predicted sign, and measure the price of changing the state that carries it. Make a possible loss of the entire early advantage an explicit proof obligation.

**Decision · ARGUED.** Send [0](../ym4d-plan-2533/0.txt) first. Subject to that check, run [J](../ym4d-plan-2533/J.txt) for the actual short-distance sign, [H](../ym4d-plan-2533/H.txt) for the cost of changing the transmitted state, then [M](../ym4d-plan-2533/M.txt) for the passage through intermediate scales. Use [C](../ym4d-plan-2533/C.txt) once per return and [P](../ym4d-plan-2533/P.txt) only if earned. **M is the main dynamical bet.** H goes before it because a bound in H can give M a finite stopping level. Keep M even if J and H both return open. The highest-value contrary result would be a proof that a radiative plateau can persist on the actual trajectory despite the initial sign.

**What is new to check here · PROVED conditionally in §§1 and 5, awaiting 0.** An overlap bound at high attenuation would give a finite threshold. Crossing it once would force a full gap. The local start on J identifies one signed combination of ordinary graph coefficients for the actual stress, with its color factor removed, and derives the two successive scale changes without differentiating a running-coupling asymptotic. The sign, the overlap bound and the crossing are all open. No endpoint moves. The minimum entry, H and M taken together are equivalent to the gap on the stated detector hypotheses.

# 2533 · What to run for the Yang–Mills mass gap

## 1. What wins and what would change the choice

### 1.1 The contract and the witness

CITED · [Arthur Jaffe and Edward Witten, §4 and footnote 1, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), also pp. 5 and 12. Local copy `ym4d-plan-2533/public/clay.pdf`. In this packet `LANE` is the staged hard-route directory at `968a26ff1` per the footer. Bare note names are in `LANE/library/`. `N` means `_releases/OpenAI-YM-20261104/lean/YangMills/`. Names under N have extension `.lean`. `PM` is `N/PerturbativeMatching/`. Numbers after a file name are lines.

CITED · `LANE/GOAL.md:22–24` selects **all** of `cmtev-contract-r8.md` §0, beginning at line 32. The SHA-256 of the entire staged file matches the pin. Its lines 38, 61–116 govern the group convention and completion. The selected section ends at line 231. Section 0 of `cmtev-skeleton-r1.md` is superseded. Keep its route distinctions at 89–99. `assembly-status.md:1–7` is historical. `test-registry.md:23–30` includes earlier versions of the rules. Use the present brief and `LANE/FINISH.md:69–71,2599` for checking.

ARGUED · For every compact simple group, working with compact connected groups of nonabelian simple Lie algebra including central quotients, require one pure theory on four-dimensional flat space. Require the full Wightman properties or reconstruction to them, unique vacuum, cyclic joint gauge-invariant fields corresponding to curvature and covariant-derivative polynomials with justified renormalization and mixing, and short-distance Yang–Mills matching including stress and the operator products. On that same representation require
\[
             0<\inf\operatorname{spec}(H_{\rm phys}|_{\Omega^\perp})<\infty .
\]
The number can depend on the group. Neither an isolated first particle nor uniqueness of all scaling limits is required. The lane works to every finite perturbative order for (S). Clay specifies no particular order. Keep the finite-order deferral at r8:88. This plan leaves existence, full identification and the gap open.

ARGUED · Use the **November matched Wilson family**. It has a precise way to ask about one Ward-normalized field at all distances, in a specified vacuum. This is valuable even if the long-distance result is negative. Start with defining SU(2) for work using the microscopic density. It makes a short computation plausible and has a nonabelian interaction. Keep proofs for arbitrary simple Lie algebra whenever possible. The detector, angular estimates and the target comparison do not use the center. This matters even for SO(3), quite apart from the exceptional groups. No reduction to SU(2), uniformity in rank or transfer among global forms is assumed.

CITED as hypotheses only · Fix a simple matrix group as in N/Geometry:16–45, a `Wilson.Construction`, one `MatchedRun` for it, a strictly increasing period sequence, its returned refinement and the selected character of that hierarchy. In SU(2) use product Haar probability with action \(\beta\sum_p(1-\operatorname{Re}\operatorname{tr}U_p/2)\), one orientation per geometric plaquette. Use the matched trajectory. Mesh limit at fixed period, refined period limit, then any train separation and character localization needed to realize selection, then any physical difference quotient, all before changing the final physical time. Never use a ratio of mixture averages in place of a ratio in the selected phase. See N/PerturbativeMatching:17–53, CorrelationHierarchy:24–49,117–152,177–197, N/StressTensor:57–91, and `plan-2524-D-astra63.md:13–29,226–255` with the check at `plan-2524-D-astra63-check.md:249–264,458`. Base declarations are premises. No verification or replay of the base.

### 1.2 Measurements and decisions

DEFINITIONS · Use time coordinate 0 (last in N), the Minkowski stress \(T\) of this phase and
\[
 W_{ij}=\partial_i T_{0j}-\partial_j T_{0i},\quad i<j\ \text{spatial}.
\]
Write \(\nu\) for the sum of the three positive vacuum energy measures of the curls at one spatial point, in the sense of positive imaginary separations. For \(t>0\) write
\[
 C(t)=\int e^{-tE}\,d\nu(E),\quad Y(t)=t^{10}C(t),\quad
 d(t)=\log\frac{C(t)}{C(2t)},\quad d_*=10\log 2 .
\]
Natural logs throughout. Equivalently take the negative sum of the Euclidean curl pairs on the time axis. The two mixed stresses give the minus sign. An overall positive normalization of C cancels from d. The Maxwell value \(Y_0=Y(0+)>0\) is the short-distance normalization. Treat an identically vanishing curl separately by the hole theorem below.

CHECKED · Opus 5.5 in row 2529, `plan-2524-D-astra63.md:21–44,226–270` and its check:458, gives the positive reading, and \(d\ge6\log2\) when C is nonzero. Opus 5.5 in row 2525, `next-plan-2524-astra63.md:398–453` and its check:253–320, verifies the step we need. If the curl has no weight through energy \(a/2\), the **whole** phase has gap at least \(a/16\), under those hypotheses. The compact rotation action on all words, causality, boosts and cyclicity are essential. The selected trace test supplies nontriviality. No appeal to density of states created by the three curls.

DEFINITIONS · The cost of changing direction, with the overall decay divided out, is
\[
 A(t)=\log\frac{C(t)C(3t)}{C(2t)^2}.
\]
For the vectors of curls at heights \(t/2,3t/2\), this is minus the log squared normalized overlap. In the direct sum of the three energy representations the vectors have functions \(e^{-tE/2},e^{-3tE/2}\). Equivalently it is the log of one plus the relative variance of \(e^{-tE}\) under \(e^{-tE}d\nu/C(t)\). These vectors need no sharp point field on excited states.

**Proposed inputs · GUESSED on the matched law.** Use a common witness throughout.

* **J** seeks \(Y(t)/Y_0=1-a/\log(1/t)+o(1/\log(1/t))\) with \(a>0\) in fixed physical units. The minimum needed is **one** \(d(t)>d_*\). The asymptotic sign gives such a time since \(Y(t)<Y_0\) and one can telescope back towards zero. The sign at this order is a way to pay entry. A higher-order sign could also pay it.
* **H** asks for
\[
 h_k=\sup_{\,2^k\le d(t)<2^{k+1}}\frac{A(t)}{d(t)},\qquad
                 \sum_{k\ge0}h_k<\infty .                         \tag{H}
\]
Empty suprema are zero. This only prices the **largest** change of direction at each level of attenuation. It asks for no bound on how many physical times occupy a level. A phase that stays radiative can pass H.
* **M** asks for escape from bounded intermediate values. For every \(d_*<l<L<\infty\) find an integer \(n\ge1\) and \(\delta>0\), depending on the window and the theory, such that
\[
 l\le d(t)\le L\quad\Longrightarrow\quad
        \max_{1\le j\le n}\{d(2^jt)-d(t)\}\ge\delta .             \tag{M}
\]
No monotonicity at each doubling. **If H is paid, only one finite window needs to be crossed**, from an actual entry above \(d_*\) to the threshold from H. A direct overshoot of that threshold is sufficient. Without H seek the uniform statement for each bounded window. Even a proof giving this increase only in a right neighborhood of \(d_*\) for all visits, including late returns, buys a defined part of the crossover.

PROVED in §1.3, pending 0 · H together with unbounded d is equivalent to the gap under the stated detector hypotheses. J and M give the unboundedness. H can be paid while M fails in the presence of radiation, and M can be paid while H fails with an extremely thin soft spectrum. **The package earns no progress as a reduction.** Even the minimum entry, M and H together are of gap strength. What makes this worth a run is a finite calculation for the entry and two physically different inequalities, with an explicit finite stopping level if H lands.

### 1.3 What the two scale estimates actually cost

PROVED · Here is the argument for 0 to check. It also gives a quantitative target for the last run. Write \(f=\log C\), \(\mu=-f'\) and \(m_W=\inf\operatorname{supp}\nu\) in energy. Differentiation on \(t>0\) costs polynomial moments against an exponential and is legitimate by finiteness at \(t/2\). Thus \(f''\) is a variance, \(\mu\ge0\) decreases, \(d(t)=\int_t^{2t}\mu(u)\,du\) and \(d(ct)\le c d(t)\) for \(c\ge1\). Also \(\mu(t)\to m_W\). Indeed bound C above by \(C(1)e^{-m_W(t-1)}\) for \(t>1\), below by a positive constant times \(e^{-(m_W+\epsilon)t}\) for each \(\epsilon>0\), then use the limiting average of the decreasing derivative. Hence
\[
                      d(t)/t\ \downarrow\ m_W .
\]

Put \(B(t)=2d(t)-d(2t)\). The same averaging proves nonnegativity. A second difference of f at equally spaced points integrates \(f''\) against the tent with slope one on the left and minus one on the right, zero at the ends. Consequently
\[
  0\le A(t)\le d(t),\qquad
 B(t)=2A(t)+[f(2t)+f(4t)-2f(3t)]\le 2A(t)+A(3t/2).             \tag{1}
\]
The last two tents are concentric at \(3t\), of half widths \(t\) and \(3t/2\). This is why the one angle with sites at \(t,2t,3t\) suffices.

For \(2^k\le d(t)<2^{k+1}\), \(k\ge0\), set
\[
 e_k=2h_k+2^{-k}+\sum_{i=0}^{k+1}2^{i+1-k}h_i .
\]
As \(d(3t/2)<2^{k+2}\), the case below one costs at most \(2^{-k}\) in the ratio, and the other cases are included in the sum. Thus \(B(t)/d(t)\le e_k\). Under H, \(\sum e_k<\infty\) by summing the geometric columns. Choose K with \(e_k\le1/2\) for all \(k\ge K\). **A witness to \(d(t_0)\ge 2^K\) now suffices.** At \(t_j=2^jt_0\) we have \(d(t_{j+1})\ge(3/2)d(t_j)\), hence at most two visits per level. The exact update of \(d(t_j)/t_j\) multiplies it by \(1-B(t_j)/(2d(t_j))\). As \(\log(1-z)\ge-2z\) for \(0\le z\le1/2\) by integration,
\[
 m_W\ge \frac{d(t_0)}{t_0}\exp\left(-2\sum_{k\ge K} e_k\right)>0. \tag{2}
\]
Use every \(a<2m_W\) in the checked hole implication, giving \(m_{\rm phys}\ge m_W/8\) by supremum. No upper mass estimate, selected threshold state or numerical K is needed. Selection of K and then a time is after fixing the witness. An existence proof without an effective K needs M with its quantifiers intact.

Conversely a gap forces \(m_W>0\) and unbounded d. It implies H even with almost invisible spectral weight arbitrarily near the lower edge. For all large t we have \(m_W\le\mu(t)\le2m_W\), and
\[
              A(t)\le t(\mu(t)-\mu(3t)).
\]
For all sufficiently high levels, every visit is at such a time by the finite ultraviolet limit of d and continuity elsewhere. The entire \(k\)-th supremum is at most
\[
 \frac{\mu(2^{k-1}/m_W)-\mu(3\cdot 2^{k+1}/m_W)}{m_W}.
\]
Each of the corresponding intervals lies within four consecutive dyadic intervals, so their total variation sum is finite by monotonicity. The remaining \(h_k\le1\). This proves the converse, without a threshold regularity hypothesis.

Here is the precise role of M. If \(d(t_*)>d_*\), choose l between them. For any finite \(L>d(t_*)\), repeated use of M at successive higher readings exits the interval through its top in finitely many steps. For (2) take \(L\ge 2^K\). For the converse, watch the waiting time. Times in the strip are bounded below by some \(\tau>0\) because \(d(0+)=d_*\). If \(t\ge\tau\) is in that strip, a single future large spike can serve all earlier visits by sampling on \([s/2,s]\) when \(d(s)>2(L+1)\). This alone gives no uniform waiting time for *later* visits. In particular **we use only the forward implication from M and entry to unbounded d**. A gap itself does imply M, since then all visits are in a compact time interval and a common sufficiently large doubling sends them above \(L+1\). There is no assertion of a converse from occasional spikes to M.

PROVED · In fact H either allows bounded d or, if d is unbounded, forces a gap. Bounded d makes H immediate. A bounded d need not make \(Y\) stay positive at large times. For example a power tail with a higher exponent than ten gives a dip yet bounded d. A renaming of the old late-time measurement would lose this distinction.

### 1.4 Where the measure enters

PROVED, conditional on the checked measurements · Work on one **fixed** diametric cut X. Let \(p_r=\mathbb E[Q_r\mid X]\) be the three-component prediction of a curl mark at positive height r with the same selecting train on the positive side, following `plan-2524-D-astra63.md:226–255`. Use the same train for all heights. Round the heights consistently and reflect exactly. For each fixed finite list the cross terms satisfy
\[
              (p_r,p_s)\ \longrightarrow_* C(r+s).               \tag{3}
\]
Indeed reflection and independence given the two rows give the reflected word even for unequal heights. The stations can be fixed relative to the cut, beyond every central point. Only the central pair changes in the limiting train factorization. Its signature is translation invariant and its separation is \(r+s\). The common squared train weight therefore selects the same character for every pair. Real spatial differences of the mixed stresses at fixed physical displacement, followed by the displacement limit as in the cited construction, produce the two curls. The inner product sums over components. This proves (3) by the same hypotheses as the equal-height case, without a limit of conditional densities on a continuum cut.

At a finite stage take \(p=p_{t/2},\,q=p_{3t/2}\). With the index z consisting of a random cut and a component, integrated against cut probability times counting measure, put
\[
  J_2(p,q)=\tfrac12\iint |p(z)q(z')-p(z')q(z)|^2\,dz\,dz'.
\]
Expanding gives \(\|p\|^2\|q\|^2-| (p,q)|^2\). The log of \(1+J_2/|(p,q)|^2\) tends to A by (3) and positivity of the limiting denominator. Only the iterated limit is meant, with ratios taken where defined. Hence the object in H has a Wilson test with **two independent cuts in the same law**. Large loss of norm with almost parallel predictions is cheap. Rare cuts on which the direction changes can be expensive. Merely bounding the two norms loses the subtraction. For M one wants an actual loss of norm after the direction changes are paid. Equation (1) makes \(d(t)-B(t)=d(2t)-d(t)\) the one-step balance. No proof of either required estimate follows from (3).

PROVED · Useful adversaries live already in the positive spin-two formula of `plan-2524-D-astra63.md:21–29`,
\[
 C(t)=\int s\,d\rho_2(s)\int_{\mathbb R^3}
 \frac{|k|^4}{2\sqrt{s+|k|^2}} e^{-t\sqrt{s+|k|^2}}d^3k .       \tag{4}
\]
These are tests of arguments, with no claim of full theories. For \(d\rho_2=ds\), rescaling gives exactly \(Y_0\) constant up to normalization. H passes, M is vacuous and entry fails. For both tests below multiply the unit density by \(g(s)=1-c/\log(e+\sqrt{s})\), \(0<c<1\). This gives J with \(a=c\), also after the additional low-mass suppression below. To see it, set \(s=u/t^2,\ k=z/t\). The positive rescaled weight integrating out z is integrable at infinity by exponential decay and bounded by a constant times u near zero. On \(u\ge t\), \(\log(1/t)/\log(e+\sqrt{u}/t)\le2\), with limit one. On \(u<t\) the cost is \(O(t^2\log(1/t))\). An extra \(e^{-1/s}\) changes the first region by at most \(t\) in the multiplier and the same small region bound suffices.

* With g alone, \(1-c\le g\le1\), so d is bounded. H holds and M fails by actual entry. This tests a finite early gain followed by persistent radiation.
* With \(g(s)e^{-1/s}\), d tends to infinity but there is no hole. Indeed after \(s=t^{-2/3}u,\ k=t^{-1/3}z\), the exponent is \(-t^{2/3}(\sqrt{u+|z|^2}+1/u)\). Its negative divided by \(t^{2/3}\) has positive minimum b. The upper bound factors out \(e^{-(t^{2/3}-1)b}\) and retains one integrable exponential. Any neighborhood with cost below \(b+\epsilon\) has a fixed positive integrated prefactor apart from the overall power of t. Thus \(\log C(t)\sim-bt^{2/3}\). Compactness of the visit times now gives M. H fails by (2). Even an arbitrarily fast fall relative to every power can be misleading.
* A shifted lower edge with density \(g(s){\bf1}_{s\ge s_0}\) for fixed \(s_0>0\) passes all three by the same small-region argument and the positive threshold. Adding any fixed nonzero free component to a massive spectrum restores a soft tail. A stress blind to that component fails the all-field rotation premise. A mixture of phases and a decoupled spectator are distinct failures.

ARGUED · In weak 4D U(1) with a radiative limit expect failure of entry or escape. No rigorous phase diagram is used here. Compactification, an ordered thin slab and five-dimensional SU(2) change the four-dimensional orbit or the powers in (4). A twin with several vacua must first exhibit the same selection and stress action. No toy here separates inputs *on the Wilson class*.

### 1.5 Order and cost

ARGUED · All jobs at **maximum effort**, one fresh author per wave. The commissioned physics authors run on the Mini. Keep the Claude checks off that allowance. Use a fresh checker instance with an independently developed derivation. A different name on a duplicate derivation is insufficient.

| Order | Model | Body | What a checked answer changes |
|---|---|---|---|
| 0 | Claude Opus 5.6 | 0 | Confirm or correct this decision and §5, including the scope of the dispatch screens. No reliance on 2532. |
| 1 | gpt-6.3-astra | J | Complete the first attempt. Settle the sign on the matched theory, or take the minimum finite entry. |
| 1c | Claude Fable 5.2 | C | Reconstruct the measured coefficient or the direct strict inequality. Separate perturbative data and errors. |
| 2 | gpt-6.3-astra | H | Rule out an arbitrarily thin soft tail carrying away all the observed attenuation. If possible give a usable K. |
| 2c | Claude Opus 5.5 | C | Test summability over the entire level sets, rare configurations and the cost of a delayed change in the dominant mass. |
| 3 | gpt-6.3-astra | M | Establish actual growth across the required range. With checked entry and K, pay just the finite crossing. |
| 3c | Claude Opus 5.6 | C | Check the action estimate, time range, uniform waiting time and compatibility of all choices. Test a delayed return to radiation. |
| 4 if earned | Claude Fable 5.2, or Claude Opus 5.5 if Fable diagnosed | P | Repair one named failure with a specified surviving estimate and changed assertion or argument. |
| 4c | gpt-6.3-astra | C | Check the repair and the restored consumer, including its decision consequences. |

Use an author different from the damaged result's author and from its diagnosing checker for P. If repairing a planner result diagnosed by 0, use Fable. Run the optional repair author on the Mini as well. Give every result its check even on exhaustion. Reserve checker capacity before releasing the author. After 0 clears the packet, start H when J files and overlap with 1c. If independent, start M on its unconditional window brief once H files. Prefer the finite version if 2c can provide K in time. No unchecked result goes into the next prompt. If two independent witnesses differ, give the next author the checked common restriction if available, otherwise keep the jobs independent. Stop new authors at the first interrupt in §3. No presumed reset hour. Reserve time before the **26 December** reset, including for checks. No concurrent Lean jobs or concurrent heavy numeric jobs across the Mini, including any outside worker. Paper work can proceed during the compute queue. No Google slot needed.

### 1.6 Why this allocation

ARGUED unless marked · I ranked routes by distance from an actual Wilson estimate, coverage of the vacuum Hilbert space, what a massless control would expose, and how much can be decided in one return.

1. **Start with a measured UV sign that matters to the proposed dynamics.** [Y. Schröder, M. Vepsäläinen, A. Vuorinen and Y. Zhu, §4.3, (4.9)–(4.10)](https://arxiv.org/pdf/1109.6548#page=9) give a negative relative coupling-squared correction to the vacuum shear coefficient in their conventions (CITED, `ym4d-plan-2533/public/shear.pdf`). This suggests a sign. Identifying the measured Euclidean observable still requires a proof. Their tensor projection, the continuation, scale, color normalization and subtraction matter. A sign that initially looks like a tiny UV effect can activate M. That gives J a use even before the full short-distance program is done. The all-order vanishing of the two-zero-momentum tensor, checked by Fable at `plan-2524-U-astra63-check.md:728–745,837`, is a formal result. It neither measures the sign here nor bounds long distances. I would take J over another formal cancellation or a replay of the base.
2. **H and M separate two failures which a small value of C conflates.** Row 2529's confirmed two-point counterexample distinguishes a late dip from D. Row 2527's confirmed lower bound (22)–(23) is conditional, and its single-link attempt fails. See `plan-2524-I-astra63-check.md:592` (Fable) and `plan-2524-D-astra63-check.md:82–91,337–353,458` (Opus). H is insensitive to an overall exponential in C through A alone. It can test fading overlap with an extremely light component. M must exclude an actual radiative plateau even at small amplitude. Neither asks for the nonlinear soft triple, a rare response at the same energy radius, or an absolute late dip. The elementary spectral controls in §1.4 make it unwise to run only one. The highest risk is that no estimate on the Wilson law will distinguish a steep crossover from a transient one. That is the reason to cap the experiment.
3. **The whole-space consumer changes the comparison.** The R and T route still needs further hypotheses on operator compressions and domains. See Opus at `next-plan-2514-astra63-check.md:88–110,295`, Astra at `plan-2514-repair-T-fable-check.md:207–225,293–303` and `test-registry.md:52–53`. In this plan an actual exponential lower spectral edge in the curl is enough by 2525. A scalar gap from the Sussman–Alpöge trajectory would still need the full-field step of r1:97. Exact blocking at a new matching scale would have to control the complement. [Arshid Shabir, Bobby Eka Gunara and Mir Faizal, abstract](https://arxiv.org/abs/2612.30552v1) make the conditional nature of that requirement explicit. The 21 December scan's two-lag comparison and its directional correction, `prior/arxiv-scan-2026-12-21-astra63.md:41–69,413–455`, are useful ideas. I would keep the loss in one observed direction and test it on the **physical** semigroup. No scan assertion is assumed. The proposed resampling test at line 427 still needs a long Wilson predictor and a sharp cancellation of cross terms. It would also need review against the specific resampling and seed gates.
4. **Lattice and pressure alternatives stay live.** A Bałaban-style full flow into a controlled strong measure would be a decisive second route. No matching terminal action is in hand. `FINISH.md:73,2603–2604` gives the weak existential level \(y_F>2^{2800}\), the checked effective-action examples with no handover, the bare SU(2) electric and loop bounds through \(19/20\), and the later full \(|\Phi_2|<1/1000\) through \(0.8165\) for even cubes \(D\ge10^9\), conditional on the walk inputs. Keep the \(0.816009490\) rectangular result with its own scope. The electric bound leaves the neutral sum. The sign after bond moving in `opus56-attempt.md:25–52,61–68,123–143` is **unchecked and open**. Even its proposed scale argument has an unpaid ultraviolet carry. No decision here uses its guides to exclude a step. I would change priority for a checked sign mechanism with physical rate and carry, or a compatible effective-action handover. I would not send a new direct seed attack on a current model.
5. **No default rerun on pressure or noise.** Opus at `plan-A-astra63-check.md:251`, Fable at `plan-B-astra63-check.md:756`, Opus at `plan-F-reopened-astra63-check.md:444` and `prior/openai-dec-methods-astra63-check.md:474` leave the physical pressure ceiling, exit and retained cost unpaid. F stays open after reopening. A noise filter can discard physical information even when the full field has a gap. A weak-field expansion, small torus twist, center-only flux, large-rank limit or compactified semiclassics each needs an independent passage to the neutral full theory at finite rank in infinite four-space. I would reverse the choice for a controlled passage of that kind. I give no rejection force to the inventory's historical labels. See `gap-obstruction-inventory.md:125–140` on overextended exclusions. The thin-set and numerical controls there do not decide all block methods.
6. **Parallel work worth comparing.** The outside snapshot is present under `_astra-thread/research/mass-gap/ym4d-20261215/followup/`, `ebda75aab` per footer. CITED for proposals only, **unchecked**. The earlier review, `FINISH.md:2595–2596,2605`, does not cover these December 21 returns. The closest competitor is `out145.md:5–30,118–123`. It asks that a positive fraction of the integrated observation weights lie in a strip of width proportional to the square root of the wait. That could test spatial spreading without an absolute late signal. It needs common control over ordinary lists and a lower bound for a particular observation representation. H tests one selected curl, with an upper bound involving only overlaps fixed by the physical two-point law. A concentration mechanism on the actual law that survives phase selection would change my ranking. The balanced curvature of log **trace** at three circle lengths in `ten145.md:5–16,151–159` also cancels an energy shift. Its short-circle price and rectangle test are still requested. `theta145.md:5–24` needs a heat ratio and a translation test. `ten146.md:136–140` explicitly leaves the signed cancellation and short-circle comparison open. `heat144.md:1–24` proposes a *lower* heat estimate in a weak regime. None of these author statements supplies an input I use, or a reason to terminate a branch. Leave that independent allocation alone.

## 2. Verbatim send texts

ARGUED · Send each block intact between the owner's frame and the fixed appendix and logistics. The footer binds PLAN to this packet and its files, LANE and N as in §1, INPUT and BRIEF to the one return and its actual assignment, and, only for P, ORIGINAL and FINDING to the original assignment and the checked, precisely stated defect with the proposed change. Include prior **checked** inputs if relevant, separately from earlier assessments. A threshold or restriction proved in a checked input travels in that file. No new mathematical instructions from the lead are needed.

### 0 · Check the decision and the first return

~~~text
Give the one maximum-effort non-author check of PLAN, including §5. Decide which runs can safely start for the full Jaffe–Witten problem. Derive your verdict directly from the primary files and a different argument or data path before consulting earlier assessments. Take the named base statements as hypotheses. Do not verify or replay the construction.

Reconstruct the field, phase, time units and limits. Check the curl detector at exactly the imported scope. Check the angular identities, moving suprema, summability, constants, visit and waiting-time arguments, (2), the necessity directions, all examples and the mixed-height reflected Wilson realization. Test an invisible light state, a smoothed threshold with no first atom, and a long but temporary decline. Look for a false converse or a hidden form of I or D. Check each claim of §5, including normalization, rotation and Ward signs, any representation argument, the actual graph and frame hypotheses, passage to measured derivatives, the first missing coefficient and every asserted consequence. Recompute exact proof inputs in Lean under the appendix. A citation is not a computed coefficient.

Check the source readings that affect dispatch and the exact applications of the gates, old counts, return tests and interrupts, including whether any proposed estimate merely reopens a spent line. For each proposed adverse use give the exact predicate, scope, evidence and a kernel statement where possible. Leave the route alive if the bar is unmet. Give a claim register with HOLD, FAIL or OPEN, first unsupported line, least justified correction and what can be sent as written even if another item fails. Separate any new proof of yours that would itself need a check. No priority or novelty judgments.
~~~

### J · The first physical decrease

~~~text
G1' Interface — turn the vacuum shear correction into a signed change of the Ward-normalized momentum curl measured in one physical phase. A free Maxwell stress must give equality. The missing transfer is from the calibrated stress coefficients to this actual reading with an error smaller than the asserted change.
G2 — a finite physical sign and its short-distance coefficient. No seed, low block, cylinder cost, late dip or soft triple. No further formal zero-momentum cancellation as a substitute.
G3 — no fixed physical box or assumed crossover length.

Settle the first strict decrease that could start PLAN's mass-gap argument. Fix one November matched pure Wilson witness, one refinement and its selected phase as in PLAN §1. Prefer a proof for every compact simple group. Defining SU(2) is the first full test if group data matter. Use its own stress T, time index 0, W_ij = ∂i T_0j − ∂j T_0i. C(t) is the sum of the three positive curl two-point Laplace readings at Euclidean time t and zero spatial displacement. Y(t)=t^10 C(t), Y0=Y(0+).

Prove Y(2t)<Y(t) at even one physical t>0, with a rigorous error. In particular settle if Y(t)/Y0 = 1 − a/log(1/t) + o(1/log(1/t)) with a strictly positive, in fixed physical units as t decreases to zero. Determine the physical coefficient or settle its sign if possible. This can come from any mechanism. Tell us if it gives a strict increase of log(C(t)/C(2t)) on a subsequent range. The point is to start an estimate which a radiative fixed point alone cannot start. No assumption about a late dip or gap.

PLAN §5 is the first attempt. Use only what check 0 confirmed. The public shear calculation of Schröder, Vepsäläinen, Vuorinen and Zhu (1109.6548, §4.3) is a prediction, with its own conventions. Account for normalization, allowed mixing, separation, scale changes and remainder at the order used. Do not infer a derivative sign by differentiating a little-oh estimate. Do not replay the base. Keep an imported matching statement explicit and distinguish an ordinary graph value from its identification in the measured theory.

Limit work explaining obstructions to about a fifth of the run. Begin with a cheap falsifier, with criterion fixed first. A nonzero change for the free scale-invariant control, or a claimed physical change produced solely by a permitted relabeling, breaks the argument. Include a numerical guide with its direction, never as proof. If the sign fails give its genuine scope. If the full answer resists, prove a missing input to the first unevaluated physical term. Stop after two unpaid reductions, at an unchanged residual, or on a counterexample at the exact scope. Count this as at most the second ordinary J attempt. Report the first unpaid step, consumer, and both implications of any claimed weakening on the actual class.
~~~

### H · The change in the transmitted state

~~~text
G1' Interface — bound the change in direction of a reflected Wilson prediction per unit of large attenuation, including rare cuts. A soft continuum with weight exp(−1/s) at squared mass s near zero must defeat the bound. Radiation with bounded attenuation may pass. The handover is from one finite large loss to a positive lower spectral edge.
G2 — an upper bound on change of direction, independent of any entrance or escape claim. No low trace, seed, BI, H4, absolute covariance-decay target, resampling gap or ordered stress triple.
G3 — no fixed physical side or assumed matching scale.

Prove or disprove (H) of PLAN §1 on a November matched pure Wilson phase. Use defining SU(2) first if useful. Keep one run, refinement and selected character and that theory's Ward stress throughout. For time index 0, C(t) is the sum of the three positive vacuum two-point Laplace readings of ∂i T_0j − ∂j T_0i at Euclidean separation t and zero spatial displacement. Use natural logs. For all physical t>0 set
  d(t)=log(C(t)/C(2t)),  A(t)=log(C(t)C(3t)/C(2t)^2).
For each integer k≥0 take the supremum h_k of A(t)/d(t) over 2^k≤d(t)<2^(k+1), zero if empty. The target is sum h_k < infinity. A zero detector needs its own exact proof. The cut and spectral versions are in PLAN. You are free to replace this target with an estimate that pays its actual use at a stated price.

Why this matters — a very small two-point reading can be followed by a change of the states carrying it. Such changes could cost all of the inferred gap. We need to bound that cost only at high attenuation. No assumption that high attenuation is reached. Give a usable sufficient level if you can. A proof that d stays bounded on an actual witness would settle H there and obstruct this witness's gap. Do not assume a lower spectral edge, a particle, a regular edge density, or access to excited-state operator bounds unless established.

State which inferences survive Maxwell, weak 4D U(1), weak 5D SU(2), a thin slab, a coexistence twin and a hidden spectator, only where the hypotheses apply. Limit work explaining obstructions to about a fifth of the run. Begin with a cheap falsifier with a predeclared direction and a numerical guide. Check radiation, arbitrarily thin gapless weight, a massive continuum without a first atom and a small later component. A failing example must meet the hypotheses of the claim it tests. One large ratio at a finite level cannot refute summability. Protect the phase, supremum over physical times and limit order. Concentrate on what the action or underlying theory proves, including any first uniform improvement on A≤d with an identified cost in the series. Stop if the only remaining advance after two reductions is a renamed residual, if a needed premise already assumes the desired edge, or at an exact counterexample. State what survives and the first missing estimate. Give both directions of any claimed comparison. No base verification.
~~~

### M · The physical crossover

~~~text
G1' Interface — decide whether a finite range of excess attenuation can trap the actual four-dimensional Wilson stress response. A transient excess returning to Maxwell or radiative U(1) scaling must defeat uniform escape if the excess has a finite maximum. A mixture of coexisting vacua is not the selected phase. A hidden translating spectator breaks the full-stress premise.
G2 — the requested inequality is growth across bounded intervals of a dimensionless ratio. No low block, trace sandwich, BI, H4, late absolute dip, rare three-point response, general resampling bound or seed restatement.
G3 — leave physical lengths and the point of crossover free.

On one November matched pure Yang–Mills Wilson witness with its own refined selected phase, prove or disprove the following inequality. Work first in defining SU(2) if necessary. Let C(t) be the sum of the positive curl two-point Laplace readings of the Ward stress at spatial coincidence and Euclidean time t, W_ij = ∂i T_0j − ∂j T_0i, time index 0. Set d(t)=log(C(t)/C(2t)) and d*=10 log 2 in natural logs. For each fixed finite window d*<l<L prove there are n≥1 finite and δ>0 such that at every physical time with l≤d(t)≤L,
  max over 1≤j≤n of [d(2^j t)−d(t)] ≥ δ.
A strict increase at each doubling is unnecessary. The waiting time can depend on the window. If a checked entry time and a checked sufficient threshold from H on the same witness are supplied, just reach that threshold at one time. If only the threshold is supplied, a direct crossing also suffices. Otherwise seek the displayed window statement, including an actual entry d(t)>d* if available. Empty windows alone do not give a starting value.

Why — this is where the dynamics of pure Yang–Mills must exclude a transient fall into a new radiative regime. One bounded crossing can complete the argument when its ends have been paid for. A perturbative sign with a remainder valid only near zero cannot do this job on its own. Use only checked parts of PLAN or named hypotheses of the construction. Protect phase selection and all physical limits. Prove a different sufficient input if better. If the full step resists, prove a uniform rise on a nonempty specified subrange with its waiting time and say exactly which larger crossing uses it.

State which inferences survive Maxwell, weak 4D U(1), weak 5D SU(2), a thin slab, a coexistence twin and a hidden spectator, only where the hypotheses apply. Limit work explaining obstructions to about a fifth of the run. Begin with a cheap falsifier with criteria fixed before testing, including a numerical guide with the direction stated. Challenge any proposed mechanism with a massive component plus a radiative tail, a thin soft tail and coexistence. Apply a control only at its true scope. A single failed waiting time cannot refute the quantifiers. Do not presume the sign of any Wilson covariance. Stop at an exact failure or after two reductions leaving the same unpaid crossing. Report the first missing dynamical estimate, any counterexample, both directions of claimed comparisons and how a success meets the full-space consumer. No base replay.
~~~

### C · One check of an author return

~~~text
Give the one maximum-effort check of INPUT against BRIEF for PLAN. Work out a verdict from the primary sources before reading earlier assessments. Use a genuinely different derivation, implementation or data path. Check the claimed advances line by line. Identify which hypotheses are imported, which are actually paid, which implications go both ways, and whether the outcome is useful in the same phase with the same limits. Do not replay or verify the base.

For J test the sign, order, first surviving graph contribution, Ward normalization, projection, scheme dependence, actual errors, dyadic entry and scope of any growth statement. For H test the prediction overlap, subtraction, tails, visits to a level, supremum and summability, threshold and implications in both directions. For M test the absolute versus relative readings, quantifiers of every visit and wait, a delayed return to radiation, nonempty entry, and compatibility with the threshold. For a repair or a proof originating with a checker, check the exact new assertion, the defect it is to remove and the original consumer. Apply only the relevant parts.

Try to falsify each load-bearing assertion at its stated scope. Redo any proof computation with your own kernel encoding and report the trust boundary. Check guides only as guides. For every decision-bearing use, including a failed method, pin the exact text, scope and application, state it in Lean where possible, and check it at this same effort. Test the round count, K labels, repair eligibility and any claimed strict weakening. An unconfirmed obstruction rejects nothing. Give a claim register with HOLD, FAIL or OPEN, first unsupported inference, least repair, first unproved physical step, exact permitted use and dispatch consequence. Separate your own new arguments for later checking. No novelty or priority verdict.
~~~

### P · One repair across the allocation

~~~text
G1' Interface — restore the exact implication in FINDING using its specified change to the failed assertion or method and preserving its surviving estimate. Test against the recorded failure at the same scope.
G2 — the only assigned inequality or handover is ORIGINAL with the change in FINDING. Keep its exclusions. No replacement by a low block, seed, BI, H4 or equivalent unpaid condition.
G3 — no uncalibrated physical length or crossover coupling.

Give the single repair of ORIGINAL identified by FINDING. The reason to spend this slot is the specific consumer that the corrected step would now serve. Use the original witness, scale, quantifiers and controls. Restore the conclusion at the stated inputs or prove a sufficient substitute and justify its cost. If the defect is in PLAN, recover the affected implication and identify exactly which jobs it supports.

Limit work explaining obstructions to about a fifth of the run. Begin with a cheap falsifier of the corrected claim and a positive control. Record criteria and a numerical guide with its direction before the proof. Do not repeat a counterexample at wider scope than it supports. Stop at a counterexample to the repair, a repeated unchanged failure or two reductions leaving the same unpaid input. Report what survives, the first open step, both implications of any claimed relaxation and whether the exact defect is repaired. No base replay, credit or novelty rulings.
~~~

## 3. Decision rule after the returns

ARGUED · These are the applications for check 0. Pins are `FINISH.md:69–71,2426,2431,2599,2607,2633–2640`, `cmteq-owner-decisions-neon.md:65–71`, `test-registry.md:25–27,51–53`, r8:50–59, `next-plan-2524-astra63.md:206–217` and its check:450–504,839–849. Apply one top-effort different-model check under the owner's instructions and row 2491. Do not silently revive an older check count. The local record is read-only.

For the screen, the **governing J inequality is entry**, necessary under a gap by §1.3. A gap need not give the predicted ultraviolet coefficient in a comparator. For example removing only a bounded low interval from constant spin-two density gives the positive edge and a correction of order \(O(t^4)\) as in §5.4. Treat the particular coefficient as J's opportunity and failure to prove it as no adverse test of entry. H and M separately are necessary on the stated nonzero detectors. H is automatic on bounded d, M can be vacuous. Neither alone enforces the edge. G2's trace comparisons and uniform physical-separation bounds are absent here. The combined proof would be of gap strength. This is a reason to assess the inputs individually. Use the reversal remark at `cmteq-owner-decisions-neon.md:71` only as advice, in view of `next-plan-2524-astra63-check.md:471–479`. A screen may defer a job. It cannot close a route by itself.

1. **Before releasing a proof job**, 0 must confirm its precise role and the applicable screens. The owner requested a new plan on exhaustion. The three G headers specify a source or interface, an adverse control, the G2 exclusions and free physical length. Use one current-model proof author per wave. Checks are exempt. A different variable name cannot reset a spent line. If 0 finds actual overlap, carry the history and omit any ineligible ordinary attempt. If 0 fails a joint implication, authorize only jobs it affirmatively clears on an independent consumer. Otherwise go to the earned repair or a new decision. No automatic substitution of an older proxy.
2. **Progress** requires a proved new input with a named consumer, or a checked strictly weaker sufficient input. For a claimed strict weakening W of O show sufficiency, \(O\Rightarrow W\) and failure of \(W\Rightarrow O\) on the applicable class and background, preserving the quantifiers. No credit decision is requested. Record partial theorems with exact dependencies. An equivalence or a comparator on another family earns no progress. An analytic calculation conditional on a matching axiom stays conditional. A guide cannot stop a line. A real entry for the matched stress would pay J's minimum, a bound on the series would pay H, and a checked crossing would pay just its window. None changes the bare yardstick. Report status by the existing yardstick, including the later row 2496 qualification.
3. **Combine only on intersection.** Log group, representation, trajectory, refinement, phase, energy unit, token and limit order, all extra assumptions and any dependence of constants. If H gives K and J gives entry, specialize M there. A direct threshold crossing skips any unused launch calculation. If only J lands, keep the H and M slots. If only M lands, verify a nonvacuous entry before inferring unboundedness. If H alone lands, prioritize M including direct entry. If J's predicted sign fails, the finite entry remains open unless separately refuted. A bounded d on an actual nonzero detector contradicts a gap on that witness. Failure of M or H at their exact quantifiers would also obstruct its gap. None of those by itself excludes another choice or refutes Clay. A checked physical discriminator that changes the plan interrupts before proceeding. Routine specialization already priced here needs no new meeting.
4. **Checks and adverse decisions.** One check per result including this plan with its local start, negative results and repair, before any use. Confirmations need no check of a check. A new proof or decision test supplied by a checker needs C before use, by Astra max for a Claude author or Opus 5.6 max for an Astra author. Bundle precise adverse applications into the appointed check. Pin text, scope, revision and Lean statement where possible. Until confirmed the route stays live. The lead records rejections under rule 14. If a test fails, reopen its affected items in registry order and redo under the correction before new work of that kind. No extrapolation from thin sets to whole blocks or from control data to Wilson. A disagreement about a finite-order convention requires justified scheme independence. The packet changes no standing contract.
5. **Count attempts and stop.** Use rule 13(c) literally. Two rounds of a line without a proved lemma at a named coupling in the band end ordinary attempts. No added alternative for a continuum or running-family lemma. Count §5 and J as rounds one and two conservatively. H and M each get one, with prior content overlap charged if found. H asks about variation at high attenuation. M asks about uniform escape from a bounded interval. If together counted as one line, allow only its two rounds in total. If M is counted with D, it gets at most D's remaining round. No new round on I, R, T, F, S+ or U. No decision on the unresolved R counting question is required. Record results even when the allocation ends.
6. **Repair.** K1 is an exact counterexample at the named scope. K1 against a method premise alone leaves the parent target open. K2 is a wrong, potentially correctable step. K3 is failure of a style with target open. K4 is the two-round end, leaving the mathematical question live. An unpaid estimate alone is none of K1–K3. At most one P for a checked K2 or K3, also at K4 if the last failure qualifies, requiring a concrete change, a surviving estimate and a specified consumer. Rank by restored common path first, then finite completion of a crossing, then H, then J. A failed repair ends that attempt line for this allocation. No repair of a refuted target, failed repair or unspecified open residual. No extra job on an unchanged residual.
7. **New decision.** Stop releasing authors at a checked path, a checked in-band or physical result that changes which proof to buy, a counterexample or selection conflict that changes the order, a row 2340 trigger (new top-model crux return, concrete qualifying mechanism in a scan or new row, owner target or gate change), allocation exhaustion or the December 26 reset, whichever comes first. Ordinary planned returns do not count as new-model events. Finish due checks. If H plus unbounded d is confirmed on one witness, review the whole conditional path and its (E), (F), (S), other groups and missing imports. No base work is authorized in this packet even then. If nothing lands, retain the failed methods and first open estimates and require a fresh decision. Do not renew on the strength of remaining quota.

## 4. Owner needs

ARGUED · None for this allocation. No paid access, new account, outside communication, change of machine limits or edit to the record. No dispatch has been made here. If quota shortens after 0 and only one author slot remains, choose M with the full window quantifiers. If two remain choose H then M. In either case reserve their checks first. The only foreseeable completion convention needing a later ruling is r8:88 if *all* other clauses land with the whole scope of (S) only to fixed finite order. Items 1–4 stand on their own.


## 5. First run started here · J, round one

**Status · local author only.** Independent check 0 pending. No dispatch. Same witness and assumptions as §1. No assumption about H or M.

### 5.1 Cheap falsifier set before the calculation

GUESSED · Try to extract the physical normalized shear strength from three readings \(U,V,F\) by \(U(V/F)^2\). A change of shear and external reference field units by factors z and w must multiply the three by \(z^2,w^2,zw^2\) respectively. A sign inferred from U alone is suspect. A time-dependent relabeling with a free physical stress must give zero excess at every scale. An inconsistent use of different shear units in U and F should be detectable.

GUIDE criteria · Use synthetic physical \(Y/Y_0=1-a/L\), \(L=\log(1/t)\) at 16, 32, 64, 128 and at the two subsequent doublings, \(a=0,0.3,-0.3\). Reconstruct with \(z=1+0.6/L,\ w=1-0.4/L\). Fail this implementation if the free log ratios exceed \(10^{-12}\) in magnitude or the raw U alone cannot fake a nonzero change there. For either nonzero a require both \(d-d_*\) and \(d(2t)-d(t)\) of sign a, with ratios to \(a\log(2)/L^2\) and \(2a\log^2(2)/L^3\) within 0.08 of unity at the last scale. Test sensitivity to a single erroneous extra z in F by demanding a false *positive* entry on the free control in that case. These are invented data to expose a normalization error. No decision on a Wilson sign by numerics.


GUIDE outcome · [guide.py](../ym4d-plan-2533/guide.py), [first log](../ym4d-plan-2533/guide.log), [completed log](../ym4d-plan-2533/guide2.log). First attempt stopped before arithmetic at a rejected address-space limit. The sandbox denied changing priority. The actual process already had niceness 10, checked in the program, with both thread variables set to one and peak resident memory recorded as 13942784 bytes. The synthetic criteria passed. At 128 the positive example gave ratios about 1.008 and 1.020. Raw U got the sign wrong. The extra factor in the denominator faked a free excess of about \(5.08\,10^{-5}\). No theory was simulated.

### 5.2 A Ward measurement free of unknown stress coefficients

**PROVED, conditional on the November statements as hypotheses, pending check.** Here is an input for J. There is a specific signed functional of the ordinary *unconverted*, separated, unit-reference-scale two- and three-point coefficients that gives the first correction on the measured phase. It needs no order-two stress renormalization as extra data, no unproved identification of two subtraction schemes, and no graph evaluation at a coincidence. The remaining numerical sign is open. The same argument gives more than the leading decrease if that sign is paid.

CITED · The precise premises beyond §1 are N/PerturbativeMatching:20–53, PM/Measurement:18–56, PM/Correlations:17–55, PM/Asymptotics:45–49, PM/Reference:35–45, PM/GraphCoefficients:15–49, N/../FormalConversion:13–86, N/ScalingLimits:94–114, N/FreeFields:20–56,58–110, N/StressTensor:10–34,42–49,57–91 and N/CorrelationHierarchy:177–197. For the measured unit and invariant subspace see also the argument of `next-plan-2514-astra63.md:231–246`, checked by Opus in row 2515 at `next-plan-2514-astra63-check.md:48–65`. We need only the matching and symmetry statements as given. No stress graph Ward theorem is being imported.

**Field choices.** Write e for the time unit vector, \(D_g\) for the dimension of the Lie algebra, \(J_r\) for the measured frame through weight four, \(g_r\) for the measured coupling. On the real free color frame use
\[
 P=\sum_{i<j}|F_{ij}|^2,\qquad S_{ab}=-\sum_l F_{al}\cdot F_{bl}\quad(a\ne b),
\]
including time faces in P. Each inner product uses the normalized trace metric. A quadratic polynomial at one free insertion is Wick ordered. Use the Ward action for which the frame is signed-axis equivariant, throughout.

At cutoff four the admissible polynomials are constants and linear combinations of inner products of two faces. Indeed there are no other weights except linear jets. The latter have no invariant color functional. Constraints on jets act separately per color and a fixed adjoint vector is central. At order zero the six faces per color are independent, by taking constant forms. Every invariant bilinear form on the real compact simple algebra is a complex multiple of the metric. For real and imaginary parts separately, the symmetric commuting endomorphism is scalar since its eigenspaces are ideals. A skew commuting endomorphism K satisfies \(\operatorname{ad}_{KX}=K\operatorname{ad}_X\) by antisymmetry and commutation. The right side is symmetric and the left skew, hence both vanish. The center is zero.

Consequently the signed-permutation fixed space is spanned by 1 and P. For a symmetric off-diagonal tensor family the flip characters require two faces of the form \(al,bl\). The permutations of the remaining axes make their coefficients equal. Permuting the ordered pair fixes a single common multiple of S. This uses flip symmetry on the labels, including orientation reversal. It applies in the inverse measured coordinates for every sufficiently small r. Thus for all \(a\ne b\)
\[
                    r^4 T_{ab}=u_r J_r S_{ab},\qquad u_r\longrightarrow1.       \tag{5}
\]
The limit is the stress clause of N/ScalingLimits:108–110. No smooth dependence of \(u_r\) on r is used.

The two fixed vectors \(J_r1,J_rP\) are in fact invariant under every Ward rotation. Here are the details since the frame itself is only equivariant on signed axes. Choose finitely many free separated spectator evaluations separating the cutoff-four sector by N/FreeFields:108–110, cutting down the common kernel one dimension at a time. The corresponding measured evaluations at scaled positions still separate by the full-rank minor and the all-radii limit. Both units delete a slot and so coincide. A rotated unit deletes the slot as well by covariance on the inverse-rotated configuration. The stress trace is invariant by the tensor law and independent of the unit by the centered trace test. Otherwise its centered two-point function vanishes identically, contrary to the positive amplitude. The trace and unit therefore span the two-dimensional fixed space for small r. This proves the claim. It avoids assuming that a bare scalar reading transforms correctly under rotations through arbitrary angles.

**A compact stress probe.** Take \(\chi\) smooth, identically one near 0 and supported inside the ball of radius \(1/2\). Define
\[
 v_b(y)=\tfrac13\sum_a\partial_a\{(y_a e_b-y_b e_a)\chi(y)\},
 \qquad D_{ab}(y)=(\partial_a v_b+\partial_b v_a)/2 .
\]
Antisymmetry gives zero divergence. Near the origin \(v=e\). Thus D is symmetric traceless with compact support away from both 0 and e. Expand it in a fixed basis
\[
 D(y)=\sum_\alpha q_\alpha(y)R_\alpha E^{a_\alpha b_\alpha}R_\alpha^t,\qquad
 E^{ab}=(e_a e_b^t+e_b e_a^t)/2,\quad a\ne b .
\]
Take the usual off-diagonals and the half-differences of diagonal projections against one fixed coordinate. Each latter matrix is of the displayed form by using the normalized sum and difference of the two axes as columns. The \(q_\alpha\) are constant linear combinations of entries of D.

For a family G of position moments at separated configurations, all labels at cutoff four, define linear readings as follows. Let \(U_c\) be **minus** \(c^{10}\) times the sum of the curl pairs built out of \(S_{0j}\) at \(0,ce\). The derivatives in both slots are in the displayed shape coordinates, before specialization. Put \(U=U_1\) and
\[
\begin{aligned}
 V(G)&=\left.\partial_{x,e}G(P,P;x,e)\right|_{x=0},\\
 F(G)&=-\sum_\alpha\int q_\alpha(y)
 G(S_{a_\alpha b_\alpha},P,P;R_\alpha^{-1}y,0,R_\alpha^{-1}e)\,d^4y .
\end{aligned}
\]
Here F as a functional is distinguished from the curvature by its argument. Write \(G_r\) for the actual moments of fields \(J_r\) at the positions multiplied by r, with the frame **frozen at r**. Then exactly, for all sufficiently small r,
\[
 \begin{split}
       V(G_r)&=u_r F(G_r),\\
       Y(cr)&=u_r^2 U_c(G_r)=U_c(G_r)[V(G_r)/F(G_r)]^2.           \tag{6}
 \end{split}
\]
The same \(V,F\) work for every fixed positive c.

To verify the first line use the translation law at \(0,re\) for two \(J_rP\)'s, with window \(\chi(\cdot/r)\). Replace \(e\chi\) in scaled coordinates by v. Their difference vanishes near both insertions. Integration by parts gives zero change by the derivative insertion and divergence laws, applied to the first, integrated stress slot. Multiply the physical identity by r for the shape derivative. The derivative of the test contributes \(r^{-1}\), the volume \(r^4\), leaving precisely \(r^4 T\) contracted with \(-D\) by symmetry. The tensor law rotates each basis contraction to a single off-diagonal stress with positions pulled back by \(R_\alpha^{-1}\). Both external fields stay fixed. Substitute (5). For the second line two physical curls give two shape derivatives and two powers of \(r^4\) on stress, totaling \(r^{10}\). This accounts for the factor \(c^{10}\). Only smooth separated configurations occur. In particular no pointwise division of a stress correlation by a local action density is involved.


**Nonzero denominators and normalization.** Put \(p=D_g/\pi^4\). For the Maxwell moments,
\[
                  V_0=F_0=96p,\qquad U_{c,0}=Y_0=72p.             \tag{7}
\]
Here is a derivation. At displacement x write \(I=1-2xx^t/|x|^2\). The curvature covariance per color is
\[
 \frac{I_{ak}I_{bl}-I_{al}I_{bk}}{\pi^2 |x|^4}
\]
by taking the two curls of the Green function in N/FreeFields:58–75. In detail its Hessian has numerator \(-2\delta_{ij}+8 x_i x_j/|x|^2\) over \(4\pi^2|x|^4\). The fully radial products in the alternating formula cancel. Zeroth-jet projection acts as the identity on a two-form. Reflection in I is orthogonal on the six faces. The two cross pairings give \(G_0(P,P;x,e)=12p|x-e|^{-8}\), so \(V_0=96p\). The limit of (6)'s first line gives \(F_0=V_0\) by (5) and all-radii convergence on the compact shell. This justifies division for small r.

For the shear pair \(0i,0j\) the free answer is
\[
             2p |x|^{-8}( I_{00}I_{ij}+ I_{0j}I_{i0}).
\]
Indeed move the face reflection to the second insertion. Before reflection, the two off-diagonal polarizations with identity cross covariance have zero pairing for distinct unordered pairs by flips, and two choices of spectator axis each with one surviving pairing for the same pair. Diagonal entries pair to zero with a fixed off-diagonal. This gives the formula upon reflection. At \(x=e+w\), w spatial, its expansion divided by \(2p\) is
\[
             -\delta_{ij}+6|w|^2\delta_{ij}+6w_iw_j+O(|w|^4).
\]
The minus in U cancels the minus from differentiating opposite slots. Each spatial pair contributes the two pure second derivatives minus twice the mixed derivative, hence \(2p(2\cdot12-2\cdot6)\). Summing and using homogeneity gives (7). This is a direct nonzero UV test on the specified curl. In particular the exceptional vanishing case in §1 cannot occur with all these UV premises.

### 5.3 What has to be calculated

**PROVED on the stated hypotheses.** Let \(G^{[j]}\) denote PM/GraphCoefficients:43–49, coupling order j, with the common grade four, *before* any field or coupling conversion. Use subscripts j on the linear readings for these coefficients. Their series are denoted \(\mathcal U_c,\mathcal V,\mathcal F\), in an ordinary indeterminate x, with no additional factorials. For every fixed c, through every finite order,
\[
 \boxed{\quad Y(cr)\ \sim\
  \left[\mathcal U_c(x)\{\mathcal V(x)/\mathcal F(x)\}^2\right]_{x=f(g_r)} .\quad}       \tag{8}
\]
Here and below a formal expansion means truncation at order N with \(O(g_r^{N+1})\) error for every fixed N. In particular (7) identifies the raw zero rows by the *matched* premises. The graph construction itself remains unverified here.

To prove (8), use the compact and shape bounds of PM/Correlations:39–55. They apply to the value, the first derivative for V, both derivatives for \(U_c\) and the whole compact shell for F. Compact neighborhoods within the separated set may be used. The coefficients are themselves smooth there to every needed order. For a converted coefficient subtract successive partial sums at the same sufficiently small r with \(g_r\ne0\) and divide by the corresponding power. The zeroth sum is immediate. For raw coefficients undo the triangular conversion by induction. Finitely many fixed labels at each order suffice. At order zero compare with N/ScalingLimits:96–114 on the same compacta. This argument uses no graph estimates across a collision.

In N/../FormalConversion:38–86, Z preserves homogeneous weight and signed axes and starts at the identity. The field-space argument in §5.2 gives
\[
 Z(x)P=z_P(x)P,\qquad Z(x)S_{ab}=z_S(x)S_{ab}.
\]
There is no unit mixing at exact weight four. Thus after conversion the three readings are multiplied by \(z_S^2,z_P^2,z_S z_P^2\), respectively, outside the substitution \(x=f(g_r)\), the z's evaluated at \(g_r\). Multilinearity here is explicit at PM/GraphCoefficients:19–33. The factors cancel in (6), coefficient by coefficient. The denominators have nonzero limits so finite-order division preserves the remainders. This proves (8). The result is independent of the compact probe chosen above, since the same identity holds for all such probes and the coupling substitution has unit linear term. The coefficient of each power is unique by division by its leading power along \(g_r\to0^+\).

**Parity and the remaining color factor.** The following proof uses exactly the ordinary separated Wick expansion with the stated lifts. CITED · `plan-2514-S-plus-astra63.md:29–55,287–310,316–326,405–418`, Fable 5.2 row 2521, `plan-2514-S-plus-astra63-check.md:353–362,375–385`, particularly (W) at depth B, conditional on the release inputs. Do not use its open register items 27, 37 or 38. Set \(M_0=\) `N/../YM/` for the following source pins. N/MaxwellReference:15–31,79–87 fixes the same basis and color isometry. The label bookkeeping is \(M_0\)MS/Theater/{DataK:24–41,Horizon:18–27,65–70}, FVA2/Press/Deck:22–24,50–57, Maxwell/Equation:47–64. The vertex laws are MS/Mach/{Land:10–14,Pick:11–13,Mark:13–18,27,Plate:18–21}, FVA2/Position/{Echo:23–27,60–66,Browse:25–34,37–43,49–62,Table:54–63}. All of these are premises about the specified labels, without replay.

Here are details special to the marks used here.

* The basis at cutoff four consists of reduced polynomials of separate bidegrees (weight, number of factors). Reduction of a label variable of order j is linear in shell variables of the same order. Thus in the expansion of either mark only bidegree \((4,2)\) occurs, by decomposing the polynomial into its homogeneous parts and using basis independence. Each literal has two curvature factors with zero further jets.
* In fact the combined lifted polynomials here are exactly the indicated quadratic polynomials evaluated on \(dA+x[A,A]\) in the original four coordinates. To see why the choice of a section drops out, write Q for any antisymmetric color array. At zero jet the free substitution in a label evaluates the potential component b at a vector y as \(\sum_i y_i Q_{ib}/2\), by \(M_0\)Maxwell/Shell:44–52 and Maxwell/Exterior:156–163,218–222. The literal substitution on the same coordinate probe gives exactly that expression with Q replaced by the interacting curvature, by `ramp_Jrad`, `Ray` and `priceR` above. The probes span the linear dual since evaluations determine a linear potential, and substitution is multiplicative. Equality of the reduced polynomial on every free Q is equality of polynomials in independent face coordinates. It persists on substitution in the even commutative vertex algebra. This argument covers these marks only. Higher jets need separate treatment.
* For m marks of total interaction order A, b cubic and c quartic bulk vertices, closed pairings require
\[
                    2m+A+3b+4c=2\,\#\mathrm{pairs}.
\]
Hence \(j=A+b+2c\) is even. This also holds for ghosts. Subtractions are on the same underlying pairings, with order additive and the incident external slots retained. Thus all three raw series are even. A conversion can of course introduce odd coefficients.
* At order two every surviving connected contraction has two structure tensors, with all other color operations metric contractions. Each cubic piece has one bracket, each quartic piece two, contracted together, including the corresponding terms from the marks. Ghost lines have the same color delta. The metric and bracket are those of \(M_0\)Gauge/Colors:136–154 and MS/Wilson/{Space:9–17,LieWords:11–17}, N/FreeFields:29–35. In a connected term each vertex has a connected color diagram, including a two-leg dot product. Thus after suppressing degree-two points there is no detached color circle. If two legs of one structure tensor meet, antisymmetry kills the contraction. Otherwise the second tensor is contracted on all three legs, giving up to sign
\[
                \sum_{i,j}\|[E_i,E_j]\|^2=D_g C_A
\]
for an orthonormal color basis \(E_i\), defining \(C_A>0\). Projections on poles, Taylor operations, the orbital integrals and continuation are color blind. Equivalently expand a subtracted graph back to its underlying colored pairing before doing the finite color sums. At each regularizing dimension the same factor pulls out. Disconnected marked contributions here require a singleton of positive height. It vanishes by (P) and the separated limit of (W). Vacuum components have already been divided out. Therefore \(U_{c,2},V_2,F_2\) divided by \(D_g C_A\) do not depend on the simple group or the faithful representation with its associated metric, at the same probe and scales. This does not identify the theories.

**Consequence.** Since \(f(0)=0,\ f'(0)=1\), (8) at \(c=1\) gives
\[
 \begin{aligned}
 Y(r)/Y_0&=1+\eta g_r^2+O(g_r^3),\\
 \eta&=\frac{U_2}{72p}+\frac{2(V_2-F_2)}{96p},\\
 a&=-\frac{\eta}{2b_0}
 =-\frac{\pi^6}{66}\,
          \frac{2U_2+3(V_2-F_2)}{D_g C_A},\qquad
 b_0=\frac{11 C_A}{48\pi^2}.                                      \tag{9}
 \end{aligned}
\]
Indeed N/../FormalConversion:13–20 computes \(b_0\) in precisely the above color frame. PM/Measurement:22–25 gives \(g_r^2\log(1/r)\to1/(2b_0)\). Reality of the combination follows from the physical reading and uniqueness. Thus a finite real **universal** coefficient exists under these premises. Its sign for *one* simple group would settle the sign for every matched group, without a common scale or a common onset radius. This pays the normalization and transfer step for these ordinary graph inputs. The strict inequality remains open. An arbitrary finite shift of a shear mark at order two changes the first and last terms of \(\eta\) in opposite amounts. The sign of an isolated shear graph entry is not invariant under that change.


### 5.4 An actual scale evolution near the ultraviolet end

**PROVED under the same hypotheses.** Even though the matching gives no differentiable running law here, it forces the following limits. Put \(L=\log(1/t)\), \(h=\log 2\), \(\phi(L)=\log(Y(t)/Y_0)\). Then
\[
 \begin{split}
   L^2(d(t)-d_*)&\longrightarrow ah,\\
   L^3\, t d'(t)&\longrightarrow 2ah,\\
   L^3(d(2t)-d(t))&\longrightarrow 2ah^2.                        \tag{10}
 \end{split}
\]
All three statements include the possibility \(a=0\). In particular there is unconditional cancellation of earlier orders on this matched witness.

For the proof, first observe a distinct consequence of (5). For \(c\) in any compact interval of positive multipliers,
\[
 \phi(L-\log c)-\phi(L)=\log[U_c(G_t)/U_1(G_t)] .                \tag{11}
\]
The factor \(u_t\) is frozen. The right side has a finite-order expansion to each order in the **one number** \(g_t\), with arbitrarily many fixed c derivatives and uniform remainders. Indeed the positions stay in separated compacta, the shape clause applies with the two additional curl derivatives, and (7) bounds the leading term away from zero. Use smooth division and log near that value. For complex coordinates the ratio is physically real positive, with the log branch near one. Differentiating in \(\log c\) at zero gives such expansions of every \(\phi^{(j)}(L)\), \(j\ge1\). There is no differentiation of \(g_t\), the frame or an asymptotic in t.

Here is the tail argument. If \(q(L)=A L^{-p}+o(L^{-p})\), \(p>0\), and \(q'\) has an expansion of this kind, then
\[
                   L^{p+1}q'(L)\longrightarrow -pA
\]
for the positive integral p used here. If the first nonzero coefficient through order \(2(p+1)\) occurs at j, the derivative is asymptotic to a nonzero real constant times \(L^{-j/2}\) by the one-loop limit. Reality follows by uniqueness. For \(j/2\le1\) its integral diverges with fixed sign. For \(1<j/2<p+1\) integrating the tail gives a term larger than allowed. At equality integrate the tail to determine the constant. If all those coefficients vanish, the derivative is little-oh of \(L^{-p-1}\) and integration forces \(A=0\). This proves the assertion even at a vanishing leading coefficient.

Apply this argument twice to \(\phi(L)=-a/L+o(1/L)\). Thus \(L^2\phi'\to a,\ L^3\phi''\to-2a\). Now \(d-d_*=\phi(L)-\phi(L-h)\) and \(td'=\phi'(L-h)-\phi'(L)\). Integration over fixed intervals proves (10). For \(a>0\) there is genuine strict growth at every sufficiently short physical time, with
\[
          \frac{d(2t)-d(t)}{(d(t)-d_*)^{3/2}}\longrightarrow 2\sqrt{h/a}.
\]
In energy language this is a sign on the admitted change of state. Under the normalized law proportional to \(e^{-tE}d\nu\), one has
\[
 t\,\mathbb E_t E=10+\phi'(L),\qquad
 t\,\mathbb E_t E-t^2\operatorname{Var}_t E=-\phi''(L).
\]
The excess mean and the deficit of variance from the mean in these units are then both positive. A negative a reverses the small-time signs. It leaves the one-time entry elsewhere open.

**Second checkable prediction.** Write \(U_{c,j}\) for the unconverted coefficient of order j at shape c. Taking \(c>1\) in (11), using (8) for the ratio and the first limit in (10) with \(\log c\) in place of h, gives
\[
 U_{c,2}=U_{1,2},\qquad
 \frac{U_{1,4}-U_{c,4}}{Y_0}=-2b_0\eta\log c .                 \tag{12}
\]
Indeed the order-two difference would give order \(L^{-1}\), which is absent. The odd raw terms vanish. After this cancellation the first possible term has order four, where substitution with unit linear coefficient and log division make no further change. Multiply by \(L^2\) and use the limit of \(g_t^4 L^2\). This gives a test of (9) using only two-point shapes at the price of higher order. It shows in particular why taking a ratio of two order-two shear results at different separations cannot read off this sign. It does not determine the graph value.

**Limit on use.** Even the entire expansion in (11) misses changes smaller than every power of the running coupling. In (4) removing all \(s<s_0\) changes the normalized g-control by \(O(t^4)\), with every fixed number of \(\log t\) derivatives. For the removed part bound \(1/\sqrt{s+|k|^2}\le1/|k|\), absorb the derivative polynomials in \(tE\) in half the exponential and integrate \( |k|^3 e^{-t|k|/2}\) in three dimensions. The bounded s-integral and the \(t^{10}\) prefactor give the assertion. Both choices therefore have the same short-scale readings to all logarithmic orders whenever expanded, but opposite answers about the edge. This is an exact negative test for inference from the short-time data of this observable alone. Neither is asserted to satisfy the whole matching problem.

### 5.5 First failure and use of this return

**OPEN · J.** I do not have
\[
                       2U_2+3(V_2-F_2)<0                     \tag{13}
\]
in the indicated Wick and subtraction prescription. The test of arbitrary scalar frame changes succeeds. The attempt to take the published shear sign directly fails at the identification of the Ward insertion, including the finite normalization relative to the ordinary two-point entry. In particular a dimensionally continued contraction over extra axes or an evanescent term times a pole can change a finite piece. The source in §1.6 does not itself evaluate the compact flux difference in (9) in the specified prescription. Neither positivity of the full two-point function nor parity gives the sign of its order-two coefficient. No independent evaluation of (13), no numerical sign on Wilson, and no direct finite entry were obtained.

ARGUED · For the **signed asymptotic** in J, (13) suffices and is necessary by (9). For the **minimum** in J it suffices. No reverse implication for that minimum on the matched class is claimed. The limit and cancellation results are candidate inputs for the one check, with (10) as a consumer. They are not a strict weakening verdict. Even if (13) lands, there is no control here on a return to the same strip much later. In particular the uniform M condition has not been proved even in a right neighborhood of \(d_*\). The first open large-attenuation step is H and the missing intermediate step is the crossing in M. No route through the crux has been established.


### 5.6 What the Lean kernel checked

**CHECKED · Lean 4.36.0 only, by this author.** Both jobs in [the run folder](../ym4d-plan-2533/) returned exit 0 in sequence. Before each, `lsof` for the account showed no Lean or Lake and `memory_pressure` reported 75% free. Commands from that directory were `zsh kernel.zsh 1` and `zsh free-kernel.zsh 2`. Each calls the pinned `ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000` on the named file. See `job1.pre` and `job2.pre` for those checks, `job1.source` and `job2.source` for the actual inputs. No imported physics, base verification, numerical oracle or postulate of a sign.

* [Angles.lean](../ym4d-plan-2533/Angles.lean) checks the finite scale arithmetic, geometric column index, visit constants, two-tent polynomial identity, real square expansion (use real parts or conjugate pairs in the complex integral), probe and Hessian constants, Wick multiplicities, bidegree arithmetic, parity from the paired-slot equation, rescaling cancellation, quadratic coefficient cancellation, weights and exponents. In `quadratic` the variables u,v,f are normalized raw second coefficients and a,b,c,d the first two coefficients of the two field changes.
* [Free.lean](../ym4d-plan-2533/Free.lean) checks (7)'s shear and curl constants by a separate finite calculation. Its jets store value, derivatives along two possibly equal spatial axes and their mixed derivative at \(w=0\). It forms \(I\) directly from the legs \(e+w\) and the jet of \(2/(1+|w|^2)\), takes the two-by-two minors, contracts both Wick pairings over both spectator indices and multiplies by the jet of \((1+|w|^2)^{-4}\). It gives 24 and 12 per common p for the chosen pure and mixed entries, and 72 for the sum. The last four statements check the elementary logic of strictness, the two-round clause and the necessary conditions for allocating P. Whether particular claims meet the premises is a judgment for the non-author check. No kernel result here establishes a spectral implication, an analytic limit, a Ward law or a dispatch verdict.

Verbatim `#print axioms` output, [job1.log](../ym4d-plan-2533/job1.log) followed by [job2.log](../ym4d-plan-2533/job2.log).


~~~text
'Angles2533.scales' depends on axioms: [propext, Classical.choice, Quot.sound]
'Angles2533.geometricColumn' depends on axioms: [propext, Classical.choice, Quot.sound]
'Angles2533.visits' depends on axioms: [propext, Classical.choice, Quot.sound]
'Angles2533.twoTents' depends on axioms: [propext, Classical.choice, Quot.sound]
'Angles2533.direction' depends on axioms: [propext, Classical.choice, Quot.sound]
'Angles2533.probe' depends on axioms: [propext, Classical.choice, Quot.sound]
'Angles2533.hessian' depends on axioms: [propext, Classical.choice, Quot.sound]
'Angles2533.maxwell' does not depend on any axioms
'Angles2533.bidegree' depends on axioms: [propext, Classical.choice, Quot.sound]
'Angles2533.pairing' depends on axioms: [propext, Quot.sound]
'Angles2533.units' depends on axioms: [propext, Classical.choice, Quot.sound]
'Angles2533.quadratic' depends on axioms: [propext, Classical.choice, Quot.sound]
'Angles2533.weights' depends on axioms: [propext, Classical.choice, Quot.sound]
'Angles2533.powers' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

~~~text
'Free2533.contractions' does not depend on any axioms
'Free2533.curlSum' does not depend on any axioms
'Free2533.noEquivalent' does not depend on any axioms
'Free2533.afterSecond' does not depend on any axioms
'Free2533.noRepairForOpenAlone' does not depend on any axioms
'Free2533.unverifiedDoesNotKill' does not depend on any axioms
~~~

**Scope and record · ARGUED.** The staged sources were read for planning, in particular the operative sections and the checks used above. No exhaustive audit of the ledger or independent outside branch was attempted. The outside directory, missed in the initial inventory, was present on the subsequent scan and is compared in §1.6. All files written here are the answer and its support folder. The first integrity check flagged a trailing empty line after the result. It was removed. The second flagged an unrelated occurrence of “absent here” when scanning for a stale path statement. The test now checks that specific statement. See `ym4d-plan-2533/audit.log`, `audit2.log` and `audit3.log` for the packaging checks. No physics job was sent out and no verification of the construction was attempted. A new claim in this file may be used only after its non-author check.

RESULT: PROVED in writing conditional on the stated imports, pending check 0, the finite crossing implication (1)–(3), the Ward-normalized coefficient formula (9) and the physical scale consequences (10)–(12). Lean 4.36.0 checked finite algebra, arithmetic, the free contraction and limited decision logic only. Failed to prove a strict physical entry or a path through the crux. First unproved step of J is the negative sign (13), with direct entry still open. H and M are unpaid. No band endpoint moved. Send 0 first.
