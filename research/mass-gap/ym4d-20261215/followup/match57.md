# MA57. A local correlation scale, the vacuum and the logarithmic heat test

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-match57. [Input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/a264be0d282e9cae41c28e85eb6b357be7b3cdda) · [previous handoff](sources56.md). Exploratory argument conditional on the named prior estimates. No framework or empirical premise, independent verification or formal standing.

Use pure isotropic four-dimensional Wilson SU(2), exponent $\beta$ times plaquette half trace, probability Haar. Take the volume-first law $\mu$ of [MA54 §§1–4](match54.md) at each coupling tending to infinity. I use translation invariance, Wilson DLR, axial and swap symmetries and positivity, including positive axial transfers and [MA53 (2)](match53.md) in all ordered axis pairs. The time contraction $R$ is normalized by $R[1]=[1]$ on the reflected completion of local future gauge invariants. The following scale is selected by the law, without any running prescription.

**Result.** Given the initial signal of §1, if the local correlations defined below eventually drop below a fixed level at each cutoff, their last crossing gives a nonzero buffered vector and a simple vacuum on the full raw-$L^2$-bounded local Gram completion. Its low-energy weight bound has a power strictly above three. A single [FI56 (1)](fixed56.md) estimate per cutoff implies the eventual drop on the inputs of [HD54](hard54.md) and [PB55 §5](pinned55.md), even with no bound on its duration in the selected units. A bound on that duration additionally implies a positive edge. Another sufficient estimate is [GA30.5](activation30.md) on independent auxiliary sizes with the growth condition of §4. The Gaussian control in §5 meets the crossing and still has zero edge. No large-$\beta$ heat or time-scale comparison is proved. A nonzero Gram limit can also require a diverging raw amplitude.

## 1. A last crossing without a preselected channel

Fix an integer $A\ge128$ and $0<q\le 1/64$. For each integer $t\ge1$ take
$$
 b(t)=\sup_F\langle [F],R^t[F]\rangle ,
 \qquad EF=0,\quad E|F|^2\le1.
$$
Take real local gauge invariants inside a future box of coordinate widths at most $At$, starting at time zero and counting all link endpoints. Tangential translations are immaterial. Each orientation gives the same value. This is also the maximal correlation between that box and its time reflection across an empty gap $t$, taking the box at full width. Indeed apply Cauchy to the positive form with $R^t$. For two boxes on opposite sides of such a gap, the very same upper holds whenever each fits the width bound, even at different tangential positions. The argument uses the individual reflected norms, without combining the boxes. No higher moment or cutoff-independent amplitude bound enters.

Use these two hypotheses.

1. $b(r_\beta)\ge q$ for some $r_\beta\to\infty$. For example take the positive comparison $q_{r_\beta}\to q_*>0$ of [MA53 §3](match53.md) on dyadic $r_\beta$ of order $\beta^{1/5}$, or the larger $\beta^{2/3-o(1)}$ diagonal on the additional inputs of [MA56 §5](match56.md). The mark $D_r$ of [MC35 (9)](matching35.md) is centered, has raw norm at most two and at least $2r$ of time buffer. Move it back $2r$, divide by two and use $R^r\ge R^{4r}$ to get the premise with $q<q_*/4$ and $A$ large enough.
2. At each such cutoff $b(t)<q$ for all sufficiently large $t$. This is a dynamical hypothesis. The full $k=2$ seed test of FI56 on side $4M$ gives $b(t)\le\exp(-dt)$ with $d=(\log44-3.775)/(2M)$ by the cited enlargement and volume comparison. Pass PB55's bound on bounded readings to raw $L^2$ at fixed cutoff by truncation. No relation of $M$ to $r_\beta$ is used.

Set $m=\max\{t:b(t)\ge q\}$. Then $m\ge r_\beta$, and $q\le b(m)\le q+1/(m+1)$ by nesting and $x^m(1-x)\le1/(m+1)$ on $[0,1]$. Use spacing $1/m$. A seed as above yields $m\le\log(1/q)/d$. This is the **opposite** direction to the additional $M\le Dm$ needed for the seed rate to survive in these units.

## 2. Four directions and a power greater than three

For centered $F$ of raw norm at most one supported in a future box of integer widths at most an integer $w$, write $\nu_F$ for the spectral measure of $[F]$ in lattice energy $e=-\log R$, with a possible point at infinity. Set
$$
 r=\max(w, A(m+1)),\quad B=2+4/A,\quad
 \eta=(1+q)/2,\qquad \alpha=4\log(1/\eta)/\log B>3 .
$$
Then with constants depending only on $q,A$,
$$
 \nu_F([0,h])\le C(rh)^\alpha,\qquad
 \langle [F],R^t[F]\rangle\le C(1+t/r)^{-\alpha}.                  \tag{1}
$$
For the first inequality take finite $h\ge0$. For the second take integer $t\ge0$.

Start at $r_0=r$ and put $l_i=\lceil 3r_i/A\rceil$, $d_i=r_i+l_i$, $r_{i+1}=2r_i+l_i\le B r_i$. In each of the four axes in turn replace the current reading by its average with its forward translate by $d_i$. Along the axis currently used the width is still $\le r_i$. The new pair is separated by at least $l_i>m$. All other widths are at most $r_{i+1}\le A l_i$, including the axes already treated. Thus §1 gives a factor at most $\eta$ in **squared raw norm** at each replacement. After $j$ rounds the bound is $\eta^{4j}$. All operations keep the reading centered and on the future side.

In time-reflected space the same operations multiply by $(1+\exp(-d_i e))/2$ and by $(1+\exp(i d_i p_a))/2$ for the three principal spatial momenta. On $e\le h\le 1/4$, MA53 (2) gives $|p_a|\le 2e$. The absolute difference of the product from one is at most $4h\sum_{i<j} d_i\le4h r_j$ by telescoping contractions. Choose the largest $j$ with $r_j\le1/(8h)$ when $0<h\le 1/(8r)$. Raw contraction of the reflection quotient gives $\nu_F([0,h])\le4\eta^{4j}$. Since $B^{j+1}r>1/(8h)$, this proves the first bound, including $h=0$ by continuity. Use total mass at most one outside this range and integrate the distribution function against $t e^{-th}$ for $t>0$.

For any two centered boxes of widths $\le w$ separated in one coordinate by $t$, their covariance is at most the second bound in (1) times their raw norms. Apply (1) in that axis and reflected Cauchy. In particular
$$
 \sum_{z\in\mathbb Z^3}
 |\langle [F], V_z[F]\rangle|\le C r^3,                            \tag{2}
$$
by using the largest spatial separation when $|z|_\infty>2r$, with $V_z$ the spatial translation. Consequently the spatial spectral measure has density at most $C r^3$ against normalized Haar on the Brillouin torus, by its absolutely convergent Fourier series. In physical momenta $m p_a$ the bound is $C(r/m)^3$ against Lebesgue measure. These are simultaneous estimates for arbitrary normalized readings, including indicators of very rare events divided by their standard deviations. Iterating only in time would give a power below one.

## 3. The matched sector and its limits

Choose witnesses within $1/m$ of $b(m)$ and advance them by $\lceil m/2\rceil$ steps. Their squared reflected norms tend to $q$ by the same one-step estimate. They have a fixed positive buffer, fixed physical support and bounded raw second moment. Their spectral weight at physical energy $>K$ is at most $e^{-K}$. The weight in $[0,\epsilon]$ is at most $C(2A\epsilon)^\alpha$ by (1). Thus some fixed compact interval within $(0,\infty)$ retains at least $q/2$ in the limit.

Here are precise completion conventions. Include the constant and any countable list of local future gauge-invariant families of bounded raw second norm, bounded physical support and strictly positive physical time buffer, including the witnesses. Allow all such bounded local products for which the same second-norm premise holds. Extract a common subsequence for the means and all translated reflected Grams on rational shifts in space and forward time. This extraction translates each listed product as a whole. Independently shifted factors need to be listed or justified by extra raw continuity. Time translations on these classes are contractions and spatial translations are unitary. Rounding and strong continuity follow on each family by cutting at physical energy $K$, using the positive buffer to bound the tail by $C e^{-cK}$ and MA53 (2) to bound each physical momentum by $2K$ on the remaining band for large $m$. Thus the usual quotient and closure give a strongly continuous semigroup with the same translated Gram limits, including for real shifts. Alternatively take any one fixed free ultralimit of all such bounded-norm families, with the same buffer and support bounds per family. This defines a possibly nonseparable full Gram completion and gives the same estimates. Every countable list of generating families in this construction has a common ordinary subsequential realization by a diagonal choice on its rational Gram entries.

On the centered generators (1) gives vanishing return as physical time grows, uniformly in cutoff for each support bound. Density then gives a one-dimensional time kernel on the **entire** completion. By the same tightness, Fourier uniqueness and (2), each centered generator has absolutely continuous physical spatial spectral measure. Null momentum sets are therefore null on the centered completion. No phase selection, continuous rotations or boosts are needed for these two statements. With a seed and $M\le Dm$ the squared norm estimates pass at every fixed wait and increment, giving centered norm ratio at most $\exp[-(\log44-3.775)\tau/(2D)]$ after every wait and additional time $\tau>0$. At any prescribed scaling with $M$ bounded by that inverse spacing times $D$, a vanishing ratio of the local crossing $m$ to that **inverse** spacing has a consequence as well. For probes whose support is $O(m)$, (1) forces the centered fixed-positive-time return to vanish. This does not address probes of the larger support.

This is a matching of Hilbert Grams. It does not imply uniform integrability of an optimizing sequence's squares, convergence of its unrestricted products, or reconstruction as the specified continuum Yang–Mills fields. For the bounded local system one sufficient extra test is a uniform second-moment tail bound on the witnesses. Clip at a large fixed height and center again. By raw contraction the fixed error can be made small compared to $\sqrt q$. Average this bounded family over a small fixed physical spacetime cube of forward shifts. The buffer and momentum bound control the reflected error uniformly, and the moving average has a deterministic raw translation modulus by the boundary fraction. This gives a nonzero centered bounded generator and a joint continuous raw subsequential system with its translates, coordinate reflections and finite products, retaining simplicity by (1). A cutoff-dependent normalization with unbounded **raw second norm** is not covered.


## 4. An auxiliary log heat estimate at the selected scale

Here is a second route to an edge under §§1–3. It works on the volume-first law itself. Assume [PE55 (1)–(6)](period55.md) on even auxiliary spatial sides $s$, and use its **full** stationary cube heat $Z_v(s)=\operatorname{Tr}(T_s/\|T_s\|)^v$ including the simple top. Take
$$
 S=s/m\to\infty,\quad 2u/m\sim C_*\log S,\qquad
 \log Z_{2u}(s)\le S^{\delta+o(1)},\qquad C_*>0,\quad 0\le\delta<1.       \tag{3}
$$
Then the edge is at least $3(1-\delta)/C_*$ on the completion of uniformly bounded readings, also allowing uniformly integrable raw squares. On the entire sector of §3 the same conclusion holds if
$$
                          \beta m^3=o(\log S).                      \tag{4}
$$
This can require extremely large boxes. It does not assert (3) there. There is no upper restriction tying $S$ to the lattice resolution. Compare [GA30](activation30.md), [GI35 §1](geom35.md) and PE55 §3. A second-moment estimate in the **true pair law** permits the GA30 exponent from Shannon information alone. Its role is essential to this argument. For a Bernoulli statistic with probabilities $1/N$ and $e^{-N}$ under the two laws, the latter has the desired tail law and the divergence is bounded, but the mean under the former exceeds every fixed multiple of $N^{-3/2}$ eventually.

**The count.** For now take $|F|\le1$. Use the spatial difference $G=4^{-3}(\prod_{i=1}^3 (1-V_i^{h_i})^2)F$
with $h_i/m$ tending to fixed positive lengths. Choose an integer $w\asymp m$ covering the resulting widths and time interval $[0,w]$. Use a spatial grid of pitch $10w$ with $N=\lfloor s/(100w)\rfloor$ positions per axis inside PE55's inner box. At every grid point draw signs $X_i,Y_i$ of conditional means equal to the time reflection and forward $u$-step translate of the displaced $G$, respectively. Use independent coins conditional on the whole field. Write $P$ for this joint law, $Q$ for its independent marginals and
$$
 H=N^{-3}\sum_i X_iY_i,\qquad E_P H=c_u=\langle[G],R^u[G]\rangle .
$$
For the conditional means of the products, the local widths in all coordinates are at most $2w+u$. Thus (1) applied in a spatial direction bounds off-diagonal covariances by $C(1+|i-j|_\infty/(1+u/m))^{-\alpha}$ in grid units, enlarging $C$ near contact. At a point use variance at most one. Since $\alpha>3$,
$$
 \operatorname{Var}_P H\le C(1+u/m)^3/N^3 .                         \tag{5}
$$

**Independent-law tail.** We need $Q(|H|>x)\le C\exp(-cN x^{2/3})$ for $0<x\le1$. The product coins centered at their conditional means cost a separate $2e^{-N^3 x^2/8}$ at $x/2$, by the bounded independent sign estimate. This suffices for $Nx^{2/3}\ge1$. For the conditional mean itself the $2j$th moment equals
$$
 E_{i_1,\ldots,i_{2j}}\left|\mu\left(\prod_a G_{i_a}\right)\right|^2
 \ \le\ (Cj/N)^{3j},\quad 1\le j\le N,                              \tag{6}
$$
with independent uniform locations. Choose $j$ a sufficiently small constant times $Nx^{2/3}$ rounded down, using the trivial tail if this is less than one.

For the DLR version of (6), a mark $B_0$ of modulus at most one in an axial slab $[0,w]$ induces the contraction $[J]\mapsto[B_0\tau_w J]$ on the reflected space for that axis. Indeed reflection Cauchy at the far edge gives
$\|[B_0\tau_w J]\|^2\le \|[J]\|\cdot\|[B_1\tau_{2w}J]\|$,
where $B_1$ is the original and reflected product moved into $[0,2w]$, again of modulus at most one. To see the two factors, leave the far copy $\tau_w J$ alone on its half and reflect the entire remaining product into that half. Iterate and bound the final norm by the raw norm of $J$. This proves contraction and descent through null vectors. Therefore the ordered moment of slab marks equals a vacuum pairing of contractions with empty gaps represented by transfer powers. The gap lengths admit simultaneous complex changes with positive real parts and modulus bound one, by the positive contraction spectral calculus.

Now apply the singleton displacement proof of GA30. Group repeated positions on an axis into one bounded slab. At each singleton undo the difference in that axis and displace its slab by a complex variable of modulus at most one quarter the nearest distinct distance. The free gaps retain positive real parts. At lattice shifts $0,h_i,2h_i$ the continuations are actual moments. Cauchy and two integrations per singleton cost $C(1+D_a)^{-2}$ per label, where $D_a$ is nearest other grid distance counting repetitions, also allowing cyclic wrap to decrease it. The radius left after the shifts is at least one eighth of the original nearest distinct distance. A sole occupied position has no singleton for $2j\ge2$. Take the geometric mean over axes for the squared moment, producing power $4/3$ per label per axis. In each axis order the $2j$ points cyclically starting at label one. Each nearest factor is bounded by the sum of its two gap factors. Every term selects at least $j$ distinct gaps, whose weights sum freely at constant cost each. The rest have at most $\binom{N+j-1}{j-1}$ choices by the total gap. Multiply by $N(2j-1)! 2^{2j}$ and divide by $N^{2j}$ to obtain $(Cj/N)^j$. The independent coordinate counts give (6).

**From the count to the spectrum.** If $c_u>4\sqrt{\operatorname{Var}_P H}$, the event $H\ge c_u/2$ has probability at least $3/4$ under $P$. Its binary relative entropy and the tail bound give $D(P\Vert Q)\ge c N c_u^{2/3}-C$. Otherwise use (5). On the other hand, PE55 gives $D(P\Vert Q)\le 2(2w+u)d_s+\log Z_{2u}(s)$ with $d_s\le14s^{-1}\log Z_{s/2}(s)$. We have $2u\le s/2$ eventually. It follows that
$$
 c_u\le C\left\{[(1+u/m)/N]^{3/2}+
          [(1+\log Z_{2u}(s))/N]^{3/2}\right\}
       \le S^{-3(1-\delta)/2+o(1)}.                               \tag{7}
$$
A supremum bound $D$ on $F$ multiplies this by $D^2$. For a physical energy cutoff $E<3(1-\delta)/C_*$ the squared spectral weight of $[G]$ below $E$ is at most $\exp(uE/m)c_u=o(1)$ for $D=S^{o(1)}$. Weak spectral convergence on buffered vectors excludes the open interval strictly below the threshold. The squared difference multipliers at these fixed nonzero physical displacements have zeros only on countably many momentum planes in the limit, all null on the centered vectors by (2). Thus the exclusion passes to the undifferenced centered vectors. Uniformly integrable squares allow clipping with a uniform reflected error, then sending the clipping height to infinity.

**All normalized raw readings under (4).** Enclose the links of a buffered $F$ of raw second norm at most one in a lattice hypercube or rectangle of widths $O(m)$, inside the future buffer. Let $F'$ be its conditional expectation given all links outside that rectangle. For a bounded local reflected test lying in the opposite half, the pairing is unchanged. Thus $[F']=[F]$ and the means agree. DLR makes $F'$ a mark on the adjacent exterior layer, gauge invariant by change of variables. If $P_{\partial}$ plaquettes meet both link sets, two conditional densities on interior links have ratio at most $e^{4\beta P_{\partial}}$, by comparing the exponent and both normalizers. The same bound holds against the unconditional marginal by integration. By conditional Cauchy,
$$
                \|F'\|_\infty\le e^{2\beta P_{\partial}},
                \qquad P_{\partial}=O(m^3).
$$
This is $S^{o(1)}$ by (4). The exterior layer enlarges each side by only a bounded number of links. Apply (7) to the translated differences of $F'$ using the very same $R$. Equality of their reflected vectors with the original ones precedes passage to the limit. This removes a possible hidden rare sector of bounded raw second norm from the low spectrum on these extra hypotheses. No independence of opposite full half-spaces was used.


### Fixed coupling first

There is a version which also supplies the second hypothesis of §1. At a fixed $\beta$ choose a **joint translation-ergodic** six-swap component as allowed by MA54 §4 on its own inputs. Suppose on some sequence of even $s\to\infty$ that
$$
 2u\sim K_\beta\log s,\qquad
 \log Z_{2u}(s)\le s^{\delta_\beta+o(1)},\qquad
 0<K_\beta<\infty,\quad 0\le\delta_\beta<1.                         \tag{8}
$$
Then the lattice energy edge on this full local completion is at least
$3(1-\delta_\beta)/K_\beta$ and the vacuum is simple. This would require a true large-volume estimate at **each** such coupling. A single side at each refining cutoff, as in (3), does not provide (8).

To start without (1), take a fixed bounded $F$, fixed width and all three $h_i=1$. The independent-law proof (6) needs only axial positivity. Its tail and $|H|\le1$ give $E_Q e^{c'N|H|}\le C$ by integration for sufficiently small $c'>0$. Jensen on the likelihood and PE55 yield
$$
 c'N c_u\le D(P\Vert Q)+\log C\le s^{\delta_\beta+o(1)} .
$$
Here $N\asymp s$ and all implicit constants may depend on $F,\beta$. Thus each squared-difference vector from such an $F$ has no spectral weight below $2(1-\delta_\beta)/K_\beta$, by the same spectral lower as for (7).

In the raw gauge-invariant space a vector fixed by one axial translation is fixed by every other one. Indeed let $f$ be fixed along coordinate $i$ and $\Sigma$ swap $i,j$. Approximate $f$ in raw norm by local readings translated far into positive $i$, and $\Sigma f$ by swapped readings translated far into negative $j$. Both approximation sequences lie in the positive half $x_i>x_j$. Swap positivity gives $0\le\langle\Sigma(f-\Sigma f),f-\Sigma f\rangle=-\|f-\Sigma f\|^2$. Joint ergodicity now makes every such invariant constant. Spatial Cesàro averages commute with the time reflection quotient and converge in raw norm, so the projection onto $p_i=0$ vanishes on every centered generator in reflected space. This eliminates all three zero planes. Bounded local words and the vacuum generate the whole cutoff space, giving the preliminary edge and simplicity.

Consequently $b(t)\le\exp[-2t(1-\delta_\beta)/K_\beta]$. For a fixed bounded $G$, the product marks of the count on separated columns now have spatial covariance decaying exponentially in their spatial gap by the same fixed-coupling estimate in that axis. The time support may grow because the bound is an operator norm. Thus (5) even holds with numerator $C_{\beta,F}$ in place of $C(1+u/m)^3$. Reapply the entropy argument of (7) and the zero-plane exclusion to get the stated factor three. This procedure needs no amplitude estimate (4). If such bounds were available with $\sup_\beta K_\beta/[m(1-\delta_\beta)]<\infty$ on the last-crossing sequence, they would pass to every normalized sector of §3 by contraction.

## 5. Scope and adverse systems

**Both edges with all six swaps.** Outside Wilson theory, let $l\to\infty$ be integer. Observe one stationary centered scalar Gaussian field on $\mathbb Z^4$ with covariance
$$
 I+\sum_{j=1}^l a_j C_{j,l},\qquad
 C_{j,l}=\frac{\mu_j^2}{-\Delta+\mu_j^2},\quad
 \mu_j=1/(jl),\quad a_1=1 .
$$
Use the nearest-neighbor lattice Laplacian. Take either $a_j=0$ for $j>1$, or $a_j=\epsilon 2^{1-j}$ for $j>1$ with $\epsilon<q/2$ positive. One observes the sum with independent white noise, with each independent massive field multiplied by $\sqrt{a_j}$. Its positivity follows from that of the joint fields. Site axial and swap cuts split the nearest-neighbor graph through the fixed plane, giving squares after conditioning on the plane. For an axial half-link cut the crossing is a product of $e^{c xy}$, $c>0$, with nonnegative power-series coefficients, giving positivity by expansion in finite reflected boxes. Equivalently the axial Fourier kernel below is positive across each such cut. The infinite-volume Gaussian limits follow from the convergent massive nearest-neighbor walk expansion, and conditional independence at the fixed planes follows by that expansion killed on the plane, or by reflected finite boxes. White noise itself gives the squares by independence off the cut.

Each $C_{j,l}$ has operator norm at most one. For a fixed spatial Fourier mode the time covariance is
$$
 \mu_j^2 e^{-d_j(p)|t|}/(2\sinh d_j(p)),\qquad
 2\cosh d_j(p)=2+\mu_j^2+4\sum_i\sin^2(p_i/2).
$$
Invert the scalar second-difference recurrence to verify the formula. Two opposite half-space linear forms across a gap $t$ under $C_{1,l}$ have correlation at most $e^{-d_1(0)t}$, by factoring the exponential through the endpoints and applying Cauchy in the Fourier integral. For the remaining terms together the absolute covariance costs at most $\epsilon$ times the two coefficient norms, bounded by the full standard deviations because of the white noise. Thus $b(t)\le e^{-d_1(0)t}+\epsilon$. This holds for arbitrary nonlinear readings. For finite jointly Gaussian lists whiten both, diagonalize their cross matrix with singular values $s_i$, and use normalized Hermite polynomials. Their joint generating function after removing each side's self-contractions is $\exp(\sum_i s_i u_i v_i)$. Each nonconstant matched multi-index therefore has correlation $\prod_i s_i^{k_i}\le\max_i s_i$. Polynomials are dense, as follows by testing a putative orthogonal complement against all exponentials and using Fourier uniqueness.

Take a nonnegative smooth nonzero bump supported in $(0,1)^4$ and coefficients $l^{-2}f(x/l)$. The ratio of its reflected pairing across gap $l$ to its raw variance has a strictly positive lower limit independent of $\epsilon\le1$. Indeed the denominator is at most three times the squared counting norm, tending after that bound to $3\int f^2$. The $j=1$ numerator converges to the massive Green pairing at gap one and the remaining terms are nonnegative. For each fixed $j$, scaling frequencies by $l$ gives symbol $(1+j^2|p|^2)^{-1}$ on $\mathbb R^4$. Repeated summation by parts bounds the scaled bump transforms by $C_k(1+|p|)^{-k}$ in the growing principal cube. Thus use dominated convergence and then the summable tail. The continuum time kernel has decay $\sqrt{j^{-2}+|p|^2}$ in spatial frequency $p$, with strictly positive weight near $p=0$ for this bump by the same exponential factorization. Choose $q$ below the lower limit as well as $1/64$, then $\epsilon$ as indicated. The last crossing obeys $l\le m_l\le C_q l$. Pass to a subsequence with $m_l/l\to c>0$. A fixed additional buffer proportional to $l$ preserves weight in every component.

The first system has centered edge at least $c$ in the selected units, by the half-space bound with $\epsilon=0$. The second has weight arbitrarily close to zero, already on this one bump. Its bounded sine with a fixed nonzero frequency retains that weight by its nonzero linear Gaussian term, orthogonal to all higher degrees for every reflected pairing. Thus the cone, the last crossing, simplicity and (1) do not force a common late loss. For the gapless bump the ratio of returns at $T+\tau$ and $T$ tends to one as $T\to\infty$ for each fixed $\tau>0$, since tilting its spectral measure by $e^{-TE}$ concentrates at zero. In a finite-volume comparison with the **full independent constituent** heat, a species of mass $c/j$ already defeats (3) for large enough fixed $j$. The momenta $|p|_\infty\le1/\log S$ in physical units have order $(S/\log S)^3$ modes. Each contributes at least $S^{-C_*c/j+o(1)}$ to log heat, using the oscillator geometric series (the same Gaussian Hermite expansion on each real Fourier coordinate). This comparison takes $l\to\infty$ along the chosen sequence. It does not identify a Wilson thermal trace with a trace of the observed sum.

**Rare normalization.** For a purely temporal scope test take the stationary bit of probability $p_l=l^{-2}$ with kernel $e^{-1/l}I+(1-e^{-1/l})\Pi_{p_l}$, where $\Pi$ redraws independently. The analogue of $b(t)$ is exactly $e^{-t/l}$ by conditioning on the end bits. A centered normalized bit attains it. In $O(l)$ steps the probability of seeing a one is at most $p_l+O(l)(1-e^{-1/l})p_l=o(1)$, so every uniformly bounded local family has vanishing variance. With a different visible gapped process and an independent such bit of step eigenvalue $e^{-1/l^2}$, at spacing $1/l$ the normalized bit gives an additional invariant. The last test on the full system must go at least to order $l^2$. The bounded visible law alone misses this. These controls have no spatial cone hypothesis.

## 6. A failed local-to-global alternative on actual Wilson links

Jonathan Leake and Anqi Li, [*Beyond the Bochner Method*](https://arxiv.org/abs/2611.05228), November 2026. Read the primary text via a [PDF mirror](https://arxiv.cnoctave.top/pdf/2611.05228#page=4), Theorem 3 pp. 4–5, [§3.3](https://arxiv.cnoctave.top/pdf/2611.05228#page=22) on block coercivity and the inverse compression, and §3.4 using Lemma 13. No archive equivalence verified. They bound the block Glauber gap after marginalization using the normalized Schur complement of $I-A$. In the connected case they require a symmetric, nonnegative zero-diagonal $A$, $\lambda_{\max}(A)<1$, and two-site random-scan gap at least $(1-A_{ij})/2$ uniformly over all other pinnings. Their proof bounds off-diagonal blocks $P_iP_j-P_{ij}$ before compression, testing $I-A$ on the list of component norms. This uniform pinning step fails for raw Wilson links at large coupling, before any inference about physical-time transfer.

Indeed on an ordinary torus of all periods at least five take any two links $x,y$ of a plaquette. Orient opposite edges in parallel and adjacent ones both out of their common endpoint, inverting Haar variables as necessary. Pin its remaining edges to identity. Each of the other five incident plaquettes per link has a private parallel edge. For opposite edges the two transverse neighbor sets are disjoint after excluding the common plaquette. For adjacent edges take $x,y$ out of zero in directions 1 and 2. The five parallel copies of $x$ start at $-e_2,\pm e_3,\pm e_4$, so none lies in a plaquette through $y$. Such a plaquette could contain a direction-1 edge only at second coordinate zero or one and with third and fourth coordinates zero. Exchange the roles for $y$. Thus all ten private pins can be varied separately. Set the other unchosen edges to identity and the five parallel ones in each list to the five roots of unity in a quaternion circle. Their staple sum is zero. The two-link law becomes proportional to $e^{\beta x\cdot y}$ on two unit three-spheres. Its equal-coordinate correlation is
$$
 a(\beta)=
 \frac{\int_{-1}^1 z e^{\beta z}\sqrt{1-z^2}\,dz}
      {\int_{-1}^1 e^{\beta z}\sqrt{1-z^2}\,dz}\longrightarrow1,
$$
by concentration on every neighborhood of one. By symmetry each coordinate of $y$ regresses to $a(\beta)$ times that of $x$ and conversely. The sum of the two coordinates gives two-site gap at most $(1-a(\beta))/2$. The required $A_{ij}$ must therefore exceed or equal $a(\beta)$, also for essential uniformity by continuity and full support. Each link has eighteen distinct partners in six plaquettes. The all-ones Rayleigh test gives $\lambda_{\max}(A)\ge18a(\beta)>1$ already for $\beta\ge1/4$. Indeed $a$ increases by the variance formula. Use $z\sinh(\beta z)\ge\beta z^2$, $\cosh(\beta z)\le1+(\cosh\beta-1)z^2$ and the untilted second moment $1/4$, giving $a(1/4)\ge1/[4(3+\cosh(1/4))]>1/18$. The adverse pinnings need not coexist. The obstruction is for applying that uniform matrix hypothesis to the raw one-link sites. Neither a grouped gauge calculation nor the unconditional estimate of §2 is excluded.

**Search and reproduction.** Reviewed [B14](band14.md), [MP29](packing29.md), GA30, GI35, [MA55](match55.md), MA56 and [MC56](matchcrit56.md). Default-branch searches for “maximal correlation” with Wilson, “last crossing” with Wilson and “Wilson” with “smearing” returned no matches. The open-PR Wilson matching search included [#10114](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10114). Screened 2026 near-critical Ising mass, block dynamics, gauge scaling and Wilson transfer work. The pinning comparison above is the outside method tested directly. No numerical or number-theory claim is imported. Run [the diagnostic](match57.py) with Python 3. It tests the rate, the adverse conditional links, the rare bit and late positive versus gapless mixtures. It is not a verification of the prior Wilson inputs, of (3), or of the existence of the last crossing. The next estimates are an actual eventual upper for $b$ and a comparison of its last crossing with the seed duration, plus a tightness test for a nonzero bounded local excitation on that same scale.

