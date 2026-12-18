# TT60. One grid sees the whole slow space

18 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-tensor60. Same-lineage research at [0252b89](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/0252b89283a52d0b7b9efa1575f92ca56ecb458f). No independent verification or empirical input.

An unconditional Wilson estimate below controls the norm error of **every** slow vector on **every** eligible product integration grid. Two such grids suffice for a binary prediction test, with a quadrature error independent of arc length at fixed spatial side. The integrated loss estimate needed for a gap is open.

## 1. Simultaneous comparison on two rows

Use the isotropic Wilson SU(2) action $\beta\sum_p(1-\tfrac12\operatorname{ReTr}U_p)$, $\beta\ge2$, probability Haar, periodic spatial side $n\ge4$. Keep temporal links in the path integral. Use [HD54 §1](hard54.md)'s symmetric positive gauge-projected transfer $T$ with the spatial half factors, $R=T/\|T\|$, $K=R^d$, $d\ge2$ integer, in row Haar coordinates. Thus $K$ has a continuous positive kernel. Write $x_{2d}=\operatorname{Tr}K^2-1$, with all invariant sectors.

At a selected row gauge a rooted spanning tree to identity. The remaining $m=2n^3+1$ spatial links have product Haar **reference** by triangular changes. Indeed condition on the tree values and apply the determined vertex rotations to each remaining edge. Separate row gauges leave $K$ unchanged by the temporal integrals. Use an arbitrary positive probability cubature on each remaining unit quaternion, exact on polynomial restrictions through degree $D$. For $0<\eta\le1$ take
$$
 C_\beta=12e^3\beta^{3/2},\quad L=\log(8m C_\beta/\eta),\qquad
 D=\left\lceil\max\{\sqrt{24\beta L},2L\}\right\rceil .
$$
For example write the quaternion as $(\sqrt t e^{ia},\sqrt{1-t}e^{ib})$ in $\mathbb C^2$. Under Haar, $t$ is uniform on $[0,1]$ and the two angles independently uniform, as follows by normalizing two complex Gaussians. Use $D+1$ equally spaced points per angle and $\lfloor D/4\rfloor+1$ Gauss–Legendre points in $t$. Surviving monomials have paired complex exponents and degree at most $\lfloor D/2\rfloor$ in $t$. This uses $O((D+1)^3)$ symbols per link. All rotated versions work.

Let $A$ denote any such row grid, points $a$ and product weights $w_a$. Define $(L_A g)_a=\sqrt{w_a}(Kg)(a)$, and for another possibly different grid $B$, $C_{ab}=\sqrt{w_a w_b}K(a,b)$. The matrix may be rectangular. Then
$$
 \begin{aligned}
 e^{-\eta}K^2(x,z)&\le(L_A^*L_A)(x,z)\le e^\eta K^2(x,z),\\
 \left|\sum_a w_a |f(a)|^2-\|f\|_2^2\right|
 &\le (e^\eta-1)t^{-2}\|f\|_2^2
 \qquad (0<t\le1,\ f\in\mathbf1_{[t,1]}(K)L^2),
 \end{aligned}\tag{1}
$$
$$
 e^{-4\eta}\frac{\|C\|_{\rm HS}^2}{\|C\|^2}
 \le 1+x_{2d}\le e^{4\eta}\frac{\|C\|_{\rm HS}^2}{\|C\|^2}.        \tag{2}
$$
The vector is in its continuous version. In stationary coordinates sample $\psi f$ for the unit positive Perron vector $\psi$. The same inequality holds after any waiting time and normalization **within that band**. There is no factor for the number of vectors, their suprema or a lower bound on an event probability.

**Proof.** In a join of two arcs, at any one remaining link $q$ the full integrand with all other variables fixed is a positive constant times $\exp(r(u\cdot q-1))$, $|u|=1$, $0\le r\le6\beta$. There are four spatial and two temporal plaquettes, using both half factors. This assertion applies after fixing the tree as above and before integrating the two interiors. The Haar integral of this exponential is at least $C_\beta^{-1}$ by a cap of geodesic radius $\beta^{-1/2}$ about $u$. Its mass is at least $\beta^{-3/2}/12$ by the density $(2/\pi)\sin^2\theta$ and the exponent is at least $-3$ there.

As in [TT57 §2](tensor57.md), write the exponential as $E\cos(J\theta)$ with $\cos\theta=u\cdot q$ and $J$ the difference of two independent Poisson variables of mean $r/2$. Deleting $|J|>D$ gives a polynomial. Its uniform error is bounded by $2\exp[-\min(D^2/(24\beta),D/2)]$ by using $\log E e^{sJ}\le6\beta s^2$ at $s=\min(1,D/(12\beta))$ and both signs. Thus absolute integration error is at most $4e^{-L}$ for any allowed grid, and relative error at most $\eta/(2m)$. Replace one link at a time. Positivity propagates this comparison with arbitrary values of all other links and with any remaining integrations or sums. The total ratio is within $e^{\pm\eta}$, giving the first line of (1). This compares integrated weights. The pointwise exponential at the wrong end of the sphere need not be relatively approximated by the polynomial.

Consequently $|(L_A^*L_A-K^2)g|\le(e^\eta-1)K^2|g|$, giving norm error at most $e^\eta-1$. For $f$ in the band write $f=Kg$ with $\|g\|\le t^{-1}\|f\|$. This proves (1). For every positive integer $r$,
$$
 e^{-2r\eta}\operatorname{Tr}K^{2r}
 \le\operatorname{Tr}(CC^*)^r\le e^{2r\eta}\operatorname{Tr}K^{2r}.
$$
Indeed the cycle alternates the two grids, each occurrence summed separately even when the grid is repeated. Apply the same row comparison to the $2r$ joins. Use $r=1$ and then take $r$-th roots as $r\to\infty$ at fixed cutoff. Since $\|K\|=1$ and $\|K\|_{\rm HS}<\infty$ this gives (2). The unknown scalar $\|T\|^{-d}$ cancels from its quotient. Only two rows per period are changed. Replacing every time step would charge many more joins.

In fact for all ordered singular values $s_k$ of $C$ and eigenvalues $\lambda_k$ of $R$ in decreasing order, padding by zero and starting at $1$,
$$
 |s_k^2-\lambda_k^{2d}|\le e^{2\eta}-1,\qquad
 |s_k^2/s_1^2-\lambda_k^{2d}|\le2(e^{2\eta}-1).
$$
Compare $CC^*$ to $L_A L_A^*$ by gluing over $B$. Its pointwise relative error is at most $e^\eta-1$, giving norm error at most $(e^\eta-1)e^\eta$ since $\|L_A^*L_A\|\le e^\eta$. The nonzero spectrum of $L_A L_A^*$ equals that of $L_A^*L_A$. Apply min-max twice using (1), then $s_k^2/s_1^2\le1$. The same two grids work for all durations, though computing their entries still involves the entire arcs. Summation of an additive spectral error over all indices would lose (2).

The one-link scale cannot be arbitrary if one wants a relative upper uniform in the local tilt. A $Q$-point rule has an atom of weight at least $1/Q$. Align $u$ to that atom at $r=6\beta$. The integral is at most $c\beta^{-3/2}$ by the same radial density with $1-\cos\theta\ge2\theta^2/\pi^2$. A factor-two upper therefore needs $Q\ge c'\beta^{3/2}$. This concerns the uniform one-link comparison only.

## 2. A binary source with bounded initial cost

Use the ordinary period-$2d$ integrand with the two specified grid reference laws at $0,d$ and all other variables continuous. The joint mass of the selected rows is $P(a,b)=C_{ab}^2/\|C\|_{\rm HS}^2$. Let $Q$ be the product of its marginals. Draw two independent such circles and an independent fair sign $\sigma$. For $+$ disclose $Y$ the zero row of the first circle, for $-$ that of the second. In both cases keep the first circle's rows $X_i$ at $\pm i$, $1\le i\le d$, counting the final one once. Write
$$
 F_i=E[\sigma\mid Y,X_i],\quad v_i=E F_i^2,\quad
 \Delta_i=v_{i-1}-v_i\quad(2\le i\le d).
$$
The final display has the equally weighted mixture of $P,Q$. Thus $v_d=\tfrac12\sum(P-Q)^2/(P+Q)$. Factorization across the pair $X_{i-1}$ gives $E[F_{i-1}\mid Y,X_i]=F_i$, so $\Delta_i=E(F_{i-1}-F_i)^2$ and $v_1\le1$. The other circle supplies a genuinely independent row, even when it is a rare letter.

Let $\rho=\|C\|/\|C\|_{\rm HS}$. The affinity $A_0=\sum\sqrt{PQ}$ is the contraction of $C/\|C\|_{\rm HS}$ against the two square roots of the marginals. Thus $\rho^3\le A_0\le\rho$. Indeed each marginal dominates $\rho^2$ times the square of the corresponding positive top singular vector, by summing the squared row or column entries in a singular basis. Also $A_0=E\sqrt{1-F_d^2}$, hence $1-v_d\le A_0\le\sqrt{1-v_d}$. Therefore
$$
 \boxed{\quad 1-e^{2\eta}(1+x_{2d})^{-1/2}\le v_d,\qquad
 1+x_{2d}\le e^{4\eta}(1-v_d)^{-2},\qquad
 v_d\le1-e^{-12\eta}(1+x_{2d})^{-3}.\quad}                         \tag{3}
$$
These estimates are uniform in the two chosen grids. A hidden level with $R^d$ eigenvalue tending to one forces $v_d\ge1-e^{2\eta}/\sqrt2-o(1)$ on **each** grid.

### A variational bound on the actual Wilson path

At $2\le i<d$ put $x=X_i$. For a smooth tangent field $W=W(Y,x)$ take the raw weighted divergence on the first path,
$$
 H_W=-\operatorname{div}_x W + d_x V(W),\qquad V=\beta\sum_p(1-\tfrac12\operatorname{ReTr}U_p).
$$
All links entering the incident plaquettes are kept. Put $A_W=E[H_W\mid Y,x]$ and
$$
 b_i(W)=\frac{(E F_i A_W)^2}{E(H_W-A_W)^2}
       \ \le\ \Delta_i,                                             \tag{4}
$$
with zero quotient for zero denominator. Indeed $\sigma,Y,X_{i-1}$ are unaffected by integrating $x$ at fixed remaining links. Both $E \sigma H_W$ and $E F_{i-1}H_W$ vanish by integration by parts on the row spheres. Hence the numerator before squaring is $E[(F_i-F_{i-1})(H_W-A_W)]$, proving (4). Subtracting the conditional mean removes every term readable from $Y,x$ alone, including the full spatial force. Equivalently $H_W-A_W=-\beta (S-E[S\mid Y,x])\cdot W$ for $S$ the sum of both transported temporal neighbors per link in the first path. The sign conditional mean must stay attached to the same display.

For an explicit sufficient bound let $D_i^*$ be divergence adjoint to the gradient under the first pair-of-rows law conditional on $Y$. Differentiating its positive density gives $D_i^*W=A_W$. Further,
$$
 E(H_W-A_W)^2+\|A_W\|_2^2=E H_W^2
 \le \mathcal H_i(W):=E[\|\nabla W\|_{\rm HS}^2+(2+18\beta)|W|^2].
$$
For completeness, integrate $W\cdot\nabla H_W$ against the full conditional law with the other links and sign fixed. Commuting the divergence with the covariant derivative gives $\operatorname{Ric}(W,W)$, and integrating the derivative on $\nabla W$ cancels its drift term, leaving $\sum_{jk}\nabla_jW_k\nabla_kW_j+(\operatorname{Ric}+\operatorname{Hess}V)(W,W)$. Bound the first sum by the squared derivative norm. Product unit spheres have Ricci $2I$. A spatial square contributes at most $\beta(\sum_{e\in p}|W_e|)^2$ by twice differentiating the quaternion product on link geodesics. Four spatial incidences and two temporal squares with just one varied link give $18\beta|W|^2$ in total. The selected rows are never adjacent. Compare [CR58 §3](critic58.md).

For $0\le r<1$, $C_0>0$, $j\ge1$, whenever $v_i>0$ and
$$
       \|A_W-F_i\|_2\le r\sqrt{v_i},\qquad
       \mathcal H_i(W)\le C_0 j v_i,                                \tag{5}
$$
one gets $v_{i-1}\ge[1+(1-r)^2/(C_0j)]v_i$. A direct test uses (4) with $b_i(W)\ge c v_i/j$. No estimate on all fields or on a Gaussian precision integral is required.

Take $\eta=10^{-4}$, $n=4d$, $2d\ge1024$. It suffices to reach $v_i\le1/100$ anywhere, or to have $k\log(1+c/j)\ge\log100$ at $k$ successful steps before the last row. Indeed use monotonicity and $v_1\le1$. Then (3) gives $x_{2d}<1/44$. For example $d=m_0 j$ allows fixed large $m_0$ and a fixed positive fraction of successful steps with common $c>0$. This removes the initial area price of the information iteration in CR58 at the expense of changing the source and the conditional law. At a fixed spatial aspect the first few radii may nearly determine the sign. Uniform loss there is unnecessary.

For $a\downarrow0$, $d\to\infty$, $ad\le D_0$, this seed on the specified cubes, given [HD54 (1)](hard54.md), [PE55](period55.md) and [PB55 §5](pinned55.md), yields rate at least $(\log44-3.775)/(2D_0)$, enlarging first at each fixed coupling. Only with common convergent means and reflected Grams on a total family and a nontrivial strongly continuous reconstruction does this exclude a second invariant and bound every vacuum-complement norm ratio by the exponential of minus that rate times the physical increment, even after arbitrary waits. [GA30](activation30.md) instead tests a logarithmically growing physical period on diverging sides with differenced local probes. Its coverage and zero sector do not follow from a finite-dimensional norm comparison. A sufficiently large lower bound on the quotient in (4) at the requisite radii, matching and field identification remain open.

## 3. Remove the outer force and use two independent conditional draws

Here is a single sufficient average for the dynamics, without derivatives or separate estimates at every radius. At display $D_i=(Y,X_i)$, take only $S^-$, the two adjacent **inner** rows $X_{i-1}$ transported by the intervening temporal links to the frames of $X_i$. Thus $S^-$ consists of $6n^3$ unit quaternions. For any bounded measurable real ambient array $U_i(D_i)$ of the same shape write $z=U_i\cdot S^-$. Draw $(\sigma,z),(\sigma',z')$ independently conditional on this same display. Then
$$
 L_i=E\left[(\sigma-\sigma')(z-z')-\tfrac12(z-z')^2\right]\le\Delta_i.
 \tag{6}
$$
Indeed, conditional on $Y,X_{i-1}$ the intervening temporal links and exterior carry no further sign information. The crossed expectation is twice $E[(F_{i-1}-F_i)(z-E[z\mid D_i])]$. The subtracted term is the squared norm of the centered $z$. Complete the square. At fixed display the optimal vector solves
$$
 \operatorname{Cov}(S^-\mid D_i)U_i=\operatorname{Cov}(S^-,\sigma\mid D_i).
$$
The covariance is definite by positive density of the free inner rows and temporal links. At fixed cutoff the solution is bounded by compactness and continuity. No uniform conditioning of this system follows.

To see the improvement over (4), the outer neighbors $S^+$ with their transports are conditionally independent of the inner variables and sign given $D_i$, by cutting the first circle at $X_i$. They contribute only additional conditional variance to the denominator there. In fact $E F_i A_W= \beta E\operatorname{Cov}(\sigma,S^-\cdot W\mid D_i)$ by $E\sigma H_W=0$. Taking $U_i$ a scalar multiple of $W$ and optimizing the scalar in (6) thus gives at least (4). The full ambient array also permits radial tests.

Take $q=200^{-1/(d-2)}$, choose $i$ with probabilities $(1-q)q^{d-1-i}/(1-q^{d-2})$ on $2,\ldots,d-1$. Use the two conditional copies above. A sufficient **open** bound, on the same shape as §2, is
$$
 E\left[\sigma\sigma'-
 \frac{q}{1-q}\left((\sigma-\sigma')(z-z')-\tfrac12(z-z')^2\right)\right]
 \le\frac{1}{199}.                                                   \tag{7}
$$
Indeed $E[\sigma\sigma'\mid D_i]=F_i^2$. Iterate $v_i\le qv_{i-1}+(1-q)v_i-qL_i$, with $v_1\le1$, then $v_d\le v_{d-1}\le 1/200+(199/200)/199=1/100$. Signed errors may cancel. Compare [WT56 §2](weighted56.md)'s different prediction and propagation. This test has only one binary label, with no unknown Perron function in sampling. It still needs the full conditional covariance with the transported inner neighbors.

**Cost.** One conditional sample can reuse the original path and sign. For the other, pin the first path's $X_i$. Separate the two zero rows by cutting their four adjacent temporal crossings. Generate the remaining two open paths independently at the given pins, with their grid references at time $d$. Use the fixed zero row $Y$ and one independent zero row drawn with its spatial action from its grid reference. Assign these rows by one fresh fair sign. The factor $w_Y$ and its spatial Boltzmann weight, and the product of open normalizers, are common to the alternatives. At each missing crossing use [SC56 §1](cost56.md)'s tree draw. The root temporal link is Haar and each child has the tilt of its tree plaquette, with normalizer $\int e^{-\beta(1-\operatorname{Re}q)}dq$ independent of all other values by translation or inversion. Here $\operatorname{Re}$ denotes quaternion scalar part. Each such draw takes $O(\beta^{3/2})$ expected Haar proposals by the cap bound. Accept against the remaining $4(2n^3+1)$ temporal plaquettes, regenerating everything on rejection. Thus at most $e^{8\beta(2n^3+1)}$ proposals are needed in expectation, uniformly including the rarest $Y$.

The open paths and original circles can be sampled by [SC56 §2](cost56.md)'s bisection. Assign every oriented link to its base site. On $n=4d$ first halve just the three spatial directions. At most $18(2d)n^2$ faces cross, counting two cuts per direction including wrap. Then halve all nonsingleton directions at every stage. At longest side $s$ at most $24s^3$ faces cross, and $s$ decreases by a factor at most $2/3$. On each branch the total is at most $9n^3+24(27/19)(n/2)^3<14 n^3$. Draw leaves from their own product references with any pins and accept each join against its crossing factors, regenerating its children on failure. The inverse acceptance floors multiply down each branch. Hence the remaining cost per path is $O(d n^3)e^{28\beta n^3}$, with the free zero row available by direct rejection at cost $O(n^3)e^{6\beta n^3}$. Together this gives $O(d n^3)e^{45\beta n^3}$ including the conditional sign. These are idealized exact draw and face evaluation counts with the grid references available, excluding evaluation of the chosen predictor. They give no practical algorithm. If $|z|\le B_0$ then one score in (7) is bounded in magnitude by $H=1+q(4B_0+2B_0^2)/(1-q)$. A mean of independent displays and replications has variance at most $H^2$ divided by their count. Adaptive fitting needs fresh validation or simultaneous error bounds. Copying both values gives score one. Resampling $Y$ or $X_i$ also changes the target.

## 4. Controls and a failure mechanism

The following finite transfers are outside Wilson. Use exact summation, $\eta=0$. For a reversible bit with stationary rare probability $p$ and half-period step $B=tI+(1-t)\mathbf1(1-p,p)$ the thermal table is $P_{jk}=B_{jk} B_{kj}/(1+t^2)$. This is a true symmetric transfer after stationary conjugation and taking the positive $d$-th root, which replaces $t$ by $t^{1/d}$.

* At $t=1/16$, $p=1/2$, $v_d=0.00389099\ldots$ passes. For $p\to0,t\to1$ the thermal table tends to two equal diagonal masses, so $v_d\to1/3$, even though the same comparison on the stationary pair goes to zero. A single collapsing level also fails after tensoring an independent transfer, by (3) applied to their full rows. The ratio after any wait on that eigenvector for another $d$ steps is $t$. At physical half-length fixed, $t\to1$ collapses the rate.
* On $N$ uniform states take the same reset form with $t=1/(16\sqrt N)$. The gap stays bounded below at fixed duration. The thermal coincidence mass is $u=[1+(N-1)t]^2/[N(1+(N-1)t^2)]\to1/257$. Its independent counterpart is $p_0=1/N$. Conditional on coincidence or its complement the two tables agree, so $v_d=(u-p_0)^2/[(u+p_0)(2-u-p_0)]\to1/513$. This passes despite diverging mutual information $u\log N+O(1)$, as in [CR59 §3](critic59.md). Large multiplicity can also reject a gapped comparison. Keeping $t=1/16$ fixed and sending $N\to\infty$ gives $x_{2d}=(N-1)t^2\to\infty$.
* The linear predictor (6) need not see all of $\Delta_i$. Replace a bit by two signs with that bit as their product, each representation equiprobable independently at every visit. In symmetric coordinates replace the one-step matrix $D$ by $JDJ^*$ where $J$ is the isometric lift to normalized constant vectors on the two fibers. Positivity of entries and PSD survive and powers telescope. Each inner sign separately has zero mean conditional on the underlying bit path and the display. For a predictor linear in just these two signs, (6) is at most zero although the actual bit drops can be positive. This refutes a universal linear recovery claim. It does not refute the Wilson estimate, where the temporal transports enter the tested variable. A nonlinear mark of the inner data obeys the same square completion if the linear test loses the signal.

**Next test.** Bound (7) on one pair of grids at growing coupling. First test the normal equations in (6) with inner data only. If linear projection loses a nonvanishing fraction of the required weighted drop, retain products around small transported loops and charge their conditional second moments. Keep the simultaneous comparison (1)–(2) even if this predictor fails. Replacing a grid by a hand-picked set of high stationary mass has no comparable guarantee.

## 5. Readings and scope

Reused [the code reading](reading-openai.md) and [TT58 §5](tensor58.md), with fresh original LaTeX reads at OpenAI's [d8a83e95](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints). These were selected arguments only.

* [Simultaneous comparison, lines 218–255](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L218-L255) puts the pointwise bounds on a single support before averaging. [4790–4878](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L4790-L4878) decouples by translation to a constant reading, then attaches a difference to exchange inputs. [10289–10353](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L10289-L10353) requires each input window to supply the requested output for a two-factor exchange. Here each grid works before choosing a vector or taking a trace power. The two input changes $A,B$ each pay for a whole integrated join, and both differences in (6) need fresh data at the same display. Wilson weights supply neither the floor taps nor a number-field height.
* [Euclidean curvature, 195–214](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L195-L214) derives the squared midpoint inequality by rescaling to rays and bounding opposite cosines. Here the square completion uses ordinary conditional Hilbert norms. [Arithmetic tensor geometry, 2373–2418](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2373-L2418) averages consistent signs and permutations with replication cost exponential in tensor power at fixed cosine below one. Our cyclic comparisons use deterministic positive sums.
* [Adelic swap, 14509–14558](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14509-L14558) subtracts the baseline squared cost before controlling tails. [Dedekind assembly, 7290–7364](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7290-L7364) charges the carry above, then discards it for the lower comparison before exploiting fresh digits. In (4) subtracting the readable force is exact. Erasing a correlated hidden label would break (3).

Compared [AL26P](alpoge26-poly.md) and [AL26S](alpoge26-spectrum.md) on pointwise positive polynomial approximation and exact cubature, [TT57](tensor57.md), [TT56](tensor56.md), [BS56](bounded56.md), [CR58](critic58.md) and [CR59](critic59.md). Default-branch and open PR queries included “Nyström Wilson transfer”, “Wilson Haar cubature”, “Wilson thermal posterior signs” and “conditional Hellinger”, with no hits. Christian B. Mendl and Folkmar Bornemann, [§§2.2–2.3 (10)–(13)](https://doi.org/10.1007/s10955-021-02736-y), give the positive-weight Nyström matrix and dominant-eigenvalue method for classical chains. Their asymptotic fixed-kernel estimates do not supply a uniform refinement margin. No arithmetic or numerical convergence theorem enters (1)–(7).

Run [tensor60.py](tensor60.py) with Python 3, NumPy and SciPy. Rational checks cover the seed, bit and reset probabilities and a full ten-step bit circle with its conditional covariance loss. Information, the one-link Wilson divergence with six identity staples and joined tilted Haar weights are floating diagnostics. A separate SU(2) rotor control uses convolution with normalized $e^{\beta\operatorname{Re}q}$ projected on class functions. In characters $\chi_{\ell-1}(\theta)=\sin(\ell\theta)/\sin\theta$ the multiplier is $I_\ell(\beta)/I_1(\beta)$ for $\ell\ge1$ by central convolution and integrating the sine product with the class density. Independently, its two-step kernel before class averaging is the spherical integral with tilt length $\beta|x+y|$, divided by the two one-step normalizers. Average the relative direction cosine uniformly on $[-1,1]$ and compare two different class grids against the Bessel spectrum. No large-volume Wilson integral is evaluated.
