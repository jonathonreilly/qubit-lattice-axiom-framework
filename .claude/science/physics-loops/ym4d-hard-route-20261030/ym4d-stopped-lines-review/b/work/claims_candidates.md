# Claims to attack

Setting: SU(2) lattice Yang-Mills in four dimensions with the Wilson action. Z(D) is the partition function of the
periodic lattice with all sides D. Phi(D; beta) = 16 log Z(D) - log Z(2D). The "seed" is: Phi <= 1/100 at one fixed
physical side, for infinitely many cutoffs K, at the calibrated couplings beta_K (which go to infinity). The seed
implies a mass gap. All files are in `record/library/` unless a path is given; the log is `record/FINISH.md`.

## Claim S1 (a small step, claimed to be startable today)
Rows 2346, 2347, 2349, 2351. Notes `cmteu-sparse-haar.md`, `cmteu-cut-hulls.md`, `cmteu-check-cut-hulls.md`.
1. The hull bound (14) of row 2349 follows from condition (P), and (P) is open only because two clauses of the
   construction (chain_tail and log_powers) are not exported at the needed constant for the parameter table fixed in row 2338.
2. The next step is to repeat the parameter selection with one more requirement,
   Q_F(T, y): for all x >= y, FloorConditions(2^40 L + 4 n_0 + 2^17, 1, x). It only asks for y large with a bound that
   depends on T alone, so it can be added to the other selection conditions without a circle.
3. Nobody did this later. The only later work on it is the check's own remark that the rerun is not done.
4. Success gives the sparse-grid limit (13) and nothing towards the seed.

## Claim S2 (a small step, claimed to be startable today)
Rows 2189, 2389, 2404, 2423, 2425, 2427, 2428. Notes `gap-wpar-astra62.md`, `redo-2022-1.md`, `cmtew-block-guide.md`,
`cmtew-block-sign.md`, `cmtew-block-sign-check-fable.md`.
1. The first block step at y = 2^(2^41) lowers the long-wavelength stiffness by at least 344716/10^6, uniformly in the volume.
2. For the law after one step, two pieces are missing: a bound on the remainder beyond one loop, and a certificate that the
   one-loop part is negative (the guide value is -0.503 +- 0.012). No later row did either.
3. Success gives one more step at one explicit weak coupling and nothing towards the seed by itself.

## Claim P1 (an open inequality, claimed to have no known method; parked)
Rows 2241, 2254, 2257, 2264, 2277, 2292. Notes `cmteh-fluxbridge-opus.md`, `cmteh-checkmixture-astra62.md`, `cmtei-su2fluxorder-astra62.md`,
`cmtei-periodicflux-astra62.md`, `cmtej-flux-average.md`.
1. (FU-B): on the torus of side P, Z(one electric twist)/Z(no twist) is at least the same ratio on the slab with flat walls and
   height P/m, for some divisor m of P. For SU(2) it is proved only at very small and very large beta at fixed P; the
   integrated inequality was neither proved nor refuted.
2. No later row (2293 to 2588) proved or refuted it, and no note names a proof step for it.
3. A proof would give the electric half of the seed from a small wall stiffness of one homogeneous cube at one physical size.
   The fall of that stiffness and the neutral half would still be missing.

## Claim P2 (an open inequality, claimed to have no known method; parked)
Rows 2312, 2317. Notes `cmtel-wallrunning.md`, `cmtel-checkwallrunning-opus.md`.
1. The wall stiffness is proved to fall by g_1 log(r/p) + O(1) from height p = beta^(1/30) to about beta^(1/15).
2. The next statement, (9) at height exp(sqrt(beta)), needs multiscale control and nobody attacked it after row 2317.
3. The "cheaper intermediate test" named by the check covers only heights with s^15 (log b)^3/b -> 0, where the running is already
   proved, so it adds no new height.
4. Even at height exp(sqrt(beta)) the statement is ultraviolet: the physical scale is at log height about beta/g_1,
   g_1 = 11/(3 pi^2).

## Claim T3 (a step claimed to be dead by a scaling count)
Row 2192 (repair held in row 2196). Notes `gap-weak-construct-fable.md` (section 6), `gap-gdt-fable.md` (Theorem TG).
The held repair is one more integration by parts, with the lattice Green function cut at radius R. Claim: the tail is
at most beta^-1 R^-2 and the kept remainder after n extra integrations by parts costs beta^-1 (beta^-1/2 R)^(n+1) in absolute value, so
the best relative error is beta^-(n+1)/(n+3), never the beta^-1 that (S0) needs.

## Claim N (the overall answer)
None of the lines in rows 1924 to 2440 has a next step towards the gap that is (a) precise, (b) untried in the whole record,
(c) still meaningful at the calibrated couplings beta_K going to infinity, and (d) not the seed or a statement equivalent to it.
