# FR62. The local Wilson force in the pressure at doubled period

18 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-lead62. Same-family working arguments on the supplied lattice action. No empirical assumption, independent verification, formal standing or continuum construction.

The normalized log heat per spatial site admits a test by **one nonnegative squared difference at a random spatial link**. The force uses just the six incident plaquettes. Its two conditional means still require integration over the entire circle. The exact weight of the observations is important even at very small heat density. The change of law below makes the conditional copies independent and gives a bound linear in $\beta$ on their total squared force per link. The weak observation tail has an extra factor $\beta^{-2}$ up to wrapping effects. The estimate needed between the endpoints is open.

## 1. Two wirings and one diffusion

Take the ordinary isotropic four-dimensional pure Wilson SU(2) torus, probability Haar, action $\beta\sum_p H_p$, $H_p=1-\tfrac12\operatorname{ReTr}U_p$, $\beta>0$. Use even spatial side $s\ge8$ and even time period $B\ge4$. Let $N=3s^3$, $V=Bs^3$, $T$ the full symmetric transfer with temporal links integrated and spatial half weights,
$$
 R=T/\|T\|,\qquad G_B=\log\operatorname{Tr}R^B,\qquad
 D_B=2G_B-G_{2B}\in[G_B,2G_B].
$$
This uses positivity and the compact Perron top as in [GA30](activation30.md). The same $T$ is used at both periods. With $x,y$ the two opposite complete spatial rows on one period-$B$ path, write
$$
 p_0(x,y)=T^{B/2}(x,y)^2/\operatorname{Tr}T^B,\qquad
 p_t(x,z)=\int p_0(x,y)\prod_e k_t(y_e^{-1}z_e)\,dy .
$$
Here the square is pointwise. The noise is independent round unit-three-sphere heat with generator $\Delta$, one copy on each link, starting at $y$. Noise time $t$ is unrelated to physical time. Use the following normalized laws on $x,x',z,z'$ against Haar:
$$
 P_+=p_t(x,z)p_t(x',z'),\quad P_-=p_t(x',z)p_t(x,z'),\quad
 W_t=\sqrt{P_+P_-}/A(t),\quad A(t)=\int\sqrt{P_+P_-}.
$$
At zero noise the numerator under the integral is the product of four ordinary half-period kernels divided by $(\operatorname{Tr}T^B)^2$. Consequently $A(0)=e^{-D_B}$, and $A(\infty)=1$ since the observations become independent Haar. At $t>0$ taking a square root **after** the observation is essential. In particular the four factors cannot be replaced by a single longer Wilson path with an extra noise on it.

Write $b_e(x,z)$ for the three coordinates of $\nabla_{z_e}\log p_t(x,z)$ in a fixed invariant orthonormal frame. Equivalently this is the mean of
$$
 L_e=\nabla_{y_e}\left(-\beta\sum_{p\ni e}H_p\right),\qquad |L_e|\le6\beta
$$
on a whole original circle conditional on $x,z$. Indeed left multiplication of $z_e$ can be moved to the integration variable $y_e$ by Haar invariance. This also works with $y=z$ at zero noise. Define $d(t)$ by drawing a uniform spatial edge $e$ independently:
$$
 \boxed{\quad d(t)=\tfrac12 E_{W_t,e}|b_e(x,z)-b_e(x',z)|^2,
 \qquad D_B=N\int_0^\infty d(t)\,dt .\quad}                         \tag{1}
$$

In fact $P_\pm$ both evolve by the Laplacian in $z,z'$. For two positive heat solutions $a,b$ integration by parts gives
$$
 \partial_t\int\sqrt{ab}=\tfrac14\int\sqrt{ab}\,|\nabla\log a-\nabla\log b|^2 .
$$
Expand $\Delta a/a=\Delta\log a+|\nabla\log a|^2$ and integrate the two Laplacians of logs. The two observations give equal terms, hence $\partial_t\log A=N d(t)$. Smoothness, strict positivity on the finite compact space and the endpoint identities justify integration. The complete rows and true Perron normalization make this a simultaneous statement about the full spectrum.

## 2. Two Wilson bounds

For every $t\ge0$,
$$
  d(t)\le \frac{3}{t+1/(12\beta)} .                                  \tag{2}
$$
Conditioned on $z,z'$, the two hidden rows $x,x'$ under $W_t$ are independent with common density proportional to $\sqrt{p_t(x,z)p_t(x,z')}$. Thus the expected squared difference of scores is at most the expected squared sum, including the sum over all spatial links. With $u_x=\log p_t(x,z)$, integration by parts in $z$ gives
$$
 N d(t)\le\tfrac12 E_{W_t}|\nabla u_x+\nabla u_{x'}|^2
        =-E_{W_t}(\Delta u_x+\Delta u_{x'}).
$$
At $t=0$, $\Delta u_x\ge-18\beta N$. Indeed the logarithm of an integral has the averaged second derivative of its log integrand plus a covariance, and each of the six touching half traces per link is a linear function on the sphere of eigenvalue $-3$. For $q=\Delta u_x$ differentiate $\partial_t u_x=\Delta u_x+|\nabla u_x|^2$. Commuting covariant derivatives as in [MA61 §5](match61.md), with Ricci equal to 2 in the unit metric, gives
$$
 (\partial_t-\Delta-2\nabla u_x\cdot\nabla)q
  =2|\nabla^2 u_x|^2+2\operatorname{Ric}(\nabla u_x,\nabla u_x)
  \ge 2q^2/(3N).
$$
At a spatial minimum compare with the scalar solution from $-18\beta N$, namely $-3N/[2(t+1/(12\beta))]$. One can compare first with a strictly lower subsolution on any finite interval. This proves (2). Without the common conditional law of the two rows, passing from a difference to a sum this way is invalid.

For absolute $C,c,t_0>0$, $t\ge t_0$, the following estimates hold:
$$
 \begin{split}
 d(t)&\le C e^{-24t} &&(\beta>0),\\
 d(t)&\le C e^{-24t}(\beta^{-2}+e^{-cs}) &&(\beta\ge2).
 \end{split}                                                       \tag{3}
$$

**First bound.** In a fixed row orbit $v$ average over independent Haar vertex gauges $g_i$ in
$$
 M_v(z)=\int\prod_{e=ij} k_t((g_i v_e g_j^{-1})^{-1} z_e)\,dg .
$$
The kernels differ from one by $O(r)$, $r=e^{-3t}$, also in any fixed positive derivative order. Indeed the spherical expansion is $\sum_{l\ge0}(l+1)e^{-l(l+2)t}\chi_{l+1}$, with $\chi_j$ the character of dimension $j$. This follows by decomposing into restrictions of homogeneous harmonic polynomials, or the SU(2) matrix coefficients. The radial Laplacian on the unit sphere gives eigenvalue $-l(l+2)$, and a fixed number of derivatives on the degree-$l$ tensor representation costs at most a polynomial in $l$.

For a score at edge $e$ hold every vertex gauge outside graph distance two from its two endpoints fixed. Expand only incident factors of this finite neighborhood as $1+(k_t-1)$. In a differentiated term with at most three active edges counting $e$, its component is a tree since there is no shorter cycle than four. A leaf in the neighborhood integrates a centered factor or a derivative to zero. Every surviving term has at least four factors of size $O(r)$, and the integral of the undifferentiated local product is bounded below by a constant. After averaging the exterior, $|\nabla_e\log M_v|\le C r^4$. Separate row gauge symmetry makes $p_t(x,z)$ a mixture of these orbit densities times the first marginal, so the same estimate holds on the true posterior. This already gives the first inequality of (3).

**Using curvature.** Here are the details of the extra saving, adapting the two-copy estimate of [PE62 §2](period62.md) to compact heat. For deterministic $v$, the pointwise bound is
$$
 |\nabla_e\log M_v-\nabla_e\log M_{\mathbf1}|
 \le C r^4\left(e^{-cs}+\sum_p e^{-c\operatorname{dist}(e,p)} H_p(v)\right),    \tag{4}
$$
where $p$ runs over spatial plaquettes. Use the gauge of shortest paths rooted at the initial vertex of $e$, and interpolate the resulting pins by $\exp(\rho A_f)$ from the identity, $|A_f|\le\pi$. In the ball of radius $h<s/8$,
$$
 \max |A_f|^2\le C(h+1)^4\sum_{\operatorname{dist}(e,p)\le C(h+1)} H_p(v).
$$
Indeed the tree paths and one edge form a contractible walk in the lifted lattice. Sort the coordinate steps with $O((h+1)^2)$ neighboring interchanges, cancel inverse steps, and use the group triangle inequality and the squared chord comparison. At $\rho=0$ the first derivative of the score vanishes since conjugating all pins simultaneously preserves the integral, with zero conjugation mean of each $A_f$.

Replace each kernel by $1+a(k_t-1)$, $0\le a\le1$. Through degree three in $a$ the density is one by leaf integration on forests, hence the score vanishes to order four. Apply Taylor with remainder in $\rho$ twice and $a$ four times. To justify the uniform bounds on the remainders, differentiate the log partition in the variables of the score, two pin changes and four changes in $a$. The mixed derivative is a finite sum of joint cumulants of at most seven local log-factor derivatives. This follows inductively since differentiation either changes an entry or appends the log-weight derivative. Expand all edge sums. The product of sup norms costs at most $C r^4$ times the two pin angles. A local entry differentiated $j$ times in $a$ costs $O(r^j)$, also after the indicated spatial derivatives, by the uniform lower bound on each factor.

If the largest distance from $e$ is $h>32$, the normalized cumulant has an additional bound $C e^{-ch}$. Split the entries into two groups at distance at least $h/7-2$ by joining initial vertices at distance less than $h/7$. For two independent gauge samples decompose each factor into a constant $1-Cr$ and a nonnegative remainder bounded by $2Cr$. Conditional on the gauges the indicators of remainder choices are independent. The union in both samples has path probabilities at most $(C' r)^l$ for length $l$ without repeats. On disconnection exchange the samples on the union components meeting the first group, reversing the product of differences used to compute the covariance. Thus any mixed moment differs from its product by at most $C e^{-ch}$, by summing at most $C6^l$ simple paths and taking $t_0$ large. Replacing all mixed moments by products gives zero joint cumulant. The finite moment expansion therefore proves the asserted bound. The number of edge tuples at distance at most $h$ is polynomial in $h+1$. Sum with the tree estimate above and the crude angle bound beyond $s/8$, reducing $c$. This proves (4) uniformly also when the ambient volume is arbitrarily large.

**Paying the tilt.** Write $L(t)=-\log A(t)$. Swapping the two first rows preserves $W_t$ and interchanges the assignments. Hence $D_{\rm KL}(W_t\Vert P_+)=D_{\rm KL}(W_t\Vert P_-)=L(t)$ exactly. Lift $W_t$ with the actual conditional completion of the corresponding two circles given the displayed data in either assignment. This keeps the same relative entropy against that assignment with its full latent variables.

Use the subset estimate of [RC55 §3](rare55.md) with absolute constants as in PE62 §2. Indeed the two-sided ordinary partition bounds of [TT61 §5](tensor61.md) give $\log(\mathcal Z(\beta/2)/\mathcal Z(\beta))\le CV$ for $\beta\ge4$ by cancellation of the common powers and logarithms. For $2\le\beta\le4$ use boundedness of the action per face. Thus the RC55 layer comparison gives $E\exp[(\beta/12)\sum_{p\in D} H_p]\le e^{C|D|}$ for each subset $D$. Since $e^{H^2}-1\le C\beta^{-2}e^{\beta H/12}$ on $[0,2]$, expanding the product over the spatial plaquettes of row $y$ gives
$$
 \log E_{\rm thermal}\exp\left(\sum_p H_p(y)^2\right)\le CN/\beta^2.
$$
Entropy duality bounds the expected sum on the lifted law by $CN/\beta^2+L(t)$.

The score of a mixture is the posterior average of its component scores. At $z$ use this identity with the two separate posterior completions, subtracting the same flat orbit score in each. Apply conditional Jensen, (4), weighted Cauchy and the bounded sum of the spatial exponential weights in each index. This gives
$$
 d(t)\le C e^{-24t}\left(\beta^{-2}+e^{-cs}+L(t)/N\right).
$$
Since $L(t)/N=\int_t^\infty d(v)\,dv$ is decreasing, integrate the bound and absorb its last term by increasing $t_0$. Substitution gives (3). This argument uses the named partition and subset estimates only for the second line. A small unweighted mean of the force on two independent histories would not justify replacing the tilted law.

## 3. A test with no finite-size matching of the thermal torus

At each fixed $\beta$ put
$$
 h_\beta(B)=\limsup_{s\to\infty}\frac{D_B}{s^3},
 \qquad
 g_\beta=\limsup_{B\to\infty}\frac{-\log h_\beta(B)}{B},           \tag{5}
$$
along even sizes and periods, with $-\log0=+\infty$. These are finite-volume inputs before taking any continuum limit. In particular $h_\beta(B)$ is finite by (1)–(3). The pressure at the doubled period needs no Perron vector. The limsup in the second definition asks for just a subsequence of long periods.

On **every** jointly translation-ergodic volume-first Wilson law with the hypotheses of [CR62 §1](critic62.md) and [ET54 §1](tail54.md), the lower edge on the full centered local completion is at least $g_\beta$ in lattice units. To see the discriminating lower directly, let $F$ be a centered bounded real cylinder of raw norm at most one, $|F|\le b$, $b\ge1$, and let $r_E$ be the norm of its reflected vector projected onto lattice energies $[0,E]$. Fix $L$ larger than its support widths. Use CR62 (1) at $u=B/2$, $m=1$, then take spatial volume to infinity first. The grid has $M=\lfloor s/(64L)\rfloor$. It follows for every even $B\ge4$ that
$$
 h_\beta(B)\ \ge\
 \frac{(r_E-\|E(F\mid\mathcal B_L)\|_2)_+^4}{58 b^2(64L)^3}\, e^{-BE} .      \tag{6}
$$
Here $\mathcal B_L$ is the exterior of the radius-$L$ box around the marked origin. By ET54 the conditional norm tends to zero on this law as $L\to\infty$. For any $r_E>0$ fix one $L$ making the coefficient positive, however small. This forces $g_\beta\le E$. Density and complexification give the claim. In particular no lower bound on the overlap of a preselected packet with the slow sector enters. A finite number of nonlocal levels can be invisible to a pressure **density**. Equation (6) only addresses vectors of the specified completion. Ergodicity and the exterior estimate cannot be dropped to infer a simple vacuum from (5).

Here is a bounded local force version of the remaining estimate. Fix $a>0$. Choose a uniform noise time in $[0,a B]$ independently, **then** use the normalized $W_t$ for that time. Let $J_{s,B}$ be half the mean squared difference at one uniform link. Then
$$
  3a B J_{s,B}\le D_B/s^3
  \le 3a B J_{s,B}+C e^{-24aB}(\beta^{-2}+e^{-cs})                 \tag{7}
$$
for $aB\ge t_0$, $\beta\ge2$. For other fixed positive couplings replace the last parentheses by one. One can use just a link at the origin by spatial and orientation symmetry. Thus an upper $\limsup_{s\to\infty}J_{s,B}\le\exp[-(\gamma_\beta-o(1))B]$ on an unbounded sequence of even periods gives $g_\beta\ge\min(\gamma_\beta,24a)$. The **open step** is to prove this for $\gamma_\beta>0$ with $\liminf m_\beta\min(\gamma_\beta,24a)>0$ at an independently matched inverse spacing $m_\beta$. Any fixed strictly positive rate at each coupling would already give the eventual drop of [MA57 §1](match57.md) on an ergodic choice with its other inputs, since $b(j)\le e^{-g_\beta j}$ by raw contraction. It need not suffice for the scaled inequality.

With convergent centered reflected Grams of translated words at fixed physical times on a total matched system and strong continuity, a positive lower limit $g$ of $m_\beta g_\beta$ gives norm factor at most $e^{-g\tau}$ on the entire vacuum complement for each physical increment $\tau>0$, including after any wait. At each cutoff apply the spectral bound to the vector after the wait, pass to the fixed-time limits, then extend by density. The constant spans the time kernel there. This argument assumes totality and does not identify the fields, prove convergence to a nontrivial theory, or prove all ergodic phases agree.

## 4. Replication, checks and decision

For (7) draw $t$ first. At fixed $t$ sample $x,x',z,z'$ by Haar proposals weighted by the square root of four **unnormalized** noisy pair densities. Each unnormalized density $q$ lies in $[e^{-12\beta V},1]$. Indeed, hold the first row fixed, propose the second original row by the independent heat kernels centered at the stated observation, fill all remaining links by Haar, and toss a coin of mean the Wilson weight. Its mean is $q$ and conditioning a success gives a true posterior history. For a coin of mean $\sqrt q$, take a fresh positive integer $K$ of generating function $1-\sqrt{1-v}$ and accept on at least one success in $K$ fresh trials. The coefficients are positive and sum to one. Stopping at the first success takes $1/\sqrt q$ trials in expectation. The product test uses four independent such experiments. Its acceptance is at least $e^{-24\beta V}$.

At the accepted display make two conditionally independent pairs of fresh posterior completions with pins $(x,z),(x',z)$ and let $D_1,D_2$ denote the respective vector force differences. Then $D_1\cdot D_2/2$ is unbiased for the squared-mean test and bounded by $72\beta^2$ in absolute value. Reusing the same pair adds conditional variance. With independent uniform, Haar, heat-kernel and coin draws as primitives, the mean number of full weight evaluations per trial is at most $4e^{30\beta V}+4e^{12\beta V}$. Each evaluation uses $O(V)$ operations. At absolute tolerance $\epsilon$ and error probability $\eta$, $\lceil(72\beta^2)^2/(\eta\epsilon^2)\rceil$ independent repetitions suffice by Chebyshev. This gives no practical or uniform sampling guarantee, especially for exponentially small costs. Drawing a new time at each rejected proposal would tilt the time distribution.

**Adverse checks.** The power 24 in the large-noise bound cannot be improved from gauge invariance alone. On a single square take $\chi$ the fundamental trace of its holonomy under product Haar and the positive PSD half-period kernel $K(x,y)=1+b\chi(x)\chi(y)$ with $0<b<1/4$. It has eigenvalues $1,b$. Its thermal pair is $K^2/(1+b^2)$ pointwise. The heat on four links has rate 12 on $\chi$ and 32 on $\chi^2-1$ by the fundamental and adjoint characters. Thus conditional on $x$ the density of $z$ is
$$
 1+e^{-12t}r_x\chi(z)+e^{-32t}q_x(\chi(z)^2-1),\quad
 r_x=\frac{2b\chi(x)}{1+b^2\chi(x)^2},\quad q_x=\frac{b^2\chi(x)^2}{1+b^2\chi(x)^2}.
$$
Expand the affinity between two such conditionals to second order, square it and average over independent $x,x'$ of marginal $(1+b^2\chi^2)/(1+b^2)$. Since $\int\chi^2=1$, $1-A(t)\sim\tfrac12\operatorname{Var}(r_x)e^{-24t}$ with positive coefficient. The expansion is uniform by boundedness. This is a control outside Wilson theory.

For the nonzero massless Bose oscillators in [GA30](activation30.md), a mode with $z=e^{-B|p|}$ contributes $\log[(1+z)/(1-z)]$ to $D_B$. Already momenta with $1/(2B)\le |p|\le 1/B$ give a positive multiple of $B^{-3}$ in the spatial density, ruling out every exponential upper. A massive dispersion $\sqrt{g^2+|p|^2}$ gives density $O_\epsilon(B^{-3}e^{-B(g-\epsilon)})$ by the linear lower $g-\epsilon+c_\epsilon|p|$ and geometric sums. A separate collapsing two-level factor can add at most $\log2$ to $D_B$ yet its normalized vector has a unit limiting increment ratio. The density alone misses this addition. A persistent local factor contradicts (6) under its assumptions. This distinguishes the claim about a total matched completion from arbitrary enlargements.

**Decision.** Pursue (7) on the true normalized tilt or [PE62 (2)](period62.md) on its independent Gaussian histories. The first removes the need for a uniform exterior rate in the fixed-coupling-first test. The second avoids sampling the geometric mean directly. The weak-observation estimates separate off one end of the precision range but do not give decay at bounded noise. Reject a proof based on the endpoint power 24 alone. The square example attains that power without supplying any relation between physical period and the size of the leading coefficient. Next compare the conditional six-plaquette force on two independent interiors at the same display over the whole interval in (7), preserving the true weight even for rare pins.

See [force62.py](force62.py) and [output](FORCE62.txt) for the square and spectral controls. The arguments use [AR60](array60.md), CR62, TT61, RC55 and the PE62 localization calculation. A same-family reader examined the two-score derivative and the gauge cancellation and supplied the square control. Searches on the default branch and open PRs for “Wilson pressure density” and “Wilson thermal entropy” yielded no matching estimate. The returned [#10124](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10124) concerns Born statistics. Literature screening for rigorous Wilson finite-temperature estimates supplied no outside theorem used here. No novelty inference or claim about general gauge groups.
