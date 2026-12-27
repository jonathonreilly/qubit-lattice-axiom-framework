# GP223. A four-component prediction at one weak Gaussian observation

27 December 2026 UTC. Working proof for the ordinary isotropic pure four-dimensional Wilson SU(2) circle, probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$, $\beta\ge2$. Use the true normalized transfer, both spatial half weights and integrated temporal rotations as in [CT222](cycle222.md). Use spatial side $R\ge8$, $V=R^3$, and period $N$ with $2\le u$ and $u+1<N$. The aim is to keep the exponential rate of the full information decrease, including arbitrarily weak signals. We get a volume-independent comparison with a single bounded vector and a simultaneous lower on its loss across time. The size of this loss relative to the surviving signal over a fixed physical interval remains open.

## 1. The experiment and bounds

Put $X=X_0,\ Y=X_1,\ Z=X_{1+u}$. Transport $X_2$ to the frame of $Y$ by the intervening temporal links at the two ends of each spatial edge, and call the result $W$. Set $A=Y+W$ in quaternion coordinates. Independently conditional on the field, form one Gaussian reading on each of the $3V$ edges, in any fixed order,
$$
                 G_i=\sqrt\beta A_i+N_i,\qquad N_i\sim N(0,I_4).
$$
All normals are independent. For an independent uniform index $i$, retain $H=(i,X,G_{<i})$. Use at this single edge a new display $g_s=\sqrt s A_i+N'$ with its own standard normal, $0<s\le1$. Set $C=(H,g_s)$ and
$$
 M_u=E[A_i\mid C,Z],\qquad
 R_s(u)=E|M_u-E[A_i\mid C]|^2,\qquad J(u)=\frac{I(G;Z\mid X)}{3V}.
$$
In particular $R_s\le4$. Use the prefix with its original strength, in both predictions. This procedure needs no tree, and even on the last edge keeps just a first moment on the displayed side.

Write $Q_{1,u}=I(Y;Z\mid X)$. For absolute $c,C_0>0$ and integers $d\ge1$ the bounds are
$$
 \begin{split}
 \frac{Q_{1,u}}{3V}\ \le\ J(u)&\le \frac{2Q_{1,u-1}}{3V},\\
 c R_s(u)&\le J(u) \\
 &\le e^{C_0\beta}
  \left[ (4\beta/s)^d\,s R_s(u)
       +\left(\frac{8e\beta}{d+1}\right)^{d+1}\right].
 \end{split}                                                       \tag{1}
$$
These hold before limiting or dividing by a measured signal. The lower $c R_s$ has no charge growing with coupling, number of edges or waiting time. The converse has an adjustable price. At fixed $\beta$, take any $a>0$ and $d=\lceil(a+1)u/\log u\rceil$ for large $u$. The additive term including its prefactor is at most $e^{-au}$ eventually. The multiplier on $R_s$ is $e^{o(u)}$ even for $s=s(u)$ with $\log(1/s)=o(\log u)$. Thus one may take $s=1$ at every large cutoff or send the single observation strength slowly to zero, e.g. $s=1/\log(2+u)$. For the failure of a fixed fraction on soft terminal observations see [OP223](obstruction223.md). The tensors of orders through $d$ enter the proof, not the reading.

**Normalization.** Write $K=T/\|T\|$ and $B$ for the spatial half weight. Up to constants independent of the rows, the joint density of $X,Y,W,Z$ is
$$
 K(X,Y) B(Y)\exp(\beta Y\cdot W)B(W)
 K^{u-1}(W,Z)K^{N-u-1}(Z,X).
$$
Here $Y\cdot W$ sums over all links. The displayed crossing alone was put in temporal gauge by Haar invariance, since the next kernel is separately invariant at its ends. The physical trace normalization is unchanged. Integrating out $Y$ gives precisely the joint law of $X,X_2,Z$ with $W$ in the middle argument, by vertex averaging. Multiplying by the Gaussian likelihood for $G$ cancels the entire cross term by $|Y+W|^2=6V+2Y\cdot W$. Consequently conditional on $X$ the variables $Y,G,W,Z$ form a Markov chain in this order. In particular
$$
 I(Y;Z\mid X)\le I(G;Z\mid X)\le I(W;Z\mid X)=Q_{2,u-1}.
$$
Use [CT222 (5)](cycle222.md) for the upper in (1). The crossing itself occurs in [GC202 §2](cut202.md) and [ML212c §2](martingale212c.md). Omitting $W$ from the display would lose the separating property. For $s<\beta$ it is only the one-edge experiment that changes.

## 2. The first moment pays for its own information

By the chain rule $J=I(g_\beta;Z\mid H)$ with a fresh active noise. Combine $g_s$ with an independent reading of $A_i$ at strength $\beta-s$. An orthogonal transformation gives $g_\beta$ and an independent standard noise. Conditional on $C$, every unit scalar projection of the new reading is subgaussian about its mean with variance parameter $1+4(\beta-s)$ by the Gaussian formula and the range $[-2,2]$ for projections of $A_i$. For the latter bound, the second derivative of the log moment is the variance under a tilt, at most four. Test the conditional KL on a linear function in the direction of the difference of means with and without $Z$ and optimize its coefficient. The chain rule gives
$$
 J-I(g_s;Z\mid H)\ \ge\
    \frac{\beta-s}{2(1+4(\beta-s))}R_s\ \ge\ R_s/10.               \tag{2}
$$
The identity and the first inequality work at all $0<s<\beta$. This argument does not sum the information of a repeated common source across several independent reconstructions.

For the other direction let $\mu,\nu$ denote the conditional laws of $A_i$ given $(H,Z)$ and $H$ respectively, for a fixed pair of conditioning values. With standard Gaussian measure $\gamma$ in four dimensions the active densities relative to $\gamma$ are
$$
 f_t(y)=\int e^{\sqrt t\, y\cdot a-t|a|^2/2}\,d\mu(a),\qquad
 p_t(y)=\int e^{\sqrt t\, y\cdot a-t|a|^2/2}\,d\nu(a).
$$
Their log ratio gradient at $s$ is $\sqrt s$ times the difference of posterior means at the same $y$. In particular, averaging against $f_s\,d\gamma$ and then $(H,Z)$ gives relative Fisher information $sR_s$.

The law $p_s\,d\gamma$ has Poincaré constant at most $1+8s e^{2s}$. To verify this, condition a function on its shift $v=\sqrt s a$. Its within-shift variance is bounded by the mean squared gradient by Gaussian Poincaré (also by expanding into orthogonal Hermite degrees, with gradient weight the degree). For the variance of the means take half the squared difference for two independent shifts $v,w$ and integrate the gradient along their connecting segment with a common noise. Cauchy costs $|v-w|^2/2\le8s$. At fraction $r$ the intermediate Gaussian density is the geometric interpolation of the two densities times $\exp(r(1-r)|v-w|^2/2)\le e^{2s}$. Bound the geometric interpolation by the arithmetic one and average. Apply the resulting estimate to $\sqrt{f_s/p_s}$. The integral of $(\sqrt{f_s}-\sqrt{p_s})^2$ is at most twice the variance since the affinity lies in $[0,1]$. Thus
$$
 E\int(\sqrt{f_s}-\sqrt{p_s})^2d\gamma
               \le (1+8s e^{2s})\,s R_s/2.                        \tag{3}
$$
All functions and gradients here have at most exponential growth in $|y|$ at fixed strength. These comparisons are on **one** link after conditioning. A whole-row mixture estimate by the same proof would incur an exponential in volume.

## 3. Tensor coefficients at two observation strengths

Use the same random $(H,Z)$ in every term. Define
$$
 D_t=E\int(f_t-p_t)^2d\gamma
    =\sum_{\ell\ge1}\frac{t^\ell}{\ell!}
        E\left\|\int a^{\otimes\ell}\,d(\mu-\nu)(a)\right\|^2 .       \tag{4}
$$
Indeed the Gaussian integral of two likelihood factors is $e^{t a\cdot b}$. Expand it against two copies of the signed measure in this same context, using $|a|,|b|\le2$ for absolute convergence. The square uses the ordinary Euclidean tensor norm. Each expected square is at most $4\cdot4^\ell$. The constant term cancels by normalization. Independence is inside the square conditional on the context.

We use the following two uniform bounds with absolute $C_1$,
$$
                  D_{s/2}\le C_1 s R_s,\qquad J\le e^{C_1\beta}D_{2\beta}.
                                                                    \tag{5}
$$
Here are details removing a possible Gaussian tail loss. Write $h_t=f_t-p_t$. The Ornstein–Uhlenbeck averaging operator $U$ with correlation $1/\sqrt2$ gives $h_{t/2}=Uh_t$, immediately on each exponential. Its symmetric kernel $L(x,y)$ relative to $\gamma$ has
$$
 \int L(x,y)^2\,d\gamma(x)
       =(1-1/4)^{-2} e^{|y|^2/3}
$$
by composing the Gaussian transitions to correlation $1/2$ and evaluating on the diagonal. Therefore
$$
  \iint L(x,y)^2 e^{2\sqrt t |y|}\,d\gamma(x)d\gamma(y)
       \le C e^{Ct},
$$
also with $x$ in the weight, by completing the square. Since $f_s,p_s\le e^{2\sqrt s |y|}$,
$$
 \int h_s^2 e^{-2\sqrt s |y|}d\gamma
               \le4\int(\sqrt{f_s}-\sqrt{p_s})^2d\gamma .
$$
Apply weighted Cauchy to $Uh_s$ and use (3) to get the first bound. For the other use
$$
 D_{\rm KL}(f_\beta\gamma\Vert p_\beta\gamma)
   \le \int h_\beta^2/p_\beta\,d\gamma
   \le e^{2\beta}\int h_\beta^2 e^{2\sqrt\beta |x|}d\gamma(x)
$$
by the lower bound on the mixture. Insert $h_\beta=Uh_{2\beta}$, apply Cauchy and integrate. Averaging proves (5).

In (4) through degree $d$ compare $D_{2\beta}$ to $D_{s/2}$ term by term at cost $(4\beta/s)^d$. The rest sums to at most $4 e^{8\beta}(8e\beta/(d+1))^{d+1}$ by the exponential series and factorial bound. This proves (1). In particular an exponential estimate at weak strength on the one posterior mean suffices without a cutoff on the spectral degree of the actual field. Fixed truncation of the tensor series has no such justification.

## 4. A loss in physical time with all spatial positions charged together

Keep the same $s$, order and period as the lag increases. In the following $u+h+1<N$, $h\ge1$. Define $Z_v=X_{1+v}$. Conditional on $C$ the prediction $M_{v+1}$ is the conditional mean of $M_v$ given $C,Z_{v+1}$, since $Z_v$ screens the earlier data on the arc started at $X$. Thus
$$
 0\le R_s(u)-R_s(u+h)=
       \sum_{v=u}^{u+h-1} E|M_v-M_{v+1}|^2 .                        \tag{6}
$$
This is the same late-row experiment at every lag. The equality also holds at fixed side in stationary time. It cannot be deduced by using different minimizing phases at successive lags.

Here is one lower bound with no cost for the number of spatial positions. Color the spatial edges so no two in a color share a plaquette. One may use direction and parity of the transverse sum at even side, or at most 13 colors by the greedy bound from the four incident spatial faces. Write $k$ for the number of colors. At row $Z_v$ let $\mathcal L_c$ contain the original field except the links of color $c$ on just this row, together with the index and all auxiliary noises. Conditional on $\mathcal L_c$ the omitted quaternions $U_e$ are independent, with density proportional to $e^{b_e\cdot U_e}$ and $b_e$ the sum of the six oriented staples times $\beta$. In particular $C,Z_{v+1}$ are retained. Define $V_e=\operatorname{Cov}(M_v,U_e\mid\mathcal L_c)$ as a four-by-four matrix for $e$ of color $c$. Then
$$
 E|M_v-M_{v+1}|^2
 \ \ge\ \frac1k\sum_c E\,\operatorname{Var}(M_v\mid\mathcal L_c)
 \ \ge\ \frac{c_0}k\sum_e E(1+|b_e|)\|V_e\|_{\rm HS}^2 .             \tag{7}
$$
Vector variances use squared Euclidean norm. The first inequality is conditional projection. For the second, the centered link coordinates at distinct edges of the color span orthogonal subspaces on each fiber. Each covariance matrix is bounded above by $C'/(1+|b_e|)$ times the identity, by bounding the mean squared chord to the maximum. In polar coordinates the numerator is bounded by $C'\int_0^\pi \theta^4 e^{-c|b_e|\theta^2}d\theta$ and the denominator below by $c(1+|b_e|)^{-3/2}$. Project onto the separate linear spaces and sum their squared norms. If a first harmonic vanishes the middle term still uses the entire product variance. It equals half the squared change in the prediction on independently redrawing the entire color, in expectation. Replacing this by a sum of full single-coordinate redraw variances can overcount a high-order product by its degree.

The first inequality works if one replaces the color average by **any** one block of links in the row and takes its joint Wilson conditional variance. It does not require that every block can be sampled cheaply. The missing comparison concerns simultaneous variations of the prediction, which can be almost invariant under changes to any one color.

For instance let a common fair bit be read in $n$ independent coordinates conditional on it, each with error $p\in(0,1/2)$, and let $M$ be the conditional mean of the bit on the whole list. Its variance tends to one. Given any half-list, its expected conditional variance is at most $4(2\sqrt{p(1-p)})^{\lfloor n/2\rfloor}$ by predicting the bit from the retained majority, exponential Markov on its errors, and projection. Thus a sum of two block variances need not control the full variance in arbitrary models. This example tests the comparison alone, without the Wilson conditional-product structure. An independent static bit can also pass an information-decrease test while enlarging the invariant space.

## 5. The decisive rate and two controls

Take a sequence of ordinary circles with both spatial side and time length tending to infinity at fixed $\beta$. By compactness one can extract a locally convergent subsequence, then diagonalize the bounded readings for all integer lags. Use the **same sequence** for all lags in (6). By [CT222 §3](cycle222.md) the limits of $Q_{1,u}/V$ equal $\delta_u(\nu)$ of one stationary Gibbs law. Hence (1) gives identical exponential upper tests on unbounded lags for $R_s$ and the one-step information density, allowing a shift by one in the chosen subsequence. Only the comparison from $R_s$ to the information requires the degree choice. In particular, at every sufficiently large $m$ on a proposed tuning $\beta_m\asymp\log m$, the upper
$$
                   R_1(u)\le \exp[-2Mu/m+o(u)]                    \tag{8}
$$
in this limit on unbounded lags with common $M>0$ suffices for the selected-component conclusion of [DI222 §3](decrease222.md). Space and the circle limit precede large lag. The $o(u)$ can depend on the cutoff. A sufficient dynamical estimate is a lower by $\eta R_1(u)$ for the sum of the middle terms of (7) over $h=\lceil Tm\rceil$ consecutive lags at all sufficiently late waits, with fixed $0<\eta<1$, $T>0$. Use (6) and iterate, for instance taking $M<-\log(1-\eta)/(2T)$ at large $m$. It is enough to have this lower in the limit inferior along the common sequence at each fixed lag. Neither the time identity nor the spatial projection supplies that fraction yet.

In the opposite direction [PS223 §8](physical223.md) and its inputs give $R_1(u)\ge \exp[-Cu/\lfloor\beta^{1/5}\rfloor-o_\beta(u)]$ as $u\to\infty$ at fixed sufficiently large $\beta$. Indeed choose $a>C/\lfloor\beta^{1/5}\rfloor$ in (1), use the hard-pin lower there, then absorb the fixed constants into the sublinear term. This leaves (8) possible under logarithmic running. The whole vacuum complement in the selected reflected space, including all earlier waits, is the consumer of (8). A nontrivial total match with converging positive-time pairings and vacuum on the selected sequence, uniqueness on the intended unselected theory and the corresponding results for general groups remain separate. This density does not exclude a single disappearing torus level. Keep [AT221](anchored221.md) for that stronger question. The factor $e^{C_0\beta}$ in (1) also precludes silently reusing the fixed-cutoff proof for a joint limit.

**Massless comparison in any orthonormal basis.** Remove the zero mode from independent real Gaussian oscillators with ratios $r=e^{-\omega}$, $\omega=2\pi |k|/R$. Choose stationary variances $r/(\beta(1-r^2))$ so that the actual transition has cross term $\beta y w$. The innovation variance is $r/\beta$. Use $A=Y+W$ with $W=X_2$, and the identical procedure, allowing arbitrary orthogonal rotations of the retained real modes followed by any ordering and blocks of at most four coordinates. Normalize by the number of blocks, comparable with volume. Conditional on $X$, the covariance of $A$ is bounded by $6I/\beta$ because its modal entries are $r((1+r)^2+1)/\beta$. For a block let $S,T$ be its conditional covariances given $H$ and given $(H,Z)$ respectively, so $0\le T\le S\le 6I/\beta$. A Gaussian update gives
$$
 R_s^{(i)}=\operatorname{tr}[S(I+sS)^{-1}-T(I+sT)^{-1}],
 \quad J^{(i)}=\tfrac12\log\frac{\det(I+\beta S)}{\det(I+\beta T)} .
$$
Integrate the derivatives along $T+t(S-T)$. The trace derivative for the first is $\operatorname{tr}[(S-T)(I+s(T+t(S-T)))^{-2}]$. It follows that
$$
 \frac{2}{\beta(1+6s/\beta)^2}J^{(i)}
                \le R_s^{(i)}\le\frac{14}{\beta}J^{(i)} .
$$
The information sum is basis independent. On $1\le u\omega\le2$ the conditional covariance of $A,Z$ given $X$ equals
$r^{u-1}(r/\beta)(r+1+r^2)$, bounded below by $c/\beta$, and the conditional variance of $Z$ is at most $(1+u)/\beta$. Thus $G,Z$ have squared conditional correlation at least $c/u$ there. Each such mode contributes at least $c/u$ nats. The shell count gives $R_s(u)\ge c/(\beta u^4)$ after spatial division and passage to the limit. On trace circles conditional on $X$ the law is the stationary transition bridge back to $X$ at $N$, so the covariance upper remains true by Gaussian conditioning and the shell calculation converges uniformly at fixed $u$ as $N\to\infty$. This violates (8) and hence the proposed lower fraction. For $r\le e^{-M/m}<1$, stationary time first, $J^{(i)}$ averaged over the blocks is $O_m(e^{-2Mu/m})$ by the same modal formula or (1)'s first line applied directly to the Gaussian crossing. The pilot then passes. These are controls, not Wilson approximations.

**Sampling and a failed simplification.** Sample a true context $(C,Z)$, draw one $A_i$ from each of its two posterior laws given $(C,Z)$ and given $C$, and take their difference. Repeat the pair independently in this same context. The dot product has conditional mean $|M_u-E[A_i\mid C]|^2$ and absolute value at most 16. At tolerance $\epsilon$ the mean from $n$ independent outer experiments has failure probability at most $256/(n\epsilon^2)$ by Chebyshev. This charges four exact posterior draws per replicate and excludes their computational cost. Sharing the same difference across the product adds its conditional variance. Likewise, for (4) two independent latent variables in $e^{t a\cdot b}$ are essential. Raising the overlap of one repeated latent value to a high power would not compute that square. Taking $s=0$ can lose everything on one edge, e.g. a random centered symmetric pair of amplitudes with a label affecting only the radius. At positive $s$ the first moment is taken **after** the display.

**Decision.** Work on the relative comparison in (6)–(7) or an unconditional upper in (8). The single-link loss of [ST222](staple222.md) no longer needs to be multiplied or compared across lags. The price is that a full-strength prefix is indispensable in this argument. Bound the portion of the late prediction that survives a simultaneous color change and its propagation through the next row. A missed invariant bit, or a family of arbitrarily weak slow components, remains a necessary adversarial test. See [source comparisons](reading223.md) and [numerical and algebraic controls](pilot223.py). Same-family analysis only.
