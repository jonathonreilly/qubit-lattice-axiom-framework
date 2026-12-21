# TW123. Which part of a Wilson forecast can still carry a slow state?

21 December 2026 UTC. Working proof on the actual isotropic four-dimensional Wilson SU(2) measure. Same lineage, no independent verification. The variance of the remaining prediction is open.

## 1. An estimate with most links unobserved

Use probability Haar, plaquette cost $\beta |1-U_p|^2/2$, $\beta\ge2$, and the ordinary time circle or stationary infinite-time cylinder of spatial side $s$. In the transfer representation keep both spatial halves, integrate every temporal transport and divide by the true Perron eigenvalue. Use $b\ge4$ dividing $s$, $s\ge2b$. Put
$$
 r=c_0 b^{-3},\qquad
 \rho=C\left(b^{-1}+b^{13}\log(2+\beta)/\beta\right).
$$
Constants here are numerical, with $c_0$ sufficiently small. Record the spatial grid walls in §2 and the positions and values of some exceptional links in their specified frames. The **expected** number of recorded links per time is at most $\rho s^3$. All ordinary links are still integrated. In particular no high-action field is deleted.

Let $Y$ be a smooth gauge-invariant mark on a set of times $I$ consisting of one or two intervals. A link is assigned the time of its initial vertex in positive orientation. For $T\ge 10$ observe the above record out to time distance $T+5$ from $I$, denoting this data by $A$. Allow an additional pin record $F$ supported outside time distance $T+8$ with private randomness there, and allow $Y$ to depend parametrically on $F$. Gauge invariance is only needed under changes in the working band. Use $\mathcal D(Y)=E\sum |\nabla_eY|^2$ on the unit link spheres holding $F$ fixed, and suppose the pointwise gradient norm is bounded by $M$. Then
$$
 E\operatorname{Var}(Y\mid A,F)
 \le C b^2\mathcal D(Y)/\beta+
 C b^6s^3 M^2\exp(-cT/b^{3/2}).                                      \tag{1}
$$
Assume the band used here has room for the stated padding. On a full circle without pins use the whole record, with zero second term and no restriction on $I$. Taking $T\to\infty$ gives the corresponding whole-record version on a stationary cylinder without pins. In the latter assertions one may use finite gradient energy by smooth approximation. The count is a density in space at each time, not a bit bound or compression below one row summed over all times.

## 2. Conditional geometry

Partition space into cubes of side $b$ extended through time. Reveal links on the walls, including temporal links there. Work in each tube separately. Write $x=0,\ldots,b$ for the first spatial coordinate and $q$ for the other two and time. Set the first-direction links at $0\le x<b-1$ to identity by transport from $x=0$. At side walls this only changes the known frame and can be done separately in each tube. On internal vertices this is an anchored tree change of variables. Successive Haar translations leave independent Haar reference on the other links. Tree variables integrate out for invariant functions. The last axial link is $W(q)$, known on side walls. Write $H_x(q,q')$ for transverse links, including time links.

For each unfixed $H_x$ take reference $H_0$ on the corresponding base edge. For each unfixed $W$ take the value obtained by solving
$$
 W(q)H_b(q,q')=H_0(q,q')W(q')
$$
successively along a straight path to the second-coordinate zero wall, beginning there. These are references only. Keep prescribed wall values on fixed links. If all plaquette chords in this tube within two times of the layer are at most $u$, then the deviations of $H_x$ from $H_0$ below the top are at most $bu$, by successive mixed squares. The last mixed squares along the path then bound the deviation of $W$ by $C b^2u$. This uses bi-invariance and does not require small wall links.

Use exponential coordinates about each reference. Flag individual unfixed coordinates outside the radius-$r$ ball. Freeze and record those coordinates and all unfixed links sharing a face with them. Also freeze unfixed links of each face whose reference chord exceeds $10r$. Finally freeze $W(q)$ if any mixed face along its axial column, including faces on either side, has such a reference defect or a flagged link. Keep the flag positions. All selection information besides the flags follows from the wall. Thus after conditioning the remaining domains are **products of balls**. In particular conditioning directly on plaquette inequalities would not justify this step. Every face incident on a free variation has actual chord $\le14r$ throughout its product domain. The same bound holds down a column of any free $W$. The rules use only a fixed number of adjacent times.

A recorded exception requires a chord larger than $c b^{-5}$ in an adjacent tube time segment with $O(b^3)$ faces. Every plaquette has mean squared chord at most $C\log(2+\beta)/\beta$. Indeed on a finite periodic lattice restrict all links to identity caps of radius $\beta^{-1/2}$ to lower bound the partition function by $\exp[-C\,\mathrm{volume}\log(2+\beta)]$. Convexity of log partition between zero and $\beta$, translation invariance and positivity of each orientation cost suffice. Pass to stationary time at fixed spatial size. A union bound proves the asserted count, including the deterministic walls. The bound is averaged under the original law even with $F$ present.

## 3. Curvature after fixing the frame

Freeze additionally arbitrary end layers when considering a finite band. In the remaining variables let $V$ be the negative log density including Haar Jacobians. Use a coordinate variation $z$, with corresponding left velocities $v=\dot U U^{-1}$, zero at every fixed link. Their norms are uniformly comparable. Base each axial mixed square at the start of its first positive axial edge, using $U_p=W(q)H_bW(q')^{-1}H_{b-1}^{-1}$ on the top. This fixes the velocity convention. Write $Q=\sum_p |\dot U_p|^2$ and denote velocities of $H_x,W$ by $h_x,w$. All estimates extend velocities by zero outside. On the lower mixed squares differences of the **norms** of consecutive $h_x$ are bounded by the plaquette speeds. The base velocity is zero. Thus
$$
 \sum|h|^2\le b^2 Q,\qquad \sum|h_{b-1}|^2\le b Q.
$$
On the top squares
$$
 |w(q)-\operatorname{Ad}_{H_{b-1}} w(q')|
 \le |\dot U_p|+|h_{b-1}|+C r |w(q')|.                          \tag{2}
$$
Differentiate the two routes $W(q)H_b$ and $H_{b-1}W(q')$. The adjoint discrepancy is from their relative holonomy and is needed only if a velocity is present. Summing along the second coordinate from a fixed wall, then squaring, gives
$\sum |w|^2\le Cb^3 Q+C b^2r^2\sum|w|^2$, hence $|z|^2\le C b^3 Q$. Fixed coordinates can only restrict the variations.

The Hessian of the plaquette cost divided by $\beta$ is $|\dot U_p|^2+\langle U_p-1,\ddot U_p\rangle$. The last term summed in absolute value is at most $Cr|z|^2$ by bounded incidence and smooth charts. The negative log Haar Jacobian $-2\log(\sin |z_e|/|z_e|)$ in the corresponding coordinates is convex near zero. Consequently
$$
 V''[z,z]\ge c\beta Q\ge c\beta b^{-3}|z|^2 .                   \tag{3}
$$
Its operator norm is at most $C\beta$ and it couples times at distance at most one.

For the **observable** the factor $b^3$ improves to $b^2$. Add the infinitesimal gauge velocity $\omega(x,q)=-x w(q)/b$ below the top and zero at the top. It vanishes on the walls, and redistributes the axial velocity into $w/b$ on all $b$ edges. Transversely its cost in squared norm is bounded by
$$
 C b\sum_{q,q'}|w(q)-\operatorname{Ad}_{H_{b-1}}w(q')|^2
       +C b^3r^2\sum|w|^2\le C b^2 Q .
$$
Indeed $H_x$ differs from $H_{b-1}$ below the top by $O(br)$ whenever $w(q')\ne0$, by the extra column rule. Apply (2). This change can move frozen links. Gauge invariance of the original function gives $|dY[z]|^2\le C b^2 Q\sum_e|\nabla_e Y|^2$, retaining the gradients on those links as well. By (3) the inverse-Hessian variance bound on the product of balls gives the first term of (1) conditional on the ends, after averaging.

## 4. Removing the end layers

Here are analytic details also proving the variance inequality used above. Use the variables in time distance at most $T$ from $I$ and first fix everything outside in axial coordinates. All flags affecting this region are known. The remaining density has the product domains above since exterior flags are coordinate tests with known references. Only adjacent exterior layers enter its action. Compare two possible exteriors at the same record by linear interpolation of their unrecorded adjacent log coordinates inside the balls. The frozen neighboring values are the same. Along this interpolation (3) holds and the parameter derivative $B$ of the action has gradient supported at the ends with norm $\le C\beta s^{3/2}$, by bounded mixed derivatives and at most four ends. The derivative of the conditional expectation of $Y$ is $-\operatorname{Cov}(Y,B)$.

In any such finite product with Neumann boundaries write $L=\Delta-\nabla V\cdot\nabla$ and solve $-Lu=Y-EY$. For positive scalar weights $a_e$ per ball put $D=\operatorname{diag}(a_e)$. Differentiation and integration by parts give
$$
 E\langle D\nabla u,D\nabla Y\rangle
 \ge E\langle D\nabla u,D V''\nabla u\rangle .
$$
The discarded terms are nonnegative weighted squares of second derivatives and the second fundamental forms on each ball. On another ball's boundary the cross normal derivative vanishes. One justification is first to use finite sums of products of Neumann Laplacian eigenfunctions on the balls. For the weak mean-zero solution, existence follows by the ordinary finite-domain Poincaré inequality and bounded positive density. Its unweighted Neumann Laplacian is in $L^2$ by the equation. Product spectral truncations converge in its graph norm and in second derivatives by the same unweighted integrated identity with $V=0$. To pass the left side with $Y=-Lu+EY$, first integrate the derivative off $Y$ using Neumann data, requiring only second derivatives. For $D=1$ Cauchy with $V''$ and $\operatorname{Var}Y=E\nabla u\cdot\nabla Y$ gives the variance inequality.

Take $a_e=\exp(c_1\operatorname{dist}(t_e,I)/b^{3/2})$ with small $c_1>0$. Only the symmetric part of $DV''D^{-1}-V''$ enters its quadratic form. Its $ef$ block is $[\cosh(\log(a_e/a_f))-1]V''_{ef}$, giving norm at most $C\beta c_1^2/b^3$ by bounded incidence. Absorb it in (3). Hence $\|D\nabla u\|_2\le Cb^3 M/\beta$. Pair with $D^{-1}\nabla B$ to bound the covariance by $C b^3 M s^{3/2} e^{-cT/b^{3/2}}$. Square the resulting oscillation of conditional means and use total variance to prove (1). If needed, carry the auxiliary wall coordinates one more layer to define charts on an end. These are within the stated padding. This argument uses neither independent exterior fields nor uniform smallness of the original plaquettes.

## 5. The remaining physical loss

For a centered real invariant row $f$ in stationary time with Markov transfer $P$ put $f_j=(P^j f)(X_j)$, $v_j=E f_j^2$, $Y_j=K f_j$ for the exact auxiliary redraw of [MB122](match122.md). Partial redraw of the supporting row preserves its pairing with every test on row $j+2$. Thus $E(Y_j\mid X_{j+2})=f_{j+2}$. The score estimate of [GW122 (2)](gradient122.md) gives
$$
 \mathcal D(Y_j)\le C(1+\beta)(v_j-v_{j+2}).
$$
Also $E|Y_j-f_j|^2\le v_j-EY_j^2$ by positivity of $K$. With the whole record this proves the unconditional bound
$$
 E\operatorname{Var}(f_j\mid A)\le C b^2(v_j-v_{j+2}).           \tag{4}
$$
It holds even for unbounded row vectors in raw second norm by approximation. On the entire physical band $-m\log P\le E_*$ this is at most $C b^2 E_*v_j/m$. No eigenvector count, minimum overlap or choice of waiting time enters. A state hidden from the record cannot be this slow. The whole record includes arbitrarily distant times.

For a bounded forecast of [RP123 (3)](tensor123.md) on the ordinary circle, use (1) with its actual prefix $F$, two intervals of width three, and $M^2\le C(1+\beta)$ by the score bound. The forecast is invariant under gauge changes in the band since the prefix is remote. At polynomially bounded $\beta\to\infty$ choose dyadic $b$ of order $\min((\beta/\log(2+\beta))^{1/14},m^{1/6})$, $T=\lceil C' b^{3/2}\log m\rceil$ with $C'$ sufficiently large, $s=m^{12}$. The recorded fraction is $O(1/b)$ and $T=o(m)$. Start RP123 at $j=T+12$. The error term in (1) is $o(1/D)$, with $D$ the slot count there. Thus **only**
$$
 E\operatorname{Var}(E[Y_j\mid A,F]\mid F)
    \le A_0 m\mathcal D(Y_j)/(1+\beta)+o(1/D)                     \tag{5}
$$
is still required for its three-layer test, with a uniform error over the employed indices and one common constant. Indeed add (1) and use $b^2=o(m)$. The delayed start changes only constants. The slot record is held in both conditionings. Alternatively test precisely this residual on independent replicas as in RP123 (4)–(6), forming the phase from $E[Y_j\mid A,F]$ and charging the gradient of the original $Y_j$. No differentiation of the selected record is used. At $L\sim C_*m\log S$ and sufficiently large fixed $C_*$ this would give vanishing log heat. The physical consequence still requires the comparison and matching hypotheses there.

Neither sparse observation nor (4) implies (5). A static replicated sign copied onto the walls would be recovered exactly with no physical loss. The massive and zero-deleted massless controls in RP123 separate the heat conclusion. The gauge-flux examples in [the adverse reading](critic123.md) warn against inferring the converse from a gap. The next test is the contribution to (5) from the recorded walls **together with** the locations and values of the exceptions. Replacing the latter by their mean density can miss normalized rare directions.

Compare Carlen, Cordero-Erausquin and Lieb [§1 (1.3) and §2](https://arxiv.org/pdf/1106.0709) for the inverse-Hessian inequality and differentiated Poisson equation on Euclidean space. The product boundaries and weighted step were treated here. Main and open-PR searches for Wilson Poincare multiscale, Wilson Chebyshev heat bath and Yang Mills variance conditional gradient gave no matches. [Finite diagnostics](tube123.py) do not check the limiting inequalities.
