# Claims to refute (sheet 3, 23 December). Claims only, no reasons given.

Base folder: (SSD)/Mac Storage/Work/Codex/ym4d/review-b
Task text: BRIEF.txt (read it first). Record: record/ (log: record/FINISH.md, notes: record/library/, run folders: record/ym4d-*,
record/opus56-*, record/committee-Y, and _astra-thread/).
Short names: B53 = record/ym4d-fresh-attack-astra63/build.md, T56 = record/ym4d-method-transfer-astra63/transfer.md,
T63 = record/ym4d-method-transfer-1214-astra63/transfer.md. File names without a path are in record/library/.
"The seed" is SeedSA: Phi_2(rL^K; beta_K) <= 1/100 at one fixed physical side r for infinitely many calibrated cutoffs K.

## A. The answer
A1. No line in log rows 1924 to 2440 is worth a long run for the gap. None has a next step that is precise, untried anywhere in the
    record, acts at the calibrated couplings (beta_K goes to infinity) and at the physical length scale, and is not the seed, its neutral
    or electric half, or a condition that implies one of these, under another name.

## B. What is still open and precise, but not recommended
B1. Item 1, inequality (FU-B) (cmteh-fluxbridge-opus.md L195-200): open for SU(2) at general coupling; nobody tried it after log row 2292,
    in the log, in library/ or in any run folder; the record names no proof step for it that was not tried.
B2. Item 2, the second induced law (cmtew-block-guide.md, cmtew-block-sign.md): never attempted; its next steps are (a) a bound on the
    remainder beyond one loop for the law after one block step, (b) a certified sign of the one-loop part. Success would not move the gap.
B3. Item 3, inequality (9) of row 2312 (cmtel-wallrunning.md L183): not attempted at height exp(sqrt(beta)) anywhere later. Success would
    not move the gap.
B4. Item 4, the slab bound (F) of row 2055 (gap-driftcal-astra62.md L102-109): nobody worked on it after row 2056. It implies neutral
    purity (PUR-io), hence the SU(2) gap on that family. The only step the record names for it is the single-plaquette bound (16)
    (same note, L220-231). That step cannot see a gap: free photons (weakly coupled U(1)), which are gapless, satisfy (16) from a slab
    thickness of five lattice steps on, and violate (F) at every thickness.

## C. Steps left open in rows 1924 to 2440 and done later (check the statement and the place)
C1. Rows 2346, 2347, 2349, 2351: bound (14) and limit (13) of the sparse grid are proved (author only) in T56 L4695-4930.
C2. Rows 2275, 2294, 2303, 2308, 2314: the drop of the slab stiffness between heights 2 and 128 at width exp(sqrt(beta)) is proved (author
    only) in B53 L5746-6417, and again in T56 L5208-5877.
C3. Rows 2212, 2226: the same on cubes and at bounded aspect, B53 L6874 and L8021.
C4. Rows 2061 to 2233 (two-cutoff comparison): T56 L9031-9141, (483), claims the limit of the subtracted pressure at every fixed physical
    side; it gives neither (J) of gap-adjoint-astra62.md nor (10) of gap-uvfix-astra62.md.
C5. Rows 2313, 2320, 2323, 2324 and 2202, 2227, 2242, 2250: B53 L8990 and L9025 (re-derived in check-witness-reselection-carbon.md
    L145-148), T56 L8433-8520, T56 L9142-9238. (494) there says the two families' seeds are the same statement.
C6. Rows 2261, 2295, 2300, 2319: a first gap on every fixed physical box, uniform in the cutoff, B53 L16541 (Theorem 475), T56 L8468 and L9963.
C7. Rows 2279, 2280, 2281, 2297: consumers of a neutral seed, T63 L6265, L6380, L7905, and
    _astra-thread/research/mass-gap/ym4d-20261215/followup/joint9.md (at one fixed coupling).
C8. Rows 2186 to 2188 and 2435 to 2450: 0.8165 for even periods from 10^9 on (log row 2486, checked in 2496); T56 L35289-35535 claims the seed
    and a gap of at least 1/6 in lattice units at every beta up to 17/20 on every spatial box with periods at least 3 (author only).
C9. Rows 2437, 2441: T56 L3439 (152) and L6511 (344) claim a positive floor for every twist ratio on every bounded range of physical sizes;
    the constant is not explicit, so this is not the floor 2^-45 of (31) in row 2437.
C10. (483) and (494) of T56 were never checked by another model and no log row mentions them.

## D. Stops
D1. No stop at the crux in rows 1924 to 2440 rests only on a weaker model, a budget limit, a pause or the two-round rule in a way that
    leaves an untried step that meets A1.

## E. The one check that is recommended
E1. T56 L9031-9141: from its stated inputs, the deduction of (483) (one limiting curve for the subtracted log partition function along all
    large couplings) has no gap.
E2. T56 L9142-9238: from (483), (491) and (439), the deduction of (494) has no gap. So, if these inputs hold, the seed on either family is the
    statement Psi(r) <= 1/100 for some r, with Psi(r) = 16 U(r) - U(2r).
E3. What carries (483) is the estimate (463) with (474), T56 L8619-8953. It uses one-step statements for starting densities other than Wilson's.
E4. No file in the record outside record/ym4d-method-transfer-astra63/ mentions or checks (483) or (494) of that run.

## F. Small tests (all floating point; no proof claimed)
F1. Row 2192's held repair (a second integration by parts on the cubic remainder, gap-weak-construct-fable.md section 6): with the lattice Green
    function cut at radius R, tail norm squared about 0.35 R^-4, and the common-frame bound, n extra integrations give a relative error
    beta^-(n+1)/(n+3) when the identity is used on one plaquette factor and beta^-2(n+1)/(n+5) when used on both. So the repair as written
    (n = 1) misses the needed power 1.
F2. Row 2143/2145/2155 (spectral coherence): the walk test needs only lambda < 1/r + 5r = 5.364 at beta = 1, not 5
    (gap-o4-repair-fable.md, "Remarks on scope", (c)); the flat-field price 1296 (f_0 - f_W) + 5.4 on file is still too high at beta = 1.
F3. Row 2127/2140, input (DM): the cell "one face with all four of its cubes" passes at beta from 0.7 to 6.
F4. Leaf M3-C1 of row 2048 (the plaquette on (2n)^4 is never larger than on n^4): right sign at n = 4, 6, 8 and beta 2.0 to 2.7; free photons
    have the same sign; a proof would bound Phi_2 at larger sides, not make it small.
