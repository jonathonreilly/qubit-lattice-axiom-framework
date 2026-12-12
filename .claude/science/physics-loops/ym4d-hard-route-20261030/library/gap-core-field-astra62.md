# Repo search

Row 1957. Research note at `cc8c65480`. The target-specific prior file
is absent. The November 8 search covered main and PRs 10114, 10133,
10134 and 10141. Its local Wilson-loop hit concerns a transfer
correlation. Rows 1951 and 1956 treat the full pressure and give a
separate bound on one head coefficient. The registry entry
`ST1-CORE-old` concerns outer-core substitution. [Search record](prior/repo-search-2026-11-08.md)

One local exact block gives entry from $y=13201/30000$, strictly
outside the zero-step ball. It has a positive plaquette head,
retains a fine Wilson plaquette signal, and gives a full residual
of norm at most $17/157464+2^{-27}<1/64$ at side $2^{16}$.
A second construction retains only winding circuits and gives a
smaller field norm. For the original side-two detour map the
fitted head has magnitude at most $49/864000$.
Its complete volume-uniform interaction
estimate at this coupling is open. These are author-side research
results. All new finite arithmetic certificates await the lead's Lean
run. [Row 1951](gap-core-step-astra62.md) · [Check 1956](gap-core-step-astra62-check-opus.md) · [CORE, row 1924](gap-middle-arch-fable.md)

**CITED.** On main at `8b11ae2bb`, `gap-ds-gauge.md`, 85–99 and
207–215, gives a conditional mixing test. PR 10141, `fp1.md`,
142–168, compares flat quadratic minima. PR 10114,
`MASS_GAP_LOCAL_BLOCK_ASTRA.md`, 106–149, tests a transfer
correlation. In the same PR, `MASS_GAP_CONSTRUCTION_ASTRA.md`,
§2.2–2.3, already shows that two disjoint coarse loops read a fine
covariance at order eight. Its kernel is the exponential soft kernel.
PR 10133, `MASS_GAP_CW_CROSSOVER_ATTACK.md`, 95–111, leaves its
openness estimate open. A search for a scalar exemption or the exit
norm with an exact marginal on main and the four PRs found no supplier.
Row 1886 gives a full bare-action expansion up to $1/6$ and stronger
estimates for restricted surfaces. Row 1892, lines 984–1037, takes
the full face-cumulant test to $4/11$, still below $11/25$.
Row 1912 and check 1916 give a
real-coupling mixing and period comparison at the target. The
interaction norm of the blocked logarithm is a different estimate.
[Row 1886](gap-strong-cluster-astra62.md) · [Row 1892](gap-strong-branch-astra62.md) · [Row 1912](gap-irx-dobrushin-astra62.md)

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as
authors of their text, distinguish mass preservation from observable
transport (outline 394–417). Their rooted expansion requires an
activity majorant (1271–1279, 1357–1373). CP1 counts the local vacuum
terms once (31904–31927). CA-I 157263–157293 preserves the additive
constant under its induction hypotheses. CA-I 49495–49508 treats
admission of backgrounds. These passages do not bound the activities
of the detour kernel at $11/25$. [Outline index](sa-index/README.md) · [Obligations](sa-index/obligations.md) · [Outline, pinned revision](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L1357-L1373) · [Complete account I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L157263-L157293)

## Integrate the coarse vertex rotations first

**PROVED (hand argument).** Use the local side-two kernel (D) of row
1951, with $\alpha=1/64$. Its detour mean $A_e(U)$ is a real
quaternion of norm at most one. It transforms at the two endpoints of
the coarse bond $e=ab$. Let $g_a$ be independent probability-Haar
rotations at the coarse vertices. Extend them by the identity on the
other fine vertices. For fixed fine field $U$ define

$$
 F_U(V;z)=\log\int\prod_{e=ab}
 (1+z\langle V_e,g_a A_e(U)g_b^*\rangle)\prod_a dg_a .
$$

Let $\mu$ be the normalized fine Wilson measure in any of the stated
sectors. Gauge invariance and Fubini give the **actual** marginal
$\rho'(V)=Z_f\,\mathbb E_\mu\exp F_U(V;\alpha)$. This identity keeps
the order of the last integral and the logarithm explicit.

In the expansion before the logarithm, a set of distinct bonds has
zero weight if some vertex has odd degree. Change $g_a$ to $-g_a$
there. Sets with disjoint vertices factor. Thus this is an exact gas
of nonempty connected even edge sets $S$. Two polymers conflict if
they share a vertex. Each activity divided by $z^{|S|}$ has sup norm
at most one and chord Lipschitz constant at most one at each of its
links, by the inner product bound. It is gauge invariant in $V$ by
Haar invariance. The minimum size is four on the exit tori.

For a fixed edge $i$ the number of such sets of size $k$ containing
$i$ is at most $7^{k-2}$. Indeed an even connected graph has a closed
trail using every edge once. One obtains it by splicing closed unused
trails at visited vertices until every edge is used. Start with $i$
in a fixed direction, take at most seven choices at each following
step, and use the forced last edge to the initial vertex. The torus
has no parallel edges. One trail determines one set. Through any
vertex the sum is at most four times the edge bound, by summing the
eight incidences and using degree at least two.

Use $R=1/16$ and $a_S=|S|/128$. The series of $e^u$ gives
$R e^{1/128}\le (1/16)(128/127)<1/15$. The weighted sum through
one edge, then the one through one vertex, are bounded by

$$
 B=\sum_{k\ge4}7^{k-2}15^{-k}=49/27000,\qquad 4B<1/128.
$$

An even connected set has at most $|S|$ vertices, by the degree sum.
These two inequalities verify the incompatible-activity criterion.
The rooted logarithm bound says that the absolute sum of clusters
through a marked polymer $S$ is at most $R^{|S|}e^{a_S}$, counting
multiplicity of the mark. In brief, order all incompatibility edges
of a labelled list. Kruskal's algorithm partitions its connected
subgraphs by their first spanning tree. The subgraphs for a tree form
an interval under inclusion. An extra edge is allowed exactly when
it comes after all edges on its tree path. The alternating sum on
each interval has modulus at most one. Sum the resulting rooted
trees by height. For root $S$ their descendant sums start at one and
iterate $T_S\mapsto\exp(\sum_{S'\sim S}R^{|S'|}T_{S'})$, where
$\sim$ means conflict here. Induction bounds them by $e^{a_S}$.
Expansion of the exponential accounts for the factorial of unordered
children. The connected coefficients give the formal logarithm by
partition into connected components. Absolute convergence then gives
the real logarithm from zero, since the product integral is positive
there for $0\le z\le\alpha$. This is the rooted estimate of Sussman
and Alpoge, with the preceding explicit activities. Mark a polymer
through $i$. The sum of absolute cluster majorants at $R$ through
$i$ is at most $B$.

Let $K$ be the sum of polymer sizes in a cluster, with multiplicity.
The union $X$ is connected, with $4\le|X|\le K$. A product of the
normalized activities has each link Lipschitz constant at most $K$
by telescoping. Group the real terms by $X$. In row 1912's norm

$$
 r(H)=\sup_i\sum_{X\ni i}2^{|X|}
       (\|H_X\|_\infty+|X|\max_{j\in X}\delta_jH_X),
$$

each majorant at $R$ pays an extra factor at most
$(1+K^2)(2\alpha/R)^K=(1+K^2)2^{-K}$. This decreases for $K\ge4$.
Consequently

$$
 r(F_U)\le (17/16)B=833/432000<1/512.                     \tag{1}
$$

After keeping total degrees below $m\ge4$, the omitted norm is at
most $B(1+m^2)2^{-m}$. This converges uniformly in the periods, the
fine field, and $y$. It also bounds the same expansion averaged
termwise against $\mu$. The head can be set to zero in (1).

**PROVED for the actual marginal.** The one-link Lipschitz cost
without the support weight is at most
$B\sup_{K\ge4}K(\alpha/R)^K=B/64$. The pointwise inequality for
$F_U$ survives exponentiation, integration, and the real logarithm.
Thus $\delta_i\log\rho'\le B/64$. Flip one link of a plaquette $p$
to its antipode in the product Haar projection of row 1951. Its
trace $x_p$ changes sign. It has Haar second moment $1/4$ by the
four equal coordinate moments on the unit sphere. Thus
$|4\int x_p\log\rho'|\le 4\delta_i\log\rho'\int|x_p|
\le B/32=49/864000<1/16384$. This bounds the signed fitted head
and its nonnegative part, also after subtracting any scalar.

The last fine integral still enters the norm question. Pointwise
Jensen interpolation gives the exact identity
$$
 \log(\rho'/Z_f)=\mathbb E_\mu F_U+
  \int_0^1(1-h)\operatorname{Var}_{\mu_{h,V}}(F_U)\,dh,\qquad
 d\mu_{h,V}=e^{hF_U}\,d\mu/\mathbb E_\mu e^{hF_U}.
                                                               \tag{2}
$$
On each finite torus this follows by differentiating the log
moment-generating function twice. Equation (1) controls the first
term of (2) in the requested norm. The second can contain products
on separated cycles. A connected support joining two such cycles
must pay for the intervening bonds.

**PROVED through degree seven for (D).** Give every edge a separate
noise variable. $F_U$ starts in degree four. Thus the actual
logarithm through degree seven equals the same truncation of
$\mathbb E F_U$ and has norm at most $833/432000$. There is an
explicit first coefficient outside this calculation. For a simple
circuit $p$ write $W_p^A=\operatorname{Re}\prod_{e\in p} A_e^{(p)}$,
using the adjoint on reversed edges. Successive vertex integrals on
$p$ join two adjacent edges with a factor $1/4$, by
$\int\langle g,a\rangle\langle g,b\rangle dg=\langle a,b\rangle/4$.
Cyclic invariance of quaternion real part gives the joined transports
in path order. At the last vertex,
$\int g A g^*dg=\operatorname{Re}(A)1$ by conjugation invariance.
For an elementary plaquette the result is $4^{-3}x_p W_p^A$.
For two vertex-disjoint plaquettes $p,q$, the coefficient of the
product of their eight distinct noise variables in the actual log is
$$
    4^{-6} x_p x_q\,\operatorname{Cov}_{\mu}(W_p^A,W_q^A).
$$
Indeed the only nonempty terms using just those edges are the two
complete cycles and their union. The logarithm subtracts the product
of the two means. The order-eight correlation mechanism in PR 10114
is prior work. Here it appears in the interaction itself.

On $0\le y\le441/1000$ the small-square constants below give
$|\operatorname{Cov}_{\mu}(W_p^A,W_q^A)|
\le\min(1,2^{31}s^{-d_f})$, with $d_f$ the distance of the two
fine supports. To check (10) of row 1912, the four coarse edges read
at most $4(2+6\cdot4)=104$ fine links. Changing one fine link in
$h(\langle P,S\rangle)P$ costs at most $2|\Delta P|+|\Delta S|$,
so the test has link Lipschitz bound 12 and oscillation at most two.
Use $n_+/n_-\le2$, $D\le2400$, $s^{11}<2$, and $1-q\ge1/200$
in (10). Cauchy–Schwarz gives the bound one. For widely separated
plaquettes along one coarse axis the fine separation is twice the
coarse distance up to a fixed additive constant. Since $s^2<2$,
this upper estimate cannot pay $2^{|X|}$ for the bonds joining
them. It gives no lower bound on the true covariance.

## A local exact step with an all-orders field bound

**PROVED (choice of block map).** The exit test in row 1924 allows a
choice of exact marginal. The following change to (D) gives an
example for that test. Only winding paths carry fine-field
information through this map. The preceding bounds apply to (D)
itself. Its last integral in (2) is still open.

Take any integer block side $L\ge2$. Use the two-link detour mean of
row 1951 for $L=2$, or use the straight $L$-link transport for other
$L$. The argument works for either choice of transport $A_e$,
including an average with $|A_e|\le1$ and $A_{-e}=A_e^*$. In the
coarse lattice, direct all links positively. After an edge in
direction $j$, continue at its endpoint in direction $j+1\pmod4$.
Denote this successor by $P$. Draw independent probability-Haar
rotations $g_e$ indexed by the directed edges. Given the fine field
and these rotations, draw the coarse links independently with densities

$$
  1+\alpha\langle V_e,g_e A_e(U)g_{P(e)}^*\rangle,\qquad
  \alpha=1/64.                                                   \tag{3}
$$

This reads one block transport and two neighboring rotations. It
uses the same rule at every site, period and sector. It is positive.
The linear term integrates to zero under $V_e\mapsto -V_e$, so the
integral of the kernel is one at each $U$. Integrating the rotations
makes the density invariant under coarse vertex gauges. Left multiplication
of each rotation by the gauge at its starting vertex absorbs the change. Fine endpoint
gauges are absorbed by right multiplication. The rule preserves each
unnormalized partition function separately.

One can impose all signed coordinate symmetries too. Take the
$M=2^4 4!$ signed orders of the four directions. Give each order its
own independent rotations. At each link average the linear term of
(3) over these orders, reading $V_e^*,A_e^*$ when its direction is
reversed. These are independent choices of order at the individual
links in the product expansion. The argument below includes this
local symmetric version and the single-order version ($M=1$).

Write $d=\operatorname{lcm}(n_0,n_1,n_2,n_3)$ for the four coarse
periods and $m=4d$. In one signed order the fourth successor translates
by one signed unit in each coordinate. A return must take a multiple
of four steps because the edge direction must return. The least
return then takes $m$ steps. The successor permutes the edges, so
every orbit is an edge-simple circuit of length $m$. Each order has
$4N/m=N/d\le d^3$ circuits, where $N=\prod n_j$.

Expand the conditional densities in (3), then integrate the rotations
and the normalized fine law. Each selected edge carries one order.
The sign flip of one rotation kills a term unless its edge and its
predecessor in that order are both selected or both absent. The
surviving terms are collections of complete circuits, with no
geometric edge used twice. A collection of $a$ circuits has degree
$ma$ and coefficient bounded by $(\alpha/M)^{ma}$ in sup norm.
After dividing out this factor the link Lipschitz constant is at
most one because the link occurs just once in the product of inner products.
Fine correlations of any sign and any range are allowed in this
bound. No factorization of the fine measure has been used.

Let $1+H=\rho'/Z_f$. The log series
$\sum_{k\ge1}(-1)^{k+1}H^k/k$ converges with the following norm
tail. A term containing $a$ circuits across its nonempty factors has
at most $2^{a-1}$ ordered compositions of $a$. Overcount each list
of chosen circuits by $(Md^3)^a$ and drop $1/k$. Its total sup
majorant is at most $(2d^3\alpha^m)^a$, since $M^{1-m}\le1$.
The product of the normalized factors has link Lipschitz constant
at most $a$. Attach a representative vertex of each circuit to the
first circuit by a shortest lattice path. Its length is at most
$\sum_j\lfloor n_j/2\rfloor\le2d$. The resulting connected support
has at most $2ma$ edges. One may average the allocation over choices
of representatives and equally short paths with the same total cost.
Every summand is gauge invariant by the rotation
integrals. At a fixed edge its cost in (1), even after including all
terms on the torus, is at most

$$
 (1+2ma^2)\,[2d^3(4\alpha)^m]^a
 \le [2^{1-2m}]^a .                                              \tag{4}
$$

Indeed $d^3\le2^{3d}\le2^m$, since $d\le2^d$ by induction.
Also $1+2m\le2^m$ for $m\ge3$ by induction and
$a^2\le4^{a-1}$ for $a\ge1$ since $(a+1)/a\le2$. Hence
$1+2ma^2\le2^{ma}$. Finally $4\alpha=2^{-4}$. In particular
$|H|<1$ because the density series for $H$ is bounded by the same
positive majorant restricted to $k=1$. This identifies the
absolutely convergent series with the real logarithm.

**PROVED for the actual marginal of (3).** With the head set to
zero, the whole field action $G=\log(\rho'/Z_f)$ has
$r(G)<2^{-46}$ on the exit tori. After keeping fewer than $h$ circuits,
the remainder is at most $2(2^{1-2m})^h$, $h\ge1$, since $m\ge24$.
This holds for every real $y\ge0$, including both row-1951 test
couplings. In the single-order version the fitted plaquette head
is also exactly zero. For any product in the log series, the edges
of odd multiplicity form a union of the disjoint complete circuits.
It cannot equal the four edges of an elementary face. Some edge
therefore has odd parity after multiplying by $x_p$, and its Haar
integral vanishes. In the symmetric version zero is an admissible
head. Its fitted head has magnitude at most $2\,2^{-46}/64$ by the
antipodal bound above. Each term contributing to the projection contains
the four plaquette links and pays $|X|2^{|X|}\ge64$ for its Lipschitz
cost. All supports in (4) contain a circuit winding
in time, so none enters the short-term comparison of row 1912.

The loss of local observables can be seen directly. Removing all
links across one cut in any direction breaks every circuit. After
integrating those links the density on the rest is exactly product
Haar, conditional even on the fine field (with rotations integrated).
Conversely, in a single signed order the conditional mean of the
half-trace of one full circuit $C$ is
$(\alpha/4)^m\operatorname{Re}\prod_{e\in C}A_e^{(C)}(U)$.
Indeed the first link moment conditional on the rotations is
$\alpha g_e A_e g_{P(e)}^*/4$. Multiply in path order and take
the real part. The intervening rotations cancel. At the identity
fine field the conditional mean is $(\alpha/4)^m$.
In particular the ordinary link-reflection form on the two interiors
of an even torus is $|\int f\,dV|^2$ under the normalized marginal.
The symmetric rule is reflection invariant. This map tests the
partition-function consumer $X(t)$. A step required to match local
Wilson observables would need a different test.

## A block that retains a local Wilson plaquette signal

**PROVED for bare Wilson.** A second rule keeps a local field signal
in every face orientation. It can use a fixed one-plaquette bias or
the one at the input coupling. Take $L\ge8$. For each coarse face $p$
pick a unit fine face $\pi_p$ at its centre and mark one of the four
fine links there. When several unit faces are equally central, use
any one. Uniform independent choices of ties and marked links give a
rule invariant under signed coordinate permutations. In the following
calculation condition on these choices.

Two central faces in distinct parallel coarse faces have base regions
separated by at least $L-2$ in one coordinate. For nonparallel faces
one coordinate runs within one fine step of the centre of a side on
the first face and is a multiple of $L$ on the second. The separation
is at least $L/2-1\ge3$. This argument uses periodic distances.
No unit fine plaquette contains two marks. Each $\pi_p$ contains
just its own mark. Given all unmarked links, the marked links are
therefore independent. Their joint conditional density is a product
because every Wilson term involves at most one marked link.

Write the signed fine plaquette as
$t_p=\epsilon_{\pi_p}x_{\pi_p}(U)=\langle U_\ell,P_p\rangle$ at
its marked link $\ell$ by cyclically ordering the trace. Thus $P_p$
is a signed unit three-link transport. Let $S_\ell$ be the sum of
all six such signed staples at $\ell$. Its norm is at most six.
Use the polynomial in the local fine links given by
$$
 D_p=\frac1{36}\,\langle U_\ell,
 |S_\ell|^2 P_p-\langle P_p,S_\ell\rangle S_\ell\rangle .
$$
The vector paired with $U_\ell$ is perpendicular to $S_\ell$ and
has length at most $|S_\ell|^2$. Thus $|D_p|\le1$. With unmarked
links held fixed, the Wilson link density is proportional to
$\exp(y\langle U_\ell,S_\ell\rangle)$. Reflection of the quaternion
coordinates across the line spanned by $S_\ell$ preserves sphere
Haar and this density, and changes the sign of $D_p$. If $S_\ell=0$,
$D_p=0$ already. Hence its conditional mean is zero at every coupling.

Put $B_p=(m_y+D_p)/3$, where the single-plaquette mean is
$$
 m_y=\frac{\int x(g)e^{yx(g)}dg}{\int e^{yx(g)}dg},
 \qquad x(g)=\operatorname{Re}g .
$$
Then $|B_p|\le1$ and its mean over the marked link is $m_y/3$.
Pairing $x$ and $-x$ gives $m_y>0$ at $y>0$. For $0\le y<1$,
its numerator is at least $y\int x^2dg=y/4$ by the positive even
moments, and its denominator is at most $(1-y)^{-1}$. In particular
$y(1-y)/4\le m_y\le1$.

Independently at each coarse link draw one of its six incident
plaquettes, with equal probabilities. Select a plaquette when all
four links drew it. The selected plaquettes share no edge. For
each selected $p$ sample its four coarse links jointly with density
$1+\lambda B_p\sigma_p x_p(V)$ against product Haar, $\lambda=1/64$.
Here $\sigma_p$ is the product of the fine twist signs tiling the
coarse face. Draw each remaining link from Haar. The density on a
selected face is positive and integrates to one since $\int x_p=0$.
This is a local probability kernel and preserves the mass of each
period and sector. Gauge invariance follows from invariance of the
quaternion inner product under the common endpoint rotations.
A change of twist sheet
multiplies $\sigma_p$ by the coarse boundary sign, since the interior
fine edge signs occur twice.

For a family of edge-disjoint faces $S$, the probability that all
are selected is $6^{-4|S|}$ by independence of the link choices.
The conditional integral of $\prod_{p\in S}B_p$ is
$(m_y/3)^{|S|}$. Expand the sampled densities, perform these two
averages and integrate the unmarked links. The **actual** field
density relative to its fine mass is exactly
$$
 \frac{\rho'(V)}{Z_f}
   =\sum_{S\ {\rm edge\text{-}disjoint}}\prod_{p\in S}\eta\,\sigma_p x_p(V),
 \qquad \eta=\frac{m_y}{3\cdot64\cdot6^4}=\frac{m_y}{248832}.      \tag{P}
$$
No factorization of separated Wilson loops was assumed. The block
uses their local conditional fluctuations. For one coarse face,
$\mathbb E[\sigma_p x_p(V)\mid U]=\lambda B_p/(4\cdot6^4)$.
On the selection event use $\int x_p^2=1/4$. Off that event each
other selected face meets $p$ in at most one edge, whose marginal
is Haar. Its links on $p$ are therefore independent Haar across
these faces. Consequently $\operatorname{Cov}(t_p,\sigma_p x_p(V))
=\lambda\,\mathbb E[t_p D_p]/(12\cdot6^4)>0$. In fact, for
$S_\ell\ne0$, let $P_\perp$ be the component of $P_p$ perpendicular
to $S_\ell$. The same reflection shows that the conditional mean
of $t_p D_p$ is $|S_\ell|^2\,\mathbb E_\ell
[\langle U_\ell,P_\perp\rangle^2]/36$. It is nonnegative and is
positive whenever $P_\perp\ne0$. Such exteriors have positive
probability. Start with identity links and set one link of another
staple to the unit quaternion $\mathbf i$. The five other staples
at $\ell$ do not use this varied link, so $P_p$ is real and $S_\ell$
has nonzero imaginary part. Use continuity and strict positivity of
the Wilson density on a neighbourhood. This works at any finite
coupling for each fixed choice of marks.
The unconditional coarse signed plaquette mean is $\eta/4$. This
transport concerns the marked plaquette fluctuation. Disjoint sets
of marked links are integrated independently given their exterior.
Freezing $m_y$ at $m_{11/25}$ throughout defines one fixed kernel,
independent of input coupling. All formulas still hold with this
replacement in $\eta$. The strict cross-covariance persists.

For the logarithm of (P) use the rooted tree bound proved above,
now with a plaquette as the elementary polymer and conflict at a
shared edge. At most 21 plaquettes conflict with a given one,
including itself. At $R=1/128$ and $a_p=1/2$ the sum of
$R e^{a_p}$ over conflicts is at most $21/64<1/2$, since
$e^{1/2}\le2$. Marking any of the six plaquettes at a link costs
at most $3/32$. A cluster of $k$ plaquettes has at most $4k$
connected support edges. Its normalized product has link Lipschitz
constant at most $k$. Thus the norm cost relative to its majorant
at $R$ is at most $(1+4k^2)(16\eta/R)^k$, with
$16\eta/R\le 2/243$. This decreases for integers $k\ge1$, since
the polynomial ratio is at most four. After keeping $k<h$ the tail is
bounded by $(3/32)(1+4h^2)(2/243)^h$ in norm (1), uniformly on
all the exit tori. A connected cluster with support size below half
the time period has the same lift and coefficient on the cylinder.
The signs in (P) give the required cut translation, also after
truncation and interpolation.

The $k=1$ term gives the Wilson head $\beta_c=\eta$. On the target
interval $11/25\le y\le Y<3/5$ it obeys the exact rational bounds
$$
 11/62208000\ \le\ \beta_c\ \le\ 1/248832,\qquad
 r\!\left(\log(\rho'/Z_f)-\beta_c\sum_p\sigma_p x_p\right)
 \le 17/157464<1/8192 .                                           \tag{P1}
$$
The head lower bound uses $1-y\ge2/5$. The zero head also gives
a full field-norm bound $5/1296<1/256$ using $h=1$.

**Exact head enclosure, new kernel receipt pending.** For the
coupling-dependent bias the degree-eight Haar sums give
$438541/10^{12}\le\beta_c\le438542/10^{12}$ at $y=11/25$ and
$438574/10^{12}\le\beta_c\le438575/10^{12}$ at $y=13201/30000$.
Indeed write $N_8,D_8$ for the two Taylor integrals through degree
eight. All surviving coefficients are positive. Each omitted tail
is at most $T=y^9/[9!(1-y/10)]$ by comparing term ratios. Thus
$N_8/(D_8+T)\le m_y\le(N_8+T)/D_8$. The Haar moments below give
$M_0=1$, $M_1=0$, $M_{k+2}=(k+1)M_k/(k+4)$, sufficient to replay
the four outward rational comparisons. At either input
$2048\eta<9/10000$. The norm of the field residual in (P1) is then
below $(3/32)17(9/10000)^2<1/750000$. The coarser bound in (P1)
holds from its uniform analytic majorant alone.

**PROVED for the Haar-fitted head of (P).** In all four directions
the signed projection also satisfies
$$
 \left|\sigma_p\,4\!\int x_p\log\rho'\,dV
           -\eta-\frac{31}{6}\eta^3\right|
 \le \frac{3\cdot65}{32^2}(2048\eta)^4 .
$$
To contribute through degree three, the projected plaquette and
the at most three plaquette factors must have even multiplicity on
every link. After deleting face pairs, each remaining square would
need four other squares to pair its edges. Two distinct squares
share at most one edge, and at most four faces entered the test.
Thus all faces pair. Degree two vanishes. The repeated $p$ term in
degree three costs $4\int x_p^4/3=1/6$. A distinct face $q$ yields
a term $x_p x_q^2$ only if it shares an edge with $p$. Restrict (P)
to the two faces to get the polynomial $1+a_p+a_q$, with
$a_p=\eta\sigma_p x_p$, so the cubic log coefficient of $a_p a_q^2$
is one. For compatible faces the polynomial factors. Each of the
20 conflicting distinct faces gives $4\int x_p^2 x_q^2=1/4$ by
Haar integration on an unshared edge of each face. This gives
$1/6+20/4=31/6$. A term in the projected tail must contain $p$,
so the antipodal estimate costs at most $1/32$ of its norm.
Use the $h=4$ tail. In particular the fitted signed head at
$13201/30000$ is between $438573/10^{12}$ and $438576/10^{12}$
using the pending degree-eight comparisons above.
If one fixes the fitted head from one untwisted reference plaquette
and uses it on all tori, its difference from $\eta$ costs at most
$480/10^{12}$ more in norm (1), by the plaquette decomposition of
row 1951. This choice also leaves the full residual below $1/64$.

For one **side-two** step there is a local version with the same
full-field bound $5/1296$. Use just the faces in spatial directions
1 and 2. At base $2x$ mark the
first positive 1-link of the unit $12$ fine face there. Two distinct
marks cannot occur on one plaquette, since their bases have even
coordinates and their directions agree. Keep the six equiprobable
choices at every coarse link and ignore plaquettes in the other
orientations. The derivation of (P) and the positive covariance still
apply. Choose the isotropic head zero for this anisotropic action.
As for (3) at side two, the remaining finite-pressure charge is a
separate condition.

**PROVED for ordinary link reflection on even tori.** The joint
coarse law before averaging the independent face labels has weight
$\prod_p(1+(\lambda m_y/3)\,1_{\{p\ {\rm selected}\}}x_p)$ in the
untwisted sector. Reflect across the two cuts halfway between layers.
The vertex gauges in the two interiors are independent, so averaging a
test on one side over its vertex gauges leaves the reflection form
unchanged. For these invariant tests set the crossing links to one by
gauge transformations. The crossing edges are disjoint, so their
rotations can be fixed independently. Haar invariance removes them.
Fix the face labels on these edges. Their incident faces
are each fixed as unoriented faces by the reflection. An interior
factor is paired with its reflected copy. On a crossing face the
trace becomes the dot product of the two equally oriented tangential
links. The selection indicator is a fixed zero or one from the
crossing labels times the two reflected indicators on those links.
The crossing factor is therefore one plus a nonnegative multiple
of a sum of four products of a real function and its reflection,
one per quaternion coordinate. Expanding the product of these
factors and integrating over the independent half measures gives
a sum of squared moduli. Finally average over the crossing labels.
This proves positivity for the all-orientation rule. The side-two
spatial variant also has this property for time reflection.

## The scalar left by a finite period

**PROVED using the period comparison of rows 1912/1916.** Both (4)
and (P1) bound a normalized density. The following construction
pays the finite-size part of $\log Z_f$ in the same norm. Let
$p(\mathbf M,z)=\log Z_f(\mathbf M,z)/\prod_i M_i$ for the bare
Wilson law on fine periods $\mathbf M$, in temporal sector $z$.
Write $+$ for the untwisted law. Use $L$ fixed before choosing a
torus, and put $\mathbf M=L\mathbf n$. The spatial periods can be
different.

Here is the input from (19) of row 1912. If one fine extent is
$a\ge48$, increasing it to any $v\ge a$ changes the untwisted
pressure per fine site by at most $C_0 s^{-a/8}$. In the time
direction this bound holds between any two of the temporal sectors.
Use $1<s\le\sqrt2$ and the constants below. To see the rectangular
scope, the comparison truncates both actions at size
$\lfloor a/16\rfloor$. The normalized discarded cost counts four
links per site. Away from the time cut the two conditional block
laws agree. In the telescoping block comparison there are at most
$a\prod_{i\ne0}M_i$ translates of the spatial square, and the
oscillation of an anchored slice costs at most $6\beta+r$ per link.
The transverse volume cancels on dividing by the total number of
sites. These are the only uses of the transverse volume in the proof
of (19), lines 295–311. The Wilson term and any excess plaquette
coupling are the same local lifts for every interpolation parameter.
Flipping the links on a spatial cut in one time slice moves the twist
by one slice, also in the excess term. For any *spatial* comparison
below use the untwisted Wilson law and permute the axes. The fine
periods in the examples meet the square's requirements under every
such permutation. [Period comparison and its hypotheses](gap-irx-dobrushin-astra62.md) · [Check 1916, item 5](gap-irx-dobrushin-astra62-check-opus.md)

Let $p_\mathrm{cyl}(L\mathbf n_{\rm sp})$ be the limit in time at
fixed spatial periods. The comparison is a Cauchy bound and gives
the same limit for every sector. Let $p_\infty(y)$ be the limit of
the untwisted pressure as all periods tend to infinity. For any two
large rectangles increase both to their componentwise maximum.
Changing one coordinate at a time proves the Cauchy property.
Taking the time limit first and then varying the three spatial
coordinates gives, with $u=\min_{i\ne0}n_i$ and $t=n_0$,

$$
 |p(L\mathbf n,z)-p_\mathrm{cyl}|\le C_0 s^{-Lt/8},\qquad
 |p_\mathrm{cyl}-p_\infty|\le3C_0 s^{-Lu/8}.                     \tag{5}
$$

Exempt exactly $cN=L^4 p_\infty(y)N$. Choose a shortest spatial
coordinate, with ties fixed by axis order. On each straight coarse
circle parallel to it put the constant $u L^4(p_\mathrm{cyl}-p_\infty)$.
On each time circle put $t L^4(p(L\mathbf n,z)-p_\mathrm{cyl})$.
There are $N/u$ and $N/t$ such circles. Their sum plus $cN$ is
exactly $\log Z_f(L\mathbf n,z)$. Each link belongs to at most one
circle of each kind. Constants have zero link Lipschitz cost.
All short spatial terms come from the same infinite-time cylinder
at fixed spatial periods and are common to all sectors. The time
terms have size $t$. No time term or term from (4) enters a
truncation at $k<t/2$. For (P), short field clusters have the common
lifts proved after (P). These statements persist under interpolation.
Thus the residual satisfies the period conditions of row 1912,
including its constants. Equal division among tied shortest axes
also works. The exempted $c$ is independent even of the spatial
periods. In row 1751's $X(t)$ it cancels before and after averaging
the sectors. [Definition of $X(t)$, row 1751](gap-cont-ct4-fable.md)

If $A=s^{L/8}\ge4$, then $v\,2^v A^{-v}\le4/A$ for integers
$v\ge1$, since $v\le2^v$. From (5) the sum of the two scalar costs
in norm (1) is at most

$$
                 16 L^4 C_0/A .                                  \tag{6}
$$

Here are two choices with rational certificates. The first uses
only the small spatial square. The second extends the input range.

* **Near the requested input.** For $0\le y\le441/1000$, take $r=0$,
  $s=20001/20000$ in (17) of row 1912. The Wilson one-link factor
  there is $1/4$ at zero residual. Thus
  $\tau\le s(441/440)$, the denominator of (17) is positive,
  and its ratio is below $199/200$. The eight-square block has
  $D\le2400$, $g=1$, $n_-\ge1$. From
  $\log s\ge(s-1)/s$ and $6y\le3$, take
  $C_0=2^{38}>8\cdot2400\cdot3\cdot200\cdot20001$ in (19).
  Set $L=2^{25}$. Bernoulli's inequality gives $s^{20000}\ge2$
  and $L/8\ge209\cdot20000$. Thus $A\ge2^{209}$ and (6) is
  at most $2^{-67}$. This includes $13201/30000$, which row 1951
  proved is outside even the zero-step ball.

  Shorter sides suffice. All coarse periods are at least six, so
  the proof of (6) also gives $4L^4C_0(4/A)^6$ by
  $v2^v A^{-v}\le(4/A)^v$. In (17) set $s=1+1/j$ and
  $\tau=\max(1,sy/(11/25))$. The following rational comparisons
  use its positive denominator $1-(31/5)(\tau-1)$.

  | Input through | $j$ | $1/(1-q)$ below | $C_0$ | $L$ | $A$ at least | Scalar norm at most |
  |---|---:|---:|---:|---:|---:|---:|
  | $13201/30000$ | 350 | 400 | $2^{33}$ | $2^{16}$ | $2^{23}$ | $2^{-27}$ |
  | $441/1000$ | 1000 | 40000 | $2^{42}$ | $2^{18}$ | $2^{32}$ | $2^{-64}$ |

  To check a row with reciprocal cap $J$, multiply
  $[(83/85)+(1-1/J)(31/5)]\tau$ and compare it with
  $(1-1/J)(36/5)$. The displayed $C_0$ exceeds
  $8\cdot2400\cdot3J(j+1)$. Bernoulli gives
  $A\ge2^{\lfloor L/(8j)\rfloor}$. Substitution in the
  six-period bound gives the last column.

* **Larger interval.** Put $P=2^{40}$, $b=6P^2+2P$,
  $h=P+3$, and $b_0=5041/10000$. Let $Q$ be the exact rational
  bulk and boundary sum in row 1912, lines 327–334, and
  $\Delta=1-Q$. One exact endpoint supplied by these inputs is
  $Y=b_0+\Delta/(30720 b)$. At $y\le Y$ use Wilson head
  $\min(y,b_0)$ on the **fine** lattice. Put the excess on
  elementary faces. Its norm is $480(y-b_0)_+\le\Delta/(64b)$
  by row 1951. This is exactly the sufficient radius in (21) of
  row 1912. This fine-input certificate itself ends at $Y$. In the
  ordinary sector flip one link at the identity. For $y>b_0$ the six
  incident faces change the residual by at least $12(y-b_0)$ for
  any head at most $b_0$. Row 1951's forest argument charges at
  least $16(1+4)|\Delta_iR_X|/2$ for each changing term in norm (1).
  Thus every such decomposition costs at least $480(y-b_0)$, even
  with a scalar exempted. The upper budget holds throughout the
  interpolation. The analytical
  square comparison is from rows 1885/1894, with the corrected
  tail in check 1894, F7. Its finite bulk certificate has a
  kernel receipt. In this invocation both planar fine periods
  exceed $P+2$, also after permuting the axes. [Square bound](gap-irx-dobrushin-astra62.md) · [Corrected tail](gap-band-carbon-check-opus.md) · [Carbon kernel receipt](../carbon5/RECEIPT-BandStrongEdges.md)

  For a fully explicit side, the strict integer comparison for $Q$
  has denominator at most $10^{47}2^{74}<2^{234}$. Indeed the
  bulk denominator is $10^{15}v(v-h_0)$ with $v=10^{16}$ and
  $0\le h_0<v$, and the boundary denominator is $2^{34}2^{40}$.
  Hence $\Delta\ge2^{-234}$. Take $s=1+2^{-278}$ and
  $1-q\ge2^{-235}$ by (21), since $h\le2^{41}$. We may decrease
  its distance weight and keep its contraction bound. Here
  $D\le6b<2^{86}$, $r<1$, $6b_0+r\le 4$ (in fact
  $r\le1/(64b)$), and $\log s\ge2^{-279}$.
  In (19), $g=1$, $n_-\ge1$, so $C_0=2^{606}$ suffices, including
  the additive $16r$. The other decay factor $2^{-1/16}$ in (19)
  is at most $s^{-1/8}$. Set $L=2^{292}$. Bernoulli gives
  $A\ge2^{2048}$, because $L/(8\cdot2^{278})=2048$.
  Hence (6) is at most $2^{-270}$. This large side uses just
  the denominator bound on the positive margin.

  **Smaller side, new kernel check pending.** The exact arithmetic
  replay gives
  $\Delta=18620016863213790858271126013562958126927381/
  70514118396246650000000000000000000000000000000>2^{-12}$.
  The proposed Lean check reads the old packed table directly.
  With this margin take $s=1+2^{-56}$, $1-q\ge2^{-13}$,
  $C_0=2^{162}$ and $L=2^{68}$. Now $A\ge2^{512}$, giving (6)
  at most $2^{-74}$. The larger side above does not need this
  additional table evaluation.

Adding (P1) to the scalar charges gives a positive head at most
$1/248832$ and a **full** residual at most $17/157464+2^{-27}$
at $13201/30000$ with $L=2^{16}$. The residual is at most
$17/157464+2^{-64}$ through $441/1000$ with $L=2^{18}$, and
$17/157464+2^{-270}$ through $Y$ with $L=2^{292}$. Each is below
$1/64$, since $17/157464<1/8192$ and $2^{-27}<1/8192$.
For (3), adding (4) gives a coarse head of zero and a full residual
strictly below $2^{-46}+2^{-67}<1/64$ on the first interval, or
below $2^{-46}+2^{-270}$ on the second. Each example is one
four-dimensional exact-marginal step with a fixed isotropic side.
One may also realize the same large volume ratio by a finite
sequence of dyadic exact steps, using (3) at the final step.
The earlier input to that step can be any gauge-invariant positive
law because (4) is uniform in it. The masses throughout are the original
fine masses. This supplies a counterexample to universal exclusion
after every number of steps from every exterior Wilson input.

## A finite upper bound when the block side is fixed

**PROVED using rows 1143/1144, 1912/1916 and 1951/1956.** Fix a
spatial cube of coarse side $n\ge10$ and a total block side $L$.
Every exact map into the compatible scalar-exempt ball must satisfy
$$
                         y\le 45+7\,200\,360\,n L^2 .              \tag{7}
$$
For a single admissible coarse volume $N$ one also has
$\log(Z_+/Z_\epsilon)\le (1089/3125+1/16)N<N/2$, where $\epsilon$
twists one time-space plane. The scalar cancels there. Each residual
changes $\log Z$ by at most $2N/64$ by (A) of row 1951. Its (B)
bounds the periodic head by $(9/5)(11/25)^2 N$, and Haar Jensen
bounds the twisted head below by zero. Row 1143, (6), already
shows this one-box test fails eventually at fixed $L$. To obtain
the polynomial bound (7), use all time periods at the same $n$.

Let $n_f=Ln$. In ordinary periodic fine volume $V=n_f^3 T$ put
$F_T(y)=\log\int e^{-y A}dU$, $A=\sum_p(1-x_p)$ and let $u_T$
be the mean of one time-space plaquette. The convention shift
cancels from every normalized expectation and transfer eigenvalue
ratio. By translation, positivity of $A$, and convexity of $F_T$,
$$
 1-u_T\le \langle A\rangle/V
       \le 2\,[F_T(y/2)-F_T(y)]/(yV).
$$
In row 1143's comb comparison set $M=3V-3$,
$Q_f=\max(n_f^2,n_f T)$, and $I(s)=\int e^{-s(1-x)}dg$. Its
upper bound at $y/2$ is $I(y/4)^M$ after dropping the commutator
integral, whose integrand is at most one. Its lower bound at $y$
is $I(30y)^M J_+(5Q_f y)$, where $J_+$ integrates the action of
the six commutators of four Haar holonomies.
[Row 1143, (1) and (8)](gap-solve-astra62.md) · [Check 1144](gap-solve-check-opus.md)

The bound $I(y/4)/I(30y)\le120^{3/2}$ follows by substituting
$w=s(1-x)$ in the Haar density. Up to a common positive factor,
$s^{3/2}I(s)$ is the integral of
$e^{-w}\sqrt w\sqrt{(2-w/s)_+}$ over $w\ge0$, increasing in $s$.
Also $-\log J_+(5Q_f y)=O_{n_f,y}(\log T)$ as $T\to\infty$.
Indeed on four chord balls $|h_i-1|\le1/\sqrt s$ each commutator
has chord from 1 at most $2/\sqrt s$, by subtracting
$h_i h_j-h_j h_i$. Each ball has Haar mass at least $c s^{-3/2}$
for $s\ge1$, as follows by integrating the density proportional to
$\sqrt{2v-v^2}$ from $0$ to $1/(2s)$. Thus
$J_+(s)\ge e^{-12}c^4s^{-6}$. Dividing by $V$ removes this term
in the limit at fixed $y$. We obtain
$\liminf_T u_T\ge1-9\log(120)/y>1-45/y$.
The first eight positive Taylor terms of $e^5$ sum to more than 120.

Let $m_i$ be the energy above the periodic vacuum at the bottom of
the sector odd under the $i$th spatial centre flip. Row 1143's two
ribbon inequalities, checked in row 1144, give
$4\langle P(0)P(k)\rangle_T\ge u_T^{n_fk}$ for a spatial Polyakov
loop $P$ and $T>k$ whenever $u_T\ge0$. They apply Jensen to a positive
transfer moment, first along the space ribbon and then along time.
In the cylinder limit the left side is at most $4e^{-k m_i}$,
since $P$ times the normalized vacuum is in that sector and has
norm at most one. If $y>45$, take $T\to\infty$ and then $k$th
roots as $k\to\infty$. Integrating $1/(1-v)$ gives
$$
                 m_i\le -n_f\log(1-45/y)\le45n_f/(y-45).
$$

On the coarse side (19) of row 1912 for the **ordinary sector alone**
gives a uniform constant $C$ and
$\Omega=(20001/20000)^{-1/8}$. Exact mass transport and the common
scalar give
$\log[Z_+(Lt)/\lambda_0^{Lt}]\le Cn^3t\Omega^t$, where $\lambda_0$
is the fine vacuum eigenvalue. Indeed the fine transfer trace has
limiting log pressure per fine time $\log\lambda_0$. Its normalized
trace decreases to the vacuum multiplicity by positivity and trace
summability. The additive term $cn^3 t$ drops out of the comparison.
The vacuum and one charged eigenvalue contribute at least
$1+e^{-Ltm_i}$ to the normalized trace. Since $e^v-1\le2v$ for
$0\le v\le1/2$, taking $t$th roots gives
$Lm_i\ge-\log\Omega\ge1/(8\cdot20001)$. Combining the two gap bounds
proves (7). For $y\le45$ it holds directly.

**PROVED for (D) under entry.** In any ball representation the
magnitude of the head is at most $|b_H|+r/32$. Indeed a residual
term contributing to $4\int x_p R$ must contain every edge of $p$.
The antipodal bound costs at most $2\delta_i R_X$ for one such
edge $i$. Summing uses $|X|2^{|X|}\ge64$. The chosen Wilson head
itself projects to its signed coefficient. Thus (D) would have
$\beta\le49/864000+1/2048<1/1024$. In row 1912's single-link test
(2) take the distance weight $s=2$. Its budgets satisfy
$\omega,\rho_2\le r\le1/64$, also after truncation and interpolation.
The tilted slope $K(\omega)$ there is below one by
$e^{2\omega}\le32/31<2$ and $\sqrt3>1$ in its two summands.
The contraction is below $36/1024+1/64<1/16$. Formula (19) now gives
$Lm_i\ge(\log2)/16>1/32$. The fine gap bound implies
$y<45+1440\,n L^2$ for (D), with $L=2$.

This also gives a necessary estimate directly on the first two-loop
coefficient. For disjoint plaquettes the conditional first moments
in (D) give $\operatorname{Cov}_{\rho'}(x_p,x_q)
=(\alpha/4)^8\operatorname{Cov}_{\mu}(W_p^A,W_q^A)$, where
$\rho'$ is normalized in this covariance. The one-link covariance
bound (4) of row 1912 applied with $s=2$ then requires
$|\operatorname{Cov}_{\mu}(W_p^A,W_q^A)|
\le 5(4/\alpha)^8 2^{-d_c}$, with $d_c$ the coarse support distance.
Here $\delta_i x_p\le1$, the oscillation is at most two, and
the test on the second plaquette uses four edges, giving a
prefactor at most $4/(1-1/16)=64/15<5$ before undoing the kernel.

**PROVED for (3) and (P) under full entry, including the scalar.**
Their field bounds give a stronger necessary condition,
$$
                         y<45+180\,n L^2 .                        \tag{8}
$$
To see it, take the product-Haar mean of the full log density in any
compatible representation at head at most $11/25$ and radius $1/64$.
The head has mean zero. At periods $v\ge t$ the means of the terms
of size at most $k=\lfloor(t-1)/2\rfloor$, divided by the number
of sites, agree in the untwisted sector by the common lift. Each
tail costs at most $4r\,2^{-k}$ per site by counting at the links.
For (3) the same Haar mean is $\log Z_f+\int G\,dV$. The absolute
value of the latter integral is bounded by
$\sum_{a\ge1} (2^{1-2m})^a\le4\,2^{-8t}$ on the whole torus,
by (4) before any root restriction and $m\ge4t$. For (P) compare
the two Haar means of its normalized logarithm per site directly.
Its head averages to zero. Its two compatible cluster tails together
cost at most $8(17/157464)2^{-k}$ per site by (P1), valid with the
same upper bound at every $y\ge0$ since $m_y\le1$. The side-two
spatial version uses $5/1296$ in place of $17/157464$. Letting $v$ tend
to infinity gives a bound of the form $C_n t\,2^{-t/2}$ on
$\log[Z_+(Lt)/\lambda_0^{Lt}]$. The same trace argument yields
$Lm_i\ge(\log2)/2$. Since $\log2>1/2$, (8) follows. For example,
on spatial side ten with one side-two step this gives $y<7245$.
These exclusions concern a fixed side. Allowing $L$ to depend on
$y$ changes the question.

**PROVED (existence of a maximum for a fixed rule).** For (3) and
(P) at each certified large side, the set of couplings entering the compatible
closed ball is nonempty, closed and bounded. Boundedness follows from
(8) at $n=10$. For closedness let $y_j\to y$. On each fixed torus
the log marginal converges uniformly, since changing the bare
coupling by $\delta$ changes the log density by at most
$6L^4N|\delta|$ pointwise for a fixed kernel. For the version of
(P) that varies its bias, $m_y$ is continuous by the bounded
Haar integrals, and (P) is positive on the compact link space.
The same uniform convergence follows. In an admissible decomposition the scalar
per site is bounded along the sequence by evaluating on one fixed
torus, where its other terms cost at most $6(11/25)N+2rN$ by row 1951 (A).
The head is in a compact interval. On each finite support the residual
functions are uniformly bounded and Lipschitz by norm (1). Take
subsequences on finite nets of the compact link spaces, then a
diagonal subsequence over finer nets, supports, periods and sectors.
The Lipschitz bounds give uniform convergence on each support.
Its limiting Lipschitz constant is at most the lower limit.
Each torus has only finitely many connected supports. The action
identity, norm bound, common short lifts and fixed twist translations
therefore pass to the limit, with one common limiting scalar.
This proves attainment at fixed $L$. The bounds leave the location
of that maximum open.

## Fine Wilson coefficients and remainders

**PROVED.** The circuit expansion bounds all fine Wilson moments
before any of them are evaluated. There is also a convergent rational
procedure for the coefficients at either of the near-ball inputs,
or any rational $0\le y\le Y<3/5$. This specifies both expansions.
Both coarse cluster tails are uniform in the coarse norm. Row 1951,
(E), used the fine Taylor expansion for the pressure.

On each of the $F$ fine faces truncate $e^{y\epsilon_p x_p}$ at
degree $j$. A uniform relative error bound is
$$
 d_j=\frac52\frac{(3/5)^{j+1}}{(j+1)!}
                   \frac1{1-3/[5(j+2)]}.
$$
The omitted term ratios are at most $3/[5(j+2)]$, and
$e^{3/5}\le1/(1-3/5)$. Set $v=Fd_j\le1/8$, increasing $j$ as
needed. The polynomial product is positive. Its ratio to the
original product is in $[1-v,(1-v)^{-1}]$ by the binomial bounds
$(1-d_j)^F\ge1-v$ and $(1+d_j)^F\le\sum_{k\ge0}v^k$.
The ratio of the two normalized measures is consequently between
$(1-v)^2$ and $(1-v)^{-2}$. Its deviation from one is at most $3v$.

For (P) only the single-plaquette mean needs a fine integral.
Replacing its weight by the one-face polynomial changes $m_y$ by
at most $3d_j$ when $d_j\le1/8$. The two means have magnitude
at most one, so the difference of their $k$th powers costs at most
$3k d_j$. The rooted majorant at $R$ then pays at most
$(9/32)d_j\sup_{k\ge1}k(1+4k^2)(2/243)^k=5d_j/432$.
The ratio of consecutive factors is at most $8(2/243)<1$.
Adding $(3/32)(1+4h^2)(2/243)^h$ includes the omitted clusters.
This full-field error is uniform in the periods and sectors. The
head alone has error at most $3d_j/248832$.

Each normalized circuit-collection moment in (4) then changes by
at most $3v$, also for a one-link difference quotient at an incident
link. This follows by integrating the bounded product or its
difference quotient against the difference of the measures. In a
product for the logarithm with $a$ circuits there are at most $a$
factors. Telescope the measure changes one at a time. For each
changed factor the product has sup bound $3v$ and link Lipschitz
bound at most $3va$ by the same product rule. Thus replacing the
fine measure in all terms with fewer than $h$ circuits, then stopping,
costs in norm at most
$$
     3v\sum_{a\ge1} a q^a + 2q^h
       =3v\,q/(1-q)^2+2q^h,\qquad q=2^{1-2m}.
$$
For prescribed accuracy this gives a finite choice of $h$ independent
of the torus and a finite choice of $j$ depending on its face count.
For example, on the side-two block of $10^3\times6$, $F=576000$,
and $j=12$ gives $v=59049/187128906250<2^{-19}$. No sampled or
floating-point expectation enters the bound.

**PROVED for the full side-two (D) on each fixed torus.** There is
a convergent norm expansion also for its actual logarithm. Its error
bound depends on the volume. Write $E=4N$, $B(V)=\rho'(V)/Z_f$,
$a=(1-\alpha)^E$, $b=(1+\alpha)^E$ and
$\tau=1-a/b=1-(63/65)^E$. Positivity of every conditional factor
gives $a\le B\le b$. Put $D=1-B/b$. Then $0\le D\le\tau<1$ and
$\delta_iD\le1/65$, since varying one factor costs at most
$\alpha(1+\alpha)^{E-1}$. Use
$\log B=\log b-\sum_{k\ge1}D^k/k$. Assign this finite-volume
correction to the connected set of all $E$ links. Omitting $k\ge h$
costs at most
$$
 2^E\left(\frac{\tau^h}{h(1-\tau)}
              +\frac{E\,\tau^{h-1}}{65(1-\tau)}\right)
$$
in norm (1). The second term follows by telescoping $D^k$ at
one link. This series sums to the exact answer for each period.

Replace the fine measure first by the positive polynomial weight
above, and call the density $\widehat B$. The product and its
one-link difference quotient give
$|\widehat B-B|\le3vb$ and $\delta_i(\widehat B-B)\le3vb/65$.
Every $B_\theta=(1-\theta)B+\theta\widehat B$ is at least $a$
and satisfies $\delta_i B_\theta\le b/65$. Integrate
$(\widehat B-B)/B_\theta$ from zero to one. With $w=b/a$, the
extra error in norm is at most $3v\,2^E[w+E(w+w^2)/65]$.
Both errors tend to zero at fixed $E$ as $h,j$ increase.
Their full-support cost and $\tau\uparrow1$ prevent their use as
a volume-uniform proof that (D) enters. The explicit root estimate
through degree seven above avoids this whole-torus cost.

For rational $y$ all finite coefficients so obtained are rational
polynomials in the external link coordinates, divided by positive
rational normalizers. For a Haar quaternion any odd coordinate
power integrates to zero. With powers $2a_1,\ldots,2a_4$ the
integral is $\prod_i(2a_i-1)!!/[4\cdot6\cdots(2+2\sum_i a_i)]$,
with empty products one. Integrate four independent standard
Gaussians first coordinate by coordinate and then in polar
coordinates. Integration by parts gives the double factorials and
the radial moment $4\cdot6\cdots(2+2\sum_i a_i)$, proving the
formula. The same rule applies to the auxiliary rotations and the
polynomial detours. For $c$ one may telescope the untwisted cube
pressures on successive doubled fine sides. At side $a$ their
remaining error relative to $p_\infty$ is at most $4C_0s^{-a/8}$
by the four period comparisons. A fine face truncation costs at most
$6d_j/(1-d_j)$ per fine site by the one-face log estimate. The
logarithm of a positive rational $z$ can in turn be evaluated from
$w=(z-1)/(z+1)$ by integrating $2/(1-w^2)$ from zero. After $k$ terms
the absolute error is at most
$2|w|^{2k+1}/[(2k+1)(1-w^2)]$. The value of $c$ need not be
computed to prove its commonality.

## Verification

The analytic implications are hand proofs. The new integer and
rational checks have a Python replay and a Lean input. Python
recomputed the Carbon margin from the integer profiles, checked the
plaquette, contraction, pressure and tail budgets, and traced every
edge in a mixed-sign order on $10\times10\times6\times6$. The replay
completed in under a minute with one BLAS thread. The permutation
proof covers every period. The small pressure tests and the
$2^{292}$ side use the hand comparisons above and previously
kernel-checked inputs. The extra table evaluation for
$2^{68}$ and the printed reduced fraction for $Y$ have a pending new
kernel check. [Python replay](../ym4d-core-field/check_bounds.py) · [Lean input](../ym4d-core-field/CoreField.lean)

Run from the lane folder. The lead-side commands use Lean 4.36.0,
its core library, and the two pinned repository modules. Their
receipts report no axioms for the cited integer theorems. The new
file uses definitional kernel reduction and prints the axiom set of
each theorem. The lead runs the new Lean checks. For any run expected
to take over a minute, hold the repository numeric lock and keep the
thread limits at one.
[Strip receipt](../ym4d-irx/RECEIPT-StripBounds.md) · [Carbon receipt](../carbon5/RECEIPT-BandStrongEdges.md)

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  python3 -I ym4d-core-field/check_bounds.py
cert_dir=$(mktemp -d /tmp/sa-gap-core-field-lean.XXXXXX)
(cd carbon5 && lean -j1 -M 4000 -o "$cert_dir/BandStrongEdges.olean" BandStrongEdges.lean) &&
  (cd ym4d-irx && lean -j1 -M 4000 -o "$cert_dir/StripBounds.olean" StripBounds.lean) &&
  LEAN_PATH="$cert_dir${LEAN_PATH:+:$LEAN_PATH}" lean -j1 -M 4000 ym4d-core-field/CoreField.lean
```

## Summary

| Exact map and scope | Head | Residual in norm (1) | Scalar |
|---|---:|---:|---|
| Row 1951, unchanged, side two | Fitted magnitude $\le49/864000$ | $\le833/432000$ through degree seven. Uniform full norm open. | The finite-period charges still need a side-two bound. |
| Rule (P), one spatial orientation, side two | $0$ is admissible | Entire field action at most $5/1296$ with a nonzero local plaquette signal | The finite-volume scalar still needs a side-two bound. |
| Rule (P), all orientations, $L=2^{16}$, $y=13201/30000$ | $m_y/248832>0$ | Full residual at most $17/157464+2^{-27}$ | $c=L^4p_\infty(y)$, identical for every period and sector. |
| Rule (P), $L=2^{18}$ through $441/1000$, or $L=2^{292}$ through $Y$ | $m_y/248832$ | Full residual at most $17/157464+2^{-64}$ or $17/157464+2^{-270}$, respectively | Same construction. |
| Rule (3), any side including two, any finite Wilson $y\ge0$ | $0$ | Entire $\log(\rho'/Z_f)$ below $2^{-46}$ | The finite-volume $\log Z_f$ still has to be split. |
| Rule (3), $L=2^{25}$, $0\le y\le441/1000$ | $0$ | Full residual below $2^{-46}+2^{-67}$ | $c=L^4p_\infty(y)$, identical for all periods and sectors. |
| Rule (3), $L=2^{292}$, $0\le y\le Y$ | $0$ | Full residual below $2^{-46}+2^{-270}$ | Same construction. |

**ARGUED / open.** $Y=5041/10000+(1-Q)/(30720b)$ is the largest
input certified here by the stated large-square perturbation
budget. For the fixed rules with a certified entry, the maximum is
attained. For example $Y\le y_{\max}(2^{292})<45+1800\cdot2^{584}$
for (P). Its value is unknown. Bound (7) applies to any fixed side
and (8) is sharper for (3) and (P). Monotonicity of entry is open.
The field actions of (P) and (3) alone fit for every finite $y\ge0$.
The common scalar and its
finite-period residue account for the difference. The separate
weak-zone task of row 1949 and entry for general release actions in
$B(y_c)$ remain open. No GUESSED value enters a bound.

RESULT: Bare Wilson enters the scalar-exempt ball in one local exact step from $13201/30000$, and through $Y>5041/10000$ at the larger fixed side. Rule (P) retains a fine plaquette signal and has a positive head, a convergent field remainder, and one common bulk scalar. The true largest input and the full norm for the original side-two detour map remain open. New Lean receipt pending.
