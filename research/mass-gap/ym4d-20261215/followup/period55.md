# PE55. One auxiliary path for the entire inner time history

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-period55. Same-lineage exploratory argument at [68d80243](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/68d8024363fa2fbcffff56325a72e8c7a716a4b7). No formal or independent verification, empirical input or framework axiom.

The bridge below prices each further step by **spatial pressure**. It allows a nonconstant low-energy boundary vector in the true finite-volume transfer. The same vector works for every duration and every reading in a half-side spatial box. This permits the subcubic test of [PX51](prefix51.md) on the volume-first law of [MA54](match54.md) and an upper using only the recorded part of the transfer. Neither upper at a nontrivial matching is proved.

## 1. A single extension, including both ends

Use any translation-invariant Gibbs probability $\mu$ at fixed $0<\beta<\infty$ for isotropic four-dimensional pure Wilson SU(2), probability Haar and half trace. Write $p$ for infinite-volume log partition per site. Fix even $s\ge8$. On its periodic spatial cube let $P_s$ be the stationary time law, $\pi$ its spatial slice distribution, $R$ the physical transfer in stationary coordinates divided by its true top $\lambda_s$. Include **all** temporal links in every transition. The raw path has a Markov description on spatial rows $X_i$ with temporal links as transition data. The one-step joint kernel for the next row and data has continuous strictly positive Haar density, bounded above and below at fixed $s,\beta$, by the Wilson weights and Perron vector. Marginalizing the data gives the physical transition on invariant functions. Put
$$
 d_s=\log\lambda_s-s^3p,\qquad
 0\le d_s\le 14s^{-1}\log Z_{s/2}(s),\qquad Z_j(s)=\operatorname{Tr}R^j .       \tag{1}
$$
Indeed use the secants of [MX46 §1](mixcritic46.md). The pressure $p_*$ at periods $(s/2,s,s,s)$ exceeds that with infinite time and spatial side $s$ by $2s^{-4}\log Z_{s/2}(s)$. Extend one spatial coordinate at a time from $s$ to infinity. The deficit from $p_*$ at most doubles, by convexity in inverse side and the bound $p_*$ at the shortened side $s/2$. Subtract the initial deficit from the final bound.

Take all links strictly inside a spatial box of side $b=s/2$ throughout time. There is a stationary path law $\widehat\mu$ on the auxiliary cube reproducing the **entire process** on those links under $\mu$. It can be chosen gauge and flat invariant. Write $l^2=d\widehat\mu_0/d\pi$, $l\ge0$, $\|l\|_2=1$. For every integer $t\ge1$, on the full segment $[0,t]$,
$$
 D(\widehat\mu_{[0,t]}\Vert l(X_0)^2 P_s)
 =D(\widehat\mu_{[0,t]}\Vert l(X_0)l(X_t)P_s)
 =D(\widehat\mu_{[0,t]}\Vert l(X_t)^2P_s)\le t d_s .                \tag{2}
$$
Here $D(P\Vert Q)=\int\log(dP/dQ)\,dP$ even for a subprobability $Q$. In particular $\langle l,R^t l\rangle\ge e^{-td_s}$. The extension need not be Markov or Gibbs. It is a comparison law. No identification of $P_s$ with $\mu$ is used.

**Spatial tiling.** For the inner record through $N$ steps,
$$
 D(\mu_{\rm in,[0,N]}\Vert P_{s,\rm in,[0,N]})\le (N+1)d_s+C_{s,\beta}.          \tag{3}
$$
Take a bounded real log test $g$ on the record. Average over vertex gauges before exponentiating, preserving the mean and only decreasing the reference exponential moment. Tile a large ordinary four-torus of side $B$ divisible by $s,N+1$ with one translate of $g/8$ per $b^3\times(N+1)$ cell. The time copies have one free transition between them. Jensen under $\mu$ bounds the log moment of the product of exponentials below by $B^4\mu(g)/(s^3(N+1))$. Comparison to the large torus costs $O_\beta(B^3)$ in this log moment by the DLR conditional law, cutting the $O(B^3)$ boundary plaquettes, with links indexed by initial vertices. Keep all marks off the wrap. Equivalently drop boundary cells and restore them at cost $O_{g,N,s}(B^3)$.

In each spatial direction write the unnormalized marked integral as a trace of $B/b$ slab kernels. Bound it by their Hilbert–Schmidt norms multiplied together, using Schatten Hölder and $B/b\ge2$. Each square is an integral at period $2b=s$ with the actual slab and its reflected copy, by site reflection and splitting tangential weights. Repeat in the remaining two directions. The result is bounded by the power $(B/s)^3$ of the auxiliary marked integral with eight spatial images per time cell. Hölder on the eight images and spatial reflection reduce this to **one** image with $g$ in each cell. No independent sampling of the images occurs.

The auxiliary unmarked partition at time $B$ is $\lambda_s^B Z_B(s)$. Its marked version divided by $\lambda_s^B$ is bounded by
$$
 \big(C'_{s,\beta}\,E_{P_s}e^g\big)^{B/(N+1)}.
$$
Indeed the free transition between each two segments has density at most $C'_{s,\beta}$ against $\pi$, and replacing these cyclic transitions by independent $\pi$ starts separates the segments. Dividing by the original large partition and sending $B\to\infty$ gives (3) by entropy duality, $C_{s,\beta}=\log C'_{s,\beta}$. The constant can be huge. It is removed at fixed cutoff.

**Keeping a common path.** Reweight the auxiliary stationary path by the inner segment density from (3). This law $Q_N$ retains all original conditional distributions given the recorded trajectory. Its full segment entropy is exactly the left side of (3). Average the shifts with origins $0,\ldots,N-1$ and take a weak subsequential limit on the compact path space. The limit is stationary and matches every finite inner interval. Gauge and flat invariance hold by averaging $Q_N$ if needed. A flat sign acts by a vertex gauge on the inner process.

For any fixed $t$, let $K_t$ generate $t$ transitions including their data from the first row. For a segment law $Q$, the conditional entropy $D(Q\Vert Q_0K_t)$ is convex and lower semicontinuous, by the continuous kernel and the variational formula. For the $N-t+1$ interior origins, sum these conditional entropies under $Q_N$. The chain rule and conditioning on all preceding data bound the sum by $t$ times (3), since each transition occurs at most $t$ times. Dropping the final $t-1$ origins before averaging has no effect on the limit. Thus $D(\widehat\mu_{[0,t]}\Vert\widehat\mu_0K_t)\le td_s$ for all $t$ on **one** law. At $t=1$ projection to the next row and the bounded transition density give finite $D(\widehat\mu_0\Vert\pi)$. The two endpoint log densities are integrable with equal means. Subtraction gives (2).

## 2. Loss and the information carried by the observed columns

For any inner time-zero real bounded gauge invariant $f$ define $W_\mu=\tfrac12 E_\mu|f(X_0)-f(X_t)|^2$. On the MA54 time completion this is the loss $\langle f,(I-R_\mu^t)f\rangle$. Multiplication by $l$ gives an exact isometry from this inner slice into the auxiliary space, and
$$
 \left|\sqrt{W_\mu}-\sqrt{\langle lf,(I-R^t)lf\rangle_\pi}\right|
       \le \|f\|_\infty\sqrt{2td_s}.                              \tag{4}
$$
Compare the two endpoint differences in the square-root densities. For the term at endpoint $i$ use the Hellinger norm of $\sqrt{d\widehat\mu}-l(X_i)\sqrt{dP_s}$, at most $\sqrt{td_s}$ by (2) and Jensen for log. Then use the triangle inequality. This also indicates the cost when the surviving signal is tiny. The isometry need not intertwine powers. In particular (4) alone cannot propagate a relative estimate from short waits to arbitrarily long ones.

### Approximate translations and the fixed momentum interval

For the MA54 law with $s\ge32$ shrink the inner box to the central spatial box of side $s/4$. There is a choice of the common extension with
$$
               \|V_y l-l\|_2\le \pi |y|_1/(2h),\qquad
                   h=\lfloor s/16\rfloor ,                         \tag{4a}
$$
where $V_y$ translates by $y$ links. On each coordinate take $b(j)=h^{-1/2}\cos(\pi j/(2h))$ for $|j|\le h$ and zero elsewhere, extended periodically. Put $B(z)=\prod_i b(z_i)$. Average spatial translates of the extension with weights $B(z)^2$. Every translated law matches the original inner process on the smaller box by translation invariance of $\mu$. The initial-row conditional entropy bound in (2) survives by convexity and translation symmetry of the reference transitions. Time stationarity then gives the other two equalities for the new $l$. If $l_0$ was the old vector, $l=(\sum_z B(z)^2(V_z l_0)^2)^{1/2}$. Apply the reverse triangle inequality in the index $z$ pointwise and integrate to bound $\|V_y l-l\|_2$ by $\|B(\cdot-y)-B\|_{\ell^2}$. Here $\sum b^2=1$ and $\sum_j|b(j+1)-b(j)|^2=2-2\cos(\pi/(2h))$, by the Dirichlet recurrence. Telescoping proves (4a).

Take gauge-invariant future marks $F,G$ bounded in modulus by one with durations at most $w$, padding with empty steps. Write $K_F,K_G$ for their stationary insertion operators from the initial row, with the true auxiliary Perron division. Their norms are at most one by domination by $R^w$. For any separation $t\ge0$ with $2w+t\ge1$, if $F,G$ and the translated $G$ fit in the smaller box, then
$$
\left|\langle [F],R_\mu^t V_y[G]\rangle-
       \langle K_F l,R^t V_y K_G l\rangle_\pi\right|
 \le \sqrt{2(2w+t)d_s}+\pi |y|_1/(2h).                            \tag{4b}
$$
Indeed apply Pinsker to (2) with the missing mass of the comparison measure at a separate outcome and the test zero there. Reflection identifies the comparison integral with the auxiliary pairing with $K_{V_yG}l=V_y K_G V_{-y}l$ on the right. Now use (4a). This controls both orders and arbitrary linear combinations by their coefficient costs. For equal outer marks and zero shift, subtract the two estimates at $2v$ and $2v+L$ to price the loss after waiting $v$. The error can dominate a small surviving loss.

In the notation of §3 take $m d_s\to0$, e.g. $\log Z_{s/2}(s)=o(S)$ by (1). Then the right side of (4b) vanishes for **each fixed physical** support, separation and offset, including vanishing offsets. Consequently the stationary sector estimate [MW54 (5)](modulated54.md) on these auxiliary cubes would suffice for its positive edge on the MA54 matched completion, given MW54 §1's continuum support and regularity hypotheses. Indeed (4b) transfers all the fixed mixed moments of $R^L,V$ on the vectors $K_F l$ required by MW54 §2 for $L/m\to\ell>0$. They are flat neutral, so one may restrict the sector estimate to that subspace. One-link continuity follows from the same bound and matching. The limit of each initial norm is the full reflected norm. No estimate on $\|l-1\|$ is required and no claim about the spatial characters of the original finite Gibbs restriction is used. The pressure and sector bounds are still open. Neither excludes another invariant.

### The recorded columns

For a finite randomized array in $[0,w]$ with gauge-invariant outcome probabilities supported in the inner box, let $K_a$ be the auxiliary transition weighted by the conditional probability of array outcome $a$. The initial row is the input argument, so $\sum_a K_a=R^w$. Use its independent private randomization on the reflected copy, with empty separation $u\ge1$. Define
$$
 f_a=K_a l,\quad f=R^w l,\quad r=\|f\|_2,\quad q_a=\langle f_a,f\rangle/r^2,
 \quad Q_{ab}=\langle f_a,R^u f_b\rangle,\quad
 C_u(l)=\sum_{a,b}\frac{Q_{ab}^2}{q_a q_b}.                         \tag{5}
$$
Omit zero outcomes. $Q$ is the image of the middle measure in (2), with mass $z=\langle l,R^{2w+u}l\rangle$. Let $I_\mu$ denote the actual array mutual information on the original law. Then
$$
 I_\mu\le 2(2w+u)d_s+\log C_u(l),\qquad
 z^2\le C_u(l)\le r^4\operatorname{Tr}(\Pi_0R^{2u}) .                \tag{6}
$$
The last projection averages flat signs. For the first inequality use the product reference $q\otimes q$, twice the relative entropy to $Q$ and Jensen on $Q^2/(q\otimes q)$ divided by the actual probability. For the second, the operator with columns $f_a/\sqrt{q_a}$ has norm at most $r$ by weighted Cauchy with pointwise probabilities $f_a/f$. All columns are gauge invariant and neutral since the spatial flat signs act as gauges on this box. Raw channels can first be averaged independently over the vertex gauges of the two disjoint records by gauge invariance of both path measures. Without this qualification the column claim could already fail for a sign of one link at $w=0$. Apply the Hilbert–Schmidt ideal bound to the matrix in (5). The lower bound follows by Cauchy. This saves all independent unobserved stationary factors when $l$ is constant on them. For a sufficient test without knowing $l$, take the supremum over nonnegative unit neutral vectors with $\langle l,Rl\rangle\ge e^{-d_s}$. Such a supremum can lose that saving.

## 3. Positive-band estimate at a common period

Use a volume-first MA54 law at each cutoff, with the axial and swap symmetries and positivities. Let $a=1/m$, $m$ dyadic tending to infinity, $S=s/m\to\infty$, $T=2u/m\sim C_*\log S$ for some $0<C_*<\infty$. Take
$$
                        (S/\log S)^2=o(m).                          \tag{7}
$$
One can instead take the cutoff limit at each fixed large $S$ and then send $S$ to infinity. Let $F$ be a real gauge invariant with $|F|\le1/2$, fixed physical spatial support and times in $[b_0,W-b_0]$, $b_0>0$, $W$ a fixed positive integer. Use $w=mW$. With $H=-m\log R_\mu$, $v=[F]$ and any fixed smooth $0\le\chi\le1$ supported compactly in $(0,E)$,
$$
 \langle v,\chi(H)v\rangle\ge\sigma>0
 \quad\Longrightarrow\quad
 2(2w+u)d_s+\log C_u(l)\ \ge\ c_\sigma (S/\log S)^3 e^{-ET} .        \tag{8}
$$
The array uses signs with means $F_i$ translated over a cubic grid in an inner cube of side $S/4$ and pitch $D=\kappa\log S$ in physical units, rounded to the lattice, with a sufficiently large fixed $\kappa$. Give every sign its own private coin. Fixed buffers allow a possible zero spectral value of $R_\mu$ to be discarded. No convergence at increasing times occurs in the premise.

**Cost of the earlier signs.** Here are details adapting [PX51 §§3–5](prefix51.md). The absence of finite-volume reflection error together with a second interpolation on the real mesh permits (7). For the current sign $X_i$ let $p_i=E[X_i\mid X_{<i}]$ in lexicographic order. Denote its mark after averaging the private coins by $P_i$, with $p=[P_i]$. We need $|\langle p,\chi(H)v_i\rangle|=o(1)$ uniformly in sites, with $v_i=[F_i]$.

Translate the current site to the origin. The earlier sites fall in $x<0$, $x=0,y<0$, $x=y=0,z<0$. Expand the bounded prediction in Walsh monomials of the last two groups only. Coefficients are bounded functions of the first group by fair averaging over the Boolean indices. There are at most $2^M$ terms, $M=O((S/D)^2)$. After coin averaging and time reflection each term is a product $B$ of three unit-bounded readings of the respective groups in $[-W,0]$.

On the real time mesh $|v'|\le d=2^{-96}D$ consider $C_B(v')=E_\mu[B\,U_0^{mv'}F_i]$. Against any coefficients of absolute sum at most one annihilating polynomials of degree $<k$, the pairing with $C_B$ costs at most $[2(16d/D)^k]^{1/8}$. Indeed combine the shifted copies of $F_i$ with these coefficients first. Apply reflection Cauchy successively at $t+x=-D/8$, $t+y=-D/4$, $t+z=-D/2$, with integral lattice offsets after rounding. At each cut discard the next group and its previous images. A reflection at $t+x_j=-c$ sends time to $-c-x_j$ and preserves later coordinates. The retained centers have $x_j=0$ with the original fixed support error. Thus every discarded group lies strictly on the negative side and all retained ones on the positive side for large $D$. Of the eight remaining marks only the original lies near zero in time. Freeze all others. They lie at times $\le-D/8+O(1)$. The time transfer in the empty gap gives a holomorphic continuation of the original displacement bounded by one on $|z|\le D/16$. Taylor subtraction proves the estimate. This argument uses exact positivity in all three planes, obtained also for plus signs by axial reflection.

Put $K=\lfloor md/10\rfloor$. Duality in the finite sup norm gives approximants of degree $k-1$ with grid error $\le2\cdot 2^{-11k}$ for $1\le k\le K$. Successive differences of degree $k$ have grid bound $4\cdot2^{-11k}$. To pass to $|z|\le2d$, use $k+1$ almost equally spaced lattice nodes in $[-d,d]$, separation at least $d/k$. The sum of absolute Lagrange weights is at most $(3k)^k2^k/k!\le(6e)^k$. Hence the last polynomial is bounded by an absolute constant on this disk. Summing over the Walsh expansion yields a single polynomial $P$ for
$C(v')=E_\mu[(\theta P_i)U_0^{mv'}F_i]$, with disk bound $e^{O(1+M)}$ and mesh error $e^{O(1+M)-c m d}$.

Two chronological continuations in variables $z$ and $-2W-z$ are the reflected pairings
$$
 C_+(z)=\langle p,e^{-zH}v_i\rangle,\qquad
 C_-(z)=\langle v_i^-,e^{(z+2W)H}p^-\rangle ,
$$
where the minus vectors are the classes of the corresponding marks reflected and then advanced by $W$. In their respective variables they agree on the positive mesh and are bounded by one for real part $\ge-b_0/2$. This follows by spending the time buffers on the two predictions.

Here a first-derivative bound to interpolate the mesh would lose the exponential precision. Put $r_0=d/32$. In either chronological variable interpolate the error on $[r_0,3r_0]$ from $k+1$ almost equally spaced mesh points in $[1.9r_0,2.1r_0]$, $k=\lfloor c_1 m r_0\rfloor$. With small fixed $c_1$ their separation is at least $r_0/(10k)$, giving Lagrange cost at most $(22e)^k$. The Cauchy interpolation remainder on the circle about $2r_0$ of radius $1.6r_0$ costs at most $C e^{O(1+M)}(1.1/1.5)^{k+1}$ by the product of node distances. The two estimates give real segment error $e^{O(1+M)-c_2 m r_0}$.

For precision, on the vertical through $2r_0$ to heights $\pm r_0/2$ the same estimate holds with smaller $c_2$. Apply the maximum principle to log modulus on the two rectangles of width $2r_0$ above and below the segment, height $r_0$, using the harmonic lower barrier
$\sin(\pi(x-r_0)/(2r_0))\sinh(\pi(r_0-|y|)/(2r_0))/\sinh(\pi/2)$
on each. Propagate from that vertical to $x=0$, $|y|\le r_0/4$, on $[-b_0/4,2r_0]\times[-r_0/2,r_0/2]$ with barrier
$\cos(\pi y/r_0)\sinh(\pi(x+b_0/4)/r_0)/\sinh(\pi(2r_0+b_0/4)/r_0)$.
This retains at least $c_{b_0}/r_0$ of the saving. The error is $e^{O(1+M)-c_3m}=o(1)$ by (7), on **both** verticals $0,-2W$ in the original variable.

On the intervening rectangle $|y|\le r_0/4$, bound $\log |P|$ by $\log2$ plus $O(1+M)$ times
$\cos(\alpha(x+W))\cosh(\alpha y)/(\cos(\alpha W)\cosh(\alpha r_0/4))$, $\alpha=\pi/(4W)$. Thus $|P|\le3$ for $|y|\le r_0/8$ by choosing $\kappa$ large. For $\chi(h)=\int k(t)e^{-ith}dt$, integrate $P(z) k(-iz)$ up the vertical at zero and shift it to $-2W$, truncating at these heights. The inverse transform is Schwartz on every horizontal line uniformly at bounded heights. The horizontal errors vanish. Replacing $P$ by the respective chronological expressions on the two verticals now costs $o(1)$. The integral at $-2W$ vanishes after restoring the tails, by $\int k(t+2iW)e^{ith}dt=e^{2Wh}\chi(-h)=0$ for $h\ge0$. This proves the required projection bound.

**Common return.** For the second sign array $Y$ reflected across the gap and $h_i(X)=X_i-p_i(X_{<i})$, reflection gives
$$
 E[h_i(X)h_i(Y)] = \langle v_i-p,R_\mu^u(v_i-p)\rangle\ge e^{-TE/2}\sigma/4
$$
by Cauchy in the filtered form. By the binary entropy second derivative,
$2I(X_i;Y\mid X_{<i})\ge E|E[h_i(X)\mid X_{<i},Y]|^2\ge |E[h_i(X)h_i(Y)]|^2$, since $E h_i(Y)^2\le1$. Sum over $N\asymp(S/D)^3$ sites and use (6). This proves (8). The symbols for signs here are independent of the earlier use of $X_i$ for raw rows.

## 4. Implications, controls and costs

* For each generating word suppose the left of (8) is bounded above by $S^{\delta+o(1)}$ with a common $0\le\delta<3$. The ordinary bound $\log Z_{2u}(s)\le S^{\delta+o(1)}$ suffices by (1),(6) and $2u<s/2$ eventually. Use either (7) or the iterated order above, with matching of buffered Grams and constant pairings on the chosen law and totality of the bounded words. Passing the filter by polynomial approximation in $e^{-H}$ at fixed positive times excludes all positive energies below $(3-\delta)/C_*$. Indeed below this threshold the power in (8) beats the upper, even with arbitrarily small fixed $\sigma$. Thus the matched complement of the **whole** kernel contracts by at least the factor $e^{-\tau(3-\delta)/C_*}$ in norm over any increment $\tau>0$ after every wait. No low-band overlap bound uniform in the word is needed. The ordinary heat version also allows the neutral heat with the additive $\log 8$ price of [MX46](mixcritic46.md).
* For simplicity use the **iterated** order and a separate one-sign test per generating word. It suffices that $2(2w+u)d_s+\log C_u(l)\to0$ in upper limit, first refining at fixed $S$ and fixed physical gap $T(S)/2$, then $S\to\infty$ with $T(S)\to\infty$. The centered reflected covariance of this word tends to zero by (6) and Pinsker applied to the actual product of marginals. In the matched limit this covariance dominates its extra static squared projection. A simultaneous growing delay can give a false pass for a collapsing energy. For example the sign energy $1/\sqrt{\log S}$ looks static at every fixed delay and decays at $\log S$. This test requires no claim about the stationary cube vacuum becoming the chosen Gibbs phase.
* For a genuinely gapless control use the free massless scalar of [AW54 §5](angular54.md), with half the sine of a compact smooth future smearing whose one-particle transform is nonzero near zero. The Gaussian exponential identity gives nonzero one-particle weight on every sufficiently low open shell. The infinite-array **lower** in §3 uses only reflections and normalized propagation, hence forces mutual information above every proposed subcubic power at $C_*\log S$ in the iterated limit. There is no need to normalize a massless torus zero oscillator. For a finite transfer control take $N$ independent fair signs with physical energy $a_0$, each observed with mean $\rho$ times the sign and with fresh observation coins. At $l=1,w=0$ one has $C_u=(1+\rho^4e^{-a_0T})^N$. This is bounded for $N\le S^3$ and $a_0C_*>3$. Adding arbitrary unobserved independent fields multiplies the full heat but leaves (5) unchanged. A visible static fair bit adds $\log(1+\rho^4)$ to the log, defeating the single-bit simplicity test alone. A tiny fixed coefficient of a light observation can delay its detection arbitrarily.
* A segment under $Q/z$ takes one tilted path of $2w+u$ steps with both endpoint weights and true private coins. Given exact $q,z$, two **independent** such paths with outcomes $A,B$ and $A',B'$ give the unbiased score $z^2 1_{A=A',B=B'}/(q_A q_B)$ for $C_u$. Each outcome has probability at least $4^{-N}$ conditional on the field inside an array by the mean bound. Thus $q_a\ge4^{-N}$ and the variance is at most $16^N C_u$. For relative error $\varepsilon$ and failure probability $\eta$, $\lceil16^N/(C_u\varepsilon^2\eta)\rceil$ independent pairs suffice by Chebyshev, replacing $C_u$ below by $e^{-2(2w+u)d_s}$ if necessary. Reusing a path changes the expectation. Rejection for $k$ specified prefix signs takes between $(4/3)^k$ and $4^k$ independent trials in mean. Neither the common extension, exact integrated entries, normalized sampling nor the pressure is given an efficient algorithm. The spatial images in (3) use a single torus integral. They supply no independent samples.

## 5. Source boundaries and next estimate

[Levent Alpöge’s original remark with Claude](https://alpo.ge/remark.pdf), p. 1 and p. 4 items 7–10, 12, 14–16, proposes a Stepanov multiplicity from about $\sqrt X$ successive theta lifts between definite unitary groups. It separates a norm, level and divisibility calculation from identifying a Bessel period independent of the Hecke characters by a seesaw, and from additional integral averaging and near orthogonality of columns. Page 3 footnote 4 qualifies the outline. The Wilson comparison keeps every column on a single normalized path law. Its multiplication cost is paid before passing to the thermodynamic limit. There is no arithmetic divisibility or character independence hypothesis in that proof.

Separately, the [December Alpöge–Anonymous–Claude distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) gives fourteen archive parts. [Andrew Sutherland’s project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), opening, whole build and ExtendedRiemannHypothesisProvedB, reports its checks. Line references below are direct reads of the **unofficial** Deicyde mirror at e4d4ff2f. No tarball comparison, local Lean replay or independent arithmetic conclusion.

* [M77734][mult] w564037 lines 50–56, 84–112, 132–154 obtains two scale witnesses after putting their exponents under one bound, chooses $N=\lceil T'^c\rceil$ in the enlarged scale, and uses the **same** indexed family $X$ and hypothesis hX in three calls, lines 139–142. The two output costs are covered by a maximum in line 154. [M71675][hyp] lines 18–48 require one rational candidate satisfying the metric bound and the weighted ideal constraint simultaneously. Lines 105–107 assemble six antecedents of the implication to the displaced estimate.
* [M56340][square] w621260 lines 18–34 uses w564037 in a cutoff sum at scale $m^2$ with error $C\ell^{2c+8}/m$. Lines 77–103 choose both families before comparing. [M62381][move] lines 21–48, 85–100 allow $0<\delta<1/2$ and $m=\lceil\sqrt x\rceil$, enclosing the displaced scale between $qx(1-x^{-\delta})$ and $qx$. [M29208][share] lines 18–39, 50–58 distinguishes the finite-subset and displaced-cutoff bounds and defines unramified Frobenius shares. These are proof-local premises and steps. [LT54 §6](lift54.md) treats their further tail comparison separately. Selecting an auxiliary vector afresh for each output could destroy the Gram bound in (6). The shared extension above avoids that failure without importing an arithmetic theorem.

Compared [Marek Biskup and Roman Kotecký, Theorem 2.4](https://www.math.ucla.edu/~biskup/PDFs/private/2006-2007/Biskup-Kotecky-CMP06.pdf#page=6) on disseminated event probabilities. Here a spatial trace bound, time concatenation and conditioning produce (2). Reused [MX46](mixcritic46.md), [ET41](et41.md), [PX51](prefix51.md), [MA54](match54.md) and [the earlier separate readings](reading-alpoge.md). Additional default-branch and open PR connector searches for “Wilson variational pressure”, “Wilson tilted endpoints”, “Wilson relative entropy” and “chessboard Gibbs pressure” gave only [#10124](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10124) among PRs, on Born statistics. No priority inference.

[period55.py](period55.py) enumerates a non-Markov stationary mixture against a strictly positive reference, tests all three entropies, the loss estimate, the Dirichlet translation profile, tilted pair and independent replica bounds, and includes collapsing, soft, massive, invariant and tiny-amplitude controls. The computation uses binary64 and model comparisons. Next bound $d_s$ and the compressed columns (5) jointly for the selected packet matching. In particular a pressure estimate $m d_s=S^{\gamma+o(1)}$ with $\gamma<3$ can coexist with a large unobserved heat. The single-word invariant test still needs its own small price. No relative Wilson contraction, simplicity or identification of the intended continuum theory is established.

[mult]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M77734.lean#L93-L154
[hyp]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M71675.lean#L18-L107
[square]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M56340.lean#L18-L103
[move]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L21-L100
[share]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M29208.lean#L18-L58
