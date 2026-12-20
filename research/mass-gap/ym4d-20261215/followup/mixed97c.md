# MS97c. Remove both one-row costs from the Wilson seam

20 December 2026 UTC. Working extension of [CM97c §2](common97c.md), using its connected expansion and [CP97c §1](capture97c.md). Same-family proof work, independent verification open. No empirical or framework hypothesis.

Use the ordinary **unrestricted** isotropic four-dimensional SU(2) Wilson lattice of CM97c with $s\ge8$ even, $V=s^3$, $2\le\beta\le V$, $B\ge6$ even. Each of $l$ copies of a $B$-step corridor has one temporal layer changed to coupling $t$, the other $B-1$ remain at $\beta$, and all spatial couplings are $\beta$. Retain Haar probability and all half spatial weights. For integers $l\ge2$, let
$$
 z_l(t)=\operatorname{Tr}[(T_t T^{B-1})^l],\quad
 D_l(t)=\frac{l\log z_1(t)-\log z_l(t)}{l-1}.
$$
Thus $D_2(\beta)$ is minus the log of the arithmetic swap affinity, and $D_l(0)=0$. For absolute positive constants, uniformly in $l$ and the corridor length,
$$
 \boxed{0\le D_l(t)\le C V\left(\frac{t^4}{\beta^2}+(Ct)^s\right),
       \qquad 0\le t\le c.}                                      \tag{1}
$$
This improves the $t^4$ part of the integrated **signed** cost in CM97c (2a)–(2b) by a factor $\beta$. It does not improve the entire path length in CM97c (1).

## 1. A projection before estimating any action

Write $o$ for the identity spatial row and define
$$
 J_t(x,y)=\frac{T_t(x,o)T_t(o,y)}{T_t(o,o)},\qquad
 \delta_t(x,y)=\log\frac{T_t(x,y)}{J_t(x,y)} .
$$
All kernels in the logarithm are strictly positive. Also $0\le J_t\le T_t$ as quadratic forms. Indeed the exponential Gram kernel in CP97c §4 at coupling $t$ has an orthogonal action of the spatial vertex gauges on its feature space. Project each feature onto invariants and multiply by the spatial half weight. These features have Gram kernel $T_t$, and projection onto the span of the feature at $o$ gives $J_t$.

For $H=T^{(B-1)/2}T_t T^{(B-1)/2}$ we have $z_l=\operatorname{Tr}H^l$. Replacing $T_t$ by $J_t$ gives a positive rank-one operator below $H$. Its trace is therefore at most the largest eigenvalue of $H$, and its trace divided by $z_1$ is precisely $E_{1,t}e^{-\delta_t}$. The expectation uses the genuine one-seam endpoint law proportional to $T_t(x,y) T^{B-1}(y,x)$. Consequently
$$
 0\le D_l(t)\le -\frac{l}{l-1}\log E_{1,t} e^{-\delta_t}
          \le \frac{l}{l-1} E_{1,t}\delta_t .                       \tag{2}
$$
The first inequality uses the positive spectrum. No pointwise sign of the mixed log difference is required. This comparison holds throughout $0\le t\le\beta$ and before applying any expansion.

## 2. Spatial moments next to the weak layer

For a spatial plaquette $p$ on either endpoint row the actual changed law obeys
$$
       E_{1,t} e^{\beta h_p/4}\le C,\qquad
       E_{1,t} h_p^2\le C/\beta^2\quad (t\le c),                   \tag{3}
$$
where $h_p=|1-U_p|^2/2$. Indeed CM97c §2 with one corridor gives $E_{1,t}e^{\beta(Y(x)+Y(y))/4}\le e^{CV}$ since $\log(2+\beta)=O(V)$. Namely the lower denominator uses $e^{-2Nt}\langle b,T^{B-1} b\rangle$ and the upper numerator uses $\langle\widetilde b,T^{B-1}\widetilde b\rangle$, with $N=3V$ and the two weights of that proof.

Replicate the single positive mark $e^{\beta h_p/4}$ in the three spatial axes successively by trace Hölder. In each axis the background transfer has the same weights in each step, although its temporal-link crossings can use $t$ at the seam. They still have positive semidefinite convolution since $t\ge0$. At each stage all previously copied marks occupy one crossing or one tangential slice of the new axis. In a crossing, the marked transfer just reduces the corresponding couplings to $3\beta/4$ and stays positive semidefinite. Apply Schatten Hölder to it and the other $s-1$ identical background steps, and divide by the background partition. On a tangential slice with multiplication $M$ and background transfer $A$, use the same argument on $A^{1/2}M A^{1/2}$ and $A$. This bounds the marked expectation by the $s$th root of the expectation with the marks at all translates along the axis. The three rounds give $V$ distinct faces of one orientation on the same row, whose total $h$ is at most its $Y$. Taking the $V$th root proves (3). This use of spatial positivity has no arbitrary local conditioning in the measure.

## 3. A second-order cancellation on each row

In $\delta_t$ the scalar factors and the magnetic weights cancel. Apply the absolutely convergent expansion of $\log P$ from CM97c §2, with $t$ sufficiently small. All terms of total degree $j$ have connected edge supports with no leaf, hence $j\ge4$, and their number per root and sup norms are each at most $C^j$. For $j\ge s$ sum the four absolute bounds to get $CV(Ct)^s$.

For $j<s$, fix a support and a coefficient. Tree gauge on each row separately, retaining the identity in the other entries when evaluating that row at $o$. The squared maximal angle on remaining links of $x$ is bounded by $Cj^4 Y_{p,j}(x)$, where $Y_{p,j}$ sums the spatial actions within distance $3j$ of the chosen root $p$ as in CM97c. Use the same estimate on $y$. On the two straight angle paths from identity let the coefficient be $f(u,v)$ for $0\le u,v\le1$. Independent conjugation on either row gives $f_u(0,v)=f_v(u,0)=0$ identically. Thus its mixed difference is
$$
 \int_0^1\!\int_0^1 (1-u)(1-v)\,\partial_u^2\partial_v^2 f(u,v)\,du\,dv .
$$
The trigonometric degree and coefficient bound in CM97c gives at most $C^j Y_{p,j}(x)Y_{p,j}(y)$ in absolute value. In detail, there are at most $9^j$ frequencies, each coefficient bounded by $C^j$, and each directional derivative costs at most $j$ times the maximal angle on its own row. Absorb fixed powers of $j$ in $C^j$. By (3) and Cauchy the expectation of this bound is at most $C^j/\beta^2$ since each local sum has at most $Cj^3$ terms. This requires no independence of the neighboring rows. Sum in $j$ and in the root and use (2) to get (1).

## 4. The leading term distinguishes the remaining issue

At fixed geometry and $\beta$ let $\nu$ be the two open ends at $t=0$, with density $b(x) T^{B-1}(x,y)b(y)/z_1(0)$. Then
$$
 \lim_{t\downarrow0} \frac{D_l(t)}{t^4}
 =\frac{l}{64(l-1)}\sum_p \operatorname{Cov}_{\nu}(h_p(x),h_p(y)).    \tag{4}
$$
Indeed a degree-four support is a spatial square with every edge used once. Its gauge integral gives $\operatorname{Re}(x_p)\operatorname{Re}(y_p)/64$ in quaternion notation. Orient around the square using inversion inside half traces. Successive integration of three vertex rotations pairs fundamental traces with a factor $1/2$ each, and integration of the remaining conjugation gives another $1/2$ on the product of two full traces. The four half-trace factors give $1/16$, and both remaining full traces equal twice the real parts. These integrations follow from uniform quaternion second moments or fundamental orthogonality. The scalar one-link terms cancel from $D_l$. At zero the long circle separates into independent corridors. Each changed seam on that circle sees ends from different corridors, whereas the short circle sees the two ends of one. Subtracting the two products of real parts gives the stated covariance. This is a fixed-geometry coefficient, with no assertion of a uniform remainder relative to that covariance.

**Decision.** Keep this signed comparison and retire separate absolute first-order estimates at small coupling on the seam. At $aB\sim C_*\log(as)$ the factor $V/\beta^2$ can still be enormous. In particular (1) remains compatible with massless heat, and a small initial segment alone cannot exclude one hidden level. Test the signed connected expansion around the **open-corridor law** first, retaining (4) in the remainder, then treat the interval above $c$. On the restricted paths of [LC97c](tiles97c.md), (2) works with the same projection on both sides of each transfer. The spatial moment proof (3) does not automatically carry over. No physical rate, unique vacuum or nontrivial match is obtained. [Algebra checks](mixed97c.py) and [output](MIXED97C.txt) test the normalization and the one-corridor covariance subtraction.
