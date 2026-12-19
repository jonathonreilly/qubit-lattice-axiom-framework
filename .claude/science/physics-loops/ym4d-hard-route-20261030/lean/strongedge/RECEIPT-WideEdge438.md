# Lean receipt: lean/strongedge/WideEdge438.lean (row 1882)

Run on the Mac mini, start 2026-11-29T20:01:52Z (date -u), Lean 4.36.0 (arm64-apple-darwin24.6.0, commit 611c117bfaf7), `import Init` only.

- Command: `/usr/bin/time -l lean -M 6000 WideEdge438.lean` (66% memory free at start, 65% minimum during the run). rc = 0. No errors, no warnings. Wall time 327 s.
- Peak memory footprint 4,225,034,920 bytes (4.23 GB). Maximum resident set size 4,577,935,360 bytes.
- Repaired file SHA-256: `01eb2720e85bba9c7f743d1838381746dd61defeed9851a3b7ccf662b24f1b81` (28,420 lines). File as written by row 1882: `bdeaaa42a317f89978fde685abf0df9832e7eacca903a994b6e21ac42b7a73ea`.
- No `sorry`, `admit`, new `axiom`, `native_decide`, `ofReduceBool`, `implemented_by` or `extern` (grep). All checks are `decide +kernel`.

## Axiom output (exact)

```
'StrongEdge.Wide438.geometric_tail' depends on axioms: [propext, Quot.sound]
'StrongEdge.Wide438.bessel_partial_bounds' depends on axioms: [propext, Quot.sound]
'StrongEdge.Wide438.log_partial_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'StrongEdge.Wide438.exp_partial_bound' depends on axioms: [propext, Quot.sound]
'StrongEdge.Wide438.functionBounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'StrongEdge.Wide438.pareto_tables' depends on axioms: [propext, Classical.choice, Quot.sound]
'StrongEdge.Wide438.tableBounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'StrongEdge.Wide438.geometry' depends on axioms: [propext, Classical.choice, Quot.sound]
'StrongEdge.Wide438.torus_embedding' depends on axioms: [propext, Classical.choice, Quot.sound]
'StrongEdge.Wide438.partition_unique' depends on axioms: [propext, Quot.sound]
'StrongEdge.Wide438.structuresAdmissible' depends on axioms: [propext, Classical.choice, Quot.sound]
'StrongEdge.Wide438.gf2_all' depends on axioms: [propext, Classical.choice, Quot.sound]
'StrongEdge.Wide438.alpha_unrounded' depends on axioms: [propext, Classical.choice, Quot.sound]
'StrongEdge.Wide438.alpha_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'StrongEdge.Wide438.torus_alpha_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'StrongEdge.Wide438.rounded_alpha' depends on axioms: [propext, Classical.choice, Quot.sound]
'StrongEdge.Wide438.wideEdge438' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Only the three standard core axioms appear. The repair lemmas themselves use propext and Quot.sound only. `Classical.choice` enters through the tactic proofs of `log_partial_bounds` and the `FunctionBounds` chain, as written by row 1882.

## First run (file as written by row 1882)

77 s, peak 3.7 GB, stopped at 100 errors. Causes:

1. `order` used `List.mergeSort`, which is defined by well-founded recursion and does not reduce in the kernel. Every `decide +kernel` that touched `setOfCodes` or `order` got stuck: the 50 leaf `boundary0_*` caches, the 39 `orbitCodes` caches, and `geometry` (`blockSet`, `covers`).
2. `omit` is a keyword in Lean 4.36. Its use as a parameter name in `terms` and `response` stopped the parser. `response`, `rhs`, `gfCheck`, `outsideCost`, `gfPage` and `page_sound` were then never defined, so every later GF2 page was stuck. The reported "unknown identifier `outsideCost`" came from this. `outsideCost` was already defined in the file.
3. The witness constants `w2` and `w3` clashed with the tables `w2` and `w3` ("already declared").

No check evaluated to `false`.

## Edits (complete list)

A script check confirms the following. Undo edits 1 to 3 and the result is byte-identical to the original file. No theorem statement, data constant or numeric datum changed.

1. `order` (one line, inserted block before it). The new body is `mergeOrdSort xs`, a structural bottom-up merge sort (`mergeOrd` with fuel, `mergePairs`, `mergeRounds`). If the fuel runs out, it falls back to a structural insertion sort (`insertOrd`, `insertionOrd`), so every result is sorted. The new theorem `order_eq_mergeSort : order xs = xs.mergeSort (fun x y => decide (x ≤ y))` proves the new body equal to the original definition. Its helper lemmas are `insertOrd_perm`, `insertionOrd_perm`, `insertOrd_sorted`, `insertionOrd_sorted`, `sorted_perm_eq` (two sorted permutations of a `Nat` list are equal), `mergeOrd_perm`, `mergeOrd_sorted`, `mergePairs_perm`, `mergePairs_sorted`, `mergeRounds_perm`, `mergeRounds_sorted`, `flatten_singletons`, `mergeOrdSort_perm` and `mergeOrdSort_sorted`. The proof also uses core's `List.pairwise_mergeSort` and `List.mergeSort_perm`. `order` is marked `@[irreducible]`. This blocks the elaborator only, as the well-founded `mergeSort` did before; the kernel still evaluates `order`. Without the attribute, elaborating `structure Witness` ran for over 10 minutes in `Meta.whnf`. An insertion-sort-only version compiled, but its peak footprint was 7.18 GB, over the limit. Sorting the 1,252 `covers` codes by insertion alone cost about 3.9 GB in the kernel. The merge sort brought the full-file peak down to 4.23 GB.
2. `terms` and `response`: the parameter `omit` is renamed to `skipLabel` (two definitions, four occurrences). Meaning unchanged.
3. The 39 witness constants `w0` … `w38` are renamed to `wit0` … `wit38`. The rename covers their definitions and their uses in the `drift*`/`report*` section. The tables `w2` and `w3` and every use of them are untouched.

## `outsideCost` against cert8.py

The definition is `outsideCost w = response w 0 (localFaces w.rep)`. It sums `tileResponse` over the distinct nonzero sub-block labels on the six plaquettes through the representative exterior link. That is cert8's `Rb = sum(M(k,b,v) for k in terms[b])`. Exterior sides carry index 400 and therefore label 0, so they drop out, as do forest links. `tileResponse` uses the common-plaquette price when one plaquette through b contains all members (cert8: `j in pc`). Otherwise it sums, for each member, its incidence count times its member price, in cert8 member order. `Report.rounding` then checks ceil(Rb·10¹⁰) = `cap`, as cert8's `ceil_to(Rb,10**10)` does.

## What this checks and what it does not

It checks the finite certificate of row 1882 (Opus Appendix A.6–7). That covers:

- the rational Bessel, log, exp and root enclosures and their tail lemmas;
- the S2/W2/W3/s3 tables and their Pareto sets;
- the 8 × 8 block geometry (400 links, 913 plaquettes, 1,252 exterior links in 39 orbits under the 64 signed permutations);
- admissibility of the 39 forests and partitions;
- the GF2 inequality at every free link of every representative;
- the exact orbit sum: alpha = 12316473720660433440989/12500000000000000000000 ≤ 985317897803/10¹² < 1;
- the torus embedding for all periods ≥ 10.

It does not check the analytic inputs named in the note's proof boundary:

- that the rational series equal the real special functions;
- the character-tail majorants;
- the joint-response inequalities (Lemmas 2L/3L);
- Lemma GF2 itself and the Wilson coupling implication (rows 1840/1871);
- the transport of each representative's witness to its whole orbit by lattice symmetry.
