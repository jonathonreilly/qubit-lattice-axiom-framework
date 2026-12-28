# CC241. Local curvature and an invisible slow mode

28 December 2026 UTC. Use the stationary open pair in [AC240](blur240.md) on the supplied isotropic Wilson SU(2) cylinder, inverse spacing $m$, spatial side $s\ge8$, Haar probability, both half weights, integrated time links, face cost $\beta(1-\operatorname{Tr}U_p/2)$ once per face and the true Perron normalization. In temporal gauge write the pair law as
$$
 Z^{-1}q(dx)G_{1/\beta}(x-y)q(dy),\qquad
 q(dx)=\psi(x)e^{-V_{\rm sp}(x)/2}\,dx ,
$$
where $\psi$ is the top vector, $dx$ product Haar and $G_v$ the centered ambient Gaussian density of covariance $vI$. Thus $F_t=G_{t/\beta}*q$ and the latent density at $0<t<1$ is $F_tF_{1-t}/Z$. Gradients below are in the unscaled ambient coordinates. Keep $W=\langle f,(I-P^2)f\rangle$ for the physical Markov conjugate.

## 1. A local failure of pointwise curvature in the invariant sector

Write $U_t=-\log(F_tF_{1-t})$. For $\Delta-\nabla U_t\cdot\nabla$ the pointwise second form is
$$
 \Gamma_2(g)=\|\nabla^2g\|_{\rm HS}^2+
                    \nabla^2 U_t[\nabla g,\nabla g].
$$
This follows by expanding $\tfrac12 L|\nabla g|^2-\nabla g\cdot\nabla Lg$. For **every** $\beta\ge7$ and $0<t<1$ some local gauge-invariant polynomial has $\Gamma_2(g)<0$ on a nonempty open set. All latent link lengths at the test point are at most one. The polynomial uses a contractible walk, and there is no winding seam.

Indeed with $C_a$ the covariance of $X$ under the normalized $G_{a/\beta}(z-X)q(dX)$,
$$
 \nabla^2 U_t=\sum_{a=t,1-t}
       [(\beta/a)I-(\beta/a)^2 C_a],                         \tag{1}
$$
where the sum has two terms also at the midpoint. Differentiate under the integral on the compact row.

Take the oriented edge $e:0\to e_1$, the reflection $R:x_2\mapsto-x_2$ and a vertex gauge equal to $-1$ only at $e_1$ and $+1$ elsewhere. The composite involution preserves $q$, by the symmetry of the transfer and uniqueness of its positive top vector. It flips $X_e$. This argument uses the finite-parameter Perron statement only.

At a latent point $z_*$ put the identity on the detour $e_1\to p=e_1+e_2\to e_2\to0$. At $p$ use two plaquette loops with respective steps
$$
 (e_3,e_1,-e_3,-e_1),\qquad(-e_3,e_2,e_3,-e_2).
$$
Assign unit quaternions giving products $\mathbf i,\mathbf j$, for example the specified quaternion on the first oriented step and identity on the rest. On reversed edges use quaternion conjugation, also away from the unit sphere. Assign the reflected detour and loops by the composite involution. In particular the first reflected detour edge is $-1$. These two collections share no edge. Set all other links to zero, in particular $z_e=0$. Alternatively, all unassigned links other than those incident on $e_1$ may be given the identity. The point is fixed by the involution. The tilted mean of $X_e$ therefore vanishes for each $a$, so the $e$ block of $C_a$ has trace one.

Read the real part of the ordered product around $e$ followed by the upper detour, inserting at $p$ neither loop, only the first, only the second or both in order. These are four invariant polynomials. At $z_*$ their gradients form an orthonormal basis of the edge $e$ alone, by the four return products $1,\mathbf i,\mathbf j,\mathbf k$. Their Hessians have only the mixed blocks of $e$ and a return edge. Each such $4\times4$ block is orthogonal since quaternion conjugation and multiplication by unit factors are orthogonal and $(u,v)\mapsto\operatorname{Re}(uv)$ pairs by an orthogonal matrix. The return edges are all distinct. Counting both block orders gives squared norms $8$ times $3,7,7,11$. Averaging over these four polynomials yields
$$
 \overline{\Gamma_2}
 =56+\sum_{a=t,1-t}\left[\frac\beta a-\frac{\beta^2}{4a^2}\right]
 \le 56+4\beta-2\beta^2<0.
$$
Use $\sum 1/a\ge4$ and $\sum 1/a^2\ge(\sum 1/a)^2/2$. Continuity and positivity of the latent density give an open set of positive measure. Smooth invariant cutoffs on the finitely many participating links may be made identically one near these values. This local obstruction concerns pointwise curvature on all invariant tests. It gives no lower on the weight of the bad set and no obstruction to an integrated inequality restricted to predictions of a common slow signal.

The pointwise method also fails **after** the cut in [BC241 §3](cut241.md) for $k>140$. Use the alternative assignment above. At most $22+6=28$ links can differ from the identity, and each belongs to four spatial faces. Thus at most 140 positions can have any nonzero defect. The point has $M_k=0$. Multiplying the chosen polynomial by an invariant cutoff supported on $M_k<\delta$ leaves its first two derivatives unchanged near the point if the cutoff equals one there. Smooth the indicator of a small tube about the compact gauge orbit with a radial mollifier of smaller support. This use of the cut concerns only the local pointwise test.

## 2. A continuous control with one extra slow mode

This comparison changes the row space and the spatial weights. It tests arguments based just on Gaussian factorization, coherent translations and the size of the label. Work in $\mathbb R^d$ in $\sqrt\beta$-scaled coordinates with unit bond variance, $d\ge m\ge 1$. Set
$$
 \kappa=1/m,\quad r=(1+\kappa)^{-1},\quad
 \sigma^2=(r^{-1}-r)^{-1},\quad |\mu|=\sigma\sqrt d,\quad
 q(x)=G_m(x-\mu)+bG_m(x+\mu).
$$
Use $b=0$ for the single well and $e^{-m/64}\le b\le 1$ for the double well. The latter includes an exponentially rare component. Take the exact pair density $q(x)G_1(x-y)q(y)/Z$. For clarity, writing $F=G_1*q$, this comes from the symmetric kernel
$$
 T(x,y)=\sqrt{q(x)/F(x)}G_1(x-y)\sqrt{q(y)/F(y)}.
$$
Its top vector is $\sqrt{qF/Z}$ with eigenvalue one. The conjugate is Markov, giving the upper norm bound one. Gaussian convolution is nonnegative as a quadratic form, and strict kernel positivity makes the fixed space simple by the pair Dirichlet form.

Write $a=\kappa/(2+\kappa)$ here. Expanding the two factors gives four component pairs of relative masses
$$
  1,\quad b^2,\quad b\delta,\quad b\delta,\qquad
  \delta=\exp[-2(1+\kappa)d/(2+\kappa)^2]\le e^{-4d/9}.
$$
Their covariance in each coordinate is $\sigma^2\left(\begin{smallmatrix}1&r\\r&1\end{smallmatrix}\right)$. Matched signs have means $(\mu,\mu)$ or $(-\mu,-\mu)$, opposite signs $(a\mu,-a\mu)$ or its negative. This follows by inverting the precision with diagonal $1+\kappa$ and off-diagonal $-1$. The integrated sign-pair factors are $G_{2m+1}$ at the separation of the centers. At any $t$ the latent reading is
$$
 z_t=(1-t)x+t y+\sqrt{t(1-t)}\,G,
 \qquad v_t=\sigma^2+t(1-t)(1-r)/(1+r),
$$
where $G$ is independent standard Gaussian and $v_t I$ is the within-component covariance. The two matched means stay at $\pm\mu$. Each component thus has gradient gap $1/v_t\asymp1/m$.

**Single well.** The Markov operator is the Gaussian autoregression with correlation $r$ and centered norm $r$. Expanding the generating functions of the normalized Hermite polynomials gives eigenvalue $r^j$ at total degree $j$, and the polynomials are complete by uniqueness of the Gaussian-weighted Laplace transform. Hence $W\ge1-r^2$ on every centered unit. The latent law is one Gaussian. Its gradient inequality follows from the same expansion with derivative squared cost $j/v_t$.

In a stationary triple $x_-,x,x_+$ take **any** randomized function $J$ of $w=x_-+x_+-2x$ with independent private randomness, including every [AC240](blur240.md) acceleration encoder. Conditional on $x$, the neighbors are independent with variance $rI$ and mean $\mu+r(x-\mu)$. The conditional precision of $x$ given $w$ is $k=\sigma^{-2}+2(1-r)^2/r$. Gaussian gradient coercivity and Gaussian regression give
$$
 D_J\ge D_w\ge \frac{k}{2+k}E\operatorname{Var}(f\mid w)
              \ge\frac{1}{\sigma^2(2+k)}\asymp\frac1m
$$
on every centered unit. The first inequality averages the private randomness. For the last, the squared correlation of a coordinate with its standardized observation is $1-1/(k\sigma^2)$. The same Hermite computation bounds every centered conditional prediction by that squared norm. The gradient cost in $D$ is $1/2$ in scaled coordinates.

**Double well.** In the following estimates $O(e^{-cd})$ denotes a uniform bound for some absolute $c>0$ that can decrease. Let $I(x)=1_{\mu\cdot x<0}$ and $f$ its standardized version under the exact marginal $\pi=qF/Z$. Write $p=b^2/(1+b^2)$. On matched components the sign error is at most $e^{-d/2}$, and the cross probability $\varepsilon$ is at most $2\delta$. Hence $|\pi I-p|\le e^{-d/2}+\varepsilon$, $\operatorname{Var}_\pi I\asymp p$, $p\ge\tfrac12 e^{-d/32}$ and
$$
 W(f)\le 2\langle f,(I-P)f\rangle
       =E(f(x)-f(y))^2=O(e^{-cd}).
$$
The same Gaussian estimate on $z_t$, using $v_t\le2\sigma^2$, bounds the probability of the strip $|\mu\cdot z_t|\le|\mu|^2/2$ by $2e^{-d/16}+\varepsilon$, uniformly in $t$. A smooth step agreeing with $I$ off this strip has gradient bounded by $C/|\mu|$ and variance comparable to $p$ for all sufficiently large $d$. Each latent marginal thus has gradient gap at most $Ce^{-cd}$. This includes the midpoint. The switched mode survives despite all constituent gradient gaps.

Only one extra slow direction is needed, and it persists after arbitrary waits. Let $\pi_0$ be the normalized matched marginal mixture of $N(\pm\mu,\sigma^2 I)$ with weights $1-p,p$. With $u=x\cdot\mu/\sigma^2$, the ratio of the unnormalized crossed to matched marginal densities is
$$
 \frac{\cosh(au)}{\cosh(u-\log b)}
 \le e^{a|\log b|}\le e^{1/128}.
$$
The Gaussian prefactors cancel because $\delta=e^{-(1-a^2)d/2}$. Thus $\pi\le 3\pi_0$ and $\pi\ge\pi_0/2$. For any centered unit $h$, write $c_\pm$ for its two matched means. Retaining matched pairs in the nonnegative Dirichlet form gives
$$
 \langle h,(I-P)h\rangle\ge
 (1-\varepsilon)(1-r)
       [(1-p)\operatorname{Var}_+ h+p\operatorname{Var}_- h].
$$
Moreover $(c_+-c_-)^2\le C/p$ by the second moment. Approximate $h$ by $c_+(1-I)+c_- I$. The last display, density comparison and matched classification error yield
$$
 \operatorname{dist}_\pi(h,\operatorname{span}\{1,I\})^2
 \le Cm\langle h,(I-P)h\rangle+C e^{-d/2}/p .                 \tag{2}
$$
In particular any centered unit orthogonal to $f$ costs at least $c/m$ for large $d$. For $f_j=P^j f/\|P^j f\|$, spectral reweighting by $\lambda^{2j}$ on $[0,1]$ gives $W(f_j)\le W(f)$, and $\langle f_j,f\rangle\ge0$. Thus (2) gives $\|f_j-f\|^2=O(e^{-cd})$, uniformly over every integer $j\ge0$.

**No acceleration label can see this sign.** Augment the stationary chain by sampling independently at each time the mixture sign given the row, using the two terms of $q$ in their exact proportions. The true labeled triple is within $3\varepsilon$ in total variation of the experiment that draws one sign with weights $1-p,p$ and runs the corresponding stationary Gaussian autoregression for all three rows. Indeed the first labeled marginal is a mixture with matched weight $1-\varepsilon$. At either step, conditional on the current row and sign and on retention of that sign, the next row is exactly the single-well transition. The mean switch probability under the stationary law is $\varepsilon$. Telescope the two kernels with true prefixes. The argument uses the normalized transition, without conditioning a whole path on success.

In the common-sign experiment $w$ and therefore $J$ are independent of the sign. The normalized indicator of the negative mixture sign has mean zero and squared norm one, and differs from $f(x)$ by $O(e^{-cd})$ in squared mean by the sign and normalization estimates. Every predictor of $f$ by $J$ may be clipped to $[-C/\sqrt p,C/\sqrt p]$. Its squared error changes by at most $C\varepsilon/p$ between the two experiments. Projection, and then (2) for waited inputs, give
$$
 E_\pi\operatorname{Var}(f_j\mid J)\ge1-C e^{-cd},\qquad
 D_J(f_j)\le C e^{-cd}                                      \tag{3}
$$
for every encoder and every wait. For the upper use the smooth step at $t=0$, centered and divided by the standard deviation of the original indicator, independent of $J$. Charge its approximation error and its gradient, and use $\|f_j-f\|^2=O(e^{-cd})$. The left side of [AC240 (5)](blur240.md) is at most $D_J$ by conditional spectral calculus, so also fails at order $1/m$. The variance left outside the label can be almost maximal even at a vanishing physical edge. The $b=1$ comparison uses a macroscopic sign. At the rare endpoint the estimates include the normalization by its small probability and do not imply that this mode survives a particular continuum identification.

### A midpoint can give the wrong physical rate

For a separate compact check take $q$ to put equal masses at $-1,1$ in one dimension and use the unscaled variance $1/\beta$ bond. This two-state crossing is outside SU(2). Write $a=e^{-2\beta}$. The exact stationary sign $f$ is centered, unit, and an eigenvector of eigenvalue $(1-a)/(1+a)$, so $W=4a/(1+a)^2$ and normalized waits leave $f$ unchanged. At the midpoint both predictions equal $u=\tanh(2\beta z)$, and the latent density is
$$
 \frac{2a}{1+a}\sqrt{\frac{2\beta}{\pi}}e^{-2\beta z^2}\cosh^2(2\beta z).
$$
This follows by adding the two same-sign and two switched Gaussian terms. In particular the exact midpoint energy has ratio
$$
 \frac{E|u'|^2}{\beta W}
 =(1+a)\sqrt{\frac{2\beta}{\pi}}\int_{\mathbb R}
       e^{-v^2/(2\beta)}\operatorname{sech}^2 v\,dv
 \sim 2\sqrt{\frac{2\beta}{\pi}} .
$$
Substitute $v=2\beta z$ and use dominated convergence. With $a=1/(8mL)$ the physical energy tends to $1/4$ at $L=1$. At $L=\sqrt{\log m}$ it tends to zero even though $m E|u'|^2/\beta\to1/\sqrt\pi$. Thus selecting the exact symmetric point in place of the integrated gradient can give a false rate on the only centered direction, even at logarithmic tuning. A fixed positive-length window or a bound on the concentration in $t$ is essential to this particular argument.

## 3. Implications and comparisons

For the Wilson interpolation retain an integrated gradient test **on the common predictions**, charging the transition regions. Section 1 rules out a uniform nonnegative pointwise second form on all invariant inputs. Section 2 shows why a physically scaled estimate inside each component and high residual variance after compression do not suffice on a general positive Gaussian crossing. The Gaussian example has a nonlocal spatial weight and no SU(2) gauge constraint. Neither argument contradicts a Wilson bound at logarithmic tuning. The uniform physical lower, uniqueness of the unselected vacuum and a nontrivial total interacting match remain open.

Compare Bo'az Klartag and Eli Putterman, [Proposition 2.3 and proof of Theorem 2.4, especially (34)](https://arxiv.org/pdf/2107.09496). Differentiating the integrated quadratic forms there uses a single heat flow, and the sign of the log Hessian enters the Rayleigh quotient comparison. Here the law is a product of two opposite convolutions and (1) fails the required curvature sign. Giovanni Conforti, [Assumption 1.1, Theorem 1.3 and Lemmas 4.1–4.2](https://arxiv.org/pdf/2301.00083), uses positive smooth Lebesgue densities and an input logarithmic Sobolev inequality for a static bridge estimate through an inhomogeneous drift. The embedded endpoint law is singular. Neither result supplies the missing lower. [KB27](kinetic27.md) disintegrates angular motion using a radial clock. [ST227 (2)](tilt227.md) concerns the integrated action on specified sets of faces, with its period restrictions.

The [recorded OpenAI comparison](reading-openai.md) leads to a concrete simultaneous test. In the [pinned sources](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints), Arithmetic main.tex 2052–2116 tests distances by copying probes. Simultaneous 945–1006 chooses between bounds at fixed placements before reducing the off-diagonal coefficient. Adelic 390–449 subtracts the product inequality to bound an aggregate loss. Dedekind 6059–6125 separates the clause chosen after lowering from the facet active before. Our four invariant probes have to use the same $z_*$ and the same two posterior laws before averaging. Independent points need not average to the block trace in (1).

Separately, [Levent Alpöge's outline](https://alpo.ge/remark.pdf), p. 4 items 8–10, 12 and 14–16, discusses multiplicity from repeated theta lifts, the cost and the common Bessel period. Repeating an acceleration reading of the same translated triple preserves its independence from the common sign in the ideal experiment. For the distinct December work, see [the reading record](reading-alpoge.md), [Andrew Sutherland's report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) and the [unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P). M40988 defines an integrated profile, M71675 separates distance and weighted cost, and M98999 w979540 splits off the contribution beyond a cutoff using bounds on the shares. Here total variation alone is insufficient without the $1/p$ payment in (3). No height, lift or arithmetic conclusion is used. No archive comparison or Lean replay. See [finite diagnostics](critic241.py) for the local polynomials, Gaussian and midpoint identities. Same-lineage working arguments only.
