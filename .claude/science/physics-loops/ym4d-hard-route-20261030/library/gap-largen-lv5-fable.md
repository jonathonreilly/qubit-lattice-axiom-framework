lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-11-29T10:09:51Z

# LV5: fluctuation gap for the block-conditioned law, uniform in the background (row 1746)

Started 2026-11-28T22:09:51Z (date -u), at commit 4da5d780a, branch claude/ym4d-hard-route. Research-stage working state. No status is claimed. Labels: PROVED, CITED, ARGUED, GUESSED.

## 0. Plan (written before the reading)

The task, from FINISH row 1746: prove a fluctuation gap (conditional Langevin or Dirichlet form) for the block-conditioned law, uniform in the background, for N >= N0, with explicit constants. Or reduce it to one precise lemma. Or prove that it fails for a stated class of backgrounds, and say how Theorem B of row 1741 must change.

Steps, one per response, each appended here before the next:

1. Reading: ladders README and LANGEVIN; row 1741 (library/gap-largen-lv4-fable.md) in full, with check 1745; row 1753 (library/gap-cont-wellsearch-fable.md); rows 1708 and 1715 for the polymer-gas architecture; library/lit-balaban.md and library/sa-index/ for the large-field treatment at small coupling.
2. Repo search: grep library/open-core.md and the FINISH rows for each statement before it is called new.
3. The exact object: the block-conditioned law of Theorem B, its fluctuation variables, the gap that Theorem B reads.
4. Kill test first: is the sup-form gap false at large N (large-N form of the second well of row 1753)?
5. The positive statement that survives: gap on a good class of backgrounds with explicit constants, plus the changed Theorem B (bad backgrounds as a polymer gas).
6. U(1) and SU(2) twins of each statement.
7. Ladder update.

Nothing below this line is established until its section says so.

## 1. Reading log

- 22:25Z. Read in full: ladders README, LANGEVIN, LD; row 1741 (library/gap-largen-lv4-fable.md); GOAL.md; the FINISH header sections. Read in part: check 1745 (verdict table, the tower correction, Theorem B correction); row 1753 (sections 1, 2, 5, 6, 7).
- Facts fixed by this reading (all CITED from those rows, not re-proved here):
  - The block-conditioned law of Theorem B is the fluctuation law $\hat\mu(dU|V)\propto\exp\Psi(U,V)\,dU$ on the **whole fine torus**, $\Psi=\Phi(U)+aN\sum_c\operatorname{Re}\operatorname{Tr}(V_c^*W_c(U))$, $W_c$ the straight path product of $L$ fine links. It is not a product over blocks. It is the Wilson law with a source of strength $a$ on the coarse lines.
  - (B1) of Theorem B asks for a Poincaré constant $\ge\gamma_f$ for this law, for every $V$, uniform in $M'$ and $N\ge N_0$.
  - The block of row 1753 (Theorem WELL) is a different object: 12 fine links of one coarse plaquette with $L_c=2$, the outside frozen, and tuned outer staples $f$. Its second well does not pass to the law above without an argument, because there the outside is integrated, not frozen. Section 3 below treats this point.
