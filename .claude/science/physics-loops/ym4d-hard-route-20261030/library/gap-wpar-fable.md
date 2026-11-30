lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-12-01T04:19Z

# gap-wpar-fable: lemma (W-par-LF) of row 1924, with an explicit y_a

Queue row 1949. Pinned commit 583ea9018. Started 2026-11-30T16:19Z (from `date -u`).
Not checked by another model. Research-stage working state, no status.

Credit. The release, its last-scale actions, floors and expansion are Ethan Sussman's and
Levent Alpoge's (with Claude and Codex as authors of their text). The block renormalization
group structure is Tadeusz Balaban's. Each use below names the source.

## 0. Plan (written before the work)

Target (brief): explicit y_a, 0 < delta_1 <= delta_2, theta > 3/4, C, d_0 and classes B(y),
y >= y_a, of reflection-positive effective actions with head coupling y, such that

- (i) the release's last-scale actions lie in B(y);
- (ii) every member has head large-field ratio rho_d <= C y^(-theta) for d >= d_0, and a sup
  bound on the rest;
- (iii) for every y >= y_a, one exact-marginal block step maps B(y) into B(y') for some
  y' in [y - delta_2, y - delta_1].

Three allowed outcomes: a proof with explicit y_a; a proof that it fails for every class of
the stated form; the strongest true statement toward it.

Steps.

1. Read the statement and its consumers: row 1924 (`library/gap-middle-arch-fable.md`),
   row 1751 (`library/gap-cont-ct4-fable.md` L56-L95), row 1942 section 2.3, row 1947.
2. Read the kill tests: Corollary LF (TWIN), rows 1793 and 1796 (block-map families),
   Theorems WELL and CHIMNEY-WELL.
3. Repo search for prior attacks on (W-par), (W-par-LF), (CORE).
4. Choose the attack, then do it, one step per section below.

