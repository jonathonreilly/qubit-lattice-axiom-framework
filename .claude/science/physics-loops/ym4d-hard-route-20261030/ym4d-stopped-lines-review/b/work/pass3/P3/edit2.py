p="work/pass3/P3/report.md"
s=open(p,encoding="utf-8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70])
    s=s.replace(a,b)
rep("(T56 L37444-L37458)","(T56 L37447-L37458)")
rep("That is the power 3/2 of L27.","That is the power 3/2 of L27. The same comes out of (A3) of Theorem T: c kappa/log L < 1 + log(1/q)/(4 log L) = 3/2 (`gap-shrink-box-fable.md` L146-L176, reread).")
s+="""
## Further checks at the end (nothing wrong found)

- T6, first pass: table rebuilt from the raw output (`work/agentB/table.py`, prints only). Sixteen pairs, 3.2 to 62.8 standard errors, four of the twenty single steps below 2.5, no wrong sign. Second pass, raw output: 7.3, 25.7, 22.2, 11.1 at n = 6; -1.5, -0.2, +3.4, +4.8 at n = 4; Z_2 -99.15 +- 0.43 at beta = 0.45, above the transition at 0.4407.
- Item 2: 344716/10^6, -24.96 and -0.34, 168,007 receipts, -0.503, -2.066, +0.005 +- 0.004, the two orders of magnitude (907 - 906): all as in the sources at the lines given.
- Item 3: heights beta^(1/30) and about beta^(1/15), (9) for b from beta to s^16: as in the source. Integrating (9) over b gives an error C (1 + log s)^2/beta, so O(1) at log s = beta^(1/2) and of order beta at log s of order beta: as the text says.
- Table that ends 1.1, row 2214: C >= 0 says Phi >= V + N, a bound from below; for free photons rho does not depend on the scale and C = (q^4 - 1) log(1 + rho) >= 0. Right. Row 2340: 7 = 2d - 1. Right.

## Count

- 23 statements of the list (22 places, L887 holds two; L7, L219 and L929 skipped as the sheet says), plus the new lemma (S24).
- WRONG: 1 (S4, L199). RIGHT BUT BADLY WORDED: 2 (S9 L325, S13 L514). RIGHT with one wrong clause: 1 (S10, L440). RIGHT as an argument with a named missing step: S14, S15, S2, S20 (one argument, four places). All others RIGHT.
- Numbers of 1.1 and 2 that are wrong or misleading: L566 (14.7 beta) and L472-L474 (relative gain).
- No verdict of the review changes. No wrong statement hides a line worth reopening.

## What I did not check

- The volume dependence of the constants C_{h,n,n'} in (473) and (474) of T56 (S4).
- The Monte Carlo runs of T1, T2, T6 for SU(2), T7 (gauge model and O(4)) and T8 for s >= 3; the exact two-loop sums of T8; the search in T10. For these I checked arithmetic and raw output only.
- The joint coercivity of two layers in T9 (the review does not claim it).
- The proofs of (1692), (1698), (2411), (66), (2127) in B53 and T56, of Theorem ZB and of Corollary ENT. I took the statements as they stand.
- Sections 1.2 to 1.5, remark N2 and the rest of section 3, apart from the statements in the list.

## Second own slip

- To find the raw output of T6 I listed the names in `work/`, `work/pass2/` and `work/pass3/` and ran one keyword search over all `work/agent*/` folders. Only `work/agentB/` and `work/agentH/` are named as evidence (L356 of the new version). The search printed file names only, all from those two. I read nothing else there.
"""
open(p,"w",encoding="utf-8").write(s)
