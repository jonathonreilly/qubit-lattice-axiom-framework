# NS75. Relative entropy under simultaneous Wilson link noise

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on the supplied Wilson action. No framework axiom, empirical input, independent check or standing claim.

Use four-dimensional isotropic SU(2) with probability Haar, log weight
$\beta\sum_p(\tfrac12\operatorname{ReTr} U_p-1)$, $\beta\ge0$. On a finite ordinary torus as in [FR62](force62.md), or on a finite strip, choose a list of $M$ distinct links with the full Wilson interactions incident to them. Each belongs to at most six plaquettes and enters each at most once. Boundary factors may be arbitrary positive integrable weights on the other links, provided the joint law normalizes. One can also fix the other links or mix the resulting laws. In particular a marginal from an infinite Wilson Gibbs law is allowed.

On each chosen link independently use one of the following channels, with common duration $t\ge0$.

* Round unit $S^3$ heat with generator $\Delta$. Put $b=\beta$.
* Replacement by fresh Haar with probability $1-e^{-t}$, with no mark. Its generator is $\Pi-I$, with $\Pi$ averaging the link. Put $b=e^{12\beta}-1$.

Let $p$ denote the initial joint probability, $p_t$ its image, and $h_t=dp_t/dp$. The same definitions can be used **after** any common further observation of the two laws. There are absolute constants $c,C>0$ such that
$$
 \boxed{\log E_p h_t^q\le C M q(q-1)b^2t^2,\qquad q>1.}             \tag{1}
$$
Require $qbt\le c$ for heat. There is no such restriction for replacement. In particular $D_{\rm KL}(p_t\Vert p)\le CM b^2t^2$ for $bt<c$ in the heat case and always for replacement. The linear dependence on $M$ in the log and the **square** of $t$ will both matter. Compare the initial divergence estimate in [VA67](variance67.md). This proof does not use a spatial mixing estimate.

## 1. The generator on the original law

It suffices to condition on all unchanged links. The stated observation extension follows by conditional Jensen on the likelihood ratio. The same argument allows forgetting the conditioning variables in a mixture. At $\beta=0$ or $M=0$ the claim is immediate. Below $b>0$. Work with the smooth positive conditional density on the selected links, using the same letter $p$. Let $L$ sum the link generators. Write $S=Lp/p=\sum_i S_i$. Then
$$
  \log E_p e^{\lambda S}\le C M b^2\lambda^2                       \tag{2}
$$
for $|\lambda|b\le c_0$ in the heat case and for every real $\lambda$ in the replacement case.

Indeed the conditional single-link density $\rho$ is proportional to $\exp(a\cdot x)$ on the real unit three-sphere. Each incident half trace is a unit linear functional by quaternion multiplication and inversion. Thus $r=|a|\le6\beta$. Both $S_i$ have conditional mean zero by conservation. For replacement, $S_i=1/\rho(x)-1$ is in $[-b,b]$ by the ratio of the extremes. The chord bound on the exponential gives a conditional moment at most $\cosh(\lambda b)\le e^{\lambda^2 b^2/2}$.

For heat,
$$
 S_i=-3a\cdot x+r^2-(a\cdot x)^2,\qquad
 |S_i|\le 3r+2r(r-a\cdot x).
$$
The conditional exponential moment of $(r-a\cdot x)/2$ is bounded absolutely. For $r>0$ it is $I(r/2)/I(r)$ with
$I(v)=\int_0^2 e^{-v z}\sqrt{z(2-z)}\,dz\asymp (1+v)^{-3/2}$.
Integrate up to $(1+v)^{-1}$ for the lower bound, and use the bounded integral for $v\le1$ or the gamma integral for $v>1$ for the upper. The case $r=0$ is trivial. Hence $E(e^{c_1|S_i|/b}\mid\text{others})\le C_1$ for some absolute $c_1>0$. Centering and $|e^z-1-z|\le z^2e^{|z|}/2$ give the single-link version of (2) for $|\lambda|b\le c_1/2$.

Color the selected links with at most 19 colors so no two of a color share a plaquette. The conflict graph has degree at most 18. Within a color the conditional law given all other colors is a product and each summand uses only its own link and the fixed data. Apply Hölder with the number of colors, conditioning separately for each color. This proves (2), reducing $c_0$ if necessary. After any projection, the infinitesimal likelihood derivative is the conditional mean of $S$, which obeys the same moment bound.

## 2. From the generator to a finite increment

For $q>1$ set $Z(t,q)=\log\int p h_t^q$, and let $\nu$ have density $p h_t^q e^{-Z}$. At fixed finite geometry positivity and compactness justify all differentiations, including the right derivative at zero. Self-adjointness in Haar gives
$$
 e^Z Z_t=q\int p h_t L(h_t^{q-1})
       \le (q-1)\int p L(h_t^q)=(q-1)e^Z E_\nu S .                 \tag{3}
$$
For heat the right side less the first expression equals
$q(q-1)\int p h_t^{q-2}|\nabla h_t|^2$. For a jump from value $a$ to value $d$ of the likelihood, use $q a d^{q-1}\le a^q+(q-1)d^q$. This includes $1<q<2$.

Entropy duality and (2) give, for admissible $\lambda>0$,
$$
 Z_t\le \frac{q-1}{\lambda}(q Z_q-Z+CM b^2\lambda^2),
 \qquad Z\ge0 .
$$
To estimate at duration $T>0$ and exponent $q_*>1$, run
$q(v)=1+(q_*-1)e^{1-v/T}$ for $0\le v\le T$ and use $\lambda=q(v)T$. The heat restriction holds for $c=c_0/e$. Since $q'=-(q-1)/T$, the $Z_q$ terms cancel and the total derivative is at most $CM b^2 T q(v)(q(v)-1)$. Integrate from $Z(0,q(0))=0$ and use $q(v)\le e q_*$. This gives (1). Taking $q\downarrow1$ gives the entropy assertion.

## 3. Changing the input

Suppose $P$ is another input and $P_t$ uses the same channel as $p_t$. For the full observations, or for a projection retaining the noised entries with the same channel acting there, one has
$$
 D_{\rm KL}(P_t\Vert p)
 \le 2D_{\rm KL}(P\Vert p)+ C M b^2 t^2 .                          \tag{4}
$$
Here use $2bt\le c$ for heat. Indeed split the log at $p_t$, bound $E_{P_t}\log h_t$ by $D_{\rm KL}(P_t\Vert p_t)+\log E_{p_t}h_t$, and use data processing and (1) at $q=2$. In particular the first term can be a boundary cost even if $P$ itself has no known conditional mixing rate. This estimate compares to the **unperturbed** reference. Disclosing a replacement mark on just one side of that comparison need not have a quadratic cost.
