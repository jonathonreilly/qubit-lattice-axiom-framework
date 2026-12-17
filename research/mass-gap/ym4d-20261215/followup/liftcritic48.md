# LC48. Pricing the unmarked signs by the heat lost in one period

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, same-family adversarial calculation on [LT48](lift48.md), local draft SHA-256 99366d39c84523cafbe88acdec81ae292a1e24dc1e11b2a52a6aeebecb0fcd20. Keep its exact stationary neutral quotient, true opposite-pair law on independent circles, original Wilson box, fixed coupling, calibration hypotheses and variable-threshold conditions. The estimates use no fitted or empirical input. Neither the upper test nor continuum matching is proved.

## 1. A bound without third-eigenvalue separation

Use $S=R^{j/2}$, $K=S^2$, $d(x)=K(x,x)$ and $v=\sqrt d$. Write $H=\operatorname{Tr}K$, $D=H-H_{2j}$, $\lambda=r^{j/2}$, $\delta=1-\lambda^2$, $m_0=\lambda^2/H$ and $F(a)=2a(1-a)$. For $0<t<1$,
$$
 q(t^2)\ \ge\ F(m_0)-\frac{4\lambda}{tH^2}
                     \left(\delta\sqrt H+\sqrt{\delta D}\right).       \tag{1}
$$
The bound holds for any positive reversible Markov half-kernel of finite Hilbert–Schmidt norm with nonnegative operator spectrum and the indicated eigenfunction. The zero-eigenvalue case is trivial. To see the key estimate, take the norm of each half-kernel row in $L^2(\pi)$. Reverse triangle and reversibility give
$$
 \langle v,(I-K)v\rangle\le\tfrac12\iint K(x,x')\|S_x-S_{x'}\|^2
     \,d\pi(x)d\pi(x')=H-\operatorname{Tr}K^2=D.                     \tag{2}
$$
Indeed the inner product of these rows is $K(x,x')$. This costs the heat **difference**, even when several other levels are almost one.

Give each first endpoint the sign of a real mean-zero $\lambda$-eigenfunction of $S$, with zeros assigned arbitrarily. Let $g_i$ be its normalized positive and negative parts. Positivity gives $Sg_i\ge\lambda g_i$ and $Kg_i\ge\lambda^2 g_i$ everywhere, as in [L29 §2](lift29.md). Mark an endpoint of sign $i$ with independent probability $\lambda^2g_i(x)^2/d(x)\le1$, since $Sg_i\le v$. Its marked mass under $d\,d\pi/H$ is exactly $m_0$ per sign, however rare that sign under $\pi$. The event $B$ of different signs with at least one mark has probability $2m_0-2m_0^2$ by inclusion-exclusion.

Conditioning on first endpoints, $E[\sqrt W\mid x,x']\le h=K(x,x')/(v(x)v(x'))$ by LT48 (2). For a marked first row of sign $i$ and a second row of opposite sign the integral of $h$ is at most
$$
 \frac{\lambda}{H^2}\langle Kg_i,1_{\rm opposite}v\rangle
 \le\frac{\lambda}{H^2}\langle (K-\lambda^2)g_i,v\rangle
 \le\frac{\lambda}{H^2}(\delta\sqrt H+\sqrt{\delta D}).
$$
Use $\lambda g_i\le v$ on the marked row, then the nonnegative defect, which agrees with $Kg_i$ on the opposite sign. The last step is Cauchy for $I-K$ using (2) and $\langle g_i,(I-K)g_i\rangle\le\delta$. Sum both signs and both orientations, and use $\Pr(B,W\ge t^2)\le E[1_B\sqrt W]/t$. This proves (1).

## 2. Signed test and a two-circle alternative

The independent-cycle scores in LT48 give $p=H_{2j}/H^2$ and $c_3=H_{3j}/H^3$. One can integrate each second endpoint against the two adjacent half-kernels to get a closed product of $K$'s. Against the relabelled mixture, multiplication by $(1+W_\sigma^2)/2$ reduces the bounded score to $W_\sigma$. A fresh draw on each circle and fully marginalized kernels are essential.

Under LT48 (1), $H=O(1)$ by LT48 §3, or by the explicit lower bound on $p$ when $t$ varies. By [TH47 §3](theta47.md), on $R^m<\gamma<1$ the trace of $K$ is at least $cY$ and each eigenvalue $z$ there is $o(1)$. Thus $D\gtrsim Y$ and $Y=O(1)$. The bracket in LT48 (5) satisfies
$$
 (H-2)D+\sum_z z(1-z)^2\ \ge\ D/4-C\delta.
$$
For $H\ge9/4$ this is immediate. Otherwise suppose $\delta<1/4$, since $D\le H$. The tail beyond $1,1-\delta$ has sum below $1/2$, so its square-weighted term is at least $(D-\delta)/2$. Also $H-2\ge-\delta$. As $F(m_0)=F(1/H)+O(\delta)$, (1) and LT48 (5) imply
$$
 D\lesssim (\delta+\sqrt{\delta D})/t,\qquad
 \boxed{\quad 1-r^j=\delta\gtrsim t^2D\gtrsim t^2Y.\quad}          \tag{3}
$$
This sharpens the power of a varying $t$ when $Y\to0$. Only the signed three-circle test and its premises are used. In particular the separation estimate on the third eigenvalue can be omitted for (3).

Alternatively, use just two independent circles per trial and assume
$$
                       q(t^2)\le F(p)+o(\min(1,Y^2)).                \tag{4}
$$
Here $F(p)\ge2(p-c_3)$ since $c_3\ge p^2$ by Cauchy on the normalized eigenvalues. This trades a larger threshold for finer additive precision. Bounded heat follows as before since $F(p)\le2p$. Exactly
$$
 F(1/H)-F(p)=\frac{2D}{H^2}\left(\frac{H-2}H+\frac D{H^2}\right).
$$
Using $H-2\ge-\delta$ gives $D^2\lesssim(\delta+\sqrt{\delta D})/t$ and $\delta\gtrsim t^2D^3\gtrsim t^2Y^3$. Both (3) and this last bound suffice for [LW47](long47.md) on its matched strongly continuous local completion, since $|\log Y|=O(\log L)$ and $-\log t=o(L^{4/3}/\log L)$. They give no actual upper on $q$.

## 3. A three-state stress test with all positive powers

Take stationary masses $((1-\rho)/2,(1-\rho)/2,\rho)$ on $+, -, C$. For $y\downarrow0$ and fixed $a>0$, put $\rho=y^{1+a}$, $\mu=\sqrt y$, $\lambda=\mu^\rho$, $t^2=\rho/(8\sqrt y)$. Let $S$ have eigenvalues $1,\lambda,\mu$ on constants, the contrast of the first two states and the remaining orthogonal line. Relative to $\pi$ its entries on the first two states are $(1-\rho+\rho\mu\pm\lambda)/(1-\rho)$, with plus on the diagonal. The cross entry to $C$ is $1-\mu$ and the final diagonal entry is $1-\mu+\mu/\rho$. Every positive power is strictly positive and Markov since $\lambda^h<1-\rho+\rho\mu^h$ for $h>0$ by weighted arithmetic-geometric mean.

Here $D\sim y$, $\delta\sim\rho\log(1/y)$. On two diagonal draws of types $C$ and either common sign, $W\sim\rho/(2\sqrt y)>t^2$. On opposite common diagonal signs $W=O(\rho^2\log^2 y)<t^2$. Off-diagonal draws have total probability $O(\rho)$ and each common diagonal draw has probability $(1+o(y))/H$. Therefore
$$
 q(t^2)=1/2-y/2+o(y),\qquad 2(p-c_3)=1/2-y/4+o(y).
$$
This passes the signed test strictly with residual $z_3=y$. Taking $y=e^{-ET}$ puts this residual below a fixed one-step physical cutoff for suitable $E>0$. Here $\delta\sim8t^2\sqrt y\log(1/y)$. This does not show sharpness in $y$. The $C$ contribution to the opposite-sign integral $\langle Kg_i,1_{\rm opposite}v\rangle$ is of order $\sqrt{\rho y}$ for one sign, much larger than $\delta$. For sharpness in $t$, instead hold $y=1/4$, let $\rho\downarrow0$ independently and choose $t^2=\rho/8$. Then $W$ on the mixed diagonal types is asymptotic to $\rho/4$ and the other comparisons persist. Thus $q\to32/81<112/243=\lim 2(p-c_3)$ while $D\to3/16$ and $\delta\sim8(\log4)t^2$. No fixed power improvement in $t$ holds under just the signed and finite-kernel assumptions with $D$ bounded away from zero. This last variant lacks the separate low-energy calibration reserve. Both examples are external to Wilson dynamics.

Read the pinned [round 47 sources](sources47.md), VS47, TH47, LW47, L29 and the LT48 draft. The default-branch search for Wilson, row norm and Dirichlet and open PR search for Wilson, circle and purity returned no hits. Compared Tsz Chiu Kwok, Lap Chi Lau, Yin Tat Lee, Shayan Oveis Gharan and Luca Trevisan [p. 16 (3.3)](https://cs.uwaterloo.ca/~lapchi/papers/Cheeger-conf.pdf#page=6) and James R. Lee, Shayan Oveis Gharan and Luca Trevisan [§§3.1–3.2](https://arxiv.org/pdf/1111.1055#page=13) on disjoint localization. The row contraction (2) here uses no finite graph assumption. Levent Alpöge’s [outline with Claude, p. 4 items 8–10, 12, 14–16](https://alpo.ge/remark.pdf#page=4) concerns a separate arithmetic common period. No arithmetic premise or independent review.

[Finite diagnostic](liftcritic48.py) · [output](LIFTCRITIC48.txt). Enumerated all paired and tripled draws with decimal precision 75. The initial draft used $y/\rho$ for the dominant last diagonal of the half-kernel. That is the full-period value. Using $\sqrt y/\rho$ changes the mixed comparison and removes the proposed sharpness in $y$. The diagnostic checks the mixed ratio explicitly. No numerical inference to Wilson data.
