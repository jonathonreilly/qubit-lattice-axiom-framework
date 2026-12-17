# EX56. Averaging the large singular directions of Wilson bridges

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, external56. Same-family working proof, no independent or formal check, framework axiom or empirical input. [Prior and searches](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round56.md) · [OF55](outside55.md) · [PB55](pinned55.md) · [RC55](rare55.md).

## 1. A two-scale test without a supremum over pins

Use the isotropic four-dimensional pure Wilson SU(2) transfer with gauge averaging, probability Haar, half trace, $0<\beta<\infty$. Take PB55's $M=2mj\ge1024,n=2M,N=3n^3$, with $m\ge8$ a power of two. Write $K=T_n^M$. Independently draw $x,y$ from the **ordinary thermal** row density $K(x,x)/\operatorname{Tr}K$. Join them by a product of shortest link geodesics $z(s)$ in unit quaternions. Draw $s,t$ independently uniform on $[0,1]$. Use the true path $\mu$ of $2m$ arcs $T^j$ pinned at $z(s),z(t)$. In particular these intermediate pins need not be thermally typical.

On each four-part interval condition on its endpoints. Let $Y$ be both quarter rows and $X$ the midpoint. Use $P=E[\cdot\mid X]$, $Q=E[\cdot\mid Y]$, $U=PQP$ on centered middle functions. For $0<u<1$ write
$$
 d_u=\sup_{\mathrm{osc} f\le1}\|\mathbf1_{(u^2,1]}(U)(f-Ef)\|^2,              \tag{1}
$$
over real middle readings, with essential range length as oscillation. This lies in $[0,1/4]$. Measurability follows by countably many dense continuous $[0,1]$ tests and bounded continuous approximation of the spectral cutoff.

Choose $0<r<1/\sqrt2$, $r\le R<1$. At fixed $\mu$ let $F$ be the sum of $E_\mu d_r$ on all length-four intervals centered at even interior rows. Let $G$ sum $E_\mu d_R$ on all intervals of lengths $4,8,\ldots,2m$ (successive powers of two), with starts at multiples of **half** their length, including the entire path. Put
$$
 \begin{gathered}
 \kappa=1-\sqrt2r,\quad D=[2(1+2/(1-R^2))]^{\log_2(2m)},\quad
 t_0=(m+\log D)/\kappa,\qquad k=(1/\kappa+D e^{-2\kappa t_0})^{-1},\\
 B=D G+4(2t_0+D)F/\kappa .
 \end{gathered}
$$
For $h>0$ with $b_h=1-\operatorname{sech}h<k$,
$$
 \boxed{\quad
 \log\operatorname{Tr}(T_n/\|T_n\|)^M
 \le { (\pi\beta N)^2\over2}
 \sqrt{\frac{e^{-2h(2m-2)}+4k E B}{k-b_h}}.\quad}                       \tag{2}
$$
The last expectation uses $x,y,s,t$. For constant $r$, $\log(2+\beta N)=o(m)$, $\log(1/(1-R))=o(m/\log m)$ and $E(F+G)\le e^{-4\lambda m+o(m)}$, $\lambda>0$, the log heat is at most $e^{-2m\min(h,\lambda)+o(m)}$ for each fixed $0<h<\operatorname{arcosh}(1/(\sqrt2r))$. Under [PB55 §5](pinned55.md)'s enlargement, volume comparison, matching, continuity and totality premises with $aj\le D_0$, this gives rate at least $\min(h,\lambda)/D_0$ on the full vacuum complement, also after arbitrary waits. Neither averaged input nor physical matching at weak coupling has been proved.

## 2. Why two estimates enter

At fixed pins let $h_i$ subtract the conditional mean over free row $i$ given the rest, $H=\sum h_i$, $A=\langle f,H f\rangle$, $w=\mathrm{osc} f$. First,
$$
                 \operatorname{Var}f\le D(A+Gw^2).                         \tag{3}
$$
Indeed, inside a dyadic interval subtract its mean. Since $\|(I-Q)Pf\|^2\ge(1-R^2)(\|Pf\|^2-d_R w^2)$, the variance is at most
$$
 (1+2/(1-R^2))\big(\|(I-P)f\|^2+\|(I-Q)f\|^2\big)+d_R w^2 .
$$
Here $P,Q$ act on all interior readings. The middle splits the path into two independent subintervals, the quarters into three. The half-length spacing in $G$ covers both splits, including the central half. Conditional variance on each product is bounded by the sum of single-component conditional variances by orthogonal martingale differences. Recurse holding the other variables fixed, then average. Leaves of length two cost just $\|h_i f\|^2$. At most two children cover any specified interior site or subinterval, one per split. The depth is at most $\log_2(2m)$, giving (3), including repeated charges.

A sharper estimate applies to energy dissipation:
$$
                 \|H f\|^2\ge\kappa A-4F w^2 .                            \tag{4}
$$
In the length-four conditional calculation of [OF55 §2](outside55.md) set $s_i=h_i f$, $D_i=I-P$, $V_i=h_{i-1}h_{i+1}$, $Y_i=D_i+V_i$. Project $s_i$ onto the closure of $(I-Q)$ applied to the centered middle spectral subspace $U\le r^2$, writing $s_i=l+z$ with $l$ that projection. Then $\|D_i l\|\le r\|l\|$ by OF55's argument on this subspace. Explicitly for $l'=(I-Q)p$ there, $\|l'\|^2\ge(1-r^2)\|p\|^2$ and $\langle p,Pl'\rangle=\|l'\|^2$.

For every such $p$, $\langle z,p\rangle=\langle z,(I-Q)p\rangle=0$ since $z\in\ker Q$. Also $Pl$ lies in the low subspace by $P(I-Q)p=(I-U)p$. Thus $Pz$ equals the high projection of $Ps_i$, of norm at most $2\sqrt{d_r}w$ by applying (1) to $Pf,PQf$. The high projection of $Pf$ costs $\sqrt{d_r}w$. Consequently
$$
 \langle z,D_i f\rangle\ge\|z\|^2-2d_r w^2,\qquad
 \langle s_i,Y_i f\rangle\ge-r\|s_i\|\|Y_i f\|-\|V_i f\|^2/4-2d_r w^2 .
$$
Double and sum over even centers as in [PB55 (4)](pinned55.md). With its parity notation this gives $A+2B_e+3B_o/2-2r\sqrt{2A_e(A_o+B_o)}-4Fw^2$ as a lower bound, proving (4).

An additive error in (4) by itself cannot exclude arbitrarily small eigenvalues. For $f_u=e^{-uH}f$ the oscillation does not increase by the Poisson expansion in conditional refreshes. Its energy satisfies $A_u'=-2\|Hf_u\|^2$, hence $A_u\le e^{-2\kappa u}A+4Fw^2/\kappa$. Integrate $-(\operatorname{Var} f_u)'=2A_u$ until $t_0$ and use (3) on the residual. This proves
$$
                      \operatorname{Var}f\le A/k+B w^2.                  \tag{5}
$$

## 3. Sharp exponential weights for bounded readings

For centered $f(X_1)$ use PB55 §3's predictors $f_i=E[f\mid X_i]$, $v_i=\|f_i\|^2$, $d_i=v_i-v_{i+1}$, $v_{l+1}=0$, $l=2m-1$. Use $q=e^h$, $w_0=0$, $w_i=q^{i-1}$ for $i\ge1$. The test $\sum_{i=1}^l(w_i-w_{i-1})f_i$ has variance $\sum_i d_iw_i^2$ by the Markov property and oscillation at most $w_l\mathrm{osc} f$. Its energy is at most
$$
 d_1+\sum_{i=2}^l(w_i-w_{i-1})^2[p^2 d_{i-1}+(1-p)^2d_i],\qquad p=1/(1+q^2).
$$
Predict by $f_2$ at the first row and $pf_{i-1}+(1-p)f_{i+1}$ elsewhere with $f_{l+1}=0$. The two errors are orthogonal. The sum after $d_1$ costs at most $(q-1)^2/(1+q^2)=b_h$ times the variance by collection. Thus (5) implies
$$
 (k-b_h)v_l\le e^{-2h(l-1)}v_1+k B(\mathrm{osc} f)^2.
$$

The endpoint scores of [PB55 §4](pinned55.md) have magnitude at most $\pi\beta N$ after removing endpoint half weights. Their covariance is that of their first and last free-row predictions by independence of the arc interiors. It equals the mixed derivative of $\log K(z(s),z(t))$. Cauchy and the preceding inequality bound the integral of its absolute value in expectation by twice the right side of (2). Half the signed integral is $\log(\sqrt{K(x,x)K(y,y)}/K(x,y))$. Rayleigh with $\sqrt{K(x,x)}$ gives $\|K\|/\operatorname{Tr}K\ge E[K(x,y)/\sqrt{K(x,x)K(y,y)}]$. Jensen gives (2).

## 4. Ordinary probability and directional exceptions

If a bridge event of probability $\delta<1$ is removed, let $c_*$ be the angle after conditioning on survival. For integer $a\ge1$,
$$
              d_u\le u^{-2a}\{c_*^{2a}/4+(4a+3)\delta\}.                \tag{6}
$$
Indeed the joint $(X,Y)$ laws differ in total variation by at most $\delta$. In the stationary alternating chain of $2a$ conditional draws the initial marginal changes by at most $\delta$ and each transition by at most $2\delta$ averaged under the original marginal, by triangle inequality on the joint law. Telescope original prefixes and modified suffixes, extending null conditionals arbitrarily. For $0\le f\le1$ the endpoint covariance changes by at most $(4a+3)\delta$ including the product of means. It dominates $u^{2a}$ times the squared high projection originally and is at most $c_*^{2a}/4$ after deletion. Only the ordinary probability is needed, even for a whole shared exterior event. For example [SC55 §2](star55.md)'s bad clusters cost at most twice its $\delta$ on each actual bridge. For fixed $c_*<u$ take $a$ proportional to $m$ and pay the explicit amplification in (6). This does not bound $c_*$ itself.

## 5. Discrimination and sources

* Merely averaging the fine angle on an unaltered thermal circle can miss **two abundant phases**. Outside Wilson take the symmetric positive definite stride matrix
$$
       \begin{pmatrix}1&z&z^4\\ z&p&z\\ z^4&z&1\end{pmatrix},
       \qquad p=1/10,\qquad z=\exp(-m^2)
$$
for large $m$. The top two eigenvalues are $1+O(z^2)$ by the symmetric two-dimensional block and the odd eigenvector. Hence the normalized period-$2m$ trace tends to two. Pins four apart are both zero or both two except with probability $O(z^2+p^{2m-O(1)})$ by the same decomposition and the four-step entries. On the zero bridge the middle masses at one and two are asymptotic to $z^2(1+p)^2,z^4$. Given middle one each neighbor tends to one with probability $p/(1+p)$ and to zero otherwise. Given middle two both tend to one. The midpoint posterior at one given mixed zero/one neighbors tends to $p/(1+p)$, given two ones to one. The diagonal refresh at two tends to zero. Since the zero diagonal tends to one, the centered trace and centered state-one indicator give
$$
              c(0,0)^2=c(2,2)^2\longrightarrow
                       2p^2/(1+p)^3+p^2/(1+p)^2<1/4.
$$
Thus the ordinary thermal excess over $1/4$ is exponentially small. The independent-endpoint interpolation remains essential to the proof.

* In contrast [RC55 §1](rare55.md)'s arbitrarily fast rare cycle passes (2)'s method without any deletion. At $L=j=m$ use entry densities against equilibrium and interpolate both endpoint factors separately by geometric means as in RC55 (1). The derivative bound $\pi\beta N$ is replaced by a log ratio bound $O(m^3)$ by the reset floor and minimum equilibrium mass. A rare thermal endpoint costs at most $e^{-m^3}+4m e^{-2m^2}$. Otherwise the hidden boundary factors are uniformly $1+O(m e^{-m})$ by the explicit transition. Thus interior rows are rare with probability $O(e^{-m^3})$ by comparison with a stationary path. Given common pins the three selected hidden rows differ from independent equilibrium draws in total variation by $O(m e^{-m})$ at every tested scale. Indeed outer factors have the same uniform bounds after further propagation and each internal transition differs from equilibrium by at most $e^{-m}$. For $[0,1]$ readings, $\operatorname{Cov}(f,Qf)$ is at most three times this total variation, bounding $u^2d_u$. On the visible bit the two external fields are arbitrary, but the squared angle is at most $2x/(1+x^2)\cdot x<1/4$, $x=e^{-1}$, by RC55 §4's slope argument. Thus at $r=1/2,R=3/4$ the high subspace of the product is purely hidden by tensorization. Both costs are at most $e^{-m+o(m)}$ despite RC55’s worst pins.

* For a Gaussian oscillator of frequency tending to zero at unit stride the centered standardized middle lies in the high subspace at any fixed $r<1/\sqrt2$ by [PB55 §6](pinned55.md). The positive-half indicator alone gives $d_r\ge1/(2\pi)$ on every fine bridge. An independent visible gapped factor leaves this lower bound intact.

Searches included weak Poincaré, stopped localization and block Bochner. Brice Huang, Sidhanth Mohanty, Amit Rajaraman and David X. Wu, [Lemma 4.11 and §§6.1–6.2](https://amitrajaraman.github.io/publications/wpi.pdf#page=20), conserve variance through a measure decomposition and pay exceptional mass by oscillation. Jonathan Leake and Anqi Li, [Fact 10, Lemma 11 and proof of Theorem 3, pp. 15–16, 27](https://arxiv.org/pdf/2611.05228#page=15), use exact projection inequalities and operator norm bounds on links. An additive error spoils the range argument in Fact 10. The estimates here are derived directly.

[Diagnostic](external56.py) · [output](EXTERNAL56.txt). Finite tests only. Seek both averaged inputs on the same physical sequence.
