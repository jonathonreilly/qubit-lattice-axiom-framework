lead: anthropic/claude-fable-5-2/medium mac-mini-worker
lease_until: 2026-12-01T15:33Z

# Row 1984, gap-dia-fable: the non-linear half of (DIA)

Status: IN WORK. Started 2026-12-01T03:33Z (date -u read in this step). Pinned at commit 7a451400e.
Research-stage working state. Nothing here is a public claim.

Labels: PROVED, CITED, ARGUED, GUESSED.

## 0. Log of steps

- Step 0 (03:33Z): read GOAL.md and the queue row. File opened. Next: read row 1967 (library/gap-direction-fable.md), its check (row 1983), the literature row 1986 and row 1985.
- Step 1 (03:33Z to 03:46Z, date -u at both ends): read in full `library/gap-direction-fable.md` (row 1967), `library/gap-direction-fable-check-astra62.md` (check 1983), `library/gap-dia-lit-luna.md` (row 1986), `library/gap-purity-crux-card.md`, row 859's lines (`gap-brainstorm-max.md` L277-L281, L621-L625), row 1985's sections "The repaired target", "A local obstruction for sums of signed paths", "Paths restricted by matching local Wilson data", "Subtracting the loop means", "Scope and the twin tests" (`library/gap-m1r-astra62.md` L13-L25, L185-L345), and of row 834 (`library/gap-arealaw2-opus.md`) Steps 1, 6, 7. Read by RESULT or statement line only: rows 845 (`gap-annealed-opus.md` Theorem AG, (SP-ext)), 936 (`gap-cuttyp-max.md` (OD)), 1858 ((DEC)), check 1987, row 1990.
- Step 2 (03:46Z, date -u): choice of method written (Section 1). No numeric job was started and no Lean was written up to this point.

## 1. The statement, the consumer, and the choice of attack

Written after Step 1. Labels as above. Credits: the layer law is Lemma S of row 825 (Claude Opus); the SO(4) form and Lemmas ROT, CYC, FLOOR-C, Theorem LAYER are row 1967 (Claude Fable), checked by row 1983 (gpt-6.2-astra); the product reduction (Lemma R) is row 825; the crux lemma (DIA) is row 859; the open nonlinear diamagnetic comparison is row 834; the path obstruction is row 1985 (gpt-6.2-astra). The transfer operator and the lattice constructions are those of Sussman and Alpoge (with Claude and Codex); the method of the account is Balaban's.

### 1.1 Objects (CITED from row 1967, Section 6.4; row 825, Lemmas S and R)

A layer has lower and upper spatial slices A, B on Z_n^3 and time-like links u_x in S^3 (unit quaternions). R_xy w = A_xy w B_xy^(-1) is in SO(4). The layer law is mu_R(du) prop. to exp(beta sum_bonds <u_x, R_xy u_y>) prod sigma(du_x). Put

  N_xy(A, B) = int u_x (x) u_y exp(beta sum <u, R u>) prod sigma(du)   (a real 4 x 4 matrix),
  Z(A, B)    = int exp(beta sum <u, R u>) prod sigma(du),
  G_xy(A, B) = N_xy / Z = E_R[u_x (x) u_y],     g_xy(A, B) = ||G_xy(A, B)||_1   (nuclear norm, in [0, 1]).

For a path gamma from x to y the transported two-point function <u_x, R_gamma u_y> is the Wilson loop of height 1 on gamma. Lemma R of row 825 (CITED, `gap-arealaw-opus.md` L332-L356; check 828 HOLDS): for the rectangle gamma x [0, T], with H the spatial links, |E[W | H]| <= prod_{t<T} g_xy(A_t, A_(t+1)). Row 834 (L66-L70) notes that the nuclear norm is the exact quantity.

### 1.2 Three forms of the non-linear half

- **(DIA-q), quenched.** For every background (or for every background in a named class), g_xy(A, B) <= G_eff(x, y; mismatch field of (A, B)), with a mass that grows with the mismatch D_c at the scale |x - y|. This is the literal reading of row 859.
- **(DIA-abs), annealed, in the form the consumer reads.** A bound on the Wilson expectation of prod_t g_xy(A_t, A_(t+1)) over all layers. Section 2 proves that this is exactly what Lemma R consumes, and writes it without denominators.
- **(DIA-typ), typical.** g_xy(A, B) <= C exp(-m |x - y|) with probability near one under the Wilson law of two neighbouring slices.

### 1.3 Facts that decide the choice (each is proved or argued in the section named)

1. *(DIA-q) with a mass that depends on the mismatch only cannot hold: frustration rotates the non-linear spins, it does not damp them.* On one cycle with holonomy angle D, the non-linear two-point function at beta = infinity is the rotation by D d/N on a plane, of nuclear norm 1, where the Green function of the linear model has the modulus |(N - d) + d e^(iD)|/N, which is below 1. Section 3 (PROVED for the cycle).
2. *The consumer does not need (DIA-q).* By the cancellation of Section 2 (PROVED), the annealed product of the g's is an integral of norms of unnormalised layer integrals, with no partition function of a layer in a denominator. This is where "integrating the background" enters exactly, and it is not a sum over paths, so the obstruction of row 1985 does not apply to it as a statement (Section 6).
3. *No criterion that reads the linear operator A_R with a fixed one-site slope reaches the middle.* Check 1983 proves sigma(R) >= 3 (1 - 5^(-j)) for every connection. Section 5 states the consequence for every slope up to 1/4 and computes the best abelian case (fully frustrated, sigma = 2 sqrt 3).

### 1.4 Choice

I attack in this order. (a) Section 2: the exact annealed consumer form, and the named input (DIA-abs). (b) Section 3: the exact non-linear cycle, which replaces Lemma CYC for the spins and settles (DIA-q). (c) Section 4: the planted identity of the layer. (d) Section 5: the linear-response ceiling. (e) Section 6: attack on (DIA-abs) by a Schur test with the vacuum, the kill tests, and the point where it stops. I do not expect to prove (DIA-abs): a proof would be an area law at a coupling above 1, which is not on file at any coupling above 2/3 (row 834).

