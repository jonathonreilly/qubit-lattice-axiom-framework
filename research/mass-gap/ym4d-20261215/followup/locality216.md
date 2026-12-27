# LC216. Commutation at every strictly spacelike separation in the conditional scalar theory

27 December 2026 UTC. Working continuation argument on [AX216 §§1–3](axis216.md), including its **unproved** power bound (2) for a centered scalar on stationary cylindrical limits of isotropic four-dimensional pure SU(2) Wilson theory. Use the same law for every axial ordering, with the cone [DG216 (1)](diagonal216.md) on its buffered completions. On those hypotheses the real-time field of AX216 obeys
$$
       [\Phi(f),\Phi(g)]=0\quad\text{on }\mathcal D
       \quad\text{if}\quad |t-t'|<|\mathbf x-\mathbf y|_2              \tag{1}
$$
for every pair of points in the respective supports of two smooth compactly supported tests. This extends AX216 (7) beyond its largest-coordinate region. It does not establish rotational covariance, the Wilson power bound, a full field identification or a gap. No rotation of the law by a general angle will be used.

## 1. The scalar functions to continue

Localize the two supports into sufficiently small boxes, using compactness and a partition of unity. Write $r=|\mathbf x-\mathbf y|_2$. We may take $0<r_-\le r\le r_+$ and $|t-t'|\le T<r_-$ on the boxes. Fix $T<T_1<T_2<r_-$. Insert the two letters between a reflected word on the left and a future word on the right. The exterior words are real Euclidean configurations with a positive time buffer. In **each** spatial coordinate take the left positions very far below both boxes and the right positions very far above, with all exterior positions distinct in that coordinate. The required distances will be finite, fixed before choosing the words, independent of their lengths. These two independent families are graph dense by AX216 §3 and [DS214 §2](dense214.md) using a common positive time shift. The empty word is allowed.

Let $z\in\mathbb C^3$ be the relative spatial displacement and $w\in\mathbb C$ the relative Euclidean time, taking the second letter minus the first in both cases. Fix their real spatial midpoint and take the Euclidean time midpoint $-i(t+t')/2$. Use midpoint plus or minus half the corresponding displacement. For each spatial axis $j$ the ordered analytic expression is available for
$$
      |\Re z_j|^2>\sum_{k\ne j}|\Im z_k|^2+(\Im w)^2 .             \tag{2}
$$
The sign of $\Re z_j$ specifies the order. This assertion is on any preassigned bounded range of the variables, with exterior positions chosen sufficiently far apart from the central pair. Indeed the limiting spectrum for evolution along $j$ satisfies $H_j\ge|\mathbf P_{\rm tangent}|_2$ by DG216 and AX216 §2. Each joint multiplier is bounded and holomorphic when the real axial gap strictly exceeds the Euclidean length of the imaginary tangential displacement. Reserve sufficiently small positive pads on compact subsets and apply the ordered insertion bound. Time in this expression is a tangential direction. For the exterior gaps it suffices that every exterior coordinate lie beyond the full range of central real coordinates by more than the largest imaginary tangential length plus one. Other gaps between exterior letters are positive by their ordering.

On overlaps the formulas agree by holomorphic uniqueness. To see the relevant component, scale **all** imaginary parts to zero, including the common time midpoint. Every required strict inequality remains true. For real positions the scalar moments agree by the common-law hypothesis, first with all times distinct, then by continuity in the specified spatial orders. Use the midpoint as an additional variable for this argument. Thus we may talk about a single germ at $w=0$ wherever at least one of (2) holds. For real nonzero $z$ there is always such a germ.

## 2. One complex angle with a small third coordinate

Restrict temporarily to the quadric $z_1^2+z_2^2+z_3^2=r^2$, with $r$ real as above. For $|z_3|<2\delta$ small write $\rho^2=r^2-z_3^2$, $\rho=A+iB$ near the positive root. Put
$$
              z_1=\rho\cos\theta,\qquad z_2=\rho\sin\theta,
                          \quad\theta=u+iv .
$$
The two available squared widths for $\Im w$ in (2) are
$$
    A^2\cos^2u-B^2\sin^2u-(\Im z_3)^2,
    \qquad A^2\sin^2u-B^2\cos^2u-(\Im z_3)^2 .                     \tag{3}
$$
For example the terms involving $v$ cancel in $(\Re z_1)^2-(\Im z_2)^2$ by $\cosh^2v-\sinh^2v=1$. The larger is at least $(r^2-|z_3|^2)/2$ for **every complex angle**. For $|\theta|\le a$ it exceeds $T_2^2$ by a fixed margin upon choosing $\delta,a>0$ small enough. Fix a positive $t_0<T_2$ strictly below the uniform square root of the first lower bound.

Let $c_n(\theta)$ be the coefficient of $w^n$ in the germ. For any fixed finite angular radius $D$ they are holomorphic up to and around $|\theta|\le D$ provided the exterior letters are placed for this range. Cauchy gives bounds $C_a T_2^{-n}$ on $|\theta|\le a$ and $C_D t_0^{-n}$ on $|\theta|\le D$. The constants can depend on the exterior words and $D$, uniformly over the compact midpoint and $r$ ranges and $|z_3|\le\delta$. For $a<d<D$ the maximum principle applied to $\log|c_n|$ minus the affine interpolation in $\log|\theta|$ gives on $|\theta|\le d$
$$
           |c_n|\le C_a^{1-\lambda} C_D^{\lambda}
                   (T_2^{1-\lambda}t_0^\lambda)^{-n},
       \qquad \lambda=\frac{\log(d/a)}{\log(D/a)}.                 \tag{4}
$$
At fixed $d$ take $D$ finite and large enough that the base in parentheses exceeds $T_1$. The exterior words may now be chosen. No uniform bound on those words as $D\to\infty$ is asserted. The Taylor series gives a continuation to $|w|<T_1$ at every such angle.

For a prescribed $M>r_++1$ choose $d$ beforehand large enough to include **both** roots of $z_1^2=r^2-z_2^2-z_3^2$ at $|z_2|\le 2M$, $|z_3|\le\delta$. Indeed $e^{i\theta}=(z_1+i z_2)/\rho$ and its reciprocal $(z_1-i z_2)/\rho$ have bounded modulus, and one can use $|\Re\theta|\le\pi$. Different representatives give identical coefficients by the initial spatial formulas. The complex angle parametrizes the quadric locally also at $z_1=0$, since $\rho\ne0$. Apply the same argument with coordinates two and three exchanged, using one common choice of all bounds.

## 3. Filling the two overlapping cylinders

For this fixed $r$, let $F(z,w)$ be the continued function. On the two-root cover just described take
$$
 A_* =\tfrac12(F(z_1,z_2,z_3,w)+F(-z_1,z_2,z_3,w)),\qquad
 B_* =\frac{F(z_1,z_2,z_3,w)-F(-z_1,z_2,z_3,w)}{2z_1}.
$$
These descend to single-valued holomorphic functions of $z_2,z_3,w$. At a branch point, $z_1$ and the smaller of the two other coordinates are local variables. Even powers of $z_1$ are powers of $r^2-z_2^2-z_3^2$, and the odd numerator in $B_*$ has a factor $z_1$. The two constructions agree on overlaps by equality of the original germs and uniqueness in $w$.

We have these functions for $|w|<T_1$ on the cross
$$
   (|z_2|<2M,\ |z_3|<\delta)\quad\text{or}\quad
   (|z_2|<\delta,\ |z_3|<2M).
$$
For each, the coefficient of $z_2^j z_3^k$ is bounded on compact $w$ disks by
$$
 C\min\{M^{-j}(\delta/2)^{-k},(\delta/2)^{-j}M^{-k}\}
               \le C(M\delta/2)^{-(j+k)/2} .                       \tag{5}
$$
This is Cauchy's formula on the two polydisks, followed by the geometric mean. Choose $M$ from the outset with $\sqrt{M\delta/2}>r_++1$. The resulting power series agree with the old functions near zero and converge on a bidisk containing every real point needed here. This elementary instance of Hartogs extension is why the small coordinate in §2 need not stay small. The choices are made in order $T_1,T_2$, $\delta,a,t_0$, $M$, $d$, $D$, exterior placements.

On the real sphere recover $A_*+z_1 B_*$. At $w=0$ all its time Taylor coefficients agree with the original spatial germs near the pole $(r,0,0)$, and hence on the connected sphere by real analyticity. This also covers the opposite ordering at negative $z_1$. Uniformity on the real compact parameters follows from the compact Cauchy contours for (4)–(5). For (5) one may increase $M$ so the contours avoid $z_1=0$, and use local angle representatives on a finite cover. Thus the extension is continuous jointly there on every smaller closed time disk.

## 4. Boundary values and scope

Fix real $z$ in the two boxes. At small real $w>0$ and zero common time midpoint, the germ is the ordinary time-ordered formula. Continue the common midpoint to its imaginary value here in the original spatial germ for small $w$, which §3 matches at that midpoint. The time formula keeps its real gaps, and the spatial formula retains its exterior margins. The two holomorphic functions of $w$ therefore agree in the connected portion $|w|<T_1$, $0<\Re w<h$ with $h$ smaller than the exterior heat buffer. For $\Re w<0$ use the opposite order. At $w=\pm2\varepsilon-i(t'-t)$ both expressions now have the same limit, uniformly on the two boxes. Integrate the two time-ordered formulas, pass $\varepsilon\downarrow0$ in the common graph domain by [AX216 (6)–(7)](axis216.md), and use graph density of the exterior families. This proves (1).

The argument concerns a scalar space generated by ordered products. Adding an unseen zero-energy summand does not change any of its moments. A free massless scalar obeys the cone and spacelike commutation, as does a free massive scalar. Thus even the enlarged region does not settle the edge or vacuum on a larger theory. With only the individual coordinate cones in (2) the sum of absolute imaginary shifts can exhaust the margin at large imaginary angles. With only one ordering the Schrödinger control of AX216 violates even the smaller region. The remaining Wilson tasks include the normalized power bound, the physical loss at zero and arbitrarily small momentum, and identification of a total covariant interacting theory. [Finite diagnostics](locality216.py) exercise the angular identity, the need for analytic continuation and the two Cauchy estimates. Independent and formal verification remain open.
