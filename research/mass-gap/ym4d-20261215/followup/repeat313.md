# RA313. Sharp obstruction to repeated midpoint rejection at the same two pins

31 December 2026 UTC. Same-family working argument and [exact controls](repeat313.py). Use the Wilson normalization and geometry of [AH313 §1](holes313.md) and its [shared-pin assignment law (1)](sources313.md). No empirical premise or independent verification.

## 1. The sharp threshold

For any integer $j\ge1$ keep two independent period-$b$ Wilson rows with their thermal diagonal law $\nu$. Repeat only the conditional midpoint draws and coins. With $c$ their normalized angular kernel and $P_j$ the probability that **every** assignment fails, set
$$
 \phi(x)=(1-x^2)^j,\quad P_j=E_{\nu^2}\phi(c),\qquad
             F_j=\min_{0\le x\le1}\frac{2x+(1-x^2)^j}{(1+x)^2}.
$$
At fixed $j$, for any $\epsilon\in(0,F_j]$,
$$
 \boxed{\quad P_j\le F_j-\epsilon
  \ \Longrightarrow\quad
 1-\rho_1^b\ge g,\qquad Z_{qb}-1\le(2j-1)(1-g)^{q-1}
                       \quad(q\ge1\text{ integer}) .\quad}            \tag{1}
$$
One may use $h=\epsilon/(32j)$, $N=\lceil1/h\rceil$, $g=h^{2N+2}$. This rate is very small. Section 3 gives a better one away from the threshold. No larger threshold than $F_j$ works uniformly in the positive transfer class, even with strictly positive Markov roots of every integer order.

The exact intervals in the runner include
$$
 .4387<F_{16}<.4389,\qquad .3235<F_{64}<.3239 .
$$
The first crude sufficient thresholds in [the replication calculation](sources313.md) were $.32$ and $16/81$ respectively. As $j\to\infty$,
$$
                         F_j\sim\sqrt{2\log(j)/j}.                     \tag{2}
$$
Indeed set $u=\sqrt{\log(j)/(2j)}$. Testing at $u$ gives the upper since $\phi(u)\le j^{-1/2}=o(u)$. Below $(1-\delta)u$ for fixed $0<\delta<1$, $\phi(x)\ge j^{-(1-\delta)^2/2+o(1)}\gg u$. Above that point use monotonicity of $2x/(1+x)^2$ up to one. Send $\delta$ to zero. The threshold gain is a statement about a **fixed** trial count used for a uniform loss. The displayed lower rate does not stay positive at diverging $j$.

## 2. A cut with both sides large

Keep $C,a,z,\Delta$ from AH313 (2), so $a=1/Z_b$, $z=a\rho_1^b$, $\Delta=a-z$. First let
$$
 L=\max_{0<x\le1}\frac{1-\phi(x)}x ,
$$
and take $y$ maximizing the quotient. Define $\psi(x)=1-Lx$ up to $y$, then $\psi=\phi$ through one. This is a convex decreasing minorant, with Lipschitz constant at most $2j$. For $j=1$ take $y=1$. Otherwise the sign of $\phi''$ goes from negative to positive at $(2j-1)^{-1/2}$. The derivative of the quotient has numerator $-x\phi'(x)-1+\phi(x)$, initially zero, increasing to the inflection then decreasing to $-1$. Thus the joining line is tangent on the convex side. Replacing $\phi$ by $\psi$ in $F_j$ leaves the minimum unchanged. On the initial line the derivative of the fraction has numerator $-L-(2-L)x<0$ with denominator $(1+x)^3$.

Suppose $\Delta\le h^{2N+2}$ with $z>0$. Use the positive normalized sign part $f$ in AH313 (2). Among levels $d=h,h^2,\ldots,h^N$ there is one with $\nu\{hd<f\le d\}\le 1/N$ by disjointness. Take $S=\{f>d\}$, $T=S^c$, and put $p=\min(\nu S,\nu T)$. Each side has mass at least $z-2h$. Indeed $\sqrt z\le\nu f\le d+\sqrt{\nu S}$, and $T$ contains the other sign part of support mass at least $z$. Thus
$$
 a\le p+\Delta+2h,\qquad
 \int_{S\times T} c\,d\nu^2
 \le 1/N+a h+\sqrt{a\Delta}/d\le 3h .                                \tag{3}
$$
For the cross estimate remove the one layer in $T$ just chosen. On the rest use $1_S\le f/d$ and integrate $Cf\le a f+|(C-a)f|$ where $f\le hd$, with (2) of AH313. This step keeps arbitrary low-amplitude tails on both sides.

Count both cross orientations using $\phi(c)\ge1-jc$ and (3). On the **larger** square of side mass $1-p$, the average of $c$ is at most $a/(1-p)$ by testing the operator norm on its indicator. This exceeds $x=p/(1-p)$ by at most $(\Delta+2h)/(1-p)$ if it exceeds it at all. Jensen and the Lipschitz bound therefore give
$$
 \begin{aligned}
 P_j &\ge 2p(1-p)-6jh+(1-p)^2\psi(x)-2j(1-p)(\Delta+2h)\\
     &\ge F_j-12jh .
 \end{aligned}                                                       \tag{4}
$$
The smaller square was discarded. Since $12jh<\epsilon$ this contradicts the premise. Consequently $\Delta/a\ge g$, also immediate for $z=0$. Finally $1-P_j\le j E c^2=j\operatorname{Tr} C^2\le ja$ and $F_j\le1/2$ by $x=1$. Hence $Z_b\le 2j$, giving (1) by summing all the excited powers.

**Sharpness.** Take a minimizing $x$ in $F_j$, positive since the value at zero is one. Use exactly the two blocks of AH313 §3 with $\tau=x$. In that construction first send the number of atoms to infinity and the positive mixing weight to zero. The cross deficit tends to one, the small square contributes zero and the large square contributes $\phi(x)/(1+x)^2$. Thus $P_j\to F_j$ while the second eigenratio tends to one, with the stated roots. No such realization by Wilson fields is asserted.

## 3. A second rate and the cost at physical scale

For any certified $A\ge L$, put $\tau=1/A$ (here $L\ge1$). Then $(1-c/\tau)_+\le\phi(c)$. At $P_j\le 2A/(1+A)^2-\delta$ with $\delta>0$, use [AH313 (1)](holes313.md) at this $\tau,\delta$ instead of the rate in (1) above. For $j=16$ the runner certifies $L\le261/100$, giving a threshold above $.4$. For $j=64$ it certifies $L\le5.14$, giving a threshold above $.272$. Both estimates use the identical conditional experiment. A constant off-diagonal reset overlap $1/4$ on many equal atoms gives $P_{16}\to(15/16)^{16}$ strictly between $.32$ and $.4$. The improved rate applies there while the crude $1/\sqrt j$ test based on the single number $P_{16}$ does not.

Take even $b$ with $b/m\to B>0$ for inverse spacing $m$. Fix $j,\epsilon$ and $q$ **before** testing at spatial side $2qb$ and a common coupling for all sides at this cutoff. Require $(2j-1)(1-g)^{q-1}<10/\sqrt{79}-1$ for the sharp threshold route, or use AH313 (5) with its own thermal prefactor for the second rate. The angular and ordinary heat estimates then imply the full all-wait bound and the ordered-limit consequences of AH313 §4 on its stated inputs. The even massless Bose grid there has excess $>.126$ at $M=qb$, excluding either sufficient premise at the required aspect. The [CG313](contrast313.md) sign at the wrong aspect and the false redraw experiment in [the source tests](sources313.md) exclude two shortcuts.

### Reducing the spatial price with the two sign weights

Assume $P_{16}\le7/20$, so AH313 applies at $\tau=100/261$ and slack $\delta=1/20$. Write $d=1-\rho_1^b$. We can use
$$
 \boxed{\quad d\ge1/800,\qquad
 Z_{2560b}-1\le\left[\frac{261/100}{13/20}-1\right]e^{-2559/800}
               <1/8<10/\sqrt{79}-1 .\quad}                            \tag{5}
$$
Suppose $d<1/800$. In AH313 (3) one has $d\ge\delta\tau$, impossible. In the second case keep the factor $a^{-2}$ in the last line of AH313 §2. If $a\le1/4$ this gives $d\ge\delta^2\tau(1+\tau)>1/800$.

Thus $a>1/4$ and $799/3200< z\le 1/2$, using $z\le a$ and $z+a\le1$. Repeat AH313 (4) with weights $zf_\pm/\ell_\pm$, where $\ell_\pm=\nu f_\pm$. These have mass $z$, lie in $[0,1]$ by (2) of AH313 and are at most $\sqrt z f_\pm$. The joint residual bound there gives
$$
 H_\tau\ge 2z(1-z)-2\sqrt{za\Delta}/\tau
 =2z(1-z)-\frac{2\sqrt d}{\tau(1-d)}z^{3/2}.
$$
At $d=1/800$ this last expression is concave in $z$ and exceeds $7/20$ at both endpoints by direct squaring. It is still larger at smaller $d$. This contradicts $H_\tau\le P_{16}$ and proves the loss in (5). Use $a\ge\tau(1-H_\tau)$ to sum the remaining powers. The runner verifies the exponential comparison by a lower Taylor sum for the reciprocal.

Thus a sufficient aspect is $s/b=5120$. Keeping just $a\le100/199$ when $d<.01$ in the AH313 second case gave $s/b=20000$. Even the reduced aspect is a serious obstacle when many excitations survive.

**Decision.** The explicit threshold for fixed replication cannot be improved from positivity alone. The aspect cost of (1) near its sharp threshold is large. Prefer the second rate when its slack allows, or attack the ordinary purity directly. One particular open Wilson target is $P_{16}\le7/20$ at fixed positive $b/m$ and $s/b=5120$. Prove this on the interacting path or show a surviving family defeats it. Neither the bound, a nontrivial interacting total match nor the physical gap is established. No number-theory claim enters. Main and open PR searches for Wilson repeated midpoint affinity and Wilson rejection moments threshold returned no matches.
