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
- 16:06Z to 16:12Z Steps 2 and 3: sections 4 to 7 written (class T, Theorem ANISO, Proposition R, Proposition
  UNIQ, the table); corrections to sections 2, 4, 5, 6 applied in place (the entry in the Lean normalisation
  Phi_q = q^4 d_q; the wording of Proposition TWIST-VOID; the search note of section 5).
- 16:13Z Step 4: summary and RESULT line written; sanity run of the quaternion algebra (section 7a).
- 16:14Z to 16:15Z: found the fixed-size Z_2 argument on file (`library/gap-seed-check.md` L190-L196, row 735
  Lemma Z2-b) and (F-LIN) (`library/gap-sepinput-max.md` L51); credited both in sections 6 and 7.1; full
  re-read of sections 2 to 7. Finished.

## 1. Repo search (before deriving)

Keyword counts (files in `library/`, lines in `FINISH.md`), run from the target folder:

| Words | library files | FINISH lines | Reading |
|---|---|---|---|
| icosahedral / finite subgroup / Q_8 | 38 / 63 / 177 | 29 / 11 / 105 | finite-subgroup tests are on file (rows near 780-880: binding tests "must fail for U(1) and for the binary icosahedral group"; Lemma 2 (G12): its Haar tensors equal those of SU(2) up to degree 11) |
| Z_2 gauge | 56 | 12 | on file as a control: Proposition Z2 of row 735 (`library/gap-form-exercise.md` 8.1, argued): the twisted-sum seeds hold for Z_2 at large beta; the periodic seed fails at fixed size (`library/gap-seed-check.md` L190-L196) |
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
The Lean quantity is Phi_q(N) := q^4 F(N) - F(qN) = q^4 d_q(N) in d = 4 (`cubicDefect`,
`ym4d-term/GapChain/CubicSeed.lean` L144, read). Entry (CUB-SEED): Phi_q(n_0 L^K; beta_K) <= (q-1)/81 for
infinitely many K (q >= 256, n_0 even; L170). It bounds the whole thermal sum, flux sectors included:
(q-1) log(1 + thermal sum of the cube of side qn at time n) <= Phi_q(n) (`thermal_le_phiQ`,
`CubicDefect.lean` L57), and `neutralTail_of_wilsonThermal` (L106) then passes to the neutral sector.
Entry (PUR-io) reads the neutral sector only (crux card, section 1).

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
group is H^1(Lambda; U(1)) = U(1)^d (the Polyakov phases, a continuous abelian group) extended by charge
conjugation, which inverts the phases. It is written U(1)^d x Z_2 below.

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

## 4. Class T (symmetry twists) is void for the target (PROVED from Theorem LS; one classification CITED)

The proved precedent. The only models of this type with a proof of the gap at every coupling are the
two-dimensional O(3) and O(4) models (OpenAI preprints of September and October 2026, CITED as read by rows
1007 and 1009; not re-read here). Those models have the same three kinds of twin: a narrow-well weight with a
first-order transition, the same model one dimension up (Theorem SPIN in d = 3), and the abelian model (the
two-dimensional plane rotator at low temperature; recalled, not load-bearing). So their proofs contain a
selective property of the kind this row asks for. By the readings of rows 1007 and 1009 it is a bound on the
response of the model to a twist by a one-parameter group of its symmetry group O(n), in which the
commutator of two rotations enters at fourth order.

**Definition (class T).** A property is in class T if it is a statement about the function
Phi -> Z^Phi, where Phi runs over a connected set of commuting d-tuples of link-wise (site-wise) symmetries
that contains the identity and one more point, and Z^Phi is the partition function of the model on the
covering lattice with fields periodic up to Phi_i in direction i. Examples: a stiffness, a helicity modulus,
a bound "twist cost <= C / log N", a pinned-cell stiffness class.

**Proposition TWIST-VOID.** For SU(2) Wilson in any dimension, Phi -> Z^Phi is constant on every connected
set of twists. So every property in class T is void for the target: it reads nothing.

Proof. On Z^d, call a link-wise map a symmetry if it preserves every x_p. Step 1 of Theorem LS (i) applies
to one plaquette (the staple of e in p takes every value in S^3, and there is no constant term), and then
steps 3 to 6 give phi_l(u) = z_l g_x u conj(g_(x+mu)) with z closed; on Z^d a closed sign field
is s_x s_(x+mu), and it is absorbed in g. So every link-wise symmetry of the lattice Z^d is a gauge
transformation. A field that is periodic up to gauge transformations Omega_i is a field on the torus with a
twist in the sense of 't Hooft, and the partition function depends on (Omega_i) only through the class
z in H^2(torus; Z_2) (CITED: 't Hooft 1979; on file in the form of Lemma K4, row 1133, check 1138). So
Phi -> Z^Phi factors through a finite set of at most 2^(d(d-1)/2) classes (64 in d = 4). The class is
fixed by the signs in the cocycle relation of the Omega_i, so it is constant along a continuous family.
QED

For the two massless twins class T is not empty: the O(4) model has the twists by commuting tuples in O(4),
and Wilson U(1) has the twists by angles in (R/2 pi Z)^(d(d-1)/2) (Theorem LS (ii), (iii)).

Consequences.
1. "No 4D SU(2) gauge analogue is known for the bracket-term steps" (rows 1007, 1009) becomes: none exists
   among responses to symmetry twists built from link-wise maps. A search for a gauge form of the O(n) twist
   inequalities inside class T should stop. The words "stiffness" and "twist cost" have no continuous
   meaning for the target.
2. What is left outside class T (all on file, none closed): (a) the finitely many centre-twisted sums, where
   every soft tool reads the centre only (row 1533, section 1 table); (b) responses to deformations that are
   not symmetries: the coupling (identity (9) of row 1941; (VIR-band)), a boundary field (the Schrodinger
   functional, recalled in row 1009; uniform STEP-1, rows 1818-1884), anisotropy (row 1663); (c) maps that
   are not link-wise (field-dependent transports, rows 1171-1177 and the (TR-F) rows near 870-880).
3. A link-wise map is either a symmetry (then it is a gauge transformation or a centre twist, Theorem LS)
   or it is not. For the second kind the only bound on file is Proposition J of row 1179 (fixed left and
   right multipliers give an area law). I have no general statement for it (ARGUED: by step 5 of Theorem
   LS a multiplier map that is not a symmetry has a corner factor that is not central, and Proposition J
   prices such a corner by a fixed factor per plaquette, not by a gradient).

## 5. Theorem ANISO: the kernel and a finite symmetry group together do not give the seed (PROVED given the infrared bound, CITED)

Theorem LS suggests the conjunction (KER) "the action is affine in each variable, so every one-variable
conditional law is von Mises-Fisher on S^3" and (FIN). Wilson SU(2) has both, T1 lacks (KER), T2 and T3 lack
(FIN). This section shows that the conjunction cannot serve.

Model. Lambda_n = (Z/n)^3, n >= 3, spins sigma_x in S^3, D = diag(a_1, a_2, a_3, a_4) with
a_1 > a_2 > a_3 > a_4 > 0, weight exp(beta sum over bonds of sigma_x . D sigma_y), product of uniform
measures. F, p, d_q as in section 2 (d = 3).

**Theorem ANISO.**
(a) (KER; PROVED.) Given the other spins, sigma_x has density proportional to exp(beta sigma_x . D S_x),
S_x = the sum of the six neighbours. With R = |D S_x| in [0, 6 a_1]: E[sigma_x . D S_x | others] = h_beta(R),
the function of row 1941; identity (9S) of row 1944 holds with this R on the range (0, 6 a_1), and so does
the slope bound (8).
(b) (FIN; PROVED.) The site-wise maps that preserve the action are sigma_x -> B sigma_x with one
B = diag(+-1, +-1, +-1, +-1). The group is Z_2^4.
(c) (PROVED given the infrared bound of Frohlich, Simon and Spencer in its form for a general single-site
measure, CITED and not rebuilt.) For beta a_4 >= 13, every N >= 3 and every q >= 2:
d_q(N; beta) >= (1/8) log(466/441).

Proof. (a) The terms that contain sigma_x are beta sigma_x . D S_x (D is symmetric). Then row 1944,
section 2, step 1 and Theorem SPIN (i), (ii).
(b) Step 1 of Theorem LS with the fields D S_x (they span R^4): phi_x = B_x in O(4). Step 2 with site signs:
B_x^T D B_y = D on every bond, so B_y = D^(-1) B_x D. B_y is orthogonal, so B_x^T D^(-2) B_x = D^(-2): B_x
commutes with D^(-2), which has four different eigenvalues. So B_x is diagonal with entries +-1, and then
B_y = B_x.
(c) The proof of Theorem SPIN (iv) (row 1944, 4.2, steps 1 to 6), with these changes only.
Step 1: the kernel exp(beta s . D s') is positive definite, because s . D s' = sum of a_a s^a s'^a with
a_a > 0 is. Steps 2, 3: unchanged (they use the positive transfer operator and the symmetry in the axes).
Step 4: the four maps sigma -> diag(.., -1, ..) sigma, applied at all sites, are unitary and commute with T.
If the top eigenvalue is simple, Omega is an eigenvector of each, so <Omega, sigma^a_x Omega> = 0 for every
a. The rest of step 4 uses only sum over a of (sigma^a)^2 = 1 and holds for G(x) = E[sigma_0 . sigma_x].
Step 5: sum over bonds of s_x . D s_y = -(1/2) sum over bonds of (s_x - s_y) . D (s_x - s_y) + 3 sum over
sites of s_x . D s_x. In the variables phi = (beta D)^(1/2) sigma this is a nearest-neighbour gradient
interaction with a single-site measure. The infrared bound gives, for each component a and p != 0,
beta a_a G^_aa(p) <= 1 / (2 E(p)). Sum over a with a_a >= a_4: G^(p) <= 4 / (2 beta a_4 E(p)). So (4.6) of
row 1944 holds with beta a_4 in place of beta. Step 6: unchanged. QED

**Corollary (class no-go).** No property that follows from: variables on S^3, an action affine in each
variable (the von Mises-Fisher kernel, identity (9), slope bound (8)), a finite symmetry group, reflection
positivity, the symmetries of the cube and a strong-coupling estimate, can imply a seed. The anisotropic
model has all of them and has no seed at any size for beta a_4 >= 13. So the selective fact has to read the
local symmetry (the gauge structure), not only the absence of a continuous global symmetry.

Remark (ARGUED, not used). For a_1 > a_2 the model is expected to order along the first axis like an Ising
model: two pure phases, a gap in each. The theorem does not need to know the mechanism. Search: grep for
"anisotropic O(4)", "easy axis", "easy-axis", "Ising-like anisotrop", "anisotropic Heisenberg", "discrete
symmetry breaking" in `library/` and FINISH.md gave two files, neither with this statement
(`gap-sgstep-opus.md` L197 names an Ising-like anisotropy as an ARGUED example of volume growth;
`gap-frameless-2d-astra.md` L5 is a search-scope note).

## 6. Proposition R: on the cubic entry there is one more twin, the frozen phase (PROVED given the Z_2 transfer setting)

The Wilson action Re(u_1 u_2 conj(u_3) conj(u_4)) makes sense on the unit sphere of each of R, C and H:
gauge groups Z_2, U(1), SU(2). By the proof of Theorem LS the link-wise symmetries modulo gauge are Z_2^d,
U(1)^d x Z_2, Z_2^d. So Z_2 gauge theory has (KER) on S^0, (FIN) and the gauge structure.

**Proposition R.** Four-dimensional Z_2 gauge theory with weight exp(beta sum over p of sigma_p), beta >= 4.
For every N >= 3 the thermal sum of the layer (2N)^3 at time N satisfies 1 + s_N >= 8 (1 - eps) with
eps <= 1/50, and d_q(N; beta) >= (1/16) log(784/100) > 1/8 for every q >= 2. So
Phi_q(N) = q^4 d_q(N) > q^4/8 > (q-1)/81: the inequality of (CUB-SEED) fails at every size N >= 3 and every
q >= 2. (The twisted sums are not treated here. Row 735, `library/gap-form-exercise.md` 8.1, Proposition Z2,
argued there: the seeds built from the sums over twists hold for Z_2 at large beta. So this is a twin of the
periodic, cubic entry only.)

On file and new. The fixed-size version is on file: the checker of row 698 (`library/gap-seed-check.md`
L190-L196) shows s -> 7 as beta -> infinity at fixed n (beta of order n^2), with the sector step (1) and the
slice argument of (3) below; Lemma Z2-b of row 735 is the same slice argument. That text ends: "The
fixed-beta, all-n version needs a Peierls bound with entropy control (deconfined phase); I have no short
proof." Steps (2) to (4) below are that bound. New here: the statement at one fixed beta >= 4 for all sizes,
and its form in the coordinate of Theorem CUB.

Proof. Setting (the Z_2 form of the transfer operator of `lean/gapchain/GapChain/Transfer.lean`; standard,
not rebuilt here): T >= 0 on the functions of the spatial links of the layer, Tr T^t = Z(t; layer);
C_1, C_2, C_3 = the sign change of all i-links that cross one plane, they commute with T, and
Tr(C^b T^t) = Z_b, the partition function with the twist b in Z_2^3 in the planes (0, i).
(1) Sectors. P_e = (1/8) sum over b of (-1)^(e.b) C^b are projections that commute with T, so
lambda_0^t <= max over e of Tr(P_e T^t) <= (1/8) (Z_0 + sum over b != 0 of Z_b), since Z_b >= 0.
(2) Defect sets. For a twist cocycle tau of class c in H^2(torus; Z_2), the set D of plaquettes with
tau_p sigma_p = -1 is a Z_2 cocycle of class c, every cocycle of class c arises from the same number of
link fields, and the weight is e^(beta P) e^(-2 beta |D|), P = the number of plaquettes. So
Z_c / Z_0 = Xi_c / Xi_0, Xi_c = sum over cocycles D of class c of e^(-2 beta |D|).
(3) Size. Call two plaquettes adjacent if they are faces of one 3-cube. The cocycle condition is a parity
condition on the six faces of each cube, and these are mutually adjacent. So each adjacency component of a
cocycle is a cocycle, and the classes add. A cocycle G of class != 0 has odd intersection with every
lattice 2-torus parallel to one coordinate plane (the pairing with H_2, which the coordinate 2-tori
generate, depends on the class of the torus only). There are at least N x N such tori and they are
disjoint, so |G| >= N^2.
(4) Peierls. Map a cocycle D of class != 0 to (G, D minus G), G its first component of class != 0 in a
fixed order. The map is injective, so sum over c != 0 of Xi_c <= eps sum over all c of Xi_c, with
eps = sum over connected G with |G| >= N^2 of e^(-2 beta |G|). A plaquette lies in 4 cubes and so has at
most 20 neighbours; the number of connected sets of k plaquettes through one plaquette is at most 400^k
(Lemma ANIMAL, `library/gap-middle-fable.md` L177). With P = 48 N^4 and x = 400 e^(-2 beta) <= 400 e^(-8)
< 1/7: eps <= 48 N^4 x^(N^2) / (1 - x) <= 56 N^4 7^(-N^2), which is at most 56 x 81 / 7^9 < 1/8000 at N = 3
and decreases in N. Then sum over c != 0 of Xi_c <= eps Xi_0 / (1 - eps).
(5) So 1 + s_N = Z_0 / lambda_0^N >= 8 (1 - eps). By the telescoping of row 1944, 4.2, step 3 in four
dimensions (16 F(N^4) - F((2N)^4) = 8 [..] + 4 [..] + 2 [..] + [2 F(2N,2N,2N,N) - F((2N)^4)], each bracket
>= 0, the last one >= log(1 + s_N)): 16 d_2(N) >= log(8 (1 - eps)) >= log(7.84), and d_q >= d_2. QED

Reading. (PUR-io) asks for a gap in the neutral sector. (CUB-SEED) asks in addition that the eight flux
sectors separate, which a frozen phase violates. So on the cubic route (row 1930) the selective fact must
also read that SU(2) is connected (no frozen phase), not only that it is non-commutative. On the purity
route this reading is not needed. This is the statement "must read the absence of a frozen phase" of row
1832 (Proposition Z2 there), now with a proof in the cubic coordinate.

Arithmetic used in Proposition R (by hand, exact): e^2 > 7.389, so e^8 > 7.389^4 > 2980 and 400 e^(-8) < 1/7;
48 x (7/6) = 56; 7^9 = 40353607 > 8000 x 56 x 81 = 36288000; e^2 < 7.39 < 7.84 gives log(7.84) > 2 and
(1/16) log(7.84) > 1/8; 8 (1 - 1/50) = 7.84.

## 7. What the twins leave: the kernel and the gauge symmetry together are the Wilson model

### 7.1 Proposition UNIQ (PROVED)

Let A = sum over plaquettes p of f_p be an action on SU(2) link fields on Lambda (all N_i >= 3, d >= 2),
where f_p is any real function of the four links of p that is invariant under gauge transformations. Suppose
A has (KER): for every link e and every choice of the other links, u -> A is the restriction to S^3 of an
affine function. Then f_p = alpha_p x_p + c_p with real constants. If A is also invariant under the
symmetries of the lattice, A = alpha (Wilson action) + const.

Proof. Gauge transformations at the three other corners of p bring the links to (U_p, 1, 1, 1), and the one
at the base corner conjugates U_p. So f_p = F_p(x_p), x_p = u . w, w = the staple of e in p. The staples
w_1, ..., w_m (m = 2(d-1)) of the plaquettes at e are products of disjoint triples of links, so they are
independent and each runs over S^3. Fix w_2, ..., w_m. (KER) says that F_(p_1)(u . w) - F_(p_1)(u . w') is
affine in u for all w, w' in S^3. Write F = F_(p_1), G(t) = F(t) - F(-t), E(t) = (F(t) + F(-t))/2.
(1) With w' = -w: G(u . w) is affine in u. On the circle u = cos(th) w + sin(th) v (v orthogonal to w):
G(cos th) = a cos th + b sin th + c. G is odd, so th -> pi - th gives b sin th + c = 0 for all th. So
G(t) = a t.
(2) So E(u . w) - E(u . w') = alpha . u + gamma on S^3 for some alpha in R^4, gamma in R. The left side is
even in u, so alpha = 0. Take w' orthogonal to w, and v orthogonal to both (R^4 has room). For
u = s w + (1 - s^2)^(1/2) v: E(s) - E(0) = gamma for all s in [-1, 1]; s = 0 gives gamma = 0. So E is
constant and F(t) = (a/2) t + E(0). QED

On file: the direct statement, "the Wilson action is linear in each link as a vector of R^4" and the mixed
action K7 is not, is (F-LIN) of `library/gap-sepinput-max.md` L51, L202 (rows 859, 708). The converse above
is what this section adds (grep "affine in each link", "linear in each link", "multi-affine",
"characterises the Wilson" in `library/`: no statement of the converse).

Reading. Among gauge-invariant one-plaquette SU(2) actions, the von Mises-Fisher kernel holds for the
Wilson actions (with plaquette-dependent couplings) and for no other. So:

- T1 (the weight twin) and T2, ANISO (the kernel twins) have no common refinement inside one-plaquette SU(2)
  gauge actions on Z^4 with the symmetries of the lattice: a model with the group, the dimension, the gauge
  structure and the kernel IS the Wilson model at some coupling. Past this point "a property that the
  twins lack" is any property of the Wilson model that uses kernel and gauge symmetry in one step. The twin
  test cannot narrow the property further; it can only reject proofs.
- The freedom that is left for a twin with kernel and gauge symmetry is: the couplings alpha_p (anisotropy,
  signs, inhomogeneity), longer loops that contain each link once, and the dimension. On file: the
  anisotropic limit with infinite spatial coupling is Lemma SLAB (row 1013), which is T2; five dimensions is
  not proved (rows `gap-selective-5d-*`). I found no proved failing member with finite couplings.

### 7.2 Lemma AUTO (PROVED; logic only)

Let C be a class of models and E_M the entry for the model M. If "P(M) implies E_M" is proved for all M in C,
and M' in C has not-E_(M'), then M' lacks P. So "each twin lacks P" is not a separate task: it is the test of
the class C over which the implication is proved. And a property that separates the target from the twins
says nothing about the entry by itself: (KER) and (FIN) and "gauge" separate (sections 3, 5, 6) and imply
nothing.

### 7.3 The scope of T1 and where an order-one fact is needed (ARGUED)

T1 fails at one coupling. The consumer needs infinitely many cutoffs with beta_K -> infinity. So T1 does not
test the consumer's hypothesis. It tests every argument that crosses order-one couplings uniformly: a
transport in the bare coupling at fixed lattice size (K2; Proposition K2-TWIN, row 1927), a class of
effective actions at order-one coupling (K1, (CORE); Corollary LF of row 1924), a band engine. A fact about
the Wilson law at order-one BARE coupling feeds the consumer only through such a carrier (row 1942, carrier
(2.3): only through (W-par-LF)). So "one fact about the 4D SU(2) Wilson measure at order-one coupling" is
not, alone, an input of either entry.

### 7.4 The table: classes of properties and the model that kills each

| The property reads only | Killed by | Status |
|---|---|---|
| the one-variable kernel, the range of R, identity (9), slope (8), reflection positivity, the cube, a strong-coupling estimate | T2 (3D O(4)) | row 1944, given the infrared bound |
| the same and a finite symmetry group | ANISO (section 5) | this row, given the infrared bound |
| group, dimension, gauge structure, reflection positivity, one well, positive characters, small-field form | T1 at J_t | row `gap-middle-fable`, author only |
| everything that a commutative group also has | T3 | infinite volume CITED; on the torus given (BRIDGE) |
| kernel on S^0, finite symmetry, gauge structure (cubic entry only) | Z_2 gauge theory (section 6) | this row, given the Z_2 transfer setting |
| responses to symmetry twists (class T) | void for the target (section 4) | this row |
| fixed multipliers | area law | Proposition J, row 1179 |
| kernel and gauge symmetry, one-plaquette range, lattice symmetry | nothing: it is the Wilson model (7.1) | this row |

### 7.5 The form that is left (ARGUED; no new candidate)

A selective fact that could imply an entry is, by the rows cited and sections 3 to 7: (i) non-local, and an
upper bound on a long-distance quantity (row 1533); (ii) not a response to a symmetry twist (section 4);
(iii) proved by a step that uses, together, the affine kernel (against T1), the local symmetry (against T2
and ANISO), a commutator (against T3) and, on the cubic route, the connectedness of SU(2) (against Z_2).
The statements on file that meet (i) to (iii) are responses to deformations that are not symmetries:
uniform STEP-1 (the response to the box size or a boundary field; rows 1818-1884), (VIR-band) with a
repaired TERM (rows 1888, 1930), and (W-par-LF) with (CORE) (rows 1751, 1924, 1942). Each is open at its
first lemma. I found no fourth one, and sections 4 and 7.1 give two reasons why a search by symmetry or by
kernel cannot produce one.

## 7a. Sanity run (GUIDE only; no proof step uses it)

Run on the Mac mini under the numeric lock (holder `gap-select-fable`), memory free 69 percent, one thread,
under one second, plain Python floats, 2000 random samples of unit quaternions. Rerun with
`python3 -I sanity.py`.

```python
import random, math
random.seed(7)
def qmul(a,b):
    a0,a1,a2,a3=a; b0,b1,b2,b3=b
    return (a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0)
def conj(a): return (a[0],-a[1],-a[2],-a[3])
def rnd():
    v=[random.gauss(0,1) for _ in range(4)]; n=math.sqrt(sum(x*x for x in v)); return tuple(x/n for x in v)
def prod(*qs):
    r=(1.0,0,0,0)
    for q in qs: r=qmul(r,q)
    return r
Re=lambda q:q[0]
ONE=(1.0,0,0,0)
worst=[0.0]*6
for trial in range(2000):
    a=[rnd() for _ in range(4)]; b=[rnd() for _ in range(4)]; u=[rnd() for _ in range(4)]
    # C1: type I cyclic form (step 5)
    lhs=Re(prod(a[0],u[0],b[0], a[1],u[1],b[1], conj(prod(a[2],u[2],b[2])), conj(prod(a[3],u[3],b[3]))))
    c1=qmul(conj(a[3]),a[0]); c2=qmul(b[0],a[1]); c3=qmul(b[1],conj(b[2])); c4=qmul(conj(a[2]),conj(b[3]))
    rhs=Re(prod(c1,u[0],c2,u[1],c3,conj(u[2]),c4,conj(u[3])))
    worst[0]=max(worst[0],abs(lhs-rhs))
    # C2: type II cyclic form (step 4)
    t2=lambda i: prod(a[i],conj(u[i]),b[i])
    lhs=Re(prod(t2(0),t2(1),conj(t2(2)),conj(t2(3))))
    d1=qmul(conj(a[0]),a[3]); d2=qmul(b[3],a[2]); d3=qmul(b[2],conj(b[1])); d4=qmul(conj(a[1]),conj(b[0]))
    rhs=Re(prod(d1,conj(u[3]),d2,conj(u[2]),d3,u[1],d4,u[0]))
    worst[1]=max(worst[1],abs(lhs-rhs))
    # C3: (g,z) with closed z preserves the plaquette (converse of LS (i)); z1 z2 z3 z4 = 1
    g=[rnd() for _ in range(4)]  # corners x, x+mu, x+mu+nu, x+nu
    z=[random.choice([1,-1]) for _ in range(3)]; z.append(z[0]*z[1]*z[2])
    sc=lambda s,q: tuple(s*x for x in q)
    v1=sc(z[0],prod(g[0],u[0],conj(g[1]))); v2=sc(z[1],prod(g[1],u[1],conj(g[2])))
    v3=sc(z[2],prod(g[3],u[2],conj(g[2]))); v4=sc(z[3],prod(g[0],u[3],conj(g[3])))
    worst[2]=max(worst[2],abs(Re(prod(v1,v2,conj(v3),conj(v4)))-Re(prod(u[0],u[1],conj(u[2]),conj(u[3])))))
    # C4: a non-central corner factor changes the plaquette for some u (step 5), all-conjugate map is not a symmetry (step 4)
    worst[3]=max(worst[3],abs(Re(prod(conj(u[0]),conj(u[1]),u[2],u[3]))-Re(prod(u[0],u[1],conj(u[2]),conj(u[3])))))
    # C5: staple form x_p = u . w
    w=prod(u[3],u[2],conj(u[1]))
    worst[4]=max(worst[4],abs(Re(prod(u[0],u[1],conj(u[2]),conj(u[3])))-sum(x*y for x,y in zip(u[0],w))))
print("C1 type-I cyclic form, max abs diff      :",worst[0])
print("C2 type-II cyclic form, max abs diff     :",worst[1])
print("C3 (g,z) closed is a symmetry, max diff  :",worst[2])
print("C4 all-conjugate map, max change (must be > 0):",worst[3])
print("C5 x_p = u . staple, max abs diff        :",worst[4])
# C6: ANISO (b): O(4) solutions of B^T D B' = D with B' orthogonal are diagonal signs: test that a rotation fails
D=[4.0,3.0,2.0,1.0]
th=0.3; B=[[math.cos(th),-math.sin(th),0,0],[math.sin(th),math.cos(th),0,0],[0,0,1,0],[0,0,0,1]]
Bp=[[B[i][j]*D[j]/D[i] for j in range(4)] for i in range(4)]   # B' = D^-1 B D
dev=max(abs(sum(Bp[k][i]*Bp[k][j] for k in range(4))-(1.0 if i==j else 0.0)) for i in range(4) for j in range(4))
print("C6 D^-1 B D not orthogonal for a rotation B, deviation (must be > 0):",dev)
# arithmetic of Proposition R
print("400 e^-8 =",400*math.exp(-8),"< 1/7 =",1/7, "| 56*81/7^9 =",56*81/7**9,"< 1/8000 =",1/8000,"| log(7.84)/16 =",math.log(7.84)/16)
```

Output: C1 (the cyclic form of step 5 of Theorem LS) and C2 (the cyclic form of step 4, with d_1, ..., d_4
as printed there) agree with the direct products to 8e-16; C3 (a pair (g, z) with closed z preserves the
plaquette) to 9e-16; C4 (the all-conjugate map changes the plaquette) maximal change 1.87; C5 (x_p = u . w
with the staple w = u_4 u_3 conj(u_2)) to 5e-16; C6 (for D = diag(4, 3, 2, 1) and a rotation B by 0.3 in the
first two coordinates, D^(-1) B D is not orthogonal) deviation 0.165; 400 e^(-8) = 0.1342 < 1/7;
56 x 81 / 7^9 = 1.124e-4 < 1/8000; log(7.84)/16 = 0.1287. No claim failed. The run checks the bookkeeping of
the algebra; it proves nothing.

## 8. Summary

Verdict on the target of row 1947: NOT SOLVED. No property is proved to imply (PUR-io) or (CUB-SEED). No
endpoint of the band moved. What this row adds is a proved map of where such a property cannot be, and two
more models for the twin test.

Proved here (author only; no other model has read this file):

1. Theorem LS (section 3). Every link-wise symmetry of the SU(2) Wilson action, with no regularity assumed,
   is a gauge transformation times a closed sign field. Modulo local symmetries the group is Z_2^d. For the
   O(4) spin model it is O(4), for Wilson U(1) it is U(1)^d x Z_2. So (FIN), a finite symmetry group modulo
   local symmetries, holds for the target and fails for the two massless twins. The group is read in two
   lines of the proof (i j = -j i; a corner factor that commutes with S^3 is a sign).
2. Proposition TWIST-VOID (section 4; 't Hooft's classification of twisted tori CITED). The response of the
   target to any continuous family of symmetry twists is identically zero. The selective step of the proofs
   of the gap in the two-dimensional O(3) and O(4) models (a twist inequality with a commutator, as read by
   rows 1007 and 1009) lies in this class. So it has no gauge analogue built from link-wise maps. This is
   the answer "no property in a stated class can serve" for class T.
3. Theorem ANISO (section 5; given the infrared bound of Frohlich, Simon and Spencer in its general form,
   CITED). The three-dimensional four-component model with couplings a_1 > a_2 > a_3 > a_4 > 0 has the
   von Mises-Fisher kernel, identity (9), slope bound (8) and a FINITE symmetry group Z_2^4, and its cubic
   defect is at least (1/8) log(466/441) at every size for beta a_4 >= 13. So "kernel and no continuous
   symmetry" cannot serve either: the property has to read the local (gauge) symmetry.
4. Proposition R (section 6; given the Z_2 transfer setting, standard, not rebuilt). Four-dimensional Z_2
   gauge theory at beta >= 4 has thermal sum at least 6.84 on every layer (2N)^3 at time N and
   Phi_q(N) > q^4/8. The fixed-size version was on file (check of row 698); the version uniform in the size
   is new. It is a twin of the cubic entry only. On the cubic route the property must also read
   that SU(2) is connected.
5. Proposition UNIQ (7.1). A gauge-invariant one-plaquette SU(2) action with the von Mises-Fisher kernel is
   a Wilson action. So the weight twin and the kernel twins have no common refinement: a model with the
   group, the dimension, the gauge structure and the kernel is the target itself. The twin test can reject
   proofs. It cannot narrow the property further.
6. Lemma AUTO (7.2) and the scope of T1 (7.3, ARGUED): T1 is a twin at one coupling; it tests arguments
   that cross order-one couplings uniformly, not the consumer's hypothesis.

Corrections to the premise of the row (for the lead):

- "Three proved twins": T3 is not a proved twin on the torus. The on-file audit
  (`library/gap-u1-audit-opus.md`) holds it "proved given (BRIDGE)", and the literature statement is for
  Villain with the cosine case incomplete in print (`library/prior/gap-lit-u1.md`). This row did not close
  (BRIDGE). The statements above use only the symmetry group of U(1), which is proved.
- "One fact at order-one coupling": by 7.3 a fact about the Wilson law at order-one bare coupling is not an
  input of either entry without a carrier.
- "The single most constrained open item": by 7.1 the constraints from the twins are complete at the level
  of kernel and gauge symmetry. What they constrain from here on is the proof, not the statement.

Failed or not attempted:

- No property with an implication to an entry. Every candidate I derived before searching was on file (the
  uniform-flux Jensen bound for U(1) and the multiplier obstruction for SU(2): row 1533; the finite-subgroup
  tests: rows near 780-880; the O(n) twist precedent: rows 1007, 1009).
- (BRIDGE) for U(1) on the torus: not attempted beyond a first look. The electric-flux route needs an upper
  bound on the twist ratio of U(1), which is the Frohlich-Spencer theorem itself; the Jensen bound goes the
  other way (row 1533).
- A proved failing member of the family that 7.1 leaves (Wilson with plaquette-dependent finite couplings,
  longer loops, or d = 5): none found.
- The converse of Theorem LS for the TWIN weight (remark 2 of section 3): not proved, not needed.

Checks owed (in the order in which an error would cost most): step 4 and step 5 of Theorem LS (the
quaternion algebra); step 2 (the character argument needs all N_i >= 3); Theorem ANISO (c), step 5 (the
infrared bound for a general single-site measure is cited from memory of Frohlich, Simon and Spencer 1976,
not re-read); Proposition R, steps (1) to (4), and the Z_2 transfer setting; Proposition UNIQ, step (2).
No Lean file was written: no proof step here is a computation beyond the hand arithmetic recorded after
section 6. One sub-second sanity run (section 7a, GUIDE only) under the numeric lock, memory free 69 percent.
No subagents.

Suggested use (my judgement, ARGUED): add ANISO to the twin tests of any argument built on the kernel, and
Z_2 to the twin tests of any argument for the cubic entry. Do not queue a row that asks for a property by
symmetry, by twist response or by kernel: sections 4, 5 and 7.1 close those. The open first lemmas are the
ones named in 7.5.

Credits. Theorem SPIN, identity (9S) and the proof scheme reused in sections 5 and 6: row 1944. Identity (9)
and slope bound (8): row 1941 (Codex lane `gap-crux-solve-astra62`). Theorem TWIN and Lemma ANIMAL:
`library/gap-middle-fable.md`; the statement of TWIN is van Enter and Shlosman's. Proposition J and Lemma
K4: rows 1179, 1133. Proposition TW and the tool table: row 1533. The sector step and the slice argument of Proposition R: the checker of row 698 (`library/gap-seed-check.md`) and Lemma Z2-b of row 735. The reading of the O(3) and O(4)
preprints (OpenAI): rows 1007, 1009. The frozen-phase test: row 1832. The infrared bound: Frohlich, Simon
and Spencer (1976). The U(1) results: Guth (1980); Frohlich and Spencer (1982). Twisted tori: 't Hooft
(1979). The two consumer entries, the Lean release and the calibrated couplings: Ethan Sussman and Levent
Alpoge, with Claude and Codex, building on Balaban's papers; Theorem CUB: row 1930.

RESULT: NOT SOLVED: no property is proved to imply (PUR-io) or (CUB-SEED), and no band endpoint moved. PROVED (author only): Theorem LS (every link-wise symmetry of SU(2) Wilson is gauge times a closed sign field, so the symmetry group modulo local symmetries is Z_2^d, against O(4) for the spin twin and U(1)^d x Z_2 for Wilson U(1)); Proposition TWIST-VOID (the response of the target to every continuous symmetry twist is zero, so the selective step of the two-dimensional O(3)/O(4) gap proofs has no link-wise gauge analogue: no property in class T can serve); Theorem ANISO (a 3D four-component model with the von Mises-Fisher kernel, identity (9), slope (8) and a finite symmetry group Z_2^4 has cubic defect >= (1/8) log(466/441) at every size for beta a_4 >= 13, given the cited infrared bound: kernel plus finite symmetry cannot serve); Proposition R (4D Z_2 gauge theory at beta >= 4 fails the inequality of (CUB-SEED) at every size, a twin of the cubic entry only, given the standard Z_2 transfer setting); Proposition UNIQ (a gauge-invariant one-plaquette SU(2) action with the von Mises-Fisher kernel is a Wilson action, so the weight twin and the kernel twins have no common refinement and the twin test can only reject proofs from here on). NOTED: the U(1) twin is proved on the torus only given (BRIDGE) of the on-file audit; TWIN is a twin at one coupling only. STAYS OPEN: the crux; (BRIDGE); a proved failing Wilson-type member with finite plaquette couplings, longer loops or d = 5; the first lemmas of uniform STEP-1, (VIR-band) with TERM, and (W-par-LF) with (CORE).
