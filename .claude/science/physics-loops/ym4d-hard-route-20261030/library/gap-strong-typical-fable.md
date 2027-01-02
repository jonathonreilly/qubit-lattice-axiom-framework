lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-11-30T04:21Z

# gap-strong-typical-fable (row 1858): strong edge past 88/201 with a typical-exterior criterion

Started 2026-11-29T16:20:51Z (date -u), pinned at commit f51446324. Research-stage working state; nothing here grants status.

Status (2026-11-29T17:14:14Z, date -u): all sections written (0 to 8). Finished.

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

**What this shows.** Averaging the one-link constant over exteriors can gain at most a few percent at beta near 0.44. The worst case of step 1 (zero field) is nearly the typical case, because typical fields are small at strong coupling. Parts (a) to (c) hold for U(1) and for five dimensions by the same proof (circle: A = I_1/I_0, k R' = 1 - 2 R - k^2 R^2, so 1/2 - k^2/16 <= A/k <= 1/2; 5D SU(2): the same S^3 lemma, with eight staples, so |F| <= 8 beta). Part (d) uses the dimension count on S^3; on the circle the transverse component of the move carries the extra factor |<S, F/|F|>|, with S the staple.

## 4. Step 2: the sum inside the block

### 4.1 What the walk sum counts (star block)

CITED (row 836, Theorem ST, Step 2): for the star at v with the event j in the corner plaquette p_ab and the link l_a fixed, the response is bounded by x S(x), with S(x) = sum_m s_m x^m = (1 + x)/(1 - 4x - 6x^2) and s = 1, 5, 26, 134, 692, ... . The number s_m counts the walks of length m from b in the graph Gamma_7 of the seven free links.

The couplings between two free links l_e, l_e' of the star are <U_e T_ee', U_e'>. Each T_ee' is a product of two far links (Lemma STAR (iv)). So inside a star all rotations between free links are exterior data.

**Count (PROVED; exact enumeration, replayed by a script with integers).** The 26 walks of length 2 from b end as follows: 5 return to b; 5 end at -b; 3 end at each of the four other octahedron links; 4 end at -a. (5 + 5 + 12 + 4 = 26.)

**ARGUED (leading orders; not a proof).**

- The first two terms, 1 + 5x, are tree terms: each endpoint is reached by one path. Their sum over endpoints does not depend on the rotations. So they are the same at a typical exterior and at the worst one.
- From order x^2 on, several paths reach one endpoint. At the aligned exterior (all T equal to 1) their contributions add. At an exterior with independent Haar rotations they add as vectors with independent rotations, and the root-mean-square size of N such terms is sqrt(N). The returns to b do not amplify for unit spins (the marginal of a link is Haar when its partner is integrated).
- With these two rules the order-2 coefficient drops from 26 to sqrt 5 + 4 sqrt 3 + 2 = 11.16 (GUIDE).

**GUIDE (floats; decides nothing).** With S_typ(x) = 1 + 5x + 11.16 x^2 in place of S(x), the star coefficient 6 x S reaches 1 near beta = 0.41 in place of 0.36092. At beta = 0.4378 it is 1.10 (worst case 1.49). So for stars a typical-exterior chord criterion would not reach the present edge 88/201.

**Reading of the row 832 guide (CITED, `library/gap-blockcrit-opus.md` L274).** On the 2^4 link block at a typical Wilson exterior the row sum in non-invariant link coordinates is 1.24 at beta = 0.5. It is above 1. The gauge-invariant single-plaquette response is 0.21 there. So the factor of ten between "typical" and "worst" in that guide is the factor between an invariant observable and link coordinates. It is not a factor between typical and worst exteriors in the chord metric.

**Strip block (GUESSED).** The strip of row 1843 is one-dimensional, with a section of eleven links. Many walks of one length reach one endpoint, so incoherent sums could gain more there than in a star. A rough count (tree terms kept, coherent multiplicities replaced by square roots) puts a typical-exterior strip test near beta = 0.5 to 0.55. No proof and no computation supports this number.

### 4.2 Lemma PERSIST: a fresh star does not randomize the next star (PROVED)

Setting: the stationary star chain of row 845, Section 2.2. A label path jumps into a link c_1 = (v, v + c) of the star at v when that star is resampled. Its next jump goes from c_1 into a star v' that has c_1 as a far link. By Lemma STAR (iii) of row 836, v' = v - d or v' = v + c - d with d perpendicular to c.

**Lemma PERSIST (PROVED).** In both cases the fixed link of Theorem ST, Step 1, for the event c_1 in the star at v' is the link l_d of v'. The 18 rotations T_ee' between the free links of v' (e, e' different from d, e perpendicular to e') are products of far links of v' none of which is a link at v. The links at v enter the star law at v' only as follows. Case v' = v - d: through the event c_1, and through the six far links (v, v + c'') with c'' perpendicular to d, which lie in the six corner plaquettes at the fixed link l_d = (v', v). Case v' = v + c - d: through the event c_1 and its partner far link (v - d, v) in the same corner plaquette.

*Proof.* A far link of v' has the form (v' + e, v' + e + e') with e, e' perpendicular unit vectors; its endpoints are v' + e and v' + e + e'. Case v' = v - d. The event c_1 = (v' + d, v' + d + c) lies in p_dc and touches v' + d, so the fixed link is l_d. The vertex v = v' + d is an endpoint of a far link in p_ee' only if e = d or e' = d (e + e' = d is impossible). So no rotation T_ee' with e, e' different from d contains a link at v. The far links at v are the (v' + d, v' + d + c''), c'' perpendicular to d, six links, each in p_dc''. Case v' = v + c - d. Then v' + d = v + c and v = v' + d - c. The event c_1 = (v' + d - c, v' + d) is a far link of p_(d,-c) and touches v' + d, so the fixed link is again l_d. The vertex v is the corner of p_(d,-c) opposite to v'. A far link touches v only if {e, e'} = {d, -c}. These are c_1 and (v' - c, v) = (v - d, v). QED

**Consequence (PROVED from the lemma and Lemma Q of row 845).** Given the past of the chain, the mean weight of the second jump is r(y') = gamma_v'(R | y'), a function of the exterior y' of v'. The fresh links of the star at v enter r(y') only through field terms at links next to the fixed link, and through one corner plaquette. The 18 rotations that decide whether the paths inside v' add coherently are older data: links of the stars at v' + e and v' + e + e'. So the freshness of one block gives no averaging of the coherence of the next one. This is the space-time persistence that check 852 named, in exact form for stars.

## 5. The blocking lemma and the attacks on it

**(DEC), the one missing statement.** For one block family (the strip of row 1843 is the candidate; stars cannot reach 88/201 by Section 4.1) and one rational beta_1 > 88/201: numbers k^a_jc >= 0 that satisfy (BC-gen) with a margin, and the path-sum bound of row 845, L76, along the stationary block chain: for every label path, E[prod_s omega_s] <= prod_s (M/|A|)(e_(s-1), e_s). By Theorem AG (a) to (d) of row 845 (CITED; check 852: the implication holds from the path-sum form) this gives the block gap, the Langevin gap and exponential clustering at beta_1, uniformly in the torus.

The numbers k must lie below the worst-case walk sums, or nothing is gained. Four attacks, each with the exact place where it stops.

1. **Quenched bound (Lemma Q of row 845).** Take k = sup over exteriors of the block-averaged response. PROVED there to imply the path-sum bound. It is the worst case, so it returns the criterion of rows 836 and 1843 and the edge 88/201 (check 1853 (c): the strip test fails at 0.43785 for every choice).

2. **Averaging over the fresh block.** After a jump into block a, the block is a fresh sample. Lemma PERSIST shows that for stars this sample does not enter the rotations of the next block. For a general block one can bound a conditional mean by a density ratio. PROVED (trivial): the one-link conditional density with respect to Haar lies in [e^(-12 beta), e^(12 beta)]; at beta = 88/201 the upper factor is above 190. The whole gain of step 2 is a factor below S(22/201) = 2.3 for stars. So a density-ratio bound loses more than the gain. A bound on low moments of fresh links is better: for any conditioning, E<U, a>^2 <= 1 - 3 A(k)/k at field strength k (Lemma FLOOR (a)), which is 0.41 at k = 6 beta = 2.63 against the Haar value 0.25 (GUIDE floats). To use it, the block response must first be bounded by a second moment of a vector sum over paths. That needs a vector-valued form of Lemma GF, with rotation matrices in place of chord distances. It is not on file and was not built here.

3. **Hoelder (Lemma H of row 845).** For paths with m jumps the bound holds with the L^m(mu) norms of the response. These norms rise to the supremum as m grows, and Theorem AG (a) needs every m. A bound for one fixed m cannot be iterated, because its left side is an L^1(mu) norm of a gradient and its right side a supremum norm.

4. **Local weights (Theorem LW of row 845).** A weight W_c(U) that is large where the block around c is coherent turns (DEC) into a pointwise drift condition. It needs two inputs that are not on file: a pointwise bound of a transport field by the exterior rotations (the same vector-valued form as in attack 2), and a bound on the probability that one update creates a coherent exterior, uniform in the configuration. By Lemma PERSIST the 18 rotations of a star are products of 36 far links, which belong to other stars and are resampled at other times. The uniform bound must then come from moments of fresh links, as in attack 2. I stopped here: the vector-valued response bound is the first missing piece of both attack 2 and attack 4.

**Why no L^2 form avoids (DEC) (ARGUED; CITED for the annealed case).** A gap is a bound for all functions. A function can concentrate on a set of bad exteriors of small probability. So every operator-norm form of a typical-exterior condition (pair angles, Schur bounds on mixed Hessians, quasi-factorization) is a supremum over exteriors again. Check 852 proved this for (AN1). A typical-exterior criterion must therefore use the motion of the environment in time, which is (DEC), or restrict the class of observables, which gives clustering of named observables but no gap.

## 6. Step 3: the seminorm. Where the large factor is (PROVED lemma, then a reading)

The Wilson transfer operator on gauge-invariant functions of the spatial links is T = e^(A/2) K e^(A/2). Here A is the spatial plaquette action and K is one temporal step: convolution on every spatial link with the one-bond kernel, after one Haar average over the gauge group of the slice (CITED: `lean/gapchain/GapChain/Transfer.lean` L548-L563, `transferKernel_apply`; `library/gap-transfer.md` Remark 2.6: the one-bond convolution multiplies the matrix coefficients of the spin-l representation by c_l = (2 e^(-beta)/beta) I_(2l+1)(beta), from Sussman-Alpoge GL3, Ethan Sussman and Levent Alpoge with Claude and Codex as authors of their text).

Put a_l = c_l/c_0 = I_(2l+1)(beta)/I_1(beta) and u = a_(1/2) = I_2(beta)/I_1(beta).

**Lemma U4 (PROVED).** Let 0 < beta < 4 and let the spatial torus have all periods at least 4. On the gauge-invariant functions orthogonal to the constants in L^2(Haar), the normalized step K/c_0^(number of links) has norm exactly u^4. So on gauge-invariant functions, with P_1 the projection on the constants, P_1 <= K/c_0^(...) <= P_1 + u^4 (1 - P_1).

*Proof.* By Peter-Weyl, L^2 of the links is the sum over spin assignments l: links -> {0, 1/2, 1, ...} of the tensor products of the matrix-coefficient spaces, and K acts on the summand of l as the product of the a_(l_e). For 0 < beta < 4 the series I_n(beta) = sum_k (beta/2)^(2k+n)/(k! (k+n)!) decreases termwise in n >= 1, because the ratio of the terms is (beta/2)/(k + n + 1) < 1. So 0 < a_l <= u < 1 for l >= 1/2. The gauge group at a vertex acts on the summand of l through the tensor product of the representations on the incident links. If exactly one incident link has l_e != 0, that tensor product is one nontrivial irreducible representation and has no invariant vector. So an invariant function has no component on such l. In every other l != 0 the links with l_e != 0 form a graph with all degrees at least 2. It contains a cycle. With all periods at least 4 the lattice has no cycle shorter than 4. So at least four links carry l_e >= 1/2 and the eigenvalue is at most u^4. The character of a spatial plaquette is invariant, orthogonal to the constants, and has eigenvalue u^4. QED

**Reading (ARGUED).** One time step couples gauge-invariant functions with strength u^4, about (beta/4)^4: 1.4e-4 at beta = 88/201 (GUIDE float). The chord criterion measures link discrepancies, and one time step couples those with the price x = beta/4. The proved decay rate at 88/201 is 1/150 per lattice unit (row 1843), against -4 log u, about 8.9, for the free step. This factor is not a worst-case effect and is not recovered by typical exteriors. It is the choice of seminorm: sums of link Lipschitz constants (rows 836, 845, 1843 all use them) see gauge-variant discrepancies. The row 832 guide shows the same: 0.21 for an invariant observable against 1.24 for link coordinates at beta = 0.5.

Lemma U4 alone gives no volume-uniform gap: the factors e^(A/2) are not uniformly bounded, and an upper bound on T does not bound the ratio of its eigenvalues. It is a strong-coupling fact. For U(1) the same proof gives (I_1/I_0)^4. For 5D SU(2) it gives the same u^4 on four-dimensional slices.

## 7. Where the method must stop, and the twins

1. **Chord criteria with typical exteriors.** PROVED: the one-link price is at least x (1 - |F|^2/24) at every exterior (Lemma FLOOR), so step 1 gains at most a few percent near beta = 0.44. PROVED: for stars the freshness of one block does not randomize the rotations of the next (Lemma PERSIST). GUIDE: the tree terms 1 + 5x of the star response are the same at typical and worst exteriors; a typical-exterior star criterion would stop near 0.41, below the present edge. GUESSED: a typical-exterior strip criterion could reach about 0.5 to 0.55. CITED GUIDE: typical link-coordinate row sums are already above 1 at beta = 0.5 on the 2^4 block (row 832). So this class of criteria is expected to stop near beta = 0.5, far below the GUIDE core of the band (to about 2.5).
2. **Why.** A link seminorm follows gauge-variant discrepancies. They spread at the tree rate x per step whatever the exterior. Typical exteriors remove only the coherent multi-path part.
3. **What (DEC) would give if proved.** Clustering and the Langevin gap (Theorem AG of row 845). Not the seed of row 1832: row 845 states that the seed comparison does not follow from (AN), because the folded law is not dominated by the short-torus law (CITED, `library/gap-annealed-opus.md` L124).
4. **Twins.** Every statement of this note is a strong-coupling statement. Lemma FLOOR (a) to (c) holds for U(1) with 1/2 - k^2/16 <= A/k <= 1/2 and for 5D SU(2) unchanged. Lemma PERSIST uses only perpendicular unit vectors; it holds in five dimensions with 32 internal rotations and 8 corner plaquettes at the fixed link, and for U(1) with phases in place of rotations. Lemma U4 holds for U(1) and 5D as stated in Section 6. Nothing here reads the group or the dimension beyond these constants. It is a supporting input, not evidence for the gap at order-one coupling.

## 8. Ladder update

- **Strong edge: unchanged, 88/201 = 0.43781** (row 1843, check 1853). This row proved no clustering, gap or seed statement above it.
- **PROVED here (author only, not checked):** Lemma FLOOR and Corollary TYP-1 (the one-link chord price is at least x (1 - |F|^2/24) at every exterior; A(k)/k in [1/4 - k^2/96, 1/4]); the count of the 26 two-step walks of the star by endpoint; Lemma PERSIST; Lemma U4.
- **ARGUED / GUIDE / GUESSED:** typical star series 1 + 5x + 11.16 x^2 and its crossing near 0.41 (GUIDE); typical strip crossing 0.5 to 0.55 (GUESSED); the reading that the gap between 0.21 and 1.24 in row 832 is invariant against link coordinates (ARGUED).
- **OPEN, one lemma:** (DEC) of Section 5 for the strip family at one beta_1 > 88/201. First missing piece: a vector-valued form of Lemma GF (rotation matrices in place of chord distances), which attacks 2 and 4 both need. Attacks 1 and 3 fail for the stated structural reasons.
- **Advice to the lead (ARGUED).** Do not open a lane on (DEC) for the sake of the band: full success is expected to move the strong edge by less than 0.1 in beta and gives no seed. Larger worst-case blocks (row 1854) cost less per unit of beta. A larger move needs a criterion on gauge-invariant observables, where Lemma U4 shows the coupling per step is u^4; no such criterion is on file (LOOPEQ, rows 1714 and 1726, is the only invariant contraction, and it stops at 69/250).
- Not done: no numeric job was run beyond two short exact scripts (series for A(k), the walk count); no check of PLAQ-GAP or CHIM-1W (they bound block Poincare constants by e^(-8 beta)/215000 and do not enter a response coefficient, so they were not used); no literature search outside the repository.

RESULT: 88/201 = 0.43781, strong edge NOT moved. PROVED (author only): Lemma FLOOR (the one-link chord price at any exterior is at least (beta/4)(1 - |F|^2/24), so averaging step 1 over typical exteriors gains at most a few percent near 0.44), Lemma PERSIST (in the stationary star chain a freshly resampled star does not enter the 18 internal rotations of the next star, the exact form of the persistence named by check 852), and Lemma U4 (one time step couples gauge-invariant functions with norm exactly (I_2/I_1)^4, against the link price beta/4). GUIDE/GUESSED: a typical-exterior chord criterion would stop near 0.41 for stars and near 0.5 to 0.55 for strips, because the tree part of the link response does not depend on the exterior and link seminorms follow gauge-variant discrepancies. OPEN: the single lemma (DEC), the path-sum bound of row 845 for the strip family at one beta above 88/201, attacked four ways (quenched = worst case; fresh-block averaging loses e^(12 beta) or needs an unbuilt vector-valued Lemma GF; Hoelder does not iterate; local weights need the same vector-valued bound); even if proved it gives clustering and a Langevin gap, not the seed. All statements hold for U(1) and 5D with their own constants.
