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
