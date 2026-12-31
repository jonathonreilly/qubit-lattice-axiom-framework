# OP320. How much the negative term can save, and a different signed test on ordinary Wilson prefixes

31 December 2026 UTC. Exploratory derivation and [finite controls](prefix320.py), same lineage. No independent or formal verification. The physical upper bound is open.

Use [DT320 §§2–3](diagonal320.md) with its complete four-dimensional pure isotropic Wilson SU(2) transfer, probability Haar, both spatial half weights, integrated time links, spatial side $s\ge4$, $0<\beta<\infty$, $4\mid t$. Write $R=T/\|T\|$, $Z_t=\operatorname{Tr}R^t$, $W=R^{t/2}/\sqrt{Z_t}$ and $P=\operatorname{Tr}W^4$. Use natural logs. $X,X'$ are opposite rows on the ordinary period-$t$ circle. The squared kernel $W(u,v)^2$ is their density. Conditional on the pair $Y$ of bisecting rows, they are iid by reflection and the two path interiors. All finite pins use the canonical positive continuous densities. The first calculation limits a proposed cancellation in DT320 (3). The second gives an alternative sufficient test for the same purity, using an average over **ordinary one-sided prefixes**, with a different signed integrand. Neither test assumes that low levels are visible in a chosen set of marks.

## 1. Sharp restriction on the signed sum in DT320 (3)

At a specified common prefix $a$ write $f(Y)$ for its density in a single row conditional on $Y$. Its diagonal ratio is $D=E f^2/(E f)^2\ge1$. The two-sided pin changes the prior on $Y$ by $f^2/E f^2$, and the one-sided pin by $f/E f$. Denote expectation under the former by $E_2$. Then
$$
 w=\frac{E f^2}{f E f},\qquad E_2w=1,\qquad E_2(w-1)^2=D-1.
$$
With $h_Y$ the next-link density conditional on $Y$ and this side's prefix, $h=E_2 h_Y$, $m=E_2 w h_Y$, $q(v,v)=E_2 h_Y(v)^2$. Therefore the $I,J$ of DT320 satisfy
$$
 J\le (D-1)\min(I,1).                                                   \tag{1}
$$
Indeed $m-h=E_2[(w-1)(h_Y-h)]$ gives the $I$ bound by Cauchy–Schwarz and integration with weight $1/h$. Also $m/h$ is the conditional mean of $w$ after the next link is read under the two-sided law. Conditional averaging cannot increase variance.

Along any path of choices meeting the DT320 step upper $q(v,v)/m(v)^2\le(1+I)/(1+J)$, let $G$ be the running product of these upper bounds, initially one. Always $1\le D\le G$. Thus
$$
 G_{\rm next}\ge G\frac{1+I}{1+(G-1)\min(I,1)} .
$$
If $G\ge2$, the right side is at least two, by considering $I\le1$ and $I\ge1$. Any $I\ge1$ alone also forces $G_{\rm next}\ge2$. Consequently, with $G_f$ the final product,
$$
 \boxed{G_f<2\quad\Longrightarrow\quad
 I_e<1\ \text{for all }e,\qquad
 \sum_e\operatorname{arctanh} I_e\le\operatorname{arctanh}(G_f-1).}       \tag{2}
$$
In fact below two the new excess over one is at least $(G-1+I)/(1+(G-1)I)$. All running products are then nondecreasing. A DT320 (3) pass at $.79$ needs $\sum I_e<\operatorname{arctanh}(.79^{-1/2}-1)=.1257465\ldots$. Already $\sum I_e<-.5\log(.79)=.1178611\ldots$ suffices. A large positive bill rescued by a later negative term is impossible **for this product**. A passing prescribed pin in DT320 (2) can still have a failing product.

**Sharpness.** Take $0=b_0<b_1<\cdots<b_n<1$ and a random path with $a_0=0$, $a_j=\pm b_j$ and transition probabilities $(1\pm a_{j-1}/b_j)/2$. Write $\mu$ for its law. Given an equiprobable latent sign $y$, use iid paths with respective mass $\mu(u)(1+y a_n(u))$. The martingale property gives prefix density $\mu(a)(1+y a_j)$, with $\mu(a)$ here denoting the prefix mass. Hence $D=1+b_j^2$ at every such prefix and the next ratio is constant. Equality holds in the covariance bound because centered functions of the latent sign span one dimension. This gives
$$
 I_j=\frac{b_j^2-b_{j-1}^2}{1-b_j^2 b_{j-1}^2},\qquad J_j=b_{j-1}^2 I_j
$$
and equality in (2) for any prescribed finite list in $(0,1)$ by solving for the $b_j$. These $I,J$ depend only on the pair law. Its entrywise square root has kernel $\sqrt{\mu(u)\mu(v)}\sqrt{1+b_n^2\sigma(u)\sigma(v)}$, $\sigma=a_n/b_n$, a positive combination of the orthogonal rank-one projections onto $\sqrt\mu,\sigma\sqrt\mu$ with the first coefficient larger. Every strictly positive power has positive entries, so the pair is realized by an ordinary positive transfer at any chosen even period by taking the $2/t$ power. Sharpness concerns this larger class, without asserting a Wilson realization.

## 2. A sharp entropy threshold with one-sided sampling

Let $m,h,q$ at a prefix have the same meanings as above. Define $b(v)=\sqrt{q(v,v)}$, $A=\int b\ge1$ and $g=b/A$. Read the prefixes of one $X$ in a fixed order. At each such value $a$, the other row is pinned to $a$ **only** for the evaluation of $q,h$. Put
$$
 L_e(a)=2\int m\log(b/m)=2\log A-2\operatorname{KL}(m\Vert g),
 \qquad \mathcal L=\sum_e E_{X_{<e}} L_e(X_{<e}).
$$
For $p_i=\lambda_i(W)^2$ and $1/2\le\tau<1$ let $x=(1+\sqrt{2\tau-1})/2$, $H_2(x)=-x\log x-(1-x)\log(1-x)$. Then
$$
 \boxed{\quad P\le\tau\ \Longrightarrow\quad
 H_2(x)\le H(p)\le E_X\log D(X)=\mathcal L
 \le\sum_e E_{X_{<e}}\log(1+I_e).\quad}                              \tag{3}
$$
Here $D(X)$ uses the complete common pin. The threshold at $.79$ is $.3653507001\ldots$ nats. It is sharp given just $\mathcal L$ over general positive semidefinite kernels. It need not be sharp for Wilson theory. This test and the greedy product use different measures on histories.

**Proof.** Prefix log ratios telescope along every row, and the one-sided conditional density is exactly $m$. Cauchy–Schwarz gives $A^2\le\int q(v,v)/h(v)=1+I$. At a complete row let $\alpha_i(u)=p_i|\psi_i(u)|^2/\mu(u)$ for the nonzero eigenvalues and marginal $\mu$. DT320's diagonal expansion gives
$$
 \sqrt{D(u)}=\sum_i\alpha_i(u)/\sqrt{p_i},\qquad \sum_i\alpha_i(u)=1 .
$$
Concavity of log followed by integration gives $E\log D\ge H(p)$, with nonnegative summands after Jensen. Equality holds for a diagonal kernel on a finite counting space. To see the binary bound directly, let $z=\max p_i$. If $z\le1/2$ then $H(p)\ge-\log z\ge\log 2$. For $1/2\le z\le x$, grouping all other atoms gives $H(p)\ge H_2(z)\ge H_2(x)$. For $z>x$ all other atoms are at most $v=\sqrt{\tau-z^2}>0$. Hence
$$
 H(p)\ge-z\log z-(1-z)\log v .
$$
Here $v\le1-z$ and $v\le z$, so the derivative of this last expression in $z$ is $\log(v/z)-1+z(1-z)/v^2\ge z/v-1-\log(z/v)\ge0$. Its value at $x$ gives (3). The two diagonal weights $x,1-x$ attain the threshold, with strictly positive approximations by small orthogonal rotations choosing the positive off-diagonal sign. At $x=1/2$ a strictly positive approximation with $P\le1/2$ uses three weights $((1-\delta)/2,(1-\delta)/2,\delta)$ as $\delta\downarrow0$. Add a sufficiently small positive rank-one perturbation to the diagonal kernel and renormalize. For each small fixed $\delta>0$ the unperturbed purity has strict slack and the diagonal statistic is continuous.

The spanning tree of DT320 costs zero. One can also display the same statistic via ordinary row marginals $\mu_j$ at the two periods, since $W(u,u)=Z_{t/2}\mu_{t/2}(u)/\sqrt{Z_t}$,
$$
 \mathcal L=2\log Z_{t/2}-\log Z_t-2\operatorname{KL}(\mu_t\Vert\mu_{t/2}).
$$
No heat estimate is assumed in the prefix evaluation. The KL term can be decisive. For a diagonal two-state control with squared weights $.89,.11$, $\mathcal L=H_2(.89)<H_2(x)$ at $\tau=.79$ while $2\log A=2\log(\sqrt{.89}+\sqrt{.11})>H_2(x)$. The strict inequalities persist for small positive off-diagonal rotations. Conversely a uniform binary row with joint mass $(1+c\sigma\sigma')/4$ has $D=1+c$ everywhere and $P=1-c^2/2$. At $c=1/3$, (3) passes but DT320 (2) cannot. For a reverse control take a diagonal kernel with squared weights $.9$ and $1000$ copies of $.0001$. Then $P>.79$ and $D=1/.9$ on the first atom, but $H(p)>.3654$. This strict separation survives sufficiently small strictly positive rank-one additions and Hilbert–Schmidt renormalization. For an actual transfer realization with $4\mid t$, one can add the rank-one perturbation to the diagonal $2/t$ power before powering back.


## 3. Two trial functions, one ordinary row and one conditioned circle

For each relevant prefix choose a strictly positive normalized next-link density $g_0$ and a real function $\phi$ on that link. Both may depend on the prefix and link index. Assume finite bounds or integrability of all displayed terms. Write
$$
 F_e=\int m\phi+\int q(v,v)e^{-\phi(v)}/g_0(v)\,dv-1,
 \qquad r(v)=q(v,v)e^{-\phi(v)}/(g_0(v)m(v)).
$$
Then
$$
 \boxed{F_e-L_e=\operatorname{KL}(m\Vert g_0)+\int m(r-1-\log r)\ge0.}     \tag{4}
$$
This follows by expansion. The minimum is attained at $g_0=m$, $\phi=\log(q/m^2)$ with diagonal $q$. For uniformly small relative changes of the positive density and uniformly small additive changes of the log trial, the two errors are quadratic by Taylor expansion and normalization. For $g_0=h$, $\phi=\log(1+I)$ the cost is $\log(1+I)$. With $g_0=b/A$, constant $\phi=2\log A$, it is $2\log A$. Keeping nonconstant $\phi$ permits the strictly better signed result. A supplied trial incurs its actual cost without a separate approximation premise, even when inaccurate.

Let $N=2s^3+1$ after the tree. Assume fresh independent samples as follows. Pick a uniform remaining link index. Draw an ordinary circle, retaining its one-sided prefix and next link $v$. Independently given that prefix, draw a circle with both opposite prefixes fixed to those values, restoring all time links. Erase just the two next links. Their joint conditional density factors as $k_1 k_2$ because no plaquette contains both. Each is a normalized exponential of a six-staple linear form on the unit three-sphere and is bounded by $M=C(1+\beta)^{3/2}$ by DT320 §3. For example, one may take $M=(3\pi^3/8)e^{1/2}(1+6\beta)^{3/2}$ by $\sin r\ge 2r/\pi$ on the small ball. With trials fixed independently of the validation samples put
$$
 U=\int k_1(z) k_2(z)e^{-\phi(z)}/g_0(z)\,dz,\qquad
 S=\phi(v)+U-1.
$$
Averaging the conditional densities recovers $q(z,z)$ exactly. Hence
$$
 \mathcal L\le\sum_e E F_e=N E S,\qquad
 0\le U\le B=M\sup e^{-\phi}/g_0 .                                     \tag{5}
$$
The supremum is uniform in index, prefix and link. This uses the *same* conditioned exterior for the two links. Taking the product of two independent exterior means gives $h^2$, possibly suppressing the entire obstruction. The signed score does not require conditional density estimates at point pins from raw hit counts. It does require access to the two-sided conditioned law.

For $|\phi|\le K$ and $\theta=E S$,
$\operatorname{Var}S\le 2K^2+2B(1+K+\theta)$ since $U^2\le BU$. To test $N\theta<C_0=H_2(x)$ at a fixed $0<\epsilon\le1$, accept only if $N\overline S<C_0-\epsilon$. With $n$ independent validations, the probability of a false pass is at most
$$
 \frac{2N^2[K^2+B(1+K+C_0/N)]}{n\epsilon^2}.                            \tag{6}
$$
Indeed under $\theta\ge C_0/N$ Chebyshev gives the corresponding expression at $\theta$ with denominator $n(N\theta-C_0+\epsilon)^2$. The bound decreases on this interval, by differentiation. This counts pairs of exact draws and assumes exact integrals. If each score is evaluated with absolute error at most $\delta$, replace $N\overline S$ by the computed value plus $N\delta$. No assumption of cheap exact conditional draws or good uniform trial bounds follows from the transfer formula. If $g_0$ has small minimum, one may mix in a fixed Haar fraction and price the resulting trial by (4). Repeated searches using the validation paths require separate simultaneous control.

## 4. Controls, decision and source comparison

For a parity sign on $n$ bits with uniform rows conditional on the sign and one-step persistence $\rho$, $c=2\rho^{t/2}/(1+\rho^t)$. All increments before the final bit vanish and the final increment costs $\log(1+c)$. Replacing $q$ by $h^2$ at that step would falsely return zero. At $t/m_{\rm cut}\to B_*>0$ the collapsing choice $\rho=e^{-1/m_{\rm cut}^2}$ costs $\log2$ in the limit, while $\rho=e^{-1/m_{\rm cut}}$ passes (3) for sufficiently large fixed $B_*$. Giving an extra collapsing eigenlevel vanishing stationary mass still charges its thermal weight in $H(p)$. For example an asymmetric two-state reset with that same persistence has weights proportional to $1,\rho^t$ at any strictly positive stationary masses. A massless compact control with $P\le.79$ necessarily fails (3) by its first inequality. In product systems complete log costs add. A fixed mark family that omits one factor cannot test (3).

**Decision.** Drop a search for large late compensation in DT320 (3), by (2). At $s=2t$, $4\mid t$, $t/m_{\rm cut}\to B_*>0$ seek
$$
 \sum_e E_{X_{<e}}\left[\int m\phi+\int q(v,v)e^{-\phi(v)}/g_0(v)\,dv-1\right]
 < H_2((1+\sqrt{.58})/2)
$$
for all sufficiently large cutoffs on the proposed interacting running. Start with the actual single-prefix predictive density and a sign-sensitive estimate of the diagonal log ratio. An analytic upper must control the full sum including the last links. A failure due to the two trial errors in (4) does not refute the population test. Conversely the entropy test can lose to DT320 (2) with a diffuse tail. Then retain the individual pin test. No physical upper is supplied here. A pass gives the same full purity demanded by DT320, so the subsequent conditional transfer and limit implications use precisely the hypotheses of DT320 §4. A centered contraction there acts on every normalized survivor after arbitrary waits. Nonzero interacting total matching, the stated limit order and a simple unselected limiting vacuum remain separate obligations.

**Prior comparison.** The branch GOAL, active part and README point to [HR319](recover319.md) for full moment recovery, [SL319](labels319.md) for the diagonal selection and [L29](lift29.md) for an affinity estimate. This note uses the working DT320 identities. GitHub main search for Wilson, pin and prefix together returned no matches. Open PR search for Wilson and information returned #10124 and #10172, without an identified direct input. This is a scoped search. For the entropy bound see Peter Harremoës and Flemming Topsøe, [Inequalities between Entropy and Index of Coincidence](https://web.math.ku.dk/~topsoe/Inf.Diagrams.pdf), Corollary 2.3 and Theorem 2.5(ii), equation (17). The binary range used here has the direct proof above. For the information radius see Amedeo Roberto Esposito, Diyuan Wu and Michael Gastpar, [On conditional Sibson's α-Mutual Information](https://arxiv.org/pdf/2102.00720), equation (3). At each **fixed** prefix the order-two minimization there reduces to minimizing $\log\int q(v,v)/g_0(v)\,dv$, equal to $2\log A$ by Cauchy–Schwarz with equality at $g_0=b/A$. No chain rule for that quantity was imported. Direct validation in (4)–(6) avoids a nested density plug-in. No external empirical inputs.

