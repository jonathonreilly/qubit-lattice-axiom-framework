# LT52. A common-period filter after removing rare parts of the Wilson circle

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-lifts52. Same-family exploratory argument from [round 51](sources51.md). A part of a large heat trace can be discarded if the stationary chain reaches it sufficiently slowly. The price is on the **ordinary stationary chain**, even when the discarded set carries nearly all the periodic measure. A flat polynomial below the tested cut is important when many levels remain. No empirical input.

## 1. Estimate

Keep the actual model, limits, support and matching in [CW51 §§1–3](combo51.md). In particular use stationary time first on the periodic spatial cube of even side $n$, isotropic pure four-dimensional Wilson SU(2), probability Haar and half trace, unchanged $\beta>0$ on the rectangles, dyadic $m=1/a\to\infty$, $n/m^2\to\infty$, $L=n/m$, even $j$ with $T=j/m\sim C_*\log L$, $C_*>0$. Use the physical time transfer $R$ at its **true** Perron normalization in stationary coordinates $\pi$. With spatial mean $P$ and flat-neutral projection $\Pi_0$ write $B_i=\operatorname{Tr}P\Pi_0 R^i$,
$$
 \max(\log L,1+\log\operatorname{Tr}R^j)\le G=o(L^{3/5}),\qquad
 \Lambda=\min(\sqrt{LG},L^{3/5}),\qquad
 u=2\lceil j/(2G)\rceil,\quad h=u/m,\quad W=L\Lambda/(Gh),\quad X=P\Pi_0R^u .
$$
Only the short heat assumption of CW51 is imposed here. In place of its later heat take **any** integers $q\ge2$ and invariant slice sets $A$ (gauge, translations and flat twists). Let $C=1_A X1_A$. Require numbers $M\ge1$ with
$$
 \operatorname{Tr} C^q\le M,\qquad
 D=\frac{W}{M\sqrt q}\to\infty,\qquad
 \omega=\min(q,\log D),\quad V=D\sqrt\omega .
                                                               \tag{1}
$$
Assume that for a fixed $b>0$ some functions $\psi$ supported in $A$ satisfy
$$
 \|1-\psi\|_2=o(1),\qquad q\langle\psi,(I-X)\psi\rangle\le e^{-bV}.
                                                               \tag{2}
$$
For $\psi=1_A$ this asks for $\pi(A^c)=o(1)$ with **no rate**, and the stated price on $q$ times the stationary one-step flow of $X$ ($u$ lattice steps) from $A$ to $A^c$. The trace in (1) is exactly $B_{qu}$ times the probability that all $q$ junctions belong to $A$ on the projected $qu$ circle. Direct cyclic integration gives the useful upper
$$
 \operatorname{Tr} C^q\le\int_A X^q(x,x)\,d\pi(x).
                                                               \tag{3}
$$
Here the diagonal uses the integrated positive kernels. Neither restriction is renormalized.

An equivalent interpretation of (2), up to reducing $b$, is stationary probability $1-o(1)$ of **avoiding** $A^c$ at all junctions from 0 to $l=\lceil q e^{bV}\rceil$ in steps of $X$. Indeed the survival probability is $\langle 1,C^l1\rangle$. In one direction use $\psi=C^l1$, so $\|\psi-1\|^2\le1-\langle1,C^l1\rangle$ by the sub-Markov property and $q\langle\psi,(I-X)\psi\rangle\le q/(2l+1)$ by spectral calculus. Conversely (2) gives $\|(I-C^l)\psi\|^2\le(l/q)e^{-bV}$, which proves survival with any smaller positive exponent. This observation and the squeeze below are due to lreview52.

For any bounded local prediction $g$ as in CW51, put $f=Pg$. Then
$$
  \langle f,(I-X^s) f\rangle=o(1)
  \quad\text{if }s\ge1\text{ is integral and }\log(1+s/q)=o(V).
                                                               \tag{4}
$$
On the matched completion, the **full** return at every diverging physical delay $t$ with $\log(1+t/(qh))=o(V)$ tends to the limiting zero atom. A second invariant forces real centered unit vectors $v$ in the exact $P\Pi_0$ sector with, for fixed $c>0$,
$$
 \|v\|_\infty=O(1),\qquad
 \langle v,(I-X)v\rangle\le q^{-1}e^{-cV},\qquad
 \langle v,(I-P\Pi_0R^j)v\rangle\le \frac{T}{qh} e^{-cV}.
                                                               \tag{5}
$$

* At $A$ the whole space, $q=\lceil L/(2h)\rceil$, $M=B_{n/2}$, this recovers the CW51 scale up to constants. It also works when that heat diverges too fast for CW51 but the kept heat satisfies (1) and the stationary cost (2) holds.
* At polynomial $B_j$ take $G\asymp\log L$ by [ZM49 §2](zero49.md), $h\asymp1$ and $q=\lceil T/h\rceil$. Then $M=B_j$ works on the entire slice for $B_j=o(L^{3/2}/\log L)$. When $B_j\le L^{3/2-\epsilon}$ with fixed $\epsilon>0$, $V\asymp_\epsilon L^{3/2}/(B_j\sqrt{\log L})$. In particular the bounded-heat exponent improves the $L^{3/2}/\log L$ of [JD50](diagonal50.md). Using only powers spaced by $j$ would spend the degree budget differently.

## 2. Carry the stationary comparisons through killing

Let $Y$ be the full spatial mean of the real mark $|F|\le1$ of even width $d\asymp m$. One may center $Y$ and $f$ throughout, changing only absolute constants. For fixed sufficiently small $\eta>0$, [CW51 (6) and §3](combo51.md) give
$$
 \sup_{0\le i\le k}\Pr(|Y-U_0^{d+iu}Y|>\eta)\le e^{-c_\eta W},
 \qquad k=\lfloor c'_\eta W\rfloor ,
                                                               \tag{6}
$$
where $c'_\eta>0$ can be taken arbitrarily small after $c_\eta$ is fixed. This uses the reflected products already priced there, including all shared fields. No additional independence of lattice translates is assumed.

Let $p$ be a real polynomial of degree at most $k$, coefficient sum in absolute value $\le e^{C_0k}$ for a fixed $C_0$, with $|p|\le1$ on the spectrum of $C$ and $\|p(C)1-1\|_2=o(1)$. Then
$$
             \|f\|_2^2-\|p(C)f\|_2^2\le O(\eta^2)+o(1).
                                                               \tag{7}
$$
In the signed pair proof of [PER51 (5)](period51.md) pair the final and initial predictions of value tests of $Y$ across $C^i$ in place of $X^i$. For $i=0$ keep the shared boundary with no deletion. For each $i$ the positive pair measure is dominated by its original counterpart, since the kernel of $C^i$ keeps just paths with the specified visits. The far rectangles therefore cost at most $O(e^{C_0 k-c_\eta W})$ in total. **No coefficient multiplies a probability of visiting the deleted set.** For bins of width $\eta$ with indices at distance at most two, expand the square about the left endpoint of the first bin. Contraction of $p(C)$ bounds the sum over these rectangles by $O(\eta^2)$ since each bin has at most five neighbors and its indicator predictions have norm at most the square root of its mass. The two marginals now integrate the square to $E Y^2+o(1)$ each by the hypothesis on $p(C)1$. With final prediction $f_-$ the cross term is $2\langle f_-,p(C)f\rangle\le E Y^2+\|p(C) f\|^2$. This proves (7) for $c'_\eta$ sufficiently small.

## 3. Flatten the product below the last root

Take any sequence $\alpha\downarrow0$ with $\alpha V\ge\sqrt V$, and define
$$
       r=q^{-1}e^{-\alpha V},\qquad \delta=\omega/(8q).
$$
Use the positive compact contraction $C$, with splittings $y=1-x$ for its eigenvalues $x$. Count the list $\mathcal T$ in $[r,\delta)$ with multiplicity. There are at most $M e^{2q\delta}\le M D^{1/4}$ entries by (1), and at most $e^2 M$ of them below $1/q$. Hence
$$
 H=\sum_{t\in\mathcal T}(1+\log(\delta/t))
 \lesssim M\alpha V+M D^{1/4}(1+\log(1+\omega))=o(MV).
                                                               \tag{8}
$$
In particular no $\log q$ price appears. We build $p(1-y)$ in a common polynomial variable
$$
 a_0=\lfloor\delta^{-1/2}\rfloor,\qquad
 z=z(y)=1-\left(\frac{\sin(a_0\theta)}{a_0\sin\theta}\right)^2,
 \qquad \theta=\arcsin\sqrt y .
$$
Use its continuous value at zero. The formula
$z=2a_0^{-2}\sum_{l=1}^{a_0-1}(a_0-l)(1-\cos(2l\theta))$
gives degree $\le a_0$ in $x$, coefficient norm $\le e^{O(a_0)}$ by the Chebyshev recurrence, and monotonicity for $y\le\delta$ since $a_0\theta\le\pi/2$ there. On the full interval $0\le z\le1$ and $z\asymp\min(1,y/\delta)$. Indeed for $a_0\sqrt y\ge\sqrt2$ the sine quotient squared is at most $1/2$. Otherwise bound the sum above by its quadratic majorant and below by the terms $l\le a_0/2$ where $l\theta\le\pi\sqrt2/4$.

Put $d_0=\lfloor k/(2a_0)\rfloor\asymp_\eta MV$, $N=\lceil M\rceil$, and
$$
 F_0(z)=(1-z)^{d_0}\prod_{t\in\mathcal T}(1-z/z(t)),\qquad
 Q_N(z)=\sum_{i=0}^N [z^i](1/F_0)\ z^i,\qquad
 p(1-y)=F_0(z(y))Q_N(z(y)).
                                                               \tag{9}
$$
The reciprocal is expanded at zero with nonnegative coefficients. At $\tau=c_0 r/\delta$ for a sufficiently small absolute $c_0$, all ratios $\tau/z(t)\le1/2$ and $\tau\le1/2$. Thus
$$
 \log(1/F_0(\tau))\lesssim d_0\tau+\sum_t r/t
 \lesssim M\left[1+(V/\omega+D^{1/4})e^{-\alpha V}\right]=O(M).
$$
Here the first $O(M)$ roots can cost order one each, and all roots $\ge1/q$ cost at most $e^{-\alpha V}$ each. Hence $\log Q_N(1)\le N\log(1/\tau)+O(M)=o(MV)$. On $y<r$, $p(1-y)\in[0,1]$ by truncation. On $y\le q^{-1}e^{-2\alpha V}$ the missing tail in the product is at most
$(z(y)/\tau)^{N+1}/F_0(\tau)\le (C_1e^{-\alpha V})^{N+1}e^{O(M)}=o(1)$.
This step avoids requiring $Me^{-\alpha V}\to0$. Every listed node is killed exactly. On $y\ge\delta$ the product has modulus at most $(1-c_1)^{d_0}\exp(O(H))Q_N(1)=o(1)$ for an absolute $c_1>0$.

The degree is at most $a_0(d_0+|\mathcal T|+N)\le k$ eventually by (8). The logarithm of the coefficient norm is at most $O(a_0(d_0+|\mathcal T|+N))+O(H)+\log Q_N(1)\le C_0 k$ eventually for an absolute $C_0$. Finally $\langle\psi,(I-C)\psi\rangle=\langle\psi,(I-X)\psi\rangle$. By (2) the squared mass of $\psi$ outside the flat interval is at most $e^{-(b-2\alpha)V}$. Thus $p(C)1=1+o_{L^2}(1)$ by contraction. Apply (7), then let $\eta\downarrow0$. The squared mass of $f$ on $y\ge r$ is $o(1)$ for every such sequence $\alpha$, since the filter is uniformly $o(1)$ there on the spectrum.

## 4. Return to the unmodified transfer

Choose $\alpha$ so $sr=o(1)$ in (4). Then $\langle f,(I-C^s)f\rangle=o(1)$. By (2), $\|(I-C^s)\psi\|^2\le(s/q)e^{-bV}=o(1)$, whence $\|(I-C^s)1\|=o(1)$. Kernel domination gives
$|\langle f,(X^s-C^s)f\rangle|\le\|f\|_\infty^2\langle 1,(I-C^s)1\rangle$.
This proves (4). For fixed physical $w>0$ and a diverging delay $t$ as in the statement put $s=\lceil t/h\rceil$. Then
$$
 \langle f,X^s f\rangle\le\langle g,e^{-t E}g\rangle
                    \le\langle g,e^{-w E}g\rangle
$$
eventually by spectral positivity, with $E=-m\log R$. The left tends to the limiting zero atom by (4) and the identification of $\|Pg\|^2$ in [CW51 §3](combo51.md), which uses its short heat assumption only. Pass to the right limit at fixed $w$, then let $w\to\infty$. This uses the positive-time Gram, constant pairings, density and continuity there, including the separate [MC35 §4](matching35.md) assumptions if that calibration is used.

A second invariant gives a centered bounded $f$ with limiting squared norm $s_0>0$ by those same inputs. Some fixed $c_2>0$ eventually puts mass at least $s_0/2$ in $y<r_2=q^{-1}e^{-c_2 V}$. Otherwise one could choose successively later violating cutoffs with $c_2\downarrow0$, $c_2 V\ge\sqrt V$, contradicting §3 on this subsequence. Decrease $c_2$ below $b/2$ and set $l=\lfloor1/r_2\rfloor$. The vector $C^l f$ has norm bounded below, bounded supremum by sub-Markov contraction and mean $o(1)$ by the preceding constant estimate. Its $I-X$ energy equals its $I-C$ energy since it is supported on $A$, hence is $O(r_2)$ by maximizing $y(1-y)^{2l}$. Center and normalize. The vector remains in the exact sector, and $1-x^{T/h}\le(T/h)(1-x)$ there, giving (5).


## 5. Price the deletion and test the remaining witnesses

One explicit attempt to choose $A$ works as follows. For even $q$ let $H(x)=X^q(x,x)$, $A=\{H<4R_0\}$, $R_0\ge1$. Use $\psi=(2-\sqrt{H/R_0})$ clipped to $[0,1]$. Then
$$
 \|1-\psi\|_2^2\le\pi(H>R_0),\qquad
 q\langle\psi,(I-X)\psi\rangle
 \le \frac{q}{R_0}(B_{qu}-B_{(q+1)u}).
                                                               \tag{10}
$$
Indeed $\sqrt H$ is the norm of the $X^{q/2}$ row in $L^2(\pi)$. Use the reverse triangle inequality in the stationary pair Dirichlet form. Summing the squared row difference there gives exactly the trace decrement before dividing by $R_0$. For fixed $q$ the trace bound in (3) is nondecreasing with $R_0$. A direct use of $B_{qu}$ for the decrement can lose the entire gain. Replacing the right hand side by the actual clipped energy permits dropping fast modes that barely move this scalar. An attempted count of slow intervals using only small absolute displacement of $Y$ also fails at the inference to relative retention. If an inner interval has mass $p$ and a surrounding one mass $p'$, staying in the latter with high probability starting in the former only directly gives a normalized matrix element of order $\sqrt{p/p'}$. No lower bound on this ratio is used above.

To test the resulting witnesses, set $J_q=\sum_{i\ge0}(3/4)4^{-i} X^{q2^i}$ in the **undeleted** chain. Given (1)–(2) the condition
$$
 \liminf\Pr_{\pi^2}\{J_q(x,y)\le e^{-a_1 V}\}=0
                 \quad\text{for each fixed }a_1>0                   \tag{11}
$$
suffices to exclude (5). The mean length is $3q/2$. Thus the $J_q$ loss is at most $3e^{-cV}/2$. Split the independent-pair variance formula at $a_1=c/2$ as in CW51 (8), paying $2\|v\|_\infty^2$ times the exceptional probability plus $3e^{-cV/2}/2$. Together with the hypotheses of [RR46 (1)–(2)](rows46.md), $G\le L^{\gamma+o(1)}$, $0\le\gamma\le3/5$, this gives the rate $(3-\gamma)/C_*$ on the matched complement of the constant after every wait. The lower limit is on that same sequence.

Each endpoint of (11) must be an independent stationary draw. The exact conditional score [PER50 (1)–(2)](per50.md) works with $X$ in place of $K$. Fix crossed endpoints $x,v$, draw fresh $y\sim X^l(x,\cdot)$ and $d'\sim X^p(v,\cdot)$ independently, $l=q2^i$, $p\ge1$. The ratio
$$
 \frac{X^l(x,v)X^p(d',y)}{X^l(x,y)X^p(d',v)}
$$
has conditional mean $X^l(x,v)$ by cancellation and integration. The conditional mean is common only at fixed $l$, before mixing over $i$. Each full projected entry costs up to $8n^3$ integrated terms. Each fresh repetition uses $u(l+p)$ lattice steps and four entries before reuse, with the two roots held fixed. Repeating the same draw does not give independent information. Truncation at $i<I$ costs $4^{-I}$ in mean, hence at most $e^{a_1V}4^{-I}$ in probability for error above $e^{-a_1V}$. Thus exponentially long paths can still enter. A clipped hinge $(1-J_q/t)_+$ upper bounds half the probability below $t/2$ and is bounded above in expectation by using an unbiased conditional score inside the hinge. At fixed confidence an absolute tolerance $v_0$ for that bounded expectation costs $O(v_0^{-2})$ independent outer groups. No uniform ratio variance or cheap exact sampler is assumed.

## 6. Controls and sources

* Take the positive reversible comparison $R(t)=z_t I+(1-z_t)\Pi_1$, $z_t=\exp(-t e^{-L^2})$, $\Pi_1$ averaging over the stationary law. Give one point mass $1-p$ with $p=1/\log L$, and split the remaining mass among $\lfloor L^2\rfloor$ equal points, all translation invariant. The full heat $1+\lfloor L^2\rfloor z_t$ fails the count in (1) at every possible $q$ with $D\to\infty$ since then $q\le W^2$. Yet $A$ the common point, $q=\lceil T/h\rceil$, $M=1$ works. Its entrance flow is $p(1-p)(1-z_h)$, satisfying (2), and (11) holds since the density on the common pair is at least one. This isolates the effect of the new hypotheses. Even (10) would require care with ordinary positive-energy spectators whose trace derivative is only polynomially small. A product with an independent fair sign at energy $e^{-L^2}$ still satisfies (1)–(2) at $M=2$ on the lifted $A$. Off-diagonal sign entries of $J_q$ averaged over the other independent endpoints are at most $3qh e^{-L^2}/2$. Thus (11) fails by Markov's inequality. Reusing the first endpoint as the second hides this failure.
* For $O(L^3)$ independent translated fair signs at fixed energy $E_0>3/C_*$, the ordinary heat tends to one at $T$, by $(1+e^{-TE_0})^{O(L^3)}$. For $q=\lceil T/h\rceil$ each projected density in (11) tends to one in $L^2(\pi^2)$ uniformly, since its squared centered norm is bounded by $B_{qu}-1$. The massless Bose comparison without its zero oscillator fails the short heat assumption by the $\gtrsim(L/\log L)^3$ log heat from opposite momentum pairs of [ZM49](zero49.md). These are comparisons of implications, not Wilson realizations.
* Reused [the prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round51.md), [the earlier reading](reading-alpoge.md) and [round 51 sources](sources51.md). Main code searches for “slow cut heat”, “balanced cut”, “stationary bottleneck” returned no hits. The open-PR search “stationary heat” returned broad assembly and recovery records. A targeted literature search on killed heat kernels, spectral profiles and metastability found [Sharad Goel, Ravi Montenegro and Prasad Tetali](https://tetali.math.gatech.edu/PUBLIS/GMT.pdf), §1 for the conductance and spectral profile context. No spectral profile bound is imported.
* [Levent Alpöge's original outline with Claude](https://alpo.ge/remark.pdf), pp. 1, 3 n. 4 and 4 items 7–16, describes multiplicity from iterated theta lifts, divisibility and lift costs, then a common Bessel period independent of the Hecke characters before extra averaging. The author qualifies the outline. Our common variable in (9) charges every lifted factor and its reciprocal correction. All powers use one compressed transfer at fixed cutoff. There is no arithmetic divisibility or automorphic input here.
* For the separate December work of Alpöge, Anonymous and Claude, [the MIT distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) identify the December 12 sources and exact ExtendedRiemannHypothesisProvedB target. The following is a further **unofficial mirror** reading of w621260. [M56340 lines 148–177][depth] restrict to primes in $[32cm,Z]$, $Z=(q_0m^2)^2$, zero depths below $\beta/T$, and retain the bounds $\beta/T\le s\le\beta T$ when nonzero and $s\le2ma/Q$. [Lines 205–239][cost] account for a common modulus through powers of two depending on the index, and bound two aggregate costs separately. [Lines 248–282][both] use the share identity w144266 on **both** the principal expression and the error HH. [Lines 291–328][lower] first apply w965697 on a singleton, then multiply by nonnegative shares. [Lines 340–372][final] pay the two prime sums and invoke the aggregate bound w276996 including the small-prime correction. [M19006 lines 17–58][small] split below $\lceil8cm\rceil$, drop the nonnegative subtracted term and bound the shares by one to pay $16c(4+2\log m)/m$. In M56340 the parameter here is $4c$. [M19006 lines 78–84][share] identify the basis cardinality with field degree in the share formula. In [M08527 lines 317–351][division] the aggregate error $kaP$ is divided by $a\kappa\sum r_\alpha$ using $km\le2\ell^c\kappa\sum r_\alpha$, where $\kappa$ denotes w568087. The final error also includes $200c\ell/m$. These are readings of proof steps, with parameter names local to that source. No archive comparison, independent reconstruction of its upstream inequalities or Lean replay is claimed.

[Finite checks](lifts52.py) · [output](LIFTS52.txt). The exact rational tests distinguish total and restricted trace, deletion and conditional normalization, shared and independent draws, and flat and uncorrected filters. They do not verify the limiting analysis. The short heat on a feasible matching, (1)–(2) or a suitable unrestricted count, (11), the nontrivial matched construction and independent verification remain open.

[depth]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M56340.lean#L148-L177
[cost]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M56340.lean#L205-L239
[both]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M56340.lean#L248-L282
[lower]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M56340.lean#L291-L328
[final]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M56340.lean#L340-L372
[small]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M19006.lean#L17-L58
[share]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M19006.lean#L78-L84
[division]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M08527.lean#L317-L351
