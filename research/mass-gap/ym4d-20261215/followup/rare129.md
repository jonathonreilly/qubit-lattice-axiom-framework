# RE129. Two initial Wilson records and one annular redraw

21 December 2026 UTC. Working argument, no independent check or formal verification. Take the pure isotropic four-dimensional Wilson SU(2) law of [BR128 §§1–3](bridge128.md) on the [MP112 §§1,4](match112.md) volume-first phase. Use probability Haar and cost $\beta_m(1-\operatorname{ReTr} U_p/2)$ per face, both spatial half-weights, integration of all temporal transports and actual Perron normalization for physical time. Retain BR128's DLR, symmetry, positivity, ergodicity, fixed-window matching and buffer inputs. No empirical or framework premise.

## 1. A one-step sufficient bound

Use the exact eligible **middle** surfaces and gauge-invariant events $A$ of BR128, stride $1\le b=b_m=o(m)$ and fixed physical clearance $h>0$. Write $X$ for the middle tangential links and $Y$ for the two adjacent gates together. Both are under the original phase. Write
$$
 u_A(Y)=\mu(A\mid Y),\qquad
 z_A(X)=1-E(u_A(Y)\mid X),\qquad p=\mu(A)>0.
$$
Thus $z_A$ is the chance of exit after fresh gates given the middle, then a fresh middle between the gates. The law of the gates given the middle is the true marginal conditional law, with the exterior integrated. Given both gates the middle uses the finite normalized Wilson annulus by DLR. No independent replacement of a gate or removal of a partition function occurs. Equivalently average the BR128 one-step exit over its outer pins conditional on $X$ **before** doing the following test.

For independent starts $X,X'$ from $\mu_X(\cdot\mid A)$ put
$$
 S(A)=E\min\{z_A(X),z_A(X')\}
     =\int_0^1\Pr(z_A(X)>t\mid A)^2\,dt .                         \tag{1}
$$
Here the expectation in the first expression already uses the two conditioned laws. Taking the minimum of two realized exit bits would square the mean exit and lose information.

For fixed $R\ge1,\eta>0$ take the infimum over all eligible translated cubes of side $\le Rm$ with $r_h(A)=\mu(A\cap\theta A)/p\ge\eta$ at the placement of [VR127](visible127.md), and in the probability range below. Suppose
$$
       \inf_{R\ge1}\lim_{\eta\downarrow0}\lim_\omega
       \inf_A (m/b) S(A) \ge c>0 ,                                \tag{2}
$$
using $+\infty$ on empty classes, the common refinement of MP112 or lower limits with ordinary joint convergence. Then the following physical bounds hold.

* Through $p\le1/2$ the entire centered raw completion has edge at least $c/8$.
* Under [OC128 (1)](octaves128.md) including its phase and heat inputs, with $J_*\to\infty$, through $p\le J_*^{-2}$ the complementary rare summand has edge at least $c/8$. The combined centered edge is at least $\min\{(3-\delta)/C,c/8\}$. At $\delta=2$, $s=m^{12}$, $S_0=s/m$ this uses $p\le w/S_0^2$.

These are alternatives to proving escape after a linear number of redraws. No estimate of BR128's powered kernel with the outer pins retained follows here. The lower (2) itself remains open.

## 2. Why only the visible levels are needed

Let $K$ be a self-adjoint Markov kernel on a probability space with invariant law $\nu$. For a nonempty event of positive mass $p$ use $z_A=K1_{A^c}$ on $A$ and (1) with $\nu$ in place of $\mu$. For $L=(I+K)/2$ put
$$
 q_A(t)=\nu\{L1_A>t\},\qquad
 D(A)=1-\int_0^1\sqrt{q_A(t)/p}\,dt
     =\tfrac12\int_0^1(1-\sqrt{q_A(t)/p})^2dt .
$$
Stationarity gives the last equality. At $t>1/2$ only points in $A$ contribute, and $L1_A=1-z_A/2$ there. Using $1-\sqrt{1-x}\ge x/2$ and changing variables gives $D(A)\ge S(A)/16$.

For every nonnegative $g\in L^2(\nu)$, if $S(\{g>t\})\ge d$ on almost every positive-mass level $t>0$, then
$$
         \langle g,(I-K)g\rangle\ge(d/8)\|g\|_2^2 .              \tag{3}
$$
No bound on other events is needed. To prove this, select finitely many good nested levels of $g$ and maximize $\langle f,Lf\rangle/\|f\|_2^2$ over their nonzero nonnegative linear combinations. The finite-dimensional unit section is compact after removing repetitions and null sets. Denote a maximizer by $f$ and the maximum by $\lambda$. Each strictly positive value of $f$ may be varied in either direction on its whole fiber by sufficiently little, since the jumps between distinct values are strictly positive. The perturbed function stays in the cone. Differentiating the quotient gives
$$
                E(Lf\mid f)=\lambda f\quad\text{on }f>0 .
$$

For a direct bound let the positive fibers in decreasing order have cumulative masses $0=r_0<r_1<\cdots<r_k$. Give fiber $i$ weight $W=(\sqrt{r_i}-\sqrt{r_{i-1}})/(r_i-r_{i-1})$ and the zero fiber weight zero. For any event $B$, $E(W1_B)\le\sqrt{\nu(B)}$, since the weights decrease and the polygon joining successive square roots lies below the square root. Equality holds for the upper levels of $f$. Expand $f=\sum_j a_j1_{A_j}$ on those levels with positive jumps $a_j$. Then
$$
 \lambda E(Wf)=E(WLf)
 \le\sum_j a_j\int_0^1\sqrt{q_{A_j}(t)}\,dt
 \le(1-d/16)E(Wf).
$$
This proves (3) on the whole finite cone since $I-K=2(I-L)$. Approximate $g$ in second norm by positive step sums over good thresholds, first cutting off large values then taking mesh to zero. This proves (3), including for unbounded $g$. The use of the maximizing function keeps every tested level in the original list. An unrestricted spectral gap bound for $K$ would also have to handle invisible events.

## 3. Insert the exact Wilson projection

On $L^2(\mu_X)$ take $Tf=E(f(X)\mid Y)$, $K=T^*T$. This is a positive self-adjoint Markov contraction. In particular
$$
       \langle f,(I-K)f\rangle=E\operatorname{Var}(f(X)\mid Y)
                       =\|(I-P)f\|_2^2
$$
for BR128's open-annulus redraw $P$, by separation at the two gates. Thus the Dirichlet cost in BR128 (3) is identical even though the refreshed experiment averages over exterior pins.

For $0<c'<c$, choose the same slowly decreasing visibility threshold as in BR128 §3 at each fixed box bound. At the minimizing odd shell in that proof apply (3) with $d=c'b/m$ to the compressed absolute mark in the rare case, or separately on the two disjoint positive parts before recentering in the full case. Absolute value reduces the cost, and for a difference of disjoint positive parts their costs add as a lower bound by positivity of $K$. The old cost dominates the compressed cost by the Lipschitz property. Thus $B_i\ge(c'b/(8m))\|g_i\|_2^2$ in the notation of BR128 (4). In particular no visibility assumption is made on the powered image of a level.

At any fixed physical time $T_0>0$ the number $l=\lfloor T_0 m/(2b)\rfloor$ obeys $4l c'b/(8m)\to2T_0c'/8$. The same infimum over raw representative norms gives
$$
       (1+2T_0c'/8)q(e^{-T_0H}x)^2\le q(x)^2 .
$$
Iteration on the fixed-window limit, the spectral theorem and $T_0\downarrow0$, $c'\uparrow c$ prove the stated edges. The rare split, visible deletion, injectivity at a further delay and the lower edge on the other summand use precisely BR128 and OC128's inputs. This gives no rate for normalized disappearing prelimit vectors and no independent construction of the interacting limit.

## 4. A finite Wilson test without conditioning on the phase exterior

An alternative sufficient test uses only two independent stationary windows conditioned on $A$ and explicit product integrals. Use $b=1$. For color $j$ in the eight-color scheme of [PR127 §1](period127.md), let $F_j$ be the middle links of that color. Given the field $U$ outside $F_j$ redraw these links. No face uses two of them. The law is the product, over $e\in F_j$, of
$$
    \frac{\exp(H_e\cdot v)\,d\mathrm{Haar}(v)}
    {\int\exp(H_e\cdot w)\,d\mathrm{Haar}(w)},\qquad |H_e|\le6\beta_m,
$$
where $H_e$ is the sum of the six oriented staple coefficients times $\beta_m$ in unit quaternion coordinates. Let $Z_j(U)$ be the exit probability under this product and $Z=\max_j Z_j$. Use $Z_j=0$ for an empty color on $A$.

In (2) one may replace $S(A)$ by
$$
        \frac18 E\min\{ Z(U), Z(U')\},                            \tag{4}
$$
where both fields are conditioned on $A$, independently. Indeed each color projection fixes at least the sigma algebra fixed by the annulus redraw. Their **uniform average**, compressed to functions of $X$, is therefore a self-adjoint Markov kernel with Dirichlet cost bounded above by the cost of that redraw. Its exit probability at $X$ is $E(\sum_j Z_j\mid X)/8$. Concavity of the minimum and independence of the two starts bound its statistic in (1) from below by (4). Apply (3) to this single kernel. Optimizing the color in the kernel itself would have no such justification.

For instance, for $U$ in a fraction $\alpha$ of the conditioned starts suppose some color section of $A$ has product Haar mass at most
$$
          (1-\tau)[C(1+\beta_m)^{3/2}]^{-|F_j|},\qquad 0<\tau<1 .
$$
The cap at the maximum in PR127 §1 gives a uniform upper density $C(1+\beta_m)^{3/2}$ per link. Hence (4) is at least $\tau\alpha^2/8$. More generally, $Z\ge\tau$ on the same fraction suffices. Thus any failure at scale $o(1/m)$ of the unscaled test (4) requires $\Pr(Z\ge\tau\mid A)=o((m\tau)^{-1/2})$ for every sequence $0<\tau\le1$. This gives an explicit family of sections that can be dropped when pursuing **this** sufficient test. The remaining estimate on Wilson sections is open. A pass of (4) does not require a pointwise comparison with (1).

Given stationary phase windows, rejection to get two independent starts takes $2/p$ ideal windows on average. With the starts fixed, independent product samples estimate each $Z_j$. For $N$ trials per color and start the probability any of the sixteen estimates errs by more than $u$ is at most $32\exp(-2Nu^2)$. Max and min change by at most $u$ under this simultaneous bound. This estimates a single conditional pair contribution. It supplies neither a phase sampler nor a certificate over events.

## 5. Varying the annulus

One can also use a probability distribution $a_b$ on integer strides $1\le b\le B=B_m=o(m)$, fixed at each cutoff before the infimum over events. Require all these strides to fit the middle surface. In (2) replace $(m/b)S(A)$ by
$$
                  m\sum_b(a_b/b) S_b(A) .                           \tag{5}
$$
Here $S_b$ is (1) for stride $b$. One may split the weight at stride one between (1) and (4). The same rates hold. This permits different levels to obtain their lower bounds from different strides, with their weights charged.

Indeed take unit-spaced shells $0,\ldots,N$, $N=\lfloor T_0m\rfloor$, as in BR128 §2. For $B\le i\le N-B$ the neighboring predictions at $i-b,i+b$ give the same midpoint inequality, now with
$$
 B_{i,b}\le (Q_{i-b}-Q_{i+b})/4,\qquad
 \sum_{i=B}^{N-B}B_{i,b}\le (b/2)(Q_0-Q_N).
$$
Here $B_{i,b}$ denotes the annular Dirichlet cost on the original middle prediction. The last inequality follows by cancellation and monotonicity, since at most $2b$ initial and final terms remain. Select the shell minimizing $\sum_b (a_b/b) B_{i,b}$ before compression. At this shell form a single mixture of the kernels with normalized weights proportional to $a_b/b$. The minimum in (1) is concave in the pair of exit probabilities, so the mixture statistic dominates the normalized average of the statistics. Apply (3) and undo normalization to get
$$
   \sum_b (a_b/b) B_{i,b}\ge (c'/(8m))\|g_i\|_2^2 .
$$
For any color contribution use §4's domination before summing. Since $(N-2B+1)/m\to T_0$, the same raw-norm iteration follows. In particular, using equal weights at stride one on (1) and (4), a lower $c/m$ for **either one** on each event suffices for the edge $c/16$. This combines the two tests without choosing a transition kernel after seeing the event.

## 6. Discriminating controls

Write $d_1=E(z_A\mid A)$. Then $d_1^2\le S(A)\le d_1$. If a fraction $\alpha$ of starts have exit $\tau$ and the rest zero, the statistic is $\alpha^2\tau$. Hence $\alpha$ of order $m^{-1/2}$ at unit exit and a fixed fraction at exit of order $1/m$ can both work at $b=1$.

* For a stationary bit of rare mass $p_m$ take the channel that reveals the bit with probability $1-g/m$, otherwise revealing an erasure flag. Draw a fresh bit from its posterior. At fixed $g>0$ and $m>g$ the test on the rare letter gives $S=d_1=(1-p_m)g/m$, whereas the minimum of two realized exit bits has expectation of order $m^{-2}$. The unique nonconstant eigenvalue is $1-g/m$. Sending $g$ to zero defeats the test.
* On a cycle of length $m^{25}$ with uniform starts, observe a uniformly chosen incident edge and resample a uniformly chosen endpoint. This is a positive conditional compression, the lazy nearest-neighbor walk. Take $A$ an interval of length $m\ge2$, so $p=m^{-24}$. Only its two endpoints have positive exit, each $1/4$. Thus $m d_1=1/2$ but $S=1/m^2$. Over $n$ steps the escape is at most $E|D_n|/m\le\sqrt{n/2}/m$ using the lifted displacement on the integers. For physical time measured in $m$ steps, every fixed-delay reflected return on this normalized rare event tends to one. The first nonconstant Fourier eigenvalue is $(1+\cos(2\pi/m^{25}))/2$, with physical energy tending to zero. In fact, at **any** prescribed rare probability ceiling $p_*(m)\to0$ take cycle length $N=\lfloor m/p_*\rfloor$ instead. Every nonempty eligible set has at most $m$ states and at least two outgoing directed edges, so $m d_1\ge1/2$ uniformly. An interval of length $l=\lfloor N p_*\rfloor\in\{m-1,m\}$ still has $S=1/l^2$ and vanishing escape after $O(m)$ steps. The tent $g(i)=\min(i,l+1-i)$ on $1\le i\le l$, zero elsewhere, has Dirichlet quotient $O(l^{-2})$ by summing squared first differences. This disproves replacing $S$ by $d_1$ even on all its positive-mass levels in (3). The example concerns positivity and posterior resampling alone. It has no claim to the Wilson geometry or the phase hypotheses.

**Source and decision.** Ben Morris and Yuval Peres, [definition preceding (12), §2 before Lemma 3 and (13)](https://arxiv.org/pdf/math/0305349), use a common random threshold and the expected square root of the next mass. Ravi Montenegro, [Theorem 3.1 and Lemma 3.2](https://arxiv.org/pdf/math/0410545#page=5), compares this with time-reversed spread. For the recent comparison of conditional kernels, Mengxi Gao, Gareth O. Roberts and Andi Q. Wang, [Proposition 3.1 and Appendix B.1 proof, pp. 13 and 32](https://arxiv.org/pdf/2602.14692#page=32), transfer a weak Poincaré inequality from $TT^*$ to $T^*T$ by testing on $Tf$, using oscillation contraction and charging $\|f\|^2-\|Tf\|^2$ once. Here we work directly on the middle marginal with the full two conditional legs and restrict the variational calculation to the retained levels. No general mixing estimate or oscillation remainder is assumed. On 21 December searches on main and open PRs for annular redraw, Wilson rare escape and weak Poincare Wilson returned no matching argument.

At $b=1$ test (1) on the visible $p\le w/S_0^2$ levels first. The spread of the exits among conditioned starts matters. If the local products freeze on nearly all such starts, keep the full two-gate posterior before concluding anything about the physical edge. [Finite checks](rare129.py) compare the conditional law, level bound and adverse examples.
