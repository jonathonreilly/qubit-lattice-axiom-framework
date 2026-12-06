# Row 2273 · Open-cell loop witnesses for SU(2) Wilson fields

Committee Phase I probe, based on revision `d6286d10002cd77fc1e6aca07d882d9e07e710bd`.

**PROVED (author's hand proof).** On a fixed periodic array of $6^4$ cells, each witness excludes the target ball for the homogeneous Wilson measure at all sufficiently fine cutoffs on the weak-coupling sequence specified below. A marked partition-function comparison with growing free boxes proves the needed two-loop expectation bound. Reference centering repairs the nested argument. The conclusion is an obstruction on the last shell. A divergent sum over shells remains open.

## Registers, geometry and normalization

**CITED.** The construction of the tree, chords, frame conjugations and visiting sets is in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-forml3-astra62.md:104–138`. The share rule and diagonal norm are at lines 22–29. The norm, graph, ball and shell certificate are in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-crux-sketch-astra62.md:34–77,114–151`. The two prior witnesses are `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-dressedshell-opus.md:44–103` and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-windowtool-opus.md:85–164,166–224`. Both are by the same author. The checks and Wilson comparison below are by the author of this probe. The Wilson argument has had no independent review.

**PROVED (geometry).** Fix $b>0$, six coarse cubes in each periodic direction, $N=2^R\ge8$, $a=b/N$, $L=6N$ fine sites per direction and $V=L^4$. Fine coordinates below are in units of $a$. A tree path *from* an all-even anchor adds the odd coordinates in decreasing index order. For a positive direction-2 chord with tail $(3,2,0,t)$, $t=0,1$, both endpoints round to $(2,2,0,0)$. After a possible $+4$ step, the path to the tail takes $+1$. The path to the head takes $+2,+1$. The resulting closed word thus takes $+1,+2,-1,-2$ at height $t$, flanked by the outward and return direction-4 link for $t=1$. The first chord is on two cutting planes and has four visiting cells. The second is on one, and its two visitors are a subset of the four. Both words are stored at shell $R$ in distinct registers. Their labels have the same outer conjugation $K$. The direction-4 link $V_4$ transports the second plaquette to the first.

**PROVED (nested square).** At $o=(4,4,0,4)$ the same two tree paths give the elementary face square $P$. At stage one, in doubled spacing, the anchor is $(2,2,0,2)$ and the same words use straight two-link transports. They give the positively oriented $2\times2$ square $W$ at $o$. The physical vertex $o$ survives both steps, so both stored words are conjugated by the same $K_o$. Both chords are inside the same coarse face. Their visiting set is the same two cells, but their shell factors $R,R-1$ are independent under every allowed reference. Independence of individual coordinates *inside* one packet is unnecessary.

**PROVED (degree).** In the padded row-2073 graph a corner frame visits all 16 cubes at that corner. Every displacement in $\{-1,0,1\}^4\setminus\{0\}$ therefore gives a neighbour, and the containment rule permits no others. The six-cell period keeps these displacements distinct. Thus $\Delta=80$. If one deletes the identically factored frame wires before defining the graph, the loop and terminal-edge graph has $\Delta=64$. A positive edge cannot be contained in an intersection consisting of a single point. Conversely, each intersection of positive dimension contains a terminal edge, so the 16 all-nonzero displacements are exactly those lost. Both degree conventions are tabulated below. The degree 32 quoted as a sufficient lower bound is not the degree of either of these graphs.

**PROVED (norm and law).** Put $P_0=\bigotimes_{p,s}\rho_{p,s}$, and let $\sigma_x$ be its restriction to the packets visiting $x$. Each factor is a probability law, allowed to be joint within its packet. The sewn law has density $\prod_x f_x/Z$ relative to $P_0$, $Z=\mathbb E_{P_0}\prod_x f_x>0$. All factors are positive and local. With colour gaps $h^\pm$, $W_x^\pm=\bigotimes_{p\ni x}\rho_p^{(h^\pm-1)/32}$ and $B_x=(W_x^-)^{-1}T_x(W_x^+)^{-1}$, the diagonal entries of $B_x$ are $\sigma_x^{1/16}f_x$. The norm is $(\operatorname{Tr}|B_x-\sigma_x^{1/16}|^{16})^{1/16}=\|f_x-1\|_{L^{16}(\sigma_x)}$, with the ordinary trace. For continuous labels use the commutative $L^{16}$ integral, or its density with respect to the underlying measure. This is not the ordinary operator trace of a multiplication operator on a nonatomic $L^2$. Integrating the last shell against its reference and adjoining the density to power $1/16$ gives
$$
 d_x=\|D_{x,R}\|_{16}=\|f_x-\bar f_x\|_{L^{16}(\sigma_x)},\qquad
 \bar f_x=\mathbb E_{P_0}[f_x\mid{\cal F}_{x,<R}],\qquad
 d_x\le 2\|f_x-1\|_{16}.
$$
The inequality follows by conditional Jensen. Physical Haar frame factors have norm one and cancel from this expression in the frame presentation. The sewing estimates below also tolerate local compensators whose product is one. A finite quadrature must reproduce the specified marked laws to inherit a statement about a nonpolynomial mark. The physical measure used below is the actual continuous Wilson exponential.

## An independent Gaussian calculation

**PROVED (source law).** Write $k_j=2\pi n_j/L$, $s_j=|e^{ik_j}-1|^2$, $S=\sum_j s_j$, $A=s_1+s_2$, and use normalized uniform momentum averages. In each of three independent real colours use action $\tfrac12\sum_{p}F_p^2$, $F=dA_{\rm link}$. Quotient the link gradients and remove the four harmonic link modes per colour. No harmonic two-form flux is added. Equivalently, for a conserved loop current $J$ the characteristic function is
$$
 \exp\!\left[-\frac1{2V}\sum_{k\ne0}\frac{\sum_j|\widehat J_j(k)|^2}{S(k)}\right].
$$
To see this, Fourier-transform $d$ at each nonzero mode. The link quadratic form is $S$ times the projection perpendicular to the gradient symbol. A conserved current belongs to that perpendicular space. Gaussian completion of the square gives the formula and the real mode pairing counts each real degree once. The elementary loop in the $(1,2)$ plane has squared current $A$. Thus $v_1=\langle A/S\rangle'=(1-1/V)/2$ by axis symmetry. A prime here and below assigns the zero summand value zero.

**PROVED (stack, one-dimensional resolvent).** The translated current is the elementary current times $e^{ik_4}$. Set $t=s_1+s_2+s_3$. For $t>0$, let $r=(t+2-\sqrt{t(t+4)})/2$. The solution of $(t+2)g_j-g_{j-1}-g_{j+1}=\delta_{j0}$ on the line that decays at infinity is $g_j=r^{|j|}/\sqrt{t(t+4)}$, by substitution at $0$ and at $j\ne0$. Periodizing gives the exact fourth-momentum sum
$$
 L^{-1}\sum_{k_4}\frac{\cos k_4}{t+s_4}
 =\frac{r+r^{L-1}}{(1-r^L)\sqrt{t(t+4)}}\ \ge\ \frac{1}{(t+2)^2}.
$$
Indeed $r=2/(t+2+\sqrt{t(t+4)})\ge1/(t+2)$. The omitted $t=0$ slice has $A=0$. Thus the stacked covariance $c_{\rm st}$ is at least $\langle A/(t+2)^2\rangle_{123}$. In each direction $\langle s\rangle=2$ and $\langle s^2\rangle=6$ by orthogonality of the first two Fourier harmonics. Consequently $\langle A\rangle=4$, $\langle At\rangle=28$. Jensen under weight $A/4$ gives $c_{\rm st}\ge4/81$, hence $\kappa_{\rm st}=c_{\rm st}/v_1\ge8/81$. The signs of a centered standardized normal pair of correlation $\kappa$ are signs of two projections of a uniform planar direction onto normals at angle $\arccos\kappa$. Their expected product is $(2/\pi)\arcsin\kappa$. The stacked reading is at least $16/(81\pi)>56/891$, using $\pi<22/7$. For the rational comparison, $22/7-\pi=\int_0^1 x^4(1-x)^4/(1+x^2)\,dx>0$ by polynomial division. This checks and strengthens both quoted bounds without a time integral.

**PROVED (nested square, two sources).** The outer current is $T(k)J_1(k)$ with $T=(1+e^{ik_1})(1+e^{ik_2})$, by cancellation of the four internal oriented boundaries. For real sources $u,w$ the moment generator is $\exp[\tfrac12\langle (A/S)|u+wT|^2\rangle']$. Two derivatives of its logarithm give the mixed covariance $c=\langle(A/S)\operatorname{Re}T\rangle'$ and the outer variance $v_2=\langle(A/S)|T|^2\rangle'$. Independent reflection of either momentum cancels the $\sin k_1\sin k_2$ term, giving $c=v_2/4$. For $B=A|T|^2$, the one-direction identities $\langle4-s\rangle=2$, $\langle s(4-s)\rangle=2$ and $\langle s^2(4-s)\rangle=4$ give $\langle B\rangle=8$, $\langle BS\rangle=56$. These identities also follow by expanding powers through $\cos^3 k$ on this torus. Under the probability weight $B/8$ there is no zero-mode contribution. Jensen for $1/S$ gives $v_2\ge 8/7$. Since $v_1\le1/2$, $\kappa_{\rm ne}=c/\sqrt{v_1v_2}\ge1/\sqrt7$. This proof uses neither the rank of the torus curvature projection nor the single-edge incidence lower bound of row 2256.

**PROVED (bounded vector reading).** Standardize each of the three components of the two fluxes by $\sqrt{v_1},\sqrt{v_2}$ respectively. For $u(z)=ze^{-|z|^2/2}$, $\|u\|_\infty=e^{-1/2}$ and $u$ is globally 1-Lipschitz (radial derivative $(1-r^2)e^{-r^2/2}$, tangential derivative $e^{-r^2/2}$). Multiplying a centered Gaussian pair of covariance $C=\left(\begin{smallmatrix}1&\kappa\\\kappa&1\end{smallmatrix}\right)$ by $e^{-(x^2+y^2)/2}$ gives total mass $(4-\kappa^2)^{-1/2}$ and new cross-covariance $\kappa/(4-\kappa^2)$. Multiplying all three colour contributions and summing the three components gives
$$
 M_{\rm ne}(\kappa)=3\kappa(4-\kappa^2)^{-5/2}
 \ \ge\ M_{\rm ne}(1/\sqrt7)\ \ge\ 3/(32\sqrt7).
$$
This in particular verifies the prior $\sqrt3/128$ reading. No measured covariance enters either proof.

## What replacement actually does

**PROVED (the two expectations).** Let $X$ be the tagged finest packet, let $A_*$ be *all* its visitors, and let $Y$ read a different packet. Replace $f_x$ by $\bar f_x$ at $x\in A_*$, leaving all other cells as they were. Under the resulting normalized law $Q_0$, $X$ has exactly its original reference marginal $\rho_X$ and is independent of everything off that packet. This follows by integrating $X$ first. Put $c=\mathbb E_{\rho_X}\phi(X)$ and $h=(\phi(X)-c)\cdot\psi(Y)$. Then
$$
 \mathbb E_{Q_0}h=0,\qquad
 \mathbb E_{\rm sewn}h=\mathbb E_{\rm sewn}[\phi(X)\cdot\psi(Y)]
 \quad\text{if }\mathbb E_{\rm sewn}\psi(Y)=0 .
$$
The physical mean gives the second equality. The independent reference marginal gives the first. Neither requires preservation of the other packet's mean by replacement. For the stack, use one component sign on each finest packet, center the ridge sign, and replace its four visitors. Equally one can center the face sign and replace its two visitors, retaining all four cells as the support of the mark. For the nested test, center the **finest** vector and replace its two face visitors. The coarse-square read remains in the lower shell and can acquire a different mean. Each individual replacement preserves the reference conditional mean of that cell on the lower labels. Integrating the *whole* sewn density conditionally on all variables off $X$ would preserve every off-$X$ physical marginal. The per-cell replacements instead give the product of the separate conditional means, for which the counterexample below applies.

**PROVED (frames and the centering defect).** In the physical Wilson law, a common final Haar padding rotation rotates both vectors together. Conditioning on physical links and the other padding variables proves that the sign or equivariant vector on the second packet has physical mean zero. Averaging the product of the stacked component signs over this rotation gives $1-2\Theta/\pi$ by the area of the two spherical lunes, with both vectors transported to the common base. For the nested vectors the dot product is already invariant. At finite $\beta$, zero vector parts, central elements and the cut point have physical probability zero (condition on a link traversed once, whose conditional law has a Haar density). Use zero at these exceptional readouts. In the three-colour free comparison isotropy gives the same centering. A Haar rotation applied to **both** vectors always preserves their dot product. It does not prove $\mathbb E_{Q_0}[\phi\cdot\psi]=0$. That uncentered mean is $c\cdot\mathbb E_{Q_0}\psi$, and neither factor is forced to vanish for arbitrary product references.

**PROVED (counterexample to the inference about means).** On two signs take a physical law $(1+sxy)/4$, $0<s<1$, reference $P_0=\rho(x)\,\mathrm{Unif}(y)$ with $\rho(+)>1/2$, and two positive cell factors each equal to the square root of the physical density relative to $P_0$. After both replacements the $y$-weights are proportional to $(\sqrt{\rho(+)(1+sy)}+\sqrt{\rho(-)(1-sy)})^2$. The weight at $+$ is larger, although the physical $y$-mean was zero. This illustrates the logical error at `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-windowtool-opus.md:218–235`. The counterexample concerns the inference from independence and physical means. The centered estimate in the same note survives it.

**PROVED (sewing bound, including its local denominator).** Write $b_y=\|f_y\|_{16}$. Telescoping the replacements under the original reference, then using Hölder over the 16 parity colours, gives
$$
 Z|\mathbb E_{\rm sewn} h|\le\|h\|_\infty\sum_{x\in A_*} d_x\prod_{y\ne x} b_y .
 \tag{1}
$$
At one colour, supports are disjoint and the norm factorizes. Jensen bounds a replaced factor by the same $b_y$. No condition on shares enters.

**PROVED (independent resampling check).** Hold all packets except $X$ fixed, draw $X,X'$ independently from $\rho_X$, and let $F(X)=\prod_{x\in A_*}f_x$ with the other arguments kept fixed. The covariance identity with two independent draws gives exactly
$$
 Z\mathbb E_{\rm sewn}h=\tfrac12\mathbb E\!\left[
   (\phi(X)-\phi(X'))\cdot\psi(Y)\,(F(X)-F(X'))\prod_{y\notin A_*}f_y\right].
$$
Indeed the two cross terms integrate $\phi$ against $\rho_X$ independently of the density. In the product difference replace one visitor's $X$ by $X'$ at a time. Its $L^{16}$ cost is at most $2d_x$ by subtracting the same $\bar f_x$ from both values. All unchanged or copied-coordinate factors retain their $b_y$, and one colour still reads disjoint coordinates on the doubled product space. This proves (1) with prefactor $2\|\phi\|_\infty\|\psi\|_\infty$ for these marks, bypassing any statement about symmetries of a modified sewn law.

**PROVED (local version by deletion).**

Suppose $\|f_y-1\|_{16}\le\epsilon=1/[100(\Delta+1)]$. For a subset $T$ of cells write $Z(T)=\mathbb E_{P_0}\prod_{y\in T}f_y$ and $E_y=f_y-1$. A set of selected $E_y$ factors splits into independent graph components. Each connected component $Y$ has weight $w(Y)=\mathbb E\prod_{y\in Y}E_y$, $|w(Y)|\le\epsilon^{|Y|}$ by colour Hölder. At most $(4\Delta)^{k-1}$ connected $k$-sets contain a specified root. To encode a set use a canonical spanning tree, its ordered depth-first up/down traversal of length $2(k-1)$, and its $k-1$ outward neighbour choices. Let $N[Y]$ include $Y$ and its neighbours. Splitting the expansion at $v\in T$ gives exactly
$$
 Z(T)=Z(T-v)+\sum_{v\in Y\subset T\ {\rm connected}}w(Y)Z(T\setminus N[Y]).
$$
Induct on $|T|$ to bound $Z(T-v)/Z(T)\le\exp[1/(50(\Delta+1))]$. For the induction step divide by $Z(T-v)$. By successive deletions in smaller sets the quotient in each summand is at most $\exp(|Y|/50)$. With $u=\epsilon e^{1/50}\le1/[98(\Delta+1)]$ the sum of absolute values is at most $u/(1-4\Delta u)\le1/[94(\Delta+1)]$. For $D=\Delta+1$, $1-1/(94D)\ge1/(1+1/(50D))\ge e^{-1/(50D)}$. This also starts the induction from $Z(\varnothing)=1$.

For a connected $M\supset A_*$ containing all visitors of the marked packets, write $m=|M|$. In one telescope term expand just the factors outside $M$. Keep the union $B$ of the selected outside components adjacent to $M$. Summing the remaining selections gives $Z(\Lambda\setminus N[M\cup B])$. The marked expectation on $M\cup B$ costs at most $\|h\|_\infty d_x(1+\epsilon)^{m-1}\epsilon^{|B|}$ by colour Hölder, including the unexpanded factors in $M$. The deletion bound charges at most $\exp[(m+|B|)/50]$ for the quotient of partition functions. Each component of $B$ has a distinct chosen root in the outer neighbourhood of $M$ (choose its first such vertex in a fixed order). Dropping exclusions between rooted components gives
$$
 \sum_B u^{|B|}\le(1+u/(1-4\Delta u))^{m\Delta}\le e^{m/94}.
$$
Therefore, inside the ball,
$$
 |\mathbb E_{\rm sewn}h|\le C_m\|h\|_\infty\sum_{x\in A_*}d_x,\qquad
 C_m=(1+\epsilon)^{m-1}e^{m/50+m/94}.                         \tag{2}
$$
This argument applies to arbitrary positive compensators and arbitrary dependence within a packet. It only uses exact marked sewing and product independence on distinct factors.

**CHECKED (this probe, thresholds).** For $\Delta\ge32$, $C_2\le C_4\le1.141$ since $3/3300+4/50+4/94\le0.1235$ and $e^t\le(1-t)^{-1}$ for $0\le t<1$. For the stack take $m=4$, $\|h\|_\infty\le2$. Thus $|\omega|\le8C_4\max_{A_*}d_x$. For the nested pair take $m=2$, $\|h\|_\infty\le2/e$, giving in particular $|M|\le3.14\max_{A_*}d_x$. The original interpolation bound also yields $2.13\cdot 2\cdot(2/e)<3.14$ with the centered mark. The sharper uncentered inference is unnecessary. The following are *upper bounds inside the ball*, using $d_x\le2\epsilon$. A physical expectation strictly above the corresponding entry contradicts the ball.

| Graph | $\Delta$ | Stacked angular mean, at most | Nested bounded mean, at most |
|---|---:|---:|---:|
| Padded frame graph | 80 | $18.256/8100$ | $6.28/8100$ |
| After exact frame deletion | 64 | $18.256/6500$ | $6.28/6500$ |
| Using only the lower degree bound | 32 | $18.256/3300<0.0056$ | $6.28/3300$ |

**PROVED (error budget).** With the displayed conservative test constants, the supremal one-sided loss from the exact torus Gaussian expectation is $(2/\pi)\arcsin\kappa_{\rm st}-18.256/[100(\Delta+1)]$ for the stack and $M_{\rm ne}(\kappa_{\rm ne})-6.28/[100(\Delta+1)]$ for the nested pair. Strictly smaller losses suffice. Already the *original* Gaussian bounds pay $14/891-18.256/8100$ and $\sqrt3/128-6.28/8100$ respectively on the padded graph. Even the original nested bound forces $\max_{A_*}d_x\ge\sqrt3/(128\cdot3.14)>2/6500>2/8100$ under the ball hypothesis. The independent bounds above pay more than $0.060$ and $0.034$ respectively even on the frame-deleted graph. Thus the Gaussian exclusion holds at every $R\ge3$ for each witness on its own. This excludes attaining the ball. Positive exact factorizations with larger error are allowed.

**PROVED (the sharper coefficient, separately).** After the comparison at the actual degrees, (2) also recovers the coefficient $1.567$ *with the centered mark*. Its factor is $4C_2/e\le4\exp[-(1-1/3300-2/50-2/94)]<1.567$. Indeed the exponent in parentheses is at least $469/500$ and $\sum_{j=0}^5(469/500)^j/j!>4000/1567$. Thus the numerical improvement is valid for $\Delta\ge32$ by a different argument. The Haar justification for the uncentered mean still fails. All subsequent budgets use $3.14$.

## Transfer to the homogeneous Wilson law

**PROVED (statement for these microscopic observables).** Fix $b$, the $6^4$ array and $a_R=b\,2^{-R}$ as above. For definiteness take $\beta_R=1+[11/(3\pi^2)]R\log2$. The argument below works whenever $\beta_R\to\infty$ and $(1+\log\beta_R)^2\le 2^R$ eventually. The explicit sequence specifies bare couplings, without assuming a scale-setting theorem at the coarse length $b$. On **all** periodic SU(2) links use Haar probability and the weight $\exp[-\beta S]$, $S=\sum_p(1-\tfrac12\operatorname{tr}U_p)$, which differs from the requested exponential by a scalar. Identify imaginary unit quaternions with $\mathbb R^3$, use $\exp X=\cos|X|+\widehat X\sin|X|$, and set $X_\beta(U)=\sqrt\beta\log U$ with the principal logarithm (set the read to zero at $-1$). In the convention $g_{\rm YM}^2=4/\beta$ the vector is $2\log U/g_{\rm YM}$. Thus $1-\tfrac12\operatorname{tr}\exp(X/\sqrt\beta)=|X|^2/(2\beta)+O(|X|^4/\beta^2)$. The normalized nested read is
$$
 H_{\rm ne}=u\!\left(X_\beta(P)/\sqrt{v_1}\right)\cdot
             u\!\left(X_\beta(W)/\sqrt{v_2}\right).
$$
The two scalar physical expectations, nested and stacked, differ from their respective **same-torus** Gaussian expectations by $o(1)$ along this sequence. No estimate for the gauge potential around a fixed periodic flat connection is assumed. In particular all compact torons are integrated.

**CITED (methodological antecedent).** Chatterjee uses free boxes, tree gauge and positivity of the action to estimate the *unmarked* $U(N)$ pressure. Theorem 2.1 has free boundary and does not give the two marked SU(2) expectations. We use the box idea, prove the required upper and lower estimates below, and include a spatially homogeneous source for one bounded pair. [S. Chatterjee, *The leading term of the Yang–Mills free energy*, §4 pp. 10–11, §§15–17](https://arxiv.org/pdf/1602.01222).

### 1. The source and the growing boxes

**PROVED.** For either pair of fixed oriented words, base both at $z$ (include the lasso link for the stack). Write $H_z$ for a simultaneously rotation-invariant function of their two $X_\beta$ vectors. Initially assume $|H|\le B$ and a Euclidean Lipschitz constant $K$ on $\mathbb R^3\times\mathbb R^3$, uniformly in $L$. The nested read satisfies this by $v_1\ge1/4$, $v_2\ge8/7$ and the bounds on $u$. Translating the *physical* mark to every fine site is legitimate because the Wilson action is homogeneous and the common conjugation drops out. Put
$$
 Z_L(t)=\int\exp[-\beta S+t\sum_z H_z]\,d{\rm Haar},\qquad
 \mu_W=\mathbb E_W H_o,\qquad \mu_G=\mathbb E_{{\cal G},L}H_o^G.
$$
Here $H^G$ uses the two corresponding **linear** fluxes. Jensen gives $t\mu_W\le V^{-1}\log[Z_L(t)/Z_L(0)]$ for either sign of $t$. A uniform quadratic upper bound on this last expression will determine the mean.

Take $m$ to be the largest power of two at most $(1+\log\beta)^2$. Eventually $m\mid N$ and $m\ge4$. Partition the torus into disjoint vertex boxes of side $m$. Call an edge or plaquette internal if it lies entirely in one box. Per box there are $4m^3$ crossing edges and at most $12m^3$ crossing plaquettes when counted by positive base. For orientation $ij$ a plaquette can cross only at the last layer in $i$ or $j$. At most $16m^3$ translated marks per box are lost if we keep only those whose two words lie in the box of their base. Their coordinate spans are at most two fine steps. At most $64m^3$ internal edges per box occur in crossing plaquettes, since they touch the outer vertex layers (at most $8m^3$ vertices of degree at most eight). These bounds hold across the periodic seams.

In each box gauge the coordinate-path tree to the identity, starting at its lowest corner and stepping in increasing axis order. This is a tree because deleting the last step gives the path to the parent. One may first integrate its original tree links, and translate each other link at its two ends by the resulting vertex transports. Conditional on the tree links this change preserves product Haar on all remaining links, **including crossing links**. The action and the marks are invariant under the vertex transformations. This gives independent Haar coordinates before weighting, with $h\le4m^4$ internal chords per box and all crossing links present. It imposes no constraint on winding holonomies.

For an internal chord in direction $i$, commute the final $i$ step of the path to its tail past all directions $j>i$ to obtain the coordinate path to its head. Each adjacent swap inserts one conjugate oriented elementary plaquette. There are at most $4m$ swaps, all internal. Thus if all internal plaquette angles are at most $\delta$, all chord angles are at most $4m\delta$ by the triangle inequality for the bi-invariant angle distance. In the linear tree gauge the same identities give $|A_e|\le 4m\|dA\|_2$. In one colour let $Q=d^*d$ on the internal chord coordinates with tree links zero. Then
$$
 Q>0,\qquad \|Q^{-1}\|\le64m^6,\qquad
 I_m=(\beta^{-3/2}/(2\pi^2))^h
       \int_{\mathbb R^{3h}}\exp[-\tfrac12\|dA\|_2^2]\,dA .
 \tag{3W}
$$
Indeed summing the chord bound squared gives the inverse estimate. A zero curl gives zero on every chord. The normalized integral in (3W) gives independent colours and standard Gaussian curvature on $\operatorname{im}d$ inside the free box. This follows by changing to orthonormal coordinates on the image of the injective linear map from chords.

### 2. Price of bad fields in the tilted upper bound

**PROVED.** Write $Z_m(t)$ for the isolated Haar box integral with just internal plaquettes and retained marks. Restrict all its links to angle at most $\beta^{-1/2}$, for $\beta\ge1$. A Haar SU(2) link has mass at least $c_H\beta^{-3/2}$ there, with $c_H=8/(3\pi^3)$, from the density $2\sin^2r/\pi$ and $\sin r\ge2r/\pi$ on this interval. Each internal plaquette then costs at most 8 in $\beta S$. Relative entropy of the tilted box law against normalized Haar is nonnegative, by Jensen. Using this restriction for its normalizer yields
$$
 \beta\,\mathbb E_{m,t} S_m\le
 m^4(48+4|\log c_H|+6\log\beta+2|t|B).
$$
Set $\delta=\beta^{-2/5}$ and $\eta=4m\delta$. Since $1-\cos r\ge 2r^2/\pi^2$ for $0\le r\le\pi$, the probability of even one angle above $\delta$ **in this box**, under the tilted law itself, is at most
$$
 p_{\rm bad}=\frac{\pi^2m^4}{2\beta^{1/5}}\big(48+4|\log c_H|+6\log\beta+2B\big).
 \tag{4W}
$$
Eventually $p_{\rm bad}\le1/2$ uniformly for $|t|\le1$. The full isolated integral therefore costs at most twice its good part. Using a union bound on all $L^4$ sites here would invalidate the comparison. In the pressure the factor two costs only $\log2/m^4$. For the unperturbed physical torus the same Haar-cap and entropy calculation bounds $\beta\mathbb E_W S/V$ by $48+4|\log c_H|+6\log\beta$. Translation and axis symmetries then give the bound (4W) with $B=0$ for any single specified box of at most $6m^4$ plaquettes. The tilted box estimate above controls the numerator that enters the proof.

On the good part all tree-gauged chord logs have norm at most $\eta$. Take $\beta$ large enough that $\eta\le1/32$. For a word of length at most eight in $\exp(\pm u_e)$, $|u_e|\le\eta$, the log differs from the signed sum by at most $200\eta^2$. Indeed the product exponential series after its linear term is bounded by $e^{8\eta}(8\eta)^2/2$ in quaternion norm. Its distance from 1 is at most $8\eta$ by telescoping unitaries, so the logarithm series after its linear term costs at most $(8\eta)^2/[2(1-8\eta)]$. For a plaquette both the word angle and the norm of the signed sum are at most $4\eta$. Comparing their squares and using the cosine Taylor bound gives an error at most $2000\eta^3$ per plaquette between $1-\tfrac12\operatorname{tr} U_p$ and the linear quadratic action. The Haar density in the chart is $(2\pi^2)^{-1}(\sin |u|/|u|)^2\,d^3u$. The absolute log of its ratio to $(2\pi^2)^{-1}d^3u$ is at most $2\eta^2$ by $\sin r/r\ge1-r^2/6$. The two *rescaled* word errors together cost at most $400K\sqrt\beta\,\eta^2$ per mark. Thus one per-site bound for all these errors for $|t|\le1$ is
$$
 e_\beta=12000\beta\eta^3+8\eta^2+400K\sqrt\beta\,\eta^2=o(1).
$$
Dropping the crossing action in the upper bound is valid since $S\ge0$. Deleting the crossing marks costs at most $16|t|BV/m$. In each good box change variables to $A=\sqrt\beta\,u$ and enlarge its Gaussian integral to the full space. If $S_H^0$ is the **sum of retained linear-flux marks** in independent free Gaussian boxes, the result is
$$
 \frac{\log Z_L(t)}V\ \le
 \frac{\log I_m}{m^4}+e_\beta+\frac{\log2}{m^4}
 +\frac{16|t|B}{m}+\frac1V\log\mathbb E_0 e^{t S_H^0}.
 \tag{5W}
$$

### 3. The matching lower bound keeps the periodic seams

**PROVED.** For $Z_L(0)$ integrate crossing links in the ball of angle $\beta^{-1/2}$ in the box tree gauges. Put $\partial E$ equal to the internal chords participating in crossing plaquettes. By the angle triangle inequality and Cauchy–Schwarz, each such plaquette costs at most $2\beta$ times the sum of its four squared link angles. Each link occurs in at most six plaquettes. Hence the total crossing cost is bounded by $12$ per crossing link plus $12\sum_{e\in\partial E}|A_e|^2$ on the internal charts. In the lower bound include the latter penalty in the box Gaussian. Its one-colour precision is $Q_+=Q+24\Pi_{\partial E}$, with $\Pi_{\partial E}$ the coordinate projection. Relative to $I_m$ the logarithmic cost in three colours is at most
$$
 \frac{3|\partial E|}{2}\log(1+1536m^6).
$$
In fact $\det Q_+/\det Q=\det(I+24Q^{-1/2}\Pi_{\partial E}Q^{-1/2})$, whose matrix perturbation has rank at most $|\partial E|$ and norm at most $24\cdot64m^6$. This surface-rank cost avoids paying a bulk logarithm to pin internal links.

Under this penalized Gaussian $\mathbb E\sum_e|A_e|^2\le3h\|Q^{-1}\|\le768m^{10}$. Thus the probability that some chord exceeds $\sqrt\beta\eta$ is at most $48m^8/\beta^{1/5}$, eventually below $1/2$. Restrict the independent box integrals to the complement. All their log charts and action lower estimates from §2 apply directly on this event. Integrating the crossing Haar caps and these box charts gives
$$
 \frac{\log Z_L(0)}V\ \ge
 \frac{\log I_m}{m^4}-e_\beta-\frac{\log2}{m^4}
 -\frac{96}{m}\log(1+1536m^6)
 -\frac4m\left(12+\tfrac32\log\beta+|\log c_H|\right).
 \tag{6W}
$$
Both the bad-box factor and the surface penalty are counted for every box in (5W)–(6W). The resulting costs are per site. No lower bound on the probability of a good chart for the entire physical torus was used.

### 4. Control of the Gaussian source and the physical mean

**PROVED.** In the space of *all* torus plaquette components per colour, let $P_T$ be the orthogonal projection onto the exact torus curls and $P_B$ the projection onto the direct sum of the exact box curls, extended by zero on crossing plaquettes. Restricting a torus curl to internal plaquettes maps onto the whole direct sum. Indeed arbitrary box link potentials can be extended to a torus link array by choosing the crossing links arbitrarily. Write $s$ for the number of crossing plaquettes, $s\le12V/m$. Both image spaces lie in $\operatorname{im}P_B\oplus\mathbb R^s$. The codimension of each in this common space is at most $s$, by surjectivity for the torus image. Their projections agree on their intersection and on the orthogonal complement of the common space. Hence $\operatorname{rank}(P_T-P_B)\le2s$ and $\|P_T-P_B\|\le1$ (both projections are between 0 and $I$). For common standard Gaussian plaquette noise in each of three colours this couples $F^T$ to $F^B$ with
$$
 \mathbb E\|F^T-F^B\|_2^2\le6s .
$$
This comparison works with the torus *exact*-curl space, including its zero-mode convention, for every $L$. It requires no free-boundary infinite-volume Green function.

Let $J_zF$ denote the two fluxes for a retained translated mark. Each is a unit plaquette, a translate, or the sum of four plaquettes in the square. By Cauchy–Schwarz on that sum and counting translates,
$\sum_z |J_z F|^2\le17\|F\|_2^2$. Thus $\sum_z H(J_z F)$ over retained translations is $K\sqrt{17V}$-Lipschitz in the Gaussian noise, since the curvature projection contracts. The same inequality for the coupled fields, followed by Jensen and the $16V/m$ possible omitted marks, gives
$$
 \left|\frac{\mathbb E_0 S_H^0}{V}-\mu_G\right|
 \le \frac{16B}{m}+K\sqrt{1224/m}.
$$

For clarity, if $G,G'$ are independent standard normal vectors and $f$ is bounded and $\ell$-Lipschitz, then $\log\mathbb E e^{tf(G)}\le t\mathbb Ef(G)+\ell^2t^2/2$. Here is a derivation to fix its constant. Differentiate $\mathbb E[g(G)f(rG+\sqrt{1-r^2}G')]$ from $r=0$ to $1$. Integration by parts in $G,G'$ cancels the two Hessian terms, leaving the integral of $\mathbb E[\nabla g(G)\cdot\nabla f(rG+\sqrt{1-r^2}G')]$. With $g=e^{tf}$ this bounds the absolute covariance by $|t|\ell^2\mathbb E e^{tf}$. Dividing by the latter mean and integrating from zero proves the inequality. Smooth approximation preserves Lipschitz constants and gives the result for bounded Lipschitz marks. Apply it to $S_H^0$.

Combining this with (5W) and (6W) cancels $\log I_m$ exactly. Define
$$
 \begin{split}
 E_{\beta,m}&=2e_\beta+2\log2/m^4+
       (96/m)\log(1+1536m^6)+(4/m)(12+\tfrac32\log\beta+|\log c_H|),\\
 \xi_m&=32B/m+K\sqrt{1224/m}.
 \end{split}
$$
Jensen for both signs of the source now yields the explicit observable comparison
$$
 \boxed{\displaystyle
 |\mu_W-\mu_G|\le \xi_m+\frac{E_{\beta,m}}{t}
                       +\frac{17K^2}{2}\,t,\quad 0<t\le1.}        \tag{7W}
$$
It holds once $\eta\le1/32$, (4W) is at most $1/2$, and $48m^8/\beta^{1/5}\le1/2$. These conditions and constants are independent of the number of boxes. With $m$ between $\tfrac12(1+\log\beta)^2$ and $(1+\log\beta)^2$, every cost in $E_{\beta,m}$ and $\xi_m$ tends to zero. For example $\beta\eta^3=64m^3\beta^{-1/5}$, and the seam cost $\log\beta/m$ tends to zero as well. Taking $t=\sqrt{E_{\beta,m}}$ eventually proves convergence. In particular (7W) applies to the actual $\beta$- and $L$-dependent nested read with $B=1,K=3$. It proves a uniform eventual loss smaller than $0.034$. This already excludes the product ball for physical Wilson fields.

**PROVED (extension to the stacked angular read).** Work with $X_\beta(U_{p_1})$ and $X_\beta(V_4U_{p_2}V_4^{-1})$. Away from central elements their directions agree exactly with the quaternion vector directions. Let $s_\delta(r)=\max(-1,\min(1,r/\delta))$ for $0<\delta<1$. Average $s_\delta(n\cdot x)s_\delta(n\cdot y)$ over a uniform unit vector $n$, obtaining a rotation-invariant mark $H_\delta$ with $B=1,K\le\sqrt2/\delta$. Its pointwise difference from the angular sign average is bounded by $b_\delta(x)+b_\delta(y)$, where $b_\delta(x)$ averages $\max(0,\min(1,2-|n\cdot x|/\delta))$ over $n$. This majorant equals one on the corresponding projected interval $|n\cdot x|\le\delta$ before averaging. Each marginal mark satisfies (7W) with $B=1,K\le1/\delta$. In the Gaussian law a projected component has variance $v_1\ge1/4$, hence $\mathbb E_G b_\delta\le4\delta/\sqrt{2\pi v_1}<4\delta$. Using (7W) for all three smooth marks at fixed $\delta$ gives $\limsup_R|\omega_W-\omega_G|\le16\delta$. Sending $\delta$ down to zero proves the stacked transfer. This prices the possible sign discontinuity in both measures. It does not require a fixed-axis sign to be a smooth gauge-invariant function. The expectation loss is eventually below $0.060$.

## Consequences and limits

**PROVED (physical exclusion).** On this fixed array and trajectory, for all sufficiently large $R$, either bounded read on its own exceeds its ball threshold in the table. Equations (1)–(2) then exclude the local weighted Schatten-16 ball for every positive diagonal product reference in the stated row-2073 coordinates. Dependence inside one packet, positive cell normalizations, shares and local compensators do not affect the conclusion. The cutoff at which the contradiction holds is independent of the reference. No practical small numerical value of that cutoff is claimed. The finite-torus Gaussian exclusion holds for every $R\ge3$.

**PROVED (what the last shell establishes).** Outside a hypothetical ball, (1) still gives an absolute uniform lower bound for the largest tagged $d_x$ on any sequence with $b_y\le K_0$ and $Z\ge z_*>0$ on this fixed array. For instance the nested test gives $\max_{A_*}d_x\ge z_*|\mu_W|/[(4/e)K_0^{6^4-1}]$. Arbitrarily rescaling all cell factors towards zero precludes an unconditional absolute bound outside such a normalization. Inside a proposed ball the normalizations follow because $b_y\le1+\epsilon$, and the deletion bound applied to all $6^4$ sites gives a strictly positive cutoff-independent lower bound on $Z$. A fixed last-shell cost contradicts a uniform rate tending to zero in (7) of row 2045. For every frozen $r_0$ it also lower-bounds the supremum over cells of the squared tail in row 2045's (6), via its last term. That upper-bound certificate cannot make the tail arbitrarily small. Row 2045's (6) gives an upper bound on the cell error from the sum of squared shell errors. The direct ball contradiction uses $d_x\le2\epsilon$.

**ARGUED (first remaining scale question).** Neither pair supplies a lower bound for many individual $D_{x,s}$ at the *same* cutoff. For example, a triangular array with just one nonzero term per cutoff $d_{x,R}$ of fixed size has a uniformly bounded square sum as $R$ grows. Showing divergence would require another estimate, for instance $\sum_{s>r_0}\|D_{x,s}\|_{16}^2\to\infty$ for some choice of cell at each cutoff, or individual bounds $\gtrsim s^{-1/2}$ on a set of shells with divergent harmonic weight in that cell. Applying the last-shell result to different cutoffs gives no such statement.

**PROVED (escape from the test).** If a reference already carries dependence between the two readouts, integration of the centered finest read conditional on the other data need no longer give zero. A joint ridge–face packet changes row 2073's visiting-set factorization. A joint fine–coarse packet on the same face changes the shell product needed for row 2045's (6). Recoding the labels so that both words share correlated noise likewise changes the independence premise. Such a reference escapes the corresponding test. Its ability to meet a cluster certificate is a separate open question. The two obstructions concern the specified product class at a fixed open presentation and imply no continuum mass-gap result.

## Verification

**CHECKED (this probe).** The four source files in the record checkout match the blobs at the pinned revision. In the order dressed-shell, window, frame, crux, their Git blob prefixes are `5ebe6d48bacd`, `fdf74a44b715`, `e3a7670da3ee`, `ebad96104003`. The separate lead clone was unavailable on this runner. The independent checks of the earlier Gaussian results use a cycle resolvent and a two-source current generator. The local sewing estimate uses finite deletion ratios. The marked Wilson comparison in (7W) is a hand proof by this probe, with no external review or kernel formalization of its analysis.

**CHECKED (Lean 4.36.0 kernel).** The finite geometry, Fourier coefficients and cleared numerical comparisons are in `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtei-loopwitness/R2273.lean`. The source SHA-256 is `573927b75abc47a00f0fcadb42e005328838754329545f8be6640c6798a4f5aa` and matched the replay copy. The SSH alias did not resolve. This runner was already on the requested Mac mini, so the replay ran directly in its designated `r2273` folder. The sparse checkout omitted a preflight helper. Running preflight with that helper from the pinned commit passed. An initial elaboration rejected the list-comprehension syntax. Replacing it by explicit list enumeration and replaying the final source gave exit 0. Free memory immediately before the final run was 67%. The compiler command was `lean -j1 -M 4000 R2273.lean`, with the 4.36.0 toolchain selected. There were no numerical simulations. The complete final kernel log is in `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtei-loopwitness/verification.txt`. Its axiom reports follow verbatim.

```text
'Row2273.stacked_paths' does not depend on any axioms
'Row2273.nested_paths' does not depend on any axioms
'Row2273.cell_degrees' does not depend on any axioms
'Row2273.fourier_moments' does not depend on any axioms
'Row2273.stacked_jensen_weights' does not depend on any axioms
'Row2273.nested_jensen_weights' does not depend on any axioms
'Row2273.deletion_constants' does not depend on any axioms
'Row2273.local_constant' does not depend on any axioms
'Row2273.witness_thresholds' does not depend on any axioms
'Row2273.centered_coefficient' does not depend on any axioms
'Row2273.expectation_budgets' does not depend on any axioms
'Row2273.box_and_seam_constants' does not depend on any axioms
'Row2273.chart_constants' does not depend on any axioms
```

RESULT: PROVED by hand that both Gaussian loop witnesses, and both homogeneous SU(2) Wilson witnesses on the specified weak-coupling trajectory, exclude the row-2073 register-and-shell product reference from the target ball at the finest shell (Wilson for all sufficiently large cutoffs). The uncentered nested replacement argument failed for arbitrary reference laws. Centering repairs it, and the smooth nested expectation admits the volume-uniform comparison (7W). The first unproved extension is a lower bound on sufficiently many individual shells of one cutoff to force divergence of their squared errors.
