lead: anthropic/claude-fable-5-2/medium mac-mini-worker
lease_until: 2026-11-30T20:21Z

# gap-wrap-fable (row 1934): lemma (WRAP), prove or refute

Started 2026-11-30T08:21Z at pin b743cf50c, branch claude/ym4d-hard-route. Author only; unchecked.
Status: in progress. Sections are appended as each step ends.

## 0. Repo search and reading done (step 1, written 08:24Z)

Read in full: the row brief (FINISH row 1934), `gap-term-repair-fable.md` (row 1930), its check
`gap-term-repair-fable-check-astra62.md` (row 1932), `ladders/README.md`, ladder SU2 rows TERM and TERM-cub,
`gap-start-values.md` Steps 1-5 and 7.2-7.3 (row 1058: Lemma WT, Corollary WT1, Proposition RED),
`gap-purity-direction-fable2.md` section 6 (row 1818: TERM), `gap-term-read-opus.md` sections A-F (row 1828).
`library/gap-wrap-read-luna.md` (row 1933) is NOT on the branch at the pin b743cf50c. I read the account myself.

What is on file about the object (rule 0a; nothing here is new):

- Row 1058 Proposition RED: F_m = E_m + G_m + log Z~_m(0); the counterterm side is torus-free up to an
  exponentially small tail (Lemma WT); "all of D sits in the residual integral" Z~_m(0), which the account
  bounds only per unit volume (STAB). The Gaussian normalisers G_m are a named open point ((DET), rows 986-989),
  empty under reading (G').
- Row 1828 section E3: the statement that would serve is a relative, extensive one with a small wrapping part.
- Row 1932 section 4: (WRAP) needs a definition of the kept mass (labels, tests, operations, constants) and a
  bound of the removed mass relative to the kept mass, wrapping histories included.

Plan (one step per response):
1. Read the account's label sum (CA-I Definition and Theorem 4.20), the vacuum number, the mass identity,
   Theorem 4.38 (torus-independence), and the positivity of the terms. [in progress]
2. State (WRAP) with the kept mass defined so that NO label is removed: only wrapping localized terms are deleted
   from each label's action. Then the comparison is a sup-norm perturbation of an exponent under positive
   operations. Decide which named statements of the account this needs.
3. Prove it as an implication, or name the term that breaks it.

Candidate, stated before the reading (GUESSED at this point): with m_d(T) := the account's label sum on T, every
label kept, each label's action stripped of its wrapping localized terms and wrapping unit values, one has
abs(log Z - log m_d) <= eps(T) := the sup-norm sum of the stripped terms, if every label term is a non-negative
measure. The two things to verify in the source: (P) positivity label by label; (L) that every kept term (the
label-dependent R and B terms and the operations included) is the same local function on both tori.

## 1. What the account gives (step 2, written 08:27Z; CITED, first-hand reading)

Source: Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text,
`theorem_0_complete_account_raw_I.tex` (CA-I) and `_II.tex` (CA-II) at 31a47c543775, local copy
`~/ym4d-papers/sa-ca/`; after Balaban CMP 109, 116, 119, 122a, 122b. Every item below is a statement of the
account with its own conditions. I checked none of the proofs.

- **(S1) Label sum.** CA-I 60940-61060 (Definition 4.20) and 61095-61205 (Theorem 4.20): rho_k dV_k is the sum
  over labels S of T'_k(S)[chi_(k,S) exp A_(k,S)], "schematically, as an identity of measures". The action is
  A_k = -A(g_k^(-2)(.), U_k) + E_k(U_k) + R_k(U_k) + B_k(U_k, eta) - E_k, with E_k(U) and R_k(U) the sums over
  j <= k and X in D_j, X inside Lambda_j, of differenced terms [E^(j)(X, U) - E^(j)(X, 1)] and the same for R;
  B_k is the sum of the terms that are not differenced (CA-I 60997-61022).
- **(S2) Bounds.** Theorem 4.20 (a) (CA-I 61118-61126): every localized term of step j is localized in one X
  in D_j, reads the background only on X, and "except for the boundary terms described in (b)" is bounded on
  its analyticity class by const exp(-kappa d_j(X)). Part (b) (CA-I 61143-61175): a boundary term whose domain
  contains a live second-class region Z is bounded with decay in the RELATIVE length d_(j,Z)(X) (display
  4.20:eq-representation-1-bis, prefactor c_1 in {exp(-p_0(g_j)), alpha^(1/3)}), or only in the tree length
  d^theta(X) <= d_(j,Z)(X), and "it asserts no lower bound of d^theta(X) in terms of d_(j,Z)(X)". Part (c)
  (CA-I 61177-61204): no constant depends on K, on m or on position.
- **(S3) Positivity.** CA-I 157062-157064, hypothesis (h1) of Theorem 4.33: "Every term is a non-negative measure
  on real block fields, by the positivity dichotomy of the large-field operations." That dichotomy is
  Proposition 4.32 (CA-I 156837-156900), whose title says "Proof outstanding" (index row 568: OUTSTANDING).
  Its clause (b): T'_k(X, (U, J)) is integration against a non-negative measure, so F >= 0 gives T' F >= 0,
  and "every term of [CMP 119 (2.18)] is a non-negative measure on real fields". Clause (a): every factor that
  is not a characteristic function, a delta function or a measure is a strictly positive real number.
- **(S4) Mass identity.** CA-I 157190-157222 (clause (i-c) of Theorem 4.33): the integral of rho_k dV_k equals
  the integral of rho_0 dU for k <= K, under (h1) and (h7)-(h11). rho_0 = exp(-g_0^(-2) A) (CA-I 482-484).
- **(S5) The constant of a label.** CA-I 159085-159160 (Definition 4.36 step normalisation, Lemma 4.36 label
  energy): E^(j)(Omega, Lambda) := N^(j)(Omega, Lambda) + E^(j+1)(Lambda, 1) + R^(j+1)(Lambda, 1), where N^(j) is
  a sum of numbers built from log g_j, log z_j, log sigma_N, nu_g, each times a bond or cell count of Omega or
  Lambda; E^(j)(Lambda, 1) is the sum over z in Lambda^0 and X in D_j with z in X inside Lambda of
  E^(j)(X, 1, z); R^(j)(Lambda, 1) the sum over X in R(Lambda) of R^(j)(X, 1). Then E := sum over j < K of
  E^(j)(T, T) and E_k[S] := E - sum over j < k of E^(j)(Omega_(j+1), Lambda_(j+1)); E_K[empty label] = 0
  (CA-I 159323-159325). So the constant of a label is a sum of local numbers over the regions of the label.
  The Gaussian constant of each step is in N^(j) as nu_g times a bond count; the account's Lemma 8.22 (a)
  (CA-II 141288-141293) speaks of E_m "less the Gaussian normalisers". Which of the two conventions holds is
  the point (G)/(G') of row 1058; it is not decided here (see 2.4, input (N)).
- **(S6) Locality of every kept object.** Theorem 4.38 (CA-I 58187-58410), under its statements (1)-(7) and the
  level hypothesis (H_j): clause (i), a non-wrapping E^(j)(X; ., z) read on a lift is intrinsic ("No operator,
  minimiser, partition function or scalar of T_j(s) occurs in it"); clause (ii)(b), the numbers g_j, R_j and the
  thresholds are site-free; clause (iii), "every term or operation of the representation [CMP 119 (2.18)] of
  rho_j that is localized in a non-wrapping W is intrinsic", with (a) the E terms of every label, (b) the R
  terms: one family r^(j)(X-hat; .) "independent of s, of the lift and of the label", (c) B^(j)(X), B'^(j)(X),
  T^(j-1)(. cap X) and T'_j(X) "depend on (s, label) only through the trace of the label on W^(+1)".
- **(S7) Size of a wrapping domain.** CA-II 141438-141466 (proof of Lemma 8.22), as used in Lemma WT of row
  1058: a wrapping X of level K - 1 - u on the torus of side l has d(X) >= l L^u/(4M) - 2.
- **(S8) The account's open items.** CA-I 56425-56440: clause (0) assumes (a), (a'), (b)-(h); (b) has two proofs
  incomplete at a step (*); (h) is (S6). Proposition 4.32 (S3) is a further statement with its proof outstanding.

What I did NOT find in these passages: any bound of the total mass of the labels that have a wrapping
large-field component RELATIVE to the mass of the other labels. The account's bounds on label sums are the
majorant (h5) and the integrated bound exp(E_+ N_k) (CA-I 157052-157100), both absolute, with a constant per
cell. This is the point of row 1828 E1-E4 and of check 1932 section 4.
