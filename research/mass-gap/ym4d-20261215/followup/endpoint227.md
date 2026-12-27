# EO227. At the critical tilt the Wilson operator norm remains bounded

27 December 2026 UTC. Same-family working argument under [ST227](tilt227.md), same conventions and periods. The trace fails at equality. The **operator norm** upper in ST227 (1) holds even at $a=1/\sqrt3$, uniformly in $\beta\ge2$. One crossing suffices by submultiplicativity. Work in temporal gauge on the full Haar row. The unmarked Perron value $\rho$ is the physical one by positivity improvement and simultaneous vertex invariance. Restrict to physical states at the end.

## 1. A bounded cost for deleted spatial terms

In the unnormalized symmetric transfer delete both spatial half actions on a set $D$ of spatial plaquettes and reduce the temporal coefficients on a set $J$ of edges from one to $1-\eta$ for fixed $0\le\eta<1$. Its norm is at most
$$
                      \rho\, e^{C_\eta(|D|+|J|)}.                    \tag{1}
$$
It is positive semidefinite by the product convolution with positive couplings, with an invariant Perron vector. Take an ordinary torus of temporal length $n$ divisible by eight. Give each unit spatial cube a mark over **all times**. At each time the log mark contains half the action of each of its six spatial faces and $\eta/4$ times the action of the temporal face above each of its twelve edges. Mark every cube incident to $D$ or $J$, at most $2|D|+4|J|$. This dominates the desired insertion since every spatial face belongs to two such cubes and every edge to four. By the reflection and disagreement argument of ST227 §1 in the three spatial directions, retaining each share on common planes, the log cost is at most the occupied fraction times the full log cost.

Take $n$-th roots and then $n\to\infty$ at fixed side and coupling. Full occupation leaves just temporal convolution of coupling $(1-\eta)\beta$, with norm at most $(C_\eta\beta^{-3/2})^{3V}$ by its constant eigenvector and the one-link polar integral. Meanwhile $\rho\ge(c\beta^{-3/2})^{3V}$ by testing the full kernel on the normalized indicator of a product of chord balls of radius $\beta^{-1/2}$ around identity. The action on the two balls is $O(V)$ and their single-row measure is at least $(c\beta^{-3/2})^{3V}$. This proves (1). Complete deletion of spatial terms is allowed here because the temporal smoothing is kept.

## 2. An isometry from the corner defects

Take a set $B$ of tilted spatial plaquettes with link union $L$. Keep just their spatial terms and the temporal terms over $L$. Write the kernel on those links as $e^{-\beta F(x,y)/2}$. For each plaquette and each of its two diagonals take the difference of the two path products joining the diagonal's endpoints in a common orientation, divided by $\sqrt2$. Let $A_p$ and $C_p$ be the resulting pairs of quaternions for $x$ and $y$, so $|A_p|^2=2H_p(x)/\beta$. With $h=y-x$, $s=A+C$, $d=A-C$,
$$
 F=\|h\|^2+\sum_p[(1/2-z_p)|A_p|^2+(1/2+z_p)|C_p|^2]
 =\frac{12\|h\|^2-\|d\|^2}{12}
 +\sum_p\left[\tfrac13|d_p-\tfrac32 z_p s_p|^2+
                (\tfrac14-\tfrac34 z_p^2)|s_p|^2\right].             \tag{2}
$$

The first numerator is itself a sum of squares. To see exactly what it controls, fix $x,y$ and define a real linear map $U_{xy}$ on *arbitrary* quaternion arrays $v$ on $L$. Extend to reversed edges by conjugation. At each vertex put $w_e=x_e\overline{v_e}$ on the used outgoing rays, zero elsewhere. For a used corner with directed path $e^{-1}f$ put $a_{ef}=x_e^{-1}(w_f-w_e)y_f$. For each diagonal let $a,b$ be the two corner terms in the path order chosen above. Output

* all $(a-b)/\sqrt2$ as a first block,
* all $(a+b)/\sqrt2$, all $w_f-w_e$ for unordered pairs of rays at each vertex that do not occur as corners of $B$, and all vertex sums $\sum_e w_e$ as a remainder.

Then $\|U_{xy}v\|^2=12\|v\|^2$. Each used corner occurs once, the diagonal mixing is orthogonal, and the sum over all pairs plus squared sum at a vertex equals six times the sum of squares there. Each link has two ends. For $v=h$ the first block is $d$, by $w_e=x_ey_e^{-1}-1$ and the corner formula. The remainder has squared norm $12\|h\|^2-\|d\|^2$. Moreover
$$
 12\|h\|^2-\|d\|^2\ \ge\ \sum_{\rm vertices}\left|\sum_e w_e\right|^2
 \ \ge\ \tfrac12\sum_{\ell\in L}|h_\ell|^4,                         \tag{3}
$$
since $\operatorname{Re}w_e=-|h_e|^2/2$ on used rays. Replacing $U_{xy}h$ by $U_{xx}h$ costs at most $C\sum_\ell|h_\ell|^4$ in squared norm. Each changed corner costs at most $(|h_e|+|h_f|)^2|h_f|^2$ and incidence is bounded.

For $|z_p|\le1/\sqrt3$, $1+3z_p/2\ge1-\sqrt3/2>0$. Thus (2)–(3) give
$$
 \|U_{xx}h-(t(x),0)\|^2\le C F,\qquad
          t_p(x)=\frac{3z_p A_p}{1+3z_p/2}.
$$
Apply $U_{xx}^*/12$. Uniformly at fixed $x$, the energy controls the squared distance of $y$ from the **single** ambient center $x+U_{xx}^*(t(x),0)/12$. No inverse of a gauge-dependent Hessian occurs. The integral in $y$ is at most $(C\beta^{-3/2})^{|L|}$. For each center project onto a nearest unit quaternion, costing a factor two in distance, and use polar integration. The same estimate in $x$ follows by swapping and negating $z$. Schur bounds the norm by this number, hence by $C^{|L|}$ times the norm of the unmarked temporal convolution on $L$.

## 3. Recovering the quadratic cost for a sparse array

Choose a sufficiently small fixed $\delta<1/2$ and let $B=\{p:|z_p|>\delta\}$. Delete every other spatial plaquette touching $L$, tilt included. Both of its net half coefficients are nonnegative, so this only increases the kernel. The remaining kernel factors across $L$ and its complement. By §2 one may replace the $L$ factor in the norm by the original temporal convolution at cost $C^{|L|}$. We are left with all temporal links, a set $D$ of omitted spatial plaquettes including $B$, $|D|+|L|\le C|B|$, and small tilts on the rest.

Repeat [GT226 §§2–3](gram226.md) on the remaining plaquettes with their actual reduced spatial half weights. For disjoint active patches its diagonal expansion (4) marks a subset $R$ with $\eta$ times each of the two spatial actions and each of four temporal actions per patch, using fixed $0<\eta<1/2$. Dominate by deleting the marked spatial terms altogether. The temporal edges have no repetitions in a color. By (1) the normalized operator cost is at most $e^{C(|D|+|R|)}$. The subset sum with factors $C z_p^2$ gives $e^{C|D|+C\sum z_p^2}$. For overlapping patches apply Hölder on this reduced positive kernel with absolute unit ends over the bounded colors, choosing $\delta$ small enough for GT226 after the color multiplication. Finally $|B|\le\delta^{-2}\sum z_p^2$. This proves the critical norm upper. The factorization preceded the small-tilt argument, so no supercritical Hölder factor was applied to a large coefficient.

## 4. Check against the trace divergence

The saddle in ST227 §4 has six independent staggered directions in addition to twelve constant ones modulo gradients. In the ordinary denominator one may sharpen its comparison. For the seed integral $J(t)$ of [PL220x §5](critic220x-length.md), take the largest imaginary radius $r$ first, retaining only its three cross terms with the other seeds. Each other radial integral is bounded by
$$
 C\int_0^r\frac{u^2\,du}{\sqrt{1-u^2}(1+tr^2u^2)}
 \le C\min(r^3,1/(tr)).
$$
This uses the uniform angular cosine and $\arcsin r\le\pi r/2$. Integrating the cube of the bound against $C r^2dr/\sqrt{1-r^2}$ split at $t^{-1/4}$ gives $J(t)\le C t^{-3}\log(2+t)$ for $t\ge2$. The same tilted volume in ST227 then gives $Ee^Y\ge c_W\beta^{3/2}/\log(2+\beta)$ at equality on the fixed torus. Such growth of the trace does not force growth in the top singular value. The Gaussian comparison in ST227 §5 separates gapped and massless behavior despite the common subcritical cost. Neither the endpoint norm nor the sharpening of the trace lower gives a physical gap.

**Checks and scope.** [Exact corner controls](endpoint227.py) test the two diagonal orientations and omission of the vertex sum. As a check on the center, at $z=1/\sqrt3$ it gives $C_p/A_p=1-3z/(1+3z/2)=(2-\sqrt3)/(2+\sqrt3)$ in the aligned tangent case, exactly the staggered ratio. Omitting the vertex-sum output loses (3), which pays the change to a center independent of the integration variable. Main code and open PR searches for Wilson Schur endpoint found no such estimate in the examined material. No independent verification.
