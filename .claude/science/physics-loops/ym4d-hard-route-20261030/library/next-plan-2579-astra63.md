# 2579 · What to send next

**Expert prompt · Tadeusz Balaban · my reconstruction for this task**

> Start with a test that can distinguish the Yang–Mills vacuum from a vacuum with massless radiation. Make it pay for one missing estimate on the way from the ultraviolet construction to a physical gap. Generic spectral improvements lose on the radiation example, a formal flow loses at the crossover, and a new gap criterion loses if it just moves the same unknown. Find the strongest actual foothold, try to break it, and send only work whose answer changes the next decision.

**ARGUED · Owner input** — None. No expenditure, account, publication or change to the record. Keep the Clay question with explicit identification of the theory. Change the unit of work. A pair of author sessions ending in “exhausted” measures search effort. It cannot tell us that a mathematical alternative has been eliminated. Ask which *specific alternative* the next result will eliminate, and what it will take to eliminate it.

**ARGUED · My decision.** Allocate one serious attempt to prove that persistent low-mass shear in this *pure Wilson theory* must respond to two scalar changes of scale. The critical comparison is (L) below. Authorize the upper-bound run (U) only after a sufficient lower comparison. The next dispatch is the one nonauthor check, by Claude Opus 5.6 at maximum effort. I would reserve the next Astra allocation for (L).

The sharper question is *can a non-negligible spin-two channel become transparent to the centered trace this fast, in this vacuum?* A decoupled photon sector does precisely that. A nonzero ultraviolet anomaly, by itself, says nothing decisive about that possibility. I do not know a theorem forbidding it. My best bet uses the spin-two part of the **two-source** response. A single scalar from the vacuum cannot see this channel. The choice of a nearly null source gives the upper bound a separate reason to be plausible. The reason for risking one lower attempt is specific. In the matched simple-color theory the product of two copies of the anomalous trace has a fixed, nonzero projection onto the very tensor that implements translations. In the product photon control that projection misses the photon stress. This gives a common operator to follow, but no lower bound on its fraction of the response at long distances. Even removing destructive interference would leave that fraction unpaid (§5.8).

## 1. Scope, bet and order of work

### 1.1 What would solve the problem

**CITED.** [Jaffe and Witten, §4 and footnote 1](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) require existence with the stated strength of axioms and a gap for every compact simple group. The preceding discussion also specifies the local observables and short-distance identification. See `LANE/GOAL.md:10–24`, `library/cmtev-contract-r8.md:38–55,63–115`, and `cmtev-skeleton-r1.md:89–110`. Below, library paths are relative to `LANE/library`, N is `_releases/OpenAI-YM-20261104/lean/YangMills` and YM is its sibling `YM`. Line references use the staged versions.

**ARGUED.** Keep the problem. The short version leaves “Yang–Mills” underspecified if read as just a list of axioms plus a group name. Require in the *same* theory a pure gauge observable sector with the Yang–Mills short-distance and stress identification, local reconstruction, unique cyclic vacuum, nontriviality and
\[
             0<\inf\operatorname{spec}(H|_{\Omega^\perp})<\infty .
\]
Retain r8's connected compact groups with nonabelian simple Lie algebra, including the central forms, and its explicit accounting of the UV obligations. This specifies the team's reading. It does not attribute every r8 strengthening to Clay. A bound on a chosen particle, a gauge-fixed propagator, static charges, or one finite torus cannot certify that infimum. Existence permits a choice of vacuum. It does not permit combining estimates on different vacua. No uniqueness across all constructions is needed here.

**CITED · Starting credit.** The current yardstick is `LANE/FINISH.md:73`. The strong bare signed SU(2) endpoint is \(816009490/10^9\) on the stated even tori of minimum period 26. The effective classes have no certified weak handover. The weak endpoint is existential \(y_F>2^{2800}\). No change to any of this. `assembly-status.md:1–7` is historical. Rows 2571, 2575 and 2578 leave both E and P open. In particular I use the *author's* (6.3), checked on paper, and no extension in the last section of a check. Row 2577 has no verdict. Two auxiliary statements in the checker's file at 2578 did not compile in the lead replay (`FINISH.md:2685–2686`). They are not premises here.

**ARGUED · First witness.** Use defining SU(2) because the implementation, full-space consumer and scale estimates have a common documented instance there. Let \(r\) be the November Wilson `publishedRun`, use its `matchedRun`, fix a strictly increasing period sequence and the refinement it gives, and work at **its selected character** with one set of its continuation, Ward and measurement data. A proof for one such explicit compatible choice suffices for this step. All assertions conditional on the construction remain conditional. No base verification. The lattice source is the full normalized product Haar Wilson law with weight \(\exp[-\beta_{N,b}\sum_P(1-\mathrm{ReTr}(U_P)/2)]\) on its matched trajectory. Use fixed physical configurations, mesh limit at fixed period, then the refined period limit, then phase selection (station separation and localization if using trains), then band, derivative and soft limits on that state. A direct use of the selected source is fine. See N/`WilsonProof/PublishedLattice.lean:11–22`, `WilsonProof/Construction.lean:26–103`, `PerturbativeMatching.lean:17–53`, `VacuumReconstruction.lean:50–147` and `plan-2569-E-astra63.md:19–26`. Keep group dependence visible. Transferring the conclusion to other groups would require these inputs and both dynamical estimates there, or another proof.

### 1.2 The two numbers to compare

**DEFINITIONS · fixed before testing.** Use signature \(+---\), \(U(x)=\exp(iHx^0-i\mathbf P\cdot\mathbf x)\), \(P=(H,\mathbf P)\). Convert a spatial covector in the release by negating it. \(J\) denotes Euclidean stress, \(T_{00}=J_{00}, T_{0i}=iJ_{0i}, T_{ij}=-J_{ij}\) in continued insertions. Let \(\Theta\) be the centered trace \(T^\mu{}_\mu-\langle T^\mu{}_\mu\rangle\), the Euclidean centered sum of diagonal components. It is **not** the curl letter D of row 2576. Use the implementing tensor as given, with no free improvement. See N/`VacuumReconstruction.lean:32–41,50–87,97–109`.

Choose any reference length \(t_*>0\), \(t=t_j=2^jt_*,\ j\ge0\). Fix a real smooth cutoff \(0\le\chi\le1\), equal to one on the forward set \(1/2\le\sqrt{q^2}\le1,\ |\mathbf q|\le1\), supported compactly inside \(1/4<\sqrt{q^2}<2,\ |\mathbf q|<2,\ q^0>0\). Take a smooth probability density \(f\) compactly supported in \((1,2)\). Any such choices work for the proposed consumer. Keep them the same throughout. On the support of \(\chi(tp)\), put \(s=p^2\), let \(L_p\) be the rotation-free boost from rest to \(p\), and put
\[
 v=v(p,n)=\tfrac12\sqrt s\,L_p(0,n),\qquad
 k=p/2+\lambda v,\qquad \lambda=1+\epsilon w,\quad 0<\epsilon<1/4 .
\]
Write \([F]=\int_{S^2}\int g(n)F(n,w) f(w)\,dw\,d\sigma(n)\) with uniform probability \(\sigma\), \(g(n)=n_1^2-n_2^2\). This is a **signed** angular integral. The two momenta \(k,p-k\) each have square \((1-\lambda^2)s/4<0\). They approach null momenta from the spacelike side.

1. Shear. Form
\[
 Z_j=t^6\sum_{\mu,\nu}\big\{\chi(tp)[v^\mu v^\nu]\big\}_{p=P}\,T_{\mu\nu}(0)\Omega,\qquad S_j=\|Z_j\|^2 .
\]
2. Two trace sources. For \(y=(\tau,\mathbf x)\), \(\tau>0\), form
\[
 \begin{split}
 X(y)&=\Theta(0)e^{-\tau H-i\mathbf P\cdot\mathbf x}\Theta(0)\Omega ,\\
 K_\epsilon(p;y)&=[e^{\tau k^0+i\mathbf k\cdot\mathbf x}],\\
 B_{j,\epsilon}&=t^4\int_0^\infty d\tau\int_{\mathbb R^3}d^3x\,
           \{\chi(tp)K_\epsilon(p;y)\}_{p=P}\,X(y),\\
 A_j&=\min\{S_j,\ \liminf_{\epsilon\downarrow0}\|B_{j,\epsilon}\|^2\}.
 \end{split}                                                        \tag{D}
\]
Point expressions always carry the indicated **outgoing** bounded spectral restriction on the left. One ordered half-space, no contact term, no extra Fourier factor. At fixed \(j,\epsilon\) integrate first in space at positive time, then in time with both ends exhausted. Section 5 gives the proposed justification. No massless field has been added and no on-shell limit theorem is assumed. The cap avoids even a finiteness assumption on the null limit at a fixed shell. The order of squaring, integration and taking lower limits matters.

**GUESSED · L, the first unproved dynamical comparison.** For every \(\delta>0\) there exist \(c_\delta>0\) and finite \(J_\delta\) such that
\[
 j\ge J_\delta,\ S_j\ge\delta
 \quad\Longrightarrow\quad
 A_j\ \ge\ c_\delta\,\frac{\log(1+S_j)}{1+j}.                        \tag{L}
\]
**GUESSED · U, the second unproved dynamical estimate.** On the very same data,
\[
             \liminf_{N\to\infty}
                \frac{\sum_{j=0}^N A_j}{\log(2+N)}=0.                 \tag{U}
\]
These are intentionally asymmetric. A persistent order-one shear would have to lose more than a harmonic share in *squared* response to escape L. Very tall sparse peaks are charged only logarithmically. U can tolerate an unbounded total cost. No smallness constant needs calibration at a fixed physical side.

**ARGUED · Why this is worth a check.** Section 5 derives the proposed implication
\[
 m_{\rm phys}=0\quad\Rightarrow\quad
 \liminf_{N\to\infty}N^{-1}\sum_{j=0}^N\log(1+S_j)>0 .                \tag{W}
\]
Thus L and U together would give a physical gap. Conversely a gap makes both trivial on late shells. Their conjunction earns **zero** as a reduction. I have no strict-separation result for either one on the intended class. The decision rests on the chance of proving an actual comparison for this particular source. Section 5 gives a short-distance measurement on the actual witness. Subject to check, it also shows that even separations out to a constant times the cube root of the probing length in fixed units cost only a summable total norm. The unresolved signal must come from farther out. This last conclusion concerns the accumulated comparison and allows individual exceptions.


### 1.3 Why spend the next run here

**ARGUED, with CITED comparisons.** The most dangerous alternative is a theory in which the high-frequency scalar probes really do create the stress, yet below the crossover only the stress continues to create radiation. A local UV coefficient and a positive IR measure can coexist with that pattern. Asking directly about transparency locates the dynamical issue before investing in its use.

* The closest precedent is 2514. Its single-pair normalization and its two-arm error bound are valuable (`next-plan-2514-astra63.md:216–271` and check `:47–61`, `plan-2514-R-astra63.md:82–128` and check `:94–105`). Its logarithmic cost argument at `next-plan-2514-astra63.md:394–419` had extra operator hypotheses. W uses the subsequent 2576 bound. L compares a coherent two-scalar response at fixed **total** timelike momentum to the spin-two spectral weight there. R's separated-arm comparison and T's scalar **two-point** moment do not supply that. In particular the local-improvement inference flagged at `plan-2514-repair-T-fable-check.md:133–144` would not settle L. Holding the tensor fixed matters.
* [Komargodski and Schwimmer, §§3–4](https://arxiv.org/pdf/1107.3987#page=16) motivate U through the positive absorptive part of forward dilaton scattering. In the dispersive argument the relevant measure is proportional to \(\mathrm{Im}\,\mathcal M(s,0)\,ds/s^3\). A finite inclusive budget of the right kind would have room for an angular projection. [Hartman and Mathys, §4](https://arxiv.org/pdf/2309.14409#page=15) give a related trace and null-energy sum rule. **Neither is an input.** This witness has no supplied infrared conformal endpoint, dispersive contour estimate or identification of (D) with a complete scattering amplitude. A local second variation, coincident-point extensions, crossed terms, or singular boundary limits could defeat that identification. Even a universal finite budget would be useless for the gap if the radiation did not couple. This is why L goes first.
* The latest E and P inequalities allow free radiation of arbitrarily small fixed strength (`plan-2569-E-astra63.md:26–40,53–67`, `plan-2569-P-astra63.md:282–305,396–409,543–591`, checks E `:130–142,165,182–210` and P `:207–232,251–269`). A power dip would already suffice. I have no source of one from those inequalities. A better exponent that still admits the constant radiation control has lower priority.
* The strongest alternative I would revive is a **measured loss in the actual Wilson conditional law**, once somebody can price the surviving slow directions. The December 22 scan `prior/arxiv-scan-2026-12-22-astra63.md:66–112,464–509` suggests deleting some singular directions or choosing favorable windows. It is unchecked and even its proposed versions still require a favorable contribution. Compare `plan-2553-A-astra63.md:283–317` and `plan-2564-S-astra63.md:7–14`. I have no such estimate. A checked one could displace this whole packet. Merely improving a bare strong endpoint leaves the effective handover open.
* A direct multiscale construction across the crossover would outrank this bet if it controlled a complete blocked law entering a massive regime. The three-dimensional Higgs comparison in `prior/qed3-mass-gap-read-astra63.md:34–42,104–129` suggests what one would want at the last scale. I cannot supply that massive starting law in pure four-dimensional Yang–Mills. Pressure requires control of many states, compactification and large rank require a return to a finite-rank \(\mathbb R^4\) vacuum, and classification of a putative conformal limit misses flows without such a limit. See `cmtev-skeleton-r1.md:89–110` and the route inventory `next-plan-2569-astra63.md:75–86`. These are priorities, no impossibility claims.
* I would leave the outside thread independent. I use no unreviewed conclusion from the scans, tool index, separate thread or free runs. The three unfinished Opus runs in the brief were unavailable. Check any competing result once before using it. Do not count mere absence from these copies as a failure.

### 1.4 Queue

**ARGUED · one author job at a time.** The first job W is begun here under the invitation in the brief. It and the plan constitute one author return. **The next dispatch is 0, not a repeat of W.** The documents to send are in §2. Each arrow below waits for a completed check.

| Order | Model at highest effort | Decision it changes |
|---|---|---|
| W here → 0 | gpt-6.3-astra max on the mini → Claude Opus 5.6 max, fresh | Does the response exist as defined, is it calibrated on the actual witness, and would the proposed conflicting estimates catch *all* gapless alternatives? Can L legitimately run? A bad sign or an already spent mechanism changes the decision before more Astra time is spent. |
| L → C | gpt-6.3-astra max on the mini → Claude Opus 5.6 max, fresh | Does that witness exclude the decoupling rate in L? This is the risky physical question. A check must identify the actual term that fails with photons. A checked direct gap ends the queue. |
| U → C, only after a sufficient checked L | same author model, new job on the mini → fresh Claude Opus 5.6 max | Bound the cost on precisely the surviving choice. Starting with a generic upper theorem would risk paying for an estimate that passes the decisive counterexample unchanged. |
| Exceptional N or R → the required check | N is itself the one check of a **new** checker claim, by a different top model. R is one conditional repair by a different author model, followed by C. | Only the cases in §3. These are not extra ordinary attempts. |

**ARGUED · Capacity.** With roughly 13% reported left through the December 26 refresh, send 0 first, reconcile any newly completed returns, then reserve the mini's remaining research capacity for **one continuous L**. If starting would immediately force a restart, start after refresh. No quota-filling side job. Give Opus the checks for which it has room and local access. Verify model identity throughout. A model switch or safeguard interruption gives no verdict on the interrupted work. For a lost check use Gemini 4 Carbon at highest effort in a fresh session, one Google session at a time, with the lead obtaining any needed kernel receipts on the mini before acceptance. If that is unavailable, Neon at highest effort on the same terms. These are replacement checks only. Keep Astra physics work on the mini. Serialize heavy numerics and serialize Lean across jobs. No base job in this queue.


## 2. Sendable bodies

**ARGUED · dispatch instructions.** PLAN means this document, staged as `library/next-plan-2579-astra63.md`. The lead stages referenced files, receipts and already checked inputs, omitting unreviewed checker additions from dependencies. Each tag below names a .txt file in `ym4d-plan-2579/briefs/`. Text inside each fence is the entire body. No mathematical editing by the lead. For C, N and R stage exactly one marked return, addition or repair finding, respectively, with its original question. An assignment marked conditional in §§1 or 3 is dormant until that condition is met.

### W · assigned here, do not resend

~~~text
G1′. On the selected November Wilson vacuum test the spin-two response to two centered trace sources of PLAN §1.2. Free Maxwell has shear and zero trace. Weak U(1) with a decoupled photon is a conditional control. Coexistence twins test selection. A hidden translating sector tests implementation.
G2. The target is a calibrated two-source response with an actual error estimate. No physical covariance, low-block norm, trace sandwich or late curl dip is the assignment.
G3. Use the free physical reference t_* and the shells t_j of PLAN. No numerical physical side.

We want the full Yang–Mills mass gap. Decide whether the very same spin-two observable which a gapless vacuum must carry can be measured by these two scalar insertions, and what that measurement costs. Work on the one witness of PLAN §1.1. Establish or refute W of §1.2 and the asserted use of L and U. Above all, settle the fixed-regulator meaning of (D) and prove a quantitative normalization, with remainder, for its short-distance part on the occupied shells. Say exactly how much this pays toward L uniformly in the regulator. A criterion alone pays nothing.

Test the photon control first. If the definition fails or the response vanishes at the proposed normalization, identify the first failed statement. Separate a mistake in the observable from a genuine zero. Give the best actual bound in either case. Use only checked inputs and stated release clauses, without base replay. Preserve one evolving answer across interruptions. Stop for a proof, a scoped disproof or a documented unresolved estimate with the best surviving bound. This job and the decision are one return to check 0.
~~~

### 0 · first external dispatch

~~~text
Check the entire 2579 decision and its author work W, PLAN = library/next-plan-2579-astra63.md and accompanying ym4d-plan-2579 files. You are the one nonauthor check before any use. Derive your verdict from primary sources. Do not replay the base. Give separate HOLD, FAIL or OPEN verdicts with exact scope for every result, comparison, dispatch gate and proposed adverse use. No credit or novelty verdict.

Reconstruct the charge to the full physical spectrum from the exact hypotheses of rows 2571, 2575, 2576 and 2578. Try mass accumulating at zero, sparse enormous peaks, a null component and an incompatible choice of phases. Test the logarithmic counting and both limit orders. Check the boost, Wick and Fourier signs, normalization and spin projections from the release conventions. Check that the operator products, high-energy tails, output-dependent multiplier, large space and time integrals, and removal of the short ball mean what the author claims. Rebuild the uniform angular and two-arm error estimates without assuming a covariant OPE coefficient or a uniform fixed-spectator estimate for shrinking spectators. In §5.6 check the extension of the local inverse comparison to the trace, the rotation of the reflected four-point norm, the passage from a Euclidean chamber to a Lorentz-covariant matrix measure for finite clusters, and the two rank-dependent boost gains. Verify the cube-root deletion including interference, the full regulated bound and the scope of the contact and radial examples. Distinguish any optional failure from a failure of the proposed consumer. Check the kernel files against what they are said to verify. Separate what is true only at fixed regulator or fixed scale. Do not supply a conformal endpoint, a scattering identification or bounds on contact terms for free.

Compare the actual question to the earlier R, T, I, E and P obligations, the current contract, the gates and the registry. Audit the debit, the failure controls, the progress and stop tests and the order of dispatch, at the exact stated scopes. Identify any exhausted line, or a case where the requested work is only an equivalent criterion. Check whether L could be sent unchanged, what a valid L would authorize, and any specific reason to hold. A guess about the prospects is not a refutation. Separate every new checker argument from the verdict and list precisely what, if anything, would need a separate check to use. End with the next executable decision.
~~~

### L · first physical attack after 0

~~~text
G1′. The selected Wilson trace pair has a nonzero short-distance projection on the implementing stress in this simple-color theory. Test whether that coupling survives in the spin-two response at the timelike total momentum and spacelike incident momenta of PLAN (D). The lower comparison must fail for Maxwell and for an exactly decoupled photon below a massive sector. Test weak U(1) conditional on that behavior. Coexistence twins must fail common phase selection, a hidden translating sector must fail full implementation or the comparison.
G2. The target is the actual lower response L, not a low-block, pressure, physical covariance, trace two-point moment, pair dip or repeated-row criterion.
G3. Use the variable physical shells t_j = 2^j t_* of PLAN, with t_* free.

The goal is the full Yang–Mills gap. In the defining SU(2) publishedRun with its own matched refinement and selected phase, prove or refute (L) of library/next-plan-2579-astra63.md §1.2, using exactly (D) and §1.1. For each positive δ, on all sufficiently late shells with S_j at least δ, is (1+j) A_j at least c_δ log(1+S_j) for some positive c_δ? A single explicit common admissible choice of witness, cutoff and profile suffices for a positive answer. Give the choices and dependencies. A disproof must keep the claimed quantifiers. We need a physical reason the sector carrying translations cannot become this transparent to the trace. The order of the limits and cancellations in the complete response is essential. The ultraviolet normalization by itself is far too small.

Start with the photon falsifier. Use the checked verdict of 0 as the exact scope of allowed imports. No unreviewed checker additions, no verification of the base. A direct physical gap wins. An estimate with exceptions wins only if its proved accounting still forces a strictly positive lower limit of the U quotient under the gapless alternative. If short, give the strongest proved estimate on the actual response, its full deficit including interference and exceptional shells, and the first still live countercase. An equivalent criterion, a result only on a control, or an assumption of the missing infrared dynamics pays nothing.

Keep one continuous job under PLAN §3. Continue a live proof through sessions. At each handoff preserve the precise unresolved inequality and a calculation that could decide it in either direction. Stop for a proof, an exact-scope refutation or documented exhaustion under §3. Report what step actually distinguishes the Wilson vacuum. Do not infer a no-go from inability to prove a sign.
~~~

### U · conditional on a checked sufficient L

~~~text
G1′. Bound the total positive two-source response in PLAN (D) on the exact witness certified in the staged L return and its check. Maxwell and conditional decoupled weak U(1) radiation may pass this upper bound. They must lose at L. Coexistence twins and a hidden translating factor test the common selected phase and the implementing tensor respectively.
G2. The target is U for the specified spin-two component of a two-trace source, with all intermediate states and the stated order of limits. No low block, thermal trace, canonical trace two-point sum or seed estimate is the assignment.
G3. Keep the checked choice of the reference scale, cutoff and profile, with no new fixed physical side.

We want a full physical Yang–Mills gap. Prove or refute (U) of library/next-plan-2579-astra63.md §1.2 on precisely the common selected publishedRun data on which the checked lower result works. Does the sum of A_j through N divided by log(2+N) have lower limit zero? Its conflict with the checked lower result for gapless spectra is the reason to spend this run. Keep the proof of the bound independent of assuming a gap. A direct gap also wins. Close the physical implication, listing every dependency and the still unpaid imports for the full Clay problem.

First test the controls and whether your premises already presume the result. No assumed infrared endpoint, conformal limit, scattering identification, improvement, subtraction prescription or analytic bound beyond the stated and checked inputs. Account for every contribution to (D) and every limit you use. Do not replay the base or rely on unreviewed checker additions. If short, report an actual upper estimate including all losses on the surviving scales, the first unpaid term and why it could still carry the whole signal. A finite interval, a new criterion or a computation of a different response is insufficient.

Keep the same proof job through interruptions under PLAN §3. Stop for a proof, scoped disproof or documented exhaustion. Do not restart on another witness. Give an explicit same-data import ledger with your verdict.
~~~

### C · one fresh check each time, including an open return or a repair

~~~text
You are the single nonauthor checker for the one marked author return staged with its exact brief, files and receipts under the 2579 decision. Check the entire result at its claimed scope, including negative results, controls, dispatch effects and proposed uses as tests. Work from the primary sources and the checked inputs in library/next-plan-2579-astra63.md and its check 0. Do not replay the base. Independently derive the decisive comparison or obstruction by a different argument, implementation or data path where possible. State what you could not independently verify.

Give HOLD, FAIL or OPEN for each claim. Test the same witness, order of limits, centering, interference, positivity, all neglected sectors, scale uniformity and constants, directions of comparisons, sparse exceptional shells and the actual photon falsifier. Verify the scope and axioms of each kernel receipt. Identify the first erroneous or unpaid step with file and line. Mark exact K1–K4 scope, progress versus the previous bound, eligibility of one specific repair if any, and whether the next conditional dispatch in PLAN §3 is authorized. For a claimed win reconstruct the chain to the full physical spectrum, listing every outstanding group, existence and identification issue. No novelty or credit verdicts. Put new checker results in a separate section and say which, if any, would alter the decision if checked.
~~~

### N · only for a consequential new claim in a check

~~~text
Check only the one marked new mathematical claim or new adverse test in the staged checker addition, including every supporting step it needs. This is its first nonauthor check. The earlier author's result already has its verdict. Use primary files and a separate derivation at the exact proposed scope, with the fixed 2579 witness, controls, quantifiers, computations and order of limits wherever relevant. Do not replay the base. Give HOLD, FAIL or OPEN, the first failure or unproved step, and exactly which 2579 dispatch decision would follow. Separate your own additions. Do not launch another attack.
~~~

### R · conditional one-time repair

~~~text
G1′. The sole repair target is the one numbered failure and changed obligation in the marked checked finding staged with this brief. Retain the two-source Wilson response of PLAN (D). The full comparison must fail for Maxwell and conditional decoupled photon radiation. Test twins at selection and a hidden translating sector at implementation.
G2. Restore the original response estimate at its exact scope. No substitute low block, physical covariance, trace bound or equivalent criterion.
G3. Retain the original free physical scale and every already fixed compatible choice.

Make the one repair authorized by §3 of library/next-plan-2579-astra63.md. The staged original brief and the checked finding specify the unchanged target, the failed step and the one obligation that would repair it. We want the physical Yang–Mills gap. First challenge the failed step with its stated falsifier. Prove the changed obligation and carry it all the way through the original estimate, or identify the first remaining deficit and the strongest true bound. Keep all constants, losses, interference, witness choices and limits. No base replay or unreviewed additions. Stop when repaired, refuted or when this specific repair is spent. No second repair or new criterion. Return one result for C.
~~~


## 3. Rules after the returns

**ARGUED · proposed application for 0 to audit.** Use `FINISH.md:69–71,2426,2431,2599`, `cmteq-owner-decisions-neon.md:65–69` and `test-registry.md:25–30,54–56` subject to the later owner instructions. Pin every operative test, witness and scope. A completed result, including an open return or steering obstruction, gets exactly one check at top effort by another model before use. An author proving several steps in one evolving return is one job. Stop that job and check before handing any step to a dependent job. Keep new checker arguments separate. No regress of routine rechecks. Use N only on a distinct new result that the decision would actually use, on the mini with Astra max for an Opus or Google addition, or Opus 5.6 max for an Astra addition. One such detour in this allocation, then decide again.

1. **First decision.** Require 0 to validate the common witness, W, fixed-regulator definition and calibration, the incompatibility of L and U under gaplessness, and the gates and count. If any essential premise fails, hold the dependent work. The localization (5.7), regulated bound (5.14) and §5.8 are optional for the logical consumer. The decision can survive loss of one of these only if 0 says exactly why. Suppress the lost estimate and every use of it, including adverse uses. A real pre-existing block, or the discovery that this is just a spent same-input attack, sends it back for decision. The lead should record checked adverse uses in the registry. If a test changes, reopen and redo affected rejections in registry order before new work of that kind.
2. **Count the mathematical liability.** W is round one on getting spin two out of the two-source response. Charge L as round two and the last ordinary lower round, even though W concerns a small ball. Count the regulated upper estimate (5.14) in W as a first round on the separate upper question. U, authorized only after a sufficient checked lower bound, is its second and last ordinary round. Check first for any earlier charge to that very total. The canonical trace moment in T, the off-diagonal two-point sign of R (`plan-2514-R-astra63.md:15–40`), the two curl legs in 2524-I and the old E and P readings are different liabilities. The earlier on-shell scalar warning (`plan-2514-repair-T-fable.md:205–206` and check `:153`) remains relevant. It does not give an estimate of (D). No round on E, P or T reopens. No continuum lemma resets the two-round count without a proved lemma at a named coupling in the band. One current-model proof dispatch per wave.
3. **Replace a session cutoff by a mathematical handoff.** Maintain one checkpoint with the exact witness and revision, the desired inequality and quantifiers, the best bound with every loss, a live case that beats it, the failed routes and the next calculation with opposite possible outcomes. Resume when that calculation is interrupted. A new session continues the same proof, including unsuccessful work. A proof of a subsidiary bound requires applying it to the live case before declaring exhaustion. A dead method needs an explicit obstruction at its scope or the exact term its best bound leaves uncontrolled. If a genuinely different live way to decide that term is already specified, take it in the same job. End when the estimate lands, fails at stated scope, or all concrete outstanding calculations have been completed and the surviving countercase still passes every proved bound with no new discriminating step specified. Merely listing possible techniques neither earns a restart nor shows exhaustion. No minimum runtime, no two-essay quota. A resource interruption is a checkpoint, never K1–K4. Report inability to continue separately.
4. **Progress and authorization differ.** A proved input at its stated scope counts there. Track its effect separately. For L report the actual lower bound after all signs and omitted scales, for U the upper bound including the unresolved tails. A partial estimate that still allows the whole photon-like deficit does not by itself authorize U. A replacement input earns reduction progress only with the proved input or a checked old-to-new implication, sufficiency and failure of the converse on the same retained class with every new debt included (r8:48–54). A new equivalent test, a normalized UV coefficient alone, a positive spectrum drawn by hand, a formal beta function or a fixed cutoff bound cannot move the crux. Report the existing band yardstick unchanged unless the actual endpoint statement was proved.
5. **Branch.** After C(L), send U only if the lower result on fixed compatible data forces a strictly positive lower limit in U in the gapless alternative. Proving L suffices. A proof with controlled exceptions can also suffice. Merely suggesting an alternative cost does not. If L is open, hold U, use at most the repair below or return for decision. A refutation on one choice reaches just that choice. No shopping across different witnesses. After C(U), a win needs a checked common-data chain, including why hidden massless excitations are excluded. Even that is conditional on the supplied base and addresses the specified group only.
6. **Kills and repair.** K1 refutes only the precise statement contradicted. K2 marks an erroneous step, K3 a spent method, K4 the round ceiling. Only a checked K1 or a failed authorized repair closes the corresponding line at its scope. Keep rule 13(g) eligibility for K2, K3 and a qualifying last failure at K4. Allocate at most one R then C in total, only if the check pins a single changed, falsifiable obligation, a surviving estimate and the link that this repair would restore. Prioritize the earliest dependency. Use Opus 5.6 max for R on an Astra result and Astra max on the mini for C(R). No repair for bare openness, a K1 at the target, or “try something else.” An eligible but unallocated repair stays recorded as such.
7. **Fresh decision.** Stop unused jobs after a checked path, a scope-changing refutation, a changed test, a blocking failure without a usable repair, exhaustion of these slots, a checked competitive estimate, a new top-model crux return or owner change. Specifically screen the outstanding free returns as they land. A direct solution takes priority. Report a path with the full ledger of remaining groups, global forms, existence, identification, nontriviality and UV requirements before deciding on any verification of the construction. This plan authorizes no base replay.

## 4. Owner requirements

**ARGUED.** None. The decision fits the stated model pool and existing mini. No new account, spending, post, permission change or edit to the record. The resource restriction that matters is the one-at-a-time kernel queue. If a platform cannot provide the prescribed model and exact proof checks, retain the work as interrupted until an authorized replacement is available.

**End of the decision and all run texts.** The following is the first author's work. It has no independent verdict yet.


## 5. First run W · author work started here

**Scope of PROVED below.** Written deductions by this author **conditional** on the specified November data and cited checked inputs. Pending 0. No verification of the base, no claim of a gap. I use units \(t_*=1\) for estimates below. Thus a radius \(t^{1/3}\) means \(t_*(t/t_*)^{1/3}\) in physical units. Implicit constants may depend on that choice, the witness, cutoff and profile. They do not depend on \(j,\epsilon\) unless stated.

### 5.1 First test

**PROVED at control scope.** In free Maxwell the centered trace is identically zero. The shear has a nonzero timelike spin-two measure. For example two back-to-back photons moving along axis three with equal linear polarization along one give opposite magnetic directions along two. The electric and magnetic bilinears contribute with the same nonzero sign in the difference of spatial stresses 11 and 22. This persists on an open set of two-particle phase space. Scale invariance of the free field-strength covariance and Wick multiplication make \(S_j\) a fixed positive constant for every \(j\) (see also the checked free test at `next-plan-2569-astra63.md:211–217` and its check `:69–77`). Hence \(B=0\) and U holds, L fails.

Tensor a gapped theory with this free field. With the **total** stress the centered trace still acts just in the massive factor. The pair cannot excite photons and its vacuum output is removed by \(\chi\). At sufficiently late \(j\) its projected output is zero. The shear still sees the free field. The same test applies to weak U(1) only conditional on that decoupling or sufficiently quantitative asymptotics. Taking a stress that acts trivially on an additional translating field would violate implementation on the full field domain (N/`VacuumReconstruction.lean:50–87`). Averaging over coexisting phases cannot substitute for this selected vacuum. These tests refute an axioms-only L. None supplies a matched pure Wilson counterexample. In the other direction a gapped theory has \(\chi(tP)=0\) eventually, hence passes both tests.

### 5.2 What gaplessness costs, including on spiky spectra

**CHECKED inputs.** Use `next-plan-2569-astra63.md:35–65`, especially (1), checked by Claude Opus 5.6 at `next-plan-2569-astra63-check.md:10–27,37–53,80–94`. Use `plan-2569-P-astra63.md:282–306` (6.3), checked by Gemini 4 Carbon, `plan-2569-P-carbon-check.md:11–19,207–232`. Use the positive spectrum of `plan-2514-T-astra63.md:29–68`, checked by Claude Opus 5.5, its check `:194–200`, in the conventions of `plan-2569-E-astra63.md:26–40,53–67` and its Opus 5.6 check. Here \(y(t)\) is \(t^5\) times the positive square root of the separated curl pair at time distance \(2t\). The \(l(t)\) of 2569 takes the infimum over row separations **after** the lower limit of the length roots. In particular \(m_{\rm phys}=0\) forces \(l(t)\ge\kappa>0\) at every \(t\). The step from a small root to a gap includes the full-space translation/rotation argument. W is not an argument that the algebra generated by stress is the whole field algebra.

**PROVED.** Write \(d\rho\) for the positive spin-two measure in (1) of E. The rest spatial traceless norm is \(s^2\|Q\|_{\rm HS}^2d\rho(s)\) against \(d^3p/(2p^0)\), \(p^0=\sqrt{s+|\mathbf p|^2}\). Put \(G=\int g(n)nn^t\,d\sigma\). Its trace is zero, and its pairing with \(\mathrm{diag}(1,-1,0)\) is the integral of \(g^2\), strictly positive. In rest coordinates the test in \(Z_j\) has matrix \(sG/4\). Transport both test indices back before using the rest form. The scalar part, vacuum and null orbit give zero, so with \(a=\|G\|_{\rm HS}^2/16>0\)
\[
 S_j=a\,t^{12}\int\!\chi(tp)^2 s^4\,\frac{d^3p}{2p^0}\,d\rho(s).
                                                                    \tag{5.1}
\]
Let \(I_i=\{s:1/(2t_i)<\sqrt s\le1/t_i\}\). Restrict to this bin and \(|t_i\mathbf p|\le1\) for the lower bound. For the upper bound allow the entire compact support. Rescaling the spatial measure costs \(t_i^{-2}\) in both cases. Hence
\[
 c t_i^2\rho(I_i)\le S_i\le C t_i^2\rho\{1/(4t_i)<\sqrt s<2/t_i\},
 \qquad \sum_{i\ge0}4^{-i}S_i<\infty .                               \tag{5.2}
\]
The last claim uses bounded overlap and finiteness of \(\rho\) down to zero. No regularity across bin boundaries is needed.

The checked curl formula reads
\[
 y(v)^2=\frac{v^4}{3}\int s I(v^2s)\,d\rho(s),\qquad
 I(z)=2\pi\int_{\sqrt z}^\infty(q^2-z)^{5/2}e^{-2q}\,dq .
\]
Thus \(I(z)\le C e^{-\sqrt z}\). For \(2^h\le v<2^{h+1}\), \(h\ge0\), bin \(i\ge h\) contributes at most \(C2^{-4(i-h)}S_i\) by (5.2). For \(i<h\) the growth \(2^{4(h-i)}\) is multiplied by at most \(C\exp(-2^{h-i-1})\), giving at most \(C2^{-4(h-i)}S_i\). The remaining \(\sqrt s>1\) costs \(C2^{-4h}\) by polynomial growth. Use (6.3) with \(D=2\), square, and take \(v\le t_j\). The squared discount costs at most \(C2^{-4(j-h)}\), so the triangle inequality for indices gives
\[
 m_{\rm phys}=0\quad\Longrightarrow\quad
 1\le C\left(2^{-4j}+\sum_{i\ge0}2^{-4|i-j|}S_i\right)\quad(j\ge0). \tag{5.3}
\]
This uses the whole envelope, without assuming a bounded maximum or a pointwise radiative floor.

For \(j\le n\), the sum over \(i>3n\) is \(O(2^{-2n})\) since \(S_i\le C4^i\). Discard a fixed initial set of \(j\)'s and take \(n\) large. For every remaining \(j\le n\), the sum of \(\min(1,C'2^{-4|i-j|}S_i)\) over \(0\le i\le3n\) is at least one, by increasing \(C'\). For each \(i\) its sum over all \(j\) is at most \(C''\log(1+S_i)\). Indeed for \(S_i\le1\) sum the geometric sequence and use \(\log(1+x)\ge x/2\) there. Above one, at most \(O(1+\log S_i)\) distances precede the geometric tail of bounded total. Summing and then using \(n=\lfloor N/3\rfloor\) proves W for **every sufficiently long prefix**.

Take \(\delta>0\) small enough that deletion of \(S_j<\delta\) loses less than half the resulting linear lower bound. For \(w_j=\mathbf1_{S_j\ge\delta}\log(1+S_j)\), \(V_n=\sum_{j=0}^nw_j\), we have \(V_n\ge c n\) eventually. Consequently
\[
 \sum_{j=0}^N\frac{w_j}{j+1}
 =\frac{V_N}{N+1}+\sum_{j=0}^{N-1}\frac{V_j}{(j+1)(j+2)}
 \ \ge\ c'\log(2+N)-C'.
\]
L contradicts U under this alternative. This proof charges a very large peak only for the logarithmic length of the region it can cover. An upper bound on the unweighted density of occupied shells was never needed. This is a **consumer**, with both dynamical payments still outstanding.


### 5.3 Defining the vector and controlling the diagonal

**CHECKED inputs.** Work in the closed stress-word space \(\mathcal K\). Use the chamber and compact-transfer identification in `next-plan-2569-astra63.md:241–257,280–297` and the band bound (2.2) and locality in `plan-2569-P-astra63.md:37–56,64–82`. The latter uses the published spread, including YM/`OS/Slabs.lean:101–121,151–162` and `Phase/Mixture.lean:124–145`. For each stress component and hence \(\Theta\), with \(P_b=\mathbf1_{H\le b}\) on this space, the forms satisfy
\[
                  \|P_b F(0)P_b\|\le C(1+b)^d.                     \tag{5.4}
\]
The vacuum belongs to \(\mathcal K\). For a product with positive imaginary gaps, summing intermediate unit energy bands is norm convergent after outgoing heat or a fixed output cutoff. Each gap gives exponential decay against a polynomial for each adjacent letter. This product has the chamber matrix elements by compact-frequency insertion first, then exhaustion using forward support and damping as in the cited identification. In Gram expressions the left positions are time reflected and coefficients conjugated, including the mixed signs of \(J\). No distribution at a time coincidence is multiplied here.

**PROVED.** Write \(r=|y|\) (the run symbol \(r\) is not used in this section), \(u=y/r\). It is helpful to center the pair spatially and temporally. On every bounded output band put
\[
 U_r(u)=e^{(\tau H+i\mathbf P\cdot\mathbf x)/2}X(y),\qquad
 U_r^\circ(u)=U_r(u)-\langle\Theta(-y/2)\Theta(y/2)\rangle\Omega .
\]
This represents the unordered pair at \(\pm y/2\), defined first for \(\tau>0\), extended evenly to \(-u\). Null sets of directions with zero time separation can be left out. A norm with \(e^{-aH}\), \(a>r/2\), is the reflected four-point norm with centers \(2a\) apart, with vacuum term removed for \(U^\circ\). In particular the projected vectors are measurable, by continuity away from the equal-time equator. Define \(\ell_r=\log(1/r)\) for small \(r\).

For every finite \(b\), arbitrarily small \(\eta>0\) and \(0<\alpha<1\), uniformly in directions, the following two estimates hold for small \(r\).
\[
 \begin{split}
 \|P_b U_r^\circ(u)\|&\le C_{b,\eta}r^{-4-\eta},\\
 \big\|P_b\{r^4\ell_r^2(U_r(u)-U_r(u'))-
        a_0 q_r(J_{uu}-J_{u'u'})(0)\Omega\}\big\|&\le C_{b,\alpha}r^\alpha .
 \end{split}                                                       \tag{5.5}
\]
Here \(a_0=2/\pi^2\), \(q_r\to1\) is real, \(J_{uu}=\sum u_a u_b J_{ab}\). These are statements about the fixed physical theory, with \(b\) independent of \(r\).

**Proof.** The coordinate difference estimate with fixed exterior tests is `next-plan-2514-astra63.md:216–271`, checked by Opus 5.5 at `next-plan-2514-astra63-check.md:47–61`. I use the common real coefficient as justified at `plan-2514-R-astra63.md:82–108`, checked by Claude Fable 5.2 at `plan-2514-R-astra63-check.md:94–105` (historical row 2517). It uses the same matched hierarchy and the centered trace. To pass to arbitrary orthogonal directions rotate the whole separated spectator test back to coordinate axes. The transformed spectator labels range in bounded sets of fixed finite-dimensional spaces by continuity of the action, and transformed positions retain clearance. Expand the labels on fixed bases. The original fixed-label error bound is uniform at that clearance by N/`CorrelationHierarchy.lean:66–88`. Tensor covariance is N/`StressTensor.lean:65–81`. For any two directions take a common perpendicular and subtract the two comparisons. This works also for the reflected orientations.

Here are details of the norm upgrade, including the absolute estimate which does not involve an angular difference. Use the physical OPE through a large fixed child cutoff \(H_c\). For each fixed grade the spectator tests separate the physical field space. Indeed finite dimension and N/`FreeFields.lean:100–110` give finitely many detecting free words. Their measured matrix at a common small **fixed** scale still has full column rank by the mixed scaling limit N/`ScalingLimits.lean:94–121`. Freeze these tests. For the normalized difference the ordinary remainder through \(H_c\) is \(O(r^{H_c-3-\epsilon}\ell_r^2)\). Thus at grade cutoff four the included coefficient vector minus \(a_0 q_r(J_{uu}-J_{u'u'})\) is \(O(r^{1-\epsilon})\) in fixed coordinates, absorbing logarithms by using a smaller loss initially. Each higher grade \(k\) separately costs \(O(r^{k-4-\epsilon})\). No covariance assumption on individual channels was used.

For the raw pair all grades below four have only the unit direction. In the measured frame the only possible nonconstant monomial below four is a linear curvature jet. The shell conditions act on spacetime indices separately for each color, and a linear invariant on the adjoint color space is zero by simplicity. The constant deletes a slot by N/`PerturbativeMatching/Measurement.lean:21–50`. See N/`FreeFields.lean:29–56,100–110`. In the centered two-pair covariance the unit terms therefore cancel. For each remaining grade \(k\ge4\) the raw cost is \(O(r^{k-8-\epsilon})\).

To justify doing both replacements in that covariance, temporarily separate the centers along time by \(z=r^\gamma\), \(0<\gamma<1\). Take \(\gamma\) small enough that \(1-5\gamma>\alpha\) and \(4\gamma<\eta/2\). Choose \(H_c,H_o\) so that \((1-\gamma)(H_c+1)\) and \(\gamma(H_o+1)\) both exceed 24. The argument of R at `:110–128` applies uniformly in these shapes. In detail, for \(n=1,2\) pairs and \(l=2-n\) lone stresses the unnormalized errors from the root remainder and replacing its coefficients by iterated ones are bounded by
\[
 C(1+|\log r|)^M r^{-8n} z^{-4l}
          \big[z^{H_o+1}+(r/z)^{H_c+1}\big] .
\]
Use the root at zero, centers at \(\pm z e_0/2\), child radius \(r\), empty exterior, and each of the finitely many root channels. Extent and separation bounds hold uniformly at each vertex. This is N/`PhysicalOPE/Tree.lean:13–65`, `PhysicalOPE/FusionTree.lean:12–49` and `OPECoefficientLaws.lean:18–27`. Replacing the resulting truncation by the actual moment of the center fields costs at most
\[
 C r^{-8n-n\epsilon} z^{H_o+1-4l-\epsilon}
       \prod_{\rm pairs}(r/z)^{k}
\]
termwise, by the ordinary remainder for the center fields of the indicated child grades. Both errors are \(O(r^3)\) even before normalization. In subtracting the product of means for the raw covariance, the one-pair remainder \(O(r^{H_c+1-8-\epsilon})\) times \(O(r^{-8-\epsilon})\) is harmless as well. Thus one may subtract the products of the truncated means and delete all unit terms exactly.

A pair of fixed center fields at grades \(k,k'\) costs \(O(z^{-k-k'-\epsilon})\) by the ordinary OPE at zero cutoff and the one-point bounds. For the raw centered Gram this leaves at most \(C r^{-8-2\epsilon}z^{-8-\epsilon}+O(r^3)\) by \(r/z<1\). For the normalized error Gram the bound is
\[
 C r^3+C z^{-\epsilon}
  \left(r^{1-\epsilon}z^{-4}
           +\sum_{k=5}^{H_c}r^{k-4-\epsilon}z^{-k}\right)^2 .
\]
Here the difference and its reflected difference use the same real \(q_r\), with the explicitly reflected stress in the bra. This uses bilinear moments after reflection. There is no adjoint law required for OPE coefficients. Choose \(\epsilon\) sufficiently small. The square roots give (5.5) with \(e^{-zH/2}\) in place of \(P_b\), and removal of that heat on the band costs at most \(e^{bz/2}\). This proves (5.5). The temporary separation is essential to the uniform remainder.

**PROVED · local integrability.** With the center at zero the kernel becomes
\[
       K'_\epsilon(p;y)=[\exp\{\lambda(v^0\tau+i\mathbf v\cdot\mathbf x)\}] .
\]
Indeed the center factor removed from \(X\) cancels the half-total exponential. On the support, \(|v|_{\rm Eucl}\le C/t\). The constant term vanishes by \(\int g=0\) and odd terms vanish by \(n\mapsto-n\). Hence \(|K'|\le C(r/t)^2\) for \(r\le t\), uniformly in \(\epsilon\). Since \(\chi\) kills the vacuum, the integrand near the diagonal after the radial measure costs at most \(C_b t^2 r^{1-\eta}\) in norm. This gives absolute local convergence, with no prescription on the diagonal.


### 5.4 The rest of the integral at fixed regulator

**PROVED.** For \(0<\tau\le1\), \(r\) bounded away from zero, \(\|P_b X(y)\|\) is bounded independently of \(\mathbf x,\tau\). To see this, put one unit of outgoing heat on \(X\). The squared norm is a reflected four-point function with all separations bounded below and a fixed positive padding available outside. Use the raw slab cap cited in §5.3 on that finite word (Euclidean and cube distances are equivalent), expand the fixed labels, then remove the heat on \(P_b\). There is no factor growing with the diameter of the word.

At fixed \(j,\epsilon\), for each total \(p\) under the cutoff, \((n,w)\mapsto\mathbf k\) parametrizes an ellipsoidal annulus smoothly and one-to-one on the interior. Indeed the spatial block of \(L_p\) is positive invertible and \(\lambda n\) gives polar coordinates with nonzero radial derivative \(\epsilon\). Pushing the signed measure forward gives a smooth density \(f_\epsilon(p,\mathbf q)\,d^3q\), \(\mathbf q=\mathbf k\), extended by zero with the profile, compact in \(\mathbf q\) uniformly on this \(p\) patch. The time component \(k^0=k^0(p,\mathbf q)\) is smooth there. Integrating by parts in \(\mathbf q\) gives arbitrary spatial decay of \(K_\epsilon\) uniformly on \(0<\tau\le1\), at fixed \(j,\epsilon\). Together with §5.3 this deals with the lower time endpoint. At any other fixed positive \(\tau\) the same spatial conclusion holds with a time-dependent constant by (5.4).

For \(\tau\ge1\) do the spatial integral before estimating the time integral. For intermediate momentum \((E,\mathbf q)\) the resulting factor, apart from the Fourier constant and \(\chi(tp)\), is
\[
 f_\epsilon(p,\mathbf q)e^{k^0(p,\mathbf q)}
 e^{-(\tau-1)(|\mathbf q|-k^0(p,\mathbf q))}
                 e^{-(\tau-1)(E-|\mathbf q|)} e^{-E} .
\]
This factorization is an operator estimate as follows. Keep an enlarged compact output projection, use \(e^{-H/2}\) on either side of the intermediate gap (so \(P_b\Theta(0)e^{-H/2}\) and \(e^{-H/2}\Theta(0)\Omega\) are bounded and finite respectively by (5.4)), and keep \(e^{-(\tau-1)(H-|\mathbf P|)}\) as an input contraction. The remaining function of \(p,\mathbf q\) including \(\chi\) is smooth with compact support. On that support
\[
  |\mathbf q|-k^0 \ge c_j\epsilon,\qquad |\mathbf q|\ge c_j>0 .
\]
For the first use \((|\mathbf q|-k^0)(|\mathbf q|+k^0)=(\lambda^2-1)s/4\) and an upper bound on the second factor. For the second use the compact set including \(\lambda=1\), where a boosted nonzero future null vector cannot have zero spatial part.

Expand this function in a Fourier series on a larger box, with spectral restrictions to that box. The sum of absolute coefficients is at most \(C_{j,\epsilon}(1+\tau)^M e^{-c_j\epsilon(\tau-1)}\) by integration by parts through any fixed sufficiently large order in the seven variables. Each term acts by a unitary multiplier on either side of a bounded operator. The formula itself follows by Fourier inversion in space. For example first expand the compactly supported dependence on \(p\) in the spatial integral in a Fourier series, with summable coefficient bounds in spatial \(L^1\) at fixed positive time by the same integrations by parts. Each coefficient then acts on the intermediate spectral resolution by ordinary Fourier inversion. This avoids assuming a finite-variation joint measure for two spectral arguments of an operator. The bound is integrable over \(\tau\ge1\). The defining integral exists in the stated order for every \(j,\epsilon\). Constants here may grow as \(\epsilon\downarrow0\). In particular this is **not** an estimate of U.

**PROVED · one possible singularity with an actual bound.** A single scalar vacuum leg on a compact momentum patch bounded away from \(\mathbf q=0\) tolerates the inverse null energy difference in norm. On massive shells,
\[
 (E-|\mathbf q|)^{-2}s^2=(E+|\mathbf q|)^2 .
\]
Its squared spectral mass is \(s^2d\mu(s)d^3q/(2E)\), \(d\mu=9d\rho_0\) finite down to zero, and the null \(pp\) tensor has zero trace (`plan-2514-T-astra63.md:49–68`). This proves the claim by bounded integration on the compact patch. It justifies dominated convergence for this one leg with nonnegative extra damping in the denominator. It does not control a restriction of the joint operator multiplier to the shrinking annulus, nor justify taking the null limit of the whole response.

### 5.5 The calibration and the size it loses

**PROVED.** Let \(B_{j,\epsilon}^{<h}\) denote the part of (D) with \(r<h\). Put \(m_2(\epsilon)=\int(1+\epsilon w)^2 f(w)\,dw\). There is a positive constant \(c_0\) fixed by the conventions above such that for \(h\downarrow0\)
\[
 \left\|\frac{t^2\ell_h^2}{c_0 m_2(\epsilon) h^2}
                 B_{j,\epsilon}^{<h}-Z_j\right\|
   \ \le\ o_h(1)\|Z_j\|+C_\alpha t^4 h^\alpha .                      \tag{5.6}
\]
This is uniform for \(t=2^j\ge1\), \(0<\epsilon<1/4\), any fixed \(0<\alpha<1\). In particular a shrinking radius with \(t^4h^\alpha\to0\) gives a relative calibration on \(S_j\ge\delta>0\).

To prove it, use \(a=(v^0,i\mathbf v)\), contracted bilinearly. The half-sphere integral in \(u\) of \(K'_\epsilon(p;ru)\) is zero **exactly**. The angular average over \(n\) made the integrand even in \(u\). Every even power of \(a\cdot u\) has spherical integral proportional to the corresponding power of \(a\cdot a\), first for real \(a\) by rotation, then for complex \(a\) by polynomial identity. Here \(a\cdot a=-s/4\) is independent of \(n\), so the \(g\) average kills it. Termwise integration is legitimate by absolute uniform convergence on compact radii.

Thus subtract \(U_r(u')\) at a fixed direction in the angular integral and use (5.5). For the leading term one may likewise discard \(J_{u'u'}\). If measurability of the chosen OPE representative in \(r\) is not assumed, take \(q_r\) from the real part of the corresponding normalized separated contrast against a fixed nonzero detecting stress test divided by the fixed stress pairing, with \(a_0\) divided out. The cited single-arm estimate changes it by \(O(r^{1-\epsilon})\), with arbitrarily small loss, so (5.5) still holds. The resulting function is continuous at positive small radii.

Keep the quadratic term \(\lambda^2r^2(a\cdot u)^2/2\). The full-sphere fourth moment has form
\[
   \int u_cu_d(a\cdot u)^2\,d\sigma_3
      =b_4\{\delta_{cd}(a\cdot a)+2a_c a_d\},\qquad b_4>0 ,
\]
where \(\sigma_3\) is uniform probability on \(S^3\). Sign changes leave only paired indices. Rotating an axis into the normalized sum of two axes shows the diagonal fourth moment is three times the mixed one \(b_4=\int u_1^2u_2^2d\sigma_3\). The scalar term disappears. The second term gives \(J(a,a)=T(v,v)\) with precisely the mixed Wick sign of (D). Thus the leading contribution is
\[
 \frac{a_0 |S^3| b_4}{2}\,
   \frac{m_2(\epsilon)}{t^2}\,Z_j
           \int_0^h q_r\,\frac{r\,dr}{\ell_r^2}.
\]
Here \(|S^3|\) is ordinary area, the half accounts for the ordered domain, and the quadratic Taylor factorial cancels the cross pairing factor. Substitution \(r=h x\) and domination by a constant times \(x\) give the integral asymptotic \(h^2/(2\ell_h^2)\). This fixes \(c_0=a_0|S^3| b_4/4\).

The error from (5.5) costs \(C t^2 h^{2+\alpha}/\ell_h^2\). In the leading tensor term the Taylor remainder is \(O((r/t)^4)\), so its contribution costs \(C h^4/\ell_h^2\) by the fixed band norm of \(J(0)\Omega\). After rescaling these give (5.6). In particular the unscaled leading norm costs \(O(h^2/(t\ell_h^2))\) by (5.2). Even a perfect sign on this piece misses the required response. It is important to ask how far that loss really extends.


### 5.6 A growing part of the integral can be removed

**PROVED below, conditional as in §5.** The stronger estimate I obtain is
\[
 \boxed{\displaystyle
 \sum_{j\ge0}\ \sup_{\substack{0<\epsilon<1/4\\0<h\le 2^{\lfloor j/3\rfloor}}}
                 \|B_{j,\epsilon}^{<h}\| <\infty .}                  \tag{5.7}
\]
In particular the whole response from a physical radius growing like the cube root of the probing length has finite total **norm**, before squaring. The ball here is Euclidean and centered on the relative separation. There is no assertion for arbitrary angular cutouts. The result does not require that the scalar source has a good null boundary value. First I give the two estimates behind it.

#### A. Separated pairs on an energy band

**PROVED.** For \(R=2^i,\ i\ge1\), \(R/2<r\le R\), and each fixed \(K<\infty\), there is a sequence \(d_i\ge0,\ \sum_i d_i<\infty\), independent of \(K\), with
\[
                \|P_{K/R}U_r^\circ(u)\|\le C_K R^{-6}d_i.           \tag{5.8}
\]
Here and below values on the equator need not be chosen.

Here are the details of applying the local comparison in row 2576 to the **centered trace**. Define \(N_\Theta(b)=\|P_b\Theta(0)P_b\|\), \(w_\Theta(b)=\|P_b\Theta(0)\Omega\|\). For any sufficiently large fixed exponent \(D>3\), larger also than the polynomial exponent in (5.4), put
\[
 M(b)=\sup_{c\ge b}(b/c)^D N_\Theta(c).
\]
Then
\[
 M(b)\le C\sup_{c\ge b}(b/c)^D w_\Theta(Lc),\qquad
 \|e^{-\sigma H/b}\Theta(0)e^{-\sigma H/b}\|\le C_\sigma M(b)
       \quad(\sigma>0).                                             \tag{5.9}
\]
This use extends the field in `plan-2569-P-astra63.md:170–298`, so I detail why the checked proof applies. The second bound follows by splitting energy into intervals of length \(b\), using the compression bound at their maximum upper endpoint and summing the two exponential weights times a polynomial. If \(M(b)>0\), normalize the field at an energy \(c\) achieving at least half the supremum, in units \(H/c\), dividing by \(N_\Theta(c)\). Then the unit compression has norm one and the normalized band bounds are at most \(2(1+u)^D\) at band \(u\). The comparison (5.1)–(5.2) of that paper uses the following facts.

* The smeared field is Hermitian, translation covariant, local with every stress smear and acts on the common domain of all energy powers after time smearing. These hold for a real combination of stress and identity. In particular the matrix between unit energy intervals \(l,k\) after smooth compact time smearing costs \(C_M(1+l+k)^D(1+|l-k|)^{-M}\) for arbitrary \(M\), by integrating the central frequency difference by parts. The domain and locality argument of P:191–199 uses (3.3) for all stress components. Spatial mollification and removing it in all power norms give the time-only case.
* For such a time smear \(V\), the construction \(Q=1+\lambda\int g(s)V_s^2ds\) at P:200–239, with \(g\) the flat positive time weight there, uses only symmetry, these domain bounds and time translation. Its integration-by-parts estimate (5.4) there and bounded-band inversion give a bounded contraction \(Q^{-1}\) preserving the power domain. The proof of locality of the inverse uses only the two inverse identities on that domain. Neither a derivative index nor a transformation of the letter under boosts is used. The bound (5.5) there on the compression of \(1-Q^{-1}\) minus its mean uses the forward cone, the same vacuum and boost representation, commuting translates at spacelike separation and density of compact stress words. All of these are unchanged on \(\mathcal K\). This is precisely the space of P, without a restriction to trace words.
* Consequently the final test at P:258–279 still applies. A sufficiently narrow real probability time smear keeps the unit compression bounded below. The displayed interval bound makes the high-energy tail of the smeared vector on a unit-band input uniformly small. Approximate the low-energy filter there by a time test in the short interval. The inverse estimate forces the expectation of \(1-Q^{-1}\) on that normalized filtered vector to be at least \(3/4\). The local mean comparison makes its vacuum expectation at least \(1/2\), while that expectation is at most \(\lambda\|V\Omega\|^2\). All uniform choices depend on the normalized bounds and test supports alone. Removing the small high-energy tail gives \(w_\Theta(Lc)\ge c_1 N_\Theta(c)\) with \(L,c_1>0\) fixed. This proves the first inequality, including the trivial zero case. The checked proof used here is P §§5–6, `plan-2569-P-carbon-check.md:187–197,207–232`. This argument does not replace a curl by a trace in the small-root gap theorem.

Now \(w_\Theta(b)^2\le C b^2\int_{(0,b^2]}s^2d\mu(s)\) from the scalar spectral formula, since the spatial shell integral through \(b\) is \(O(b^2)\). Thus
\[
                 \sum_{i\ge0}\big(2^{3i}w_\Theta(L2^{-i})\big)^2<\infty .
\]
Indeed at fixed \(s\) the sum of \(2^{4i}s^2\) over \(2^{2i}s\le L^2\) is bounded, and \(\mu\) is finite there. Discretize \(c\) in (5.9) up to one, bounding \(w_\Theta\) by the value at the next larger dyadic endpoint. The sequence \(2^{3i}M(2^{-i})\) is bounded by a constant times the convolution of this square-summable sequence with \(2^{-(D-3)k}\) for \(k\ge0\), plus \(C2^{-(D-3)i}\) for \(c>1\). Hence
\[
                  d_i=\big(2^{3i}M(2^{-i})\big)^2
                  \quad\text{is summable.}
\]

For the reflected Gram of \(e^{-RH}U_r(u)\), all four Euclidean positions are at mutual distances at least \(R/2\). Rotate so that every time difference is at least \(cR\) with \(c>0\) independent of shape. Indeed for finitely many unit difference directions the maximum, over time axes, of the minimum absolute scalar product is positive because finitely many great spheres cannot cover the sphere. Its minimum on the compact product of direction spheres is still positive by continuity. The trace is scalar, so the moment is unchanged. Order the points and put equal heat \(\sigma R\) on each side of each of the four insertions with \(2\sigma<c\), using invariance of the external vacuum. Remaining real spatial translations are unitary and remaining heat factors are contractions. The squared norm is at most \(C M(1/R)^4\) by (5.9). Removing the vacuum component only decreases it. Undoing heat on \(P_{K/R}\) costs at most \(e^K\). This gives (5.8).


#### B. Boosting the second and fourth moments of a finite pair

**PROVED.** Let \(E\) be a radial subinterval of \((R/2,R]\) with \(R=2^i,\ i\ge1\), or of \((0,1]\) for \(i=0,R=1\). For \(l=2,4\) introduce the symmetric array of projected vectors
\[
 F^{(l)}_{a_1\cdots a_l}
    =\int_{\tau>0,\ r\in E} (D_E y)_{a_1}\cdots(D_E y)_{a_l}
                                U_r^\circ(u)\,d^4y ,
       \qquad D_E=\mathrm{diag}(1,i,i,i)
\]
in time-first coordinates (the subscript of \(D_E\) denotes Euclidean conversion). These are compatible on every bounded band. They have finite norm after heat \(e^{-aH}\) for \(a>R\), by the reflected Gram and (5.5) near zero. For the latter, the proof of (5.5) already bounded the norm with heat \(r^\gamma/2\), which can be increased. Put \(d_0=1\), increasing constants at this first interval. With the norm of an array defined by summing component norm squares, (5.5) and (5.8) give
\[
          \|P_{K/R} F^{(l)}\|\le C_K R^{l-2}d_i .                  \tag{5.10}
\]
In particular the radial integration for \(l=2\) at zero is finite. I claim for \(t\ge R\) and a sufficiently large fixed \(K\)
\[
 \begin{split}
 \left\|\sum_{ab}\{\chi(tp)[v^av^b]\}_{p=P} F^{(2)}_{ab}\right\|
   &\le C t^{-2}(R/t)^3\|P_{K/R}F^{(2)}\|,\\
 \|\chi(tP)F^{(4)}\|&\le C(R/t)\|P_{K/R}F^{(4)}\| .               \tag{5.11}
 \end{split}
\]
These gains are needed because multiplying a projected short pair by the external \(t^4\) directly would cost too much. The moments are not assumed to be local Minkowski fields.

**Proof of covariance for this use.** For either rank let \(M\) be the matrix of their Gram spectral measures, defined on compacts by the compatible projections. It is positive semidefinite as a matrix measure. Its entries have finite total variation after weighting by \(e^{-a p^0}\) for every \(a>2R\), by the heat bound and Schwarz. At center separation \(x=(\tau,\mathbf x)\), \(\tau>2R\), write
\[
 G(x)=\int e^{-\tau p^0-i\mathbf p\cdot\mathbf x}\,dM(p).
\]
This is the ordinary Euclidean two-cluster correlation of the **real** moments, with \(D_E\) applied on every index in both clusters. To see the bra signs, time reflection of the internal displacement contributes a minus for each time index, while conjugation changes \(i\) to \(-i\) at each spatial index. Since the total rank is even they cancel. Products of the subtracted means transform the same way. The ordered half-ball is half a full ball for an unordered pair of even degree. One may cut out an inner radius first, where separated integrals are ordinary, then remove it in the two heat norms. Consequently, whenever \(x\) and its rotation lie in the displayed chamber,
\[
 G(Ox)=(D_E O D_E^{-1})^{\otimes l}\,G(x)\,
                  ((D_E O D_E^{-1})^{\otimes l})^t .
\]
Indeed the full Euclidean two-cluster integrand is covariant by rotating both internal displacements and the two centers, using translation invariance and permutation of separated insertions. The transpose here is bilinear.

For a time-space rotation with \(\delta x^0=-x^a,\ \delta x^a=x^0\), its converted generator is \(iB_a\) with \(B_a\) the symmetric boost generator interchanging axes \(0,a\) and zero elsewhere. Let \(b_a\) be its induced infinitesimal tensor action without the \(i\). Differentiating the scalar exponential gives \(x^a p^0-i\tau p^a\) times the exponential. This is \(i(p^a\partial_{p^0}+p^0\partial_{p^a})\) acting on the same exponential. Hence for compactly supported smooth \(\phi\)
\[
 \int (B_ap)\cdot\partial\phi\,dM
              =\int \phi\,(b_a\,dM+dM\, b_a^t).                    \tag{5.12}
\]
For precision, subtract the two sides as a distribution in the momentum variables. Its transform tested on the exponentials vanishes for all real \(\mathbf x\) and \(\tau>2R\). The transform is holomorphic in the complex time variable \({\rm Re}\,\tau>2R\), since polynomial moments after strictly more heat are finite by the forward cone. Continue vertically from any such real \(\tau\). Fourier uniqueness for the exponentially damped distribution gives zero, and the damping can be removed on compacts. This proves (5.12) without rotating any individual point insertion into a real-time product.

Integrating (5.12) on compact tests transported by a finite boost gives
\(M(\Lambda E')=(\Lambda^{-1})^{\otimes l}M(E')((\Lambda^{-1})^{\otimes l})^t\)
for a symmetric pure boost \(\Lambda\) and bounded Borel \(E'\). In fact \(\int\phi(e^{uB_a}p)dM\) solves the linear matrix equation with generator \(b_a\) on the left and \(b_a^t\) on the right. Spatial rotations act in the ordinary way by the rotation formula for \(G\). Thus the measure transforms on covariant indices exactly as required.

**Proof of (5.11).** On the open massive cone use rest measures against \(d^3p/(2p^0)\). To justify this even for singular mass distributions, write \(p=\sqrt s\,\xi\) on the unit hyperboloid. On any compact positive mass interval integrate over a Borel mass subset and view the result as a tensor measure in \(\xi\). Its covariance is independent of \(s\). Averaging the covariance identity with a smooth compactly supported probability on the proper orthochronous Lorentz group makes the measure smooth against invariant orbit measure. In local charts the action map to the orbit is a submersion, so averaging has a smooth kernel obtained by integrating a smooth density in the fiber coordinates. On a compact output patch only compact input patches occur, and local finiteness suffices for differentiating. The density is therefore the inverse transpose tensor transport of a rotation-invariant positive matrix at rest. Recover that matrix by inverse transport integrated on a unit-measure patch. This gives countable additivity in mass, including for off-diagonal entries by polarization. Convert from unit-shell measure by \(d^3p/(2p^0)=s\,d^3\xi/(2\xi^0)\). Exhaust compact positive mass intervals. This is the orbit argument of `plan-2514-T-astra63.md:49–61`, used here without conservation. The omitted null and zero parts cannot contribute to the left of (5.11) and can only increase its right side.

Write \(dM_0(s)\) for the rest matrix in these conventions. On the support of \(\chi(tp)\) rest-to-lab boosts are uniformly bounded, \(\sqrt s\in[1/(4t),2/t]\) and the spatial shell integral is at most \(C/t^2\). For comparison use the same mass range and \(1/R\le|\mathbf p|\le2/R\) inside \(P_{K/R}\). The spatial measure there is at least \(c/R^2\), uniformly for \(t\ge R\). The boosts to opposite spatial directions are symmetric positive inverses of each other. For either rank their tensor powers are also positive inverses. Averaging their squared lengths on any vector dominates its squared rest length, by diagonalization and \(x^2+x^{-2}\ge2\). Thus the integrated trace of \(M\) on the comparison region dominates \(cR^{-2}\int\mathrm{tr}\,dM_0\) over the indicated masses. This proves the second inequality by taking square roots.

For rank two, the spatial traceless part of the rest matrix is a positive scalar measure \(d\nu(s)\) times the Euclidean metric on traceless symmetric matrices. It is orthogonal to all scalar and vector parts by rotation invariance. One elementary way to see this is to rotate a traceless test to diagonal form. Signed axis changes kill its vector pairing, permutations kill its scalar pairing and force a scalar quadratic form on the sum-zero diagonal plane. Rotation and polarization then give the assertion for real tests. For complex off-diagonal pairings one can also use the half turns to separate diagonal from off-diagonal directions and the axis permutations to rule out an alternating invariant on the diagonal plane. Thus the moving angular test on the left, which pulls back to \(sG/4\), has squared norm at most \(C t^{-4}t^{-2}\int d\nu\). In the comparison region the \(00\) test pulls back to a tensor whose spatial part is \(\mathbf p\mathbf p^t/s\). Its traceless projection has squared norm a fixed positive constant times \(|\mathbf p|^4/s^2\). The other rest components cannot cancel this contribution. The \(00\) component alone therefore supplies at least \(c R^{-2}(t/R)^4\int d\nu\) in squared norm. Taking the ratio and square root proves the first inequality. This is a spin-two gain for a finite-radius scalar pair even without any conservation law for the pair itself.


#### C. Summation and interference

**PROVED.** On the interval \(E\) of part B, \(r\le R\le t\), use \(K'\) and Taylor expand through degree four. The remainder is \(O((r/t)^6)\) by evenness and bounded \(\lambda\), uniformly for the full regulator range. The quadratic tensor is the first line of (5.11) times a bounded scalar. The quartic coefficient array is bounded by \(C t^{-4}\) componentwise. Equations (5.8)–(5.11) give the following costs in **norm**, including \(t^4\).
\[
 \begin{array}{c|c}
 \text{degree} &\text{upper bound up to a constant}\\ \hline
 2&t^4t^{-2}(R/t)^3 d_i\\
 4&t^4t^{-4}(R/t)R^2 d_i\\
 \text{remainder}&t^4t^{-6}R^{6+4-6}d_i
 \end{array}
\]
Each is at most \(C R^3 d_i/t\). At \(i=0\) use (5.5) for the radial remainder integral and enlarge the constant on compact radii. All constants are uniform under further radial truncation, including one partial terminal interval. Therefore
\[
 \sup_{\epsilon,\ h\le2^{\lfloor j/3\rfloor}}\|B_{j,\epsilon}^{<h}\|
     \le C\sum_{0\le i\le j/3} 2^{3i-j}d_i .
\]
For each \(i\), summing \(2^{3i-j}\) over \(j\ge3i\) costs a constant. This proves (5.7). A fixed larger multiple of the cube-root radius also works, with its own constant, by allowing a bounded extra number of annuli and treating a finite initial set separately. On that initial set the relative integration domain is compact and the kernels are uniformly bounded off zero.

**PROVED · exact effect on the two questions.** Set \(h_j=2^{\lfloor j/3\rfloor}\), \(B'_{j,\epsilon}=B_{j,\epsilon}-B_{j,\epsilon}^{<h_j}\), \(A'_j=\min\{S_j,\liminf_{\epsilon\downarrow0}\|B'_{j,\epsilon}\|^2\}\), and \(e_j=\sup_\epsilon\|B_{j,\epsilon}^{<h_j}\|\). Then
\[
   |\sqrt{A_j}-\sqrt{A'_j}|\le e_j,\qquad
 \left|\sqrt{\sum_{j\le N} A_j}-\sqrt{\sum_{j\le N} A'_j}\right|
                  \le \Big(\sum_j e_j^2\Big)^{1/2}<\infty .         \tag{5.13}
\]
The pointwise inequality is the triangle inequality followed by clipping at \(\sqrt{S_j}\) and lower limits. It remains true when the unclipped lower limit is infinite. The second uses the reverse triangle inequality in the finite Euclidean norm. Thus U has exactly the same truth value after the deletion. A lower estimate on the retained part strong enough to force positive logarithmic growth of the sum also suffices **for the original problem**. No positivity was assigned to a mixed term. I do not claim that the literal pointwise L is invariant under deletion. At indices where \(\sqrt{A'_j}\) meets a required bound but \(\sqrt{A_j}\) falls below half of it, the bound squared costs at most \(4e_j^2\), summable. This gives explicit accounting for such exceptions. A proof confined to the removed ball cannot alone supply the growing sum required in a gapless theory. This is the precise sense in which (5.7) localizes the outstanding estimate.

### 5.7 Trying to pay for the rest

**PROVED · an upper estimate with both losses exposed.** For some finite integer \(m\) the complete response satisfies
\[
        \sum_{j\ge0}t_j^{-2}
                 \sup_{0<\epsilon<1/4}\epsilon^m\|B_{j,\epsilon}\|<\infty .
                                                                       \tag{5.14}
\]
The proof separates three domains and retains the output cutoff throughout.

* For \(r\le t\), part C bounds the weighted cost by \(C\sum_{i\le j}2^{-3(j-i)}d_i\) without any regulator loss. This is summable.
* For \(r>t,\ \tau\le t\), insert heat \(e^{-tH}\) on \(X(y)\). In the reflected four-point norm the minimum separation is at least \(t\), even if the diameter is arbitrarily large. The rotation argument of (5.8) works with the same lower bound on time differences, as it used only directions. Removing the heat on \(P_{K/t}\) gives \(\|P_{K/t}X(y)\|\le C t^{-6}d_j\) for \(j\ge1\). The same estimate with an enlarged constant at \(j=0\) follows from the slab bound. In variables \(p'=tp,\ \mathbf q'=t\mathbf q,\ y'=y/t\), the kernel on this time interval has an integrable spatial majorant \(C\epsilon^{-m_1}(1+|\mathbf x'|)^{-5}\). Indeed the annular density in the primed variables is a smooth bounded geometric factor times \(\epsilon^{-1} f((\lambda-1)/\epsilon)\), times the angular polynomial in the inverse direction. All inverse geometry derivatives on the support are uniformly bounded because \(p'\) is in a compact timelike patch and \(\lambda\ge1\). A fixed number of integrations by parts in the three spatial variables of the transform costs only a fixed power of \(\epsilon^{-1}\). Time length \(t\), spatial volume factor \(t^3\) and the outside \(t^4\) leave \(C\epsilon^{-m_1}t^2d_j\).
* For \(\tau\ge t\) use the multiplier argument of §5.4 in primed coordinates with \(u=\tau/t\). Put \(e^{-tH/2}\) on both sides of the intermediate gap as there. The norms of \(P_{K/t}\Theta(0)e^{-tH/2}\) and \(e^{-tH/2}\Theta(0)\Omega\) are each at most \(C M(1/t)\) by (5.9) and removal of one outer heat on the band. At \(t=1\) use (5.4). The smooth multiplier in the two primed spectral variables costs at most \(C\epsilon^{-m_2}(1+u)^M e^{-c\epsilon(u-1)}\) in absolute Fourier coefficients, by the same density bounds and compact support. The residual input heat is contractive. Integration in \(u\ge1\) costs another finite power of \(\epsilon^{-1}\), by rescaling \(u-1\). The spatial Fourier inversion contributes \(t^3\) from the change of variables, and time and the outside factor give another \(t^5\). Thus the bound is \(C\epsilon^{-m_3}t^8M(1/t)^2=C\epsilon^{-m_3}t^2d_j\) at \(j\ge1\).

Choose \(m\) at least all these fixed losses and sum. This proves (5.14). The two powers of \(t\) in **norm** and the negative power of \(\epsilon\) are real deficits in this bound. Even at fixed regulator a constant amplitude passes it. Passing to a null boundary by the single-leg argument of §5.4 would ignore the dependence on the outgoing spectral parameter.

**ARGUED · decision after this attempt.** The estimate (5.7) removes an increasing region, including the part where the short-distance sign is under control. It cannot earn a lower bound by comparison with zero. The first unproved physical step is still the size of the complete response on the occupied shells in L, or sufficient growth of the retained sum in (5.13). In particular (5.14) leaves a nearly transparent sector and a persistently absorbing sector both possible. Neither a local Wick contraction nor a positive forward sum rule fixes this choice. I would give this one nonabelian lower attempt and hold U pending its check. If the only available argument for L again factors through a local UV coefficient with uncontrolled complement, that method has spent its case. There is no evidence here against the truth of L in the selected theory.


### 5.8 Two boundary checks for the next author

**PROVED · local contact scope only.** At fixed output band the ordered centered pair, extended by zero to negative relative time, admits an extension through the origin of scaling degree at most four. All such extensions give the same angular integral. Indeed let \(V\) denote that band vector away from zero. Take a smooth compact cutoff \(\psi=1\) near zero, and integrate \(V(y)(\phi(y)-\phi(0)\psi(y))\) on compact scalar tests \(\phi\). This converges near zero by (5.5) with \(\eta<1\). For \(\phi_\lambda(y)=\lambda^{-4}\phi(y/\lambda)\), split at a constant times \(\lambda\) containing the support of the rescaled test. Inside, the subtraction gains \(O(r/\lambda)\) relative to \(\lambda^{-4}\). Outside, the subtraction alone costs \(O_\eta(\lambda^{-4-\eta})\) on integrating \(r^{-1-\eta}\). Thus for each \(\eta>0\) sufficiently small the full bound is \(O_\eta(\lambda^{-4-\eta})\).

The difference of two extensions is supported at zero and of finite order on a fixed compact neighborhood. If the order is \(q\), a test with zero jet through \(q\) is annihilated, by multiplying by a cutoff shrinking to the origin and using Taylor's formula in the \(C^q\) seminorm. The difference is therefore a finite combination of derivatives of a point mass with vector coefficients. Testing individual top jets under rescaling excludes every positive derivative order at scaling degree below five. The remaining point mass is killed by \(K'_\epsilon(p;0)=0\). This applies to the outgoing spectral multiplier as well by its smooth dependence in operator norm on compact \(y\) sets on that band, or by the uniformly differentiable exponential series there. This removes the ambiguity for this **particular ordered band distribution**. It supplies no theorem about the full metric variation or forward dispersion relation.

**PROVED · falsifier of a proposed inference, scalar data only.** Even an everywhere favorable radial sign added to the calibrated size and the two summed bounds would not prove L. In one real dimension take \(S_j=Z_j=1\), and let the cumulative short-ball vector be either \(b\) or \(\tilde b\), where
\[
 b(h)=\frac{c_0m_2(\epsilon)}{t^2}\,
      \frac{h^2}{1+h^2}\frac{1}{1+\log^2(1+1/h)},\qquad
 \tilde b(h)=b(h)+\frac{h^4}{t^4+h^4}.
\]
Both increase from zero. Both satisfy (5.6) since \(\log(1+1/h)/\ell_h\to1\) and the extra rescaled term is \(O(h^2\ell_h^2/t^2)\). On \(h\le t^{1/3}\) the two displayed terms cost \(O(t^{-2})\) and \(O(t^{-8/3})\). Both meet (5.7) and (5.14) with the complete response defined by \(h\to\infty\). The first has \(A_j=O(t^{-4})\), failing L and passing U. The second has \(A_j=1\), passing L and failing U. Thus even discarding cancellation in an optimally signed direction leaves a real **size** problem. These are profiles of numbers only, with no Wightman, covariance, OPE or Wilson realization asserted. They justify no K1 on either proposed input.


### 5.9 Kernel receipts and handoff

**CHECKED by the Lean 4.36.0 kernel · finite algebra only.** In `ym4d-plan-2579/` the preflight scripts used the pinned toolchain and `lean -j1 -M 4000`. The first process queries with `pgrep` and `ps` were unavailable in the sandbox. I discarded the piped count from the failed query. As in the staged row 2576 preflight, the scripts instead checked the process names from `lsof`, requiring a nonempty validated inventory and no diagnostic. Both jobs had zero other Lean processes and 81% free memory at preflight. An initial attempt to adapt a script with a multiline `sed` replacement failed before any Lean job. The corrected scripts and runs are in the scratch folder. Both runs exited zero. `W01.log` includes one unused-premise warning. The final inequality of `cutoff_tail` only needs \(j\le n\), with \(i\ge3n\) used to sum its decay. There were no proof failures.

`W.lean` checks scale exponents, discount and tail inequalities, Wick and boost signs, the fourth-moment algebra, a nonzero traceless square and the annulus and boundary exponents. `Powers.lean` checks tree slack, virtuality, the scalar-leg identity, the calibration factor, comparison exponents, a squared interference identity and the scalar-profile exponent. `W01.source` and `Pow01.source` preserve the exact files run. There is no native decision procedure or admitted proof. These receipts do not check the analytic arguments, the release, or either dynamical conjecture.

Full `W01.log`, including all axiom reports, follows.


~~~text
'ShellResponse.scale_costs' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShellResponse.cone_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
W.lean:21:48: warning: Variable name `hi` is not explicitly referenced.

Hint: The binding can be removed (if unused) or named `_` (if used implicitly). Alternatively, prefix the name with `_` to silence this warning:
  [apply] _hi

Note: This linter can be disabled with `set_option linter.unusedVariables false`
'ShellResponse.cutoff_tail' depends on axioms: [propext, Quot.sound]
'ShellResponse.wick' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShellResponse.angular' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShellResponse.traceless' does not depend on any axioms
'ShellResponse.small_region' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShellResponse.boundary' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShellResponse.boost_phase' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

Full `Pow01.log` follows.

~~~text
'ResponsePowers.tree_slack' depends on axioms: [propext, Classical.choice, Quot.sound]
'ResponsePowers.virtuality' depends on axioms: [propext, Classical.choice, Quot.sound]
'ResponsePowers.null_leg' depends on axioms: [propext, Classical.choice, Quot.sound]
'ResponsePowers.calibration' depends on axioms: [propext, Classical.choice, Quot.sound]
'ResponsePowers.comparison' depends on axioms: [propext, Classical.choice, Quot.sound]
'ResponsePowers.interference' depends on axioms: [propext, Classical.choice, Quot.sound]
'ResponsePowers.profile' depends on axioms: [propext, Quot.sound]
~~~

**CITED · files.** The seven sendable bodies, including the record of W, are under `ym4d-plan-2579/briefs/`. `sources.sha256` pins staged inputs and local public reading extracts. `handoff.sha256` pins the answer, texts, Lean sources, receipts and preflight files. `verification.log` records the packaging checks. `web-01/` and `web-02/` contain public reading data, not proof imports. The single checkpoint is `checkpoint.md`. Nothing was committed, pushed, posted or changed in the record. No subsequent job was dispatched. No heavy numerical job, external model check, base replay or verification of the pending free runs was performed.

**CITED · operational limits.** The allocation uses the model assignment in FINISH row 2579 and the capacity estimate in the brief. I did not independently meter the weekly quota. During file packaging, the system declined both priority adjustments (`nice` and `taskpolicy`). Only text extraction, hashing and receipt checks ran at ordinary priority. No numerical investigation ran. The packaging checks initially detected an extra blank line after RESULT and treated a local Lean warning as a release citation. Both were corrected. The earlier diagnostics are in `verification-first.log`, `verification-priority.log` and `verification-path.log`.

**ARGUED · send now.** Send `briefs/0.txt` with the whole answer, sources and receipts to a fresh Claude Opus 5.6 max session. If it clears the dispatch, send `briefs/L.txt` to Astra max on the mini. Keep the same selected theory. The piece to find is a lower bound at long separation that survives the complete sum.

RESULT: PROVED in writing conditional on the specified November witness and checked inputs, awaiting check 0, the gapless logarithmic shear bound W, fixed-regulator response and calibration, summable norm through the cube-root radius, and a regulated upper estimate with losses. Sixteen finite Lean checks passed. The sign and short-distance size do not pay L. The first unproved step is a sufficient lower response to the two trace sources on the occupied soft shells of that same Wilson vacuum. U also remains open. No gap, strict weakening, checked path through the crux or endpoint change.
