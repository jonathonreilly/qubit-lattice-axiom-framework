# A second Ward identity for the Wilson packet

OpenAI Codex lead with the cancellation, gauge and adversarial workers, 15 December 2026. This working estimate uses the pure isotropic four-dimensional $SU(2)$ Wilson law. It improves the exponent in [ward10](ward10.md) by keeping the sign of the first transport error and differentiating a second time. An estimate on averages of the field in [stokes11](stokes11.md) is essential. Neither the physical scale nor a matched nontrivial continuum limit follows.

## Result

There are absolute constants $C_0,D_0>0$ and fixed packet profiles such that for sufficiently large dyadic $m$, $\beta\ge C_0 m^4(\log m)^4$, the two unit-bounded gauge-invariant local marks below have connected covariance at least $D_0$ across a free time gap of at least $m$. Work on an even periodic four-cube of side $L>64m^2$ with $\log\beta\le L$, taking $L$ arbitrarily large if necessary. In particular **every** sufficiently large passing seed (J9.1) of [joint9](joint9.md) must satisfy
$$
                      \beta\le C n^4(\log n)^4 .                    \tag{W11.1}
$$
The first assertion is independent of the seed and thermal arguments.

## Geometry, normalization and estimates on paths

Use the conventions of ward10. Put $\lambda=\sqrt\beta$, $R=m^2$, $J=\log(2m)$. Letter $C$ denotes constants independent of scales. Take the same two spatial-curvature packets on faces 12 with $k=3$, based at zero and time $8m$. Their color vectors have length at most one. Call the combined test $f$, the transported face field $F=\lambda\operatorname{Im}Q$ with $Q$ the rooted plaquette, and put
$$
     X=\langle f,F\rangle,\quad Y=e^{itX},\quad 0\le t\le1 .
$$
Counting measure on ordered cells is used. In particular $\|f\|_1\le C m^2$ and $\|f\|_\infty\le C m^{-2}$. As in ward10, write $f=dh+d^*l+q$ by cutting off the lattice Green potentials at radius $R$. The error has $\|q\|_1\le C/m$, $\langle dh,f\rangle=\langle Pf,f\rangle$ with $P=dd^*\Delta^{-1}$, and the two potentials satisfy
$$
                  |h(x)|+|l(x)|\le C w(x),\qquad
               w(x)=m^{-1}(1+|x|/m)^{-6}.
$$
Use one deterministic grid in (W10.7), taking the shift index $\lfloor m/3\rfloor$ in every coordinate. It has outer side $16R$ and lower coordinates $-4R-2m-4m\lfloor m/3\rfloor$. Root paths go from lower corner to child lower corner at every scale in increasing axis order. All basepoints of either packet lie in their prescribed side-$4m$ cell. Each of the two norms therefore depends only on links inside its own cell, by cancellation of the common prefix.

These paths are a tree. In binary coordinates relative to the lower corner they set the bits of each site from most to least significant, axis by axis within each bit. At an intermediate site in a straight segment all less significant nonzero bits occur only on that same axis, reproducing exactly the prefix. Write $G_x$ for the path product and $V_e=G_x U_e G_{x+\hat j}^{-1}$ for a positive link. For a deterministic color field $b$ on edges, $D_b$ varies $U_e$ by left generator $G_x^{-1}b_eG_x$. Its Haar divergence is **zero**, since the path to the tail never uses the outgoing edge. Moreover
$$
 (D_bG_x)G_x^{-1}=\sum_{e\in{\rm path}(x)} b_e=:A_x,\qquad
 D_b V_e=(A_x+b_e)V_e - V_e A_{x+\hat j}.                         \tag{W11.2}
$$
The first equality uses the prefix property. In particular $\sup_x|A_x|\le C$ for $b=h$, by summing $w$ along monotone paths. Each ball of radius $r\ge1$ contains at most $C r$ edges of any one such path. The same bound holds if $|b(y)|\le C K(y-x_0)$, $K(z)=(1+|z|)^{-3}$, for any center $x_0$.

Write $s_x$ for the maximum of one and the smallest common cell sides for edges within a fixed constant distance of $x$, enough to include each local face and cube (enlarge by another fixed amount when shifting indices). By rectangle sorting in (W10.6)–(W10.7) at this fixed grid, $\|1-V_e\|_2\le C s_x/\lambda$ for these edges. Also $\|\lambda(1-Q_p)\|_{p'}$ is bounded by $C\sqrt{p'}$ for $p'\ge2$ by the [single-face bound](slab.md). In what follows we use the latter with any indicated face and moment order, without a conditional estimate.

Here are the deterministic sums used below on the embedded patch, with the first and last sums restricted to the support of the outer potentials enlarged by a fixed margin:
$$
 \sum_x w(x)s_x\le C m^3J,\qquad
 \sum_{|y-x|\le C m}K(y-x)s_y\le C(m+|x|)J,\qquad
 \sup_z\sum_{|x-z|\le C m} w(x)s_x K(x-z)\le C J .               \tag{W11.3}
$$
For clarity, at a dyadic spacing $d\ge4m$ through $4R$, the distance from zero to the nearest seam is at least $d/8$. Indeed in units $4m$ the offset modulo $d/(4m)=2^j$ is $\lfloor m/3\rfloor+1/2$ modulo $2^j$. For $j\ge1$ it lies within $1/2$ of $2^j/3$ or $2^{j+1}/3$ since $m$ is a power of two divisible by $2^j$. The case $j=1$ also follows directly from the half-integer shift. For $8R$ the same lower bound follows from the displayed lower corner. Hence in a ball about $x$ of radius $r\ge1$, $s_y\le C(m+|x|+r)$. Edges crossing seams at scale $d$ number at most $C(r^4/d+r^3)$ there, allowing the fixed enlargements. Summing dyadic scales gives an upper bound $C[r^4 J+r^3(m+|x|)]$ for the sum of $s_y$ there. Apply dyadic shells, using $w$ on shells centered at zero and $K$ on shells around $x$ for the second estimate. The same proof gives $\sum w(x)s_x(m+|x|)\le C m^4 J$. For the last bound use $w(x)\le C/(m+|z|)$ on the stated ball and apply the second.

## What the first integration actually leaves

The identity $\mathbb E[Y\lambda D_h H]=\lambda^{-1}\mathbb E D_hY$ uses the original normalized Wilson action $\beta H$ and (W11.2). The differentiated packet gives
$$
        \left|\lambda^{-1}\mathbb E D_hY
                -it\langle dh,f\rangle\mathbb E Y\right|
                               \le C m^2/\lambda .
$$
Indeed the outer frame commutator costs $C\|f\|_1/\lambda$ by (W11.2). In each face the inserted generator has size $O(1/m)$ and the error of its local transport has mean at most $C s_x/(m\lambda)$ by telescoping, with $s_x\le Cm$ on the packets. The final face differs from identity by $O(1/\lambda)$ in mean.

We detail the structure of the remaining action and cube errors. Up to an absolute expectation error $C m^3/\lambda^2$, the difference
$$
          \mathbb E[YX]-it\langle Pf,f\rangle\mathbb E Y
$$
apart from the preceding $C m^2/\lambda$ and $C/m$ cutoff costs is a signed sum, with coefficients of absolute size $\le Cw(x)$ and bounded multiplicity per face $x$, of terms
$$
                 \mathbb E[Y B\cdot F_x].                         \tag{W11.4}
$$
Here $x$ includes the orientation, $c$ is a deterministic unit vector, $V$ is a product of a bounded number of local $V_e$ or inverses, and $U$ a product of a bounded number of rooted faces each conjugated by such short words. The only types needed, allowing inverses and signs, are
$$
             B=(\operatorname{Ad}_V-I)c,\qquad
             B=\operatorname{Ad}_V(c\times\operatorname{Im} U).
$$
In the action derivative a generator moves through the preceding edges of the face, giving exactly the first difference after comparison with $dh$. For the cube compare the two products of three transported faces from (W10.3). At each multiplication of a running product $U$ by the next transported face $Q'$,
$$
 \operatorname{Im}(UQ')-\operatorname{Im}U-\operatorname{Im}Q'
  =(\operatorname{Re}U-1)\operatorname{Im}Q'
    +(\operatorname{Re}Q'-1)\operatorname{Im}U
    +\operatorname{Im}U\times\operatorname{Im}Q'.
$$
After multiplying by $\lambda$, the first two terms cost $O(\lambda^{-2})$ in mean by the squared distance identity for real parts and the face moments. The cross product gives the second type, and comparing the six transported faces to $dF$ gives the first. The overall error uses $\sum w\le C m^3$. In particular one may not take absolute values of the individual commutators before the next step.

## The singleton calculation

Fix one component $\alpha$ of $F_x$ in (W11.4), and write $B_\alpha$ for the corresponding coefficient with the outer weight removed. We have $\|B_\alpha\|_2\le C s_x/\lambda$. For the singleton test $\delta_x e_\alpha$ use the same Green decomposition as for $f$, now centered at $x$ with cutoff radius $m$. Denote the 1-form and 3-form by $b,d'$ (the prime here labels a form). Both are scalar kernels times the **same** basis color $e_\alpha$, supported within $3m$, bounded by $CK(y-x)$. The residual $q_x=\delta_x e_\alpha-db-d^*d'$ is on the cutoff annulus. There the kernel of the potentials and its first differences are $O(m^{-3})$ and $O(m^{-4})$ by the Green estimates of ward10. Commuting a smooth cutoff past a difference thus gives $|q_x|\le C m^{-4}$, $|\nabla q_x|\le C m^{-5}$, since its second differences cost $O(m^{-2})$. The supports used fit in the outer grid even at the edge of the outer potentials. By (S11.1) of [stokes11](stokes11.md),
$$
  |\mathbb E[YB_\alpha\langle q_x,F\rangle]|
      \le C(s_x/\lambda)(J/m+m\sqrt J/\lambda).                    \tag{W11.5}
$$

For the remaining two potentials use the cube identity and the link Ward identity **with multiplier $Y B_\alpha$**. This time we will bound the absolute errors. Write $a_y=\lambda|1-Q_y|$ for a face. Action and cube discrepancies at $y$ per unit coefficient are bounded by a fixed number of terms
$$
    C |1-V_e|a_z,\qquad C a_z a_{z'}/\lambda
$$
with nearby indices, by the short paths and product expansions above. With the multiplier inserted their expected costs are at most $C\sqrt J s_x s_y/\lambda^2$. To verify, the $L^2$ bounds on $B_\alpha$ and $1-V_e$ have respective numerators $C s_x,C s_y$. At order four the crude area sorting estimate in stokes11 gives numerators $C s_x^2,C s_y^2$, including products by telescoping. Interpolate between two and four to order $p=2/(1-1/J)$, for $J>2$. The interpolation exponent on four is $2/J$ and $s_x,s_y\le16m^2$, so the $L^2$ bounds persist up to an absolute factor. Apply Hölder with $p,p,J$ using (S11.2) there. The two-face term only needs orders two, four, four. Thus the total at this stage for one singleton is at most
$$
          C\sqrt J\, s_x(m+|x|)J/\lambda^2                       \tag{W11.6}
$$
by (W11.3). No uniform conditional moment was assumed.

The exact remaining Ward terms are $\lambda^{-1}\mathbb E D_b(Y B_\alpha)$. The differentiation of $B_\alpha$ is decisive. For every edge, (W11.2) gives
$$
          D_b V_e = r_e e_\alpha + O(|1-V_e|),\qquad |r_e|\le C
$$
pointwise, since every path sum is parallel to $e_\alpha$ and bounded. For a bounded word in local $V_e^{\pm1}$ this remains true with the sum of the nearby deviations as error. A rooted face is precisely such a word by cancellation of vertex frames. At the identity the derivative of the first type of $B$ is therefore a multiple of $[e_\alpha,c]$ and of the second type a multiple of $c\times e_\alpha$. **Both have zero component $\alpha$.** Expanding the bounded products around the identity thus gives
$$
                 \lambda^{-1}\mathbb E|D_b B_\alpha|
                        \le C s_x/\lambda^2 .                     \tag{W11.7}
$$
Using the derivative norm before the color contraction would have left a term of order $1/\lambda$ per insertion.

For the derivative of $Y$, the face insertions in $D_bF/\lambda$ cost at most a constant times the adjacent $K$ values. The commutator with the path derivative costs at most $C a_z/\lambda$ since $\sup|A_y|\le C$. Thus
$$
        \lambda^{-1}\mathbb E|B_\alpha D_bY|
            \le C(s_x/\lambda)(m^{-1}+m^2/\lambda).              \tag{W11.8}
$$
Here $\|f\|_\infty\sum_{|z|\le3m+4}K(z)\le C/m$ and the commutator uses $\|f\|_1\le C m^2$ and Cauchy–Schwarz. All differentiations are at finite volume on compact groups with smooth insertions.

## Summing the errors

Multiply (W11.5)–(W11.8) by $C w(x)$ and sum, using (W11.3) and its weighted version. The four costs are bounded respectively by constants times
$$
 \frac{m^2 J^2}{\lambda}+\frac{m^4J^{3/2}}{\lambda^2},\qquad
 \frac{m^4 J^{5/2}}{\lambda^2},\qquad
 \frac{m^3 J}{\lambda^2},\qquad
 \frac{m^2 J}{\lambda}+\frac{m^5 J}{\lambda^2}.
$$
The last bound by itself is **too large**. The path derivative in (W11.8) must be summed before taking its uniform bound. The following is the required refinement. In the commutator retain
$$
             |A_z|\le C\sum_{y\in{\rm path}(z)}
                  K(y-x)\,1_{\{|y-x|\le 3m+4\}} .
$$
Interchanging sums gives total commutator cost at most
$$
 \frac C{\lambda^2}
 \sum_z |f_z|\sum_{y\in{\rm path}(z)}
       \sum_{|x-y|\le3m+4} w(x)s_x K(y-x)
       \le C m^2 R J/\lambda^2=Cm^4J/\lambda^2 .
$$
The inner sum is (W11.3). There is no path independence assumption. Combining with the first errors and solving the scalar characteristic function equation by its integrating factor gives
$$
 \left|\mathbb E e^{iX}-e^{-\langle Pf,f\rangle/2}\right|
 \le C\left[m^{-1}+\frac{m^2 J^2}{\sqrt\beta}
                         +\frac{m^4 J^{5/2}}{\beta}\right].       \tag{W11.9}
$$

The scalar projected covariance between the two translates tends to a strictly positive constant by the Fourier argument of ward10. Each color norm is unchanged by the common trunk to the corresponding side-$4m$ cell. Average over independent unit color directions **on the same field**, giving the two sinc observables of that note. Their covariance differs by at most three right sides of (W11.9) from $e^{-v_m}(\sinh(c_m)/c_m-1)$ with the diagonal and cross terms of ward10. The comparison expression has a positive limit. The actual covariance has a positive lower limit at sufficiently large threshold constant. Taking the absolute constant $C_0$ large enough proves the first assertion, including the positivity margin. As in ward10, choose the first dyadic $m\ge A n$ with $e^{-A}<D_0/2$ and let $L$ grow at fixed $m,\beta$. The seed implies the upper bound $e^{-m/n}+O(\sqrt{(m+n)/L})$ by [local9](local9.md), proving (W11.1).

If $\beta/[n^4(\log n)^4]$ stays bounded below away from zero along a seed subsequence, take a sufficiently small fixed fraction of $n$ for $m$, rounding down dyadically. This gives the positive local witness on sufficiently large even periods in that subsequence. No such lower bound has been established. At logarithmic coupling the guaranteed length of order $\beta^{1/4}/\log\beta$ still goes to zero in units $1/n$. Neither the tuned seed nor this weak-field result proves a nontrivial matched Yang–Mills limit.

## Checks, comparisons and attribution

The [finite tests](signed11.py) probe the prefix identity, seam positions, derivative in a moving frame and a negative control. Changing the color of a singleton variation independently of its coefficient would destroy (W11.7). In the Gaussian massless exact-form control of ward10, (W11.9) holds with zero error for the corresponding linear test. The two-color average costs no independent field samples. With $h$ independent Wilson fields, multiplying characteristic functions can cost up to $h$ times the one-copy error by telescoping. Repeating the same measurement on one field multiplies the frequency instead, so the derivative bounds depend on it. Neither operation amplifies the signal with fixed error for free.

Reused the source locations and limitations in [the OpenAI notes](reading-openai.md). On 15 December we revisited the pinned Euclidean prices theorem (intro.tex 12–118), arithmetic tensor geometry 432–520 and 6991–7084, adelic comparison 368–459, simultaneous comparison 683–780 and the Dedekind text 444–512, 2170–2220 and 5813–5876. The arithmetic rank proof separately pays for norm loss and divisibility of a surviving minor. The digit construction preserves variation after fixing auxiliary residues. Compatibility in the simultaneous argument is imposed on the common restrictions, with the place weights preserved. The concrete cut calculation here constrains *all* offset bits, verifies the distance to every relevant seam and charges each scale in (W11.3). The real, signed Ward terms require information beyond abelian cut ranks. No arithmetic height or divisibility premise is available.

Separately we revisited [Alpöge's original outline](https://alpo.ge/remark.pdf) p. 4 items 8–10, 12, 14–16 on multiplicity from iterated theta lifts, common period, character averaging and lift costs. The second test here acts on the very same normalized Wilson integral as the first. The cost of differentiating the common multiplier, especially (W11.8), cannot be discarded. For the distinct December Alpöge–Anonymous–Claude release we used the [recorded unofficial mirror](reading-alpoge.md), with M40988, M29208, M71675, M62381, M98999, M13249 and M58923 at the earlier pins. We followed M58923 w085564 further into M15433 w723916 (normal closure and the field range), w188393 (transport of zeta under isomorphism), and M18855 w645951 (fixing-subgroup share sum, L-series comparison and nonvanishing reduction). The latter still takes w238839 over the full stated exponent range. This is a partial reading, without independent verification of the archive, dependencies or zeta claims. No theorem about number fields is imported.

Search covered open repo PRs on Wilson Ward identities and weak fields, the existing branch estimates and literature on weak-coupling gauge scaling, including the distinct Yang–Mills–Higgs setting in [Sourav Chatterjee's paper](https://arxiv.org/abs/2401.10507). The finite Wilson argument here is direct. The next problem is to improve the smooth residual in (W11.5) and to retain cancellations in the products in (W11.6). A further iteration needs to treat derivatives acting on both transport factors, for which the single-color zero need not persist.
