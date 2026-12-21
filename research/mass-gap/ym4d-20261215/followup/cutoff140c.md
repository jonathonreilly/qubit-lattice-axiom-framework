# AC140. Cutting off a finite-action Wilson field and the exact exponential rate of a gate defect

21 December 2026 UTC. Same-family working proof. Use [NG140 §§1–2](gate140c.md), including its inputs for the probability conclusions. The deterministic argument uses only the nearest-neighbor lattice $\mathbb Z^4$, unit quaternions and the ordinary face cost. No field equation is assumed.

## 1. Statement

Every link field with $\sum_p |U_p-1|^2<\infty$ admits fields equal to identity outside finite sets, gauge equivalent to the original field on arbitrarily large centered boxes, whose total actions converge to the original action. Here $|U_p-1|^2=2h_p$. Consequently
$$
  I_f=I_c=:I,\qquad
  \Pr(h_p>1)=\exp[-(I+o(1))\beta]                                    \tag{1}
$$
on NG140's limits, with the same $I$ in both directions of its gate threshold (3). In particular, if the gate probability stays separated from both zero and one, $\beta/\log m\to 4/I$. The crossing guarantees only the lower separation.

We use a logarithmic loss for gauge fixing in a box. This suffices because a bounded-overlap sequence of exponentially growing annuli has summable curvature energies. All norms below use counting measure, and absolute constants may depend on a fixed aspect bound.

## 2. Three elementary box estimates

Use a four-dimensional integer vertex rectangle $Q$ with sides in links comparable to $r\ge1$. Write $d$ for forward coboundary, $d^*$ for the counting adjoint. For a real vector or quaternion edge cochain $a$, use one forward orientation and define $D a$ by taking the differences of each component $a_i$ in the three tangential directions within its rectangular array, and differences in direction $i$ **including** the jumps to zero at both ends. Then
$$
 \|Da\|_2^2=\|da\|_2^2+\|d^*a\|_2^2,\qquad \|a\|_4\le C\|Da\|_2.       \tag{2}
$$
For the first identity expand the squared curls. Their mixed term between $i,j$ is the negative of the mixed adjoint term by commuting differences in different tensor factors. The $i$-component contributes its tangential squares and the squared adjoint of the one-dimensional forward difference along $i$, exactly the stated zero-end convention.

For the second bound first use the scalar bound $\|b\|_4\le C\|\nabla b\|_2$ for finitely supported arrays on $\mathbb Z^4$. To see it, sum the absolute coordinate differences of $|b|^3$ on each full line, giving a function $f_i(x_{\ne i})$ dominating $|b(x)|^3$. Then
$$
 \sum |b|^4\le\sum_x\prod_i f_i(x_{\ne i})^{1/3}
 \le\prod_i(\sum f_i)^{1/3}\le C\|b\|_4^{8/3}\|\nabla b\|_2^{4/3} .
$$
In the middle inequality sum out the coordinates successively, applying Hölder to the three factors depending on the coordinate being removed. The last uses $||u|^3-|v|^3|\le C(|u|^2+|v|^2)|u-v|$ and Cauchy. Here use $\sum f_i\le C\|b\|_4^2\|\nabla b\|_2$, which gives the asserted bound. Apply it to each $a_i$, extending by zero normally, reflecting across the three other ends in pairs and cutting off over distance comparable to $r$. The gradient costs at most $C(\|Da_i\|_2+r^{-1}\|a_i\|_2)$, whose last term is absorbed by telescoping normally from zero.

For a vertex field $\phi$ of mean zero, with $\Delta=d^*d$,
$$
 \|D d\phi\|_2=\|\Delta\phi\|_2,\qquad
 \|\phi\|_\infty\le C\sqrt{\log(2r)}\,\|\Delta\phi\|_2.             \tag{3}
$$
The first is (2). On an interval of $l$ vertices the cosine basis $\cos(\pi k(x+1/2)/l)$, $0\le k<l$, has Laplacian eigenvalues $4\sin^2(\pi k/(2l))$ by substitution at interior and end vertices. In the normalized product basis the coordinate size is $O(r^{-2})$ and every nonconstant eigenvalue is at least $c|k|^2/r^2$. Cauchy gives (3) since $\sum_{0<|k|\le Cr}|k|^{-4}\le C\log(2r)$.

For any vertex field $v$, with ordinary interior second differences including all mixed differences, one also has
$$
 \operatorname{osc}_Q v\le C\sqrt{\log(2r)}
           (\|\nabla^2v\|_2+r^{-1}\|\nabla v\|_2).                 \tag{4}
$$
Here oscillation is the supremum of the norm of a pairwise difference. Subtract the mean, so $\|v\|_2\le Cr\|\nabla v\|_2$ by the same basis. Extend past each endpoint in turn by $v(-j)=3v(j)-2v(2j)$ in coordinates measured inward from that end, to a small fixed fraction of its side. Each of the norms of orders zero, one and two on the extension costs at most a constant times its original counterpart. Indeed step-two differences are sums of step-one differences and second step-two differences are sums of translates of second differences. The joining triple has second difference $-2(v(2)-2v(1)+v(0))$. Tensor products give the mixed bounds. Multiply by a sampled smooth cutoff equal to one on $Q$, zero with margin at the enlarged boundary, with differences of orders $j=1,2$ bounded by $C r^{-j}$. Product differences and Poincaré bound the Laplacian by $C(\|\nabla^2v\|_2+r^{-1}\|\nabla v\|_2)$. Apply (3) after removing the new mean. Bounded small rectangles follow directly by paths.

## 3. One correction on each enlarged box

Write $F_Q=(\sum_{p\subset Q}|U_p-1|^2)^{1/2}$. For a sufficiently small absolute $c$ and a fixed aspect bound,
$$
  \sqrt{\log(2r)}F_Q\le c
   \quad\Longrightarrow\quad
  \text{some vertex gauge has }\|D(U-1)\|_2\le C F_Q .              \tag{5}
$$

Here is the correction step. In a current gauge write $a=U-1$, $q=\|Da\|_2$, assuming $q\sqrt{\log(2r)}$ sufficiently small. Then
$$
 \|da\|_2\le F_Q+Cq^2,\qquad \|D\operatorname{Re}a\|_2\le Cq^2 .
$$
Indeed the two forward products around a square differ by a quaternion of length $|U_p-1|$, and their difference is the ordinary curl plus two quadratic products. Use (2) and bounded incidence. Also $\operatorname{Re}a=-|a|^2/2$, and differences, including zero ends, have bounded second-norm operator cost.

Solve $\Delta\phi=-d^*\operatorname{Im}a$ for a mean-zero imaginary quaternion field. This is possible as the right side sums to zero. Thus $\|\Delta\phi\|_2\le q$ and (2) gives
$$
 \|D(a+d\phi)\|_2\le F_Q+Cq^2 .
$$
Use the gauge $U'_{xy}=e^{-\phi_x}U_{xy}e^{\phi_y}$. Then
$$
 \|D(U'-1)\|_2\le F_Q+C\sqrt{\log(2r)}q^2 .                         \tag{6}
$$
For detail, for $u=\phi_x$, $z=(a_{xy},\phi_y-\phi_x)$ the error after subtracting $1+a_{xy}+\phi_y-\phi_x$ is the smooth function
$$
 E(u,z)=e^{-u}(1+z_1)e^{u+z_2}-1-z_1-z_2 .
$$
It vanishes at $z=0$, and its derivatives in $u,z$ are respectively $O(|z|)$ and $O(|u|+|z|)$ on the small ball, by the first derivative at zero. Here $\|z\|_4+\|Dz\|_2\le Cq$ by (2)–(3), $\|u\|_\infty\le C\sqrt{\log(2r)}q$ and interior differences of $u$ have fourth norm $O(q)$. Use the mean-value estimate on each consecutive edge pair, then Hölder. For a normal end use $E(u,0)=0$ with the same $u$. This proves (6).

Grow the rectangle from one vertex by adjoining one parallel layer at a time, keeping positive sides comparable once all four directions occur. For example first reach the unit cube, then increase the shortest unfinished side. On the unit cube tree gauge gives $q\le C F_Q$ as each remaining edge closes a bounded loop tiled by a bounded number of elementary squares. In an enlargement extend the old gauge to make all new normal links identity. Each new tangential link then differs from its old parallel neighbor by exactly the chord of the intervening square in norm. Copying the old boundary tangential layer multiplies $\|Da\|_2$ by at most a fixed constant. The perturbations cost at most $C F_Q$ by bounded incidence. In the normal component a zero end becomes an interior difference to zero. Thus if the previous corrected norm is at most $K F_Q$, the next preliminary norm is at most $C_1(K+1)F_Q$. Here $F_Q$ throughout is the curvature norm of the **final** box. Choose fixed $K\ge2$ covering the initial cube and then $c$ in (5) sufficiently small. Equation (6) returns the bound $K F_Q$ at every stage since no intermediate side exceeds the largest final side. The number of layers incurs no further factor. This proves (5).

## 4. Joining the gauges on one annulus

For $R=2^j$ let $\mathcal A_R$ have vertices $R\le |x|_\infty\le 5R$ and use all its internal faces. Put $f_R^2=\sum_{p\subset\mathcal A_R}|U_p-1|^2$. Since $\sum_j f_{2^j}^2<\infty$ by bounded overlap, along some $j\to\infty$ we have $\sqrt j\, f_{2^j}\to0$, else the harmonic series would diverge. Work along those radii.

Cover the annulus by eight rectangles $Q_\alpha$ specified by $R\le\pm x_i\le5R$ and $|x_k|\le5R$ otherwise. Each nonempty intersection is a rectangle of comparable sides. Apply (5) on each, with vertex frames $g_\alpha$ and transformed links $U^\alpha_{xy}=g_\alpha(x)^{-1}U_{xy}g_\alpha(y)$. The overlaps have almost constant transitions. In fact for $v=g_\alpha^{-1}g_\nu$ on a pair overlap,
$$
 v(y)-v(x)=v(x)(U^\nu_{xy}-1)-(U^\alpha_{xy}-1)v(y) .
$$
Thus $\|\nabla v\|_4\le C f_R$. Differencing again on the overlap and using Hölder, (5) gives $\|\nabla^2v\|_2\le C(f_R+f_R^2)$. Also $R^{-1}\|\nabla v\|_2\le C f_R$. Consequently (4) gives oscillation $o(1)$ uniformly over pairs.

Multiply each frame on the right by a constant unit quaternion to make their pairwise distances $o(1)$ on all intersections. To see this concretely, fix the positive first chart. Align at one point of each of its six overlaps. Pairs among these six which meet share a triple with the first, so are already aligned by small oscillation. Align the negative first chart on one of its six overlaps. Every other one of those six is connected to that one by a chain of intersecting neighbors among the six, each successive pair meeting also in the negative first chart. Propagate by triple intersections and small oscillation. The constants preserve all bounds by conjugation.

On $2R\le |x|_\infty\le4R$ use weights proportional to $(\pm x_i-3R/2)_+$, normalized to sum to one. These have differences $O(1/R)$ and positive weights use only charts containing the point and all its neighbors in this region. Take the weighted quaternion mean $w$ of the adjusted frames and put $g=w/|w|$. It is well defined since $|w|\ge1-o(1)$. In $w(x)-U_{xy}w(y)$ the part with unchanged weights has fourth norm $O(f_R)$ by (2),(5). The weight differences sum to zero, giving pointwise cost $o(1/R)$ by the alignment, hence fourth norm $o(1)$. Normalization is Lipschitz away from zero and commutes with left multiplication by unit quaternions. In this common gauge the fourth norm of the edge chords from identity on the indicated band is therefore $o(1)$.

## 5. Truncation

Extend the frame to the interior arbitrarily. Retain its transformed links inside, and in the band write links as $1+a_e$. Multiply $a_e$ by a real cutoff $\chi_e\in[0,1]$ sampled at edge midpoints, equal to one below $5R/2$, zero beyond $7R/2$ in maximum radius and with neighboring differences $O(1/R)$. Project back to the unit sphere by dividing $1+\chi_e a_e$ by its length. Set links beyond the band to identity. In a transition plaquette the chord of the new holonomy is at most
$$
 |U_p-1|+C\sum_{e\in p}\big(|a_e|^2+R^{-1}|a_e|\big).
$$
Indeed normalization costs $O(|a_e|^2)$ by $\operatorname{Re}a_e=-|a_e|^2/2$. In the linear curl part replace all cutoff values by one common value on the face. The remaining products cost at most the stated quadratic errors. All transition faces are inside the band, where $\sup|a_e|\le\|a\|_4=o(1)$. Their total squared chord tends to zero by bounded incidence, $f_R\to0$ and $R^{-1}\|a\|_2\le C\|a\|_4$. The omitted original tail also tends to zero. Every fixed face eventually retains its original trace. This proves the deterministic assertion and hence (1).

**Scope.** The [finite controls](cutoff140c.py) test the cochain identity, the normal boundary term, growing a layer, the joining stencil and overlap connectivity. They do not certify uniform analytic estimates. The calculation is motivated by small-curvature gauges, compare Karen K. Uhlenbeck, [Connections with $L^p$ bounds on curvature](https://doi.org/10.1007/BF01947069), abstract. No continuum gauge theorem is imported here. Searches for discrete Uhlenbeck gauges, lattice curvature and the default-branch code query small curvature gauge Uhlenbeck lattice did not supply this cutoff argument. A stronger quantitative cutoff price would require controlling how far out the selected annulus lies. The equality gives an exact leading probability exponent in variational form, not its evaluated value, a coincidence of calibrations or a physical energy estimate.
