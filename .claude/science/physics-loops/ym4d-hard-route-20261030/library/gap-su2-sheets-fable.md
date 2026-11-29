lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-11-29T15:28Z

# Row 1801, gap-su2-sheets-fable: Peierls cluster bound for thin frustrated sheets (ladder SU2, rung SW-c)

Started 2026-11-29T03:28:34Z (date -u), at commit a434beae5, by Claude Fable 5.2 at high effort on the Mac mini worker. Not checked by another model. Research-stage working state, no status.

## 0. Plan (written before any reading beyond the row brief)

Target. For 4D SU(2) Wilson at beta in [2, 8], with the exterior integrated: an activity bound

  sum over connected clusters Gamma containing a given plaquette of e^(kappa_bad |Gamma|) P(Gamma frustrated) <= 1/8,

with explicit kappa_bad > 0 and delta_0, uniform in the volume. Or a proof that no such bound holds at some beta in [2, 8], with the consequence for rung S2. Then, if time remains, the persistence radius of the certified CHIMNEY-WELL.

Steps, one per response, each appended here before the next.

1. Repo search and inputs: ladder SU2.md, row 1794 sections 5-7, row 1734, check 1800 if present, crux card section 3.
2. Kill test first: does P(Gamma frustrated) decay like exp(-c beta |Gamma|) with c large enough against the cluster count, or does TW3's n/6 power show a real obstruction?
3. Attack by the chosen method (to be fixed after step 1).
4. U(1) twin and 5D SU(2) reading of each claim.
5. Persistence radius of CHIMNEY-WELL, if time remains.
6. Ladder update and RESULT line.

## 1. Reading log and repo search (written 2026-11-29T03:43Z, date -u)

Read in full: the row brief (FINISH row 1801); GOAL.md; FINISH.md header, 'How we work', 'Working efficiently', 'Rules'; library/ladders/SU2.md; library/gap-purity-crux-card.md; row 1794 (library/gap-su2-wells-fable.md, all sections); row 1734 sections 2 to 3.5 (library/gap-largen-vort-fable.md: Lemma V1, Theorem V2, Corollary V2c); the class (6.4) and Lemma O1-STEP of row 1781 (library/gap-purity-direction-neon.md lines 196-201); repairs 7.3 of row 1783 (library/gap-o1step-neon.md); Lemma RP and Lemma CB of library/gap-s1-opus.md 3.1-3.2 (site-plane reflection positivity and the run-length chessboard proof, rebuilt there). Check 1800 (library/gap-su2-wells-fable-check-astra62.md) is not in the checkout at commit a434beae5; it was not read.

Facts taken as CITED:
- TW1 (row 1734 Lemma V1; row 1794 5.1): for a set R of free links, k: R -> {0,1}, S(k) = the plaquettes with an odd number of k-links: E[exp(-2 beta sum_(S(k)) c) | exterior] = 1.
- TW2 and TW3 (a), (b) (row 1734 Theorem V2; row 1794 5.1): on the even torus E exp(-2 beta c(U_p)) <= 1, and E prod_(p in S) exp(-2 beta c(U_p)) <= 1 for a set S of one orientation. Both rest on the chessboard estimate on the mixed unit board.
- Lemma RP and Lemma CB of library/gap-s1-opus.md: reflection positivity for site planes and the chessboard estimate on closed cells, with a full proof (two directions, a twisted measure; the proof does not use the number of directions).
- The consumer: class B of row 1781, (6.4): sup over p of sum over connected clusters Gamma containing p of exp(kappa_bad abs(Gamma)) sup_U abs(K_Gamma(U)) <= 1/8, with the bad set read on fine plaquettes (repair 7.3 (4) of row 1783): U_bad(U; delta_0) = {p : c(U_p) <= -1 + delta_0}.

Repo search (grep of library/open-core.md and the FINISH rows, relative paths): no hit for "Peierls" or "frustrated sheet" in open-core.md; "chessboard" has no hit there. FINISH rows that touch the target: 1734 (twist, one plaquette), 1794 (TW3, power n/6; "the power n/6 does not beat a cluster count at beta <= 8"), 1801 (this row). The cluster sum is not on file. Related files by name: gap-vortex-astra.md, gap-sheet-field.md, gap-long-sheet-guide-astra.md, gap-pinsheet-guide.md (not read; they concern the large-N and pinning lanes by their FINISH rows).

## 2. Kill test and choice of method (ARGUED unless marked; the proofs are in sections 3 to 6)

Convention as in row 1794: Wilson weight exp(beta sum_p c(U_p)), c = (1/2) Tr, unit quaternions, d = 4, torus (Z/L)^4. bad_delta(U) = {p : c(U_p) <= -1 + delta}. For a set Gamma of plaquettes write {Gamma bad} for the event that Gamma lies in bad_delta(U). Clusters: Gamma is connected when its plaquettes are connected through shared links. A plaquette has 4 links and each link 5 other plaquettes, so the plaquette graph has degree Delta = 20.

Count (PROVED in section 3): at most (e Delta)^(n-1) connected sets of n plaquettes contain a given plaquette. So with a bound P(Gamma bad) <= x^n the target sum is at most e^kappa x / (1 - 20 e e^kappa x), which is <= 1/8 exactly when e^kappa x <= 1/(8 + 20 e) = 1/62.37. In logarithms: -log x >= 4.134 + kappa.

Kill test 1 (the "no bound" side of the brief is false). PROVED in section 4 (Theorem E). The event {Gamma bad} has small Haar entropy: given all other links, one link puts its plaquette into the cap c <= -1 + delta with probability at most eps_E = e^(beta delta) D(4 beta) cap(delta), and half of the plaquettes of any Gamma can be given private links. So P(Gamma bad) <= eps_E^(n/2), for every beta, every exterior and every volume, and eps_E -> 0 as delta -> 0. So at every beta an activity bound of the target form holds for delta_0 small enough. No beta in [2, 8] kills the target. What a proof must deliver is the size of delta_0.

Kill test 2 (energy alone cannot pay at beta = 2, even with the full power). PROVED as arithmetic. The best energy weight per plaquette is exp(-2 beta (1 - delta)). At beta = 2 this is at least e^-4 = 1/54.6 > 1/62.37 e^-kappa as soon as kappa > 0.134 or delta > 0.034. So near beta = 2 a bound of the target form with a moderate delta_0 needs entropy as well as energy, or a cluster count below 20 e.

Kill test 3 (where the power n/6 comes from, and what can replace it). The twist is exact on coboundaries: P(dk bad) <= exp(-2 beta (1 - delta) abs(dk)), full power (TW1). The loss in TW3 (c) comes from mixing orientations by Hoelder. For U(1) there is no loss at all: every sign pattern lowers the partition function (Proposition U1 in section 7). For SU(2) the same statement is a positivity question for spin-foam amplitudes and is open. What is available for SU(2) is the chessboard estimate on boards whose tiles hold several orientations. Section 5 uses the board of closed unit 3-cubes in the slices x_sigma = const (three orientations in one tile) and the board of closed unit hypercubes (all six).

Method chosen: two theorems and their union.
- Theorem E (entropy; finite energy only; every exterior; power n/2). Gives delta_0 of order 10^-4 on all of [2, 8].
- Theorem T (energy; twist plus chessboard on the 3-cube board; even torus; power n/3 for every Gamma, full power for coclosed Gamma). Gives delta_0 of order 10^-1 for beta from about 6.5 to 8.
- The hypercube board with a finite exact computation of one combinatorial constant theta_Q (section 6) improves n/3.

