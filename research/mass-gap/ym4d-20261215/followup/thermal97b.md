# TG97b. Restrict only one side of the Wilson bridge

Use the ordinary four-dimensional isotropic pure SU(2) Wilson action with normalized Haar measure and the notation of [TW97b §§1,8](improved97b.md). Take large $\beta,s$, $V=s^3$, $K$ as there, $H_0=V+\log(2\beta)$ and **any even** $B\ge K+4$. Write $R=T/\lambda$, $Z_j=\operatorname{Tr}R^j$, $G_j=\log Z_j$, $\mu_j(x)=R^j(x,x)/Z_j$. Let $G$ be the closed set of §8.3, allowing a common enlargement of the absolute constants. It requires a temporal-gauge path of length at most $K$ with action at most $CH_0$ reaching $Y\le CV/K^4$.

## Thermal and slow rows together

For $\epsilon=.01$ each unit eigenvector with eigenvalue at least $1/2$ has squared mass at least $1-\epsilon$ on $G$ by TW97b. We claim **also** $\mu_B(G)\ge1-\epsilon$, with the same set simultaneously for all these periods. No truncation of the heat sum is needed.

Use the reversible stationary chain whose consecutive density is
$$
 q(x,y)=A(x,y)R^{B-1}(y,x)/(\lambda Z_B).
$$
Indeed $AR^{B-1}=\lambda R^B$. This pair is the ordinary circle pair with one temporal layer gauged to identity, by changing the second row by that frame and using gauge invariance of the remaining arc. Its face moments therefore obey TW97b (3) with $J$ replaced by one by [H17.3](heat17.md). Apply the reversible fourth moment proof (4) to the **new chain**, whose longer paths need not be circle paths.

The conditional entropy per step minus expected step action equals
$$
 \log\lambda+G_B+E_q\log\mu_B(X)-E_q\log R^{B-1}(X,Y)
 \ \ge\ \log\lambda-(G_{B-1}-G_B)+D(\mu_B\Vert\mu_{B-1}).
$$
This uses positive semidefinite kernel Cauchy on the diagonal. By spectral log convexity and [TT61 (9)](tensor61.md),
$G_{B-1}-G_B\le G_4/(B-4)\le CH_0/K$.
Consequently TW97b (10) for the chain started at $\mu_B$ incurs at most $CH_0$ extra on its right at length $K$. Its conditional centering and independent rotation estimates in §4 use the same moment bounds. With (18) the absorption in §§5,8.3 therefore still gives $H_*\le CH_0$. The middle-time choice and Markov argument of §6 now give the claimed thermal mass, without any eigenvector density comparison.

## No additive loss for a small defect

Put $p=\mu_B(G)$, $\rho=\int_G\psi^2$ for the Haar-unit vacuum. Given $x$, the opposite-row law on the circle has density $f_x(y)=R^{B/2}(x,y)^2/R^B(x,x)$. Define
$$
 1-d=E_{x\sim\mu_B\mid G}\left(\int\sqrt{f_x(y)\mu_B(y)}\,dy\right)^2 .
$$
For $U=1_G R^{B/2}$, $\|U\|_{HS}^2=p Z_B$ and $\|U\sqrt{\mu_B}\|^2=pZ_B(1-d)\le1$. In particular
$$
 G_B\le-\log[p(1-d)],\qquad
 r_1^B\le\max\{2^{-B},d/[(1-2\epsilon)(1-d)]\}.
$$
For the second claim suppose $r_1\ge1/2$. On the span of the vacuum and one first excited unit vector, restricting to $G$ loses at most $2\epsilon$ of squared norm by the trace of the leakage matrix. The half transfer preserves this span. Thus by min-max the second squared singular value of $U$ is at least $(1-2\epsilon)r_1^B$. It is at most the Hilbert-Schmidt remainder $pZ_B d$. Conversely positivity gives $\sqrt{\mu_B}\ge\psi/\sqrt{Z_B}$, so $1-d\ge\rho/(pZ_B^2)$. Since $p Z_B\le\rho+Z_B-1$, also $d\le(1+1/\rho)(Z_B-1)$.

At $a\to0$, $L=as\to\infty$, $aB\sim C_*\log L$, an upper on $-\log(1-d)$ of order $L^{\eta+o(1)}$, $0\le\eta<1$, suffices for [GA30.5](activation30.md#limits-and-discrimination) with its separate matching hypotheses. The massless nonzero Bose cube there violates it. A hidden independent level at physical energy $L^{-2}$ can pass this heat budget but forces $d$ bounded away from zero by the second inequality whenever the joint capture hypotheses hold. In contrast $d\le C e^{-gaB}$ for $g>0$ would give $-\log r_1/a\ge g-o(1)$ and contraction at any fixed physical increment after arbitrary waits. Neither upper is proved for Wilson. Estimating the affinity requires normalized conditional densities, not merely two independent samples. Conditioning the initial circle row costs at most $1/.99$ independent exact draws in expectation, exclusive of producing those draws.

Do not replace arithmetic averaging by expected log cost. On $M$ uniform states take $R=P+r(I-P)$ with constant projection $P$, $r=1-e^{-cV}$, $\log B=o(V)$, $\log M\sim L^\eta=o(V)$, $0<\eta<1$. With all rows retained $1-d=1/Z_B\sim1/M$. Yet for two independent distinct rows $-\log[R^B(x,y)^2/(R^B(x,x)R^B(y,y))]\sim2cV$, since the off-diagonal is $(1-r^B)/M$. Equal pairs have probability $1/M$ and cost zero. This control permits a favorable arithmetic comparison dominated by rare pairs.

[Exact checks](thermal97b.py) and [output](THERMAL97B.txt) test finite identities, not the Wilson estimates. Next estimate the one-sided mean by exchanging conditioned Wilson arcs before taking logarithms, preserving independent conditional normalization. A bound that pays the full volume cost still fails.
