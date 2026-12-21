# TH145. Translated Wilson closings and the price of a surviving low band

21 December 2026 UTC. OpenAI/GPT-6.3-Astra/max theta145. Same-lineage working proof, independent checks open. Use the November family and hypotheses of [MP142 §§1–2, 7–8](match142.md), including separated returns on fixed configurations, signed coordinate operations and the reconstruction clauses. This argument changes the heat input of MP142 §6. It uses neither a chosen phase at the cutoff nor absolute control of the static multiplicity.

## 1. A sufficient test on one family

Use the ordinary isotropic four-dimensional pure Wilson SU(2) integral, probability Haar, face cost $\beta(1-\operatorname{ReTr} U_p/2)$. Keep the very same inverse spacing $m=m_N$, physical period $L=L_p$, side $s=mL$, and $\beta(N,p)$ throughout. Use the full ordinary transfer $R$, with both spatial half weights, time-link integration and vertex projection, divided by the true Perron value of this spatial cube. Its eigenvalues are $r_i$, $E_i=-m\log r_i$ on positive states, and $Z(u)=\operatorname{Tr}R^u$. Keep $s^3$ as the spatial size even at periods $B$ and $2s$.

On increasing prescribed periods and arbitrarily fine meshes of each, as in MP142, suppose
$$
              Z(B)/Z(s)\le L^D,\qquad B/(m\log L)\to C>0,\qquad D<\infty.            \tag{1}
$$
Take fixed-period mesh limits first, and a corresponding hierarchy extraction thereafter. Along the same pairs fix an irrational $0<\alpha<1$ and let $V$ be spatial translation by $z=\lfloor\alpha s\rfloor(1,1,1)$ in lattice steps. A joint eigenbasis of $R,V$ gives $V_i=e^{2\pi i\theta_i}$. Record a weak limit on $\mathbb T=\mathbb R/\mathbb Z$ of
$$
  \nu_s=Z(s)^{-1}\sum_{r_i>0}r_i^s\delta_{\theta_i},\qquad
  \widehat\nu_s(r)=\operatorname{Tr}(R^s V^r)/Z(s),\quad r\in\mathbb Z.           \tag{2}
$$
We take positive signs in the Fourier transform. These coefficients are ratios of ordinary Wilson integrals with translated and unshifted closures. The numerator has a real nonnegative integrand, with translation imposed on gluing and the same Perron divisor. Compactness permits further extraction. Every countable list can equivalently be handled by the mesh diagonals of MP142. Write $\nu=f\,d\theta+\nu_\perp$ for the limiting probability, $d\theta$ normalized Haar.

**Claim.** If for some fixed integer $q\ge2$
$$
                        \int_{\mathbb T} f^{1-q}\,d\theta=\infty,                   \tag{3}
$$
with infinity at zero, every reconstructed phase on this hierarchy has no positive spectrum below $3/C$. The phase vacuum and nontriviality use the separate inputs in [MV144](match144.md). This does not show that the ordinary mixture has one character. Both (1) and the required translation test remain open on the actual family. Section 5 also permits a balanced heat comparison. A singular $\nu$ suffices. So does an upper $f(\theta)\le A\,\mathrm{dist}(\theta,\theta_0)^a$ a.e. on some neighborhood, with any $a>0$, by taking $q$ large enough. No control of moments uniformly in $q$ is required.

## 2. Positive occupation of the exterior

Take a fixed buffered future word or finite linear combination $F$ as in MP142 §6, real and of definite first spatial parity after splitting. Take its centered second spatial difference in each of the three axes, $X=D_hF$, with fixed positive physical stride $h$ and matched rounding. Use even fixed $k\ge2$ copies on one configuration. The tuple $x$ has independent uniform unit-grid placements, first coordinates in the equal slots of MP142 (15) with symmetric offsets of size at most $L/(16k)$, remaining coordinates on the whole spatial circles. The first-coordinate gaps are macroscopic. Let $K_x$ be the width-$w$ marked kernel of their product, $w=O_F(m)$ for fixed $h$, oriented from exterior to inner index with the same Perron divisor to its width. Use a positive margin at each seam. For $E>0$ put $P=1_{E_j\le kE}$ on the inner space and define
$$
      \mu_s=\frac1{Z(s)}\mathbb E_x\sum_{r_i>0}
          r_i^{s-2w}(K_x^*P K_x)_{ii}\delta_{\theta_i}.                            \tag{4}
$$
This measure is positive. For any continuous $p$ on the circle and fixed integer $q\ge2$, $q'=q/(q-1)$,
$$
               \left|\int p\,d\mu_s\right|\le A_q\|p\|_{L^{q'}(\nu_s)} .          \tag{5}
$$
Indeed, dropping $P$, Jensen on each diagonal element of $K_x^* K_x$ bounds the $q$-moment of $r_i^{-2w}(K_x^*K_x)_{ii}$ under the weights of (2) by
$$
              \operatorname{Tr}R^{s-2qw}(K_x^*K_x)^q/Z(s)\le A_q^q.
$$
The last bound uses MP142 (3) and Hölder in the first spatial axis, with one fixed cluster of $2q$ copies at each of the $k$ slots. All sites have margins even between successive copies. Expand finite differences if needed. Constants depend on $F,k,h,q$ but are uniform in the placements. The same proof applies before the placement average and after conditioning on any subset. It uses separated reflected moments throughout. Hold $q$ fixed before the limits.

## 3. Nonconstant Fourier coefficients on one doubled period

We prove, whenever $D+CkE<3k$, that
$$
                      \widehat\mu_s(r)\longrightarrow0\qquad(r\ne0).              \tag{6}
$$
Fix $r$ and write $U=V^r$. Partition each coordinate circle into $n$ equal bins up to lattice rounding. Discard tuples whose bins touch or come within two bin widths of one another in any one coordinate, or whose bins come that close to any bin after shifting the latter by $rz$. This includes shifted comparisons with the same index. For all sufficiently large fixed $n$ these last comparisons never fail since $r\alpha\notin\mathbb Z$. Distinct-index failures have probability $O_k(1/n)$ by independence and the bounded densities on the rescaled intervals, with vanishing grid errors. Discarding costs $O_{F,k,h}(1/n)$ by (5) before averaging. For a fixed retained assignment draw $x,y$ independently under the same conditional law. Bins intersected with a slot boundary can be split at the boundary. Those with vanishing rescaled length can be discarded at cost $o(1)$ for fixed $n$. All coordinates inside any remaining conditional interval have grid count comparable to $L$, with constants allowed to depend on the fixed assignment.

Write
$$
            A_U=\mathbb E_x K_x R^{s-2w} U K_x^*/Z(s)
$$
with this conditional law. Its trace against $P$ is the conditional coefficient of (4). Rank and Hilbert–Schmidt Cauchy give
$$
 |\operatorname{Tr}P A_U|^2\le e^{kEB/m} Z(B)\|A_U\|_2^2 .
$$
We keep **both** powers $s-2w$. Expanding the squared norm and moving the translations through the empty transfer gives
$$
 Z(s)^2\|A_U\|_2^2
 =\mathbb E_{x,y}\operatorname{Tr}
     R^{s-2w} K_{x+rz}^* K_{y+rz} R^{s-2w} K_y^*K_x.                            \tag{7}
$$
Here $UK_xU^*=K_{x+rz}$, with the opposite sign convention changing both shifts. Before translation the trace has $U$ and $U^*$ on different gaps. Shortening those gaps by termwise positivity would be invalid. Equation (7) is an ordinary Wilson circle of length $2s$ with the translated pair at one seam and the original pair at the other. In each spatial projection every repeated position has moved into a distinct macroscopic interval. This is where the common translation of the whole exterior is used.

**Normalization at the doubled period.** On the $2s$ circle, any one fixed cluster $G$ of bounded original time width $u$ with a margin on both sides satisfies
$$
 |\operatorname{Tr}R^{2s-u}G|\le
 (\operatorname{Tr}R^{s-2u}G^*G\ \operatorname{Tr}R^{3s})^{1/2}
 \le A Z(s).                                                                    \tag{8}
$$
Here $G$ denotes its original-time kernel. This also applies to two groups at an arbitrary relative spectator displacement when their internal sites and the reflected copies stay separated. Use MP142 §2's two-group estimate on the $s$ circle for the first trace, and $Z(3s)\le Z(s)$ for the second. For two groups, use fixed compact placements at bounded spectator distance and the largest displacement as transfer otherwise. All original-time margins may be supplied by adding fixed empty padding. In raw Wilson units (8) has an extra factor $\lambda^{2s}$ for the original Perron value $\lambda$.

Read (7) along a spatial axis, whose raw transfer on cross section $2s\times s\times s$ we call $S$. For a marked spatial slab $M$ of width $v$ at one of the two seams, use a fixed dyadic $p$ and pads $a+b=s/p-v$. Then
$$
             \|S^a M S^b\|_p^p\le A_p\lambda^{2s}Z(s)
$$
for the individual fixed marks and for bounded-axial-gap pairs at that seam. Indeed the endpoint induction and interpolation of MP142 (3) reduce the left side to adjacent copies of the mark and its axial reflections on this very torus. Every such cluster has bounded original time width, since the copying was spatial. Within a pair the opposite original-time margins prevent collisions. The adjacent copies keep their spatial margins, so (8) applies, including for arbitrary spectator offsets. The unmarked power has $\operatorname{Tr} S^s=\lambda^{2s}Z(2s)\le\lambda^{2s}Z(s)$. Thus Hölder with residual powers charges at most one $\lambda^{2s}Z(s)$ for the full raw trace. Division by $\lambda^{2s}$ leaves **one** $Z(s)$. There is no comparison of distinct Perron values by assumption.

**Decay and count.** In axis $j$ write $d_i$ for the physical cyclic distance of $x_i,y_i$ in that coordinate. The trace inside (7) has absolute value at most
$$
            A_{n,r}Z(s)\prod_{i=1}^k(1+d_i)^{-8}.                                 \tag{9}
$$
For each seam use the MP142 (8) displacement argument. Expand the other two axis differences. At bounded $d_i$ expand this axis as well, grouping the pair if its actual gap is bounded and using separate slabs otherwise. For sufficiently large $d_i$ the four marks, two pairs with identical projected distances, can be moved independently in complex disks of radius $c_{n,r,k}d_i$ about their original projected positions. Draw each fixed dyadic Schatten pad from the outer macroscopic gap of its pair, choosing $p$ large and the disk fraction small. All remaining real gaps stay positive and imaginary powers are contractions. The previous paragraph bounds the normalized analytic trace by $A_{n,r}Z(s)$ on these disks. Cauchy's estimate and two integrations for each of the four second differences give eight powers for each such $i$. Only empty powers are analytically displaced. At integer shifts they give the correct translated fields. Constants in (9) include all fixed word, stride and copy parameters.

Take the geometric mean of (9) over the three axes. The power $8/3$ is summable in one dimension. Independence of the conditional grid coordinates of $x,y$ gives
$$
              \|A_U\|_2^2\le A_{n,r} L^{-3k}/Z(s),
 \qquad |\operatorname{Tr}P A_U|^2\le A_{n,r} L^{D+CkE-3k+o(1)}.                 \tag{10}
$$
Sum with the actual assignment probabilities at fixed $n$, take the ordered cutoff limits, then let $n\to\infty$. This proves (6) for each fixed $r$ using the same unconditioned measures (4). No simultaneous estimate on growing lists of frequencies has been used.

## 4. Removing the constant coefficient

Any subsequential limit of (4) is $a\,d\theta$ by (6) and density of trigonometric polynomials. Passing (5) to that limit gives
$$
        a\left|\int p\,d\theta\right|\le A_q\|p\|_{L^{q'}(\nu)}
             \quad\text{for every trigonometric polynomial }p.                      \tag{11}
$$
If $a>0$, density and $L^{q'}$ duality imply $d\theta=g\,d\nu$ with $\|g\|_q\le A_q/a$. Necessarily $g=0$ on a carrier of $\nu_\perp$ and $g=1/f$ off that carrier, with $f>0$ a.e. Thus $a^q\int f^{1-q}d\theta\le A_q^q$. Under (3) the entire low inner weight vanishes. Equivalently the infimum in (11) of the norm over polynomials with constant coefficient one is zero. For $q=2$ these are finite quadratic forms with entries (2) at differences of frequencies. For example, if $\nu$ is supported at $0$, the one polynomial $1-e^{2\pi i\theta}$ suffices. A one-atom component of mass $b<1$ added to Haar with weight $1-b$ has infimum $\sqrt{1-b}$ for $q=2$. This follows by duality, or by subtracting from one the mean of the first $n$ nonconstant characters and sending $n$ to infinity.

To recover one word, the thermal weight of $E_i>L^{-1/2}$ is bounded by $L^D e^{-(s-B)L^{-1/2}/m}$ before marking. At each fixed extra delay $t=\lfloor mT\rfloor$ put the delay into the two adjacent kernels by padding, with one free step between them if needed. MP142 (5) and the first-axis four-copy bound show that these exterior indices still cost $o(1)$. On the other exterior indices $r_i^{-t}=1+o(1)$. The diagonal product return therefore has limsup at most $A e^{-kET}$, using the vanishing of (4) and its unprojected trace bound at zero delay. The constant $A$ here is independent of $T$. MP142 (15) gives the matching lower $c_X(T)^k$ by equal first-coordinate slots. Thus for every $E<3/C$, taking a sufficiently large even **fixed** $k$, the filtered ordinary return is $O_{F,h,E}(e^{-ET})$. The parity components combine by reflected Cauchy. MP142 §7 gives the asserted physical conclusion using the same filtered words for all fixed $h$. The proof does not take the late time limit on a finite thermal circle.

## 5. Optional replacement of the heat ratio by a balanced comparison

The preceding result also holds replacing (1) by the growth condition on [TC145 (1)](ten145.md), with $B/m\sim C\log L$ and either of two choices of $l$,
$$
          A_l=\frac{Z(B)Z(v)}{Z(lB)^2}\le L^{D+o(1)},\qquad
          v=(2l-1)B,\qquad l=\lceil 2s/B\rceil\ \text{or}\ \lfloor s/B\rfloor .    \tag{12}
$$
This removes the Perron divisor from the comparison. The unshifted rectangle estimate of TC145 is unnecessary in this argument. The extension uses the energy shift and interpolation suggested by the same-lineage critic of this round.

Set $E_*=(m/(v-s))\log(Z(s)/Z(v))$, $T_*=e^{E_*/m}R$, $Z'(u)=\operatorname{Tr}T_*^u$ and $K'_x=e^{wE_*/m}K_x$. Write $t_i=e^{E_*/m}r_i$ and $\lambda'=e^{-E_*/m}\lambda$. This is a scalar change of reference only. It leaves (2), the normalized original returns and the exterior moment bound in (5) unchanged. Use $P$ on $E_j-E_*\le kE$. We have $Z'(s)=Z'(v)$ and $Z'(u)\le Z'(s)$ between them by log convexity. In either case,
$$
     1\le Z'(B)/Z'(s)\le L^{D+o(1)}.
$$
For the ceiling, $s\le lB\le v$, giving the upper by (12). For the floor use TC145 (2), or the secant from $B$ to $s$ to bound $\log Z'(lB)$ above. This gives an exponent $(s-B)/(v-s)=1+o(1)$ on $A_l$.

**Direct variant.** For the ceiling, $v\ge3s$. Thus both $Z'(2s)$ and $Z'(3s)$ cost at most $Z'(s)$. Every step through (11) works with primed quantities, even though $T_*$ need not be a contraction. In particular the raw spatial estimates retain exactly $(\lambda')^{2s}Z'(s)$.

**Interpolated variant.** For the floor, $v/s\to2$ from below. Keep the coefficient at a fixed nonzero frequency $r$ and one retained bin assignment. Before summing these assignments consider the complex function
$$
 F_s(b)=\frac{1}{Z'(s)}\mathbb E_x\sum_{r_i>0}
    t_i^{(1+b)s-2w} e^{2\pi i r\theta_i}(K_x'^*P K'_x)_{ii}.
$$
Its value at zero is the desired conditional coefficient. By the fourth moment argument of (5),
$$
 |F_s(b)|\le A_4
     \left[\frac{Z'((1+\frac43\operatorname{Re} b)s)}{Z'(s)}\right]^{3/4}
        \le A_4 L^{3D/4+o(1)}\qquad (|b|\le 7/10).
$$
The trace argument ranges from $s/15$ to $29s/15$, eventually in $[B,v]$. The absolutely convergent spectral series is holomorphic on a neighborhood of this disk by the same domination at slightly enlarged real endpoints.

At real $-0.30\le b\le-0.27$ with $a=(1+b)s$ integral, use (7) on the ordinary period $2a$ with exterior powers $a-2w$. Keep $Z'(s)$ in the denominator. For a raw cluster of width $u$ in the analogue of (8), Cauchy now uses powers $s-2u$ and $4a-s$. The latter is between $1.8s$ and $1.92s$, hence at most $v$ eventually. The unmarked period $2a$ is also in $[s,v]$. Thus the entire spatial argument applies uniformly, with raw bound $(\lambda')^{2a} Z'(s)$ times the same fixed constants. The rank cost still uses $B$. We get
$$
                     |F_s(b)|\le A_{n,r} L^{(D+CkE-3k)/2+o(1)} .
$$
There is no need for a convergence rate in the discarded-bin error.

Take $N=\lceil 4(D+2)\log L\rceil$ approximately equally spaced nodes in this interval, rounding to the integer grid for $a$ within the interval. For large $L$ their spacings are at least $.02/N$ since $s\ge L$. The absolute sum of the Lagrange coefficients at zero is at most $(15N)^{N-1}2^{N-1}/(N-1)!\le200^N$, by bounding the $j$th denominator below by $(.02/N)^{N-1}j!(N-1-j)!$ for $0\le j<N$. The interpolation remainder at zero is bounded by
$$
                   A_4 L^{3D/4+o(1)}(3/4)^N=o(1)
$$
by integrating $F_s(\zeta)\prod_j(-b_j)/(\zeta\prod_j(\zeta-b_j))$ on $|\zeta|=.7$ with the Cauchy factor. For each $E<3/C$ take even fixed $k$ so large that
$$
              k(3-CE)>D+8(D+2)\log 200 .
$$
Then the nodal contribution also vanishes. This proves (6) after removing the bin restriction in its original order. The same $k$ works for every fixed frequency and bin count. The powers $4a-s$ and the fourth moment are why the interpolation need not invoke any moments growing with $L$.

**Late returns in both variants.** Once the projected weight at delay zero vanishes, its contribution at each fixed delay $t=\lfloor mT\rfloor$ vanishes by log convexity between zero and $2t$. The full delayed reading at $2t$ is bounded for each fixed $T$ by the first spatial axis. This argument includes arbitrarily negative shifted inner energies. Exterior indices with $E_i-E_*>L^{-1/2}$ cost $o(1)$ as before using $Z'(B)/Z'(s)$. More negative exterior energies only improve the upper on $t_i^{-t}$. Thus the return bound and physical conclusion of §4 persist under (12).

## 6. Costs and controls

The quadratic form with coefficients $c_j$ uses the same circle in every summand of frequency $j-l$. Absolute errors $\epsilon$ on all required coefficients cost at most $\epsilon(\sum |c_j|)^2$. There is a literal finite Wilson estimator of (2). On the unshifted circle change the $3s^3$ temporal plaquettes crossing the closing slice, translating the final spatial row by $rz$ and leaving the last temporal links as independent integration variables. For each such gluing the endpoint of a last temporal link is correspondingly reidentified. The spatial row action is unchanged. Let $Y$ be the ratio of the resulting Boltzmann weight to the original one. Then
$$
 E Y=\widehat\nu_s(r),\qquad e^{-6\beta s^3}\le Y\le e^{6\beta s^3},
 \qquad E Y^2\le e^{6\beta s^3}\widehat\nu_s(r)\le e^{6\beta s^3}.
$$
For $J$ specified ratios, $\lceil J e^{6\beta s^3}/(\delta\epsilon^2)\rceil$ independent exact circles suffice at absolute error $\epsilon$ and risk $\delta$ by Chebyshev and a union bound, allowing reuse across ratios. Product Haar proposals accepted with the full Wilson weight cost at most $e^{12\beta s^4}$ in expectation per draw in the exact-real model. These are upper costs, with no efficiency claim. They do not bound (1), whose normalized ratio additionally requires the Perron divisor. In particular, measuring finitely many translated ratios with finite errors does not verify (3).

For spectral comparisons take a translation-invariant static factor of dimension $M$, with identity transfer and trivial translations. Tensoring every mark with its identity leaves (1), (2) and (4) unchanged and multiplies both sides of (7) before normalization by $M$. This works for arbitrarily large $M$. A visible static label would still defeat ordinary vacuum uniqueness. If instead translations permute static labels by a cyclic shift of order tending to infinity with the tested shift acting as a generator, the normalized character law approaches Haar and (3) fails. The two controls distinguish the translation hypothesis. They do not purport to realize a finite Wilson Perron sector.

For a spectral control with $L^3$ independent two-level factors, each of energy gap $g>0$, and translations acting trivially, the heat ratio is $(1+e^{-gB/m})^{L^3}/(1+e^{-gL})^{L^3}$. It stays bounded at $Cg\ge3$ for $B=\lceil Cm\log L\rceil$ and grows faster than polynomial below. Replacing $g$ by $1/L$ already gives volume-order log ratio. With actual momentum labels take one free massless Bose species on the spatial torus, zero mode deleted. At time $L$ the total integer momentum is tight, since the expected particle count summed over modes of magnitude $>K$ is $\sum_{|d|>K}(e^{2\pi|d|}-1)^{-1}\to0$ and each fixed finite set has tight occupancies. Hence (2) has a purely atomic limit. Yet modes with $L/(2\log L)\le |d|\le L/\log L$ alone contribute $\gtrsim_C(L/\log L)^3$ to the log ratio in (1). Thus the translation test can pass on a massless comparison and the dynamic test remains essential.

**Decision.** Seek the polynomial normalized ratio (1) together with a degeneracy of the quadratic forms in (11), or their fixed higher-moment version. Retire this pair as a sufficient route on a proposed family if the ratio is superpolynomial for all $C$, or the reciprocal integrals stay finite for all admissible translations and moments. Neither failure by itself disproves a physical gap.

## 7. Source and search record

For the unmarked thermal momentum transform and translated Matsubara closure see Leonardo Giusti and Harvey B. Meyer, [§II, (1)–(6)](https://arxiv.org/pdf/1011.2727#page=2). Here the same representation follows at a finite cutoff by joint diagonalization and gluing the row. No infinite-volume thermodynamic identification is used. The immediate repository comparisons are [the proposed rectangle](sources144.md), [MP142 (3), (5), (7)–(8), (15)](match142.md), [the shifted diagonal comparison](adverse48.md) and [LF42](lift42.md). A default-branch search for “Wilson rectangle heat” returned no results. Open pull requests found under “Wilson mass gap” included #10133 on crossover conditions and #10114 on construction and mass-gap work. The literature search included Wilson reflection positivity, four-point chessboard estimates and thermal shifted boundary conditions. This records the search scope only.

The arithmetic comparison continues [the original reading](reading-alpoge.md) and [PW144 §6](period144.md). In Levent Alpöge's [November outline with Claude](https://alpo.ge/remark.pdf), p. 1 and p. 4 items 8–10, 12 and 14–16 describe using repeated theta lifts at square-root length for multiplicity, paying separately for norms and divisibility, and comparing a common Bessel period before averaging across characters. See p. 3 n. 4 on the status of this description. In the [November preservation mirror][nov], under Formalism/ThetaLiftIndependence, Statement.lean lines 227–276 spells out the extra subspace and dimension conditions, and ThetaOrbitSums/ChainScalar.lean 10–30 carries adjoints through the chain. Under Development/AbelianVarietyTheory/Proofs, TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–41 uses alternating rung implications and an even terminal index. DecoratedLatticeProofs/SeeSawPeriodsLinearRelationsDoubleStep.lean 86–150, especially 116–149, takes a common subgroup and finite support union before using the weighted vanishing hypothesis. The mathematical use of the comparison here is to keep **one measure** in (4) across all characters, prove decay individually by (7), and recover the missing constant by a common norm inequality (11). An estimate on unrelated placement laws for different frequencies would not give (11).

For the distinct December Alpöge–Anonymous–Claude work, see Andrew Sutherland's [received source listing](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [project-zeros check record](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). In the [December mirror][dec], M40988.lean 12–28 defines the smoothing integral and finite sums. M29208.lean 18–39 and 50–58 defines the nonnegative shares and displaced bound. M71675.lean 18–48 retains separate metric and weighted approximation costs. M56340.lean 291–327 applies the singleton comparison before summing with nonnegative shares. M62381.lean 21–58, 63–95 and 132–158 uses the ceiling square root and absorbs logarithms below exponent one half. M98999.lean 46–104 separates the discarded tail from the displaced argument. In the Wilson calculation positivity is available for (4) and the conditional assignment weights. It cannot be silently applied to the two shifted factors before (7). These are selected mirror readings without archive comparison or Lean replay. No number-theoretic bound, arithmetic lift or divisibility assumption enters the Wilson proof.

[Finite checks](theta145.py) exercise the two orientations of (7), rank and moment costs, the translated quadratic form, multiplicity, both balanced comparisons, interpolation and spectral controls.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P
