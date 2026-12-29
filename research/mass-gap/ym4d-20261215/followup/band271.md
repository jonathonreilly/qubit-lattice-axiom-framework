# AB271. One auxiliary pair retains every Wilson band direction

29 December 2026 UTC. Same-family working proof on [RF271 (1) and §§2–4](frame271.md), [RC270 §§2–3](roots270.md) and the one-step trace Hölder argument in [CP110 §2](period110.md). [Finite checks](band271.py). No empirical or number-theory premise.

## 1. A uniform lower for a single joint constraint

Keep the isotropic four-dimensional pure Wilson SU(2) transfer, parameters, reset coordinates and eligible slots of RF271. Fix **any** mask $A$ on the tested pair from those slots. The auxiliary pair consists of two independent copies of $\sigma=R^M/Z_M$ with one independent fair mask as in RF271. On the tested pair the mean effect of the joint singlet is
$$
 H_A=\int W(g) B_A(g)\,dg,\qquad D=\int W(g)\,dg\asymp V^{-3/2}.
$$
It is positive by partial expectation of the joint projection and $H_A\le D I$ by the unitary norm bound. Write $P_\rho=1_{[\rho,1]}(R)$, $Q_\rho=P_\rho\otimes P_\rho$. For absolute $b,c,C>0$,
$$
 \boxed{\quad c\rho^C D Q_\rho\ \le Q_\rho H_A Q_\rho\le D Q_\rho
       \qquad(e^{-bV}\le\rho\le1).\quad}                             \tag{1}
$$
There is no factor involving dimension, initial overlap or time already waited. The estimate holds also with any untouched reference. In particular it sees a normalized antisymmetric combination of the vacuum and **any** band unit orthogonal to it. The lower is on the compression. It does not assert that $H_A$ preserves the band.

Set $\tau=\sigma\otimes\sigma$, $J$ the tested full swap, $P=\operatorname{Tr}\sigma^2$, $\epsilon=(1-P)/2$. The probability of a negative sign and subsequent joint success is $n_A=\operatorname{Tr}[\tau (I-J)H_A]/2$, since $[\tau,J]=0$. Uniformly over $A$,
$$
 \boxed{\quad c\,\epsilon^C\ \le n_A/D\ \le\epsilon
            \qquad(\epsilon\ge e^{-bV}).\quad}                       \tag{2}
$$
The upper has no threshold. This concerns the whole thermal complement even if many individually tiny levels matter. In the lower, an exponentially tiny exception in $\epsilon$ does not affect a fixed physical test. The constants need not be efficient.

## 2. A common mask gives lower bounds on every required spin

Write $w_A(g)=\operatorname{Tr}\sigma U_A(g)$ and $w=\mathbb E_A w_A$ for an auxiliary mask. The functions are central by global invariance and $0\le w_A\le1$ by positivity of the kernel of $\sigma^{1/2}$ in the overlap formula. Thus RF271 gives
$$
 1-CV\sin^2\theta\le W\le w\le\sqrt W\le e^{-cV\sin^2\theta}.
$$
Use the character expansion $w_A=\sum_l \nu_{A,l}\chi_l/d_l$ with nonnegative weights of sum one. Indeed on each isotypic space the trace functional becomes central by conjugation averaging, and its total mass there is the expectation of that projection. Write $\nu_l=\mathbb E\nu_{A,l}$, $d_l=2l+1$, $l\in\mathbb N_0$. For $1\le L\le b_0\sqrt V$, $b_0>0$ sufficiently small, we claim
$$
 \sum_{4L\le d_l/\sqrt V\le8L}\nu_l\ge c e^{-CL^2},\qquad
 \int W\frac{\chi_j}{d_j}\,dg\ge c V^{-3/2}e^{-CL^2}
                     \quad(0\le j\le L\sqrt V).                     \tag{3}
$$
Only integer spins occur.

With $\operatorname{sinc}x=\sin(x)/x$ extended at zero set
$$
 h(z)=\frac4\pi\int_0^{\pi\sqrt V/2}
 x^2 w(x/\sqrt V)\operatorname{sinc}(x/\sqrt V)
                         \operatorname{sinc}(zx)\,dx .
$$
We use the angular argument for $w$. By the SU(2) character formula and symmetry at $\pi/2$, $h(d_l/\sqrt V)=V^{3/2}\nu_l/d_l^2$. The lower near zero and nonnegativity give $h(0)\ge c_0>0$. It is entire and on $|z|\le32L$ bounded by $C e^{C' L^2}$ using $\sin\theta\ge2\theta/\pi$ on the half interval and $|\operatorname{sinc}(zx)|\le e^{|z|x}$.

Choose $N=\lceil K_0 L^2\rceil$ with an absolute sufficiently large $K_0$. Split $[4L,8L]$ into $N$ equal intervals and retain each middle half. Each contains at least $cL\sqrt V/N$ nodes $d_l/\sqrt V$ if $b_0$ is small. Select the node $y_i$ of minimum $h$ in each. In interpolating $h(0)$ the sum of absolute Lagrange coefficients is at most $C^N$. Indeed $|y_i-y_j|\ge 2L|i-j|/N$, so each coefficient costs at most $(4N)^{N-1}/[(i-1)!(N-i)!]$. The error from the circle $|z|=32L$ is at most
$$
 C e^{C' L^2}(8/24)^N<c_0/2 ,
$$
by integrating $h(z)\prod_i(-y_i)/(z\prod_i(z-y_i))$ with the Cauchy normalization and summing residues. Consequently some selected minimum is at least $c e^{-CL^2}$. Summing over all nodes in that middle half, with $d_l^2/V^{3/2}\ge16 L^2/\sqrt V$, proves the first bound. A bound at one node alone would lose a power of volume.

For the second bound use $\chi_l\chi_r=\sum_{j=|l-r|}^{l+r}\chi_j$, which also follows by multiplying the finite geometric series on a maximal torus. Hence
$$
 \int W\,\chi_j/d_j
 =\sum_{|l-r|\le j\le l+r}
         \frac{\mathbb E_A[\nu_{A,l}\nu_{A,r}]}{d_l d_r d_j}.
$$
Partition the indicated interval of $l$ in (3) into groups of $j+1$ consecutive integers, allowing a shorter last group. Every within-group pair contributes since $l+r\ge j$. The group count is at most $CL\sqrt V/(j+1)$. The sum of expected squared group masses is at least the square of their total mean divided by this count by Cauchy. Use $d_l,d_r\le8L\sqrt V$ and $d_j\le2(j+1)$, absorbing $L^{-3}$ into the exponential. This proves (3) for the actual **same-mask** weights. No independence of the two spin labels after averaging the mask is used.

## 3. Analytic bounds on the normalized kernel

For a fixed unit imaginary quaternion let $U_A(z)$ denote the rotation by $\exp(z\mathbf n)$ continued analytically on kernels. For real $t$, $|t|\le c_1$,
$$
 \|U_A(it)R\|\le C e^{C Vt^2},\qquad
 \|U_A(it)\sigma^{1/2}\|_{\rm HS}^2\le e^{C Vt^2}.                     \tag{4}
$$
These bounds have no factor $e^{CV}$ on the main term. They refer only to the smoothed vectors, without a bounded analytic action on arbitrary $L^2$ functions.

Write $S_0$ for the raw one-step action including temporal faces and both spatial halves. At imaginary angle $it$ the real part of the deformed action on the first row is at least $(1-Ct^2)S_0$. To verify it, use the complex bilinear chord and polynomial inverse on unit quaternions as in RC270 §3. Derivatives of order one and two of each moved increment are bounded by $C|1-Y_i|$ on a fixed complex disk, since the constant part commutes. Differentiating the bounded-length reset products in RF271 §2 gives the same type of bound by the sum of these chords. For each affected face its complex chord from identity is bounded by its original chord plus $C_K$ times that sum. The second derivative of its squared bilinear chord is therefore bounded by $C_K$ times the original squared chord and the squared chords of these increments. They are vertical spatial faces, each used only boundedly often. Both endpoint layers $0,s-1$ of each column are fixed by the reset rule, so the reconstruction of winding links introduces no further propagation. The first derivative at zero is real before multiplication by $it$. This proves the real-part estimate.

On $S_0\le HV$ the absolute deformed kernel after temporal integration is bounded pointwise by $e^{CHVt^2}R$. Positivity gives the same operator bound. On the complement take $c_1$ small and pay $e^{-HV/4}$ times the raw transfer at $\beta/2$ divided by the original norm. The Hilbert–Schmidt norm of this latter quotient is at most $e^{CV}\beta^{9/2}$ by integrating a temporal tree, using the Perron lower and integrating each retained spatial weight by RC270 (2). Thus a large fixed $H$ suffices, using $\log\beta\le V$. This gives the first part of (4).

For the second part join the two half arcs of the squared kernel. Taking absolute values before the integrals costs at most $\mathbb E_M e^{Ct^2(S_0+S_{M-1})}$ on the ordinary thermal circle, with those two steps incident to the moved row. Cauchy and translation reduce this to $\mathbb E_M e^{2Ct^2 S_0}$. At exponent $1/2$ Schatten Hölder bounds the latter type of expectation by $(I_M(\beta/2)/I_M(\beta))^{1/M}$, with $I_M$ the raw partition. Indeed changing just one full step changes both half weights on that step, and the trace is $\operatorname{Tr}T_{\beta/2}T_\beta^{M-1}$. The four-dimensional tree bound of RF271 §4 gives $e^{CV}$ for the root. Interpolate with exponent zero to prove (4).

To justify the spectral use of (4), take the Fourier coefficients of the periodic real rotation on any kernel column. The holomorphic continuation of that column on a strip multiplies the coefficient of frequency $d$ by $e^{-td}$, by shifting the contour. Compact links and finite action at fixed cutoff bound the continued kernels on every fixed compact strip. The same argument applies after integration against an $L^2$ input and to Hilbert–Schmidt kernels. Parseval and both signs of $t$ now give exponential moment control without any domain assumption on the unsmoothed input.

## 4. Tails, the antisymmetric part and the physical test

The isotypic projections $E_j^A$ for $g\mapsto B_A(g)$ diagonalize $H_A$ with eigenvalues $\int W\chi_j/d_j$ by centrality. For $1\le L\le b_0\sqrt V$,
$$
 \sum_{j>L\sqrt V}\|E_j^A v\|^2\le C\rho^{-4} e^{-cL^2}
     \quad(v\in Q_\rho,\ \|v\|=1),\qquad
 \sum_{j>L\sqrt V}\operatorname{Tr}\tau E_j^A\le C e^{-cL^2}.        \tag{5}
$$
Here $v\in Q_\rho$ means in its range. For real angles on these inputs $B_A$ acts as $U_A^*\otimes U_A$, since $U_{A^c}=U_A^*U$ and the first member is invariant. This gives exactly the same axial Fourier components on $v$ or $\sigma^{1/2}\otimes\sigma^{1/2}$. Write $v=(R\otimes R)f$ with $\|f\|\le\rho^{-2}$. Apply (4) with opposite imaginary angles, square the norm and use $|t|=\eta L/\sqrt V$ with $\eta$ sufficiently small. The probability of absolute frequency above $L\sqrt V$ is bounded by the right side of (5), uniformly in the axis. Average over axes. In spin $j$ the weights $-2j,-2j+2,\ldots,2j$ are then uniform by conjugation averaging, and an absolute fraction exceed $L\sqrt V$ in magnitude if $j>L\sqrt V$. This proves (5), with adjusted constants.

For (1) choose $L^2=C_0(1+\log(1/\rho))$ so the first tail is below $1/2$. For (2) use the positive unnormalized density $\tau(I-J)/2\le\tau$ of trace $\epsilon$. Choose $L^2=C_0(1+\log(1/\epsilon))$ so the second tail is below $\epsilon/2$. Both choices fit the allowed range by decreasing $b$ and taking sufficiently large sides. Apply (3), sum the retained positive weights, and use $D\asymp V^{-3/2}$. The upper follows from $H_A\le D I$. This proves both claims.

For a fixed $\rho>0$, a single eigenvector of ratio $r\ge\rho$ orthogonal to the Perron unit contributes at least $c\rho^C D\,r^M/Z_M^2$ to $n_A$ through its normalized antisymmetric pairing with that unit. This estimate has no stationary rarity factor. It alone would be inadequate if $Z_M$ were large, which is why (2) uses the full negative part. At $s=2M$, $8\mid M$, $M/m\to A_0>0$ on [UV235](outside235.md), it suffices that $n_A/D$ tend to zero or have limsup strictly below the positive constant $c(9/100)^C$ of (2). Then $\liminf P>41/50$ and [OR263 (1)](orbit263.md) gives the all-wait assertion on its inputs. For finitely many gapped independent extra bits their negative contributions can instead be made arbitrarily small by increasing the fixed aspect. A static or arbitrarily slow hidden sign, or the six oscillator comparison of RF271 §5, keeps $\epsilon$ away from zero. They violate the small negative probability criterion even if their coordinates are never masked. For a product extension the angular moments in (5) for the thermal state are unchanged.

The ideal success and sign measurements and their sample assumptions are those of RF271 §5 with $k=1$. The analytic continuation probes a common axis, and the tensor product used in (4)–(5) takes two opposite imaginary shifts on that same axis. No new physical copies are obtained by varying the probe. For a mask with no selected slots $H_A$ acts as $D I$ on invariant inputs and $n_A=D\epsilon$ exactly. Thus optimizing the acceptance alone cannot give the absolute upper.

**Decision.** This removes the large auxiliary family for detection and the concern that the one projected observation might miss a normalized rare band direction. It gives a lower on negative outcomes. The required **upper** must use temporal dynamics. Seek it for the full positive-density mask with one auxiliary pair, or use [DC271 (1)](critic271.md) on the two actual crossings. The physical heat, interacting total matching, unselected vacuum and gap remain open.
