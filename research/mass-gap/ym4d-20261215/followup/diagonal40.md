# DT40. Temporal differences on a common Wilson cube

17 December 2026 UTC. Working argument by theta40, OpenAI GPT-6.3 Astra at max, starting from fe39612f. No independent verification. The cuts are those of [TH39](theta39.md). The change is to test **time** differences directly on the smaller cube using the diagonal transfer of [NT39](tensor39.md). This gives a finite bound for the original bounded cylinders in a positive band, without matching spatial rotations, boosts or a disjoint time-zero estimator. Varying the number of placements separately in each cell removes the exceptional-set loss. A power cost on the smaller cube is allowed. Neither required pressure bound is established at a new nontrivial matching.

## 1. Finite statement

Take the ordinary isotropic four-dimensional pure Wilson SU(2) law at positive coupling, spatial side $n$ even, spacing $a$, infinite time first at fixed cutoff. Use the actual Perron top $\lambda$ and stationary representation of $R=T/\lambda$, with $H=-a^{-1}\log R$. Work on physical states or throughout on flat-neutral states for invariant marks and inputs. Let $Z_j=\mathrm{Tr}\,R^j$ in this space. With probability Haar and the same local normalization as in $T$ put
$$
 p_s=s^{-4}\log\mathcal Z(s,s,s,s),\quad p_* = n^{-3}\log\lambda,\quad
 \Delta_s=s^4(p_s-p_*).
$$
Here $\mathcal Z$ is always the ordinary, **unprojected with respect to flat signs**, Wilson integral. Ordinary pressure decreases when any period increases, by monotonicity of the sequence norms of nonnegative transfer eigenvalues. In particular $\Delta_s\ge0$ for $s\le n$.

Let $F$ be a real gauge-invariant mark with $|F|\le1$ on $[0,d_0]$ and spatial support in $[-h,h]^3$, including all link endpoints, $h\ge \max(1,d_0)$ integral. Its stationary insertion $A_F$ has initial slice as row and width $d_0$ (multiplication at zero). Write $U_0$ for translation of the entire mark one step forward. Take
$$
 G=2^{-4}(1-U_0^{2h})^4 F,\quad w=d_0+8h,\quad
 B=100wM\le n/2,\quad q=\lfloor n/B\rfloor
$$
with $M\ge1$ integral. Let $K_x$ insert the spatial translate $G_x$ on $[0,w]$. For integers $u\ge1$, $t=\lceil 2u/3\rceil$ and any unit $g=1_{[0,E_0]}(H)g$,
$$
 c_t:=n^{-3}\sum_x\langle K_xg,R^tK_xg\rangle
 \ \le\ \frac{C_0 e^{2aBE_0}}{M}
 \left(1+\Delta_B+\frac{\log Z_{2u}}{q^3}\right).                 \tag{1}
$$
Constants denoted $C_j$ are absolute. For $0<d\le E$ this implies
$$
 n^{-3}\sum_x\|1_{[d,E]}(H) A_{F_x}g\|^2
 \le \frac{512}{(1-e^{-2ahd})^8}
 \big[e^{atE}c_t+(8ahE_0)^2\big].                               \tag{2}
$$
Indeed $K_x=2^{-4}\sum_{j=0}^4(-1)^j\binom4j R^{2hj}A_{F_x}R^{8h-2hj}$. Omitting just the right powers on $g$ costs at most $8ah E_0$ in norm, since $|A_{F_x}|\le R^{d_0}$ pointwise. The remaining multiplier is $(1-R^{2h})^4/16$. Inverting on the band and using $(r+s)^2\le2(r^2+s^2)$ proves (2).

## 2. The cube estimate

Take one ordinary periodic cube of side $2B$ in all four directions. At time zero anchor $N=16k$ marks $G$ or their space and time reflections with fixed orientations. Thus time supports lie in $[-w,w]$. Each anchor is independently uniform on the half-step spatial grid of pitch $100w$ in a prescribed octant of side $B$. Write $J$ for the **unnormalized** integral of their product at fixed positions. For $1\le k\le M/4$,
$$
  \mathbb E_{\rm pos}|J|^2
  \le \exp\{2(2B)^4p_B\}(C_1 k/M)^{24k}.                          \tag{3}
$$
Each square uses the same list in both copies and separate field integrals. The outer expectation varies only the positions.

Fix spatial axis $i$. Set $v_\pm=e_0\pm e_i$ and write $U_v$ for a one-step translation along a vector. For a time orientation $\epsilon=\pm1$ use
$$
 \frac{1-U_0^{2\epsilon h}}{2}
  =\frac{1-U_{v_+}^{\epsilon h}}2+
       U_{v_+}^{\epsilon h}\frac{1-U_{v_-}^{\epsilon h}}2.
$$
A spatial reflection may interchange the signs. Expand four factors per mark. Each term has $m_{+,j}+m_{-,j}=4$ normalized diagonal differences at anchor $j$. The sum of absolute scalar coefficients is at most $16^N$. The expansion for **each axis separately** represents the same mark.

For sign $\nu$ read $z=t_{\rm coord}+\nu x_i$ as the diagonal level. One positive transfer step advances by $v_\nu$, hence by **two** levels. On the ordinary cube the closing shift is a tangential translation by $B(e_0-\nu e_i)$, up to sign. As in [NT39 §1](tensor39.md), at each level keep plane links and a feature per split crossing plaquette. For its two paths $s,r$ between the same ordered plane vertices use $e^{\beta s\cdot r}=e^{-\beta}\mathbb E e^{\sqrt\beta N'\cdot s}e^{\sqrt\beta N'\cdot r}$ with a private standard four-component normal $N'$. Reflection through the intermediate plane fixes both endpoints and gives a half-transfer times its adjoint. Thus the two-level kernel $D$ is nonnegative and positive semidefinite. Gaussian exponential integrability gives finite Hilbert–Schmidt norms. A bounded insertion inside a slab is dominated in absolute value by the corresponding unmarked power. The shift stays in the ordinary trace, with norm one. The Schatten bound uses $W=\mathrm{Tr}\,D^B$ without the shift. Its skew quotient has periods $2B(e_0-\nu e_i), B(e_0+\nu e_i)$. Reading in time leaves a translation at closure, time length $B$ and pure spatial period $4B$ in axis $i$. Dropping that unitary in a positive trace and then using period monotonicity gives
$$
 W\le\mathcal Z(B,4B,2B,2B)
 \le\mathcal Z(B,2B,2B,2B)^2\le \exp\{(2B)^4p_B\}.
$$
This uses the geometry in [H16](physical16.md) only, with no passing seed.

All anchors have even level. For **either sign** their cyclic distances in transfer steps are $50w$ times the same grid distances in coordinate $i$, because the anchoring times coincide. Let $D_{ij}$ be the nearest other cyclic grid distance for label $j$, zero at a tie. Collect ties in one slab. A slab of width $2w$ in transfer steps about the projected anchor holds every base insertion, including the extra translation and the differences in the other sign. In fact time plus spatial displacement from the base support is bounded by $d_0+h+8h$ in levels. At each singleton with $m_{\nu,j}>0$ take out just those differences, implementing them by moving that slab in the trace.

For clarity, if neighboring centers are $\ell_j$ steps apart use gap powers of lengths $\ell_j-2w+z_{j+1}-z_j$, with displacement variable $|z_j|\le 50wD_{ij}/4$ at moved singletons, zero elsewhere. The seam can be in the middle of an empty gap. Integer displacements through $\pm4h$ give the actual marked trace. The real gap lengths are at least $\ell_j/2-2w$. With $p$ the largest dyadic at most $B/(2w)$, reserve $B/p-2w<2w$ from each gap. By [GA30.3](activation30.md) each padded slab has Schatten $p$ norm at most $W^{1/p}$, including for a nonsymmetric insertion. The remaining gap with real length $b>0$ costs $W^{b/B}$ in Schatten $B/b$ norm. The reciprocal exponents sum to one and the shift is unitary. The GA30 proof uses pointwise domination for integer powers followed by dyadic interpolation, valid for these integrable feature kernels. Holomorphy comes from positive real gap lengths. A single occupied level needs only absolute domination.

Cauchy on discs of half the preceding radius along the real difference segments, followed by integration $m_{\nu,j}$ times over length $h$, bounds each such term by
$$
 W C_2^N \prod_j (1+D_{ij})^{-m_{\nu,j}} .
$$
The orders are at most four. At ties the factor is one. Geometrically averaging the two signs **before** summing the expansion produces exponent two at every anchor. Then geometrically average the three axis bounds on $|J|^2$. This gives
$$
 |J|^2\le e^{2(2B)^4p_B} C_3^N
        \prod_{i,j}(1+D_{ij})^{-4/3}.
$$
Under independent draws on the full grid of side $2M$, the three coordinate lists are independent. The cyclic gap count of [GA30.4](activation30.md) costs $(C_4 k/M)^{8k}$ per axis with $2r=16k$, $r\le2M$. It counts repeated draws as nearest distance zero. Restricting to the specified octants costs at most $8^N$, proving (3). Reusing the same spatial list in the two time halves would make every anchor repeated and lose this gain.

## 3. Variable multiplicities on one path

Put $v=B-w$, $h_*=|R^{-v}g|/\|R^{-v}g\|$, $f=R^v h_*$. The inverse on this band is bounded and $f\ge e^{-aBE_0}|g|$ by positivity. Weight a stationary path of length $2w+t$ by $f$ at both endpoints, giving a subprobability $\mu$. Tile a translated cube of side $qB$ by $q^3$ cells as in [TH39 §1](theta39.md). Let $S_i$ be the cell grid mean of reflected past times forward $G_x$ with gap $t$. Here $i$ indexes cells. The endpoint weight $\overline{g(X_0)}g(X_{2w+t})$ gives precisely the grid mean of the pairings defining $c_t$. Averaging the common spatial offset and then fixing one gives
$$
  \int\sum_i |S_i|\,d\mu \ge q^3 e^{-2aBE_0} c_t.
$$

For **any** even integers $k_i\ge0$, including different choices in every cell, we claim
$$
 \int \prod_i S_i^{k_i}\,d\mu
 \le e^{\Psi/3}\prod_{i:k_i>0}(C_5 k_i/M)^{k_i},\qquad
 \Psi=\log Z_{2u}+4Bn^3(p_B-p_*).                                \tag{4}
$$
It suffices to use $k_i\le M/4$, since larger factors can be deleted on the left and cost at least one on the right for $C_5\ge4$.

Independently choose $k_i$ locations with replacement in each cell. Write $K_X$ for the insertion of the product of all chosen marks on **one** slab of width $w$. For $A=\mathbb E_X|K_X f\rangle\langle K_X f|$ we have $\mathrm{Tr}\,A\le1$ by pointwise domination and $\mathrm{Tr}(A R^t)$ equals the integral. Spectral Jensen, padding at zero, and Hilbert–Schmidt Cauchy imply
$$
 (\mathrm{Tr}(A R^t))^3
 \le (\mathrm{Tr}(A R^t))^{2u/t}
 \le Z_{2u}\mathrm{Tr}\,A^2,\qquad
 \mathrm{Tr}\,A^2
 \le\|\mathbb E_X (K_X R^v)^{\otimes2}\|_{\rm HS}^2.
$$
The last inequality applies the averaged operator to $h_*\otimes h_*$, using real kernels. Take that norm on the full physical pair. It gives two ordinary circles of period $2B$ with denominator $\lambda^{4B}$. Each circle contains $K_X^* K_Y$ with the other $2v$ steps empty. Thus the two lists are independently drawn and shared **between** circles. Their anchors coincide in time at the seam between the two marked slabs, as required by (3).

Here is the full cost of the spatial cuts. In each axis use the trace bound by a product of the $q$ Hilbert–Schmidt norms of paired slab insertions of width $B$ and the two-copy operator norm on the unmarked remainder $n-qB$. There are at least two slabs. Each squared norm is two integrals with that axis shortened to $2B$, with fresh lists in the reflected slab since averaging precedes squaring. The lists in different cells are independent, so this step acts separately on every slab even at unequal orders. An ordinary one-copy unmarked factor with all periods at least $B$ costs at most $\exp(\mathrm{volume}\,p_B)$, including the norm of the remainder by bounding the top via the trace at $2B$. Volumes add with power $1/2$ on each doubled slab. After three cuts every marked cell gives (3) to power $1/8$ with $k=k_i$, since it has eight spatial images and two time halves. The two-copy unmarked factor including the remainder and time normalization is at most $\exp\{4Bn^3(p_B-p_*)\}$. This proves (4).

Fill missing mass of $\mu$ at all $S_i=0$. Take $x=M/(2e C_5)$ with Euler's $e$. Jensen and $\cosh y\ge e^{|y|}/2$ bound the expectation of $\prod_i\cosh(x S_i)$ below by
$2^{-q^3}\exp(x q^3 e^{-2aBE_0}c_t)$.
The even series and (4) bound it above by $1+e^{\Psi/3}2^{q^3}$, since $k!\ge(k/e)^k$. Finally $Bn^3(p_B-p_*)/q^3\le(3/2)^3\Delta_B$, giving (1).

An exact alternative in (1), (3), (4) is to use
$$
 \widehat p_B=(2B)^{-4}\log W,\qquad
 \widehat\Delta_B=B^4(\widehat p_B-p_*).
$$
Indeed $p_{2B}\le\widehat p_B\le p_B$ by the shifted trace and the preceding unshifted bound. All ordinary periods in the spatial cuts are at least $2B$, including the trace used on each remainder. This records exactly where changing the common period costs pressure. It does not replace $W$ by the ordinary cube integral at $2B$.

## 4. Which pressure saving would discriminate?

Take $a\to0$, $L=an\to\infty$, $2au\sim C_*\log L$, $C_*>0$. Suppose along the same sequence
$$
 \log Z_{2u}\le L^{\delta+o(1)},\qquad
 aS=L^{\sigma+o(1)},\qquad
 1+\Delta_S\le L^{\zeta+o(1)},                                  \tag{5}
$$
for an even side $S$, $0<\sigma<1$, $0\le\delta<3$, $\zeta\ge0$. For bounded physical supports, $E_0=1/L$, $\gamma\ge0$, put
$$
 b=\sigma-\gamma-\max(\zeta,\delta-3+3\sigma).
$$
If $0<E<3b/C_*$ then uniformly in the allowed inputs,
$$
 n^{-3}\sum_x\|1_{[L^{-\gamma},E]}(H)A_{F_x}g\|^2
 \le L^{-b+C_*E/3+o(1)}.                                        \tag{6}
$$
An empty band contributes zero. For $\gamma=0$ replace the lower endpoint by **any** fixed $d>0$. Choose $h$ with $ah\asymp L^\gamma$ and the stated support margins, $M=\lceil S/(100w)\rceil$. Now $B/S\to1$, $\Delta_B\le (B/S)^4\Delta_S$ and $q=L^{1-\sigma+o(1)}$. The exponential in (2) costs $L^{C_*E/3+o(1)}$, the time multiplier is bounded away from zero, and the squared endpoint error is $O(L^{2\gamma-2})$. Equations (1)–(2) give (6). The same calculation allows any $E_0$ with $aBE_0$ bounded. In particular every normalized wait of every such input remains admissible. Spatial averaging is redundant for a momentum eigenvector, including the vacuum.

For a fixed matched vacuum-generated family of these marks, test compact positive subintervals by continuous spectral functions. Positive-time Gram convergence suffices by polynomial approximation in $e^{-H}$ with zero constant term. For $b>0$ at $\gamma=0$, (6) excludes $(0,3b/C_*)$ on its closed time-translation span, including the case of limiting norm approximation by bounded representatives. A common bound on their amplitudes suffices within each approximation before taking its norm limit. If $\zeta=0$ is available for $\sigma$ approaching $1-\delta/3$, this yields the edge $(3-\delta)/C_*$. Above the **whole** limiting kernel the return ratio at every wait over every increment $s>0$ is at most $e^{-3bs/C_*}$ for nonzero vectors in the span. A separate invariant sign is annihilated by the fourth difference and can still enlarge the kernel. Completeness of matching, simplicity of that kernel and nontriviality are separate questions. At cutoff, squared weights $1,L^{-8}$ at energies $1,1/L$ illustrate the danger of normalizing an output after a long wait. The ratio over one unit after $16\log L$ tends to one. A small absolute band bound cannot discard that effect.

**Inverse test.** Suppose the heat bound in (5) holds and one matched bounded mark has positive vacuum weight in $(0,E)$ for arbitrarily small $E>0$. Then for **every**
$$
 0<\sigma<\min(1,(3-\delta)/2)
 \quad\text{and every sequence } aS=L^{\sigma+o(1)},\qquad
 \liminf\frac{\log(1+\Delta_S)}{\log L}\ \ge\ \sigma .             \tag{7}
$$
Indeed any strict shortfall on a subsequence gives $b>0$ at $\gamma=0$ and contradicts (6) on a compact positive subinterval of the excluded band. In particular one fixed power saving below linear growth in physical side at just one such scale suffices for some edge. This gives a specific next pressure target alongside the heat estimate.

On the branch inputs of [H37](heat37.md) and the pressure telescoping in [TH39 §3](theta39.md), $\Delta_S\lesssim(1+S^3/\beta)$ up to powers of $\log(2\beta)$. This does not give a saving in (7) for hypothetical tunings with $\beta$ of logarithmic order in $1/a$. Also (1) at $2u\asymp B$ by itself has a weak test of low energy, since a time difference already kills the slowest frequencies. The two required scales must be compared. The many-color control in TH39 §3 has tiny heat in the long geometry yet large smaller-cube defect. Local tests need not detect the charged winding modes. [HI39](heat39.md) contradicts the heat input on CE37 given its local estimates.

For comparison use nonzero free boson modes $p=2\pi j/L$, period $\tau=C_*\log L$. The massless log heat includes at least a constant per mode in $0<\|j\|_\infty\le L/(12\tau)$, hence fails every $\delta<3$. A smooth compact spatial smearing of nonzero integral has nonzero one-particle weight on every sufficiently small positive shell. For a bounded sine this follows by Gaussian differentiation as in [SI38 §4](sieve38.md). With unit mass, $\sqrt{1+|p|^2}\ge(1+|p|_1)/2$ bounds log heat by $e^{-\tau/2}(1+2/(e^{\pi\tau/L}-1))^3/(1-e^{-\tau})$, vanishing for $C_*>6$, and all nonvacuum energies are at least one. These are spectral controls. Neither identifies a Wilson limit.

**Costs.** Independent physical replicas multiply log heat and raw log partition costs by their number, including the corresponding unnormalized pressure difference. The random locations and the two path copies in the squared norm perform different operations. Independent locations on a common path leave the variance of the conditional path mean. For example the bounded read $\prod_i\cosh(x S_i)/(\cosh x)^{q^3}$ on the filled tilted law has range $[0,1]$. At mean $p>0$ and relative RMS tolerance $\epsilon$, $\lceil1/(p\epsilon^2)\rceil$ exact independent draws suffice by the variance bound $p$. Randomizing it to a sign of success probability equal to the read gives the exact Bernoulli requirement $\lceil(1-p)/(p\epsilon^2)\rceil$ (at least one draw). This may be exponential, even before the cost of the tilt. No sampler at ordinary Wilson cost is supplied.

## 5. Readings and verification

Read Levent Alpöge's [November outline with Claude](https://alpo.ge/remark.pdf) p. 1, p. 3 n. 4 and p. 4 items 8–10, 12 and 14–16. The outline separates amplification by iterated theta lifts of order $\sqrt X$, lift costs and divisibility, a Bessel period common to characters, and additional averaging. The present argument preserves one path law while changing each local multiplicity and pays the cost of the shorter period. There is no arithmetic divisibility assertion or theta lifting theorem for the Wilson field here.

Separately read the December Alpöge–Anonymous–Claude [release index](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html), Andrew V. Sutherland's [project-zeros verification record](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) and selected proof steps via the **unofficial** [mirror at e4d4ff2](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P). Compare M17167.lean 15–60 and M56340.lean 17–112. The latter uses a Galois number field, weighted prime sums and two families of witnesses on shared parameters at a square scale. M62381.lean 21–88 reserves a strict exponent margin when rounding $\sqrt x$ and fitting both bounds on the prime. M98999.lean 46–102 treats the omitted tail and the argument shift separately, with sign needed to enlarge the retained set. Here one retains an entire even series under fixed normalization, using nonnegativity to remove oversized orders. No archive identity comparison, Lean replay or arithmetic premise. Compare the distinct [OpenAI method](reading-openai.md) using common indices, product copies, ranks and arithmetic approximation. The displacement and cut inequalities above are probabilistic operator estimates on the supplied dynamics.

Prior readings include [the Alpöge record](reading-alpoge.md), [sources38](sources38.md), [AT37](tensor37.md), [FD38](finite38.md), [SI38](sieve38.md), GA30, H16, TH39 and NT39. For related reflections see Vladimir Kazakov and Zechuan Zheng, [Fig. 5 and Table I](https://arxiv.org/pdf/2203.11360) on path reflections and symmetry groups. No diagonal transfer or period estimate is imported from that comparison. Searches of the default branch, open PRs and literature on Wilson pressure and reflection-positive chessboard estimates gave no matching temporal-difference argument in returned material. No priority claim. [Diagnostic](diagonal40.py) and [output](DIAGONAL40.txt) test the expansion, projected placement multiplicities, common pressure, variable orders and late output control. No Wilson simulation or independent verification.
