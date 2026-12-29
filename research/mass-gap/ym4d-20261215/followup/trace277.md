# ST277. A sharp trace power after resampling the Wilson circle

29 December 2026 UTC. Finite working proof on [AR276 §1](anchor276.md), [DR275 §2](display275.md), [MD275 §§1,4](motion275.md) and [SV276 §1](survival276.md). [Checks](trace277.py) and [sources](sources277.md). No phase, empirical or arithmetic premise. All spectral comparisons use the full ordinary list.

## 1. One period and one displacement

Take isotropic pure four-dimensional SU(2) with probability Haar and cost $\beta(1-\operatorname{Tr} U_p/2)$ once per positive face, $0<\beta<\infty$. Include both spatial half actions and integrate the temporal links. Let $R=T/\|T\|$, $Z_j=\operatorname{Tr}R^j$ on a finite spatial cube, $8\mid j$, $j\ge8$. Use the full opposite Gaussian displays of AR276 on the ordinary $j$-circle. They have common law $p$ and joint density $h^2$ against $p\otimes p$. Let $C$ be the Markov operator on $L^2(p)$ with kernel $h^2$.

Starting from these two displays, independently lift each to a fresh whole circle conditional on its value. On each sheet preserve a spatial row at distance $a=r+1/2$ from its marked crossing, $r\ge0$ integral, on either side. Redraw the rest conditionally. More generally use any of the positive semidefinite self-adjoint stationary Markov updates fixing that row in AR276 (1). Let $S$ be the compression to the observed display, including the conditional lift. A fixed convex mixture of these operations or the identity is allowed. Use the **same** transition on both sides with independent randomness. One may repeat $k\ge1$ times, with fresh conditional lifts, or use $k$ repeats on each sheet before the final compression. Write $U$ for the resulting one-display transition. An outer finite shared choice can vary the mixture, distances and $k$.

Let $D$ be an upper bound on $ka$ for every constituent row in every such choice, with $2D$ integral and $0\le D\le j/8$. For identity alone take zero. Then the final display operator $C'=E[U C U]$ obeys
$$
 \boxed{\quad \operatorname{Tr}[(C')^\rho]\ \ge Z_j,\qquad
             \rho=\frac{2}{1+8D/j}.\quad}                            \tag{1}
$$
The constant on the left and the Perron state on the right each contribute one. The exponent is optimal for a fixed single displacement uniformly over positive half-kernel factorizations as in §4. This needs no shorter-period heat, bound on its decrement, tail test or fraction of successful periods. It asks for a different upper from the bounded affinity test of [AB276](bounded276.md).

## 2. Charge the short arc inside a common spectral sum

Write $Z=Z_j$, $K$ for DR275's half kernel normalized by $\sqrt{\|T\|}$, $P$ for the gauge projection, $Q=K^* P K$. Then $PK$ has singular expansion with positive singular values $\sqrt{x_i}$, row functions $e_i$ and display functions $\phi_i$. The $x_i$ are precisely the positive eigenvalues of both $R$ and $Q$. Use real orthonormal systems relative to probability Haar $dy$ and standard Gaussian $\gamma$. Set
$$
 g^2(z)=Q^j(z,z),\quad f^2(y)=R^j(y,y),\quad
 H_i(z)=x_i^{j/2}\phi_i(z)/g(z),\qquad Y_i(y)=x_i^{j/2}e_i(y)/f(y).
$$
Both vector fields have unit length almost everywhere by factoring the diagonal as a squared row norm. The marginals are $g^2\,d\gamma/Z$ and $f^2\,dy/Z$. In particular $\|H_i\|^2=\|Y_i\|^2=w_i=x_i^j/Z$, $\sum w_i=1$. Write $u_i=H_i/\sqrt{w_i}$.

For a single row choice let $M$ denote conditional expectation from display to that row. AR276 gives the joint density $A L/Z$ against $dy\,d\gamma$ in the temporal frame, where
$$
 A=R^r K,\qquad L=R^{j-r-1}K=\sum_i x_i^{j-a} e_i\otimes\phi_i .
$$
This suffices for the correlation against $Y_i$ because each $e_i$ is gauge invariant, so one can use the raw spatial row in the projection. At $r=0$ the short kernel is $K$, whose norm is one by [TE274 §1](end274.md). Both kernels are nonnegative, $\int AL=Z$, and $\|A\|\le1$. With all kernel integrals against $dy\,d\gamma$,
$$
 \sum_i x_i^{-a}\langle M H_i,Y_i\rangle
       =\int\frac{A L^2}{Z f g}
       \ \ge\ \frac{(\int A L)^2}{Z\int A f g}\ \ge 1 .              \tag{2}
$$
Indeed the vector sum being inserted is exactly $L/(fg)$. The sum of expectations of absolute terms is bounded by $\sum_i x_i^{j-a}/Z<\infty$ by marginal Cauchy. Identification almost everywhere follows by the singular expansion in second norm and a subsequence. This step pays one copy of the short arc at its own length.

The compressed update dominates $M^*M$ as a quadratic form, by splitting off the row functions on the whole sheet. Cauchy on (2) against the unit vector field $Y$ proves
$$
                 \sum_i w_i x_i^{-2a}\langle u_i,S u_i\rangle\ge1.
$$
For a mixture replace $a$ by the maximum $a_*$ before averaging. Identity satisfies the resulting inequality too. In either repetition convention $\langle u_i,Uu_i\rangle\ge\langle u_i,S u_i\rangle^k$ by spectral Jensen on the relevant space. Scalar Jensen with weights $w_i$ thus gives, for every outer choice,
$$
             \sum_i w_i x_i^{-2D} \langle u_i,U u_i\rangle\ge1 .       \tag{3}
$$
This uses powers of one fixed transition. No assertion is made for arbitrary changing schedules.

## 3. A positive dual test for the full squared tensor

Put $s=j/4-2D$, a nonnegative integer. Conjugate $Q^s$ to $L^2(p)$ by the unitary from $L^2(p)$ to $L^2(\gamma)$ multiplying by $g/\sqrt Z$, and denote the result by $B$. For $s=0$ use identity. The operator $B$ preserves nonnegativity, has norm one and satisfies $B u_i=x_i^s u_i$. It need not preserve constants. Put $V_i=x_i^{-j/4}H_i$. Then $C$ has kernel
$$
 h(z,w)^2= Z\langle V(z),V(w)\rangle^2 .
$$
Indeed $h=\sqrt Z\,Q^{j/2}/(g\otimes g)$. The field $V$ is square integrable since $\sum_i x_i^{j/2}<\infty$. Also $\int\|V\|^4 dp<\infty$. At a fixed cutoff the kernel $Q^{j/2}=K^*R^{j/2-1}K$ is bounded above by a constant times $(K^*1)\otimes(K^*1)$, while $g^2$ is bounded below by a positive constant times $(K^*1)^2$, by compactness and strict positivity of the two row powers. Thus $C$ is positive trace class by its tensor Gram representation.

Fix one choice of $U$. For each finite initial segment $V_N$ apply $BU$ entrywise to $V_N\otimes V_N$. Matrix Cauchy for the nonnegative kernel $BU$ gives almost everywhere
$$
 (BU)(V_N\otimes V_N)\ \succeq\
 \frac{(BU V_N)\otimes(BU V_N)}{B1}.
$$
Here $U1=1$ and $B1>0$ almost everywhere. This includes the identity case via a point mass. Integrate the squared Hilbert–Schmidt norm, using monotonicity on positive matrices and scalar Cauchy. The discarded Gram terms are positive. Hence
$$
 \operatorname{Tr}(B^2 U C U)\ \ge\
 Z\frac{(\sum_{i\le N}\|BU V_i\|^2)^2}{\|B1\|^2} .
$$
Let $N$ increase. Projecting the $i$th vector onto $u_i$ alone gives
$$
 \sum_i\|BU V_i\|^2
 \ \ge\sum_i w_i x_i^{2s-j/2}\langle u_i,Uu_i\rangle^2
 \ \ge 1,                                                        \tag{4}
$$
since $2s-j/2=-4D$ and (3) holds. Thus $\operatorname{Tr}(B^2 C')\ge Z$ using $\|B1\|\le1$ and averaging **before** duality. For $s>0$, $q=j/(2s)$ is conjugate to $\rho$ and $\operatorname{Tr}[(B^2)^q]=Z$. Trace Hölder gives (1). Directly, apply scalar Hölder to $\sum_i x_i^{2s}\langle u_i,C'u_i\rangle$ and bound the sum of the $\rho$th powers of the diagonal entries by $\operatorname{Tr}[(C')^\rho]$ by spectral Jensen. For $s=0$ the lower is already (1). No stationarity at a different temperature, simultaneous diagonalization of $C$ and $Q$, or Loewner comparison of their powers is used.

## 4. Sharpness and decisive controls

Set $D=a$ and fix $j,a$ with $0<a\le j/8$ an admissible half-step displacement. Take $N$ independent symmetric signs with transfer ratios $t=N^{-1/j}$ and positive half factors. Freeze one row at lag $a$ exactly and take one step. On a sign the opposite eigenvalue and the correlation to that row are
$$
 c=\frac{2t^{j/2}}{1+t^j},\qquad m=\frac{t^a+t^{j-a}}{1+t^j}.
$$
The compressed eigenvalue is $m^2$ and the final eigenvalue is $\nu=cm^4$. These follow by multiplying the two arcs on the circle. Thus
$$
 Z_j=(1+1/N)^N\to e,\qquad
 \operatorname{Tr}[(C')^v]=(1+\nu^v)^N\to1\quad(v>\rho)
$$
because $\nu\sim 2N^{-1/2-4a/j}$. At $v=\rho$ the limit is $\exp(2^\rho)$. This falsifies a larger exponent even with a true conditional projection in this class. It is stronger evidence against using the final squared-density distance than the abstract $S=C$ example of SV276. These sign transfers test the general argument.

For independent repetitions of the whole experiment with fresh configurations, clocks, lifts and noises, both $Z_j$ and the full trace power multiply. The excess over one does not. The common choice within a trial is paid once and the two conditional lifts are independent given the pair. Taking $k$ repeats in (3) costs $ka$. Collapsing the lifts to one shared field can change the output operator. A moment with noninteger power is not supplied by a sample covariance. At $\rho=1$ one may instead read the diagonal Gram norm $Z\|U(V\otimes V)(z)\|^2$ averaged over $z$ and the shared choice. Equivalently evaluate the original relative density $h^2$ at two independent draws from $U(z,\cdot)$ with common $z\sim p$, by reversibility. This requires conditional draws and density evaluation. If $h^2\le L_*$, the nonnegative read of mean $T_*$ has second moment at most $L_* T_*$. Chebyshev costs at most $\lceil L_*/(\epsilon^2\zeta)\rceil$ independent trials for relative accuracy $\epsilon$ at failure probability $\zeta$, since $T_*\ge1$. The available $L_*$ can be exponential in the slice volume. Reusing one inner draw can change the mean.

Use [OR263 (1)](orbit263.md) at $j=M$, $8\mid M$, spatial side $2M$ and one fixed physical aspect $M/m\to A_0>0$ on [UV235](outside235.md). For example take $a=M/8-1/2$, $k=1$, the exact row projection and $D=M/8$. A sufficient upper is
$$
                   \operatorname{Tr} C'-1\le 1/9.                  \tag{5}
$$
By (1) and OR263 it would give $\|R_l^n v\|\le e^{-cn/M}\|v\|$ for all sides $l\ge 2M$, integer $n\ge0$ and every vector orthogonal to the Perron vector, with the same constant after arbitrarily long waits. Take the spatial limit first at each cutoff and then the mesh limit with $n=\lfloor mT\rfloor$ on a total translated Gram match including the constant. The resulting factor would be $e^{-cT/A_0}$. A hidden independent bit of ratio $e^{-1/m^2}$ adds at least $1-o(1)$ to the excess lower in (1) regardless of its positive stationary weights. A second unit would give at least one. Dropping either factor from the displays violates the full-kernel premise.

For [LT275 §2](tail275.md)'s actual scalar displays, each real mode has output correlation
$$
 \nu_\omega=\operatorname{sech}(M\omega/2)
       \left[\frac{\cosh((M/2-a)\omega)}{\cosh(M\omega/2)}\right]^4 .
$$
Indeed the correlation to its anchor is $(C_r+C_{r+1})/\sqrt{v C_0}$ in that notation. Independent Gaussian conditional projections square this correlation on each sheet. On the six unit-momentum modes with mass $1/(m\log m)$, $M\omega\to\pi$ so the bracket tends to a number above $.69$ and the first factor to one above $.38$. Even the 21 degree-two Hermite products including centered squares give excess at least $21(.38\cdot .69^4)^2>1/9$ eventually, without a spatial zero mode. This also defeats the test on the even subspace.

For mass $\lambda/m$ with fixed $\lambda>0$, the full trace is $\prod_\omega(1-\nu_\omega)^{-1}$. In one standardized Gaussian coordinate the conditional expectation takes $\exp(tz-t^2/2)$ to $\exp(t\nu_\omega z-t^2\nu_\omega^2/2)$, giving eigenvalues $\nu_\omega^n$ on the Hermite basis. Completeness follows by uniqueness of the Fourier transform of a function times Gaussian measure, since all exponential moments exist by Cauchy. Take tensor products. The log of the product tends to zero in the mesh limit followed by large aspect, since $\nu_\omega\le 2e^{-M\omega/2}$, $M\omega\ge c|i|$ on centered nonzero spatial indices and every fixed mode tends to zero in correlation. Thus (5) passes at sufficiently large fixed aspect.

**Decision.** Prioritize (5) or the sharper power in (1) with $D=a$ for this same deterministic displacement. There is no small-displacement atom. The experiment needs the whole spectrum of the conditional operator or, for (5), an integrated return density. Neither upper has been proved for Wilson. Keep the bounded comparison AB276 available if this stronger tail sensitivity fails. The total interacting construction, unselected simple vacuum and positive physical edge are open. No conclusion is drawn for arbitrary compact simple groups.

## 5. A forward estimate on the actual predictor, without any earlier heat

There is also a way to keep the original, untilted $H,Y$ in (2). For a single anchor write $F=E\langle H(z),Y(y)\rangle$ under the true mixed law. Then
$$
  F\ \ge\ 2(Z_{j+a/2}/Z_j)^2-1,\qquad
  \sum_i w_i\langle u_i,S u_i\rangle\ \ge\ (F_+)^2 .                 \tag{6}
$$
The second inequality follows from row projection and Cauchy. For the first define
$$
 d_{ikl}=Z^{-1/2}\int\phi_i\phi_k\phi_l/g\,d\gamma,\qquad
 e_{ikl}'=Z^{-1/2}\int e_i e_k e_l/f\,dy .
$$
Take a common finite initial segment of the positive spectral list. Inside this segment set
$$
 W_{ikl}=x_i^a(x_k^{j-a}x_l^j+x_l^{j-a}x_k^j)/2,\qquad
 J_{ikl}=x_i^a(x_k x_l)^{j-a/2}.
$$
Then $0\le J\le W$ and $\sum W d^2,\sum W(e')^2\le1$. Indeed use symmetry in $k,l$, bound $x_i^a x_k^{j-a}$ by $(a/j)x_i^j+(1-a/j)x_k^j$, then apply Bessel on the free index. For example summation over $k$ in the first term leaves at most $Z^{-1}\int \sum_{i,l}x_i^j x_l^j\phi_i^2\phi_l^2/g^2\le1$ before its coefficient. Thus
$$
 1+\sum W d e'\ge \tfrac12\sum W(d+e')^2
 \ge \tfrac12\sum J(d+e')^2\ge2\sum J d e'.
$$
All the sums with $d e'$ converge absolutely by the same estimates. In taking the limit one can therefore sum over $i$ first with $k,l$ fixed. This inserts the kernel $A$ from (2), using $PK$ at $r=0$ since $e_k e_l/f$ is invariant. The two test functions of index $i$ are square integrable since $\phi_k/g$ and $e_k/f$ are bounded by $x_k^{-j/2}$. The $W$ sum is $F$ by expanding the long arc and the feature pairing. To justify this last identification, first fix $l$ and take the long-arc sum in second norm against $A$ times bounded functions. Then sum over $l$ using the unit-length fields.

For the $J$ sum insert $A$ first, keeping $k,l$ in a common finite segment. This gives $\int A L_*^2/(Zfg)$ with $L_*=\sum_k x_k^{j-a/2}e_k\otimes\phi_k$ truncated there. As in (2) the result is at least $(\int A L_*/Z)^2$. Now $\int A L_*\to Z_{j+a/2}$. This proves (6) without assuming nonnegativity of fractional kernel powers.

For instance take one fixed symmetric sign with ratio $e^{-1/j^2}$ and $\lfloor 2^{j-1}\rfloor$ further signs with ratio $1/2$, with $j\to\infty$ and $a\sim j/8$. The backward heat ratio $Z_{j-2a}/Z_j$ diverges. The forward ratio tends to $e^{-1/2}$, so (6) alone gives no positive lower in this example. Reducing the multiplicity to $\lfloor 2^j/j\rfloor$ keeps the divergent backward ratio and makes (6) tend to one. This separates the controls but leaves (5) as the primary target.
