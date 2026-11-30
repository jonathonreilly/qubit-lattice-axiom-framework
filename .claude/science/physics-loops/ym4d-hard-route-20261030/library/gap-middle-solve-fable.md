lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-11-30T18:50Z

# gap-middle-solve-fable (queue row 1927)

Research-stage working state. No status is granted. Pinned commit 7ba4a4029, branch `claude/ym4d-hard-route`. Started 2026-11-30T06:50Z (from `date -u`).

Item: solve the middle of the band. Target: the purity bound (PUR-io) of `library/gap-purity-crux-card.md` along the calibrated couplings, from the effective-action strong endpoint 0.44 up to the weak release, as the Lean consumer `lean/gapchain` needs it (check 1909).

Labels used below: PROVED, CITED, ARGUED, GUESSED. Nothing recalled or numerical is load-bearing (owner rule, `library/ladders/README.md`).

## 0. Plan (written first; updated in place)

1. Read the row's named sources: the crux card, `library/gap-band-ledger-opus.md`, `library/ladders/SU2.md`, `library/ladders/README.md`, `library/gap-middle-fable.md` (TWIN), row 1924's file and check 1925.
2. State the target exactly and the constraints any proof must meet (TWIN, K7, finite-probe matching).
3. Choose one attack. Write each step here before the next.
4. Summary and RESULT line.

(Sections are appended as each step ends.)

## 1. Reading done and the target in exact form (2026-11-30, first hour)

Read to the end: `GOAL.md`; FINISH head, rules and row 1927; `library/gap-purity-crux-card.md`; `library/gap-band-ledger-opus.md` with all updates; `library/ladders/SU2.md`; `library/ladders/README.md`; `library/gap-middle-fable.md` (Theorem TWIN); `library/gap-middle-arch-fable.md` sections 6 to 8 (row 1924); rows 1920 to 1928 of FINISH; `library/gap-mid-max.md` L100-L215 (Theorem TR, (DEF_K), Theorem CRIT, (NOCRIT)); `library/gap-sepinput-max.md` L60-L209 (the table of weight properties B1 to B10); `library/gap-irx-dobrushin-astra62.md` L1-L75 (the exit ball).

**The target (CITED, crux card section 1).** (PUR-io): for one admissible L, the calibrated M and g_0 and one l with 1024 | l, purity >= 457/625 at infinitely many cutoffs k, on the cube of side l L^k at coupling betaAt(k), at time side/512.

**What it needs in bare-coupling words (ARGUED; the pieces are CITED).** The side l is free and fixed before k. So the target follows from: the Wilson seed box at beta_K has side at most C L^K for one constant C and infinitely many K. With betaAt/(K log L) -> 11/(3 pi^2) (ledger row W2) this is an upper bound for the correlation length at the asymptotic-scaling rate, up to a constant factor. (R3) of row 1924 (CITED, check 1925 HOLDS for the stated consumer) is this statement. Two consequences:

- A seed at each fixed coupling with no control of its size is not enough. Theorem TR with a rate K that is not sharp is not enough.
- The middle has two parts of different kind. Part N (non-perturbative): effective coupling of order one; about six doublings. Part W (weak): effective coupling from the release floor 2^2800 down to order one; about 2^2802 doublings, where every step needs explicit constants and a carried large-field clause (Corollary LF of row 1924).

**Constraints that are PROVED on file and bind every proof (CITED).** Theorem TWIN (row 1915, check 1917); finite-probe matching (row 1921, check 1923); FB, FB-1, CLOSURE, DEPTH, LF (row 1924, check 1925). Guides only: U(1), 5D, K7.

**Rows that work the neighbouring statements now (rule 0a).** Row 1928 (Astra) works (VIR-band), the Wilson input of Theorem TR (route K2). I do not attack (VIR-band) here.

## 2. Repo search before choosing an attack

I counted the library files that name each of these method words (grep -l, case-insensitive; a count says the word is on file, not what was proved):

Gaussian domination 49; infrared bound 41; disagreement percolation 19; Harnack 23; femto 8; toron 104; small-volume expansion 75; positive plaquette 40; random cluster 24; tensor RG 4; Renyi 51; C-periodic 3; Lee-Yang 30; Fisher zero 10; Tomboulis-Yaffe 44; vortex free energy 42; Durhuus 68; heat bath 137; stochastic localization 10; Polchinski 44; spectral independence 12; Glauber 19; step scaling 48; "no fixed point" 12.

Read in full for the weight-property ideas: `library/gap-sepinput-max.md` L60-L209. It holds, each with its verdict "no consumer": linearity of the action in each link as a vector of R^4 (F-LIN), the von Mises-Fisher link law (B1), log-concavity in x (B3), total positivity of the Bessel sequence (B4), the bilinear slab rotor (B5), the heat-kernel mixture (B8), the Turan inequality (B9), Gaussian domination in the time direction (B10, collapses to one plaquette), and Remark MIX (K7 is a Gaussian mixture of Wilson laws with independent plaquette couplings, so the separating content is the equality of the couplings).

**Ideas I derived in this session before searching, and where each already is (so none is new):**

| Idea (derived here) | On file |
|---|---|
| The purity is Z(2u)/Z(u)^2, the weight of a replica-swap twist in the doubled theory; the swap is inner in Sp(2) | row 1529 (HT), `mech-attack-1529` |
| Target = thermal pressure p/T^4 below about 1e-9 at aspect 512, i.e. temperature about T_c/4.6 | ledger section 1; row 1832 |
| Seed = integrated finite-size shift of the mean plaquette along [0, beta] | Theorem D (f), `gap-sepinput-max.md` L121-L122 |
| In the continuum the purity of the box is a function of one variable, so the middle is "the step-scaling function of the purity has no fixed point" | 48 files; `gap-brainstorm-max.md` L284, L409; `gap-band-tool-fable.md` L31 |
| Log-concavity of the weight in x separates Wilson from TWIN, K7 and the matched weights of row 1921 | B3, `gap-sepinput-max.md` L76-L82, L170: no theorem uses it |
| Gaussian domination in the time direction as a Wilson-only identity | B10: bounds the charged one-link state only |
| Continuity method in the coupling: the set of seeded couplings is open; closedness is the content | Theorem CRIT and (NOCRIT), `gap-mid-max.md` L186-L205; (M5) of row 737 |
| A certificate from the two tori n^4 and (2n)^4 (the bulk polymers cancel in 16 F(n^4) - F((2n)^4)) | Theorem D (b); surface expansion F3 with ceiling near 0.8 |

So an eighth pass of the same kind returns the same shapes. I stop it here. Section 3 states what I do with the row instead.
