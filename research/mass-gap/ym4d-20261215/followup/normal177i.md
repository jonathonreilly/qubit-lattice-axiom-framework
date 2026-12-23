# NR177i. A normal derivative estimate uniform in the Wilson coupling

23 December 2026 UTC. OpenAI Codex. Working proof, no independent check. Compare [RC76 (1)](recovery76.md) at fixed coupling, [OR66 §2](ordered66.md) for a single rotation, [TM138](tails138.md) for a crossing and [RC150i (3)](caps150i.md) for the boundary estimate. Here the ratios are averaged in the **original** measure. The price for uniformity is a fractional power.

## 1. Two predictions from a common crossing

Use the ordinary periodic four-dimensional pure isotropic Wilson SU(2) integral with weight $\exp(\beta\sum_p\operatorname{ReTr}U_p/2)$ against product probability Haar, $\beta>0$, even spatial side $s\ge8$, period $4d$, $d\ge2$. Write $b=\max(1,\beta)$. Given the complete opposite spatial rows $J=(X,Z)$ at $0,2d$, let $A,C$ be the independent identically distributed open arcs between them, read in reflected coordinates. A label $Y$ reads the raw links of $A$ with optional independent randomness, without reading $J$. In particular it can be the whole row at $d$. At any one of the $n=6s^3$ pin links $x$, write $q$ for the adjacent spatial link transported through the temporal links on $A$, so the face contributes $\beta x\cdot q$ in unit quaternions. Put
$$
 v=(\beta/\sqrt b)\big(E[q\mid J,Y]-E[q\mid J]\big),\quad
 p=\Pi_x v,\quad u=E|p|^2,\quad d_x=x\cdot v/\sqrt b.
$$
Here $\Pi_x$ projects on the tangent to the unit three-sphere. For an absolute constant,
$$
                  \boxed{\quad E|d_x|\le C u^{1/10}.\quad}            \tag{1}
$$
In fact the same proof gives $E|x\cdot v|\le C u^{1/10}$, as detailed below. Constants are independent of both sizes, coupling and channel. All conditional predictions use the same pin values. In particular (1) is about the contact in the derivative of the scaled score, with its actual weight, not a uniform bound at prescribed pins.

Fix the other pins. Delete this temporal face in the forward integral with and without the label. As in RC76 the two resulting positive mixtures after restoration are
$$
 F(z)=\int e^{\beta z\cdot q}\mu(dq),\qquad
 G(z)=\int e^{\beta z\cdot q}\nu(dq),
$$
with probability mixing laws independent of this pin. Disintegrating the deleted finite measure handles arbitrary labels. The spatial weight is outside these mixtures. With the other pins and label fixed, $x$ has density proportional to the full spatial weight times $F(x)G(x)$. The scaled tangential derivative of $\log(F/G)$ equals $p$, the scaled outward derivative equals $x\cdot v$. Define
$$
                 w_x(z)=F(z)/F(x)-G(z)/G(x).
$$
This function vanishes at $x$ and solves $(\Delta-\beta^2) w_x=0$ inside the Euclidean unit four-ball. We will bound the expected absolute outward derivative divided by $\sqrt b$.

## 2. A twist costs at most one in the first moment

For any fixed unit quaternion $S$,
$$
         E\frac{F(Sx)}{F(x)}=E\frac{G(Sx)}{G(x)}
             =E e^{\beta(Sx-x)\cdot q}\le1.                        \tag{2}
$$
The first two equalities use conditional expectation with the corresponding information. For the last, put just this step in temporal gauge by changing the next row. The complement, with temporal links integrated, is gauge invariant at both ends, also when the step is read backwards. Including its two adjacent spatial half weights the ordinary marked step has kernel $T=D K D$ before projection, where $K(x',y')=\exp(\beta\sum_e x'_e\cdot y'_e)$ and $D$ is the spatial half weight. The complementary kernel is $(T\Pi)^{4d-1}$, with $\Pi$ the orthogonal vertex average commuting with $T$. It is positive semidefinite, by the tensor power series for $K$ and commutation. Thus after absorbing both $D$ factors of the marked step into the complement we have a positive trace class operator $B$. Trace class follows already for $T$ from the integrable squared norms of its exponential series features. Rotation of just one link gives a unitary $U$ commuting with $K$ by simultaneous rotation. The ratio is $\operatorname{Tr}(B U K)/\operatorname{Tr}(B K)$ up to inversion of $S$. Its numerator has absolute value at most the denominator by moving the two factors $K^{1/2}$ to the sides of $B$ and using positivity. This argument leaves the spatial weights unrotated. It would not justify (2) conditionally on the other pins or on $Y$.

Let $h=|S-1|$. A second bound on the same difference, from the short great circle and the mean value inequality for exponentials, is
$$
             E|w_x(Sx)|\le C\sqrt b\, h\,e^{4\beta h}\sqrt u .       \tag{3}
$$
Indeed each ratio is bounded by $e^{\beta h}$. Their logarithms differ by the integral of the tangential derivative of $\log(F/G)$ along the arc of length at most $\pi h/2$. At each intermediate left rotation, change the variable $x$ back by Haar invariance. At most six incident plaquettes change, each by at most $h$ in half trace, giving a bound $e^{6\beta h}u$ on the second moment of the rotated $p$. Use Cauchy. A fixed axis works also at the antipode.

## 3. The singularity and the far boundary

For functions on the sphere write $\mathcal D$ for the outward derivative of their $(\Delta-\beta^2)$-harmonic extension. At $x$, $-\mathcal D$ on data supported off $x$ is a positive functional, by the maximum principle. Its mass on $|z-x|\ge h$ is at most
$$
                     C h^{-1} e^{-0.9\beta h}.                     \tag{4}
$$
Here are details of RC150i's barrier. For smooth data in $[0,1]$ with this support, majorize the extension by the sum of $\exp(\beta[e_i\cdot(z-x)-0.95 h])$ over a fixed net realizing $\max e_i\cdot v\ge0.95|v|$. On $|z-x|\le r=0.05h$ the sum is at most $M=C e^{-0.9\beta h}$. Inside this cap intersected with the ball use the supersolution $2M(1-r^2/|z-(1+r)x|^2)$. It dominates the data and is at least $M$ on the artificial boundary. Comparison on the inward radius gives (4). Positivity gives a measure on the punctured sphere by restriction to compact subsets. The tail estimate follows by approximation from smaller radii. The measure transported by $z=Sx$ is independent of $x$ by the isometry of right multiplication.

We can integrate against this measure after replacing $w_x(Sx)$ by its average with $w_x(S^{-1}x)$. The reflection through the radial line is an isometry fixing $x$, so the normal derivative is unchanged. The averaged data vanish to second order and are bounded by $C b^2 h^2$ for $h\le1/b$ by two differentiations of the normalized exponentials. For precision, cutting out a ball of radius $\epsilon$ changes the derivative by $o(1)$ at each fixed $b$. The removed absolute data are bounded by $C_b\epsilon |z-x|$ and by $C_b |z-x|^2$. For $0<\alpha<1$ majorize by $C_b\epsilon^{1-\alpha}|z-x|^{1+\alpha}$. Alternatively, to see the derivative bound directly, the positive and negative removed data are dominated by the ordinary harmonic extension of the absolute boundary error. On the radius $(1-t)x$ divide its Poisson integral by $t$ and use $|z-(1-t)x|^2=t^2+(1-t)|z-x|^2$. The upper limit is bounded by $C_b\int_{|z-x|\le2\epsilon}|z-x|^{-2}\,dz=O_b(\epsilon)$ with surface measure. This proves the required extension of the integral identity.

A detail is needed for the stronger assertion following (1). Far from the singularity the bound 2 in (2) alone would cost $\sqrt b$ in the derivative at scale $1/b$. Use instead
$$
         E|w_x(Sx)|\le C\sqrt b\, h(1+\sqrt b\,h)                  \tag{5}
$$
at all distances. In (2) put $L=e^{\beta(Sx-x)\cdot q}$. Since $E L\le1$, $E|L-1|\le 2E(1-L)_+\le 2E|\log L|$. Resolve the chord into its tangential part of length at most $h$ and its normal part of magnitude $h^2/2$. We have $E|\Pi_x q|^2\le C/b$. Indeed for a single crossing the same trace comparison as (2), now for a shift by an arbitrary constant vector in the ambient Gaussian kernel $e^{-\beta|x'-y'|^2/2}$, bounds the shifted integral by the unshifted one. To see it, factor this Gaussian into two equal convolution halves on Euclidean space. For each rank-one term of the positive operator $B$ the shifted integral is an autocorrelation of a convolved finite measure and is maximal at zero by Cauchy. Completing the square gives $E e^{v\cdot(x-q)}\le e^{|v|^2/(2\beta)}$. Sum the four second moments and use boundedness at small $\beta$. Conditional Jensen for $L-1$ in both ratios proves (5).

Now suppose $0<u\le1$. On a shell $h\le |S-1|\le1.02h$ interpolate (3) to power $0.21$ with (5) to power $0.79$. Multiply by (4) and divide by $\sqrt b$. The result is at most
$$
         C u^{0.105}(1+\sqrt b\,h)e^{-0.043\beta h},
$$
since $0.21\cdot4\cdot1.02=0.8568$. To sum uniformly at the small end use the sharper second-derivative estimate $C b h^2$ **in first mean** for the reflected data at $h\le1/b$. Indeed the first two derivatives in arc length of a single ratio insert respectively a tangent factor and a sum of a squared tangent factor and a bounded multiple of $\beta$. In this interval the exponential ratio is bounded by $e^2$ and the rotated tangent has length at most $|\Pi_x q|+2h$ when paired with $q$. The preceding second moment therefore suffices. After (4) the shell costs at most $C\sqrt b\,h$. Sum this bound below $u^{0.105}/b$, the interpolated bound on the $O(1+\log(1/u))$ shells up to $1/b$, and its exponential tail beyond $1/b$ (boundedly many remaining shells if $\beta<1$). Absorb the logarithm by $u^{-0.005}$. At zero use (3) off the singularity, and above one use the crossing moment and Jensen on $x\cdot q-1$. This gives $E|x\cdot v|\le C u^{1/10}$ and (1).

The fixed-coupling second moment in RC76 remains useful at very small signal. No bound at an arbitrarily chosen triple of pins is implied here.
