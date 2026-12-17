# DR49. Opposite Gaussian shifts on a Wilson crossing

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, drift49, same-family exploratory work on [4e8129e](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/4e8129e44540ef492df7e2f9791f237c0e9a410d). No empirical input, independent review or standing claim.

Two opposite shifts and a second argument using the original noise bound **one component over the entire interior** of the [TS48](tensor48.md) drift by the loss at the last precision. For both log heat and every test vector the remaining term can be taken to use only covariance across different endpoints. The main estimate for log heat is (4)–(4b) below. The upper on this remaining response of the actual Wilson law is open.

## 1. One inequality for the full precision interval

Use the pure four-dimensional isotropic Wilson SU(2) transfer with half trace, probability Haar, stationary time first, periodic spatial side $n\ge4$ even, $N=3n^3$, $\beta\ge2$. Use raw spatial links in unit quaternion coordinates. In [TG47 §1](tensor47.md) notation $T=M_{\rm sp}\exp(\beta x\cdot x')M_{\rm sp}$ in kernel notation, $\psi$ the positive unit Perron vector, $h=M_{\rm sp}\psi$, $\pi=\psi^2dx$. The raw pair has law
$$
 q(dx,dx')=h(x)h(x')e^{\beta x\cdot x'}dx\,dx'/\|T\|.
$$
Write $P$ for its transition, $R$ for the gauge-invariant flat-neutral restriction extended by zero, $L_s$ for the kernel of $R^s$ against $\pi$, $H_i=\operatorname{Tr}R^i$ including the vacuum, $h_i=\log H_i$. For $j=2s+1$, $s\ge1$, set $f_y(x)=L_s(x,y)$, $a=f_y(X)$, $b=f_y(X')$ and
$$
 Q=ab\,q\,d\pi(y)/H_j,\qquad
 S=X+X',\qquad Z=X-X',\qquad O_t=tS+W_t,\quad 0\le t\le\beta .
$$
Here $W$ is independent standard Brownian noise in $4N$ dimensions. The normalization follows from $R^s P R^s=R^j$. Let $q_t$ denote the posterior of the pair given $O_t$ under $q$, $M=E_{q_t} ab$. Under $Q$ the posterior given $O_t,y$ is $ab\,q_t/M$. Observation histories are sufficient through their last value by the Gaussian likelihood.

Let $p$ be either $q$ or $Q$ given $y$. With $c_t$ a bounded predictable vector depending on the observation path and optionally this fixed $y$, put $B=\int_0^\beta c_tdt$ and $I=\int_0^\beta |c_t|^2dt$. Then
$$
 E_p e^{Z\cdot B-I/2}\le1,
 \qquad
 \boxed{\displaystyle \int_0^\beta E_p|E_p[UZ\mid O_t]|^2dt\le E_p U^2} .       \tag{1}
$$
Here $U$ is any real square-integrable pair function. The second estimate can use $U$ depending on $y$ and be averaged with its actual marginal. It does not presuppose an upper on a spatial correlation length.

**Proof.** In either case write $k=h$ or $hf_y$, $F(z)=\int k(x)e^{z\cdot x}dx$. Relative to a reference Brownian path $w$, integrating out the endpoints gives density proportional to $F(w_\beta)^2$. Indeed the likelihood contains $-\beta|S|^2/2=-\beta N-\beta X\cdot X'$. The exponential tilt in (1) replaces this square by
$$
 F(w_\beta+B)F(w_\beta-B)e^{-I/2}.
$$
Factor the last exponential into the geometric mean of $D_\pm=\exp(\mp\int c_t\cdot dw_t-I/2)$. Under $D_\pm$ the path $w\pm\int c_tdt$ is standard Brownian. For a predictable step process this follows just by completing the square in each successive Gaussian increment. Thus Cauchy bounds the new integral by the original one. This proves the assertion for bounded step processes, enough below. Uniformly bounded predictable approximants converging in time and path $L^2$ under the reference law give the general case by a subsequence and domination since $Z$ is bounded and all endpoint exponential moments are finite.

Replace $c$ by $\epsilon c$. The first variation vanishes by endpoint exchange, giving $E_p(Z\cdot B)^2\le E_p I$ by the second variation. Pair with $U$, apply Cauchy, and take $c_t=E_p[UZ\mid O_t]$ by bounded approximation. For bounded $U$ this predictor is continuous in $t,O_t$ by its likelihood formula, so left-step approximations suffice. Truncate $U$ in $L^2$ to finish. A separate pointwise Cauchy estimate that charges every spatial link at every time misses (1).

## 2. Log heat with the actual posterior weight

Let $A$ be either $\widehat B$ or $B$ of TS48 §1, the mean posterior divergence from $q_t$ or from $Q_{V\mid O_t}$ respectively, $V=(X,X')$. Start with $d=E_Q[S\mid O_t,y]-E_{q_t}S$. For the second choice center $d$ and all responses below by subtracting their $Q$ conditional means given $O_t$ alone. With this convention
$$
 D=\tfrac12 E_Q |d|^2=-A',\qquad h_j\le A(0)-A(\beta),\qquad
 A(\beta)\le 2\Delta,\qquad \Delta=h_{j-1}-h_j
$$
by TS48 (1) and its likelihood argument. Work with $H_j>1$, so $\Delta>0$ by strict Perron simplicity and positivity of the spectrum. At $H_j=1$ there is nothing to bound.

Define the response before the indicated optional centering by
$$
 r_t=\frac{2}{M}\operatorname{Cov}_{q_t}
       \big(X,b^2-(b-a)_+^2\big),\qquad C(t)=\tfrac12 E_Q|r_t|^2,        \tag{2}
$$
where $C$ uses the chosen centering. For **every** $\Delta$,
$$
 \left|\log\frac{A(0)+\Delta}{A(\beta)+\Delta}
          -\int_0^\beta\frac{C(t)}{A(t)+\Delta}\,dt\right|\le 2\sqrt2+2.      \tag{3}
$$

Indeed put $U=(a-b)/(2\max(a,b))$. The identity
$ab(1-2U)=b^2-(b-a)_+^2$ and exchange give $d-r_t=2E_Q[UZ\mid O_t,y]$ before centering. In particular the nonnegative weight in (2) integrates to $M$. With $\int E_q a^2d\pi(y)=H_{j-1}$,
$$
 E_Q U^2\le\min\{1/4,(e^\Delta-1)/2\}\le\Delta.
$$
For the second term use $ab/\max(a,b)^2\le1$ before integrating. The last inequality follows by using $e^x-1\le 2x$ through $1/4$ and the cap afterwards. Thus $\int E_Q |d-r_t|^2/2\,dt\le 2\Delta$ by (1), since conditional centering only reduces this norm. More generally if that bound is $b_0\Delta$, the error in (3) is at most $2\sqrt{b_0}+b_0$. Expand the square about $d$ and use
$$
 \int_0^\beta \frac{D(t)}{(A(t)+\Delta)^2}dt
   =\frac1{A(\beta)+\Delta}-\frac1{A(0)+\Delta}\le\frac1\Delta.
$$
The additive regularizer is important. A fixed multiplicative loss on a price of order $\log m$ would change the physical scale.

**A pure opposite-end covariance.** The following alternative has error at most three in (3) at **all** $\Delta>0$. Set
$$
 c=\sqrt M,\quad J=E_{q_t}(a+c)(b+c),\quad
 p_*=(a+c)(b+c)q_t/J,\quad v(x)=\frac{f_y(x)-c}{f_y(x)+c}.
$$
This intermediate law depends on $O_t,y$. It has $E_{p_*}v(X)=0$ by exchange. Also $2\le J/M\le4$ since the posterior crossing kernel $e^{(\beta-t)x\cdot x'}$ is positive semidefinite by the exponential series, hence $(E_{q_t}a)^2\le M$. Use
$$
 r_t^*=2(J/M)\operatorname{Cov}_{p_*}(X,v(X')),\qquad
 d-r_t^*=\frac{E_{q_t}[(a-b)Z]}{\sqrt M}                               \tag{4}
$$
before centering. This follows by expanding $(a+c)(b-c)$ and using $c^2=M$. Conditional independence makes $r_\beta^*=0$. The correction in (2) cannot simply be dropped. For an iid sign posterior with plus probability $3/4$, $f(-1)=1,f(1)=17$, the covariance with $b^2$ is zero but (2) is $4096/3675$. This finite example tests the algebra, without identifying such a row in Wilson theory.

The squared error in (4) weighted by $Q$ cancels $M$ exactly. Hence the integrated half-square is at most $e^\Delta-1$ by (1) under $q$ applied to $a-b$ and division by $2H_j$. This alone is effective only for bounded $\Delta$.

**A first attempt at large decrements.** Put $u=\beta-t>0$. For any unit vector $e$ use $K(x,x')=e^{-u|x-x'|^2/2}$, absorbing the constant $e^{uN}$ into the normalizer of $q_t$. Its endpoint measure before coupling is $h(x)e^{O_t\cdot x}dx$. The characteristic function of $\xi\sim N(0,uI)$ gives $K$ by averaging $e^{i\xi\cdot(x-x')}$. In the same representation $e\cdot Z\, K$ has multiplier $(e\cdot\xi)/(iu)$ and $(u^{-1}-(e\cdot Z)^2)K$ has multiplier $(e\cdot\xi)^2/u^2$. Fourier Cauchy, with the multiplier on the unmarked endpoint, now gives
$$
 |E_{q_t}[(a-b)e\cdot Z]|^2
 \le4 M\big(u^{-1}-E_{q_t}(e\cdot Z)^2\big)\le 4M/u .
$$
This holds in the maximizing direction with no dimension factor. So the half-square costs at most $2/u$. It also costs at most $2\sqrt{N/\beta}(e^\Delta-1)$ at every $t$. Indeed after cancellation of $M$, the squared projection of $(a-b)Z$ increases with $t$. At the endpoint $E_{q_\beta}[(a-b)Z]=2\nabla E_{q_\beta}a$ by conditional iid. Apply [TC48 (2)](tscritic48.md) and $\int E_q(a-b)^2d\pi=2(H_{j-1}-H_j)$. Integrating the minimum gives at most
$$
 2\big(1+\log_+(\sqrt{\beta N}(e^\Delta-1))\big).
$$
Here $\log_+ z=\max(0,\log z)$. This is at most $5\Delta$ for $\Delta\ge\log(\beta N)$. The two estimates do not bound the pure error by $O(\Delta)$ throughout $1\ll\Delta\ll\log(\beta N)$. The next argument removes the restriction.

**A second attempt using the input noise.** For each $y$ set $g(w)=E_q[a\mid O_\beta=w]$, $F_y=(a+b)/2$. For any square-integrable function $D_y(V)$,
$$
 \int_0^\beta E_q\big|E_q[\nabla g(O_\beta)\mid O_t]\big|^2dt
       \le E_q(g(O_\beta)-D_y(V))^2.                               \tag{4a}
$$
Indeed for any bounded predictable step vector $c_t$ of the observation, condition on $V=(X,X')$ so the drift $S$ is fixed. Gaussian integration by parts in each independent increment of the **original** $W$ gives
$$
 E_q\Big[\nabla g(O_\beta)\cdot\int c_tdt\Big]
  =E_q\Big[(g(O_\beta)-D_y(V))\int c_t\cdot dW_t\Big].
$$
The coefficient on each interval reads only the preceding observations and the subtracted term integrates to zero. Cauchy and the isometry of independent centered increments bound the right side by the product of the root mean square residual and $(E_q\int|c_t|^2dt)^{1/2}$. Test with left-step approximations to the predictor on the left of (4a). This predictor is continuous and bounded at fixed cutoff by the Gaussian likelihood and the bounded terminal derivative. This proves (4a).

By terminal independence and the tower property $E_{q_t}[(a-b)Z]=2E_q[\nabla g(O_\beta)\mid O_t]$. Against $q\,d\pi(y)$ the integrals of $g^2$ and $g F_y$ are both $H_j$, and that of $F_y^2$ is $(H_{j-1}+H_j)/2$. Use $D_y=2F_y/(1+e^\Delta)$ in (4a). Cancelling $M$ in (4) before integration gives
$$
 \boxed{\displaystyle
 \tfrac12\int_0^\beta E_Q|d-r_t^*|^2dt
 \le 2\left(1-\frac{2}{1+e^\Delta}\right)
 =2\tanh(\Delta/2)\le\Delta .}                                    \tag{4b}
$$
Conditional centering can only reduce the left side. Thus the pure cross response has $b_0=1$ in the proof of (3) uniformly, with no residual qualification on $\Delta$. Choosing $D_y$ before squaring also explains why the original input noise improves the two separate bounds.

**Consequence.** Let $K_*$ be the integral on the right of (3) with either choice at each period, in particular (4) alone for all periods. Then
$$
 h_j\le 3e^{C_0+K_*}\Delta
$$
with absolute $C_0$. The [TS48 §3](tensor48.md) test therefore needs only $K_*\le\log m+O(1)$ on a fixed positive fraction of odd steps up to $j_*$ in the stated regime. Indeed $h_j/h_{j-1}\le(1+e^{-C_0-K_*}/3)^{-1}$, and the other steps cannot increase log heat. With $h_2\le CN\log(2+\beta)$, $m\le L$ eventually and polynomial $\beta_m$, this yields $h_{j_*}\le L^{6-c_0 C_*+o(1)}$, with $c_0>0$ depending on the fraction and price bound. Sufficiently large feasible $C_*$ would give $H_{j_*}\to1$. Neither the fraction nor the upper has been established.

## 3. A whole hidden subspace

For every real centered unit vector $v$ in the flat-neutral physical space, use $F_v=(v(X)+v(X'))/2$, $A_v(t)=E_q\operatorname{Var}(F_v\mid O_t)$. Let $d_v=\operatorname{Cov}_{q_t}(F_v,S)$, $r_v=2\operatorname{Cov}_{q_t}(X,v(X'))$. Then
$$
 \boxed{\displaystyle
 \left|\log\frac{1+\langle v,Rv\rangle}{1-\langle v,Rv\rangle}
      -\int_0^\beta\frac{E_q|r_v|^2}{A_v(t)}dt\right|\le3 .}          \tag{5}
$$
Indeed $d_v-r_v=E_{q_t}[(v(X)-v(X'))Z]/2$. Thus
$\int E_q |d_v-r_v|^2dt\le E_q (v(X)-v(X'))^2/4=A_v(\beta)$
by (1) and the terminal iid pair. Alternatively use (4a) with $a=v(X)$ and $D_y=F_v$, by bounded approximation. Now $-A_v'=E_q|d_v|^2$ by TS48 and the integral of $-A_v'/A_v^2$ is at most $1/A_v(\beta)$. Expanding as in (3) proves (5) with no regularizer. The integrated error-square bound is an inequality of quadratic forms on any finite space. In particular the result controls every combination, even if maximizers vary with the cutoff. Taking just a trace divided by dimension could miss one.

This narrows the remaining covariance. Set
$$
 K_t=\operatorname{Cov}_{q_t}(X,X'),\qquad
 l_t(v)=\operatorname{Cov}_{q_t}(v(X),v(X')).
$$
The cross covariance form on all slice functions is positive semidefinite by the kernel argument preceding (4), applied to centered functions. It follows that
$$
 |r_v|^2\le 4\|K_t\|_{\rm op}l_t(v),\qquad
 E_q l_t(v)=A_v(t)-A_v(\beta).                                     \tag{6}
$$
The identity follows by expanding $A_v$ and using endpoint exchange. Both factors in (6) vanish at $\beta$. In contrast the within-endpoint covariance there need not vanish. No unspecified supremum over all external fields enters.

For a further localization put $\lambda_t=\|K_t\|_{\rm op}$, $b_N=\log(1+\beta N)$. For every $z>0$ the part of the integral in (5) with $(t+N^{-1})\lambda_t\le z$ costs at most $4z b_N$ by (6). This includes the indicator inside the expectation. A separate unweighted estimate is
$$
 \int_0^\beta E_q\operatorname{Tr}K_t^2\,dt\le N/4 .
$$
Indeed $\operatorname{Cov}_{q_t}(S)\succeq4K_t\succeq0$ by the covariance of $Z$ and endpoint exchange. The integral of the squared Frobenius norm of the former matrix is the drop of the mean posterior variance of $S$, at most $4N$, by applying the Gaussian martingale identity to every coordinate. An unweighted bound cannot be substituted for the loss-weighted estimate (6).

Use [MC35 §4](matching35.md) at the prescribed positive crossing, dyadic inverse spacing $m$, $L=n/m\to\infty$, $n/m^2\to\infty$, even $j_*$ with $j_*/m\sim C_*\log L$ and the same $\beta_m$ throughout. Put $V_0=L^{4/3}/\log L$. On **bounded** $H_{j_*}$ and the matched local hypotheses of [LW47](long47.md) and [VS47](visible47.md), an extra invariant forces a nonzero centered subspace with $\|v\|_1\ge\eta$ and $1-\langle v,R^{j_*}v\rangle\le e^{-cV_0}$ on every unit combination, for some fixed $c,\eta>0$ eventually. Since $0\le R\le1$, (5) implies on each such combination
$$
 \int_0^\beta\frac{E_q[|r_v|^2\,
     {\bf1}_{\{(t+N^{-1})\lambda_t>cV_0/(8b_N)\}}]}{A_v(t)}dt
       \ge cV_0/2-3 .                                               \tag{7}
$$
In particular bounded heat plus an $o(V_0)$ upper on the left for all such visible tests at each fixed $c,\eta$ would exclude a second matched invariant. The threshold tends to infinity using MC35 (11). A sharper restriction to ordinary fields is possible by [TS48 (3)–(4)](tensor48.md). For any measurable selection of link components the argument of (5) changes the selected integral by at most three, since both square bounds used there decrease under selection. Hence one may retain only TS48 ordinary components of $r_v$ in (7) with right hand side $(c/2-o(1))V_0$, using their lower bound on the full ordinary integral first.

A calibrated bound in §2 at large enough feasible $C_*$ would already force vacuum dominance of the cutoff heat. The weaker route (7) would still require bounded heat separately. With the relevant matching and strong continuity inputs the [RR46](rows46.md) positive-band conclusion and simplicity would give
$$
 \|e^{-(w+\tau)H}v\|\le e^{-3\tau/C_*}\|e^{-wH}v\|,\qquad
 w\ge0,\quad \tau>0,
$$
on the entire matched vacuum complement by spectral calculus. Here $H$ is the matched Hamiltonian. A cutoff test can likewise use (5) on each nonzero centered vector normalized **after** any prescribed integer wait. Absolute convergence of a selected signal does not give this relative bound. None of (1)–(7) supplies the [GA30](activation30.md) heat hypothesis, uniqueness for the original mixture from uniqueness in a selected phase, a nontrivial Yang–Mills reconstruction, or a gap for general groups.

## 4. Discrimination and the next estimate

Take a standardized normal pair of correlation $0<r=e^{-E/m}<1$ with crossing $\beta=r/(1-r^2)$ and $v(X)=X$. As a comparison outside the compact model, put $s_0=2(1+r)$, $R_0=(1+r)/(1-r)$. Direct Gaussian regression gives
$$
 A_v(t)=\frac{s_0}{4(1+s_0t)},\quad
 r_v=2(A_v(t)-A_v(\beta)),\qquad
 \int_0^\beta\frac{|r_v|^2}{A_v(t)}dt=
 \log R_0-\frac32+\frac2{R_0}-\frac1{2R_0^2}.
$$
The independent difference has variance $2(1-r)$. Integrate using $x=1+s_0t$ from $1$ to $R_0$ to obtain the formula. A fixed $E>0$ costs $\log m+O(1)$. A soft mode $E=2\pi/L$ costs $\log m+\log L+O(1)$. The free massless Bose control without its zero oscillator has $\log H_{j_*}\gtrsim (L/\log L)^3$ by counting modes $0<|p|\le m/j_*$, hence already fails bounded heat. A separate two-state sector of physical energy $e^{-L^2}$ adds at most $\log2$ to log heat but forces a price of order $L^2$ in (5) by taking the fair sign with $r=\tanh\beta$. A stationary rare sign has the same normalized eigenvalue price and can evade the fixed $L^1$ threshold. These controls distinguish the thermal and visible tests.

The next step is to bound the high conditional cross covariance in (7) under the true posterior loss, or to bound (2)–(4) averaged over the projected long arc at the same calibration. Pointwise projection estimates allow $\lambda_t$ as large as $N$. The sign with $E=e^{-L^2}$ shows why positivity, a Gaussian crossing and bounded heat cannot suffice by themselves. A Wilson argument must use the spatial measure and the active scale. No Wilson counterexample is implied.

[drift49.py](drift49.py) · [DRIFT49.txt](DRIFT49.txt). Run `python3 drift49.py`. Exact rational posterior tests include unequal weights and the iid correction. A threshold-dependent two-increment drift tests the exponential and second variations by Gaussian probabilities. Composite Simpson integration with 4096 panels in log precision tests the normal formula to absolute tolerance $10^{-10}$ on two examples. The waited norm uses energies $1,10^{-3}$ and amplitudes $1,e^{-100}$. Only the posterior identities use exact arithmetic. Floating-point and quadrature errors are uncertified. These are diagnostics of the algebra, with no asymptotic inference.

## 5. Source boundaries

Read the pinned goal and openings, [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round48.md), [sources48](sources48.md), the linked main arguments and [GC47](tgcritic47.md). The default-branch code search for “Wilson posterior variance” returned no files. The same open-PR query returned [#10114](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10114), whose description concerns conditional chart estimates and an open full construction. No estimate was imported. Literature screening of Gaussian posterior covariance and Wilson transfer bounds gave no applicable full calibrated estimate in the material screened. Compared Joseph Lehec, [§2.1, Proposition 1, proof](https://arxiv.org/pdf/1006.3028#page=3) on the change of measure for an adapted translation. In (1) both signs use the same predictable function and the two stochastic exponentials cancel their linear parts before integration. The argument was given directly for increments.

Reused [reading-openai](reading-openai.md) and read the following passages from the original OpenAI math tree at d8a83e95. These are method comparisons. No number-theoretic assertion is an input.

* [Euclidean, ew.tex 263–295](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L263-L295) uses both signs of a variation and a shifted Gaussian to separate even moments on a hemisphere, followed by a copying observation for a label in a convex hull. The identical endpoint factors in (1) are essential. A duplicated draw gives a different Wilson law.
* [Arithmetic, 7471–7573](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7471-L7573) absorbs signs of complemented identity minors, then counts degree tables only after fixing scores on each sector. Here the antisymmetric difference is taken before averaging. Replacing it by two unsigned squares would lose the decrement at small $\Delta$.
* [Simultaneous, 8273–8351](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L8273-L8351) prices the gain of a row only after appending coordinate readings and comparing determinant valuations before reduction. The example with determinant $p$ switches maximizing bases at radius one. The common denominator $M$ in (4) must likewise be retained during a comparison. There is no valuation certificate for this positive real kernel.
* [Adelic, 9349–9465](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L9349-L9465) compares split and cyclic subtraction using separate buffer controls for high and low digits, with a fresh register to test displacement. The upper cap there does not alone control a missing carry. No independent buffer digits occur in the posterior. The explicit defect in (2) is required by the weight identity.
* [Dedekind, 7485–7589](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7485-L7589) bounds the carry across three precision ranges, removes a final copying operation to isolate two nonnegative losses, and requires the cumulative digit loss to be negligible on a smaller scale. The integrated second variation in (1) avoids a separate loss per observation. No arithmetic product formula or integer split is asserted here.

The distinct November outline of Levent Alpöge with Claude and the December Alpöge–Anonymous–Claude distribution are treated separately in [reading-alpoge](reading-alpoge.md). The present use is limited to that distinction. No theta lift, divisibility, Lean replay or formal verification enters.
