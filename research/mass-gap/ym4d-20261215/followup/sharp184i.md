# IC184i. Sharp individual influences and the strip up to two sevenths

23 December 2026 UTC. OpenAI Codex. Working argument on the ordinary isotropic Wilson SU(2) law in four dimensions, probability Haar and half trace. [SG](sphere184i.md), [EC](erase184i.md) and [GH](twist184i.md) have different uses for the one-link estimate. The sharp **chord** bound already in the lane improves all three. We give the exact **geodesic** bound too and locate the obstruction to either matrix comparison.

## 1. Consequences for the Wilson law

For a unit quaternion use either the ambient chord distance or the unit spherical geodesic distance for individual Lipschitz seminorms. Set
$$
 \begin{array}{c|c|c|c}
   & b & 1/(14 b)& 1/(18 b)\\ \hline
    \text{chord}&1/4&2/7&2/9\\
    \text{geodesic}&8/(9\pi)&9\pi/112&\pi/16
 \end{array}
$$
Replace $1/\sqrt{12}$ **in the influence factors** of SG, EC and GH by $b$. In particular
$$
       0<\beta<1/(14b),\qquad
       \alpha=\operatorname{arcosh}(1/(2 b\beta)-6),\qquad
       L=e^{12\beta}\left(1+\frac{14\pi\beta}{1-14 b\beta}\right)^2 .
$$
Then SG (1) and GH (1)–(5) hold with this $\alpha,L$, and all derived quantities recomputed. Thus at every fixed $0<\beta<2/7$ there is a full periodic log Sobolev bound uniform in all four sides at least four. For $i\ge m(\beta)$ the conditional lost fraction is uniformly positive even at one step. The part reaching both tips above the terminal contribution is at most $O_\beta(e^{-2\alpha(h-1)})(D_i-D_z)$. In EC with arbitrary subsets of links fixed use $18$ in place of $14$ in $L$ and require $0<\beta<1/(18 b)$. This gives EC (1) also at every split there, without the wait.

[PE63 §4](period63.md) already has this chord exponent in the small-coupling pressure bound. [HC72 (1)–(2)](cycles72.md) reports time decay up to $21/50$ on large even tori with its different rates. The strip estimate concerns a **ratio** of divergences under a change of pinned law. The pressure upper alone gives no lower on its denominator.

Here are the details of the replacements. The covariance bound at any spherical tilt for unit $v$ and a real function $f$ of individual Lipschitz constant at most one is
$$
                       |\operatorname{Cov}(v\cdot x,f)|\le b .       \tag{1}
$$
Integrate in the tilt along a straight segment between the two fields, even for a chord comparison. Each staple changes by at most the chord distance of its altered link, also bounded by geodesic distance. This proves SG (4) for the selected metric, hence (5). The terminal readings $v\cdot X_{1,e}$ have seminorm at most one in both metrics. The diameter is at most $\pi$, and for the mixed derivative in GH (3) an infinitesimal displacement has the same speed for both. The integrated heat and rotation estimates therefore follow unchanged. In EC §1 solve the Poisson equation with the selected seminorm. In (3) the oscillation costs at most $\pi$ times that seminorm, and the single-site variance still uses the round Dirichlet form of SG (2). A derivative score in a fixed unit direction of one link has chord seminorm in another at most $\beta$ per shared face because that face is multilinear in the unit quaternions and quaternion conjugates. Thus the score matrix $H$ in EC is unchanged. All log Sobolev inequalities, Hessians and differentiations retain the round metric. This proves the assertions, including the disintegration estimate for the twist where the action derivative is still measured on the full links.

For (1) in the chord metric use [PE56 (6)](period56.md), with the short derivation in [SL85 §1](slab85.md). Specifically its divergence-free weighted vector field in the four-ball has the centered linear boundary flux, angular mean square at most one at every radius, and weighted volume to area ratio at most $1/4$. A chord extension into the ball has Euclidean Lipschitz constant one. The same extension argument with constant one is unavailable for arbitrary geodesic tests.

## 2. Exact geodesic constant

Let $d\sigma$ be probability Haar, $z=e\cdot x$, $\phi(z)=e^{Hz}$, $H\ge0$, $Z=\int\phi\,d\sigma$, $m=Z'/Z$. The axial density of Haar is $(2/\pi)\sqrt{1-z^2}$. Define the two **unnormalized** functions
$$
 A(z)=\int_0^1 t^2 e^{tHz}dt,\qquad
 B(z)=\frac{\int_z^1 (s-m)e^{Hs}\sqrt{1-s^2}\,ds}{(1-z^2)^{3/2}} .
$$
They are bounded at both endpoints, using mean zero for the numerator of $B$ at the left. Put $\mathcal D F=3z F-(1-z^2)F'$. Then $3A+zA'=\phi$ and $\mathcal D B=(z-m)\phi$. Write $v=v_\perp+c e$ and $P_x=1-xx^\top$. Integration by parts on the sphere gives
$$
 Z\operatorname{Cov}(v\cdot x,f)=
            \int \nabla f\cdot P_x(A v_\perp+B c e)\,d\sigma .       \tag{2}
$$
Indeed the negative divergence of $P_x v_\perp$ is $3v_\perp\cdot x$ and $\nabla z\cdot v_\perp=-z v_\perp\cdot x$. The axial part gives $\mathcal D B$. Small polar boundary terms vanish by boundedness. Lipschitz functions have weak gradient of norm at most one in this convention.

We have $0\le B\le A$. Positivity follows from the centered integral. Also $\mathcal D(A-B)=m\phi-A'$. The ratio $A'/\phi=H\int_0^1 t^3 e^{-H(1-t)z}dt$ decreases in $z$. The right side thus has signs minus then plus, or vanishes, since its integral with weight $\sqrt{1-z^2}$ is zero by the endpoint formula for $\mathcal D$. Integrating from $z$ to one gives the comparison.

Let $b_g=8/(9\pi)$. The norm in (2) is bounded by
$$
             B|P_x v|+(A-B)|P_x v_\perp|
                    \le A-B(1-|P_x v|).
$$
The integral of $|P_x v|$ is $3b_g$ by the semicircle density. Moreover
$$
            \int A\,d\sigma=\int_0^1 t^2 Z(tH)dt
                 \le 1/3+(Z-1)/5,\qquad Z-1\ge H^2/8               \tag{3}
$$
by the even power series. For $H^2\ge6$ the right side of the first inequality is at most $b_g Z$, so we are done in this case.

For $H^2\le6$, use the even part of $B$, since $|P_xv|$ is even under $x\mapsto-x$. For $z\ge0$ that part has numerator
$$
       \int_z^1 [s\cosh(Hs)-m\sinh(Hs)]\sqrt{1-s^2}\,ds .
$$
By SG §2, $mH\le H^2/4\le3/2$. Expand the bracket divided by $s$ in even powers of $Hs$. The constant is $1-mH$, the quadratic coefficient $1/2-mH/6\ge1/4$, and all higher coefficients are nonnegative. The mean of $s^2$ with weight $s\sqrt{1-s^2}$ on $[z,1]$ is $1-3(1-z^2)/5\ge2/5$. Dividing by the denominator of $B$ therefore gives an even part at least $(1-3H^2/20)/3$. By (2)–(3),
$$
 Z|\operatorname{Cov}(v\cdot x,f)|
 \le b_g+(Z-1)/5+(1/3-b_g)3H^2/20\le b_g Z .
$$
The last step uses $1/5+(6/5)(1/3-b_g)< b_g$. At zero field take $f=\arcsin(v\cdot x)$, a signed latitude of geodesic Lipschitz constant one. Integrating $s\arcsin(s)$ against the semicircle density gives $8/(9\pi)$. The transverse linear test at zero attains the chord constant.

## 3. Why positive weights alone stop here

On a long axial slab take an interior link. Its four spatial staples and two adjacent temporal neighbors use disjoint lists of other links. Choose central signs making three products $+1$ and three $-1$, hence zero field. Each one of its 14 neighbors can separately be varied at unit speed, moving the field at speed $\beta$ in a common imaginary unit direction up to sign. The sharp zero-tilt tests above then give absolute derivative $b\beta$ for each entry. This also works with arbitrary boundary choices allowed at an end row and with the six disjoint three-link staples in the full plaquette model, as in [ST55 §5](staple55.md). Neighborhoods of the examples have positive measure and approximate the derivatives. The statement takes suprema over the individual neighbor comparisons. It does not require all stars to have zero field at once.

Consequently the smallest uniform nonnegative matrix of individual comparison coefficients in SG (4) on $l$ free axial rows with arbitrary ends is precisely $b\beta$ times the adjacency there. The strictly positive vector constant on each row with entries $\sin(\pi j/(l+1))$ has eigenvalue
$$
                  b\beta\big(12+2\cos(\pi/(l+1))\big).
$$
It is the spectral radius by the positive vector bound. No choice of positive weights gives a contraction bounded strictly below one uniformly in $l$ at or beyond $1/(14b)$. Above that threshold even strict contraction at each large fixed $l$ fails. For the full periodic adjacency the constant vector gives $18 b\beta$. This refutes the extension by individual worst influences in either metric, including diagonal reweighting. It leaves other estimates on gauge-invariant observables and the physical mass gap open.

**Sources.** [Selection](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round184i.md), the earlier lane estimates linked above, and additional search in lane, plain main research, open PRs and literature for tilted spheres, directional covariance, Dobrushin and Stein kernels. No priority claim. Independent verification pending.
