# OD43. A one-slice derivative after every wait and a sharp plaquette control

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, outside43. Same-family exploratory argument. Sections 1–2 use the ordinary isotropic Wilson law. Sections 3–5 change **only the spatial half-weight** to test an extension and do not falsify a statement specific to the Wilson spatial action.

## 1. Average the matrix over the real intermediate slice

Use [SG34](score34.md) and [OM42](outside42.md) notation at finite spatial side at least four, infinite stationary time first, $\beta\ge1$. On $N$ spatial links use unit quaternions, probability Haar, $K(x,y)=\exp(\beta x\cdot y)$, spatial half-weight $M$, unit positive Perron function $\psi$ of $MKM$, $h=M\psi$. The actual normalized transfer after ground-state transformation is
$$
 P(x,dy)=K(x,y)h(y)dy/(Kh)(x),\qquad \pi=\psi^2dx .
$$
Strict positivity gives simplicity, and the exponential series gives operator positivity. Gauge and flat symmetries preserve the top. Restrict to the physical or flat-neutral sector as needed. Gradients are round, represented in the ambient quaternion spaces.

Let $J$ be any deterministic set of $m\ge1$ links. For every $g\in L^2(\pi)$,
$$
 \|\nabla_J Pg\|_2^2\le C B_m\big(\|g\|^2-\|Pg\|^2\big),\qquad
 B_m=\min\{m\beta^{3/2},\,m^{3/4}\beta^{7/4}\}.                 \tag{1}
$$
This is the full gradient on the selected links, with no projection of its dependence on the other links, degree or absolute tail. There is still a size cost. The first price is sharp for $m=1$ over smooth local gauge weights with the same temporal kernel and bounded spatial log Hessian in units of $\beta$.

For the proof take a stationary triple $Y,X,Z$. Given $X$, the two neighbors are iid with row $P(X,\cdot)$. Given $Y,Z$, the central law $\mu$ has density proportional to $M^2(x)e^{\beta x\cdot(Y+Z)}$. On the selected ambient coordinates put
$$
 W=\beta(Y-Z)_J,\qquad H(X)=\tfrac12\mathbb E[\Pi_X WW^*\Pi_X\mid X],
$$
where $\Pi_X$ projects onto the link tangent spaces. Then
$$
 \nabla_J Pg(X)=\tfrac12\mathbb E[(g(Y)-g(Z))\Pi_X W\mid X],
 \qquad \mathbb E[H\mid Y,Z]\preceq C\beta^{3/2}\sqrt m\ I.       \tag{2}
$$
The second estimate is in fixed **ambient** coordinates. For a fixed unit vector $v$ there, write $V=\Pi_X v=\nabla(x_J\cdot v)$. Twice differentiating $\log Kh$ along this field gives
$$
 v^*Hv=V^2\log Kh-\beta\,\mathbb E[(V^2 x)\cdot Y\mid X].
$$
The last term has magnitude at most $2\beta$ by differentiating $V_i=v_i-(x_i\cdot v_i)x_i$. Also $|V\log Kh|\le\beta\sqrt m$. For the adjoint divergence $\delta_\mu$ the integrated identity for $V=\nabla F$ gives
$$
 \|\delta_\mu V\|^2_{L^2(\mu)}
 =\int\big[|\nabla^2 F|^2+(\mathrm{Ric}-\nabla^2\log\mu)(V,V)\big]d\mu
 \le5+18\beta .
$$
Indeed integrate $\frac12(\Delta+\nabla\log\mu\cdot\nabla)|\nabla F|^2$ by parts, commuting the rough Laplacian through the gradient to obtain Ricci. Here Ricci is twice the metric and the Hessian on each link is $-(x_i\cdot v_i)I_3$. The four-link second derivative of a plaquette along geodesics costs at most the squared sum of the four speeds. Four incident spatial plaquettes per link and two temporal neighbors give $16\beta+2\beta$. Integrating $V^2\log Kh$ once by parts proves (2). This calculation needs only a lower bound $-C\beta I$ on the conditional log Hessian.

For a tangent field $b(X)$, duality in (2) and Cauchy give
$$
 |\langle b,\nabla_J Pg\rangle|^2\le
 \tfrac12(\|g\|^2-\|Pg\|^2)
 \mathbb E|W\cdot\mathbb E[b\mid Y,Z]|^2.                         \tag{3}
$$
Split $b$ by the spectral projections of $H(X)$ at $l>0$. For the part below $l$, Jensen before conditioning on $X$ bounds the last expectation by $2l\|b_{\rm lo}\|^2$. For the other part, conditional Cauchy against any fixed unit $v$ and (2) give
$$
 |\mathbb E[b_{\rm hi}\mid Y,Z]|^2
 \le C\beta^{3/2}\sqrt m\ l^{-1}\mathbb E[|b_{\rm hi}|^2\mid Y,Z].
$$
Indeed the expected squared projection of $v$ is bounded by $v^*\mathbb E[H\mid Y,Z]v/l$. Now $|W|^2\le4\beta^2m$ and $l=\beta^{7/4}m^{3/4}$ proves the second price. For the first, apply $|\nabla_i Pg|^2\le\operatorname{tr}(H_i)\operatorname{Var}(g(Y)\mid X)$ link by link. Write the variance as half the conditional squared neighbor difference and use (2) for one link before summing. Real and imaginary parts suffice.

### Charge the rarity of the actual loss

For bounded $g$ with $d_g=\|g\|^2-\|Pg\|^2>0$, put $R=1+\log(2\|g\|_\infty^2/d_g)$. In (1) one may **also** take the minimum with
$$
 C\min\{\beta\sqrt{m(m+R)},\ \beta^{3/2}\sqrt m\,(m+R)^{1/4},\ \beta(m+R)^{3/4}\}.    \tag{1a}
$$
In particular one link costs $O(\beta\sqrt R)$. This keeps the cost of a tiny surviving probability even with bounded input.

Indeed let $D$ be any unit constant linear combination of invariant frame derivatives on $J$. Its flow preserves Haar, follows geodesics and $D^2\log\pi\ge-18\beta$ from $\log\pi=2\log M+2\log Kh+\mathrm{const}$ and the nonnegative covariance. Integrate $\pi(x_t)/\pi(x)\ge\exp(tD\log\pi(x)-9\beta t^2)$ against $\pi$ to obtain the sub-Gaussian moment. A $1/2$-net of at most $5^{3m}$ unit vectors (disjoint radius-$1/4$ balls) gives
$$
 \Pr_\pi\{|\nabla_J\log\pi|^2>C\beta(m+s)\}\le e^{-s},\qquad s\ge0.
$$
Set $w=|g(Y)-g(Z)|^2/(2d_g)$, a density bounded by $e^R$. Integration of this tail yields
$\mathbb E[w|\nabla_J\log\pi(X)|^2]\le C\beta(m+R)$.

For the ambient test $V$ above, $v^*Hv=\tfrac12V^2\log\pi+O(\beta)$ since $V^2\log M$ has both bounded geodesic Hessian and acceleration cost $O(\beta)$ by four-link incidence and $\sum_i |V^2x_i|\le2$. Thus
$$
 M_J(Y,Z):=\|\mathbb E_\mu H\|_{\rm op}
 \le C\beta+C\sqrt\beta\big(\mathbb E_\mu|\nabla_J\log\pi|^2\big)^{1/2}.
$$
This follows from integration by parts against $\delta_\mu V$. Consequently $\mathbb E[w M_J]\le C\beta\sqrt{m+R}$. The trace bound in the proof of (1) now costs $C\sum_{i\in J}\mathbb E[w M_{\{i\}}]\le C\beta\sqrt{m(m+R)}$ by Cauchy over links. For the high part of (3), **before** Cauchy against the neighbor difference, bound the conditional mean of the field by $(M_J\mathbb E_\mu|b_{\rm hi}|^2/l)^{1/2}$. The squared pairing then costs at most $C d_g\beta^2m\,\mathbb E[wM_J]\|b_{\rm hi}\|^2/l$. Balance with the unchanged low cost $d_g l$ for the second term in (1a).

For the last term keep $|W|^2$ inside this expectation. For every ambient $t$,
$$
 \mathbb E e^{t\cdot(X-Y)}\le e^{|t|^2/(2\beta)}.
$$
Indeed write the pair using the measure $h(x)dx$ at both ends and the kernel $e^{-\beta|x-y|^2/2}$, absorbing constants. Completing the square shifts the Gaussian by $t/\beta$. The remaining integral is the autocorrelation of $h(x)dx$ convolved with a Gaussian of variance $1/(2\beta)$, maximized at zero by Cauchy. No independence of links is used. Cauchy across the two steps gives $\mathbb E e^{t\cdot W}\le e^{2\beta |t|^2}$. The same net and tilted tail argument on $4m$ coordinates gives $\mathbb E[w|W|^4]\le C\beta^2(m+R)^2$. Also $\mathbb E[w M_J^2]\le C\beta^2(m+R)$. Thus the high cost after division by $d_g\|b_{\rm hi}\|^2$ is bounded by $C\mathbb E[w |W|^2 M_J]/l\le C\beta^2(m+R)^{3/2}/l$. Balancing proves the claimed $\beta(m+R)^{3/4}$, in particular sublinear in the number of links for $R=O(m)$.

## 2. What the price allows

For $c_j=\|P^jg\|^2>0$, sum (1) at $P^{j+t}g$ for $0\le t<b$, with any such deterministic sets $J_t$ of size at most $m$. Then
$$
 \frac{\sum_t \|\nabla_{J_t} P^{j+t+1}g\|^2}{B_m c_j}
 \le C(1-c_{j+b}/c_j).                                           \tag{4}
$$
For bounded $g$ one can replace $B_m$ in (4) by the minimum with (1a) using $R=1+\log(2b\|P^j g\|_\infty^2/(c_j-c_{j+b}))$ if the loss is positive. Indeed weight the single-step estimates by the normalized losses. Their Shannon entropy is at most $\log b$ and the powers in (1a) are concave. A common positive lower bound on the left in cutoff limsup at each fixed $2aj\to T$, $2ab\to s>0$, $a\downarrow0$, $na\to\infty$, on a total centered family with nonzero matched returns, would suffice. Under positive-time Gram matching it gives $c(T+s)\le(1-\eta)c(T)$ for some common $0<\eta<1$. Iteration then excludes energies below $-\log(1-\eta)/s$, including extra vacuum vectors, by spectral positivity. To make a sufficient test independent of the unknown loss, one may instead use $R_0=1+\log(2b\|P^jg\|_\infty^2/c_j)$. With $r=1-c_{j+b}/c_j$, $R=R_0+\log(1/r)$ and each price grows by at most $(1+\log(1/r))^{3/4}$. The new right hand side $C r(1+\log(1/r))^{3/4}$ still vanishes at zero. The bound (1) also applies to a whole slow band by using $g=P^{-1}f$ on $[r,1]$, paying $(1-r^2)/r^2$ per squared norm. No lower bound of the required size or matching has been shown. In particular if $2ab\to s$ and a surviving bounded word has weight down to zero as in the conditional adverse regime of [HT42](chartcheck42.md), (4) vanishes along every diverging physical wait. For each $\epsilon>0$ the high part above $2\epsilon$ in the waited law is suppressed relative to the fixed positive weight below $\epsilon$ by $e^{-2aj\epsilon}$.

## 3. Can the cost be reduced to order $\beta$ even for one link?

Here is an obstruction for all waits with a different spatial weight. Keep all Wilson temporal crossings, on any spatial box as above. Select just one elementary spatial plaquette with four oriented variables $x_i$ (invert the two reversed links in both slices). Use a spatial factor depending only on its product $U=x_1x_2x_3x_4$ via $u=\arcsin\operatorname{Re}U\in[-\pi/2,\pi/2]$. Other links decouple. Each single link sees the full round gradient of a class function of $U$. The gauge and flat symmetries are exact.

Put $d=1/4$, $v_0=\arcsin d$, $q=\sin(v_0/4)$, and let $p(t)=t+A t^2+B t^3$ interpolate $\arcsin t$ in value and derivative at $0,d$. Write $f(u)=q p(\sin u)$, and define the two positive terms and the spatial factor by
$$
 h(u)=e^{\beta f(u)}+e^{\beta f(-u)},\quad
 M^2=h/(Kh),\quad Z=\int h Kh .
$$
Here and below $K$ uses the four active links, with unnormalized exponential, and $Z$ is a scalar integral, not a heat trace. This makes $\sqrt{h Kh/Z}$ the unit Perron function with eigenvalue one, so the stationary pair is **exactly** $h(x)K(x,y)h(y)dx\,dy/Z$. Unused links just multiply the unreduced top by their Haar integrals. The even $h$ gives symmetry $u\mapsto-u$ by flipping one link on both slices. The mark $F=\operatorname{sign}u$ is centered, bounded and physical. For $g_j=P^j F/\|P^j F\|$ we claim, uniformly over every integer $j\ge0$ and each of the four links,
$$
 \|\nabla^2\log M\|_\infty\le C\beta,\quad
 0<1-\|Pg_j\|^2\le e^{-c\beta},\quad
 \|\nabla_i Pg_j\|^2\ge c\beta^{3/2}(1-\|Pg_j\|^2)                 \tag{5}
$$
for all sufficiently large $\beta$. This would defeat an $O(\beta)$ endpoint gradient price based on the crossing, locality, symmetries and spatial Hessian alone, including its summed form over any positive number of steps.

### Geometry of the integral

Put $D(w)=4\cos(w/4)$. For fixed $x$ and target latitude $v$ of the new product, the maximum crossing exponent divided by $\beta$ is $D(u-v)$. In fact $U(y)=U(x)R_1\cdots R_4$ with $R_i$ the increments $x_i^{-1}y_i$ conjugated by the fixed suffix of $x$. Their real parts are unchanged. Their lengths sum to at least the spherical distance of the products, at least $|u-v|$. Decrease lengths to this last sum and average them in pairs, which increases the sum of cosines when the sum is at most $\pi$. Equality is attained by using a common fourth root along the meridian. Away from antipodes and polar ambiguity the maximizer is unique by equality in the triangle inequality and equal lengths.

For $u\ge0$ maximize $f(v)+D(u-v)$ first. Its maximizer is nonnegative by reflection. On $[0,\pi/2]$, $f''\le0.071$ and $D''\le-1/(4\sqrt2)$. Indeed
$$
 A=3(v_0-d)/d^2-(1/\sqrt{1-d^2}-1)/d,\quad
 B=(1/\sqrt{1-d^2}-1)/d^2-2(v_0-d)/d^3,
$$
so $-0.003<A<-0.002$, $0.181<B<0.182$, $q<0.064$, $0.061<qp'<0.10$, $|qp''|<0.071$ on $[-1,1]$. These bounds follow for instance from the positive series for $\arcsin d$ through degree 13 with geometric remainder. The unique maximizing $v_*(u)$ goes from $v_0$ to the pole. It exceeds $u$ off the pole, from $f'(v_*)=\sin((v_*-u)/4)$. In particular the maximum $G(u)$ is increasing with $G(0)=S=qv_0+D(v_0)>4$ and $G'(0)=q$ using the positive branch. At the pole the product is uniquely fixed and all increments are the identity. The negative branch is smaller for $u>0$ by the same reflection comparison, and is the reflected maximum for $u<0$.

The maximizers of the winning branch are uniformly nondegenerate in the twelve $y$ coordinates. The crossing Hessian there is at most $-\cos(\pi/4)I$, while the absolute second derivative of $f(v(y))$ costs at most $4(0.10+0.071)$ times squared speed by differentiating the four factors. This also works for the continuation of each winner slightly beyond $u=0$. Thus its integral has the form
$$
 \beta^{-6} e^{\beta G(u)} a_\beta(x),
$$
where $a_\beta$ is bounded above and below by positive constants with two bounded derivatives in $x$. To see the derivative assertion, take local coordinates centered smoothly at the maximizing point, subtract the maximum and rescale by $\sqrt\beta$. Both of the first two parameter derivatives of the subtracted exponent before rescaling vanish through first order in the centered coordinates. After rescaling all differentiated integrands are bounded by a polynomial times a fixed Gaussian. A smooth cutoff suffices since the remaining integral and its derivatives have a strict exponential deficit on a finite cover. By symmetry the amplitudes near the equator depend only on $u$.

For the Hessian of $\log Kh$, off an equatorial neighborhood one branch wins by a fixed margin. Near zero its two logarithms have half-difference
$$
 z=\tfrac{\beta}2[G(u)-G(-u)]+\tfrac12\log[a_\beta(u)/a_\beta(-u)]
   =\beta q u+O(\beta |u|^3+|u|).
$$
For $h$ the half-difference is $z_0=\beta q(\sin u+B\sin^3 u)$. In the Hessian of either log sum the only potentially larger term than $O(\beta)$ is $(z')^2\operatorname{sech}^2 z$ times $du\otimes du$, or its counterpart. The two terms differ by $O(\beta)$ uniformly by $z',z_0'=\beta q+O(\beta u^2+1)$, the displayed remainders, and exponential decay at $\beta |u|\gg1$. This proves the spatial Hessian assertion on the full raw links.

## 4. Opposite signs and rare transitions

Write $\mathcal E(g)=\langle g,(I-P)g\rangle$. We have
$$
 \mathcal E(F)\le C\beta^{-13/2}e^{\beta S}/Z,\qquad
 Z\ge e^{\beta(S+c)}.                                             \tag{6}
$$
For the latter, take both products near the same pole and corresponding links close, using $2f(\pi/2)+4>S$. For the former, $\mathcal E(F)$ is twice the probability of opposite signs. If their latitudes are $u,-v$, with $u,v\ge0$, the exponent is at most
$$
 f(u)+f(v)+D(u+v)\le q(u+v)+D(u+v)\le S .
$$
Indeed the cubic interpolation error $\arcsin t-p(t)$ equals $t^2(t-d)^2$ times the positive fourth derivative at an intermediate point divided by $24$, for $0<t<1$ distinct from $d$. At $1$ strictness follows from the coefficients. It has strictly positive quadratic coefficients at both zeros by $A<0$ and $d/(1-d^2)^{3/2}>2A+6Bd$ at $d$. The last scalar maximum requires $u+v=v_0$. Hence equality occurs only at $(0,v_0)$ or $(v_0,0)$, with quadratic deficit in both coordinates. Reduce $x$ by symmetry to its one latitude, of Haar density $(2/\pi)\cos^2 u$. At either equality point, for fixed $u$ the smooth upper exponent $f(u)+f(-v(y))+x\cdot y$ (here $v(y)$ denotes the **signed** new latitude) has a stationary, strictly negative Hessian in $y$ as in §3.

For precision on the boundary, for $u$ near either equality point and $-v(y)$ near its corresponding nonnegative latitude, the smooth exponent extended across that endpoint is strictly concave in a fixed $y$ chart with Hessian $\le-cI$. Its maximum over the allowed chart is at most $S-c'|u-u_*|^2$ by the latitude bound. Use coordinates including $v(y)$ as the first coordinate so the sign constraint is a half-space. This preserves strict concavity locally since the full $y$ gradient vanishes at the equality point. The first variation inequality at the constrained maximum gives a Gaussian bound relative to that maximum. Integration thus costs $\beta^{-6}$ in $y$, then $\beta^{-1/2}$ in $u$. All other regions have a fixed deficit. This gives (6).

## 5. The derivative persists at arbitrarily late waits

We first bound the variance inside each sign. On class functions the transition reduces exactly to the latitude chain, by the suffix conjugation above and conjugacy of products. Restrict it to $u\ge0$ by holding in place on attempts to leave. Its stationary law is the corresponding conditional law by detailed balance. Its gap is at least $\exp[-C\log^2\beta]$ for large $\beta$.

Here is a direct proof. The stationary-point equation and $qp'\ge0.061$ give $v_*(u)-u\ge c(\pi/2-v_*(u))$. At each step the probability of landing within $1/\beta$ of $v_*(u)$ is at least $c\beta^{-12}$ uniformly. Use a raw ball of radius $1/(5\beta)$ about the maximizer in the twelve variables, bounded exponent derivatives, and the bound $2e^{\beta G(u)}$ on the denominator. Product distance changes by at most the sum of link distances. In $k=O(\log\beta)$ consecutive successful steps every start enters the cap $\pi/2-u\le C/\beta$. From that cap all next latitude laws dominate $c\beta^{-12}$ times a common probability. Indeed fix a common representative of the pole with all four links equal to the identity, and representatives of the cap with only the fourth link moved by distance at most $C/\beta$. The same raw ball of radius $1/(5\beta)$ about the pole representative has density bounded below by a constant, since the exponent there is within $O(1/\beta)$ of the maximum in units of $\beta$. Use its normalized pushforward. This gives a common minorization of mass $\epsilon\ge\exp[-C\log^2\beta]$ for the $(k+1)$-step restriction. Integrating the squared difference against the initial stationary law and this common component bounds its Dirichlet form below by $\epsilon/2$ times variance. The one-step form loses at most a factor $k+1$ by $1-t^{k+1}\le(k+1)(1-t)$ for $-1\le t\le1$. Reflect for the other sign.

By positivity and decreasing spectral reweighting of $1-t$, $\mathcal E(g_j)\le\mathcal E(F)$ for every $j$, and $\langle F,g_j\rangle>0$. All $g_j$ are odd. Their distance squared to the two conditional means is at most $e^{C\log^2\beta}\mathcal E(F)$ by the restricted gaps, since within-sign costs are a subset of the full cost. Those means form a positive multiple of $F$. Unit normalization now gives
$$
 \|g_j-F\|^2\le 2e^{C\log^2\beta}\mathcal E(F).
$$
In fact this tiny error remains small even under every one-step row. The lower bound $Kh\ge c\beta^{-6}e^{\beta S}$ from §3 gives
$$
 \sup_{x,y}\frac{dP(x,\cdot)}{d\pi}(y)
 \le C Z\beta^{12}e^{\beta(4-2S)}.
$$
Multiply by (6) and use $S>4$. Thus $P[(g_j-F)^2](x)\le e^{-c\beta}$ uniformly, and the derivative of $P(g_j-F)$ is exponentially small by the conditional covariance formula.

For $|u|\le1/\beta$ the two maxima of the separate integrals stay on opposite sides a fixed distance from the equator. Hence $PF=\tanh z+O(e^{-c\beta})$ there also in first derivative, since wrong-sign integrals and their derivatives pay a fixed exponential deficit. Consequently $|\partial_u Pg_j|\ge c\beta$. This strip has $\pi$ mass at least $c\beta^{-7}e^{\beta S}/Z$ by §3. Squaring the derivative and integrating gives $c\beta^{-5}e^{\beta S}/Z$, while $1-\|Pg_j\|^2\le 2\mathcal E(F)$. This proves (5), including arbitrarily late waits and arbitrarily small pre-normalization. For example $a=1/\beta$ gives a static limiting sign by (6) and $1-t^k\le k(1-t)$. The model retains the actual Wilson temporal kernel, but the spatial term was chosen to enforce a second well. In the isotropic theory this second well is **not** supplied.

## Scope, sources and tests

The restricted-chain idea was compared with Seungjae Son, [Rapid convergence of tempering chains to multimodal Gibbs measures](https://arxiv.org/pdf/2604.04823), Assumptions 2.1–2.3, Definition 2.7, Lemmas 2.8–2.9 and §4.1, (4.4)–(4.6). The argument there at low temperature uses a perturbed Lyapunov estimate, small-ball comparison and bounded change of potential for a torus Metropolis walk with step at most a constant times squared temperature. Its two nondegenerate minima, unique index-one saddle at the barrier and basin assumptions do not supply estimates on the Wilson law. Only the idea of rejecting exits and measuring relaxation inside each well is used. The actual sign restriction, minorization and late-wait estimates are proved above. The search on 17 December 2026 covered conditional Fisher metric, Witten Laplacian Wilson, reverse Brascamp–Lieb, Schrödinger bridge Poincaré, semiconvex Wilson transfer, von Mises–Fisher gradient and quaternion slow gradient on main and in open PRs with no relevant hit. Compared [KB27](kinetic27.md), [KT28](kinetic28.md), SG34, [OA41](oa41.md), [OB41](ob41.md), OM42 and [RF42](rare42.md). Targeted literature searches included integrated gradient estimates, localization and low-temperature metastability. No priority or independent review claim.

The [diagnostic](outside43.py) checks scalar geometry and the power cost, a finite matrix estimate and gapped, soft and small-overlap static controls. A genuine small-overlap static sector survives the sign normalization in §5 or the spectral tilting in §2 even when hidden at early times. The [log](OUTSIDE43.txt) also gives two grids of Haar quadrature for the **changed** plaquette. The zonal single-link convolution at latitudes $u,v$ integrates $e^{\beta(\sin u\sin v+\cos u\cos v\, t-1)}$ over uniform $t\in[-1,1]$. Four compositions give the reduced crossing by the independent Haar increments, up to a common scalar. The code differentiates the outermost convolution analytically. Grid differences measure sensitivity only. In particular these moderate values of $\beta$ cannot certify the asymptotic power or the uniform Laplace estimates. No iid Wilson sampler, continuum construction, vacuum selection or positive physical edge is obtained. A next test is to bound the bridge mean of the score covariance **on paths carrying the squared neighbor difference** by order $\beta$ using the actual spatial action. The example precludes relying on its Hessian size alone.
