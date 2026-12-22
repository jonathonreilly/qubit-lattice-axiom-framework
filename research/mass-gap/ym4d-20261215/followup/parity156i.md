# PT156i. The signed Wilson trace is nonzero and carries transitions

22 December 2026 UTC. OpenAI Codex. Working proof on [FC156i](curvature156i.md) and the [tilted gluing of 145 §1](rect145.md). No separated continuum return, choice of running or gap input. The result tests the actual signed quantity of [OD155i](odd155i.md), including which spectral index can be odd.

## 1. Lower estimate

Let $D,V,s=2h,t=h/2$ be as in [MK156i](marked156i.md). Take $R=\lceil8\beta^{1/4}\rceil$, $s,n\ge C_0 R$ with sufficiently large absolute $C_0$ and $n$ integer. In this note $n$ is any length of a tilted trace. Define
$$
        Z_n^d=\operatorname{Tr}D^n,\qquad Q_-=(1-V)/2,\qquad
        \theta_n=\operatorname{Tr}Q_-D^n/Z_n^d .
$$
The untwisted law has periods $(n,n),(s,-s)$ and the two ordinary spectator periods $s$. The law in any embedded box, given its exterior, is the ordinary Wilson specification. The twisted trace is a strictly positive Wilson integral by shifting the closing by $(h,-h)$, so $\theta_n<1/2$.

For every fixed $0<\alpha<1/4$, $J=\lfloor\beta^\alpha\rfloor$, uniformly as $\beta\to\infty$,
$$
                  \boxed{\quad 0<-\log\theta_n=o(n/J).\quad}          \tag{1}
$$
Also, for every fixed $0<a<b<\infty$, there are at least $c_{a,b,\alpha}(s/R)^3$ ordered pairs of positive eigenvalues $d_i,d_j$ of $D$ counted with joint eigenbasis multiplicity, with
$$
               v_i v_j=-1,\qquad a<J\log(d_j/d_i)<b,                 \tag{2}
$$
where $v_i,v_j$ are the eigenvalues of $V$. These are actual transitions of the local difference used below. The count does not require the more highly weighted index to be a vacuum.

For $n=t,h$ in particular, increasing $C_0$ for $s$ if necessary, the two strictly positive relative differences are
$$
        (Z_1-Z_3)/Z_1=2\theta_t,\qquad (P_d-P)/P_d=2\theta_h            \tag{3}
$$
in the **axial** notation of MK. Hence also $\rho\ge(2\theta_t)^{2/3}$ by $P^3\le P_d^3\le (Z_t^d)^2 W$. In (3) the axial labels 1 and 3 refer to the shifts, not to powers of $D$. In particular exact cancellation and uniform decay at a fixed positive rate per tilted step are both excluded in this regime. The bound allows decay at the physical rate when the inverse spacing is much larger than $J$.

## 2. A separated positive reading

Use any $\alpha<\gamma<1/4$ and admissible $k$ in FC. Write $y=(x_0+x_1)/\sqrt2$ and $z=((x_0-x_1)/\sqrt2,x_2,x_3)$. Take $\phi=A(y)B(z)$ with real nonnegative smooth compactly supported factors of positive integral, $A$ even. Use the observation $F$ of FC (1) centered in a slab of width $w=w_0 J$ steps of $D$, with $w_0$ a sufficiently large fixed even integer. Both the paths and faces are strictly inside with margins, as are their images under the layer reflection. Write
$$
                          X=(F-VF)/2
$$
for the difference from its tangential translate, and $M$ for its marked slab kernel. Then $V M V=-M$ and $|X|\le1$. The adjoint uses the reflected paths, still with coordinate 2 last. The adjacent center convention uses two layers per step, so a free gap of $l$ places the reflected centers $w+l$ steps apart along $(1,1)$.

Use $q=(w+l)/J$ with a finite limit $q_*>w_0$. The normalized reading is
$$
 C_n(l)=\frac{\operatorname{Tr}D^l M D^{n-2w-l}M^*}{Z_n^d}
          \ \longrightarrow\ K(q_*)=\tfrac12 e^{-v}
                         \left({\sinh c(q_*)\over c(q_*)}-1\right),
 \qquad c(q)=C(q,q,0,0),\quad v=C(0),                                \tag{4}
$$
where $C$ is FC (2). Indeed the two centers on the same side of the tangential half turn use the joint limit. The two crossed terms factorize in the limit by conditioning outside a radius-$13R$ neighborhood of one mark and using the uniform one-mark limit. The translated box is disjoint because the period and the tangential separation are large enough. This proves (4), independently of the slab position.

For $q\ge w_0$, integrate the normal frequency in FC (2), writing $p$ for the three tangential frequencies and $p_2,p_3$ for the spectator components. One obtains
$$
 c(q)=\int
 { (p_2^2+p_3^2)p_2^{2k}|\widehat B(p)|^2\over2|p|}
       \left(\int A(y)e^{|p| y}\,dy\right)^2
       e^{-\sqrt2 q|p|}\,{d^3p\over(2\pi)^3}.                       \tag{5}
$$
This uses the inverse Fourier transform of $(\xi^2+|p|^2)^{-1}$, namely $e^{-|p||y|}/(2|p|)$ by direct transformation. The supports in $y$ are disjoint and $A$ is even. Thus $c(q)>0$ and $c(q)\asymp q^{-4-2k}$ for large $q$, by scaling $p$ by $1/q$ and using the nonzero integrals. Consequently $K(q)\asymp q^{-8-4k}$. In particular no exponentially decaying upper bound in $q$ holds for this **scaled limiting return**.

## 3. Odd mass, without choosing an index

Write the trace (4) as a nonnegative sum of $d_i^l d_j^{n-2w-l}|M_{ij}|^2/Z_n^d$. Nonzero terms have exactly one odd index. Put $Q_-$ first in the short gap and then in the long one, and **add** the results. For $l$ a fixed positive multiple of $J$ up to rounding, in either case extract $Q_-D^l$, since the long gap also contains at least $l$ steps. Its Schatten $n/l$ norm is $(\theta_n Z_n^d)^{l/n}$. Give each marked kernel a fourth norm with $n/4-w$ steps of padding from the long gap touching it. Each costs at most $(Z_n^d)^{1/4}$ by the bounded-mark proof of [MK §2](marked156i.md) at total length $n$. The long gap has enough length for both pads even after extraction. Apply Hölder to the remaining powers, each at exponent $n$ divided by its length. It follows that
$$
                       0\le C_n(l)\le 2\theta_n^{\,l/n}.             \tag{6}
$$
A positive limit in (4) proves strict positivity eventually. For each fixed $q>w_0$ choose $l/J\to q-w_0$ to get
$$
        \limsup_{\beta\to\infty}(J/n)\log(1/\theta_n)
                    \le {\log(2/K(q))\over q-w_0}.
$$
Send $q$ to infinity **after** taking this limit and use (5). This gives (1). The reasoning uses no assumption on which propagation arc carries the odd index.

## 4. A band on the two-index space

Fix $q_0>w_0$, $l_0/J\to q_0-w_0$. Form the finite positive measure with the summands of (4) at $l_0$ as weights, and points $u=J\log(d_j/d_i)$. Null eigenvalues have zero weight. Its Laplace integrals at $z=(l-l_0)/J$ are precisely $C_n(l)$. At two opposite fixed small $z$ up to rounding they are bounded by one, since the readings have modulus at most one. This gives exponential tightness in $u$ and uniform integrability on a smaller strip, also justifying passage from rounded parameters to fixed ones. Every subsequential limit has transform $K(q_0+z)$ near zero. This determines a unique measure by analytic continuation to the imaginary axis and Fourier uniqueness.

For explicit support let $\nu$ be the pushforward of the positive factor in (5), before its last exponential, by $p\mapsto\sqrt2|p|$. Then the measure just obtained is
$$
           \tfrac12 e^{-v}e^{-q_0 u}
                       \sum_{m\ge1}{\nu^{*2m}(du)\over(2m+1)!}.       \tag{7}
$$
The weighted series is finite by (5). The density of $\nu$ is positive near zero on the positive side by the angular integral and continuity of $\widehat B$ there. The convolutions therefore charge every positive open interval in the sum. Thus the contribution of $a<u<b$ to (4) at $l_0$ is bounded below by a fixed positive constant for all large sizes. This also shows why a single fitted energy would be inappropriate for the test.

For the count place $N\ge c(s/R)^3$ translates in the same layer, including each translated partner in its own pair, with all $2N$ centers separated by at least $40R$ modulo the periods. Use a grid in the first half of the tangential period away from the ends and the two full spectator periods. In the ordinary positive law on the untwisted tilted torus, let $\Gamma$ be the second moment matrix of the $X_i$ on this slab. Conditional on the common exterior of their disjoint radius-$13R$ cubes (including boundary edges), fillings are independent. Conditional means of $X_i$ are uniformly $o(1)$ by FC, since the same limit holds in either cube. Hence
$$
                      \Gamma\le I+H,\qquad H\ge0,\quad
                                    \operatorname{Tr}H=o(N).         \tag{8}
$$
Here $H$ is the second moment of the vector of conditional means. This estimate allows $N$ arbitrarily large. An entrywise small error times $N^2$ would not suffice.

The $N$-by-$N$ return matrix with $M_i,M_j^*$ in (4) is positive by its spectral expansion. It is bounded by $\Gamma$ in quadratic form, by ordinary Cauchy on the two reflected lists with the same marginal second moments. Keeping only the band gives a smaller positive matrix with trace at least $c_{a,b,\alpha}N$ by (7). Trace (8) on its range to deduce rank at least $c_{a,b,\alpha}N-o(N)$. Each ordered spectral pair contributes rank at most one. This proves (2) after changing constants.

The estimates provide no upper on the physical pressure difference, on the number of low states, or on a vacuum return in the matched theory. In particular (1) concerns the *fraction* of tilted heat in one translation parity, while (2) concerns two-index differences. Neither supplies a new physical vacuum.
