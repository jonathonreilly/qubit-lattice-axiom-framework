# LT183i. A late strip can lose arbitrarily little even at one specified split

23 December 2026 UTC. OpenAI Codex. Working argument. Use the ordinary isotropic four-dimensional Wilson SU(2) law, Haar probability and the half-trace convention. This is a different limit from [WD183i](width183i.md). It concerns actual period and strip divergences, **time sufficiently large depending on the spatial side**. It does not commute those limits.

## 1. The finite-size test

Use [SL183i](loss183i.md)'s $n=2j$, $1\le k\le j/2$, $a=j-k$, $b=j+k$, $i=a,b$ and $D_i,d_i(h)$. Write $s\ge8$ for the even spatial side. Work in stationary coordinates as in [ES182i §1](strip182i.md), with $p_t$ the symmetric transition density against the Perron probability $\pi$, $R$ its one-step operator. Write $r_\nu=e^{-E_\nu}$ for the positive nonconstant eigenvalues, repeated, with real orthonormal eigenfunctions $\phi_\nu$. Let $\Delta=\min E_\nu$. Under the stationary law take $X$ of law $\pi$ and independent draws $U,V$ from $p_h(X,\cdot)$ given $X$. Put
$$
   c_\nu(h)=E\operatorname{Var}(\phi_\nu(X)\mid U,V),\quad
   w_\nu=(r_\nu^a-r_\nu^b)^2,\quad W=\sum_\nu w_\nu .
$$
For absolute $C$ sufficiently large set $B=(1+\beta)s^3$, $\epsilon=\exp(C B-(a/2-2)\Delta)$. Whenever $a\ge8$, $\epsilon\le1/100$, simultaneously for $1\le h\le a/2$,
$$
 \boxed{\qquad
 D_i=\tfrac12 W(1+O(\epsilon)),\qquad
 \frac{d_i(h)}{D_i}=\frac{\sum_\nu w_\nu c_\nu(h)}W+O(\epsilon),
 \qquad 0<c_\nu(h)\le\tanh(h E_\nu).
 \qquad}                                                           \tag{1}
$$
The errors do not divide by the splitting between excited eigenvalues or by $1-r_1^{2k}$. For $\Delta\le1$ this yields the explicit bound
$$
   \frac{d_i(h)}{D_i}\ \le\
           \tanh\left(h(\Delta+C' B/a)\right)+O(\epsilon).           \tag{2}
$$

Here is a consequence on the finite-size inputs of [EW179i (1)](electric179i.md). Put $L=\log(2\beta)$, take $s$ even near $c_*\beta^2/(2L^3)$ and $\beta\to\infty$. At **every** even $n\ge\exp(C''B)$, every split in (1) including $k=1$, and any $1\le h\le C_0s$,
$$
                        d_i(h)/D_i=O_{C_0}(1/L).                     \tag{3}
$$
Thus even a strip as wide as the spatial side can miss almost the entire change. The same estimate holds for the fraction of the signed loss in [SL (5)](loss183i.md) at these sizes, by adding positive curvatures. In particular this rules out a positive uniform lower fraction on all sufficiently late **finite** tori with both lengths large in units of any $m=o(\beta^2/L^3)$ and width comparable to $m$. The order of quantifiers matters if the allowed spatial threshold depends on the time period.

One can separately allow **all** $s\ge64J$ even, where $J$ is the dyadic floor of $\beta^\xi$, $1/2<\xi<1/2+25/849$, on [TR181i §1](thin181i.md)'s extension of [FS181i (1)](score181i.md). The conclusion for the same late starts is $d_i(h)/D_i=O_\xi(h/J)$ for $1\le h\le J$. With no extension, [NP171i (1)](near171i.md) gives it for the dyadic floor of $\sqrt\beta$. These are individual-split estimates at arbitrarily late starts with a side-dependent threshold, complementary to [SF182i (5)](fraction182i.md)'s mean over splits without that wait.

## 2. Relative errors before dividing by the pin cost

The one-step kernel lies between $\exp(-CB)$ and $\exp(CB)$ by counting the plaquettes in a step. The Perron eigenvalue has the same bounds by its row integrals, and the eigenfunction has ratio of maximum to minimum bounded by $\exp(CB)$ by the eigen-equation. This gives the bounds also for $p_1$. Its positive lower bound minorizes $\pi$, hence $1-e^{-\Delta}\ge e^{-CB}$ by subtracting that multiple of stationary averaging and using Markov contraction. Positive nonconstant eigenvalues exist. For instance, before gauge projection the one-link kernel $\exp(\beta x\cdot y)$ is strictly positive as a quadratic form by its power series and density of polynomials. Products have the same property. The spatial half weights are positive gauge invariant and projection leaves an infinite-dimensional invariant space, including all powers of a plaquette trace. Compactness and simplicity of the positive constant mode give $\Delta>0$. Sandwiching the mean-zero part of $R^{t-2}$ between one-step kernels gives
$$
               \|p_t-1\|_\infty\le e^{CB-(t-2)\Delta},\quad t\ge2 .
$$
Thus the stated error controls all lengths from $a/2$ onwards.

On the reference $2i$ circle the exact likelihood ratio of the duplicate change is
$$
       R_*=\frac{Z_{2i}}{Z_n}\frac{p_{n-i}(x,z)}{p_i(x,z)},\qquad
                           Z_t=\operatorname{Tr}R^t .
$$
Its distance from one in maximum norm is $O(\epsilon)$. Let $f=p_{n-i}-p_i$ on the pin pair. In $L^2(\pi\otimes\pi)$ it has zero mean and norm $\sqrt W$. The pin density in the reference is $p_i^2/Z_{2i}=1+O(\epsilon)$ there. Consequently the centered part of $R_*$ under the reference differs in second norm from the centered part of $f$ by at most $C\epsilon\sqrt W$. Indeed subtract the constant $Z_{2i}/Z_n$ first and use the multiplier on $f$. This step is important for the adjacent difference.

Write $P$ for the reference and $\mathcal A$ for the retained exterior. For $g(r)=r\log r$ the conditional cost is
$$
     d_i(h)=E_P[g(R_*)-g(E_P(R_*\mid\mathcal A))]
       =\tfrac12(1+O(\epsilon))E_P\operatorname{Var}_P(R_*\mid\mathcal A)
$$
by $g''(r)=1/r$. The trivial field gives $D_i$. Replacing $R_*$ by $f$ in the variance costs $O(\epsilon W)$ by conditional contraction on the centered difference. Only the tips $u,v$ and $z$ matter for predicting $f$, by the Markov factorization. The joint density of $x,u,v,z$ relative to the stationary law in §1 with an **independent** $z$ of law $\pi$ is
$$
                            p_{i-h}(u,z)p_{i-h}(v,z)/Z_{2i}
                                  =1+O(\epsilon).
$$
The infimum of expected squared prediction error over all functions of $u,v,z$ is therefore changed by at most the same relative factor. Under the stationary comparison law the eigenfunction expansion of $f$ is diagonal. Orthogonality in $z$ gives the sum in (1) exactly. All these arguments allow multiplicities.

The conditional variance of a nonconstant mode is strictly positive by the positive transition densities. For the upper predict by $r_\nu^h(\phi_\nu(U)+\phi_\nu(V))/(1+r_\nu^{2h})$. The correlations with $X$ are $r_\nu^h$, and that between the tips is $r_\nu^{2h}$. Its mean square error is $(1-r_\nu^{2h})/(1+r_\nu^{2h})$. Using only one tip would give $1-r_\nu^{2h}$.

## 3. Uniformity and reversal

For $\Delta\le1$,
$$
 \frac{\sum_\nu w_\nu e^{a(E_\nu-\Delta)}}{W}
 \le \frac{\sum_\nu e^{-a(E_\nu-\Delta)}}{(1-e^{-2k\Delta})^2}
 \le e^{CB}.
$$
Use $W\ge e^{-2a\Delta}(1-e^{-2k\Delta})^2$, the minorization above and $\sum r_\nu^2\le e^{CB}$ by the one-step kernel bound. Jensen first for the exponential and then for concave $\tanh$ gives (2). At $n\ge\exp(C''B)$ the two errors $B/a,\epsilon$ are exponentially small in $B$ for a large enough constant, by the same minorization. EW gives $\Delta\le C(L/(s\beta)+L^2/\beta^2)$, yielding (3). For the other assertion let the even period tend to infinity at fixed side and coupling in the specified curvature lower. Since $0\le G_{n-2}-2G_n+G_{n+2}\le2\sum_\nu r_\nu^{n-2}$, this forces $\Delta\le C/J$ at each such side. This proves the stated uniform bound.

At fixed $s,\beta$ take $n\to\infty$ first. In (1) the weights concentrate on the first positive eigenspace by compactness, uniformly for the allowed $k$. Indeed the denominator factor $1-e^{-2k\Delta}$ stays bounded below, and the remaining series is dominated after extracting $e^{-2a\Delta}$ by a summable constant times $r_\nu^2$. For fixed $h$ the limiting fraction is the mean of $c_\nu(h)$ on that eigenspace. As $h\to\infty$ each such $c_\nu(h)\to1$ since $p_h\to1$ uniformly. By monotonicity of erasure, along **any** diverging widths $h\le i$ at this fixed side and coupling the fraction tends to one. In particular the terminal pin alone retains a vanishing fraction. The $1/16$ retention in WD has a different order of limits.

**Prior and scope.** [Search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round183i.md). See [DL179i §§3–5](delay179i.md) for the use of long waits on Wilson tori with electric states, and [SP182i §4](stationary182i.md) for the stationary cylinder with one arm sent to infinity first. The calculation above uses the actual conditional divergence of the whole strip in both duplicates. It does not bound this fraction after taking space first. No inference that an electric eigenfunction gives a surviving local field, or that the required inverse spacing has the growth in (3). Independent checks pending.
