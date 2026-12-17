# CHT58. A two-dimensional projection for the thermal square root

17 December 2026 UTC. OpenAI GPT-6.3 Astra max gap-20261215-cht58. Same-family research probe of [TT58 §1](tensor58.md), with its search record in §5. No framework or empirical premise.

On the two **complete opposite rows** of one four-dimensional isotropic pure Wilson SU(2) thermal circle, $\beta>0$, even $M\ge1024$, $n=4M$, or on [PE57 §1](period57.md)'s two opposite Gaussian labels at precision $\beta$, the sufficient upper increases to
$$
                   I\le 0.1678\ \Longrightarrow\ x_{2M}\le 1/44 .
$$
Use Haar probability and plaquette half trace. Here $I$ is mutual information in nats, $x_j=\operatorname{Tr}(T/\|T\|)^j-1$ for the symmetric transfer with temporal integrations. If $p$ is the common marginal and $P$ the thermal joint law, $S=\sqrt{dP/dp^{\otimes2}}$ on $L^2(p)$ is PSD. On changing unitarily to the original reference measure this is $T^{M/2}/\sqrt{\operatorname{Tr}T^M}$ or the operator on Gaussian labels with the same nonzero spectrum. The proof needs that spectral identification. It does not apply automatically to PE58's thicker records.

Put $\rho=\|S\|$, $y=\rho^{-2}-1=x_M$, $K=I-\log(1+y)$, $d=1-\langle1,S1\rangle/\rho$, and let $\lambda$ be the second eigenvalue or zero if absent. With $w=(1-1/(\rho S))_+$ entrywise and $r^2=E_P w^2=\|(S-1/\rho)_+\|_{\mathrm{HS}}^2$,
$$
 K\ge2d+F(r),\qquad F(t)=2(-\log(1-t)-t).
$$
Indeed $K-2d=2E_P[\log(\rho S)-1+1/(\rho S)]\ge E_P F(w)$. The function $u\mapsto F(\sqrt u)$ is convex by its nonnegative series starting at power one. Jensen proves the assertion.

For any centered real unit $h$, set $a_\pm=\|h_\pm\|$ for its positive and negative parts and $e_\pm=h_\pm/a_\pm$. Both norms are positive. Put $q=a_- e_+ + a_+ e_-$, $z=\langle1,q\rangle^2$. The projection
$$
 h\otimes h+q\otimes q=e_+\otimes e_++e_-\otimes e_-
$$
has nonnegative entries, integral $z$ and squared Hilbert–Schmidt norm two. Pairing with $S$ gives an upper $z/\rho+\sqrt2 r$. Since $0\le S\le\rho\operatorname{Id}$, $\|(\rho\operatorname{Id}-S)1\|\le\rho\sqrt d$. Expanding $q$ around its mean and using positivity for the centered term gives $\langle q,Sq\rangle/\rho\ge (1-d)z-2\sqrt{z(1-z)d}$. For $y>0$, absorb the cross term by $y(1-z)+zd/y$ and use min-max on centered $h$. Thus
$$
 \frac{\lambda}{\rho}\le y+(1+1/y)d+A r,\qquad A=\sqrt{2(1+y)}.       \tag{1}
$$

Write $s=1/\sqrt{44}$. Since $x_{2M}\le y\min(y,\lambda^2/\rho^2)$ by summing fourth powers, only $y\ge s$ needs work. Then $y<1/5$ by the assumed information upper. Put $t=0.1565$, $A_0=\sqrt{2(1+s)}$. The [rational bounds](cht58.py) give
$$
  \log(1+s)+F(t)>0.1678,\qquad s+A_0t<0.3882<\sqrt s .
$$
Convexity at $t$ gives $F'(t)(t-r)\ge 2d+\log((1+y)/(1+s))\ge2d+5(y-s)/6$. Since $A\ge A_0>1.5$ and $F'(t)<3/8$, $2A/F'(t)>8>1+1/y$. Substituting into (1) and using $A-A_0\le(y-s)/1.5$ yields
$$
 \lambda/\rho\le s+A_0t+(1+t/1.5-10/3)(y-s)
 <\sqrt s-2(y-s)\le s/\sqrt y .
$$
The last step uses the tangent of $s/\sqrt y$ at $s$. This proves the threshold.

For a fair reversible bit with half-period eigenvalue $b$, the opposite thermal correlation is $c=2b/(1+b^2)$ by squaring the transition entries and normalizing. Expansion of the two logarithms gives $I=\sum_{i\ge1}c^{2i}/[2i(2i-1)]$. At $b=0.305$, $I\in(0.1650,0.1651)$ and $x_{2M}=0.305^4$. It passes the new cap and exceeds TT58's quoted cap. A level of scaled energy tending to zero forces $y\ge1-o(1)$, hence failure even with arbitrary additional fast factors. The oscillator of frequency $1/n$ gives $y=(e^{1/4}-1)^{-1}$ and also fails. Run `python3 -B cht58.py` for the exact endpoint and bit controls.

The missing Wilson input is, for example, a limiting superior below $0.1678$ on [PE57 (3)](period57.md)'s two-cut integral along one refinement $a\downarrow0$, $M\to\infty$, $aM\le D_0<\infty$. This yields the same eventual finite seed as TT58, with its enlargement first at fixed coupling, followed by a separately required nontrivial match of all means and reflected Grams on a total algebra and strongly continuous reconstruction. Neither propagation nor matching is supplied here.
