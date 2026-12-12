lead: anthropic/claude-fable-5-2/medium mac-mini-worker
lease_until: 2026-11-30T20:21Z

# gap-wrap-fable (row 1934): lemma (WRAP), prove or refute

Started 2026-11-30T08:21Z at pin b743cf50c, branch claude/ym4d-hard-route. Author only; unchecked.
Status: finished by the author (see Section 6 and the RESULT line). Sections were appended as each step ended.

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

## 2. (WRAP) stated precisely (step 3, written 08:31Z)

### 2.1 Setting

Fix L, M, the parameters p, the first-passage coupling g <= gamma_H and i >= 1, q = L^i. A torus of the family
is T = T_m' with m' >= m_T(g_-(g)); l = 2 L^m' is its side and V = l^4 its number of cells at the last level K.
For a level j <= K put u = K - j and D_j(T) := l L^u/(4M) - 2 (the lower bound (S7) for the length of a wrapping
domain of level j). Z(T) is the Wilson integral with Haar probability, exp(-g_0^(-2) A), at the calibrated g_0.

### 2.2 Inputs, each named (all are statements of the account; none is proved here)

- **(REP)** = (S1) + (S4) + (S5) + the normalisation of CA-II (8.22:eq-partition-sources-cells-4), CA-II
  140915-140923 ("rho_0 = exp[-x_0 A(U) - E_m]"; Z~_m = exp(-E_m) Z_m). Together: for each label S there are
  a measurable space Xi_S (the block field and every variable integrated inside T'_K(S)), a measure nu_S on it
  (the operations T'_K(S), their delta functions and tests, chi_(K,S), and dV), and a real function Theta_S,

    Theta_S = -A(x_K(.), U_K) + sum over 1 <= j <= K of [ N^(j-1)(Omega_j, Lambda_j)
              + sum over z in Lambda_j^0, X in D_j, z in X inside Lambda_j of E^(j)(X, U_K, z)
              + sum over X in R(Lambda_j) of R^(j)(X, U_K) + sum over X of B^(j)(X) ],

  with **Z(T) = sum over S of mu_S, mu_S := integral of exp(Theta_S) d nu_S.** (The differenced terms of (S1), the
  constant -E_K[S] of (S5) and the prefactor exp(E) combine to the full values E^(j)(X, U, z), R^(j)(X, U): for
  X inside Lambda_j, [E(X, U) - E(X, 1)] + E(X, 1) = E(X, U); the terms of E for X not inside Lambda_j cancel
  between E and E_K[S].) Conditional on the account's clause (0) items (S8) and schematic as in (S1).
  If reading (G) of row 1058 holds, not (G'), Z(T) carries one more factor exp(G(T)); see 2.4.
- **(POS)** = (S3), Proposition 4.32 (b), proof outstanding in the account: nu_S is a non-negative measure and
  Theta_S is real on its support.
- **(LOC)** = (S6), Theorem 4.38 (i), (ii)(b), (iii), under its statements (1)-(7) and (H_j) for j <= K at both
  sites (m, K) and (m + i, K): the numbers g_j, R_j and thresholds are the same on both tori; every term and
  every operation localized in a non-wrapping W is intrinsic, and depends on the label only through its trace
  on W^(+1).
- **(BD)** = (S2) (a), (c) and Lemma 4.36 (b) (CA-I 159162-159172): abs(E^(j)(X, ., z)) <= E_0 exp(-kappa d_j(X)),
  abs(R^(j)(X, .)) <= exp(-kappa d_j(X)) on the supports, kappa >= 2 kappa(d), and the count
  sum over X containing a cube of abs(X) exp(-(kappa/2) d_j(X)) <= K_*. Constants free of K, m, position.
- **(BD-B)** boundary terms. (S2) (b) gives decay only in a relative length delta_S(X) (d_(j,Z)(X) or the tree
  length d^theta(X)). Input: constants C_b, c_b, K_b free of K, m, with abs(B^(j)(X)) <= C_b exp(-c_b delta_S(X))
  and sum over X containing a cube of exp(-(c_b/2) delta_S(X)) <= K_b at each label. I did not read the count
  for the relative lengths; this clause is taken as an input in the form stated.
- **(GEO)** = (S7): a wrapping X of level j has d_j(X) >= D_j(T).
- **(ADM)** both sites are admitted at every level j <= K, with the same K and g_0 (check 1932 section 3: the
  identification of the release's calibrated root with the account's first passage is a separate open point; it
  is not touched here).

### 2.3 Definitions

**Non-wrapping label.** A label S on T is non-wrapping, S in NW(T), if (n1) for every large-field component Y
of S, the set W = Y^sharp with one more layer of cells is non-wrapping; (n2) for every level j and every wrapping
X of level j that carries a boundary term at S, delta_S(X) >= D_j(T)/2. The other labels form WR(T) (wrapping
histories). The never-large label is in NW(T).

**Datum.** d = (K; (g_j, R_j, thresholds)_(j <= K); the intrinsic families of (LOC): E^(j)(X-hat; ., z-hat),
r^(j)(X-hat; .), and the trace-indexed B^(j), B'^(j), T^(j-1), T'_j), all given on lifts, indexed by u = K - j.
**Class.** D_H is the set of all such d that satisfy (BD), (BD-B), (POS) and the covariance of (LOC) with the
account's constants. By (S2) (c) these constants name neither K nor m. D_H is fixed before m.
**Reached datum.** d_K is the datum produced by the K steps from the calibrated g_0. By (LOC) and (ADM) it is one
datum for T_m and T_(m+i).

**Kept mass.** For d in D_H and a torus T of the family:

  m_d(T) := sum over S in NW(T) of the integral of exp(Theta°_S) d nu_S,

where Theta°_S is Theta_S with every term localized in a wrapping domain deleted. By (LOC) and (n1) every object
in m_d(T) is read from d on the lifts: the operations and tests of nu_S, the N^(j) (numbers of d times counts
of the label), the non-wrapping terms. The background map V -> U_K(V) and the list of labels are those of the
torus T; they are fixed by the rule and by T, not by the run. So the labels are all kept except WR(T), with
their tests and operations unchanged, and the constants are kept in the action (the N^(j) and the unit values
are inside Theta°_S; no density c_K V is subtracted).

**Errors.** eps(T) := sup over S in NW(T) of the sum of the sup norms, over the support of nu_S, of the deleted
terms. h(T) := log(1 + Z_WR(T)/Z_NW(T)), with Z_NW, Z_WR the sums of mu_S over NW(T), WR(T).

### 2.4 The statement

**(WRAP), precise form.** Under the inputs of 2.2, for every K >= K_0 and m' in {m, m + i}: m_(d_K)(T_m') is
positive and finite, and abs(log Z_K(m') - log m_(d_K)(T_m')) <= w(m'), with L^(4i) w(m) + w(m + i) -> 0 as
m -> infinity.

What Section 3 proves is the split of this statement into a term part and a history part:
(WRAP) holds with w = eps + h, and it holds with some w if and only if L^(4i) h(T_m) -> 0 along the reached
runs; the big torus needs no bound on h at all.

Remark on (G). Under reading (G) the factor exp(G(T)) is a number of the torus. It enters w(m') as
abs(G(T) - G°(T)) for a torus-free density sum G°; this is (DET)/(ID) of rows 986-989 (rule 0a: named, not
attacked). Under (G') it is absent. CA-I's own definition (S5) has no separate determinant factor: the step
numbers are "taken as printed" from CMP 119 (3.15), (3.33) (CA-I 159114-159118), which supports (G') for CA-I.

## 3. The term part is proved; (WRAP) is equivalent to the history part (step 4, written 08:32Z)

### 3.1 Lemma SUP — PROVED

Let nu be a non-negative measure, a and b real measurable functions with abs(b) <= eps nu-almost everywhere and
the integral of exp(a) d nu finite. Then
exp(-eps) * integral of exp(a) d nu <= integral of exp(a + b) d nu <= exp(eps) * integral of exp(a) d nu.
Proof. exp(-eps) exp(a) <= exp(a + b) <= exp(eps) exp(a) pointwise, and nu >= 0. QED

The lemma fails without nu >= 0. That is the only place where (POS) is used, and it is why the "removed mass
relative to kept mass" question of check 1932 has a one-line answer for the TERMS: deleting a term is a
multiplicative change of a positive integrand, label by label.

### 3.2 Theorem WT (term part) — PROVED as an implication from (BD), (BD-B), (GEO) and definition (n2)

Put C_* := (E_0 + 1) K_* + C_b K_b and c_* := min(kappa/2, c_b/4). For every torus T of the family and every K:

(i) eps(T) <= C_* V * sum over u >= 0 of L^(4u) exp[-c_* (l L^u/(4M) - 2)].
(ii) If c_* l/(4M) >= 2 log L + 1/2, then eps(T) <= e(l) := 2 C_* exp(2 c_*) l^4 exp(-c_* l/(4M)).
(iii) L^(4i) e(l) + e(L^i l) -> 0 as l -> infinity, for each fixed i. The bound names neither K nor g_0.

Proof. (i) Fix S in NW(T) and a level j, u = K - j. T has V L^(4u) unit cells of level j.
E-terms: the deleted ones have X wrapping, so d_j(X) >= D_j by (GEO). For each z,
sum over such X containing z of E_0 exp(-kappa d_j(X)) <= E_0 exp(-kappa D_j/2) * sum over X containing z of
exp(-(kappa/2) d_j(X)) <= E_0 K_* exp(-kappa D_j/2), by the count of (BD) at the rate kappa/2 >= kappa(d). There
are at most V L^(4u) points z. R-terms: the same with the sum over the cubes of pi_j (at most V L^(4u)) and the
constant 1. Boundary terms: a deleted one has X wrapping and, by (n2), delta_S(X) >= D_j/2; so the sum over the
X containing one cube is at most C_b K_b exp(-c_b D_j/4) by (BD-B). The unit values of deleted terms are values
of the same functions at U = 1 and are covered by the same bounds (in Theta_S only full values occur).
Sum over j, that is over u >= 0; the bound does not depend on S.
(ii) Put t := c_* l/(4M). The term of index u is exp(2 c_*) L^(4u) exp(-t L^u). The ratio of the term u + 1 to
the term u is L^4 exp(-t L^u (L - 1)) <= L^4 exp(-2t) <= exp(-1) < 1/2, since L >= 3 and 2t >= 4 log L + 1. So
the sum is at most 2 exp(2 c_*) exp(-t). This is the computation of Lemma WT (iii) of row 1058 with other
constants. (iii) L^(4i) l^4 exp(-c_* l/(4M)) -> 0. QED

Remark. Theorem WT covers the vacuum number without the two-volume cancellation: the wrapping unit values are
deleted terms, bounded absolutely by e(l). Lemma WT and Corollary WT1 of row 1058 are the same estimate for
the never-large constant alone. The brief's "common density c_K V" is not used: the non-wrapping constants stay
inside m_d(T).

### 3.3 Theorem W (the split) — PROVED as an implication from (REP), (POS), and Z_NW(T) > 0

Assume (REP), (POS), eps(T) finite, and (NZ): Z_NW(T) > 0. Then, for each torus T of the family:

(a) exp(-eps(T)) Z_NW(T) <= m_d(T) <= exp(eps(T)) Z_NW(T). So m_d(T) is positive and finite.
(b) log Z(T) = log Z_NW(T) + h(T), h(T) >= 0. Hence **abs(log Z(T) - log m_d(T) - h(T)) <= eps(T).**
(c) Lower bound with no history input: log Z(T) >= log m_d(T) - eps(T).
(d) Upper bound: log Z(T) <= log m_d(T) + eps(T) + h(T).
(e) Converse: if abs(log Z(T) - log m_d(T)) <= w, then h(T) <= w + eps(T).

Proof. (a) Lemma SUP for each S in NW(T) with a = Theta°_S, b = Theta_S - Theta°_S, abs(b) <= eps(T) on the
support of nu_S by the definition of eps; sum over S. Finite: Z_NW <= Z < infinity. (b) Z = Z_NW + Z_WR, both
non-negative by (POS), and Z_NW > 0; then use (a). (c), (d), (e) are (b) with h >= 0. QED

(NZ) is ARGUED, not read in the account: at V = 1 the background is 1 and every small-field test of the
never-large label holds with room, so chi_K = 1 on a neighbourhood of positive Haar measure, and
exp(Theta) > 0. The account's lower bound Z~_m(0) >= exp(-C_low V) (CA-II 140906-140910) is for the whole sum.

### 3.4 Corollary W-cub (what the consumer needs) — PROVED given 3.2, 3.3

Let d = d_K be the reached datum, n_0 = 2 L^m, q = L^i, l = 2 L^m, and c_* l/(4M) >= 2 log L + 1/2. Then

  q^4 log Z_K(m) - log Z_K(m + i)
     <= q^4 log m_d(T_m) - log m_d(T_(m+i)) + q^4 [e(l) + h(T_m)] + e(q l).

So (CUB-SEED) of row 1930 holds at every K >= K_0 if, for one m,

  **(WRAP-H)** h(T_m) <= hbar(m) for every K >= K_0, with a number hbar(m) fixed before K, and
  **(EB-cub*)** q^4 log m_d(T_m) - log m_d(T_(m+i)) <= (q - 1)/81 - q^4 [e(l) + hbar(m)] - e(q l) for every d in D_H.

Proof. (d) of Theorem W on T_m, times q^4; (c) on T_(m+i). QED

Two points. (1) **The large torus needs no history bound.** Its wrapping histories are non-negative mass that
a lower bound may drop. This removes half of (WRAP) as corrected in check 1932. (2) By (e), the two-sided
(WRAP) of the brief holds if and only if L^(4i) h(T_m) + h(T_(m+i)) -> 0. So nothing but h is left, and h is a
statement about the Wilson measure: h(T) = -log(1 - P_T(WR)), where P_T(S) := mu_S/Z(T) is a probability on
labels by (REP) and (POS).

## 4. The history part (WRAP-H): the one open term (step 5, written 08:34Z)

### 4.1 Statement

**(WRAP-H).** There is hbar(m), fixed by (L, M, p, g) before K, with L^(4i) hbar(m) -> 0, such that for every
K >= K_0 the Wilson measure on T_m at the calibrated coupling gives the labels with a wrapping history the
weight P_(T_m)(WR) <= 1 - exp(-hbar(m)).

It is asked on the SMALLER torus only (Corollary W-cub). It is a Peierls statement: a wrapping history needs a
large-field region, or a chain of live regions, that covers at least half of a closed path of length l around
the torus ((n1), (n2)).

Not equivalent to the crux (ARGUED): it is an ultraviolet statement at the fixed small coupling g of the last
scale, of the same kind for every group and dimension that has the account; it says nothing about a gap. It is
therefore a port obligation, like TERM, and (EB-cub*) remains the crux in K-free form. No progress on the crux
is claimed.

### 4.2 The account's stated bounds do not give it — PROVED as a statement about the quotient; ARGUED beyond

From CA-I Theorem 4.33 (read: (h4)(c), (h5), (h6), (i-b)(1), CA-I 157039-157095), in Balaban's normalisation:
- upper, for each label: mu_S <= M_K(S) exp[-E_K[S] + C_maj * sum over n <= K of abs(Gamma_n)], with
  -E_K[S] <= C_Gamma(g_K) abs(Gamma_K) + sum over j of (C_log l_(j-1) + C_loc) abs(Z_j^+);
- the sum over ALL labels of M_K(S) exp(q_K(S)) is at most exp(c_M N_K);
- lower, never-large label: mu_empty >= exp(-E_- N_K) I_K, I_K := integral of chi_K exp(-g_K^(-2) A(U_K)) dV_K.
  (This also supplies (NZ) of 3.3 when I_K > 0.)

So the only quotient these give is, with N_K = V,

  P(WR) <= Z_WR/mu_empty <= exp[(C_Gamma + C_maj + E_-) V] * (sum over S in WR of M_K(S) exp(q_K(S))) / I_K.

The sum over WR is not bounded separately in the account; its natural size is exp(c_M V) times the price of
one wrapping chain, exp(-p_0(g) n) with n of order l/(M R) cubes. The quotient is then
exp[C V - p_0(g) l/(M R)] with C > 0 of order 1 + log g^(-2). It is below 1 only if l^3 < p_0(g)/(C M R):
bounded sides. (CUB-SEED) needs l beyond the correlation length, where l^4 is far above p_0 l. This is E1-E2 of
row 1828 again, now for the one event WR. A constant per cell in an absolute bound cannot give a relative
bound for an event whose price is per unit length.
What is NOT shown: that (WRAP-H) is false, or that no argument from the account's finer statements gives it.
I expect it to be true (GUESSED): at the last scale a large-field cube has a price exp(-p_0(g)) under the full
measure, so P(WR) should be of order V (C exp(-p_0(g)))^(l/(2 M R)).

### 4.3 What a proof needs (ARGUED), and three attacks that stopped

The missing estimate is relative: for a label S with a large-field component Y, compare mu_S with the mass of
the labels that agree with S outside a neighbourhood of Y and are small-field there. Two local statements
would give it:
- (r1) a majorant of the operation T'(Y) that is uniform in the block field outside Y and factorises from the
  exterior integrand, with the factor exp(-p_0 * number of cubes of Y) kept;
- (r2) a conditional lower bound: given any exterior block field allowed by the label, the small-field integral
  over the fields in Y is at least exp(-C abs(Y)) times the exterior integrand, with C abs(cube) < p_0(g).
(h5) is not (r1): its right side carries C_maj abs(Gamma_K), a constant per cell of the small-field region, so
the exterior has been bounded, not factored. (r2) is not in the passages I read; the lower member (i-b)(1) is
for the whole torus. The background U_K(V) is a non-local function of V, so (r2) needs the decay of the
minimiser in its data. Row 1828 E4 records that the outline names the relative large-field expansion open; I
did not re-read those outline lines.

Attacks:
1. **Quotient of the account's bounds.** Fails by 4.2 (per-cell slack against a per-length price).
2. **Chessboard on the bare torus** (the sides 2 L^(m+K) are even). Two obstacles. (i) After R acts, the block
   field on the component is drawn from a reference law (CA-I 907-911: R "integrates the term over the block
   field V_k inside the component, regards the result as independent of V_k there", and multiplies by the
   normalised reference laws; (h8), CA-I 157071-157076). So a label is not a function of the bare field U, and
   later tests read the redrawn field. (ii) A bare-local necessary event, such as a lower bound p on the bare
   action of a block of N_b bare sites, has chessboard norm controlled by Z(theta beta)/Z(beta) per bare site.
   The mean bare action is of order one per bare site, so the event {action of the block >= p} is not rare
   unless p is of order N_b = (L^j M R_j)^4, far above p_0. The large-field event is a statement about the
   block field, not about the sum of bare plaquette actions. Not pursued further.
3. **Keep every label.** Take the kept mass over all labels, wrapping histories included, so that h = 0. Then
   the operations of a wrapping component Y must be functions of the datum. Their primitive factors are local,
   but T'(Y) also holds the normalisations of the reference laws and the terms R' of the polymer logarithm
   (CA-I 58360-58385), which are ratios and logarithms of integrals over the whole component. Deleting a
   wrapping term inside a ratio or a logarithm is not covered by Lemma SUP, and boundary terms whose domain
   contains a wrapping live region carry no decay in the absolute length ((S2) (b)). So this variant trades
   (WRAP-H) for a new bookkeeping statement about wrapping components. I judge (WRAP-H) the cleaner of the two
   (one probability bound) and did not develop the variant.

Not a way out: adding a majorant W_d(T_m) of the wrapping histories to the kept mass of the small torus puts
the same quotient inside (EB-cub*).

### 4.4 Which term breaks a direct proof, named exactly

Not the vacuum number (Theorem WT; also row 1058). Not the wrapping localized terms of the small-field region
(Theorem WT). Not the wrapping histories of the large torus (Corollary W-cub, by positivity). The term is

  **Z_WR(T_m)/Z_NW(T_m): the mass of the labels on the smaller torus whose large-field region, or chain of live
  regions, covers half of a closed path around the torus, relative to the mass of the other labels.**

The account bounds its numerator and its denominator separately, each with a constant per cell.

## 5. Lean (step 6, written 08:36Z)

`ym4d-wrap/WrapSplit.lean` in the lane folder (sha256 prefix 79e6b3ad255cd401), Mathlib only. One compile by the
author on the Mac mini, 08:35Z to 08:36Z by `date -u`, with `lake env lean -R <scratch>/src` inside the built
release folder `~/ym4d-papers/sa-ym4-lean-full` (Lean 4.33.1 per row 1930; I did not re-read the version),
numeric lock held as row1934-gap-wrap-fable and released, memory free 67 percent. Exit code 0, no error or
warning line. `#print axioms` gives [propext, Classical.choice, Quot.sound] for each of:

- `sup_lower`, `sup_upper`: Lemma SUP for a measure nu, functions a, b with abs(b) <= eps almost everywhere, and
  both exponentials integrable.
- `sum_bounds`: the sum over a finite set of labels (Theorem W (a)).
- `split`: Theorem W (b): 0 < m and abs(log(Z_NW + Z_WR) - log m - log(1 + Z_WR/Z_NW)) <= eps.
- `h_nonneg`: h >= 0.
- `cub`, `cubSeed`: Corollary W-cub and "(EB-cub*) with the two one-sided bounds gives the defect <= (q-1)/81";
  Q stands for q^4.

Control: a copy with `0 <= ZWR` weakened to `-1 <= ZWR` in `split` fails to compile (one type-mismatch error
at the use of the hypothesis). Source scan: no `sorry`, `admit`, `native_decide`, `implemented_by` or `axiom`
outside the header comment. Trusted base: the Lean kernel and the compiled Mathlib of the release folder.

What the Lean does NOT cover: (REP), (POS), (LOC), (BD), (BD-B), (GEO), the count in Theorem WT (i), and the
link from `cubSeed` to `CubicSeedAlong` of row 1930. It checks only that, once the account supplies positive
label measures and sup bounds, nothing else is hidden in the comparison. It was not read by another model.

## 6. Summary

### 6.1 Answer

(WRAP) is neither proved in full nor refuted. It is split, and the split is exact.

1. **Stated precisely** (Section 2): class D_H with constants free of K and m; one reached datum d_K for both
   tori, by the account's Theorem 4.38; kept mass m_d(T) = all non-wrapping labels, with their tests and
   operations, each action stripped of its wrapping localized terms, the non-wrapping constants kept.
2. **Term part PROVED** as an implication (Theorem WT): the deleted terms, the wrapping unit values of the vacuum
   number included, cost at most e(l) = 2 C_* exp(2 c_*) l^4 exp(-c_* l/(4M)) in the logarithm, absolutely, on each
   torus. With positivity this is a multiplicative change label by label (Lemma SUP), so no "removed against
   kept" estimate is needed for terms.
3. **Split PROVED** (Theorem W): abs(log Z - log m_d - h) <= eps, h = -log(1 - P(WR)). So (WRAP) holds if and
   only if the wrapping histories have small relative mass.
4. **One-sided use PROVED** (Corollary W-cub): the consumer needs h on the smaller torus only. On the larger
   torus positivity lets a lower bound drop the wrapping histories.
5. **Open: (WRAP-H)**, the bound L^(4i) h(T_m) -> 0. The account's stated bounds do not give it (4.2). It is the
   exact term that blocks a direct proof (4.4). I expect it to hold (GUESSED); it is a Peierls bound that needs
   the relative statements (r1), (r2), which I did not find in the account.

### 6.2 Labels

| Statement | Label |
|---|---|
| Lemma SUP; Theorem W (a)-(e); Corollary W-cub | PROVED; abstract core kernel-checked once (`ym4d-wrap/WrapSplit.lean`) |
| Theorem WT (i)-(iii), E and R terms | PROVED as an implication from (BD), (GEO) (CITED) |
| Theorem WT, boundary terms | PROVED given (BD-B) and (n2); (BD-B)'s count is an input I did not read |
| (REP): Z = sum of label masses with exponent Theta_S | CITED (CA-I 4.20, 4.33 (i-c), 4.36; CA-II 140915-140923); schematic and conditional in the account; the combination of the three conventions is my reading |
| (POS) | CITED; the account's Proposition 4.32, proof outstanding there |
| (LOC), one datum for both tori | CITED (CA-I Theorem 4.38 under (1)-(7), (H_j)); (ADM) open as in check 1932 |
| (NZ) Z_NW > 0 | ARGUED; follows from CA-I 4.33 (i-b)(1) if I_K > 0 |
| (G) versus (G') (Gaussian normalisers) | not decided; CA-I's definition supports (G'); else (DET)/(ID) of rows 986-989 |
| (WRAP-H) | OPEN; expected true: GUESSED |
| "The account's bounds do not give (WRAP-H)" | PROVED for the quotient of 4.2 only; ARGUED otherwise |
| (WRAP-H) is not equivalent to the crux | ARGUED |

No statement here is checked by another model. The Lean compile is the author's, one run.

### 6.3 What moved

- Row 1930's (WRAP) asked for the wrapping terms, the vacuum number E_K and the wrapping large-field labels on
  both tori. Left: wrapping large-field labels on the smaller torus. The vacuum number needs no two-volume
  cancellation.
- Check 1932's requirement "removed mass relative to kept mass" is met for terms by positivity, and is exactly
  (WRAP-H) for histories.
- A new dependency is explicit: everything rests on (POS), which the account marks "Proof outstanding". Without
  positivity of each label term neither Lemma SUP nor the dropping on the large torus holds.
- No band endpoint moved. (EB-cub*) is the crux in K-free form, with the margin reduced by
  q^4 [e(l) + hbar(m)] + e(q l).

### 6.4 Not done, limits

- I did not read the definitions of d_(j,Z), d^theta, X^sharp or the count for boundary terms; (n2) and (BD-B)
  are stated through them.
- I did not read the proof of Theorem 4.38, of Proposition 4.32, or CMP 122a/b.
- (WRAP-H) was not proved; three attacks are in 4.3.
- `library/gap-wrap-read-luna.md` (row 1933) was not on the branch at the pin; when it lands, compare its
  answers (w1)-(w5) with Section 1 here.
- The outline lines that row 1828 cites for "relative large-field expansion named open" were not re-read (the
  local `YM4_sketch_500.tex` has 32,992 lines, so the cited numbers are of another file).

### 6.5 For the lead (ARGUED)

1. Check row for Sections 2-3: mainly (REP) (the way E, E_K[S] and the differenced terms combine to Theta_S) and
   the definition of NW(T) against the account's relative lengths.
2. Next lemma: (WRAP-H) on T_m, through (r1) and (r2). A reading row first: does the account, or CMP 122a/b,
   hold a majorant of T'(Y) that factorises from the exterior, and a conditional lower bound for the
   small-field integral over a region given its exterior?
3. Ladder TERM-cub: "open: WRAP" can become "open: WRAP-H (smaller torus), (POS) = CA-I Proposition 4.32".

### 6.6 Credits

Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text (the account: label sum,
Theorems 4.20, 4.33, 4.38, Proposition 4.32, Lemmas 4.36 and 8.22; the Lean release whose Mathlib build was
used); Balaban (CMP 109, 116, 119, 122a, 122b: the construction the account ports). Row 1058 (Claude Fable 5.2:
Lemma WT, whose sum Theorem WT repeats; Proposition RED). Row 1828 (Claude Opus 5.5: E1-E4, the per-cell
obstacle and the relative statement). Row 1930 (Claude Fable 5.2) and check 1932 (Codex gpt-6-astra: the
corrected form of (WRAP), the common-density remark). Row 839 Lemma Z'' as the prior proof of CP (per check
1932).

### 6.7 Rule 0a grep for the open term (run after the proof, from the lane folder)

`grep -c -i` in `library/open-core.md` and `FINISH.md` for "WRAP-H", "wrapping histor", "relative large-field":
no line in either. "wrapping large-field": FINISH rows 1932 and 1934 only (the brief and its source). "Peierls":
no line in open-core.md; 23 lines in FINISH.md. I read only those that also mention labels or large fields: two,
both Lemma PE of row 842 (a restricted-ensemble expansion with Z_2 labels), a different object. Row 1828 E3-E4 is the nearest statement on
file (a relative, extensive expansion of the large-field label sum) and is credited above. I do not call
(WRAP-H) new: it is the wrapping-event case of that statement, asked on one torus.

RESULT: (WRAP) stated precisely and SPLIT, not closed. PROVED as implications from named statements of the account (label sum, positivity of each label term = CA-I Proposition 4.32 with proof outstanding there, Theorem 4.38 locality, term bounds): the wrapping localized terms and wrapping vacuum values cost at most e(l) = O(l^4 exp(-c l/(4M))) absolutely on each torus (Theorem WT); abs(log Z - log m_d - h) <= eps with h = -log(1 - P(wrapping histories)) (Theorem W); the consumer needs h only on the smaller torus (Corollary W-cub); abstract core kernel-checked once in ym4d-wrap/WrapSplit.lean (axioms propext, Classical.choice, Quot.sound). OPEN: (WRAP-H), the relative mass of wrapping large-field histories on T_m, which the account's per-cell bounds do not give; also inherited (POS), (ADM), (G)/(G'), and the crux (EB-cub*). Unchecked by another model; no band endpoint moved.
