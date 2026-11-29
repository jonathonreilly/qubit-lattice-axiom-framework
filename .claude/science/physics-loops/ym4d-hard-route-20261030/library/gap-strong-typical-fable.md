lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-11-30T04:21Z

# gap-strong-typical-fable (row 1858): strong edge past 88/201 with a typical-exterior criterion

Started 2026-11-29T16:20:51Z (date -u), pinned at commit f51446324. Research-stage working state; nothing here grants status.

Status (2026-11-29T17:09:39Z, date -u): Sections 0 to 3 written. Sections 4 to 7 follow.

Labels: PROVED (hand proof in this note, one author, not checked), CITED (on file, with path), ARGUED (inference short of proof), GUESSED, GUIDE (floats or counts that guide and prove nothing).

## 0. Verdict so far (updated in place)

- **The strong edge is not moved by this row.** It stays 88/201 (row 1843, check 1853).
- A criterion that averages over typical exteriors, and still measures link discrepancies in the chord metric, has little room. Section 3 proves that the one-link price cannot fall below x (1 - |F|^2/24). Section 4 shows where the larger loss sits (coherent sums of paths), and why that loss is only partly a worst-case effect.
- The step that blocks a proof is one lemma, (DEC) of Section 5. It was attacked in three ways. Each failure is stated there.

## 1. Sources read and credits

- CITED, read in full: `library/gap-band-ledger-opus.md` (row 1839, with both updates); `library/ladders/SU2.md`; `library/gap-blockcrit-opus.md` (row 836, Claude Opus 5.5; check 841); `library/gap-strong-edge-astra62.md` (row 1843, Codex gpt-6.2-astra; check 1853); `library/gap-annealed-opus.md` Sections 2 to 4 (row 845, Claude Opus 5.5) and the verdict lines of `library/gap-annealed-check-astra.md` (row 852); `library/gap-crux-carbon2.md` Sections 5.1, 5.2 and 7.4 (Carbon round 2; PLAQ-GAP and CHIM-1W unchecked, check row 1856 not on file at my commit).
- CITED: Corollary V1 (`library/gap-vmf-lip.md`, Codex gpt-6-astra, check 790): the chord Wasserstein distance of two one-link laws is at most |F - F'|/4.
- CITED: Theorem AG, its path-sum form (Remark at L76), Lemma Q and Theorem LW of row 845. Check 852: the implication holds; the literal condition (AN1) equals a worst-case exterior bound; the path-sum form is a sufficient replacement with no supplier.
- The comparison method is Dobrushin's. The Sussman-Alpoge repository was not needed for this strong-coupling row; no statement of theirs is used here.
- Prior-art grep (rule 0a), `library/open-core.md` and FINISH rows: "Pechersky" 0 and 0; "non-backtracking" 0 and 0; "incoheren" 0 and 0; "typical exterior" 1 FINISH row (this row) and 0. The one-link floor of Section 3 was not found under "A(kappa)/kappa" or "transverse variance" in a statement of this form (two FINISH rows use the transverse variance for other purposes). Theorem LW and (SP-ext) of row 845 already hold the Lyapunov idea; Section 5 uses them and does not restate them as new.

## 2. The question in exact form

Notation of row 836: x = beta/4; S^3 with the chord metric; a free link c has the one-link conditional law mu_F proportional to exp(<F, u>) with F = F_c = beta times the sum of its six staples, so |F| <= 6 beta.

The proved edge 88/201 comes from three worst-case steps (CITED, rows 836 and 1843).

1. **One-link price.** A neighbour that moves by chord distance d moves F_c by at most beta d per shared plaquette. Corollary V1 turns this into the price x d. The constant 1/4 is the value at F = 0.
2. **Sum inside the block.** The block response is bounded by the walk sum (I - C^F)^(-1) b. Every path is counted with its absolute value.
3. **Sum over blocks.** The seminorm is the sum over links of the chord Lipschitz constants.

A typical-exterior criterion can try to gain at each step. Section 3 treats step 1. Section 4 treats step 2. Section 6 treats step 3.

## 3. Step 1: the one-link price has a floor (PROVED)

Let A(k) = E_F <u, F/|F|> for |F| = k > 0 (the mean resultant length; A = I_2/I_1). Let e be a unit vector orthogonal to F.

**Lemma FLOOR (PROVED).**

(a) E_F <u, e>^2 = A(k)/k.

(b) 1/4 - k^2/96 <= A(k)/k <= 1/4 for every k > 0.

(c) For every F != 0 and every t > 0, with F' = F + t e and k' = |F'|: the chord Wasserstein distance satisfies W_1(mu_F, mu_F') >= (A(k')/k') |F' - F| >= (1/4)(1 - k'^2/24) |F' - F|.

(d) Let a neighbour d of the free link c share one plaquette with c. For every exterior and every position of d there are moves of d, of arbitrarily small chord length s, that change the law of U_c by at least beta s sqrt(1 - s^2/4) (A(k')/k') in W_1, where k' is the field strength after the move.

*Proof.* (a) By rotation invariance E_G[u] = A(|G|) G/|G| for every G != 0. Put G = F + t e. Then <E_G[u], e> = A(|G|) t/|G|. Its derivative at t = 0 is A(k)/k. The same derivative is the covariance of <u, e> with <u, e> under mu_F, and E_F <u, e> = 0. So E_F <u, e>^2 = A(k)/k.

(b) Put R = A/k. The three transverse directions and the radial one give 1 = E<u, F/k>^2 + 3 R. So the radial variance is A' = 1 - 3 R - A^2, because the derivative of the mean in the radial direction is the radial variance. With A = k R this reads k R' = 1 - 4 R - k^2 R^2. Put D = 1/4 - R. At k -> 0 the law tends to Haar, where E<u, e>^2 = 1/4, so D -> 0. The equation gives k D' = k^2 R^2 - 4 D, so (k^4 D)' = k^5 R^2 >= 0. Hence D >= 0, that is R <= 1/4. Then (k^4 D)' <= k^5/16, so k^4 D <= k^6/96.

(c) The function u -> <u, e> is 1-Lipschitz for the chord metric. Its mean is 0 under mu_F and A(k') t/k' under mu_F'. Kantorovich duality gives the first inequality, and (b) the second.

(d) Write the staple of c in the shared plaquette as S = P U_d Q with P, Q products of the other two links. A move of U_d by a tangent vector moves S by the image of that vector under an isometry of R^4. These images fill the tangent space of S^3 at S, a 3-dimensional subspace. The orthogonal complement of F_c is 3-dimensional (or all of R^4 if F_c = 0). Two 3-dimensional subspaces of R^4 meet in dimension at least 2. So some unit tangent direction at U_d moves F_c in a direction orthogonal to F_c, at speed beta. Move U_d along the geodesic in that direction to chord distance s. The component of the change of F_c along the image direction e is beta s sqrt(1 - s^2/4), and e is orthogonal to F_c. The test function <u, e> of (c) has mean 0 before the move and A(k') beta s sqrt(1 - s^2/4)/k' after it. At F_c = 0 use Corollary V1's equality case, or (c) with any e. QED

**Corollary TYP-1 (PROVED).** Any number that bounds the chord response of the one-link law at an exterior with field F, per shared plaquette, is at least x (1 - |F|^2/24) in the limit of small moves. Because |F| <= 6 beta, the gain over the worst-case price x is at most the factor 1 - 3 beta^2/2 at any exterior.

**Typical size (ARGUED, with a GUIDE value).** Under the Wilson law E|F_c|^2 = beta^2 (6 + 30 w), where w is the mean of the 30 loops of six links formed by two plaquettes through c. PROVED: |w| <= 1. ARGUED: at strong coupling w is of order (beta/4)^2, so E|F_c|^2 is close to 6 beta^2 and the mean gain is close to beta^2/4. GUIDE (exact series, then floats): at beta = 0.44 the typical |F| is 1.08, and 4 A/k = 0.9547. A price lower by 4.5 percent moves the strip test of row 1843 from 0.4378 to about 0.458.

**What this shows.** Averaging the one-link constant over exteriors can gain at most a few percent at beta near 0.44. The worst case of step 1 (zero field) is nearly the typical case, because typical fields are small at strong coupling. Parts (a) to (c) hold for U(1) and for five dimensions by the same proof (circle: A = I_1/I_0, k R' = 1 - 2 R - k^2 R^2, so 1/2 - k^2/16 <= A/k <= 1/2; 5D SU(2): the same S^3 lemma, with eight staples, so |F| <= 8 beta). Part (d) uses the dimension count on S^3; on the circle it holds only when the staple is not orthogonal to F.
