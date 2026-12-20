# SP108. Changing the pair on three Wilson lines

20 December 2026 UTC. Exploratory proof, same family, separate contexts. Use the normalized model and order of limits of [RH108 §1](hole108.md). No framework or empirical premise. The information left over in [PR107 §7](period107x.md) is the object of the test. No prior result on a number-theory problem is a premise.

## 1. Two different answers depending on the third link

At each of $m$ prescribed distinct longitudinal coordinates select three parallel links on consecutive transverse lines. Transport them to the first line using the two steps along the transverse rails at each end, obtaining unit quaternions $a,b,c$. There are no posterior flags. Retain the remaining row links $S$ and let $Z$ add the two adjacent rows and the intervening temporal rails. Given $Z$, sections are independent, since a plaquette contains selected longitudinal links at only one longitudinal coordinate. The exact one-section density against probability Haar is proportional to
$$
 e^{\beta F},\qquad F=h_1\cdot a+h_2\cdot b+h_3\cdot c+a\cdot b+b\cdot c.
$$
Here $h_i$ sum respectively $5,4,5$ exterior unit staples in those frames. This uses the actual Wilson conditional law after the vacuum factors cancel. Use $n\ge8,\ \beta\ge2$.

Compare the records in the following table at one section, with $Z$ understood. Write $Q_A,Q_B$ for their conditional projections. Maximal correlation is the operator norm of $Q_B$ on mean-zero readings of $A$ in this conditional law. A section is coherent if all 14 exterior staples lie within a sufficiently small absolute chord distance $\xi$ of the first exterior **spatial** staple $e$. The constants are uniform.

| $A$ | $B$ | maximal correlation at arbitrary pins | at coherent pins |
|---|---|---|---|
| $(ab^{-1},c)$ | $(a,bc^{-1})$ | $\le1-c_0\beta^{-4}$ | $\le1-c_0/\beta$ |
| $ab^{-1}$ | $bc^{-1}$ | $\le1-c_0\beta^{-2}$ | $\le1-c_0$ |

The distinction holds for all square-integrable readings. The third link really can cost order $\beta$, even at identity pins. The second line loses its constant on some realizable pins. See §5.

For simultaneous records over all sections, decompose a reading of $A$ into orthogonal terms $f_J$ by multiplying the constant or mean-zero projection in each conditional factor, with active set $J$. Then
$$
 \|Q_B f-E[f\mid Z]\|_{2,Z}^2
        \le\sum_{J\ne\varnothing}\prod_{i\in J}\rho_i^2\|f_J\|_{2,Z}^2,    \tag{1}
$$
where $\rho_i$ is the corresponding table bound. This follows by tensoring the projections, which preserve constants and their orthogonal complements. It applies to arbitrary off-diagonal sums. On coherent sections, interactions of order at least $\beta$ lose a fixed fraction even in the first line. This degree counts centered conditional factors. It says nothing about the constant term, which can itself vary with the entire $Z$.

## 2. Poincaré bounds in the exact conditional law

All gradients use unit spheres. Let $Z_d(t)=\int_{S^{d-1}} e^{t u_1}\,du$ with probability surface measure. The function $\log Z_d(\sqrt s)$ is increasing and concave for $s\ge0$. Indeed the series for $Z_d(\sqrt s)$ is $\sum_k (s/4)^k/(k!(d/2)_k)$ by the coordinate beta integral, with rising factorial. Its logarithmic derivative is the expectation of $1/[4(k+d/2)]$ under these normalized summands, decreasing since larger $s$ tilts toward larger $k$.

Here are two elementary variance estimates used below. For a log-concave probability density $p$ on a unit ball in fixed dimension,
$$
 \operatorname{Var}_p g\le C\int\nabla g^T(I-xx^T)\nabla g\,p(x)\,dx.       \tag{2}
$$
Join independent $x,y$ by $z=(1-t)x+ty$. The matrix $t(1-t)(x-y)(x-y)^T$ is bounded by $I-zz^T$ by expanding the second moment of the two points. Use Cauchy on the chord with weight $[t(1-t)]^{-1/2}$, which is integrable. The density at $z$ of the interpolant is at most $C p(z)$. Indeed for $t\le1/2$ bound $p(x)p(y)$ by $p(z)M^t p(y)^{1-t}$, $M=\max p$, and change $x$ to $z$ at cost $(1-t)^{-d}$. Dilation toward a maximizer gives $\int p^{1-t}\le M^{-t}(1-t)^{-d}$. Swap the points for the other half. The densities used here are bounded and attain their maximum. If $\log p$ has Hessian at most $-k I$ on a convex ball, the chord bound also gives $C/k$ times the ordinary gradient integral. In the same density estimate the additional factor $e^{-kt(1-t)|x-y|^2/2}$ absorbs $t(1-t)|x-y|^2$ at cost $C/k$.

The von Mises law on the circle has a uniform Poincaré constant by integrating from its mode to $\theta$ on each semicircle, using Cauchy and monotonicity of the density. For tilt $\kappa\cos\theta$, $\operatorname{Var}(\cos\theta)\le C/(1+\kappa)^2$ by integrating $(1-\cos\theta)^2$ using $1-\cos\theta\asymp\theta^2$ on $[-\pi,\pi]$ and bounding the denominator on $|\theta|\le(1+\kappa)^{-1/2}$. A linear tilt on $S^3$ has a uniform Poincaré constant too. Condition on its axial coordinate $t$, with log-concave density proportional to $e^{\kappa t}\sqrt{1-t^2}$. Apply (2) in one dimension and the ordinary sphere inequality on the uniform $S^2$ fiber. The axial derivative has metric weight $1-t^2$.

Integrating out $a,c$ gives the $b$ log density
$$
 V(b)=\beta h_2\cdot b+\sum_{i=1,3}\log Z_4(\beta|h_i+b|).
$$
Choose a two-plane containing $h_1,h_3$, extending their span if needed. Write $b=(x,r v)$ with $r=\sqrt{1-|x|^2}$ and $v\in S^1$. Haar projects uniformly on the disk, by the polar Jacobian. The $x$ density is log concave by the series fact applied to the affine squared lengths $1+|h_i|^2+2h_i\cdot x$ and the concave squared radius in $Z_2(\beta |h_{2,\perp}| r)$. Given $x$, the $v$ law has tilt $\kappa=\beta |h_{2,\perp}|r$. For a smooth $g(b)$ its conditional variance is bounded by $Cr^2 E[|\nabla g|^2\mid x]$. In the metric $I-xx^T$ the squared score of this conditional law has expectation $\le C/r^2$ by the cosine bound and $|\nabla r|_{I-xx^T}\le1$. Differentiating the conditional mean gives the direct derivative and a covariance with this score. The inverse metric on the disk at fixed $v$ is $I-xx^T$, so both terms in squared norm are bounded by $CE[|\nabla g|^2\mid x]$. Apply (2) and total variance. The boundary is null, and the chord proof applies on interior chords. Thus $b$ has a uniform Poincaré constant. Given $b$, the remaining two factors are independent linear tilts. Differentiating a conditional mean in $b$ now costs a covariance with the tangent part of $\beta(a+c)$, of squared size at most $C\beta^2$ times the conditional variance. It follows that the triple Poincaré constant is at most $C\beta^2$.

### Coherent pins

Here the $b$ and triple constants are at most $C/\beta$. In the ambient extension displayed for $V$, each nonlinear summand has gradient norm at most $\beta$ and positive semidefinite Hessian bounded by $\beta/|h_i+b|$ by the series concavity and $|(\log Z_4)'|\le1$. The sum of the Hessians is at most $.6\beta I$ for $\xi$ small. Write $t=e\cdot b$. On $t\le-.8$, $\Delta_{S^3}V=\operatorname{tr}_T\nabla^2 V-3b\cdot\nabla V\ge c\beta$. On $|t|\le.8$ the tangent gradient has length at least $\beta(4\cdot.6-2-O(\xi))$. Everywhere $\Delta_{S^3}V\ge-C\beta$. On $t\ge.8$ the chart $b=(\sqrt{1-|y|^2},y)$ has squared derivative norm $\le1/.8^2$, $\nabla^2 t\le-I$ and the ambient $\partial_e V\ge (2-O(\xi))\beta$. Consequently the chart log density $V-\log t$ has Hessian $\le-c\beta I$ for large $\beta$. The strong version of (2) controls the cap variance. For $g$ minus its cap mean, square completion and integration by parts give
$$
 \int(\tfrac14|\nabla V|^2+\tfrac12\Delta V)g^2 e^V
                       \le\int|\nabla g|^2 e^V .
$$
The coefficient is at least $c\beta$ outside the cap and at least $-C\beta$ inside. This proves the global $C/\beta$ bound. The same argument for each conditional linear tilt, of strength at least $3.9\beta$, gives the same constant. The score $\beta(a+c)$ then has conditional variance $O(\beta)$ by applying that inequality to its components. Repeating the variance decomposition proves the triple assertion, increasing constants for bounded $\beta$.

For the second line of the table condition on $b$. The two relative readings are then independent. The density of $q=ab^{-1}$ is proportional to $\exp(\beta(h_1\cdot q b+\operatorname{Re}q))$. Its $b$ score has conditional squared cost $O(\beta^2)$, or $O(\beta)$ on coherent pins by the linear tilt inequality applied to the differentiated numerator's log. Differentiating $E[f(q)\mid b]$ costs only this covariance. Hence the variance of that mean is at most $C\beta^2$ times the mean conditional variance, or a constant times it in the coherent case. Prediction from $bc^{-1}$ cannot improve upon prediction from $b$. This gives the indicated deficits by total variance. Approximate by smooth readings to extend all projection bounds.

## 3. Full records and noncommuting displacements

Let $\mathcal D(f)=\|(1-Q_A)f\|^2+\|(1-Q_B)f\|^2$ for the first line, at fixed $Z$. The projections are invariant along simultaneous right shifts on positions 12 and 23 respectively. For every fixed $g\in SU(2)^3$ within $\delta=c/\beta$ of identity we claim
$$
             E|f(zg)-f(z)|^2\le C\mathcal D(f),\qquad z=(a,b,c).       \tag{3}
$$
First use shifts of the indicated types to implement the two outer coordinates of $g$. The remaining correction is a middle-only rotation $w$ of angle $\theta\le C\delta$. A commutator of the two pair shifts is exactly a commutator on this middle link. Take orthogonal unit imaginary axes $u,v$ with cross product along $w$. For equal angles $s$ the scalar part of their commutator is $1-2\sin^4s$. Choose $s$ small giving angle $\theta$, so $s^2\le C\delta$. Skip a zero correction.

For each pair of signs use generators $\exp(\pm s u),\exp(\pm s v)$ and reverse the commutator order if the signs have negative product. All four give the same angle and their logarithms are $2s^2(u\times v)+O(s^3)$ by multiplication. Conjugate both generators in each choice by a fixed quaternion $1+O(s)$ to orient the commutator exactly. At the starting point of this correction choose the two signs making the first variations of $F$ in the **original** signed pair directions nonnegative. Each intermediate displacement has log equal to $s$ times one of these signed directions, their sum, or zero, plus $O(s^2)$. Hence the value of $F$ at each prefix is at least its initial value minus $Cs^2$, by bounded first and second derivatives. The earlier outer shifts cost $O(\delta)$. Thus the initial probability density is bounded by a constant times the density at every intermediate point.

Split the domain into the four sign sets before changing variables. On each set all prefix translations are fixed Haar isometries. On each edge subtract the common conditional projection for that edge and bound both residuals by changing variables separately at their respective endpoints. Summing the bounded number of edges and sign choices proves (3). In particular this step does not differentiate or presume measure preservation of a field-dependent choice.

Convolve $f$ with a smooth unit-mass Haar bump of radius $\delta$ in the triple group. The derivative of its rescaled kernel has first norm $\le C/\delta$ by an identity chart, and integral zero. By (3) and Cauchy the result $f_\delta$ satisfies
$$
 \|f-f_\delta\|^2\le C\mathcal D(f),\qquad
 E|\nabla f_\delta|^2\le C\delta^{-2}\mathcal D(f).
$$
Section 2 gives $\operatorname{Var} f\le C\beta^4\mathcal D(f)$, improved to $C\beta\mathcal D(f)$ on coherent pins. Apply this to an $A$ reading to get the first line of the table.

## 4. Charging the pins, including rare normalized outputs

For any $1\le r\le m$, let $A_r$ mean at least $r$ incoherent sections. Each such section forces one of at most 16 incident faces above a fixed positive cost, by the triangle inequality through $a,b,c$. The chosen faces in different sections are distinct. Thus by [BG107 (2)](bulk107.md) with a sufficiently distant fixed row $X_l$ and sufficiently large $n,\beta$,
$$
 \Pr(A_r\mid X_l)\le p=\min(1,\tbinom mr16^r e^{-c\beta r}).
$$
For any unit row $v$, including an arbitrary normalized output of $P^w$,
$$
 \|1_{A_r}v(X_0)\|\le\sqrt{1-\|P^l v\|^2}+\sqrt p\|P^l v\|
                      \le\sqrt{2l d(v)}+\sqrt p .                 \tag{4}
$$
Use optimal prediction from $X_l$, then charge the event under that row. The two-sided event is $Z$-measurable, so inserting the conditional projections cannot increase its contribution. On its complement (1) charges at least $(|J|-r+1)_+$ coherent factors. This estimate retains the growth of the section count. For a fixed triple, combining (3)'s variance consequence with [RH108 (1)](hole108.md) yields
$$
 E\operatorname{Var}(v\mid S)\le C\beta^4 e^{\varepsilon\beta}
 \sum_{L=A,B} E\operatorname{Var}(v\mid S,L)
       +C d(v)+C e^{-c\beta}\|v\|^2.                             \tag{5}
$$
Indeed more conditioning decreases integrated variance. This is an actual one-row estimate with a physical error. No uniform one-row angle for the full space is asserted by (5). In particular (4) and the conditional loss do not control prediction from $Z$ itself.

## 5. Attempts to break the bounds

At identity pins the fields are $(5,4,5)$ along the real axis. Close the transported products with a fourth unselected parallel link $d=1$ in the same frames. The real parts of $ab^{-1}cd^{-1}$ and $acb^{-1}d^{-1}$ are gauge invariant readings in the first line's records. Their difference is up to sign twice the scalar triple product of the imaginary parts. At these pins quaternion conjugation interchanges the real readings in law. The rescaled imaginary parts $\sqrt\beta(\operatorname{Im}a,\operatorname{Im}b,\operatorname{Im}c)$ converge with all moments to a centered Gaussian with precision per component
$$
             M=\begin{pmatrix}6&-1&0\\-1&6&-1\\0&-1&6\end{pmatrix}.
$$
Expand at the common identity. The three positive external fields bound the tails by Gaussian chord costs, with exponentially small mass off this chart after normalization. The first reading has leading fluctuation minus half the squared length of the combination $(1,-1,1)$ divided by $\beta$. Thus $\beta^2\operatorname{Var} f\to(3/2)(7/17)^2=147/578$. The scaled squared difference tends in mean after multiplication by $\beta^3$ to $4\cdot3!/\det M=2/17$ by the determinant second moment. Consequently $\beta(1-\operatorname{corr})\to34/147$. By continuity, positive-mass neighborhoods retain comparable deficits at each large cutoff. If the group were abelian, $ab^{-1}c$ would survive both records exactly.

There is an obstruction on ordinary **unconditioned** Wilson rows as well. Let $w$ be the unit imaginary direction of an unselected loop based at the common left vertex, defined arbitrarily at a null zero. Use the scalar products with $w$ of the imaginary parts of $ab^{-1}cd^{-1}$ and $cb^{-1}ad^{-1}$. Their difference in magnitude is at most $2|a-b||c-b|$ by factoring the commutator of $ab^{-1},cb^{-1}$. Thus its squared mean is $O(\beta^{-2})$ by [H17.3](heat17.md) passed to stationary time. The first reading has second moment $O(1/\beta)$ by the same estimate on the three consecutive faces. Its expected conditional variance even given all links except $a$ is $\ge c/\beta$. Indeed the six staples for $a$ are within a fixed small distance of $a$, and $b,c,d$ of $a$, with probability tending to one by H17.3. Hence on an exterior event of that probability the linear reading on $a$ has coefficient of length one with tangent component at least half at the conditional mode. This follows by right multiplication by $b^{-1}cd^{-1}$ sending the mode close to identity. The linear tilt has strength between $5\beta$ and $6\beta$ there, with transverse variance $\ge c/\beta$ by integration on an angular annulus $[\beta^{-1/2},2\beta^{-1/2}]$ and rotational symmetry. Subtract the respective means given $S$. The normalized cosine is at least $1-C/\beta$ by the squared difference and variance bounds. Yet the normalized first residual has $d\ge c$ by prediction from $X_1$ and the same conditional variance. Poor separation between records need not be a slow physical signal.

Even pure relatives have exceptional pins. Use identity transverse rails and longitudinal exterior staples giving $h_1=h_3=5,\ h_2=-2$ along the real axis. The other transverse direction and the two time neighbors provide four separate choices for the middle link, three negative and one positive. At fixed $b$, $a,c$ are independent tilts toward $(5+b)/|5+b|$. The maximized profile of $t=\operatorname{Re}b$ is $2\sqrt{26+10t}-2t$, uniquely maximized at $-1/10$. The imaginary axis of $b$ stays uniform. Thus components in any fixed unit imaginary direction of $ab^{-1},cb^{-1}$ have variance bounded below by compact Laplace concentration and conditional tilt concentration, while their squared difference has expectation $O(1/\beta)$. The latter reading is available by inversion from $bc^{-1}$. One may take the direction from an unselected loop. Perturbations of the fields by $O(1/\beta)$ preserve these orders by bounded density ratios and have positive probability. This rules out a constant at all pins in the second line.

Even a mixture of coherent pins can defeat dropping $Z$ from (1). Take all exterior spatial staples real positive, identity temporal rails, all neighboring selected links on both sides equal to $\exp(\sigma t u)$ for a small fixed $t>0$, a fixed unit imaginary $u$, and a common fair sign $\sigma$. These are individually realizable pins. At each fixed $\beta$ the $u$ components of the two outer spins have strictly positive mean under the positive sign. Given their absolute $u$ components and all components perpendicular to $u$ for the three spins, their signs form a ferromagnetic three-site chain in positive fields. Expanding each bond as $\cosh J(1+s_i s_j\tanh J)$ and similarly each field proves strict positivity by summing signs. Thus the two full records both decode the common sign by their respective free outer readings averaged over sections as $m\to\infty$. This artificial pin mixture tests the inference only. No stationary Wilson concentration on those pins is assumed.

## 6. Replication and sources

Given a full first-line record, the free pair rotation has density proportional to $\exp(\beta q\cdot g)$ with $|q|\le10$ since the common face is fixed. The Haar rejection envelope $e^{\beta|q|}$ costs $O(\beta^{3/2})$ proposals in expectation by a cap at the maximum. A conditional variance is half the mean square difference from a fresh draw at the **same** record. Thus $h$ histories of $T$ alternating cycles over $m$ sections cost $O(hTm\beta^{3/2})$ proposals given initial states and exteriors. They are auxiliary cycles, not physical transfer powers. A probability $v>0$ measured to relative error $\xi'$ at failure level $\eta$ requires at most $\lceil1/(v\eta{\xi'}^2)\rceil$ independent selected trials by variance, each costing $1/p_0$ initial trials in expectation at selection probability $p_0$. Shared histories do not supply independent stationary draws.

We continued the [distinct primary and mirror readings](period107x.md#8-source-trail). Levent Alpöge with Claude, [original outline](https://alpo.ge/remark.pdf#page=4) pp. 1, 3 n. 4 and 4 items 8–10, 12, 14–16 proposes iterating theta lifts to multiplicity on the scale $\sqrt X$, with separate level, norm, divisibility and lift costs, then a common Bessel period and character averaging. In the [November mirror][nov] the double-step unfolding 15–43 needs both inductive laws, tower ascent 15–41 needs the bottom, existence, two rung laws and even length. YEPEComm 127–185 charges the separated prime-power correction. In DecoratedLatticeProofs, SeeSawDoubleStepLinearRelationsPeriods 82–149 uses common coefficients and distinct normalization factors. The further reading SeeSawPeriodsLinearRelationsDoubleStep 86–150 intersects finite stabilizers, unites supports and requires vanishing at every translate. PeriodLinearRelationDensityOfUnfoldingSteps 111–145 extends separately continuous translated forms by the two spanning steps and the HC input. Here the change is proved at the same exterior **before** averaging, with every multiplicity and prefix translation charged.

The [December distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [verification record](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) concern the distinct Alpöge–Anonymous–Claude release. In the [December mirror][dec], besides M40988 12–16 and M29208 18–39, 50–58 on kernels and shares, M48539 13–33 divides by a common count with normalization away from the discriminant. M56340 18–35 and M62381 21–49 require the arithmetic and scale packages before the ceiling and logarithmic absorption. M17011 12–86 uses the cubic positive-part difference and a tail comparison with $1\le x\le x'$ and $0\le g(v)\le\log(4)e^v$. M98999 12–109 keeps distinct displacement and truncation losses before M13249 24–37. No archive comparison or Lean replay, no assumed arithmetic implication. Searches on main, open PRs and the literature for shifted pairings, commutators, tilted spheres and SU(2) conditional correlation supplied no matching estimate.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P

For the single-link comparison, Deep Bhattacharjee, Ushashi Bhattacharya and James Montgomery Lockwood, [Lemma 122 and Appendix J](https://hexagonmath.org/pdf/2610.00341v4#page=63), pp. 63, 66, use spherical harmonics and a Barta test on a linear tilt. Our derivation of the bounds needed here is separate. [Exact finite checks](pairs108.py) and [output](PAIRS108.txt) exercise the commutator and tangent-law constants. They do not verify the Wilson asymptotics.
