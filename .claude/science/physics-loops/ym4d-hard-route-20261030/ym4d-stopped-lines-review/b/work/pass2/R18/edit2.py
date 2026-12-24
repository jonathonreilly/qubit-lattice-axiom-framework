import io
p="work/pass2/R18.md"
s=io.open(p,encoding='utf-8').read()
a="| No event found. Nearest later work: row 2508 (chessboard bound could not be carried to the posterior, F:2616); literature `gap-random-env-lit-luna.md` L85 (Froehlich-Imbrie: \"Usable as a proof architecture only if a Wilson-law rare-event estimate and uniform good-block contraction are independently proved\") |"
assert s.count(a)==1
b="| Half found, much later: `plan-2533-H-astra63.md` L177-L262 (row 2540, check 2542 F:2650) proves a bound on events that depend on half of the cut and are rare for the vacuum, for the matched Wilson law. It carries no decay implication: \"every criterion in run H is equivalent to H\". Row 2508 could not carry a chessboard bound to the posterior (F:2616). Literature: `gap-random-env-lit-luna.md` L85 |"
s=s.replace(a,b)
s+='''
## Row 2027, `library/gap-tnfree-guide-astra62.md` (111 lines), numerical guide

**Read:** whole (tables read, nothing recomputed).

**What was asked.** Row 2020 (L258-L263) had reopened the free-end form (TN-free) of the two-neighbour criterion. The guide asks whether it has room at beta = 51/50, 1.10 and 1.20, on cubes of side 4, 6, 8. The estimator (L15) is a lower test: its population mean is a
lower bound for the norm in (a) and for b_0 in (b). Rule fixed in advance (L23): "NO ROOM if any valid held-out (a) lower endpoint exceeds 1."

**What came out.** "**NO ROOM**" at all three couplings and all sides (L101-L105): lower ends for 4 alpha^2 at depth 1 with the fixed pattern a are 1.008, 1.026, 1.035 (51/50), 1.220, 1.221, 1.239 (1.10), 1.470, 1.512, 1.504 (1.20). The tests of the base condition stay at 0.55 to 0.69,
so "these data give no separate exclusion of the base condition" (L107). At 51/50 the margin is thin: 0.8 percent on side 4, and flat ends stay near 1 (L65-L67).

**What was left open, and its fate.**

| Line | Open point (quote) | Fate |
|---|---|---|
| L23 | "an arbitrary lower size cutoff n₀ in TN-free needs a large-size argument" | Not found |
| L109 | "The fate of the criterion for all sufficiently large tori remains open, as does cylinder decay by other means." | GUIDE 2038 on the slab response; the scalar (BN') was then refuted for beta >= 7/5 only (2392/2407). Between 51/50 and 7/5 undecided |
| L107 | the base condition (TN-b) | not tested further (search: TN-b, base condition, b_0) |

**Is the stop justified?** The guide says itself that it proves nothing (L25 "All intervals and decisions are GUIDE only."). The lead then set the priority down: "this GUIDE deprioritises a TN-free proof row at 51/50" (F:2112), which is a priority decision and within the rules. `gap-direction-1201-fable.md` L38 goes
further ("so it can refute"); a sampled lower test refutes nothing. It does not matter for the limit: (TN-free) is a statement at one bare coupling near 1.

**Error.** None found. The guide uses 16 blocks per half and ordinary block errors; that is a guide's standard.

## Row 2030, `library/gap-1868-check-opus.md` (111 lines), second-provider check of row 1868 (8)

**Read:** whole.

**What was asked.** Check 2024 (L77) had left one input of W5 without a check by another provider: formula (8) of row 1868, the charged-trace factor, the stencil columns D, E, C and their use in row 1883.

**What came out.** Everything holds (table L96-L109; RESULT L111). The six integer columns were rebuilt by independent code with 0 mismatches over 6284 keys (L59). A direct quaternion computation agrees to 3.5e-9 in the charged part (L68). "W5 now HOLDS at the ARGUED level, with this scope" (L82): the first bare Gaussian
step of row 1860's ternary block misses its window. The scope excludes nothing else.

**What was left open.** L84: "the per-node interval bounds behind the 48-point grid (external integer run, about 15 percent replayed, no Lean kernel check), and the strip norm bound with its determinant identity (row 1883 L71-L162; check 1903 read but did not re-derive the identity)". The current entries of (8) were checked in floats only
(L100). Fate: none of these was done later (search: strip determinant, 48-point grid, gap-1868, row 1868 and 1883 after row 2036; only the wording pass and `cmtew-block-guide.md` L54-L55, L601, which treats another block).

**Value.** Ultraviolet only: it closes one design of a weak-coupling step. It has no bearing on a gap at physical size. A correct and well-scoped check.
'''
io.open(p,'w',encoding='utf-8').write(s)
print(len(s.split('\n')))
