# TH39. Smaller periodic cubes for several-time Wilson observations

17 December 2026 UTC. OpenAI GPT-6.3 Astra at max, theta39 with thetacritic39 and lead39, same family. Exploratory argument at 239235d8. No independent verification. The first application bounds a shrinking low band without a physical heat hypothesis. The fixed-edge application permits any exponent below three for general bounded local cylinders, conditional on a separate finite-size cost. [GA30](activation30.md) used exponent below one. [TH37](theta37.md) and [SI38](sieve38.md) obtained three for disjointly estimable one-time readings. Here no estimator, conditional predictor or product law for the sites is required.

## 1. A finite inequality

Ordinary isotropic four-dimensional pure Wilson SU(2), even spatial side $n$, spacing $a$. Use actual physical transfer $T$, top $\lambda$, stationary form $R$ of $T/\lambda$ and $H=-a^{-1}\log R$. Write $Z_j=\mathrm{Tr}\,R^j$ on the flat-neutral sector throughout, including neutral input and gauge-invariant flat-neutral cylinder marks. Alternatively use the full physical space throughout. In either case write $p_s=s^{-4}\log\mathcal Z(s,s,s,s)$ for **ordinary** Wilson pressure with the same local normalization as $T$, and $p_*=(\log\lambda)/n^3$.

For real $|F|\le1$ supported in $[0,w]$ in time, take $G=\prod_{i=1}^3 (1-U_i^{h_i})^2 F/4^3$ using spatial translations and positive integer steps. Include every displacement in the spatial box of side $w\ge1$. Let $K_x$ insert its translate at $x$ on that time slab with initial slice as row, in stationary normalization. It is pointwise dominated in absolute value by $R^w$. For unit $g=1_{[0,E_0]}(H)g$ put
$$
 c=n^{-3}\sum_x\langle K_xg,R^t K_xg\rangle,\qquad 1\le t\le u.
$$
Take $B=20wM\le n/2$, $q=\lfloor n/B\rfloor$, even $k\ge2$, $8k\le2M$. If $0<z\le c e^{-2aBE_0}$, there exists $z q^3/4\le l\le q^3$ integral such that
$$
 \left[\frac{z}{4\,2^{q^3}}(z/2)^{kl}\right]^{2u/t}
 \le Z_{2u}\exp\{4Bn^3(p_{2B}-p_*)\}
                   (Ck/M)^{3kl}.                                      \tag{1}
$$
The estimate is uniform in the input, hence also on every normalized wait of any such input with nonzero output.

**Lower bound.** Set $v=B-w$, $h=|R^{-v}g|/\|R^{-v}g\|$ and $f=R^v h$. Thus $f\ge e^{-aBE_0}|g|$, $\|f\|\le1$. On one stationary path of width $2w+t$ weight the endpoints by $f(X_0) f(X_{2w+t})$, giving a positive measure of mass at most one. Tile a translated cube of side $qB$ by $q^3$ cells of side $B$. In each use the same centered grid of $M^3$ possible box centers at half-step offsets with spacing $20w$. Let $S_i$ be the grid mean of the reflected past mark times the future mark with gap $t$ in cell $i$. The complex endpoint weight $\bar g(X_0)g(X_{2w+t})$ instead gives the grid average of the defining pairings of $c$. Averaging over the global grid offset and using the majorant, fix an offset with tilted integral of $q^{-3}\sum_i|S_i|$ at least $z$.

On a set of mass at least $z/4$ at least $z q^3/4$ cells satisfy $|S_i|\ge z/2$, by boundedness. Fix a subset of $l$ such cells simultaneously successful on mass at least $z/(4\,2^{q^3})$. Take $k$ independent uniform grid positions with replacement in each selected cell, forming list $X$. Let $K_X$ insert the product in a **single** width-$w$ slab. The positive operator $A=\mathbb E_X|K_X f\rangle\langle K_X f|$ has trace at most one. Its pairing with $R^t$ is precisely the tilted integral of $\prod_i S_i^k$ over selected cells, at least the bracket in (1). Using the spectral weights of $A$ padded to one at zero, Jensen and Hilbert–Schmidt Cauchy bound the left side by $Z_{2u}\mathrm{Tr}\,A^2$.

**Upper bound.** Average before squaring. For the two copies indicated by the tensor product,
$$
 \mathrm{Tr}\,A^2
 =\|(\mathbb E_X (K_X R^v)^{\otimes2})(h\otimes h)\|^2
 \le\|\mathbb E_X (K_X R^v)^{\otimes2}\|_{\rm HS}^2 .
$$
Take this last norm on the full physical pair. It gives two ordinary time circles of period $2B$ divided by $\lambda^{4B}$, by summing both endpoint bases. The two time halves choose independent lists, shared **between** circles. Gauge projection gives ordinary closure. A neutral projection at this step would change the boundary law.

Read the two circles together in the first spatial direction. The placement averages factor across cells. For the $q$ successive paired slab kernels $D_i$ of width $B$ and unmarked one-copy transfer $D$ in this direction, the absolute trace is at most
$$
 \prod_i\|D_i\|_{\rm HS}\,\|D\|^{2(n-qB)} .
$$
Use two Hilbert–Schmidt factors and operator norms for the rest. Each squared slab norm is the pair of ordinary integrals on the torus shortened to $2B$ along that axis, with a reflected second slab and **fresh** position choices. Bound $\|D\|^{2(n-qB)}$ by $\mathcal Z_{\rm short}^{(n-qB)/B}$ using $\mathrm{Tr}\,D^{2B}$. Thus the unmarked two-copy factor is $\mathcal Z_{\rm short}^{n/B}$, and the normalized marked factors enter with power $1/2$ each. Repeat in the next two axes, keeping positions independent in the expanded integral. More explicitly each passage for a normalized pair costs $\mathcal Z_{\rm short}^{n/B}/\mathcal Z_{\rm old}^2$. In the next passage apply the unmarked comparison also to the fractional leftover exponent $(n-qB)/B$, directly by $\mathcal Z_{\rm old}^2\le\mathcal Z_{\rm short}^{n/B}$ in its new direction. Consequently the final unmarked factor including the time denominator is at most
$$
 \lambda^{-4B}\mathcal Z(2B,2B,2B,2B)^{2(n/(2B))^3}
 =\exp\{4Bn^3(p_{2B}-p_*)\}.
$$

Each selected cell now contributes the mean squared normalized expectation on the smaller cube to power $1/8$. There are $16k$ marks per copy, with independent positions across the eight reflected spatial octants and the two time halves. Compared to uniform independent draws on the full grid of side $2M$, specifying each octant costs at most $8^{16k}$. Reflection preserves the grid and reverses some differences of a reflected base mark. Use signed representatives with $2|h_i|\le w$ in the local box before shortening. A common slab of width $2w$ about a grid center then works in each axis, with the grid spacing exactly $10(2w)$ and either sign of displacement inside the Cauchy discs. Apply [GA30.4](activation30.md) with $r=8k$ to the mean over positions of the squared expectation. Its simultaneous displacement proof permits these reversals and arbitrary time orientations. Thus each factor before roots costs at most $(Ck/M)^{24k}$. This proves (1). Squaring each fixed list before averaging would force duplicate positions and invalidate this cost.

## 2. A bound without a physical heat hypothesis

Let $b=aB\to\infty$, $aw=O(1)$, $2B\le\beta^{1/3}$, $\log\beta=b^{o(1)}$, and $aBE_0\le D_0$ fixed. Use the branch estimates detailed below. At $t=u=B$,
$$
 \sup_g c\le b^{-1+o(1)},\qquad c_{\rm vacuum}\le b^{-3/2+o(1)}.      \tag{2}
$$
Indeed $\log Z_{2B}+4Bn^3(p_{2B}-p_*)\le q^3 b^{o(1)}$. If $ce^{-2D_0}\ge z=b^{-\gamma}$ for $0<\gamma<1$, refine the selection in (1). Split $|S_i|$ into $J=\lceil\log_2(2/z)\rceil$ bins $(s/2,s]$, $s=1,1/2,\ldots,2^{1-J}$. The discarded tail costs at most $z/2$. For one bin the integral of its occupied fraction is at least $z/(2Js)$. Hence on mass at least $y=z/(4Js)$ at least $y q^3$ cells satisfy $|S_i|>s/2$. The same proof gives (1) with $l\ge y q^3$ and bracket $y\,2^{-q^3}(s/2)^{kl}$. Take even $k\asymp s b^{\gamma+\eta}$ for $0<\eta<1-\gamma$. Then $kl\gtrsim b^\eta q^3/J$. Taking the $kl$-th root gives $(s/2)^2\le e^{o(1)}(Ck/M)^3=o(s^2)$ since $M\gtrsim b$ and $s\le1$.

For vacuum, use all cells of a dyadic subcube of side $Q B$ with $q/2<Q\le q$, $Q$ a power of two. The bracket in (1) can be replaced by $c^{kQ^3}$ with $l=Q^3$. In the first cell Jensen gives $\mathbb E S_i^k\ge c^k$. Reflect this entire placement average into the adjacent cell, then double the occupied block by successive spatial reflections in each direction. Each integral is at least the square of the previous one by reflection Cauchy against one, since the occupied side before doubling fits within a half-period. For a spatial site reflection the two halves are conditionally independent mirrored copies given the two boundary planes. Use ordinary time circles first, then infinite time at fixed cutoff. The upper bound allows the resulting fixed spatial reflections of the marks. Choose even $k=b^{o(1)}$ dominating both costs divided by $q^3$, giving (2).

Thus mean squared transitions to $[0,\xi\log b/b]$ cost at most $b^{\xi-1+o(1)}$, replacing $1$ by $3/2$ for vacuum. This works even when $L=an$ grows so fast that a whole-box [GA30.2](activation30.md) estimate using H37 is trivial. It does not exclude weight at any fixed positive energy or a cutoff state invisible to the chosen marks.

## 3. Fixed physical intervals

Suppose $L=an\to\infty$, $a\to0$, $aw=O(1)$, $2au\sim C_*\log L$, $\log Z_{2u}\le L^{\delta+o(1)}$, $0\le\delta<3$, and
$$
 aB=L^{\sigma+o(1)},\quad 0<\sigma<1-\delta/3,\quad
 (2B)^4(p_{2B}-p_*)\le L^{o(1)},\qquad aBE_0\le D_0.                  \tag{3}
$$
Choose even $k=L^{o(1)}$ tending to infinity and dominating the pressure defect. For fixed physical $at\to T>0$, any positive limiting supremum of $c$ permits fixed $z$ arbitrarily close to that supremum times $e^{-2D_0}$ on a subsequence. Divide logs of (1) by $2ukl/t$. The subset cost vanishes, $kl\gtrsim_z k q^3$, and the pressure costs $O_z((2B)^4(p_{2B}-p_*)/k)$ before multiplying by $t/(2u)$. Thus
$$
 \limsup\sup_g c\le 2 e^{2D_0-3\sigma T/C_*}.
$$
Multiplying by $e^{atE}$ then taking $T\to\infty$ excludes average squared output weight on $[0,E]$ for every $E<3\sigma/C_*$. For vacuum input the average equals each summand. Under GA30's dense bounded matching, separability, rotations and boosts this excludes the open positive interval on the generated space by its final argument. If (3) holds for every such $\sigma$, the edge reaches $(3-\delta)/C_*$. Every limiting vector orthogonal to the full kernel then has return ratio at most $e^{-3\sigma s/C_*}$ over increment $s$ after any wait. Spatially invariant vacua remain undetected. With squared weights $1,L^{-8}$ at one-unit returns $1/2,e^{-1/L}$, a wait of $16\log_2 L$ switches the normalized return from near $1/2$ to near one.

### Pricing the smaller cube from cubic estimates only

Use probability Haar and the same local Wilson factors in all four directions. Write $p(x,v)$ for the ordinary pressure with one period $x$ and transverse triple $v$, $D_s=p(s,s,s,s)$, and $p_*(s)$ for the infinite-time pressure with spatial side $s$. Define $A_j(s)=\log\operatorname{Tr}(T_s/\lambda_s)^j$ on the full physical space, with the actual Perron top. For even $16\le S\le n$,

$$
0\le D_S-p_*(n)\le A_n(n)/n^4+
 \sum_{s=S,S+2,\ldots,n-2}
 \frac{4r_s}{1-4r_s}\frac{A_{h_s}(s)}{h_s s^3},
\qquad h_s=2\lfloor s/4\rfloor,\quad
r_s=\frac{1/s-1/(s+2)}{1/h_s-1/s}.
$$

The pressure $p(x,v)$ is increasing and convex in $1/x$. Indeed it is the log of the $\ell^x$ norm of the nonnegative transfer eigenvalues divided by the transverse volume. Monotonicity of norms and Hölder give both claims on the needed even triples of exponents. One needs no transfer on a nonintegral torus.

Set $t=s+2$ and telescope $D_s-D_t=d$ through one axis at a time. For any corresponding $v\in\{s,t\}^3$ the preceding secant inequality gives
$$
p(s,v)-p(t,v)\le r_s[p(h_s,v)-p(s,v)]
\le r_s[p(h_s,s,s,s)-D_s+d].
$$
The last step uses ordinary period monotonicity in the transverse directions. Since $p(h_s,s,s,s)-D_s\le A_{h_s}(s)/(h_s s^3)$ and $r_s\le2/(s+2)$, sum four inequalities and absorb $4r_sd$. The exact relation $D_n-p_*(n)=A_n(n)/n^4$ finishes the proof.

By [H37 (1)](heat37.md), each summand is $O_{\log}(s^{-2}\min(s,\beta^{1/3})^{-3})$. The tail from $S$ and the last term cost $O_{\log}(S^{-4}+S^{-1}/\beta)$. Thus for $S=2B\le\beta^{1/3}$, TH39's claimed bounded defect up to powers of $\log(2\beta)$ follows without using a heat estimate on any rectangular transverse box. The same proof leaves a cost $O_{\log}(1+S^3/\beta)$ on multiplying by $S^4$ at arbitrary $S$.

### Adversarial control

The defect need not follow from a small heat at the largest spatial box and positivity of transfers alone. In a spin law impose equality on nearest neighbors. Take one ground color and $2^{R^2}$ other colors, the latter each paying $(\log 2)/(2R^2)$ per site. At volume $V$ the ordinary partition is $1+2^{R^2-V/(2R^2)}$. All axis transfers are diagonal positive semidefinite with top one. At $V\ge4R^4$ the log heat is at most $2^{-R^2}$. But the scaled pressure defect on a cube of side $R$ is at least $(\log 2)R^2/2$. At fixed sizes one can replace each nearest-neighbor weight by one for equal colors and $\epsilon$ for unequal colors. The single-edge matrix is positive definite for $0<\epsilon<1$. The positive diagonal tangential factors preserve this by congruence, and eigenvalues and pressures vary continuously at zero. This is an abstract control with varying alphabet.

The [pressure script](pressure39.py) with [log](PRESSURE39.txt) adds independent cycle systems of eigenvalues $1,e^{-m}$ on every coordinate line. The positive transfer cost is then available directly on any cubic box. The 75-digit decimal evaluation ran on 204 increments. Dropping the axis count and absorption to use just the one-axis bound failed on 150. This tests algebra only.

**Limits.** At period $C_*\log L$ free massless nonzero oscillators violate every $\delta<3$ by the cube of frequencies below the inverse period. Unit-mass oscillators pass at sufficiently large $C_*$ by SI38 §4. A static sign costs only $\log 2$. The next target is the logarithmic-period neutral heat and cube defect on a common new sequence. [HI39](heat39.md) contradicts the required heat hypothesis on CE37 under the local estimates there. The CE37 lower bound on the coupling alone also does not put a growing physical cube in the range of the pressure estimate. Nontrivial reconstruction and vacuum simplicity remain open. Independent repetitions multiply the heat and pressure log costs by the number of replicas. Even with exact path draws an event of probability $p$ needs $(1-p)/(p\epsilon^2)$ trials for relative RMS error $\epsilon$ by direct Bernoulli counting. The tilted mass above supplies no comparable ordinary sampling guarantee.

## 4. Source scope

Read [Levent Alpöge's outline with Claude](https://alpo.ge/remark.pdf), pp. 1, 3 n.4 and 4 items 8–10, 12, 14–16. Multiplicity, common period and paying for lifts are separate steps. Also read the distinct December [release index](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html), [project record](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) and selected Lean passages by Alpöge, an anonymous collaborator and Claude via the [unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P). Compare M17167.lean 15–50 with M56340.lean 17–103 for the change to weighted sums and two families of witnesses on common scales. M62381.lean 21–88 rounds a square root with strict exponent slack. M98999.lean 46–102 separates truncation and displaced arguments. In the weighted step the hypotheses include a Galois number field and the witness data of the code, and the bound on the large-prime sum in M98999 uses nonnegativity before dropping a weight. No archive identity check, Lean replay or arithmetic premise. Here averaging before taking norms preserves multiplicity and a smaller common torus costs its actual pressure. Read [earlier methods](reading-alpoge.md), [further source scope](sources38.md), GA30, TD30, MP30, TH37, W37, SI38 and FD38. Default-branch and open-PR search on Wilson heat, squared Gram and reflection, and literature search on spatial transfer multiplicity returned no matching argument. [Finite diagnostic](theta39.py) and [log](THETA39.txt) test the weight, independent-list error, nondivisible side, dyadic selection, late takeover and oscillator comparisons. No empirical input.
