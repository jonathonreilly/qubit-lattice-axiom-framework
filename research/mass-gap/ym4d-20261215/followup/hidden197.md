# HC197. The same local Maxwell readings on the whole slow compact subspace

26 December 2026 UTC. Working result for ordinary four-dimensional isotropic Wilson SU(2) at action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$ and probability Haar. Assume the chart, transport, pressure and free-box gauge estimates used in [LS160i §§2–3](signal160i.md). The result concerns fixed smooth local readings at a power running on compact and arbitrarily large spatial tori. The slow compact levels in [CP197 §3](pressure197.md) need not be discarded or counted one by one.

## 1. Statement

Take $m\to\infty$, $\beta\ge m^{2+\epsilon}$ with fixed $\epsilon>0$, $J=\log\beta=O(\log m)$. Use the actual stationary infinite-time cylinder on the spatial $D$-cube, $D/m\to d_j\in(0,\infty)$ for fixed $j$, $d_j\to\infty$. Work at large enough $j$ to fit all fixed tests. The transfer $R$ including both half weights and temporal integration is divided by its **own** Perron value and conjugated to the stationary row probability $\pi_D$. Denote the full stationary expectation by $E$.

Let $|f|\le1$ be a fixed real finite linear combination of products of bounded Lipschitz readings of [LS160i (1)](signal160i.md), including translated and reflected placements, all strictly inside one slab of time width $\ell=\lceil C_f m\rceil$ and a spatial box of fixed physical size. Each local frame uses the prescribed co-closed logs, with infeasible value zero. Either the ordinary log curl or imaginary plaquette is allowed. Denote the common three-color Maxwell expectation by $b_f$. For the row multiplier $M_f(x)=E[f\mid X_0=x]$ and insertion $B_f u(x)=E[f u(X_\ell)\mid X_0=x]$, put $P_\eta=1_{[0,\eta]}(1-R^\ell)$. For fixed $0\le\eta\le 1/2$,
$$
 \limsup_m\left(\|P_\eta(M_f-b_f)P_\eta\|
       +\|P_\eta(B_f-b_f)P_\eta\|\right)
      \le C_f'\left(\sqrt\eta+d_j^{-2/5}\right).                    \tag{1}
$$
In particular the limit as $j\to\infty$ and $\eta\downarrow0$ vanishes. The multiplier assertion holds as a quadratic-form bound on **every unit vector** of mean loss at most $\eta$. Differences from scalars mean subtraction of that scalar times the identity. No uniform sup norm of a row vector or lower probability of its support is needed.

## 2. One-dimensional spreading

Use $K=2\lceil J^4\rceil$, $U=K\ell$, $V=UD^3$, $\lambda=\sqrt\beta$. Let $S$ sum $K$ copies of $f$ on consecutive slabs in alternating time reflection, in the single thermal rectangle $(U,D,D,D)$. Write $G_U=\log\operatorname{Tr}R^U$. By [SQ160i §5](pressure160i.md) extending [WS158i (2)](spectrum158i.md), $G_U=O_j(J)$. For real $0<|t|\le1$, the positive-kernel insertion $B_{\exp(tf)}$ is Hilbert–Schmidt. Its alternating trace gives
$$
 K\log\|B_{\exp(tf)}\|
  \le G_U+\log E_{U,D}\exp(tS).                                     \tag{2}
$$
Indeed the trace of the $K/2$ power of the product with the adjoint dominates the largest singular value to power $K$. Perron conjugations telescope. This inequality retains the possibly large normalized trace. We will prove
$$
 \log E_{U,D}e^{tS}\le
        K[t b_f+C_f'(t^2+|t|d_j^{-2/5})+o_{m;j}(1)] .               \tag{3}
$$
Here $o_{m;j}(1)$ tends to zero for fixed $j,t$. For an arbitrarily slow vector a tilt going to zero like $J^2/K$ would introduce an unwanted rate restriction on the slow states.

For a unit $v$ with $\langle v,(1-R^\ell)v\rangle\le\eta$, write $a=|v|$, $q=E[a(X_0)a(X_\ell)]\in[1-\eta,1]$ by kernel positivity. Weight the stationary path by $a(X_0)a(X_\ell)/q$. Jensen gives
$$
 \log q+tE[a(X_0)a(X_\ell) f]/q\le \log\|B_{\exp(tf)}\|.
$$
Replacing the weighted mean by $E[a(X_0)^2 f]$ costs at most $1-q+\sqrt{2(1-q)}$ by Cauchy. Use (2)–(3) at both signs and $-\log q\le2\eta$, then $|t|=\sqrt\eta$ (take $t\to0$ last if $\eta=0$). This proves the multiplier bound uniformly over such $v$. The multiplier is real. Its compression norm is therefore controlled by diagonal forms. For unit $u,v$ in the range of $P_\eta$, replacing $u(X_\ell)$ by $u(X_0)$ in the insertion against $\overline{v(X_0)}$ costs at most $\sqrt{2\eta}$. This gives (1), including asymmetric $f$.

## 3. Cost of the longer tilt

Here $N=U$ eventually and the aspect is at most a fixed log power. Write $\lesssim$ for losses polynomial in $1+J$ at fixed $j$, only used against power savings. When $N\ge\beta^{1/5}$ take $0<\delta<1/12$ small enough that $N\le\beta^{1/2-\delta}$. Use [SQ160i (5)–(6), §3](pressure160i.md) and [SC160i (2),(5),(7),(9),(12)](transport160i.md) as in LS §2. For the chart upper use
$$
 T=\lambda\|F(q_{\rm bg})\|_2\le J^3,\quad
 q_{{\rm bg},i}=\exp(a_i/n_i),\quad
 F_{ij}(U)=U_i U_j(\cdot+i)-U_j U_i(\cdot+j).
$$
Here $n_i$ are the actual four sides. In derivatives write $q=q_{\rm bg}$ independently of the scalar $q$ of §2. The omitted angular tail is $O(e^{-cJ^6})$ relative to the ordinary integral by extracting $e^{-cJ^6}$ from the angular weight. The pullback fluctuation is $W(g)-Y$ of LS (2), with $g$ standard Gaussian. After the common bulk factor the second moment of the weight is bounded by $C\exp(o(1)(1+T^2))$. All fixed reductions of the positive coefficient of $T^2$ in the remaining angular integral cost bounded factors by SQ §3 and [CT158i (12)](torus158i.md). The chart coverage and omitted image errors there are smaller than $e^{-cJ^6}$.

For $N<\beta^{1/5}$, so that $\beta>N^5$, use [CW158i §§1–4](cubic158i.md) with $Y=0$ instead. The discarded initial cap has cost $e^{-cN^4J}$ by increasing its fixed multiplier. The moment bounds (6)–(7) there and §4 give the same upper with an $O(T^2/J)$ error, and $N^4/\beta=o(1)$. In either case Gaussian exceptions of probability at most $e^{-cJ^6}$ can be dropped by Cauchy before the tilt $e^{|t|K}$. In the bounds of LS §§2–3 use moments of order $\lceil J^6\rceil$ for centered quadratic Gaussian coordinates and increase the log factors for Gaussian tails. The number of boxes and sites is polynomial in $m$. No claim of uniform relative error on an arbitrary rare mark is used.

Work in one free patch enclosing all roles of one slab, with coordinates $y$ from its corner. Remove wrap signs locally and gauge by $Q(y)=\prod_i q_{{\rm bg},i}^{y_i}$ in fixed order. Set $O_y=\operatorname{Ad}_{Q(y)}$ and
$$
 b_i(y)=\lambda\log(Q(y)q_{{\rm bg},i}Q(y+i)^{-1}),\qquad
 \|b\|_\infty\le C_f' Tm/\sqrt V.                                  \tag{4}
$$
Commuting one step through at most $C_f' m$ letters proves this since each interchange costs at most $T/(\lambda\sqrt V)$ in chord norm. Lengths can differ between axes. The bound $\|b\|_4\le C_f' T m^2/\sqrt V$ is only polylogarithmic here.

For each reading the scaled local vector differs from
$$
                  \langle w,d(O W(g))\rangle
$$
by at most $C_f' T m^2/\sqrt V+o_{m;j}(1)$ off the preceding Gaussian exceptions. We detail which bounds of LS survive the aspect change. The free potential rows have $4/3$ norm $\lesssim1$ by [BG158i §2](gauge158i.md). Therefore the same absorption in LS (3)–(4) gives the scaled co-closed log equal to $P_b(O W+b)$ up to fourth norm $\lesssim N/\lambda$, where $P_b$ is the ordinary free co-closed projection. In fact $\|W\|_4\lesssim N$, $\|Y\|_4\lesssim N/\lambda$, and the free potential applied to $OW$ has coordinate variance bounded up to logs by SC (2). The contribution of $b$ to that potential costs only logs by (4). The small-frame cutoff holds since $N/\lambda$ beats every log power. Taking curl removes the projection and $\|d^*w\|_{4/3}\le C_f'$ pays for the error and (4).

For the plaquette use LS (5)–(6). The Taylor and replacement costs $\lesssim N^3/(m\beta)+N/\lambda$ still vanish. The centered quadratic has second norm $\lesssim N^2/m^2$ by the fourth Schatten bound for $W$, hence costs only logs before division by $\lambda$. In the mean estimate the nonzero covariance block perturbation is $\lesssim 1/(N|u|^3)$ since $1/D\lesssim 1/N$ with log losses and the zero-angle and actual normalized inverses have the bounds of CT §2. The sum costs $\lesssim N^3$. Extend each patch rotation by cutting its exponents to zero using a collar of order $m$, giving derivative $\lesssim1/N$. The square-root kernel in LS (6) costs $\lesssim(1+|x|)^{-3}$ by the rectangular shell bound of BG §2. Thus the same commutator has squared Hilbert–Schmidt norm $\lesssim N^2$ and the mean costs $\lesssim N^3/m^2$ before division by $\lambda$. This completes the replacement. Orientations are pulled back with the links, so the curl of a reflected log has the induced face sign and shift.

## 4. A projection uniform in the time aspect

The preceding log losses would be unacceptable for concentration of the surviving linear field. Let $L_q$ be the derivative of the quaternionic $F$ at the constant background in left increments, as in CT §2. Then **$L_q W$ is an isometry on the Gaussian input** by the defining Gram inverse. Its covariance is the orthogonal projection onto the range of $L_q$ on the ordinary co-closed mean-zero slice. Let $\mathcal Q$ act on a face array by left multiplication by $Q(y)$ and right multiplication by $Q(y+i+j)^{-1}$. On each patch
$$
      d(O W)=\mathcal Q L_q W+o_{m;j}(1)
        \quad\text{in operator norm from Gaussian coordinates to face }\ell^2,
                                                                        \tag{5}
$$
embedding the imaginary curl in the quaternions. Indeed vertex covariance gives $\mathcal Q L_q W$ as the derivative at the transformed links with increments $OW$. These links differ from the identity by at most $C_f'Tm/(\lambda\sqrt V)$, so replacing the derivative by the ordinary curl costs at most $C_f' Tm\|W\|_{\rm op}/(\lambda\sqrt V)$ with $\|W\|_{\rm op}\lesssim N$. The product vanishes by the power margin. On a Gaussian draw with $\|W(g)\|_4\lesssim N$ the absolute second-norm error also vanishes, since $\|W(g)\|_2\lesssim N^2$ and $N^2 Tm/(\lambda\sqrt V)\lesssim m/\lambda$. Since the patch faces for different slabs are disjoint, (5) holds for the collective map as well, even allowing a $\sqrt K$ loss on the vanishing error. Each role has bounded test second norm and there are finitely many roles per slab. Hence the map to all surviving linear readings has bounded operator norm independent of large $j$. Products of the fixed bounded Lipschitz functions give a sum of Lipschitz constant $C_f'\sqrt K$.

For the mean of a single slab replace $\mathcal Q$ by the identity at cost $O_f(m/D)$ on the projection, since $Q$ uses $O_f(m)$ letters. Work on momentum representatives $p_i\in[-\pi,\pi]$. For $|p|>A/D$ the covariance projections at $q$ and at identity differ by at most $C/A$ for $A$ sufficiently large. Indeed $\|L_q(p)-L_1(p)\|\le C/D$ and $L_1(p)$ on the slice has all singular values $|u|\ge c|p|$. Projecting a unit range vector onto the opposite orthogonal complement and using this lower bound in both directions proves the estimate. For $|p|\le A/D$ use only the projection norms. At most $C(1+A)^4U/D$ such frequencies occur, including all low temporal modes at zero spatial frequency. Every normalized test coefficient is bounded by $C_f'm^2/\sqrt V$. Thus the covariance error from this part is $O_f((1+A)^4(m/D)^4)$. Take $A=(D/m)^{4/5}$.

The identity-angle sums differ from the Maxwell integrals by $O_f(1/d_j)+o_{m;j}(1)$. For detail, in physical momentum $k=mp$ the mesh spacings are $2\pi m/n_i$. The test transforms after rescaling decay faster than any fixed inverse power by discrete summation by parts and converge uniformly on bounded frequencies. The projections converge uniformly away from zero. The limiting integrand has gradient bounded by $C_f'(1+|k|)^{-6}(1+|k|^{-1})$ off zero. Integrate cell errors outside a ball of twice the mesh diameter by this bound. Cells meeting that ball cost its enlarged volume by boundedness. The tails of the discrete sums are uniformly small by the same mesh-cell comparison with the rapidly decaying envelope. This proves the asserted error and covers the omitted frequency. The jointly reflected slab has the same Maxwell mean.

It follows that each covariance entry differs from its target by $O_f(d_j^{-4/5})+o_{m;j}(1)$, uniformly over allowed angles. The error for bounded Lipschitz functions is at most $C_f'd_j^{-2/5}+o_{m;j}(1)$ by coupling with a common standard Gaussian. For example regularize the two covariance matrices by $\delta I$ with $\delta$ their norm difference. The square-root regularization costs $\sqrt\delta$ and the difference of the regularized roots solves a Sylvester equation with inverse norm at most $1/(2\sqrt\delta)$ in Hilbert–Schmidt norm.

Apply CW (5) at $2t$ to the Gaussian sum and Cauchy against the weight of §3. Besides $O_f(Kt^2)$ and the mean error the remaining exponent costs at most
$$
       C_f' K |t| T m^2/\sqrt V
            \le T^2/8+C_f'' K t^2 (m/D)^3 .
$$
Integrating with the remaining angular weight proves (3). In particular one never treats the raw potential $W$ as an aspect-independent contraction.

## 5. Every large spatial side and every normalized low state

Now take **any even spatial side** $s=s_m$ with $s/m\to\infty$ and stationary infinite time, at the coupling in §1. Write $R_s$, $M_{f,s}$, $B_{f,s}$ and $P_{\eta,s}$ for the same objects on this side. Then
$$
 \limsup_m\left(\|P_{\eta,s}(M_{f,s}-b_f)P_{\eta,s}\|
       +\|P_{\eta,s}(B_{f,s}-b_f)P_{\eta,s}\|\right)
                          \le C_f'\sqrt\eta .                      \tag{6}
$$
The same quadratic-form assertion as in §1 holds for the multiplier. There is no bound on $s$ in terms of the coupling. For example the assertion holds even for a different normalized vector after every wait, provided its mean loss over the fixed slab tends to zero. No translation invariance of these vectors is required.

Here is the finite comparison behind this assertion. For $|f|\le1$ as above, at fixed $m,\beta$ take even $D\le s$ with strict spatial support inside a half-side $D/2$ box. Use $p(\infty,s)=s^{-3}\log\lambda_s$ for the spatial pressure at infinite time, where $\lambda_s$ is the **unnormalized** Perron value. Write
$$
 x_s(t)=\log\|B_{\exp(tf),s}\|,\qquad
 \rho=\left(\frac{s}{D\lfloor s/D\rfloor}\right)^3.
$$
Then for all real $t$,
$$
 8 x_s(t/8)\le x_D(t)+\rho\ell D^3[p(\infty,D)-p(\infty,s)].        \tag{7}
$$
To prove this put $n$ consecutive slabs in alternating time reflection on the circle of length $n\ell$ for even $n$. Write $I_s(t)$ for the thermal expectation of the product of their exponential weights. Use **only the spatial steps** of [MV196 §1](match196.md), with the whole temporal product in one spatial cell. Spread by reflection to $r=2\lfloor s/D\rfloor$ copies per axis and shorten with Hilbert–Schmidt norms on marked slabs and operator norms on blank strips. Each fully marked exponent is $1/8$ and there are $r^3$ marked choices. The eight images on each compact torus cost at most one single image at eight times the coefficient by Hölder. Thus
$$
 I_s(t/8)^{r^3}
   \le \exp\{n\ell s^3[p(n\ell,D)-p(n\ell,s)]\} I_D(t)^{r^3/8}.
$$
By the alternating trace identity of (2),
$\lim_{n\to\infty} n^{-1}\log I_s(t)=x_s(t)$ at each fixed side. Indeed the Schatten norms of the marked slab decrease to the operator norm and the unmarked normalized heat tends to one. The two periods in space are still fixed in this limit. Hence (7). This is a singular-norm comparison even for a mark that is asymmetric in time.

Choose $D/m\to d_j$ at fixed $j$ as in §1, so $s\ge D$ eventually. Uniformly in all such $s$,
$$
 0\le D^3[p(\infty,D)-p(\infty,s)]
            \le 3Z/(\pi^2 D)+o_{m;j}(D^{-1}).
$$
Indeed $p(\infty,D)\le p(h,D)$ with $h=2\lceil D J^3/2\rceil$, while $p(\infty,s)\ge p_\infty$, the common bulk pressure. The compact estimate of CP197 §1 at $h$ costs $O(D^{-2}+J/h)$ after multiplication by $D^3$. For the bulk use SQ (2) with a fixed sufficiently small $\delta>0$ so $D^4\beta^{-2+\delta}\to0$. Also $\rho\le8$. Inserting (2)–(3) into (7), taking the cutoff upper limit and then $j\to\infty$, gives
$$
              \limsup_m x_s(t/8)\le t b_f/8+C_f' t^2
                        \qquad (|t|\le1).
$$
Use the same path Jensen estimate of §2 now on $s$ with both signs, at $|t|=\sqrt\eta$. This proves (6). In particular any $\eta_m\to0$ is covered by nesting. The calculation concerns a fixed family of local tests, regardless of the dimension of the slow subspace. It does not control a growing family of arbitrarily fine observations.

## 6. A nonzero compact median despite the slow levels

Take the radial magnetic reading $J_m$ of [LC158i §1](local158i.md) and the entire product $f=J_m(\tau_{\lfloor mu\rfloor}\theta J_m-\tau_{\lfloor mv\rfloor}\theta J_m)$ of [TV195 §4](thermal195.md), $0<u<v$ fixed. There are choices with $b_f>0$, for example $v=2u$ at large fixed $u$ by LC (1). On the stationary cylinder average $f$ at stride $\lceil m\rceil$ over any $n_j\to\infty$ consecutive placements. The mean square deviation from $b_f$ tends to zero in the order $m$ then $j$, hence **every population median** tends to $b_f$.

Indeed at each fixed number $n$ of placements (1) at $\eta=0$ gives the first two moments by expanding the square. The Maxwell translated covariances tend to zero at large time separation, since every cross covariance of the smooth Gaussian smears tends to zero by Fourier integrability and the bounded continuous functions then factor in expectation. Thus the Maxwell mean square deviation tends to zero by Cesàro averaging. By stationarity and subdivision the norm at $n_j$ is at most the norm at $n$ plus $2n/n_j$. Send $n$ to infinity last. This matches the nonzero separated difference whenever the original rectangles have the stated Maxwell pairings. The identical median conclusion holds for the stationary sides in (6) by the same subdivision. The same factorization for products shows simplicity on the closed span generated by these limiting bounded readings and their positive translates. The radial return has a power tail, so that span has no positive edge. No conclusion on all moving observables is justified.

## Source and controls

The compression comparison can be contrasted with Sergey Bravyi, Matthew Hastings and Spyridon Michalakis, [§2, TQO-1 and the failure of stability from TQO-1 alone](https://arxiv.org/pdf/1001.0344#page=8), and Aleksandar Mihajlovic, [§26.5, pp. 174–175](https://arxiv.org/pdf/2611.11534#page=174), on hidden levels in a rotor factor. Here the projection varies with the loss and only the specified local functions are tested. No ground-state code, stability or rotor theorem enters. Searches on main and open PRs for Wilson slow local compression and compact transfer local indistinguishability with Maxwell returned no exact hit. Compare [VM108 §1A](median108.md) on compressed conditional probabilities. [Finite controls](hidden197.py) exercise the trace reserve, endpoint cost, shifted Gaussian projectors and spatial folding. They provide no independent or formal verification.
