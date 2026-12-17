# PX54. A further strict saving for actual Wilson prefixes

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, session gap-20261215-prefixcrit54. Same-family exploratory derivation on [6c99a4d5](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/6c99a4d5118861822a0bf7469c99fa92b0541c31), without independent verification or priority claim.

Under the assumptions of [PF54](prefix54.md), put $L=16-2\sqrt{26}$ and $\eta=10^{-4}$. At every Wilson prefix one has
$$
 \operatorname{Var}_{w_i} f\le C\beta^{13/2} e^{(L-\eta)\beta}
 \int|\nabla f|^2w_i\,dx .
 \tag{1}
$$
The local squared cost of [ND54](new54.md) is thus at most $C'\beta^{17/2} e^{(L-\eta)\beta}\|u\|^2$. Use the other bounds where smaller. This separates the actual Wilson upper rate from the sharp rate $L$ of the larger mixture class PF54 (2). The saving is conservative. The optimal Wilson rate and the cost of propagation remain open.

## Keep a further link free

In the six-slice stationary law from $-2$ to $3$ condition on everything except the link $x$ and its copies $y_\pm$ at $\pm1$ and $z$ at $2$. Both Perron factors are on fixed slices. Thus the prefix law is a mixture of normalized components $p(x)$ obtained by integrating $e^{\beta U}$ in $y_\pm,z$ against probability Haar, with
$$
 U=h\cdot x+\ell\cdot z+(b+z+x)\cdot y_++(g_-+x)\cdot y_-,
 \qquad |h|,|b|\le4,\quad |\ell|,|g_-|\le5 .
$$
Each bound counts the fixed spatial staples and any fixed temporal neighbor. Put $g_+=b+z$ and
$$
 F_z(x)=h\cdot x+\sum_{\sigma=\pm}|g_\sigma+x|,\quad
 \Phi(x,z)=\ell\cdot z+F_z(x),\quad R(x)=\max_z\Phi(x,z).
$$
This is the maximum of $U$ over the three free copies. The unnormalized density lies between $c\beta^{-9/2}e^{\beta R(x)}$ and $e^{\beta R(x)}$. Indeed the angular Hessian of $U$ is uniformly bounded, so a product of caps of radii $\beta^{-1/2}$ about any maximizer suffices. Also $\log p$ is $6\beta$-Lipschitz.

## Recover energy along the path

For any two components and any two starting points $s,s'$ choose maximizing copies $z,z'$ at their respective starts. With those copies frozen, use the common perpendicular point $x_*$ and paths of PF54 (4) for $F_z,F'_{z'}$. We claim that at every point $q$ of the first path
$$
 R(s)-R(q)\le L-\eta,                                             \tag{2}
$$
and likewise for the other path. Write $F=F_z$, $G_\sigma=|g_\sigma|$, $e_\sigma=\hat g_\sigma$, $H=|h|$. We have
$$
 R(s)-R(q)\le F(s)-F(q)\le\max(0,F(s)-F(x_*))\le L .
$$
If $F(s)-F(q)>L-\eta$, both $G_\sigma>3$ by PF54's strict slack. With $k_\sigma=G_\sigma/\sqrt{1+G_\sigma^2}$ define
$$
 D_s=H-h\cdot s+\sum_\sigma k_\sigma(1-e_\sigma\cdot s)\ge D_0
$$
using $D_0$ of PF54. Put $c(G)=1+G-\sqrt{1+G^2}$. For $G>3$ the lower bound on $d_G$ in PF54 (3) improves to $\tfrac34 k(1-t)$ since $G/(1+G)\ge3/4$. The upper bound there uses $c(G)$ and quadratic coefficient $6k/25$. Thus
$$
 F(s)-F(x_*)\le H+\sum_\sigma c(G_\sigma)-\tfrac34D_s+\tfrac{12}{25}D_0
 \le H+\sum_\sigma c(G_\sigma)-0.27D_s .
$$
Since $c'(G)\ge1-5/\sqrt{26}>1/52$, we get $4-H<\eta$, $D_s<0.0004$, $G_\sigma>4.994$. Consequently
$$
 |e_\sigma-s|<0.03,\quad |h-4s|<0.057,\quad |g_\sigma-5s|<0.156,
 \qquad |z-e_+|<0.10 .
$$
Indeed $k_\sigma>0.94$, $|h-4s|^2=(4-H)^2+8(H-h\cdot s)$ and $G_+|z-e_+|^2=|b|^2-(G_+-1)^2$.

It follows that $F(x)$ differs from $4s\cdot x+2\sqrt{26+10s\cdot x}$ by less than $0.37$. The latter has loss $L$ from $s$ to the equator and slope at least four in $s\cdot x$. Thus $|s\cdot q|\le(0.74+\eta)/4<0.19$.

Write $P_z$ for orthogonal projection onto $z^\perp$, $g=g_+$, $r_x=|g+x|$ and $w=\ell+(g+q)/r_q$. Stationarity at the maximizing $z$ gives $P_z(\ell+(g+s)/r_s)=0$. Since $|z-s|<0.13$, we have $|P_z q|>0.94$, $|P_z s|<0.13$ and $|P_z g|\le0.5$. Thus
$$
 |P_z w|\ge\frac{0.94}{6}-\frac{0.13}{3.9}-\frac{0.5\cdot2}{3.9^2}>0.05 ,
$$
using $3.9<r_x\le6$ and $|r_s-r_q|\le2$. The convex function $\Phi(q,\cdot)$ on ambient space lies above its tangent at $z$. Maximizing that tangent on the sphere gives
$$
 R(q)-\Phi(q,z)\ge |w|-w\cdot z\ge |P_z w|^2/12>\eta
$$
because $|w|\le6$. This proves (2).

## Pair the starting balls

Use the net and Haar ball means of PF54 with $\epsilon=1/(16\beta)$. For each pair of centers $s,s'$ the common final mean may now depend on both. Along the first path and within $4\epsilon$ of it, (2) gives $p\ge c\beta^{-9/2}e^{-(L-\eta)\beta}p(s)$. Hence PF54's chain of overlapping balls gives
$$
 |m_s-m_*|^2\le C\epsilon^{-2}\beta^{9/2}e^{(L-\eta)\beta}
 p(s)^{-1}\int|\nabla f|^2p\,dx .
$$
Bound $|m_s-m_{s'}|^2$ through the common mean before summing against the product of the starting ball masses. The mass at $s$ is comparable to $\epsilon^3p(s)$, there are $O(\epsilon^{-3})$ centers, and the masses at $s'$ sum to $O(1)$. The reverse estimate is identical. Local fluctuations on either ball cost $C\epsilon^2$ by density comparability and local Haar Poincaré. Averaging the resulting two-component inequality over two independent component draws proves (1).

[Finite diagnostic with PF54](prefix54.py) · [output](PREFIX54.txt). The rounded inequalities and their adverse perturbations do not check the path argument.
