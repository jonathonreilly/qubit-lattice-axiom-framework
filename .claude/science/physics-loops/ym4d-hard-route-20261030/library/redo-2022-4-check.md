Provenance (lead): grok-4.7 --reasoning-effort xhigh, laptop grok CLI, 2026-12-09, FINISH row 2407; copied unchanged from ~/ym4d-lead/grok-check-r4/check.md (home and tmp paths masked); not an audit.

Grok 4.7, reasoning effort xhigh as launched, commit 613208b1cd81a1f62edd14c599443a25742b4e0d, not an audit.

Scope: cross-provider check of `library/redo-2022-4.md` (FINISH row 2392, author gpt-6.2-astra max). Rule 14 (d) redo run (4) of `library/test-registry-2022-check.md` (row 2388). Checker derives from primary rows and files. Earlier checks of this redo are not read before the verdict.

Rule 14 (owner, FINISH.md line 71), clause (d): "When a test is found wrong (corrected by a check, refuted, or replaced by a changed target), every item it rejected is reopened and redone under the corrected test, in registry order, before new work of the same kind; the registry records each redo and its outcome."

Row 2392 RESULT (FINISH.md line 2484), quoted so the check has a target, not as evidence: "PROVED that the scalar (BN′) fails for every bare β ≥ 7/5 on arbitrarily large even cubes, with an exact same-vector lower bound above 201/200. The independent-outer GUIDE warned for pinned ends at 1.40 and 1.60 and for free ends at 1.60. The averaged (TN-a) violation remains unproved. The first missing step is to certify that the pinned-end integral (3) on the 6³ cube at 7/5 exceeds 25/196. No 1.19 or 1.35 cutoff, band endpoint, E(r)/SeedSA, October entrance or N(r) was established."

Sources read for the verdict: `library/redo-2022-4.md` in full; item (4) at `library/test-registry-2022-check.md` lines 84 and 103; (BN′) at `library/gap-ec-fable.md` lines 59–71 and 136–174; Lemma F3 at `library/gap-bntyp-fable.md` lines 87–94 and 318–322; the one-link recurrence at `library/gap-bn-astra62.md` lines 41–46; the forest change of variables at `library/gap-bnfull-astra62.md` lines 86–89; the plaquette kernel at `library/gap-m1r51-astra62.md` lines 25–50 and 86–91. The quaternion layout and staple in `ym4d-gbn-guide/guide.cpp` lines 40–66 and 110–118 were read against the included driver. No earlier check of row 2392 was read.

## Lean replay

CHECKED by this reading. Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, on the Mac mini. `memory_pressure` reported system-wide free memory 71 percent before the job. The file is `/Volumes/SANDISK SSD/lean-replay/r2407/FrameCheck.lean`. Command: `~/.elan/bin/lean -j1 -M 4000 FrameCheck.lean`. Plain `decide` on `Nat`. No `native_decide`, no `sorry`. Exit status 0. `#print axioms` printed these lines verbatim:

```text
'Row2407.couplingRange' does not depend on any axioms
'Row2407.tiltedMeanFloor' does not depend on any axioms
'Row2407.stapleTrial' does not depend on any axioms
'Row2407.responseFloor' does not depend on any axioms
'Row2407.treeWeights' does not depend on any axioms
'Row2407.treeTilts' does not depend on any axioms
'Row2407.treeResponse' does not depend on any axioms
'Row2407.guideThresholds' does not depend on any axioms
```

The eight statements are the cleared-denominator forms of: \(8/5<2\); \(a_4\)'s rational floor \(30/83\) at \(8/5\); the staple quotient equal to \(517696/516675\); that same value equal to \(4(8/5)^2(1/12+(30/83)^2/9)\) and greater than 1; the tree counts \(\sum b_i^2=41\) and \(2\sum_{i\sim j}b_ib_j=110\); the floors \(210/649\) at \(7/5\) and \(105/199\) at \(14/5\), with \((7/5)^2<4\); \((49/75)(1+(110/41)(105/199)^2(210/649))^2>201/200>1\); and \(1/(4(7/5)^2)=25/196\), \(1/(4(8/5)^2)=25/256\), with the pattern-a threshold \(13/36\) at \(6/5\).

## Re-derived steps the kernel does not see

PROVED here, by hand.

The sphere identities \(Z_d'=t Z_{d+2}/d\), \(Z_d''=Z_d-(d-1)Z_{d+2}/d\) and \(a_d=t/(d+t a_{d+2})\) hold for the uniform measure on \(S^{d-1}\). For \(t>0\), \(a_{d+2}(t)>0\), so \(t/(4+t^2/6)<a_4(t)<t/4\). Thus \(a_4(7/5)>210/649\), \(a_4(14/5)>105/199\) and \(a_4(8/5)>30/83\). For \(0<\beta<2\), the Taylor coefficients of \((x-a_4(\beta))e^{\beta x}\) are positive, the centered kernels are Gram kernels, and the marked transfer trace gives \(p\ge a_4(\beta)\) in the periodic spatial Wilson law. Both \(a_4\) and \(p\) are strictly increasing. The floors at \(7/5\) therefore lower-bound the inputs of (2) for every \(\beta\ge7/5\).

Equation (1) holds. After the forest change of variables the root gauges are independent Haar, the outward increments are i.i.d. with density proportional to \(e^{2\beta\operatorname{Re} q}\) and mean \(a_4(2\beta)\,1\), and the axial cotree has the zero-field Wilson law. The observable is bilinear in the two path products. The identity \(c\cdot(\widehat B^{-1} M)=(\widehat B\, c)\cdot M\) makes that dependence linear in \(\widehat B\), so the means \(a^d\,1\) factor out and give \(a^{2d}\). A common left Haar average then contributes the factor \(1/4\), and a common right multiplication preserves the dot product. The resulting loop is the zero-field ribbon, so the cross moment is \(a^{2d}p_P/4\). Each vertical link has second moment \(1/4\), and the round-metric energy sums to \(D_z=3/4\).

The ribbon operators are positive: the interlayer kernel is a tensor power of Gram kernels, multiplication by the path-product components preserves positivity, and the gauge projection and spatial half-weights preserve it. Hence every \(p_P\ge0\). Adjacent tree edges are single plaquettes, so \(p_P=p\). Dropping the other off-diagonal terms is valid and gives (2). The unit vector \(z\) has squared length \(\sum b_i^2/41=1\). Inserting the floors and the Lean comparison gives \(4\beta^2 V_z^2/D_z>201/200>1\) on every even cube of side at least 32. That field has \(|\theta_e|\le2\beta\). It kills (BN′) as stated at `gap-ec-fable.md` lines 140 and 158, for every lower cutoff on the periods.

The zero-field staple test at \(8/5\) uses four disjoint three-edge staples on any even cube of side at least 4. Endpoint Haar averaging gives the moments in the note. Each staple has expected energy \(9/4\), so \(E|\nabla g|^2=3/4+9t^2\). With \(t=10/83\) and \(p>30/83\) the denominator is exact and the numerator is strictly larger than the plugged value, which Lean equals \(517696/516675>1\). So \(4\beta^2\Lambda(0)>517696/516675>1\).

The affine identity \(V^2/D-(V-D/4)=(V-D/2)^2/D\) holds for \(D>0\). Two independent inner draws recover \(V\). Inequality (3) is exactly \(H>1\) for the pinned law at \(7/5\). Lemma F3 (`gap-bntyp-fable.md` lines 318–322) says that a mode fixed in advance satisfies \(4\beta^2 E_Q[V_z^2/D_z]\le4\alpha^2\). The laws A1 and A2 are the length-one free and pinned kernels at \((x,y)=(h,s)\), up to the global centre gauge \(g_x=(-1)^{x_3}\), which the driver applies by the sign on direction 3. A proved sign of (3) would give \(\alpha>1/2\) for that family on this one \(6^3\) cube. The same reading of F3 gives the free-end threshold \(25/256\) at \(8/5\).

For pattern a the field is \(2\beta\) on horizontal links and \(0\) on vertical links. Independent centre rotations of the even and odd planes preserve the Wilson weight and the field, and force \(D=3/4\). At \(6/5\), \(H>1\) if and only if the variance exceeds \(13/36\).

The Monte Carlo table, its standard errors and the warning calls were not replayed. The driver in the note matches the predeclaration: imaginary component `.x`, arms for the zero-field control, pattern a, A1 and A2, 256 outer sweeps, 160 discarded inner sweeps, 512 measured sweeps, 48 groups and 16 controls. On the printed digits, \(H\pm4\,\mathrm{SE}\) differs from the printed bands by at most \(0.0002\), and no printed verdict changes.

## Claim verdicts

1. Lines 13 and 23–59, the scalar (BN′) failure for every bare \(\beta\ge7/5\) on every even cube of side at least 32, with the same-vector bound above \(201/200\). HOLDS.

2. Lines 13 and 73–78, the zero-field staple failure at \(8/5\), with \(4\beta^2\Lambda(0)>517696/516675>1\). HOLDS.

3. Line 19, \(\Lambda(\theta)\ge V_z^2/D_z\) for a unit \(z\), and (BN′) is \(4\beta^2\sup_{|\theta_e|\le2\beta}\Lambda(\theta)<1\). HOLDS.

4. Lines 63–71, the bounds on \(a_4\) and \(p\ge a_4(\beta)\) for \(0<\beta<2\), used at \(7/5\) and \(8/5\), then extended by monotonicity. HOLDS.

5. Lines 116–124, the reduction of the affine statistic to (3), and the statement that a certified sign refutes (TN-a) for the corresponding family on this cube. HOLDS. The sign itself is open, as the note says.

6. Line 126, scope. HOLDS WITH NARROWER SCOPE. The forest field is one point of a smooth positive outer law, so it does not prove (3). Pattern a has \(D=3/4\), and the affine sign at \(6/5\) is \(\mathrm{Var}\,f>13/36\). The sentence that the four-SE band straddles \(13/36\) is a reading of the unreplayed table, not a proof.

7. Line 128, the exclusion reaches (BN′) and therefore the stronger uniform bound \(4\beta^2 K/\Gamma<1\), and it does not by itself cut off 1.19 or 1.35, refute the averaged hypothesis at 1.60, or exclude (M-1r). HOLDS. The all-ends conjunction at \(\beta\ge2+2\sqrt3\) is not an input of the GUIDE.

8. Line 130, no new rate, seed, October entrance, \(N(r)\) or band endpoint. HOLDS. The example removes (BN′) as a sufficient method on the stated range.

The GUIDE warnings in line 15 and in the RESULT sentence are labeled CHECKED by the author. They are not PROVED claims. This reading did not replay them.

## Rule 14 scope of the negative results

No proved negative result rejects more than the statement it tests. The tree and the staple reject (BN′), and with it every hypothesis that implies (BN′), on even cubes of side at least 32 for every \(\beta\ge7/5\). They do not reject (TN-a), a numerical cutoff at 1.19 or 1.35, a band endpoint, or Wilson time clustering. The note says this. The GUIDE warnings are not used to stop the averaged line: line 15 and the RESULT leave the averaged violation unproved, and line 124 says that failure of the sufficient test (3) would leave \(E_Q[V^2/D]\) open. One \(6^3\) sign would not control tori of unbounded period. That limit is stated.

## First unproved step

The note's first missing step is the sign of (3): the pinned-end integral on the \(6^3\) cube at \(7/5\) exceeds \(25/196\). That identification is correct for the predeclared affine statistic. \(H>1\) is exactly (3), and \(H>1\) implies \(4\beta^2 E[V^2/D]>1\), which implies \(\alpha>1/2\) for that family on that cube.

Relative to the averaged violation, (3) is a strictly stronger sufficient condition. It is the crux of the affine route. It is not an equivalent restatement of \(E[V^2/D]>1/(4\beta^2)\), because \(V^2/D\ge V-D/4\) can be strict. It is not a side step.

A positive sign would remove a sufficient hypothesis on one cube. It would not produce a rate above the strong endpoint \(816009490/10^9\).

## Item (4) of row 2388

Item (4) asked for one predeclared frame-space GUIDE, with the same-vector population lower test, independent outer draws, and uncertainty at both levels, at couplings above 1.19 and above 1.35, with the all-ends test kept separate.

The redo does that. The mode and the affine rule are fixed in the predeclaration. A1 and A2 use independent outer chains. The total error comes from the group means, and the inner and outer components are reported separately. The tested couplings are 1.20, 1.30, 1.40 and 1.60. The all-ends conjunction is not used. On the three independent-outer warning rows the printed outer component is clipped to zero, so that split does not resolve the background variance; the total group error still includes it. The exact (BN′) proof is additional to the GUIDE and does not replace it.

RESULT: The scalar failure of (BN′) for every bare β ≥ 7/5 on every even cube of side at least 32 HOLDS, with the same-vector bound above 201/200, and the zero-field staple bound at 8/5 HOLDS (517696/516675 > 1). Both comparisons were replayed in Lean 4.36.0 and depend on no axioms. Line 126 HOLDS WITH NARROWER SCOPE: the forest field does not prove (3), and pattern a at 6/5 asks for variance above 13/36; the four-SE straddling sentence is an unreplayed GUIDE reading. No proved negative result rejects more than that scalar statement: (TN-a), the 1.19 and 1.35 cutoffs, the band endpoints and (M-1r) stay open. The first unproved step is correctly the pinned integral (3) on the 6³ cube at 7/5. It is the crux of the affine lower test and a strictly stronger sufficient condition for an averaged violation on that one cube, not an equivalent restatement of E[V²/D] > 1/(4β²) and not a side step. The redo did the predeclared frame-space GUIDE that item (4) of row 2388 asked for. The Monte Carlo warnings were not replayed.
