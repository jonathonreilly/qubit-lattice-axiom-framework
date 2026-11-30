lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-12-01T03:38Z

# gap-select-fable (queue row 1947): a property that separates 4D SU(2) Wilson from its three proved twins

Started 2026-11-30T15:38Z (date -u), Mac mini Claude worker, Claude Fable 5.2 high, pinned at commit da1c1c639.
Research-stage working state. Not checked by another model. Nothing here is a public claim.

Credit. Ethan Sussman and Levent Alpoge (with Claude and Codex as authors of their text) for the complete account
and its Lean release, wherever a statement of theirs is used. T. Balaban for his papers. Other sources are credited
where they are used.

Labels: PROVED (argument written here in full), CITED (source and place given, not rebuilt here), ARGUED (argument
with a named gap), GUESSED.

## 0. Target and plan (written before any derivation)

Target (row 1947). The crux is (PUR-io) of `library/gap-purity-crux-card.md` or (CUB-SEED) of Theorem CUB
(`ym4d-term/GapChain/CubicSeed.lean`). Find a property P with:

1. 4D SU(2) Wilson has P in the middle of the band (proved);
2. each proved twin lacks P: (T1) the narrow-well SU(2) weight of Theorem TWIN, (T2) the 3D O(4) spin model of
   Theorem SPIN, (T3) 4D Wilson U(1) at weak coupling;
3. P implies one of the two consumer entries (proved).

Or prove the strongest true part, or prove that no property in a stated class can serve.

Plan.

- Step 1: read the two consumer entries, the three twins, and the ledger; write the exact statements here.
- Step 2: tabulate which structural properties each of the four models has (a separation table), from proofs on
  file only.
- Step 3: choose the attack from the table, run it, record each stage.
- Step 4: summary and RESULT line.

Status log (times from date -u):

- 15:38Z file created.
- 15:38Z to 16:06Z (date -u at both ends) Step 1: read the row, the rules, the purity crux card, `ym4d-term/GapChain/CubicSeed.lean`
  L134-L225, row 1944's file in full, the band ledger and the SU2 ladder in full, Theorem TWIN's statement and
  section 4 of `library/gap-middle-fable.md`, the rows 1924, 1927, 1940, 1941, 1942. Sections 1 to 3 written.

## 1. Repo search (before deriving)

Keyword counts (files in `library/`, lines in `FINISH.md`), run from the target folder:

| Words | library files | FINISH lines | Reading |
|---|---|---|---|
| icosahedral / finite subgroup / Q_8 | 38 / 63 / 177 | 29 / 11 / 105 | finite-subgroup tests are on file (rows near 780-880: binding tests "must fail for U(1) and for the binary icosahedral group"; Lemma 2 (G12): its Haar tensors equal those of SU(2) up to degree 11) |
| Z_2 gauge | 56 | 12 | on file as a control: Proposition Z2 (row 813 text): Z_2 gauge theory at large beta has the neutral seeds |
| Villain / Guth / Ginibre | 266 / 103 / 85 | 47 / 67 / 21 | the U(1) literature is on file (`library/prior/gap-lit-u1.md`, `library/gap-u1-audit-opus.md`) |
| selective fact | 23 | 7 | earlier rows with the same aim: `gap-mech-selective-fact-{fable,astra62,neon}.md`, `gap-invent-selective-max.md`, `gap-selective-5d-*.md` |
| 600-cell / spherical design / trajectory twin | 0 | 0 | not on file under these words |

`library/open-core.md`: no hit for icosahedral, finite subgroup, Z_2 gauge, Elitzur, 1-form, deconfin.

### 1.1 Earlier rows with the same aim (read; not repeated here)

- Row 1533, `library/gap-mech-selective-fact-fable.md` (read L23-L190). No selective fact. Its Proposition TW:
  for 4D compact U(1) a twist equals a uniform flux and Jensen gives a box-uniform lower bound on the twist
  ratio; for SU(2) fixed multipliers give an area law only (Proposition J of row 1179). Its section 3 lists six
  failed attacks (covariant spreading, SO(3) conjugation field, complex translations, odd-Pfaffian twist, full
  Fourier positivity, box-uniform thermal sum). Its advice: no further "find one selective fact" row without
  a new non-local tool. I derived the uniform-flux bound and the multiplier obstruction again before I found
  this file; they are that row's, not new.
- Rows 1007 and 1009 (`library/prior/gap-2don-proofs-read-opus.md`, `gap-o4-pinned-cell-read-opus.md`; RESULT
  lines read in FINISH.md): the OpenAI preprints on the two-dimensional O(3) and O(4) models prove a gap at
  every coupling. Their selective step is a twist by a continuous non-abelian symmetry (a fourth-order twist
  inequality with the so(3) commutator; a pinned-cell stiffness that drops by (log l)/pi per scale). Both rows
  end: "no 4D SU(2) gauge analogue is known". Section 4 below turns this into a proved statement for one
  class of maps.
- `library/gap-u1-audit-opus.md` (RESULT line read): every large-beta use of the U(1) test on a torus is
  "proved given an unwritten step (BRIDGE)": the Frohlich-Spencer statement is for Z^4 with a fixed boundary,
  and its transfer to the periodic seed is not written. `library/prior/gap-lit-u1.md` (RESULT line read):
  Frohlich and Spencer state the large-beta result for the Villain action and extend it to the Wilson cosine
  action, with thresholds existential and details incomplete in print; Guth's bound is for Villain.
- Row 1832, `library/gap-band-tool-fable.md` L135: Proposition Z2 (4D Z_2 gauge theory; a two-period sign
  fails; "every proof of the sign for SU(2) must read the absence of a frozen phase").

## 2. The three twins: exact statements and their scope

Notation as in row 1944: F = log Z, p(n) = F/n^d on the periodic cube of side n, d_q(N) = N^d [p(N) - p(qN)].
Entry (CUB-SEED): d_q(n_0 L^K; beta_K) <= (q-1)/81 for infinitely many K (q >= 256, n_0 even);
`ym4d-term/GapChain/CubicSeed.lean` L170, read. It makes the whole thermal sum small, flux sectors included
(`neutralTail_of_wilsonThermal`, L106). Entry (PUR-io) reads the neutral sector only (crux card, section 1).

| Twin | What is proved | Scope | What it does not show |
|---|---|---|---|
| T1, TWIN: SU(2), d = 4, weight exp(J ((1+x)/2)^q), q >= 10^280 | a kink of the free energy at one coupling J_t; with Lemma REG and (TM-gen), S(a; (2a)^3; J_t) >= 1/5041 for all a >= 3 (`library/gap-middle-fable.md` L68-L74; author only) | ONE coupling J_t | nothing at J != J_t. For J > J_t the small-field form is a Wilson law with coupling J q/2. No proof says that the seed fails there at large sizes. So T1 is a twin for statements that are uniform in the coupling (transport in beta, a class of actions at order-one coupling). It is not a twin of the consumer's hypothesis along beta_K -> infinity (ARGUED) |
| T2, SPIN: O(4) spins, d = 3 | d_q(N; beta) >= (1/8) log(466/441) for all beta >= 13, N >= 3, q >= 2, given the infrared bound of Frohlich, Simon and Spencer (CITED); `library/gap-staple-interval-fable.md` 4.2 (row 1944; check 1946 queued) | every large coupling, every size | it is not a gauge model |
| T3, Wilson U(1), d = 4, large beta | non-summable field-strength correlations on Z^4 with a fixed boundary (Frohlich and Spencer 1982, CITED as read in `library/prior/gap-lit-u1.md`: stated for Villain, extended to the cosine action with incomplete details) | infinite volume | the failure of the PERIODIC seed is proved only given (BRIDGE) of `library/gap-u1-audit-opus.md`. On the torus T3 is not a proved twin today. This row does not close (BRIDGE) |

Use of T3 in this row: only its symmetry group (Theorem LS (iii) below, PROVED). No statement below needs
the masslessness of U(1).

## 3. Theorem LS: all link-wise symmetries of the three link-affine models (PROVED)

Why this section. Twins T2 and T3 are massless or ordered, and each has a continuous symmetry that is not a
gauge transformation. The proofs of the gap in the two-dimensional O(3) and O(4) models twist by such a
symmetry. The question for the target is: does 4D SU(2) Wilson have any symmetry of this kind, in the widest
class of maps that act link by link? The answer is no, with no regularity assumed.

Setting. Lambda = product of (Z/N_i), i = 1..d, d >= 2, all N_i >= 3. H = quaternions = R^4 with the
Euclidean inner product a . b = Re(a conj(b)); SU(2) = unit sphere S^3 of H. A plaquette p with oriented
boundary links e_1, e_2, e_3, e_4 (e_3, e_4 traversed backwards) has x_p(U) = Re(u_1 u_2 conj(u_3) conj(u_4)).
Wilson action A(U) = sum over p of x_p(U). A link-wise map is Phi = (phi_l), phi_l : S^3 -> S^3 any function
(not assumed continuous, injective or measure-preserving), Phi(U)_l = phi_l(U_l). Phi is a symmetry if
A(Phi(U)) = A(U) for every U.

**Theorem LS.**

(i) (Wilson SU(2), any d >= 2.) Phi is a symmetry if and only if there are g : sites -> S^3 and
z : links -> {+1, -1} with z_1 z_2 z_3 z_4 = 1 on every plaquette, such that for every link l = (x, x + mu)

    phi_l(u) = z_l g_x u conj(g_(x+mu)).

The pair (g, z) is unique up to (g_x, z_l) -> (s_x g_x, s_x s_(x+mu) z_l), s : sites -> {+1, -1}.
So the group of link-wise symmetries is (gauge transformations) x (closed Z_2 link fields), and modulo gauge
transformations it is H^1(Lambda; Z_2) = Z_2^d: the centre twists. It is finite.

(ii) (O(4) spin model, any d >= 1: sites carry sigma_x in S^3, A = sum over bonds of sigma_x . sigma_y.)
A site-wise map (phi_x) preserves A if and only if phi_x = B for all x with one B in O(4). The group is O(4),
of dimension 6, non-abelian.

(iii) (Wilson U(1), any d >= 2: links carry w_l in S^1 in C, x_p = Re(w_1 w_2 conj(w_3) conj(w_4)).) Phi is
a symmetry if and only if either phi_l(w) = c_l w for all l, or phi_l(w) = c_l conj(w) for all l, with
c : links -> S^1 and c_1 c_2 conj(c_3) conj(c_4) = 1 on every plaquette. Modulo gauge transformations the
group is H^1(Lambda; U(1)) x Z_2 = U(1)^d x Z_2: a continuous abelian group (the Polyakov phases) and charge
conjugation.

Proof of (i).

Step 1 (each phi_e is orthogonal). Fix a link e and write u = U_e, V = the other links. A is affine in u:
A(U) = u . S_e(V) + C_e(V), S_e = the sum of the 2(d-1) staples of e (row 1944, section 2, step 1), C_e = the
sum over the plaquettes that do not contain e. A gauge transformation at the end site of e by h multiplies
every staple of e on the right by conj(h); so with all links 1 and then this transformation, S_e = 2(d-1) conj(h).
Hence there are V^(1), ..., V^(4) with s_k := S_e(V^(k)) linearly independent in R^4. Put s'_k :=
S_e(Phi(V^(k))) and c_k := C_e(V^(k)) - C_e(Phi(V^(k))). The symmetry at (u, V^(k)) reads

    phi_e(u) . s'_k = u . s_k + c_k        for all u in S^3, k = 1, ..., 4.

Let M, M' be the 4 x 4 matrices with rows s_k, s'_k. Then M' phi_e(u) = M u + c on S^3. M is invertible, so
the right side runs over an ellipsoid that lies in no proper affine subspace. It lies in the range of M'.
So M' is invertible and phi_e(u) = B u + b with B = M'^(-1) M invertible, b = M'^(-1) c. From |B u + b| = 1
for u and -u: (B u) . b = 0 for all u, so b = 0; then |B u| = 1 on S^3, so B is in O(4).

Step 2 (each plaquette is preserved). By step 1, x_p o Phi is, like x_p, the restriction to the spheres of a
form F'_p that is linear in each of the four link variables of p. Let F_p be that form for x_p. For signs
eps : links -> {+1, -1}, replacing U by eps U gives sum over p of chi_p(eps) [F'_p(U) - F_p(U)] = 0 with
chi_p(eps) = product of eps over the four links of p. Two different plaquettes have different sets of four
links (all N_i >= 3), so the chi_p are different characters of the group of sign fields and are linearly
independent. Hence x_p(Phi(U)) = x_p(U) for every p and U.

Step 3 (form of an element of O(4); CITED, standard). Every B in O(4) is u -> a u b (type I, determinant 1)
or u -> a conj(u) b (type II, determinant -1), a, b in S^3, unique up to (a, b) -> (-a, -b).

Step 4 (no type II). Take a plaquette p and suppose phi_1 = a_1 conj(.) b_1. With W = phi_2(u_2)
conj(phi_3(u_3)) conj(phi_4(u_4)) and W' = u_2 conj(u_3) conj(u_4), step 2 gives Re(conj(u_1) b_1 W a_1) =
Re(u_1 W') for all u_1 (both sides extend linearly), so conj(b_1 W a_1) = W' for all u_2, u_3, u_4. With
u_3 = u_4 = 1 this gives conj(phi_2(u_2)) = k u_2 k' with fixed k, k' in S^3, so phi_2 is of type II; in the
same way phi_3 and phi_4 are of type II. So the four links of a plaquette have one type, and since any two
links are joined by a chain of plaquettes, all links have one type. Suppose all are of type II. Then, using
Re(y) = Re(conj(y)) and cyclicity,

    x_p(Phi(U)) = Re(d_1 conj(u_4) d_2 conj(u_3) d_3 u_2 d_4 u_1),

with d_1 = conj(a_1) a_4, d_2 = b_4 a_3, d_3 = b_3 conj(b_2), d_4 = conj(a_2) conj(b_1). This must equal
Re(u_1 u_2 conj(u_3) conj(u_4)) for all u (as forms on H^4). With u_3 = u_4 = 1: d_4 u_1 d_1 d_2 d_3 = u_1 for
all u_1, so d_4 = e = +1 or -1 and d_1 d_2 d_3 = e. Then as a form in u_1: e d_1 conj(u_4) d_2 conj(u_3) d_3 u_2
= u_2 conj(u_3) conj(u_4) for all u. With u_2 = u_3 = 1: d_1 conj(u_4) conj(d_1) = conj(u_4) for all u_4, so
d_1 = +1 or -1. With u_2 = u_4 = 1: d_2 conj(u_3) d_3 = e d_1 conj(u_3), and d_2 d_3 = e d_1, so d_2 is central,
d_2, d_3 = +1 or -1. So conj(u_4) conj(u_3) = e' conj(u_3) conj(u_4) for all u_3, u_4 with one fixed sign e'.
At u_3 = u_4 = 1 the sign is +1; at conj(u_3) = i, conj(u_4) = j it is -1 (j i = -k, i j = k).
Contradiction. So every phi_l is of type I: phi_l(u) = a_l u b_l.

Step 5 (corner relations). For type I, cyclicity gives
x_p(Phi(U)) = Re(c_1 u_1 c_2 u_2 c_3 conj(u_3) c_4 conj(u_4)), with c_1 = conj(a_4) a_1 (first corner),
c_2 = b_1 a_2, c_3 = b_2 conj(b_3), c_4 = conj(a_3) conj(b_4). Equality with Re(u_1 u_2 conj(u_3) conj(u_4))
as forms: linearity in u_1 gives c_2 u_2 c_3 conj(u_3) c_4 conj(u_4) c_1 = u_2 conj(u_3) conj(u_4) for all u.
u_3 = u_4 = 1: c_2 c_3 c_4 c_1 = 1 and c_2 u_2 conj(c_2) = u_2, so c_2 = +1 or -1. u_2 = u_4 = 1: c_2 c_3 is
central, so c_3 = +1 or -1. u_2 = u_3 = 1: c_2 c_3 c_4 is central, so c_4 and then c_1 are +1 or -1. So all
four corner products are signs with product +1.

Step 6 (site frames). For a link l and one of its two end sites y put f(l, y) := a_l if l starts at y, and
f(l, y) := conj(b_l) if l ends at y. The four corner relations of step 5 say: for two links of one plaquette
that meet at y, f(l, y) = +f(l', y) or -f(l', y). Any two links at y in different directions lie in one
plaquette, and two links at y in the same direction are both in a plaquette with a link of a third direction
at y (d >= 2). So there is g_y in S^3 with f(l, y) = +g_y or -g_y for every link l at y. Hence
phi_l(u) = z_l g_x u conj(g_(x+mu)) with z_l = +1 or -1, and x_p(Phi(U)) = (z_1 z_2 z_3 z_4) x_p(U), so the
product is +1 (take U = 1). The converse and the uniqueness statement are direct. Modulo the gauge
transformations (z = 1, any g) and the sign changes s, the closed sign fields z are counted by
H^1(Lambda; Z_2). QED

Proof of (ii). Step 1 as above with S_x = the sum of the neighbours (put all neighbours equal to h):
phi_x = B_x in O(4). Step 2 with site signs: (B_x s) . (B_y s') = s . s' for every bond and all s, s', so
B_x^T B_y = 1 and B_x = B_y. The torus is connected. QED

Proof of (iii). Steps 1 and 2 with R^2 = C in place of R^4: phi_l is in O(2), so phi_l(w) = c_l w or
c_l conj(w). As in step 4 a plaquette has one type; here the all-conjugate case is allowed because C is
commutative: Re(conj(w_1 w_2 conj(w_3) conj(w_4)) c) = Re(w_1 w_2 conj(w_3) conj(w_4) conj(c)). In both cases
the plaquette is preserved for all w if and only if c_1 c_2 conj(c_3) conj(c_4) = 1. Closed S^1-valued link
fields modulo exact ones are H^1(Lambda; U(1)). QED

Remarks.
1. The only place where the group enters is the last line of step 4 (i j = -j i removes charge conjugation as
   a separate symmetry) and the centrality argument of step 5 (a corner factor that commutes with all of S^3
   is a sign; for S^1 every factor commutes, which leaves the continuous family c). So the finiteness in (i)
   is the non-commutativity of SU(2) read once, exactly.
2. For the TWIN weight the maps of (i) are symmetries. The converse is not proved here (the TWIN action is not
   affine in a link, so step 1 does not apply). It is not needed: T1 is separated by the kernel.
3. Not new as physics: (i) is the statement that the one-form symmetry of SU(2) gauge theory is its centre,
   and (iii) that of U(1) is U(1). What I did not find on file (grep "link-wise", "multiplier", "symmetry
   group of the", "rigidity", "automorphism" in `library/`, and `open-core.md`) is the statement with a proof
   over all link-wise maps. Lemma K4 (row 1133) and Proposition J (row 1179) treat special multipliers.

**Corollary FIN (PROVED).** Call a symmetry local if it moves only finitely many links of Z^d (on the torus:
links inside a box of side < min N_i), and let G_loc be the group they generate. Then the group of link-wise
(site-wise) symmetries modulo G_loc is: Z_2^d for Wilson SU(2); O(4) for the O(4) spin model (G_loc is
trivial there); U(1)^d x Z_2 for Wilson U(1). Property (FIN), "this quotient is finite", holds for 4D SU(2)
Wilson and fails for T2 and T3. Every one-parameter group of link-wise symmetries of SU(2) Wilson consists of
gauge transformations (a continuous path in a group whose quotient by the gauge group is finite stays in
one coset; here continuity is in the parameter, for each fixed configuration).
