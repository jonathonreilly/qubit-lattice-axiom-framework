# Repo search

FINISH row 2151, Codex repair at `1088bb63c`. Research text with no status grant.
I searched Markdown and TeX on `origin/main` (8b11ae2bb), `pr/10114` (f76f6c649),
`pr/10133` (89faef229), `pr/10134` (1e70c7211) and `pr/10141` (c73ad7b17)
for site/vertex dilution, quenched Wilson pressure, Bernoulli plaquettes,
Griffiths singularities, star-graph expansions, winding dilution coefficients
and entrywise replica powers. No target statement or signed seam-log estimate surfaced.

- **CITED.** On main, `research/mass-gap/library/gap-seed-sc.md:183–191`
  (identical to `library/gap-seed-sc.md`) gives $3|B|4^{-4N}$ for the
  $\beta^{4N}$ coefficient of $\log Z_N-\tfrac12\log Z_{2N}$ on wide
  transverse tori. We use its winding-square geometry at fixed coupling.
  `research/mass-gap/library/prior/gap-crux-lit-cross.md:69–74` reports
  Duncan and Schweinhart's area/perimeter law for a spanning-surface
  probability in Bernoulli plaquette percolation. The occupation law and
  observable differ here. Other hits called volume doubling “(VD)” and
  evaluated the unrelated CKM Bernoulli moment $(N-1)/N^3$.
- **CITED.** Row 2140 gives the disk convolution. Row 2144 gives face
  inversion and forest cancellation. Row 2146 bounds ranks through 19,
  square-free bases and open slabs, and obtains $|D_{24}|<0.0016$ on two
  adjacent four-cubes by expanding a seam logarithm in signed tensor norms.
  Sources are `library/gap-ineq-search-astra62.md:68`,
  `library/gap-panel-astra62.md` and `library/gap-dilution-check-astra62.md`.
- **CITED.** Row 2147 gives the site gas and sphere formula. Rows 2148/2149
  establish $ks_k\le3(7/2)^{k-2}$. Row 2150's K3 concerns the upper bound
  using those counts and touching-cube activities. Proposition V and Lemma M
  await a check. See `library/gap-vd-fable-2147.md`, `library/gap-ent-astra62.md`,
  `library/gap-ent-check-opus.md` and `library/gap-thick-fable-2150.md`.
  `library/gap-random-env-lit-luna.md:26–46` records smoothness of quenched
  Ising correlations under random-field/bond hypotheses.
- **CITED.** The outline index (README, chunks 02/16 and obligations) and
  the account index returned no dilution statement. Ethan Sussman and Levent
  Alpoge, with Claude and Codex, give the Wilson eigenvalues and ratio bounds
  in `YM4_sketch_500.tex:2195–2243`. Lines 17541–17548 localize a Gaussian
  log determinant by Möbius cancellation, crediting Balaban's resolvent
  walks. CA-I leaves clustering and the mass gap open
  (`theorem_0_complete_account_raw_I.tex:2705–2710`). The supplied pin is
  `31a47c543775`. The TeX copies have no Git metadata.

The row-specific prior note is absent. `library/prior/repo-search-2026-11-08.md`
covers admission, covariances and history restrictions. The registry, open-core,
l17c and port-map searches found no other owner of (VD). Credit to Carbon (agy)
for the decimation construction, Neon (agy) for the sheet construction and
Balaban for the multiscale papers.

**Finding at coupling one.** Any uniform (VD) rate on the full tori must
exceed $0.232$, by an exact difference of complete torus coefficients at
unbounded ranks. The required upper bound and the cubic seed remain open.

## Falsifier criteria fixed before calculation

K1 requires a singularity of the infinite-volume per-site quenched free energy at
$|z|\leq1$, or a sequence of tori and unbounded ranks with signed coefficient
growth at least one after division by volume. A geometric percolation threshold
must contribute to the pressure with nonzero weight that survives the signed sum.
A single family of supports, a finite-volume zero of an annealed partition
function, or a finite list of ranks cannot establish either criterion.
For a positive result seek common explicit $C<\infty$ and $\rho<1$ with
$|a_k(V)|\le C|V|\rho^k$ at every rank. The failed absolute site-polymer
budget of row 2150 is outside this repair.

For a site mask $Y$, $P(Y)$ consists of all geometric plaquettes with all
four corners in $Y$. Put $u(U)=\operatorname{tr}(U)/2$, $H=\int e^u\,dU$
for probability Haar measure and $w=e^u/H$. Thus
$f(Y)=\log\int\prod_{p\in P(Y)}w(U_p)\prod_e dU_e$. Write
$D(X)=\sum_{Y\subseteq X}(-1)^{|X|-|Y|}f(Y)$ and
$a_k(V)=\sum_{|X|=k}D(X)$.

**PROVED (identity and quantifiers).** Insert $f(Y)=\sum_{X\subseteq Y}D(X)$
in the Bernoulli polynomial. For each fixed $X$, summing over $Y\setminus X$
gives $z^{|X|}(z+1-z)^{|V|-|X|}=z^{|X|}$. This works over $\mathbb C$.
Write $p_V(z)=|V|^{-1}\sum_k a_k(V)z^k$. The required limit takes the
supremum over tori *before* the limit superior in $k$. For fixed $V$ the
polynomial terminates. A uniform bound on $|p_V|$ on one circle of radius
$R>1$ gives $C=\sup_{V,|z|=R}|p_V(z)|$ and $\rho=1/R$ by Cauchy's
formula. Conversely the coefficient bound sums on every smaller circle.

## Can the percolation event carry Wilson weight?

**PROVED.** It can carry nonzero weight even at rank eight, and that particular
singular dependence cancels exactly. Write $b$ for the normalized log integral
of one elementary three-cube. Its positivity has a direct normalization check.
For normalized Haar, the trace coordinate $u=\operatorname{tr}(U)/2$ has
density $2\sqrt{1-u^2}/\pi$ on $[-1,1]$. Integration by parts gives
$m_{2j}/m_{2j-2}=(2j-1)/(2j+2)$, hence $m_0=1$, $m_2=1/4$ and
$m_{10}=21/512$. Thus $w=e^u/H$ is a probability density and
$\int u w\,dU>0$ by reflection. For the cube, gluing two three-face disks
gives $e^b=\int (w*w*w)^2\,dU$ (row 2144). Each convolution has integral
one. A central law has mean matrix $(\int u w\,dU)I$ in the defining
representation, so the mean for the threefold convolution is its cube.
Haar has mean zero. Strict Cauchy–Schwarz gives $b>0$.

On the infinite lattice take a cube $B$ at the origin and let $I$ mean the
origin lies in an infinite occupied nearest-neighbour component. For real
$0<p<1$, the part of the cube term assigned to that component is
$b p^8\Pr_p(I\mid B\text{ occupied})$. Conditional occupation of the cube
can be coupled by turning its missing sites on, so this is positive whenever
$\Pr_p(I)>0$. It vanishes throughout the nonpercolating phase. Yet the
complementary finite-component part is exactly
$b p^8[1-\Pr_p(I\mid B\text{ occupied})]$. Their sum is $b p^8$.
There are four cubes per site. The same coupling and cancellation apply
if $I$ means that a designated face of $B$ belongs to an infinite component
of retained plaquettes joined across links. Turning sites on can only add
plaquettes and connections. The partition of events also works for every
fixed connected support $X$ with weight $D(X)$. Every bounded-rank
contribution continues polynomially across the threshold, including cubes
that belong to the infinite component. Peelable components have $f=0$ by
row 2144. Neither their connectivity nor the singular infinite-cluster share
of a local term satisfies K1 for the whole pressure.

For real occupation one obtains the thermodynamic limit by cutting a torus
into open cubes of side $d$. On multiples of $d$ the cut removes at most
$12|V|/d$ plaquettes, each changing the log by at most two since
$|\log w|\le2$. On other periods the leftover strips have site fraction
at most $d\sum_i 1/N_i$, with bounded log cost per site. Product Haar
factorizes the cut integral. Consequently the upper and lower limits as
all periods grow differ by at most $48/d$ for every $d$. Coupling site
masks by common uniform random variables also gives a Lipschitz bound of
48 in real occupation, since at most 24 plaquettes touch a changed site.
Higher-order singularities remain possible.

**PROVED (a rare-region singularity with the physical Wilson weight).**
Let $B_L=[1,L]^4$ be an open box in the infinite lattice, $L$ even, and
$n=L^4$, $h=8L^3$. It is an isolated occupied component exactly when its
$n$ sites are occupied and its $h$ distinct nearest neighbours outside are
vacant. The log adds over disconnected occupied components by product
Haar. There is one translate per site. Its contribution summed over these
box sizes is

$$
 S(z)=\sum_{L\ge2,\ L\ {\rm even}} f(B_L) z^{L^4}(1-z)^{8L^3}.
$$

The actual weights satisfy $bn/8\le f(B_L)\le 6n$ at $\beta=1$.
For the upper bound use $u\le1$, $H\ge1$ by Jensen, and at most six
plaquettes per site.

Cut an open box into $j$ identical spatial slices. Gauge-fix the links
between consecutive slices to the identity along the disjoint time columns.
At fixed time links this change preserves product Haar on the spatial links.
Let $g$ be the product of the normalized spatial face weights in one slice,
$v=\sqrt g$ and $C$ the tensor product of convolution by $w$ on each
spatial link. With $T=M_v C M_v$ the normalized partition function is
$Z_j=\langle v,T^{j-1}v\rangle$, $Z_0=1$. GL3 gives $C\ge P_{\bf1}$
because the constant eigenvalue is one and all other eigenvalues are positive.
Thus $Z_2=\langle g,Cg\rangle\ge Z_1^2$. The spectral measure of $T\ge0$
and Cauchy–Schwarz give $Z_{j+1}Z_{j-1}\ge Z_j^2$ for $j\ge2$.
The ratios $Z_j/Z_{j-1}$ increase starting at $j=1$, so
$Z_{m+n}\ge Z_m Z_n$ by multiplying $n$ ratios. This works in every
coordinate of the open box. Splitting even $L$ along the four directions
into $2\times2\times2\times1$ blocks gives $L^4/8$ cube factors $e^b$.

$S$ is analytic on $|z|<1$ by normal convergence there. At $z=1$ it is
smooth from the left and has **zero Taylor radius**. Set $x=z-1$. The
$L$th summand is $f(B_L)x^h(1+x)^n$ with $h$ even. On $-1/2\le x\le0$
its derivative of any fixed order $j$ is bounded, for $h\ge j$, by a
constant times $n(n+h)^j 2^{j-h}$. The sum of these bounds is finite.
Thus its left Taylor coefficients are the sums of the termwise coefficients.
They are nonnegative. For every $x>0$, summing that Taylor series by
nonnegative terms gives $\sum_L f(B_L)x^h(1+x)^n=+\infty$, since
$h/n=8/L\to0$. This supplies a genuine endpoint singularity of the
**isolated-box contribution**.

For a check on the inference to K1, repeat the same argument with just the
known Wilson term $b$ times the number of complete elementary three-cubes.
In $B_L$ there are $4L(L-1)^3$ of them. The isolated-box subseries again
has zero Taylor radius at 1, while its **entire** pressure per site is
$4bz^8$. The remaining environments cancel every Taylor coefficient above
degree eight for this observable. Thus even an actual, extensive, positive
Wilson weight on rare regions and a verified singularity of its subseries
do not give a lower bound on the signed coefficients of the full pressure.

**PROVED (interior of the disc).** More generally, an entire class of isolated
connected occupied components with external vertex boundary $h=o(n)$
uniformly in their size $n$ has an analytic contribution on $|z|<1$.
This includes irregular shapes and needs no count of them. Root at the origin.
A specified component $C$ has weight $z^n(1-z)^h$, and its share of the
per-site log is $f(C)/n$ by translation and counting all roots.
Here $|f(C)|/n\le12$ by $|u|\le1$, $1\le H\le e$ and $|P(C)|\le6n$.
For $|z|\le r<1$ choose $q=(1+r)/2$. Relative to the probability of
this *same* component at real occupation $q$, its weight has modulus at most
$(r/q)^n[(1+r)/(1-q)]^h\le\gamma^n$ at all sufficiently large $n$,
with any fixed $r/q<\gamma<1$. The real component events for distinct
rooted sets are disjoint, so their probabilities sum to at most one.
This bounds the entire tail uniformly, also on finite tori. For each fixed
size the terms stabilize as the periods tend to infinity, for a fixed class
of shapes defined by their embedded geometry. This excludes interior
singularities from such compact islands. Extensive boundaries, an infinite
component and the circle $|z|=1$ require other information.

## A signed lower bound for full tori at unbounded site rank

**PROVED.** Let $B$ be any transverse three-torus of the stated periods,
$V_N=C_N\times B$, $N\ge26$ even, and $b_k(V)=a_k(V)/|V|$. Use the
one-square annulus transfer $T$ of rows 2140/2146 on class functions in
$L^2(w\,dU)$, with eigenvalues $\lambda_0>\lambda_1>0$ at the top and
$\gamma=\lambda_1/\lambda_0$. Put $c_0=0$,
$c_j=\log\langle1,T^{j-1}1\rangle$ for $j\ge1$. Then

$$
 b_k(V_N)-b_k(V_{2N})=0\quad(k<4N),\qquad
 b_{4N}(V_N)-b_{4N}(V_{2N})=\frac3N W_N,
 \quad W_N=\log\operatorname{Tr}T^N-N(c_N-c_{N-1}).
$$

In particular these are differences of two **complete** signed torus
coefficients. They imply

$$
 \max\bigl(|b_{4N}(V_N)|,|b_{4N}(V_{2N})|\bigr)
 \ \ge\ \frac{3}{4N}\gamma^N .
$$

This applies with $B=C_{26}^3$ fixed, or with $B=C_N^3$ growing.

To prove the identity, use the face Möbius coefficients of the normalized
log, as in row 2144. The sum of those with exactly $k$ distinct corners is
$a_k$. A nonzero face coefficient has connected edge-sharing face graph,
and every used link occurs in at least two faces. At each time cut crossed
by any such support, its crossing temporal links project to the vertices
of a transverse graph. The crossing plaquettes give its edges. Each of
those temporal links lies in at least two crossing faces, so the transverse
graph has minimum degree two. There are at least four vertices. At exactly
four they form a unit square since the transverse lattice is bipartite and
all its periods exceed four.

On the double cover, every layer of a connected support that meets more than
one time layer is incident to a crossing. Each has at least four sites.
At $k\le4N$ the support therefore lies in
at most $N$ consecutive layers, and its projection is injective on these
sites. The same injection holds for a support in one layer. The projected
face set misses at least one time cut. Conversely each connected base face
support missing a cut has exactly two lifts, with identical integrals for
all subsets of its faces. Inversion over selected faces omits any additional
induced plaquettes between endpoints of the projected interval.
These terms cancel in the per-site difference.

On the base a surviving support must cross all $N$ cuts. At rank $4N$ every
layer has exactly four sites. The crossing square uses all four on *both*
adjacent layers, so it is the same transverse square at every time. All four
lateral faces in every annulus are forced. The only choices are the $N$
horizontal squares. For each of the $3|B|$ possible transverse squares,
summing the face coefficients over all horizontal choices fixes the
horizontal weights to $w$ in the mixed difference over the lateral faces.
A proper subset of a four-face annulus peels through its private temporal
links. Its summed difference sign is $-1$, versus $+1$ for a complete
annulus. Thus what remains is the full edge difference on a cycle of $N$
square holonomies.

An intact annulus has kernel $1+\sum_{n\ge1}r_n^4\chi_n(U)\chi_n(V)$,
so the intact cycle has log $\log\operatorname{Tr}T^N$. A run of $j-1$
edges has log $c_j$. In any proper edge subset, an interval of $l$ active
edges contributes $c_{l+1}-2c_l+c_{l-1}$, by telescoping on each run.
At the full cycle there are $N$ such proper intervals of each length
$1\le l\le N-1$. Removing their sum gives exactly $W_N$. This uses the
proper-interval subtraction already used for the radial fan in row 2146,
lines 125–136. Here the private temporal links of each annulus project
its two boundary arguments separately onto class functions.

There is a separate normalization check. With the horizontal weights set
to one, every open run has mean one and the class-function trace is
$1+\sum_{n\ge1}r_n^{4N}$. This is the genus-one character sum for the
closed lateral surface, with multiplicity one per representation.

For the sign, $c_N-c_{N-1}\le\log\lambda_0$ by the spectral measure of
$1$. Thus $W_N\ge\log(1+\gamma^N)\ge\gamma^N/2$.
In fact $W_N^{1/(4N)}\longrightarrow\gamma^{1/4}$. For the upper bound
let $p_0>0$ be the squared vacuum overlap of $1$ and let
$A=\operatorname{Tr}(T/\lambda_0)-1<\infty$. The excited trace is at
most $A\gamma^{N-1}$ after division by $\lambda_0^N$. In the open run,
$e^{c_j}/(p_0\lambda_0^{j-1})$ is between 1 and
$1+[(1-p_0)/p_0]\gamma^{j-1}$. Consequently
$W_N\le A\gamma^{N-1}+N[(1-p_0)/p_0]\gamma^{N-2}$.

**CITED for the rate.** Row 2146, lines 113–121, bounds
$0.232<\gamma^{1/4}<0.234$ at $\beta=1$. Its transfer estimate is reused
here. For the strict lower endpoint, its min–max bound is
$\gamma\ge r_1^4(1+3r_2-4r_1^2)/t^2$, with
$t\le1+r_1^4(1+3r_2)+10r_2^4$. GL4 and the Bessel recurrence give
$6/25\le r_1\le49/204$, $8/49\le r_2/r_1\le1/6$, $r_2\le1/24$.
Substitution gives $t<201/200$ and
$(6/25)^4[1+3(6/25)(8/49)-4(49/204)^2]>(29/125)^4(201/200)^2$.
Thus any uniform rate for the **full tori** must be at least
$\gamma^{1/4}$. The cover difference has growth strictly below
one, so this unbounded-rank test does not fire K1. Terms in the two full
coefficients common to the cover have cancelled. They can affect either
coefficient in absolute value.

## Bounding the signed sum across a cut

**ARGUED (choice of proof test).** An even torus can be split at two
opposite coordinate slices. For fixed seam sites, integrate the interior
links on each side. Call the resulting positive functions $F_A,F_B$ of the
seam links, where $A,B$ specify the occupied interior sites. Let $\mu$ be
the probability law on the seam links with the retained seam plaquettes
included once. With $h_A=F_A/\int F_A\,d\mu$ and $h_B$ defined likewise,
the part of the pressure coupling the two sides is exactly

$$
 L_{AB}=\log\langle h_A,h_B\rangle_\mu=\log(1+C_{AB}),\qquad
 C_{AB}=\langle h_A-1,h_B-1\rangle_\mu .
$$

Indeed the joint log equals the sum of the two single-side logs, each
including the seam, minus the seam log, plus $L_{AB}$. Normalizing every
plaquette by $H$ preserves the identity. A reflection identifies the two
half-lattices when desired. Interior site weights on the two halves factor
at fixed seam mask, including for complex $z$.

The signed estimate I tried uses a Hilbert-space quadratic form on the
two sums over masks. On signed real coefficients $c_A$ with $\sum c_A=0$,
integer replicas give

$$
 \sum_{A,B}c_Ac_B\langle h_A,h_B\rangle_\mu^j
    =\left\|\sum_A c_A h_A^{\otimes j}\right\|^2,\qquad j=1,2,\ldots .
$$

If the same kernels were positive for arbitrarily small positive real
$j$, differentiation at zero would give $\sum c_Ac_B L_{AB}\ge0$.
This would allow Cauchy–Schwarz on the signed mask contrasts of the log.
The first test is this necessary sign on three attainable masks. A negative
direction kills that use of replica positivity. The second test retains
both signs by expanding $\log(1+s C_{AB})$ and averaging each coefficient
over **all** site masks before setting $s=1$. Growth of its even moments
above one kills that series. The auxiliary variable $s$ is distinct from
the occupation $z$.

### A negative quadratic form on three Wilson masks

**PROVED.** Take as seam the eight sites around the perimeter of a
$2\times2$ square in the first two directions. Omit the central site.
The seam has no plaquettes. In one half, mask 0 is empty. Mask 1 extends
the eight-site ring one layer in direction 3 and fills the central site
there. Mask 2 extends the ring two layers and fills only the *last*
central site. Set every other site on this side to vacant. The fourth
coordinate is fixed. Use the reflected choices on the other side.
Every box fits in each torus of the question.

Each nonempty cap is an induced disk with eight lateral plaquettes per step
and four at the tip. The integrals on the seam are $h_0=1$,
$h_1=K_a$, $h_2=K_{a+8}$, $a=12$, with $K_l$ the normalized $l$-face
disk kernel of row 2144. This can also be seen by fixing the longitudinal
links. The top four-face disk gives $w^{*4}$ on its boundary. Moving
across one ring convolves its boundary holonomy with eight independent
central link weights. Thus

$$
 K_l(U)=1+\sum_{n\ge1}(n+1)r_n^l\chi_n(U),\qquad
 r_n=I_{n+1}(1)/I_1(1).
$$

The seam holonomy is Haar. Orthogonality follows from the sine formula
for $\chi_n$ integrated against $2\sin^2\theta\,d\theta/\pi$.
In particular $\chi_1=2u$ has squared norm one, as the moment check above
requires. The mean of every $K_l$ is one.

Write $S_{ij}=\langle h_i,h_j\rangle-1$. Its row and column 0 vanish.
For $i,j=1,2$ it is $\sum_{n\ge1}(n+1)^2 r_n^{a_i+a_j}$,
$(a_1,a_2)=(a,a+8)$. Put $x=r_1^a$, $\tau=r_1^8$ and choose the
zero-sum mask contrast $c=(1-\tau,\tau,-1)$. This choice cancels the
fundamental character in the linear part of the logarithm.

GL4 gives $r_1\le1/4$, $r_2/r_1\le1/6$. The recurrence gives
$1/r_1=4+r_2/r_1\le25/6$, so $r_2/r_1^2\le25/36<3/4$.
For $h\ge2$ the successive ratios of $(n+1)^2r_n^h$ from $n=2$
are at most $(4/3)^2/8^2=1/36$, giving
$\sum_{n\ge2}(n+1)^2r_n^h\le10r_2^h$.
In the following three estimates powers of matrix entries are entrywise.

1. $\sum c_i c_j S_{ij}$ is
   $\sum_{n\ge2}(n+1)^2r_n^{2a}(\tau-r_n^8)^2\le10\tau^2r_2^{2a}$.
2. $\sum c_i c_j S_{ij}^2$ is a sum of squares over ordered label pairs.
   The pair $(1,1)$ alone gives $16\tau^2(1-\tau)^2 x^4$.
3. Let $x_1=x$, $x_2=\tau x$. The tail estimate gives
   $0\le S_{ij}\le5x_i x_j$ for $i,j=1,2$. For $v\ge0$ the remainder
   $\log(1+v)-v+v^2/2$ lies between zero and $v^3/3$ by integration.
   The absolute error after taking the contrast is at most
   $(125/3)(\tau+\tau^3)^2x^6\le(500/3)\tau^2 x^6$.

Combining these estimates yields the explicit sign

$$
 \frac{\sum c_i c_j L_{ij}}{\tau^2 x^4}
 \le 10(3/4)^{2a}-8(1-\tau)^2+(500/3)4^{-2a}<-3/2 .
$$

Indeed $2a\ge8$, $10(3/4)^8<2$, $500/(3\cdot4^8)<1$ and
$8(1-\tau)^2\ge9/2$. For all sufficiently small positive $j$ the
quadratic form of $\langle h_i,h_j\rangle^j$ on this same $c$ is
negative, by its derivative at zero. Multiplying each $h_i$ by any
positive scalar adds only single-side terms to $L$, which this contrast
annihilates. The failure persists for unit-norm boundary states.
This test is of a signed estimate required on arbitrary masks.
The torus coefficient $a_k(V)$ sums a specific homogeneous site weight.

### Averaging the signed series over the whole torus

**PROVED.** The expansion of the seam log in powers of its centred overlap
fails even after the complete Bernoulli average. Use direction 3 as time.
Choose a torus large enough to embed $D=[0,2L]^2$ with one unused layer
around it in both planar directions. All occupied sites in the following
mask have fourth coordinate zero. At times $-1$ and $1$ retain all sites
of $D$. At time zero retain

$$
 G=D\setminus\{(i,j):i,j\text{ both odd}\}.
$$

All other sites are vacant, including the opposite cut. The edges of $G$
are the edges of a square grid of mesh two, each subdivided into two. It
has no elementary plaquettes. Adjacent cells share two edge segments and
the associated lateral plaquettes. This is a single connected array.

Let $U$ denote its seam links, $W$ the links of the full upper planar
layer, and $dU,dW$ product Haar. Fixing vertical links gives the same
conditional function on both sides,

$$
 F(U)=\int\prod_{p\subset D} w(W_p)
              \prod_{e\in E(G)}w(U_e W_e^{-1})\,dW .
$$

Integrating $U$ first and peeling the open plane shows that its Haar mean is one.
For each mesh-two cell $c$, let $u_c$ be the normalized trace around its
eight boundary edges. These $L^2$ functions have mean zero and squared
norm $1/4$. Distinct cells are orthogonal since one has an edge outside
the other whose Haar matrix mean vanishes. Moreover

$$
 \int u_c(U)F(U)\,dU=r_1^{12}.
$$

Given $W$, averaging each of the eight distinct $U$ links in the trace
multiplies it by $r_1$ and replaces the link by $W_e$ with the same
orientation. In the top planar measure peel faces outside $c$, from the
outer boundary along a dual forest, always using a link outside the loop.
The four inner faces give the disk convolution with fundamental eigenvalue
$r_1^4$. These statements also hold for cells at the outer boundary.
Bessel's inequality applied to the orthonormal functions $2u_c$ now gives

$$
 C_{AA}=\int (F-1)^2\,dU\ \ge\ 4L^2 r_1^{24}.
$$

For instance $L=5^{12}$ gives $C_{AA}>4$ since $r_1\ge6/25>1/5$.
Any even planar periods at least $2L+4$ suffice, with both other even
periods at least 26. There is no enumeration or approximation in this test.

Fix any such finite torus and take the genuine occupation probability
$p=1/2$. Write $C_Y$ for the overlap of the actual two halves of each
site mask with its actual seam law. The Taylor coefficient at order $2m$
of $|V|^{-1}\mathbb E_p\log(1+s C_Y)$ is

$$
 -\frac{\mathbb E_p C_Y^{2m}}{2m|V|}.
$$

Every term has the same sign. The exhibited mask alone gives a lower bound
$2^{-|V|}(4L^2r_1^{24})^{2m}/(2m|V|)$ for the coefficient magnitude.
These coefficients fail to tend to zero at $s=1$ even on this fixed torus.
The very small event probability cannot compensate growth in $m$.
Thus retaining the site sums inside every tensor power of the expansion
used in row 2146 does not make its extension to a whole cut convergent.

**PROVED (unit-norm correction).** Divide each boundary function by its
$L^2$ norm and take out the two one-side logarithms exactly. The remaining
overlap $J$ is in $(0,1]$. Its expansion
$-\log J=\sum_{m\ge1}(1-J)^m/m$ converges on each finite torus for
each mask. In the same grid take the upper slab as above and the lower
half empty. Then $J=1/\|F\|_2\le(1+4L^2r_1^{24})^{-1/2}$.
At $p=1/2$ this mask again has positive probability. For each fixed $L$,
the limit superior of
$(\mathbb E_p(1-J)^m/(m|V|))^{1/m}$ is therefore at least $1-J$.
Letting $L$ increase rules out any uniform geometric truncation in this
replica order. It does not rule out a bound in the **occupation rank** $k$.

## Verification and disposition

**ARGUED (external diagnostic).** From the lane directory run
`python3 -I -B ym4d-vdsign/check.py`. The short output is
`ym4d-vdsign/check.out`. Exact rational Bessel-series enclosures and
upper and lower log polynomials give
$-79990/10000\le c^\mathsf{T}Lc/(\tau^2x^4)\le-79989/10000$.
The script also counts induced faces and external box neighbours.
As a check on the winding formula, it expands the Bernoulli polynomial
directly over **column-site** masks, assigning independent formal symbols
to every open-run log and to the closed-cycle log. At $N=4,6,8$ it recovers
exactly $W_N$ after subtraction of the double cover. These small cycles
test the combinatorics. The proof for the stated periods is above.
The run took under a minute on one thread.

`ym4d-vdsign/Checks.lean` specifies the finite arithmetic for the two
Haar moments, the two induced disk face counts, the winding-rate lower
comparison, the sign margin and the wide-grid margin. Its intended trusted
base is Lean 4.36.0 with Init and kernel reduction. The file ends with a
`#print axioms` request for each theorem.
No Lean executable was available on PATH or in the permitted source trees,
so kernel replay is pending. The mathematical proofs above are hand
arguments. The certificate does not encode the Haar integrations,
thermodynamic limit, cover bijection or spectral proof.

**GUESSED.** The unrestricted signed upper rate at $\beta=1$ remains open.
At rank $4N$ the winding calculation leaves the complete common bulk
coefficient unbounded. At larger ranks the crossing graph can also contain
more than four vertices per layer. The signed gluing attempt fails at
conditional positivity of the seam log and at convergence of its
whole-cut replica expansion. The real-occupation example already defeats
that expansion. The unit-norm correction gives no uniform geometric
truncation. None supplies a singularity of $p_V$ in the occupation variable
after the thermodynamic limit, or growth at least one of a complete signed
coefficient family. The strong endpoint in rows 2116–2119 is $7/10$ and the weak
endpoint is existential. The cubic seed remains conditional at $\beta=1$.

RESULT: K4 by FINISH rule 13(c,g), failed repair of row 2150's K3. Signed (VD) is neither proved nor refuted at beta = 1 on even rectangular four-tori with periods at least 26. Any uniform rate must exceed 0.232. No upper rate below one or new endpoint is certified. The K3 tests concern the signed seam proof method.
