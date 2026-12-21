# WS133. A local Wilson action difference with exact loss at the next link

21 December 2026 UTC. Working proof for pure four-dimensional isotropic SU(2), Haar probability, plaquette cost $\beta(1-\operatorname{ReTr}U_f/2)$ at $\beta>0$. The question is how to use the positive forecast test of [CA133](cap133.md) on [DL133](delay133.md)'s short list of finite periods. At a polynomial target, even a factor $e^{12\beta}$ can be too large. This comparison has fixed constants independent of $\beta$, uses no cap resolution and needs no relative Fisher estimate. It leaves an open dynamical inequality.

## 1. The exact conditional square

Keep the spatial side $s\ge4$ even, $V=s^3$, the full Wilson transfer including both spatial half weights, integration of time links and gauge projection, $P=T_s/\|T_s\|$, $n=2p$, $p\ge4$ even. Use [CA133 §1](cap133.md) including [GE131 (3),(5)](geometry131.md) on their stated inputs. Choose uniformly one of its $9V$ comparisons. Draw the exact strict prefix $z$ on the $3p$ circle with row pair law $Q$. The two forecasts $f_z,h_z$ of the next link use that prefix respectively on the $Q$ circle and on the prescribed comparison circle. The latter is either the $2p$ circle $F$ or the independent-row law $H$ which on row $Y$ uses its own $3p$ circle and omits $X$. In particular the first-row comparison is retained. Write $x(n)=V^{-1}\log\operatorname{Tr}P^n$.

At that fixed prefix draw a fair label $L\in\{0,1\}$ and the next link $u$ from $f_z$ for label one and $h_z$ otherwise. Thus the mixture density is $M_z=(f_z+h_z)/2$. Define
$$
 X=\log[f_z(u)/h_z(u)],\quad
 w(x)=\frac{2(e^x x-e^x+1)}{(1+e^x)x^2},\quad w(0)=1/2,\qquad
 U_n=E[w(X)X^2].
$$
All prefix laws for this last expectation are the actual $Q$ laws. Then
$$
 0<w(x)=\int_0^1\frac{2a e^{a x}}{1+e^x}\,da\le1,\qquad
 3U_n\le x(n)\le9U_n .                                               \tag{1}
$$
Indeed the integral follows by parts. At fixed prefix the weighted square integrates to $\int (f_z\log(f_z/h_z)-f_z+h_z)=D(f_z\Vert h_z)$. The bounds follow from CA133 (1). This is a positive price before averaging over prefixes and locations. It handles a very unlikely link under one forecast even when replacing the logarithm by an unweighted bit contrast is expensive.

## 2. Turning on the six incident faces

Use the endpoint gauge of CA133 (3) with $a=u^{-1}$ at the initial vertex. Transform the **whole** prefix to $z'$ and current link to $1$. Then
$$
 X=\log f_{z'}(1)-\log h_{z'}(1).
$$
The transformed prefix has a biased law and is never redrawn from $Q$. This gauge could be omitted by retaining $u$ rather than $1$ in every pinned integral. The identity uses the pointwise continuous conditional densities. In particular no conditioning on a positive-probability event $u=1$ is presumed.

At either forecast fix the indicated pins $z'$ on its defining Wilson torus. Write $J=\beta\sum_{d\ni e}\operatorname{ReTr}U_d/2$ for the sum over the six plaquettes incident to the next link $e$. The half weights for each incident spatial face at that row have recombined. For $0\le\alpha\le1$ multiply just these six plaquette couplings by $\alpha$. For $r=f,h$ write $E^{r,1}_\alpha$ for the independently normalized completion with $e=1$ pinned as well, and $E^{r,*}_\alpha$ when $e$ is free. The other pins do not change with $\alpha$.
$$
 X=\int_0^1 [E^{f,1}_\alpha J-E^{f,*}_\alpha J
                  -E^{h,1}_\alpha J+E^{h,*}_\alpha J]\,d\alpha.        \tag{2}
$$
In fact the log density at the pinned link is the log ratio of the pinned and free integrals with Haar probability convention. At zero coupling on the six faces the new link is independently Haar, so the ratio starts at one. Differentiating both positive finite partition integrals gives (2), with the constants from the action canceling. Absolute boundedness permits differentiation. The Perron and thermal normalizers cancel only inside the individual conditional ratios.

Draw $\alpha$ uniformly and four fresh completions at that value. Their indicated signed score $Y$ satisfies
$$
             |Y|\le B=24\beta,\qquad E(Y\mid z,u,L)=X.             \tag{3}
$$
With two conditionally independent copies $Y_1,Y_2$ and fresh interpolation values, $E(Y_1Y_2\mid z,u)=X^2$. Reusing a completion or the interpolation value generally adds a variance term. For a direct **bounded** estimator of $U_n$, use the label from §1 and one score and report
$$
                   2L Y-2(2L-1).                                   \tag{4}
$$
Given the comparison, $z,u$ but not the label, $\Pr(L=1\mid z,u)=e^X/(1+e^X)$. Thus the conditional mean is precisely $w(X)X^2$. Individual reports can have either sign. Their absolute value is at most $2B+2$. A sampled difference of two logarithms from independently redrawn prefixes does not realize (2).

At most five normalized experiments suffice for (4). Choose the label first. For label one draw the whole $Q$ field for both prefix and current link, followed by four scores. For label zero draw the $Q$ prefix and the comparison completion, with no scores since the report is then two. If only the report is needed, omit both draws at label zero. [CO133](coin133.md) gives an alternative factorized report without reading the label, using a bounded random sign experiment for the weight and fresh scores for the square. From product Haar on unpinned links each completion, including on the modified torus, costs at most $e^{36\beta pV}$ proposals in expectation, since there are at most $18pV$ faces with nonnegative cost at most $2\beta$. Hold all preceding choices fixed on rejection. With exact independent experiments the sample mean has variance at most $(2B+2)^2/k$ after $k$ trials. For a product of means on the right of DL133 (2) draw both trials independently, **including** the prefixes. This yields a polynomial number of ideal draws for inverse-polynomial absolute precision on MP112 (2). No polynomial-time field sampler is established.

## 3. Where a bound is still needed

The first and last laws in (2) are on different volumes in time or have different pins. The expression is an integral of a signed response. An average bound without the sign inside the $\alpha$ integral is stronger. In fact (1)–(3) give for the true Wilson histories
$$
 x(n)\le 9 E X^2,\qquad E X^2\le C (1+\beta)^2 U_n.
$$
For the second inequality, $w(x)\ge c/(1+|x|)^2$ by integrating over $[0,1/(1+|x|)]$ for negative $x$ and over $[1-1/(2+|x|),1]$ for nonnegative $x$. This cruder upper preserves a positive exponential when $\log(1+\beta)=o(n/m)$, but might lose a small polynomial margin. Retain $w$ or the exact estimator (4) for the delayed comparisons.

For example on the comparisons in CA133 §4 the positive mean $U_n$ has exactly the two density rates $3/2$ and zero by (1), since its proof requires only the forecast inequality there. In that example the incident factors to interpolate are the two holonomy kernels before their auxiliary integrations, with their own normalizer canceling. A single extra binary factor outside the list would have to be included as an additional forecast for (1) to keep covering the whole trace.

Compare the signed logistic integration of [CR132 §2](critic132.md), the noise-force path in [FR62](force62.md), and the fixed cap and geometric sampling in [CA133 §§2–3](cap133.md). The new point is to vary just the exposed link's incident faces in four separately normalized laws after drawing the exact prefix and mixture link. [Finite checks](score133.py) use unequal conditional mixtures and compare the integrated scores against direct densities. The missing estimate is to bound the mean of (4) on the longer circle by the square of its mean on the shorter circle with the precise allowance in DL133 (2). Endpoint gauge symmetry alone gives no such comparison.
