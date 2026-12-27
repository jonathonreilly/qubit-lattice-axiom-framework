# AC228. Action released by the very link carrying a slow Wilson residual

27 December 2026 UTC. Same-family working proof. Ordinary four-dimensional isotropic pure SU(2) Wilson law, probability Haar, action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$, $\beta\ge1$. Use a torus of periods at least four or any finite subset of links with every incident face and arbitrary pins. Distinct links on one face are neighbors. Write $P_i$ for conditional averaging at a free link, $h_i=I-P_i$, $H=\sum h_i$, $D(f)=\langle f,Hf\rangle$, $g_i=h_i f$. Write the incident sum of half traces as $U_i\cdot S_i$ in unit quaternions and put
$$
 s_i=|S_i|\le6,\qquad d_i=s_i-U_i\cdot S_i .
$$
Thus $\beta d_i$ is exactly the action removable by optimizing link $i$. Large $d_i$ can occur at zero first derivative, for instance at an antipode.

## 1. Result

There are absolute $p>0,C<\infty$ such that for every $f\in\operatorname{ran} 1_{[0,1/2]}(H)$,
$$
  \boxed{\quad X(f)=\sum_i E (1+\beta d_i)^p |g_i|^2\le C D(f).\quad}  \tag{1}
$$
Also $X(f)\le C(D(f)+\beta^p\|Hf\|^2)$ for **every** $f$. No gauge restriction. Unlike [ED227](exterior227.md) and [EQ227](equilibrium227.md), the observation does not move even one step from the active link. There is no auxiliary size requirement. A tilted Haar tail alone cannot give this since $|g_i|^2$ can depend on that very link.

Use [CS196 (3), (4), (7) and the iteration after (8)](crit196.md) as working inputs. They are conditional on **each** exterior of an adjacent pair and use the scalar comparison of [HR195 §1](refresh195.md).

## 2. The cost of two opposite weights

Fix the pair $i,j$ and its exterior. By round isometries write $x=U_i,y=U_j$, exponent up to a constant $\beta(x\cdot y+a\cdot x+b\cdot y)$ with $|a|,|b|\le5$. Now $s=|a+y|$, $d=s-x\cdot(a+y)$, $w=(1+\beta d)^p$. Always $P_i w\le C$ for $0<p\le 1$ by the tilted Haar normalizer ratio at full and half tilt, since $P_i e^{\beta d/2}\le C$. The key reverse bound is
$$
             (P_j w)(P_j w^{-1})\le 1+C p^2                          \tag{2}
$$
uniformly for all sufficiently small $p>0$. Both evaluations keep the same $x$ and exterior.

Indeed condition on $x$. Put $n=1+\beta|b+x|$, $\sigma=n^{-1/2}$, $p_0=(b+x)/|b+x|$ with arbitrary pole at zero, $S=|a+p_0|$ and
$$
                R=d(p_0)+\sigma^2/(S+\sigma).
$$
The chord tail outside $|y-p_0|\le M\sigma$ is at most $C e^{-cM^2}$ for $M\ge1$ by tilted Haar. A two-plane projection perpendicular to both $p_0$ and $x$ has density at most $Cn$ by the disk argument of CS196 (4). Hence
$$
 \Pr_j(d\le h,\ s\le v)\le C n h v,                                    \tag{3}
$$
since the projection of $a+y$ has squared length at most $2sd$. The projected disk need not be centered at the origin.

On the chord event, $d\le C M^2 R$. If $S>2M\sigma$, use
$|\sqrt d-\sqrt{d(p_0)}|\le C M\sigma/\sqrt S$
by writing $\sqrt{2d}=\sqrt s\, |(a+y)/s-x|$. Otherwise $s\le 3M\sigma$ and $R\ge\sigma/(2M+1)$. For the other tail take $0<r<1/8$ and $M=r^{-1/8}$. In the former case if $d(p_0)>C_1 M^2\sigma^2/S$ with sufficiently large absolute $C_1$, then $d>rR$ on the chord event. Otherwise $R\le C M^2\sigma^2/S$ and $s\le2S$, so (3) costs at most $C r M^2$. When $S\le2M\sigma$, $R\le C M\sigma$ and (3) gives the same cost. Thus $\Pr_j(d\le rR)\le C r^{1/2}$. In particular
$Z=\log[(1+\beta d)/(1+\beta R)]$
has a uniform exponential tail on both sides. For independent conditional copies $Z,Z'$ the product in (2) is $E\cosh(p(Z-Z'))$. Taylor's inequality gives (2). In $L^2(w)$ the squared norm of the conditional averaging operator $P_j$ is at most this bound by conditional Cauchy. In particular
$$
 \operatorname{Re}\langle w v,h_jv\rangle\ge -Cp^2\|\sqrt w v\|^2 .
$$

## 3. A neighbor after resetting the active link

Still in the conditional pair law put $b'=P_i f-E_{ij}f$, $g=P_jb'$ and $u=h_j b'=b'-g$. We claim
$$
                   \|\sqrt w u\|^2\le C\|u\|^2 .                       \tag{4}
$$
All constants are uniform. The CS196 inputs here are
$$
 \|b'\|^2\le C\beta^{11}\|u\|^2,\quad
 \|\nabla_x u\|^2\le C\beta\|u\|^2,\quad
 \|1_{s\le 3\delta}g\|^2\le C\|h_i g\|^2\le C\|u\|^2                 \tag{5}
$$
for a sufficiently small fixed $\delta>0$. The second follows by differentiating $g$, using the prior-update score estimate on $b'$ for each of three frame derivatives. The last is the small-staple iteration for the centered $x$-only function $g$, with $h_i b'=0$. It implies the corresponding bound for $b'$ by addition. Take $\beta$ large as $w$ is bounded on compact coupling ranges.

* For $s\ge\delta,\ d\le\delta$, use $q=x\cdot(a+y)$ and $A=E\,d(2s-d)|u|^2$. Round integration by parts with $\Delta_x q=-3q$ gives $\beta A\le18\|u\|^2+2\sqrt A\|\nabla_x u\|$. Thus $\beta A\le C\|u\|^2$, paying even the weight $\beta d$ on this region.
* Put $J=\{d\le\beta^{-1/2}\}$. The $b'$ mass on $J^c$ is at most $C e^{-c\sqrt\beta}\|u\|^2$ by integrating in $x$ first and (5). Where $n\le\beta^{1/4}$, (3) gives $P_j1_J\le C\beta^{-1/4}$. Writing $(1-P_j1_J)g=P_j(1_{J^c} b')+P_j(1_J u)$ gives squared $g$ mass there at most $C\beta^{-1/4}\|u\|^2$. This pays $w\le C\beta^p$ for $p<1/4$.
* Where $n>\beta^{1/4}$, the conditional probability of $|y-p_0|\ge\delta/8$ is at most $C e^{-c_\delta\beta^{1/4}}$. To pay $g$ on $d\ge\delta$, either $d(p_0)<\delta/2$ and the event is this rare, or $J$ is this rare by the Lipschitz bound $2$ for $d$. In the latter case use the same subtraction. The $b'$ term there was already paid on $J^c$.
* It remains to pay $s\le\delta$. The $b'$ term even on $s\le3\delta$ costs $C\|u\|^2$ by $P_i w\le C$ and (5). For $g$ only $n>\beta^{1/4}$ remains. If $S>2\delta$ the event is exponentially rare given $x$. If $S\le2\delta$, replace $g$ by $P_j(1_{s\le3\delta}b')$. Conditional Cauchy charges the omitted term in squared weighted norm at most $C\beta^p e^{-c_\delta\beta^{1/4}}\|b'\|^2$, absorbed by (5). Use (2) on the retained projection.

This proves (4). All uses of the polynomial in (5) were against exponentially small probabilities.

## 4. Test the common low space

Put $w_i=(1+\beta d_i)^p$, $v_i=h_i(w_i g_i)$ and
$$
 Y=\sum_i\sum_{j\ne i,\ j\not\sim i}\|\sqrt{w_i}h_j g_i\|^2.
$$
Then
$$
 \tfrac34 X(f)+Y-CD(f)\le
 \operatorname{Re}\langle\sum_i v_i,Hf\rangle
 =\operatorname{Re}\sum_i\langle w_i g_i,h_i Hf\rangle .             \tag{6}
$$
Indeed the diagonal yields $X$. Nonneighbors have commuting conditional averages and $w_i$ is independent of link $j$, giving precisely $Y$. On ordered neighbors expand
$$
 h_i h_j f=h_j g_i+u-P_i h_j f .
$$
The first term costs at worst $Cp^2\|\sqrt{w_i}g_i\|^2$ by (2). For the others (4) and $P_i w_i\le C$ give a weighted norm at most $C(\|g_i\|+\|g_j\|)$ since $u=h_j f-h_j g_i$. Integrate the pair estimates before summing, use degree 18, choose $p$ sufficiently small and apply Young's inequality. The projection in $v_i$ is essential. Without it the nonneighbors need not give the mixed squares.

On the band let $L$ be the supremum of $X(f)/D(f)$ over positive denominators. It is finite since $w_i\le (1+12\beta)^p$. By (6) and Cauchy the right side is at most $\sqrt{X(f)X(Hf)}\le L D(f)/2$. Here $Hf$ remains in the same band and $D(Hf)\le D(f)/4$. Thus $3L/4-C\le L/2$. Empty bands modulo the kernel are trivial. For arbitrary $f$ instead note
$$
 \|\sum_i v_i\|^2\le C\beta^p(X+Y).
$$
Indeed diagonal and neighbor terms use $\|v_i\|^2\le C\beta^p\|\sqrt{w_i}g_i\|^2$. Else $\langle v_i,v_j\rangle=\langle h_j v_i,h_i v_j\rangle$ and $\|h_jv_i\|^2\le C\beta^p\|\sqrt{w_i}h_jg_i\|^2$. Apply Cauchy in (6) to obtain the second assertion of §1.

## 5. What is excluded and what survives

For the low conditional band of [PC227 (2)](alternate227.md), the part of $D_z^w$ charged at $\beta d_i>L_0$ is at most $C(1+L_0)^{-p}(W/M) D_B$, since the maximum sine weight is at most $C W/M$. This also covers the full band on arbitrarily unlikely pins. It rules out concentration of update loss at a single movable defect **if optimizing its charged link releases diverging action**. A large plaquette can remain in a locally stationary background. No bound on its fraction is implied by (1).

Test at $t=A_0/m^2$, $\beta\asymp\log m$, inverse spacing $m\to\infty$, on boxes with $R\ge100/\sqrt t$, volume large at each cutoff. With a sufficient remaining core estimate and coverage, PC227 (3)–(4) would give a fixed physical loss after any prior wait on the periodic transfer with both spatial half weights, temporal integration and the actual Perron divisor. This implication sends the outer time arc to infinity first. Neither this estimate nor [GA30.5](activation30.md#limits-and-discrimination) is proved. On the Gaussian of PC227 §5 the lowest linear sine has conditional residual proportional to a standard normal $Z$ and action excess $Z^2/2$. Its moment ratio in (1) is $E[Z^2(1+Z^2/2)^p]$, the same for mass $4/m$ and $m^{-2}$, while the latter violates PC227 (2) for $A_0=1$. A concentration-only argument therefore still allows an arbitrarily slow bulk wave.

**Decision.** Keep the actual charge restriction. Test also the small-staple region and then the variation of a low direction in an $O(\beta^{-1/2})$ neighborhood of each sufficiently strong conditional pole. Seek a signed collective estimate there. Nontrivial total matching, uniqueness and the physical rate remain open. [Finite checks](active228.py). The common-weight step and source limits are in [the comparison](reading228.md). No independent or formal verification.
