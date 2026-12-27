# AF216. Finite angular degree and transmission of a spectral test under boosts

27 December 2026 UTC. Working argument on [AX216 (2)](axis216.md)'s scalar completion with [DG216](diagonal216.md)'s Euclidean spectral cone, the same positive-law axial permutations and the same normalized mark throughout. These are conditional inputs for the supplied isotropic Wilson SU(2) system. We give a direct quantitative way to move the slowest spectral test away from zero momentum. No Lorentz action on the Hilbert space is assumed. A positive-energy lower bound is still missing.

## 1. The degree bound

Write $S_n$ for the limiting ordered Euclidean moment at $n$ letters and $R_\theta$ for an ordinary rotation of a coordinate plane, continued to complex angle. For generic real positions $X$ the common continued moment on this orbit satisfies
$$
         S_n(R_\theta X)=\sum_{|j|\le\lfloor n\Delta/4\rfloor}
                             a_j(X)e^{4ij\theta}.                    \tag{1}
$$
Here $\Delta$ is any exponent in AX216 (2). The claim is a constraint on anisotropy, not an assumption of rotation invariance. The two-point moment is invariant under every such rotation if $\Delta<2$.

In the two selected coordinates require every projected pair difference to be nonzero and no two projected differences to be perpendicular. This holds on an open dense set. For each real angle $u$ at least one of the two coordinates after rotation separates **all** the points. Otherwise two differences would lie on the two perpendicular axes. By compactness the larger of the minimum separations is bounded below by some $c_X>0$. For $n=1$ the statement is immediate.

At $\theta=u+iv$ order along the selected coordinate. For any successive projected gap $a>0$ there at $u$, the real normal displacement becomes $a\cosh v$, and the imaginary tangent has length $a|\sinh v|$. All other tangential coordinates are real. Thus the available margin is at least $c_X e^{-|v|}$. By DG216 the ordered joint multipliers have norm at most one after reserving two pads shorter in sum than this margin. The same-law ordered formulas agree on overlaps, by scaling down the imaginary parts in the ambient variables as in [LC216 §1](locality216.md). Choose a dyadic pad comparable to $\min(1,c_X)e^{-|v|}$, small enough. AX216 (2) in the **limit** bounds each padded insertion by $C_X e^{\Delta |v|}$. The orbit function is entire and bounded by $C_X^n e^{n\Delta |v|}$. Its period is $\pi/2$ by signed permutations, initially at real angles. Shift the Fourier contours arbitrarily far in the appropriate half-plane to obtain (1). There is no need for a uniform microscopic estimate at angle-dependent gaps while taking the cutoff limit. In contrast, individual coordinate cones would not control a general complex tangential shift, though the rotation here uses just one imaginary tangent.

## 2. What survives on real-time products

Use $U(y)=\exp i(t H-\mathbf y\cdot\mathbf P)$, with spatial signs fixed accordingly. Take a boost $\Lambda_\chi$ in one coordinate direction, with rapidity $\chi$. On Euclidean displacements $(z^0,z^j)=(-it,x)$ the formulas $z'^0=z^0\cos\theta-z^j\sin\theta$, $z'^j=z^0\sin\theta+z^j\cos\theta$ at $\theta=i\chi$ give the boost with plus signs. For the limiting Wightman distribution $W_n$,
$$
        W_n(\Lambda_\chi X)
               =\sum_{|j|\le\lfloor n\Delta/4\rfloor}
                             e^{4j\chi} T_{nj}(X) .                  \tag{2}
$$
To justify this without assumptions on the $a_j$, express each value at $i\chi$ by Laurent interpolation at $2\lfloor n\Delta/4\rfloor+1$ fixed distinct imaginary angles. For real Euclidean times in increasing order, every boosted configuration stays in the original time tube. Interpolation holds there by (1) on the generic real configurations. It extends by holomorphic uniqueness on the full ordered tube where every consecutive displacement has $\Re z^0>|\Im\mathbf z|_2$. Indeed the boosts preserve that tube, acting on the damping vectors by real Lorentz transformations. At its boundary take Euclidean times $j\varepsilon-it_j$ with $\varepsilon\downarrow0$. For a fixed boost every intervening gap now has a factor of the form $e^{-\varepsilon(H\cosh\chi\pm P_j\sinh\chi)}$, a contraction tending strongly to identity in every graph norm of AX216. The smeared insertions are continuous there by AX216 (6). This gives the distribution identity on product tests, hence by continuity on Schwartz tests. Equivalently interpret each side on product tests only. A purely spatial rotation has the analogous finite Fourier formula, by the same interpolation at real angles. The signs of both boost parameters are allowed.

Let $v$ be any finite linear combination of products of at most $k$ Schwartz smears on the vacuum. Let $v_\chi$ replace each test by its composition with $\Lambda_\chi^{-1}$. For **any** Borel spectral set $B$ put $D=\lfloor k\Delta/2\rfloor$. Then
$$
 Q(\chi)=\|\mathbf1_{\Lambda_\chi B}(H,\mathbf P)v_\chi\|^2
        =\sum_{j=-D}^D c_j e^{4j\chi}\ge0.                           \tag{3}
$$
Indeed $\langle v_\chi,U(\Lambda_\chi y)v_\chi\rangle$ is a sum of translated moments of orders at most $2k$. Interpolate using (2), then use uniqueness of Fourier transforms of finite measures. The pushback of the spectral measure is exactly the measure of the indicated boosted sets by invariance of the Minkowski pairing. No Lorentz transformation of a Hilbert vector outside the word presentation is defined or needed.

At fixed $k$ and any fixed $h>0$, for $D>0$ take $t_l=lh/(2D)$, $0\le l\le2D$. For every $a\ge0$,
$$
           \max_l Q(a+t_l)\ \ge\ c_{D,h}e^{-4Da} Q(0).             \tag{4}
$$
Indeed $x^D Q(a+\tfrac14\log x)$ is a polynomial of degree at most $2D$. Interpolate at the fixed positive nodes $e^{4t_l}$, evaluating at $e^{-4a}\in(0,1]$. The sum of absolute Lagrange coefficients times $e^{4D t_l}$ has finite supremum there. For $D=0$ take one node and constant one. This is a bound on the **same translated spectral test**, not a lower count of states.

In particular if a neighborhood of a nonzero spectral point has nonzero projection, some product vector sees it by cyclicity. If its boosted center were in an open gap, choose a smaller original neighborhood and an open interval of boosts all sending it into that gap. Vanishing of (3) on this interval forces vanishing at zero. Hence the whole joint spectral support is invariant under each coordinate boost and likewise under spatial rotations. An isolated invariant sector at the origin still requires its own test. For $a_0=\inf_{\mathbf p\in W}|\mathbf p|>0$ on a nonempty open momentum patch $W$, excluding spectrum there at $E<b$ with $b>a_0$ excludes every positive mass below $\sqrt{b^2-a_0^2}$, including nonzero lightlike vectors. A boost and rotation can move any such point into this open excluded set. This includes arbitrarily small nonzero overlaps and avoids any claim of a boost symmetry for the correlators.

## 3. A restriction on the Wilson line bound and the two-point function

If some one-letter state has spectral weight off the origin then necessarily
$$
                                \Delta\ge 1 .                       \tag{5}
$$
Moreover the one-letter measure is Lorentz invariant when $\Delta<3$. With the additional swap reflection positivity specified below, the same holds when $\Delta<5$. These are two-point statements.

Let $\nu$ be the measure of $Q(\mathbf0)\Omega$ defined band by band from AX216 (5), using $Q$ there for the point field. This is a locally finite positive measure in the closed forward cone. The measure of a smeared vacuum vector is $|\widehat f|^2\nu$ by the spectral theorem. The consistency of the pads gives
$$
          \int e^{-2bE}\,d\nu=\|A_b(\mathbf0)\Omega\|^2
                                        \le C^2 b^{-2\Delta}
$$
for dyadic $b\le1/2$. In particular $\nu(E\le L)\le C'(1+L)^{2\Delta}$. For any compact $B$ choose a Schwartz test with transform identically one near $B$. The transported test has transform one near $gB$ by invariance of the pairing. Thus (3) gives
$$
         \nu(\Lambda_a B)=\sum_{j=-D}^D c_j(B)e^{4ja},
                       \qquad D=\lfloor\Delta/2\rfloor .            \tag{6}
$$
Each $c_j$ is a real signed Radon measure given by a fixed linear combination of finitely many pullbacks of $\nu$, by interpolation. It has polynomial growth since each fixed boost changes the energy by a bounded factor on the cone.

**Angular averaging.** For any compact $K$ and any spatial coordinate circle $R_i(u)$ the function $u\mapsto\nu(R_i(u)K)$ is nonnegative and a trigonometric polynomial of degree at most $4D$, by the spatial version of (2) and spectral uniqueness as in (3). Its value at zero is at most $C_D$ times its integral with either the uniform probability on $[0,2\pi]$ or $(\sin u)\,du/2$ on $[0,\pi]$. Indeed both weighted $L^1$ norms are norms on this finite-dimensional space and the functions are nonnegative. Apply this three times, each time **left** multiplying the current compact set by a new coordinate rotation. Use successive axes $3,2,3$, with the sine law for the middle one. These Euler angles give normalized Haar measure on $SO(3)$ since the image of the third unit vector is uniform on the sphere with a uniform residual rotation about it. Thus
$$
               \nu(K)\le C_D^3\int\nu(RK)\,dR .                     \tag{7}
$$
In particular every fixed nonzero spatial ray has zero weight, allowing arbitrary energies and excluding points with spatial momentum zero. For a compact portion this follows by Fubini since the Haar fraction carrying a given nonzero spatial direction onto a fixed direction is zero. Exhaust the ray by compact portions.

Fix a compact $B$ in the cone with $E+p_1\ge c>0$. For large $a>0$ the boost gives $E',p'_1$ both comparable to $e^a$, since $E'\pm p'_1=e^{\pm a}(E\pm p_1)$. Transverse momenta remain bounded. The directions of $K=\Lambda_a B$ therefore lie in a spherical cap of radius $O_B(e^{-a})$. For each momentum the Haar fraction of rotations for which it belongs to $RK$ is $O_B(e^{-2a})$, by the cap area. Integrating (7) in the opposite order yields
$$
     \nu(\Lambda_a B)\le C_B e^{-2a}\nu(E\le C_B e^a)
                           \le C'_B e^{(2\Delta-2)a}.                \tag{8}
$$
Thus $c_j(B)=0$ for $4j>2\Delta-2$ by (6). The only part of the cone away from zero missed by exhaustion with $E+p_1\ge 1/n$ is the opposite null ray. Its images under this boost are still that ray, so all the coefficients vanish on it by (7). The reverse boost gives the same conclusion for $-4j>2\Delta-2$. The origin contributes a constant only. This proves (5) and removes every nonconstant mode for $\Delta<3$. Apply this to all three coordinate boosts. Their infinitesimal generators and pairwise brackets span the Lorentz Lie algebra, so the closed subgroup they generate contains the connected proper orthochronous group. Invariance passes to its closure by testing against continuous compactly supported functions. On AX216's nonzero centered normalization with simple vacuum the premise of (5) holds. A static extra bit alone would not suffice.

**Additional swap test.** Suppose the marks themselves transform as scalars under the signed swaps of [QR129i (1)](rigidity129i.md), with reflection positivity through the corresponding lattice planes on the same raw laws. Fix the time and first spatial axes. A real Euclidean rotation by $\pi/4$ in this plane sends the time-normal reflection to a signed swap. The rotated separated two-point kernel at positive time difference $u$ and spatial difference $\mathbf x$ is
$$
      \int e^{-u E-i\mathbf p\cdot\mathbf x}\,d\nu_*(p),
      \qquad \nu_*=\sum_{j=-D}^D (-1)^j c_j .                      \tag{9}
$$
Indeed at angle $ia$ the kernel equals the same integral with $\nu(\Lambda_a\,\cdot)$ by a change of variables in the time-tube formula. Depending on the boost convention this reverses $a$, leaving $(-1)^j$ unchanged. Interpolate at these angles via (1), then evaluate at $\pi/4$. For two letters the projected difference is nonzero since $u>0$, so the ordering argument always applies.

For any finite family of points at strictly positive times in these rotated coordinates, the matrix of (9) with time sums and spatial differences is positive semidefinite. Round the rotated positions to the original lattice, reflect the rounded sites by the exact signed swap, and apply swap positivity before the limit. The marks fit on the required side since their radii are $o(m)$. Each reflected pair has a nonzero separation along at least one original axis since its rotated time difference is positive. Hence AX216 applies to each entry in that ordering. This proves positivity of $\nu_*$ itself. Indeed after multiplying it by $e^{-2bE}$ for fixed $b>0$ it is a finite signed measure, nonnegative against squares of absolute values of finite sums of $e^{-tE-i\mathbf p\cdot\mathbf x}$ with $t>0$, by choosing the times $t+b$. These exponentials span a selfadjoint algebra separating points and vanishing nowhere in $C_0$ of the closed forward cone. They tend to zero at infinity by the cone. Stone–Weierstrass and square-root approximation give the assertion.

By (6) and uniqueness of its coefficients,
$c_j(\Lambda_a B)=e^{4ja}c_j(B)$.
Hence both $\sum_j c_j(B)e^{4ja}$ and $\sum_j(-1)^j c_j(B)e^{4ja}$ are nonnegative for every $a$. For $\Delta<5$, (8) and its reverse leave only $j=0,\pm1$. Sending $a$ to either infinity forces both odd coefficients to vanish. This proves the stronger assertion with the stated swap input.

**Controls.** The massless scalar has $\Delta=1$ and saturates the growth exponent in (8) for compact sets of positive measure. A positive one-letter density proportional to $(E^4+\sum_i p_i^4)d^3\mathbf p/(2E)$ on the future massless shell has cumulative growth $L^6$ and nonconstant modes of order one. Its Euclidean kernel off coincidence is the sum of fourth derivatives of the scalar kernel. Rotation by $\pi/4$ in the first plane changes the first two numerator terms to $(E^4-6E^2p_1^2+p_1^4)/2$. This is negative on the first spatial ray and remains negative after adding the transverse terms on a surrounding open cone. Thus this example fails the extra swap test. It illustrates why positivity in (9) needs justification. No bound on a Wilson mass follows from these controls.

**Sharp endpoint with the swap.** Distinguish the preceding unsquared numerator from the **square** in [CG215](control215.md), last section. That lattice Gaussian example passes the signed swap test and gives a noninvariant two-point measure at $\Delta=5$. Here are the extra details for AX216's specific order of limits. Use CG215's $\delta=m^{-3/2}$, radius-two $Y=\sum_{i=0}^3\Delta_i^2 X$, and $\sin Y$ divided by its axial normalization of order $m^{-5}$. The massive nearest-neighbor Gaussian on the infinite lattice is reflection positive across signed swaps. Given the fixed diagonal plane its two open sides are conditionally independent and reflected copies, since an edge cannot skip the plane. Equivalently take symmetric finite zero-boundary boxes and then their local limit at positive lattice mass, using the convergent massive random-walk Green series. The mark is scalar under the swap. This input concerns the limiting cylinder law at each cutoff.

At fixed $b\le1/2$, $d=\lfloor bm\rfloor$, use the torus of sides $(2dp,s,s,s)$ for the repeated line. The sum of the absolute covariances of $Y$ from one visit to all *other* visits is at most
$
 C\sum_{\ell\in\mathbb Z\setminus\{0\}}\sum_{z\in\mathbb Z^3}
                   \max(2d|\ell|,s|z|_\infty)^{-10}
          \le C' d^{-10}\quad(s\ge2d,\ d\ge3).
$
Indeed the temporal image indices of other visits never include zero. Use CG215's uniform longest-coordinate bound and the Gaussian image sum. Its signed graph expansion with $p$ vertices now bounds the unnormalized root by $C''d^{-5}$ uniformly in even $p$. At fixed $s,m$ the even root limit exists by the positive transfer and the bounded insertion as in AX216 (3). For the massive Gaussian the one-step kernel is a Gaussian convolution between spatial and mass half weights, positive and Hilbert–Schmidt. Thus AX216 (2) holds with $\Delta=5$ in the prescribed order. CG215's fixed-order scaling gives density proportional to
$
        (E^4+\sum_i p_i^4)^2\,d^3\mathbf p/(2E),\qquad E=|\mathbf p| .
$
It is anisotropic even on a spatial sphere. Rotation by $\pi/4$ gives the **square** of the transformed polynomial from the previous control. The axial return $(2/T)^{10}$ also forces $\Delta\ge5$ by the padded second moment. Consequently the strict cutoff at five cannot be increased for these structural hypotheses, even on bounded local lattice marks with swap positivity and simple Gaussian vacuum. This test uses no empirical input.

**Decision.** Seek a lower energy strictly above the kinetic threshold on one moving patch by the actual Wilson dynamics. A massless scalar has $\Delta=1$ and attains the threshold of (5), so even the most restrictive admissible degree does not establish this lower bound. No general higher-point covariance follows merely from (1). The general group problem, the normalized Wilson line bound, the moving-patch exclusion, and totality and identification remain open.

[Finite diagnostics](angular216.py) exercise separation, interpolation, clock signs and the strict patch margin. The proof uses elementary complex continuation on the stated inputs. The separate spectral support argument of Jacques Bros and Henri Epstein, [Properties B and C, pp. 13–18](https://arxiv.org/pdf/hep-th/0204118), as used in [BE216](hyperboloid216.md), uses forward and backward momentum tubes and real coincidence regions. Here the finite degree instead uses a polynomial bound on all axial insertions. No independently verified standing.
