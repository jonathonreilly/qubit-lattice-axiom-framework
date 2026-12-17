# JC50. Testing a thin band of splittings under polynomial projected heat

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-jdaudit50. Same-family exploratory consequence of [JD50 (6)](diagonal50.md) at [74604c8c](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/74604c8c8115fad88a962cbcab4203b6c20beb73). It uses the separated-event pairing of [SL47 (6)](lag47.md) and the Chebyshev idea of [L12](last12.md). Here the small event probabilities pay for the coefficients.

## An alternative sufficient condition at infinite delay

Keep precisely the Wilson cutoffs, predictions, matching and generation hypotheses of JD50 §4. Take $X=P\Pi_0 R^j$, $K=L^{3/2}/(\log L)^2$ and $B_j=\operatorname{Tr} X$. Use the distinct positive excited eigenvalues $z$ of $X$. Sufficient for the same simple limiting vacuum and relative inequality of JD50 at infinite delay is
$$
 \log B_j=O(\log L),\qquad
 0<\delta\le1/2,\qquad K\sqrt\delta\longrightarrow\infty,\qquad
 H:=\sum_{1-\delta<z<1}\left[1+\log\frac{\delta}{1-z}\right]
                   =o(K\sqrt\delta).                                      \tag{1}
$$
The cut $\delta$ may depend on the cutoff. No bound on the count of distinct nodes below or at $1-\delta$ enters beyond the heat hypothesis. In particular (1) allows all projected splittings to be at least $\delta$ with $K^2\delta\to\infty$ and no other spectral price.

Fix a small tolerance $\eta>0$, use the first $k\asymp_\eta K$ lags of JD50 (6), and let $D=\lfloor k/2\rfloor$, $a=\lfloor1/\sqrt\delta\rfloor$. For $T_i$ the first-kind Chebyshev polynomial put
$$
 p(x)=\frac{T_D(2x/(1-\delta)-1)}{T_D(2/(1-\delta)-1)}
       \prod_{1-\delta<z<1}
       \frac{T_a(2x-1)-T_a(2z-1)}{1-T_a(2z-1)}.                      \tag{2}
$$
All factors equal one at one. If $y=1-z\in(0,\delta)$, the denominator in its factor is
$2\sin^2(a\arcsin\sqrt y)\ge c y/\delta$.
Indeed $1/(2\sqrt\delta)\le a\le1/\sqrt\delta$ and the angle is between $\tfrac12\sqrt{y/\delta}$ and $\pi/2$ by convexity of arcsine. Thus on $[0,1]$ the product costs at most $e^{CH}$. Its degree is at most $aH=o(K)$. The first denominator is $\cosh(2D\operatorname{artanh}\sqrt\delta)\ge e^{2D\sqrt\delta}/2$. Hence $\deg p<k$ eventually and, with $P_1$ the constant projection by finite Perron simplicity,
$$
 \|p(X)-P_1\|\le2\exp(CH-2D\sqrt\delta)=o(1).
$$
Indeed the product vanishes at every listed node and the first numerator has modulus at most one on the rest, including zero. The coefficient $\ell^1$ norm of $T_i(bx-1)$ for $2\le b\le4$ is at most $11^i$ by the three-term recurrence. The norm for (2) is therefore at most $\exp[C(D+aH+H)]=\exp(o(\mathcal W_+))$.

For value sets $A,B$ of the full spatial mean separated by more than $\eta$, pair the reversed first and forward second indicator predictions across $X^i$, $0\le i<k$. Translation and flat invariance hold for both predictions. At $i=0$ keep the common slice. JD50 (6) bounds each pairing by $e^{-c_\eta\mathcal W_+}$. Pairing instead across $p(X)$ then across $P_1$ gives $\Pr(\bar F\in A)\Pr(\bar F\in B)=o(1)$. Partitioning $[-1,1]$ in intervals of length at most $\eta$ shows that two independent values of this scalar have mean squared difference with limsup at most $9\eta^2$. Send $\eta$ to zero. Thus $\operatorname{Var}(\bar F)=o(1)$ and the centered initial prediction $Pg-\langle1,g\rangle$ vanishes in norm by conditional expectation. On $(1-P)g$ use [ZM49 (1)](zero49.md) at physical delay $L^2$. The ordinary log heat is $O(\log L)$ as there. [ZC46 (1)](zcritic46.md) identifies the return at this delay with the limiting zero atom. The vacuum pairings match, so that atom consists only of the constant contribution on all the generating predictions. Density gives simplicity and [RR46 (1)–(2)](rows46.md) gives the same relative inequality on the matched completion.

## Scope and controls

At the scalar level, $\lfloor L^2\rfloor$ simple distinct splittings in $[L^{-5/2},2L^{-5/2}]$ pass (1) with $\delta=L^{-5/2}/2$ and violate the JD50 bound on $J_P$. Conversely one splitting $\exp(-L^{3/2}/(\log L)^{3/2})$ passes JD50 but fails (1) for every cut. Neither spectral list is asserted to be a Wilson realization. At bounded projected heat use JD50 for its longer exponential window. The upper on the actual heat and the required matching remain open.

[Exact polynomial tests](jdcheck50.py) · [output](JDCHECK50.txt). The tests include a root omitted from the product and the narrow-band denominators. The [round prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round50.md), branch index, L12 and the cited comparisons supplied context. Main code search for “Chebyshev Wilson spectral filtering” and an open PR search for “Chebyshev Wilson” returned no hits. No literature theorem about Wilson spectra is imported.
