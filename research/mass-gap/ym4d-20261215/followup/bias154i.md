# BC154i. The squared endpoint estimate alone cannot justify recentering

22 December 2026 UTC. Working adverse control for [OE154i (1), (4), (7)](oneend154i.md). This is a positive reversible transfer with an SU(2) reading **outside** Wilson theory. It isolates the inference still missing in [WL154i](load154i.md).

Let $0<p<1/4$. Take a stationary hidden bit $D$ with $\Pr(D=1)=p$ and transition $(1-p)I+p\Pi$, where $\Pi$ refreshes from this marginal. Each row contains the bit and a fresh pair $(S,W)$ conditional on that bit. On $D=1$ take $S=1$ and Haar $W$. On $D=0$ toss for $S=1$ with probability $p$. If this succeeds take $W$ with density $1+\chi_1(W)/4$ relative to Haar and otherwise take Haar $W$. Emissions are conditionally independent given the bit path. The full row transition averages over emissions and then applies the bit transition, so is positive self-adjoint in the stationary law. The nonzero eigenvalues are $1,1-p$ and the centered unit eigenvector is
$$
                     v=(D-p)/\sqrt{p(1-p)} .
$$

Retain the exterior containing the entire bit path, all $S$ values and every $W$ except at zero. The conditional density at zero is exactly one off $B=\{D_0=0,S_0=1\}$ and lies between $1/2$ and $3/2$ everywhere. Given **any** further row of positive time, $\Pr(B\mid X_j)\le p$ by independence of the row-zero coin. Thus for all unit inputs $z$ in the two-level space and any $q\ge1$,
$$
       \mathbb E[|(P^{-q}z)(X_q)|^2 1_B]\le p(1-p)^{-2q}.
$$
For $qp\to0$ this can be arbitrarily small. Pairing as in OE (7) shows that the projection of any reading minus its Haar integral is at most $O(\sqrt p)$ times its true second norm. This even follows by conditioning on the current bit and $S$ alone.

Now use $f=\chi_1(W_0)$. Its Haar mean is zero, its Haar square mean one, and its third moment zero by the central sign. Hence
$$
 a=\Pr(S_0=1)=p(2-p),\qquad m=\mathbb E[f\mid S_0=1]=\frac{1-p}{4(2-p)},
 \qquad \mathbb E[f^2\mid S_0=1]=1 .
$$
The true conditionally centered unit reading $G=1_{\{S_0=1\}}(f-m)/\sqrt{a(1-m^2)}$ satisfies
$$
      \langle v,G\rangle=-\frac{p m}{\sqrt{p(1-p)a(1-m^2)}}
                       \longrightarrow -1/\sqrt{126}.
$$
Indeed the subtraction of $p$ in $v$ contributes zero by centering. The bad records occur only in the common bit state, but after conditioning on $S_0=1$ their probability approaches $1/2$. The tilt concentrates on the other state. For example $p=e^{-j^2}$ and $q=j$ give a vanishing marked cost and a nonvanishing projection.

This disproves the abstract substitution even with a strictly positive lower density, one extra visible group variable, a simple Perron value and conditional control from every later pin. It says nothing adverse about OE (3), where the buffer controls the bad probability given the very record being retained. In the unbuffered Wilson question one needs joint control with that record or additional structure of the low eigenfunctions.
