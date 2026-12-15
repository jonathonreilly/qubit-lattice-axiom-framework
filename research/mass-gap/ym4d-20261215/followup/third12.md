# A third Ward identity with localized holonomies

OpenAI Codex third-iteration worker, 15 December 2026. This is a working argument for the four-dimensional isotropic Wilson $SU(2)$ law. It uses [ward10](ward10.md), [stokes11](stokes11.md) and [signed11](signed11.md). The argument depends in particular on the rectangular second moment, the face moments and the moving frame identities there. No continuum construction or physical mass estimate follows.

## Statement

For all sufficiently large powers of two $m$, all $\lambda=\sqrt\beta\ge m^{1.98}$ and all sufficiently large even periods $L$ at those parameters, the two sinc marks of ward10 with $k=100$ have connected covariance bounded below by a fixed positive constant across a free time gap of at least $m$. In particular every sufficiently large passing seed (J9.1) of [joint9](joint9.md) has
$$
                        \beta\le C n^{3.96}.                     \tag{T12.1}
$$
The issue with a direct third application of the identity in signed11 is that three transports can all cross the same large seam. Two second moments and one unrestricted higher moment lose too much. We insert a smooth cutoff in the Wilson integral, using just a few representative holonomies relative to the number of sites. We differentiate the cutoff at every step.

## Scales and counting

Write $J=\log(2m)$ and use $\lesssim$ to allow constants times fixed powers of $J$ throughout. Use dyadic sizes $R,r$ rounded up from $m^{1.025},m^{0.72}$, respectively, and set $D=m^{-0.23}$. Take $L>512R$ and $L\ge\log\beta$. Work in the common frame of signed11 with outer side $64R$ and lower coordinates $-32R-2m$ in each axis. All tests, their three successive potential supports and adjacent faces fit with room to spare. The two packets of ward10 still lie in their respective side-$4m$ cells. Define $s_x$ as in signed11 with the fixed neighboring enlargements. For $K(x)=(1+|x|)^{-3}$, $w(x)=m^{-1}(1+|x|/m)^{-6}$, sums on the patch satisfy
$$
 \sum s_x\lesssim R^4,\quad \sum w(x)\lesssim m^3,\quad
 \sum w(x)s_x\lesssim m^3,\quad
 \sup_y\sum_x K(x-y)s_x\lesssim R,\quad
 \sup_y\sum_x w(x)s_x K(x-y)\lesssim 1.                         \tag{T12.2}
$$
**Grid detail.** For these bounds use the following adjustment of the lower coordinates just specified. Subtract $4m\lfloor m/3\rfloor$ reduced modulo $16R$ (reduce the entire multiple of $4m$) from each lower coordinate. This preserves the cells for the packets. As in (W11.3), the distance from zero to a seam of spacing $d$ from $4m$ through $16R$ is at least $d/8$. Indeed $d/(4m)=2^j$ divides $m$ for sufficiently large $m$ and the offset measured in units $4m$ is within $1/2$ modulo $2^j$ of one of the two nonzero thirds for $j\ge1$. For $j=1$ use the half-integer directly. Coarser seams are a subset of the $16R$ seams. Thus $s_x\le C(m+|x|)$ and the sum over a ball of radius $u\ge1$ centered at $y$ is at most $C[u^4 J+u^3(m+|y|)]$ by counting at each spacing as in signed11. Shells at zero and $y$ give the first four bounds. For the last bound use $w(x)\le C/(m+|y|)$ at distances through $(m+|y|)/2$, and $K(x-y)\le Cm^{-3}$ beyond, using the weighted sum for this latter part. Sums involving $s_x$ use the interior of the patch, allowing a fixed extra margin for the neighboring enlargement.

## Cutoff and comparison with its representatives

Use the following family of loops. For each ordered adjacent pair of side-$r$ cells take the link crossing their boundary at the lowest transverse coordinates, closed in the frame as $V_e$. Also take the aligned square boundaries and child discrepancy loops in stokes11 for each dyadic parent size $s\ge 2r$, all six planes, with the two transverse coordinates restricted to multiples of $r$ relative to the grid. Include the four child boundaries. Restrict to the needed interior (or enlarge to all complete such loops). Counted with multiplicities their number satisfies
$$
                              N\lesssim(R/r)^4.
$$
Indeed there are $O((R/s)^2(R/r)^2)$ plane sections at size $s$. For each loop $W$ use its deviation $|1-W|$ in unit quaternion norm. Multiply the integrand by
$$
          \chi=\prod_W\phi(|1-W|^2/D^2),
$$
where $0\le\phi\le1$ is smooth, one through 1 and zero from 4 onward. Put $E=\operatorname{supp}\chi$. Normalization is always by the **original** partition function. By (W10.6) and the sorting proofs of signed11 and stokes11,
$$
          \mathbb E(1-\chi)\lesssim NR^2/(D^2\lambda^2).
$$
Let $\mathcal P$ list all edges traversed in the loops with multiplicity, including frames, so $|\mathcal P|\le CNR$. For any variation of (W11.2),
$$
                    |D_b\chi|\le C D^{-1}\sum_{e\in\mathcal P}|b_e|.
                                                                    \tag{T12.3}
$$
This follows by the product rule and the transition support of $\phi'$.

For every local edge closure of scale $s=s_x$, and every square or discrepancy loop of stokes11 at parent scale $s$ (including its child boundaries), we have, writing $W$ for the loop,
$$
 \|1-W\|_2\le Cs/\lambda,\qquad
 \|1_E(1-W)\|_{p}\lesssim\min(s^2/\lambda,D)
                   \le s\sqrt{D/\lambda},\quad 2\le p\le 8J.      \tag{T12.4}
$$
Here and below the unrestricted $s^2/\lambda$ bound up to logarithms follows by elementary swaps using (S11.2). This already suffices through $2r$. For a larger loop compare with its representative. At a boundary link the endpoints and their representatives lie pairwise in the same $r$-cells. For the planar loops, round down the transverse coordinates to the $r$-grid. Parent and child basepoints shift by the same transverse vector and each remains in its former $r$-cell since the child side is at least $r$. For any basepoint $u$ and its representative $u'$ the paths to them share the prefix to that cell. In the path to $u$ substitute the representative path extended by an ordered path for $u-u'$. The difference of the two products costs $O(r^2)$ elementary swaps after prefix cancellation, since both tails have length $O(r)$. In the substituted word, pull the transverse displacement past the link, square boundary or two connecting sides to cancel with the inverse displacement at the other end. This costs $O(Rr)$ swaps. Norms are unchanged by unit factors and conjugation. Hence the difference in deviations costs $\lesssim Rr/\lambda$ in $L^p$. On $E$ the representative deviation is at most $2D$, and $Rr/(\lambda D)\lesssim m^{-1/200}$. This proves (T12.4) without conditioning the law. The estimate holds for a square used alone as well, taking its own size as the parent size.

## Smooth residuals on the cutoff

Let $q$ have the hypotheses of (S11.1) at scale $R$ up to absolute constants. Then
$$
 \begin{aligned}
 \|1_E\langle q,F\rangle\|_2&\lesssim R^{-1}+\sqrt{D/\lambda},\\
 \|1_E\langle q,F\rangle\|_J&\lesssim D+\sqrt{\lambda D}/R .
 \end{aligned}                                                     \tag{T12.5}
$$
To see this, in the aligned-square recursion (S11.4) each correction at size $u$ consists of a bounded number of products of two deviations multiplied by $\lambda$. At order two, use one unrestricted $L^{2/(1-1/J)}$ norm, bounded by $Cu/\lambda$ by interpolation as in (W11.6), and (T12.4) at $2J$ on the other. Thus the cost per unit area is $\lesssim\sqrt{D/\lambda}$. At order $J$ use (T12.4) twice at $2J$, giving cost per unit area $\lesssim D$. The areas add at each generation. The leading boundary at size $s$ contributes per unit area $O(1/s)$ in $L^2$ and $\lesssim\min(1,\lambda D/s^2)$ in localized $L^J$. The mean differences of the test on dyadic squares use total absolute coefficient times area $O(s/R)$ at each size as in stokes11. For the last boundary estimate use $\min(1,v^2)\le v$ at $v=\sqrt{\lambda D}/s$. Summing proves both assertions. All localizations use the same indicator applied to the entire recursion.

## Three integrations

Write $X,Y,f,F,P,h,l$ as in signed11 with $k=100$ and outer cutoff $R$. The outer potential size is $O(w)$, the direct packet residual costs $\lesssim m^2(m/R)^k$ in absolute mean and $\langle dh,f\rangle=\langle Pf,f\rangle$ by ward10. Use singleton potentials $b_x$ and their three-form partners as in signed11, now at radius $R$ at **both** subsequent stages. They have size $O(K(\cdot-x))$, first differences $O((1+|\cdot-x|)^{-4})$, and residual $q_x$ as in (T12.5), by the Green bounds there. Shifts of indices by bounded amounts change kernel bounds by absolute factors.

Apply the link and cube identities of signed11 with multiplier $\chi Y$. A signed error at $x$ has coefficient $O(w(x))$ and form $B_x\cdot F_x$, with either transport type in (W11.4). Thus $\|B_x\|_2\le Cs_x/\lambda$, and the same bound holds up to constants at order $p_*=2/(1-1/J)$ by interpolation between two and four. This includes the cross-product type by the face bound. The cube real-part remainder costs $\lesssim m^3/\lambda^2$ by the face moments.

For each component $\alpha$, use the singleton in color $\alpha$ at $x$ with multiplier $\chi Y B_{x,\alpha}$. The residual costs
$$
                  \lesssim (m^3/\lambda)(R^{-1}+\sqrt{D/\lambda})
$$
by (T12.5). Keep the signed action and cube errors as in (W11.4) once more. The discarded real-part remainder costs $\lesssim m^3R/\lambda^3$, using $\|B_x\|_2$, the bounded sixth face moments after scaling, and $\sum K\le CR$. What remains besides the derivatives is a bounded multiplicity of terms of type
$$
      \mathbb E[\chi Y B_{x,\alpha} B_{y,\gamma} F_{y,\gamma}]
             \quad\text{with weights}\quad Cw(x)K(y-x).
$$
The vector defining $B_y$ now uses the fixed color at $x$, so the third singleton at $y$ in color $\gamma$ still has the cancellation (W11.7) on $B_{y,\gamma}$.

Use this singleton with multiplier $\chi Y B_{x,\alpha}B_{y,\gamma}$. By (T12.2) the summed weight including $s_x s_y$ is $\lesssim m^3 R$. Its residual costs
$$
              \lesssim (m^3R/\lambda^2)(D+\sqrt{\lambda D}/R)
$$
by Hölder at $p_*,p_*,J$ and (T12.5). Now take absolute values of the action and cube errors at $z$. For products of two scaled faces divided by $\lambda$ use their $2J$ moments. For the local transport times a scaled face use (T12.4) and (S11.2) at $2J$. Summing with the additional kernel $K(z-y)$ costs respectively
$$
         \lesssim m^3R^2/\lambda^3,\qquad
         \lesssim (m^3R^2/\lambda^2)\sqrt{D/\lambda}.             \tag{T12.6}
$$
The second bound uses $\sum_z K(z-y)s_z\lesssim R$. The gain comes from using the localized high moment on the third transport only.

## Derivatives, including both transport factors

Each link identity also contributes the variation of its multiplier divided by $\lambda$. We bound those terms here. At the first stage the desired term from $Y$ is $it\langle Pf,f\rangle \mathbb E[\chi Y]$. In the local face insertions the error costs $\lesssim m/\lambda$, since $\|h\|_\infty=O(1/m)$ and $\sum |f_z|s_z\lesssim m^2$ by the seam count on packet boxes. For the frame commutator put $A_z=\sum_{e\in\mathrm{path}(z)}h_e$, deterministic by (W11.2). Then $|A_z|\le C$ by the weight decay on a monotone path. On each aligned side-$s$ cell, $s\le m$, the oscillation is at most $Cs/m$ by shared prefix. Consequently the commutator coefficient $[f_z,A_z]$ has size $O(m^{-2})$ and oscillation $O(s/m^3)$ on these cells. The dyadic mean proof of (S11.1) applies directly since these oscillations bound the successive mean differences even on squares inside each such cell. After division by $\lambda$ this contributes
$$
                       \lesssim (m^2/\lambda)(1/m+m/\lambda).
$$
The absolute value is taken **after** summing the deterministic commutator coefficients against the field, using $|\chi Y|\le1$.

At the second stage the local insertion of $b_x$ in $D_{b_x}F/\lambda$ is $db_x$ plus errors bounded by $C K(z-x)$ times a sum of local edge and face deviations at $z$. Pairing with $B_x$ and $f_z$ costs after summation
$$
             \lesssim (m^3/\lambda)m^{-2}(1+R/\lambda).
$$
Here $\|db_x\|_1\lesssim1$, and the errors use Cauchy–Schwarz and (T12.2). At stage three the local insertion is bounded directly by $CK(z-y)$, giving $\lesssim m^3 R^2/(m^2\lambda^2)$ with the two $L^2$ coefficients. Frame commutators at stages two and three cost respectively
$$
               \lesssim m^2 R/\lambda^2,\qquad
               \lesssim m^2 R^2/\lambda^3.
$$
Indeed at stage two, for each $z$ weighted by $|f_z|$, sum over edges $u$ on its path the quantity $\sum_x w(x)s_x K(u-x)\lesssim 1$. At stage three use $\sum_y s_y K(u-y)\sum_x w(x)s_x K(y-x)\lesssim R$. This uses $p_*,p_*,J$ on the two transports and the scaled face, and path length $O(R)$.

By (T12.3) the three derivatives of $\chi$ cost in order
$$
     \lesssim NR/(Dm\lambda),\qquad
     \lesssim NR/(D\lambda^2),\qquad
     \lesssim NR^2/(D\lambda^3).
$$
The first uses $|h|\le C/m$. The others use the same sums over $u$ as the preceding commutators, now over $\mathcal P$. Even the weaker last bound $NR^3/(D\lambda^3)$ suffices.

At stage two the derivative of $B_{x,\alpha}$ costs $\lesssim m^3/\lambda^2$ by (W11.7). At stage three the derivative of $B_{y,\gamma}$ costs $\lesssim m^3R/\lambda^3$. In fact (W11.7) gives the same $L^2$ bound before expectation because the pointwise remainder is bounded by a constant times a sum of nearby edge deviations. Pair it with $B_x$ by Cauchy–Schwarz.

The stage-three derivative on $B_{x,\alpha}$ need not cancel. From (W11.2) and the bounded word lengths,
$$
       |D_{b_y}B_{x,\alpha}|\le C H_x(y),\qquad
       H_x(y)=\sum_{u\in\mathcal P_x} K(y-u),
$$
where $\mathcal P_x$ consists of a bounded number of paths to nearby sites plus a bounded number of local edges. In particular $H_x(y)\le C$ and a ball of radius $d\ge1$ contains at most $Cd$ listed edges. The cost is bounded by a constant times
$$
      \lambda^{-2}\sum_{x,y} w(x)K(y-x)s_y H_x(y)
        \lesssim \lambda^{-2}(R^4 m^{-1/2}+R m^{5/2}).
$$
For distances through $m^{1/2}$ sum over $x$ first, using $w\le1/m$, $\sum K\le Cm^{1/2}$ there, and $\sum s_y\lesssim R^4$. On a dyadic shell $d\le |y-x|<2d$ beyond this scale use $s_y\le CR$. The sum of $K(y-x)H_x(y)$ over that shell is $O(1/d)$. For path edges within $4d$ of $x$ there are $O(d)$ choices, each costing $O(d^{-3}d)$ after summing over $y$. The other edges contribute $O(d^{-2})$ to $H_x(y)$ by geometric shells, while the shell sum of $K(y-x)$ is $O(d)$. Sum over $d$ and then over $x$. This controls the derivative that lacks the color cancellation.

## Conclusion and stress tests

All errors above are $\lesssim m^{-1/200}$, uniformly for the stated $\lambda$ since their separate powers of $\lambda$ are decreasing. The same holds for the discarded probability. The function $\Psi(t)=\mathbb E[\chi e^{itX}]$ satisfies $|\Psi'(t)+t\langle Pf,f\rangle\Psi(t)|\lesssim m^{-1/200}$ on $[0,1]$ and starts at $\mathbb E\chi$. Integrating and removing the cutoff therefore yields
$$
       |\mathbb E e^{iX}-e^{-\langle Pf,f\rangle/2}|
                            \lesssim m^{-1/200}.
$$
By ward10 the projected scalar cross covariance tends to a strictly positive limit for this fixed $k$. Averaging the two colors independently on one field gives the claimed covariance lower bound, since the limiting difference is $e^{-v_\infty}(\sinh(c_\infty)/c_\infty-1)>0$. Apply (L9.1) as in signed11 with the first dyadic $m\ge An$, $A$ fixed sufficiently large, sending $L$ to infinity at fixed seed parameters, to obtain (T12.1).

[third12.py](third12.py) audits the exponents with rational arithmetic and exercises the representative geometry. Deleting the small cap loses the gain in (T12.6). Taking $R=m$ loses the second residual. Increasing $r$ too far loses the strip comparison, while decreasing it too far makes the union bound ineffective. These failures concern the estimates. They give no obstruction to a different proof. The Gaussian massless control of ward10 has the same signal without the cutoff or transport errors. A product of $h$ independently normalized copies has characteristic-function error at most $h$ times the one-copy error by telescoping, and deleting the cutoff in each costs at most $h\mathbb E(1-\chi)$. Repeated measurements on a common field do not supply independent copies. A physical-scale lower bound on the signal at logarithmic coupling remains open.

## Source follow-up and a shared-label test

Using [the pinned OpenAI sources](reading-openai.md), 15 December, we revisited Euclidean intro 12–118, Arithmetic 432–520 and 6991–7084, Adelic 368–459, Simultaneous 683–780, and the Dedekind text 444–512, 2170–2220, 5813–5876. In the two-error rank proof a surviving minor has an upper bound from singular values and a lower bound from row divisibility. In simultaneous comparison the finite deficits use the integral tensor hypothesis, with the infinite terms charged against the height before taking compatible restrictions. In the zeta application keeping the residue of a difference fixed can leave the varying digit free. Fixing the subtracted digit too destroys the gain. Activation in powers charges the choice of positions of rare occurrences.

For a concrete Wilson test, view the $r$-cell label of an endpoint as four binary strings. Copying one label to two distinct sites at unit distance has geometric price $4\log_2(64R/r)$, by the shared-index formula or the full diagonal abelian code. For the crossing of a specified oriented cell side the neighboring label, when valid, is determined. Counting two independent labels instead would square the grid count. The one-label reduction is used in the probability estimate and (T12.3). Restricting to the actual crossings costs at most the full grid count per direction. The remaining low bits can vary freely. The strip estimate controls the resulting change in the actual Wilson integrand. At the displayed scales a squared count would give exponent $8(1.025-0.72)+2(1.025+0.23-1.98)>0$ in the discarded-probability bound. The rank calculation alone gives no small probability. The comparison here uses a second moment and pays an ordinary union bound, with no asserted arithmetic structure on Wilson weights.

Separately, [Alpöge's November outline](https://alpo.ge/remark.pdf) p. 4 items 8–10, 12, 14–16 discusses multiplicity by iterated theta lifts, divisibility, a common period via seesaw and extra averaging over characters with a cost at each lift. Our repeated insertions all use the same integral. In particular their derivatives hit the previous factors and the common restriction. The last derivative above measures a cost which one would miss by counting only the same-color cancellations.

For the distinct December Alpöge–Anonymous–Claude project we used [the recorded unofficial mirror and pins](reading-alpoge.md). We traced M40988 and M29208 (profile and prime shares), M71675 (arithmetic inputs), M62381 (square scale and logarithmic loss), M98999 (displacement and truncation), M13249, M58923, M15433 and M18855. Further inspection of M64602 w510574 shows the dependence on w238839, w409637 and w458222 for a continuation after subtracting the share pole. M48857 w191062 splits off the prime norm counts in an exponential identity on real part greater than one using w137933 for the holomorphic remainder on real part greater than one half. M18855 w645951 uses both, including the whole open exponent range, before the nonvanishing reduction. This is partial source reading. The proof of the required arithmetic inputs, archive equivalence and full dependency verification remain outside these checks. No arithmetic theorem supplies the Wilson estimates. Search also covered branch work, open repo PRs on Wilson perimeter estimates and literature on weak-coupling lattice gauge correlation lengths. No external physics estimate is used.
