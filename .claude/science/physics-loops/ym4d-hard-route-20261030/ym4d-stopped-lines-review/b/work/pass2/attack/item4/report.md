# Report on sheet 4: (SIGN), the sign of the finite-size shift of the mean plaquette

Author: Claude Opus 5.6 (max effort), attacker, 2026-12-23. One session, no other agent.
Paths are relative to `(SSD)/Mac Storage/Work/Codex/ym4d/review-b/`. FINISH = `record/FINISH.md`.
Labels: PROVED (on file or a few lines here), ARGUED, GUIDE (numbers, perturbation theory), OPEN.

## Verdict

**NOT A ROUTE TO THE GAP.** The sign is open. I could not refute it, and it is probably true for SU(2).
A proof would give a uniform upper bound on Phi at large sizes, (BDD-Delta), and nothing that brings Phi near 1/100.
Once the sign is granted, what is left is equivalent to the whole target, by theorems on file.
The statement is also **already registered and closed** as route RB, and later sessions found it again several times (section 4).

## 1. The step in my own words

Let S_n = sum over plaquettes of 1 - (1/2) tr U_p on the periodic n^4 torus, u_n = <S_n>/(6 n^4), Phi_2(n;b) = 16 log Z(n) - log Z(2n).
Then

    d Phi_2(n;b)/db = <S_2n> - 16 <S_n> = 96 n^4 [u_2n(b) - u_n(b)] =: I_2(b,n).

So (SIGN) says: at a fixed number of sites, the doubling defect does not fall when the coupling grows. On the trajectory the torus of
n = l L^(K+1) sites is the box l at cutoff K+1 and the box L l at cutoff K. Hence (identity (I2) of the source, which I re-derived)

    Phi_K(L l) - Phi_(K+1)(l) = - integral of I_2(b, l L^(K+1)) db from beta_K to beta_(K+1).

With the sign and beta_K <= beta_(K+1): Phi_K(L^j l) <= Phi_(K+j)(l) <= S_0 l^4 for every j (rows 2299, 2306; FINISH L2385, L2392).
In words: a larger box at a coarser cutoff has at most the defect of the small box at a finer cutoff.

Source: `record/library/gap-crux-skeleton-combined.md` L777-784, L431-434; draft `record/library/gap-crux-sketch-fable.md` L387-400, L505-512.
The source itself says "not the seed" (L781) and "Use (SIGN) as a cheap refutation guide only" (L434).

## 2. Attempts to break the statement

| Test | Result | Grade |
|---|---|---|
| b -> 0, every n | leading wrapping terms have positive coefficients; sign holds | by hand |
| b -> infinity, n fixed | I_2 = (45/2)/b + lower order > 0 (rows 1143, 1144: `record/parts/gap.md` L191) | PROVED on file |
| 2D SU(2) | D = log(1 + sum_j c_j(b)^A), c_j increasing; sign holds | PROVED (short) |
| n -> infinity, b fixed | the sign for all n makes D(n;b) non-decreasing in b, so the lattice gap m(b) is non-increasing in b. Not implied by a gap, and I know of no theorem of this kind for a nonabelian model | ARGUED |
| SU(2), on-file Monte Carlo (`record/opus56-attempt/mc.log`, `mc2.log`; read as "Phi2 increases with beta at every tested coupling", `record/library/opus56-attempt.md` L84) | sides (2,4), (3,6), (4,8), b = 0.25 to 3: 68 points, 43 above 3 standard errors, all of these positive; 7 negative points, lowest -1.6 | GUIDE |
| SU(2), my run, (6,12) | see table below: positive at 7 to 26 standard errors | GUIDE |
| SU(2), my run, (4,8) where the file had slightly negative points | not confirmed: -1.7(1.1), -0.2(1.2), +4.4(1.3), +6.3(1.3) at b = 1.8, 1.875, 1.9375, 2.0 | GUIDE |
| free compact U(1) (Villain without monopoles) | D = const + (3/2) log b + 6 log theta(b), so I_2 = 15 D'(b) = 22.5/b at every n for b >= 0.5; positive for every b > 1/(2 pi) | by hand, `u1formula.out` |
| Banks-Zaks (SU(2) with 10 massless Dirac doublets) | g^2(L) rises to a fixed point, D falls to a plateau; the sign holds, no gap | GUIDE (perturbation theory) |
| massless QCD-like theory with Goldstone modes | D grows like the log of the size; the sign fails at large size | GUIDE |
| 4D Z_2 gauge theory above its bulk transition | sign fails: I_2 = -99.2(4), -48.8(1), -496(66), -74(14). On file: `record/library/gap-band-tool-fable.md` L135 (Proposition Z2, neutral two-period form) | GUIDE here, PROVED on file for that form |
| ordered 2D Ising | sign fails (`record/library/gap-phys-seed.md` L375-377) | GUIDE on file |
| SU(N >= 5) or the weights w_p just above a first-order bulk point | (MONO-Delta) fails if the weak side has a seed (`gap-phys-seed.md` L379-382). At any first-order point D passes from log N_- through log(N_- + N_+) to log N_+, so it falls just above the point | on file; second sentence ARGUED |

My runs for SU(2) (`su2shift.c`; `run0_validation.txt`, `run1_n6.txt`, `run3_n4_strong.txt`):

| n, 2n | b | I_2 | standard errors |
|---|---|---|---|
| 2, 4 | 1.00 | 5.95(11), on file 5.40(41) | 52 |
| 4, 8 | 2.25 | 171.8(3.8), on file 187.6(8.8) | 45 |
| 6, 12 | 2.30 | 75.0(10.3) | 7 |
| 6, 12 | 2.40 | 200.2(7.8) | 26 |
| 6, 12 | 2.50 | 117.5(5.3) | 22 |
| 6, 12 | 2.70 | 43.6(3.9) | 11 |

So the "refutation-only guide" that the source asks for has in effect been run. It does not refute. It covers n <= 6 and b <= 3 and proves nothing about late cutoffs.

**What the twins say.** Two gapless theories keep the sign: the free photon, with the full size 22.5/b at every n, and Banks-Zaks, which also has asymptotic freedom, a growing beta_K and a finite Phi at each fixed size. So "ultraviolet bound + running + sign" does not give a gap. The sign does have content: it is false for frozen groups and for Goldstone-type growth. Caution: the gauge marginal of Banks-Zaks is non-local, so it does not test tools that use locality (`record/parts/gap.md` L293). It does test the consumer of (SIGN), which uses torus data only.

## 3. What a proof would need

No named tool.

- **Griffiths, Ginibre.** The identification of images compares couplings b and 16b, not two sizes at one b: "That argument is wrong" (`gap-phys-seed.md` L377); the same attempt for U(1) FAILS (`record/library/gap-mini-solve-k-fable.md` L56, L113). Ising has these inequalities and violates the sign. For SU(2) plaquettes positive association is false: added positive plaquette sources can lower a marked plaquette mean (`record/library/gap-positivity-astra62.md` L96-103, L144; check `gap-positivity-astra-check-opus.md` L78, L153: HOLDS). In the literature GKS 2 for invariant observables is open for O(N), N >= 3 (arXiv:2207.07603, Section 1).
- **Reflection positivity, transfer operators.** "Soft proof: none. The inequality compares two partition functions on a torus and on its dilated copy, and positivity of the transfer operators relates only tori with a common period lattice" (`record/library/gap-mini-seed-fable.md` L200-202, for the thermal sibling; L198 names (MONO-Delta) as the torus form; ARGUED there). Z_2 has reflection positivity and violates the sign.
- **A general theorem on flows.** None: the thermal free energy is not monotone in general; the O(N) model in 2+1 dimensions is a counterexample (arXiv:2508.14978, Section 4.3, citing Sachdev 1993).
- **An exact formula.** Row 1941 writes the defect as a signed integral over the two laws of the staple length (`record/library/gap-crux-solve-astra62.md` L145-150, identity (9)). Its check calls it the standard identity, says it carries over to U(1), and "No step moves the open upper bound" (row 1943, FINISH L2028). Row 2456 has |d Phi_2/db| <= C (D/l(b))^4 and adds "I have not proved a sign for this difference." (`record/ym4d-method-transfer-astra63/transfer.md` L8599).

"An exact comparison of one local mean on two tori" is the statement again, not a method.

## 4. Where it is on file

| Place | What it says |
|---|---|
| `record/library/gap-crux-exercise3-max.md` L646 (row 998) | Route RB: "the plaquette shift on fixed boxes; a sign in beta ... abar_n <= abar_2n at every coupling of the trajectory". This is the sheet's statement |
| same file L661, L678; `record/parts/gap.md` L235, L252 | RB: "wounded; blocked as RA", "a sign with no small number; false in the class"; strength "stronger"; status "blocked-equivalent" |
| `record/library/gap-council-rg-fable.md` L213, L227-228, L419-421 (row 1128) | "(MONO) ... <A_p>_n <= <A_p>_{2n}"; "cannot give (Z-UNB). It is ranked last"; "ALREADY TRIED ... route RB" |
| `record/library/cmteu-campaign.md` L88 (row 2350) | M11: "A sign alone ... it gives boundedness, not the seed" |
| `record/library/gap-phys-seed.md` L348-388 (row 720) | (MONO-Delta), Proposition MB (consequence), Ising counterexample, failed Ginibre argument |
| `record/library/gap-band-tool-fable.md` L155 (row 1832) | the sign alone gives "a bound on D at all sizes, 'not smallness'" |
| `record/library/gap-measured-vectors-max.md` L142 | derived again there, "route RB" |
| `record/library/gap-afield-a-max.md` L410, L754-759, L773-774, L782 (row 1031) | the entropy form, see section 5 |
| FINISH L1732 (row 1641) | the thermal sibling with a rate, (VIR-down), was attacked in rows 1617-1640 and stopped |

The large run files gave one relevant passage (row 2456, above). The committee, plan and thread folders gave nothing beyond `record/ym4d-exercise-1208/committee-snapshot/C-fable.md` L281, L348 ("on file three times").

## 5. What success would give, all the way

1. (SIGN) + beta_K <= beta_(K+1) + rows 2299/2306 give Phi_K(L^j l_w) <= S_0 l_w^4 for all j, that is (BDD-Delta), up to a bounded factor for sides between the grid points.
2. (W) holds iff (BDD-Delta) and (Z-UNB) hold (Theorem ZD-c, `record/parts/gap.md` L318). (Z-UNB), "gap of the cube times its side is unbounded", stays open. On file: "In every comparison model the failing half is (Z-UNB)" (FINISH L807).
3. Sharper, by Corollary ENT of row 1031 (`gap-afield-a-max.md` L754-759; check `gap-afield-a-check-opus.md` L145: HOLDS). On limit objects dD/dlog(size) = -4 tau. Given (BDD-Delta), (W) holds iff tau > 0 at every recurrent limit object. (SIGN) gives tau >= 0. By the same corollary tau is then 0 there and D is constant: exactly the scale-invariant limits, the class of the photon and of Banks-Zaks. **The difference between ">=" and ">" is the gap problem.**
4. In the limit profile of row 2456 (`transfer.md` L9036-9051, L9204-9216): (SIGN) makes Psi non-increasing, with a limit Psi_oo >= 0; the seed says Psi_oo = 0. (SIGN) does not say which.
5. The missing piece is a margin: d Phi_2/db >= mu > 0, mu constant, while 1/100 <= Phi_2 <= S_1. This is node B2 of row 2350 (`cmteu-campaign.md` L294-305), "the open SU(2) input", with no method. (SIGN) is its case mu = 0, and with mu = 0 the argument there returns only Phi <= S_1. The other lattice form with a rate, (ENT-lat), is "on file as blocked" (`gap-afield-a-max.md` L773-774).
6. My own remark (ARGUED, six lines). The free-field size of the shift is a natural middle case. Suppose d Phi_2/db >= c/b whenever Phi_2 >= 1/100, for all late b and all n. Start from Phi_2(l_w L^K; beta_K) <= S and lower b to a fixed b_0 on the same lattice: Phi_2 <= S - c log(beta_K/b_0) until it passes 1/100. So every late coupling b_0 gets a lattice seed, at a side that is not uniform in physical units. This is a gap at each fixed late coupling, not (W). The photon has this margin but not the bound S; Banks-Zaks has S but not the margin. It is stronger than (SIGN), open, and I have no method for it.
7. (SIGN) carries a seed only downward in b (same lattice, coarser spacing). It never carries a seed to a finer cutoff. Row 2573 calls the positive part of this derivative "the dangerous sign" (`record/library/opus56-angle-bound-check.md` L374).

**Is growth something the seed must exclude?** Formally yes in the dichotomy of rows 1017 and 1024 (not (W) implies growth or a recurrent limit). But the seed is one number at one size. "(W) iff (PHYS-SEED) needs no (BDD-Delta)" (`record/parts/gap.md` L142). An upper bound by the ultraviolet value at all sizes brings no size nearer to 1/100. Boundedness also needs less than the sign: only that D does not rise through a high level (Lemma BAR, `record/library/gap-afield-b-max.md` L292).

## 6. Errors in the sheet

1. "Strictly weaker than the seed" is not established. The record does not know that the seed gives the sign (`gap-phys-seed.md` L388) and lists RB as "stronger" (`parts/gap.md` L235). The sign for all n contains monotony of the lattice gap in b. What is weaker than the seed is its consequence (BDD-Delta). The label comes from the source leaf (L782).
2. (SIGN) is not (MONO-Delta). u_n <= u_2n <= ... gives u_n <= u_oo, not conversely. The sheet says only "related"; the source (`gap-crux-sketch-fable.md` L390-391) equates them.
3. The interval [beta_K, beta_(K+1)] presupposes beta_K <= beta_(K+1). The check of the source says this is not on file: only the asymptotic ratio beta_K/K is (`record/library/gap-skeleton-combined-check-astra62.md` L132; correction C14, `gap-crux-skeleton-combined.md` L135-137). Repair: ask for the sign on [beta_(K_0), infinity).
4. The sheet leaves out that the source limits the leaf to a refutation guide (L434), that under (BDD-Delta) the other half "is a restatement of (W)" (L137), and that the route is registered and closed as RB.

## 7. Reopen condition

A nonnegative formula for u_2n - u_n whose size can be bounded below by a constant times n^-4 while Phi_2 > 1/100, and which uses something that fails for Banks-Zaks. A formula that proves only ">= 0" is not enough.

## 8. Not read, not done

- Not read, as instructed: `review.md`; everything in `work/` except COMMON.md, the sheet and this folder.
- Read only by search and in the quoted passages: the large run files of rows 2453, 2456, 2459, 2463, 2465, 2467, 2470, 2474; most FINISH rows; most library files cited here; `record/committee-Y/`, `record/ym4d-plan-*/`, `_astra-thread/`.
- Not opened: `_releases/` and all Lean sources. Rows 2299 and 2306 are taken from their FINISH rows.
- Banks-Zaks and Goldstone twins: standard perturbative and effective-theory facts, not derived here.
- Runs: three SU(2) runs (60 s, 560 s, 540 s CPU; under 10 MB each), one Z_2 run (100 s), one formula check. Errors from 40 bins.
- Side effects outside this folder: the tool that ran two jobs in the background keeps its own log under /private/tmp, and two PDF files from the web tool went to its cache. I wrote nothing there myself and did not open them.

Web sources: https://arxiv.org/abs/2207.07603 ; https://arxiv.org/abs/2508.14978 ; https://arxiv.org/abs/hep-lat/9610019 (sizes 4^4 to 16^4, no table of plaquettes at several sizes, so it does not settle the sign).
