# BR98. A finite spin interval on the original Wilson row

20 December 2026 UTC. Working proof for the full Wilson transfer of [SB98](band98.md) at $2\le\beta\le V=s^3$, even $s\ge8$. Same-family self-check only, independent verification open.

## 1. A local bound before inserting a seam

Let $A$ be any $k$ parallel spatial links and $P_{\bf n}$ project to Peter–Weyl degrees $n_e$ (twice spin) on those links, unrestricted elsewhere. For absolute $C,c>0$,
$$
 \boxed{\displaystyle
 \|P_{\bf n}R\|^2\le\prod_{e\in A}
 C\beta^{-3/2}(n_e+1)^2\exp[-c n_e^2/(\beta+n_e)].}                \tag{1}
$$
This measures the degrees of the original row vector. For any unit vector in the spectral subspace $R\ge\kappa>0$ its squared projection obeys (1) divided by $\kappa^2$, by inversion on this subspace. It need not be an eigenvector. The estimate in [SB98 (2)](band98.md) measures different coefficients inside the kinetic convolution.

**A weighted estimate.** Suppose the links point along axis one. For each $e\in A$ take the spatial square $p_e$ from $e$ to its forward translate along axis two. Put $F=\exp(\beta\sum_e h_{p_e}/8)$ as a multiplier. By [AT97c (3)](arithmetic97c.md), marking the same distinct faces at every time in any even period $m\ge6$ gives
$$
 \operatorname{Tr}[(F R F)^m]\le 2^{3km/4}\operatorname{Tr} R^m .
$$
Taking $m$-th roots and sending $m$ to infinity gives $\|F R^{1/2}\|^2=\|F R F\|\le 2^{3k/4}$. With all other links fixed we also have
$$
 \int F^{-2}\,dx_A\le C^k\beta^{-3k/2}.
$$
Indeed each selected square couples one integrated link to its successor by fixed left and right rotations. Every incomplete line of selected links consists of runs ending at fixed links. Integrating from the start of each run costs $\int e^{-\beta h/4}\le C\beta^{-3/2}$ per link. In each complete cyclic line drop the last factor, losing at most $\beta^{3/2}$ up to a constant. There are at most $k/s$ such lines and $\beta\le s^3$ absorbs this in $C^k$.

The projection kernel on $A$ has constant diagonal $\prod_e(n_e+1)^2$, hence its modulus is at most that diagonal. Bound its quadratic form using the squared $L^1$ norm in $x_A$, apply Cauchy with $F,F^{-1}$ and integrate the remaining links. Thus
$$
 \|P_{\bf n}f\|^2\le\|Ff\|^2\prod_{e\in A}C\beta^{-3/2}(n_e+1)^2.   \tag{2}
$$

**High degrees in the same estimate.** Take $f=Ru$ with $\|u\|=1$. Shift $x_e$ on the left by independent conjugates of $\operatorname{diag}(e^{t_e},e^{-t_e})$ for $0\le t_e\le1/4$ and call the continued function $f_t$. Apply [H19.1–2](heat19.md) to the untwisted single step. In detail the first variation of the real part of each holomorphically extended half trace vanishes in this direction because the variation along the corresponding unitary group is real. Second derivatives are bounded uniformly for these shifts by the four factors per face. Bounded incidence and positivity of the real kernel give
$$
 |f_t|\le e^{C\beta\sum t_e^2} R|u|,\quad
 \|F f_t\|^2\le C^k e^{C\beta\sum t_e^2}.
$$
The second inequality uses $\|F R^{1/2}\|$ above and contraction of $R^{1/2}$. Apply (2) **before** averaging over the conjugates. On its left, independent conjugations multiply the original squared projection by
$$
 \prod_{e\in A}\frac{1}{n_e+1}\sum_{j=0}^{n_e}e^{2t_e(n_e-2j)}
 \ \ge\ \prod_{e\in A}\tfrac14 e^{t_e n_e}.
$$
For each Fourier coefficient continue the unitary translation identity analytically, valid by compact integration of the Wilson kernel. Averaging the resulting squared matrix makes it scalar by irreducibility, with the displayed normalized trace on the symmetric power. Keep $j\le n_e/4$ for the lower bound. Choosing $t_e=\min\{1/4,n_e/(2C\beta)\}$ for a sufficiently large common $C$ proves (1).

## 2. Repeated projection preserves tiny excited heat relatively

For every fixed $h>0$, there are $a_h,b_h>0$ such that, for all sufficiently large $\beta\le V$, the following finite-rank row projection $P$ works simultaneously for all integers $6\le B\le e^{hV}$. Keep total degree at most $b_h V\sqrt\beta$ and in each orientation at least half the links with degrees in $[a_h\sqrt\beta,b_h\sqrt\beta]$. Set $S=PRP$, $D_B=\operatorname{Tr}R^B-1$. Then
$$
 \boxed{\displaystyle
 \left|\frac{\operatorname{Tr}[(S/\|S\|)^B]-1}{D_B}-1\right|\le e^{-hV}.} \tag{3}
$$
Here $P$ acts at **every** step, and the normalization uses the new top. The retained rank on invariant rows is at most $(C_h\beta^{3/2})^{2V+1}$ by the tree count of [H19.5](heat19.md). Neither kernel positivity after projection nor simplicity of the new top is used.

Indeed for any fixed $J>0$ choose the two constants so $\|(1-P)R\|\le e^{-JV}$. To see this, the single-link weights on the right of (1) have uniformly bounded sums even with a factor $e^{c' n/\sqrt\beta}$ for small $c'>0$, by splitting at $\beta$. Their sum outside $[a_h\sqrt\beta,b_h\sqrt\beta]$ can be made arbitrarily small by choosing $a_h$ small, $b_h$ large and $\beta$ sufficiently large. Sum (1) over assignments on a selected half of an orientation, with at most $2^V$ choices of the half. For excessive total degree use the exponential factor on a full orientation with total above $b_h V\sqrt\beta/3$. These estimates bound the squared norm by orthogonality and a union bound.

Write $r_i,\rho_i$ for the decreasing eigenvalues of $R,S$ from index zero, appending zeros. With $\delta=e^{-JV}$, min-max gives $0\le r_i-\rho_i\le\delta$ because $S$ has the same nonzero spectrum as $R^{1/2}P R^{1/2}$ and
$\|R^{1/2}(1-P)R^{1/2}\|=\|(1-P)R(1-P)\|\le\delta$. Therefore
$$
 D_B-B\delta D_{B-1}\le \sum_{i>0}\rho_i^B\le D_B,\qquad
 1-\delta\le\rho_0\le1.
$$
By [CP97c §4](capture97c.md), $D_2\le e^{CV}$ and $r_1\ge c>0$. Hence $D_{B-1}/D_B\le(D_2/D_B)^{1/(B-2)}\le e^{C' V}$ by log convexity. Divide by $\rho_0^B$ and choose $J>2h+C'+2$ to prove (3). The estimate on each ordered eigenvalue also transfers any bounded physical energy to within $O(\delta/a)$ at spacing $a$ when $as\to\infty$ and $a\to0$.

**Decision.** Keep the finite compression at $aB\sim C_*\log(as)$, where $\log B=o(V)$. A bound for the surviving trace is still needed. Neither a rank count nor (1) separates a slow state from the vacuum. The projection acts on row vectors, so the signed kernel need not define a conditional sampling law.

**Sources and checks.** Searched main and open PRs for Wilson, Peter–Weyl and analytic tails. Prior [H19](heat19.md) uses these shifts on pairs of neutral endpoints. The local estimate combines them with the actual face moments and the low-degree volume cost. For the general conjugation identity compare Michel Lassalle's Gutzmer formula in [Suparna Sen, Theorem 4.1](https://arxiv.org/pdf/1001.2119#page=11). [Rational checks](bare98.py) integrate shifted SU(2) characters using sphere moments and test the relative estimate on a finite compression. They do not evaluate Wilson heat.
