# Expert prompt · Tadeusz Bałaban

*My prompt for this problem, in the spirit of his work. No attribution of words or endorsement.*

> Build a test that separates a genuine gain in four-dimensional Yang–Mills from a bound a massless theory could also pass. A full renormalization group construction costs too much before its first decisive test. A new formula for a decay rate can hide the entire missing estimate. Find the earliest scale where the dynamics must distinguish the two, demand a theorem there with a falsifiable payoff, and trace its use all the way to the continuum spectrum.

**Owner needs — none.** ARGUED. Keep the Clay problem. Ask first what the continuum spectral measure actually has to exclude. A rate for every lattice state down to arbitrarily small spectral weight can cost more than this. The distinction matters only if one can use it to buy a proved estimate. 

**Decision in brief · ARGUED.** Check this packet once, then put one author on the cost of freeing a longer time interval in the same Wilson field. The proof attempt in §5 controls two parts of that problem. The unresolved case is a load invariant under the chosen gauge circles that preserve the temporal links. It includes the physical signal. Equation (24) gives an optional one-row version with a precise price for using it. No gap or band advance is claimed.

## 1. Decision 2564.1

**ARGUED. Send one physics problem after the check.** I would ask how much more compliance a *finite* strip of Wilson links has than its overlapping pieces, under infinitesimal conjugations. By compliance I mean the maximum work against a load, minus a specified quadratic cost. The two sizes are chosen **once in physical units**. The cost includes derivatives with respect to the sampled configuration. One scalar load per spatial link will do. There is a numerical division between success and failure for this test. A massless chain can miss it by a fixed factor even though it passes a qualitative comparison at every fixed aspect ratio.

**ARGUED. What I would change in the question.** The last runs let an author earn more time by controlling contributions whose share of the needed bound could still be zero. I would keep a calculation alive when it changes a bound on the *whole outstanding quantity*, or proves that the part just handled must occur and gives its size in the consumer. Here a solution can use arbitrarily bad absolute conditioning on each finite strip. What has to stay small is the **relative** price of cutting it. We need no measured lower bound for a single-link response, no second moment of its multiplicity, and no predetermined rate for stochastic dynamics. The scalar comparison is itself very ambitious. I know no argument that a physical gap implies it. I would give this one attempt even at the risk that a slow auxiliary mode kills the comparison.

**CITED and ARGUED.** The short sentence about Clay in the brief needs the surrounding identification of the theory. I see no defect requiring a change to [Jaffe and Witten, §§3–4 and footnote 1, pp. 5–6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6). Use the connected compact simple Lie algebra convention of the record, including central quotients. For each such group require a pure theory on four-dimensional flat space with the full Wightman axioms or reconstruction to them, a unique vacuum cyclic for the joint local fields corresponding to invariant curvature and covariant derivative polynomials up to renormalization, Yang–Mills short-distance behavior including the stress tensor and operator products, and
\[
                0 < \inf\operatorname{spec}(H|_{\Omega^\perp}) < \infty
\]
in that very representation. A mass depending on the group is fine. Keep the record's sufficient standard for perturbative matching at each finite order, with the deferral for a finite truncation. The public statement does not specify an order. Start with defining SU(2) for the continuum application because of the available detector. I give the local color argument for general compact connected simple Lie algebra groups. Each still needs its own dynamical estimate and identification. There is no inference by subgroup inclusion.

**CITED.** L denotes the staged lane at row 2564, short note names below are in L/library, Y is the staged November release under `_releases/OpenAI-YM-20261104/lean/YangMills/`, with extension .lean. GOAL.md:10–24 supersedes the section 0 named in the brief. The SHA-256 of cmtev-contract-r8.md matches the pin. See that contract:38–45,48–54,61–100, cmtev-skeleton-r1.md:89–110,116–121, L/FINISH.md:69–73,2426,2431,2672. The old assembly status has no authority over the yardstick. Strong signed even-torus bare SU(2) through \(816009490/10^9\) at minimum period 26 under the stated rooted expansion, the stated effective classes without handover, and the existential weak \(y_F>2^{2800}\) remain as recorded. No change to either endpoint. No verification or replay of the construction. PROVED below denotes a written argument by this author awaiting check 0. CHECKED always refers to the indicated other-model check, at its actual scope. Proposed inputs are GUESSED.

### 1.1 The queue

| Order | Body | Who, at maximum effort | What this decides |
|---|---|---|---|
| Here | P | gpt-6.3-astra on the Mini | Can the two unmeasured color directions be paid for uniformly on the interacting law, and does the finite test reach the full vacuum spectrum? Attempt in §5. Do not send twice. |
| First outbound | 0 | Claude Fable 5.2, or Opus 5.6 at the lead's choice | One check of the decision tests, P and the implication. Reconstruct the threshold, local coercivity and transfer independently. |
| After clearance | S | gpt-6.3-astra on the Mini, one sustained author session | Prove or break the finite scalar comparison (S) below on the actual trajectory. This gets the available physics time. |
| Then | C | Claude Fable 5.2 or Opus 5.6, lead's choice | One check of S, including its first surviving or failed inequality in units of the threshold. |
| Only if earned under §3 | R then C | A different author, Claude Fable 5.2 or Opus 5.6 on the Mini for an Astra failure, then gpt-6.3-astra | One specified repair of a checked defect or method failure. Use the Claude model other than the diagnosing checker when available. |

ARGUED. No second simultaneous author, no separate guide session, no elapsed-minute quota and no automatic second wave. Fable is my default given L/FINISH.md:2671. Use only an allowed model, never an automatic downgrade. The outside thread can continue independently. This is a decision for the team, not a launch.

### 1.2 Why this one

* **CHECKED by Fable 5.2 on I and J, Opus 5.6 on the plan.** See next-plan-2558-astra63.md:188–197, its check:147–169, plan-2558-I-astra63.md:522–540 and its check:404, plan-2558-J-astra63.md:585–606 and its check:1284, L/FINISH.md:2666–2671. The union bound can only spend a loss already present. Its occupation could itself require the desired rate. The multiplicity price has no surviving fraction yet. No dispatch on (62), (J30), a different moment of the price, or B of 2553. The adverse column-law results have the narrower scopes in L/FINISH.md:2664–2665. I do not use 2563 §10 as an established obstruction. The verdicts of the checks alone are sufficient to know which estimates are still open.
* **CITED and ARGUED.** The thermal route has an excellent finite-size consumer (skeleton S1a, S10, S12) but counts even low states unseen in the continuum. The pressure probes in plan-A-astra63-check.md:251, plan-B-astra63-check.md:756 and plan-F-reopened-astra63-check.md:444 have no checked small point here. The independent thread's pressure160i.md:1–13 under _astra-thread/research/mass-gap/ym4d-20261215/followup at supplied bfb92f43cb states a result for \(\beta\ge N^{2+\epsilon}\), N the longest side, unchecked. At fixed physical length the present coupling grows only logarithmically in the lattice side. A proof in that other range needs a transfer. I see no comparable way to make a small increase in the strong endpoint useful, nor a certified landing of the blocked measure in the class of 2194/2197. Large rank needs control back at fixed rank. See opus56-approaches.md:20–57 as a lead only.
* **CITED and ARGUED.** The sign found in the ultraviolet has a different job from excluding a massless tail. See plan-2533-J-astra63-check.md:600, H-check:635 and M-check:355 of that series. Keep the detector and a reflected approximation. Drop the request for repeated improvement of a logarithmic slope. A trace-anomaly monotonicity argument would still have to exclude radiation with a constant limiting coefficient. The scan prior/arxiv-scan-2026-12-22-astra63.md:16–31 itself locates an unpaid slow term. I use no new checker appendix or daily scan as a lemma.
* **CITED and ARGUED.** The closest mathematical ancestors are gap-gamma2-astra.md:73–125,348–417, gap-solve29-astra62.md:333–374,466–502 and its check:440–466, plan-2545-K-astra63.md:92–142 and its check:481, plan-2558-J-astra63.md:194–218 and its check:1284. They include the Bochner formula, relaxation, an upward comparison of cube updates, a conditional arc inverse and a bound for propagation of the fast part. I use the positivity behind the Helffer–Sjöstrand covariance formula and the finite-size idea of Knabe and [Gosset and Mozgunov](https://arxiv.org/abs/1512.00088). Here locality is in **which link carries a one-form component**. Its coefficients can read the whole torus. A patch estimate conditions on no pinned spatial boundary. It compares the work done by conjugation loads over two ranges of component indices on the *same* probability space. The finite-size proof below uses the exact kernel of addition on overlapping intervals. No theorem about tensor-product spin Hamiltonians is assumed for these projections.
* **ARGUED.** In exchange for a more accessible finite question we may pay for extra modes, including topological and non-gradient modes. A gapped physical theory could have very poor auxiliary dynamics. The proposed test never compares an auxiliary eigenvalue to \(a^2\), or asks for convergence of an auxiliary process. It can tolerate an arbitrary common rescaling of the energy. The main risk is a *relative* failure even then. An exact such failure would change the decision. A search confined to positive pointwise curvature would miss the derivative term. See also the scope of the field-dependent warning in gap-agy-seed-approaches-neon-check-astra62.md:104–108.

### 1.3 What to measure · specification 2564.1

**Definitions.** Use one published defining SU(2) Wilson witness and one returned refinement with the same selected character as in next-plan-2558-astra63.md:33–51,216–227, next-plan-2553-astra63.md:338–358 and plan-2524-D-astra63.md:15–23. These are conditional inputs. See Y/WilsonLattice:11–57, PerturbativeMatching:44–53, CutoffTrajectory:30–39 and LatticeFields:50–64. On a periodic hypercube with mesh \(a\), physical period \(P\) and \(T=P/a\) steps use product probability Haar tilted by
\[
                \exp(-V),\qquad V=\beta\sum_p(1-\tfrac12\operatorname{ReTr}U_p).
\]
Each geometric plaquette occurs once. The coupling is that of the construction, \(\beta/\log(1/a)\to\kappa>0\). First refine at fixed period, then take the refined periods to infinity, denoted by a star. Fix the entire collection \(h\) of temporal links, with its **actual marginal**, and write \(\mu_h\) for the conditional probability on the spatial links in all time layers. Never condition further in the definition. A version uniform in h is welcome but not required.

On the product of unit three-spheres of spatial links use real one-forms identified with tangent fields. Let \(d\) denote exterior differentiation in these variables only and \(\delta_h\) its \(\mu_h\)-adjoint. Use the closed form
\[
 {\cal Q}(w)=\beta^{-1}\big(\|\delta_h w\|_2^2+\|d w\|_2^2\big).            \tag{1}
\]
All norms and pairings in this test integrate over \(\mu_h\). Write \(w_e\) in the frame \(\dot U_e=w_e U_e\). For any set I of time rows, \(\mathcal V_I\) denotes fields with zero components off I. Even for a single row, the coefficients can depend on **all** spatial links. No derivative of a temporal link occurs. Use the first Sobolev space, equivalently the completion of smooth forms at fixed stage in (1).

**The scalar.** At the tail of each spatial e, take two based squares in its time slice in the other two spatial directions b,c in increasing order. With \(l=\lceil(1+\beta)^2\rceil\) their paths are \(+b,+c,-b,-c\) and \(-b,-c,+b,+c\), each leg of length l. Let their ordered holonomies be \(H_e,K_e\). These paths fit eventually and have no common edge. Define
\[
 (Bw)_e=\left.\frac{d}{ds}\right|_0
   \tfrac12\operatorname{ReTr}
       (e^{s w_e} H_e e^{-s w_e} K_e).
                                                                    \tag{2}
\]
This varies the relative conjugation with data fixed. It is a linear measurement at each configuration. For real scalar functions \(f_e\in L^2(\mu_h)\) define
\[
 {\cal R}_I(f)=
 \sup_{w\in{\cal V}_I}
       \left\{ 2\sum_e \int f_e (Bw)_e\,d\mu_h-{\cal Q}(w)\right\}.    \tag{3}
\]
The load f may read both loops and everything else. Using constant coefficients or typical random directions would miss the supremum in the next test.

**The windows.** Choose a physical width \(r>0\). For large P let \(n=\lfloor P/r\rfloor\). Mark rows \(s_i=\lfloor iT/n\rfloor\), periodically extended. Use \(I_i=(s_{i-1},s_{i+1})\) on the circle, omitting the two endpoints. Consecutive intervals share the open cell between their centers. Nonconsecutive intervals have at least one intervening row outside both. For m consecutive indices J let \(I(J)=\bigcup_{i\in J} I_i\). Use \(n>2m+4\), automatic on the tail.

**GUESSED · the single outgoing target S.** Find **one** r, an integer \(m\ge 3\) and a finite \(K>0\), independent of mesh and period, such that
\[
 \begin{split}
 (2+5K)\big[1-\cos(\pi/(m+1))\big]&<1,\\
 {\cal R}_{I(J)}(f)&\le K\sum_{i\in J}{\cal R}_{I_i}(f)
                     \quad\text{for every such J and every f}.        \tag{S}
 \end{split}
\]
Require the second line on a common set of h whose probability tends to one in the ordered limits (nested upper limit of the bad probability zero). Both sides use **the same h and f**. The value at a zero denominator must be zero. The constant in the first line includes a deliberately loose lifting cost. The more precise test in §5 may be used if cleared. An estimate growing strictly slower than \(m^2\) in the specified limits for arbitrarily large fixed m at one r suffices. A result with a computable strict pass at one m is enough. Neither the large spatial volume nor the configuration dependence disappears within a strip.

**PROVED conditionally in §5, awaiting 0.** For \(w\) invisible to (2), its cost controls its squared norm by a factor diverging at least as \(c l/\beta-C\), including when w follows the loops. This will let us split that entire kernel into rows at relative cost \(1+o(1)\). If S holds, a patch of m intervals has a lower bound g on the positive spectrum of the sum of the interval projections in (1), with \(g>1-\cos(\pi/(m+1))\). Then the full sum has a positive lower bound independent of T. The inverse in this **form norm** propagates over only a bounded physical distance up to exponentially small error. A time difference removes the stationary conditional mean. Under the stated construction, approximation and detector premises the selected phase has a full positive gap. The implication alone makes no progress claim under 13(d). I do not know S even on one matched witness.

**ARGUED.** The gauge-group test here can separate an adjoint rotation from an Abelian one. Whether it separates four-dimensional pure Yang–Mills from a *nonabelian* radiative phase is precisely in doubt. The conjugation coefficients could encode the whole hard response. This is the main reason for just one attempt and for asking for the *total* ratio. I would decline another plan that kept translating it to a spectral statement about a different process.

## 2. Literal run bodies

The lead attaches the frame, process appendix and footer identifying PLAN (this file), INPUT or the controlling verdict as applicable. The bodies are also in ym4d-plan-2564/briefs. The method of attack on S is open.

### P · already started below

```text
Establish the actual Wilson input behind the scalar test of PLAN 2564.1 §1.3. On the specified trajectory does the entire invisible sector of the relative conjugation measurement (2) admit splitting into individual time rows at cost at most 1+o(1) times (1), uniformly over all adapted coefficients? Does (S) then force a gap in the full physical spectrum with no assumption on the absolute auxiliary relaxation time? The question matters because arbitrary slow auxiliary states and a missing component of the measurement could otherwise invalidate the finite test. Give the complete conditional implication, its first missing estimate and the best direct attack you can make. No construction replay.

G1′. Relative conjugation of two actual spatial holonomies on one layer is the proposed source. In Maxwell and compact U(1) this measurement vanishes. A coexistence label must be removed by the stated phase or stationary argument. A spectator cannot be omitted from a full-space implication.
G2. Test the unmeasured sector at the actual coupling. No restatement of the low block, trace comparison, spatial mixing filter or target decay as an input.
G3. Keep physical width free. Test the claimed implication first on a massless chain and on adaptive color choices. Stop at proof, exact counterexample or the first unpaid estimate after exhausting the concrete argument.
```

### 0 · check this packet

```text
Give the one independent check of PLAN 2564.1 including its §5. Start from the definitions and primary sources. Derive your own verdict before reading the supporting arguments. Check all claims at their actual scope and identify the first failure, if any. Use an independent derivation or data path for the decisive steps, replay the exact receipts under the appendix, and distinguish what the kernel covers.

In particular check the actual conditional measure and temporal seam, the meaning of support, holonomy variation and dependence of the measured coefficients, the constants and uniformity of the invisible sector bound, the passage from scalar dual work to an exact vector decomposition, the kernel of the finite sum, every endpoint of the sliding windows, the threshold and propagation. Check the massless control. Check the time difference, actual reflection, bounded approximation, order of limits, character support and full-space detector with every import stated. Do not replay the base construction.

Check the decision tests in §§1–3, including G1′, G2, G3, previous debits, test registry and what the claim about progress actually says. Compare the primary files behind the earlier local-update, Witten and cut estimates. Give a separate verdict on (i) the proved input, (ii) the sufficient implication and which numerical threshold survives, (iii) whether S is still open, (iv) whether the literal S run can go now. If an optional generalization fails, isolate it. Distinguish a false estimate from a failed proof style and from an unproved comparison. State any single specific repair and what survives. Segregate any new argument of your own as unchecked. No new author job.
```

### S · the physics run

```text
Prove (S) in PLAN 2564.1 §1.3, or show that it fails in its stated class. Use the specification there and check 0's cleared constants. On one matched defining SU(2) Wilson family, does the maximum work of scalar conjugation loads on m consecutive intervals stay below the stated multiple of the sum of their separate responses? One physical width r and one m with strict slack suffice. This would control transmission in the full vacuum sector, even if the absolute cost of a disturbance in a single interval goes to zero. The unmeasured directions have the separate estimate cleared by 0. A result at one fixed lattice size is insufficient.

G1′. The proposed source is the relative rotation of two noncommuting Wilson holonomies and its response when component support is enlarged. Maxwell and weak compact U(1) lose the invisible-sector estimate. A surviving nonstationary coexistence mode must show up in the work comparison or a failed phase premise. A hidden spectator outside the measured links breaks completeness of the cost or the detector. Give a cheap exact challenge or directional guide with a preset failure condition before the main attack. Include at least one load allowed to follow its own holonomies.
G2. The target is the finite variational inequality on the same law and loads. No new low-block, resampling-filter, trace or physical covariance target. An equivalent ratio, a new sufficient assumption or a comparison only for loads independent of the field does not settle it.
G3. Choose r freely, independent of the cutoff and volume. Keep the ordered limits and the common good set. No base replay or bare endpoint increment.

A useful incomplete answer would bound the total worst ratio on this trajectory with a stated deficit to the threshold, or prove a necessary contribution of controlled size and its effect on that same ratio. Report what is left for every omitted load, with the direction of every bound. If refuting, address the existential choices and the probability qualification. Work through changes of method while the whole bound or a mandatory part of it is improving. Apply PLAN §3's stops. Return one result. No obligation to follow the proof of P or any preferred method.
```

### C · check S or R

```text
Give the one check of the attached INPUT against its literal brief and PLAN 2564.1 §§1–3, at maximum effort. Use primary sources and an independent derivation of the key estimate. Rebuild any decisive exact calculation and replay the author's proof files under the appendix. No audit of the base. Test the hardest asserted case, including all adapted loads, both ends of the interval unions, the same conditioning and the nested limits. For a ratio give its direction, the complete numerator and denominator, the part guaranteed to be covered and the actual margin or unpaid amount after every cost. A fixed adverse m or one choice of r alone need not refute existence. Distinguish a physical counterexample from an abstract comparator.

For a claimed replacement prove or disprove both implications on the stated class with the retained hypotheses. For a repair also test the diagnosed step and the complete return to its original consumer. State what holds, what fails first, what remains open and exactly which action §3 permits. Pin the scope of any adverse test, record any earlier debit affecting the decision and specify a single eligible correction only if one exists. Put new arguments of your own in a separate unchecked section.
```

### R · only on the named repair branch

```text
Repair only the single defect or failed proof style identified for repair in the attached controlling verdict under PLAN 2564.1 §3. The corrected obligation is the one explicitly designated there. Keep the original numerical and physical target of that run, including its quantifiers, unless the verdict specifies an exact corrected sufficient inequality. Establish the repaired step and its whole implication back to the same consumer. Say what survives without the correction.

G1′. The source is the conjugation response of the interacting conditional Wilson law. Reproduce the verdict's triggering test first. In Maxwell and compact U(1) the measurement is zero. Account for any stationary label and for every spectator sector in the claimed use.
G2. No renamed rate, low block, resampling criterion or trace sandwich. No additional untested assumption in place of the failed claim.
G3. Keep physical width free and the specified order of limits. Stop on success, a scoped counterexample, recurrence of the same failure or exhaustion of this correction. No second repair and no base replay.
```

## 3. Rule after the returns · 2564.1

1. **One gate before use.** No S before 0. Every author result, including any adverse test, gets one top-effort check by another model before reliance. Different name alone does not make an independent calculation. Do not check a confirmation again. Isolate new mathematical claims of a checker. If one appears decisive, call a fresh decision for its one check before use. Stage the proof sources with the allowed verdicts. No unchecked appendix as an input.
2. **What changes.** Use the in-run, preset challenge of FINISH:70 and the more recent practice of 2554/2559 instead of a separate guide row. Chosen directions give lower bounds on a worst ratio, subject to proving any claimed bounds on the individual work values. Small observed ratios certify nothing. Keep routine obstruction work near one fifth or less. No time limit. Resume an interrupted piece of the same argument from one checkpoint. Stop on solution, scoped refutation or exhaustion. A first reformulation with no change in the total bound gets one chance to extract an estimate in the same session. If it only changes what the remainder is called, submit and stop. No repeat for producing many individually sound identities.
3. **Gate scope.** Retain the three lines of cmteq-owner-decisions-neon.md:65–69 with L/FINISH.md:2426,2431. This is one current-model exploratory question. P is the proof supplied with the decision. It is not a fresh slot for a direct seed or a sharper resampling filter. The projection in the proof acts on link-indexed differential forms, with no resampled law. The price concerns work on finite overlapping sets of indices. It is a potentially stronger sufficient test, with no established equivalence to a prior spent target. I know no checked same-use comparator ruling it out. If 0 finds a duplicate, an adverse-test conflict or a pre-existing exhausted debit, hold that dispatch for decision. No change to any historical verdict by inference.
4. **What counts.** Record a checked new input on the actual family at the scale and scope proved. For (2), the deliverable is a bound for the *whole invisible subspace*, including load-dependent fields, in units of the energy needed to split it. For S report the best complete K and the sign of the first-line slack. If only part is paid, give a guaranteed amount at the worst ratio, with the remaining debit. A finite estimate may stand on its own without proving the desired margin. A reduction counts only if the replacement is proved, or is sufficient and verified strictly weaker with all new debts charged, the same retained hypotheses, an old-to-new implication and a failure of the converse there (r8:48–54). No progress by a conditional implication, a renamed unknown, a control model, or a change of variables alone. Nothing here moves a band endpoint.
5. **Branches.** If 0 clears the finite input and the conditional chain, send S unless the target is already proved or disproved. Discard optional failed branches from use. If S returns an open answer, C still checks it. No ordinary continuation after C. Count by actual estimate across packets, with all prior debits and the two-unsuccessful-round ceiling intact. A mathematical refutation K1 ends only the precise claim refuted. K2 is a faulty step, K3 a failed method within scope, K4 a budget stop. Retain the repair eligibility of FINISH:70. Allocate at most one R/C pair to the first load-bearing K2 or K3, including such a final failure at K4, with a surviving estimate and a single precise correction or changed obligation specified by the check. A defect in P affecting S takes precedence. After a successful checked repair resume only unspent jobs. Carry any other eligibility to decision. Neither plain openness nor a K1 merits a repair of that same statement. A failed repair ends that approach.
6. **Decision triggers.** At a checked path, an exact-scope counterexample affecting the plan, a blocking failure without the stated repair, a changed adverse test, a credible rival physical estimate, new top-model crux result, owner change, or exhaustion after the authorized checks, decide again. Apply rule 14 at FINISH:71 to every adverse use, with test, revision, evidence and exact reach, and have the lead record it. If a test falls, reopen and redo what it rejected in registry order before new work of that kind. The staged test-registry.md:67–77 does not warrant assuming a complete inventory. Budget exhaustion schedules no further work here and is no theorem of impossibility.
7. **On success or failure.** Success gives a proposed path through the crux on the specified witness, conditional on the imports. List those, any exceptional h, same-phase identification and every remaining group obligation before a decision on base work. This packet does not authorize replay. On failure return the actual near-extremizer or first unpaid term and whether it can be seen by a gauge-invariant, nonstationary mark. Do not commission that last question merely on speculation. In particular no follow-up to express the same ratio as a different operator norm. Unused weekly capacity is preferable to that dispatch.

## 4. Owner and handoff

**ARGUED.** No purchase, account, outside communication or owner choice is needed. Reserve the Mini for the physics and apply the indicated memory and job checks. Use only the permitted top-effort checkers. I would spend the next available session on 0. No one should resend P. I have sent no runs or materials, scheduled no jobs and changed no record. This completes the decision independently of the fate of the proof below.

## 5. First run P · started here, separate from the decision

### 5.1 Test before inference

**ARGUED · failure criteria.** A massless nearest-neighbor line must fail the numerical test with a genuine scalar measurement. A proof using a random color as if the response were independent of it must fail when the response chooses its axis after seeing the two loops. In the latter test a nonzero invisible vector with bounded cost per unit norm along the proposed scaling would refute my claimed estimate. I also want to know whether the power of the loop length in that estimate is real. No numerical fit is used.

**PROVED · first control.** Use unit scalar measurement and the deterministic Dirichlet form \(\sum_j(w_{j+1}-w_j)^2\), on equally spaced cells with d lattice edges per cell and field zero at the two outer ends. Load only the m interior pins, with values \(b_i=\sin(i\theta)\), \(\theta=\pi/(m+1)\). A minimizer at fixed pin values is linear between pins by Cauchy–Schwarz on the increments. The matrix on the pins is thus the ordinary Dirichlet second difference divided by d. It acts on b by \(2(1-\cos\theta)/d\) by the sine addition formula and the two zero endpoints. With just the ith interval available only pin i is free and its diagonal is \(2/d\). Maximizing the quadratic gives
\[
 \frac{{\cal R}_{I(J)}}{\sum_{i\in J}{\cal R}_{I_i}}
             = \frac1{1-\cos\theta}.
\]
It fails even the vector test without any lifting loss at a strict threshold. This is a stiffness example, not a Wilson counterexample. With the actual Abelian conjugation measurement both sides would instead be zero and the invisible-sector claim would be the problem.

**PROVED · second control.** Use unit quaternions. Write \(H=h_0+A,K=k_0+D\) with imaginary parts A,D. Conjugation differentiates H by \(2w\times A\). Thus (2) is \(-2w\cdot(A\times D)\). Choosing \(w_e=A\) at a single link and zero elsewhere kills it identically. This field is nonzero in norm by full support. A pointwise lower bound by the scalar is false. The estimate below charges how quickly this particular choice has to vary. The multiplication table used here is the usual \(\mathbf i\mathbf j=\mathbf k\) and cyclic permutations, with each square \(-1\) and the products reversing sign on interchange of different units.

### 5.2 The space in which the interval test is local

**PROVED · finite stages.** For the local argument one can use any fixed compact connected matrix group with nonabelian simple Lie algebra and faithful unitary representation. Use its invariant trace metric (normalized real Hilbert–Schmidt inner product so the defining SU(2) sphere has radius one), and normalized real trace in (2) and in the Wilson action. The one-form norms use the product metric and count antisymmetric index pairs once. Constants in this part may depend on the group and its representation. They are independent of all sizes, h and \(\beta\ge1\). Only the indicated SU(2) case is needed for S.

In a normal orthonormal frame, expanding the alternating derivative gives \(\|\nabla w\|^2\) minus the integral of \(\sum_{ij}\nabla_i w_j\nabla_j w_i\). Integrate by parts in this cross term and in \(\|-\operatorname{div}w+\nabla V\cdot w\|^2\) against \(e^{-V}\). The two orders of the second derivative give their curvature commutator contracted on a tangent index, namely Ricci. First derivatives times \(\nabla V\) cancel and differentiating \(\nabla V\) gives the Hessian. Equivalently, expanding \(d\delta_h+\delta_h d\) on covectors adds the Lie derivative by \(\nabla V\) to the ordinary Hodge operator, with components \(\nabla_{\nabla V}w_i+w_j\nabla_i\nabla_j V\). Thus
\[
 {\cal Q}(w)=\beta^{-1}\left(\|\nabla w\|^2+
      \langle w,(\operatorname{Ric}+\nabla^2 V)w\rangle\right).       \tag{4}
\]
This is the weighted Bochner identity, as in the checked K4 and J11 cited above, here with only spatial variables. The linkwise Ricci term is bounded. Each link meets finitely many plaquettes, each having bounded second derivatives in its slots by compactness, before multiplication by \(\beta\). Consequently, for a fixed C,
\[
 \beta^{-1}\|\nabla w\|^2\le {\cal Q}(w)+C\|w\|^2.
\]
The same holds with ordinary derivatives D of components in the moving group frame and a changed constant and coefficient of \({\cal Q}\), since the frame connection has a bounded term on the component's own link only. In particular
\[
 \beta^{-1}\|Dw\|^2\le C({\cal Q}(w)+\|w\|^2).                    \tag{5}
\]
No multiplicative factor equal to the number of links is used. Below C denotes finite constants chosen by these bounds and the indicated compact-group bounds, allowed to increase.

The first term of (4) is diagonal in the component link, even for coefficients depending on other links. In the Hessian, distinct layers couple only by temporal plaquettes on the same spatial edge in consecutive rows. In particular
\[
 \left|{\cal Q}(w)-\sum_t{\cal Q}(w_t)\right|\le C\|w\|^2,          \tag{6}
\]
where \(w_t\) keeps just the components of row t. Indeed each off-row bilinear pairing is bounded by a fixed constant times the product of the two component norms. Sum using the bounded number of neighbors. The same estimate holds for any grouping of rows.

**PROVED · domains.** I use the classical compact-manifold Rellich compactness and smooth elliptic regularity theorems in their usual forms (bounded \(H^1\) sets relatively compact in \(L^2\), weak solutions of smooth elliptic equations with smooth right side smooth). At each finite stage the product is compact without boundary, the density smooth and strictly positive, the leading parts of the scalar and one-form operators the positive metric Laplacians up to the factor \(1/\beta\). Thus ordinary and weighted Sobolev norms are equivalent there, with no uniform constant asserted. Formula (4) and bounded lower terms show that \({\cal Q}+\mathrm{const}\,\|\cdot\|^2\) is an equivalent squared first Sobolev norm.

A weak zero of (1) is smooth, closed and weighted coclosed. On the product of three-spheres a closed one-form is exact by simple connectivity. For the other groups the same follows by averaging the closed form over left translations. Its periods along every closed curve are unchanged since each translation is homotopic to the identity. The averaged invariant form kills brackets by closedness and therefore vanishes since each simple algebra equals its derived algebra. All periods vanish, so path integration gives a primitive. Pairing the primitive with the adjoint equation gives zero norm of the field. Compactness now makes (1) coercive at each fixed stage and h. Otherwise a unit \(L^2\) sequence with energy tending to zero would converge along a subsequence weakly in \(H^1\) and strongly in \(L^2\) to a unit zero. The scalar case on the complement of constants follows by the same compactness and connectedness. Only positivity, never the size of these two constants, is used. The component subspaces are closed and their algebraic sum on any union equals that whole support space by assigning each component to one interval. This fact uses finite-stage equivalence only.

### 5.3 Color control with a field that sees its own measuring loops

**PROVED · main local estimate.** Let \(b(H,K)\) be the covector (2), identified with a vector, and \(M=b\otimes b\). Haar average on two independent group variables gives
\[
                        \overline M=\alpha I,\qquad \alpha>0.
\]
Indeed simultaneous conjugation rotates the covector by the adjoint representation. The eigenspaces of the real symmetric average are ideals, so simplicity leaves one eigenvalue. The covector is nonzero somewhere. For \(H=\exp(tA),K=\exp(tD)\) the coefficient at order two in the covector applied to X is the normalized real trace of \(X[A,D]\), by cyclicity. Choose a nonzero bracket and \(X=[A,D]\). Its square has strictly negative real trace in a faithful unitary representation. This also shows which use would fail on a torus group.

For any joint field on the conditional measure I claim
\[
 \left|\|Bw\|^2-\alpha\|w\|^2\right|
 \le C\left(\sqrt{\beta/l}\,\|w\|^2
                   +l^{-1/2}\|w\|\,\|Dw\|\right).                 \tag{7}
\]
The Haar average is a reference number. There is **no assumption** that the two holonomies are Haar, independent under the law, or independent of w.

**Proof.** Fix e. For each of its two loops use a straight positive leg, with l distinct forward links. Neither path touches e as a bond. For a unit Lie algebra basis vector X and the jth chosen link, write \(P_j\) for the product along the loop strictly before that link. Differentiate just that link by the left multiplier with infinitesimal generator \(\operatorname{Ad}(P_j^{-1})X/l\). Sum these vector fields over that leg to form Z. It is divergence free for product Haar, since each coefficient is independent of the variable it differentiates. Its norm squared is \(1/l\). On the two holonomies it differentiates the chosen one by left multiplication with X and leaves the other fixed. In fact along its flow each selected link has constant generator. The preceding product changes by left multiplication with \(\exp(s k X/l)\) when it has k earlier selected links, as follows by inserting each exponential in path order. This fixes \(\operatorname{Ad}(P_j^{-1})X\) along the flow. Hence the integral curves are product geodesics. In particular
\[
                           |Z^2 V|\le C\beta/l
\]
by the pointwise Hessian bound used for (4), irrespective of h.

For a coefficient vector \(v=w_e\), write \(N=\|v\|_2,\ D_Z=\|Zv\|_2,\ U=\|(ZV)v\|_2\). Integrate \(Z((ZV)|v|^2)\) with the tilted density. The resulting identity gives \(U^2\le C(\beta/l)N^2+2U D_Z\), hence \(U\le C\sqrt{\beta/l}\,N+2D_Z\) by completing the square. This charge for the change of density also works for adaptive v. For any bounded smooth matrix function F of the pair of holonomies,
\[
 \left|\int v^\top (ZF)v\,d\mu_h\right|
 \le \|F\|_\infty(NU+2ND_Z).
\]
Here \(D_Z\le l^{-1/2}\|Dv\|_2\).

To see that these derivatives suffice, take on the product of two groups the finite-dimensional span of constants and matrix coefficient monomials of the bounded degrees occurring in the entries of M, allowing conjugate entries and all index choices. Translation and the basis derivatives preserve the span. On it the negative sum of squares of the translation derivatives is symmetric for Haar and has kernel the constants by integration by parts and connectedness. Invert it on the mean-zero entries of \(M-\alpha I\). This writes the matrix as a finite sum of basis derivatives of bounded smooth matrices, with bounds depending only on the fixed representation. Pull each term back with its Z. The previous inequality, then Cauchy–Schwarz when summing over e, proves (7). Smooth approximation extends it to \(H^1\). No disjointness **between different measuring sites** is needed. The derivative charged for e acts on its own coefficient, and the sum of all their squared full derivative norms is exactly \(\|Dw\|^2\). \(\square\)

**PROVED · consequences and size.** Fix a large enough ratio \(l/\beta\) that the first error in (7) is at most \(\alpha\|w\|^2/2\). For \(Bw=0\), dividing at nonzero w gives \(\|Dw\|^2\ge c l\|w\|^2\). Thus (5) and (6) give
\[
 {\cal Q}(w)\ \ge\ (c' l/\beta-C')\|w\|^2,\qquad
 \sum_U{\cal Q}(w|_U)\le (1+\epsilon_a){\cal Q}(w),
 \quad \epsilon_a=O(\beta/l)\to0,                                  \tag{8}
\]
for **any partition into groups U of rows**. Here \(w|_U\) means zeroing components elsewhere. Grouping preserves the kernel of B. Constants can be chosen in order from the finite-dimensional inverse on the chosen group, the bounded plaquette derivatives, the fixed frame bound and (6), and finally the ratio \(l/\beta\). With the specified l and running, \(al\to0,\ l/\beta\to\infty\), so the loops fit and the estimates hold eventually uniformly in h. The control from §5.1 with \(w_e=\operatorname{Im}H_e\) has \(\|Dw\|^2\le C l\), by differentiating once at each edge. Its norm squared tends to the strictly positive Haar integral of \(|\operatorname{Im}H|^2\) by the same finite-dimensional mean-zero argument with the scalar function \(|\operatorname{Im}H|^2\) and \(v=1\). By (4) its cost per unit squared norm is at most \(C(1+l/\beta)\). Thus even the order of the invisible cost is tested in SU(2).

**PROVED · also a limitation.** Fix any uniform upper bound on \({\cal Q}(w)/\|w\|^2\). On all those fields (5) and (7) imply
\[
       \|Bw\|^2=(\alpha+O(\sqrt{\beta/l}))\|w\|^2.                  \tag{9}
\]
The measurement retains essentially every such polarization in the mean-square sense. A perimeter estimate for one unweighted loop would give no small parameter for the work with adapted coefficients. This is a reason to challenge this approach. It resolves the visibility issue and could leave nearly all of the difficult dynamics inside the scalar response.

### 5.4 Lifting the scalar inequality

**PROVED.** Fix h and one open list J. Set \(\mathcal V=\mathcal V_{I(J)}\) with norm \(\|w\|_Q^2={\cal Q}(w)\), \(U_i={\cal V}_{I_i}\). Let \(L:\bigoplus_{i\in J}U_i\to\mathcal V\) add the fields. This L is local notation only. Its norm is at most \(\sqrt2\), since within each parity of the open list the spaces are orthogonal by (4). Equip the scalar array with its ordinary \(L^2\) norm. At fixed stage \(B:\mathcal V\to L^2\) is bounded by the norm equivalence. With adjoints in these Hilbert norms,
\[
       {\cal R}_{I(J)}(f)=\|B^* f\|_Q^2,\qquad
       \sum_{i\in J}{\cal R}_{I_i}(f)=\|L^* B^* f\|^2 .
\]
This follows by maximizing the quadratic and by restriction to each interval. It also makes the zero-denominator convention automatic. Measurability of the good event in h follows using countable smooth dense test families for w and f in the suprema and the inequality. At each stage the measures have strictly positive smooth densities on the same compact space, so common dense families suffice. The conditional density is continuous in h.

Assume the second line of S. For any w in \(\mathcal V\), the functional on the range of \(L^*B^*\) sending \(L^*B^* f\) to \(\langle f,Bw\rangle\) is well-defined with norm at most \(\sqrt K\|w\|_Q\). Extend by continuity to its closure and represent it there by y. Then
\[
       BLy=Bw,\quad \sum_i{\cal Q}(y_i)\le K{\cal Q}(w),
                  \quad y_i\perp_Q U_i\cap\ker B.                 \tag{10}
\]
Indeed vectors in the indicated individual kernels are orthogonal to the range. No closed range of B or inverse of a pointwise color matrix has been assumed.

The residual \(k=w-Ly\) lies in \(\ker B\) and satisfies \(\|k\|_Q\le(1+\sqrt{2K})\|w\|_Q\). Assign each row in the union to one covering interval and form \(k_i\) by keeping its assigned rows. By (8), (10), \(w=\sum_i(y_i+k_i)\) with
\[
 \sum_i{\cal Q}(y_i+k_i)\le D_a{\cal Q}(w),\qquad
 D_a=K+(1+\epsilon_a)(1+\sqrt{2K})^2.                             \tag{11}
\]
This is where the new bound pays for a whole missing subspace at once. If \(P_i\) denotes orthogonal projection in the Q norm onto \(U_i\), Cauchy–Schwarz in this decomposition gives \(\sum_i\|P_iw\|_Q^2\ge {\cal Q}(w)/D_a\). In particular the true sufficient slack test is
\[
       [K+(1+\sqrt{2K})^2]\,[1-\cos(\pi/(m+1))]<1.                \tag{12}
\]
The bracket in S exceeds the cost bracket here by \((1-\sqrt{2K})^2\). Under (12) choose g strictly between \(1-\cos(\pi/(m+1))\) and the reciprocal of the cost bracket. Then \(g\le1/D_a\) on the tails. Keep g fixed. This proof also works from a direct bound on the vector decomposition cost in (11), with its own margin to the reciprocal threshold. That alternative would bypass the color input.

### 5.5 Why a test on one finite length suffices

**PROVED · the interval lemma.** Work now with the whole time circle in the Q norm. Put \(A=\sum_i P_i\). Projections at non-neighboring distinct indices have orthogonal ranges. Each pair intersection \(W_i=U_i\cap U_{i+1}\) is the space supported on their open common cell. The \(W_i\) are mutually orthogonal, since even neighboring open cells have a missing row between them. Each \(W_i\) is orthogonal to every \(U_j\) except its two parents. In particular the system keeps the two ends of a patch distinct.

On a list J the kernel of addition is exactly the orthogonal direct sum of the adjacent cancellations \((z,-z)\) on pairs inside J, \(z\in W_i\). At a row covered only once the summand has to vanish, and at a shared row the two values are opposites. Zeroing components is legal in the form domain. This proves the assertion including orthogonality. For a list of fields \(y_i\in U_i\),
\[
 \left\|\sum_{i\in J} y_i\right\|_Q^2
 \ge g\left(\sum_{i\in J}\|y_i\|_Q^2-
      \tfrac12\sum_{i,i+1\in J}
                \|P_{W_i}(y_i-y_{i+1})\|_Q^2\right).             \tag{13}
\]
Indeed \(LL^*=\sum_{i\in J} P_i\) on the union has the lower bound just proved. On the orthogonal complement of the kernel of L the positive spectrum of \(L^*L\) has the same bound, by writing that complement as the range of \(L^*\) using invertibility of \(LL^*\). The subtracted term is exactly the squared norm of the kernel projection.

Let \(x_i=P_i v,\ b=\sum_i\|x_i\|_Q^2=\langle v,Av\rangle_Q,\ d=\|Av\|_Q^2\), and \(p=\sum_i\|P_{W_i}v\|_Q^2\). Since \(P_{W_i}Av=2P_{W_i}v\), \(4p\le d\). Use in each translated J of length m the sequence \(y_i=s_j x_i\), j the position in J, where the \(s_j\) are the positive sine vector of §5.1 normalized to squared sum one. Set \(s_0=s_{m+1}=0\), \(c=\cos(\pi/(m+1))\). The recurrence \(s_{j-1}+s_{j+1}=2cs_j\) gives \(\sum_{j=1}^{m-1}s_js_{j+1}=c\) by multiplication and summation. Thus \(\sum_{j=0}^m(s_j-s_{j+1})^2=2(1-c)\).

Sum (13) over all translates. The diagonal occurs with total weight one, the cross terms with c. The sum subtracted on the right is at most \((1-c)p\) since only internal pairs occur and \(P_{W_i}x_i=P_{W_i}x_{i+1}=P_{W_i}v\). Therefore
\[
 c d+(1-c)b\ge g[b-(1-c)p],\qquad
 \left(c+\frac{g(1-c)}4\right)d\ge [g-(1-c)]b.                   \tag{14}
\]
Let \(\lambda>0\) be the resulting quotient, decreased if necessary to at most one. We have \(A^2\ge\lambda A\), and \(A\) has zero kernel because its ranges span all components. The spectral theorem gives \(A\ge\lambda I\). For the other side, \(d\le 3b\) by the nearest-neighbor cross terms and the arithmetic-geometric mean, including on an odd circle. Hence \(A\le3 I\). We have obtained an absolute lower bound for a sum of **projections in the energy norm**, without any lower bound uniform in a on (1) in ordinary \(L^2\).

### 5.6 From interval projections to actual physical observables

**PROVED · finite pairing.** Suppress h in the notation. For a real bounded observable F define \(u_F\) by
\[
 \langle u_F,w\rangle_Q=\beta^{-1/2}\langle F,\delta_h w\rangle.
\]
It exists by Cauchy–Schwarz in (1). The functional is zero on fields supported outside the rows read by F, since the adjoint integrates to zero in each differentiated variable there. This holds first for smooth w by integration by parts on those factors and then by closure, without a derivative bound on F. Moreover
\[
 \|u_F\|_Q^2=\operatorname{Var}_h(F),\qquad
 \langle u_F,u_G\rangle_Q=\operatorname{Cov}_h(F,G).              \tag{15}
\]
Indeed solve \(\delta_h d v=F-\mu_h F\) on the centered scalar space. At fixed cutoff the scalar coercivity from §5.2 gives a weak solution and elliptic regularity puts \(dv\) in \(H^1\) for a square-integrable right side (or prove first for smooth F and pass by the bounded functional norm). Then \(u_F=\sqrt{\beta}\,dv\) by \(d^2=0\) and (1). Polarization proves the second identity. This is the use of the Helffer–Sjöstrand idea here. Complex observables can be realified or paired sesquilinearly, and finite component sums use the direct sum norm.

On a good h set \(q=1-\lambda/3\in(0,1)\) and \(D=I-A/3\). Then \(\|D\|_Q\le q\). Since \(P_i u_F=0\) for an interval not meeting the rows of F, the field
\[
             (I-D^k)u_F=\tfrac13\sum_{j=0}^{k-1}D^j A u_F
\]
is localized **in components**. In expanding \(A^j\), a product can continue only at the same or an adjacent index. The first interval meets the source, and successive ones overlap or coincide. For \(P\ge 2r\) and sufficiently fine mesh, each cell length is at most \(P/n+a\le 2r+a\), so a step adds at most \(6r\) in physical time. All components are within \(6rk\) of the source, in circle distance. For support distance \(s>6rk\), pairing this expression with \(u_G\) gives zero. Thus
\[
 |\operatorname{Cov}_h(F,G)|\le q^k
      \sqrt{\operatorname{Var}_h(F)\operatorname{Var}_h(G)}.        \tag{16}
\]
The use of (15) at both ends avoids a factor growing with the number of lattice derivatives. No mixing time has been identified with physical time.

**PROVED · what conditioning could have lost.** For a gauge-invariant mark F the conditional mean of \(\tau_j F\) given *all* temporal links is independent of integer row shift j. A translation just shifts that temporal background. At each spatial site, two time circles of temporal links are related by vertex gauges exactly when their ordered products are conjugate. To see sufficiency choose a conjugator at the initial vertex and solve along the links successively. The product identity closes the last equation. A cyclic shift conjugates the ordered product. Apply these gauge transformations simultaneously to the spatial integration variables. Haar, the action and F transform as required. Thus the two conditional means agree even for nonconstant temporal holonomies. This does not assert equality of the conditional means at different holonomy classes.

In particular for \(Z=F-\tau_{u_a}F\) with \(u_a/a\) integral, the conditional mean is zero, as is that of its reversed reflected difference. Equation (16) bounds the **unsubtracted** product of the two separated differences. A bad set of h costs at most its probability times the two supremum norms. There is no claim that a bad set depending on the optimizing load can be discarded. The common event in S matters. At fixed physical time the bad-set term disappears in the ordered limits. The subtracted stationary part need not be small and no inverse of the time-difference multiplier will be estimated.

### 5.7 Full-space consumer with the approximation debt explicit

**CITED hypotheses, CHECKED only at the indicated interfaces.** Use the Wilson marks, admissible bounded approximation L at an even mesh spacing \(u_a\to u>0\), reversed-pair bound, reflected Grams, unselected separated limits and character decomposition in next-plan-2558-astra63.md:42–51,216–227,246–264, checked by Opus 5.6 in next-plan-2558-astra63-check.md:88–132,158–169. See also next-plan-2553-astra63.md:338–358,389–421 and L/FINISH.md:2662. For the selected \(m_W/2\) comparison use plan-2533-H-astra63.md:326–363 and its check:635, with the rotation implementation on all local words, covariance including boosts, spectrum, causal support, cyclicity, smooth separated continuation and nontriviality hypotheses there. See plan-2524-D-astra63.md:15–29,226–249 and its check:249–264,458. These are substantive conditional uses of the November Sussman–Alpöge and collaborators' framework. The proof here does not supply construction or identification.

Concretely take the raw finite spatial differences \(X=X_\rho\) of the mixed stress forming the three curls as in 2558, using \(\rho\downarrow0\) for spatial displacement to avoid conflict with r. Thus opposite rounded displacements, denominator \(2\rho\), the \(iT_{0j}\) continuation convention there, and one fixed set of representatives. Use
\[
 K_Y(s)=\mathbb E[(\Theta Y)\cdot\tau_s Y]
\]
with conjugate reflection about time zero, in the unconditioned law. For each fixed \(\rho\) and accuracy \(\epsilon\) take \(F\) with supremum bounded by \(M_{\rho,\epsilon}\) independent of mesh and period on the tails and
\(\limsup_* K_{X-F}(u_a)\le\epsilon^2\). Both supports have strict time margin less than \(u_a/2\) each way from their center. Use gauge-invariant F. If needed one can replace it by its average over site gauges. Indeed left and reflected right supports in the near Gram are in disjoint open halves, with their incident vertices there. Averaging the two factors independently is then the same as applying a single product gauge change, preserving that Gram since X is invariant. This argument uses strict interior support including the link endpoints as supplied by the cell version. Alternatively include invariance in L. No same-point \(L^2\) approximation is taken as a premise.

**PROVED conditionally.** For integers \(k\ge1\), put
\[
 A_k(Y)=K_Y(ku_a),\quad
 B_k(Y)=A_k(Y)-2A_{k+1}(Y)+A_{k+2}(Y)=K_{Y-\tau_{u_a}Y}(ku_a).
\]
The second translated term on the reflecting side moves *backwards*. Thus there is no coincident insertion in this formula. For every fixed finite list of k, \(B_k\) are nonnegative and log convex on the tail, by the positive Gram of translates with the extra positive shift on the open side, centers separated by \(u_a/2\). All translates fit eventually. Write \(\gamma=-\log q/(6r)>0\). The two supports for \(B_k(F)\) are at least \((k-1)u_a\) apart on long enough circles. Choose the largest nonnegative integer below \((k-1)u_a/(6r)\) when positive, and at zero use Cauchy–Schwarz. From (16) and the bad-set bound,
\[
                 \limsup_* B_k(F)\le
          4 M_{\rho,\epsilon}^2 q^{-1} e^{-\gamma (k-1)u}.         \tag{17}
\]
Real components can use a single Euclidean vector supremum and Cauchy–Schwarz over the component label.

For \(Y=X-F\), \(A_k(Y)\) is log convex up to the reversed endpoint \(K_{\Theta Y}(u_a)\), bounded in upper limit by the reversed raw bound and the fixed supremum. Interpolate on even mesh separations from \(u_a\) to \(P-u_a\), as in 2553:391–400. At fixed k the exponent of the far bound tends to zero after the mesh and then the period limit. Hence \(\limsup_* A_k(X-F)\le\epsilon^2\). The Gram triangle inequality gives \(\limsup_*\sqrt{B_k(X-F)}\le 2\epsilon\). Interpolations with a zero endpoint follow by adding a positive constant Gram before taking logarithms and then taking that constant to zero.

Let \(b_k=\lim_* B_k(X)\), which exists by separated convergence. For \(1<j<k\), interpolate \(B_j(F)\) between 1 and k. The first square root has upper limit at most \(\sqrt{b_1}+2\epsilon\). Take nested upper limits at each fixed k and then \(k\to\infty\) in (17). The fixed but possibly large prefactor occurs to power \((j-1)/(k-1)\). Therefore
\[
 \sqrt{b_j}\le 2\epsilon+
       (\sqrt{b_1}+2\epsilon)e^{-\gamma(j-1)u/2}.
\]
Now take \(\epsilon\downarrow0\). This proves \(b_j\le b_1 e^{-\gamma(j-1)u}\). No control on growth of \(M_{\rho,\epsilon}\) is needed.

The fixed-j character readings of these differences are continuous nonnegative functions with full-support mixture \(b_j\) and positive translate Grams in each character. If the next reading exceeded \(e^{-\gamma u}\) times the first at some character, the first would be positive by the Gram with the third. On an open neighborhood the first would stay bounded below and the ratio above some \(\eta>e^{-\gamma u}\). Log convexity preserves the lower ratio forever. Integrating on this fixed positive-measure neighborhood contradicts the last bound. The same argument works at each consecutive pair. Thus the upper ratio holds in the selected character even if it is not an atom.

Only now send \(\rho\to0\) at each fixed j. In the selected vacuum the resulting reading is
\[
       \int e^{-ju E}(1-e^{-uE})^2\,d\nu_W(E),
       \qquad W_{ij}=\partial_i T_{0j}-\partial_j T_{0i}.
\]
Here \(\nu_W\) sums the three curls' positive energy measures. Weight on any compact interval inside \((0,\gamma)\) would contradict the upper ratio by iteration. Every positive energy below \(\gamma\) lies in a countable union of such intervals. The curls have zero vacuum part by spatial translation and the vacuum premise. Thus the difference has lost no positive energy in the support test. With the stated detector (or its arbitrary-hole argument if the measure vanishes), the conditional conclusion is
\[
                         m_{\rm phys}\ge \gamma/2.                 \tag{18}
\]
The nonempty positive spectrum still requires the nontriviality premise. There is no use of cyclicity of the three curls by themselves.

### 5.8 Direct attack on S · an entire class with a cutoff-independent price

**PROVED · a second input for the actual test.** For defining SU(2), for every h, all m as above and every fixed physical r, the second line of S holds with \(K=1+o_*(1)\) for the orthogonal complement of the loads invariant under a product of residual gauge circles specified below. This statement is about *the entire work ratio* on that complement. It applies with the boxes growing in lattice units. No upper estimate for the invariant part is included. That part can carry all the work. The two measurements must not be averaged as if they had comparable weight.

**A partition identity.** For any w supported on \(I(J)\), there is a split \(w=\sum_{i\in J} v_i\), \(v_i\in U_i\), with
\[
        \sum_i{\cal Q}(v_i)
             \le {\cal Q}(w)+C(a/r)^2\|w\|^2.                     \tag{19}
\]
Indeed put \(v_i=\psi_i w\), multiplying each row component by a real number. Between consecutive pins in J use \(\psi_i=\cos^2(\pi t/2)\), \(\psi_{i+1}=\sin^2(\pi t/2)\) with t the fractional position. Use weight one on the sole interval in each end cell. All other weights are zero. On the support, the weights sum to one. Append an extra coordinate \(\psi_*=\sqrt{2}\sin(\pi t/2)\cos(\pi t/2)\) between adjacent pins and zero at the ends, so the extended vector has squared length one. Adjacent rows in the union have squared difference of extended weights at most \(C(a/r)^2\) since the minimum cell length is at least \(r/a-1\) steps. For the sum of the energies including the extra coordinate, every same-row term of (4) is unchanged. Off-row terms pick up the dot product of adjacent extended vectors, which differs from one by half the squared difference. Equation (6)'s row bound pays the error. Discard the extra nonnegative energy. In particular (19) does not lose a fixed factor on a very large diagonal energy.

**The rotations.** At each spatial vertex x choose a unit imaginary quaternion commuting with the time holonomy there (its axis if noncentral, any unit if central). Transport it down the temporal links to define the generators at every time of that vertex. The holonomy condition makes this periodic. The corresponding \(2\pi\)-periodic gauge rotation fixes h. These circles at distinct spatial vertices commute and preserve the spatial product metric, \(\mu_h\), Q, the component supports and the scalar measurement in the equivariant sense. In detail, on pushing forward a field its component in the frame of (2) transforms by conjugation at the tail, and both loops conjugate there too. Thus pulling back scalar coefficients and forms intertwines B. These choices may be made measurably by using the normalized imaginary part for a noncentral holonomy and a fixed axis otherwise.

Complexify temporarily. Expand in joint integer characters of this finite product of circles by Fourier projection and Parseval. The actions are unitary both in \(L^2\) and in the form norm. For a field w of nonzero character there is a vertex with frequency \(n_x\ne0\). Its vector field X has squared length at most \(C T\) everywhere since it moves only the incident spatial links in every row. Cartan's identity on differential forms gives
\[
 \begin{split}
 \|w\|^2
 &\le |n_x|\|w\|^2=|\langle w,\mathcal L_X w\rangle|\\
 &\le \|\delta_h w\|\,\|\iota_X w\|
             +\|w\|\,\|\iota_X d w\|
 \le C\sqrt{\beta T}\,\|w\|\,{\cal Q}(w)^{1/2}.                  \tag{20}
 \end{split}
\]
Here \(\mathcal L_X=d\iota_X+\iota_X d\) follows on functions and their differentials by differentiating the pullback and extends by the product rule. The contraction norm is bounded by \(|X|\), as is seen in a basis with first vector parallel to X. Approximation by smooth fields followed by the character projection justifies the calculation on the form domain. Sum the squared estimate over the nonzero characters. There is no factor counting the number of vertices.

If the average of f over these circles is zero, the Riesz field u for its work on the whole union also has zero average by equivariance. For this u, (19) costs at most
\[
               [1+C\beta T(a/r)^2]\,{\cal Q}(u).
\]
Write \({\cal Q}(u)=\sum_i\langle P_i u,v_i\rangle_Q\). The squared projected norms are exactly the individual work values. Cauchy–Schwarz and division when nonzero give
\[
      {\cal R}_{I(J)}(f)\le [1+C\beta Pa/r^2]
                              \sum_{i\in J}{\cal R}_{I_i}(f).      \tag{21}
\]
At each fixed P the excess tends to zero. This is one place where the specified running and limit order buy a result on physical windows. The argument does not give uniformity in an arbitrarily fast joint thermodynamic limit.

**PROVED · consequence for the outgoing job.** Each work value adds exactly between the circle average and its orthogonal complement because its Riesz map intertwines the action. Consequently, for a strict pass of S it suffices to prove the inequality on circle-invariant scalar coefficients, replacing K by \(\max\{K,1+\varepsilon\}\) with slack for a fixed \(\varepsilon>0\). This proviso costs nothing for a bound holding for all invariant coefficients. A nonzero invariant load supported at one pin can be taken to be constant in configuration and on a single spatial link there. It has positive response by full support and the smooth field \(b(H,K)\) on that link. Only its own interval has nonzero individual work, which the larger interval union can attain. Thus any such K is at least one. If the bound has strict slack we can make this replacement. The primary brief S still asks for the total inequality. Check 0 must clear (21) before an author uses this simplification.

### 5.9 How a failure can survive the rotation test

**PROVED · necessary features.** Take \(K>1\), suppose at a finite stage the ratio exceeds K and work with an offending load. For a neutral load we can choose the Riesz maximizer u neutral. With \(E={\cal Q}(u)>0\), (19) and the same pairing as in (21) imply
\[
         (K-1)E<C(a/r)^2\|u\|^2.                                  \tag{22}
\]
Indeed \(E^2\le(\sum_i{\cal R}_{I_i})(E+C(a/r)^2\|u\|^2)\) and the parenthesis containing the individual work is strictly less than \(E/K\). In particular (9) applies even if the maximizing field is chosen separately at every h. In the mesh limit an offending sequence carries a definite measured fraction \(\alpha+o(1)\) of its squared ordinary norm. The numerator in S is **work**, so this fact alone imposes no useful bound on the ratio.

There is a further restriction, also for the neutral fields. Keep \(m,r\) fixed and P sufficiently large to put a buffer on both ends of \(I(J)\). On one spatial vertex choose **any** unit color axis. Transport it along the time links through that union and both adjacent rows, with no holonomy condition. Let \(X_0\) generate the corresponding gauge rotation on just the rows of the union and zero elsewhere. Write \(N=\|u\|\) and \(D_0=\sqrt{\beta{\cal Q}(u)}\). For every field supported on this union,
\[
          \|\mathcal L_{X_0}u\|
          \ \le\ C_{m,r}\left(a^{-1/2}D_0+
                                (\sqrt\beta\,N D_0)^{1/2}\right).   \tag{23}
\]
Thus a field as in (22) has relative rotation derivative \(O_{m,r,K}(\sqrt{\beta a})\) **for each vertex and axis**, even though the rotation with a sharp end need not preserve the measure. This is not a bound on the sum over vertices.

**Proof.** Use a vector field X of vertex rotations equal to the transported one on the union and its immediately adjacent rows, then going linearly to zero over \(L=\lceil r/a\rceil\) rows on each side. It is Killing for the product metric, divergence free for product Haar and has \(\|X\|_\infty\le C_{m,r} a^{-1/2}\). The spatial plaquettes are unchanged. A temporal plaquette at that vertex sees only the *difference* of two successive ramp values. To see it, move the two gauge factors to the common time bond by cyclicity, transport one across it and use that the two generators then agree. The remaining insertion is an exponential of the generator times that difference. Consequently
\[
      \|X^2 V\|_\infty\le C\beta/L,\qquad
          d(XV)\ \text{has no components on the union}.
\]
Only the ramp plaquettes occur in XV. The buffer of one row keeps their spatial links outside the support.

Put \(A_0=\|\mathcal L_X u\|\) and \(U_0=\|(XV)u\|\). Since X is Killing, \(X|u|^2=2\operatorname{Re}\langle\mathcal L_Xu,u\rangle\) pointwise. Integrating as for (7) gives \(U_0\le C\sqrt{\beta/L}\,N+2 A_0\). The ordinary codifferential commutes with the Lie derivative of a Killing field. In \(\delta_h=\delta+\iota_{\nabla V}\) the only commutator is contraction by \(\pm\nabla(XV)\), zero here on u. Pair Cartan's identity for \(\mathcal L_X u\) against \(\mathcal L_Xu\) and move d to the other side. The first term becomes
\(\langle\mathcal L_X\delta_h u,\iota_X u\rangle\) up to conjugation. Move \(\mathcal L_X\) back by its weighted adjoint \(-\mathcal L_X+XV\), using \([\mathcal L_X,\iota_X]=0\). The second term is bounded by \(A_0\|X\|_\infty\|du\|\). Thus
\[
 A_0^2\le C\|X\|_\infty D_0 (A_0+U_0)
 \le C_{m,r} a^{-1/2} D_0 A_0+C_{m,r}\sqrt{\beta}\,D_0 N .
\]
Solving the quadratic gives (23) for X. For \(X-X_0\) the Lie derivative acts only by exterior-variable derivatives of coefficients, since u has no exterior components and the vector fields act separately in their own rows. All these derivatives have total squared norm at most \(D_0^2\) by the mixed exterior-interior entries of du. The correction is bounded by \(C_{m,r}a^{-1/2}D_0\). This proves (23) first on smooth supported fields and then by density, with no need to differentiate a nonsmooth optimizer twice. \(\square\)

**ARGUED · where the attack stops.** Instantaneous conjugation charges are not the residual circle charges. The approximate invariance in (23) does not permit integrating over arbitrary finite turns under a sharply changed density or summing the small error over the spatial volume. Even perfect invariance is compatible with a fluctuating local color singlet. The low-cost invariant field could carry all the amplification from one interval to m. I cannot bound its gain below the threshold, or construct an offending sequence meeting the quantifiers. The unexplained part is the complete invariant work ratio of (3) in S, including loads correlated with both loops. In particular no estimate on its worst case follows by using (21) on a typical noninvariant load. This is the point to give to S, conditional on 0. No new job on just (22) or (23).

### 5.10 A check on the real size of the remaining question

**PROVED · one loaded row suffices if all its colors are allowed.** This is an optional way of stating the size of the remaining estimate. It is not a separate dispatch or a strict weakening. In particular it puts a limit on the usefulness of the color calculation. A proof using arbitrary vector loads throughout could avoid that calculation.

In (3) replace the linear functional by \(\int g\cdot w_{s_i}\,d\mu_h\) with an arbitrary \(L^2\) vector field g on the spatial links of **one** pin, allowed to read the whole configuration. Denote the response by \(R^v_I(g;i)\). On the same good sets as in §1.3 consider
\[
       R^v_{I(J)}(g;i)\le D_m R^v_{I_i}(g;i)
                   \quad(i\in J,\ \text{all }g,J).                \tag{24}
\]
Here \(D_m\ge1\). Even just a comparison from the one interval to the centered union of \(2m-1\) intervals at this pin suffices for (24) by inclusion. The following two claims use the same law, r and grid. The integer length in the conclusion may change.

* If at one fixed m we have \(mD_m[1-\cos(\pi/(m+1))]<1\), then there is a positive global projection bound as in §5.5 and a pass of S at some fixed length.
* S implies (24) with one constant independent of **every** fitting length, including after replacing the numerator by the whole time circle. In particular an unbounded sequence of *required* factors that survives the probability and scale choices would be a genuine objection. A finite large ratio at a single r is insufficient.

**Proof.** On \({\cal V}_{I(J)}\) let E be the subspace vanishing on all m pins. It is the orthogonal sum of the open cells between pins, including the two end cells, by (4). Split \(w=w_0+w_1\) with \(w_0\in E,\ w_1\perp E\). In each \(U_i\), (24) gives a \(y_i\) agreeing with \(w_1\) at that pin with \({\cal Q}(y_i)\le D_m{\cal Q}(w_1)\), orthogonal to fields of \(U_i\) vanishing at its pin. To see this apply the functional extension in (10) to the single restriction map onto that row, with all \(L^2\) tests g. Equivalently minimize the quadratic cost of matching that pin exactly. The two neighboring cells lie in \(U_i\), and every other open cell is orthogonal to \(U_i\) since even the closest has a pin row separating them. Hence \(y_i\perp E\). The sum agrees on all pins, so \(w_1-\sum_i y_i\in E\cap E^\perp\) and is zero. Assign the orthogonal cells of \(w_0\) to any parents. The total split cost is at most
\[
             {\cal Q}(w_0)+mD_m{\cal Q}(w_1)\le mD_m{\cal Q}(w).
\]
Use (13)–(14) with \(g_{\rm gap}=1/(mD_m)\). This proves the projection assertion.

For the reverse direction any global \(A\ge\lambda I\) implies the whole-circle work is at most \(1/\lambda\) times the sum of the interval works by applying the bound to its Riesz field. Only interval i contains pin \(s_i\). This proves (24) with \(D_j=1/\lambda\) at every length j. Applying the split just proved at length j and pairing with the work functional as for (21) gives the second line of S with \(K=j/\lambda\). For some sufficiently large **fixed** j the first line holds since \(1-\cos x\le x^2/2\). The very same good h suffice on that tail. This proves both claims.

**PROVED · checks on that statement.** The massless chain of §5.1 has a response ratio \(2i(m+1-i)/(m+1)\) for its ith pin alone. Indeed with the other pins free the minimizer is linear to each end from the one loaded pin, with inverse compliance \(1/(id)+1/((m+1-i)d)\), against \(2/d\) in its own cell pair. The central ratio grows linearly. Conversely on the SU(2) conditional law (19)–(21) apply to a vector load with zero projection on the same invariant sector, with the natural pullback action on forms. Its pin ratio is bounded by \(1+C\beta Pa/r^2\), with no factor m, since only one single interval responds. This is a uniform separation from linear growth on that entire sector.

**PROVED · why borrowing this from a charged direction is difficult.** For one of the residual generators X its pointwise length L is constant by bi-invariance, counting the incident links. The sharp Cauchy–Schwarz step in (20) uses
\(\|\iota_X w\|^2+\|X^\flat\wedge w\|^2=L^2\|w\|^2\)
by splitting along X. It gives \({\cal Q}(w)\ge n_x^2\|w\|^2/(\beta L^2)\) at nonzero charge. If one tries to multiply an invariant field by a charged scalar F, then pointwise \(|dF|^2\ge n_x^2|F|^2/L^2\) by differentiating in that very direction. The pure multiplier cost in (1) is \(\beta^{-1}|dF|^2|w|^2\), by the same wedge and contraction identity, using a real scalar derivative or, for a complex F, a real field w. This term alone can consume the whole guaranteed lower bound on \(Fw\). Dropping the signed cross terms in an upper estimate cannot extract a positive reserve by this argument. No adverse conclusion for a different use of charges follows.

**ARGUED · allocation after this attack.** The unbounded quantity to control has become particularly concrete. Free the two sides of a single forced spatial row within a *finite* physical interval, keeping the law fixed. Can its invariant response increase by less than the threshold in (24), or can one win directly at S? The tasks have a joint answer when one is allowed to choose the lengths. No new slot, no imposed algorithm. The complement estimate is genuinely at the requested scale, but a gauge-invariant stress source is exactly in the difficult class. Neither the noncommuting color estimate nor the charge calculation distinguishes that class from neutral radiation yet.

### 5.11 What to check and what I did not check

**ARGUED · handoff to 0.** Treat this attempted S calculation as a first debit on the same finite-window question for scheduling, including its one-row form. There is just one more ordinary author slot here. Test (7) especially with coefficients adapted to the selected leg, (13) with the actual pair intersections, (15) with nonsmooth data, and (17) after conditioning. Check separately the claims for nonzero character in (20)–(21), the buffer in (23), and the end cells in (24). A failure of (23) or of the optional pin argument does not enter (1)–(18). The charge estimate is not needed for that implication either. If P holds, the physical priority is S. If the pin test is used, an equivalence after changing m earns no reduction under 13(d).

**CITED and scope.** The public method references are Jaffe and Witten as linked above, the Helffer–Sjöstrand representation (see also [Jon Johnsen's study of the identity](https://arxiv.org/abs/1703.10011)), and the finite-size work of Knabe and Gosset–Mozgunov cited in §1.2. The covariance and interval arguments needed here are given above for the operators used here. Local reference PDFs are in the separate clay, covariance and literature directories under ym4d-plan-2564. Other exploratory search results supply no premise. No external numerical input, simulation, other branch result, construction replay, historical adverse decision or novelty assessment is part of the proof.

**CHECKED by the author · finite algebra only.** Under ym4d-plan-2564 the files Window.lean and Pin.lean use core integer identities and inequalities after clearing denominators. Window covers the three-coordinate products, the adaptive zero, completing the score square, pair projection algebra, the loose lift compared with (12), the cleared identity and order step of (14), a circle cross bound and the time-difference multiplier. For threshold_slack and threshold_pos use \(c/d\) for the cosine, \(u/v\) for g, x for b, y for the squared norm called d in (14), and r for p, with a common scale on squared norms. Pin checks the indicated grid separations, the extra-coordinate identity, the resistance algebra and odd middle pin, the three-coordinate contraction identity and the list polarization sum. The integer theorems are receipts for the arithmetic only. The polynomial, norm and trigonometric arguments over the reals are given by hand. The kernel does not certify the probability estimates, functional analysis, coverage of actual states, limit passages or the gap.

**Execution.** The first in-shell process check failed and the piped diagnostic inventories were unusable. See failed-preflight.zsh and failed-preflight.log. I discarded apparent zero counts. Standalone inventory worked as in L/ym4d-plan-2558/J-2562/preflight.js:1–19. My preflight.js and pin-preflight.js record the calls. Before each actual Lean job a successful untruncated standalone process list had zero Lean matches and memory_pressure indicated 69, 70 and 70 percent free respectively (preflight.tsv, columns trial, inventory exit, rows, matches, memory exit, percent, verdict). Each invocation used the version 4.36.0 override and the specified single job and memory limit on the Mini. No parallel Lean or heavy numerical job by this run. An initial scan filename missing its author suffix was corrected. Broad inventory output and a failed extraction of web metadata were replaced with targeted reads. No missing part of truncated output is evidence.

**Execution note.** The system denied the priority adjustment by nice on the short file-consistency check. The check itself exited successfully (verify.log). It compares the five literal bodies with their files and the named receipts with the logs. It performs no numerical research or proof computation. No model check has been carried out by this run.

**FAILED · window-1.log, exit 1, verbatim.** The missing lemma caused an error placeholder. This build is discarded in full. There was no source placeholder. I replaced the invocation by a sign split and the elementary product inequality.

```text
'Window.cross_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window.adaptive_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window.square_score' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window.overlap_projection' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window.doubled_lift_slack' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window.threshold_slack' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window.threshold_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
Window.lean:51:12: error(lean.unknownIdentifier): Unknown constant `Int.mul_self_nonneg`
Window.lean:50:25: error: unsolved goals
x y : Int
⊢ 2 * x * y ≤ x ^ 2 + y ^ 2
'Window.circle_bound' depends on axioms: [sorryAx]
'Window.positive_energy_factor' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**CHECKED · window-2.log, exit 0, verbatim.**

```text
'Window.cross_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window.adaptive_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window.square_score' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window.overlap_projection' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window.doubled_lift_slack' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window.threshold_slack' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window.threshold_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window.circle_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Window.positive_energy_factor' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**CHECKED · pin-3.log, exit 0, verbatim.**

```text
'Pin.open_cover' depends on axioms: [propext, Quot.sound]
'Pin.gap_belongs_to_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'Pin.add_hidden_partition_coordinate' depends on axioms: [propext, Classical.choice, Quot.sound]
'Pin.pin_resistance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Pin.odd_middle_pin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Pin.cross_contraction' depends on axioms: [propext, Classical.choice, Quot.sound]
'Pin.off_axis_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Open obligations.** The finite arguments above await the one other-model check. No uniform comparison for the invariant loads has been established, including after taking r and m free. My proof also does not identify any specific matched witness unconditionally, verify the physical stress or full hierarchy, complete the perturbative matching or establish the other-group dynamical bounds. Supporting files, including the separate run texts, receipts, verification script and one checkpoint, are under ym4d-plan-2564. No change to the lane or its ledger.

RESULT: PROVED in writing pending check 0 — the Wilson color estimate (7)–(9), the entire nonzero-charge work bound (21), the necessary restrictions (22)–(23), and the finite comparison and conditional full-gap implications including (24). Lean checked only the stated finite algebra. FAILED to bound the invariant response or prove the gap. First unproved dynamics step is (S) for invariant loads on one matched family, with the stated uniform margin and good-set probability. Check 0 first, then one S if cleared. No endpoint moved.
