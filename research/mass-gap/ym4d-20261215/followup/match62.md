# MA62. A pressure cost for locally persistent Wilson events

18 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-match62. Same-lineage working argument on [e4bcd773](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/e4bcd773). No framework axiom, empirical input, independent review or formal verification.

A normalized hidden invariant would force a finite-volume pressure excess at least $\log 2$ in the large physical cube test below. This applies even when its supporting probability goes to zero. The key is to propagate a four-copy event through **all four directions** and remove its initial probability at fixed cutoff. A separate reverse relative entropy test can convert a sufficiently high normalized event return into bounded matching. The needed large-coupling estimates are open.

## 1. Two sizes and two laws

Use pure four-dimensional SU(2) Wilson, probability Haar and weight $\exp(\beta\sum_p\operatorname{ReTr}(U_p)/2)$, $0<\beta<\infty$. On the infinite lattice take a translation invariant Gibbs law $\mu$ with the axial and all six swap symmetries and reflection positivities of [MA54 §§1–4](match54.md). These are inputs. Use positive axial transfer $R[1]=[1]$ on each reflected completion. Write $p_\infty$ for bulk log partition per vertex with this normalization. On an ordinary periodic rectangular four-torus $T$ write
$$
          \Delta(T)=\log\mathcal Z_T-|T|p_\infty,\qquad \pi_T
          =\text{its normalized Wilson probability}.
$$
No identification of the two local laws is assumed. For a cube of side $s$, with $d_s$ and full Perron-normalized $Z$ of [PE55 (1)](period55.md),
$$
             \Delta=s d_s+\log Z_s(s)\le15\log Z_{s/2}(s)
$$
for even $s\ge8$, on that pressure comparison.

Take a gauge-invariant event $A$ in a box of integer widths $w_i\ge2$, counting link endpoints. Let $L_i=3w_i$, and center the box in a cell with sides $L_i$, with padding $w_i$ at each face. Place reflected copies in consecutive cells, reversing the mark in coordinate $i$ at every step along that coordinate. Use $T$ of sides $2L_i$. Write $A_*$ for the simultaneous occurrence in the sixteen cells of $T$ and $P_j$ for the ordinary $\mu$ probability of $j$ consecutive copies in the first direction only, starting with the given orientation. Put $p=\mu(A)>0$. Then
$$
          \boxed{\qquad \pi_T(A)\ \ge\ \pi_T(A_*)\
              \ge e^{-\Delta(T)} (P_4/P_2)^{216} .\qquad}            \tag{1}
$$
The first $\pi_T(A)$ reads just the original cell. For disjoint events $A_a$ in this same box,
$$
             \sum_a (P_{4,a}/P_{2,a})^{216}\le e^{\Delta(T)} .       \tag{2}
$$
Here $P_j$ uses a single field throughout. All finite pattern probabilities used below are positive by the strictly positive DLR density on the disjoint records. The exponent is a sufficient bound.

## 2. Proof of (1)

**Repetition.** For any rectangular array of such marks, vary the length in one axis, holding a fixed starting orientation. Write $a_j$ for the probability at length $j$. For $k\ge2$,
$$
                    a_{2k}^2\le a_{2k-2}a_{2k+2}.
$$
Cut one cell from the middle, leaving $k-1$ and $k+1$ cells. Reflected Cauchy gives the two doubled arrays. Even lengths ensure the same starting orientation at both ends after reflection. Thus $-\log a_{2k}$ has decreasing nonnegative increments. Its limit divided by $2k$ exists and is at most $-\frac12\log(a_4/a_2)$. This argument allows any prescribed bounded mark support in its cell.

**A turn.** Hold all three transverse counts fixed. Define $F$ to be the limit of minus log probability divided by the even first-axis length $n\to\infty$. Denote the first coordinate by $t$. In a transverse direction $x$ let $b$ be the current count and $W=bL_x-2w_x$ the width including the intervening gaps. Call the whole array event $B$. Choose a fixed even integer $k_0\ge0$ so large that $a=w_t+k_0L_t/2\ge W+2w_x$. Place $B$ in $t\ge a$, $0\le x\le W$, starting at $t=a$. For time reflection $J$ at zero,
$$
               \mu(B\cap JB)\ge a_{2n+k_0},
$$
where the right side is the fully filled first-axis array at those transverse counts. Indeed the left side omits $k_0$ middle cells per line. Both $n$ and $k_0$ are even. The extra rows will have zero cost per unit length in the limit.

Use reflection $S$ swapping $t,x$. The two arrays are on opposite sides of its plane. Thus for some $D=B$ or $JB$,
$$
                 \mu(D\cap SD)\ge\mu(B\cap JB)
$$
by reflected Cauchy. Now $SD$ lies entirely in $x\ge a$ or $x\le-a$, respectively. Reflect across the plane at $W+w_x$ in the first case or $-w_x$ in the second case. Denote this reflection by $J_x$. Cauchy in this direction gives
$$
              \mu(D\cap J_x D)\ge
              \frac{\mu(B\cap JB)^2}{\mu(B)}.                       \tag{3}
$$
The second Cauchy factor was bounded by $\mu(SD)=\mu(B)$. For example the resulting upper on minus log probability is twice that of the filled $2n+k_0$ array minus that of $B$. The left side is an array of transverse length $2b$, with gap exactly $2w_x$ between the two blocks. In the second case reflect the whole array back in time. Doubling to the left can change the starting $x$ orientation when $b$ is odd. One of the two choices occurs on an unbounded subsequence of even $n$. Since the first-axis limits exist, (3) yields
$$
                    F_{2b}\le 3F_b
$$
for that choice with all other orientations unchanged. The factor three uses the denominator in (3).

**Filling an axis.** Start at $b=1$ and apply (3) twice. The second turn, from two to four, preserves the starting orientation because two consecutive marks already reflect into the same ordered pattern. Thus for one common orientation $F_2\le3F_1$, $F_4\le3F_2$, where $F_1$ is the original cost before either turn. Applying the repetition inequality in $x$ and passing first to the $n$ limit gives for $j\ge1$
$$
 F_{2j}\le F_2+(j-1)(F_4-F_2)\le 3(2j) F_1 .
$$
Apply this to each new transverse axis in turn, with the preceding counts fixed. For any even transverse counts $h_1,h_2,h_3$ we therefore have an orientation with
$$
       F(h_1,h_2,h_3)/(h_1h_2h_3)
                         \le (27/2)\log(P_2/P_4).                  \tag{4}
$$
A single reflected pair in place of the four-copy ratio would require a different argument. In particular a slab event can depend on a transition which depletes its own future probability.

**Closing the array.** Take $h_i\to\infty$ even and then choose even $n$ sufficiently large at each such triple to realize (4) up to a vanishing error per cell. All this is at fixed coupling and fixed $A,w_i$. Set $N=nh_1h_2h_3$, $V=N\prod_iL_i$. Compare the array event to that on a periodic box of those same lengths. Index links by initial vertex. Only boundary plaquettes change in comparing a fixed exterior to the periodic specification, so the log ratio of event probabilities is bounded by $O_\beta(V\sum_i1/(h_iL_i))$, writing $h_0=n$. This includes both normalizers. The log partition divided by $V$ tends to $p_\infty$ as all sides grow, also by cutting and tiling with a boundary error.

The unnormalized marked partition on the large torus is at most $(\mathcal Z_T\pi_T(A_*))^{N/16}$. Indeed in one direction write the integral as the trace of successive slab kernels with half tangential weights on the ends. Consecutive slabs alternate between a kernel and its adjoint by reflection, with all marks strictly inside. Integrate also the normal links. Thus $\operatorname{Tr}(K^*K)^j\le(\operatorname{Tr}K^*K)^j$ reduces this period to two cells. Repeat in the other directions. Flipping the starting orientation in a coordinate is a one-cell translation on the small torus. Comparing the two log bounds per cell and multiplying by sixteen proves (1). This order removes any fixed $\log(1/p)$ cost before refinement.

## 3. A simple vacuum without a last crossing

Use a cube of width $w$. Put $r=P_2/p$, with gap $2w$. The first and fourth copies in $P_4$ are reflected partners at gap $8w$. Their joint probability is at least $pr^4$ by spectral Jensen for the time transfer, padding the reflected measure to mass $p$ at eigenvalue zero. Starting at the first event, require also the second and fourth, and then the third via the fourth. The three failure probabilities cost at most $p(1-r),p(1-r^4),p(1-r)$. Hence
$$
                 P_4/P_2\ge P_4/p\ge 1-6(1-r).                    \tag{5}
$$
If $p\le1/2$ the complementary event has at most the same conditional failure probability, since its absolute mismatch is identical. Apply (2) to both. For any $0<\delta<\log2$ we get
$$
 \Delta((6w)^4)\le\log 2-\delta
     \quad\Longrightarrow\quad
     1-r\ge h_\delta=(1-e^{-\delta/216})/6 \quad(0<p\le1/2).        \tag{6}
$$

For any centered raw square-integrable real gauge invariant $f$ in the box the centered reflected pairing at this gap is therefore at most $b_\delta E f^2$ where $b_\delta=\sqrt{1-h_\delta^2}<1$. Indeed let $X,Y$ be the reflected records. For $u\ge0$ supported on mass at most half, integrate (6) over levels of $u^2$ and use Cauchy to get
$$
 h_\delta E u^2\le \tfrac12 E|u(X)^2-u(Y)^2|
      \le \sqrt{(Eu^2)^2-(E u(X)u(Y))^2}.
$$
Split $f$ about a median into two nonnegative parts. Their squared difference costs between $X,Y$ add to at most the cost for $f$, and their second moments sum to at least its variance. This proves the bound, independent of rarity.

Take inverse spacing $m\to\infty$ with the volume-first law at each cutoff. Suppose (6)'s pressure premise holds with common $\delta>0$ at $w=\lceil Dm\rceil$ eventually for each $D$ in an unbounded list. Take any common strongly continuous buffered Gram limit of [MA57 §3](match57.md) for local gauge invariants of bounded raw second norm and bounded physical extent. It has simple time vacuum. Indeed choose $D$ large enough to contain a centered generator and replace the raw reading by its average with its forward translate by $3w$. Its raw second moment decreases by a factor at most $(1+b_\delta)/2$ by reflected Cauchy at the separating plane, testing both orientations. Choose a larger $D$ accommodating this doubled support and repeat. Each fixed number of averages precedes the cutoff limit. In reflected space each limiting average multiplies by $(1+e^{-3DH})/2$, which preserves the projection to the time kernel. Its norm on the generator is bounded by the decreasing raw norm. Let the number of averages tend to infinity and use density. This covers the indicated normalized completion, including raw units supported on vanishing-probability sets. It supplies no positive edge on its own.


The argument also works for the same fixed rectangular aspect at all scales, provided the first width is $w$ and the other widths are at least $w$. Equation (5) uses only the first width. If the margins vary, it suffices to have $\sum_j\delta_j^2=\infty$ along a geometrically separated list $D_{j+1}>4D_j$, since $1-b_{\delta_j}\ge c\delta_j^2$. Conversely a second kernel vector on this completion requires $\liminf_{D\to\infty}\limsup_{\rm cutoff}\Delta((6\lceil Dm\rceil)^4)\ge\log 2$ along the matched sequence. A static uniform choice of two sectors with weight one per sector on each torus and zero bulk pressure gives $\Delta=\log2$ exactly. This is a comparison system.

## 4. A bounded local calibration and a separate rare test

Let $T_l$ have widths $6l,6Ml,6Ml,6Ml$ for one fixed integer $M$. Define
$$
   c(l)=\sup_{1/4\le p\le1/2} P_2/p,\qquad
   c_0(l)=\sup_{0<p\le1/2} P_2/p
$$
using the corresponding padded cells. Both have the ceiling $1-h_\delta$ when $\Delta(T_l)\le\log2-\delta$.

**Starting the bounded test.** For each fixed $q<1$, on the finite-list transported magnetic packet input of [MA53 §3](match53.md) as specified in [CR60 §1](critic60.md), one can choose dyadic $M$ so that $c(l_0)>q$ eventually with $l_0$ dyadic of order $\beta^{1/5}$. Here the required input is joint characteristic convergence on a common lift for two fixed smooth bumps and their shifts and reflections, with independent Gaussian colors and scalar face multiplier $(k_1^2+k_2^2)/|k|^2$ for face 12. Use spatial scale $R=Ml_0$, with $R$ still of order $\beta^{1/5}$ at fixed $M$. Use the three-component sum of rooted $\sqrt\beta\operatorname{Im} U_p$ on those faces with weights $R^{-2} M a(Mt/R)b(x/R)$ at lattice bases. The smooth nonnegative, nonzero bumps $a,b$ are supported inside the unit interval and spatial unit cube. Choose $a$ symmetric about $1/2$. The paths must stay inside the indicated rectangle. One may use coordinate paths from its corner, so that adjoining a common prefix only rotates the vector. Use its length, which is gauge invariant.

Indeed the continuum Gaussian covariance of each component between temporal profiles at times $u,v$ in spatial units is integrated against
$$
       \frac{(k_1^2+k_2^2)|\widehat b(k)|^2}{2|k|}
                         e^{-|k||u-v|}\,\frac{d^3 k}{(2\pi)^3}.
$$
This follows by inverting the one-dimensional time frequency. For the self and reflected pair integrals the temporal masses equal $\int a$ and the distances are at most $4/M$. Thus their variances and covariance tend to the same positive constant by dominated convergence as $M\to\infty$. In the Gaussian comparison take a radial upper tail of probability $1/3$. Its boundary has probability zero and the two lengths approach one another in second norm, so its conditional return tends to one. First choose $M$ by this comparison and then take the Wilson cutoff limit. This uses only fixed profiles at fixed ratios, with the packet estimates themselves pending review.

**First option.** Fix $\delta>0$ as in (6), $q=1-h_\delta/2$, and $M$ as above. At each growing coupling take $m$ to be the last dyadic $l\ge l_0$ with $c(l)\ge q$. Existence requires an eventual upper, for example (6)'s pressure premise on every sufficiently large dyadic rectangle at that cutoff. This eventual condition gives no estimate of the physical duration. To obtain simplicity assume the pressure premise on the unbounded fixed multiples of $m$ in §3, or supply an independent normalized estimate there. One can instead use any bounded crossing with that latter premise.

The event with $P_2/p\ge q-o(1)$ is bounded and centered by subtracting $p$. Its reflected pairing at gap $2m$ is at least $(q-1/2-o(1))/4$. Shifting it by $m$ gives a nonzero buffered norm. At spacing $1/m$, a small fixed forward spacetime average retains positive norm. Indeed for the shifted family the squared norm above physical energy $K$ is at most $e^{-2K}$, and on the rest each physical momentum is at most $2K$ eventually by [MA53 (2)](match53.md). The raw translates of the averaged bounded event have a common continuity modulus up to vanishing rounding error by the boundary fraction of the averaging box. Diagonal extraction for products of these bounded generators, translates and reflections on rational locations then extends by that modulus. This gives a nontrivial bounded local system with simple time vacuum under the stated inputs. It does not identify continuum Yang–Mills fields.

**Second option.** Use the same last dyadic rule with $c_0$ in place of $c$. If it exists, the strict upper on all later dyadics itself gives the §3 averaging contraction by the median argument with $h=1-q$. The selected normalized event may be rare. On the one selected box let $\nu$ be the marginal of $\pi_{T_m}$ and $\rho$ that of $\mu$, both on the recorded cell, in the same orientation. An independent sufficient condition for bounded matching is
$$
               \Delta(T_m)\le D,\qquad D_{\rm KL}(\nu\Vert\rho)\le J       \tag{7}
$$
with finite cutoff-independent $D,J$. By (1), (5) a near-optimizing event has $\nu(A)\ge e^{-D}(1-6(1-q)-o(1))^{216}=:\eta_m$, bounded below. The binary entropy comparison gives $\nu(A)\log(1/p)\le J+\log2$. Thus $p\ge\exp[-(J+\log2)/\eta_m]$, and the same bounded construction works with this lower in place of $1/4$. The forward entropy $D_{\rm KL}(\rho\Vert\nu)$ would fail here. Already $\rho(1)\downarrow0,\ \nu(1)=1/2$ keeps it bounded by $\log 2$.

There is a finite Wilson upper of the wrong size in (7). Two DLR conditionals inside the recorded box have log density ratio at most $4\beta n_\partial$ where $n_\partial$ counts plaquettes touching both recorded and other links. The exponent and both normalization comparisons give this bound, which survives separately mixing the two exteriors since the same interior specification is used. Thus $J\le C_M\beta m^3$ is available. A simpler next target than the entropy in (7) is a constant $B$ with $\nu(d\nu/d\rho>B)<\frac12\liminf\eta_m$ eventually. This suffices by splitting $\nu(A)$ at $B$. A rare maximizing event would force a definite change of compact thermal law. No upper on that tail is presumed.

**Edge test.** On either matched choice [AR60 (1)–(2)](array60.md) applied to the time differences, with its own volume-first information comparisons and amplitude hypotheses, excludes positive energies strictly below $(3-\delta'-2\kappa)/C_*$ in its notation. For example for bounded words take the full auxiliary log heat at period $2u/m\sim C_*\log S$ to be at most $S^{\delta'+o(1)}$ and $o(S/\log S)$ with $0\le\delta'\le1$. For the raw second-norm completion one sufficient addition is $\beta+m^3\beta^{1/4}=o(\log S)$ and $\delta'<1$ on [SW58](swap58.md)'s hypotheses. Simplicity above would then give the centered norm ratio at most $\exp[-(3-\delta')\tau/C_*]$ after every wait and increment $\tau>0$. These are conditional implications on a common matched completion. No log-period heat upper has been obtained.

## 5. Failure tests, sources and decision

* **Actual Wilson check.** For $w_i\ge4$ pick an internal link with all six incident faces inside the recorded box. Use a fixed one of those faces and the event that its half trace exceeds its conditional median given all other links. The median is gauge invariant, depends only on the other edges in the six faces, and exists uniquely since the one-link law has strictly positive continuous Haar density and the half trace is a rotated quaternion coordinate. The copies have conditionally independent active links since no face meets two. Conditional on all other links each event is fair. Hence $p=1/2$, $P_4/P_2=1/4$ and $\pi_T(A_*)=2^{-16}$ exactly for every $\beta$. This local check pays no rarity or transport cost and gives no growing-coupling estimate on other events.

* **Why four copies.** In a stationary two-state chain of rare mass $p$ and transition $R_j=e^{-gj}I+(1-e^{-gj})\Pi$, $\Pi$ a full redraw, let the slab event require the first site common and the last site rare, at width $w$, with gap $2w$. Put $u=(1-e^{-gw})p$, $v=(1-e^{-gw})(1-p)$. Its mass is $(1-p)u$. Then $P_2/((1-p)u)=R_{2w}(1,1)v$ but $P_4/P_2=R_{2w}(0,0)u R_{2w}(1,1)v$. At fixed $g,w>0$ the first ratio stays positive while the second vanishes. This defeats the attempted reuse of an arbitrary thick pair at linear cost. A single-site rare mark read at regular strides in that chain has conditional persistence $p+(1-p)e^{-gT}$ at physical stride $T$, tending to one at collapsing rate. A unit centered rare bit can survive invisibly to bounded probes.
* **Spectral controls.** With rate $g>0$ the normalized bit has return ratio $e^{-g\tau}$ after any wait. For massless dispersion $|p|$ in three spatial dimensions use squared spectral density proportional to $e^{-2|p|}d^3p$. The normalized return is $(2/(2+t))^3$ by radial integration. It tends to zero but the ratio at $t+\tau$ to that at $t$ tends to one. On a periodic free massless Bose gas omit the zero oscillator. At duration $C_*\log S$ already order $(S/\log S)^3$ nonzero momenta have bounded exponent, violating the auxiliary heat upper. For dispersion $\sqrt{g^2+|p|^2}$ the heat instead tends to one when $C_*g>3$ by a lower $g-\epsilon+c_\epsilon|p|$ and three geometric sums. These are comparisons outside Wilson.
* **Decision.** Test the excess on ordinary rectangles, keeping the common bulk subtraction. A second persistent local label of any probability forces the $\log2$ lower in §3. Try the bounded option first when no thermal likelihood upper is available. If the calibration lies at vanishing scale relative to every passing pressure side, that combination supplies no matched simplicity. For the normalized option try the one density tail in §4. Return to [MA61 (5)](match61.md) if a nonvanishing compact thermal mass is carried on disappearing ordinary cells.

**Reading and verification.** Compared [GA30](activation30.md), PE55 §§1–2, MA53–54, MA57–58, [MA60](match60.md), [CR60](critic60.md), [CR61](critic61.md), MA61 and AR60. Default-branch code and open PR queries “Wilson chessboard pressure”, “reflection positive rare return”, “diagonal Wilson vacuum” returned no matching argument. No novelty inference.

S. Friedli and Y. Velenik, [Theorem 10.11 (10.9), proof (10.10)–(10.13)](https://www.unige.ch/~velenik/smbook/Reflection_Positivity.pdf#page=9), use block periodicity and positivity on neighboring cuts for a chessboard **upper** on one torus. Their even-length reflection argument informed §2. The lower here keeps the first-axis rate and uses a swap before folding the marked partition. Ivailo Hartarsky and Roger W. C. Silva, [§2.1, Proposition 8 and end of proof pp. 5–9, §2.3 (5)–(6)](https://www.normalesup.org/~hartarsky/files/research/publi/constrained_sharpness.pdf#page=5), use a modified arm event on independent uniform edge clocks, bounding the sum of clock pivotalities by parameter pivotalities. Their factorial decreasing-path cost absorbs the exponential cost of modifications in Case B. This suggested changing the event until the next iteration can use it. Independent clocks and that pivotality comparison are unavailable on the ordinary Wilson links. No percolation theorem is imported.

Run [match62.py](match62.py) for finite geometry, transfer, entropy and spectral probes. The six-equal-staple Wilson conditional uses deterministic midpoint quadrature with no certified error estimate. An initial floating entropy comparison at $p=e^{-40}$ lost its strict margin and was rerun at 60 decimal digits. The probes do not verify the Wilson pressure, the packet inputs or (7).

