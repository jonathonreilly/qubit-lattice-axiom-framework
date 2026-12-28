# CC243. Extensive traceless plaquette sums after a Wilson wait

28 December 2026 UTC. Use [MT200 §§1–3](match200.md)'s unselected spatial limit at each coupling, with the axial and diagonal reflection, symmetry and cone hypotheses there. Start with stationary time on spatial cylinders of sides divisible by eight, probability Haar, both spatial half weights, time links integrated and division by each actual Perron value. Work on the infinite lattice with the resulting isotropic four-dimensional SU(2) Wilson Gibbs law. Write $R$ for reflected unit time transfer and $H_A(x)=\beta(1-\operatorname{Tr}U_{x,A}/2)$ for the action of the positive square in orientation $A$, a two-element subset of the four axes. Use $\beta\ge2$ and the uniform second moments from [ST227 (2)](tilt227.md). No running, pressure saturation, microscopic Gaussian limit or change of tuning is needed.

Put $h_A=H_A-EH_A$ and center the six orientations on the **same unit four-cube** by
$$
 g_A(x)=\tfrac14\sum_{s\in\{0,1\}^{A^c}} h_A(x+s)
$$
with the other entries of $s$ zero. Take any finite complex array $a_A(x)$ with $\sum_A a_A(x)=0$ at each cube and set $F=\sum_{x,A} a_A(x)g_A(x)$. Then
$$
 \sup_{\beta,\,a,\,\text{laws}}\|R^t[F]\|^2\le C t^{-1/2}
                 \qquad (t\ge 1) .                              \tag{1}
$$
Use future cubes and the **true raw** bound $E|F|^2\le1$. Support sizes, separations, time depths and coefficient costs are unrestricted. Each such sum has zero static projection already at fixed cutoff. This extends the test of [RA242 §4](rare242.md) to a simultaneous linear span. Cube centering matters. Unaveraged lower-corner differences have different Fourier phases and need a separate argument.

## 1. A raw lower independent of cancellations

Write the induced unsmoothed sum as $F=\sum w_A(x)h_A(x)$. For *any* such finite array, including scalar ones,
$$
                     E|F|^2\ge c\sum |w_A(x)|^2.                   \tag{2}
$$
Color the links with a bounded number of colors so no two in a face share a color, by bounded degree. Condition on all but one color, varying only links touching the array. These links are conditionally independent. The varying term at a link $e$ is $-\beta A_e\cdot U_e$ in unit quaternion coordinates, where $A_e$ sums its incident staples weighted by $w_p$. Treat real and imaginary coefficients separately. The conditional law has density proportional to $e^{k n\cdot U_e}$ on $S^3$, $0\le k\le6\beta$, with $n$ a unit vector.

Its transverse coordinate variance is comparable to $(1+k)^{-1}$ and its longitudinal variance to $(1+k)^{-2}$. Indeed the law of $s=n\cdot U$ has density proportional to $e^{ks}\sqrt{1-s^2}$. For $k\ge2$, $v=k(1-s)$ has density proportional to $e^{-v}\sqrt{v(2-v/k)}$ on $[0,2k]$, with bounded second moment and uniformly positive mass on each of $[1/4,1/2]$ and $[1,3/2]$. This also gives $E(1-s^2)\asymp1/k$. Use compactness for smaller $k$. Thus
$$
 \operatorname{Var}(A\cdot U)\ge c\beta^{-1}E|\operatorname{proj}_{U^\perp} A|^2 ,
$$
by splitting parallel and transverse to $n$. For any one face $p$ at $e$, now condition in the original law on all links except the edge $f$ opposite $e$ in $p$. Only that staple varies in $A_e$, as $w_p$ times an orthogonal transformation of $U_f$. Two orthogonal directions in $U_e^\perp$ are transverse to the transformed force axis at $f$. Taking variances there gives $E|\operatorname{proj}_{U_e^\perp} A_e|^2\ge c|w_p|^2/\beta$. Average over the six faces, sum over links of the color and then over colors, using the law of total variance for each color. This proves (2).

## 2. No exceptional coordinate hyperplanes

Use probability Haar in the four angles $q$, and $|q|=\max_i|q_i|$ in principal representatives. Write $D(q)$ for the raw matrix covariance density of the six $h_A$, so a coefficient column $w(q)=\sum_x e^{iq\cdot x}w(x)$ tests $w^*Dw$. By [MT200 (4)](match200.md) and polarization, the only possible singular measure is an atom at the common origin and
$$
                   0\le D(q)\le C(1+|q|^{-2})I .
$$
Here and below matrices are compared as quadratic forms. In particular no additional singular part lies on any axis or plane. These densities have bounded uniformly $1/2$-Hölder representatives on every compact set off zero, uniformly in the laws and couplings.

Here are details since a marginal in three angles can be unbounded. For any fixed unit combination, condition in angle $q_i$ on the other angles $p$. As in MT200 §2 the conditional coefficients at positive lags $l\ge l_0$ are $\int z^{l-l_0}d\nu_p(z)$ with fixed $l_0$, variation at most one, $0\le z\le1$, and $1-z\ge c|p|$ by the cone. This follows by reflected Cauchy for the forward and reversed word against every tangential translation polynomial. Summing geometrically bounds the conditional density derivative by $C/\eta^2$ if $|q_i|\ge\eta$ or $|p|\ge\eta$, $0<\eta<1$. In the first case use Abel radii tending to one away from zero. The marginal for $p\ne0$ is bounded by $C(1+1/|p|)$ by integration. At $p=0$ a marginal atom can only give the joint atom already excluded on these strips.

On a patch $|q_i|>\eta$, all derivatives in the *other* directions are therefore bounded by $C_\eta$ in the weak sense. To vary $q_i$ by $s$ within a smaller patch, first move a transverse angle by at most $2\sqrt{|s|}$ to have magnitude at least $\sqrt{|s|}$ if necessary. There the $i$ derivative costs at most $C_\eta/\sqrt{|s|}$. Return along the transverse angle. This gives modulus $C_\eta\sqrt{|s|}$. Formally apply the argument to local mollifications with radius below $\sqrt{|s|}/4$ and pass to Lebesgue points, then extend continuously. This includes patches crossing $\pi$ in circle coordinates. Polarization gives the matrix assertion.

## 3. The swap and its second branch

Let $M(q)$ be diagonal with entries $\prod_{j\notin A}\big((1+e^{iq_j})/2\big)$. Thus $w=Ma$. The cube density is $B=M^*DM$. Write $Q$ for orthogonal projection onto $\sum_A u_A=0$. We claim $QBQ$ extends to a uniformly bounded Lipschitz family with a common Lipschitz constant on the whole torus, with no atom for these combinations.

First, $B$ increases in matrix order as any $|q_i|$ decreases. Every complex combination of cube marks is even under reflection through the midplane of its unit cube in that direction. Conditional on the other angles, lags $l\ge1$ have coefficients $\int z^{l-1}d\nu(z)$ with $\nu\ge0$ by reflection about the common face of adjacent slabs and positive axial transfer. For nonzero tangent the cosine sum uses
$$
              2\frac{\cos q_i-z}{1-2z\cos q_i+z^2},
$$
increasing in $\cos q_i$. This is the one-step calculation of [coarse18](coarse18.md), now on the infinite law. Extend inequalities between nonzero points by §2.

Take $d=e_A-e_{A'}$ for two orientations differing by a transposition of axes $i,j$ with one common axis. Such differences span $\operatorname{ran}Q$. Their cube mark is odd under that swap. Thus $D_d=d^*Bd$ is bounded uniformly and atom-free by [MT200 (2)](match200.md). Its supremum $L_d$ off zero is its limit at zero by coordinate monotonicity. Points with all absolute angles equal and tending to zero approach the supremum, squeezing every other approach.

Use $t=q_i-q_j$, $p=(q_i+q_j,q_{\ne i,j})$. The pushed density $J(t,p)$ is the **average over both preimages**, differing by addition of $\pi$ in both $i,j$. Its Fourier coefficients in $t$ for $l\ge2$ are real nonpositive for almost every $p$. Indeed reflection in $x_i-x_j=l$ separates the cube and its translate by $l(e_i-e_j)$ and reverses the mark. Test arbitrary tangent translation polynomials as in MT200 §2. For almost every $p$ the coefficients are absolutely summable. Nonnegative Fejér sums at zero bound the sum of the absolute negative tail by the bounded initial coefficients. Thus
$$
                         J(0,p)\le J(2\delta,p)+C\delta^2 .
$$
Only the first cosine can cost a positive error. At generic $p$ the continuous version agrees everywhere by §2. Send $p\to0$ through such values. One branch on the left tends to $L_d$, the other to $D_d(\pi,\pi,0,0)$, with the swapped coordinates first. On the right the two points are $(\delta,-\delta,0,0)$ and its second branch. That branch differs from the second point on the left by $O(\delta^2)$ uniformly. Indeed the density is even in each angle by axial reflections. Near $(\pi,\pi,0,0)$ the pure second derivatives in those two variables are bounded since the other large angle keeps $z$ uniformly below one, the tangent marginal is bounded, and one differentiates the geometric series twice. Apply evenness about $\pi$ and move one angle at a time, or first mollify symmetrically. Consequently
$$
                      L_d-D_d(\delta,-\delta,0,0)\le C\delta^2.      \tag{3}
$$

For a small scale $r$ put $f_d(r)=L_d-D_d(r,r,r,r)$. In a single normal coordinate the drop of the cosine kernel from zero to $u$ is
$$
 T_z(u)=\frac{2(1+z)(1-\cos u)}
 {(1-z)((1-z)^2+2z(1-\cos u))}.
$$
If some tangent angle is at least $\delta$ in absolute value, then $1-z\ge c\delta$. Hence
$$
              T_z(r)\le C(r/\delta)^2 T_z(\delta)
                        \quad(0<r\le\delta\le1).
$$
The conditional spectral weights and tangent marginal are nonnegative. Integrate this inequality, then use continuity off zero to include exceptional tangent points, taking a slightly smaller trigger if necessary. Starting from $(\delta,\delta,0,0)$ move the other two angles to $r$ successively. Each comparison drop out to $\delta$ costs at most $f_d(\delta)$ by monotonicity. Then moving the first two angles down to $r$ only improves the density. By (3),
$$
                  f_d(r)\le C\delta^2+C(r/\delta)^2 f_d(\delta).
$$
For every $0<\epsilon\le1$ take $\delta=Kr$ with $K$ fixed large enough that $C K^{-\epsilon}<1/2$. Enlarge $C$ if needed to cover the compact remainder up to $\delta=1$. Divide by $r^{2-\epsilon}$ and iterate until $Kr>1$, using the uniform density bound at the last scale. This gives
$$
                    f_d(r)\le C_\epsilon r^{2-\epsilon}.            \tag{4}
$$
In using MT200 (2) here the odd plane is the exact coordinate swap through the origin. The cube lies inside a fixed box about that origin, even though its own center is half-integral.

The matrices $QBQ$ have a bounded increasing limit at zero by the spanning differences and positivity. Their shortfall from that limit for $|q|\le r$ is positive semidefinite. Its norm is bounded by a constant times the sum of the shortfalls on the spanning differences, hence by $C_\epsilon r^{2-\epsilon}$. In particular (4) also holds for each unit combination in the range of $Q$ with a uniform constant.

These compressed densities are uniformly Lipschitz. In any coordinate $u$, with tangent $p$ and $r=\max(|u|,|p|)\le1$, one has
$$
 |T'_z(u)|=\frac{2(1-z^2)|\sin u|}{((1-z)^2+2z(1-\cos u))^2}
                        \le C T_z(r)/r .
$$
Indeed either $|u|=r$ or the cone gives $1-z\ge cr$. The denominators inside the squares at $u$ and $r$ are therefore comparable and $(1-z)^2$ is no larger than either. Integrate at fixed nonzero tangent, before taking any limit in $p$. The drop out to $r$ costs $O(r)$ by (4) with $\epsilon=1$, giving a uniform first derivative bound. This is an almost-everywhere statement on the conditional lines, with ordinary smooth densities there. Away from zero the marginal of every compressed combination is bounded by its global density bound, giving the same conclusion directly from the geometric derivative estimate. Extend the Lipschitz inequalities to all lines by continuity, then polarize.

## 4. Preserve the raw cost through the zeros of the averages

Near zero replace $D$ by $(M^*)^{-1}QBQM^{-1}$, blending back to $D$ by a fixed smooth cutoff before any $|q_i|$ reaches $\pi/2$. The new matrices are uniformly bounded and $1/2$-Hölder with one constant by §§2–3. For any two allowed sums this replacement preserves their pairing exactly since $w=Ma$ and $Qa=a$. The atom contributes zero. In particular **no** division at a zero of a cosine and no bound on $\sum|a|^2$ occurs.

Convolve these matrices in the time angle alone with the degree-$(t-1)$ Fejér kernel. The uniform error is at most $C t^{-1/2}$, by integrating $|u|^{1/2}\min(t,C/(tu^2))$. Between allowed sums with induced face arrays separated in time by at least $t$, the polynomial pairing vanishes. The error is at most $C t^{-1/2}$ times the two raw norms by (2) and Parseval. Reflection and translation preserve the class of cube sums. Apply this to the reflected and forward copies after the wait, separated at least $2t$ in their face base times, to get (1). The zero atom statement is also the zero static statement by MT200 §3.

## 5. Discrimination and decision

On each square take the average of a site Gaussian $Z$ at its four corners plus the product of four independent fair site signs there, using one common sign field independent of $Z$. Take Gaussian multiplier $(\mu^2/m^2+4\sum_i\sin^2(q_i/2))^{-1}$ as in MT200 §6. The noise covariance is the identity on squares, since distinct squares have different vertex sets. Thus (2) holds. The cube averages of $Z$ coincide for all orientations and cancel exactly in every traceless combination, leaving only finite-range covariance, both for the gapped limit $\mu>0$ and the massless one $\mu=0$. Adding a common frozen sign preserves (2) and the traceless readings and creates a zero sector. These are controls outside Wilson theory. The [finite tests](critic243.py) include the alias, both drop ratios and a cancellation at high frequency.

**Decision.** Retire traceless cube-action sums with bounded raw second norm as nontrivial matched fields. For the full linear span test the remaining scalar density at the origin, including its atom, on the actual chosen tuning. The log-coupling average of coarse18 cannot be substituted at that point. Nonlinear products, a total interacting match, the unselected vacuum and the physical gap remain open.

Compared [LS191 §4](scores191.md), MT200, coarse18, ST227 and RA242. For a related infinite-volume bound see Reperta Laboratory and Jehu Lara, [A plaquette infrared bound in three dimensions, uniform in the coupling](https://hexagonmath.org/pdf/2612.10218v1#page=7), Proposition 7. Their proof sums the time kernel after bounding the projected $(1-\lambda)$ measure and uses the cone for tangential momenta. It permits an atom and an inverse-square singularity. Their finite Theorem 1 concerns three dimensions. Neither is imported here. Main and open-PR searches for Wilson plaquette Fourier susceptibility and signed swap diagonal density returned no matching derivation. This same-family argument is conditional on the cited inputs and has no independent or formal verification.

## 6. Every linear action sum reduces to the scalar cube sum

The unaveraged six-orientation span also has a finite local reduction, without a change of coupling. Take any future sum $F=\sum w_A(x)h_A(x)$ of raw norm at most one. Let $P=I-Q$ and form the finite Laurent polynomials
$$
       d=\det M,\quad b=\bar d\,(\operatorname{adj}M) w,\qquad
       w=M P b + M Q b + (1-|d|^2)w .
$$
This is an exact polynomial identity including at the zeros of $M$. In each direction three factors in $d$ average a forward shift with identity. The conjugate determinant shifts back at most three, and the adjugate followed by $M$ shifts forward at most four. Thus a common support margin $k=4$ suffices. The first term is a scalar cube sum. The second is a traceless cube sum of bounded raw norm since $QBQ$ is bounded with no atom, and $\int|b|^2\le C\int|w|^2\le C$ by (2).

The last term has zero atom and bounded raw norm. Its matrix density on the original coefficients is $(1-|d|^2)^2 D$, uniformly $O(|q|^2)$ near zero by §2 since $1-|d|^2=O(|q|^2)$. It even has a uniform $1/2$-Hölder bound in time angle. With $r=|q|>0$ and $p=q_{\ne i}\ne0$, §2 gives $|\partial_i D|\le C r^{-2}(1+1/|p|)$ as weak derivatives where the indicated tangent is nonzero. The filtered derivative is therefore bounded by $C(r+r^2/|p|)$, using the order-three zero of the derivative of the squared filter. To change the time angle by $s$ with $0<|s|\ll1$, this suffices directly if the spatial maximum is at least $\sqrt{|s|}$. Otherwise, if the time angle is at most $2\sqrt{|s|}$ in absolute value, both values of the filtered matrix are $O(|s|)$. In the remaining case move one spatial angle out to magnitude $\sqrt{|s|}$, change time there and move back. Both spatial moves have bounded derivative since time is a maximal angle along them. These line estimates extend by continuity as in §2.

The scalar filter $1-|d|^2$ is even in the time angle, so it commutes with reflection, including the different shifts of the face bases. Shift all terms forward by $k$ and reduce the remaining wait by $k$. Fejér approximation in time as in §4 gives squared reflected norm $O((t-k)^{-1/2})$ for the last term after this wait, uniformly over arrays, $t>k$. The traceless term obeys the same bound by (1). The scalar cube sum has bounded raw norm by the triangle inequality and has exactly the same static projection as $F$. Hence for this entire linear span the sole remaining test is on bounded-raw-norm scalar cube sums. Replacing the scalar by a bare orientation average would leave first-order phase errors.

The [finite scalar control](critic243.py) checks this decomposition at ordinary and singular frequencies and tests its order of vanishing.
