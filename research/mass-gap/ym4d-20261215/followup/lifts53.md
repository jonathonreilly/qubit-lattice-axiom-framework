# LT53. A bounded change of weights on the retained Wilson circle

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-lifts53. Exploratory argument on the [pinned handoff](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/29b3d43015b5cd771f594332a80aa457aef812df). No empirical input or independent verification.

The cost in [LT52 (2)](lifts52.md) was exponentially small entrance into a discarded set. Here even survival through the heat period can tend to zero. We obtain a vacuum test on the actual retained paths and a different one using a weighted circle. A transfer back to a slow vector on the **whole** slice costs an extra comparison. Section 4 gives a failure case for omitting it.

## 1. Inputs and a bounded weight

Keep [CW51 §§1–3](combo51.md) and [LT52 §1](lifts52.md). Use stationary time first on each even periodic spatial cube of side $n$, four-dimensional isotropic pure Wilson SU(2), probability Haar, half trace, the same $\beta>0$ on all rectangles, $R$ the physical time transfer divided by its true Perron top in stationary coordinates $\pi$. Take dyadic $m=1/a\to\infty$, $n/m^2\to\infty$, $L=n/m$, even $j$ with $T=j/m\sim C_*\log L$, $0<C_*<\infty$. Assume
$$
 \max(\log L,1+\log\operatorname{Tr}R^j)\le G=o(L^{3/5}),\quad
 \Lambda=\min(\sqrt{LG},L^{3/5}),\quad u=2\lceil j/(2G)\rceil,\quad
 h=u/m,\quad W=L\Lambda/(Gh),\quad X=P\Pi_0 R^u .
$$
Here $P$ averages spatial translations and $\Pi_0$ averages flat twists. Kernels use their stated reference laws. All sets of rows below respect gauge, translations and flat twists. Write $\mathcal E_X(f)=\langle f,(I-X)f\rangle_\pi$.

Choose a measurable $A$, $K=1_A X1_A$, integers $q\ge2$, real $1\le b\le q$, $M\ge1$ and functions $\psi$ supported in $A$. Require
$$
 \operatorname{Tr}K^q\le M,\quad \|1-\psi\|_2=o(1),\quad
 q\mathcal E_X(\psi)=o(b),\quad
 D=\frac{W}{e^bM\sqrt q}\to\infty,\qquad V=D\sqrt{\min(q,\log D)} . \tag{1}
$$
These are on the original law. For $\psi=1_A$ the energy is the ordinary stationary entrance flow. At $b=1$ the exponent scale in LT52 is preserved up to constants. More generally, if $D_0=W/(M\sqrt q)\to\infty$ and $q\mathcal E_X(\psi)=o(\min(q,\log D_0))$, one can use $b=\max(1,\min(q,\tfrac12\log D_0))$ with the stated loss in $D$.

Put $\rho=e^{-b/q}$. Maximize
$$
 \mathcal F(w)=\langle w,Xw\rangle_\pi-\rho\|w\|_2^2
             =(1-\rho)\|w\|_2^2-\mathcal E_X(w)
      \quad\text{over }0\le w\le1_A .
$$
A maximizer exists by weak compactness, compactness of $X$ and upper semicontinuity. Clipping the real part of $\psi$ to $[0,1]$ decreases the energy by the stationary pair formula. This trial gives $\mathcal F(w)\ge(1-o(1))(1-\rho)$ since $1-\rho\gtrsim b/q$. Write $s=Xw$. The variational inequality against the box gives $w=1_A\min(1,s/\rho)$, by pointwise projection. At each sufficiently late cutoff $s>0$ by strict positivity and $w$ is invariant since $s$ and $A$ are. In particular for $B=\{w=1\}$,
$$
 \mathcal F(w)=\int_B(s-\rho)\,d\pi\le(1-\rho)\pi(B),\qquad
 \pi(B)=1-o(1),\qquad 1\le w/s\le e^{b/q}\ \text{on }A .            \tag{2}
$$
No uniqueness is needed. One can instead start at $1_A$ and iterate $z\mapsto1_A\min(1,Xz/\rho)$. The decreasing limit is fixed by dominated convergence and dominates a maximizer, so (2)'s core mass and ratio bounds still hold.

Use this auxiliary transition on $A$ with its own stationary law
$$
 S(x,dy)=X(x,dy)w(y)/s(x),\qquad
 \mu=ws\,\pi/Z,\quad Z=\langle w,Xw\rangle_\pi=1-o(1).
$$
Indeed $w\to1$ in $L^2$, hence also $s\to1$, and $\|\mu-\pi\|_{\rm TV}=o(1)$. Conjugating to $L^2(A,\pi)$ gives $\sqrt{w/s}\,K\sqrt{w/s}$, a compact positive semidefinite operator. Reversibility and stochasticity give contraction. Cyclic multiplication and (2) yield
$$
 \operatorname{Tr} S^q
 =\int_{A^q}\prod_{j'=0}^{q-1}\frac{w(x_{j'})}{s(x_{j'})}
                 X(x_{j'},x_{j'+1})\,\prod_{j'=0}^{q-1}d\pi(x_{j'})
 \le e^b M,\qquad x_q=x_0 .                                      \tag{3}
$$
Thus the new circle can be tested using the actual retained integrand with every correction charged. For $i\ge1$ the stationary $S$ path has density relative to the stationary $X$ path on $A^{i+1}$ equal to
$$
             Z^{-1} w(x_0)w(x_i)\prod_{l=1}^{i-1}(w/s)(x_l).         \tag{4}
$$
It vanishes off this set. Its upper bound is $e^{i}/Z$. With both endpoints in $B$ it is at least $1/Z$ **at every length**. At $i=0$ the single shared row has density $ws/Z\le1/Z$.

**One retained diagonal suffices.** The following improvement and the shorter filter below are from read53d. In (1) one can replace $e^b M$ in $D$ by any upper bound on $\operatorname{Tr}S^q$ and drop the separate bound on $\operatorname{Tr}K^q$. In fact
$$
 \operatorname{Tr}S^q\le\int_A (w/s)^q(x) K^q(x,x)\,d\pi(x)\le e^b\operatorname{Tr} K^q.
$$
Apply arithmetic-geometric mean to the $q$ junction weights in the nonnegative cycle integral, then rotate the integration variables. One may therefore take $b=q$, $\psi=1_A$ for **any** $\pi(A)\to1$, since $\mathcal E_X(1_A)\le\pi(A^c)$. There is then no separate entrance rate to prove. A small enough weighted count and a late test on those same paths are still required. The path bound in (4) uses $b/q\le1$ throughout.

## 2. A second invariant forces small energy after weighting

Use every real bounded $|F|\le1$ gauge-invariant mark in $[0,d]\times[-d,d]^3$, $d$ even and $d/m$ in a fixed compact subset of $(0,\infty)$, with initial prediction $g=V(F)$ in the notation of CW51. Let $Y$ be its full spatial mean on one path, $f=Pg$ its initial prediction, restricted as necessary. Under (1),
$$
        \langle f,(I-S^l)f\rangle_\mu=o(1)
 \qquad (l\ge1,\ \log(1+l/q)=o(V)).                                \tag{5}
$$

Here are the interfaces of the proof. At each fixed sufficiently small $\eta>0$, [LT52 (6)](lifts52.md) from [CW51 (6)](combo51.md) bounds the probability of a change of $Y$ by more than $\eta$ at lags $d+iu$ by $e^{-c_\eta W}$ for $0\le i\le k=\lfloor c'_\eta W\rfloor$. Use the same final and initial predictions of tests of $Y$ as in [PER51 (5)](period51.md), now paired across $S^i$ in $\mu$. The predictions still use the original conditional Wilson laws. They are invariant, and (4) bounds the new far probability by $Z^{-1}e^{k-c_\eta W}$, including the shared boundary. For any polynomial $p$ with $p(1)=1$, degree $\le k$, coefficient norm $\le e^{C_0 k}$ and modulus $\le1$ on the spectrum of $S$, use the signed sum of these pairs. Its two marginals are the two original prediction laws averaged against $\mu$, each within $o(1)$ in total variation of the original law of $Y$. This error is paid once because $p(S)1=1$.

In bins of width $\eta$ within two indices, expand the squared difference about the first bin's left endpoint. By conditional Jensen and contraction each rectangle costs $\le C\eta^2$ times the geometric mean of its two marginal bin masses. Summation costs $O(\eta^2)$ by bounded degree. All other bins together cost $\le 4Z^{-1}e^{(1+C_0)k-c_\eta W}=o(1)$ for small enough $c'_\eta$. The cross term is at most the final prediction's squared norm plus $\|p(S)f\|^2_\mu$. Jensen therefore gives $\|f\|_\mu^2-\|p(S)f\|^2_\mu\le O(\eta^2)+o(1)$.

Now [LT52 §3 (8)–(9)](lifts52.md) applies to $S$ with the chosen upper bound for (3). Here use just $F_0$ in LT52 (9), omitting $Q_N$. On $y<r$ every root factor lies in $[0,1]$ by monotonicity, the listed nodes are killed, and on $y\ge\delta$ dropping $Q_N$ only improves the absolute estimate. The coefficient and degree bounds follow directly from LT52 (8) and the product bound. Unlike the killed kernel in LT52, $S$ is stochastic, so $F_0(0)=1$ already preserves constants exactly. All splittings are counted with multiplicity for this same operator. For $\alpha\downarrow0$, $\alpha V\ge\sqrt V$, it gives such a polynomial uniformly $o(1)$ on spectral splittings $1-x\ge q^{-1}e^{-\alpha V}$. Send $\eta\downarrow0$ after the cutoff. The squared mass there tends to zero. Taking $\alpha$ sufficiently slowly decreasing proves (5).

For vacuum statements assume the same matched strongly continuous positive-energy completion as [CW51 §3](combo51.md), generated by bounded local predictions and the constant, with positive-time Gram convergence, constant pairings, and all [MC35 §4](matching35.md) inputs, bridge and shifts if using that calibration. If there is a second invariant then a centered generating $f$ has limiting squared norm $s_0>0$ by CW51's identification of the zero atom before the later heat. This persists under $\mu$ by boundedness. For some fixed $c>0$ and eventually every cutoff, there is a real centered unit $v$ in $L^2(\mu)$ invariant under translations and flat twists with
$$
                \|v\|_\infty=O(1),\qquad q\mathcal E_S(v)\le e^{-cV}. \tag{6}
$$
Indeed at least $s_0/2$ of the $\mu$-centered mass lies below $q^{-1}e^{-2cV}$ for some fixed $c>0$. Otherwise diagonalize violating cutoffs with $2c\downarrow0$, $2cV\ge\sqrt V$ in the preceding mass estimate. Apply $S^{\lfloor q e^{2cV}\rfloor}$ to the centered function and normalize. The norm is bounded below there, the supremum stays bounded and maximizing $(1-x)x^{2\lfloor q e^{2cV}\rfloor}$ gives (6).

## 3. What can be tested on the original paths

By (4) and the pair formula, (6) implies simultaneously for every integer $l\ge1$
$$
 \tfrac12\int_{B^2}(v(x)-v(y))^2K^l(x,y)\,d\pi(x)d\pi(y)
                  \le Z(l/q)e^{-cV}.                               \tag{7}
$$
Thus a sufficient test for simplicity at **any** $l$ as in (5), including $l\gg W$, is
$$
 \liminf (\pi\otimes\pi)\{K^l(x,y)\le e^{-aV}\}=0
                    \qquad\text{for every fixed }a>0 .              \tag{8}
$$
Extend $v$ by zero off $A$. Its variance under $\pi$ tends to one. In its independent-pair formula the outside of $B^2$ costs $o(1)$ by boundedness. On the exceptional set of (8) use boundedness again, elsewhere use (7) times $e^{aV}$ with $a=c/2$. One can instead test $S^l$ against $\mu^2$ by (6), or simply $\liminf\operatorname{Tr} S^l<2$ for $l\ge2$ as in (5) since the constant and (6) contribute at least $2-o(1)$. These tests do not require survival at $l$. In (8) the retained mass itself must exceed the exponentially small threshold on most pairs along the chosen subsequences.

For the **unrestricted** overlap test of [LT52 (11)](lifts52.md), an additional sufficient comparison is the following. On $B$ let $H$ be the first return of $X$ to $B$ in strictly positive time. Require for bounded invariant $z$ on $B$
$$
 \int_{B^2}(z(x)-z(y))^2\,d\pi(x)H(x,dy)
 \le e^{o(V)}\int_{B^2}(z(x)-z(y))^2\,d\pi(x) X(x,dy)               \tag{9}
$$
uniformly in $z$. With $C=B^c$, $H=X_{BB}+X_{BC}(I-X_{CC})^{-1}X_{CB}$. At each cutoff the Wilson kernel has a strictly positive lower bound by compactness, so the sum converges. Extend $z=v|_B$ by the expectation at first hit from $C$. This preserves the supremum, its $I-X$ image on $C$ is zero, and on $B$ that image is $(I-H)z$. By symmetry $H$ preserves $\pi|_B$ without normalization. Hence twice the extended energy equals the left side of (9). By (7) at $l=1$ this gives an actual $X$ witness after centering and normalizing, since $B$ carries variance $1-o(1)$. In particular the $P\Pi_0R^j$ loss is $\le(T/(qh))e^{-c'V}$ for some $c'>0$ by $1-x^{T/h}\le(T/h)(1-x)$ on the sector.

With simplicity from any sufficient test above and $G\le L^{\gamma+o(1)}$, $0\le\gamma\le3/5$, [RR46 (1)–(2)](rows46.md) gives
$$
 \|e^{-(t+\tau)\mathcal H}v_0\|\le e^{-(3-\gamma)\tau/C_*}
                  \|e^{-t\mathcal H}v_0\|,\quad
   t\ge0,\quad \tau>0,\quad v_0\perp1
$$
on that completion. The uniform rate concerns physical increments after arbitrary waits. No lower bound on nonzero local overlaps enters. Normalizing a disappearing vector before the limit is outside this argument.

## 4. Separation and a failed extrapolation

These reversible comparisons use physical semigroups $R(t)$, $X=R(h)$, trivial spatial action and $R=R(1/m)$. The first tests the numerical heat, entrance and overlap conditions. The passage tests the short-time separation for the specified smooth mark alone. Neither imposes the full family of Wilson mark inequalities or the Wilson identification.

* **Vanishing survival.** Take $m=L^{1/2}$ along square dyadic $L$ with dyadic square root, $G=L^{1/10}$, so $h\asymp(\log L)/G$ and $W\asymp L^{31/20}/\log L$. Give one row mass $1-p$, $p=(\log L)^{-1/4}$, and $N=\lfloor e^{G/3}\rfloor$ other rows equal shares of $p$. Take $q=\lfloor W^2 L^{-1/25}\rfloor$, $\lambda=\sqrt{\log L}/q$ and $R(t)=e^{-\lambda t/h}I+(1-e^{-\lambda t/h})\Pi_1$ with $\Pi_1$ stationary averaging. The log heat at $T$ is at most $\log(1+N)$. Keep only the common row. With $b=(\log L)^{1/3}$, $\psi=1_A$, $M=1$, we have $q\mathcal E_X(\psi)\sim(\log L)^{1/4}$, $V=L^{1/50+o(1)}$ and $S=1$. The survival from that row is $(1-p(1-e^{-\lambda}))^q\to0$. Yet (8) passes at $l=\lceil q\log L\rceil$, since the negative log density there is $O((\log L)^{5/4})$ on the common pair.

  In fact **no** LT52 choice reaches $V'/\log L\to\infty$ at this $X,W$. Its $q'\le W^2$ and $M'\le W$ force almost all rare rows out. Each retained rare row contributes at least $e^{-\lambda q'}$ to the killed trace by staying put, and $\lambda W^2=o(G)$. The common row must be retained. For any trial tending to one in $L^2$, its variance is at least a constant times $p$ by pairing the common row with the omitted ones. Its $q'$-energy is at least a constant times $p\lambda$, a polynomial floor incompatible with LT52 (2) at that scale. Conversely adding an independent fair sign of energy $e^{-L^2}$ and retaining both common sign states gives $S$ equal to the sign transition at $h$ and count $M=2$. Its heat at $l$ tends to two and (8) fails on opposite signs. Every fixed nonzero amplitude sees the extra invariant. A sign of vanishing stationary minority mass could disappear from all bounded readings.
* **A long passage through the deleted rows.** Take $G\asymp\log L$ with a sufficiently large constant, $h\asymp1$, $q=\lceil\log L\rceil$, $r=L^4$ on integer sides and $p=1/L$. On $0,\ldots,r$ put mass $(1-p)/2$ at each endpoint, total $p$ uniform inside. Use the continuous-time walk with conductance $p/(4r)$ on each nearest-neighbor edge, so rates out are $\le1$. Its heat is $\le r+1$. For the mark $x/r$ a fixed displacement through any time $O(W)$ needs at least a fixed fraction of $r$ jumps. The upper Poisson tail is $\exp[-\Omega(r\log(r/W))]$, stronger than the separated-event input used in §2. With $A$ the two endpoints, $b=1$, $M=2$, $\psi=1_A$, we have $q\mathcal E_X(\psi)\le qh p/(2r)=o(1)$ by spectral calculus. Here $w=1_A$ for the decreasing iteration, since even leaving an endpoint in time $h$ costs $O(p/r)$. The balanced sign on the endpoints has exponentially small $S$ energy by the same Poisson bound, and the mark has nonzero centered variance in the static limit.

  On the whole space $\operatorname{Var}_\pi z\le (r/2)\sum_{i<r}|z(i+1)-z(i)|^2$ by the independent-pair formula and Cauchy. The generator gap is at least $p/(2r^2)$, so $I-X$ has a polynomial lower bound off constants. This rules out the full witness, and (9) must fail. In particular $X^l$ tends to independent rows even in squared kernel norm at $l=\lceil q e^{\sqrt V}\rceil$, by summing at most $r$ excited squares. Replacing $K^l$ by $X^l$ in (8) would lose the distinction. Short-lag immobility and (1) alone cannot justify that replacement.

## 5. Sources and costs

Reused the [round prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round53.md) and [earlier reading](reading-alpoge.md). Additional main searches for “Wilson conditional chain”, “Wilson stationary restriction”, “Wilson trace kernel” and open PR search for Wilson and “trace chain” gave no hits. For the trace-process comparison, [Johel Beltrán and Claudio Landim, Corollary 6.2 and Proposition 6.3](https://arxiv.org/pdf/0910.4088#page=37) decompose the direct and returning rates and give the invariant restriction in their continuous-time setting. In (9) the discrete first return is summed directly.

[Levent Alpöge's original account with Claude](https://alpo.ge/remark.pdf), p. 1, p. 3 n. 4 and p. 4 items 7–16, is a qualified outline. It describes the square-root length of the theta-lift chain between definite unitary groups, multiplicity, norms and divisibility, a seesaw giving a common Bessel period independent of the characters, then additional averaging across characters. In (3)–(4) all insertions use one kernel at one cutoff. The cyclic cost telescopes to one factor per junction. The two endpoints in (8) must be independent stationary draws. Setting them equal can miss the sign test. A bounded indicator at fixed confidence and absolute tolerance $\epsilon$ uses $O(\epsilon^{-2})$ independent pairs given exact densities. Evaluating $K^l$ itself requires $l$ projected steps, up to $8n^3$ orbit terms per step and integration over all internal rows. No efficient sampler or free replication is assumed.

Separately, for the December Alpöge–Anonymous–Claude work see [MIT's December 12 archive index](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's report, ExtendedRiemannHypothesisProvedB](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) on the regularized Dedekind zeta statement. In the **unofficial mirror**, [M62381, lines 21–86][scale] obtains the square-scale input and a prime window, sets $m=\lceil\sqrt x\rceil$ and keeps the loss of one power in the lower prime exponent. [Lines 86–127][shift] sandwich the displaced second argument between $qx(1-x^{-\delta})$ and $qx$, check the shares lie in $[0,1]$, and invoke both the displacement and square-scale estimates. [Lines 128–178][pay] absorb the powers of $\log x$ and the separate cutoff cost using $\delta<1/2$. These are selected proof readings, with symbols local to that source. No archive identity check, Lean replay or arithmetic premise.

[Exact diagnostics](lifts53.py) · [output](LIFTS53.txt). They compare the path and circle weights, a shared row and an independent pair, and a failed energy comparison. On the matched Wilson trajectory the short heat, (1), a sufficient late test such as (8), the nontrivial construction and independent verification remain open. A next estimate is the retained diagonal count together with a lower tail for the same retained bridges after weighting. Full-slice mixing alone does not supply it.

[scale]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L21-L86
[shift]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L86-L127
[pay]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L128-L178
