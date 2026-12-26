## 3. Sub-lines with an untried, specific next step that would carry the gap

**There is none.**

I compared the last named step of every entry with your two conditions: (1) specific, untried, and with a way to do it; (2) an estimate at large physical distance that is true for SU(2) and false for photons. No step meets both. One step comes close in form: entry «oneform», an explicit inequality that nobody tested. I expect it to be false for SU(2) at large beta (point a below). The other steps fall into two groups.

- **False for photons, but only a bound to be proved, with no way named:** entries «onebox», «shear» (the dip), «patch», «label», «j9», «logheat», «zeros», «twist» (wide version), «hyper», «as53», «aw54», «fourarc», «assign», «surface», «noise», «seams» (first step), «walls», «fullseed», «dense», «labels», «purity», «bj» (first step), «tp142», «ratios» (bound on A), «doubling» (corrected power), «endpoint», «terminal» (earlier periods), «twowindow», «digits», «count».
- **A concrete test or a method exists, but the statement is also true for photons, or it speaks only about short distances:** entries «packets», «adjoint», «ma57», «residual», «signed», «power», «bj» (second step), «ratios» (bound on G), «stopped», «inverse», «holes», «polar», «cells», «faces», «noisefield» (fixed noise).

The other entries were refuted, replaced, or have no next step.

As a cross-check I listed every passage in F/*.md that starts with "Next" (about 350 passages, `work/sweepH/nextpass.py`) and read the beginning of each. Apart from entry «oneform», I found none that comes with a method for an estimate that is false for photons.

### The ones that come closest, and why each falls short

**a. One inequality on a finite box (entry «oneform», OL97c).** This is the only last step in the thread that is an explicit inequality with a stated first move. Nobody tried it. It is false for photons. So it needs a closer look. I expect that it is false for SU(2) at large beta as well. Then it cannot supply the estimate.

- What it asks. If the inequality holds for all boundary values, then for every local source F the response L^(-1)F of the local Langevin dynamics has a gradient that decays like e^(-h j) in the time direction, on all large tori ((5), F/outside97c.md:60-64). That is more than decay of the correlations.
- Why I expect it to fail at h = g a. The topological charge is almost conserved by this dynamics. It can spread. It disappears only when an instanton shrinks to the lattice size. The usual semiclassical count gives about a^(22/3) such events per site and unit of dynamics time, that is a^(10/3) per physical volume, up to powers of beta. The inequality needs a rate of at least about beta h^2, that is a^2. Since 10/3 > 2, it fails for every g > 0 once beta is large. The largest h it can reach is about a^(5/3).
- In detail: put A = gradient of the slowest mode of L into (4) (F/outside97c.md:48-52). The part without the time tilt is the rate of that mode. The tilt subtracts about beta h^2. The weaker form with the constraints (11) does not take this field, but it still implies (5), and (5) fails for the same reason.
- The thread did not see this. Its control is a Gaussian chain (F/outside97c.md:179), which has no such charge.
- Check on a model that can be computed: a ring of planar rotors with a nearly conserved winding number (`work/sweepH/rotor.py`). At beta = 10 the true decay rate is 0.053, but the inequality can hold only for h below about 0.0006. At beta = 4 there is no conflict yet.
- Status: an argument, not a proof. I took the semiclassical count from memory. The record has the same expectation for single-link updates, marked as a guess (record/library/gap-purity-strategy-mine-fable.md:130).
- The same objection applies to every plan that asks for a spectral gap or exponential decay of a local (single-link) dynamics at rate a^2 on tori. It does not apply directly to the sibling CP57 (3), which only uses time sums of row readings. These are even under time reflection, and the charge is odd. But for CP57 no way to build the field it needs is named: {{F/critic57.md|90|No implication here produces that estimate.}}

**b. First heat crossings b_j (entry «bj»).** This is the cleanest formulation in the thread.

- What is proved there: let b_j be the first coupling at which the heat U_j on the cube (2j)^3 reaches a small constant d. At every coupling up to b_j all cubes of side at least 2j contract at rate q/j, q fixed (F/frontier142.md:7-32, (1)-(2)). So if lengths are measured in units of j at the coupling b_j, the gap is there, uniformly.
- First missing part: b_j has to go to infinity. F/frontier142.md:57 shows that [0, b_infinity) is exactly the first interval of couplings with a positive rate. So this part says: a gap at every fixed coupling. It needs no uniformity in the coupling. It is false for compact U(1). No method is named. The file offers the comparison beta_m^per <= b_(Km) with K>4 (F/frontier142.md:76), also without a method.
- Second missing part: one local reading must survive at b_j (F/frontier142.md:77). This step is specific, and nobody tried it after round 142. But it is a lower bound on a correlation. It excludes nothing that photons do, so it is about nontriviality and not about the gap.
- My remark (checked by hand): on the torus of side 2j itself, the second part follows from a bound U_(j/2) <= K at b_j. The sum of the squares of the weights x_k is d and the sum of the x_k is at most K, so the largest x_k is at least d/K, and the lowest level has energy at most (2/j) log(K/d). This is your input (b) at one fixed shape. It is open.
- Verdict: useful as a formulation. Not a step towards the estimate.

**c. Doubling with the right power (entry «doubling»).** The test is a(2n) <= K n^p a(n)^2 for late n. Round 129i named it with 0 < p < 3 (F/sources129i.md:28). Round 132i narrowed it to p < 1/11. Then it was found false for p < 3/2 and retired (F/entropy133.md:112, F/dispersion138i.md:3-16).

- The right range is 3/2 <= p < 3. A gapped theory with an ordinary particle has a(2n)/a(n)^2 of order n^(3/2). Photons have n^3. I found no attempt with such a p at large beta, in the thread or by search in `record/`.
- It falls short for two reasons. No way to prove it is named; it is the gap at fixed coupling in other words. And to start the iteration one needs a late period n with 2^p K n^p a_beta(n) < 1. The best proved power is 0.2151 (F/heat170i.md:7-24), so for p >= 3/2 no such period is known.
- My remark: write x(n) = n^3 a(n). If your input (b) held (x bounded), then any small gain would give the gap: x(2n) <= K (n/L)^(-g) x(n)^2 for all n >= L, with some g > 0 and one physical length L. Photons have g = 0 exactly. One massive particle has g = 3/2. This says how little is missing in this form. It does not say how to get it.

**d. Two raw ratios on one November run (entry «ratios»).** Two ratios of ordinary partition functions, A and G, have to be bounded (F/sources145.md:9-24).

- The bound log A <= D log L carries the gap: in the photon-like window {{G|84|$\log A\sim(\pi^2/15)(s/B)^3$}}.
- Two attacks on A were stopped. Their reopening conditions name the obstacle, not a method (L/prior/round152i.md:9, L/prior/round153i.md:10).
- The constants cannot be fixed before the run is chosen: {{G|86|some single issued run defeats the two bounds in 145 (2) together}}.

**e. Redrawing one time slab (entry «as53»).** The inequality compares two numbers on one law at one coupling. A massive gas passes, the massless gas fails by a fixed margin (F/angular53.md:134-158). But {{F/angular53.md|84|The lower in (6) is **not proved for Wilson**.}} PS53 shows that positivity of the transfer alone cannot give it (F/powers53.md:9). No property of the Wilson action that would give it is named.

**f. One band of momentum (entry «aw54», MW54 (5)).** This is the smallest region named anywhere: one momentum component between 1/(4l) and (log 2)/l, at one physical length l (F/modulated54.md:5, 61-66). The bound asked for says that no state with that momentum has an energy near the light cone. {{F/modulated54.md|84|In particular (5) remains an unproved Wilson estimate.}} The thread does sketch a way in: a strict saving is proved for readings supported in one strip, so it would be enough to localize a nearly extremal sequence in one strip (F/slice54.md:78, F/axcrit55.md:90). But that localization is the gap again: {{F/slice54.md|78|Such localization is unproved. Unrestricted spatial wave packets are an explicit danger.}} For photons the nearly extremal states are such spread-out packets. And in a gapless control model the saving on a strip is lost after waiting (G:236).

**g. Centre twist after integrating the interior (entry «twist»).** The obstruction covers only changes of variables that leave whole planes unread. The wide version was not tested: {{F/outside44.md|20|It does not bound the overlap **after marginalizing to endpoints**.}} But no method is named for it, and the best proved cost, C n^2 log(2 beta) for n >= sqrt(beta) (F/vortex44.md:7-18), grows with the box. A useful cost would have to go to zero.

**h. Contraction over one physical block with the pins averaged (entry «endpoint»).** Still being worked on in the last rounds. All versions tested so far are at short length, and there the loss per block goes to zero, as for photons: {{F/sources178i.md|16|This rules out a uniform positive fractional loss per such shift.}}

**i. Two separated cubes with both subtractions (entry «signed»).** Specific, and partly carried out (DC115, SC116). It cannot give the rate: {{P|344|RM111i shows that the late remainder has the same exponential rate as the full pressure}}.

**j. Zeros with signs (entry «zeros»).** The target is an exponentially small difference of the zeros at periods n and 2n (F/outside132.md:63-66). That is the gap again. Exact cancellation is ruled out in the record on another path (record/library/gap-newmath-astra62-max3-check-fable.md:159).

**k. Shear test (entry «shear»).** The step from one low reading to the gap was finished outside the thread (rows 2456, 2474). The low reading is missing, and no way to get it is named.

### One photon-true estimate that several of these share

A bound on log Tr R^t on a cube of side 4t, uniform in t at fixed physical units, is wanted in three places: your input (b) at one shape, the first half of your input (d) (see section 5), and the survival of a low level at b_j (point b). It does not carry the gap. The thread did not prove it: its best power leaves a growth of t^2.785.

## 4. The 13 open obligations

All 13 contain one core clause that carries the gap. Several also contain clauses that do not (matching, totality of the fields, a simple vacuum). **For no core clause is a way to prove it named.** Lines are in `parts/gap.md`.

| Obligation | Line | What exactly has to be shown | Carries the gap? | A way named? |
|---|---|---|---|---|
| endpoint-rate | P:1508 | j(0) <= exp(-(g-o(1))B) on growing sides and periods at fixed coupling, with m g bounded below; plus a surviving field and totality | yes | no |
| pressure-complement | P:1516 | the signed sum outside the boxes of BX64 is exponentially small in the period, with one volume factor | yes (it has the full rate, P:344) | no; SG65 excludes taking absolute values |
| matched-edge | P:1527 | the exponential bound of FR62 (7) on a nontrivial matched calibration; audit of MA54; identification of the fields | first clause yes; the other two are photon-true | first clause no. For the audit there is material: VE64 (R2:34) and LG1 of the record (OP:331-356) |
| noisy-period | P:1534 | the change of the noisy reading with the period (CI62 (3)) decays at the physical rate | yes | no; a comparison of histories with the same first two pins is suggested |
| compact-test | P:1540 | the pressure premise of MA62 (6) for an unbounded list of physical widths, or simplicity directly; control of the signed pressure outside OA62 (8) | pressure part yes; simplicity is photon-true and was supplied by MA63 | no for the pressure part |
| force-rate | P:1546 | for one fixed a>0, limsup over s of J_(s,B) <= exp(-(g-o(1))B), with m g bounded below on a nontrivial matching | yes | no |
| joint-heat | P:1552 | PE62 (2) with its end costs for the short and long periods of TT62 on one sequence of cubes; vanishing returns in both orders | yes | no |
| subcubic-heat | P:1558 | log heat <= S^d with d<3 at time C log S, with m(3-d)/C bounded below; or the time information of CR62 (1) | yes | no; the proved powers (at most 0.2151) do not reach it |
| surface-loss | P:1564 | PE61 (5) below its ceiling with vanishing end cost, or MA61 (3) at one width | yes | no |
| grid-loss | P:1570 | TT60 score at most 1/199, or PE60 (5), at growing coupling; a crossing; a loss for all waits | yes | no; a first test is named (MA60 (5a), one collar) |
| last-crossing | P:1576 | the three information prices of AR60, or (2) at the last crossing; and that such a crossing exists | the prices yes; the existence of a crossing no | no |
| rare-return | P:1582 | rare records do not return after one fixed wait at the growing last crossing; full heat bound at physical time | yes at a physical scale | only at short scales (rounds 111i-165i) |
| thermal-tails | P:1588 | the two tails of CR59 (4) at bounded physical time, or another heat bound; MA59 (3) at a fixed number of retries | yes | no |

**More open items outside these 13.** The companion files have open items of their own. `parts/gap--slow-sectors.md` has 17 (S:772-831). Eleven small part files in the same folder have 28 more. Most repeat joint-heat, force-rate or matched-edge. Those in S are the last steps of the entries «logheat», «noise», «signed», «seams», «oneform», «terminal», «faces» and «noisefield». Only one of them, local-Hessian (S:781), offers a concrete test for a clause that carries the gap. That is entry «oneform». `history/gap-through-ar60.md` has 76 open items. It is frozen at round 60, and I did not compare each of them with the later files.

## 5. Results without hypotheses

"Without hypotheses" here means: the statement in the file has none, or only the thread's own earlier arguments. All are for the isotropic Wilson measure, SU(2), four dimensions. None was checked formally, and I did not check the proofs line by line. **Every one of them is also true for photons**, or says nothing about them.

| Result | Where | What it says |
|---|---|---|
| Noise identity, FR62 (1)-(3) | F/force62.md:30-67 | The doubling defect is D_B = N times the integral of d(t) over the noise time, and d(t) <= 3/(t+1/(12 beta)). All beta > 0. |
| Local returns, MA63 (1)-(2), (7) | F/match63.md:11-20, 72-76 | Every centred local reading has return at most C b^2 (1+n/w)^-2. Simple vacuum. For the selected ergodic law. Repeats a result of the record (OP:331-356). |
| Boosted loss, AW54 (1)-(2) | F/angular54.md:14-33 | I - R^L is at least 0.458... times a boosted difference. Massless fields attain the constant. |
| Heat power, SH170i (1)-(2) | F/heat170i.md:7-24 | a_beta(n) <= C log(1+beta) n^-p, p = 0.21512987... {{F/heat170i.md|24|A massless law proportional to $n^{-3}$ passes this bound.}} |
| Uniform zero residual, UC129i (1) | F/uniform129i.md:5-10 | sup over beta of a_beta(n) goes to zero (very slowly) in n. |
| Plaquette moments, TM138 (1) | F/tails138.md:3-8 | E exp(u beta sum over F of h_p) <= (1-2u)^-size(F), u < 1/2, any set F, any coupling, any torus with sides at least 3. |
| Rectangle tails, EX176i (1)-(2) | F/extreme176i.md:5-18 | Two-sided joint tail bounds for many disjoint Wilson rectangles. |
| Information per link, TR177i (1)-(2) | F/transport177i.md:7-27 | Information between a row and a row k steps on, given the pins, is at most C log(ek)/k per link. Clean force at most C sqrt(log(ed)/d). Uniform in beta and side. |
| Cube against the far exterior, RC118 (1) | F/rare118.md:7-15 | Log likelihood ratio at most C m^(16/5) log^(6/5)(2m), beta >= 2. |
| Two local records, MX46 (1)-(2) | F/mixcritic46.md:7-21 | Information between two local records at separation u is at most 35 log Z_j(s), 1 <= j <= s/2, 2u >= j. Any coupling. |
| Slow states are seen on walls, VS178i (1) | F/visible178i.md:7-20 | All states of energy below kappa are in the span of readings on any fixed grid of planes. |
| Short-scale pressure, SQ160i (1)-(2), IP103i | F/pressure160i.md:7-18; F/sources103i.md:19-26 | Exact weak-coupling pressure; B^3 a_beta(B) tends to pi^2/15 for B up to about beta^(3/22). |

**Results that use the block integrals of the November source.** {{F/blocking143i.md|53|Verification is by source inspection only at this checkpoint.}} So these are conditional.

| Result | Where | What it says |
|---|---|---|
| RB143i | F/blocking143i.md:5-21 | Block steps push the Wilson law to scale r while (kappa+eta) log r <= beta, kappa = 11/(3 pi^2). |
| MS143i (3) | F/signal143i.md:36-46 | Lowest positive energy at most C exp(-beta/(kappa+eta)). {{F/signal143i.md|46|The inequality is in the direction **opposite** to a gap proof.}} |
| LY148i (1) | F/layer148i.md:9-22 | At least c (s/r)^3 neutral levels in [alpha/r, epsilon/r]. A lower bound for the heat. |
| WP144 (1) | F/wp144.md:7-18 | liminf v^3 a(v) >= 0.0000558 when beta/log v stays above kappa. |
| RT172i (3) | F/returns172i.md:28-37 | Force and information costs are at least exp(-C(beta r^12 + n/r)). |

### Do any of them supply your inputs?

| Input | Supplied? | Reason |
|---|---|---|
| (a) y(t), or the spin-two spectral bound | **No** | MA63 (2) gives the power 2 for a local reading. The bound c(t) <= C t^-10 is needed. I found no estimate for the momentum density or the stress tensor after round 1; a word search in F/ finds only action9.md, bands53.md, detect.md, local9.md, outside.md, profiles16.md. |
| (b) thermal pressure t^4 p_1(t) bounded | **No** | The best bound is n^3 a_beta(n) <= C log(1+beta) n^2.785. That is weaker than the t^2 of the record. Boundedness is proved only at short distance (n up to a small power of beta). |
| (c) complementary plaquettes, one Migdal-Kadanoff step | **No** | A word search for Migdal, Kadanoff, Griffiths, Ginibre in F/*.md finds nothing on the subject. TM138 is not centred at the mean and gives no sign. AT114i gives only a Gaussian limit of averaged actions at n <= beta^(1/4-eps) (F/sources114i.md:28). |
| (d) merging neighbouring cubes | **No for the merger; a reduction for the starting cube** | See below. |
| (e) slow part of the conditional force | **No** | TR177i and OS176i (F/sources176i.md:24) bound the change of the force by powers or powers of logarithms, on average. Nothing is said about slow modes at a physical scale. GW178i shows that a shift of walls can lose a vanishing fraction (F/sources178i.md:16). |
| (f) a bound at physical distance from the running coupling | **No** | The running coupling enters only through RB143i. It stops at r = exp(beta/(kappa+eta)), a power short of the physical scale. It is conditional. It gives lower bounds for the heat and upper bounds for the lowest energy, the wrong direction. {{F/blocking143i.md|21|The proof does not assert convergence for the tuned November family at its own physical scale.}} |

**On (d).** The cube merger (4a) needs two things: I_(s0) <= K at the cube of side s0 = t, and a bound on the increment when eight cubes merge (record/library/prior/openai-dec-methods-astra63.md:238-244). MX46 (2) speaks to the first. With s about 4t it bounds the information between two records at distance t by 35 log Z_2t(4t). So the first half of (4a) reduces to a bounded heat at one fixed shape. Two cautions. MX46 is written for infinite time, while (4a) lives on a time circle of length t with infinite space (record/library/plan-A-astra63.md:770-780). Packing cubes only in the three space directions seems to give the same kind of bound there; I checked this only in outline. And the bounded heat is itself open, and photon-true. The merger increment is not touched by anything in the thread. RC118 gives only t^3.2 up to logarithms for the first half.

## 6. Errors corrected later

**How the thread corrects itself.** Most corrections overwrite the file in place. The old wording then survives only in the git history. Examples from the log: LOG:121 (a Jacobian counted twice), LOG:215 (a bulk factor in TM168i; P:1659, P:852 and P:856 name the corrected version), LOG:226, 670, 675, 915, 1032, 1201, 1209, 1515, 1603, 1728, 1805. I did not find an older file that still uses the uncorrected number in these cases, but I did not check every one.

**Files that carry their correction:** lift25-phase.md:112 (LP25), T/parts/one-box.md:91, external52.md:108 (EX52 section 5; also R2:108), sources57.md:9 (EN57 sampling statement; also R2:52), P:372 (MC106), critic106.md:68 (all below F/ unless stated).

**Statements that still stand without a warning in the earlier file:**

1. **The small-power doubling test.** F/sources132i.md:34 and P:302 still propose a(2n) <= K n^p a(n)^2 with p < 1/11 as the next decisive test. It is false at small coupling for every p < 3/2 (F/sources138i.md:12, G:88, P:208). Nobody should start from those two lines.
2. **The purity target.** F/sources142.md:7, F/purity142.md:114 and P:186 still name the lower bound .50175 at the gated crossing as the main target. It was retired two rounds later: {{F/sources144.md|7|Retire the proposed .50175 lower at the gated crossing on the current inputs.}} Also {{P|1767|On RB143i and GL143i retire the gated .50175 lower.}}
3. **The Ising control in F/frontier142.md:81-83.** It is meant to show that saturation of the heat does not imply a surviving signal. My check: this spin model does not have the diagonal (swap) reflection positivity that the Wilson action has. So it is weaker evidence than the text suggests. No decision rests on it.
4. **Failed replay.** At round 176i the historical replay showed 861 inventory differences and eight numerical differences (COARSE28-DISCRETE, COARSE28, ALPOGE28, KINETIC27, ALPOGE26-SPECTRUM, ALPOGE26-POLY, HEAT26, ALPOGE26). {{F/sources176i.md|42|Cause unresolved.}} These are old numerical files. I found no estimate that depends on them.

**The two outside checks.**

- OP (rounds up to 63). Its main verdict still holds after the later rounds: {{OP|320|No claim reaches the physical scale}}. The later use of the running coupling does not change this, because it stops a power short of the physical scale. Its open point, the audit of MA54, was partly answered later by VE64 (R2:34).
- FA (TR42). I found no later correction that touches its verdicts. Its statement that the MC35 crossing is off the asymptotic-freedom line agrees with what the thread itself said later (G:552, 554) and with the later bound for the other crossing (F/gate140c.md:30-32).
- I found no error in the thread, corrected later, that either check still repeats.

**Does a decision to leave a route rest on an error?**

- I found none that rests on an error that was identified later.
- The nearest case is entry «doubling». Round 132i narrowed the test to a power that is too small. The thread found this itself and retired the narrow test. The wider range named in round 129i was then not taken up again. No text says that it was refuted.
- Two decisions rest on something **unverified**. The retirement of the purity target (entry «purity») and the negative result for the pressure bound at the same crossing (entry «tp142») use RB143i and GL143i. The thread says so itself: {{F/sources144.md|7|Reopen the claim if the interval producer, the prolonged stage or the normalized Gaussian comparison fails.}} There is independent support for the weaker statement that this crossing lies at short distance: NG140 (4) gives liminf beta_m/log m > 1.797, far above kappa = 0.372, without that input (F/gate140c.md:3, 30-32).
- One group of rounds (30-39) worked with the MC35 calibration as if it were physical (G:562). It was recognised later as a short-distance calibration (G:552, 554). The estimates of those rounds are not wrong, but they say nothing at the physical scale.

## What I did not read

- `parts/gap.md`: the 648 entries marked argued (lines 681-1494) and most of 1695 to the end.
- `parts/gap--slow-sectors.md`: lines 1-835 only the first 400 to 760 characters of each paragraph, the full paragraph only where I quote it; lines 835-1070 (requests to checkers) only first sentences.
- The smaller parts gap--orientation, gap--pinned-cuts, gap--defect-strips; `prior/round94.md` to `round96.md` in full; `history/gap-through-ar60.md` except its open items and lines 940-1000.
- `T/README.md` except lines 955-1000 (I read the shortened copy completely). `LOG.txt` only by key words.
- Most hand-off notes. I read those of rounds 53, 54, 103i, 111i, 114i, 117i, 142, 144, 172i, 176i, 178i, and parts of 122i, 125i, 129i, 132i, 138i, 145.
- Most of the roughly 1,900 text files with arguments (F/*.md; the folder has about 3,900 files with scripts and outputs). I opened about 60 of them, where a decision or an answer above depends on them. Of the others I read only the beginning of the passages that start with "Next".
- No proof was checked line by line. The Lean source behind RB143i was not opened. I ran one small calculation (`work/sweepH/rotor.py`, section 3, point a). The other scripts in `work/sweepH/` only search text and compare quotations.
- `record/` was searched by key words for the named next steps, not read.
