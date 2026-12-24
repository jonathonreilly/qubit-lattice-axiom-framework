# Sheet 2: the second induced law at an explicit weak coupling

Output folder: `work/pass2/attack/item2/`

Setting. SU(2), one exact block step of side three (the "seven-path polar block") applied to the Wilson action with coefficient Y = 2^(2^41). D_1 is the long-wavelength stiffness of the law after one step.
Sources: `record/library/redo-2022-1.md` (row 2389) and its check `check-redo-2022-1.md` (row 2404); `cmtew-block-guide.md` (row 2423, numerical); `cmtew-block-sign.md` (row 2425, very long, read the
statements only); `cmtew-block-sign-check-fable.md` (row 2428) and `cmtew-block-sign-check-xai.md` (row 2427); background in `gap-wpar-astra62.md` (row 2189 and its redo).

Proved on file: the first step lowers the stiffness by at least 344716/10^6.

Proposed step. (a) Bound the remainder beyond one loop for the law after one step, as row 2389 did for the first step; then (b) certify that the one-loop part of the second change, D_2 - D_1, is negative
(guide value -0.503 +- 0.012, `cmtew-block-guide.md` L740-741). The aim is a decrement that repeats from step to step.

Claimed use. A start of an explicit weak-coupling end of the renormalisation flow, which could then be joined to the strong-coupling end.
