# MC106. Centered Wilson cells through the quarter power

20 December 2026 UTC. OpenAI GPT-6.3 Astra/max match106 on 595b260be. Working derivation, same family, independent verification open. No empirical or framework input.

## 1. Domain and method

Use the ordinary four-dimensional pure isotropic SU(2) Wilson law, probability Haar, half trace and exponent $-\beta H$, $H=\sum_p(1-\operatorname{Re} U_p)$. Use exactly the stationary infinite-volume hypotheses of [MC105 §1](match105.md), including [XC70](cross70.md), [P34H](period34-high.md) as transferred there, and the **raw** row conditional independence and reversal of [PH70 §1](phase70.md) in each direction. Take these laws at fixed coupling first. The ordered and spectral conclusions use the reflected phases there.

With those inputs the separated moments, ordered completion and buffered physical band conclusions of MC105 §§1,5,6 and [SM105 (1)](smooth105.md) extend to
$$
 \lambda=\sqrt\beta,\qquad n=\sqrt\lambda,\qquad
 m=1/a\longrightarrow\infty,\qquad m\le n^{1+\eta},\qquad
 \eta=1/10000.                                                     \tag{1}
$$
Here $n$ is a coupling scale. All loop shapes and smooth gauge-invariant local functions stay fixed as there. Thus $m^4\lambda^2[f]_c$ has the Wick reading of SM105 (1), with $[f]_c=f-Ef$ at the actual cutoff. The limit is uniform on compact configurations of distinct points. The assertion concerns this short running only. [GX71](gibbs71.md) already gives an adverse magnetic probe even farther out.

Use MC105 below $n^{1-\eta}$. In the remaining range let $R$ be the dyadic ceiling of $n^{1+3\eta}$, $U=n^{3\eta}$, $v$ the dyadic floor of $n^{4/5}$ and $t$ the dyadic floor of $n^{1/100}$. In bounds $\lesssim$ allows fixed powers of $\log(2n)$, fixed list and compact-set constants, and any fixed finite moment order. The notation $O_p$ below means an $L^p$ bound, allowing those logarithms.

Use one lower-corner dyadic tree of side $64R$ with MC105 §3 seam avoidance for the marked bases. Also require distance $\ge c_1 m$ from the seams at a single dyadic side $b\asymp m$ small enough that the cells containing the marks are distinct. This costs an arbitrarily small fixed fraction in the offset union bound by choosing $c_1$ small enough, uniformly on the compact set. Cut the individual Green potentials at radius $\rho=c_2m$, with $c_2$ fixed small enough to keep all their supports and incident plaquettes within these separate cells. We use the much larger radius $R$ for a different, linear moment calculation.

## 2. Auxiliary scores and a signed tail

Use the notation $G_x,V_e,\mathcal D,D=\mathcal D/\lambda,X,Y$ of MC105 §§3–4, and the potentials $g=\chi d^*\Delta^{-1}f$, $l=\chi d\Delta^{-1}f$ of [WC104 §2](wick104.md). $X(f)$ is the pairing with $X_z=\lambda\operatorname{Ad}_{G_z}\operatorname{Im} U_{p_z}$ and $Y(g)=\lambda\mathcal D_g H$ is the corresponding score in the rooted colors. All variations have finite support. In particular $E[Y(g)F]=E[D_g F]$ for deterministic rooted $g$ by [W11.2](signed11.md). Keep every incident face. We use the exact local expansion (H2) of P34H, which is algebraic at any radius, or equivalently [W11.4](signed11.md) with the real-part terms retained:
$$
 X(f)-Y(g)=X(q)+\sum_z w_z b_z\cdot X_z+E_0,\quad
 q=f-dg-d^*l,\qquad
 \|E_0\|_p\lesssim \lambda^{-2}\sum_z |w_z|.                       \tag{2}
$$
Take nonnegative majorants of the local weights for the last bound, also covering the real-part terms. There is bounded multiplicity and the weights are bounded by nearby values of $|g|+|l|$. The smooth local coefficients $b_z$ vanish at identity and their first variation along one color is perpendicular to it. These facts are the two explicit word types of W11.4.

Write $s_z$ for the local dyadic seam size of MC105 §3. For fixed orders, subdivision into rectangles of sides at most $n$ in (H1) and sorting the paths give
$$
 \|1-V_e\|_p\lesssim U^2\sqrt{s_z}/\lambda.
$$
Any comparison of paths with logarithmically many coordinate runs in this box costs at most $U^2\sqrt R/\lambda$, also for prefixes. For a single auxiliary face $z$ anywhere on the active patch take the score $Y_z$ with cutoff $v$ on **this** tree. Then
$$
                 \|X_z-Y_z\|_p\lesssim n^{-7/6}.                     \tag{3}
$$
Indeed, on a shell of radius $h$ around any point the sum of $\sqrt{s}$ is $\lesssim h^4+h^3\sqrt R$ by the seam count. Summing the local part of (2) absolutely costs $\lesssim U^2(v+\sqrt R)/\lambda$. On the cutoff annulus move to the lower spatial prefixes of MC105 §2 for each orientation. This costs $\lesssim U^2\sqrt R/\lambda$. Use XC70 (3) per row with array norm $O(v^{-5/2})$, bounding the change to upper prefixes absolutely against the crossing chords at cost $\lesssim v^{-1}U^2\sqrt R/\lambda$. Sum over $O(v)$ rows to obtain (3).

Fix a marked base $x$. On a dyadic shell $1+|z-x|_\infty\asymp r\le CR$ with $|w_z|\le r^{-3}$ we claim
$$
        \left\|\sum_z w_z b_z\cdot X_z\right\|_p
            \lesssim \frac{U^4}{\lambda}(r^{-1/2}+n^{-1/8}).         \tag{4}
$$
Arbitrary subsets of a shell are allowed. Replace $X_z$ by $Y_z$ at cost $\lesssim U^2r n^{-7/6}/\lambda$ by (3) and the seam count. Denote the resulting sum by $W$, the combined rooted edge field by $a=\sum_z w_z g_z b_z$ using the auxiliary scalar potentials $g_z$, and $d_y=r+|y-x|_\infty$. Summing before estimating, as in MC105 (5), gives for even $p\ge4$
$$
 \|W\|_p^2\le \left\|\sum_{z,\alpha}w_z D_{z,\alpha} b_{z,\alpha}
              \right\|_p\|W\|_p+(p-1)\|\lambda^{-1}\mathcal D_a W\|_{p/2}. \tag{5}
$$
Here $\mathcal D_a$ differentiates once, freezing its own coefficients. The first coefficient costs $\lesssim U^2r/\lambda^2$ by the perpendicularity in (2) and W11.2, since $K(y-z)=(1+|y-z|_\infty)^{-3}$ is summable along a monotone path.

The following bounds hold at every fixed order:
$$
 \|a_y\|_p\lesssim U^2/(\lambda d_y^2),\qquad
 \left\|\sum_{e\in{\rm path}(y)}a_e\right\|_p
       \lesssim U^2/(\lambda d_y),\qquad
 \big\|\|da\|_{\ell^2}\big\|_p\lesssim U^2/(\lambda r).              \tag{6}
$$
For the first, sum $K$ against $r^{-3}\sqrt{s_z}$ on the shell as in MC105 (4), using $s_z\lesssim r$ there. At distances $\gg r$ use shell mass $\lesssim r$. The second follows from the path avoidance and ball count of MC105 §3. For the third, the map $(w_z b_z)_z\mapsto da$ is convolution with the gradient of the cut Green difference. Its absolute row and column sums are logarithmic by the $K$ difference bound including the cutoff. Apply the $\ell^2$ bound pointwise and use $\sum_{\rm shell}s_z\lesssim r^4$.

In differentiating $b_z$, common path prefixes act only by conjugation on local $V_e$. Their contribution is bounded by the second estimate of (6) at the endpoints times the chord error. More explicitly W11.2 gives a commutator with the path sum to the tail and the difference of the two path sums plus the edge insertion. For the latter terms the common prefix cancels, leaving $O(s_z)$ edges, all at $d_y\ge r$. Thus
$$
 \|\mathcal D_a b_z\|_p\lesssim U^2s_z/(\lambda r^2)
                    + U^4\sqrt{s_z}/(\lambda^2r).
$$
Since the auxiliary scores have bounded norms by (3), the derivative of the $b$ factors in the last term of (5) costs $\lesssim U^4(r^{-1}+\lambda^{-1})/\lambda^2$.

The raw action Hessian there, with insertions expressed in rooted links, equals $\|da\|_2^2$ at identity with those coefficients frozen. Indeed the second variation of a face at identity is the square of the oriented insertion sum. Each finite-range entry differs from flat by $O_p(U^2\sqrt R/\lambda)$ by the chord bound. This gives cost $\lesssim U^4/(\lambda^2r^2)+U^6\sqrt R/\lambda^3$ by (6) and $\sum d_y^{-4}\lesssim1$. In differentiating the remaining transports of the auxiliary score coefficients, sum first over $z$. This gives the bracket of $a_y$ with its path sum, by W11.2. The raw action gradient is $O_p(1/\lambda)$, so the cost is $\lesssim U^4 R/\lambda^3$ by $\sum d_y^{-3}\lesssim R$. These estimates in (5) prove (4). Merely bounding the flat Hessian by $\|a\|_2^2$ would lose the decay in $r$.

## 3. Large-radius annuli

Suppose $|q_z|\le C R^{-4}$, $|\nabla q_z|\le C R^{-5}$ with support in a box of side $O(R)$ in the active patch, extending by zero. Then
$$
                         \|X(q)\|_p\lesssim R^{-2}.                 \tag{7}
$$
We detail the path changes because an absolute prefix error in a row followed by square summation can still cost $1/\lambda$.

Use the common-root trunk and lower and upper spatial prefixes of MC105 §§2–3, with the same spatial path rule at every crossing. For a difference of any two of these frames and the tree frame, the weight times $X_z$ has a coefficient $b_z$ of size $O_p(U^2\sqrt R/\lambda)$. This includes the difference of upper and lower frames. For each such difference apply (3) and (5). Let $h=0$ for all rows and $h=1$ for one row. The absolute weight sum is $O(R^{-h})$. Now
$$
 \sup_y\|a_y\|_p\lesssim B R^{-3-h},\qquad
 \sup_y\left\|\sum_{{\rm path}(y)} a\right\|_p\lesssim B R^{-2-h},
 \qquad B=U^2\sqrt R/\lambda.
$$
Indeed $\sum K$ costs $O(R)$ in four dimensions and a logarithm in three. The replacement error is $\lesssim R^{-h} B n^{-7/6}$. The first coefficient in (5) costs $\lesssim R^{-h} B/\lambda$. To see the cancellation, an auxiliary insertion along any comparison path in color $\alpha$ has its color changed by $O_p(B)$ from the rooted color, by sorting the partial path against the tree. Its weights sum absolutely to at most logarithms along the runs. Resetting those rotations and the final relative rotation to identity leaves a bracket with $e_\alpha$, whose component $\alpha$ vanishes.

Differentiating $b$ costs $\lesssim R^{-h} B R^{-2-h}/\lambda$ in the last term of (5), by path length and the bound on $a$. The bounded raw Hessian costs $\lesssim B^2 R^{-2-2h}$ and the bracket term costs $\lesssim B^2 R^{-1-2h}/\lambda$ by counting $O(R^4)$ sites. These give path-change error $\lesssim R^{-2-h}$ for both choices of $h$. In one row XC70 (3) now gives $\lesssim R^{-5/2}$ for the odd vector since the array norm is $O(R^{-5/2})$ and the prefix difference is $\lesssim R^{-3}$. For first differences of weights this gains $R^{-1}$. Apply the two martingale sums and drift difference of MC105 §2 to the odd vectors, then change back using $h=0$. This proves (7).

## 4. A linear moment estimate

For any fixed list of deterministic face arrays $f$ in the common frame, supported within $Cm$ of a common marked base, $|f|\le C m^{-2}$, joint moments of $X(f)$ differ by $o(1)$ from Gaussian moments with covariance
$$
               \langle f,\Pi f'\rangle,\qquad
               \Pi=dd^*\Delta^{-1}\otimes I_3 .                     \tag{8}
$$
No convergence of the individual arrays is required. By linearity it suffices to take one color per array. In (2) use cutoff $R$ centered at the common base. Then $|g|+|l|\lesssim m^2/(m+r)^3$ by summing $K$, with $r$ the shell radius. The annulus $q$ satisfies the bounds of (7) times $Cm^2$ by the Green differences and cutoff product rule as in MC105 §3, so its cost is $\lesssim (m/R)^2$. The real errors cost $\lesssim m^2R/\lambda^2$. Sum (4) times $Cm^2\min(1,(r/m)^3)$ over shells. The cost is $\lesssim (m^2U^4/\lambda)(m^{-1/2}+n^{-1/8})$. Thus
$$
       \|X(f)-Y(g)\|_p=o(1),\qquad
       \|D_g X(f')-\langle f,\Pi f'\rangle\|_p=o(1).                \tag{9}
$$
For the second assertion, raw face insertions give the stated entry on the cutoff plateau with error $\lesssim m U^2\sqrt R/\lambda$ by the rooted link bound and $|g|\lesssim m^{-1}$. The frame commutator is $\lambda^{-1}$ times another linear test with coefficients $\lesssim m^{-2}$, since the path sums of $g$ are bounded by summing its envelope on each monotone path. For any such test replace each face by (3). Its error costs $\lesssim m^2 n^{-7/6}$ and its combined score costs $\lesssim v$, by MC105 (7) separately in three colors, since the cut auxiliary kernels have absolute sums $O(v)$ and the array has bounded $\ell^2$ norm up to logs. Both costs divided by $\lambda$ vanish. This avoids assuming moment bounds for the very test being proved.

For even $p$, adjunction in $E[X(f)^p]$ and (9) give
$\|X(f)\|_p^2\le o(1)\|X(f)\|_p+C_p$
after division by $\|X(f)\|_p^{p-2}$ when positive. Here $\Pi$ is an orthogonal projection. Thus the norms are bounded without logarithms. Applying (9) to one factor of each mixed product and using Hölder on the error gives the Gaussian recursion, proving (8).

## 5. Removing the local terms at the actual mean

Consider a fixed closed word $W$ based at a mark $x$ with fixed finite filling $S$ as in MC105 §6. For each color use
$$
 X=\lambda(\operatorname{Ad}_{G_x}\operatorname{Im}U_W)_\alpha,\quad
 Y=Y(g),\quad D=D_g,\quad A=X-Y,\quad
 Z=m^2 X(q),\quad q=S-dg-d^*l,
$$
where $g,l$ are the scalar potentials for $S$ cut at $\rho$ about $x$, in color $\alpha$. Write $H'_W=\lambda^2(1-\operatorname{Re}U_W)^2$. Against any bounded multiplier off the dyadic cell of $x$ the centered loop $m^4\lambda^2[1-\operatorname{Re}U_W]_c$ is exactly replaceable by
$$
      B_x=\frac{m^4}2\left[\sum_\alpha(A^2+2DX-DY)+H'_W\right]_c .  \tag{10}
$$
Indeed $X=A+Y$ and adjunction twice gives $A^2+DA+DX$ inside the expectation. Use the quaternion square identity. Every term after color summation is measurable on the cell. The common prefix to its corner cancels in contractions. In $DX$ the frame bracket paired with the same color vanishes. In $DY$ the generator does not move its own coefficients as in MC105 (7), leaving just the rooted raw Hessian. Both are therefore local rooted words with all contributing paths sharing that prefix. In particular the replacement can be made in **every** cell before any error is estimated.

Let $\mathcal E_x$ be the sigma field off the ball of radius $10v$ about $x$, using inside links with both endpoints inside. The relevant core assertion is
$$
       \left\|E[B_x\mid\mathcal E_x]
           -\tfrac12\sum_\alpha[Z^2]_c\right\|_p=o(1).              \tag{11}
$$
The individual $Z$ are $\mathcal E_x$-measurable. The support of $q$ is at distances comparable to $\rho$, and MC105 §3 path avoidance keeps every corresponding tree path outside $10v$ for large $n$. These are tests of (8), since $|q|\le C\rho^{-4}$, so $Z$ has bounded norms.

Here is the local expansion used in (11). Put $s=m^2/\lambda$. There exist homogeneous vector quadratics $P_\alpha$ in components of the elementary rooted $X_z$ within logarithmic multiples of $t$ about $x$, and a scalar polynomial $Q$ of degree at most four there, with sums of absolute coefficients $\lesssim t^3,t^8$ respectively, such that
$$
 \begin{split}
 m^2 A&= Z+s P_\alpha+O_p(n^{-3/1000}),\qquad
                          \|s P_\alpha\|_p\lesssim n^{14\eta},\\
 m^4\left[\sum_\alpha(2DX-DY)+H'_W\right]_c
                   &=s^2[Q]_c+o_{L^p}(1).                         \tag{12}
 \end{split}
$$

For the first line apply (2) to $S$, keeping the word difference $X-X(S)$ separately. Discard shells $r>t$ at cost $\lesssim sU^4(t^{-1/2}+n^{-1/8})$ after scaling by $m^2$, by (4). The real errors cost $\lesssim m^2\rho/\lambda^2$. For $DX$ the nonconstant part is a smooth function of finitely many rooted links with zero first differential at identity, by the equal-color cancellation in MC105 (10). In $DY$ the same is true termwise of each rooted Hessian entry, with weights bounded by $C r^{-6}$ including neighbor shifts. The tail of its nonconstant part costs $\lesssim s^2U^4t^{-2}$ after scaling by $m^4$, by $\sum_{\rm shell}s_z\lesssim r^4$. Constants disappear at the actual mean. All these errors have the slack claimed in (12).

For detail on the polynomial approximation, put $L_e=\lambda\operatorname{Im}V_e$. On the remaining local words $\|L_e\|_p\lesssim U^2\sqrt t$, with the same bound on the scaled chord. Each $L_e$ is a signed sum of $\lesssim t^2$ elementary $X_z$ up to $O_p(U^4t^3/\lambda)$. In fact close $e$ along the two tree branches from their common ancestor. They have length $\lesssim t$ and identity rooted links. Fill this walk by adjacent exchanges in its local box, then sum the linearized face equations $X_z=(dL)_z+O_p(U^4t/\lambda)$. The enlarged box still has radius $\lesssim t$ and the seam bound there still holds up to logs.

Taylor expand in the imaginary coordinates at identity. On the complement of the chart the same remainder bounds in chord powers hold by compactness. In $\lambda b_z$ keep the linear term in $L$, then replace $L$ by the preceding signed sums. This costs $\lesssim U^4t^3/\lambda$ per term. Pair with $X_z$ and sum weights $\lesssim t$. In $\lambda(X-X(S))$ keep the quadratic in $L$, since the constant and first terms cancel by the boundary identity. Its coefficients after substitution are actually logarithmic, since this fixed word and its filling have only logarithmic seam sizes at the mark. These give $P$ and its stated coefficient bound. The bound on its norms follows by summing (4) on the retained shells, and by the fixed-word chord estimate at the mark. The polynomial is equivariant under simultaneous color rotations by construction.

For $Q$ retain the quadratic for each $\lambda^2$ times the nonconstant parts of $DX,DY$, and the quartic for $\lambda^2 H'_W=\lambda^4(1-\operatorname{Re}U_W)^2$. This last function before scaling vanishes to fourth order. The Hessian weights have bounded absolute sum. More explicitly, for a retained degree $k\le4$ term the Taylor error in scaled units costs $\lesssim (U^2\sqrt t)^{k+1}/\lambda$ and replacing its $L$ factors costs $\lesssim (U^2\sqrt t)^{k-1} U^4t^3/\lambda$ by Hölder, since their signed replacements also obey the norm bound. All substitution and Taylor errors above are bounded by $O_p(U^{10}t^{10}/\lambda)$ before multiplication by $s$ or $s^2$. This proves (12).

For any monomial of degree at most four in these elementary $X_z$, its conditional mean given $\mathcal E_x$ is its Gaussian mean at covariance $\Pi$ up to $O_p(n^{-7/6})$, uniformly over the allowed indices. Indeed replace one factor by (3) and integrate the score by parts against the others. The variation has support strictly within $10v$ and its plateau includes all the local indices. The derivative of each remaining face equals its flat entry up to $O_p((1+U^2\sqrt R)/\lambda)$ by W11.2 and the chord bound. Conditional expectation contracts $L^p$ and the undifferentiated elementary fields have bounded norms by XC70 (2). Induct on the degree. No uniform comparison over prescribed exterior configurations is needed.

In particular the Gaussian mean of $P$ is zero by color equivariance. The conditional means of $P_\alpha^2$ and $Q$ differ from their actual means by $O_p(t^8 n^{-7/6})$ by the coefficient bounds and the same estimate averaged without conditioning. Expand the square in (12). Its remainder still vanishes since $14\eta<3/1000$, and the mixed term with $Z$ vanishes after conditioning by Hölder. This proves (11).

## 6. Pairings, scope and controls

After all replacements (10) each $B_x$ can be replaced by $E[B_x\mid\mathcal E_x]$ in the product expectation. This conditional mean has a version still supported in its cell, by the nearest-plaquette DLR rule and the margin around the inner ball. Hence the successive replacements are exact even for a long fixed list. Now (11), (8) and Hölder reduce the answer to Gaussian pairings across different cells. Indeed the self-pairings are canceled by the actual means of the squares to $o(1)$ using (8). For distinct cells the covariance is exactly
$$
       \langle q_i,\Pi q_j\rangle=\langle S_i,\Pi S_j\rangle .       \tag{13}
$$
The coexact terms are annihilated, the exact terms are fixed by the projection, and all extra pairings vanish by disjoint supports. The equality includes the color delta. Multiply by $m^4$ and apply the two Green differences in WC104 §5. This yields precisely the area tensors and loop limits of MC105 (15). Dot products follow also from the half-trace identity of SM105 §1. For a product of $k$ smooth readings in SM105 §3 use Taylor degree $5k$, so $(m^4\lambda^2)^k\lambda^{-5k-1}=o(1)$ under (1). Its contraction argument now gives the stated smooth extension.

On the indicated reflected phases the same ordered Gram and spectral arguments of MC105 §§5–6 give a simple vacuum **in that completion**, return $9/(\pi^4 t_0^8)$ at positive physical time $t_0$ for the centered cell, and the positive limiting band weights of MC105 (18). There is no result at contact, for growing words, for totality, or on the proposed long physical running.

**Adverse cases.** Without true centering an error $c/\lambda^2$ in the unscaled square contributes $c$ at $m=n$. For independent standard Gaussians $L_i$ independent of a correlated annular pair $Z_1,Z_2$, replacing $Z_i$ by $Z_i+L_i$ leaves the covariance of their centered squares unchanged. Taking the **same** $L$ at both sites instead changes that covariance from $2c^2$ to $2(c+1)^2$, where $c=E[Z_1 Z_2]$. Uniform one-site norm bounds and global color invariance alone cannot replace the conditional calculation. A loss of raw time reversal, conditional independence, or the seam margin would also require reopening the proof.

**Reading and decision.** Compared the slow handoff, MC105, SM105, WC104, W11, P34H, XC70 and GX71. Main code search for “Wilson singleton Hessian” gave no match and the open-PR search for “Wilson Wick” returned an unrelated families-flavour consolidation. Frederick Rajasekaran, Oren Yakir and Yanxin Zhou, [Theorem 1, Remark 2 and §§2.1,3](https://arxiv.org/pdf/2603.24555#page=5), compare a Higgs model with explicit mass $\epsilon m$ to a Gaussian after restricting boundary data, with $\beta^{-1}\le\epsilon^{C_{d,n}}$. The mass term and lifted Proca comparison there do not apply here. In (11) the errors are measured under the original law, using the finite-support scores. No external estimate from that comparison enters. [Finite diagnostics](match106.py) exercise the scale inequalities, adjoint factors and the obstruction from a shared local error. Next test a shorter auxiliary radius with repeated conditional elimination on nested shells, keeping the projected covariance (13). These readings still exclude a massive match at the quarter power, on the stated inputs.


**Replay.** Running `python3 -E match106.py` under Python 3.12.16 with SymPy 1.14.0 gave [these results](MATCH106.txt). The first exponent check caught a missing $U^2$ loss in (3), so the present version uses $n^{-7/6}$ in place of $n^{-6/5}$. The revised powers pass. Omitting $DY$ failed all 63 Gaussian adjunction cases. Private and shared Gaussian errors gave $18/25$ and $128/25$ respectively. All 729 disjoint graph projection tests had nonzero cross pairing, and 324 changed the self pairing. Finite same-family self-tests only.
