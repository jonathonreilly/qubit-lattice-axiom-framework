# MV196. What a thermal vacuum costs in the first few levels of a spatial cube

26 December 2026 UTC. Working proof for ordinary isotropic four-dimensional pure SU(2) Wilson theory, probability Haar and action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$ with $0<\beta<\infty$. We use [TV195 §§1,3](thermal195.md) on the same lattice, then change the time comparison. The criterion concerns the sum of a fixed number of low losses. It can admit a large heat trace at every compact aspect. The transfer gap in the test can go to zero arbitrarily quickly with the auxiliary physical side. No pressure or spectral hypothesis of the test is proved at an interacting tuning.

## 1. Finite comparison with a stationary cylinder

Let $P$ have even periods $(H,s,s,s)$ and write $p(H,s)$ for the log partition integral per site. Shorten only space, to an even $D\le s$, all sides at least eight. The time transfer on this spatial cube includes both spatial half weights and integrated temporal links. Divide by **its own** Perron value and conjugate to the stationary row probability $\pi_D$. Call this positive self-adjoint contraction $R$, with eigenvalues $1=r_0>r_1\ge\cdots\ge0$ on invariant rows. Set $G_t=\log\operatorname{Tr}R^t$. Use an integer reserve $2\le H_0<H$ and put
$$
 \rho=\left(\frac{s}{D\lfloor s/D\rfloor}\right)^3,\qquad
 d=\frac{\rho H D^3[p(H,D)-p(H,s)]+G_{H_0}-G_H}{H-H_0}.          \tag{1}
$$
Both terms are nonnegative by the axial positive transfers. The pressure difference uses unnormalized partition integrals at the same coupling. In particular $H D^3 p(H,D)=H\log\lambda_D+G_H$ with $\lambda_D$ the compact Perron value.

Take any bad event $B$ on an invariant word in a time interval of $w$ steps and strictly inside a spatial box of side $D/2$. Allow a margin at the time cuts. For $h>0$ define on the stationary cylinder
$$
 K_h v(x)=E_{\pi_D}[e^{-h1_B}v(X_w)\mid X_0=x],\quad
 I_q=E_P\exp\left(-\frac h8\sum_{i=0}^{q-1}1_{\tau_{iw} B}\right).
$$
Use $q\ge1$, $a=2\lfloor(H-H_0)/(2qw)\rfloor\ge2$. Then
$$
 -\log\|K_h\|\le
 wd\,\frac{H-H_0}{aqw}-\frac8q\log I_q .                           \tag{2}
$$
Here $K_h$ need not be symmetric. The expectation in $I_q$ is under one original torus.

Indeed spread the entire $q$-block seed to $a$ consecutive alternating reflected copies in time and $r=2\lfloor s/D\rfloor$ in each spatial direction by the two-basis log convexity argument in TV195 §1. It applies at any even repetition count fitting the period. The original expectation raised to $ar^3$ is at most the resulting expectation. Shorten each spatial direction by taking Hilbert–Schmidt norms for the marked half-side slabs and operator norm on the empty remainder, exactly as in TV195 (2). In one direction each marked branch gets exponent $1/2$, and the empty length $e$ contributes exponent $e/D$ on its unmarked partition function via $\|T^e\|\le(\operatorname{Tr}T^D)^{e/D}$ for the unnormalized axial transfer $T$. Continue shortening the unmarked branches. The total partition exponent is $(s/D)^3$. The total fully marked exponent is $(r/2)^3$. Each marked compact integral includes the eight spatial images. Hölder over those images with equal exponents and spatial reflection invariance puts the entire factor $h$ on one image. Thus
$$
 I_q^{ar^3}\le
 e^{Hs^3[p(H,D)-p(H,s)]}
 \left(\|K_h\|^{aq}e^{G_{H-aqw}-G_H}\right)^{r^3/8}.
$$
The last bound uses trace duality against the remaining $R^{H-aqw}$, with $K_h$ or $K_h^*$ on each marked step of width $w$. No trace of a zero-length power occurs. Since $H-aqw\ge H_0$, this proves (2). A factor eight survives in the probability cost only.

## 2. A singular vector for a rare label

Put $L=1-\|K_h\|$. Choose nonnegative unit left and right singular vectors $f,g$ for this norm. The integrated kernel is compact and nonnegative. In the stationary path space write $f_0=f(X_0), g_w=g(X_w)$. Then
$$
 E|f_0-g_w|^2\le2L,\qquad
 (1-e^{-h})E[1_B f_0g_w]\le L .
$$
Indeed $1-L=E[e^{-h1_B}f_0g_w]\le E f_0g_w\le1$. Since $R^w$ is positive semidefinite, the average of its two diagonal forms on $f,g$ is at least $\langle f,R^wg\rangle$. Choose $v$ from $f,g$ with larger diagonal form. Then
$$
 \langle v,(1-R^w)v\rangle\le L,\qquad
 \|1_B v(X_0)\|_2\le
 \sqrt{L/(1-e^{-h})+\sqrt{2L}}+\sqrt{2L}.                         \tag{3}
$$
At its own endpoint this follows from the preceding product estimate and Cauchy. Moving the chosen vector to the initial endpoint costs at most $\sqrt{2L}$ by its diagonal form. The common endpoint matters when comparing several labels.

## 3. Vacuum multiplicity

Take $m\to\infty$ inverse spacing, $A=\lceil m\rceil$, $H/m,s/m\to\infty$. For each fixed auxiliary index $j$ take $D=D_{mj}$ with $D/m\to D_j^*<\infty$, $D_j^*\to\infty$ as $j\to\infty$, and $(H-H_0)/m\to\infty$ in the inner limit. Let $c_j>0$, $c_j\to0$, and suppose
$$
 \kappa=\limsup_j\limsup_m\frac{m d}{c_j}<\infty .                \tag{4}
$$
Use the matched positive-time Grams, common bounded physical supports for fixed finite lists, and totality including constants of [TV195 §3](thermal195.md). If the vacuum space has dimension at least a fixed $k$, then
$$
 \boxed{\displaystyle
 \limsup_j\limsup_m\frac{\sum_{i=0}^{k-1}(1-r_i^{A})}{c_j}
        \le k\kappa .}                                             \tag{5}
$$
In particular simplicity follows if $\kappa<1/2$ and $\liminf_j\liminf_m (1-r_1^A)/c_j\ge1$. The constant and one word at a time suffice for simplicity.

Here is the order of limits in (5). Take $n_j\to\infty$ integers with $x_j=n_j c_j\to0$ and $w=n_j A$. Take a finite list of real words whose zero projections have rank at least $k$. At each $j$ choose a cutoff subsequence attaining the inner upper limit on the left. Extract a stationary raw process at all integer strides $A$ for the list and its reversals on that subsequence. Its vector of long time averages $V_j$ has the same second-moment matrix at every $j$ by TV195 (5)–(6). Indeed reversal-odd averages have squared norm $O(1/n)$ from their nonpositive separated correlations. Pairing consecutive long averages after reversing the second one then gives the matched plateaux. There is no assumed convergence of the joint raw law across $j$.

Let $Y$ in each slab be the average of the list at these strides, trimming a fixed number at the ends to fit strictly. In the extracted processes
$$
                      E|Y-V_j|^2=o_j(1).                          \tag{6}
$$
For clarity, for a scalar combination of the list, subdivide the average into $2^p$ consecutive pieces of equal length up to bounded rounding. Distinct pieces have inner products tending to the common plateau by reversing one, at cost $O((2^p/n_j)^{1/2})$ for fixed $p$. All separated lags use the same matched returns, and the fraction at bounded lags tends to zero. Within-piece terms contribute at most a constant times $2^{-p}$. Send $p\to\infty$ last. Since projection of the trimmed average onto the stride invariants is $V_j$, the norm identity gives (6).

Pass through $j$ attaining the outer upper limit and extract a weak limit of $V_j$. Boundedness preserves its second-moment rank, so choose $k$ disjoint open balls $U_l$ about support points with smaller concentric balls carrying positive mass. In each extracted process condition on $V_j$ in the smaller ball, an invariant event of probability $p_{jl}$ bounded below for large $j$. By (6) the conditional bad probability $b_{jl}$ of $B_l=\{Y\notin U_l\}$ tends to zero. It is the same in each successive slab. For each fixed $j,q$, lower semicontinuity of the weight on the bounded raw process and conditional Jensen give
$$
             \liminf_m I_q\ge p_{jl}e^{-hq b_{jl}/8}
$$
on that subsequence. Take the cutoff limit in (2) first, then $q\to\infty$ at fixed $j$. This removes the entire $8|\log p_{jl}|/q$ cost without independent draws or a rate in (6). Choose $h_j=M_j x_j$, where $M_j\to\infty$ slowly enough that $h_j\to0$ and $M_j\max_l b_{jl}\to0$. Thus $L_l\le(\kappa+o(1))x_j$ in the successive upper limits. By (3) the $k$ selected unit vectors lifted at the common initial row have vanishing norm outside the respective disjoint events $Y\in U_l$. Their Gram matrix tends to the identity.

For the column map $V$ of these vectors, the trace of $1-R^w$ on their span is at most
$\|(V^*V)^{-1}\|\operatorname{Tr}(V^*(1-R^w)V)\le(k\kappa+o(1))x_j$.
The minimum trace principle bounds $\sum_{i<k}(1-r_i^w)$ by this. Each of those $r_i^w$ tends to one, so
$1-r_i^w\ge n_j r_i^w(1-r_i^A)$ proves (5). All subsequence choices used the same information about $d$ from (4). A lower limit on $d$ on unrelated subsequences would not justify this argument.

## 4. Transferring a nonconstant reading

Under the strict simplicity criterion after (5), for every fixed width bound and all real invariant $|F|\le1$ fitting that bound in physical units,
$$
 \lim_{n\to\infty}\limsup_m\sup_F
 \operatorname{Var}_P\left(\frac1n\sum_{i=1}^n\tau_{iA}F\right)=0,
 \qquad
 \lim_{j\to\infty}\limsup_m\sup_F
 |\operatorname{med}_{\pi_D}Y-E_P F|=0 .                            \tag{7}
$$
Here $Y$ uses $n_j$ strides with the trimming above and the median is taken on the **stationary cylinder**. These claims need no matched Grams. Otherwise for the first one extract a single raw process with nonconstant invariant average, as in TV195 §4. Indeed a long centered average has norm at most that of any fixed shorter average plus twice the ratio of their lengths, by subdivision. The same process now works for all $j$, so the mean ergodic theorem gives (6) directly. Two disjoint balls contradict (5)'s proof.

For the second claim set $B=\{|Y-E_PF|\ge\epsilon\}$ for fixed $\epsilon>0$. Its original probability tends uniformly to zero in the successive limits by the first claim. Use (2) at $q=1$ and Jensen, $-8\log I_1\le hP(B)$, with $M_j$ tending to infinity slowly as above. By (3) the resulting vector has vanishing norm on $B$. Its squared projection on the constant is at least $1-L/(1-r_1^w)\ge 1-\kappa-o(1)$, since $1-r_1^w\ge(1-o(1))x_j$ by the assumed gap. Cauchy on $B$ and its complement gives $P_{\pi_D}(B^c)\ge1-\kappa-o(1)>1/2$. This forces every population median into the window.

Take $F$ to be the whole separated difference product of TV195 §4, scaled to fit the unit bound. A positive lower limit for its averaged stationary median at two fixed positive delays $u<v$ implies a positive original difference. On a common match this gives $\int(e^{-uE}-e^{-vE})\,d\nu(E)>0$, excluding pure contact and purely static readings. No lower for this Wilson median at the intended coupling is obtained. A positive open edge still needs its own hypotheses on the same sequence, such as a sufficient bound on information between separated records. Only after that edge and simplicity on a total match does the norm decrease by $e^{-\gamma t}$ or better for every interval $t>0$ on every normalized surviving centered state after any wait.

## 5. Controls and sources

* A spectral control separates the tests. Set the compact Perron excess above a bulk reference to $c_j/(4m)$ and take sixteen nonconstant levels at $r=e^{-c_j/m}$ via $R=rI+(1-r)\Pi_{\rm const}$ on seventeen equally weighted states. With $H_0/H\to0$ and $H_0/m\to\infty$, in the bulk comparison and $\rho\to1$ this gives $\kappa=1/4$. At period $b$, the absolute excess $x/4+\log(1+16e^{-x})$, $x=bc_j/m$, has minimum $\log(48)/4+\log(4/3)>\log2$. The aspect threshold in TV195 (4) fails on these scalar data. This illustrates different spectral requirements on abstract spectral data. Compatibility with Wilson tori is unproved.
* In the symmetric two-state chain switching with probability $p<1/2$, permanently staying in one label costs $-\log(1-p)$ per step. The first loss is $2p$, giving ratio tending to $1/2$ as $p\to0$. With $mp\to0$ and $w p\to0$, each pinned direction has diagonal loss asymptotic to $wp$. This saturates the singular-vector comparison in the small-loss limit. An unseen decoupled slower switch can make the gap condition fail even for readings with a simple observed vacuum. No finite observation can discard it from the full spectral test.
* [VM108 (2)–(3)](median108.md) has a related ratio and exponential penalty on extensions of cutoff Gibbs phases. Here (2) works on the actual original thermal rectangle, using the reserved **difference** of traces in logarithms and no phase extension. [PV109](phase109.md) and TV195 count by absolute pressure. Main and open PR searches for Wilson thermal pressure spectral multiplicity, Wilson vacuum pressure singular vectors and Wilson compact pressure median returned no matching entry.
* [Luca Zanetti, Matrix concentration inequalities for time-inhomogeneous Markov chains, §4.4, Proposition 19 and Lemmas 20, 22](https://arxiv.org/pdf/2605.24445#page=22) propagates centered matrix norms under the actual consecutive marginals, with products of centered contraction factors in (27). A closed Wilson circle has an extra endpoint constraint and a path event need not be a row observable. We retained the trace remainder in (2) and used both singular endpoints in (3). No curvature or chain concentration theorem is imported.
* Consulted both saved readings, [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md). In [Arithmetic tensor geometry, lines 437–495](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L437-L495) a near identity block retains rank before the separate divisibility step. Here the disjoint label events give the actual approximately orthogonal columns, and the positive compression trace charges all $k$ directions together. In the [unofficial December mirror, M62381 lines 20–90](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L20-L90) the scale margin precedes the rounded square root choice. Here $n_j$ can be as slow as desired with $n_j c_j\to0$, and $M_j$ must still fit both that loss and the conditional error. No divisibility, arithmetic comparison, Lean replay or independent verification.

[Finite controls](match196.py), Python 3 with NumPy and flags `-B -W error`, use a two-dimensional Ising transfer with both remainders and an asymmetric event, a conditioned two-state loop that fails if the heat reserve is dropped, and a compression that needs its Gram factor. These are floating-point checks on comparison systems. No independent or formal verification.

Next test (1) relative to the first compact loss, and the stationary median of the same separated product. Even a verified estimate at this level would leave the interacting identification and positive edge to be proved.
