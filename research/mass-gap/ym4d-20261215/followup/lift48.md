# LT48. A common-period test using two and three circles

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, exploratory same-family calculation from [the round 47 handoff](sources47.md). The calibrated upper below remains a target. No independent verification, measured inputs or arithmetic assumptions.

## 1. The sufficient inequality

Use isotropic pure Wilson SU(2) in four dimensions, half trace, probability Haar, stationary time first and the original even spatial side $n$. Keep the [MC35 §4](matching35.md) positive calibration and hypotheses of [TH47 §§1–3](theta47.md) at $s=n$, including the unretuned coupling, dyadic $m=1/a$, $n/m^2\to\infty$. Put $L=n/m$, $T=j/m\sim C_*\log L$ with even $j$, $0<C_*<\infty$, and $Y=L^3(\xi_m^{(2)})^T$ as in TH47. Write $R$ for the physical transfer in stationary coordinates on the flat-neutral quotient, with probability $\pi$, vacuum $1$ and true Perron normalization. Put
$$
 S=R^{j/2},\quad K=R^j,\quad H=H_j=\operatorname{Tr}K,\quad
 p=H_{2j}/H^2,\quad c_3=H_{3j}/H^3.
$$
Draw two independent actual neutral circles of period $j$. Use the opposite slices $(x_i,y_i)$ with law $J=S(x,y)^2\pi(dx)\pi(dy)/H$, including the closure weights and private flat randomization of [TH47 §5](theta47.md). Define
$$
 W=\frac{S(x_1,y_2)S(x_2,y_1)}{S(x_1,y_1)S(x_2,y_2)},\qquad
 q(t^2)=\Pr(W<t^2).
$$
The fully marginalized Haar half-kernels give the same ratio. One sufficient upper bound, for **some fixed** $0<t<1$, is
$$
 \boxed{\quad q(t^2)\le 2(p-c_3)+o(\min(1,Y)).\quad}                  \tag{1}
$$
It implies $H=O(1)$ and $1-r^j\gtrsim t^2Y^2+t^4Y$, with $r$ the largest nonvacuum neutral eigenvalue of $R$. If $t$ varies, require also $\liminf p>0$ and $-\log t=o(L^{4/3}/\log L)$. In either case [LW47](long47.md) and its positive-band input then give simplicity and physical edge at least $3/C_*$ on the specified matched strongly continuous local completion. This is conditional also on that matching.

For $b$ independent circles let $W_\sigma=\prod_i S(x_i,y_{\sigma(i)})/S(x_i,y_i)$. For a single $b$-cycle, $E W_\sigma=H_{bj}/H^b$ by composing kernels. This is also the mean of the bounded score $2W_\sigma/(1+W_\sigma^2)$ on the equal mixture of the original and relabelled endpoint laws, since their density ratio is $W_\sigma^2$. Thus $p,c_3$ require only pairs and triples of the original period, as in [L25](lift25.md). These are population inequalities. Estimating three bounded means separately within $u$ at failure probability $v$ takes $\lceil\log(6/v)/(2u^2)\rceil$ independent groups each by Hoeffding, before paying for exact draws and half-kernels. With a simultaneous log-ratio error bound $d$, count estimated $W<e^dt^2$ for an upper on $q$ and allow $d$ additive error in each bounded score. Reusing circles as fresh independent ones is invalid.

## 2. Count pairs involving the leftover rows

Let $d(x)=K(x,x)$, $\nu=d\pi/H$ and $f_x=S(x,\cdot)/\sqrt{d(x)}$. The row has unit norm, the law of $y$ given $x$ is $f_x^2\pi$, and $E_\nu f_x\otimes f_x=K/H$. Positivity matters. Write $h(x,x')=\langle f_x,f_{x'}\rangle$. Conditioning on both first endpoints gives
$$
 E[W\mid x,x']=h(x,x')^2,\qquad E[\sqrt W\mid x,x']\le h(x,x').       \tag{2}
$$
Indeed each crossed factor $f_x(y')/f_{x'}(y')$ has conditional mean $h$ and the two draws are independent. This keeps both crossings of [L29](lift29.md).

Take $k\ge2$ orthonormal nonnegative vectors $g_i$ with $\langle g_i,Kg_i\rangle\ge1-\delta$, $0\le\delta<1$. They are disjoint almost everywhere. Independently mark each row $x$ by label $i$ with probability $a_i(x)^2$, $a_i=\langle f_x,g_i\rangle$. Bessel bounds their sum by one. Assign each **unmarked** row the label maximizing $b_i(x)=\langle f_x,K g_i\rangle$, breaking ties by index. These labels are proof devices only. Then
$$
 q(t^2)\ge \frac{(k-1)(2H-k)}{H^2}-O_k(\delta+\sqrt\delta/t).
                                                                       \tag{3}
$$
To prove this, the marked masses $m_i$ lie in $[(1-\delta)/H,1/H]$. Write $u_i$ for the unmarked masses by label and $u=\sum u_i$. The event $B$ of different labels with at least one mark has probability
$$
 1-u^2-\sum m_i^2-2\sum m_i u_i\ge 1-u^2-k/H^2-2u/H .
$$
Replacing $u$ by $1-k/H$ costs at most $O_k(\delta)$ and gives the leading term in (3).

For $i\ne l$ we have $0\le\langle g_i,K^v g_l\rangle\le v\delta$ for positive integer $v$, by Cauchy for $I-K^v\le v(I-K)$. Thus each ordered pair of distinct marks contributes to $E[h1_B]$ at most
$$
 E[a_i(x)h(x,x')a_l(x')]=\langle g_i,K^2 g_l\rangle/H^2\le2\delta/H^2 ,
$$
using $a_i^2\le a_i$. With only the first row marked, integration in it instead gives at most $H^{-1} E[w\sum_{i\ne\arg\max b} b_i]$ with $w=1-\sum_i a_i^2$. The sum of squares over those indices is bounded by $\sum_{i<l} b_i b_l$ whose mean is at most $3\binom{k}{2}\delta/H$, by the same bound at $v=3$. Cauchy bounds $E[w\sum_{i\ne\arg\max b}b_i]$ by $O_k(\sqrt{u\delta})$ because $Ew^2\le u$. Thus the reversed order and (2) prove (3) by Markov, in fact with error $O_k((\delta+\sqrt{u\delta})/t)$. The unmarked term is essential when $H$ exceeds $k$.

For $k=2$, take the normalized positive and negative parts of a real second eigenfunction of $K$. Their Rayleigh quotients are at least $r^j$ by the eigenfunction equation and positivity. This works even when one sign is rare. Put $\delta=1-r^j$. Using **only** distinct marks also gives the smaller mass at a finer cutoff
$$
 q(t^2)\ge [2(1-\delta)^2-4\delta/t]/H^2.                         \tag{4}
$$
The scale of $W$ in (4) is quadratic in the splitting. In contrast [L29 (1)](lift29.md) charges the inverse threshold directly.

## 3. The signed calibration reserve

For fixed $t$, (1) first gives $p\ge t^2(1-q)$ by $p=E W$, while $q\le2p+o(1)$ and $p\le1/H$. Hence $H=O(1)$. Write $z$ for all eigenvalues of $K$, with multiplicity. Exactly
$$
 \frac{2(H-1)}{H^2}-2(p-c_3)
 =\frac{2}{H^3}\left[(H-2)(H-H_{2j})+\sum_z z(1-z)^2\right].      \tag{5}
$$
By TH47 §3 at the actual crossing, at least $cY$ of the trace lies on $R^m<\gamma<1$ for fixed $\gamma$. There $z\le\gamma^T=o(1)$, so $Y=O(1)$ and the square-weighted sum is $\gtrsim Y$. Also $H-2\ge-\delta$. Combining (1), (3) and (5) gives $\sqrt\delta/t\gtrsim Y$ for the first term. Here $\delta\le\sqrt\delta/t$ and $|\log Y|=O(\log L)$. The $\delta=1$ case is immediate. More generally subtract $(k-1)(2p-kc_3)$ in (3). The exact numerator over $H^3$ is
$(k-1)[2(H-k)(H-H_{2j})+k\sum_z z(1-z)^2]$.
The three-circle term preserves a linear cost even at the integer heat threshold. Subtracting unrelated one-sided errors could lose it.

### Sharpening at small reserve

Write $1=z_1\ge z_2=1-\delta\ge z_3\ge\cdots$, padding zeros. Under the conditions in §1,
$$
                  1-z_3\gtrsim t^2 .
$$
Otherwise pass to a subsequence with $1-z_3=o(t^2)$. There are three disjoint unit nonnegative vectors of deficit $O(1-z_3)$, as shown below. Apply (3) with $k=3$. Its leading term exceeds the $k=2$ leading term by $2(H-2)/H^2\gtrsim1$ since $H\ge3-o(1)$ and is bounded. The error is $o(1)$. This contradicts (1) and (5).

For the asserted vectors, let $F$ consist of the first three real orthonormal eigenfunctions, starting with $1$. The unit direction $\omega=F/|F|$ under $|F|^2d\pi/3$ has second moment matrix $I/3$. Fix a radius $d_0=1/32$ net of $N$ points of the unit sphere. Select three net centers in turn. Outside distance $1/2$ from the span of the previous centers there is mass at least $1/9$, since the expected squared distance is at least $1/3$ and at most one pointwise. Some net ball covers at least $1/(9N)$ of this mass. Its center is more than $4d_0$ from each previous center. Thus $|F|(2d_0-|\omega-c_i|)_+$ have disjoint supports and norms bounded below. Each is Lipschitz as a function of $F$, by separating the radial difference and using $\min(|F|,|F'|)|\omega-\omega'|\le|F-F'|$. Their energies are bounded by a constant times the sum of coordinate energies. Normalize to conclude.

Let $s_0=\sum_{i\ge3} z_i$, so $H=2-\delta+s_0$ and $u\le(s_0+\delta)/H$ for the sign marks. Suppose $\delta<1/4$, as the other case is immediate. The bracket in (5) is at least $c(Y+t^2s_0)-C\delta$. Indeed for $s_0\le1/2$ the square-weighted sum alone dominates $s_0/4$, as well as $cY$. For $s_0>1/2$ we have $H-2>1/4$ and $H-H_{2j}\ge(1-z_3)s_0$. Hence (1) and the sharper error in (3) give
$$
       Y+t^2s_0\lesssim (\delta+\sqrt{s_0\delta})/t .
$$
Absorb half the $t^2s_0$ by Young's inequality to get $\delta\gtrsim t^4Y$. For fixed $t$ this also gives $\delta\gtrsim s_0$.

## 4. Balanced cells, many independent circles

Assume $H\le H_*$ and the [VS47](visible47.md) whole-subspace consequence of LW47. Use a real $k$-plane containing $1$ with $\langle f,(I-K)f\rangle\le\epsilon\|f\|_2^2$ and $\|f\|_1\ge\eta\|f\|_2$ throughout, $\epsilon=e^{-cL^{4/3}/\log L}$. This gives $k$ disjoint cells $A_i$ with
$$
 \pi(A_i)\gtrsim1,\qquad
 \int_{A_i\times A_i^c} K(x,y)\,d\pi(x)d\pi(y)\lesssim\epsilon,   \tag{6}
$$
with constants depending only on $k,H_*,\eta$. There is no isolation premise.

Indeed take the $k-1$ nonconstant coordinates $F$ of an orthonormal basis, the first vector being $1$. Partition a large fixed cube of coordinate values by an axis grid of small fixed mesh. Allow every threshold, including the outer ones, to move within a quarter mesh. In each such interval place more than $2H_*$ disjoint triangular tents of equal fixed width, height one. Each composed with its coordinate has Dirichlet energy at most $C\epsilon$ by Lipschitz contraction. Some tent has squared norm at most $2C\epsilon$, since otherwise normalizing these disjoint functions would contribute over $H_*$ to the trace. Its middle half has probability at most $8C\epsilon$. Cut at its center. Under the stationary pair with density $K$, crossing that cut requires starting in the middle half or moving at least a quarter tent width. The mean squared coordinate change is at most $2\epsilon$, proving the leakage estimate by summing over finitely many cuts.

Choose the cube large enough that the outside has probability below $\eta^2/16$ by $E|F|^2=k-1$, and mesh small enough for cell diameters below $\eta/4$ after perturbation. Discard cells of total probability at most $\eta^2/16$ by dropping each below $\eta^2/(16N)$ for $N$ grid cells. If fewer than $k$ remain, take a unit coefficient vector orthogonal to $(1,F)$ at one representative per retained cell. Its combination has $L^1$ at most $\eta/4+\eta/\sqrt8$, by Cauchy on the discarded region, a contradiction. This argument uses visibility on every combination.

Normalized indicators of these cells give the $g_i$ in §2 with $\delta=O(\epsilon)$. On a graph $G$ with $b$ vertices draw $b$ independent true circles. With probability at least
$$
 \chi_G(k)\left(\frac{1-\delta}{H}\right)^b
 \left[1-\frac{4|E(G)|\delta}{(1-\delta)^2 t}\right]_+ ,          \tag{7}
$$
every permutation whose moved edges belong to $G$ simultaneously satisfies $W_\sigma\le t^{|\operatorname{supp}\sigma|}$. Here $\chi_G(k)$ counts proper labelled colorings. Require all marks and a proper coloring. For each directed edge the conditional mean of the crossed ratio in (2) given its two marks is at most $2\delta/(1-\delta)^2$ by the distinct-mark computation. Union bound over both orientations and multiply ratios, cancelling normalizations. This does not posit independent edges. For even cycles and two labels there are just two proper colorings, so growth of depth can be expensive. Even at fixed confidence, seeing a rare event of probability $w$ by independent groups with chance at least $1/2$ requires $(1-w)^N\le1/2$. The depth in the outline supplies no free replication.

## 5. Tests of the proposed upper

* On actual Wilson half-arcs, replacing the last slice changes each of $3n^3$ final temporal half traces by at most two. The spatial endpoint factors cancel in $W$. Integrating with fixed hidden fields and closure choice therefore gives $W\ge e^{-12\beta n^3}$. This elementary comparison only forces $q=0$ at a threshold whose guaranteed scale can lie far below (1). No uniform bound on the relevant quantile was obtained.
* For $N=L^3$ independent gapped fair signs, choose $T$ with $e^{-ET}=1/N$, $E>0$ fixed. Then $H\to e$, $p\to e^{-2}<1/2$, $c_3\to e^{-3}$. In one coordinate $S(x,y)=1+N^{-1/2}xy$ relative to the fair sign. The log ratio is $\operatorname{arctanh}(N^{-1/2})(x_1-x_2)(y_2-y_1)$, of mean $O(1/N)$ since $E_J xy=2N^{-1/2}/(1+1/N)$, and second moment $O(1/N)$. Independence bounds the total log second moment uniformly. Hence (1) passes strictly for small fixed $t$. For free massless Bose modes, omitting zero, $0<|a|_\infty\le L/(12T)$ supplies order $(L/T)^3$ oscillators of $2\pi|a|T/L\le1$. Thus $\log H\to\infty$, $p\to0$ and $q(t^2)\to1$ by Markov.
* For two signs of stationary masses $1-\rho,\rho$, transition $S=z I+(1-z)P_1$, $z=\exp(-T e^{-L^2}/2)$, $H=1+z^2$. Pairs with $x_1=y_1$ and $x_2=y_2$ of different signs have total probability tending to $1/2$, with $W\sim\rho(1-\rho)(1-z)^2$. A fixed $\rho=1/2$ can carry a visible invariant. For $\rho\downarrow0$ every bounded unit reading has centered squared projection at most $4\rho(1-\rho)$. This arbitrarily tiny overlap still fails (1) at the splitting scale by (3)–(5) **when the separate calibration reserve holds**. For the sign alone the reserve is absent. Tensoring with the preceding gapped bits keeps bounded heat and fails (1) strictly since $q$ has liminf at least $1/2$ while $2(p-c_3)\le2p\to e^{-2}$. For the product, the gapped log ratio is tight and the slow factor tends to zero on the stated pairs. Deleting the rare state under stationarity loses the extra level. Repeating the very same circle gives $W=1$ identically. These controls concern individual estimates outside Wilson theory.

## Sources and limits

Read Levent Alpöge’s [outline with Claude](https://alpo.ge/remark.pdf), p. 1, p. 3 n. 4 and p. 4 items 8–10, 12, 14–16, including the qualification of the timeline. The chain on definite unitary groups seeks multiplicity at square-root depth, pays each norm against divisibility, and uses a common Bessel period before further character averaging. Here each moved index costs a fresh period and yields a power of the crossed ratio in (7).

Separately consulted the December Alpöge–Anonymous–Claude [distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland’s project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). Direct Lean reading via the **unofficial** Deicyde mirror at e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92. [M48539 lines 13–34, 37–64](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M48539.lean#L13-L64) sums Frobenius shares to one away from discriminant primes and counts the subgroup restriction with degree and subgroup-size factors. [M01532 lines 27–53](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M01532.lean#L27-L53) relates the fixing-subgroup condition to norm $p$ via the induced Frobenius. The finite replacement in §2 keeps leftover share explicitly. Neither number-field result is invoked. No comparison to the archive, full reconstruction or local Lean replay.

For §4 compare Tsz Chiu Kwok, Lap Chi Lau, Yin Tat Lee, Shayan Oveis Gharan and Luca Trevisan, [first proof, p. 16, (3.3)](https://cs.uwaterloo.ca/~lapchi/papers/Cheeger-conf.pdf#page=6) on disjoint Lipschitz functions. Here a trace bound chooses a cut in every prescribed interval. Searched local L25, L29, TH47, TC47 and VS47, the main repository and open PRs for Wilson neutral spectral clustering, circle purity metastability and neutral diagonal overlap. The returned recovery and assembly PRs supplied no matching estimate. [Finite diagnostics](lift48.py) with [output](LIFT48.txt) enumerate two and three independent circles for a chain with two blocks and one internal mode, and every supported permutation on a four-cycle. The two-block example also explains the leading constant of (3). Let $B$ preserve the blocks and refresh within the second one with probability $1-\alpha$, $0<\alpha<1$. The first block is a singleton. At fixed positive stationary masses use $S=zB+(1-z)P_1$ with $z\uparrow1$. Then $H\to2+\alpha^2$. In the limit the singleton carries circle mass $1/(2+\alpha^2)$. For sufficiently small fixed $t$, only different-block pairs contribute asymptotically to $q(t^2)$, giving exactly the limiting coefficient $2(H-1)/H^2$. The actual bound (1), construction, coverage and independent review remain open.
