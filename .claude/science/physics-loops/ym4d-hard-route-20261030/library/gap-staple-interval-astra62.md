# Repo search

Research note for FINISH row 1945 at `05d492726`. The target-specific prior note is absent. The lead's 8 November search covered main and PRs 10114, 10133, 10134 and 10141. Its mass-gap hit on the soft route concerns a plaquette correlation at one time step. The present question concerns the signed difference of two Wilson staple laws over an interval of couplings. Row 1941 supplies the identity and the strong-coupling endpoint. The assigned row asks for the rest. [Repo search record](prior/repo-search-2026-11-08.md)

CITED. On main at `8b11ae2bb`, Theorem D(f) in `research/mass-gap/library/gap-crux-restate.md` gives the integral of the plaquette-mean difference at enlargement factor two. On PR 10114, the soft route's `MASS_GAP_LOCAL_BLOCK_ASTRA.md` 106–149 concerns one positive-time step, and `MASS_GAP_TARGET.md` 79–109 lists the missing large-time estimate. I also searched the mass-gap and YM4D research directories and the soft-route agent directory on main and the four PR heads for the cubic seed and the six-staple comparison. No matching supplier appeared there. The open registry has no competing entry for this interval. [Open registry](open-registry.md)

CITED. Grok's PR 10133, `MASS_GAP_CW_CROSSOVER_ATTACK.md` 129–149, gives the 18 links and their conditional sphere law. The Opus plaquette cover and its exact Haar integration already give the product of radial factors used below. The earlier block-step calculations also replace individual plaquette weights by finite polynomials of degree $O(K)$ with vanishing two-volume error. The new degree estimate below concerns the sharp cutoff for the radial factors and for the response on the whole interval. [Cover integration](gap-blockstep-astra62.md) · [Prior two-volume approximation, (18)–(19)](gap-blockstep3-astra62.md)

CITED. Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, define the finite Wilson integral at outline lines 242–278. They explain the separate spectral requirement at 588–599 and 31871–31882. CA-I 2697–2713 explicitly lists “a mass gap” among the conclusions omitted. In CA-I 56419–56429, the conditional first-passage result takes Bałaban's one-step theorem as input. The outline locators are chunks 01, 03 and 29 and their obligations. The CA-I locator is CA 4.12–4.19 chunk 11. Both source texts are at revision `31a47c543775`. [Outline index](sa-index/README.md) · [CA-I index](sa-index/ca-4.12-4.19/README.md)

CITED. The band ledger distinguishes estimates at a fixed bare coupling from estimates along the calibrated sequence. The SU(2) ladder records the row-1854 endpoint. Row 1941 §6 already explains how the same period fold uses row 1889’s written planar bound through $52021/100000$. These results pay that fixed part of the interval under their stated block hypotheses. [Band ledger](gap-band-ledger-opus.md) · [SU(2) ladder](ladders/SU2.md) · [Period fold](gap-crux-solve-astra62.md) · [Planar comparison](gap-strong-planar-astra62.md)

## Estimate and remaining question

**PROVED by hand.** Equation (7b) gives an equivalent test for (CUB-SEED). It asks whether an explicit positive rational ratio on sides $N,2N$ has lower limit strictly below $5042/5041$ at some fixed physical side. The ratio uses $O(\log N)$ degrees per star. For the signed integral itself the finite sum of integer tails has error $O(\beta_K^{-3/2})$, and the polynomial pressure in (7) has error $O(\beta_K^{-1/2})$. Equations (10a)–(10b) pay strips at both ends of the original radius interval. Equations (12)–(13) show how large a box a coupling must resample if its exterior fields start independently.

**OPEN.** Put $B=b_*$, the row-1854 endpoint. For fixed physical side $n_0$, enlargement $q$, and calibrated cutoff $\beta_K$, let $I_q=d_q(N;\beta_K)-d_q(N;B)$. The required upper bound is $I_q\le T_q-d_q(N;B)$ on infinitely many of the witness cutoffs, with $T_q=(q-1)/(81q^4)$. Row 1941 gives a positive lower bound for the defect. Equation (15) locates it in the retained radii. An upper bound there that meets the budget remains open.

## The one-link check

**PROVED by hand.** Use normalized Haar measure. Write $x_p=\tfrac12\operatorname{Re}\operatorname{tr}U_p$ and $Z_n(s)=\int\exp[-s\sum_p(1-x_p)]\,dU$ on the periodic cube of side $n\ge 4$. Hold out one link $u$. Orient each of its six three-link paths $v_i$ from the same initial to final site as $u$. In unit quaternion coordinates the six traces are $u\cdot v_i$. Put $R=|\sum_i v_i|$. The conditional density of $u$ is proportional to $\exp(s\,u\cdot\sum_i v_i)$. Haar measure is uniform on the unit three-sphere since left quaternion multiplication is orthogonal and transitive. Spherical coordinates give the first-coordinate density proportional to $\sqrt{1-t^2}$ on $[-1,1]$. Thus the conditional mean of the sum of the six traces is $h_s(R)=R A(sR)$, where $A(x)$ is the mean of $t$ under the tilt $e^{xt}$ of this density. This includes $R=0$.

$A(0)=0$ by symmetry and $A'(x)=\operatorname{Var}_x(t)\ge0$ by differentiation on compact support. Hence $h_s'(r)=A(x)+xA'(x)\ge0$, where $x=sr$. For the upper bound let $u=1-t$. Its density $w(u)$ is proportional to $e^{-xu}\sqrt{u(2-u)}$ on $(0,2)$. It satisfies $(uw)'/w=3/2-xu-u/[2(2-u)]$. Multiply by $u-\mathbb E_x u$ and integrate. Both boundary terms vanish and the endpoint singularity is integrable. Integration by parts gives the exact slope deficit
$$
 1-h_s'(r)=\mathbb E_x u-x\operatorname{Var}_x(u)
     =\tfrac12\operatorname{Cov}_x\!\left(u,\frac{u}{2-u}\right)>0 .
$$
To see positivity, take an independent copy. Then twice the covariance is the mean product of the two differences of these strictly increasing functions. This includes $x=0$. It checks (8) of row 1941 without a Bessel estimate.

Set $F_n=\log Z_n$, $d_q(N;s)=F_N(s)-q^{-4}F_{qN}(s)$, and $H_{n,s}(r)=\Pr_{n,s}(R>r)$. There are $6n^4$ plaquettes. Symmetry and the conditional mean give $F_n'(s)/n^4=-6+\mathbb E_{n,s}h_s(R)$. Finite normalized Haar mass and bounded action justify this derivative. Since $h_s(0)=0$, the fundamental theorem of calculus and Fubini give $\mathbb E h_s(R)=\int_0^6 h_s'(r) H_{n,s}(r)\,dr$, including laws with atoms. Subtract the derivatives. For $0\le B\le\beta$ the result is

$$
 d_q(N;\beta)-d_q(N;B)
 = N^4\int_B^\beta\int_0^6 h_s'(r)
       [H_{N,s}(r)-H_{qN,s}(r)]\,dr\,ds . \tag{1}
$$

$F_n(0)=0$, which recovers (9) of row 1941. The Lean definition is $q^4d_q$. Its bound on $d_q$ is $T_q=(q-1)/(81q^4)$ at $N=n_0L^{K_j}$ for one fixed even $n_0>0$, one fixed $q\ge256$, and infinitely many of the selected $j$. [CubicSeed.lean](../ym4d-term/GapChain/CubicSeed.lean)

## A paid part on the whole coupling interval

**PROVED by hand.** The response in (1) has a positive expansion in a local integer $D$. Its high degrees can be removed on the *whole* interval $[B,\beta_K]$, where $B=b_*>0$. The sharp leading cutoff for bounding the two discarded marginal contributions separately is $v_*\beta_K$, with $v_*>3$ the unique solution of

$$
 I(v_*)=\gamma,\qquad I(v)=2v\log(v/3)-2v+6,\qquad
 \gamma=12\pi^2/11 . \tag{2}
$$

The cited calibration gives $4\log N/\beta_K\to\gamma$ for fixed $n_0$. It follows from $\beta_K/(K\log L)\to11/(3\pi^2)$ and $N=n_0L^K$. The argument also gives a finite-size choice that works at this leading coefficient. [Calibrated slope](../lean/gapchain/GapChain/PurIo.lean)

**The expansion.** Write $z(x)=\int e^{xt}\,d\sigma(t)$ for the normalized one-coordinate law on the three-sphere. The even moments obey $M_0=1$ and $M_{2k}/M_{2k-2}=(2k-1)/(2k+2)$. To see the recurrence, integrate the derivative of $t^{2k-1}(1-t^2)^{3/2}$ between $-1$ and $1$. Odd moments vanish. Expand the exponential on compact support to get
$$
 z(x)=\sum_{k\ge0}a_k(x),\qquad
 a_k(x)=\frac{(x/2)^{2k}}{k!(k+1)!}.
$$
Draw the exterior from its **actual Wilson marginal** and, given $R$, give $D=k$ probability $a_k(sR)/z(sR)$. This is an auxiliary integer at one link. Its law on the side-$n$ cube is denoted by $P_{n,s}$. Termwise differentiation gives $2\mathbb E(D\mid R)=s h_s(R)$. At $R=0$ take $D=0$. Define
$$
 L_m=2N^4\int_B^\beta \frac1s\sum_{k=1}^m
       [P_{N,s}(D\ge k)-P_{qN,s}(D\ge k)]\,ds,\qquad
 E_n(m)=2N^4\int_B^\beta \mathbb E_{n,s}(D-m)_+\,\frac{ds}{s}.
$$
The multiplier in both $E_n$ is the smaller volume $N^4$. Summing tails of a nonnegative integer gives the exact remainder $I_q-L_m=E_N(m)-E_{qN}(m)$, where $I_q$ is the right side of (1). Thus $\lvert I_q-L_m\rvert\le\max(E_N,E_{qN})$.

**Finite-size upper bound.** For $t>0$, put $a=6(e^{t/2}-1)$. The conditional exponential moment is $z(sR e^{t/2})/z(sR)$. Since $(\log z)'=A\le1$ and $R\le6$, it is at most $e^{as}$. Apply Markov's inequality at each $k>m$ and sum the geometric series. For $\beta\ge2B$ this gives, in either volume,
$$
 E_n(m)\le\frac{2 N^4 e^{-t(m+1)+a\beta}}{1-e^{-t}}
 \left[e^{-a\beta/2}\log\frac{\beta}{2B}+\frac{2}{a\beta}\right]. \tag{3}
$$
Indeed, split the integral of $e^{a(s-\beta)}/s$ at $\beta/2$. This bound holds for *every* pair of torus laws in (1) since its only input after the conditional expansion is the cap on $R$.

For each $N>1$ choose $v_N>3$ from $\beta I(v_N)=4\log N$. Existence and uniqueness follow from $I(3)=0$, $I'(v)=2\log(v/3)>0$ above three, and $I(v)\to\infty$. Take $t=2\log(v_N/3)$ and $m=\lceil v_N\beta\rceil$. Then $tv_N-a=I(v_N)$, and $N^4 e^{-tm+a\beta}\le1$. At calibrated cutoffs $v_N\to v_*$ and $a,t$ stay bounded away from zero. Therefore **$|I_q-L_m|=O(1/\beta_K)$, uniformly in all integers $q\ge2$**. With a fixed $v>v_*$ and $m=\lceil v\beta_K\rceil$ the error decays exponentially in $\beta_K$. These are upper bounds at the scale of the cubic test, without a hypothesis on a coupling between the two exterior fields.

**Why a smaller leading cutoff loses the unsigned estimate.** First, $R\to6$ in probability as $s\to\infty$, uniformly over cube sides $n\ge4$. To prove this, fix any $\eta>0$. Choose a neighborhood of the identity of Haar mass $p_\eta>0$ so that four links there, or their inverses, make a plaquette of action at most $\eta$. Restrict all $4n^4$ links to it to get $n^{-4}\log Z_n(s)\ge4\log p_\eta-6s\eta$. The mean action decreases with $s$ since its derivative is minus its variance. Hence the one-plaquette mean obeys
$$
 0\le\mathbb E_{n,s}(1-x_p)\le-\frac{\log Z_n(s)}{6sn^4}
 \le \eta-\frac{2\log p_\eta}{3s}.
$$
Since $u\cdot\sum_i v_i\le R$, one has $6-R\le\sum_{p\ni u}(1-x_p)$ pointwise. Hence Markov's inequality and then $\eta\downarrow0$ give the claim.

Fix $v\ge3$ and let $m=\lceil v\beta\rceil$, $k=m+1$. In either volume take $s\in[\beta-1,\beta]$ and $R\ge6-\delta$ for fixed $0<\delta<6$. This event eventually has probability at least $1/2$ uniformly. Conditional on it the point probability at $k$ is at least
$$
 \frac{[((\beta-1)(6-\delta))/2]^{2k}}{k!(k+1)!}\, e^{-6\beta}.
$$
This uses $z(sR)\le e^{6\beta}$. For integer $k\ge1$, bounding $\sum_{\ell=1}^k\log\ell$ between $\int_1^k\log x\,dx$ and that integral plus $\log k$ gives $\log k!=k\log k-k+O(\log(2+k))$. The one-unit coupling interval and the factor $1/s$ have zero logarithmic rate. Divide by $\beta$, take the lower limit, then let $\delta\downarrow0$. The lower rate of $E_n(m)/N^4$ is at least $-I(v)$. For $v>3$, (3) with $t=2\log(v/3)$ gives the matching upper rate. At $v=3$ use $2\mathbb E D/s=\mathbb E h_s(R)\le6$. For $0\le v<3$ monotonicity in $m$ gives the same zero rate as at three. In particular, for every fixed $3<v<v_*$,
$$
 \lim_{K}\frac{\log E_n(\lceil v\beta_K\rceil)}{\beta_K}
     =\gamma-I(v)>0,\qquad n=N\ \hbox{or}\ qN . \tag{4}
$$
This proves sharpness for discarding positive remainders in the two volumes separately. Their **difference** can be much smaller. Earlier work with powers of a Wilson weight fixes residues of the total degree on packets on a time cut. Here $D$ is the half-degree of the exact conditional normalization of one six-staple star. Equations (3) and (4) price its tail against $N^4$ on the moving interval. [Earlier packet degrees](gap-solve41-astra62.md)

## How closely a positive-cost coupling must match

**PROVED by hand.** Work on $[B,\beta]$, $B=b_*$, and write
$$
 W=\log[(1+\beta)/(1+B)],\qquad
 d\omega(s)=\frac{ds}{W(1+s)}.
$$
For each $s$ take any measurable coupling of the two staple lengths. Write $I_s$ for their mutual information in nats, the relative entropy of this joint law with respect to the product of its marginals. Define $X=h_s(R_N)$, $Y=h_s(R_{qN})$ and $P=N^4\int_B^\beta\mathbb E(X-Y)_+\,ds$. Then there is a finite constant $C_B$ independent of $s,N,q$ such that
$$
 P\ \ge\ \frac{d_q(N;\beta)-d_q(N;B)}2
       +\frac{N^4}{4e C_B}\int_B^\beta e^{-I_s}\frac{ds}{1+s}. \tag{5}
$$
Row 1941’s $J_q$ is the minimum of $\mathbb E(R_N-R_{qN})_+$ over couplings, attained by common quantiles as proved below. The same lower bound in (5) holds for each coupling’s cost using the raw lengths, since $h_s$ is increasing and 1-Lipschitz. In particular any coupling paying a fixed positive budget on the remaining interval must have
$$
 \int I_s\,d\omega(s)\ \ge\ 4\log N+\log W-O_B(1). \tag{6}
$$
The additive constant in (6) also depends on the budget. For independent samples (5) charges order at least $N^4 W$ on the whole remaining interval. A shared discrete label followed by conditionally independent draws needs at least the entropy in (6), averaged with this same weight.

**The density estimate.** A coordinate of a tilted unit quaternion with tilt vector of norm $x$ has a density bounded by $4e(1+x)$, for *any* observed axis. To see this, take a two-plane containing the axis and the tilt. The projection of uniform measure on $S^3$ is uniform on its unit disk. Indeed the parametrization $(t,z,\sqrt{1-t^2-z^2}\cos\phi,\sqrt{1-t^2-z^2}\sin\phi)$ has surface element $dt\,dz\,d\phi$ off its null boundary. The projected weight is thus proportional to an exponential of a linear function of gradient norm $x$. For a vertical chord at $t$, choose the end $(1,0)$ or $(-1,0)$ at horizontal distance at least one. Contract the chord towards that end by a fraction $\lambda$ for $0\le\lambda\le1/[2(1+x)]$. Each image is in the disk, has at least half the original length, and its weight per unit length is at least $e^{-1}$ times the original at corresponding points. Its horizontal coordinate moves at speed at least one. Integration over $\lambda$ gives disk mass at least the weighted chord length divided by $4e(1+x)$. Normalization proves the bound.

Each of the six oriented paths has a private link parallel to the held-out link. It occurs in no other path on a side-$n$ cube, $n\ge4$. Hold all links except this private link fixed. Its conditional Wilson tilt has norm at most $6s$. Multiplication by the two fixed connectors, and inversion if needed, preserve the quaternion sphere and carry a linear tilt to a linear tilt. Write $w_i=\sum_{j\ne i}v_j$. If $|w_i|\ge1$, the variable $R$ satisfies $R^2=|w_i|^2+1+2|w_i|t$. Changing variables in the chord estimate bounds its conditional density by $4e(1+6s) r/|w_i|$ at $r$. At least one of these six conditions holds at every configuration, since $\sum_i|w_i|^2=4R^2+6$. For each $i$ its condition is fixed by the links held in its own conditioning. A union bound therefore gives
$$
 f_{R,n,s}(r)\le 24e(1+6s)r,\qquad 0<r<6 .
$$
The argument also rules out endpoint atoms. On $[0,1]$ the continuous function $A'$ has a positive minimum because every tilted coordinate law has positive variance. Since $A(0)=0$ and $A$ is increasing, $A(x)\ge c\min(x,1)$ with one $c>0$. Hence $h_s'(r)\ge c\min(sr,1)$. Change variables once more, using $r/\min(sr,1)\le\max(1/B,6)$, to get $f_X\le C_B(1+s)$ for every $s\ge B$.

**The information inequality.** Put $m_s=\mathbb E|X-Y|$ and $M_s=C_B(1+s)$. Under product marginals, $\mathbb E e^{-\lambda|X-Y|}\le2M_s/\lambda$ for $\lambda>0$ by integration in $X$. For a joint law of finite relative entropy, normalization of the product law tilted by this exponential and nonnegativity of relative entropy give $I_s\ge-\lambda m_s-\log(2M_s/\lambda)$. Here the maps $r\mapsto h_s(r)$ are one-to-one for $s>0$. Nonnegativity of relative entropy follows from convexity of $u\log u$. Choose $\lambda=1/m_s$ to get $m_s\ge e^{-I_s}/(2e M_s)$. At $m_s=0$ the joint law is singular because the marginals have densities. Equation (5) follows from $2\mathbb E(X-Y)_+=m_s+\mathbb E(X-Y)$ and (1).

For the last step in (6) use $d_q(N;\beta)\ge0$. In one period the positive Wilson transfer has trace $\sum_i\lambda_i^n$. Dividing the eigenvalues by $(\sum_i\lambda_i^n)^{1/n}$ puts each in $[0,1]$, so the pressure per site decreases when that period increases. Apply this to four successive periods, as in row 1941 §1. The strong-block estimate (11) there gives $d_q(N;B)=o(1)$ uniformly in $q$. Jensen's inequality for $e^{-x}$ in (5) now proves (6). For a shared discrete label $Z$, conditional independence gives $I_s\le H(Z)$. To see this, lift both laws to include $Z$ and apply convexity of $u\log u$ when forgetting $Z$. In the lifted comparison with $\mathcal L(X)\otimes\mathcal L(Z,Y)$ the entropy is $\sum_z p_z D(\mathcal L(X\mid z)\Vert\mathcal L(X))\le\sum_z p_z\log(1/p_z)$, since $\mathcal L(X)\ge p_z\mathcal L(X\mid z)$. [Strong interval and transfer inputs](gap-crux-solve-astra62.md)

**The information price is attainable up to a bounded additive term.** This statement compares to the *unknown optimal cost*. Fix $\epsilon>0$. Use a common uniform quantile to give the optimum for $\mathbb E(R_N-R_{qN})_+$. At each threshold the two exceedance events are nested, which proves optimality by integration. It also gives the optimum after applying $h_s$. Let $\delta_s=\epsilon/[N^4W(1+s)]$. Keep the label $Z_s=\lfloor(6-R_N)/\delta_s\rfloor$ from this coupling, and resample the smaller-torus radius from its own conditional law given the label, independently of the other radius. The first radius moves by at most $\delta_s$ from its value in the quantile coupling. Both marginals stay exact. Each of the two positive costs increases by at most $\epsilon$ after integration and multiplication by $N^4$.

For a nonnegative integer of mean $u$ its entropy is at most $\log(e(1+u))$. Compare to the geometric law of that mean by nonnegativity of relative entropy and use $u\log(1+1/u)\le1$. The case $u=0$ is immediate. Moreover
$$
 \int_B^\beta\mathbb E_{N,s}(6-R)\,ds
 \le \frac{F_N(B)-F_N(\beta)}{N^4}\le C[1+\log(1+\beta)] .
$$
The first bound uses $h_s(r)\le r$ and the formula for $F_N'$. For the second, take $\rho=(1+\beta)^{-1/2}$ and restrict every link to chord distance $\rho$ of the identity. This Haar cap has mass at least $c_0\rho^3$ for $0<\rho\le1$. The polar integral of $\sin^2\theta$ up to angle $\rho$ suffices, since $\sin\theta\ge2\theta/\pi$ there. Each plaquette chord is at most $4\rho$ by the triangle inequality and invariance of the distance, so each action is at most $8\rho^2$. Thus $F_N(\beta)/N^4\ge4\log(c_0\rho^3)-48$ and $F_N(B)\le0$. Applying the entropy bound to $Z_s$, then Jensen to $\log$, gives
$$
 \int H(Z_s)\,d\omega(s)
 \le \log\!\left[e\left(1+\frac{N^4}{\epsilon}
        \int_B^\beta \mathbb E_{N,s}(6-R)\,ds\right)\right]
 \le 4\log N+\log W+O_{B,\epsilon}(1)
$$
as $\beta\to\infty$. The finite-volume distribution functions and their generalized inverses are measurable in $s$, so this construction defines all the integrals. Thus (6) fixes the information scale for this method. It cannot establish the small optimal cost. The slice information in row 839 concerns the physical thermal operator. Equation (5) concerns an arbitrarily chosen coupling of two scalar Wilson marginals. [Row 839, §§2.2–2.5](gap-compress-opus.md)

## A finite polynomial upper bound for the signed interval

**PROVED by hand.** On every even cube there is an explicit polynomial $P_{n,m}$ with nonnegative rational coefficients and constant term one. At the moving cap $m=\lceil v_N\beta\rceil$ above, set
$$
 D_m(s)=\log P_{N,m}(s^2)-q^{-4}\log P_{qN,m}(s^2).
$$
Then, at the calibrated couplings and uniformly in the enlargement $q$,
$$
 \sup_{0\le s\le\beta}|d_q(N;s)-D_m(s)|=O(\beta^{-1/2}),\qquad
 I_q\le D_m(\beta)+O(\beta^{-1/2}). \tag{7}
$$
In particular the error already costs $o(1)$ in the units of $T_q$ for each fixed $q$. The value of the polynomial ratio is a separate matter.

Use Lemma P of [the mixed-Hessian note, §4](gap-mixed-opus.md). Its period-two set $F$ of links meets every plaquette exactly once and has $|F|=n^4$. Its six parity projections partition the four transverse parity pairs in each coordinate plane. Apply the [earlier exact cover integration](gap-blockstep-astra62.md) in the present Wilson convention. It integrates every link of $F$ in its original Haar measure, including those on wrapping lines. Conditional on the other $3n^4$ links the selected integrals factor. Every plaquette supplies its trace to one selected star. Therefore
$$
 Z_n(s)=e^{-6sn^4}\int\prod_{e\in F} z(sR_e)\,dU_{F^c},\qquad
 P_{n,m}(y)=\int\prod_{e\in F}
       \left[\sum_{k=0}^m\frac{y^k R_e^{2k}}{4^k k!(k+1)!}\right]dU_{F^c}.
$$
All integrals in $P$ are against product Haar. Each coefficient integrates a sum of nonnegative products. Each $R_e^2$ is also an integer-coefficient polynomial in real quaternion link coordinates. Indeed, quaternion multiplication is bilinear, inversion on the unit sphere is conjugation, and the squared norm is a sum of four squares. For an explicit rational evaluation, expand the polynomial. Odd coordinate powers have zero integral by reflection. For total even degree $2l$, all even moments are rational by comparing coefficients of $w$ in $\int(w\cdot u)^{2l}du=M_{2l}(\sum w_i^2)^l$, with $M_{2l}$ given above. Independence then evaluates each monomial. This prescription does not require a sample of a Wilson field. One may also set a spanning tree in $F^c$ to identity, leaving $2n^4+1$ link variables. Indeed each omitted link has a three-link replacement in $F^c$, so this graph is connected. Condition on the tree links and gauge-transform by the ordered tree paths from a root. The remaining links retain independent Haar law and every $R_e$ is invariant. [A prior positive polynomial cutoff applied to individual plaquette weights](gap-solve20-astra62.md)

Here is the uniform error, including its prefactor. For $x_2>x_1>0$ the ratio of the $D=k$ probabilities at $x_2,x_1$ is a constant times $(x_2/x_1)^{2k}$. After normalization these probabilities cross at most once, from smaller to larger, as $k$ increases. Hence every upper tail increases with $x$. At $x=0$ all the mass is at zero. Thus the relative tail discarded in *any* star is at most $\tau=\Pr_{6\beta}(D>m)$, where the subscript now specifies the one-star parameter $x$. Put $u=v_N\beta$ and $t=2\log(v_N/3)$. Exponential tilting by $e^{tD}$ changes the law at $6\beta$ to the law at $2u$. Its probability ratios at $j+1,j$ are $u^2/[(j+1)(j+2)]$. A mode $j_0$ lies in $[u-2,u]$ for $u\ge2$. For the next $\lfloor\sqrt u\rfloor$ indices each unnormalized weight divided by the modal weight is at least
$$
 \left(1+\frac{\sqrt u+2}{u}\right)^{-2\sqrt u}\ge e^{-6}.
$$
Consequently the largest tilted point mass is at most $e^6/(1+\lfloor\sqrt u\rfloor)$. Summing back over $j>m$ and using $z(2u)/z(6\beta)\le e^{a\beta}$ as in (3) gives
$$
 \tau\le\frac{e^6\,e^{a\beta-t(m+1)}}{(1-e^{-t})(1+\lfloor\sqrt u\rfloor)}.
$$
Since $N^4 e^{a\beta-tm}\le1$, $N^4\tau=O(\beta^{-1/2})$. Pointwise, each truncated star keeps between $1-\tau$ and one times its exact factor. The log loss on side $n$ is therefore in $[0,-n^4\log(1-\tau)]$. Both losses in $d_q$ lie in $[0,-N^4\log(1-\tau)]$ after normalization, so their difference is bounded in absolute value by the same upper endpoint. This proves (7), using $d_q(N;B)\ge0$ for the one-sided interval estimate. In fact $I_q=D_m(\beta)-D_m(B)+O(\beta^{-1/2})$. Row 1941 §6 bounds $d_q(N;B)$ by a fixed polynomial times a decaying exponential in $N$, so also $I_q=D_m(\beta)+O(\beta^{-1/2})$ along this sequence.

**Sharpness for this positive truncation.** If $3<v<v_*$, the truncated integral at $m=\lceil v\beta\rceil$ keeps a fraction tending to **zero** of the true smaller-cube partition function at the upper endpoint. Indeed, in the full exterior marginal draw the $D_e$ independently conditional on the exterior. The fraction is exactly the probability of $\max_{e\in F}D_e\le m$. For any fixed $\delta>0$, the expected fraction of $R_e<6-\delta$ tends to zero by the one-plaquette estimate above and symmetry. By Markov, with probability tending to one at least half the $N^4$ stars have $R_e\ge6-\delta$. Each then has chance at least $\exp[-(I(v)+\eta)\beta]$ of $D_e=m+1$, for any fixed $\eta>0$ by first choosing $\delta$ sufficiently small and then using the factorial bound of (4). Choose $\eta$ with $I(v)+\eta<\gamma$. The probability that none of these independent trials exceeds $m$, given this exterior, is at most $\exp[-(N^4/2)e^{-(I(v)+\eta)\beta}]$, which tends to zero. Thus this smaller cap loses diverging absolute log mass in the actual Wilson model. Cancellation of extensive losses in a two-torus difference remains possible.

**An exact sufficient test for one cutoff.** Suppose rational numbers $0\le s_-\le\beta_K\le s_+$ are supplied. Put $b=6s_+$, $z_m(b)=\sum_{k=0}^m a_k(b)$, $\theta=(b/2)^2/[(m+2)(m+3)]$, and choose $m$ with $\theta<1$. The successive weight ratios after the first omitted term are at most $\theta$. Thus $\bar\tau=a_{m+1}(b)/[(1-\theta)z_m(b)]$ bounds the omitted probability. Require $\bar\tau<1$. For any nonnegative integer $l$ put $c_l=\sum_{j=0}^l[(q-1)/81]^j/j!$. The following test has only rational inputs and operations.
$$
 P_{N,m}(s_+^2)^{q^4}\ \le\
 c_l(1-\bar\tau)^{q^4N^4}\,P_{qN,m}(s_-^2). \tag{7a}
$$
Indeed all polynomial coefficients are nonnegative. Bound the true numerator using the retained fraction and the true denominator using its truncated integral. The common exponential cancels at the actual coupling. Since $c_l\le e^{(q-1)/81}$, (7a) implies CUB-SEED at this cutoff. The error from using two different rational endpoints in $D_m$ is at most $6N^4(s_+-s_-)$. For one factor the derivative of its logarithm with respect to $s$ is $2\mathbb E(D\mid R,D\le m)/s\le h_s(R)\le6$. Differentiate the product integral to obtain the bound, including $s=0$ by continuity. A strict margin can therefore use enclosures of width $o(N^{-4})$. Equation (7a) is a specification. No instance or infinite family of these inequalities is evaluated here.

**A sharper error for the integer tails.** The same modal bound improves the $O(1/\beta)$ error following (3) to $O(\beta^{-3/2})$ at $m=\lceil v_N\beta\rceil$. For $\beta/2\le s\le\beta$, stochastic increase bounds $\mathbb E(D-m)_+$ by its value at the parameter $6s$. Tilt by the same $t$. The new parameter is $2v_Ns$, so the largest tilted point probability is at most $C/\sqrt\beta$. Sum $(j-m)e^{-tj}$ for $j>m$ to obtain
$$
 \mathbb E(D-m)_+\le
 \frac{C e^{as-t(m+1)}}{\sqrt\beta(1-e^{-t})^2}.
$$
Integration gives the extra factor $O(1/\beta)$ as in (3). The lower half of the coupling interval has an exponentially small bound there. This proves the claimed rate for the absolute error of the *signed* integer truncation.

**An equivalent rational test at factor two.** There is a strict test for the existence question that uses only two rational polynomials on each cutoff. On the witness sequence take $N=n_0L^{K_j}$ and let $m=16\lceil\log_2 N\rceil$. Take any nonnegative rational $\sigma_j$ with $|\sigma_j-\beta_{K_j}|\le N^{-5}$. Such rationals exist. Their certification from calibration is a separate input to an implementation. Define the positive rational
$$
 \mathcal R_j(n_0)=
 \frac{P_{N,m}(\sigma_j^2)^{16}}{P_{2N,m}(\sigma_j^2)} .
$$
Then the following two statements are equivalent under the finite-volume implications of row 1941:
$$
 \begin{split}
 &\text{(CUB-SEED) at some fixed }n_0,\ q\ge256,\text{ on infinitely many witness cutoffs}\\
 &\hspace{15mm}\Longleftrightarrow\
 \text{for some fixed positive even }n_0,\quad
 \liminf_j\mathcal R_j(n_0)<\frac{5042}{5041}. \tag{7b}
 \end{split}
$$
The output side on the left can be larger than the test side on the right.

The unit circle has circumference greater than the perimeter six of its inscribed regular hexagon, so $\pi>3$. With calibration this gives $\beta_{K_j}\le\log N$ eventually. In the single-star exponential bound take $t=1$, for which $a<6$ since $e^{1/2}<\sum_{k\ge0}2^{-k}=2$. Also $m\ge16\log N$. Therefore $N^4\Pr_{6\beta}(D>m)\le N^{-6}$ by Markov. The log loss in the two-volume difference is $O(N^{-6})$. Each side's polynomial log derivative, after normalization to the smaller volume, lies in $[0,6N^4]$ as in (7a). The use of $\sigma_j$ in both terms changes their difference by at most $6/N$. Consequently $\log\mathcal R_j/16=d_2(N;\beta_{K_j})+O(1/N)$.

In the forward direction, period monotonicity gives $d_2(N;\beta)\le d_q(N;\beta)$ for $q\ge2$. For $q\ge256$, $16 T_q<\log(1+1/5041)$. For example, $16T_q<16/(81\cdot256^3)<1/5042$ and $\log(1+1/5041)\ge1/5042$ by integration. This gives the strict upper bound on the right. In the reverse direction choose $0<b<1$ with $\liminf\mathcal R_j<1+b/5041$. The error estimate yields $d_2(N;\beta_{K_j})\le\frac1{16}\log(1+b/5041)$ on an infinite subsequence. Row 1941 §2 then gives (CUB-SEED) there at one fixed larger side, for any fixed allowed $q\ge256$. Equivalently the rational comparison needs one positive rational margin below $5042/5041$ attained on infinitely many cutoffs. This removes the coupling integral from the test and gives a sufficient accuracy for its rational root inputs. It does not prove that the comparisons pass. [Finite-volume amplification, §2](gap-crux-solve-astra62.md)

## A region paid directly in the radius variable

**PROVED by hand.** In this section take $8\mid n_0$. This is an allowed choice of physical side and makes a side-four chessboard available on both tori. Write $i,j$ for the six signed transverse directions. Write $i\sim j$ for an unordered pair on different transverse axes. There are twelve such pairs. Define
$$
 G=6-R+\sum_{i\sim j}4[1-\cos(\arccos(v_i\cdot v_j)/4)],\qquad
 E_0=6+48[1-\cos(\pi/8)].
$$
For $0<\alpha<1$ and $\lambda>0$ with $\alpha E_0+6\lambda>\gamma$, the following part of the *absolute* tail comparison tends to zero uniformly in $q$:
$$
 N^4\int_{\alpha\beta}^{\beta}\int_0^{e^{-\lambda\beta}}
 h_s'(r)\,|H_{N,s}(r)-H_{qN,s}(r)|\,dr\,ds=o(1). \tag{8}
$$
There is also a fixed class of exteriors that can be removed at every radius on the late interval. If $\pi^2/11<\alpha<1$, the contribution from $G\ge12$ costs $o(1)$ there, even with the two volumes priced separately.

**The local action cost.** The six central plaquettes cost $6-u\cdot\sum_i v_i\ge6-R$. For each pair $i\sim j$, replace the path $i\,\mu\,\bar i$ by $j\,\mu\,\bar j$, where $\mu$ is the held-out direction. Insert the backtrack $j\bar j$ after $i$. Move $\bar j$ past $\mu$, interchange the two initial steps, interchange the last two steps, and move $i$ past $\mu$ to cancel $i\bar i$. The four interchanges use the four faces of the elementary three-cube away from the central edge. The angle between the two path holonomies is at most the sum of their four plaquette angles. Each interchange changes the path by a conjugate of a plaquette or its inverse and the spherical distance obeys the triangle inequality. If the total is greater than the desired angle $\theta$, reduce the four nonnegative angles to sum to $\theta\le\pi$. This can only reduce the Wilson cost. For two angles of sum at most $\pi$, replacing them by their average reduces the sum of $1-\cos$, by the cosine sum formula. Average in two pairs, then average across the pairs. The four faces thus cost at least $4(1-\cos(\theta/4))$.

The twelve sets of four are disjoint. The two transverse faces of each set lie in its signed coordinate quadrant at the two ends of the central edge. Each of its other two faces contains $\mu$ and lies one step away along the other signed transverse axis. These descriptors recover the pair and the face. Thus $G$ bounds the action from below on 54 distinct faces. For $0\le R\le r\le1$, summing all fifteen squared chord distances and removing the three opposite pairs gives $\sum_{i\sim j}(1-v_i\cdot v_j)\ge12-r^2/2$. The function $4[1-\cos(\arccos(1-y)/4)]$ is increasing and convex on $0\le y\le2$. At $y=1-\cos\theta$ its derivative is $1/[4\cos(\theta/4)\cos(\theta/2)]$, which increases with $\theta$. Jensen gives
$$
 G\ge E(r):=6-r+48[1-\cos(\arccos(r^2/24)/4)],\qquad E(0)=E_0. \tag{9}
$$

**From energy to probability.** Place the full patch strictly inside a side-four tile. Take the central initial vertex at transverse coordinates $(2,2,2)$ and longitudinal coordinate 1. For a local event inside the tile, apply the finite-volume chessboard inequality in the four coordinate directions. There are $M=n^4/4^4$ reflected copies. The single-event probability is at most the $M$th root of the probability of all its copies. In each direction this is (AM6) with the product from the preceding direction as the slab function. Indicator functions follow by a positive constant approximation and bounded convergence. The patches use disjoint sets of faces and links. If the local action is at least $E$ on the event, the numerator for all copies is at most $e^{-sME}$ times the product-Haar probability of all copies. Its $M$th root is bounded by $e^{-sE}$ times the Haar probability of the single event. The denominator costs $Z_n(s)^{-1/M}\le C(1+s)^{6\cdot 4^4}$ by the Haar cap estimate above. This uses the finite-torus result of Ethan Sussman and Levent Alpoge, with Claude and Codex as authors, at outline 2811–2818 and 2885–2942. A prior Wilson application bounds the action on a unit hypercube. [Outline, AM6](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2885-L2942) · [Proposition CUBE and Lemma H5](gap-su2-wells-fable.md)

Under Haar the six staples are independent and uniform, by their private links. Lemma H5 in the cited note proves a bounded density in $\mathbb R^4$ for the sum of four independent unit quaternions. The two-step density is proportional to $|x|^{-1}\sqrt{1-|x|^2/4}$ on the radius-two ball, belongs to $L^2$, and its convolution with itself is bounded by Cauchy–Schwarz. Adding two more independent steps preserves the bound. Hence
$$
 \Pr_{n,s}(R\le r)\le C(1+s)^{6\cdot4^4} r^4 e^{-sE(r)},\qquad
 \Pr_{n,s}(G\ge12)\le C(1+s)^{6\cdot4^4}e^{-12s}. \tag{10}
$$
For (8), bound the difference of exceedance probabilities by the sum of their lower-tail probabilities. From $A'(x)\le1$ and $A(0)=0$ one has $h_s'(r)\le2sr$. Integrating $r^5$ gives the exponent $6\lambda$. All remaining polynomial factors have zero logarithm divided by $\beta$ in the limit. The upper exponential rate of the scaled integral is at most $\gamma-\alpha E_0-6\lambda<0$. For the marked class use $h_s'\le1$, the six-unit radius interval and the second bound in (10). The upper rate is at most $\gamma-12\alpha<0$. This applies to either the marked lower tails or the marked upper tails. The choice $\pi^2/11<1$ is available, for example from $\pi<22/7$, obtained by integrating $x^4(1-x)^4/(1+x^2)>0$ on $(0,1)$.

The class $G\ge12$ includes an open neighborhood of three positive and three negative collinear staples with one of each sign on every transverse axis. At those data $R=0$ and $G=30-12\sqrt2>12$. Each assignment is realizable by the six private links. The four-face bound alone leaves real configurations uncovered. Choose three mutually orthogonal unit quaternions and take an opposite pair along each. Then $R=0$ and $G=E_0<\gamma$. Indeed $E_0\le 6+3\pi^2/8<12\pi^2/11$ using $\pi>3$. This example leaves open the least total action of an extension of these six staples.

### Both ends of the radius interval on the full coupling range

**PROVED by hand.** The bounds below price the marginal tails separately. Define their costs at the two ends by
$$
\begin{aligned}
 A_n(v)&=N^4\int_B^\beta\int_0^v h_s'(r)\Pr_{n,s}(R\le r)\,dr\,ds,\\
 U_n(u)&=N^4\int_B^\beta\int_{6-u}^6 h_s'(r)H_{n,s}(r)\,dr\,ds .
\end{aligned}
$$
For $8\mid n_0$, $n=N,qN$, $\beta\ge B+1$ and $0<u,v\le v_0$ with fixed small $v_0>0$, there are positive constants independent of $N,q,\beta$ such that
$$
 c_B N^4 v^6\ \le\ A_n(v)\ \le\ C_B N^4 v^6,\qquad
 c_B N^4 u^{17/2}\ \le\ U_n(u)\
 \le\ C N^4[(1+\beta)u]^{17/2}. \tag{10a}
$$
The estimates for $U_n$ and the lower bound for $A_n$ need only $n\ge4$. In (1) the absolute differences on these strips cost at most the sum of their two marginal bounds. Thus $v=o(N^{-2/3})$ and $u=o(N^{-8/17}/(1+\beta_K))$ pay both strips over the full remaining interval. For fixed-power widths $N^{-p}$ the critical powers for this separate pricing are $2/3$ and $8/17$. At the lower end (10a) also resolves the borderline up to constants.

To prove the upper bound for $A_n$, insert (10) and $h_s'(r)\le2sr$. For $r\le v_0\le1$, $E(r)\ge E(1)>0$. The integral of $s(1+s)^{6\cdot4^4}e^{-sE(1)}$ from $B$ to infinity is finite. For the upper end, condition on every link except the private parallel link of each of the six paths. No plaquette contains two of these parallel links. Their transverse starts are distinct signed coordinate unit vectors and no two differ by a single lattice step, including on a side-four torus. Their conditional densities therefore factor. Each path has a tilted sphere density with tilt norm $x\le6s$. Its density relative to Haar is at most $C(1+x)^{3/2}$. Indeed, restrict its normalizing integral to a cap of chord radius $(1+x)^{-1/2}$ about its maximizing direction. The exponent drops by at most $1/2$ there and the Haar mass is at least $c(1+x)^{-3/2}$.

The identity $\sum_{i<j}|v_i-v_j|^2=36-R^2$ puts all five other paths within chord distance $\sqrt{12u}$ of the first when $R>6-u$. A Haar cap of radius $a\le1$ has mass at most $Ca^3$ by the same polar integral used above. Fix the first path and use conditional independence. This gives $\Pr(R>6-u)\le C[(1+s)u]^{15/2}$. Integrating in the radius and in $s$, using $h_s'\le1$, proves the upper estimate.

On the fixed interval $[B,B+1]$ all six conditional path densities are bounded below by $e^{-12(B+1)}$ relative to Haar. Under product Haar, requiring each of the other five paths to be within $\sqrt{u}/4$ of the first suffices for $R>6-u$, by projecting their sum onto the first path. It has probability at least $cu^{15/2}$. At the other end the six-step Haar sum has a density bounded below near zero. In fact write it as three independent two-step sums. Their common density from Lemma H5 is continuous and positive for $0<|z|<2$. In the triple convolution, integrate the first two variables over small balls about the same vector of length $1/2$. The third argument then stays in a compact annulus inside that range for all sufficiently small target vectors. This gives probability at least $cr^4$ in the radius-$r$ ball. Finally $h_s'(r)\ge c\min(sr,1)$ as proved above. These lower bounds give (10a).

The upper-end power is sharp even if only the *last unit* of coupling is priced. For every fixed $\lambda>0$, and $n=N$ or $qN$,
$$
 \lim_K\frac1\beta\log\!\left[
 N^4\int_{\beta-1}^{\beta}\int_{6-e^{-\lambda\beta}}^6
 h_s'(r)H_{n,s}(r)\,dr\,ds\right]
 =\gamma-\frac{17}{2}\lambda,\qquad \beta=\beta_K. \tag{10b}
$$
For the lower rate, fix $0<\delta<v_0$ and condition as above, also fixing the first path. In each of the other five spheres compare the cap of radius $\sqrt{u}/4$ with the concentric cap of radius $\sqrt{12\delta}$. For $u\le\delta$ the log density varies by at most $Cs\sqrt\delta$ across the larger cap, since its exponent is linear of norm at most $6s$. The probability ratio is at least $c_\delta u^{3/2}e^{-Cs\sqrt\delta}$ per path. The larger five-cap event contains $\{R>6-\delta\}$, whose probability tends to one uniformly by the energy bound preceding (4). The smaller five-cap event implies $R>6-u$. Integrate over $e^{-\lambda\beta}/2\le u\le e^{-\lambda\beta}$ and $s\in[\beta-1,\beta]$. The lower rate is at least $\gamma-17\lambda/2-C'\sqrt\delta$. Let $\delta$ decrease to zero. The upper rate follows from (10a). This is an unsigned rate. It puts no lower bound of this size on the signed difference.

## Winding supports in the polynomial expansion

**PROVED by hand.** For $8\mid n_0$, on the actual smaller Wilson torus a prescribed straight line of selected stars wraps with *all* its degrees positive with probability tending to one. This holds uniformly for $s\in[\alpha\beta,\beta]$ whenever $\alpha>\pi^2/22$, $\alpha\le1$. Thus discarding configurations with any winding component of the positive-degree star supports loses a fraction tending to one on that subinterval.

In the full star representation, a degree is zero with conditional probability $1/z(sR_e)$. In particular its unconditional probability $p_{n,s}$ is at least $e^{-6s}$ since $z(sR_e)\le e^{6s}$. For the reverse bound, use the side-four chessboard above with the positive function $1/z(sR)$ on a tile. In the integral with copies on every tile, integrate the central links first. The star contributes $e^{-6s}z(sR)$ in each tile before multiplication by the tile function. Therefore the numerator is at most $e^{-6sM}$, since all remaining factors in the original action convention are at most one. The cap bound on the denominator gives
$$
 e^{-6s}\le p_{n,s}\le C(1+s)^{6\cdot4^4}e^{-6s}. \tag{11}
$$
There are $N$ stars in a fixed wrapping line of the Opus cover. By the union bound the probability of a zero there tends to zero, since $\log N/\beta\to3\pi^2/11<6\alpha$. Consecutive star factors share the transverse connector at their common endpoint. Their supports contain a complete parallel line one transverse step away. Hence the union of the positive-degree star supports winds. The same calculation for a prescribed set of at most $N^2$ selected stars works when $\alpha>\pi^2/11$. For the polynomial truncation at the cap in (7), the entire distribution is obtained by conditioning on no over-cap degree. That event has probability $1-o(1)$ on the smaller cube, so the winding conclusion survives this truncation. This concerns the support of $R_e^{2k}$ for $k>0$. Signed subtractions inside a star, or after taking a logarithm, can change the conclusion for a different expansion.

Even the lowest channel cannot be paid in each volume separately on the last unit of coupling. The $k=1$ tail difference in $L_m$ equals the negative difference of the two zero-degree probabilities. By (11) the logarithm of $N^4\int_{\beta-1}^{\beta}p_{n,s}\,ds/s$, divided by $\beta$, tends to $\gamma-6>0$ for $n=N$ and $n=qN$. Thus degree zero alone already needs cancellation between volumes if one takes this route.

## Independent exteriors even with coupled interiors

**PROVED, fixed boxes.** Consider a more general construction than independent samples. On each torus keep the exterior of a box around the observed link, including its tangential boundary links. Draw the two exteriors independently. Given both, use *any* coupling of the two correct conditional Wilson interiors. The interior randomness can be fully shared. For any fixed box, on every prescribed open coupling interval above $B$ its scaled positive cost grows at least as $cN^4$ for some $c>0$ independent of the torus sizes. This applies also to the stronger raw-length cost of row 1941.

Here is the fixed-box reason. In a larger cube of integer side $H$, use either identity boundary links or a commuting background with constant angle $\phi=H^{-2}$ in the $01$ planes and zero curvature in the other orientations. For example use $U_0(x)=\exp(\phi x_1 T)$, $T$ a unit imaginary quaternion, and set the other links to identity. Axis 0 is the observed link direction. The gauge-invariant Dirichlet lower bound for each $01$ sheet and equality at this background follow from the tangent inequality proved below. The perimeter angle is $H^2\phi=1$, and each angle on any minimizing sheet equals $\phi$. The flat boundary gives zero action at every minimizing plaquette. These are two different boundary values for the mean sum of the six traces at the observed link. At the coherent minimizer its sum is $4+2\cos\phi$, while at a flat minimizer it is six. The conditional mean of $h_s(R)$ equals this conditional mean trace sum, since the observed link is integrated. Compactness gives convergence to these distinct values as $s\to\infty$. An energy sublevel near the minimum has positive Haar mass, whereas outside any neighborhood of the minimizing set there is a positive excess. This uses the slice argument of [the earlier coherent-boundary construction, (9)–(11)](gap-weak-e2-parent-astra62.md).

For fixed boundaries the two conditional means are real analytic in $s$. Each is a ratio of finite integrals of a bounded trace sum against an exponential of bounded action, with positive real denominator. Distinct at large $s$, they differ on a subinterval of every prescribed open interval. Continuity in the boundary links preserves some positive difference on two fixed open neighborhoods and a compact subinterval. Assign the larger mean to the smaller torus. Each neighborhood has probability bounded below uniformly in torus size there, since only finitely many links are specified, each meets at most six plaquettes, and the conditional density on those links is bounded below by $e^{-12s k}$ if $k$ links are specified. Independence makes the joint probability at least the product. Jensen's inequality for the positive part given the two boundaries yields the claim. The argument below gives a rate for boxes whose sides grow with $N$.

**PROVED, a necessary resampling radius.** Let the box used by this sampling rule have side $h=h_N$ in lattice units. It may grow with the cutoff. A fixed budget for the positive cost on the remaining interval requires, on every sufficiently late passing cutoff,
$$
 h+1\ \ge\ c\left(\frac{\log N}{\log\log N}\right)^{1/4}. \tag{12}
$$
This holds on all even cubes in the question, uniformly in $q\ge2$. The constant may depend on the budget and the calibration. A more direct estimate uses $H=8(h+2)$ and $S_H=C_1 H^4\log(2H)$. When $N\ge 8H$ and $2S_H\le\beta$, the following lower bound holds with constants independent of $N,q$ and $H$.
$$
 N^4\int_{S_H}^{2S_H}\mathbb E(X-Y)_+\,ds
 \ \ge\ c N^4 S_H H^{-4} e^{-C_2 H^4\log(2H)} . \tag{13}
$$
Choose $C_1$ large enough that $S_H>B$. We give the estimates on which the exponent in (12) depends.

1. **Distinguishing the two boundaries in the bulk.** In $Q=[0,H]^4$ keep the tangential boundary bonds and integrate all other bonds of $Q$. Use $A_b$ for the sum of its plaquette actions, with boundary $b$. Terms depending only on $b$ may be included in this conditional energy. Write $b_0$ for either the coherent or the flat template above, and $A_*$ for its minimum. For the coherent template the $01$ sheets have perimeter angle one. If their plaquette angles are $t_p$, then $\sum t_p\ge H^2\phi$ on each sheet, by joining the plaquettes to the boundary and using the angular triangle inequality. Subtract the affine tangent to $1-\cos t$ at $\phi$. Its remainder $b_\phi(t)=1-\cos t-(1-\cos\phi)-\sin\phi(t-\phi)$ is nonnegative on $[0,\pi]$. Its only interior extrema are at $\phi,\pi-\phi$, and $b_\phi(\pi)>0$ for $\phi\le1/4$. For $t<\phi/2$ the remainder is at least $\phi^2/16$, by integrating the second derivative $\cos t\ge1/2$ on $[t,\phi]$. The energy of the coherent field attains the sum of the tangent minima. Thus $A_{b_0}-A_*$ pays $\phi^2/16$ per $01$ plaquette with $t_p<\phi/2$. At $t_p\ge\phi/2$ the action itself is at least $\phi^2/16$ since $1-\cos t$ is increasing and $1-\cos(\phi/2)\ge\phi^2/16$.

   Fix a small $\eta>0$, specified below. Let the boundary be within chord distance $\delta_H=c_\eta H^{-4}$, link by link, of the gauge orbit of its template. Work in such a frame, extended to the interior. Changing one link changes each incident plaquette action by at most the chord distance. There are at most $C H^4$ links and six faces per link. Choose $c_\eta>0$ so $\|A_b-A_{b_0}\|_\infty\le\eta/4$, and all interior links within the same distance of the template give $A_b\le A_*+\eta/4$ (decrease $c_\eta$ if needed). The product-Haar mass of this interior set is at least $\exp[-C_\eta H^4\log(2H)]$. For the actual conditional Gibbs law, nonnegative entropy relative to Haar gives $\mathbb E A_b\le -s^{-1}\log\int e^{-s A_b}$. Hence $\mathbb E(A_{b_0}-A_*)\le\eta$ for all $s\ge S_H$ if $C_1$ is sufficiently large.

   Take initial vertices $x$ in the middle half cube, $H/4\le x_i<3H/4$ in all four directions. Their set $J_0$ has $H^4/16$ members. Let $T_x$ be the action sum at the six faces of the direction-0 link from $x$. Under the flat boundary event $\sum_{J_0}\mathbb E T_x\le4\eta$, since a face is counted at most four times. Under the coherent boundary event select the positive $01$ plaquette at each $x$. These are distinct and all interior. By the preceding excess-energy inequality their expected number with angle below $\phi/2$ is at most $16\eta/\phi^2$. Consequently $\sum_{J_0}\mathbb E T_x\ge |J_0|\phi^2/16-\eta=1/256-\eta$. Fix, for example, $\eta=1/4096$, so the difference between the two sums is at least a fixed positive constant. These statements hold for every boundary in the two events and also after averaging within each event. At the middle links the actual and reference boundary assignments give the same function $T_x$ of the interior links.

2. **The probabilities of the prescribed boundary events.** We show that each costs at most $C H^4\log(2H)$ in negative log probability for $s\in[S_H,2S_H]$. This step uses the actual Wilson law. The crude lower bound from changing only the boundary links with arbitrary incident faces would cost order $sH^3$.

   For a single face let $a_p=1-x_p$. The closed unit-cube chessboard estimate gives
   $$
    \Pr_{n,s}(a_p\ge t)\le \min(1,C(1+s)^6 e^{-st/4}).
   $$
   Indeed, copy the mark into every unit four-cube. Each geometric face occurs in at most four copies. The action is then at least $n^4t/4$ and Haar mass is at most one. The denominator per site is bounded by the Haar cap proof above. The closed site-board inequality on even tori is the one in Proposition CUBE. Equivalently, apply the run-length reflection proof in each of the four site directions. Conditioning on the bonds in a site plane factors the two halves. Split the tail integral at a sufficiently large constant times $\log(2+s)/s$. Beyond that split it is bounded by $e^{-st/8}$. Thus $\mathbb E a_p^j\le C_j[\log(2+s)/s]^j$ for $j=1,2$ on the interval used here. [Unit-board estimate](gap-su2-wells-fable.md)

   Work in $[-2H,3H]^4$ in the torus. Gauge along the paths from its lower corner that traverse the four coordinates in fixed order. A transformed link closes the loop of a root path, the link, and the inverse root path to its other endpoint. Commuting the last step to its ordered place takes at most $15H$ elementary swaps. Therefore its chord from identity is bounded by the sum of at most $15H$ plaquette chords. Let $A_e$ be any principal imaginary quaternion logarithm of that transformed link, with $|A_e|\le(\pi/2)|1-U_e^{\,g}|$. By $(\sum_{i=1}^k b_i)^j\le k^{j-1}\sum_i b_i^j$ and $|1-U_p|^2=2a_p$,
   $$
      \mathbb E|A_e|^j\le C_j H^j[\log(2+s)/s]^{j/2},\quad j=2,4 .
   $$
   On $[S_H,2S_H]$, $\log(2+s)/s\le C/H^4$. There are at most $C H^4$ links and faces in the enlarged cube. By Markov's inequality, with probability at least $1/2$,
   $$
     \sum_p a_p +H^{-2}\sum_e |A_e|^2+\sum_e |A_e|^4\le C . \tag{14}
   $$

   For a field satisfying (14), fill the boundary in this frame with the chosen template. Write $B_e=0$ for the flat template. For the coherent one take $B_e=\phi x_1T$ on direction-0 links and zero on the others throughout the enlarged cube. Thus $|B_e|\le3/H$ and every oriented plaquette sum $|dB|\le H^{-2}$. Take $\chi_e=\max(0,1-\operatorname{dist}_\infty(e_{\rm mid},Q)/H)$. Replace the links with $\chi_e>0$ by $\exp[(1-\chi_e)A_e+\chi_e B_e]$, leaving the other links as they were. All incident faces fit in the enlarged cube.

   The sum of the actions on these incident faces is bounded by an absolute constant. To verify the bound, on one oriented face use the signed logs of the four directed steps. For $|D_i|\le\pi$,
   $$
    \left|\prod_{i=1}^4 e^{D_i}-1-\sum_iD_i\right|\le C\sum_i|D_i|^2.
   $$
   Taylor's formula bounds each first-order remainder by $C|D_i|^2$. Telescoping the product then bounds the cross terms by $C\sum_{i,j}|D_i||D_j|$. Apply this first to the original logs to get $|dA|\le|1-U_p^g|+C\sum_{e\in p}|A_e|^2$. In the sum of the interpolated logs replace the four $\chi_e$ by one of them. The error is at most $(C/H)\sum_{e\in p}(|A_e|+|B_e|)$. Apply the same product estimate to the interpolated logs, square the resulting chord bound, and sum over the faces. The original-field terms are bounded by (14). The template terms are bounded by $C H^4[H^{-4}+H^{-2}(3/H)^2+(3/H)^4]$. Each edge is counted at most six times. This proves the asserted cost.

   Allow an independent chord ball of radius $\delta_H$ about every replacement. This adds at most $C H^4\delta_H$ to the incident action. Conditional on the unchanged links, the normalization of the weight of the incident faces is at most one. The Haar mass of the balls is at least $\exp[-C_\eta H^4\log(2H)]$. Therefore the conditional probability of the desired boundary orbit neighborhood is at least $\exp[-Cs-C_\eta H^4\log(2H)]$ whenever the unchanged links admit a completion satisfying (14). This use of the frame preserves Haar mass. For that one completion its vertex rotations are fixed and each ball has its original Haar mass. The boundary event includes the entire orbit and depends only on boundary bonds. The set of admissible unchanged links has marginal probability at least $1/2$ by (14), or one may average the conditional bound over the good completions. This proves the required lower probability in both tori.

3. **Translate back to the observed link.** For each $x\in J_0$ place the large cube so that its link at $x$ is the observed link. Its boundary lies outside the original resampling box. Under the assumed construction the *whole* first field is independent of the second initially drawn exterior. To see this, condition on both initial exteriors, use the correct first marginal, then use the product law of those exteriors. The reverse statement holds too. Thus conditioning on both large-box boundaries leaves each one-box conditional mean equal to its own, and the two boundary events have product probability. By translation invariance, their marginal probabilities and conditional profiles referred to cube coordinates are the same for all placements in a given torus. Given the flat event on the small torus and the flux event on the large one, Jensen lower-bounds $\mathbb E(X-Y)_+$ by the positive part of the difference of their conditional mean readouts. Each such readout is $6-\mathbb E T_x$. The unconditional cost dominates this bound for *every* placement. Average the bounds over $J_0$. Step 1 gives at least $c/H^4$ conditional difference on average, and step 2 gives a product probability at least $\exp[-C_2 H^4\log(2H)]$. Integrating in $s$ proves (13).

If $H^4\log(2H)$ is smaller than a sufficiently small constant times $\log N$, then $N\ge8H$ and $2S_H\le\beta_K$ eventually by calibration. The right side of (13) then diverges. This proves (12), also when these geometric or coupling inequalities already fail because $h$ is larger. Thus independent exteriors exclude a range of *growing* lattice boxes. A coupling with correlated exteriors and a direct signed comparison are both outside this obstruction.

## Tests against the other models

**CITED.** TWIN uses the four-dimensional one-plaquette weight $\exp(J[(1+x)/2]^p)$ at large integer $p$. K2-TWIN rules out the stated thermal transport inequality through its transition, given its transfer and shape hypotheses. [Theorem TWIN, §3.1](gap-middle-fable.md) · [Proposition K2-TWIN, §4.1](gap-middle-solve-fable.md)

**PROVED.** The linear tilt used in (1)–(7) fails for TWIN already at $R=0$. Set three staples to $+1$ and three to $-1$. At central quaternion coordinate $t$ the exponent divided by $3J$ is $[(1+t)/2]^p+[(1-t)/2]^p$, which takes values $1$ and $2^{1-p}$ at $t=1,0$. A zero resultant in the Wilson model gives constant conditional density. This is the test of row 1941 in its simplest exterior. Nothing here transports a seeded thermal bound through an interval of couplings; (5) supplies a **lower** cost, and (7) leaves an interacting pressure to evaluate. In five dimensions the one-link sphere integral still exists. To test the global cover used in (7), observe that in $d$ dimensions incidence counting would give $|F|=dn^d/4$. Two selected bonds on different axes meeting at a site would lie on a common face, so each site has at most two selected incident bonds. The average would have to be $2|F|/n^d=d/2$, greater than two for $d>4$. These tests delimit the estimates without inferring a phase diagram for either twin.

## Where the known positive floor must occur

**PROVED using row 1941.** Fix the release witnesses used there. Its equation (3) gives a finite constant $M_*\ge0$ such that for each fixed positive even $n_0$ and every $q\ge2$,
$$
 \liminf_j d_q(N;\beta_{K_j})\ge
 c_*(n_0):=\frac1{16}\log\!\left(1+\frac{e^{-M_*n_0}}{5041}\right)>0.
$$
Equation (12) there used that floor to force a nonzero difference of tails somewhere. With (10a) it can be located away from both ends. Take $8\mid n_0$, $\rho_N=o(N^{-2/3})$, and $\delta_N=o(N^{-8/17}/(1+\beta_K))$, with both widths positive. Then
$$
 \liminf_j N^4\int_B^{\beta_{K_j}}\int_{\rho_N}^{6-\delta_N}
 h_s'(r)[H_{N,s}(r)-H_{qN,s}(r)]\,dr\,ds\ \ge\ c_*(n_0). \tag{15}
$$
Indeed (1) subtracts $d_q(N;B)=o(1)$ and (10a) bounds the absolute cost of the two excluded strips by $o(1)$. The same argument can exclude the larger late strip in (8) on its stated coupling range. Thus the signed contribution of the retained radii cannot tend to zero along any subsequence. The size of this positive floor relative to the budget depends on the physical side.

The integer truncation retains the same floor in $L_m$. For $m=\lceil v_N\beta\rceil$, where $\beta I(v_N)=4\log N$, its error tends to zero by (3). For each sufficiently late cutoff, at least one $k\le m$ and one $s\in[B,\beta]$ satisfy
$$
 P_{N,s}(D\ge k)-P_{qN,s}(D\ge k)\ \ge\
       \frac{c_*(n_0)}{4N^4m\log(\beta/B)}.
$$
Otherwise the signed sum defining $L_m$ would be below $c_*(n_0)/2$. Finally the rational ratio in (7b) has $\liminf_j\mathcal R_j(n_0)\ge1+e^{-M_*n_0}/5041$. The unknown part of (7b) is the strict upper comparison at some fixed side. [Row 1941, §§3, 6](gap-crux-solve-astra62.md)

## Summary

**PROVED.** Equation (1) recovers row 1941’s identity, with the slope in $[0,1]$. The two estimates that retain cancellation on the full coupling interval are (3) for the signed integer tails and (7) for the polynomial pressure. The sharp leading degree cutoff for separately discarded mass solves $I(v_*)=12\pi^2/11$. In the original integral, (8) and (10a) pay radial strips, and (10b) gives an exact unsigned rate on the last unit of coupling.

**PROVED.** A positive-part estimate with a fixed budget needs the shared information in (6). When both exterior fields start independently, even optimal resampling inside boxes of side $o((\log N/\log\log N)^{1/4})$ fails. This statement concerns that construction. It leaves the optimal coupling of the full staple laws open.

**ARGUED.** A bound on the low-degree signed pressure in (7) with a strict margin below $T_q$ would suffice. The full star weights already have winding supports with high probability on the late part of the interval. Removing those supports by a positive estimate loses macroscopic mass. **GUESSED.** One possible source of the needed smallness is cancellation after taking the two logarithms. No sign or margin for this cancellation is assumed in the estimates above.

The new arguments are hand proofs. No numerical calculation or new Lean run supplied a proof step. Equation (7a) gives a sufficient test at one cutoff. Equation (7b) gives an equivalent strict lower-limit test at factor two. Neither has an evaluated witness here.

RESULT: Both radius strips in (10a) and the high-degree remainder are paid. The retained part carries the positive floor (15). The strict rational comparison (7b) remains open, as does the required upper bound on infinitely many calibrated cutoffs. Research text, no status.
