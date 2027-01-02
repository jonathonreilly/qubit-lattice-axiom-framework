# Repo search

Row 2072 starts from `303e2e540`. The search covers `origin/main` and
`pr/10114`, `pr/10133`, `pr/10134`, `pr/10141`. The first terms are
`CUB-SEED`, `net slab stiffness`, `dressed slab`, `reflected.midpoint`
and `calibrated cubic defect`. The row-specific prior note is absent.

The narrow search gave no hits. A broader search used Schrödinger
functional, vortex free energy, helicity modulus, finite-volume mass gap
and cubic defect. Method searches included boundary charge sectors,
pinned character expansion, Casimir moment, wall holonomies, independent
planes, relative frames, private corners, annular kernels and boundary
oscillation. I also searched this lane and read
`library/prior/repo-search-2026-11-08.md`.
Its carrier oscillation concerns created histories. The registry's
source-use M4 concerns marked derivatives. Neither owns this exit.
The five refs above resolved, in order, to `8b11ae2bb95e`, `f76f6c649cff`,
`89faef229ff6`, `1e70c7211a2c` and `c73ad7b177d9`. Broad searches
were capped and the targeted relative-frame and private-corner searches
gave no matching exit.

- **CITED.** Row 714, `research/mass-gap/library/prior/gap-fullread-1.md`
  §8 on main, records the theorem of Lüscher, Narayanan, Weisz and Wolff.
  Their Abelian background minimizes the lattice action up to gauge under
  their hypotheses on the angles and box. Their coupling reads the
  Schrödinger functional. Row 720, `research/mass-gap/library/gap-phys-seed.md`
  §2, Q6, writes the fixed-wall matrix element of the periodic transfer
  operator. It labels its flux interpretation GUIDE. It gives no bound on
  the untwisted trace from that element.
- **CITED.** `docs/GAUGE_WILSON_LOCAL_OBSERVABLE_FINITE_REGION_PW_APPROXIMATION_BOUNDED_THEOREM_NOTE_2026-09-07.md`
  on main keeps boundary charges in a local SU(3) Hamiltonian approximation.
  On PRs 10114/10133,
  `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/REVIEW_HRP.md`
  §6 closes a four-step trace in its arithmetic design. Row 733,
  `research/mass-gap/library/gap-kappa-order.md`, proves a small-coupling
  Pfaffian twist inequality. These use different insertions. On main,
  `research/mass-gap/library/gap-ds-gauge.md` (W) uses one-link boundary
  couplings in Hamming distance. Row 1912 gives its weighted block form.
- **CITED.** Rows 899/901 use the electric direction as transfer time.
  The top-wall centre flip reads exactly $1-2w_{\rm odd}$. That prior
  result measures only the centre parity. See `library/gap-wall-assume-max.md`,
  Lemma W1-t, and its check. Row 1656, `library/gap-newmath-astra62-max.md`,
  stage 12, computes the omitted-plaquette variance at a three-orientation
  tree endpoint. Here the reference consists of two perpendicular planes.

## Inputs and result

- **CITED.** Row 2064 defines the transverse pass band and the opposite
  flat-wall move. Row 2067 integrates every released coordinate with its
  inherited weight. Its (4) is the difference of two midpoint averages of
  one-wall curvature. Its (7) is open. The present question concerns the
  Hessian of the reached parent with full outer pins. Row 2071 owns
  the running step. See
  `library/gap-net-screen-astra62.md` and `library/gap-p4-slab-astra62.md`.
- **CITED.** Rows 1930/1932 identify the cubic consumer. Row 2048 §0a,
  C6/C12/C15, fixes the carry and frequency requirements. Rows 1912/1916
  reach 11/25 at fixed coupling with polymer radius 1/64, two planar
  periods at least 10 and the others at least 6. Rows 2016/2017
  reach 123/250 on their eight-square family and 1/2 with planar
  periods at least 14 on the specified family. Rows 1957/1964 distinguish
  an effective-action ball from control of the twist. Those results do
  not convert the measured stiffness into the calibrated cubic defect.
- **CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex, give
  GL8 in `YM4_sketch_500.tex`, lines 2313–2335. “Using cyclicity of the
  trace” yields the periodic partition function. Lines 32486–32490 leave “any
  mass-gap estimate” separate. See index chunks 02 and 30 and
  `library/sa-index/obligations.md`. CA-III, lines 108223–108249, uses
  a crossing-cumulant bound or a mass gap as an infrared input. CA-I,
  lines 4210–4233, quotes Tadeusz Bałaban's ultraviolet stability theorem
  with all effective couplings in its small interval. See
  `library/lit-balaban.md` §3. The account files are
  `theorem_0_complete_account_raw_{I,II,III}.tex` at `31a47c543775`.

Write $Z_{\beta,\gamma}(d)$ for the untwisted Wilson partition function
on a four-torus with $d$ links on each side. At a fixed paired coupling
$\beta$, define the cubic defect at mixed coupling $\gamma$ by

$$
 \Phi_\gamma(d;q)=q^4\log Z_{\beta,\gamma}(d)
                        -\log Z_{\beta,\gamma}(qd).
$$

The isotropic case has $\gamma=\beta$. On that Wilson slab, (1) determines the total
wall Casimir from the prescribed curvature. On six-orientation
anisotropic Wilson tori, (9) and (13)–(15) give explicit cubic exits.
For isotropic calibrated SU(2), the remaining estimate is (11) from
$v_{\rm paid}$ to $\beta_j$. This is research text and grants no status.

## Model test fixed before the proof

Fix the Wilson volume normalization of the flat electric move. Use
`q = 256`, enlargement `C = 4`, exit threshold `1/8` and reference
seed budget `1`. Reserve an additional unit for the carry. Fix an even
base side at least four before refining. The test uses base side four.

Test independent SU(2) gauge planes in the time–electric orientation on a
four-torus. Give a plaquette the central Poisson density with spin-label
coefficients \(r^l\), for labels \(l=0,1,\ldots\). Take
\(r^{4^2}=1/258\) and \(1/257\), in two runs. Test both the normalized
curvature against 1/8 and the actual untwisted cubic defect against 1.
The second point tests the boundary of the premise. An upper bound at
most 1 passes the seed test. A lower bound above 1 at a point satisfying
the premise refutes this model implication. An interval crossing 1 is
inconclusive. The interacting four-dimensional theory has the other five
plaquette orientations. This test makes no comparison to their weight.

**GUIDE (exact intervals).** Write $n=4$, $u=r^{n^2}$ and $t=u^{16}$.
One plane has torus sum $1/(1-u)$. Its cylinder with wall holonomies
$g_-,g_+$ has sum $\sum_{l\ge0}u^l\chi_l(g_-)\chi_l(g_+)$.
Here $l$ is twice the spin. The torus sewing formula is from rows 720,
879 and 1656 (see `library/gap-newmath-astra62-max.md`, stage 10).
The two-wall read and its normalization are given below. The positive
plaquette density is $(1-r^2)/(1-2r\cos\theta+r^2)^2$. Differentiate
$r/(1-2r\cos\theta+r^2)$, the generating series for $r^{l+1}\chi_l$.
Its constant character coefficient is one.

The flat-wall average of $l(l+2)/3$, with weights $(l+1)^2u^l$,
is $4u/(1-u)^2$. Indeed the sums of $d^2u^{d-1}$ and $d^4u^{d-1}$
are $(1+u)/(1-u)^3$ and $(1+u)(1+10u+u^2)/(1-u)^5$.
Apply $u\,d/du+1$ repeatedly to the geometric series to get them.
Thus $H=2n^2u/(1-u)^2$. With $B(t)=-\log(1-t)$, the cubic defect is
$(4n)^2[q^4 B(t)-q^2 B(t^{q^2})]$. Integrating $1/(1-s)$ from zero
to $t$ gives $t\le B(t)\le t/(1-t)$. Monotonicity places the defect
between $(4n)^2(q^4-q^2)t$ and $(4n)^2q^4t/(1-t)$.

| $u$ | exact $H$ | $H\le1/8$ | interval for the untwisted defect |
|---|---:|---|---|
| $1/258$ | $8256/66049$ | yes | $(2^{-90},2^{-87})$ |
| $1/257$ | $257/2048$ | no | $(2^{-90},2^{-87})$ |

The exact rational test is `ym4d-exit/guide.py`. Both interval checks
passed. The first point satisfies the implication. The second already has
a seed above the stiffness threshold. These are upper and lower bounds
on the actual model defect. They give no bound on a supremum over other
actions, rough pins or cutoffs. The hand proofs below use no run output.

## What the stiffness controls on an ordinary Wilson slab

**PROVED (hand proof, SU(2)).** Use the homogeneous Wilson action at any
finite $\beta\ge0$. Take a full slab of physical height $T$, electric
circumference $S$ and transverse area $A$. Take integer lattice sizes,
with at least two height steps and three steps in every periodic
spatial direction. The flat tangential links on each time wall are one, except in
the electric direction. Those links are $\exp(\mp aTEi/2)$, in the unit
quaternion convention. All interior links are integrated. This is the
ordinary one-parent flat-wall read of rows 2064/2067 after releasing its
interior faces. Fubini permits their dressed coordinates. The statement
uses neither a conditioned rough midpoint nor a spatial-density limit.
Set $b=ST/2,\ V=STA,\ H=-(\log Z_{\rm wall})''(0)/V$, with the derivative
in $E$. In particular $V/b^2=4$ on a cube.

Regard the *electric spatial direction* as transfer time. Its slice has
two independent global SU(2) rotations, one at either time wall. Write
$p_{lm}$ for the fraction of the untwisted **slab trace** in their
spin-$(l/2,m/2)$ subspace. Define $c_l=l(l+2)/3$. Then

$$
 p_{lm}\ge0,\quad \sum p_{lm}=1,\quad p_{lm}=0\ \ (l+m\ {\rm odd}),
 \qquad \frac{V}{b^2}H=\sum_{l,m}p_{lm}(c_l+c_m).                 \tag{1}
$$

In particular on an ordinary cube,

$$
 p_\partial:=1-p_{00}\le 2H,\qquad
 1-4H\le Z_{\rm wall}(g_-,g_+)/Z_{\rm wall}(1,1)\le1 .           \tag{2}
$$

Here $g_-,g_+$ are **any** two wall holonomies around the electric circle.
Haar averaging them independently retains the fraction $p_{00}\ge1-2H$.
At $H\le1/8$, at least $3/4$ of the slab trace survives. The bound
counts all nontrivial wall representations, including centre-even ones.

**Proof.** On one electric slice keep the links in the height and the
two transverse directions. Omit frozen transverse links on the two
end walls. The Hilbert space before gauge averaging is their product
Haar $L^2$. Let $M$ multiply by the product of Wilson weights of
plaquettes within the slice. Let $D$ convolve each free link with its
one-plaquette Wilson weight. It is positive and trace class. For one
link GL3 in the outline, lines 2195–2243, gives the eigenvalues as
positive Bessel coefficients with factorial decay and multiplicity
$(l+1)^2$. At zero coupling it projects onto constants. Finite tensor
products preserve these facts. Denote by $P$ the normalized average
of vertex rotations at the interior sites. Squaring the average gives
the same average by Haar invariance. Inversion makes it self-adjoint.
Thus $P$ is the orthogonal projection to interior gauge invariants.
Use

$$
                  D_{\rm wall}=P M^{1/2}D M^{1/2}P .
$$

This operator is positive and trace class. A pair of rotations constant
on the separate end walls preserves all frozen transverse links. Its
unitary action $U$ commutes with $P,M,D$. For $D$ this uses the
central one-link weight and Haar invariance at both endpoints.

To see the trace identity, call the electric links between successive
slices $k_x$. At a free edge $e=xy$ the crossing plaquette compares
the first slice link with $k_x U'_e k_y^{-1}$ on the next slice.
Inverting that comparison leaves its Wilson weight unchanged. Integrate
the interior $k_x$ to get $P$. The two fixed values of $k_x$ on
the walls give $U$ at that step. A crossing face lying wholly within an
end wall has trivial holonomy. Multiplying the kernels shares each
within-slice weight between its two neighbours. Closing the electric
circle takes the trace. Equivalently take the trace of two
Hilbert–Schmidt kernel factors by integrating their product.
With $s=S/a$ steps, the inserted rotation is the product around the
circle. Thus for arbitrary end holonomies the ratio to the identity is

$$
 \frac{\operatorname{Tr}\big(D_{\rm wall}^{\,s}U(g_-,g_+)\big)}
      {\operatorname{Tr}D_{\rm wall}^{\,s}}
   =\sum_{l,m} p_{lm}\,
              \frac{\chi_l(g_-)}{l+1}\frac{\chi_m(g_+)}{m+1}.       \tag{3}
$$

One may distribute each holonomy over the steps by taking an $s$-th
root, or put it on one seam. The identity denominator is a strictly
positive integral. Each positive eigenspace of the compact transfer
operator is finite dimensional and invariant under the wall rotations.
Decompose for the first wall into irreducibles and their multiplicity
spaces. Unitarity gives invariant orthogonal complements. By
commutation and Schur's lemma the second wall acts on the multiplicity
spaces. Decomposing there gives the product representations. Taking
its ordinary trace proves (3), with probabilities proportional to
eigenvalue to power $s$ times dimension, counted with multiplicity.
The series converges absolutely since normalized characters have
modulus at most one. A common central minus sign on all vertices fixes
every link. The interior part acts as the identity on $P$. Thus the two
wall centre signs together act trivially, which gives the parity in (1).

For the prescribed move the two holonomies have angles $-bE,+bE$.
The normalized character at angle $\theta$ averages the phases with
integer frequencies $-l,-l+2,\ldots,l$. This follows by expanding
$\sin((l+1)\theta)/\sin\theta$ as a geometric sum. The frequencies
have mean zero. Summing $(2k-l)^2$ from $k=0$ to $l$ gives mean
square $c_l$. On a product representation the two frequencies are
independent in the normalized trace. Their difference has mean square
$c_l+c_m$. The ratio in (3) is therefore a cosine average. It is smooth
at zero by differentiation of a finite-dimensional integral over a
compact group. Apply Fatou to $2(1-\cos(\theta k))/\theta^2$ first.
It gives a finite second moment. The upper bound $k^2$ then permits
dominated convergence and gives equality. The first derivative is zero,
so the log has the same second derivative as the normalized ratio.
This proves (1), with its sign and its physical units.

The least cost $c_l+c_m$ for a permitted nontrivial pair is two.
Two odd labels cost at least $2c_1=2$. A nonzero even label costs
at least $c_2=8/3$. This proves the first inequality in (2).
The trivial pair contributes one to its normalized character, and
all other products lie in $[-1,1]$. This proves the second pair of
bounds. Haar averaging a nontrivial irreducible rotation gives zero,
since its range would consist of invariant vectors. This proves the
assertion about the projection.

**CITED.** Rows 899/901, `library/gap-wall-assume-max.md`, Lemma W1-t,
and its check already use the transverse transfer and the top-wall
centre insertion. They get $1-Z_{\rm anti}/Z_{\rm per}=2w_o$ and
$\bar g\le8\sqrt{w_o}$ for their wall-to-wall rectangle average.
Equation (1) extends this read to the continuous two-wall group and
prices its full nonsinglet trace from row 2067's particular derivative.
The trace here still has two physical walls.

## A cubic exit with six plaquette orientations

**PROVED (hand proof).** Split the four axes into two pairs $(t,s)$
and $(y,z)$. Give the two plaquette orientations within pairs coupling
$\beta\ge0$. Give the four mixed orientations coupling $\gamma\ge0$.
These are ordinary single-plaquette SU(2) Wilson weights. On the slab
at input side $n$ use (1), with $n$ steps along each axis and height
$n$ between flat walls. On each output torus use all periodic links,
with no pins. For every $n\ge4$ the following implication holds at the
*same* two couplings in all three integrals.

$$
 H_\gamma(n)\le\tfrac18,\qquad n^2\gamma\le2^{-24}
 \quad\Longrightarrow\quad
 \Phi_\gamma(4n;256)<\tfrac12+2^{-55}<1 .                         \tag{4}
$$

Both couplings may depend on the cutoff. There is no upper bound on
$\beta$. In (4), $H_\gamma$ is the stiffness of the **coupled** slab.
An independent-plane comparison for a cap on $H_0$ alone would not
give this implication.

Use weights $\exp(\beta\operatorname{Re}U_p)$, and likewise for
$\gamma$. The usual constant in the Wilson action cancels in the
volume-matched defect and in every pin derivative. On a flat pinned
slab omit faces wholly in a wall. Their weight is constant in $E$.
Use this same convention in all slab trace comparisons below.

**1. Cubes with the four mixed couplings set to zero.** On a periodic
cube, the two sets of bonds are independent. Each gives $n^2$ gauge
planes of area $n^2$. For a paired weight $w$, divide by its Haar
integral. Write $r_l$ for its scalar convolution eigenvalue at label
$l$, so $r_0=1$. For Wilson, GL3 gives $r_l\ge0$, and averaging a
normalized character gives $r_l\le1$. Put $u_l=r_l^{n^2}$.
The one-plane torus sum is $\sum_l u_l$. The pinned $(t,s)$ cylinder
amplitude with its two wall circle products $g_-,g_+$ is

$$
              \sum_{l\ge0}u_l\,\chi_l(g_-)\chi_l(g_+).
$$

For the cylinder formula, fix one spatial circle. Interior site gauge
averaging identifies its gauge-invariant functions with class
functions of the ordered product around it. This follows by gauging
all links but one to the identity along the cut-open circle. The last
link has Haar measure by integrating it with the others fixed.
The characters of that product are an orthonormal basis by SU(2)
character orthogonality. In one step, convolving each of the $n$
links multiplies that basis vector by $r_l^n$. Indeed each independent
increment averages the representation matrix to the scalar $r_l$.
Interior gauge averaging supplies the same projection at the endpoints
of the one-step kernel through its integrated time links. Taking $n$
steps gives exactly the displayed class kernel. Identifying the two
ends and integrating the diagonal gives the prior torus formula. GL3
gives absolute convergence with any fixed number of derivatives.
The perpendicular $(y,z)$ planes have no $E$ dependence. At the walls
they are fixed. All other such planes factor out of the slab ratio.

Write $A_n=\sum_{l\ge1}(l+1)^2u_l$. Differentiating the two characters
at opposite angles gives the flat-wall curvature

$$
 H_0(n)=\frac{n^2}{2}\,
     \frac{\sum_{l\ge1}(l+1)^2 c_l u_l}{1+A_n}.                    \tag{5}
$$

There are $n^2$ responding planes. Each gives $2c_l$ in the wall-angle
Hessian, and $b^2/V=1/4$. If $H_0(n)\le1/4$, then $c_l\ge1$
for $l\ge1$ gives $A_n\le1/(2n^2-1)$. Hence
$\sum_{l\ge1}u_l\le A_n/4\le1/(4n^2)$.
On side $4n$ each area multiplier is $u_l^{16}$. Its sum over
nonzero labels is at most $(\sum_{l\ge1}u_l)^{16}$. On the larger
torus the log of each normalized plane sum is nonnegative.
The Haar normalization of the plaquettes cancels exactly between
volumes. Applying $\log(1+x)\le x$ on the smaller torus gives

$$
 \Phi_0(4n;q)\le 2q^4(4n)^2(4n^2)^{-16}
               =32 n^{-30}\le 2^{-55}\qquad(q=2^8,\ n\ge4).       \tag{6}
$$

The factor two pays for *both* perpendicular families. With one active
family the bound is halved. Equations (5)–(6) also apply to the Poisson
weight in the guide, by its absolutely convergent character series.

**2. A frame integral bounds the cost of turning on the mixed faces.**
On a periodic cube of side $d\ge4$, or the above flat slab of height and
periods $d$, write $Z_0,Z_\gamma$ for the paired and coupled integrals.
On the slab use identity holonomies here. Then

$$
                  1\le Z_\gamma/Z_0\le \exp(122 d^4\gamma^2).       \tag{7}
$$

At $\gamma=0$, rotate only the $(t,s)$ links by vertex rotations $k_x$.
Keep the $(y,z)$ links fixed. Take independent Haar $k_x$, with $k_x=1$
on a pinned wall. This change preserves measure, paired plaquettes and
pins. Conditional on the original links, every remaining mixed face
has trace $X_p=\operatorname{Re}U_p\in[-1,1]$ with mean zero over
the rotations. It has four different corners. At each free corner a
single $k_x$ or $k_x^{-1}$ occurs. Multiplication by the central minus
sign there reverses $X_p$. At least one corner is free, even on a
height–transverse face next to an end wall. Conditional Jensen gives
the lower bound in (7).

There are at most $4d^4$ mixed faces. On the slab the two orientations
with a height edge have $2d^4$ faces together. The other two have
$2(d-1)d^3$ after removing wall faces. Each site meets at most sixteen
mixed faces, four for each orientation. In the graph joining faces with
a common vertex, a face has at most $4(16-1)=60$ neighbours. Color
greedily in any order with 61 colors. Within one color the random
variables are independent under the frame average at fixed links.
For any mean-zero $X\in[-1,1]$, the secant bound for $\exp(uX)$ gives
$\mathbb E\exp(uX)\le\cosh u\le\exp(u^2/2)$, where the last inequality
follows termwise since $(2j)!\ge 2^j j!$. Hölder with exponent 61
on the color classes bounds the full frame average by
$\exp(61\,\#\{p\}\gamma^2/2)$. Now integrate the original links.
This proves (7) in both geometries. The argument has no $\beta$ cost.

**3. A compression compares the charged numerators.** For each *pair*
of wall labels the unnormalized trace in (3) at $\gamma$ is at least
its value at zero. The order is on individual sector traces, which
is stronger than ordering the total slab integrals.

Use the electric transfer from (3) at zero source. Write $u$ for its
slice links in the height direction and $v$ for its free transverse
links. Replace the transfer by
$R_\gamma=P D_\gamma^{1/2}M_\gamma D_\gamma^{1/2}P$.
These two orders have the same positive eigenvalues in each wall
sector. The operators $X^*X$ and $XX^*$ with $X=M_\gamma^{1/2}D_\gamma^{1/2}P$
intertwine there by $X$, with inverse $X^*/\lambda$ on an eigenspace
of positive eigenvalue $\lambda$. Here $D_\gamma$ denotes the product
**convolution**, distinct from the whole operator $D_{\rm wall}$ in (3).

Let $\Pi$ average all $v$ with independent Haar measure. Both $P$ and
the wall rotations preserve its range. The convolution on $u$ is the
same for both transfers. On $v$ it is $\Pi$ at zero mixed coupling.
At $\gamma$ its action on a constant gives
$(\int\exp(\gamma\operatorname{Re}g)\,dg)^{\#v}\ge1$ by Jensen.
Thus the convolution square roots on $\Pi$ differ only by a scalar
at least one.

The zero-mixed slice multiplier $M_0(v)$ depends only on the $(y,z)$
plaquettes. With $u$ fixed, normalize $M_0(v)\,dv$. Its interior
height levels are independent two-dimensional gauge measures.
Each individual transverse link has zero matrix mean, by a central
rotation at just one of its endpoints. A height–transverse face
contains one such link from an interior level, independent of the link
from the adjacent level. This remains true next to either wall since
$d\ge4$. Its trace therefore has mean zero at each fixed $u$. The
only extra faces in $M_\gamma$ have these two orientations. Jensen
gives $\int M_\gamma(u,v)\,dv\ge\int M_0(v)\,dv$ pointwise in $u$.

Consequently $\langle f,R_\gamma f\rangle\ge\langle f,R_0 f\rangle$
for $f$ in the range of $\Pi$, and $R_0=\Pi R_0\Pi$. In any wall
sector, take the span of the first $j$ positive eigenvectors of $R_0$.
The quadratic form of $R_\gamma$ there is at least the $j$-th
eigenvalue of $R_0$ times the squared norm. If $R_\gamma$ had fewer
than $j$ eigenvalues that large, this span would contain a nonzero
vector orthogonal to all of them, a contradiction by the spectral
decomposition. Sum the $s$-th powers of the ordered eigenvalues in
each sector. This proves the asserted order of unnormalized traces.
Multiplying by $c_l+c_m\ge0$ and using (1) and (7) gives

$$
          H_0(n)\le H_\gamma(n)\,Z_\gamma^{\rm wall}/Z_0^{\rm wall}
                  \le H_\gamma(n)\exp(122 n^4\gamma^2).            \tag{8}
$$

The argument uses trace positivity for the sector numerator. A
pointwise comparison of two pin partition functions would not justify
differentiating their inequality twice.

**4. Pay for the two periodic volumes.** Under the premises of (4),
$122 n^4\gamma^2\le 122\,2^{-48}<1/2$. The exponential series gives
$e^x\le(1-x)^{-1}\le2$ on $[0,1/2]$. Equation (8) permits (6).
Use the upper side of (7) at $4n$ and its lower side at $4qn$. The
extra cost in $\Phi$ is at most
$q^4\,122(4n)^4\gamma^2<2^{32+7+8-48}=1/2$. This proves (4).

**Refinement test.** The next bound will remove the volume term of order
$\gamma^2$ in (7). Before using the expansion, test its first surviving
face sets at period four. After centering each mixed plaquette, a vertex
that occurs once should kill the moment. Require every bulk triple to
have such a vertex. On a flat slab allow triples which touch an end wall.
This is an exact finite geometry test. It can refute the proposed count
at this period. Passing cannot establish the count for all periods.

`ym4d-exit/corners.py` found zero bulk triples and four anchored slab
triples without a private free vertex, counting choices of middle face.
Spatial translation fixes the spatial base point of that face. This
tests the corner condition only. The following proof gives the bound at
every period without using the test result.

## A larger range for the mixed coupling

**PROVED (hand proof).** In (4) one can replace both the range and the
conclusion by

$$
 H_\gamma(n)\le\tfrac18,\qquad n\gamma\le2^{-19}
 \quad\Longrightarrow\quad
 \Phi_\gamma(4n;256)\le\tfrac18+2^{-55}<1.                         \tag{9}
$$

This result keeps the leading term of each individual mixed face
in the reference normalization. It removes the cost proportional to
$d^4\gamma^2$.

Divide each mixed weight by $c=\int\exp(\gamma\operatorname{Re}g)\,dg$.
This does not change the pin derivative. On periodic cubes its logarithm
is proportional to volume and cancels from $\Phi$. Omit the same
constant wall faces as before. All partitions and sector weights in
this proof use these normalized mixed weights.

For a box of side $d$ use the frames of (7). For a *single electric
slice* at fixed $u$ use frames on the transverse $v$ links at each
interior height, leaving $u$ fixed. These changes preserve the
$M_0(v)\,dv$ integral. Put $h_p=\exp(\gamma X_p)/c-1$.
For either kind of frame, integrate a free corner of a mixed face with
all other frames and original links fixed. Its single occurrence gives
a Haar plaquette product, so $\mathbb E_{k_x}h_p=0$. The support in
the frame variables consists of the free corners. Boundary faces
wholly on the wall were omitted. At $\gamma\le1/2$,
$|h_p|\le2\gamma$ follows from $1\le c\le e^\gamma$,
$1-e^{-2\gamma}\le2\gamma$ and $e^\gamma-1\le\gamma/(1-\gamma)$.

Expand $\mathbb E_k\prod_p(1+h_p)$ over face subsets at fixed links.
Split each subset into connected components by shared free corners.
Different components are independent. A component with a free corner
in just one face has weight zero. This excludes singleton faces and
all distinct pairs. Indeed two distinct uncut unit squares have
different vertex sets. A face truncated at a wall has two free
corners. They form an edge at the first or last interior level.
That edge and the adjacent wall determine the face uniquely. These
two levels are distinct when $d\ge4$.

Three faces with four free corners each also have weight zero. Distinct
unit squares share at most one edge or one vertex. Two common diagonal
corners would fix the square. To cover its four vertices with two
other squares requires sharing two opposite edges. Applying this to
each of the three squares gives three parallel shared edges. Their
base points, with the same edge orientation, would form a triangle
in the perpendicular nearest-neighbour grid. A three-step closed walk
there cannot be a triangle. No coordinate displacement can be a
nonzero period in three steps when all periods are at least four,
and the lifted grid is bipartite. Hence a surviving triple must
contain a face truncated at a wall.

Here is an explicit bound for the expansion. Write $k=4$ for a torus
or a slab and $k=3$ for one electric slice. There are at most $4d^k$
mixed faces and at most $4d^{k-1}$ truncated faces (zero on a torus).
For the slice count the two transverse directions and both end walls.
The degree for a shared free corner is at most 60 as in (7). The
number of connected $j$-face sets through a fixed face is at most
$256^{j-1}$. Use the rooted walk code of the November 8 digest §5,
recording descent choices separately. Choose an ordered rooted
spanning tree for each set.
Its depth-first walk takes $2(j-1)$ steps. Record down or up at each
step and the neighbour index at each down step. The root and code
recover the set, and $4\cdot60\le256$.

Set $\eta=512\gamma$. For $\eta\le1/2$ the sum of absolute weights
of all nonzero connected sets is at most

$$
 B_{d,k}=\big(4d^{k-1}\eta^3+8d^k\eta^4\big)/256 .
$$

Drop the first term on a torus. To see the bound, root each triple at
a truncated face. Its cost per root is at most $(2\gamma)\eta^2$.
Root sets of size at least four at any face. Their sum per root is at
most $(2\gamma)\eta^3/(1-\eta)$. For the full finite expansion the
sum of absolute nonempty terms is at most $e^{B_{d,k}}-1$. Indeed one
may drop the incompatibilities among different connected sets and use
$\prod(1+|w|)\le e^{\sum |w|}$. When $B_{d,k}\le1/4$ this deviation
from one is at most $4B_{d,k}/3$. Integrating $(1+x)^{-1}$ then gives
an absolute log cost at most $2B_{d,k}$. Every bound holds at *fixed*
original links, so it survives integration over them.

Put $z=n\eta\le2^{-10}$. At $d=n$, the full wall log cost is at most
$e_w=z^3/32+z^4/16$. The log cost at fixed $u$ in one slice is at
most $e_w/n$. At $d=4n$ and $d=4qn$ the torus cost is at most
$(d\eta)^4/16$. These substitutions satisfy $B_{d,k}\le1/4$ since the
largest $d\eta$ is $4qz\le1$. The normalized convolution on $v$ now
acts as the identity on $\Pi$. In the compression proof, replace
the pointwise Jensen lower bound on the multiplier by
$\int M_\gamma(u,v)\,dv\ge e^{-e_w/n}\int M_0(v)\,dv$.
Each charged eigenvalue dominates the corresponding paired one times
$e^{-e_w/n}$. Its $n$-th power loses at most $e^{-e_w}$.
The full slab denominator costs at most $e^{e_w}$. Equation (1)
therefore gives $H_0\le e^{2e_w}H_\gamma\le2H_\gamma$, since
$2e_w\le1/2$. This argument also works for a vanishing Hessian.

Equation (6) applies to the paired term. The remaining cost at the
two periodic volumes is bounded by
$q^4(4n\eta)^4/16+(4qn\eta)^4/16=(4qz)^4/8\le1/8$.
This proves (9).

## Compact connected simple groups

**PROVED (hand proof).** The two-wall trace identity and the coupled
exit (9) have group versions, including for groups with trivial centre.
Fix the invariant Wilson inner product on $\mathfrak g$, let
$D=\dim\mathfrak g$, and use a unit generator $Y$ in the flat move.
For an orthonormal basis $X_i$ define the explicit group constant

$$
 c_{\rm ad}=\sum_{i=1}^D\|[X_i,Y]\|^2,\qquad
                       c_*=\frac{c_{\rm ad}}{4D}>0.               \tag{10}
$$

Take the real normalized trace of a faithful unitary representation
with no trivial summand for $\operatorname{Re}U_p$. A trivial summand
can be removed when specifying the representation. For this action
use $x_{\rm exit}=c_*/8$ in (9). Use the same $q,C,\delta$ and the
same bound on the mixed coupling. For SU(2) with the quaternion metric
the sharper threshold $1/8$ above uses $c_l\ge1$.

Here are the group details. For any irreducible unitary representation
$\pi$ of dimension $d_\pi$, the normalized squared Hilbert–Schmidt
norm of $d\pi(X)$ is $c_\pi\|X\|^2$. The form is invariant. The
eigenspaces of the self-adjoint map that relates it to the metric
are ideals, so simplicity gives this scalar. With complex matrices
use the real part of the polarized trace for the real form. For a
nontrivial representation $c_\pi>0$, since a connected group is
generated by exponentials from a neighbourhood of zero. Also
$\operatorname{tr} d\pi(X)=0$ since it vanishes on brackets and the bracket
ideal is the whole Lie algebra. In particular every nontrivial
irreducible representation has dimension at least two.

For clarity, the lower bound on *all* $c_\pi$ in (10) requires no list
of roots or representations. The operator
$\sum_i d\pi(X_i)^*d\pi(X_i)$ commutes with the group by invariance
of the metric. Schur's lemma and its trace give $D c_\pi I$.
Set $B=d\pi(Y)$. The inequality
$\|AB-BA\|_{\rm HS}^2\le2(\|AB\|_{\rm HS}^2+\|BA\|_{\rm HS}^2)$
summed over $A=d\pi(X_i)$ gives an upper bound
$4D c_\pi\|B\|_{\rm HS}^2$. The left side is
$d_\pi c_\pi\sum_i\|[X_i,Y]\|^2=c_{\rm ad}\|B\|_{\rm HS}^2$.
Here the generators are skew-adjoint. Division gives $c_\pi\ge c_*$.
Simplicity gives $c_{\rm ad}>0$ since a central $Y$ would vanish.

One-link convolution is positive and trace class also in this
normalization. In the exponential power series, the real trace is a
positive multiple of the sum of the representation and its conjugate
characters. Tensor powers decompose with nonnegative multiplicities.
The sum of coefficient times dimension equals the value at the
identity, which is finite. For each summand, expand
$\chi_\pi(xy^{-1})$ into matrix entries. Haar averaging a matrix
between two inequivalent irreducibles gives the zero intertwiner.
Within one irreducible it gives the scalar set by the trace. This
is Schur orthogonality. It makes each kernel a positive multiple
of a finite-rank projection. The character series converges uniformly
by its dimension sum, with finite total trace. Integrating the
same series gives the circle kernel above, and any orthogonal
complement of its matrix entries is killed by convolution.
The group derivative of each normalized
character has zero mean frequency and second frequency moment $c_\pi$.
Take real parts in the finite-difference argument of (1) if the
characters are complex. In particular, on a cube,

$$
 4H=\sum_{\pi,\sigma}p_{\pi\sigma}(c_\pi+c_\sigma),\qquad
                  1-p_{\mathbf1,\mathbf1}\le 4H/c_* .
$$

The cylinder class kernel uses a conjugate character on one end. Both
end derivatives in (5) have the same second moment. Replace $1$ by
$c_*$ as the lower bound on each nontrivial $c_\pi$ in (5).
Then $H_0\le c_*/4$ still gives $A_n\le1/(2n^2-1)$, and (6) follows
with the same dimension factor four. In the frame argument each
free corner gives a Haar plaquette product. The Haar integral of
the representing matrix is zero because there is no trivial summand.
This also gives the zero mean in the within-slice Jensen argument.
The normalized proof of (9) uses the exact one-face average, valid on
every such group. All remaining norm and counting bounds are unchanged.

## The missing estimate on the calibrated Wilson action

**C12.** Fix the release parameters $L,M,g_0$ and its chosen sequence
$K_j$. Fix an even integer $r\ge4$ before inspecting the cutoffs.
Use input side $n_j=rL^{K_j}$ and output side $4n_j$. In release
length units these have physical sides $R=r$ and $4R$. At a reference
cutoff $K_*$ the output side is $N_*=(4r)L^{K_*}$. Thus $n_0=4r$ is
even and independent of every finer cutoff. Fix $q=256$ and
$\delta=2$ and spend at most one on the reference seed and at most one
on a subsequent carry. The strict margin follows from
$2\cdot81=162<255=q-1$. No carry estimate is proved here. A direct
bound by one on the selected frequent indices would require no carry.
Equations (4) and (9) work at each cutoff separately. In particular
the input indices, reference coupling and torus couplings are the same.

**CITED.** At the SU(2) fixed-offset witnesses,
$\beta_j=\mathrm{betaAt}(L,M,K_j,g_0)$ obeys
$\beta_j/(K_j\log L)\to11/(3\pi^2)$. These quantifiers are in
`lean/gapchain/GapChain/PurIo.lean`, lines 348–356 and 391–405.
In particular $\beta_j\le n_j-1$ eventually since $L>1$, $K_j$ increases
strictly, and the exponential $rL^K$ dominates $K\log L$.
We use no such claim for an arbitrary unmatched sequence or for
another group. Rows 1930/1932's `ym4d-term/GapChain/CubicSeed.lean`,
lines 144–172, 205–207, uses the untwisted defect at precisely these
sides and the witnesses in its inputs.

**PROVED (paired endpoint on that trajectory).** For any SU(2)
$\beta\le n-1$, the paired periodic defect obeys
$\Phi_0(4n;256)\le2^{-22}$ for $n\ge4$, even without a pin estimate.
Row 1145, `library/gap-solve2-astra62.md` (1), gives
$r_l\le\exp[-l/(1+\beta)]$ for a single Wilson plaquette at $\beta$.
It bounds adjacent Bessel ratios at argument $\beta$ by
$\exp[-1/(1+\beta)]$ and multiplies them. Thus at $4n$ the sum of
nontrivial multipliers is at most
$e^{-16n}/(1-e^{-16n})\le2\cdot2^{-16n}$.
Use the two-plane count in (6). This gives at most
$2^{38}n^2 2^{-16n}\le2^{38-15n}\le2^{-22}$.
Here $n^2\le2^n$ by induction from four, since
$(1+1/n)^2\le(5/4)^2<2$. This reuses the earlier plane bound. No
calibration for a different action is being substituted. Put
$v_0=\min(\beta,2^{-19}/n)$. The periodic part of (9) gives
$\Phi_{v_0}(4n;256)\le1/8+2^{-22}$ without a stiffness premise.
Use $v_{\rm paid}=v_0$ unless the side condition of (13) holds. In
that case put $v_{\rm paid}=\max\{v_0,\min(\beta,v_*)\}$ with the
explicit $v_*$ from (13). Equation (15) gives the same upper bound
at this larger endpoint.

**GUESSED (one sufficient local lemma, open).** For every such choice
of calibrated SU(2) data and fixed $r$, there is $j_0$ such that the
following holds for every $j\ge j_0$ with the actual isotropic
$H_{\beta_j}(n_j)\le1/8$. Write $n=n_j$, $\beta=\beta_j$.
In the box of vertices $[-n,n]^4$, freeze its boundary links to
arbitrary values $\xi$ and integrate its remaining links. Boundary
links are those contained in a boundary hyperface. Use coupling
$\beta$ on the two paired orientations and $v$ on the four mixed
orientations. Let $f_i(v,\xi)$ be the mean real normalized trace of
the central unit plaquette of mixed orientation $i$, based at the
origin. Define $\operatorname{osc} f_i(v)=
\sup_{\xi,\xi'}|f_i(v,\xi)-f_i(v,\xi')|$. The missing estimate is

$$
 \sum_{i\ {\rm mixed}}\int_{v_{\rm paid}}^\beta\operatorname{osc} f_i(v)\,dv
                    \ \le\ \frac{1}{2q^4(4n)^4}.                  \tag{11}
$$

This costs only boundary influence on four local observables. It asks
for the remaining interpolation interval, including the coupled end. It
does not include a partition function on either output torus. The
oscillations of these real observables exist since compactness
and positivity make the conditional means continuous in the pins and
in $v$.

**PROVED (sufficiency of (11)).** Embed this box around the marked
plaquette in both periodic cubes. Its side is $2n$, strictly less than
$4n$, and every plaquette meeting a free edge lies in the box.
Indeed such an edge is strictly interior in its three perpendicular
coordinates. Conditioning on the complement therefore gives exactly
the above law inside, with its induced boundary links. Each torus
mean lies between the minimum and maximum of $f_i(v,\cdot)$. The
difference of the two means has magnitude at most its oscillation.

Write $D=4n$ for this paragraph. Differentiating the *unnormalized*
mixed weights on the two cubes gives the exact identity

$$
 \Phi_\beta(D;q)-\Phi_{v_{\rm paid}}(D;q)
 =q^4D^4\sum_{i\ {\rm mixed}}\int_{v_{\rm paid}}^\beta
     \big[\mathbb E_{D,v}\operatorname{Re}U_{p_i}
         -\mathbb E_{qD,v}\operatorname{Re}U_{p_i}\big]\,dv.        \tag{12}
$$

There are $D^4$ translates of a given face at the smaller side
and $(qD)^4$ at the larger. Translation invariance and differentiation
under the compact integral give (12). Subtracting a constant per face
leaves it unchanged. By (11) the extra cost is at most $1/2$. Adding
the bound at $v_{\rm paid}$ gives $\Phi_\beta(D;q)\le5/8+2^{-22}<1$ at the same
index. An infinite set of good indices on the chosen sequence remains
infinite after discarding its finite prefix. This is the required
frequency for the cubic consumer.

The P4 ceiling must cover this ordinary parent with the flat outer
pins and the volume normalization used in (1). A ceiling with a
different P2 normalization needs its comparison factor. Nothing in
the argument selects a new $r$ after seeing which cutoffs are good.

**Why (11) is stronger than a seed.** As a scope test take a single
mixed orientation, say $(t,y)$, carrying independent two-dimensional
$\mathbb Z_2$ gauge planes. Give every unused continuous electric link
independent SU(2) Haar measure. The prescribed electric response is zero.
Write $a=\tanh v$. A plane on a torus has normalized sum $1+a^{D^2}$
by the two characters. On a disk with $m=(2n)^2$ faces and perimeter
product $b=\pm1$, the face signs have independent weights conditioned
on total product $b$. To see this, vary interior edge signs along a
dual spanning tree. Each such change flips neighbouring faces, and
successive leaf elimination realizes every choice of the prescribed
parity with the same number of link assignments. Expanding the parity
indicator gives central mean $(a+b a^{m-1})/(1+b a^m)$.
At the two opposite boundary products the integrated difference is

$$
 \int_0^\beta\frac{2a^{m-1}(1-a^2)}{1-a^{2m}}\,dv
       =\frac1m\log\frac{1+a_\beta^m}{1-a_\beta^m}.
$$

Choose $a_\beta^m=1/n$. This is a finite positive coupling at each
$n$. The last quantity is at least $2/(mn)=1/(2n^3)$, by integrating
$2/(1-x^2)\ge2$. Removing the interval below $v_{\rm paid}$ costs at
most $1/(mn^2)$ because $v_{\rm paid}\le1/2$,
$(1/2)^m\le1/(4n^2)$ and
$\log((1+x)/(1-x))\le4x$ for $0\le x\le1/2$.
The remaining difference exceeds the budget in (11). Meanwhile the
periodic defect is at most $q^4(4n)^2 a_\beta^{(4n)^2}
=16q^4/n^2\to0$. This separates the two statements even along a
sequence. The example is a comparison of boundary tests, with no
implication for isotropic SU(2).

**ARGUED.** Three comparisons reach different parts of the exit.
The reflected midpoint in row 2067 averages to zero under its own
midpoint law. It gives no estimate for releasing the outer walls.
Transverse transfer proves (1), but all states in the trivial wall
representation carry zero Casimir, including excited states. Lastly,
the relative-frame expansion pays for those states and the periodic
seams in (9) at small mixed coupling. Its geometric-series bound uses
$512\gamma\le1/2$. With $\gamma=\beta_j$ on the isotropic trajectory
even that requirement eventually fails. Signed cancellations in (12)
are possible. Equation (11) is a sufficient, local way of paying for
them. Neither (1) nor the fixed-coupling strong endpoints establish it.

## Extending the local estimate with square updates

**GUIDE, criterion set before this attack.** Test the single-boundary-link
strip and the local price in (11). In a binary gauge plane take
$\tanh v=1/2$, a strip of 16 faces and a $2n$-square with $n=4$.
On the strip require a pin change to cost at most $2^{-16}$ in total
variation of the free endpoint. On the square integrate the central
face oscillation from zero to $v$ and compare to $1/(2q^4(4n)^4)$.
Also test the actual untwisted cubic defect against one. Use a single
mixed plane orientation and unused electric links as just defined.
These tests concern one exactly soluble law. The proposed Wilson
proof must bound all exterior values and the perturbation of each
whole square update by the other four couplings.

**GUIDE result.** The binary endpoint parity has bias $(1/2)^{16}$.
The script also multiplies its two-state transition 16 times.
The exact TV is $2^{-16}$. Integrating the disk formula above gives
$m^{-1}\log((1+x)/(1-x))$ with $m=64,\ x=2^{-64}$. Its upper bound
$2x/[m(1-x^2)]$ is below $2^{-49}$, the local budget in this test.
The electric response is zero and the periodic defect is at most
$2^{-216}$. These are bounds on both requested observables in this
model. The strip calculation alone gives no upper bound over Wilson
exteriors. The Wilson comparison follows by coupling its full updates.

**PROVED (SU(2), positive interval at fixed paired coupling).** With
the same two paired orientations at any $\beta\ge0$, set

$$
 t=\lceil1+\beta\rceil,\quad u=\lceil\log_2(2t)\rceil,\quad
 h=32tu,\quad b=64h,\quad v_*=\frac{2^{-13}}{b^2},\quad
 \sigma=\lceil\log_2(2n)\rceil .
$$

If $n\ge4b(64+12\sigma)$, then for every $0\le v\le v_*$ and every
mixed orientation $i$ the actual Wilson box in (11) satisfies

$$
       \operatorname{osc} f_i(v)
           \le 32(4n)^4\,2^{-n/(4b)}.                              \tag{13}
$$

Consequently $\Phi_\gamma(4n;256)\le 2^{-22}+2^{-9}$ throughout
$0\le\gamma\le v_*$ at that size. This is a direct cubic exit there,
including every index with $H_\gamma(n)\le1/8$. At fixed $\beta$, $v_*$
is independent of the cutoff. The side restriction is explicit.

**One square update.** Use the auxiliary torus of side $D=4n$.
A square in either paired plane has $b$ faces on a side. Update its
interior planar links by their exact conditional law. Its perimeter
links stay fixed. There are $m=2b(b-1)$ updated links. Use all
translations in all planes of both pairs. There are $M=2D^4$ updates
and each link belongs to $c=b(b-1)$ of them. A specified link lies
on the perimeter of $2b$ such squares. These counts follow by choosing
its position along its axis and then its interior row or one of two
boundary rows. The side condition prevents repeated coordinates.

At $v=0$, change a single perimeter link $j$. Take the strip of $h$
successive faces perpendicular to $j$ and pointing into the square.
Integrate the $h-1$ parallel shared links. Each belongs to just the
two neighbouring strip faces in its plane and lies in the update.
The rail links can have any values. Successive Haar convolution of
the central Wilson weight gives $w_\beta^{*h}(g)$ at the ordered
boundary product $g$, using the Haar-normalized one-link density.
For two adjoining faces this follows by integrating
$w(Ax)w(x^{-1}B)$ over $x$. Iteration gives the strip formula.
The law on the other updated links has this one factor relative to
a measure common to both pins, after normalization. No other changing
paired face meets the update.

The pointwise deviation of that factor from 1 is bounded by

$$
 \epsilon_h=\sum_{l\ge1}(l+1)^2 r_l^h
       \le 8\,2^{-32u}.
$$

Row 1145 (1) and the choice of $h$ give
$r_l^h\le\exp(-32ul)\le2^{-32ul}$. Use $(l+1)^2\le4^l$ and sum a
geometric series. Tilting the same probability law by a function
between $1-\epsilon_h$ and $1+\epsilon_h$ changes its total variation
distance by at most $2\epsilon_h/(1-\epsilon_h)$. Divide the weight by
its mean to see this bound. For the two marginals the resulting distance
is at most $8\epsilon_h$. Couple their common density first and sample
the remaining strip conditionally. The expected number of different
links in the update is at most $h+8m\epsilon_h$. This estimate applies
also at the first and last position along a side of the square.

At $v>0$ pay only for mixed faces that meet an *integrated strip link*.
There are at most $4h$ of them. A mixed face containing the changed
perimeter link $j$ has no updated link in this plane. Its other
parallel link belongs to a different plane, and its other two links
belong to the perpendicular family. Such a face is an exterior
constant in this update. Thus all mixed factors outside the strip
integral can be kept in the same reference measure for both pins.
The strip integral, after the Haar normalization of its paired weights,
lies between $(1-\epsilon_h)e^{-4hv}$ and $(1+\epsilon_h)e^{4hv}$.
This follows by bounding the additional factors before doing the
paired strip convolution. Dividing by the mean of the strip integral
costs a density ratio at most
$e^{8hv}(1+\epsilon_h)/(1-\epsilon_h)$.
It exceeds one by at most $4\epsilon_h+16hv$. Indeed
$\epsilon_h\le1/8$, $8hv\le1/4$ and $e^x\le1/(1-x)$.
Each complement law is within this TV distance of the common measure.
Coupling the two complements and then the strip costs at most
$h+m(8\epsilon_h+32hv)$ in expected Hamming distance.
For an exterior change which enters only through mixed faces, at most
four faces change. Their raw log weight changes by at most $8v$.
The same argument gives cost at most $32mv$ for $16v\le1/2$.
The smallness conditions hold for $v\le v_*$ since $h\le b$.

There are at most $12c$ potentially affected updates of this latter
kind for any changed link $j$. Each of its four mixed faces has three
other links, each in $c$ updates. Every uncounted exterior change has
zero cost. Let $d_{Bj}$ denote the bound for the expected number of
disagreements when updating $B$ after a sole exterior change at $j$.
Then the unweighted column sum obeys

$$
 \frac{1}{c}\sum_{B\not\ni j}d_{Bj}
 \le\frac{2h}{b-1}+32b\epsilon_h+128 b h v+768 b^2v
 <\frac14.                                                        \tag{14}
$$

Indeed $m=2c$. The first term is at most $2/63$.
Since $b=2^{11}tu$ and $t,u\le2^{u-1}$, the second is at most
$2^{17-30u}\le2^{-13}$. The last two together are at most
$770/8192<1/8$, since $h=b/64$.
All costs use single *exterior* changes. No supremum over a test
current enters the stiffness definition.

**From the updates to fixed pins.** This uses the column-sum argument
of row 1912, equations (8)–(10), for these new plane blocks. The
comparison with arbitrary box pins can be done on one auxiliary torus.
Let $\delta_j F$ be the oscillation under one change of link $j$.
Measure distance by the periodic maximum norm between the base
vertices of positively oriented links. For the four-link support $S$
of the central face set $w_j=2^{-d(j,S)/(2b)}$. If a change at $j$
affects $B$, every $i$ in $B$ has $w_i\le 2w_j$. Their base vertices
are at most $b+2\le2b$ apart. This follows from the square size and
one incident mixed face.

Write $P_B$ for an update, and $P$ for their uniform average. If
$\delta_i F\le A w_i$ for every $i$, a change at $j\notin B$ costs
at most $A w_j(1+2d_{Bj})$ after $P_B$. Couple the two updates as
above and telescope the differences at their unequal links and at $j$.
For $j\in B$ the old value has no effect. Equation (14) now gives
$\delta_j P F\le Aw_j(1-c/(2M))$. Initially $A=2$ for the central
face. Iteration makes the total oscillation tend to zero at each
finite torus. Its periodic Gibbs law $\pi$ is invariant under every
update by conditional integration. Thus $P^kF$ converges uniformly
to $\pi F$.

Extend the conditional box law at pins $\xi$ to that torus by fixing
the other links outside the box. Call the extension $\mu$. An update
wholly contained in the free links of the box leaves $\mu$ invariant.
For any other update, all its base vertices are at distance at least
$n-b-2\ge n/2$ from $S$: it contains a link outside the free set,
and the block diameter is at most $b$. Telescoping
$\mu F-\pi F=\sum_{k\ge0}\mu(I-P)P^kF$, only these latter updates
contribute. Each term is bounded by
$2m\,2^{-n/(4b)}(1-c/(2M))^k$. Summing gives
$4mM\,2^{-n/(4b)}/c=16D^4 2^{-n/(4b)}$.
Apply it to both choices of pins to prove (13).

There are four marked orientations. Their integrated cost up to
$\min(\beta,v_*)$, in units of the cubic defect, is at most

$$
 128 q^4(4n)^8\, 2^{-n/(4b)}
       \le 2^{55}n^8\,2^{-64-12\sigma}\le2^{-9}.                  \tag{15}
$$

We used $v_*\le1$. The same bound holds up to any $\gamma\le v_*$
when integrating from zero, even when $\gamma>\beta$. The side
condition implies $\beta\le n-1$, so the paired endpoint costs at
most $2^{-22}$. This proves the stated seed.

**Use in (11).** If the maximum defining $v_{\rm paid}$ selects the
square bound, (15) pays at most $2^{-9}$ beyond the paired defect.
If it selects $v_0$, (9)'s periodic estimate pays at most $1/8$.
On the calibrated
SU(2) witnesses, $\beta_j=O(\log n_j)$ and
$b=O((1+\beta_j)\log(2+\beta_j))$. Hence the size condition holds
eventually, and $v_*>2^{-19}/n_j$ eventually. These follow from
$n/(\log n)^k\to\infty$ for every fixed $k$, for instance by the
exponential series. The remaining interval up to $\beta_j$ includes
the isotropic end. For SU(2), reversing an exterior link at identity
neighbours can change one raw mixed plaquette exponent by $2\beta_j$.
Equation (1) averages over the slab. It gives no replacement of this
conditional tilt by $2H$. Integration may still reduce the effect.
Equation (14) gives no small column sum there.

**PROVED (fixed paired coupling for general $G$).** For the Wilson
actions specified in (10), (13)–(15) hold with the single replacement
$t=\lceil(1+\beta)e^{2\beta}\rceil$. To check the strip, its normalized
density $w$ lies between $e^{-2\beta}$ and $e^\beta$. The denominator
is at least one by Jensen and at most $e^\beta$. In convolution with
a mean-zero function, the constant $e^{-2\beta}$ in $w$ integrates to
zero. The remaining positive kernel has mass $1-e^{-2\beta}$. Thus

$$
 \|w^{*a}-1\|_\infty
 \le e^\beta(1-e^{-2\beta})^{a-1}
 \le \exp\big(\beta-(a-1)e^{-2\beta}\big)\qquad(a\ge2).
$$

At $a=h$ this is at most $e^{1-32u}\le8\,2^{-32u}$. At $a=16n^2$,
the size hypothesis gives $n\ge t$ and hence
$(16n^2-1)e^{-2\beta}\ge15n+\beta$. The sum of nontrivial paired
multipliers is at most $w^{*a}(1)-1$, because every multiplier is
nonnegative and its dimension weight is at least one. Thus the
paired defect is at most $2^{37}n^2 2^{-15n}\le2^{-22}$ at the stated
sizes ($n\ge5$). All square comparisons then use only positivity of
the real Gibbs density and the displayed strip bound. This extension
makes no assumption about a common calibration for the different groups.

## Verification and summary

**PROVED** denotes a hand proof by Codex, pending cross-provider checking.
**CITED** identifies prior work in its stated scope. **ARGUED** identifies
the interpretation and **GUESSED** the open estimate. No audit status
or band endpoint was changed.

The first two model evaluations use exact rational arithmetic. A second
evaluation of their stiffness sums the first five character terms. Both
the remaining mass and the remaining Casimir numerator have successive
ratios at most $6u$ beyond that point. For the numerator this follows
from the ratio $u(l+2)(l+3)/(l(l+1))$, and the mass ratio is
$u(l+2)^2/(l+1)^2$. The resulting two intervals lie on opposite sides
of $1/8$. The binary boundary test and the finite corner test also passed.
These diagnostics use no sampling. Each ran in under a minute with one
BLAS thread. They supply no computational premise in the proofs.

Run `sh ym4d-exit/replay.sh` from this lane. `ym4d-exit/replay.txt`
records the local run. The Python checks passed. The wrapper then
exited because Lean 4.36.0 was unavailable. The optional
`ym4d-exit/ExitBounds.lean` checks the cleared guide comparisons, the
SU(2) charge cost and the scalar budgets. Its intended trusted base
is Lean 4.36.0's kernel with `Init`. It requests each theorem's axioms
and uses no native evaluator. These checks have no local kernel
receipt. The transfer, coupling and interpolation arguments are written
mathematical proofs.

At every finite isotropic SU(2) coupling, the prescribed flat-wall
stiffness bounds the full nonsinglet wall fraction by $2H$. For the
six-orientation Wilson family (9) turns the *coupled* stiffness into
the untwisted cubic seed at $4R$, at the input cutoff. Equation (10)
sets the threshold for each compact connected simple group. At large
enough side, (13) also proves a seed on a positive interval of mixed
coupling at fixed paired coupling. Both the side and the tolerance
satisfy C12 by construction.

At the calibrated isotropic end, a neutral wall state may still carry
an excitation. The local influence in (11) on $[v_{\rm paid},\beta_j]$
would pay the remaining periodic free energy. The plane and square
estimates already cover $[0,v_{\rm paid}]$.
The physical Wilson exit, an iterable P4 and the matching of the
all-group continuum witnesses remain open.

RESULT: Row 2072, partial. On an isotropic SU(2) cube the nonsinglet wall fraction is at most 2H. For two paired Wilson couplings equal to beta and four mixed couplings equal to gamma, H <= 1/8 and n gamma <= 2^-19 imply the untwisted defect at 4R is at most 1/8 + 2^-55 for q = 256. Equation (10) gives the group threshold. Equations (13)–(15) extend the mixed-coupling interval at large sides. The calibrated isotropic exit still needs the boundary estimate (11) or another way to control the periodic neutral contribution. The Clay mass gap remains open.
