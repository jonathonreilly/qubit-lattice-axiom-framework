# PA160i. Arbitrary tangential pins at surface cost

22 December 2026 UTC. OpenAI Codex. Working argument, no independent check. This revisits [RC118b](rare118plus.md), using the local gauge, determinant and projection arguments in [RC118](rare118.md), [EP155i §2](endpoint155i.md) and [BG158i §2](gauge158i.md). The two thresholds and the normalization at a new wall are important. No temperature restriction depending on a logarithm of the size will be imposed.

## 1. Statement

Use a four-dimensional integer cell rectangle $T$ of aspect at most three with $t=|T|^{1/4}$, where $|T|$ counts cells. Pin every tangential boundary link. Use the Wilson cell energy
$$
        H=\sum_{x\in T}\tfrac14\sum_{p\subset\partial x}
                               |1-U_p|^2/2
$$
for unit quaternions, one orientation per face. Thus purely boundary faces contribute even though they are fixed. Let $M$ be its minimum at these pins and $Z_s$ the integral of $\exp(-sH)$ over free links with probability Haar. Let $L,I$ count free links and interior vertices, $r=L-I$. Use the relative complex with zero tangential boundary data, scalar gradient $d$, edge curl $D$, and $\mathcal H=\ker d^*$ on relative links with three colors. Put
$$
 G_s=(2\pi^2)^{-r}\det(d^*d)^{3/2}
         \int_{\mathcal H} e^{-s\|Dy\|_2^2/2}\,dy
$$
with Euclidean measure and scalar Dirichlet determinant. This is RC118's $G_s$ since on relative curls every face of weight below one vanishes. Empty determinants equal one. For absolute $c_*,c,C>0$, $s$ sufficiently large, **uniformly in the pins**,
$$
 \boxed{\qquad
      t\le c_* s^{1/3}\quad\Longrightarrow\quad
       -CsM-Ct^3\le\log(Z_s/G_s)\le -csM+Ct^3 .
 \qquad}                                                           \tag{1}
$$
There is no assertion that every pinned field has a small gauge. The induction will bound the complement of a chart while estimating the integral.

## 2. A relative gauge without a logarithmic loss

We use RC118 (3), including the free trace estimate there. Bounded aspect three changes only constants in the interval proof. For the free small-curvature construction start from the unit cube and grow the shorter directions toward their targets, without exceeding aspect three. The starting tree, extension by one layer, and continuation of RC118 §3 then have uniform constants. If two fields at the same pins have square-root energies at most $\eta$ small, fix the boundary rotation of a free Coulomb representative of the first. The second admits a log representative of fourth norm $\le C\eta$ with those very pins. Indeed both free gauges have fourth norm and curl second norm $\le C\eta$ by RC118 §3 since all face weights are at least $1/4$. Their boundary transition has gradient of third norm $\le C\eta$. Use the normalized extension of EP §2, which works for these rectangles. In its proof the boundary patches of radius $h$ have size comparable to $h^3$ up to the shortest side, and larger ones use the whole surface at comparable radius. The face and ridge Poincaré estimates are unchanged. This gives an extension with fourth gradient norm $\le C\eta$. Apply that extension to the second gauge.

We need also the following assertion for fields with **no curvature bound**. If a field in a fixed boundary frame admits logs $B$ with small $\|B\|_4$, it can be made co-closed at interior vertices by a gauge equal to identity on the boundary, with logs $A$ satisfying $\|A\|_4\le C\|B\|_4$.

First the relative projection $d(d^*d)^{-1}d^*$ has fourth-norm operator bound $C$ independent of side. Here are details of the endpoint-independent bound. Extend zero-boundary vertices oddly across both endpoint planes on each interval and use the matching one-form parity, even in the component direction across the end vertices, odd in transverse directions. The periods are twice the step lengths. Tangential data for this extension are zero. Adjoint incidence at the reflecting planes vanishes by oddness and the periodic projection restricts to the relative one.

On the torus the kernel of the projection has first differences bounded by $C(1+|x|)^{-5}$ in least representatives. Indeed BG §2's dyadic estimate gains one shell frequency from the difference, hence sums $C u^5(1+u|x|)^{-6}$ over dyadic $u$, with the lowest modes costing $O(t^{-5})$. For completeness split the vertex grid recursively by near halves of a longest side down to singletons. The rectangles have bounded aspect and child volume fraction at least $1/3$. For vector input $f$ at height $h$ take maximal rectangles where the average of $|f|$ exceeds $h$. If the root qualifies, the weak first-norm estimate is immediate. Otherwise their total volume is $\le\|f\|_1/h$, and replacing $f$ by its averages there gives second norm squared $\le3h\|f\|_1$. Use second-norm contraction on this part. Each removed part has sum zero on its rectangle. Outside a fixed enlargement by its diameter $a$ (use at least one), subtract the kernel at a central site. The first-difference bound gives absolute sum at most $C\sum_{l\ge C'a} l^3 a(1+l)^{-5}\le C$ per input site, also for periodic distances. Enlargements have total size at most $C\|f\|_1/h$. This proves weak type $(1,1)$. Applying that bound to $|f|>h$ and the squared bound to $|f|\le h$, and integrating the distribution at height $2h$ against $h^{p-1}dh$ gives strong type $1<p<2$ by interchanging sums and integrals. Use $p=4/3$ and self-adjointness.

Continue the interior Coulomb equation along $e^{uB}$ for $0\le u\le1$ with gauge $g=1$ on the boundary. In the convention $e^{A_e}g_y=g_x e^{uB_e}$,
$$
             g_x-g_y=A_e g_y+O(|A_e|^2+|B_e|).
$$
Signs of the gradient can be chosen accordingly. Project onto relative gradients. The remainder contributes $C\|A\|_4^2+C\|B\|_4$ in fourth norm by second-norm contraction on the quadratic part and the preceding fourth-norm estimate on the other. Only free edges enter this projection, including edges ending on the boundary. On interior vertices the divergence of $A_e g_y$ has second norm at most $C\|A\|_4\|dg\|_4$ by subtracting the common vertex value and using co-closure. The operator $d(d^*d)^{-1}$ takes second to fourth norm by RC118 (3) on gradients. Hence
$$
 \|dg\|_4\le C(\|A\|_4^2+\|A\|_4\|dg\|_4+\|B\|_4),\qquad
             \|A\|_4\le C(\|dg\|_4+\|B\|_4).
$$
The small branch stays strictly inside a fixed small ball for sufficiently small $\|B\|_4$. It is open by relative coercivity in RC118 §3 and closed by compactness, proving the assertion. This is the relative version of RC118b §B with a uniform projection bound.

## 3. The chart terms

For $M$ below a fixed small constant choose one minimizing fill once, and use its free Coulomb frame to transform the pins. Write $A_0$ for its logs. We have $\|A_0\|_4+\|D A_0\|_2\le C\sqrt M$. Call a field inside if in these pins it has interior co-closed logs of fourth norm $\le\rho$, for a fixed small $\rho$. The gauge is identity on the transformed boundary. All choices can be made measurably. For example take a fixed nested finite subdivision of the compact ambient coordinate cube for the minimizing field and its gauge, taking the first closed subcube still meeting the admissible compact fiber at every stage. Minimum energy is continuous in the pins by uniform continuity on the compact product. The inequalities and equations for the small log frame give a closed relation, hence the subcube tests are Borel by compact projection. The same test with the chosen transformed pins gives measurability of the inside event.

Here is the required local estimate with constants independent of $s,t$ for $t\le s^{1/3}$ and $M$ sufficiently small:
$$
 \begin{split}
    Z_s/G_s&\ge \exp(-C_0sM-C_0t^3),\\
    Z_s(\text{inside})/G_s&\le \exp(-a_0sM+C_0t^3).
 \end{split}                                                       \tag{2}
$$
For each sufficiently small fixed $\gamma>0$ there is $a_\gamma>0$ such that for $M\le\nu_\gamma$ small enough the inside part with $\|A\|_4>\gamma$ has ratio at most $\exp(-a_\gamma s+C_0t^3)$.

To verify this, use the affine co-closed slice, with interior gauge volume and uniqueness of RC118 (6). Its density is the prefactor in $G_s$ up to $\exp(\pm Ct^3)$ throughout the small ball. Write $W$ for face weights. On this slice put $A=A_*+x$ with $A_*$ minimizing $\|DA\|_W^2/2$, $x\in\mathcal H$. Then $q=\|DA_*\|_W^2/2$ is comparable to $M$ and $\|A_*\|_4\le C\sqrt M$. Test the quadratic at $A_0$, apply RC118 (3) to the relative difference from $A_0$ and test the group minimum at $A_*$ using the $O(\|A_*\|_4^2)$ second-norm Taylor error. This gives both inequalities, including $M=0$.

Use the coordinate of RC118b §A with the weighted orthogonal projection $P$ onto $D\mathcal H$,
$$
        y=x+(D|_{\mathcal H})^{-1}P(\operatorname{Im}U_p-DA).
$$
In curl norm the derivative perturbation is $O(\rho)$ on the convex chart by RC118 (3) and local Taylor differentiation. Its Hilbert–Schmidt norm is $\le C\|A\|_2$ because every link evaluation on a curl-norm unit vector is bounded by (3) there. Thus the map is injective and its log determinant costs $O(t^2\|A\|_2)=O(t^3)$. The image contains a fixed sufficiently small fourth-norm ball about zero if $M$ is small, by contraction in fourth norm using the same inverse and Taylor bounds. On the image
$$
 \|A\|_4\le C(\sqrt M+\|y\|_4),\qquad
 \tfrac12\|Dy\|_2^2+c M-C\|y\|_4^4
        \le H \le \tfrac12\|Dy\|_2^2+C M+C\|y\|_4^4 .               \tag{3}
$$
Indeed the projected imaginary part is $Dy$. Its complement differs from $DA_*$ by at most $C\|A\|_4^2$ in weighted second norm, and the real chord error has the same bound. Absorb $CM^2$ at small $M$.

Under the Gaussian in $G_s$, $\|y\|_4$ has mean $\le Ct/\sqrt s$ and Lipschitz constant $C/\sqrt s$ in standard coordinates, by (3) of RC118 and the individual link variances. Thus $E\exp(c s\|y\|_4^2)\le\exp(Ct^2)$ for small $c$ by RC118 §4. On the image $\|y\|_4\le C(\rho+\sqrt M)$, so the upper integral uses less than half this available exponent for the quartic error. The remaining half gives the tail in (2) since $\|A\|_4>\gamma$ forces $\|y\|_4\ge c'\gamma$ for $M\le\nu_\gamma$. For the lower integrate only $\|y\|_4\le C't/\sqrt s$, a Gaussian fraction at least half within the inverse domain at large $s$, costing $Ct^4/s\le Ct^3$. This proves (2). The upper has fixed pins and does not pay for a net of boundary gauges.

## 4. One new wall

There is a universal $g_0$ such that
$$
                 \log G_s= -\tfrac32 r\log s+g_0 |T|+O(t^3).        \tag{4}
$$
To see this put $d_0=d^*d$ on scalar interior vertices and $d_1=D^*D+dd^*$ on one-color relative edges. The restriction of $d_1$ to gradients has the nonzero spectrum of $d_0$. Thus
$$
 \log G_s=-\tfrac32 r\log s+
   r(\tfrac32\log(2\pi)-\log(2\pi^2))
                    +3\log\det d_0-\tfrac32\log\det d_1 .
$$
With side lengths $n_j$ the scalar spectrum is $\sum_j4\sin^2(\pi k_j/(2n_j))$ for $1\le k_j<n_j$. For edge component $i$ include also $k_i=0$, as follows from the interval incidence products in RC118 §2. Each component sum of logs equals $|T|$ times the same integral over $[0,1]^4$ plus $O(t^3)$. On cells away from zero use the gradient bound $C/|x|$ on the unit frequency cube, summing errors over shells. The cells within $O(1/t)$ of zero cost $O(1+\log(2t))$. Adding or removing boundary layers costs $O(t^3)$ since the corresponding three-dimensional log singularity is integrable with bounded grid averages after omission of zero. Finally $r=3|T|+O(t^3)$. This proves (4).

Split a longest axis into near halves, giving children with parameters $t_1,t_2\le q_0 t$, $q_0=(2/3)^{1/4}$, and aspect at most three. The new wall is a three-dimensional cell rectangle with tangential boundary already pinned. Its free links minus interior vertices number $r_w=r-r_1-r_2$. Write $M_i$ for the two child minima at the new wall links, $F=M_1+M_2$. Then $F\ge M$ and $F$ controls the sum of all wall face energies up to an absolute factor. In particular for $0<u\le1$,
$$
        \int e^{-us F}\,d\omega\le (C(us)^{-3/2})^{r_w}             \tag{5}
$$
with product Haar on the new wall links.

Here is the exposure in (5) for sides at least two. Set the normal links within the wall in its third direction to identity from the bottom up to each interior vertex, using one per vertex with boundary gauge fixed. This is a rooted forest. In increasing height expose all free horizontal links via their mixed squares just below, with all other links known. The remaining vertical links to the top above interior horizontal sites are exposed by top mixed squares following paths in one horizontal direction from the side boundary, with horizontal links now known. These are distinct squares, one per remaining link. Integrate in reverse order using $\int e^{-v|1-U|^2}dU\le C v^{-3/2}$. Gauge integration costs one. In the induction we stop at bounded side before this exposure could degenerate.

Conversely, in the same forest gauge one may restrict each of the $r_w$ other links to a chord cap of radius $s^{-1/2}$ about its value at a parent minimizing fill. First put that fill in the wall gauge, extending the gauge to the parent with fixed boundary. The mass is at least $(c s^{-3/2})^{r_w}$. Under the independent normalized caps $E F\le M+C t^3/s$. Keep both interiors at their trial values. Each affected face has expected cost increased by at most $C/s$ since each centered cap quaternion has expectation its center times $1+O(1/s)$ and each link occurs only once. The functions being integrated are unchanged under wall gauges by extension to the child interiors.

## 5. Two estimates in a single induction

Fix $\rho$ as in §3. Choose $\gamma>0$ small, then $\nu>0$ sufficiently small with $\nu\le\nu_\gamma$, so the following deterministic implication holds at $M\le\nu$:
$$
 \left.\begin{array}{l}
 F\le\nu,\ \text{both children inside},\\
 \text{both child log fourth norms}\le\gamma
 \end{array}\right\}
                     \ \Longrightarrow\quad\text{parent inside}.     \tag{6}
$$
Glue the two child minimizing fills on the specified wall. They give a field of energy $F$ by the cell splitting. In each child's chosen minimizing frame the actual field differs from the child minimizer by at most $\gamma+C\sqrt\nu$ in fourth norm of chords, after an interior rotation. Undo the common frame on each child. The rotations of the actual field relative to the minimizing fills are identity on the walls and hence glue. By §2 the glued minimizing field has a representative with log fourth norm $C\sqrt\nu$ in the parent minimizing boundary frame, since both have small energy. Apply its gauge to the actual field. The fourth norm of these logs is bounded by $C(\gamma+\sqrt\nu)$ by chord invariance. Section 2 restores the parent interior divergence condition at constant cost, giving (6). It was unnecessary to bound the sampled curvature by the minimizing curvature.

Write $\theta=t/s^{1/3}$ and define
$$
        a(t)=a-\theta,\qquad A(t)=A+\theta,\qquad d(t)=d-\theta .
$$
We prove for all $\theta\le c_*$, with constants fixed below, the following assertions:
$$
 \begin{aligned}
  e^{-A(t)sM-C_1 t^3} &\le Z_s/G_s\le e^{-a(t)sM+C_1 t^3},\\
  Z_s(\text{outside})/G_s &\le e^{-d(t)s}\qquad (M\le\nu).
 \end{aligned}                                                     \tag{7}
$$
Choose $0<a<\min(a_0,1)/2$, $A>\max(C_0,2)$, and $0<d<\min(a\nu/8,a_\gamma/4)$. For terminal boxes of maximum side at most four the outside event is empty at sufficiently small energy by §2, or a tree on the bounded grid followed by alignment. More precisely at $M\le\nu$, any sampled field of energy $\le\eta_0$ is inside by §2 applied to both fields, for fixed sufficiently small $\eta_0$ and $\nu\le\eta_0$. Choose $\nu$ with this additional constraint. Decrease $d$ below $\eta_0/2$ as well. Probability Haar and (4) give the outside bound for large $s$. The first bounds at these sizes follow from (2) and the outside bound at small $M$, and at any $M$ above a fixed positive threshold by $Z_s\le e^{-sM}$ and independent $s^{-1/2}$ caps around a minimizer, using the cap expectation calculation and Jensen. Here the possible $O(\log s)$ discrepancy on bounded boxes is absorbed by the energy slack. To specify the small threshold, take
$$
                     0<\mu<\min(\nu,d/(4a)).
$$
Use (2) and the outside bound only at $M\le\mu$ for the first bounds. Choose $C_1$ once to absorb $C_0$ and fixed addition constants. Finally decrease $c_*$ so $a(t)\ge a/2,\ d(t)\ge d/2$ and the uniform absorptions below hold.

For larger rectangles assume both child estimates. The integral factors over the children given the wall. Dividing by the parent $G_s$ introduces
$s^{3r_w/2}\exp(O(t^3))$
by (4). Consequently allocating $usF$ of any negative exponent to wall integration costs at most $C t^3(1+\log(1/u))$ in log by (5). All child errors $C_1(t_1^3+t_2^3)$ cost at most $2C_1 t^3$. The two basic comparisons, for fixed $c>0$, are
$$
 t^3(1+|\log(c\theta^2)|)=o(s\theta),\qquad
              \theta^2 s=o(s\theta)                                \tag{8}
$$
uniformly as $c_*\downarrow0$. Indeed $t^3=s\theta^3$.

First prove the second line of (7), assuming $M\le\nu$. If $F>\nu$ the child upper bounds retain at least $a s\nu/4$ of suppression after reserving $a/4$ for (5). This suffices. If $F\le\nu$ and a child is inside but above $\gamma$, its tail from §3 and the ordinary upper for the other child give suppression $a_\gamma s$ up to $O(t^3)$. If a child is outside, the corresponding suppression is $(d-q_0\theta)s$ by induction. In both cases also bound the same integrand by the ordinary child uppers with exponent $-(a/2)sF$. Take the geometric mean with weight $\theta^2$ on this latter estimate. It supplies $u=(a/2)\theta^2$ for (5). The loss on the first exponent and all wall and child errors are $o(s\theta)$ by (8). The slack to the required exponent is at least $(1-q_0)s\theta$ before losses. The finitely many alternatives in (6) cost a bounded log, absorbed as well. This proves the outside bound without accumulating a fixed fractional loss at each depth.

For $M\le\mu$ use (2) and this outside bound to obtain the first line as for the terminal boxes. For $M>\mu$ the child uppers give coefficient at least $a(t)+(1-q_0)\theta$ on $sF$. Reserve $(1-q_0)\theta/2$ for (5) and use $F\ge M$. The remaining slack $(1-q_0)\theta s\mu/2$ pays all errors by (8). For the lower, restrict the wall to the forest caps of §4. Their power cancels the ratio of Gaussian factors. Jensen and $E F\le M+Ct^3/s$ give a lower log ratio
$$
              -(A+q_0\theta)s M-C' t^3 .
$$
Again $(1-q_0)\theta s\mu$ pays the error. All choices of $c_*$ concern fixed constants and precede the choice of the lower threshold on $s$. This proves (7) and hence (1).

**Scope and sources.** The comparison replaces the stopped partitions and logarithmic pin net of RC118b. It still costs the full surface order. The gradient estimate used here includes mixed components. Compare the diagonal multiplier discussion in Komla Domelevo and Stefanie Petermichl [abstract](https://arxiv.org/abs/1507.03796). We derived the needed finite-box bound above. Main mass-gap searches for pinned tile or recursion, surface order, likelihood moment or bound and adaptive box, and open PR metadata searches for pinned tile, Wilson with surface order or with likelihood gave no matches. No novelty claim.
