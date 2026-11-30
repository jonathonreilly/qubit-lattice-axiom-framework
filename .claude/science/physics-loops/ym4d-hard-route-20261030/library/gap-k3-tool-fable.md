lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-12-01T02:28Z

# gap-k3-tool-fable (FINISH row 1942): the K3 certificate tool

Started 2026-11-30T14:28:45Z (date -u). Pinned commit 282117af3. Author: Claude Fable 5.2, high effort, Mac mini worker. Author only, unchecked. Research-stage working state; no status, no public claim.

Credit: the consumer chain, the calibrated cutoffs, the tori T_m and the label sums are from the complete account of Ethan Sussman and Levent Alpoge (with Claude and Codex as authors of their text), commit 31a47c543775. The background machinery is Balaban's. Rows of this folder are cited by number.

## 0. Plan (written first)

The row asks for five things, in this order.

1. The whole chain from the tool's output to one consumer entry ((PUR-io) or (CUB-SEED)), every link PROVED on file (cited) or named as open. Say what carries one certificate to infinitely many cutoffs.
2. The tool's first target as numbers: lattice, boxes, coupling, quantity, precision. A proof that meeting the target is enough for the link it serves.
3. A certified method with a proved cost, or a proved lower bound on the cost of every certificate of this kind.
4. The first component, built, and run if small.
5. Summary and RESULT line.

Sections are appended one step at a time. Labels: PROVED, CITED, ARGUED, GUESSED.


## 1. Repo search and reading (written 14:49Z, date -u)

Read in full: `gap-crux-solve-fable.md` (row 1940), `gap-purity-crux-card.md`, `gap-band-ledger-opus.md` (S10, the updates, the K1-K3 note of 2026-11-30), `ladders/SU2.md`, `gap-verified-compute-sizing-fable.md` (row 1326, the sizing on which K3 was "stopped by size"). Read in part: `gap-middle-arch-fable.md` Section 7 (K1-K3) and its check `gap-middle-arch-fable-check-astra62.md` L120-L130; `gap-term-repair-fable.md` Sections 2 and 4 (Theorems CP, CS, BR, CUB, (WRAP)); `gap-wrap-fable.md` 3.4 ((EB-cub*)); `gap-cont-ct4-fable.md` 3.1-3.5 (row 1751: the exact carry (X3), the step triple, (W-par), (E)); `gap-seed-shape.md` 1.4-1.7 (Theorem SH, thresholds, L153); FINISH rows 1832, 1833, 1836, 1924, 1925, 1930, 1940, 1941, 1942.

Matches found before deriving (rule 0a). Each is cited where it is used.

| Item of this row | Match on file | What is left for this row |
|---|---|---|
| Sizing of a seed certificate | row 1326: (W-FIX), Lemma DIM, Remark OS, methods M1-M8 | the size after the reductions of Section 4; the chain to (CUB-SEED) |
| A seed box thinner than (a; (2a)^3) | `gap-seed-shape.md` L153: for 1 < r < 2 only Lemma E' is available; no instance is stated | the instance (3; 4^3) with its threshold (Lemma THIN) |
| Seed at one coupling gives the cubic defect | not found (grep "converse", "seed gives" in rows 1930, 1934; row 1930 2.5 has an ideal-gas guide only) | Lemma SC |
| Exact carry under exact-marginal blocking | (X3) of row 1751, check 1752 HOLDS | the same line for the cubic defect and for seeds (Lemma TRANS) |
| Transfer spectrum through the lower-dimensional Gibbs measure | not found: "Ostrowski" 0 files; "Schur complement" 97 files, none for the transfer operator against the strong-coupling vacuum (hits read: `gap-bridge-vectors-max.md` L400-L425, `gap-descent-sign-*`); "L^2(mu" 0 files | Theorem DR |

I did not search main or the PR branches for this row. The lead's row gives no "Repo prior work" list. So "not found" means: not found in this folder's `library/` by the greps named.

## 2. The chain from the tool's output to the consumer (written 14:49Z, date -u)

### 2.1 What the tool outputs

A K3 certificate proves one inequality between partition functions of periodic boxes, for one action or one class of actions:

  (CERT)(A; a, B, t): S_A(a; B) <= t,

where A is a reflection-positive lattice action with a transfer operator, B is a spatial box, a is a time and S is the thermal sum of `gap-verified-compute-sizing-fable.md` 1.1. In free-energy form (Theorem D-shape (a), row 705): 2 F(a; B) - F(2a; B) <= log(1 + t) is enough.

### 2.2 The links

The consumer entry is (CUB-SEED) of Theorem CUB. I chose it over (PUR-io) because its two tori are cubic and untwisted, so a certificate reads no centre twist.

| # | Link | Statement | Standing |
|---|---|---|---|
| C0 | consumer | (CUB-SEED) for infinitely many calibrated cutoffs gives the mass gap and the unique vacuum | PROVED, Lean kernel-checked: `massGap_of_cubic`, row 1930, check 1932 |
| C1 | seed to cubic defect, one coupling | S(n/2; n^3) <= 1/(235 q^3) gives Phi_q(n) <= (q - 1)/81 | PROVED here: Lemma SC, Section 4.2 (author only) |
| C2 | seed ascent, one coupling | a seed below the threshold at one box gives S -> 0 on the dyadic family of boxes | CITED: Theorem SH (row 705, check 707); Theorem S is Lean kernel-checked for the Wilson action (rows 1508, 1525) |
| C3 | thin seed box | S(3; 4^3) <= 1/44100 gives the seed of C2 | PROVED here from Lemma E' and Theorem SH: Lemma THIN, Section 4.1 |
| C4 | transport across block steps | exact-marginal blocking carries Z, so it carries S and Phi_q exactly | PROVED: (X3) of row 1751 (check 1752); restated for Phi_q as Lemma TRANS, Section 4.3 |
| C5 | the reached action is in the certified class | for every late cutoff K the action reached after the block steps lies in the class of the certificate, on both boxes of the seed pair, with the same local part | OPEN. It is (W-par-LF) of row 1924 across the weak zone, plus the torus bookkeeping of (WRAP) (rows 1930, 1934). No proof route on file |
| C6 | the certificate | (CERT) for every action of the class | OPEN. This is the tool. First instance: the class is one Wilson action |

### 2.3 What carries one certificate to infinitely many cutoffs

A certificate at one coupling for the Wilson action gives C2 and C1 at that coupling only. The consumer reads the bare couplings beta_K, which grow without bound, on boxes of side n_0 L^K. So a Wilson certificate at a fixed beta_1 is not on the consumer's path. It moves the Wilson strong edge to beta_1 and nothing else. Check 1925 says the same ("a certificate for one beta gives a fixed-coupling result").

The carrier is the pair (C4, C5). At cutoff K the bare torus has side n_0 L^K. Block it K times by an exact-marginal map of side L. By C4 the cubic defect of the bare pair equals the cubic defect of the blocked actions on the tori of sides n_0 and q n_0, and the seed sums agree too. If C5 holds, the blocked actions lie in one class that does not name K. Then one certificate for that class, at one box pair, serves every late cutoff. The count of steps is not bounded, so C5 must be a parametric statement (a class B(y) closed under the step for all y above y_a), not a list of certificates. This is K1 of row 1924 with K3 in the place of (CORE).

So the honest standing is:

- K3 for a class at order-one coupling can replace (CORE) only. It does not replace (W-par-LF).
- K3 for the Wilson action at one coupling is a first instance. It tests the tool. It is off the consumer's path.

### 2.4 Two requirements on the certified class (PROVED remarks)

(R-const) The class must fix the constant of the action exactly. Phi_q is unchanged when one adds c x (number of sites) to the action with the same c on both tori. A constant that differs between the two tori by delta per site moves Phi_q by delta times the volume. So a class that is a sup-norm ball around a local action, with the constant inside the ball, admits no certificate at all: the ball of radius rho contains shifts of Phi_q of size rho q^4 n^4. The class must be: one translation-invariant local part common to both tori, normalised at the unit configuration, plus torus-specific wrapping terms. This is the content of (CT2) of row 1930 and of Remark 1 of row 1818; I add nothing to it.

(R-width) A certificate at the centre of the class plus a Lipschitz bound in the sup norm does not work either. Let the local part change by at most rho per link in sup norm. Then F changes by at most rho times the number of links, so the bound on the change of 2 F(a; B) - F(2a; B) is 2 rho times the number of links of 2a x B. At the smallest admissible pair (Section 3: 1536 links, budget 2.3 x 10^-5) this allows rho below 10^-8 per link. At the pair 3 x 6^3, 6^4 (5184 links, budget 6.1 x 10^-4) it allows rho below 10^-7. The true change is far smaller (its first-order term is a finite-size effect of a local mean), but proving that needs the gap itself. So for a class of useful width the certificate cannot be "numbers at the centre plus continuity". It must treat the class by structure. CITED for comparison: the effective-action exit ball of row 1912 has radius 1/64 and was reached by a hand criterion, not by numbers.

Consequence (ARGUED). The only K3 instance that numbers alone can reach is a single action. For the consumer the single action would have to be the reached action itself, known exactly, at every late cutoff. No such description exists. This limits K3 more than its size does.

