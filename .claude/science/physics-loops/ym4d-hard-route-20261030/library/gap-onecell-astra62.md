# Repo search

FINISH row 2070, based on `97fe59c4e`. Research text with unchecked hand proofs.
The target is row 2065, equation (12), on the calibrated Wilson SU(2)
trajectory. The target-specific prior file is absent at this pin.

The five searched refs were `origin/main` (`8b11ae2bb`), `pr/10114`
(`f76f6c649`), `pr/10133` (`89faef229`), `pr/10134` (`1e70c7211`),
and `pr/10141` (`c73ad7b17`). The Markdown and TeX searches gave these hits.

- `UV[- ]RATE`, the row name, `restricted cell factor`, and
  `interpolated boundary law` gave no hits. The one-cell search found
  `gates/arbitrary-boundary-moments-check.md` §§5–6 in the
  `su2-gauge-aligned-response-20261108` loop on main. Its (23) bounds a
  moment of the total chord energy on a deterministic set in one profile
  law. Its (24) bounds a joint event there. The other hit on all five refs
  bounds the error of a pulsed unitary in
  `docs/AUTONOMOUS_FINITE_RECORD_WINDOW_BOUNDED_THEOREM_NOTE_2026-10-14.md:200`.
- The pressure, bulk cancellation and seam searches find the Wilson gluing
  estimate on main. For doubling it gives the upper bound
  $\beta(192n^3-96n^2)(1-\bar a_n)$ at one bare coupling. The other
  seam hits concern gauge identities and background flux. Searches for
  `free_energy_volume_growth`, `HoldsAtAdmissibleParameters` and Wilson
  spectral-tail or truncation phrases gave no hits on the five refs.
  [Row 697, §1.5](gap-crux-restate.md#L145) ·
  [Seam count](gap-seed-check.md#L165)
- Mack–Petkova and SO(3) environment searches found the exact conditional
  sign law in main's research/mass-gap/library/gap-crux-restate.md, §4.4,
  and gap-seed-check.md. In this lane row 1345, (6), gives the same
  $3(q^4-1)\log 2$ rank term for coarse sign packets. Its environment
  retains relative fine signs. Row 1348, (18)–(19), supplies positive
  angular cubature. Row 859 sketches a decoder for a slice cycle at
  order-one coupling. Searches for periodic repetition of adjoint fields,
  a local minimizer, a box formula and Hopf cubature found no five-ref
  match for the conditional estimate below.
  [Row 697](gap-crux-restate.md#L286) · [Check](gap-seed-check.md#L179) ·
  [Row 1345](gap-blockstep2-astra62.md#L62) ·
  [Row 1348](gap-blockstep3-astra62.md#L257) · [Row 859](gap-brainstorm-max.md#L636)
- A search for a width-one strip moment, a strip action cutoff or a
  tree-coordinate penalty gave no five-ref hit. In the lane, row 1153,
  (23), gives $J_T\le C V_\perp b^{-3/16}\log^{3/4}(2+b)$.
  Row 1863, (6), bounds the exponential moment for any prescribed set
  of plaquettes. The growing-side argument uses both.
  [Row 1153](gap-solve6-astra62.md#L368) · [Row 1863](gap-weak-e2-astra62.md#L88)
- The task item names row 2065. The November 8 digest, §13, records that
  a healed and original history must have the same signed vacuum entry
  before cancellation. The nearest entry in the register is CA-III §9.5,
  which asks for the oscillation of two kept factors in an aligned
  thrown-back region. I found no assigned entry for the marked cubic
  integral of row 2065. [Prior search](prior/repo-search-2026-11-08.md) ·
  [Register](open-registry.md) · [Row 2065, (10)–(12)](gap-uvrate-astra62.md#L672)

## What carries over

**CITED.** Fix the release witnesses, reference level, $L,k_T,q$ as in row
2065. Put $b=b_K$, $h=L^{K-k_T}$, $n=mh$ and $Q=q^4$. Use normalized
Haar and $a_p=1-\operatorname{tr}(U_p)/2$. Set $F_b(n)=\log Z_b(n)$
and $\Phi_K=QF_{b_K}(mh)-F_{b_K}(qmh)$. Write
$$
 S_K(m)=\int_0^1\frac{p_{K,m}(t)-p_{K,qm}(t)}{t(1-t)}\,dt
       =\frac{\Xi_{K+1}(m)-\Xi_K(m)}{Qm^4}.
$$
Here $p$ is the probability of the chosen cell's fine-cutoff mark in
row 2065's mixture of the two restricted cell factors. On every admissible
$1\le m<h^5w_K$, (7), (8a), and (12) of that row give

$$
\left|S_K(m)-\frac{\Phi_{K+1}-\Phi_K}{q^4m^4}\right|
\le 7(1+L^{-32})h^{-32}.
$$

This is the bridge to the full Wilson fields. It holds for the straight
pins or the matched short face bridges of that row. The two bare
couplings are the actual release roots. Freeze corrections C11 and C12
govern the use of this scalar. [Row 2065](gap-uvrate-astra62.md) ·
[Rows 2048 and 2059, §0a](gap-crux-skeleton-combined.md#L76)

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex, give
the positive transfer trace in GL8. At fixed cutoff their ET8 assumes a
common coupling, matching nonwrapping energies and decay faster than
the domain count. ET9–ET10 then bound the wrapping tail. CA-III
§9.5 explicitly leaves the two kept factors' oscillation outstanding.
Tadeusz Bałaban's CMP 122b, Theorem 1, gives the CMP 119 density bounds
through one run whose couplings stay weak, including large fields.
The release's volume comparison has an extensive allowance on its
admissible table. Applying it at both actual roots requires the common
table described in row 1884 F7. The rate proved below uses the Wilson
pressure on its own finite tori.
[Index, ET8–ET10](sa-index/chunk-24.md#L118) ·
[Index, finite-reference obligation](sa-index/obligations.md#L145) ·
[Outline, GL8](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2313-L2336) ·
[Outline, ET8–ET10](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L26868-L26932) ·
[CA-III, §9.5](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L37667-L37696) ·
[Bałaban as quoted in CA-I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L4209-L4240) ·
[Bałaban source inventory](lit-balaban.md) ·
[Release readings, rows 1454 and 1884](gap-iaem-carbon-check-opus.md#L213)

## A larger set of sides for the full signed estimate

**PROVED.** Write $\lambda=\log(2+b)$. Define
$$
 u(b)=b^{-3/16}\lambda^{9/16},\qquad v_K=\max_{i=0,1}u(b_{K+i}).
$$
For all late $K$ and all admissible $h^5v_K\le m<h^5w_K$,
$$
 |S_K(m)|\le 2^{38}L^3h^{-2}+7(1+L^{-32})h^{-32}.                    \tag{1}
$$
The unrestricted U2 constant on $m\ge h^5v_K$ is $2^{38}q^4L^3$.
On $m\ge2^{38}h^5v_K$ it is $q^4L^3$. For row 2065's restricted
(11), (1) gives $C_I=Q[2^{38}L^3+7(1+L^{-32})]$ on the stated
range. The former threshold used
$w_K=\max_{i=0,1} b_{K+i}^{-3/16}\log^2(2+b_{K+i})$.
The ratio $v_K/w_K$ tends to zero.

*An action bound on width-one strips.* Row 1153, (23), already improves
the pressure input used in row 2065 to $b^{-3/16}\lambda^{3/4}$.
To gain a further logarithm, tile each transverse circle with intervals of
$s=\lfloor(b\lambda)^{1/4}\rfloor$ or $s+1$ vertices. Each transverse
side is at least $2(s+1)^2$. Use an even time $2\le t\le s$. For a
spatial box $B$ write $V_B=|B|$, and $V_\perp$ for the whole
spatial volume. Use the comb trees and observables $Q_e$ of row 1153,
(2). A spatial $Q_e$ is the chord from identity in the tree frame.
A temporal $Q_e$ measures the chord relative to its root temporal link.
Each is bounded by the sum of at most three rectangle chords, each on a
width-one strip of at most $s+1$ faces. That row also gives
$\mathbb E\sum_{e\in B}Q_e^2\le C V_B t s/b$ in the full Wilson law.
[Row 1153, comb and strip bound (2)](gap-solve6-astra62.md#L33)

For each prescribed strip $T$, row 1863, (6), gives
$\Pr(b\sum_T a_p>8(s+1))\le2^{3|T|/4}e^{-2(s+1)}
\le e^{-(s+1)}$. Its half-coupling operator comparison and trace
Hölder apply at each temporal period with the same transverse slice.
Ordinary Hölder over the four choices of time counts each face twice.
These steps require no equality between side lengths. A rectangle chord
is at most the sum of its face chords by cancellation of the interior
edges and the bi-invariant chord triangle inequality. Since the square
of a plaquette chord is $2a_p$, Cauchy–Schwarz gives a strip chord at
most $4(s+1)/\sqrt b$ off that exceptional event.
[Row 1863, (6)](gap-weak-e2-astra62.md#L88)

Declare a box good when every internal plaquette chord is at most
$\eta=\sqrt{128\lambda/b}$ and every $Q_e$ is at most
$\xi=12(s+1)/\sqrt b$. The one-face case of the same moment bounds
the first failure per face by $2^{3/4}e^{-16\lambda}$. There are at
most $6V_Bt$ faces and at most $12V_Bt$ prescribed strips. Since
$V_Bt\le(s+1)^4$, the bad probability is at most $b^{-8}$
eventually. The indicators used in the box integral are the plaquette
and link tests themselves. In particular each temporal link test is
preserved on exchanging the two slices and inverting temporal links.
The same half spatial weight is used at each end. This preserves
the self-adjoint kernel and the even-time holonomy inequality of row
1153. [Row 1153, entropy and holonomy bounds](gap-solve6-astra62.md#L53)

*Cost of this restriction.* In the entropy upper bound use the penalty
$C_0 b(\eta+\xi^2)\sum_e Q_e^2$. After removing the root holonomy
the good links have $|X_e|\le2Q_e$ in the identity chart. Row 1153's
pointwise product estimate bounds the error in a squared plaquette
curl by $C(\eta+\xi^2)\sum_{e\in p}|X_e|^2$. Thus the penalized
action dominates the same Gaussian action. Its determinant bound and
the binary entropy estimate cost at most
$C b^{-8}\lambda+(\log 2)/(V_B t)$ per site of the box. The expected
penalty per site is at most $C s(\eta+\xi^2)$ by the actual Wilson
second moment. On the lower side use row 1153, (22), which permits
every width $2\le s\le b^{1/2}$ and costs $C(\lambda/s+s^2/b)$.
The variable widths $s,s+1$, the independent tilings in the three
directions and the per-box determinants are exactly those used there.
The upper and lower errors together are bounded per site by
$$
 C\left(s\sqrt{\lambda/b}+s^3/b+\lambda/s+s^2/b+
                  b^{-8}\lambda+s^{-3}\right)
 \le C' E_b,\qquad E_b=b^{-1/4}\lambda^{3/4}.
$$
This comparison includes the mass of the bad boxes through their entropy.
[Row 1153, chart bound and (22)](gap-solve6-astra62.md#L365)

The one-face moment and Jensen give $\mathbb E q_p^2\le8/b$ for a plaquette chord
$q_p$. Row 1153's strip Jensen inequality bounds the mean squared
rectangle chord by $8(s+1)/b$. Squaring the sum of at most three
chords and counting at most $4V_Bt$ links gives
$\mathbb E\sum_e Q_e^2\le576V_Bt s/b$. For the four oriented chart
entries $x_l$ put $A=\sum_l|x_l|^2$. Telescoping their exponentials
and using $|e^x-1-x|\le|x|^2/2$ gives
$$
 \left|\prod_l e^{x_l}-1-\sum_lx_l\right|
 \le \tfrac12 A+\sum_{i<l}|x_i||x_l|\le 2A .
$$
Here $A\le16\xi^2$. Therefore $\tfrac12|(dX)_p|^2\le
a_p+(2\eta+32\xi^2)A$. Each link is in at most six plaquettes,
and $|x_l|\le2Q_e$. We may take $C_0=768$. Since
$\eta\le12\sqrt{\lambda/b}$ and $\xi^2\le576s^2/b$, the upper
penalty per site is at most $768\cdot576(12+576)E_b<2^{30}E_b$.
The bad-set and entropy terms are $o(E_b)$.

In the lower comparison of row 1153, (22), at most $64t(s+1)^2$
links per box are restricted. Indeed there are at most $6(s+1)^2$
boundary vertices, eight incident links per vertex and time, at most
$3(s+1)^2$ positive joining links per time, and one wrapping root.
Each required Haar ball of chord $b^{-1}$ costs at most $4\lambda$
in minus log mass eventually, since its mass is at least $c b^{-3}$.
Setting the restricted links to identity inside costs at most six per
link in the action $b\sum a_p$, by chord Lipschitz continuity. Each
crossing plaquette has four fixed or restricted edges and costs at most
four. There are at most six such plaquettes per joining link. The
Gaussian principal-coordinate restriction costs at most $6\lambda$
per omitted link eventually. Its three Schur eigenvalues before the
factor $b$ lie in $[c s^{-4},24]$ by row 1153. The logarithms of
their one-dimensional Gaussian mass factors, including the fixed Haar
density, have absolute value at most $2\lambda$ eventually. The
other lower errors in (22) are $O(s^2/b+s^{-3})=o(E_b)$.
Thus the lower cost per site is at most
$256(10\lambda+30)/s+o(E_b)\le2^{16}E_b$ eventually. Both pressure
errors per site are bounded by $2^{32}E_b$. These constants allow the
onset to depend on the absolute constants in the cited estimates.

For $J_t=2\log Z(t)-\log Z(2t)$, the Gaussian determinant and shell
sum of row 1153, (6), now give $J_t/V_\perp\le C(t^{-3}+tE_b)$
when $2t\le s$. At shell radius $l\ge1$ there
are at most $7l^2$ modes with at most six color-polarizations each.
Their frequency is at least $l/(s+1)$, by
$\sin(\pi y/2)\ge y$ on $[0,1]$ and
$\operatorname{arsinh} y\ge y/2$ on $[0,\sqrt3]$.
The series for the thermal factor is $2\sum_{\ell\ge1,\ \ell\ {\rm odd}}
e^{-\ell x}/\ell$. Use
$\sum_{l\ge1} l^2e^{-zl}\le16 z^{-3}$, which follows from
$(zl)^2\le8e^{zl/2}$ and $e^{z/2}-1\ge z/2$.
Also $\sum_{\ell\ge1}\ell^{-4}<2$. Since $(s+1)^3\le8V_B$, the total
thermal term is at most $2^{16}V_\perp/t^3$. The error from the two
pressure comparisons is at most $2^{34} V_\perp t E_b$.
Take $t$ even nearest $E_b^{-1/4}$, which satisfies $2t\le s$
and lies between $E_b^{-1/4}/2$ and $2E_b^{-1/4}$ eventually.
The spectral monotonicity of $J_t$ now gives
$J_T\le 2^{36} V_\perp u(b)$ for all $T\ge t$.
All sides $n\ge h$ exceed the spatial threshold and this time on the
late trajectory since $b=O(K)$. Doubling a side of length $T$
decreases the pressure per site by $J_T/(2TV_\perp)$. Double all
four sides in turn and sum over successive dyadic cubes. The total
excess over the limiting pressure $f_b$ obeys
$0\le F_b(n)-n^4 f_b\le2^{38} n^3 u(b)$, by the cofinality argument
in row 1154. The full cubic defect lies between zero and $q^4$ times
this excess. Thus throughout the original signed range one has
$$
 |S_K(m)|\le
   2^{38} L^3\,\frac{h^3}{m}v_K
                       +7(1+L^{-32})h^{-32}.
$$
This proves (1). Finally $u(b)/w(b)=[\log(2+b)]^{-23/16}\to0$
at both roots, which also bounds the ratio of the maxima.
[Row 1153, (6) and (23)](gap-solve6-astra62.md#L96) ·
[Check 1154, surface sum](gap-solve6-check-opus.md#L194) ·
[Row 1373, earlier use of (23)](gap-seed3-astra62.md#L210)

## The centre signs at a fixed physical side

There is a part of the vacuum comparison that can also be done at **every
fixed side**. Given the adjoint links $R$, integrate over the two central
lifts of every link. On the backgrounds specified below the logarithm of
this integral is a sum of functions of open boxes, plus $3\log 2$, up
to an error of at most $m^4h^{-32}$. The box size in **fine lattice
units** is fixed before $K$. This identifies the direct contribution
of the centre sum on a periodically repeated background. The two tori
in the Wilson integral still sample their own adjoint backgrounds.

**CITED.** Identity 4.4 of row 697 and its check disintegrate SU(2)
Haar into SO(3) Haar and independent uniform bond signs. The signed
plaquette trace of a reference lift is the coupling in the conditional
Ising gauge sum. The cochain rank on the four-torus is also on file.
Row 1178 uses dual face components and their plane pairings to detect a
nontrivial class. Row 1587 uses a necessary unmarked surface for two
different seam signs in an arc. Here the observable is the full periodic
log mass with the adjoint links fixed. The fixed-size box formula below
uses the actual signed couplings.
[Identity 4.4, checked](gap-seed-check.md#L179) ·
[Row 1178](gap-solve18-astra62.md#L61) · [Row 1587](gap-band-flux-tail-astra62.md#L84) ·
[Carbon's cochain count, §2.4](gap-crux-sketch-carbon.md#L154)

### Field domain and constants

Use $H=h$ or $H=Lh$, with the corresponding bare coupling $b$.
Write $n=jH,\ N=n^4$. In the remaining range $j=m$ or $qm$
and $j\le qH^5$ eventually since $w_K\to0$. Put
$$
 \sigma=\frac{11}{6\pi^2},\quad
 r=\max\{3,\lceil20480/\sigma\rceil\},\quad d=r+2,\quad M=2d+4 .
$$
In this section $M$ denotes a box side in vertices, unrelated to the
release calibration parameter. The full-tail slope gives $b\ge\sigma\log H$
eventually. Take the cutoff large enough that $n>4M$. Join two different
plaquettes if they are faces of one elementary three-cube. Each plaquette
is in four such cubes, each with five other faces. Thus the degree is at most
20. The count of connected $k$-sets through a root is at most $80^{k-1}$.
Use row 2065's rooted-tree encoding with this degree. A depth-first tree
walk has at most $4^{k-1}$ up/down words and at most 20 choices for each
new face. Its decoded set contains every discovered face.

Let $G_n$ consist of Wilson fields for which
$$
       \sum_{p\in D}a_p\le |D|/16
       \qquad(D\text{ connected},\ |D|=r).                              \tag{2}
$$
Write $\bar G_n$ for its projection to SO(3) links. This is a compact
measurable set since (2) consists of finitely many closed tests. Membership
says that **some** periodic lift passes. The conditional fibre sum will
integrate **every** lift of each such background.

**PROVED.** On the sides under consideration,
$$
 0\le-\log\Pr_b(R\in\bar G_n)\le j^4 H^{-32}.                          \tag{3}
$$
In row 1863, (6), a prescribed $r$-set satisfies
$\mathbb E_b\exp[(b/4)\sum_D a_p]\le2^{3r/4}$. Apply Markov's
inequality and the rooted count. The probability that (2) fails is at most
$6N\,80^{r-1}2^{3r/4}e^{-br/64}$.
Because $\sigma r/64\ge40$, its coefficient per fine site is at most
$H^{-36}/2$ eventually. Since $j^4H^{-32}\le q^4H^{-12}$, the
failure probability is at most $1/2$ eventually. The bound
$-\log(1-x)\le2x$ and the inclusion $G_n\subset\{R\in\bar G_n\}$
give (3). It also follows from (2) that every connected $D$ with
$|D|\ge r$ obeys $\sum_D a_p\le |D|/4$. Indeed, walk round a
spanning tree and split the walk into pieces of at most $r-1$ steps.
Extend each piece to $r$ faces inside $D$. There are at most
$2(|D|-1)/(r-1)+1\le4|D|/r$ pieces. This is the covering argument
of row 2065, now at a fixed radius and on the three-cube adjacency graph.
[Row 1863, (6)](gap-weak-e2-astra62.md#L90) ·
[Row 2065, (8a)–(8b)](gap-uvrate-astra62.md#L548) ·
[Calibrated slope, row 1453](sa-ym4-lean-trajectory-check-astra62.md)

### The open-box formula

For a cubical domain $X$ let $H_X(R)$ be its sign-averaged Wilson
weight at fixed adjoint links. Use all links and all full plaquettes of
$X$, normalized counting measure for the link signs, and free boundaries
on a box. Write $X(x,\epsilon)$ for the open-boundary box starting at
$x$ with $M-\epsilon_i$ vertices in direction $i$. Define
$$
 B_{b,n}(R)=
   \sum_{x\in\mathbb T_n}\sum_{\epsilon\in\{0,1\}^4}
       (-1)^{|\epsilon|}\log H_{X(x,\epsilon)}(R).                     \tag{4}
$$
Every term is intrinsic to $R$ on the indicated box. All sign sums
are finite and positive. In particular, (4) is one fixed local rule on
both tori and on both cutoffs, with $b$ an argument.

**PROVED.** Set $a=240e^{-b}$ and
$$
 D_r=24+\frac{12}{r}(1+16M^4).
$$
If $a\le1/2,\ 12Na^r\le1/2,\ n>4M$, then, for every $R\in\bar G_n$,
$$
 \left|\log H_{\mathbb T_n}(R)-3\log 2-B_{b,n}(R)\right|
       \le D_r N a^r .                                                  \tag{5}
$$
In particular the right side is at most $j^4H^{-32}$ on the full late
tail in (3). All constants are independent of the adjoint field.

*Sign sum.* Choose any lift of $R$ satisfying (2), solely for the proof.
Set $w_p=\operatorname{tr}(U_p)/2=1-a_p$. A change of link signs adds
a coboundary to the plaquette signs, in additive $\mathbb F_2$ notation.
Writing $v$ for the set of flipped plaquettes gives the exact formula
$$
 H_X(R)=2^{-\operatorname{rank}\delta_1(X)}
  \exp[-b\sum_{p\in X}a_p]\!
  \sum_{v\in\operatorname{im}\delta_1(X)}
           \prod_{p\in v}e^{-2b w_p}.                                  \tag{6}
$$
Each image element has the same number of preimages. In particular
negative $w_p$ retain their true weight in this sum.

Use temporarily all **closed** $v$, with an even count on every full
three-cube of $X$, and multiply each occupied plaquette weight by
$z\in[0,1]$. Call the resulting partition polynomial $C_X(z)$ and
its one-plaquette occupation probability $P_X^z(p)$. It has constant
term one. On a box the closed and exact sets agree. On a torus the
periods of a closed 2-cochain are its sums modulo two on the six
coordinate two-tori. Opposite translates have the same sum by adding
the intervening cube boundaries. Zero periods imply exactness.

Use the cubical cochain proof of row 1345. The six products of circle
classes evaluate to the six coordinate unit vectors on the two-tori.
For an interval the vertex difference maps onto all edge lists by
successive summation from its first vertex. Only the constant vertex
class survives. The same tensor-product argument gives no positive-degree
class on the box. Rank-nullity gives
$\operatorname{rank}\delta_1=E-V+1$ on a box with $V$ vertices and
$E$ edges, and $3N-3$ on the torus (four additional independent flat
link signs). These are the ranks used in (6).
[Row 1345, cube constraints and periods](gap-blockstep2-astra62.md#L90) ·
[Carbon, §2.4](gap-crux-sketch-carbon.md#L154)

*One closed component.* A component in the three-cube adjacency graph
is closed separately since all occupied faces of a three-cube belong
to one component. A component with fewer than $r$ faces lies in
a box of radius $r+1$ about any one of them. The lower corners of
neighbors differ by at most one in each coordinate, with periodic
lifts along a spanning tree. Since $n>4M$, this box admits a disjoint
translate of each coordinate two-torus, obtained by moving one of the
two transverse coordinates. Such a closed component has zero periods.
For a specified component $D$ of $k\ge r$ faces, erase it in the
all-closed gas. This is injective once $D$ is specified. Its weight
relative to the erased configuration is
$z^k\exp[-2b\sum_D w_p]\le (ze^{-b})^k$
by (2) and its extension to large sets. A union bound over a root and
the rooted sets therefore gives
$$
 \Pr^1_{\mathbb T_n}(v\ \text{is not exact})
  \le 6N\sum_{k\ge r}(80e^{-b})^k\le 12N a^r .
$$
Replacing $C_{\mathbb T_n}(1)$ by the exact sum in (6) costs at most
$24Na^r$ in its logarithm. This counts all sectors used in the auxiliary
sum and returns to the periodic SU(2) sector.

*Two local occupation probabilities.* Let $D(p)$ now denote the vertex
box of radius $d$ in maximum norm about the lower corner of $p$.
Take $X$ to be the torus or one of the boxes in (4) containing $p$.
Let $Y=X\cap D(p)$. It is an open rectangle in the lift through $p$
since $n>4M$. Sample the all-closed gases on $X,Y$ independently at
the same $z$. In the ambient plaquette graph take the union of their
occupied faces, extending a list by absence outside its domain.
For the component containing $p$, if present and of size less than $r$,
interchange the two colors on the component. All its faces and their
incident three-cubes in $X$ lie in $D(p)$. At these cubes the two
domains have exactly the same parity rule. Every occupied face meeting
one of the affected parity checks lies in this component. Thus the
exchange is a weight-preserving involution and reverses the difference
of the two occupation indicators at $p$.

For a component $D$ of size $k\ge r$, prescribe its faces and their
colors (first, second or both). Erase it in both gases. This preserves
the constraints in each domain and the prescribed data recover the
original pair. If a face has multiplicity $l_p=1$ or 2, then
$$
 \sum_D l_p w_p\ \ge\ k-2\sum_D a_p\ \ge\ k/2 .
$$
This is where the patch bound is needed. The ratio of pair weights is
at most $(z e^{-b})^k$, including at frustrated plaquettes.
The $80^{k-1}$ rooted shapes and $3^k$ color lists give
$$
  |P_X^z(p)-P_Y^z(p)|\le\sum_{k\ge r}(a z)^k
                         \le 2(a z)^r .                                \tag{7}
$$
This works at a free boundary as well as in the interior. It assumes
no smallness for the weights of individual short components.

*Local logarithms.* Differentiate the finite polynomial to obtain
$z(\log C_X)'=\sum_{p\in X}P_X^z(p)$. For
$v(p,Y)=\int_0^1P_Y^z(p)\,dz/z$, (7) gives
$$
 \left|\log C_X(1)-\sum_{p\in X}v(p,X\cap D(p))\right|
          \le \frac{2}{r}\,\#\{p\in X\}\,a^r .                         \tag{8}
$$
The integral is finite at zero by the polynomial formula. The auxiliary
$z$ turns on sign changes at a single cutoff. The requested integral
uses $t$ and the endpoint identity of row 2065.

*Counting the box boundaries.* Fix $p$. In the alternating sum over
all boxes in (4) containing $p$, the coefficient of the local value
$v(p,D(p))$ is one. Every clipped version has coefficient zero. To see
this, count in one coordinate first. An interval of $k=M$ or $M-1$
vertices that contains the projection of $p$ can clip at most one end
of the interval of $2d+1$ vertices of $D(p)$. For each proper clip
that still contains $p$, exactly one placement produces it at each
length. The number of placements giving the **whole** interval is
$k-(2d+1)+1$. Its difference between the two lengths is one.
A rectangular intersection specifies four such intervals. Their
placement counts multiply. The four differences therefore kill every
proper clip. The local function can depend arbitrarily on the data in
that intersection. The same count applied to a single plaquette assigns
its bare action coefficient one.

Finally $V=\prod_i k_i$ and
$E=\sum_i(k_i-1)\prod_{l\ne i} k_l$ on an open box. The mixed
difference of $E-V+1$ is $4-1=3$. The alternating sum of the
normalizations in (6) is consequently $-3N\log2$. The torus contributes
$(-3N+3)\log2$. This recovers the rank constant of row 1345, (6),
here after all fine link signs have been summed. There are at most
$6M^4$ plaquettes in each of the $16N$ boxes, and $6N$ on the
torus. Adding (8) at these places and the exact-sector correction gives
precisely $D_rNa^r$. Since $b\ge\sigma\log H$ and $\sigma r\ge2560$,
$D_r (240e^{-b})^r\le H^{-36}$ eventually. This proves (5).

### What cancels and what still depends on the side

**PROVED, including fixed $m$.** If $R\in\bar G_n$
and $R^\uparrow$ repeats it on the $qn$-torus, then $R^\uparrow\in
\bar G_{qn}$. To check (2), project any connected $r$-set down to the
small torus. It lies in a box of radius $r+1$. Projection is injective
there, and the repeated good lift has exactly the same actions. All open
boxes in (4) repeat as well. Hence, on those backgrounds,
$$
 \left|Q\log H_{\mathbb T_n}(R)-\log H_{\mathbb T_{qn}}(R^\uparrow)
              -3(Q-1)\log2\right|
       \le 2Q D_r N(240e^{-b})^r .                                     \tag{9}
$$
At the two successive cutoffs take **any** good adjoint background at each
one. The constant cancels. Their conditional sign defects differ in
absolute value by at most $2Q(1+L^{-32})m^4h^{-32}$ eventually.
The backgrounds at the two cutoffs can therefore be unrelated. Within
each volume pair the larger torus repeats the smaller background.

In fact the error in (9) is exponentially small in the fine side. Set
$k=\lfloor(n-6)/2\rfloor$. On the same backgrounds, for all late cutoffs,
$$
 \left|Q\log H_{\mathbb T_n}(R)-\log H_{\mathbb T_{qn}}(R^\uparrow)
                         -3(Q-1)\log2\right|
       \le 72 Q n^4(240e^{-b})^k
       \le 72 Q n^4 e^{-bn/6}.                                       \tag{9a}
$$
Indeed $k\ge r$ eventually and (2) already controls every connected
set of size at least $k$ by the $|D|/4$ bound. Compare each torus
directly to the free box of radius $k+2$ about the observed face.
Its width $2k+5<n$ makes the two free boxes and their signed weights
identical. In the exchange proof of (7) every component of size less
than $k$ fits with its incident cubes in that box. Hence the two
occupation probabilities on the tori differ by at most $4(az)^k$.
Integrating over $z$ and summing over $6Qn^4$ faces costs at most
$24Qn^4 a^k/k$. For the exact-sector correction, a closed component
with nonzero period meets every one of the $n^2$ parallel coordinate
two-tori of that orientation, hence contains at least $n^2$ faces.
This is row 1178's plane argument. The deletion proof after (6) thus
costs at most $24n^4 a^{n^2}$ on the small torus and
$24Qn^4 a^{(qn)^2}$ on the large one. The bare actions cancel.
Combining these bounds proves the first inequality. Eventually
$a\le e^{-b/2}$ and $k\ge n/3$, which gives the second.
[Row 1178, plane count](gap-solve18-astra62.md#L61)

For the independently integrated tori define
$$
 Z^{\rm ad}_{b,H}(n)=
    \int_{\bar G_n}\exp B_{b,n}(R)\prod_e dR_e,\qquad
 \Phi^{\rm ad}_{K}(m)=Q\log Z^{\rm ad}_{b_K,h}(mh)
                          -\log Z^{\rm ad}_{b_K,h}(qmh),                \tag{10}
$$
where $dR_e$ is normalized Haar on SO(3). Equation (3) removes a
nonnegative logarithm of size at most $e_j=j^4H^{-32}$ from the full
mass. By (5) the remaining logarithm differs from
$3\log2+\log Z^{\rm ad}_{b,H}(jH)$ by at most $e_j$.
The total signed error lies in $[-e_j,2e_j]$.
On the two volumes the common factor is $Q e_m=e_{qm}$. Subtraction
uses the width three of this interval. Thus
$$
 \left| S_K(m)-
       \frac{\Phi^{\rm ad}_{K+1}(m)-\Phi^{\rm ad}_{K}(m)}{Qm^4}\right|
       \le 10(1+L^{-32})h^{-32}.                                       \tag{11}
$$
The bound includes all omitted large fields. It retains the condition
that the adjoint background admits a periodic lift passing (2).
Removing that global condition would change the sum over sectors.
Equation (9) controls a fixed background and its repetitions. Equation
(10) integrates independent adjoint links over the large torus, including
backgrounds which differ between the $Q$ copies. Their contribution
is the part left in (11).

## A finite adjoint sum for the missing lemma

**CITED.** The angular cubature is due to row 1348, (18)–(19), checked
in row 1350. We use its positive rule at higher degree for the two
cutoffs together. Row 1345, (5) and (10), already controls coarse sign
packets. Its environment retains relative fine link signs. Equation (5)
of the present note integrates the signs on **all** fine links at a given
adjoint field. Mack and Petkova are credited for the centre method in
row 697, §4.4. The rooted face count and the pure, unfrustrated sign
estimate have a predecessor in the lane's estimate (Z).
[Rows 1345 and 1347](gap-blockstep2-astra62.md#L36) ·
[Row 1348](gap-blockstep3-astra62.md#L257) ·
[Check 1350, §3](gap-blockstep3-check-opus.md#L114) ·
[Pure sign estimate (Z)](gap-z2parity-astra.md#L391)

**PROVED from that rule.** For the pair $K,K+1$ choose
$$
 D=\lceil12\max(b_K,b_{K+1})\rceil+
       \lceil\log_2(24(Lh)^{40})\rceil,\qquad k=3D+1 .
$$
Use row 1348's uniform phase pairs $0\le s,t<2k,\ s=t\bmod2$ and
$\lceil k/2\rceil$ positive Gaussian nodes for the uniform radial
variable $x\in[0,1]$. The two complex coordinates of a unit quaternion
are $\sqrt{x}\,e^{\pi\mathrm{i}s/k}$ and
$\sqrt{1-x}\,e^{\pi\mathrm{i}t/k}$.
Call the rule $\nu$. It integrates each real polynomial of degree
$6D$ on a link. Adding $k$ to both phase indices pairs every node
with its negative at the same weight. Its pushforward $\bar\nu$ to
SO(3) therefore has $k^2\lceil k/2\rceil$ nodes, of order $K^3$
by the calibrated slope. Use the **same** alphabet for all four
masses of this adjacent comparison.

Here we can keep the exact exponential Wilson factors at these nodes.
For any plaquette couplings $0\le c_p\le\max(b_K,b_{K+1})$, let
$Z^\nu(c)$ denote their partition with product $\nu$, and
$Z(c)$ the corresponding Haar partition. Per plaquette the positive
polynomial $e^{-2c_p}\sum_{i=0}^D[c_p(1+w_p)]^i/i!$ has multiplicative
remainder in $[1,1+2^{-D}]$ by row 1348, (18). The product has degree
at most $6D$ in each link. Its integral is exactly the same for the
two measures. Each exact log mass lies in the interval from this common
polynomial log mass to that value plus $6N2^{-D}$. Thus
$$
       |\log Z^\nu(c)-\log Z(c)|\le 6N2^{-D}\le e_j/4 .                 \tag{12}
$$
This is uniform in the four volumes, with $H$ and $j=n/H$ as above.

The test (2) can still be used at the nodes. To check its probability
under the discrete Wilson law, compare **positive mass ratios** before
any test is imposed. For a prescribed $r$-set the numerator with the
factor $\exp[(b/4)\sum_D a_p]$ has couplings $3b/4$ on that set and
$b$ elsewhere. Apply (12) separately to its numerator and denominator.
The discrete moment is at most $e^{12N2^{-D}}2^{3r/4}$.
Here $N\le q^4 H^{24}$, so the extra factor is at most two eventually.
The strict power margin $40>36$ in (3) absorbs it and gives the same
bound $e_j$ for the log loss. In particular no quadrature assertion
about an indicator at a discontinuity enters this step.

Define
$$
 \mathcal Z_{b,n}^{[K]}=
     \sum_{R\in\operatorname{supp}(\bar\nu)^{E(\mathbb T_n)}
                         \cap\bar G_n}
       \left(\prod_e\bar\nu(R_e)\right)\exp B_{b,n}(R),\qquad
 \mathcal P_{b,H}^{[K]}(m)=
       Q\log\mathcal Z_{b,mH}^{[K]}-\log\mathcal Z_{b,qmH}^{[K]} .       \tag{13}
$$
Everything in the sum is specified by the two bare roots and the local
finite sign sums (4). The test for a good periodic lift is finite too.
A link node and its negative are both in the cubature, so every sign in
(6) is still integrated with its correct conditional probability.
By (3) in the discrete law, (5), and (12), the error from the full
$\log Z_b(n)$ to $3\log2+\log\mathcal Z_{b,n}^{[K]}$, taken as
full minus approximate, belongs to $[-5e_j/4,9e_j/4]$.
The interval has width $7e_j/2$. Write
$\Delta\mathcal P^{[K]}(m)=\mathcal P_{b_{K+1},Lh}^{[K]}(m)
                         -\mathcal P_{b_K,h}^{[K]}(m)$.
Using row 2065's bridge one last time gives
$$
 \left|S_K(m)-\frac{\Delta\mathcal P^{[K]}(m)}{Qm^4}\right|
       \le \frac{21}{2}(1+L^{-32})h^{-32}.                             \tag{14}
$$
For the unrestricted $(\Phi_{K+1}-\Phi_K)/(Qm^4)$ the constant in
(14) is just $\tfrac72(1+L^{-32})$.

### Getting the six period bits from local adjoint data

**PROVED.** In (10) and (13) one may replace the search for a good periodic
lift by finite local tests and six parity bits. This matters on the
non-repeated large torus, where the bits must be evaluated on its own
field. Here is an explicit rule, including ties at cubature nodes.

Fix a section for the link lifts, for example the quaternion whose first
nonzero real coordinate is positive. Write $U^0$ for this link field.
Give a plaquette a color consisting of its orientation and its lower
corner modulo $P$ in each direction. Take $P$ to be the least power
of $L$ greater than $4M$. Eventually $P\mid H$, so the colors
agree on all covers. Fix lexicographic order on the finite color set.
In the free box $D(p)$, minimize
$$
       \sum_{u\in D(p)} [\,1-(-1)^{c_u}\operatorname{tr}(U^0_u)/2\,]
$$
over binary **closed plaquette cochains** $c$. Here $u$ ranges over
plaquettes and $U^0_u$ is their holonomy. Break ties by minimizing,
in color order, the vector of counts of ones in $c$. All faces in
this box have different colors. Record the bit $c^\#_p$ at $p$.
Apply the following three tests to the resulting bits.

1. The six bits on each three-cube have even sum.
2. The actions $1-(-1)^{c^\#_p}\operatorname{tr}(U^0_p)/2$ satisfy (2).
3. The sum of $c^\#$ modulo two on one coordinate two-torus of each
   of the six orientations is zero.

Call the resulting set $\mathcal A_n$. The first two tests have bounded
range in fine units. In the second test each connected $r$-set has
radius at most $r$, and its bits read boxes of radius $d$. Test 3 is
the only nonlocal test. Tests 1 and 3 give $c^\#=\delta_1 s$ for a
periodic link sign field $s$. By test 2 that lift passes (2). Thus
$\mathcal A_n\subset\bar G_n$ for all backgrounds.

For the reverse probability estimate use (2) with $1/128$ in place
of $1/16$. Denote its projection by $\bar G_n^-$. The same Markov
bound has $e^{-br/512}$ in place of $e^{-br/64}$. The chosen $r$
gives $\sigma r/512\ge40$. Thus (3) holds for $\bar G_n^-$, also
with the bounded moment multiplier for cubature in (12).

Take a lift $U$ witnessing $R\in\bar G_n^-$. It has
$\sum_D a_p\le |D|/32$ on all connected $D$ of size at least $r$,
by the tree covering. Minimize the action and then the color counts on
the whole torus over **all closed** cochains relative to $U^0$.
Subtract the cochain of the chosen lift $U$ modulo two. The difference
is the set of flips relative to $U$. Removing any of its components is
feasible. Minimality implies $\sum_C w_p\le0$ on each nonempty flip
component $C$, where $w_p=1-a_p$ in $U$. Thus $|C|\le\sum_C a_p$,
and every such $C$ has fewer than $r$ faces. They are all exact by
the zero-period argument. In particular the global minimizer is an exact
cochain relative to $U^0$.

Fix $p$ and form the union of the global and box minimizers' flips,
both measured relative to $U$. If its component at $p$ has size
at least $r$, deleting the whole component in both domains strictly
lowers the sum of their actions, by the multiplicity inequality in (7).
This contradicts their separate minimalities. On a smaller component the
swap in (7) is feasible. It preserves total action, so each swapped
list must still minimize its own action. If the two lists differ there,
some color count changes because every face of this component has a
different color. The two count vectors change by opposite nonzero vectors.
One lexicographic objective then decreases, also impossible. This uses
counts relative to $U^0$ in both domains. Thus $c^\#_p$ is the global
minimizer's bit for every $p$.

It remains to check the action test on these bits. For a connected
$r$-set $T$, form $T'$ by adding every global flip component which
meets $T$. It is connected. The total size of the added components,
including any overlap with $T$, is at most $\sum_{T'}a_p\le |T'|/32$.
Hence $|T'|\le32|T|/31$. Each complete component has lower or equal
action after flipping it. Nonnegativity then bounds the new action on
$T$ by its new action on $T'$, hence by $|T'|/32\le |T|/31$.
This passes (2). We have proved
$$
                   \bar G_n^-\subset\mathcal A_n\subset\bar G_n .
$$
Use $\mathcal A_n$ as the summation domain in (13) from now on.
The bounds (3), (5), (11) and (14) retain their constants. The six
parities implement the periodic SU(2) sector. Their probabilities
under the independently summed adjoint weights are still part of (16).

### On which sides the six bits can be dropped

**PROVED.** Let $\mathcal Z_{\rm loc}$ be (13) with only tests 1 and 2,
and write $\Delta\mathcal P_{\rm loc}^{[K]}$ for its adjacent cubic
difference. On the full range of (14),
$$
 \left| S_K(m)-\frac{\Delta\mathcal P_{\rm loc}^{[K]}(m)}{Qm^4}\right|
 \le (1+Q^{-1})\frac{\log64}{m^4}
                       +14(1+L^{-32})h^{-32}.                          \tag{15}
$$
Thus whenever $m\ge h^{1/2}$, the six global bits can be omitted from
the missing comparison at the required rate. At fixed $m$ formula
(14) keeps their true contribution.

To prove this, denote by $\mathcal Z_\alpha$ the positive adjoint
sum with period vector $\alpha\in\mathbb F_2^6$ and tests 1 and 2.
The $\alpha=0$ term is exactly (13) with $\mathcal A_n$. Choose a
closed representative $\tau$ of $\alpha$ and insert its signs into
the Wilson plaquette factors. On the domain of $\mathcal Z_\alpha$,
the cochain $c^\#+\tau$ is exact. It therefore gives a reference link
lift for the *twisted* action whose signed deficits pass (2). After
that choice (6) again sums over exact flips on the torus. On each open
box $\tau$ is exact and can be absorbed by changing link signs.
Thus the very same $B_{b,n}$ in (4) occurs. The proof of (5) uses
only the deficits and the allowed cochains. It gives
$e^{3\log2-e_j}\mathcal Z_\alpha\le Z^\nu_\tau$.
The comparison (12) applies to twisted masses since the argument
$w_p$ of a positive polynomial can be replaced by $(-1)^{\tau_p}w_p$.

Row 1345, (7), with the deleted set empty, gives $Z_\tau\le Z_0$
for the Haar Wilson masses, even for deterministic plaquette signs.
Combine this with (12) and the upper error $9e_j/4$ for the untwisted
mass above. The result is
$$
     \mathcal Z_\alpha\le e^{(7/2)e_j}\mathcal Z_0,\qquad
     0\le U_j:=\log(\mathcal Z_{\rm loc}/\mathcal Z_0)
                        \le\log64+\tfrac72 e_j .
$$
The subscript 0 on $\mathcal Z_0$ here denotes the zero period sector.
The unrestricted physical partition in the comparison is $Z_0$.
At one cutoff $Q U_m-U_{qm}$ belongs to
$[-\log64-\tfrac72 Qe_m,\ Q\log64+\tfrac72 Qe_m]$.
Subtract the interval at the other cutoff, divide by $Qm^4$ and
apply (14). This proves (15). For the unrestricted Wilson increments
the $h^{-32}$ coefficient in (15) is $7(1+L^{-32})$.
[Row 1345, signed deletion (7)](gap-blockstep2-astra62.md#L71) ·
[Check 1347](gap-blockstep2-check-opus.md)

## The missing lemma

**GUESSED, open.** Fix the release witnesses, the admitted reference
level, $k_T$ and $q$ before choosing $K$. Prove that there are
$C_{\rm ad}<\infty$ and $K_0$ depending only on these data such
that, for every $K\ge K_0$ and every integer $1\le m<h^5v_K$
with $\ell=mL^{-k_T}$ admissible,
$$
                   |\Delta\mathcal P^{[K]}(m)|
                      \le Q C_{\rm ad}\,m^4h^{-2}.                     \tag{16}
$$
In (16) the second torus in each difference has independently summed
links. The global test in (13) is part of the statement. Equations
(1) and (14) show that (16) suffices. A full U2 constant on the
late tail would then be
$Q\max\{2^{38}L^3,\ C_{\rm ad}+\tfrac72(1+L^{-32})\}$. Conversely
U2 and the same error give (16) with
$C_{\rm ad}=C_U/Q+\tfrac72(1+L^{-32})$. If a finite set of earlier
admitted cutoffs must also be covered, enlarge the rate constant by
taking its maximum with $12Q\max_K h^6(b_K+L^4b_{K+1})$ on that set.
Indeed $-12bn^4\le F_b(n)\le0$ by the plaquette count and
$0\le a_p\le2$.

**ARGUED.** A proof by cancellation of the box terms in (4) would
need an estimate after the adjoint fields have been integrated.
Periodically repeated fields make every such term repeat exactly.
The independent large torus in (13) also contains different fields
on its $Q$ subboxes. Its positive mass includes their correlations.
Equation (16) gives the size to which their contribution must be
compared across the two actual bare couplings.

## Summary

- **PROVED by hand.** The full signed estimate holds on
  $h^5v_K\le m<h^5w_K$, with (1) and all Wilson fields included.
  The unrestricted U2 bound holds on every $m\ge h^5v_K$.
- **PROVED by hand.** For each good adjoint background the centre-sign
  contribution to its periodic-cover defect equals $3(q^4-1)\log2$
  with the error in (9a). This constant cancels across cutoffs. On the
  actual separately integrated tori, (14) gives an error at most
  $\tfrac{21}{2}(1+L^{-32})h^{-32}$ for the signed integral after
  reduction to the finite adjoint sum. The large-field mass is included
  in this bound. Six binary periods suffice for the global test, and
  (15) allows all six to be dropped for $m\ge\sqrt h$.
- **OPEN.** Equation (16) is the remaining bound, including at fixed
  $m$. The independent adjoint sums have not been compared at that
  rate. The arguments here have no independent check. No computation
  was used as a proof step and no Lean or numerical run was made.

RESULT: Partial. Row 2065's (12) and (11) hold on the larger growing-side range (1). At fixed side, (9a) controls the microscopic centre signs under periodic repetition. The adjoint comparison (16), full M2b on calibrated SU(2), and the Clay mass gap remain open.
