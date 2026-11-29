# Ladder FLOOR: one weak-coupling block step with explicit constants

Row 1751 (CONT rung CT4): the release (Sussman-Alpoge) floor g^-2 > 2^2800 leaves more than 2^2803 weak steps before the order-one region, and the number of certified order-one steps grows linearly in the weak-step threshold. A scale-chopping proof is feasible only if one parametric weak-coupling block step is proved with EXPLICIT constants and a threshold y_a of moderate size. This ladder builds that step.

| Rung | Statement | Status | Row | Gate |
|---|---|---|---|---|
| FL1 | Locate in the account the weak-coupling block step and every constant that sets the floor; say which are artefacts of the proof and which are structural | done (row 1754, unchecked): TeX step CA-I 4136-4207 forces Y_H >= e^236; Lean release fields force x > 2^1279085 | 1754 | CITED with lines |
| FL2 | One block step with explicit constants and threshold y_a | route 'ordered coefficient plus uniform remainder' on a full rooted C^2 band: PROVED IMPOSSIBLE (row 1766; check 1769 HOLDS after scoping); actual Wilson flow: coefficient exists with absolute bound, sign OPEN | 1766 | checked 1769 |
| FL2b | Sign and value of the bare SU(2) straight-block coefficient with rational enclosures; volume-uniform interacting error; return to the same bounds | done for the bare step (row 1770, author only): J in [-0.35460, -0.35446] at a = y, [-0.33736, -0.32574] at a = 2y (outward rounding, check 1791; integer totals await Lean row 1792); volume-uniform error PROVED by hand; threshold 2^(2^41) for one bare step; return OPEN | 1770 | checked 1791 (HOLDS AFTER CORRECTION) |
| FL3 | Lower y_a to a size where the certified order-one steps are few | straight dyadic map with the Hessian readout: PROVED no finite repeat threshold (row 1793, author only; readout below 1/256 at depth) | 1793 | checked 1795 (HOLDS) |
| FL3b | An averaged block (QC3-type) or an integrated-field readout with a two-sided decrement and an explicit repeat threshold, or a proof that a stated family has none | whole-face kernels (Poisson included) and nonlinear means: PROVED no finite repeat threshold (row 1796, author only); full QC3 open | 1796 | checked 1798 (HOLDS; scope: fixed-law pins, linear-first-moment face kernels, side-four means) |
| FL3c | One general no-go covering a family with the full QC3 return, or a block with an explicit repeat threshold; local versus global coupling coordinate | queued | 1799 | |

Check 1752: the 2^2803 count does not follow from the release floor alone; the number of weak steps depends on the threshold y_a and on a proved decrement for the new block map. FLOOR's target (one explicit-constant step with a moderate threshold) stands.
