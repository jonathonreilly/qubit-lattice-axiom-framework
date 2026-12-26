# TL199. A polynomial lower tail for conditional KL on the massless Wilson control

26 December 2026 UTC. Working addendum to [AL199](alternative199.md), including its full chart, free-box, pressure and magnetic-signal hypotheses for §2 below. Use the same normalized four-dimensional ordinary SU(2) Wilson circle $H=2j=2(r+t)$ with probability Haar, both half weights, temporal integration and its own Perron value. Put $K=P_{Y\mid X,U}$ and $D_\alpha=D_\alpha(K\Vert\gamma_X)$ for any comparison kernel. For $\eta>0$ the convention is $D_{1+\eta}=\eta^{-1}\log E_K e^{\eta R}$ where $R=\log(dK/d\gamma_X)$. Take infinite cost absent absolute continuity. Write $D_1=D_{\rm KL}$.

## 1. The order may depend on the lattice

Choose **any integer** $d\ge2$. In AL199 (1) one can use the event $G=G(X,U)$ of mass $p>0$ on which $D_{d/(d-1)}\le b$, with the replacements
$$
 z=w^{1-\theta}(2d-1)^{-\theta},\qquad
 \theta b/2\ \longmapsto\ \theta b/d .                               \tag{1}
$$
The bias estimate AL199 (2) is unchanged. This is an exact finite inequality.

For the hypercube comparison see [Aline Bonami, Theorem 3 on p. 376](https://www.numdam.org/article/AIF_1970__20_2_335_0.pdf#page=43), the two-point multiplier condition $(q-1)\rho^2\le p_{\rm in}-1$. Here is a proof of the case used. The uniform Walsh multiplier $\rho^{|S|}$ with $\rho=(2d-1)^{-1/2}$ contracts $L^2$ to $L^{2d}$. In the induction of AL199 split the last coordinate off as $u+x_n v$, with outputs on the other coordinates $U,W$. The conditional moment of $U+\rho x_n W$ is at most $(U^2+W^2)^d$ term by term, since
$$
 \binom{2d}{2k}\rho^{2k}\le\binom{d}{k}.
$$
The ratio of the left to right coefficient starts at one, and successive ratios are multiplied by $(2d-2k+1)/[(2k-1)(2d-1)]\le1$ at step $k$. Take the $L^d$ triangle inequality on the squares and apply induction.

For the posterior density $f$ of AL199 §1, duality and interpolation now give
$$
 \sum_S (2d-1)^{-|S|}|\widehat f(S)|^2
 \le\|f\|_{2d/(2d-1)}^2\le\|f\|_1\|f\|_{d/(d-1)}.
$$
With $\alpha=d/(d-1)$ use the same reference densities $h,g$ against the dominating measure in AL199. Given $X=x$, Jensen yields
$\int\|h f\|_\alpha^\alpha g^{1-\alpha}\le p_x^\alpha e^{(\alpha-1)b}$
with respect to this measure, with zero integrand on the null part as there. Hölder against $g$ thus bounds $\int h\|f\|_\alpha$ by $p_x e^{b/d}$. Since $\|f\|_1\le1$, the reflected generating function at $1/(2d-1)$ costs at most $p e^{b/d}$. The remaining spectral interpolation and logarithmic Jensen steps are identical.

On the physical sequence of AL199 §2 the same open band (3) follows if
$$
                   1+b+d\log(1/p)\le L^{\delta+o(1)},\quad \delta<3,
$$
with the stated selected bias and matching conditions. Indeed take $ndw=L^{\delta+o(1)}$ exceeding the left side by a diverging subpower. Then $z\to0$ and $w/z=((2d-1)w)^\theta\to e^{-\gamma v}$ even for large $d$. For a fixed $p$ strictly between zero and one, increasing $d$ also increases the price of the selection.

## 2. Two probability bounds on the actual power trajectory

Use exactly AL199 §3 with $V=(s/t)^3\to\infty$, $s\ge H$ even, $r/t$ bounded below by a positive constant, $t^{2+\epsilon}\le\beta$ and $\beta^{1/5}=o(t)$. There exist constants $c,\kappa,C>0$ on this sequence such that eventually, simultaneously for all integers $d\ge2$ and $b\ge0$,
$$
 \sup_{\gamma_X} P\{D_{d/(d-1)}\le c V\}\le e^{-c V/d},              \tag{2}
$$
$$
 \sup_{\gamma_X} P\{D_1\le b\}\le C\left[(b/V)^\kappa+
                                              e^{-\kappa V}\right]. \tag{3}
$$
For instance, for $0<\xi<1$ the probability of a KL cost at most $V^{1-\xi}$ is $O(V^{-\kappa\xi})$. For any **fixed** order greater than one, (2) and monotonicity in order give an exponential bound. Monotonicity follows from convexity of the log moment at zero.

**Uniformity in (2).** Otherwise choose a subsequence, $c_i\downarrow0$, integers $d_i$ and selections with $b_i=c_i V$ and $\log(1/p_i)< c_i V/d_i$. Repeat the change of resolution of AL199 §3, taking $q\to\infty$ bounded by $\min(\sqrt{\log\beta},\sqrt{t/\beta^{1/5}})$ and $q=o(\log(1/c_i))$. Its selected bias proof needs only $\log(1/p_i)=o(V)$, $q$ within those caps and $q\to\infty$. Use $w=\sqrt{c_i}/d_i$ with $n\sim V$ and $\theta\sim v/(2q)$ at a sufficiently large fixed $v$. Now
$$
 w/z\le (2\sqrt{c_i})^\theta\to0,\quad
 z\le 2(\sqrt{c_i})^{1-\theta}/d_i\to0,\quad
 [\log(1/p_i)+\theta b_i/d_i]/n=O(\sqrt{c_i}\,w).
$$
Thus even after division by $\operatorname{arctanh} z\ge z$ the right side of the modified AL199 (1) tends to zero, since $-\log(1-z^2)=O(z^2)$. This contradicts the same strictly positive magnetic return. No bound on the growth of $d_i$ was used.

**From (2) to (3).** Use [MA198 (9)](mask198.md) for the actual reference $P_{Y\mid X}$. Except on probability $e^{-c_0 V}$, its order-two cost $a$ is at most $C_0 V$. Put $B=\max(b,e^{-V})$, and first suppose $\lambda=\log(V/B)$ exceeds a sufficiently large fixed constant. Then $\lambda\le2V$ eventually. Mix the proposed reference with $P_{Y\mid X}$ at weight $\omega=\min(1/2,B/2)$ on the latter. On the good rows with original $D_1\le b$, write $\widetilde D$ for costs and $R$ for log likelihood using this mixture. For $A=C_0+3$,
$$
 \widetilde D_1\le b-\log(1-\omega)\le 2B,\qquad
 \widetilde D_2\le a+\log(1/\omega)\le A V .
$$
Furthermore $E_K R_-\le\mathrm{TV}(K,\widetilde\gamma_X)\le\sqrt{B}$, since $-x\log x\le1-x$ on $[0,1]$ and by Pinsker. Thus $E_K R_+\le 2B+\sqrt B\le3V e^{-\lambda/2}$.

Choose $d=1+\lceil 8 A V/\lambda\rceil$, $\eta=1/(d-1)$. Split the exponential moment at $R=2AV$. The part below that threshold contributes at most $1+\eta e^{\lambda/4} E_K R_+$, by $2\eta AV\le\lambda/4$. Above it use $E_K e^R=e^{\widetilde D_2}$ and $\eta\le1/4$, costing at most $e^{-AV/2}$. Consequently
$$
 \widetilde D_{1+\eta}
 \le 3V e^{-\lambda/4}+\eta^{-1} e^{-AV/2}\le c V
$$
for sufficiently large fixed lower cutoff on $\lambda$ and then sufficiently large $V$, uniformly in $b$. Apply (2) to the **mixed** reference. As $d\le(8A+4)V/\lambda$, the probability in (3) is at most
$e^{-c_0 V}+\exp[-c\lambda/(8A+4)]$.
Reduce $\kappa$ if necessary and absorb the regime of bounded-above $\lambda$ into $C$. This proves (3) even at $b=0$.

Integrating (3) against $e^{-b}\,db$ gives $\sup_\gamma E e^{-D_1}=O(V^{-\kappa})$. This logarithmic lower bound on the negative log moment is weaker than the order-$V$ conclusion of AL199 for order two. An exponential lower-tail estimate at KL and any interacting edge remain open. [Finite diagnostics](tail199.py) test the changing degree, the vanishing noise parameter and the truncation against a rare disclosure channel. No independent or formal verification.

Provenance: OpenAI/gpt-6.3-astra/max gap-20261215-199-critic
