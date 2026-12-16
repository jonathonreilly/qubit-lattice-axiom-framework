# H37. A reversed derivative pairing in the two-period heat bound

16 December 2026 UTC. Working proof, OpenAI GPT-6.3 Astra at max, heat37. Integrated by lead37 after a same-family adversarial reading by heatcheck37, also OpenAI GPT-6.3 Astra at max. No independent verification. The model is ordinary isotropic four-dimensional Wilson SU(2) with probability Haar. No seed, physical gap, matching or mean-action expansion is assumed. The local Wilson estimates named below are inputs from this branch.

Write $\lambda=\sqrt\beta$, $J=\log(2\lambda)$, and $\lesssim$ for an inequality allowing a fixed power of $J$. For all even $n,u\ge4$ and $\beta\ge2$, the transfer $\mathcal R$ on a periodic spatial cube of side $n$, divided by its true Perron top, satisfies
$$
 \boxed{\quad \log\operatorname{Tr}\mathcal R^u\lesssim
   \left(\frac n{\min(n,u,\beta^{1/3})}\right)^3 .\quad}          \tag{1}
$$
The same upper bound applies to the flat-neutral trace, by commutation and positivity. Compare $\beta^{21/80}$ in [CP34](period34-common.md). At large enough periods this changes the coefficient of $n^3$ from $\beta^{-63/80}$ to $\beta^{-1}$ up to logarithms. The spatial volume factor remains.

The proof keeps the **exact** square in [DA33 §1](divergence33.md). Pairing a derivative on one short path with a derivative in the reverse direction on another buys a summable shell estimate. The remaining law-dependent part of the square needs only a two-word comparison. A second choice of the support of the score, used only against a distant factor, makes the mixed annular cost quadratic in the size of the remainder.

## 1. Fixed-period target and inputs

Put $H=\sum_p(1-\operatorname{Re}U_p)$ with half-trace convention. We show for any two ordinary tori with even periods at least $w$, at the same coupling, that
$$
 \left|\mathbb E_1 B_i-\mathbb E_2 B_i\right|
       \lesssim w^{-4}+\lambda^{-8/3},\qquad
 B_i=\lambda^2(1-\operatorname{Re}U_i),\qquad
 \sqrt\lambda\le w\le\lambda^{2/3}.                              \tag{2}
$$
The marked plaquette has the same orientation. Take $R\asymp c w$, $t\asymp c'\sqrt\lambda$ and $L\asymp\lambda^{1/3}$ dyadic, $c'\ll c\ll1$. Constants are fixed after choosing all patch enlargements so every lifted patch fits, all time-odd segments are shorter than half a period and $t\le R/100$. Take $\lambda$ large, so $L\ll t$. Use the same centered good outer tree $G$ of [QW21](matching21.md) of side $64R$ on each torus. Distances are in the sup norm. Denote its rooted links by $V_e$, its scaled imaginary faces by $F_x$, and its local common dyadic side for the fixed neighborhood of $x$ by $s_x$. Orientations and a bounded multiplicity of terms are implicit. The offset, with the marked base at $0$, gives
$$
 s_x\le C r,\qquad
 \sum_{1+|x|\asymp r}s_x^b\lesssim r^{3+b}\quad(b\ge1).
                                                                    \tag{3}
$$
Indeed there are $O(r^4/d+r^3)$ sites within bounded distance of a seam of spacing $d$.

Use the elementary moments [H17.3](heat17.md), the Green and tree algebra of [W11](signed11.md), [P34H](period34-high.md) as reduced in [CT34 §6](collar34.md), and the angular and time-odd estimates [AN34 (5),(7)](scalar34.md). In particular, through any required fixed multiple of $\sqrt\lambda$, scaled rectangle chord norms of any fixed multiple of $J$ in order are $\lesssim\sqrt s$ for longer side $s$. Use the reduced scale $c'\sqrt\lambda$ and a bounded number of subdivisions there. Through $C R$ the cost is
$$
 g(s)=\sqrt s+s^2\lambda^{-3/4}\lesssim s,                         \tag{4}
$$
by subdivision. Sorting paths with logarithmically many straight segments gives the same bound up to logs on loops in boxes of this size with each segment of length $O(s)$. Cancel common prefixes first. In particular $\|\lambda(1-V_e)\|_p\lesssim g(s_x)$ near $x$. The same estimate applies to products of boundedly many such links and inverses. All these statements concern the actual periodic measure.

For one color of the marked face put $A=X-Y$ as in QW21.1, where $X$ is the component of $F_i$ and $Y=\lambda D_h H$ is the singleton Green score at cutoff $R$. Its decomposition [AN34 (8)](scalar34.md) is
$$
 \lambda A=\lambda N+\sum_x w_x C_x\cdot F_x+E,\qquad
 N=\langle q_R,F\rangle,\qquad C_x=\lambda b_x.                    \tag{5}
$$
The weights satisfy $|w_x|\le C(1+|x|)^{-3}$, the annular $|q_R|\le C R^{-4}$ at distances comparable to $R$, and $b_x$ has either form in W11.4. Thus $b_x$ is smooth in boundedly many local rooted links, vanishes at identity and its derivative when all variations have color $e$ is perpendicular to $e$. The error $E$ restricted to a shell of radius $r$ has second norm $\lesssim r/\lambda$ and uses only the same local rooted words. This follows term by term from the two real-part errors in the cube product in W11.4, with the factor $\lambda$ in (5) included.

## 2. A score field for one shell

Consider $U=\sum_x w_x C_x\cdot F_x$ on one shell $1+|x|\asymp r$. In addition to the local case we allow the rotation differences of AN34 §3 on the annulus. There $r=R$, $s_x=R$ and either $|w_x|\le C R^{-4}$ throughout, or $|w_x|\le C R^{-3}$ on a **single** time row. The latter includes multiplication by $R$ of that row. Each coefficient compares the dyadic path to the lower or upper path of AN34. In both cases $\|C_x\|_p\lesssim g(s_x)$.

Use the invariant derivatives $X_j$ on raw links, with $j$ including color, and $\delta a=\lambda^{-1}\sum_j X_j^* a_j$ in the actual law. At every $x$ take a good inner tree $P^x$ centered there at cutoff $t$, with potential $h_x$ as in QW21. Write $d^x_{\alpha,y}=h_x(y)\operatorname{Ad}_{(P_y^x)^{-1}}e_\alpha$ for its field on a link with tail $y$. For all these estimates
$$
 |h_x(y)|\le C K(y-x),\quad K(z)=(1+|z|)^{-3},\qquad
 |d h_x(y)|\le C(1+|y-x|)^{-4},
$$
with supports $O(t)$. Here $d$ is the ordinary lattice curl. Define
$$
 c_{x\alpha}= C_x\cdot\operatorname{Ad}_{G_x(P_x^x)^{-1}} e_\alpha,
 \qquad a_y=\sum_{x,\alpha}w_x c_{x\alpha}d^x_{\alpha,y}.
$$
Then
$$
 \|U-\delta a\|_2\lesssim r/\lambda.                              \tag{6}
$$
For local terms alone this also holds with $r(t_0^{-2}+\lambda^{-1})$ on the right if the inner radius is changed throughout to $t_0\le t$ of order at least a fixed positive multiple of $L$.

Indeed [DA33.9](divergence33.md) leaves the inner residual times $c_{x\alpha}$ and $\lambda^{-1}D^x_\alpha c_{x\alpha}$. For smaller $t_0$ rerun CT34 §6 at $v=t_0$ with $\mu=t_0^2\le\lambda$. Its proof needs only patch containment inside the appropriate half-periods, the same elementary moments and actual angular derivatives. This also permits different even periods in each direction. By CT34 (8) the residual has second norm $\lesssim t_0^{-2}$ at a good offset. Its fourth norm is bounded by QW21.7's power argument (or CT34 §6). Hence the same second-norm bound up to logs holds at order $2J/(J-2)$ by interpolation, since $t_0^{O(1/J)}=O(1)$. This pays for multiplying by $C_x$ of order $J$. For the derivative use the calculation of [UT34H §2, first coefficient](tensor34-high.md) before summing. Every insertion is absolutely summable on a path by $K$. Common prefixes give commutators with a deviation. On a suffix, comparing the transported inner color at the insertion and at $x$ costs $\lesssim s_x/\lambda$ by sorting and the good inner offset. For the changed annular paths compare the full paths at scale $R$, including the reversed last edge. The aligned derivative at identity vanishes after the color pairing. Differentiating the rotation of $C_x$ costs $\lesssim s_x$ before division by $\lambda$. Thus the derivative term costs $\lesssim s_x/\lambda$ per unit weight, including the scaling in $C_x$. Use $\sum|w_x|s_x\lesssim r$ in all three geometries.

### The reversed derivative estimate

For local shells we obtain
$$
 \|\delta a\|_2\lesssim r^{-1}+\lambda^{-1/3} .                       \tag{7}
$$
For the two annular rotation estimates a sufficient bound is $R^{-1/2}+\lambda^{-1/3}$. To prove these, use the exact identity from DA33
$$
 \mathbb E(\delta a)^2=
 \mathbb E\sum_{j,k}\left[
 a_j a_k X_jX_k H+
 \lambda^{-2}\{(X_k a_j)(X_j a_k)-a_j[X_j,X_k]a_k\}\right].       \tag{8}
$$
This follows by moving one adjoint and commuting through the other. It is essential to retain the order of the two entries of the gradient.

Let $f_x=|w_x|s_x$. In each geometry $\|f\|_1\lesssim r$ and
$$
 (K*f)(y)\lesssim (r+|y|)^{-2},\qquad
 \sum_y (K*f)(y)^2\lesssim1                                      \tag{9}
$$
on the finite lifted support. For $l\le C r$, the sum of $f$ on a ball of radius $l$ is $\lesssim r^{-3}(l^4+r l^3)$ by seam counting, also for a row. Sum $K$ over these dyadic balls, then use the first norm far away. In particular the $\ell^2$ norm of componentwise fourth norms of $a$ is bounded up to logs. The same second-norm bound holds for $\nabla a/\lambda$ in Hilbert–Schmidt norm. In fact differentiating $C_x/\lambda$ gives bounded terms on paths of length $O(s_x)$ and terms of norm $\lesssim s_x/\lambda$ on their common prefixes of length $O(R)$, as in DA33.6. Differentiating the inner field and rotations adds only paths of length $O(R)$ with that smaller weight. The factor $\sqrt R/\lambda$ is bounded. Use Minkowski and (9). The bracket term in (8) therefore costs $\lesssim\lambda^{-1}$ by its one-link support.

For fixed $x$, let $P_x(z)$ be the multiplicity of link $z$ in those short paths, plus $s_x/\lambda$ times its multiplicity in the long paths. For the annular changes include both full paths as short paths. When differentiating $d^x_{\alpha,y}$ the path to $y$ depends also on $y$. **Separate this term** as a matrix of Hilbert–Schmidt second norm $\lesssim\sqrt R/\lambda$, by (9). The same separation is allowed for all long paths. Their total contribution to the reversed product in (8) is $\lesssim\sqrt R/\lambda$ by Cauchy. For the other terms the componentwise second norm of the scaled gradient at $(y,z)$ is bounded by
$$
 C\sum_x |w_x|K(y-x)P_x(z).
$$
The sum of the reversed products is bounded, up to constants and logs, by
$$
 \sum_{x,x'} |w_x w_{x'}|(K*P_x)(x')(K*P_{x'})(x)
 \le \sum_{x,x'} |w_x w_{x'}|(K*P_x)(x')^2
 \lesssim \max |w|\sum_x |w_x|s_x .                              \tag{10}
$$
For the last step $K*K(z)\le C(1+|z|)^{-2}$, by splitting the two near balls and the dyadic exterior. Its sum along any one monotone path is bounded by counting $O(l)$ visits in a ball of radius $l$. A bounded number of such paths with an extra reversed step obeys the same estimate. Consequently $\|K*P_x\|_2^2\lesssim s_x+R s_x^2/\lambda^2\lesssim s_x$. Formula (10) is $\lesssim r^{-2}$ even on the normalized single row.

For the frozen Hessian in (8), use [UT34H §2](tensor34-high.md). Replacing the final face holonomy by identity in its second directional derivative gives the squared norm of the oriented sum $d_U a$ around that face with the four generators transported to its base. The error costs $\lesssim\lambda^{-1}$ after summing by the elementary moment and (9). Rotate at each tail into the outer frame. The field becomes
$$
 a_y^0=\sum_x w_x h_x(y)C_x
$$
up to error $\lesssim R/\lambda$ in the $\ell^2$ norm of componentwise second norms, by (9). Indeed the two frames interpolate from $x$ to $y$ along paths differing by a loop of scale $O(R)$. The remaining local face transports have the same error by (4). Thus $\|d_Ua\|_{L^2(\ell^2)}\lesssim \|d a^0\|_{L^2(\ell^2)}+R/\lambda$. The curl kernel has first norm $O(J)$, so Young's inequality bounds the first term by
$$
 \left(\sum_x |w_x|^2 g(s_x)^2\right)^{1/2}
 \lesssim r^{-1}+\sqrt r\,\lambda^{-3/4}
$$
up to logs for local terms by (3), and by $R^{-1/2}$ for either annular case using $g(R)\lesssim R$. Here $\sqrt r\,\lambda^{-3/4}\lesssim\lambda^{-1/3}$ and $R/\lambda\lesssim\lambda^{-1/3}$. The separated long-path error in the square is $\lesssim\sqrt R/\lambda\lesssim\lambda^{-2/3}$. This proves (7) and its two annular versions.

## 3. The outer square and its mixed term

We first bound the original annulus in (5),
$$
 \|\lambda N\|_2\lesssim\lambda R^{-2}+\lambda^{-1/3}.             \tag{11}
$$
Read each orientation in its first axis. Use the lower and upper paths in AN34 §3 and the open temporal gauge from the same root. By (6)–(7) changing to their average costs $\lesssim R^{-1/2}+\lambda^{-1/3}$ after scaling by $\lambda$. One row of the averaged reading before this scaling has norm
$$
 \lesssim R^{-5/2}+ (\lambda R)^{-1}(R^{-1/2}+\lambda^{-1/3}).
$$
Indeed the first term is the angular coefficient norm in AN34 (5). Its difference term is the difference of the two path changes on that row, so the normalized single-row estimate above applies after undoing $\lambda R$. AN34 (7) multiplies the displayed bound by $O(\sqrt R)$ for the sum since the average is time odd. The resulting $R^{-1/2}$ cost of the full path change can be replaced by $\lambda R^{-2}$ because $R^{3/2}\lesssim\lambda$. This proves (11).

Let $U_0$ be the local sum in (5) on $1+|x|<L$ and let $V$ include all terms outside this core, including $\lambda N$ and the part of $E$ outside. Thus
$$
 \|U_0\|_2\lesssim1,\quad
 \|V\|_2\lesssim\lambda R^{-2}+\lambda^{-1/3},\quad
 \|\lambda A-U_0-V\|_2\lesssim L/\lambda
$$
by (6), (7), (11) and the local bound on $E$. All are bounded up to logs.

The original $V$ uses no raw edge within distance $\kappa L$ of the mark for a fixed small $\kappa>0$. This statement concerns the original paths, before the comparison in (11). For any endpoint at distance at least $L-O(1)$, during a bit segment of scale $d\ge L/64$ each transverse coordinate is on a seam of spacing $d$ and at distance at least $d/8$ from the marked coordinate by the centered offset. During smaller bits the remaining displacement per coordinate is less than $L/32$. The same argument applies to all bounded shifts in the local words.

Take $U_{00}$ on $1+|x|<\kappa L/8$. The omitted part of $U_0$ has norm $\lesssim L^{-1}$ by (6)–(7). Redo (6) for $U_{00}$ at a **smaller** inner cutoff $t_0\asymp c''L$ with $c''$ sufficiently small. Its summed error is $\lesssim L(t_0^{-2}+\lambda^{-1})\lesssim L^{-1}$. The new field $a'$ has no varied edge in the support of $V$. Hence
$$
 \mathbb E[(\delta a')V]=\lambda^{-1}\mathbb E\sum_j a'_j X_j V=0 .
$$
The coefficients themselves may depend on distant edges. No independence of the two regions is used. Cauchy and $2ab\le a^2+b^2$ now give
$$
 \mathbb E(\lambda A)^2=\mathbb E U_0^2+
                  O_{\log}(\lambda^2 R^{-4}+\lambda^{-2/3}).      \tag{12}
$$
Here $O_{\log}$ has the same logarithmic convention as $\lesssim$. The cost would generally be linear in the norm of $V$ if the original mixed term were bounded by Cauchy alone.

## 4. Comparing the two core squares

Return to $t\asymp c'\sqrt\lambda$ for every core term. Equation (6) on the core costs $L/\lambda\lesssim\lambda^{-2/3}$ in second norm. We show that for the sum of core fields the exact square (8) reduces to
$$
 \mathbb E U_0^2=\mathbb E\|d a^0\|_{\ell^2}^2+D_0+
                                      O_{\log}(\lambda^{-2/3}),   \tag{13}
$$
where $D_0$ is deterministic and identical in the two periods.

For the frozen term, $x$ belongs to the core and $y$ is within $O(t)$ of it. The outer paths share an ancestor within a cell of side $O(t)$ by the offset. Thus rotation errors in the proof of (7) cost $\lesssim\sqrt t/\lambda$ instead of $R/\lambda$. Both norms in the square comparison are bounded up to logs. The frozen face error and the bracket cost $\lesssim\lambda^{-1}$.

For the reversed product let $M_{jk}=X_k a_j/\lambda$. Express **both** indices in the outer orthonormal color frames at their tails, by conjugating the already differentiated matrix by one block orthogonal matrix. This preserves $\operatorname{Tr}M^2$. Replacing it by its deterministic first variation in these frames costs $\lesssim\lambda^{-2/3}$ in the second norm of Hilbert–Schmidt distance. In detail, every term from differentiating a frame in $c$ or $d^x$, and every common-prefix derivative, costs $\lesssim\sqrt R/\lambda$ by the long-path estimate after (9). The remaining derivative is that of $C_x/\lambda=b_x$ on short suffixes. At an insertion in an outer tree path its generator in the outer frame is exactly the corresponding unit color by [W11.2](signed11.md). Reset the boundedly many undifferentiated local $V_e$ to one, and the rotation between $x$ and $y$ in the field to the identity. Each insertion error has second norm $\lesssim\sqrt t/\lambda$ by (4). There are $O(s_x)$ short-path entries with bounded multiplicities. Thus their combined Hilbert–Schmidt error is bounded by $\sqrt t/\lambda$ times the $\ell^2$ norm of $K*(|w|\sqrt{s})$, bounded up to logs by (9) summed over shells. The surviving matrix has entries given by $w_x h_x(y)$ times the signed identity derivative of $b_x$ along those suffixes, summed over the core. Its trace square is $D_0$. Cauchy using (9) gives (13). This argument does not differentiate a field after a random change of coordinates.

### Only two short words remain

For any two coefficients $C_x,C_y$ in this core we claim, componentwise,
$$
 |\mathbb E_1[C_x C_y]-\mathbb E_2[C_x C_y]|
 \lesssim \lambda^{-1}\big(s_x^{5/2}\sqrt{s_y}+s_x^2\sqrt L\big).
                                                                    \tag{14}
$$
The estimate also holds for individual scaled imaginary rooted links. Here and below component products denote scalar products of specified entries without a conjugation convention.

First replace **only the first** coefficient by its signed linearization in elementary outer colors. There are $O_{\log}(s_x^2)$ entries of bounded weight, supported in the same cell of side $O(s_x)$. Its second-norm error is $\lesssim s_x^{5/2}/\lambda$. To see the error, take one rooted link. Cancel its tree prefix, leaving two monotone paths between the same pair of sites, with $O(J)$ straight runs including the extra step. Sort each into coordinate order by swapping adjacent differently directed runs, moving one unit at a time through the adjacent run. During the swap there are only a bounded number of extra straight runs. In particular every intermediate path, including a partial run swap, has $O(J)$ runs and stays in the cell. For a loop $P Q^{-1}$, vary only the first path from $P$ to the sorted word and then by the reversed sorting of $Q$ to $Q$, keeping the second factor fixed. A unit swap changes the rooted loop by left multiplication by a conjugated elementary face or its inverse. The loop before that multiplication has chord norm $\lesssim\sqrt{s_x}/\lambda$ at fourth order, since its paths can be sorted by whole rectangular swaps. The conjugating prefix differs from the dyadic path at the face base by a loop with the same bound, after their common prefix. In the scaled imaginary increment, omitting the preceding loop factor and changing the conjugation therefore cost $\lesssim\sqrt{s_x}/\lambda$ in second norm per swap, by the elementary fourth moment. Telescope the increments through the $O_{\log}(s_x^2)$ swaps. Real parts are quadratic in the chord. Taylor expansion of the bounded local function $b_x$ about identity has additional scaled error $\lesssim s_x/\lambda$. This proves the stated linearization cost. Charging the square of the total unsigned swap count here would lose the power.

For each resulting elementary color $F_j$, apply the inner Ward identity at $j$ against the **unexpanded** $C_y$. In the notation of [UT34H (8)](tensor34-high.md) this first rotates the chosen color into the good inner frame at $j$ of radius $t$. The residual has second norm $\lesssim\lambda^{-1}$ by CT34 (8), the derivative of the color rotation costs $\lesssim\lambda^{-1}$ by path summability, and $\|C_y\|_2\lesssim\sqrt{s_y}$. What remains is the derivative of $C_y$ divided by $\lambda$. Its difference from the deterministic derivative at identity costs $\lesssim\sqrt L/\lambda$ in first norm. Indeed the common prefix acts by conjugation of the local words, costing their deviation times a bounded path sum. All remaining insertions use tails in the same outer cell of side $O(L)$ as $j$. They share inner ancestors with $j$ within that order as well by the good offset. Aligning the transported colors therefore costs $\lesssim\sqrt L/\lambda$ by (4), and the sum of absolute generator weights along each path is bounded. After summing the three inner colors the target color is restored exactly. The deterministic result is common to both tori. This proves (14) including its first term by Cauchy on the linearization error.

In $\|d a^0\|^2$ the two $|d h|$ factors yield a kernel bounded by convolution of two truncated $(1+|z|)^{-4}$ kernels, of first norm $O(J^2)$. On the core (3) gives, up to logs,
$$
 \||w|s^{5/2}\|_2\lesssim L,\quad \||w|s^2\|_2\lesssim\sqrt L,
 \quad \||w|\sqrt s\|_2+\|w\|_2\lesssim1 .
$$
Young and Cauchy in (14) therefore cost $\lesssim L/\lambda\lesssim\lambda^{-2/3}$. This completes the comparison in (13).

## 5. The action and the heat

Use the uncentered [QW21.1](matching21.md) for each of the three colors, with $D$ the same-color Hessian discrepancy and $a_R$ the deterministic tail there,
$$
 \lambda^2(\mathbb E B_i-3/4)
  =\tfrac12\sum_{\rm colors}
      \big[\mathbb E(\lambda A)^2+\lambda^2\mathbb E D-\lambda^2 a_R\big]
       +\tfrac12\mathbb E B_i^2 .                                  \tag{15}
$$
For $\lambda^2D$, [QW21.9–10](matching21.md) give a bounded marked term and local terms with weights $O((1+|x|)^{-6})$ and no constant or linear imaginary term. The part outside the core costs $\lesssim L^{-2}+R\lambda^{-3/2}$ in first norm by (3)–(4), hence $\lesssim\lambda^{-2/3}$. Inside, write the real deviations as minus half the squared chord and keep the quadratic terms in scaled imaginary links. The discarded terms cost $\lesssim s_x^{3/2}/\lambda$ per unit weight by (4), using $|1-V|^2-|\operatorname{Im}V|^2=(1-\operatorname{Re}V)^2$. Their weighted sum is $\lesssim\lambda^{-1}$. The retained pairs cost $\lesssim L/\lambda$ in the two-period difference by (14) and the same weighted sums (or their diagonal versions). Finally $B_i^2$ differs from $|F_i|^4/4$ by $O(\lambda^{-2})$ in first norm by the elementary moments. The quartic has the same deterministic Wick expectation up to $O_{\log}(\lambda^{-1})$ in both periods. Apply UT34H (8) recursively on that fixed face, with CT34 (8) for the second norm of the inner residual and bounded second moments of each remaining monomial. Direct insertions are on a bounded common side and path commutators cost $O_{\log}(\lambda^{-1})$.

The term $a_R$ cancels. Equations (12)–(15) give (2). For (1) choose the largest even $w\le\min(n,u,\lambda^{2/3})$. If $w<\sqrt\lambda$ use CT34 (0) directly. Otherwise, as in CP34 §4, integrate at fixed $n,w$ from square-root coupling $z=\lambda$ to $z=w^2$. At every point $\sqrt z\le w\le z^{2/3}$. Write $\mathcal Z_w$ for the ordinary partition and $e_w=z^2\mathbb EH/(n^3w)$. For every integer $q\ge1$,
$$
 \partial_{\log(z^2)}
 (\log\mathcal Z_w-q^{-1}\log\mathcal Z_{qw})=n^3w(e_{qw}-e_w).
$$
Integrate (2) for the six orientations and then let $q\to\infty$ at fixed cutoff. At the upper endpoint CT34 (0) applies since $\sqrt z=w$. Positivity and monotonicity of normalized heat give
$$
 \log\operatorname{Tr}\mathcal R^u\lesssim
 n^3(w^{-3}+w\lambda^{-8/3})\lesssim n^3 w^{-3}.
$$
Bounded couplings and bounded rounding cases use [H17.2's proof](heat17.md). This compares two actual periodic measures before taking the top eigenvalue limit. No differentiated asymptotic remainder enters.

## 6. A conditional mean and a stabilized coefficient

Let $p$ be the shortest even period and $\mathcal E$ the raw links outside a fixed box of radius $C R$ containing all the patches above. With the same margins as (2),
$$
 \|\mathbb E[B_i\mid\mathcal E]-\mathbb E B_i\|_1
                     \lesssim w^{-4}+\lambda^{-8/3}.              \tag{16}
$$
Indeed repeat the comparison with a multiplier $|M|\le1$ measurable in $\mathcal E$. All square and product errors after taking expectation are first-norm estimates, so multiplication costs at most one. In (8), (12), (14), (15) and the fixed-face contractions every varied link misses the multiplier. The deterministic terms acquire the common factor $\mathbb E M$. For mere measurable multipliers this follows by integrating first in the varied coordinates. Apply the argument in the same box twice, with $M$ and with $1$, and take the supremum. This gives no uniform estimate at prescribed exceptional boundaries.

One can also sharpen the ordinary two-term mean on $p\ge\sqrt\lambda$. For constants $d_i$ independent of periods and coupling,
$$
 \mathbb E B_i=3/4+d_i/\beta+
        O_{\log}(p^{-4}+\lambda^{-8/3}).                          \tag{17}
$$
Here choose $R$ a power of four comparable to $c\min(p,\lambda^{2/3})$. In (15) absorb $\lambda^2 a_R$ into the error $O(\lambda^2 R^{-4})$. The following details ensure that the deterministic approximation to the scaled correction depends only on the dyadic core size $L$ and orientation.

* As in [UT34H §6](tensor34-high.md), the centered lower corner $-\lfloor64R/3\rfloor$ has stable residues modulo each dyadic side dividing $64R$, since $64R\equiv1\pmod3$. All suffixes within the core and all swap choices can be fixed accordingly. All local coefficients in that core use the uncut outer potentials. In the reversed trace of the deterministic first variation, **both** derivative indices must be on core suffixes by the two factors. All $h_x$ there are on their plateau. The contraction in (14) also involves only such tails and uncut potentials.
* In the frozen term of (13) first replace $d h_x$ by the infinite kernel and extend the square to the entire lift. The $\ell^2$ error per kernel is $O(t^{-2})$ by the Green tail and cutoff bounds in QW21.8. With $\sum_{x\text{ in core}}|w_x|\sqrt{s_x}\lesssim L$ the total error in norm, hence also in expectation of the square, is $O_{\log}(Lt^{-2})$. This is $O_{\log}(\lambda^{-2/3})$. The infinite kernel here is a translate of the corresponding column of $P=d d^*\Delta^{-1}$. Its Gram kernel is $P$ by orthogonal projection. Restricted to the core it has absolute row sum $O(\log(2L))$, so the summation in (14) still applies. This avoids using an infinite first norm.

Call the resulting deterministic correction $d_{i,L}$. At $\lambda=L^3$, take periods larger than a fixed large multiple of $\lambda^{2/3}$ and compare core sizes $L,2L$ in this same law. All estimates tolerate the constant enlargement. Thus $|d_{i,2L}-d_{i,L}|\lesssim L^{-2}$. Summing the dyadic tail gives a limit and the same error, proving (17). This argument needs no value of the coefficient. For shorter periods CT34 (9) bounds the deviation from $3/4$ by $O_{\log}(p^{-4})$ with the stated convention on logarithms. The $d_i/\beta$ term is then also of that order.

## 7. Physical and hidden-state tests

Let $a=1/m$, $L_{\rm phys}=n/m$ and $u/m\sim A\log L_{\rm phys}$ on [MC35](matching35.md). With $E=-m\log\mathcal R$ in spectral notation, every cutoff energy at most $e$ costs at least $\exp(-ue/m)$ in the normalized trace. Thus the log of the number of such states on the full physical space, hence also in the neutral sector, is at most
$$
 ue/m+C J^C\left(\frac{n}{\min(n,u,\beta^{1/3})}\right)^3 .       \tag{18}
$$
After deleting the entire corresponding spectral projection in the space being considered, all remaining vectors with positive denominator have return ratio at most $\exp(-e k/m)$ over $k$ steps after any nonnegative wait. The unresolved issue is the **first** non-vacuum state. Bound (18) can allow exponentially many low states. For example at $\beta$ of order $\log m$ the second term still costs $n^3/\log m$ up to powers of $\log\log m$. This is an illustration, not an inferred tuning. Even when $u$ gives the minimum, the estimate has volume order $(L_{\rm phys}/\log L_{\rm phys})^3$ before logarithmic losses, insufficient for [GA30.5](activation30.md).

The massless control passes this heat test. With its zero oscillator removed, take frequencies $2\pi |j|/n$ for $j\in\mathbb Z^3\setminus\{0\}$. Expanding each minus log in a positive series gives log heat $\le C(n/u)^3$ since $\sum_{j\ne0}\exp(-s|j|)\le C s^{-3}$ and $\sum_{k\ge1}k^{-4}<\infty$. For $u\ll n$, the modes $0<|j|\le n/(2\pi u)$ give the matching lower order. A hidden neutral two-state factor of one-unit return $1-L_{\rm phys}^{-2}$ costs at most $\log 2$ more. With squared overlaps $1,L_{\rm phys}^{-8}$ at one-unit returns $1/2,1-L_{\rm phys}^{-2}$, the first ratio tends to $1/2$ and that after $16\log_2 L_{\rm phys}$ units tends to one. An extra zero direction has the same late obstruction. These comparisons test what follows from (1) alone. They are outside the Wilson model.

The scales in this proof balance $L/\lambda$ in the core and $L^{-2}$ outside. At larger $R$ the outer costs $R/\lambda$ in norm and the real-part remainder also matter. Improving the heat power further would require cancellation of these quantities. Reaching a physical edge also requires a mechanism that the massless control fails.

## Evidence and scope

The branch search used [GA30](activation30.md), [CP34](period34-common.md), [PH35](physical35.md), [PH36](physical36.md), [MC35](matching35.md), [VM36](matching36.md) and the Ward and crossing notes cited above. Default-branch code and open PR searches for “Wilson heat Ward divergence”, “normalized heat SU2” and “neutral Wilson pressure” returned no matching entries. Literature search on weak-coupling finite-size pressure and heat included Sourav Chatterjee, [The leading term of the Yang–Mills free energy](https://arxiv.org/pdf/1602.01222), Theorem 2.3, p. 5, for a $U(N)$ box with a volume-small remainder in the stated joint limit. It does not give the two-period precision used here. No external result is needed for the new estimates. The [OpenAI](reading-openai.md), [Alpöge](reading-alpoge.md), [round 34](sources34.md), [round 35](sources35.md) and [round 36](sources36.md) source records were consulted. No arithmetic transfer, source verification or priority is claimed.

The [exact finite diagnostic](heat37.py) and [output](HEAT37.txt) use Python's standard library. The first test expands (8), multiplied by $\beta$, for a single SU(2) variable with Wilson density proportional to $\exp(\beta\operatorname{Re}q)$. Haar moments are those of the uniform unit three-sphere. Replacing the reversed contraction by the Hilbert–Schmidt square or deleting the bracket gives a nonzero defect already at degree zero. A separate path calculation expands the reverse trace by its path indices, with overlapping paths and unequal weights. It also tests the incorrect Hilbert–Schmidt replacement. The other checks cover the scale arithmetic and delayed signal in rational arithmetic. These finite examples test the algebra and scope. They establish no uniform statement on their own.
