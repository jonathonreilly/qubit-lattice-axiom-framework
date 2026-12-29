# FI261. What two opposite rows retain of a Wilson coupling change

29 December 2026 UTC. Working calculation on [HS203 (2)–(4)](outside203.md), [ST227 (2)](tilt227.md), [VP204b §1](variance204b.md) and, for the sharper rate, [SQ160i (2)](pressure160i.md). [Finite checks](fisher261.py). Use [SW259](sweep259.md)'s ordinary isotropic Wilson SU(2) law with probability Haar and weight $e^{-bS}$, $S=\sum_p(1-\operatorname{Tr}U_p/2)$. Fix $t\in8\mathbb N$, $s=6t$, $W=ts^3$ and $n=t,2t,3t$. Write $W_n=ns^3$ and $f_n(b)=\log Z_n(b)$ for the raw periodic partition log. Take $\beta\ge2$ and $t\ge\beta^4$. These size conditions are eventual on [UV235](outside235.md) with $t/m$ tending to a positive constant.

## 1. A loss of information after disintegration

Write $Y_n$ for two opposite spatial rows on the $n$ circle. Their joint law has density $a_n^2$, where
$$
 a_n(x,y)=T_b^{n/2}(x,y)/\sqrt{Z_n(b)},\qquad
 I_n=4\|\partial_b a_n\|_2^2=\operatorname{Var}_b(E_b[S\mid Y_n]).
$$
Here $T_b$ includes both spatial half actions and integration over temporal links. Normalizing by its own Perron value in both factors leaves $a_n$ unchanged. The identity follows by differentiating the normalized row density. The negative conditional mean is centered at the unconditional mean. The action is bounded at each fixed finite size.

For sufficiently large absolute $B_0$, one absolute $C_0$ and $c=9/2$ put
$$
 k(b)=\begin{cases}
 (c-C_0 b^{-1/2}\log b)/b^2,& b\ge B_0,\\
 0,&b<B_0 .
 \end{cases}
$$
Choose $B_0$ after $C_0$ so $k\ge0$. For $0\le b\le\beta$,
$$
                   I_n(b)\le f_n''(b)-W_n k(b).                 \tag{1}
$$
Moreover for $B_0\le B\le\beta$ and $J=[B,\min(2B,\beta)]$,
$$
 \int_J b I_n(b)\,db
 \le\int_J b[f_n''(b)-W_n k(b)]\,db
 \le C W_n B^{-1/2}\log B.                                      \tag{2}
$$
The full-field integral over a whole octave is $W_n(c\log 2+O(B^{-1/2}\log B))$. Thus the leading term is absent even if both rows are read at unlimited resolution. No upper at an isolated $b$ is asserted by (2).

**Proof.** Tile the torus in four-cubes of side $l=t/2$, with the two observed rows on cube boundaries. On every cube use the score $D_j$, coefficient $B_j$ of HS203 (4) at coupling $b$. They vary only links off boundary faces. The covariant inverse there uses only links of the closed cube, and any plaquette meeting a varied link is wholly in that cube. The single-face exponential input follows from ST227 (2). Conditional Haar integration by parts thus gives
$$
 E[D_j\mid Y_n]=0,\quad E[D_j\,bS]=E B_j,\quad E[D_jD_i]=0\ (i\ne j).
$$
No worst-case pinned estimate on $B_j$ is needed. The last identity uses that the other score is constant in every varied link. As in VP204b §1,
$$
 E B_j\ge l^4(c-C e),\qquad E D_j^2\le E B_j+C l^4 e,\qquad
 e=l^{-1}+b^{-1/2}\log b.
$$
Expand the nonnegative second moment of $bS-E[bS\mid Y_n]-\sum D_j$. This lower bounds $b^2 E\operatorname{Var}(S\mid Y_n)$ by $W_n(c-C'e)$. Subtract it from the total variance. At smaller $b$ use total variance alone. The argument also holds for any record of the joint grid of cube walls taken with a coupling-independent kernel. Adapting a record to $b$ would introduce another derivative.

For the integrated estimate let $K''=k$ almost everywhere, with $K'$ locally absolutely continuous. Above $B_0$ one can take, modulo an affine function,
$$
 K(b)=-c\log b-\tfrac43 C_0 b^{-1/2}(\log b+8/3).
$$
The function $F_n=f_n-W_n K$ is convex by (1). On $[B/2,4B]$ the finite per-site pressure differs from the infinite one by $O(B/t)$, by tiling larger periods with copies and changing only boundary faces of oscillation at most $2b$. A nondivisible remainder disappears in the volume limit. Use SQ160i (2), so the infinite pressure is a constant minus $c\log b$ plus $O(1/B)$. After removing an affine function, $F_n/W_n$ therefore has oscillation $O(B^{-1/2}\log B)$ there. For intervals reaching beyond $\beta$ the same score proof works through $4\beta$ since $l^{-1}$ is still absorbed by $b^{-1/2}\log b$. On the first bounded octave adjoining $B_0$ adjust the absolute constant, using $|f'_n|\le12W_n$. Convex secants on either side now bound the increase of $F'_n$ over $J$ by $C W_n B^{-3/2}\log B$. This proves (2).

A weaker rate needs no SQ160i expansion. Use [EQ227 §2](equilibrium227.md) for the per-site pressure difference on large auxiliary cubes of side divisible by $8\lfloor B^{1/40}\rfloor$, then take their volume limit for each fixed $B$. Apply the same finite tiling estimate. Compare to $B$ for ratios in $[1/2,2]$, then to $2B$ on the upper interval, using the corresponding auxiliary cubes. This gives (2) with $B^{-1/40}\log B$ in place of $B^{-1/2}\log B$. Either rate is summable after taking square roots on dyadic scales.

## 2. The same subtraction in all three periods

The positive unit vectors $a_t,a_{3t}$ have inner product $\sqrt{p_t}$, $p_t=Z_{2t}^2/(Z_t Z_{3t})$. Let $\theta=\arccos\sqrt{p_t}$. The distance on the unit sphere and (1) give
$$
 |\theta'|\le(\sqrt{I_t}+\sqrt{I_{3t}})/2\quad\text{a.e.},\qquad
 \int_J b\,|\theta'|^2db\le C W B^{-1/2}\log B .                 \tag{3}
$$
This controls the actual signed response even at the approach to a crossing. In particular $\int_0^\beta|\theta'|\le C\sqrt W$ by Cauchy on each octave and by $\int_0^{B_0} f_n''\le12W_n$. Taking the full-action speed in place of the row speed would cost order $\sqrt W\log(1+\beta)$ by [MP259 (4)](price259.md) and the same octave argument.

For an exact mesh, use the scalar
$$
 \widetilde q(a,b)=\exp\{2F_{2t}((a+b)/2)-F_{2t}(a)-F_{2t}(b)\}.
$$
It is at most one by convexity and at least the original full-field $q$. The common subtraction cancels exactly in
$\log(1/p_t)=F_t+F_{3t}-2F_{2t}$. The chord proof of SW259 (4) therefore gives
$$
 \min(p_t(a),p_t(b))\,\widetilde q(a,b)^2>8/9
 \quad\text{on every interval}\quad\Longrightarrow\quad
                    u_{3t}(\beta)<1/31.                            \tag{4}
$$
Indeed the two positive terms are below their chords and the chord deficit for $F_{2t}$ is at most $-\log\widetilde q$ throughout. A crossing of $u_t=2-\sqrt3$ would force $1/p_t\ge9/8$. Here $u_n=\operatorname{Tr}(T_b/\|T_b\|)^n-1$ at the indicated coupling. SW259 uses continuation from the rank-one start. This keeps all levels, with no assumption on overlaps or sector probabilities.

With $0<\eta<\tfrac12\log(9/8)$, bisect when $-\log\widetilde q>\eta$. By [MP259 (2)](price259.md) and the secants just proved, each octave starting at $B$ needs at most
$$
               C(1+\sqrt{W/\eta}\,B^{-1/4}\sqrt{\log B})
$$
exact comparisons. Start separately on $[0,B_0]$, with $O(1+\sqrt{W/\eta})$ by the action range, shortening initial intervals if needed. Summation gives **$O(1+\sqrt{W/\eta})$** comparisons in total since $\log(1+\beta)=O(\sqrt W)$. The weaker pressure input gives the same total with $1/80$ in place of $1/4$ per octave. This bypasses the logarithmic lower factor for meshes constrained by full-field affinity. It does not improve the cost of estimating that affinity by sampling. The constants here are existence bounds.

## 3. Costs, controls and decision

* The exchange observable of SW259 has mean $q$, and $\widetilde q=q e^{W_{2t}(K(a)+K(b)-2K((a+b)/2))}$. Even if $\widetilde q$ is bounded below, $q$ can be tiny. Hoeffding for this rescaled observable at tolerance $\delta$ and failure probability $\zeta$ uses $\lceil(\widetilde q/q)^2\log(2/\zeta)/(2\delta^2)\rceil$ independent pairs. For the row score in (1), draw $Y_n$ from its own law, two independent completions given that **same** $Y_n$ and an independent full pair. The mean of half the squared action difference of the full pair minus half that of the conditional pair is $I_n$. Its range lies in $[-72W_n^2,72W_n^2]$. Sharing the two completions would instead return the full information.
* Independent systems add information and pressure. For $r$ copies the right sides of (1)–(3) for the scores or their squared speeds scale by $r$, with the subtraction also multiplied by $r$. The angular bound uses the tensor vectors, whose affinity is $p_t^{r/2}$. Repeated observations on one hidden field need their actual joint likelihood. See [the source comparison](sources261.md).
* A symmetric positive two-state transfer with arbitrary positive Perron probabilities and excited ratio $r(b)$ growing continuously from zero to $e^{-g/m}$ gives $p_t^{-1}=1+x(1-x)^2/(1+x^2)^2$ with $x=r(b)^t$. For $g\to0$ and fixed $t/m>0$ the endpoint angle tends to zero. The sweep reaches $\arcsin(1/3)$ and fails (4) even for vanishing Perron mass on one sign. For a fixed positive $g$ and sufficiently large fixed $t/m$, monotone $r$ keeps the angle below the threshold with a margin. Adding identical independent Gaussian variables of precision $b$ per site on a positive coupling interval changes the full pressure curvatures and leaves $p_t$ unchanged. Thus losing the leading information permits either outcome. The massless even scalar of DP256 §4 fails the required heat seed. A static extra factor invalidates the rank-one start.
* Given (4), [DP256](drift256.md) yields a fixed physical norm loss on the entire finite centered space after any wait on all cubes of side at least $6t$ for large $t$ at fixed physical $t/m$. Take stationary volume first and then the common fixed-positive-time Grams on a total match with constants as in SW259 §4. Both the premise and the interacting construction remain open.

**Decision.** Use the common subtraction for deterministic comparisons. For the physical estimate keep the component of the two row velocities that changes their relative angle. Even (3) still allows many order-one crossings on the [UV235](outside235.md) schedule. Test the relative component at the first crossing before paying the two row speeds separately. Same-family working argument only.

The finite diagnostic initially required retained information above an arbitrary $10^{-5}$. The length-12 bit at $b=0.37$ has only about $1.41\cdot10^{-6}$. The script now tests strict positivity and the independent matrix derivative, retaining this case.
