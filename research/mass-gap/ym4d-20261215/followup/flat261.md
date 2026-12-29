# FL261. The separate flat pressures really lose a spatial volume

29 December 2026 UTC. Use [WG261](ym261wide.md) on the ordinary isotropic four-dimensional SU(2) Wilson law, probability Haar, real action $b(1-\operatorname{Tr}U_p/2)$ per face, $s,h$ even, $h\ge4$, $s\ge64\sqrt b$. Write $V=s^3$. Uniformly for $\lambda_0\le w/b\le1$ with any fixed $\lambda_0>0$, as $b\to\infty$, for **both** correct geometries $A=P,Q$,
$$
 \boxed{\quad B_s(w)-G_A(w)\ \ge\
 V\left[\tfrac34\log(1+w/(6b))-o(1)\right].\quad}                    \tag{1}
$$
In particular with [SG261](gauge261.md)'s inputs the true deficit in each comparison is of order $V$ at $w=b$. This lower is on the log **after** averaging the frozen orbit over the ordinary fields. A lower on the mean frozen deficit would not suffice. The common flat comparison therefore cannot give order-one accuracy by adding its separate absolute errors. The signed difference could still be small.

## 1. A shared spin with a smoothed direction

Keep the three incoming spatial rows $X_i$ of the correct geometry and the transported lower links $L_i$ of [CT260 §1](triangle260.md). They are separated at the three cuts by runs of lengths at least $h$. Select in all three $X_i$ the links parallel to spatial axis one with even sum of their two transverse spatial coordinates. No two selected links belong to one plaquette. Within a row parallel links in a common square have opposite transverse parities, and distinct incoming rows on one torus are separated by more than one step. No selected link occurs in an $L_i$.

Given all unselected links in the **ordinary** law, the selected ones are independent. Each has probability density proportional to $\exp(H u\cdot X)$ on the unit quaternion sphere for a unit $u$ and $0\le H\le H_*:=6b$, by its six incident faces. Use this conditional integration **inside** the positive orbit integral defining $\exp G_A$. At each selected edge all three components of the constrained spin bond in WG261 §1 are thus convolved separately in their left rotations. The site law is still the pushforward of three independent vertex gauges with the ordered product constraint. Rotation of one component alone need not preserve it.

Apply WG261's trace Hölder argument first across axes two and three. Their crossing kernels still have only orthogonal twists. Within-layer weights include all convolved bonds as ordinary positive functions. The upper on the log is the mean over transverse positions of logs on tori with that one axial line pattern replicated throughout both transverse axes and flat transverse bonds. Half these tori have no convolved bonds. Their logs are at most $B_s(w)$ by the last axial comparison.

For the other half all first-axis bonds on all three components are convolved, with possibly different $H$ and arbitrary centers. We claim the upper is the log with every one of these bonds replaced by
$$
 K_*(x,y)=\frac{\phi(|H_*1+w\,yx^{-1}|)}{\phi(H_*)},\qquad
 \phi(t)=\int_{SU(2)}\exp(t\operatorname{Re}u)\,du,                    \tag{2}
$$
for the corresponding components $x,y$. The center of this convolution is the identity. The angle used in (2) depends only on $x\cdot y$. All transverse bonds remain flat.

Indeed use the real or complex Hilbert feature of $\exp(w x\cdot y)$ obtained by weighting the orthonormal matrix elements of dimension $d$ by the square roots of the convolution eigenvalues. The nonnegative expansion converges with diagonal sum $e^w$ by the SU(2) character series. Left and right group actions are unitary within each $d$. Averaging the left rotation by the conditional law multiplies its unitary block by $\alpha_d(H)=I_d(H)/I_1(H)$, with continuous limit at zero. Here $I_d$ is the modified Bessel function. These scalars are nondecreasing in $H$ by [GH250 (2)](gauge250.md), since every successive ratio is the mean of a coordinate in an exponential tilt and has derivative equal to its variance. The remaining center and right rotation stay unitary. Thus the feature operator factors as $D^{1/2} C D^{1/2}$, with $D$ the scalar $\alpha_d(H_*)$ on block $d$ and $\|C\|\le1$. The same factorization holds on the layer tensor product. Absorb $D^{1/2}$ on each side in the layer synthesis maps of WG261. Trace Hölder with the intervening contractions gives the claimed upper, since the new untwisted Gram kernel is exactly (2). No change of variables uses a symmetry of the constrained spin that it lacks.

## 2. The pressure of the constrained flat spin

Set $\Psi_s(a)=B_s(a)-9Va$. For every fixed $0<c_0<1$, uniformly for $c_0\le\gamma\le1$,
$$
                  \Psi_s(\gamma w)-\Psi_s(w)=-3V\log\gamma+o(V).
                                                                         \tag{3}
$$
We give details since replacing the constrained spin by three independent quaternions would lose the strict gain in (1).

By setting the first vertex gauge to identity via common left multiplication at that site, each site has two independent Haar variables $(u,v)$ and the embedded spin coordinates are $u,v$ up to inversion and one relative product. The flat bond deficit $D(x,y)$ is half the sum of three squared chord differences. It is bounded above and below by fixed positive multiples of the sum of the two independent squared chord differences, by the triangle inequality. Constant right rotations of the three original gauges act transitively on the spin and preserve every flat bond. In these coordinates one may also multiply $u,v$ separately on the right by constants, rotating the relative product on its two sides.

Partition the periodic spatial cube into rectangular blocks of side lengths between $l=\lceil\log^2 w\rceil$ and $2l$ in each axis, possible since $s\gg l$. For the upper drop bonds between blocks in $\exp(-a\sum D)$, $a=w,\gamma w$. In an open block of $N$ sites fix a root spin to identity by transitivity. Its integral equals the pinned integral. In exponential coordinates $z$ at the remaining sites let $Q(z)$ be the quadratic part of the internal sum. It is comparable to the sum of squared edge differences of the six coordinates, with the root zero. Hence the least eigenvalue is at least $c l^{-4}$ by telescoping each site to the root along $O(l)$ edges then summing over $N=O(l^3)$ sites. The largest is bounded by degree.

The open integral is $(1+o(1))$ times
$$
             J^{N-1}\int_{\mathbb R^{6(N-1)}} e^{-aQ(z)}\,dz
                       = C_{\rm block}\,a^{-3(N-1)},                \tag{4}
$$
where $J$ is the Haar density of one pair at zero. Indeed outside a fixed multiple of the coordinate window $\max_x |z_x|\le w^{-2/5}$, including outside the charts, a root path forces $\sum D\ge c w^{-4/5}/l$ by Cauchy. The resulting integral is negligible compared to (4), which is at least $\exp(-C N\log w)$. Inside this window the Taylor error in the exponent is $O(w N w^{-6/5})=o(1)$ and the Haar log error is $O(N w^{-4/5})$. Gaussian tails outside the window are negligible by the least eigenvalue bound. All errors here are uniform per block.

For the lower restrict each root to distance $w^{-1/2}$ from identity in its two coordinates, at cost $O(\log w)$ per block in the log. In the translated coordinates use the same windows. The crossing action is bounded by a constant per crossing plus $Ca$ times the sum of squared boundary coordinates, by bounded degree and the chord triangle inequality. Add this quadratic to $aQ$. This has rank cost $O(l^2)$, so by the lower bound on $Q$ the Gaussian log integral changes by at most $C l^2\log(2l)$ via the determinant ratio. The tail estimate still applies. Total log cost is $O(V(\log w/l^3+\log(2l)/l))=o(V)$. Thus the **same** constants in (4) serve both temperatures at this precision. Subtracting proves (3).

## 3. Pay the smoothing loss

Write $\alpha=H_* /(H_*+w)$ and $c=x\cdot y$. For $t\ge1$,
$\log\phi(t)=t-\frac32\log t+C+O(1/t)$ by the Haar density proportional to $\sqrt{1-u^2}$ on $[-1,1]$, setting $z=t(1-u)$. The remaining integral against $e^{-z}\sqrt z$ has relative error $O(1/t)$ by bounding $1-\sqrt{1-z/(2t)}\le z/(2t)$ up to $2t$ and the exponential tail beyond. Put $M=H_*+w$ and $R=\sqrt{M^2-2H_*w(1-c)}$. Then $R\ge5b$ and $M-R\ge\alpha w(1-c)$. Since $\log(M/R)\le(M-R)/(5b)$, (2) gives
$$
           \log K_*(x,y)\le w+\tfrac32\log\alpha
               -\gamma w(1-c)+O(1/b),\qquad
           \gamma=\alpha(1-3/(10b)).
$$
For the two transverse directions simply decrease the coefficient on each nonnegative deficit from $w$ to $\gamma w$. There are $3V$ smoothed component bonds. Hence the upper on the log for a fully smoothed line pattern is
$$
 9Vw+\tfrac92 V\log\alpha+\Psi_s(\gamma w)+O(V/b)
       =B_s(w)+\tfrac32 V\log\alpha+o(V) .
$$
Average this with the unmodified upper using the one-half fraction from §1. The estimate holds for every exterior after the selected links have been integrated. Exponentiate before averaging that exterior, which therefore costs no further error. This proves (1).

**Decision.** Retire separate flat upper and lower estimates as a way to obtain a small absolute comparison all the way to $w=b$. A concrete next test is to keep the same smoothed layer in the two wirings **before** spatial Hölder, retaining both neighboring layer weights and the conditional centers. Bound the difference of the two log deficits there by a constant through the [FI261](fisher261.md) sweep, with the precise target $G_P(b)-G_Q(b)>\log(8/9)+2\eta$ at its endpoints. Suppression of one orbit does not imply either suppression or enhancement of their ratio. At $w=b$ the joint integrands including the ordinary base weights agree, so a comparison that loses either base normalizer cannot work. A rare bit or static sector still has the behavior in [SW259 §4](sweep259.md). For $r$ independent copies all log errors and the lower in (1) multiply by $r$, including at square-root depth. No statement about the number of independent samples is used in (1).

**Inputs and review.** Read [WG261 §1](ym261wide.md), [GH250 §1](gauge250.md) and [EQ227 §2](equilibrium227.md) for the three-component feature, SU(2) angular multiplier and small-block comparison respectively. The pressure calculation here concerns the auxiliary ordered spin only. [Finite controls](flat261.py) exercise its constraint, smoothing normalization, power count and pressure subtraction. Same-family working argument with no formal or independent verification. No physical gap, interacting identification or vacuum conclusion.
