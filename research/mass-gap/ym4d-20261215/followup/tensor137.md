# UF137. An unequal cut and the last Wilson comparison

21 December 2026 UTC. Working argument on the supplied model, same family and no independent verification. This improves the entry in [TC136](tensor136.md) and removes high energies from a finite test for the terminal power of [DL133](delay133.md). The low-energy count remains open.

## 1. Two different widths

Use ordinary isotropic four-dimensional pure Wilson SU(2), probability Haar, face cost $\beta(1-\operatorname{ReTr}U_f/2)$, all normal integrations, full gauge projection and both tangential half weights. Keep both spectator periods at least four with product $B$. Use the unnormalized transverse transfer $T_j$, $F_j=\log\|T_j\|$, $f=\lim_j F_j/(Bj)$ and $A(j)=F_j/B-jf$ of [CT132i](corner132i.md). Set $b_\beta=\log(1+\beta)$. Write
$$
 P(L,z)=B^{-1}\log\sup_\omega\|K_{L,z;\omega}\|_2^2-2Lzf
$$
for the rectangle of [UP132i](uniform132i.md), with all four side lists in the integral and the four corner arrays fixed, quarter weights on their spectator plaquettes. For integers $x\ge y\ge4$, $L\ge x+y$, set $n=L+x+y$, $t=(x+y)/(2x)$. Then
$$
 \boxed{\displaystyle
 L A(n)\le \tfrac12\{t L A(2x)+(1-t)P(L,x)\}
                 +\tfrac14 P(L,2y)+C b_\beta .}                       \tag{1}
$$
The width $x$ uses a second moment. The width $y$ uses a fourth moment whose two end matchings can disagree. Taking equal widths recovers the first estimate in TC136 (1). We will obtain
$$
 A(n)\le C b_\beta n^{-5/36}\qquad(n\ge4,\ \beta>0).                  \tag{2}
$$
All $C$ are absolute. Neither estimate assumes the physical comparison.

## 2. The mixed end of the fourth moment

Work first with the $L$ by $y$ rectangle. The following argument also applies to $d$ tensor factors with different fixed pins. In the notation below each side includes all $d$ copies. Denote the long lists by $u,c$, the short ones by $i,j$, and expand on an orthonormal real basis of $i$. Write $D_i$ for the resulting matrix with row $u$ and column $(c,j)$, using $i$ also for the basis index. We need the estimate
$$
 \max\left\{
 \operatorname{Tr}\Big(\sum_i D_i D_i^*\Big)^2,\
 \operatorname{Tr}\Big(\sum_i D_i^*D_i\Big)^2
 \right\}
 \le Q:=\exp\{4dBLyf+dB P(L,2y)+C dB b_\beta\}.                     \tag{3}
$$
Both sums converge in trace norm by the squared Hilbert–Schmidt integral. Taking a finite projection on $i$ can only decrease either trace, by positive order and trace monotonicity of the square.

For the full sums, number the rectangles in the cyclic fourth trace. The $c$ lists match in pairs $(12)(34)$ and the $u$ lists in $(23)(41)$. The $j$ lists match with $c$. The $i$ lists match with $c$ in the first trace and with $u$ in the second. Reflect alternate rectangles in their short coordinate and join the long lists. This gives the transverse cylinder $T_{4y}^L$ in each copy with quarter weights adding to the endpoint halves at the joins. The end measures impose the indicated matches on the short arcs, with reversal and inversion on reflected arcs, and the four prescribed junction arrays at each end. They are finite positive measures, possibly singular. Cauchy holds for these measures in the cylinder form, since a step from either end maps each to a bounded function and the middle is the positive power $T_{4y}^{L-2}$ on each factor.

In either resulting diagonal term the short matchings are the same at both ends. For $(12)(34)$ join 2 to 3 and 4 to 1 along $u$ first. This produces two rectangles of width $2y$, whose outer long lists and entire short lists match in the squared integral, apart from prescribed midpoint arrays. For $(23)(41)$ interchange $u,c$. Opposite sides may have different pins. Release the two midpoint arrays once per matched pair of lists at cost $C dB b_\beta$ in the log by the ball estimate of UP132i §1, and take the supremum over the other four pins. This proves (3). The unrestricted bound of the second trace by the first fails on general arrays. For example take the $D_i$ to be the distinct coordinate columns of the identity of size $k>1$. The traces are $k$ and $k^2$.

Rotate any finite $k$-dimensional subspace of the $i$ leg by a Haar orthogonal matrix and call the slices $D_\alpha$. Then
$$
 E\sum_\alpha\|D_\alpha\|_4^2\le\sqrt{3Q}.                           \tag{4}
$$
Indeed the expected sum of fourth powers is the sum of the two traces in (3) on that subspace and
$\sum_{i,l}\operatorname{Tr}[(D_i D_l^*)^2]$, divided by $k+2$, by the real spherical fourth moment. The absolute crossing is bounded by $\sum_{i,l}\|D_i D_l^*\|_2^2$, the second trace. Apply Cauchy on $k$ terms and Jensen. Projecting $j$ afterwards only decreases each Schatten norm. The factor $k$ cancels because the rotation precedes taking the norm. Even if both traces equal $Q$, an arbitrary basis need not obey the resulting bound. With $D_i$ the $k$ diagonal matrix units both traces equal $k$ and the unrotated sum is $k>\sqrt{3k}$ for $k>3$. These array controls make no Wilson identification.

## 3. The same boundary state in all terms

Follow TC136 §§2–3, [RK132 (5)](rank132.md) and [RP132](pinned132.md). Here are the details essential to the unequal lengths. At fixed sizes first compress $T_n^L$ at each link to real harmonics through degree $J$. Its simple unit top vector $w$ for large $J$ is cyclically invariant, and its eigenvalue $\lambda_J$ tends to $e^{L F_n}$. Use the three consecutive blocks $b,i_1,i_2$ of lengths $L,x,y$ at the right, and the corresponding blocks $b',j_1,j_2$ at the left. The initial spectator array belongs to its block. Write $s_q$ for the entropy in nats of a $q$-position marginal of the pure vector. By cyclicity, purity and strong subadditivity as in TC136 (3),
$$
 H=s_L=s_{x+y}\ge h_x=s_x\ge h_y=s_y\ge(y/x)h_x.                   \tag{5}
$$
The last inequality uses concavity from $s_0=0$. The entropy $p$ of each initial array is at most $CB b_\beta$ by the one-link gradient and harmonic estimate in TC136 §2.

Use $d$ independent tensor factors at the same sizes. Project first on the three block marginal spaces with eigenvalues in $[e^{-d(s+\epsilon)},e^{-d(s-\epsilon)}]$, then on the three analogous initial-array spaces from the original marginals. Each projection changes $w^{\otimes d}$ by $o(1)$ in norm by the weak law, hence so does their product by telescoping. The compressed norm is $\lambda_J^d$, so the pairing of the resulting vector with the cylinder is at least $(1-o(1))\lambda_J^d$. Condition on the initial arrays using positive-type Cauchy as in RP132. It suffices to bound the integral of the pairings with identical pins $z$ and identical evaluated vectors at both ends. Divide each evaluated vector by $\sqrt{c(z)}$ as in TC136 (5), taking zero at zeros, where $c$ is the product of the three diagonal kernels of the retained pin projections. Restoring both factors costs at most $\int c(z)\,dz\le e^{3d(p+\epsilon)}$ against a uniform bound. The rescaled vector has norm at most one, reduced operator norms at most $e^{-d(s-\epsilon)}$ for $s=H,h_x,h_y$, and short support dimensions at most $e^{d(h_x+\epsilon)},e^{d(h_y+\epsilon)}$. These statements follow by contraction on each flattening followed by the pin evaluations of norms given by the diagonal kernels. There is no new claim of independent replicas conditionally on these projections or on the pins.

Use the square, wide rectangle and narrow rectangle in order around the cylinder. At the right end slice the vector on $i_2$ giving $W_\alpha(b,i_1)$, at the left slice on $j_1$ giving $V_\gamma(b',j_2)$. Take bases in the respective marginal supports. The wide rectangle gives $C_\gamma(a,i_1;u)$ and the narrow one $D_\alpha(u;c,j_2)$, where $a,c$ are the square joins and $u$ the middle join. All short slots can be projected on their supports. By the mixed square estimate RK132 (5) with RP132's pins and the product Gram argument in TC136 §3, the contracted square has Schatten four-norm at most
$e^{dB f L^2+C dB b_\beta}\|W_\alpha\|_4\|V_\gamma\|_4$ as a matrix between $(a,i_1)$ and $(c,j_2)$. Apply Hölder with exponents $4,2,4$ to the three matrices, then Cauchy on $\alpha$ and $\gamma$ separately. The remaining factor is bounded by
$$
 \left(
 \sum_\alpha\|W_\alpha\|_4^2
 \sum_\gamma\|V_\gamma\|_4^2
 \sum_\gamma\|C_\gamma\|_2^2
 \sum_\alpha\|D_\alpha\|_4^2
 \right)^{1/2}.                                                     \tag{6}
$$
The right-hand rotation must work for both $W$ and $D$. By the three-pairing estimate of RK132 §3 the expected first two sums under their separate rotations are at most $\sqrt3 e^{-d(h_x-\epsilon)/2}$ and $\sqrt3 e^{-d(h_y-\epsilon)/2}$ respectively, by (5). Use (4) for the fourth sum. Markov with factor four and a union bound select bases satisfying all three estimates up to that factor, without independence of $W$ and $D$. This selection proves a pointwise bound on the original pairing at each pin, so needs no measurable choice of bases.

The third sum is basis independent. Its logarithm is at most
$$
 2dBLxf+\min\{dB P(L,x),\ dB L A(2x)+d(h_x+\epsilon)+C dB b_\beta\}.
$$
The first bound is Bessel. For the second fold two copies along the long sides as in TC136 (8). Each end has a projector kernel of norm at most $e^{d(h_x+\epsilon)/2}$. Take absolute values of these kernels, release the fixed junction arrays, and use the ordinary $2x$ transfer norm. This argument applies to projections across all copies. The ranks are charged even though there were only three blocks.

Use fraction $t$ of this periodic estimate and $1-t$ of Bessel. In (6) the entropy contribution per copy, apart from $O(\epsilon)$, is at most
$$
 t h_x/2-(h_x+h_y)/4\le0.
$$
The three bulk terms sum to $dB fLn$. Send $d\to\infty$, then $\epsilon\downarrow0$, then $J\to\infty$, holding the Wilson box and coupling fixed. The pin price is $O(B b_\beta)$ per copy, and (1) follows. Using the full periodic estimate regardless of widths could leave $(h_x-h_y)/4$.

## 4. Iteration and the physical size of the error

Take $x=\lfloor 8n/60\rfloor$, $y=\lfloor 5n/60\rfloor$ for large $n$. Under an inductive upper $D b_\beta j^{-s}$ for earlier $A(j)$, UP132i (3) gives
$$
 P(L,z)\le C b_\beta+D b_\beta(2z)^{-s}
            [L+z(1+s)/(1-s)]\quad(z=x,2y).
$$
At $s=5/36$ the limiting coefficient of $D b_\beta n^{-s}$ in (1) divided by $L$ is
$$
 \frac{(15/4)^s}{2}\left(1+\frac{3}{94}\frac{1+s}{1-s}\right)
 +\frac{3^s}{4}\left(1+\frac{10}{47}\frac{1+s}{1-s}\right)
 <\frac{2329651}{2331200}<1.
$$
Use $(15/4)^s<1.2016$, $3^s<1.1649$ by integer powers. Rounding and $C b_\beta/L$ fit the eventual slack. UP132i §1 covers the bounded start. This proves (2).

For even $n,N\ge4$ on a spatial cube of side $N$ write $V=N^3$, $P_N=T_N^{\rm cube}/\|T_N^{\rm cube}\|$, $G(n)=\log\operatorname{Tr}P_N^n$. The four-tile estimate UP132i §3 gives
$$
 G(n)/V\le C b_\beta\min(n,N)^{-5/36}.
$$
On the extra short-period inputs of [UC129i (3)](uniform129i.md) and [JH132i](joint132i.md), the same proof as TC136 (9) gives
$$
 \sup_\beta a_\beta(n)\le C n^{-5/36},\qquad
 G(n)\le \tfrac32 b_\beta+\log(1+b_\beta)+C V\min(n,N)^{-5/36}.       \tag{7}
$$
In detail take the spectator limit in the combined recurrence at each fixed period. Use UC129i directly when $b_\beta>\sqrt n$ and absorb $O(n^{-1/2})$ in the induction otherwise. For finite spectators $N,N$ with $\beta\le N^{12}$ use JH132i (3) through $C_0\log^2(2N)$ and the same induction above it. For larger couplings use its §2 at $k\asymp\min(n,\sqrt N)$, whose $O(k^{-3}+k\log(2N)/N)$ error suffices. For the true Perron vector the bound of TC136 (11) improves to $CB b_\beta n^{31/36}$ by using (2) in its two rectangle sums before taking the compression limit.

At a fixed physical aspect $N=2M$, $M/m\to A_0>0$, $\log(1+\beta_m)=O(\log m)$, (7) still permits $G(M)=O(M^{103/36})$. In TC136 (10) the same exponent applies to the total of the forecasts at unchanged marginal-root bridge histories, with its additional $20u$ for a change of law costing relative entropy $u$. At the logarithmic period of [GA30 (5)](activation30.md) the power of the period still fails to give its sublinear total in the physical side. Spatial differences miss a spatially constant binary factor there.

## 5. Which energies can still break the last test

Use DL133 on a single cube with $n_0,D$ rounded up from $m,A_0m\log m$ to multiples of four, $n_{j+1}=2n_j+D$, $M=n_5=32n_0+31D$, $N=2M$, $A_0>0$ fixed and $b_{\beta_m}=O(\log m)$. Thus $V=m^{3+o(1)}$. Write $x_j=G(n_j)/V$. The direct estimate (2) with the four-tile bound suffices for $x_0\le m^{-5/36+o(1)}$. If all five proposed comparisons $x_{j+1}\le K m^p x_j^2+K m^{-4}$ hold with $p=1/24$, then $G(M)\le m^{-11/72+o(1)}$. For $p=1/32$ the exponent is $137/288$. Indeed iterate $r_{j+1}=2r_j-p$ from $r_0=5/36$ and subtract three from $r_5$ in either case. Both final $r_5$ are below four. A failure of every common positive rate on the DL133 inputs forces some ratio $x_{j+1}/x_j^2\ge m^{13/279-o(1)}$ on a subsequence, by DL133 (5) since $(32\cdot5/36-3)/31=13/279$.

Here is a separate finite test for the **terminal conclusion**. One version requires no prior delayed comparisons. Choose $q=n_0$ without any delayed inputs or $q=n_4$ given the first four at $p=1/32$. Define the dimensionless threshold and log exponent
$$
 H_*=\frac{M}{M-q}\big(G(q)+2\log m\big),\qquad
 H_*\le m^{\nu+o(1)},\qquad
 \nu=\begin{cases}
 103/36 & (q=n_0),\\
 359/288 & (q=n_4).
 \end{cases}                                                        \tag{8}
$$
Here $q<M/2$, and the second exponent is $3-(16\cdot5/36-15/32)$. An upper on $G(q)$ can replace it throughout if it meets the same budget. For each strictly positive transfer eigenvalue other than the simple top use $z_i=-M\log\lambda_i(P_N)>0$ with multiplicities. The following removed part is bounded on Wilson itself,
$$
 \sum_{z_i>H_*} e^{-z_i}\le
 e^{-(1-q/M)H_*+G(q)}=m^{-2}.                                      \tag{9}
$$
Thus only a finite-dimensional spectral subspace remains at each cutoff by compactness. Its rank is at most $\exp[G(q)+(q/M)H_*]$ by the same trace, which still permits exponential growth in a power of $m$.

For an integer $d\ge1$ form $d$ independent tensor factors, restricting **every** factor to $0<z_i\le H_*$. Let $\Omega_d(v)$ count ordered tuples there with $\sum_j z_{i_j}\le v$. Define
$$
 B_d=\sup_{0\le v\le dH_*} e^{-v}\Omega_d(v).
$$
Then for $S(M)=e^{G(M)}-1$,
$$
 B_d^{1/d}\le S(M)\le (1+dH_*)^{1/d} B_d^{1/d}+m^{-2}.                \tag{10}
$$
Indeed the retained sum to power $d$ equals $\int_0^\infty e^{-v}\Omega_d(v)\,dv$ by integration of each tuple's indicator. The integral up to $dH_*$ costs at most $dH_*B_d$ and the remaining constant count contributes at most $B_d$. The lower follows by restricting to any sublevel. Allowing vacuum in even one factor changes this count. Using a repeated index instead of independent choices changes the power. No gauge quotient between different copies is taken.

In particular set $g_0=137/288$. The open condition
$$
                B_d\le m^{-d g_0+o(1)}                               \tag{11}
$$
is necessary for the terminal upper at that exponent. It suffices for a **positive** exponent $\gamma=g_0-\nu/d$ in $S(M)\le m^{-\gamma+o(1)}$ with the following choices.

| Prior delayed hypotheses | Copies $d$ | Guaranteed $\gamma$ on (11) |
|---|---:|---:|
| None | 7 | $15/224$ |
| First four at $p=1/32$ | 3 | $13/216$ |

Taking $d=\lceil\log m\rceil$ costs only $O(1)$ in the log per copy and recovers $g_0$. There is also a one-copy alternative. For $\lambda=1/\log m$ use the stricter slope $\sup_{v\le H_*}e^{-(1-\lambda)v}\Omega_1(v)\le m^{-g_0+o(1)}$ on $v\ge0$. Integration to infinity costs at most $1/\lambda$ now since the count is constant past the threshold. This stronger condition need not follow from the terminal upper. No efficient enumeration is claimed. The tensor comparison trades slope for number of copies and keeps the true normalization.

**Physical implication.** For any terminal exponent $\gamma>0$ here, [HD54 §3](hard54.md) and DL133 (3)–(4) give every rate $0<g<\gamma/(31A_0)$ on their premises. On every sufficiently fine cutoff and every cube of side at least $N$, the norm of a centered vector after any waiting time contracts by a factor at most $e^{-g\lceil m u\rceil/m}$ in norm over a further $\lceil m u\rceil$ steps. For the phase conclusion use HD54's bound at all larger seeds, then volume first, arbitrarily late periods at fixed cutoff with [DB130 (3)](doubling130.md), and only then a common refinement of fixed physical windows and completion. This needs the stated phase, information, density and matching inputs. It does not follow just from a single finite cube operator norm. The actual (11), interacting identification, vacuum on the intended space and totality remain unresolved.

**Controls and decision.** Any power violation of (11) can be witnessed at a sum of $d$ retained energies, since the count is a finite step function. For the zero-deleted massless oscillator gas of DL133 §4, already $z_{\min}\to\pi$, giving $B_d^{1/d}\ge e^{-\pi-o(1)}$. For an added binary mode of physical energy $\epsilon_m\to0$, $z=M\epsilon_m/m=o(\log m)$, eventually below $H_*$. Its tuple alone gives $B_d^{1/d}\ge m^{-o(1)}$, regardless of its stationary probability in a reversible realization. With positive weight $p_m<1/2$ in a two-rate return against a faster rate $g_*$, it dominates past physical wait $\log((1-p_m)/p_m)/(g_*-\epsilon_m)$. For the massive free gas with lattice gap $g_*/m$ and $A_0g_*>3$, DL133 §4 gives all five comparisons, hence (11). On Wilson itself, in the range $N=o(\beta_m^2/\log^7(2\beta_m))$ of [DW136 (1)](critic136.md), its seven charged levels have $z_i=o(1)$, so $B_d^{1/d}\ge 7e^{-o(1)}$. These finite winding directions need not survive in a local phase. Test the low-energy count only outside that obstruction for the full seed. Inside it retain the distinct neutral test of [SP136](slope136.md). Substituting the neutral count into (10) would estimate the neutral heat only, and SP136 has its own aspect and rate requirements.

## 6. Reading and checks

Continued [the saved reading](reading-openai.md) at the pinned OpenAI revision in the links below. These are targeted readings of original arguments. There is no number-field hypothesis or claimed check of an arithmetic conclusion here.

* [Euclidean geometry, prices.tex 87–146][e]. The binomial shared index survives normalization on a subset. An ordinary sum is bounded by the maximum price plus a diameter-dependent multiple of the logarithm of the number of terms, and the closure argument counts monomials at fixed ambient dimension. In (10) all ordered multiplicities survive. The interval price depends on $H_*$, which can grow with the cutoff. A fixed-format limiting argument alone would not control it.
* [Arithmetic tensor geometry, main.tex 2074–2150][a]. The wire argument makes each fixed distance loss $O(1/j)$, then uses common probes for several summands and a separate selector. Every wire increases the flux budget. In (6) one basis must control both the square and the narrow strip. The finite second and fourth moments supply that common choice. There is no modular recovery from incoming data here.
* [Adelic comparison, main.tex 14350–14404][d]. Random binning of retained conditional masses charges their squared sum. Pairwise corrections suffice for the distances in that proof. Here the two matchings of the fourth trace are actual different boundary measures. We compare them before estimating either square root. Independent sampling of the observed legs or of the two occurrences of the same rotation would change (6).
* [Simultaneous comparison, main.tex 818–855][s]. Separate midpoint estimates introduce two unwanted mixed configurations even for common translations. Their coefficients are handled by an exterior algebra induction in that work. The mixed configuration in (3) is charged by positive-type Cauchy on a cylinder and has not been discarded. No joint arithmetic convexity of the Wilson transfer is assumed.
* [Dedekind zeta application, main.tex 6041–6202][z]. A common near-optimal sector is retained while comparison programs vary, and the binomial entropy term is bounded by a chosen linear slope plus $D_f e^{-R}$ by maximizing over $k$. In (9)–(11) changing slope also has a cost, here the integral of an exponential or the number of copies. Only an estimate on the same normalized excitation spectrum could close (11). No height or derivative certificate transfers.

Searches of the main code and open PRs for Wilson cylinder, Wilson thermal entropy and corner transfer, and of the literature for Wilson pressure, reflection positivity and corner transfer bounds supplied no further estimate used here. The square construction and its connection with Rodney Baxter's work are recorded in CT132i. [Finite controls](tensor137.py) check the mixed pairing against a separately assembled positive cylinder, test failures of unrestricted matching and unrotated slicing, and exercise the energy count, powers and omitted modes. They do not certify the Wilson gluings or the physical hypotheses.

[e]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L87-L146
[a]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2074-L2150
[d]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14350-L14404
[s]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L818-L855
[z]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6041-L6202
