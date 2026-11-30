lead: anthropic/claude-fable-5-2/medium mac-mini-worker
lease_until: 2026-12-01T00:30Z

# gap-wraph-fable (queue row 1938): the history part (WRAP-H) of lemma WRAP

Started 2026-11-30T12:30Z (date -u) at commit c8c7c124c, branch claude/ym4d-hard-route.
Author only; nothing here is checked. Labels: PROVED, CITED, ARGUED, GUESSED.

## 0. Plan

Target: (WRAP-H) of row 1934 (library/gap-wrap-fable.md section 4.1) as corrected by
check 1935: on the smaller torus T_m, Z_WR(T_m) <= (exp(hbar(m)) - 1) Z_NW(T_m), with
hbar(m) fixed before K and L^(4i) hbar(m) -> 0.

Steps, one per response, each appended here before the next:

1. Read row 1934 section 4, check 1935 section 5, reading 1936. Restate the target exactly.
2. Read CA-II Proposition 8.6 and Theorem 8.7 and the label sum (CA-I Def. 4.20, Thm 4.33).
3. Task (1): the conditional local floor (r2) for an arbitrary large-field region. Try to kill first.
4. Task (2): the majorant (r1) or a weaker priced majorant.
5. Task (3): WR => priced objects, sum, compare in the same exterior. Or a changed route.
6. Summary and RESULT line.

(sections follow as the work proceeds)

## 1. Reading done and what it changes (step 1, written 12:33Z)

Read in full: FINISH row 1938 (the brief), GOAL.md, `library/gap-wrap-fable.md` (row 1934),
`library/gap-wrap-fable-check-astra62.md` (check 1935), `library/gap-wrap-r1r2-read-luna.md` (reading 1936).
Read first-hand in the account (Sussman and Alpoge, with Claude and Codex as authors of their text; local copy
`~/ym4d-papers/sa-ca/theorem_0_complete_account_raw_II.tex`, CA-II): 106120-106660 (Definition of creations and
blobs, Proposition 8.6 and its route, Lemma "Peeling", Lemma "Blob chains", Theorem "Young labels and two-cell
decay"). Read in Balaban CMP 122b (`~/ym4d-papers/cmp122b.txt`, OCR) lines 1380-1700: (1.77)-(1.89).

Facts taken from that reading (CITED; none re-proved here):

- **(F1) The account already holds the Peierls chain argument, conditional on Proposition 8.6.** CA-II
  106291-106351 (Lemma Peeling, PROVED there from Prop. 8.6 and mass conservation): for pairwise distinct
  creation sites s, nu~(A and all E_s) <= nu~(A) * prod C_cr q_(j(s)), q_j = C_q exp(-c_q p_0(g_j)).
  CA-II 106353-106442 (Lemma Blob chains): a component present at level n that meets two n-cells at
  n-distance D contains N >= ceil(D/(2 C_G M R^_n)) distinct creations whose level-n blobs form a chain;
  given one cube, the next is one of at most (4 C_G M R^)^4 L^(4(n-j)) cubes of the step-j partition.
  CA-II 106444-106653 (Theorem Young two-cell, (d)): for components ALL of whose creations are young
  (age <= T_1(x_n) = R^(x_n) + T_0), nu~(some all-young component meets e and e') <= 2 eta^(J_0),
  eta <= q_n^(3/4) <= (1/2) exp(-kappa_c), J_0 = max(1, ceil(D/(2 C_G M R^_n))).
- **(F2) The entropy of an old creation is the unpriced object.** In the chain count each creation of age
  a = n - j costs entropy L^(4a) against the price q_j, and q_j improves only like
  exp(-c (log(x_n + lambda a))^(p_0)). So the chain sum converges for young creations only. The account's
  own statement for old ones is "Survival bound for long-lived creations. Proof outstanding" (CA-II 106818,
  index row 979 OUTSTANDING).
- **(F3) The account itself argues that the field-conditioned floor fails** (CA-II 106254-106270, "an
  indication and is not proved here"): with the exterior field in the small-field window but near its edge,
  the minimiser extension has interior curvature of order eps_k, far above the creation threshold of the
  next step, so a creation is likely. This is aimed at (r2) "for any exterior allowed by the label".
- **(F4) Balaban's per-region factor** CMP 122b (1.79)-(1.89): the bound (1.79) "holds for all large field
  regions, not only for the regions satisfying the conditions (i), (ii)"; the numbers kappa_j(Z) of (1.80),
  (1.85) carry y_0 A_1 p_0^2(g_(j+1)) (d'_(j+1)(Z_i) + 1) + 2 p_0(g_(j+1)) for each NEW region Z_i, and lose
  O(1) M^d R^d d'(S^n(Z)) per quiet step; d'_n(Z^(n-j)) <= L^(-(n-j)/2) d'_j(Z) (cmp122b.txt 1545-1560). This
  is an absolute operator-norm majorant (sup over the exterior function), not a relative statement.
- **(F5) Non-wrapping** (check 1935 section 2): containment in a closed coordinate cube of side s_j/4,
  s_j = l L^(K-j). The half-path picture of row 1934 is refuted there; (n1) is the quarter-side test.

Consequence for the plan. Tasks (1)-(3) of the brief are the content of CA-II Proposition 8.6 plus the old-
creation problem (F2). So the work splits into:
 (A) a conditional theorem: (Prop. 8.6 for all n) + region rules => bound on the (n1) part of WR, all ages;
 (B) the (n2) part;
 (C) Prop. 8.6 / (r2) itself: prove, or locate the failure (F3).
