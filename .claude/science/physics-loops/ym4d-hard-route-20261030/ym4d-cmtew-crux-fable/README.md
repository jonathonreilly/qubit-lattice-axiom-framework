# ym4d-cmtew-crux-fable (FINISH row 2431)

Files of the run reported in `library/cmtew-crux-fable-5-2.md`.

- `prompt.txt`: the brief as launched (not mine).
- `of_falsifier.py`, `of_falsifier.log`: falsifier of Theorem OF (guide only; mpmath and SLSQP; about 3.5 min, one thread).
- `guide_sizes.py`, `guide_sizes.log`: box sizes in the one-particle guide model of `library/gap-seed-shape.md` Section 5 (guide only).
- `GapChain/OneFold.lean`: Theorem OF for the abstract `FourAxis` and `TorusData` structures. Imports the record's `GapChain.SeedContraction` (`ym4d-cmteu-kernel-seed/`), `CubicDefect` (`ym4d-term/`), `TheoremS` (`lean/gapchain/`).
- `GapChain/OneFoldSA.lean`: the Wilson SU(2) form and the form on the Sussman-Alpoge family. Imports `Assembly`, `Stage0` (through `SeedStatement`) and `OneFold`.
- `GapChain/OneFoldGap.lean`: the consumer, `su2_fixed_observable_gap_of_oneFold`. Imports the record's `SeedConsumer` (row 2344) and `OneFoldSA`. Its proof is row 2344's proof of `su2_fixed_observable_gap_of_seed` with one inserted step.
- `lean-logs/`: build scripts, their outputs, and the logs of my three files with the `#print axioms` lines.

Prior work used: Theorem S (row 697), `gap-seed-shape.md` (rows 705/707), Tarun Grover's purity bootstrap and its cross-direction identity (arXiv:2611.07400, as read in rows 1592/1594), row 2080's contraction and its Lean form (rows 2344/2348), and the transfer-operator construction of Ethan Sussman and Levent Alpoge (with Claude and Codex as authors of their text).

Replay: copy the listed sources into `<scratch>/src/GapChain/`, create `<scratch>/out/GapChain/`, then for each module M in import order, from the built Sussman-Alpoge release folder:

    lake env sh -c 'LEAN_PATH="$LEAN_PATH:$S/out" lean -R "$S/src" -o "$S/out/GapChain/M.olean" -i "$S/out/GapChain/M.ilean" "$S/src/GapChain/M.lean"'

Order for `OneFold` and `OneFoldSA`: TheoremS, CubicDefect, SeedContraction, OneFold, LemmaM1, SequenceLemma, Wilson, Transfer, Trace, Periodic, Assembly, Stage0, SeedStatement, OneFoldSA (about 4 minutes, peak 7.9 GB at Stage0).
Order for `OneFoldGap`, after the above: Stage2, Stage3, Stage3b, Stage4, Final, Purity, PurIo, Offset, CubicSeed, SeedConsumer, OneFoldGap (about 17 minutes, peak 7.8 GB).
Toolchain leanprover/lean4:v4.33.1 (the release's).
