# Cross-provider check of row 2148 (library/gap-ent-astra62.md), FINISH row 2149

Checker: Claude Opus 5.5 (subagent of the lead), not the row's author or provider.
Object: `library/gap-ent-astra62.md` (row 2148, Codex gpt-6.2-astra), read in
full (427 lines), against `library/gap-vd-fable-2147.md` (row 2147), read in full.
Scripts: `ym4d-ent-check/` (written for this check; the row's `ym4d-ent/`
scripts were not run and no code was taken from them; I read the row's
`checks.out` only to compare final numbers). All decisive arithmetic: exact
integers and `fractions.Fraction`, run with `python3 -I`.
Labels: PROVED, CITED, ARGUED.

## (1) Definitions. HOLDS

PROVED (by reading). Row 2147, Proposition B: X is a site set whose induced
plaquette complex (all plaquettes with four corners in X) is one closed
connected surface of sphere type, every surface edge in exactly two faces,
|X| = A + 2; s_k = number of translation classes with |X| = k; (ENT) asks
limsup s_k^(1/k) < 4.1633 (= rho/r_1 with r_1(1) = 0.2402).

Row 2148 (falsifier criteria, lines 58-64; exploration, lines 174-186) counts
X in Z^4 with: every site on a face, every surface edge in two faces, each
vertex link one cycle, face-connected, Euler characteristic 2. This is the
2-sphere condition of Proposition B. Two remarks, neither harmful:

- If Proposition B's "every link in exactly two faces" is read as "every
  lattice edge joining two sites of X" (no chords), its class is a subset of
  row 2148's class. An upper bound on the larger class is still an upper bound.
- Lines 180-186: two faces per edge makes every vertex link 2-regular, so a
  disjoint union of cycles; splitting at a vertex with r link cycles raises
  chi by r - 1 and keeps face-connectivity, and a face-connected closed
  pseudo-surface has chi = b0 - b1 + b2 <= 2 over GF(2). So chi = 2 forces
  one cycle per link. Checked; correct.

Rooting: rooted objects = (translation class, site), translated so the site is
0. Each class gives exactly k rooted objects, so the rooted count is k s_k.
On a torus, the count of spheres through a fixed site is the rooted count
directly. Matches what Proposition B and the consumer need.

## (2) Exploration encoding. HOLDS

PROVED (by reading, each step re-derived). State = known sites S (always
closed: every square on S is known), known faces, processed vertices with
declared full links. A block processes the lexicographically least unprocessed
vertex v joined by a surface edge to a processed vertex; the choice is a cycle
C in the 24-edge ray graph containing the known link K at v. Coverage: for a
target X, the choice equal to X's link at v keeps all known faces inside the
induced complex of X (closure squares have four corners in X), is never
discarded, and so the target has a history. Determinism: the next vertex, the
eligibility test, the "extra forced face" test and the choice of w and r are
all functions of the state. Injectivity: the terminal face set is all of X's
faces, so it determines X. Termination: every surface edge at a processed
vertex is known (complete link), so while some vertex is unprocessed the
connected 1-skeleton gives a frontier vertex; at the end every face has a
processed corner and is known. Each block processes >= 1 new vertex, so a
k-site target ends within k blocks; terminal weight x^A with 2E = 4A and
k - E + A = 2, A = k - 2. Every non-root v has a processed neighbour u whose
complete link gives the two faces on uv, hence a two-edge path p, b = u - v, q
in K. Correct.

## (3) Vertex-link table. HOLDS

PROVED (exact enumeration, `ym4d-ent-check/links.py`, output `links.out`).
I did not check the ten table rows one by one; I checked the two
consequences the proof uses, over EVERY possible known link, which
supersedes the row-by-row classification:

- The ray graph (8 rays, perpendicular pairs, 24 edges) has simple cycles of
  lengths 3..8 in numbers 32, 102, 288, 640, 960, 744 (total 2766). Matches.
- Every K that has a completion is a proper edge subset of a cycle. There are
  49 544 such K. For each, S(K) = sum over cycles C containing K of
  x^(|E(C)| - |E(K)|), x = 2/7, exactly.
- Single two-edge path, perpendicular ends: n_j = 1, 3, 11, 31, 56, 50;
  S = 132658/117649. Opposite ends: n_j = 0, 5, 16, 36, 56, 48;
  S = 135764/117649. Both equal to the note's first two rows exactly.
- Every other K with a component of >= 2 edges: max S(K) = 14578/16807
  (0.8674) < 1. No other K exceeds 1. The note's claim "only a single known
  two-edge path can exceed the one-vertex budget" holds.
- Forbidden ray: over all such K and every ray f outside the completion,
  max S_f(K) = 13326/16807 (0.79288) <= 4/5, attained at a two-edge path.
  Matches the note's 93282/117649.
- I also checked the note's hand formula for opposite ends,
  P(5,t) - 4(t-1)P(3,t-2) + 4(t-2)(t-3)P(1,t-4), at t = 1..5: 5, 16, 36, 56, 48.

## (4) Where inducedness saves a factor. HOLDS

PROVED (by reading; the combinatorial parts by `links.py`).
- Eligibility. For K = p, b, q a four-ray completion has one new ray r
  perpendicular to p and q; its opposite is in C only if r = -b. Ineligible
  choices: the triangle (perpendicular ends only, j = 1) and the -b square
  (j = 2). So L = x + x^2 and L = x^2. Correct.
- Existence of h. `links.py` checks, for every eligible C and every new ray r
  with cycle neighbours a, d, that some h in C \ {r, a, d} with h perp r exists.
  No failure.
- h is forbidden at w = v + r: v, w, v + h are sites, so w + h in X would make
  the square (r, h) at v induced, giving r a third link neighbour in the
  declared cycle C. A choice at w using h reveals w + h and the closure adds
  that square, so the discard rule removes it. Correct.
- K_w incomplete. Fresh w: the only faces on w revealed are (r, a), (r, d)
  (no extra forced faces in this branch; no square at v has w as diagonal).
  Non-fresh: the new square (r, a) had three known corners, so by closedness
  of the old set its diagonal w + a was unknown; the only revealed face on
  the edge (w, w + a) is (r, a); ray a has degree one in K_w. Correct.
  K_w contains the path a, -r, d, so the forbidden-ray bound applies.
- Block sum <= (4/5) M + (1/5) L. Bounds 573850/588245 and 552660/588245 are
  correct arithmetic. Choice by choice (`links.py`) the exact block bounds
  are 114770/117649 (perpendicular) and 110532/117649 (opposite), the
  numbers in the note's verification section.

## (5) Terminal histories and k s_k <= 3 (7/2)^(k-2). HOLDS

PROVED. Root: K empty; sum over all 2766 cycles of x^d = 14439776/5764801
(2.5048) < 3 (`links.py`). Every later block has child-weight sum <= 1
(by (3), (4)). By induction on depth, the total weight of terminal leaves is
<= 3. Each rooted k-site sphere is one leaf of weight x^(k-2). Hence
k s_k x^(k-2) <= 3, i.e. k s_k <= 3 (7/2)^(k-2), and
limsup s_k^(1/k) <= 7/2 < 4.1633. (In fact sum_k k s_k (2/7)^(k-2) <= 3.)
The torus statement (periods >= 26) uses only local incidences within
distance 2 of a vertex; correct.

## (6) Independent recount of s_k

PROVED (exact enumeration, `ym4d-ent-check/spheres.py`). Method differs from
the row's (which enumerated subsets of the unit four-cube and (7,6,7) layer
choices): face-by-face growth from a fixed root face, with closure under
induced squares and pruning only by "edge in >= 3 squares" and "link with a
cycle plus another component"; completeness argued in the script header;
then the 384 hyperoctahedral images, translation-normalised.

Results (`spheres20.out`, `spheres24.out`; the rank-24 run took 9 min,
6 380 637 search nodes, 212 spheres through the root face):

| k | s_k (this check) | row 2148 | k s_k | 3 (7/2)^(k-2) |
|---:|---:|---:|---:|---:|
| 8 | 4 | 4 | 32 | 5514.8 |
| 14 | 8 | 8 | 112 | about 1.0e7 |
| 20 | 64 | 64 | 1280 | about 1.9e10 |
| all other k <= 20 | 0 | 0 | 0 | |
| 21, 22, 23, 24 | 0 | (not stated) | 0 | |

Through k = 24 the only nonzero values are s_8 = 4, s_14 = 8, s_20 = 64,
exactly the note's numbers, and k = 21..24 are new zeros. The bound holds
with a huge margin at every computed k. Small-k counts cannot test the
asymptotic rate; the proof in (2)-(5) carries that.

## (7) Sphere-rate consequence. HOLDS (given the CITED sphere formula)

PROVED. Termwise in the Bessel series, I_{j+1}/I_j has term ratio
(beta/2)/(j + l + 1) <= 1/4 for j >= 1, 0 < beta <= 1, so r_n <= 4^(-n).
For A >= 1, (n+1)^2 r_n^A <= (n+1)^2 4^(-A) 4^(1-n), so with log(1+t) <= t,
D(X) <= c 4^(-A), c = sum_{n>=1} (n+1)^2 4^(1-n) = 212/27 (exact). With (5),
the sum over k-site spheres through a site is <= 3c (7/8)^(k-2)
= (212/9)(7/8)^(k-2). Moments: M_2 = 1/4, M_10 = 21/512 recomputed from
M_{2j}/M_{2j-2} = (2j-1)/(2j+2). CITED, not re-derived: D(X) =
log(1 + sum (n+1)^2 r_n^A) (rows 2140/2147).

## Lattice-level test of the block inequality (ARGUED, diagnostic)

`ym4d-ent-check/explore_sim.py` (output `explore_sim.out`) runs the row's
exploration on actual Z^4 states, 25 random descents of up to 10 blocks
(250 blocks, 5836 two-vertex sub-branches). At each block it lists all
choices, applies closure and the row's discard rule only, and checks the
claims directly rather than assuming them: root sum <= 3, block sum <= 1,
K_w incomplete with a two-edge path, every choice at w that uses a
forbidden ray h is actually discarded, and w-sum <= 4/5. Zero failures.
Root sum 14439776/5764801; max later block sum 4801922/5764801 (0.833);
max w-sum 13326/16807. This is my implementation of the row's method, so it
is a check of the geometric steps on real states, not an independent
derivation; it is random, not exhaustive.

## Scope remarks (not defects of row 2148)

- (ENT) as posed in Proposition B covers sphere supports only. Closed induced
  surfaces of other genus also have one-signed D(X). The same exploration
  bounds them by weight x^A (A = k - chi), and D decays as 4^(-A), so the
  method appears to cover them too, but only for surfaces whose vertex links
  are single cycles. ARGUED here, not checked.
- (THICK) is untouched, as the note says.
- The note's hand arguments for s_14 and s_20 (lines 82-135) and the cube
  chain counts were not checked line by line; the s_k numbers are confirmed by
  (6). The Lean file was not replayed.

## Verdict

(1) HOLDS. (2) HOLDS. (3) HOLDS. (4) HOLDS. (5) HOLDS. (6) HOLDS (s_8, s_14,
s_20 = 4, 8, 64 confirmed; s_k = 0 for all other k <= 24). (7) HOLDS, given
the CITED sphere formula, with c = 212/27. No FAILS was found, so no local
correction is needed. Not done: the Lean file was not replayed; the hand
arguments of lines 82-135 and the cube-chain counts were not checked line by
line.

RESULT: HOLDS. (ENT) is PROVED as stated: k s_k <= 3 (7/2)^(k-2) for all k (growth <= 7/2 < 4.1633), checked by reading every step and by exact enumeration of all 49 544 completable vertex links (max non-path weight 14578/16807, max forbidden-ray weight 13326/16807, block bounds 114770/117649 and 110532/117649, root 14439776/5764801 < 3); an independent face-growth census gives s_8 = 4, s_14 = 8, s_20 = 64 and s_k = 0 otherwise through k = 24; the sphere subtotal at beta <= 1 is <= (212/9)(7/8)^(k-2) per site, with the sphere formula CITED from rows 2140/2147.
