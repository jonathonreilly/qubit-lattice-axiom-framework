# SF117. Spatial block seams and the cost of local exceptions

20 December 2026 UTC. Working Wilson argument, OpenAI GPT-6.3 Astra max, lead and same-family critic. The analytic comparisons in [AC116](affine116.md), [TC116](blocks116.md), [SE116](external116.md) and the plaquette tail of [LR114i (2)](likelihood114i.md) on the ordinary circle as in [PF115 §2](prefix115.md) are inputs. No independent or formal check. No empirical or framework input.

## 1. A bound on the entire interval

Use [round 116 §1](sources116-slow.md) exactly, including probability Haar, four-dimensional isotropic pure Wilson SU(2), action $\beta(1-\operatorname{ReTr}U_p/2)$, both magnetic halves, temporal integrations and true Perron division. Write $A,C'$ for complete rows at lag $u=d$ or $T/2$ on the same circle. Take $m$ dyadic, $s=m^{12}$, $V=s^3$, $S=s/m$, $T\sim m^{3/2}$ as there, $\frac14\log m<\beta\le m^{25/4}$. All estimates are at finite cutoff. For any fixed $B>0$ set $b=\log(2\beta)$ or $b=\log m$. In the latter case first restrict to $\beta\ge K_B b$. Use
$$
 R\asymp_B\min\{(\beta/b)^{1/8},\sqrt{u/b}\},\qquad
 N=\sqrt R,\qquad H=\beta N/R^2 .
$$
Round $R$ down to a power of four after multiplying the minimum by a sufficiently small constant. Thus $R\mid s$, and $N$ is integral. The first choice of $b$ always works eventually. With the second choice at smaller $\beta$ retain TC116 instead.

There is a Gaussian display of $D\le C_B V b/R^{3/2}$ quaternion averages, each of norm at most one, plus an initially independent forest. Denote the common record by $Y_h$ at precision $h$. Then
$$
 \begin{split}
 I(A;C'\mid Y_H)&\le C_B V e^{-B b},\\
 I(A;C')&\le 2D\log(1+H)+C_B V e^{-B b}.                         \tag{1}
 \end{split}
$$
In particular with $b=\log(2\beta)$ the full row information per spatial site tends to zero even at logarithmic running. The first line has no factor $n$ from a cap and needs no simultaneous good event on a macroscopic volume.

Use $2\le n\le S^3$ and SE116's conditional likelihood $L_h$ and mean contrasts $x,y,z$ of the displayed averages, on the **original** posteriors given the same forest and observations. For $t=1/n$ put
$$
 F(h)=E e^{-tL_h}(x\cdot y-(1-t)|z|^2/2),\qquad W(h)=n(1-E e^{-tL_h}).
$$
For $0\le a<c\le H$,
$$
 \begin{split}
 0\le W(0)-\int_0^H F(h)\,dh &\le C_B V e^{-Bb},\\
 \int_a^c E e^{-tL_h}|x\cdot y|\,dh
   &\le 4D\log\frac{1+c}{1+a},\\
 \int_a^c |F(h)|\,dh
   &\le 8D\log\frac{1+c}{1+a}+W(c).
                                                                    \tag{2}
 \end{split}
$$
In the logarithmic bound one can use $4+h$ throughout in place of $1+h$. These estimates charge whole common histories. Even for $b=\log m$ with $B$ arbitrarily large they fall short of the strict late bound and the early power $S^\rho$, $\rho<3$. The unconditional second line of (1) is not a best scalar upper. In particular [TC114 (1)](tensor114.md) gives $I_d\le(1-2d/T)^{-1}G_{2d}$ for $G_j=\log\operatorname{Tr} R_{\rm tr}^j$ with normalized transfer $R_{\rm tr}$. At $u=T/2$ the kernel square divided by $Z_T$ is bounded by the product of the two kernel diagonals divided by $Z_T$, by positivity. Comparing to the normalized diagonal product gives $I_{T/2}\le2G_{T/2}-G_T$. The [FT67 (1)](finite67.md) upper on these traces can be stronger. The point is to bound an actual interval and allow a coarser separating observation, while keeping its signed integral.

## 2. A forest and a deterministic inequality

In the middle of each of the two arcs take a strip of $w=2+N\lceil J R^2 b/N\rceil$ spatial layers. Choose $J$ large, then the small constant in $R$ so $w\le u/4$. Partition every layer identically into cubes of $R^3$ vertices. Within each cube take the tree of all nonwrapping internal $x$ links, the internal $y$ links at $x=0$ and internal $z$ links at $x=y=0$, in local spatial coordinates. Include the temporal links between successive cube origins within the strip. This is a forest with one component per spatial cube per strip. By independent vertex rotations off the targets (AC116 §1) its values are product Haar independent of both targets. Given the forest, transform it to identity, also transforming the exterior interactions. No other variables have been observed. Call all nontree spatial links inside cubes and temporal links between layers of the strip the core, excluding tree links.

A seam consists of the $R^2$ crossing links from one cube to the next in one fixed positive spatial direction, repeated for a consecutive time group. Each end layer is a singleton group. Partition the interior into groups of $N$ layers. Use **one arithmetic mean** $Q_i$ over the $M_i$ links of each seam, $M_i=R^2 N$ or $R^2$. Then
$$
       D=6(V/R^3)(2+(w-2)/N).
$$
Observe $hQ_i+B_h^i$ with independent standard four-dimensional Brownian noises. Keep the list through $h$, including the same forest. In particular there is no factor of $M_i$ in the precision of a mean.

Here is the estimate for fluctuations needed below. Work in tangent ball charts of AC116, initially centered at identity on the core and at one common unit direction on each seam. Some links may be fixed, with zero variation. Allow arbitrary centers on a whole fixed seam, and on individual fixed core links provided every seam with a comparison below using such a core link is fixed. A fixed ordinary link can still have its usual chart center. End spatial layers are held fixed. Let $v$ be ambient tangent variations at the centers, $P_p$ the derivative there of the unit plaquette quaternion, and $\bar v_i$ the mean on seam $i$. Then
$$
 \sum_e |v_e|^2\le C R^4 \sum_{p\ {\rm internal}}|P_p v|^2
                      + C\sum_i M_i|\bar v_i|^2.                  \tag{3}
$$

* For any face solve for one unknown variation. Its norm is at most $|P_p v|$ plus the norms of the three others, by quaternion isometries. An internal $y$ chord uses successive $xy$ squares to $x=0$. A $z$ chord uses $xz$ then $yz$ at $x=0$. A temporal chord uses the spatial tree path to the origin on both layers. Each uses at most $3R$ different faces. In a cube and layer there are $O(R^3)$ such chords. Cauchy and summing give the $C R^4$ bound for all core links.
* On an unfixed seam, adjacent crossing variations have **difference** of norm at most the plaquette derivative norm plus the two intervening core variations. Indeed the two parallel centers agree and the two transverse centers are identity, so the common differential is an isometry applied to the difference. For a fixed time, connect to the seam origin. On an $x$ seam go first in $z$ at $y=0$, then in $y$. The $z$ corrections on the two sides use disjoint $xz$ strips as $z$ changes, the $y$ corrections disjoint $xy$ strips as $y$ changes. On a $y$ seam go in $z$ at $x=0$ then $x$. The corrections use disjoint $yz$ strips, then tree links. On a $z$ seam go in $y$ at $x=0$ then $x$, all tree. These paths use at most $C R^2$ faces with bounded repetition. Squaring and summing over $R^2$ positions costs $C R^4$ per layer, bounding fluctuations about the spatial mean there.
* For two consecutive times in the same seam, a single crossing difference uses the mixed face and at most two temporal chords. Thus the sum of squares over the $R^2$ positions costs $C R^3$ times the local sum of squares of plaquette derivatives. By Jensen this also bounds $R^2$ times the squared difference of the spatial means. Over the group use the elementary path inequality $\sum|a_j-\bar a|^2\le N^2\sum|a_{j+1}-a_j|^2$. The cost is $C R^3N^2=C R^4$, explaining the length choice. In all counts the neighboring cubes and layers have bounded overlap. The mean term in (3) completes the proof.

**Sharpness for this tree.** Even pinning every crossing link does not improve the power $R^4$ in (3). At flat centers take an infinitesimal scalar gauge potential in one fixed color, repeated in every cube,
$$
 \varphi(x,y,z,t)=a_t\,\frac{\min(z,R-1-z)}{R}
$$
with $a_t=(-1)^t$ on interior layers, zero at the two ends. Start with its gradient and then zero out the $z$ tree links at $x=y=0$. All other tree variations, seam variations and end spatial variations vanish. The removed links have squared norm at most $w/R$ per cube and bounded face incidence. The original curl was zero, so the remaining curl has squared norm at most $Cw/R$ per cube in the global sum. Temporal variations cost at least $c wR^3$ per cube for large $R,w$. This is an obstruction to stronger coercivity in this chart. It says nothing against a faster decay estimate exploiting the support of these modes.

## 3. Reveal exceptions locally

Fix the terminal record. Let $\delta=K_0 R^2\sqrt{b/\beta}$, with $K_0$ large depending on the desired error, then choose the prefactor of $R$ small so $\delta<1/10$. Use the following extra information $E$ **only** to bound the terminal remainder.

1. Record the flags of core links outside the angular $\delta$ cap at identity. On each seam flag failure of either $||Y_{H,i}/H|-1|\le\delta$ or of having every link in the $\delta$ cap at the observed unit direction. Here $Y_{H,i}$ denotes just the corresponding Brownian observation. Also flag every seam incident to a cube column with a core failure in the strip. Reveal the exact values of the failed core links and all flagged seams. In choosing centers for (3) use their actual values on these links. All other centers are the ordinary ones.
2. On each internal face use the dominating action $\Phi$ of AC116 (3) in the remaining cap variables, with the first revealed values held fixed. Write the original normalized action as $g_p=|p-1|^2/2$. Independently given the field and record, accept this face with probability $\exp[-\beta(\Phi-g_p)]$. Record all flags and reveal every remaining link of each rejected face. These last links keep their ordinary chart centers even when pinned.

Each flag probability is $\le C_{B'} e^{-B'b}$ for any prescribed $B'$ by choice of constants. For a core link telescope the same face fillings as in (3), now with chord distances to identity. Two members of a seam differ by at most $C R^2$ times the maximum local face chord, by the spatial paths and at most $N$ temporal steps of cost $O(R)$ each. Use LR114i (2) on each face with cutoff $C_{B'}\sqrt{b/\beta}$ and the Gaussian tail at scale $\sqrt{b/H}\le R^2\sqrt{b/\beta}$. Chord and angular distance differ by at most a fixed factor. All unions **per test** involve polynomially many terms in $e^b$, even for the column rule. AC116's affine action equals the old action when the face chord is at most $C_{B'}\sqrt{b/\beta}$, since the Taylor remainder on the remaining variables is $O(\delta^2)$. Thus a rejection has the stated probability too.

Given the record, flags and all revealed values, the remaining variables in the strips range over product caps. The failures and the column rule constrain only data now given, apart from the ordinary successful cap conditions. The rejected face factors are scalar since all their arguments are fixed. Every accepted face carries precisely the dominating action, including if another face later pinned one of its arguments. The seam likelihood is an ordinary Gaussian tilt on the mean. This order matters. Merely restricting to small plaquettes would leave a nonproduct domain.

We price $E$ even though its revealed values are continuous. Only nontree links are revealed in these extra steps. For either target $F_0$, and also for both together,
$$
                     I(F_0;E\mid Y_H)\le C_B V e^{-Bb}.           \tag{4}
$$
Let $\sigma$ be the discrete flags and $J_\sigma$ the subset of revealed links. Their labels are determined by the flags. For any fixed $J$ the density of those links before flags given $Y_H,F_0$ relative to product Haar is bounded by $\exp C_J$, with
$$
 C_J\le C\beta |J|+ C\sum_{i:\,i\cap J\ne\varnothing} (H+|Y_{H,i}|).
$$
Indeed hold all other links fixed, compare the oscillation of the incident faces and the Gaussian terms, then mix. The density after specifying $\sigma$ is bounded by $\exp C_{J_\sigma}/\Pr(\sigma\mid Y_H,F_0)$. Compare the revealed values to product Haar for this subset, and use the entropy chain rule. The resulting upper is $2{\cal H}(\sigma)+E C_{J_\sigma}$, with $\mathcal H$ discrete entropy. There are $O(V w)$ flags, each can cost polynomially many pins, and $E|Y_{H,i}|^2\le 2H^2+8H$. Subadditivity, the binary entropy bound and Cauchy against each pin event give (4) by taking $B'$ sufficiently large. There is no volume factor in the required choice of a local cutoff.

## 4. Decay after this reveal

All estimates now hold for almost every admissible fixed record, flags and values. Put $a=C_*[\sqrt{b/\beta}+\delta^2]$. By AC116 §2 with half of the positive differential square retained, the face Hessian on free variables costs at least
$$
       \tfrac12\beta |P_p v|^2-C\beta(a+\delta^2)|v|^2_{\partial p}.
$$
Here the derivative is at the centers as in (3), even for the final ordinary pinned arguments, whose chart coordinates are constants within the caps. A rejected face has zero free derivative. The first revealed exceptional values were parameters before the affine expansion. At an ordinary seam the negative log display Hessian is at least
$$
 H|\bar v_i|^2-C H\delta M_i^{-1}\sum_{e\in i}|v_e|^2 .
$$
Project the first differential of the mean onto the common tangent plane, and bound its second differential against the residual of length $O(\delta)$. The end seams have no free variables. On all interior seams $H/M_i=\beta/R^4$. The Haar Hessian costs at most a constant per link. Since $R^4(a+\delta^2)$ can be made arbitrarily small, (3) gives a lower $c\beta/R^4$ times the identity for the full negative log Hessian.

Apply the weighted Neumann proof of AC116 §3 on the product of the free balls with time exponent $\gamma=c_1/R^2$, temporal links dated by their initial endpoint. Across faces the symmetrization cost per row is $C\beta\gamma^2$. Between distinct links of a mean the Hessian blocks are bounded by $C H/M_i^2$, hence the row cost is at most $C(\beta/R^4)(\cosh(\gamma N)-1)$. Both absorb for small $c_1$. End spatial layers are fixed on their caps or at their revealed values. The neighboring mixed faces give boundary derivatives with free gradient at most $C\beta\sqrt V$ on one layer at each end. Neither display nor rejection couples an end directly to the other. Moving the free end data in their caps, the mixed log oscillation of the integrated strip is at most
$$
                C\beta R^4 V \exp[-\gamma(w-4)] .
$$
The domains stay fixed on this move: all data for failed tests have been pinned, and success on a face is a smooth density factor. The column flags depend only on the already recorded core flags. As in SE116 §4 the two strips leave two disconnected exteriors. Integrate the crossed ratio against a second copy and project onto the target rows. This bounds $I(A;C'\mid Y_H,E)$ by $C_B V e^{-Bb}$ for large enough $J$. Adding (4) bounds $I(A;C'\mid Y_H)$ since one may add $E$ to the second target.

To finish (1) add $Y_H$ to the second target. Given the independent forest, data processing and the Gaussian channel bound give $I(A;Y_H)\le 2D\log(1+H/4)$ by a trace bound on the covariance of $Q$ and Gaussian maximal entropy. For (2) the bounded-signal innovation calculation TC116 §1 gives $W(a)-W(c)=\int_a^c F$. Use $0\le W(H)\le I(A;C'\mid Y_H)$. Conditional Hölder with one target gives $E e^{-tL_h}|x|^2\le E|x|^2\le 4D/(4+h)$ by projection and the estimator $Y_{h,i}/(4+h)$ for $Q_i$ (signal norm at most one), likewise for $y$. Integrate and use $2|x\cdot y|\le|x|^2+|y|^2$. The nonnegative square integral is at most the absolute cross integral plus $W(c)$ by the exact signed identity. This proves (2).

## 5. What this buys

At $b=\log m$ the only remaining integral can use $O(V b/R^{3/2})$ mean quaternions. With two independent four-posterior batches on one common history the bracket estimator has magnitude at most $12D$, giving second moment at most $144D^2 H^2$ over uniform precision with exact likelihood as in SE116. Each true independent repetition raises the affinity to the corresponding power. The forest and the $R^2 N$ members of a mean are not repetitions. In particular the saving does not come from independently drawing each member of a mean. At $b=\log(2\beta)$ the polynomial-in-$\beta$ rather than polynomial-in-$m$ remainder is useful only on the scale it bounds.

The mean term is needed even with the end layers held fixed. At flat centers choose nonconstant real labels on the spatial cubes. Take their discrete spatial gradient, in one color, times $\sin(\pi t/(w-1))$ for layers $t=0,\ldots,w-1$, with all temporal variations zero. Only crossing links vary. The spatial curl is zero and the mixed curl is the time difference. Thus the ratio of total squared norm to squared curl is $[4\sin^2(\pi/(2(w-1)))]^{-1}\asymp w^2\gg R^4$. A constant variation all the way to the ends would miss the Dirichlet condition. At a massless oscillator shell the early deficit is at least $c(S/\log S)^3-1$ by SE116 §5. Even the new extensive upper is too large to exclude it. A hidden fair sign can retain the whole late threshold. A fixed large physical mass passes the two scalar tests of CR116. These are discrimination controls, not Wilson inputs. Next estimate the **net** signed response for these seams at the same two lags. The large number of sites cannot be replaced by the number of independent physical cells without a further dynamical bound.

The $R$-dependent estimate above uses explicit fillings. Compare the fixed-cell forest discussion of the [solidSF Research Team, §2.6](https://research.solidsf.com/yang-mills-paper.pdf#page=7), which reports a finite linear curl estimate via a filling table. No result or formal certification from there is used. [Exact finite checks](seam117.py) test the path counts and information controls only.
