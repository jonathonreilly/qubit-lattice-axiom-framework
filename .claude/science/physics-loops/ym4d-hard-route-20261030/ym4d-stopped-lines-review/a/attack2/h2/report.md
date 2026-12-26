# Task H2: is "the step from one low reading to the gap is finished" right?

Short names. MT = record/ym4d-method-transfer-astra63/transfer.md (row 2456). LC = record/ym4d-link-cov-astra63/solution.md (row 2474).
BUILD = record/ym4d-fresh-attack-astra63/build.md (row 2453). LIB = record/library. P-note = LIB/plan-2569-P-astra63.md (row 2576).
P-check = LIB/plan-2569-P-carbon-check.md (row 2578). LOG = record/FINISH.md, by its line number. PAPER = work/outside/canli-paper/PAPER.md.
[V] = I checked the argument by hand. [R] = I only read it. Everything is conditional on the unrefereed constructions.
rho_2 = spin-two spectral measure of the stress. Pi(t) = t^4 p_1(t) = t^3 p_F(t). y(t) = t^5 times the root of the curl pair at distance 2t.

## 0. Verdict in short

CORRECT WITH CHANGES. A step "one low value gives a gap" is written down for both families. I found no error in the four statements, and no test case contradicts them.
But the recommendation is wrong or incomplete in four points.
1. "Finished" is not the status of versions 1 to 3. They are unreviewed notes from two runs that were stopped. No row checks them or even mentions them. The constant in versions 1 and 2
   rests on a long null-plane argument that I could not verify.
2. For November no constant threshold for ONE shear or curl reading, without a condition on the past, is on file. BUILD itself says so (line 46464), and line P (row 2576) is still open
   for this reason.
3. The list is far from complete. Better or checked versions are missing (section 2), and version 4 was already in BUILD in a stronger, unchecked form.
4. "Only the low value itself is missing" is not quite right. All four versions need it at a fixed physical scale. A weaker target is on file: a lattice length bound that may grow
   with 1.5 times the right exponent (row 1332, checked in row 1335). "Stop" must not cover that line.
"Stop" is sound for everything else, after ONE cheap check (section 4.2): the short part of the October argument, which I verified by hand and carried over to November.
Value of the recommendation: bookkeeping. No progress on the low value itself.

## 1. What the four versions really say (question 1)

| | Version 1 | Version 2 | Version 3 | Version 4 |
|---|---|---|---|---|
| Place | MT:42870 (2405), 42934 (2411), 42944 (2412) | MT:42878 (2406), 42925 (2410) | LC:4126 (258'), 4790 (301') | LIB/next-plan-2579-astra63.md:234 (5.3) |
| Status | "by hand, conditional and unreviewed" MT:42864; "proofs are long" MT:21 | same | "PROVED under the cited D and R inputs" LC:4115; no check | checked, row 2580: its check :94-98 |
| Family, group | October, every simple group of the declaration (MT:14423) | October AND Sussman-Alpoge with matched units, SU(2) only (MT:29841, 31937) | November | November, SU(2) |
| Phases | one phase; constants common to all phases | all phases | (258'): almost every phase of one selection (BUILD:31549-31564); (301'): all phases of all expanding limits | one selected vacuum |
| Hypothesis | D(v) = v^-4 int_{m<=v} m^2 drho_2 <= c_0 at ANY v > 0, or T^8 X(T) <= c_2 at one separation | T^3 p_F(T) < c(B_0) at one T | Pi(t)(1+log t)^3 < c at one t >= t_* | 2^{-4j} + sum_i 2^{-4 abs(i-j)} S_i < 1/C for one j |
| Conclusion | gap >= c_1 v, or c_1/T | gap >= c_1 rho/(2T) in every phase | gap >= c'/t | m_phys > 0 (the size is not stated there) |
| Condition on earlier times | none in the statement; the null-plane part removes it | none, same source | none; the price is the three logs | yes: all earlier and all later shells |
| Constants | exist only; may depend on construction and group (MT:42864, 42927) | same | exist only; depend on the representative | exist only; depend on vacuum, cutoff, profile |

Common points.
- All hypotheses are one-sided upper bounds on positive numbers. The conclusion covers the whole Hilbert space of the phase, not only the spin-two sector:
  MT:15480 (837), gap <= m_K <= 2 gap; LC through BUILD Theorem 953; LIB/next-plan-2569-astra63.md:64, because the stress implements the symmetries on every field.
- Order of limits: always mesh first, then volume (MT:29685), then the scale. "Late" means fixed in physical units before the limits.
- The scale may depend on the phase in versions 1 and 4. Then each such phase has a gap, but there is no common gap. A common gap needs one scale at which the supremum
  over the phases is small (MT:42936, last sentence).
- Versions 1 and 2 also use the uniform short-distance limit of the stress (MT:42864 cites (814), MT:15107).
- Their weight lies in the null-plane part, (2366)-(2404), MT:42163-42860. It rests on earlier null-plane results; the author gives a map for checkers at MT:616-646.
  If it failed, version 1 would survive with an iterated-log loss (MT:31267), and version 2 would fall back to three logs (MT:30436, separate proof).

Where the description is wrong or leaves something out.
1. "One shear or curl reading at one separation" is right for (2411). But (2405) reads a SHARP cut of the mass spectrum, which no lattice run measures directly.
2. (2412) is the only form of version 1 that uses lattice averages. It averages over phases, so it gives "almost surely" and a liminf over separations. MT:42950 itself says
   that this gives no uniform lower bound. At one late k it gives only P(gap < c/k) <= C k^8 r_k (MT:42946). The list does not say this.
3. Version 2 does not belong to "the October family" alone. It needs the Sussman-Alpoge inputs, matched units and SU(2).
4. MT (1757) (line 30436) is weaker than "the same for October": T large, SU(2), and only "infimum of the gaps = 0 implies p_F >= c/(T log T)^3".
5. Version 3 needs t >= t_* with t_* unknown. So even a measured small value at a given t would not be enough.
6. Version 4 is not a one-reading statement. It sums over all shells. The October twin (1698), MT:29510, has the same feature (weight 2 per octave in the past).

## 2. Statements the list leaves out

Checked by another provider or model.
- P-note:408 (8.2) and :505 (8.8), HOLD at P-check:67, 171-176. In a gapless phase y(t) >= c' exp(-C' sqrt(1+log(t/t_*))) at EVERY t >= t_*. So ONE late dip
  of power type gives the gap, with no condition on the past. If y was bounded before t, a fixed small value is enough (P-note:403 (8.1)).
- LIB/next-plan-2569-astra63.md:64 (1), checked in row 2571: the growth l(t) per insertion of a long row below a universal number at one t gives gap >= eta/t.
- BUILD:55128-55134, Theorem 1731, checked in row 2480 (LIB/check-november-pressure-carbon.md:112-194): Pi(2^x) <= eps, a FIXED threshold without logs,
  plus a mild test of the past, gives gap >= d 2^-x in every phase. BUILD:55159 says why the past test stays. If Pi is bounded the test is automatic.
  The check is conditional on Theorem 1375, (3035) and sections 859-908, which nobody has checked (same file :162-170, 376).
- One finite box: see section 3.
- With a further OPEN input: one late dip of the curl pair plus a bound on the three-point function (LIB/plan-2524-D-astra63.md:172-182, HOLD in row 2529; a variant for one very deep dip,
  LIB/plan-2524-I-astra63.md:190-194, HOLD in row 2527). Row 2479 has the same kind of statement for a short-heat form of the cube test.
Unchecked, November.
- BUILD:45183-45252 (Theorem 1376, Corollaries 1377, 1378), 46411-46460 (Theorem 1415, Corollary 1416): shear pair alone, one vacuum, one T. An average of the shear over
  EARLIER times with weight exp(-lambda (T/t)^delta), small at one T, gives gap >= 1/(4T). [V, one line] With (3040) this implies a one-reading test: shear(t) (1+log t)^K
  small at one late t gives a gap. BUILD:46464: "I have no proof at this stage of a fixed positive lower bound on just U(T) in every gapless Yang-Mills phase."
- LC:4251-4275 (267'): if a weighted sum of earlier shear readings is bounded, the three logs of version 3 disappear.
- BUILD:34078-34091 (Pi = o((loglog t)^-6) at all late t), 34507-34518 (no rate, positive log density), 52735-52741 (Pi bounded and liminf Pi = 0).
Unchecked, October, with a much shorter proof than version 1.
- MT:31267 (1803): one separation, loss only an iterated logarithm: T^8 Z(T) < c L^-2 with L = 1+log(1+log T). It does not use the null-plane part. [V]
- MT:16025 (872): one operator norm at one length, universal constant, gap >= 1/(4t).
Unchecked, one finite Wilson box, explicit or with several vacua: section 4.3.

## 3. Was the step already there before row 2441? (question 2)

For Sussman-Alpoge and October: yes, in the lattice form.
- Phi_2(D) <= 1/100 on one box doubles to at most 70 Phi_2^2 (rows 2080, 2206). Sussman-Alpoge: a kernel theorem, `su2_fixed_observable_gap_of_seed`, row 2344 (LOG:2435),
  statement FAITHFUL, row 2348 (LOG:2439). October: row 2245 (LOG:2331), holds in rows 2260 and 2274 (LOG:2346, 2360): gap >= log(10/7)/(2r), unique vacuum,
  all phases equal, for all registered fields. Hypothesis: one side r, infinitely many periods, arbitrarily fine lattices. Rows 2281/2297: a weaker neutral seed.
- Best checked form: row 2431, check row 2434 (LOG:2539, 2542). ONE box: 2 log Z(D,(2D)^3) - log Z((2D)^4) <= 1/100, D >= 3, with a kernel proof of the Sussman-Alpoge gap.
- Row 2260 also says that the two families are not linked, so a value in one is no value in the other.
- Outside, "one small finite-box value gives a gap" is public since November (LIB/prior/outside-port-2026-12-12.md:185-262; the forms there are equivalent to the seed or compared with it).
For November: no. The first log row that names this family is 2458 (LOG:2566). Its first consumers are BUILD Theorems 1204 and 1207 (lines 39816, 39922), checked in row 2468
  with a correction (all large boxes, or finitely many tests per doubling), and BUILD Theorem 1731, checked in row 2480.
Does the lattice criterion cover the four versions? It is a stronger hypothesis. On one common trajectory it forces Pi to fall doubly exponentially, so it gives the
  hypotheses of versions 2 and 3 (LIB/check-november-pressure-carbon.md, section 2.2; for October I checked the same step with Lemma PV of the port note [V]). The converse fails:
  a massive scalar times a topological Z_2 theory has tiny Pi, but Phi_2 tends to a positive constant.
New in versions 1 to 3 is exactly this: a weaker hypothesis, in infinite volume, that ignores degenerate vacua; and, in versions 2 and 3, a conclusion for all phases.
What is lost: a finite box, a finite cutoff, explicit numbers. Lean covers only arithmetic in all four versions (for MT see 31246-31255).
Version 4 is not new: BUILD Corollary 1377, line 45228, with q = 4 gives it with a better weight on later shells, any weight on earlier ones, and the size of the gap [V, given 1377].
  It is older (row 2453) but unchecked, so what row 2580 adds is a check.
A text search in record/ finds no use of (258'), (301'), (2405), (2406), (2411), (2412) outside the two run folders. LOG:2564 and LOG:2581 (rows 2456, 2474) say
  "STOPPED ... not DONE" and do not mention these results.

## 4. Is "stop working on it" sound? (question 3)

Yes, with one check first and one exception.

4.1 The open point for November.
- LIB/next-plan-2569-astra63.md:16: "If we cannot bound that cost, the pair alone has no such consumer here"; its check, line 77: "E alone is not enough" (E: liminf y(t) = 0).
  Row 2576 then tried to prove P (long rows controlled by the pair) as the missing entrance and stopped, OPEN, on a scalar model (P-note:515-541). Row 2578 left P open.
- MT:42934 (2411) claims for October that one small pair, at a fixed threshold, is enough. If that argument is right, P is not needed. No row connects the two.
- This is no contradiction between theorems. Line 77 argues from a density e^{-1/s} alone, and (8.2), checked later, already excludes that density.
- So version 1 must not be used to close the November line P. The two families are not linked, and the argument was not carried over.

4.2 What I did about it.
- [V] I re-derived MT (1796)-(1806), lines 31123-31295, line by line: in a gapless phase a weighted mean of log(v^5/d(v)) over higher scales is bounded at every v.
  Idea: a normalised curl source and a local rotation charge, each cut off by a bounded local inverse. If the curl is tiny at a scale above which it does not grow too
  fast, the charge both must and cannot rotate the source. The proof holds.
- [V] I also proved the lemma it rests on, MT (1778) at line 30835, by a simpler route from the CHECKED tools P-note 5.1-5.2. BUILD:46309 (Theorem 1410) states a stronger form [R].
- So the argument carries over to November, from checked inputs only: gapless implies y(t) >= c (1+log(1+log t))^-5 for all late t. Proof: port1796.txt in this folder.
  This is my own hand proof and nobody has checked it. It is much stronger than (8.2), and it covers a dip like 1/log t, which P-check:74 names as not covered.
- model91.py / model91.log: the scalar model on which row 2576 stopped breaks this inequality. The weighted mean grows without bound (5.6, 12.9, 22.2, 31.7, 45.8 at
  loglog u = 1.5, 3.8, 7.7, 12.3, 19.5). So that model is no obstruction for a real local stress tensor.
- [R] The last improvement, from the iterated logarithm to a constant, uses the null-plane part. I read it and could not verify it.
- One consistency check of that part from outside. For a flow between two conformal theories (2400), MT:42784, implies c_IR <= C c_UV. This is known with C = 31/6, from a_IR <= a_UV and
  1/3 <= a/c <= 31/18 (the last bound: arXiv:1610.05308 and the papers cited there; the first from memory). So the claim is plausible. That is no proof.
- A test case that I did not find in the record: free photons with the stress P(-Box)T, P a polynomial with P(0) = 1. It is local and conserved and has the same charges. At one chosen scale D
  falls to 4/((n+1)^2 (n+2)^2) of its normal value for degree n (1/2025 for n = 8; poly.log), the pair y at one separation to 0.17 for n = 32 (polypair.log), and there is no gap. So locality
  and charges alone never give a universal constant for ONE reading; the proof must use the short-distance limit of the stress. MT does (the constant A, MT:42884).
- I tried to break the theorem of port1796 with this family and failed. w(v) falls to e^-10.5 of normal over six octaves, yet the weighted mean rose above its normal value in no case tested,
  also not when the polynomial was optimised for that (polyz.log, polysup.log). With weights 4^-j in place of 2^-j it rises by about 0.5 per octave. So the weights in MT (1796) matter.

4.3 The weaker targets named in the task. Every kind is already on file.

| Kind | On file | Status | Outside | Does the outside beat it? |
|---|---|---|---|---|
| Explicit number, one finite box | MT:35849-35986, (2036), (2044): on n x (2n)^3 with n >= 12 sites, 2 log Z(n) - log Z(2n) <= 0.064 gives lattice gap >= 1/(200 max(96,2n)) on all larger boxes | unreviewed, not in the log. [V] I re-derived (2038)-(2041) and ran the recursion (onebox.log): 0.064 passes for n >= 6 and the method ends at 0.0644 | (a), PAPER:65: 0.058 for 256 sites, "the best value we know" (PAPER:9) | no |
| Finite box with several vacua | MT:36571-36682, (2074), (2076): at most m levels in one box give a gap in every phase and at most m phases; October, every group | unreviewed; thresholds exist only | (b), PAPER:73-76, 90, and ROUTES3.md:125-134: same kind, explicit but tiny numbers | no gain in kind |
| Finite cutoff with room to spare | Theorem T, LIB/gap-shrink-box-fable.md:152-181, Sussman-Alpoge family: a seed at size C exp(c beta) with c up to about 4.0 (guide value, its line 181) is enough, where 2.7 is expected | row 1332, HOLDS AFTER CORRECTION in row 1335 (LOG:1423, 1426); one more input open, the two-cutoff comparison (A1) | (c), PAPER:78-82, 141-145: same exponent 3/2, and it claims to supply (A1) for the November construction (one internal AI referee, who repaired five steps, PAPER:191) | yes, if its Theorem A is right |
| One scalar reading (trace or action density) | MT:38616 (2192): an exponentially small trace leaves two cases, a gap or an exactly flat spin-two density | unreviewed | - | cannot work alone: free photons have zero trace, and in a Banks-Zaks theory t^8 <F^2 F^2> goes to 0 without a gap |

(EXPERT_SUMMARY.md is marked superseded, so I used PAPER.md. One author with AI help; I checked nothing there.)

4.4 Lines whose next step still needs a better entrance.
- Line P (rows 2569, 2576, 2578; parked, open) and the three-point bound of rows 2526-2529 (open). 4.2 would make both unnecessary up to an iterated log: E with any rate better than
  (loglog t)^-5 is then enough.
- The exception: the target with room to spare. Row 2583 (live; run X is row 2587, LOG:2695) works for exactly this: "a lattice correlation length that grows somewhat too fast would still
  do" (LOG:2691). Its open step X is a two-resolution comparison with a rate, the same role as (A1). None of the four versions helps there, because they take the
  continuum limit first. The scan of 23 December read the outside paper but did not make this link (LIB/prior/arxiv-scan-2026-12-23-astra63.md:346-352).
- PLAN-2498 line A (LIB/next-plan-astra63.md:66-74) supplies the past test of Theorem 1731 and, with line B, the small point, without a rate.
  Version 3 does not replace it, because of the three logs. A version of (258') without logs would remove the past test from its job, not the small point.
- The consumer inside row 2583 needs no better entrance: Pi tends to 0 along dyadic times, so BUILD Theorem 1731 is enough (LIB/next-plan-2583-astra63.md:507).

## 5. Test cases (question 4)

Own numbers: cases.py / cases.log. Unit: D for free SU(2) gluons = 0.5; one massless scalar = 1/36 of that; Pi: scalar 0.110, photon 0.219, SU(2) gluons 0.658.

| Theory | Versions 1, 4 (spectrum) | Versions 2, 3 (Pi) | Contradiction? |
|---|---|---|---|
| Free photons | D = 0.167 per photon at every v; the shell sum is constant | Pi = 0.219 per photon at every t | no; thresholds are never met |
| Free scalar, mass 1 | D = 0 for v <= 2; shell sum 1e-4 at v = 1, 1e-8 at 0.1 | 0.014 (t=4), 6e-4 (8), 1e-4 (10); the logs delay the test by less than a factor 2 in t | no; a gap is found at the right scale |
| Conformal (Banks-Zaks, SU(3), 16 flavours) | D near 5.3 | Pi near 20 | no; never small |
| Two vacua, both massive | applied per phase, right | blind to the degeneracy, right for each phase | no. The lattice seed fails here (it sees log 2) |
| Light particle, tiny residue | the particle itself may be invisible, but the stress must couple to its pairs; the strength is fixed at zero momentum transfer. So D is not tiny well above twice its mass, unless the form factor changes at once as in the P(-Box)T example | Pi counts it with full weight | no |
| Heavy sector times a massless scalar | D = 0.0139 = 2.8% of gluons at all v below the heavy cut | 0.110 | no, if the thresholds lie below these values |
| Free photons with the stress P(-Box)T (4.2) | one reading D is tiny at one scale, yet no gap; the shell sum of version 4 is never small | unchanged, 0.219 | not for these families, whose short-distance limit is fixed. But c_0 cannot be universal |
| Very thin soft spectrum, density e^{-1/s} | a scalar density alone would contradict version 1 | not applicable | no: such a density has no local stress tensor; excluded by (8.2) [checked] |

Two remarks. (i) The constants c_0, c_2, c must lie below the value for ONE massless scalar. That is 36 times smaller than for gluons in D and 6 times smaller in Pi. A run that
finds 5% of the gluon value in D has therefore shown nothing. This should be written next to the four versions. (ii) A stress that ignores one tensor factor would fool version 1;
it is excluded only because the stress must implement the symmetries on ALL fields (LIB/next-plan-2569-astra63.md:217).

## 6. Verdict and proposed text (question 5)

CORRECT WITH CHANGES. The changes:
1. Replace "finished" by "claimed, unreviewed" for versions 1 to 3, and say that version 1 is October only.
2. Put the checked statements first: rows 2245/2260/2274, 2344/2348 and 2431/2434 (finite box); row 2578 (8.2); row 2571 (1); row 2480 Theorem 1731; row 2580 (5.3).
3. Correct the descriptions as in section 1, points 1 to 6, and add BUILD Theorems 1376 and 1415 next to version 4.
4. Before "stop": one check by another provider of port1796.txt (92 lines, all inputs already checked), or of MT:31123-31295. If it holds, park line P for good.
   The null-plane part and LC:4113-4245 are worth a check only if somebody wants the version with a constant. That is not cheap.
5. Exception to "stop": the target with room to spare (Theorem T, row 2583, outside (c)). There an entrance changes what has to be proved.
Proposed log text: "One low reading gives a gap. CHECKED: finite box, 1/100 (SA 2344/2348, 2431/2434; October 2245/2260/2274). November, one vacuum: y(t) below
exp(-C sqrt(log t)) at one late t (2578), or l(t) below a universal number (2571), or Pi below a constant plus a past test (2480). CLAIMED, not checked: a constant threshold for
one shear, curl or pressure reading, October (MT 2405-2412); Pi (log t)^3 small, November (LC 258', 301'); shear average over earlier times, November (BUILD 1376, 1415);
an iterated-log threshold, both families (MT 1803; review-a port1796); one box at 0.064 and one box with m levels (MT 2036/2044, 2074/2076). Constants of the infinite-volume
forms are unspecified. Missing in all of these: the low value itself, at one physical scale. Weaker target, not covered: a length bound with exponent up to 3/2 (1332/1335, 2583)."

What it is worth. It saves runs: rows 2576 and 2578 worked on an entrance whose October form was already written but invisible in the log, and the November shear tests of BUILD
were invisible too. It is no progress on the crux: in one phase, the low reading of versions 1 and 4 and of (8.8) is equivalent to the gap (MT:42936; P-check:78). For the pressure
versions the record only has the direction "low pressure gives a gap", so they may ask for more than the gap.

## 7. What I checked, what I only read

Checked by hand, given the quoted inputs: MT (2407)-(2411), (1698) coefficient, (1699), (1796)-(1806), (1778), (2038)-(2041); the arithmetic of LC (258') and its three logs; the step
from seed to Pi; the comparison of (5.3) with BUILD Corollary 1377.
Checked by computer, own small scripts: cases.log, model91.log, onebox.log, polyz.log, polysup.log (double precision), poly.log, polypair.log (exact fractions); text searches of record/.
One web search (the bound on a/c). No downloads, nothing outside this folder changed.
Only read: MT null-plane part and (1868)-(1881) pressure selection; MT (2064)-(2079); LC (260')-(264'), (266')-(279'), (297')-(300') and their inputs in BUILD; BUILD Theorems 1031,
1375-1384, 1408-1416, 1644, 1731; Theorem T and its check; all Lean files; the outside project.
Errors found in the four statements: none. Errors found in the description: section 1, points 1 to 6; version 4 is not new; the closing sentence (section 0, point 4).
Could not follow: the null-plane part, for length, not because of a gap I can name. LC:4277 says that the proof of BUILD Lemma 1372 stopped short in its copy; the present BUILD:45109-45127
has a new proof, which I did not check.
