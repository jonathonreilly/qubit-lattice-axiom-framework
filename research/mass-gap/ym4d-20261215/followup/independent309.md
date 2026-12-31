# IG309. Independent Wilson crossings pay a volume cost even after optimal gauge alignment

31 December 2026 UTC. Working obstruction for the coupling test of [GP309](gaussian309.md), using the true single-link law on the finite torus. [Exact controls](independent309.py). Same family only, no empirical premise or formal replay.

## 1. Claim and scope

Use ordinary isotropic Wilson SU(2) with probability Haar and face cost $\beta c_f$, $c_f=1-\operatorname{Tr}U_f/2$, spatial side $s\ge4$ and even period $t\ge4$. At one crossing retain the latent quaternion signals $h_e=x_e+u_e$ on all lower spatial edges, where $u_e$ is the upper link transported back by the two time links. Take an **independent** Wilson field with signals $h'_e$ at the same crossing. Write
$$
 W=\min_{g\in\mathrm{SU}(2)^{s^3}}\sum_{e:a\to b}
          |h_e-g_a h'_e g_b^{-1}|^2 .
$$
The sum uses one positive orientation per edge. The minimum exists by compactness and is a continuous function of the two gauge orbits. For absolute constants $c>0,\ \beta_0<\infty$,
$$
                         E e^{-\beta W/8}\le e^{-c s^3}
                       \qquad(\beta\ge\beta_0).                     \tag{1}
$$
In particular independent opposite records followed by independent conditional latent draws have this cost after averaging the records. Any subsequent gauge choices, including common fresh Haar gauges restoring each marginal, preserve $W$.

The same exponential obstruction holds for any joint law of the two orbits whose density relative to their independent law has $L^p$ norm $\exp(o(s^3))$ for some fixed $p>1$ along growing sides. Indeed Hölder and $0\le e^{-\beta W/8}\le1$ give the upper $\exp(o(s^3)-c(1-1/p)s^3)$. This concerns the sufficient estimate based on an average of Gaussian affinities for coupled latent signals. It gives **no lower bound on Wilson log heat**. Averaging the observations first can give a much larger affinity.

## 2. A uniform small-ball bound even given opposite observations

In fact we can condition on the two opposite observations $X=x_0,X'=x'_0$ of GP309. Take the two fields conditionally independent for this estimate, with their respective Wilson posteriors. Put $n=\lfloor s/3\rfloor^3\ge s^3/125$. Uniformly for $\beta\ge1,\lambda>0$ and almost all such observations,
$$
       E_{\rm ind}[\exp(-\lambda\beta W)\mid x_0,x'_0]
       \le \min\left\{\rho_\lambda,\ C/\sqrt\lambda\right\}^n,
        \qquad \rho_\lambda<1 .                                     \tag{2}
$$
The constants are independent of the period and of the signals. In particular no typicality assumption on the second field is needed.

Select the lower spatial $12$-plaquettes with bases in $\{3k:0\le k<\lfloor s/3\rfloor\}^3$. These squares are vertex-disjoint and edges of distinct ones share no face. Condition on the whole second field. On each square choose an edge minimizing the second radius $|h'_e|$, breaking ties in a fixed order. Condition also on every first-field link except the lower spatial links $x$ at these chosen edges. The opposite observation involves none of them, since $t\ge4$. They remain conditionally independent with densities proportional to $e^{L a\cdot x}$ on the unit three-sphere, $0\le L\le6\beta$ and $a$ a unit vector, by the six incident faces.

We record the needed shell estimate. For $B=\sqrt\beta$ and $0<\delta\le1/4$, a geodesic shell of width $C_1\delta/B$ about any point of the three-sphere has probability at most $C_2\delta$ under any such density. The same holds in the region $|\operatorname{Im}x|\le1/2$ for the inverse image, under $x\mapsto\operatorname{Im}x$, of a Euclidean shell of that width about any center in three-space. Both statements allow a fixed rotation of $x$.

Indeed the normalized density is at most
$C(1+L)^{3/2}\exp(-cL\,d(x,a)^2)$
by integrating on a cap of radius $(1+L)^{-1/2}$ for the lower normalizer and using $1-\cos d\ge 2d^2/\pi^2$. The Haar mass of either shell inside a ball of radius $R$ is $O(R^2\delta/B)$. Each fixed-radius sphere in geodesic polar coordinates is an ordinary round two-sphere in an affine three-plane. Its portion in the ball lies within Euclidean distance $2R$ of any one intersection point, of area at most $4\pi R^2$ by the chord cap formula. Integrate in the radial coordinate. In the imaginary projection use its two sheets with bounded density on the indicated region, and that the image of the ball has diameter at most $2R$. For $L\le1$ take the whole sphere. For $L>1$ use the central ball of radius $L^{-1/2}$ and successive doubled radii. The sum is at most $C\sqrt L\,\delta/B$ by the Gaussian tail. This proves the shell estimate.

Let $W_f$ be the four-edge minimum on one selected square with free gauges on its own vertices. Under the conditioning above we claim
$$
                 \Pr(B\sqrt{W_f}\le\delta)\le C\delta.                \tag{3}
$$
If the minimum second radius is at most one, this event forces $|x+u|$ to differ from that radius by at most $\delta/B$. Here $u$ is fixed. Use $|x+u|=2\sin(d(x,-u)/2)$, whose inverse slope is bounded up to chord $5/4$. This is the first shell estimate.

Otherwise construct the oriented product around the square starting with the chosen edge in positive orientation and using quaternion conjugation on reversal. Write the first product as $(x+u)A$ with fixed $A$ and the second as $Q'$. Gauge transformations conjugate the product at the base, preserving its real part and imaginary length. On the event all first radii are at least $3/4$, so $|A|\ge(3/4)^3>1/8$. When this fails the event is empty. All radii are at most two. Telescoping the products after optimal alignment gives distance at most $16\delta/B$ by Cauchy on the four differences. Put $x_*=xA/|A|$ and $u_*=uA/|A|$. Thus both $\operatorname{Re}x_*$ and $|\operatorname{Im}x_*+\operatorname{Im}u_*|$ must lie in prescribed intervals of width at most $256\delta/B$. For $|\operatorname{Im}x_*|\ge1/2$ the first condition restricts distance from 1 to a shell since the derivative of cosine has magnitude at least $1/2$ there. On the other region the second condition gives the imaginary-coordinate shell. This proves (3). Enlarge $C$ for larger $\delta$.

For some fixed $\delta_0>0$ the probability in (3) is at most $1/2$. The conditional exponential moment of $-\lambda\beta W_f$ is bounded by $\rho_\lambda=(1+e^{-\lambda\delta_0^2})/2$. Integrating (3) against $2\lambda z e^{-\lambda z^2}\,dz$ at $\delta=z$ gives the alternative $C/\sqrt\lambda$. The square minima are independent under the conditioning, and $W\ge\sum W_f$. This proves (2), and (1) follows at $\lambda=1/8$.

## 3. The common information required even for a rare success

Fix the same independent law of the two opposite observations. Let $Q$ be their joint law with independently drawn conditional signal orbits. Let $P$ use any coupling with those same conditional marginals. For this section use $W$ on the orbits, which is no larger than the cost $S$ in [GP309 (8)](gaussian309.md). For **any** law $P_*$ on this space with $b=E_{P_*}\beta W$ finite, relative entropy in natural units satisfies
$$
 D(P_*\Vert Q)\ \ge\ \frac n2\log\frac{n}{1+b}-C n.                  \tag{4}
$$
Indeed tilt $Q$ by $\exp(-\lambda\beta W)$ and apply nonnegativity of relative entropy to obtain the lower $-\lambda b-\log E_Q e^{-\lambda\beta W}$. Use $\lambda=n/(1+b)$ in (2). Singular laws cost infinity. At $P_*=P$ this charges conditional mutual information.

The success criterion concerns an exponential average. Put
$$
 L=-\log E_P e^{-\beta W/8},\qquad
 dP_*=e^{L-\beta W/8}dP .
$$
Then $D(P_*\Vert P)=L-b/8\ge0$, hence $b\le8L$ in (4). It is the **tilted** law that must pay this lower bound. A rare successful coupling can have much less ordinary mutual information.

Suppose the conditional probability operator between the two orbits given each pair of opposite observations has rank at most $M$ in their conditional $L^2$ spaces. This includes any common label with at most $M$ values making the two orbits independent conditional on the observations and label. The weights may be unequal. The operator is a contraction by conditional Jensen. Its squared Hilbert–Schmidt norm is therefore at most $M$, so $P$ has density $f$ against $Q$ with $\int f^2 dQ\le M$. Indeed the finite-rank kernel is an $L^2$ density since its integrals against rectangles agree with the joint law. Integrate this bound over the observations, or use the bound on the associated linear functional on the joint $L^2(Q)$ space. The same conclusion holds for a bound $M$ on the **mean squared Hilbert–Schmidt norm**. By Jensen under $P_*$,
$$
 D(P_*\Vert Q)\le\log\int(dP_*/dQ)^2\,dQ\le2L+\log M.
$$
Consequently
$$
 \boxed{\displaystyle
   \log M\ \ge\ \frac n2\log\frac n{1+8L}-C n-2L .}                 \tag{5}
$$
If a coupling delivers the full GP309 lower certificate $(E e^{-\beta S/8})^2$ with negative log $o(s^3)$, even $\log M/s^3$ must diverge. For bounded cost the lower order is $s^3\log s$. For GA30.5 the allowed $L\le(s/m)^{\delta+o(1)}$, $\delta<1$, gives the same order. At a fixed number $r$ of independent repetitions the density second moments multiply and $L$ adds. Copying one orbit pair does not supply those independent repetitions. The cost concerns this specific common-signal coupling, not every possible contraction of a Wilson tensor.

## 4. A matching order for representing a hypothetical coupling

Conversely, suppose a **full signal** coupling exists with $L_S=-\log E e^{-\beta S/8}$, using the $S$ before taking a gauge minimum. For any $\epsilon>0$ there is a conditional common label with at most
$$
             (1+4\sqrt{\beta d}/\epsilon)^d,\qquad d=12s^3
$$
values, retaining both conditional signal laws exactly and with new cost at most $(\sqrt{L_S}+\epsilon/\sqrt8)^2$. In each of the $d$ real coordinates in $[-2,2]$, partition into equal intervals of width at most $\epsilon/\sqrt{\beta d}$ with the least such number. Use the resulting cell of the first signal as label. Given both initial observations and the label redraw that first signal from its conditional law independently of the second, keeping the second signal. This is a product conditional on the label and observations. Both marginals are unchanged by disintegration. In this coupling of the old and new experiments, $\sqrt{\beta S_{\rm new}}\le\sqrt{\beta S}+\epsilon$. Under the old successful tilt by $\exp(L_S-\beta S/8)$ we have $E_*\sqrt{\beta S}\le\sqrt{8L_S}$. Jensen on the remaining exponential gives the claimed cost.

Thus for fixed slack and bounded cost on logarithmic running with $s\ge m\to\infty$, $\log M=O(s^3\log s)$ would suffice **if such a coupling exists**. The same reasoning works with a strict margin in the OR263 comparison by choosing small enough fixed slack. This is a representation bound, not an efficient sampler or an existence argument. Given exact independent trials a read in $[0,1]$ of mean $p>0$ takes at most $\lceil 1/(\epsilon^2p\zeta)\rceil$ trials for relative error $\epsilon$ at failure probability $\zeta$ by variance. Sampling one shared label for all trials need not reduce the error of its conditional mean.

This finite-rank test continues the common-label comparison in [AT309 §5](turn309.md) and [the earlier tensor reading](reading-openai.md). It uses positivity and normalization to turn a rank upper into a square-density upper. It makes no arithmetic height or flat assumption.

## 5. Controls and decision

If the observed signals always have the Wilson crossing marginal but are independent of the initial records, the true information is zero. Independent latent draws still pay (1). Coupling the same latent draw to both predictions instead gives zero cost, with infinite rank for a nonatomic orbit. Thus (5) can hold at zero observed information. A finite version with a uniform label on $M$ points and identical outputs has squared density norm exactly $M$. At the other extreme a single hidden frozen sign can give a true collision cost $\log2$ and defeat the strict vacuum margin, even though that is subvolume. A massless gas fails the earlier heat test as in GP309 §5. These are controls on the inferences only.

**Decision.** Retire independent gauge alignment and any common-label budget below (5) for this certificate. Directly estimate the mixed observation law in GP309 (10), or construct a correlated coupling preserving the microscopic plaquette orbits at this information cost. No Wilson heat upper, nontrivial total interacting construction, vacuum simplicity or physical edge follows here. Searches on main and open PRs for Wilson crossing gauge orbit affinity, independent plaquette alignment and hidden Gaussian coupling found no corresponding estimate. No priority claim.
