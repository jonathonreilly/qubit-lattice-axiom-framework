# Row 2312 · Wilson wall running

Pinned source `f4e2ffe6073d91725e02ced87e06dc52772c7bc4`. The calculations and local source links use this pin. Two subsequently completed checks of row 2298 are identified by their own revisions below.

## GUIDE criteria recorded before inspecting computations

PROPOSED MECHANISM (GUESSED). Take the difference of the wall responses at two sizes. Match its fixed-volume weak-coupling limit, then integrate its *bare-coupling derivative* back from infinity. In this derivative, connected correlations can cancel contributions proportional to the volume. The issue is whether that cancellation is uniform in the size.

GUIDE (predeclared). Compute the quadratic fluctuation response about the linear Cartan wall without inserting a beta-function coefficient. Use successive small, equal-aspect slabs, initially sides 4, 8 and 16. Record the signed difference divided by the natural logarithm of the size ratio. Test whether it is positive and moves toward, or already lies near, the proposed four-dimensional coefficient. A persistent wrong sign or a factor-of-two mismatch calls the matching into question. Repeat the quadratic calculation for a neutral, abelian fluctuation. A persistent positive logarithmic slope there falsifies the color explanation. Check the classical response separately in dimensions four and five. A size-independent five-dimensional response would falsify the normalization. These tests diagnose the proposed matching only. No finite sample establishes uniformity of the interacting derivative. At the error-estimate stage, retain the first inequality for which the Wilson measure supplies no bound.

## GUIDE results and normalizations

**CHECKED by the author, floating-point GUIDE.** The two columns give the curvature loss divided by $\log 2$ on cubes. The extra doublings at 32 and 64 test the trend seen on the three predeclared sizes.

| Sides | SU(2), quadratic Wilson response | Compact U(1), quadratic Wilson response |
|---|---:|---:|
| 4 to 8 | 0.68567343 | 0.01287798 |
| 8 to 16 | 0.45087191 | 0.00645523 |
| 16 to 32 | 0.39998665 | 0.00322150 |
| 32 to 64 | 0.38347500 | 0.00161028 |

The SU(2) slope is positive and moves toward $g_1=0.37151101$. The abelian slope decreases by roughly a factor of two per doubling. Two implementations, a midpoint background-gauge resolvent with the ghost determinant and a temporal-gauge physical Hessian, agreed through side 16 to $4.4\,10^{-13}$ in the curvatures. Both include the physical zero-momentum sector. The comparison is between Gaussian calculations. The interacting derivative has yet to pass a uniform test. The run used inherited niceness 15, one BLAS/OpenMP thread and under 70 MB peak RSS including the additional compact-chain check. [GUIDE driver](../ym4d-cmtel-wallrunning/guide.py ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtel-wallrunning/guide.py") · [Complete output](../ym4d-cmtel-wallrunning/guide.out ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtel-wallrunning/guide.out") · [Background-gauge sum](../ym4d-cmte-slabkernel/gauge_trace.py ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmte-slabkernel/gauge_trace.py") · [Temporal-gauge sum](../ym4d-cmte-slabkernel/modes.py ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmte-slabkernel/modes.py")

**PROVED (classical normalization and C2).** Take a periodic spatial $(d-1)$-torus of side $s$ and height $s$ in time. Write $T=i\sigma_3$, of unit length in the imaginary quaternions. Set the temporal links to one and the spatial direction-1 link at time $t$ to $\exp(t\alpha T/s^2)$, for $0\le t\le s$. Exactly $s^d$ electric plaquettes carry angle $\alpha/s^2$. All other plaquettes have zero action. The resulting classical action is $b s^d[1-\cos(\alpha/s^2)]$ at bare coefficient $b$. To see that its quadratic coefficient is the *minimum*, linearize at a flat field, remove the temporal links by parallel transport from the moving wall, and call the resulting spatial fluctuation $Y_i(t,x)$. The bottom field at first order is a periodic gradient. For each $i$, the sum over $t,x$ of $Y_i(t+1,x)-Y_i(t,x)$ is therefore $s^{d-1}\delta_{i1}\alpha T/s$. Cauchy–Schwarz on the $s^d$ electric plaquettes in direction 1 gives half the square of that sum divided by $s^d$ as a lower bound on the quadratic action divided by $b$. The interpolation attains it and its spatial curls vanish. Thus $H^{\rm tree}_b(s)=b s^{d-4}$. In four dimensions the tree difference cancels. In five it is $b(p-q)<0$. The GUIDE's direct cosine check gives $H^{\rm tree}/b=1,1,1$ and $4,8,16$, respectively, at the stated resolution. The normalization uses the *total* top holonomy angle $\alpha$. [Wall definition, row 2298, lines 224–239](cmtek-crossover-openai.md#L224 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtek-crossover-openai.md:224")

**CITED (Gaussian coefficient and C1).** Write $F(s)=F_s(s)$. Row 2212 obtains

$$
 |F(s)+g_1\log s|\le C_{\rm W}.
 \tag{1}
$$

In its mode calculation the coefficient of the radial logarithm comes from the two adjoint charges $+2,-2$ under $T$. On the bulk momentum annulus the singular integrand per charge $Q$ is $-Q^2(|k|^{-3}-k_1^2/(4|k|^5))$. Coordinate symmetry supplies the angular factor $1-1/12$ and the radial measure contributes $1/(2\pi^2)$. For compact U(1) the adjoint charge vanishes. The remaining Wilson cosine contact is bounded uniformly. If $A$ is the rooted Maxwell precision and $E_{01}$ its direction-1 electric part, the abelian Gaussian correction is $-\operatorname{Tr}(A^{-1}E_{01})/(2s^4)$. Indeed only the coefficient of this quadratic term acquires $\cos(\alpha/s^2)$, and $0\le E_{01}\le A$ bounds the trace by the number of free coordinates. For Gaussian Maxwell theory translation by the harmonic interpolation makes the fluctuation integral independent of $\alpha$, giving exactly $H_b(s)=b$. C1 loses the charged term that supplies the positive logarithm. For C2 the tree part of the coupling derivative is $s$, so the two sides retain the uncancelled tree difference $b(p-q)$. [Row 2212, lines 37–50, 107–116 and 146–177](cmte-slabkernel-astra62.md#L107 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-slabkernel-astra62.md:107")

## An interacting decrement on a larger polynomial range

**PROVED by the author using the CITED Gaussian rate (1).** For cube side $s\ge2$, put $L_b=\log(2+b)$. The uniform comparison is

$$
        b\to\infty,\qquad s^{15}L_b^3/b\to0
        \quad\Longrightarrow\quad H_b(s)=b+F(s)+o(1).
 \tag{2}
$$

In particular let $p=\lfloor\beta^{1/30}\rfloor$ and

$$
              r=\left\lfloor(\beta/L_\beta^4)^{1/15}\right\rfloor .
$$

Then at the **same** Wilson coupling $\beta$,

$$
       H_\beta(p)-H_\beta(r)=g_1\log(r/p)+O(1).
       \tag{3}
$$

Since $\log(r/p)\to\infty$, (3) implies the requested rate $(g_1+\kappa)/2$ between these endpoints for all sufficiently large $\beta$. The upper endpoint in (3) is polynomial. For comparison, the condition of row 2268 on a cube is $s^7 L_b=o(b^{1/3})$. The improvement comes from cancelling the odd cubic before multiplying the density error by the size of the observable. [Earlier range, row 2268, lines 27–49 and 78–107](cmtei-scalereach-astra62.md#L27 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-scalereach-astra62.md:27") · [Strict slope comparison, row 2298, lines 73–76](cmtek-crossover-openai.md#L73 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtek-crossover-openai.md:73")

**Proof.** Use a temporal frame attached to the moving wall. Multiplying sequentially by the time-line frame removes the temporal links by Haar invariance. The far wall becomes $w_xw_{x+i}^{-1}$. Its common right factor drops out, leaving independent Haar volume for $w_x,\ x\ne o$, with $w_o=1$, and the interior links. In the per-link source $\theta=\alpha/s$, translate each interior direction-1 link on its right by $\exp(t\theta T/s)$. This also preserves Haar volume. Let $S_\theta$ be the dimensionless action in these coordinates, $S=S_0$, $J=-b\partial_\theta S_\theta|_0$, $K=b\partial_\theta^2 S_\theta|_0$. Conjugation sending $T$ to $-T$ gives $\mathbb E_b J=0$. Thus $H_b(s)=s^{-2}\mathbb E_b(K-J^2)$ and $K(0)=b s^2$. The flat point in these coordinates is stationary for every sufficiently small $\theta$. Magnetic forces vanish since the background magnetic plaquettes are trivial. The electric forces on an interior link cancel between its two adjacent times. The far-wall force paired against a variation is proportional to a spatial sum of a periodic difference. It follows that $J$ and $K-K(0)$ start at quadratic order in the independent coordinates. [Physical temporal frame, row 2212, lines 7–32](cmte-slabkernel-astra62.md#L7 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-slabkernel-astra62.md:7")

Write $\xi=(u,\phi)$ for principal Lie logarithms of interior links and rooted far-wall variables. Put $S_2=E^2/2$, where $S_2$ is the Taylor quadratic of $S$, and let $G$ be the centered Gaussian with density proportional to $\exp(-bE^2/2)$. Let $Q_J,Q_K$ denote the homogeneous quadratic terms of $J,K-K(0)$. There are $O(M)$ group slots and plaquettes, $M=s^4$. Constants below are independent of the side and the coupling.

1. **Local moments and the domain of comparison.** In the linearized electric energy, summing a time column from the flat top gives $\|u\|_\infty\le C\sqrt{s}\,E$, $\|u\|_2\le CsE$ and $\|\nabla\phi\|_2\le C\sqrt{s}\,E$. On the spatial three-torus the point difference from the root is bounded by $C\|\nabla\phi\|_2$. In Fourier space the squared constant is bounded by $4s^{-3}\sum_{k\ne0}[\sum_i4\sin^2(k_i/2)]^{-1}$. Grouping folded integer frequencies into shells gives a uniform bound since a shell of radius $j$ contains $O(j^2)$ frequencies and the inverse on it is $O(s^2/j^2)$. The rooted quadratic form is positive definite. The evaluation norm of each slot against $E$ is $O(\sqrt{s})$, so every slot has Gaussian $L^m$ norm at most $C_m\sqrt{s/b}$ for fixed finite $m$. [Row 2268, lines 53–64](cmtei-scalereach-astra62.md#L53 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-scalereach-astra62.md:53")

   Work on the symmetric ellipsoid $\mathcal B=\{E\le R\}$, $R=D\sqrt{M L_b/b}$. It lies in a fixed small principal chart by (2). On that chart the vector of plaquette chords differs from its linearization in $\ell^2$ by at most $C\|\xi\|_\infty(\|u\|_2+\|\nabla\phi\|_2)$. For an interior word this follows by Taylor expansion and bounded incidence. At the far wall, expand $(e^{\phi_x}-e^{\phi_y})e^{-\phi_y}$. Its nonlinear part is $O(\|\phi\|_\infty|\phi_x-\phi_y|)$. Hence $|S-S_2|\le C s^{3/2}E^3$ on $\mathcal B$, using $s^{3/2}R=o(1)$. Conversely $S\le cR^2$ puts a group configuration in $\mathcal B$ for a small fixed $c>0$. For this direction telescope **group chords** from the flat top, giving $\|U-1\|_\infty\le C\sqrt{s S}$, $\|U-1\|_2\le Cs\sqrt S$ for interior links and $\|\nabla w\|_2\le C\sqrt{s S}$. Apply the spatial point-difference bound to the four real components of $w$. All logs are now small, with $\|\nabla\phi\|_2\le C\sqrt{s S}$ by local Lipschitz continuity. The same chord expansion gives $E\le\sqrt{2S}+C s^{3/2}S$, proving the inclusion. [Row 2268, lines 66–82](cmtei-scalereach-astra62.md#L66 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-scalereach-astra62.md:66")

   The Wilson partition at zero source is at least $\exp(-C M L_b)$ by restricting each free Haar slot to a ball of radius $b^{-1/2}$. Therefore $\mathbb P_b(\mathcal B^c)\le\exp(C M L_b-c b R^2)$. The Gaussian tail obeys the same form by the exponential moment of $bE^2$, a chi-square variable with $O(M)$ degrees of freedom. With $D$ sufficiently large both tails are $O(b^{-A})$ for any fixed prescribed $A$. On the group, $|J|+|K|\le CbM$ by bounded word length and source speeds. Gaussian quadratics have polynomially bounded fixed moments by the slot estimate. Since (2) implies $s\le b$ eventually, these tails contribute $o(1)$ even to the normalized squared score.

2. **Cancel the odd part of the density before paying for the observable.** On $\mathcal B$ let

   $$
   d(\xi)=-b(S-S_2)+\log j(\xi),\qquad
   j(\xi)=\prod_\ell(\sin|\xi_\ell|/|\xi_\ell|)^2.
   $$

   Constant volume factors cancel when conditioning. The deterministic smallness needed below is just

   $$
   \sup_{\mathcal B}|d|\le C\{b s^{3/2}R^3+Ms R^2\}=o(1).
   \tag{4}
   $$

   Indeed the first term is $C_D(s^{15}L_b^3/b)^{1/2}$ and the second is $C_Ds^9L_b/b$. In the Haar term we used only the number of slots and their maximum on the ellipsoid.

   Let $S_3$ be the homogeneous cubic Taylor term of $S$. The derivatives of a word of bounded length in its incident slots are uniformly bounded on the chart. By the one-slot Gaussian moment bound, the triangle inequality over $O(M)$ words, and Hölder on their boundedly many slots, for $m=2,4$,

   $$
   \|b S_3\|_{G,m}\le C_m s^{11/2}/\sqrt b,\qquad
   \|(d+b S_3)\mathbf1_{\mathcal B}\|_{G,m}\le C_m s^6/b .
   \tag{5}
   $$

   The first bound is $C_m b M(s/b)^{3/2}$. The fourth-order Taylor remainder costs $C_m b M(s/b)^2$, and the log Haar density costs $C_m M s/b$. These estimates do not assume independence of adjacent links.

   Set $w_{\rm e}(\xi)=[e^{d(\xi)}+e^{d(-\xi)}]/2$ on $\mathcal B$. The cubic drops out of the linear part of this average. The nonlinear remainder of $e^d$ is bounded by $C d^2$ by (4). Equation (5) gives

   $$
            \|(w_{\rm e}-1)\mathbf1_{\mathcal B}\|_{G,2}
                  \le C s^{11}/b .
   \tag{6}
   $$

   Here $(s^6/b)^2\le s^{11}/b$ since $s\le b$. For every even $P$, write its conditional Wilson mean as $\mathbb E_G[P w_{\rm e}\mid\mathcal B]/\mathbb E_G[w_{\rm e}\mid\mathcal B]$. The denominator tends to one by (4). Centering $P$ at its conditional Gaussian mean and applying Cauchy–Schwarz bounds the difference of conditional means by $C\|P\|_{G,2}s^{11}/b$. This use of (6) is what improves the polynomial exponent.

3. **Insert the stiffness.** Use $P=Q_K-Q_J^2$, which is even. The local quadratic estimate gives $\|Q_K\|_{G,2}\le CbM(s/b)=Cs^5$. The quadratic score has zero mean, and

   $$
      s^{-2}\mathbb E_G(Q_K-Q_J^2)=F(s).
   $$

   This identity follows from differentiating the normal Gaussian determinant, or directly from $A^{-1}\partial_\theta^2 A$ and $(A^{-1}\partial_\theta A)^2$, with $A$ the flat precision before the factor $b$. Together with (1) it gives $\|Q_J\|_{G,2}^2\le C s^5$. For a centered Gaussian quadratic, the fourth moment norm is bounded by a universal multiple of the second moment norm. Indeed diagonalization writes it as a sum of independent $\lambda_i(Z_i^2-1)$. Only single fourth moments and products of two variances survive on expanding the fourth power, giving $C(\sum\lambda_i^2)^2$. Thus $s^{-2}\|P\|_{G,2}\le Cs^3$, and (6) costs $C s^{14}/b$ in $H$. [Gaussian insertion identity, row 2212, lines 39–50](cmte-slabkernel-astra62.md#L39 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-slabkernel-astra62.md:39")

   The score moment bound also has a check independent of the coefficient in (1). Work at one spatial momentum in Gaussian coordinates of unit precision (absorb the factor $b$ in the field). Let $Y$ evaluate the time-indexed spatial link variations there. Their top values vanish. The time-difference part of the energy gives each point evaluation norm at most $\sqrt{s}$, hence $\|Y\|_{\rm HS}\le Cs$ summed over times and the fixed number of components. The curl evaluation has operator norm at most one because its square is in the energy. The magnetic derivative of the quadratic action pairs this curl with a bounded operator times $Y$, costing at most $Cs$ in Hilbert–Schmidt norm. The electric bracket pairs adjacent $Y$'s with coefficient $O(1/s)$, costing $\|Y\|_{\rm HS}^2 O(1/s)\le Cs$. At the far wall the remaining bracket is proportional to $s^{-1}\sum_x(\operatorname{ad}T\,\phi_x,\phi_{x+e_1})$. Adding a constant to $\phi$ leaves the sum unchanged by skew symmetry and periodicity, so use the mean-zero section for these modes. If $u(k)=\sum_i|e^{ik_i}-1|^2$, the wall covariance in unit coupling is $s/u(k)$ by the linear wall interpolation used in (11). Skew symmetry supplies $|\sin k_1|$ in the bracket, giving the bound $C/\sqrt{u(k)}$ for $k\ne0$. The wall mode at $k=0$ is absent. Summing the squared bounds over momenta therefore costs at most $C(s^5+\sum_{k\ne0}1/u(k))\le Cs^5$ by the shell bound in part 1. Wick contraction gives $\mathbb E_G Q_J^2\le Cs^5$. This proves the moment estimate needed in (2) without assuming the value of $g_1$. [Quadratic source insertions, row 2212, lines 21–38](cmte-slabkernel-astra62.md#L21 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-slabkernel-astra62.md:21") · [Mode norm calculation, row 2268, lines 93–97](cmtei-scalereach-astra62.md#L93 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-scalereach-astra62.md:93")

   It remains to replace the actual source insertions. Their third derivatives per word are bounded by $Cb$ for the per-link twist and all lift speeds are at most one. As in (5),

   $$
   \|(J-Q_J)\mathbf1_{\mathcal B}\|_{G,2}
    +\|(K-K(0)-Q_K)\mathbf1_{\mathcal B}\|_{G,2}
      \le C s^{11/2}/\sqrt b .
   $$

   By (4) these bounds also hold, up to an absolute factor, under the conditional Wilson measure on $\mathcal B$, since $\mathbb P_G(\mathcal B)\to1$. Cauchy–Schwarz on $(J-Q_J)(2Q_J+J-Q_J)$, followed by the normalization $s^{-2}$, costs $C(s^6/\sqrt b+s^9/b)$ including the contact replacement. Subtract $K(0)$ exactly. Combining the tail bound with (6) gives

   $$
    |H_b(s)-b-F(s)|\le C(s^{14}/b+s^6/\sqrt b+s^9/b)+o(1)
   $$

   under (2). Every term tends to zero. Both $p$ and $r$ satisfy (2). Their difference and (1) give (3). The rounding changes each logarithmic length by $o(1)$. $\square$

## Integrating the coupling derivative on the cube

**PROVED (exact Wilson identity at every finite side and coupling).** Keep $s$ fixed when differentiating $b$. For the **total angle**, set $a=\partial_\alpha S_{\alpha/s}|_0$ and $c=\partial_\alpha^2 S_{\alpha/s}|_0$, in the same harmonic lift. Then $a(\mathrm{flat})=0$, $c(\mathrm{flat})=1$, and

$$
 H_b(s)=b\langle c\rangle_b-b^2\langle a^2\rangle_b.
$$

Compactness justifies differentiating the integrals. Since $\partial_b\langle f\rangle_b=-\operatorname{Cov}_b(f,S)$ for $b$-independent $f$,

$$
 \partial_b H_b(s)-1=\langle c-1\rangle_b-b\,\operatorname{Cov}_b(c,S)
                  -2b\langle a^2\rangle_b+b^2\operatorname{Cov}_b(a^2,S).
 \tag{7}
$$

An exact integration by parts removes the Gaussian terms in (7) before estimating the remainder. On every free group slot write $\rho_\ell=d(1,U_\ell)$ and define

$$
 X=\tfrac12\sum_\ell\sin\rho_\ell\,\partial_{\rho_\ell},\qquad
 W_b=b(S-XS)+\operatorname{div}X-(\operatorname{div}X)(\mathrm{flat}).
$$

The divergence uses product Haar volume. Each summand is minus one half of the gradient of the real quaternion coordinate, so $X$ is smooth at both poles. The radial volume is proportional to $\sin^2\rho\,d\rho\,d\Omega$, giving $\operatorname{div}X=\tfrac32\sum_\ell\cos\rho_\ell$. Integrating the divergence of $f e^{-bS}X$, first for $f$ and then for $1$, gives

$$
       b\,\operatorname{Cov}_b(f,S)=\langle Xf\rangle_b
                                      +\operatorname{Cov}_b(f,W_b).
$$

Consequently $\partial_bH_b(s)-1=\mathcal I_s(b)$, with the following expression under the zero-source Wilson law.

$$
 \boxed{\displaystyle
 \mathcal I_s(b)=
   \big\langle c-1-Xc+2b\,a(Xa-a)\big\rangle_b
             +\operatorname{Cov}_b\big(b a^2-c,\,W_b\big).}
 \tag{8}
$$

The factor $1/2$ in $X$ matters. In tangent coordinates its linear part is one half of the Euler vector field. For a homogeneous quadratic $S_2$, it gives $XS_2=S_2$ to second order. The same cancellation holds for the quadratic parts of $a$ and $c-1$. Equation (8) includes the Haar divergence and all the plaquettes in the energy insertion.

**PROVED (fixed-side size of the remainder).** For each fixed $s$, $|\mathcal I_s(b)|\le C_s/b^2$ at large $b$. After rooting, zero action forces every spatial link down each temporal column to equal its flat top, then all $w_x=w_o$. Compactness gives a positive energy gap outside any fixed neighborhood of that point. Inside, the positive Hessian bounds $S$ from below by a fixed multiple of $|\xi|^2$. Write $y=\sqrt b\,\xi$. On $|y|\le b^{1/12}$ the density relative to its unnormalized Gaussian is $1-b^{-1/2}S_3(y)+O_s(b^{-1}P(|y|))$, with $P$ a fixed polynomial. Taylor expansion of the words, even Haar factor and exponential is uniform to this order because $b^{-1/2}|y|^3=o(1)$ on the ball. All fixed polynomial moments of the excluded part are exponentially small in a positive power of $b$, by the preceding lower bounds and the fixed-dimensional Gaussian normalization. Normalizing therefore changes the integrated expansion only at order $b^{-1}$.

The first expectation in (8) has leading term $b^{-3/2}$ times an odd polynomial (cubic from the contact, quintic from the score product). Its remaining terms are $O_s(b^{-2})$ in Gaussian $L^1$ on the ball, by the same Taylor bounds. In the covariance, the irrelevant constant in $ba^2-c$ is $-1$. Its first nonconstant term is $b^{-1}$ times an even polynomial, with $O_s(b^{-3/2})$ remainder in $L^2$. The first term of $W_b$ is $b^{-1/2}$ times an odd cubic, with $O_s(b^{-1})$ remainder in $L^2$. The Gaussian expectation and covariance at order $b^{-3/2}$ vanish. The density correction costs another $b^{-1/2}$. For fixed $s$ this decay justifies integration from infinity with the limit in (2). The finite matching coupling below avoids an exchange of the side and coupling limits.

**GUESSED (first unproved estimate for the superpolynomial carry).** For some finite $C,\beta_0$ and every $\beta\ge\beta_0$, set $s=q=\lceil e^{\sqrt\beta}\rceil$. I could not prove the one-sided bound

$$
 \boxed{\qquad \mathcal I_s(b)\ \ge\ -\frac{C(1+\log s)^2}{b^2}
       \quad\text{for every real } b\in[\beta,s^{16}].\qquad}
 \tag{9}
$$

This is a pointwise estimate on a mixed action and wall response, stronger than the single endpoint inequality (14). Row 2294 controls a different reduction, a stencil-corrected current variance at **fixed heights 2 and 128**. Its identity supplies no size estimate for the energy insertion $W_b$ on these growing cubes. [Row 2294, lines 66–83](cmtej-signed-stiffness.md#L66 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-signed-stiffness.md:66")

**PROVED (sufficiency of (9), including C3).** Let $B=s^{16}$. At $b=B$ the *same cube* satisfies (2) because $s^{15}L_B^3/B\to0$. At the bare coupling $\beta$ the lower side $p$ also satisfies (2). Write $R_b(t)=H_b(t)-b-F(t)$. With $s=q$, integration of (8) gives the exact identity

$$
 H_\beta(p)-H_\beta(q)
     =F(p)-F(q)+R_\beta(p)-R_B(q)+\int_\beta^{B}\mathcal I_q(b)\,db .
 \tag{10}
$$

Equation (2) pays the two endpoint errors, $R_\beta(p)-R_B(q)=o(1)$. Both curvatures on the left have the calibrated coupling. With $L=\log(q/p)$ and $c_*=(g_1+\kappa)/2$, the exact condition $\int_\beta^B\mathcal I_q(b)\,db\ge c_*L-F(p)+F(q)-R_\beta(p)+R_B(q)$ simply restates (14). Estimate (9) instead constrains the insertion at each intermediate coupling.

Under (9), $\int_\beta^B\max(0,-\mathcal I_q(b))\,db\le C(1+\log q)^2/\beta=O(1)$. Equivalently, the negative allowance on each coupling interval $[2^j\beta,2^{j+1}\beta]$, truncated at $B$, is at most $C(1+\log q)^2/(2^j\beta)$. These allowances sum geometrically. The two Gaussian shape errors from (1) cost at most $2C_{\rm W}$ in (10). Since $\log(q/p)=\sqrt\beta-(\log\beta)/30+o(1)$, the total cost is eventually below $\delta\log(q/p)$, $\delta=(g_1-\kappa)/2$, whose GUIDE value is $0.00541862$. In particular, (9) would give $H_\beta(q)\le\beta+F(q)+O(1)$, stronger than the sufficient one-sided error $o(\sqrt\beta)$ at that endpoint. Assigning an unspecified bounded error to every spatial doubling would leave an uncontrolled multiple of $\log(q/p)$.

**PROVED (budget on a slower superpolynomial interval).** Let $u=\lceil\exp(L_\beta^2)\rceil$, which grows faster than $\beta^A$ for every fixed $A$. The same identity with $s=u,\ B=u^{16}$ would suffice even if the exponent 2 in the log numerator of (9) were an arbitrary fixed $m>0$. The integrated error would then be at most $C(1+\log u)^m/\beta=o(1)$. The fixed-side proof gives a side-dependent constant and onset, so a uniform bound of even this weaker kind on $[\beta,u^{16}]$ remains open.

**PROVED (a failed estimate for the attempted proof of (9)).** The comparison of the exact even density with a single Gaussian that worked in (6) cannot be extended in total variation to the upper cube at $b=\beta$. In the rooted temporal frame, the Gaussian color coordinate of the far-wall spin one spatial step from $o$ has variance

$$
 \sigma^2=\frac{s}{b s^3}\sum_{k\ne0}
       \frac{|e^{ik_1}-1|^2}{\sum_i|e^{ik_i}-1|^2}
       =\frac{s}{3b}(1-s^{-3}).
$$

To obtain this, linearly interpolate the wall gradient in time. Its energy is $\|\nabla\phi\|_2^2/(2s)$ and it is orthogonal to interior variations vanishing at the ends. Rooting the translation of $\phi$ takes a difference. The three sums over directions agree and add to $s^3-1$. The principal-log coordinate of the compact configuration has absolute value at most $\pi$ almost surely. For the **even event** $\mathcal E=\{|\phi_{o+e_1}^{(3)}|\le\pi\}$, the Gaussian maximum density gives

$$
 \mu_b(\mathcal E)-G_b(\mathcal E)\ge 1-\sqrt{2\pi}/\sigma .
 \tag{11}
$$

Thus even the estimate $\sup_{\mathcal E=-\mathcal E}|\mu_\beta(\mathcal E)-G_\beta(\mathcal E)|\le 1/2$ is false for these two coordinate laws at $s=q$ for all sufficiently large $\beta$. In the supremum the symmetry is inversion of the tangent coordinates. This is a counterexample to a comparison premise. The sign of the Wilson mixed covariance in (8) remains undetermined. [Row 2298, lines 255–261](cmtek-crossover-openai.md#L255 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtek-crossover-openai.md:255")

### Additional check of the compact integration by parts

**ARGUED (diagnostic specified after deriving (8), before running it).** Test the Haar divergence and the sign of the mixed covariance by integrating one SU(2) link between two equal Wilson time steps. Compare radial quadrature of the right side of (8), with the chain's classical coefficient $1/2$, against a derivative of the closed one-link partition using modified Bessel functions. An absolute discrepancy above $10^{-9}$ at $b=2,8,32,128$ rejects the implementation. This is a test of the compact identity in a simpler geometry.

**CHECKED by the author (floating-point GUIDE).** If the intermediate link is $Ue^{\alpha T/2}$ and $t=\operatorname{Re}U$, the two plaquettes give $S_\alpha=2-2t\cos(\alpha/2)$. Thus $a=0,\ c=t/2,\ W_b=b(1-t)^2+\tfrac32(t-1)$. Direct radial quadrature of $-\langle(1-t)^2\rangle/4-\operatorname{Cov}(t,W_b)/2$ agreed with $\partial_b[b I_2(2b)/(2 I_1(2b))]-1/2$ to at most $8.3\,10^{-15}$ on the four inputs. The scaled values $b^2(H'_b-1/2)$ were $-0.09640,-0.05358,-0.04839,-0.04724$. For (11), the same script gives Gaussian interval probabilities $0.97418,0.28611,0.00394$ at $\beta=25,100,400$, respectively. [Script and units](../ym4d-cmtel-wallrunning/guide.py ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtel-wallrunning/guide.py") · [Full output](../ym4d-cmtel-wallrunning/guide.out ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtel-wallrunning/guide.out")

**PROVED (sign check in the two-step chain).** In this model the derivative correction is strictly negative for large $b$. Set $z=1-t,\ x=2b$. The unnormalized $k$th moment is $\int_0^2 z^{k+1/2}\sqrt{2-z}\,e^{-xz}\,dz$. Expanding $\sqrt{2-z}=\sqrt2(1-z/4+O(z^2))$ for $0\le z\le1$ and bounding the remaining integral exponentially, the moment is

$$
 \sqrt2\,\Gamma(k+3/2)x^{-k-3/2}\big[1-(k+3/2)/(4x)+O_k(x^{-2})\big].
$$

Taking ratios for the first two moments gives $\mathbb Ez=3/(2x)-3/(8x^2)+O(x^{-3})$ and $\operatorname{Var}z=3/(2x^2)-3/(4x^3)+O(x^{-4})$. Since $H_b=b\mathbb E(1-z)/2$, one gets $H'_b-1/2=-\mathbb Ez/2+b\operatorname{Var}z=-3/(64b^2)+O(b^{-3})$. This compact Wilson chain precludes deducing a nonnegative correction from Haar integration by parts alone. It leaves the signed size bound (9) for the four-dimensional cube open.

## What reaches the coarser law

**PROVED (scope of the carry).** Integrate the slab interior exactly and retain its dependence on the prescribed boundary field. At width $r$ in (3), the negative log of this function along the given Cartan path has curvature $\beta+F(r)+o(1)=\beta-g_1\log r+O(1)$. This is one Taylor coefficient of the boundary effective action. At $q$, the unconditional result is the representation (10). If (14) is proved, it will give the upper bound $H_\beta(q)\le H_\beta(p)-(g_1+\kappa)\log(q/p)/2$ on that coefficient for the exactly integrated law. Iteration would need a source-response estimate for the induced action, including its generated interactions and boundary terms, on the boundary fields sampled at the next blocking. Sewing two slabs, for example, integrates the intervening boundary field against the product of their two kernels. Knowledge of one curvature with the far wall fixed to the identity does not specify those kernels on that integration domain. On the admitted family take $\beta=\mathrm{betaAt}(L,M,k,g_0)$. Every proved large-$\beta$ statement applies along cutoffs where $\beta\to\infty$. [Definition of the calibrated coupling, line 151](../lean/gapchain/GapChain/Stage0.lean#L151 ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage0.lean:151") · [Wall sewing, row 2212, lines 56–64](cmte-slabkernel-astra62.md#L56 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-slabkernel-astra62.md:56")

**CITED (relation to the physical target).** Jaffe and Witten's target includes a nontrivial theory and a positive mass gap on $\mathbb R^4$. Row 2241's coexistence model obeys the transferred profile-wide stiffness bound while failing the periodic pressure entrance. Row 2254 checked Theorem K in that scope. Row 2252 identifies the remaining all-neutral-event estimate with a neutral physical-box gap up to relaxation-time constants. A cutoff-uniform bound on the physical spectrum or on neutral clustering remains a separate obligation. [Jaffe and Witten, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf) · [Row 2241, lines 85–103](cmteg-exit-opus.md#L85 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-exit-opus.md:85") · [Check, row 2254, lines 166–172](cmteh-checkmixture-astra62.md#L166 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-checkmixture-astra62.md:166") · [Row 2252, line 169](cmteh-nexito-astra62.md#L169 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-nexito-astra62.md:169")

**CITED (literature and provenance).** Lüscher, Narayanan, Weisz and Wolff use a first derivative with a different choice of background and compute its perturbative logarithm. Their eq. (7.42) corroborates the coupling convention. Bałaban's small-field construction gives localized effective actions and defines a running bulk coupling. Neither of the cited results supplies (9) for this source. The primary proof used for (1) is row 2212's one-wall calculation. Its analytic result has author status in the pinned record. The finite Gaussian GUIDE tests its normalization and sign. The two row-2298 check assignments were still queued at the pin. Independent review of the new row-2312 proof is pending. [Lüscher et al., §§5.3 and 7, eq. (7.42)](https://arxiv.org/pdf/hep-lat/9207009) · [Bałaban, small-field construction, CMP 109, 249–301](https://doi.org/10.1007/BF01215223) · [Row 2212 record](../FINISH.md#L2295 ".claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md:2295") · [Check assignments](../FINISH.md#L2393 ".claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md:2393")

**CHECKED by Claude Opus in rows 2310 and 2311 (post-pin reports).** The requested row-2310 check appeared on the shared branch during this run. Its verdict on (14) is **HOLDS WITH CORRECTION** for the formulation, which requires a periodic spatial boundary. On an open cube the top twist can be removed by the site gauge change $g_x=\exp(x_1\alpha T/s)$, extended into the slab with the identity on the bottom. Then the Haar integral is independent of $\alpha$ and $H=0$. On the periodic spatial torus that change is periodic only if $\exp(\alpha T)=1$. This note uses the periodic version throughout. Row 2310 confirms the tree normalization, lower-endpoint condition and failure of the single-chart comparison. It leaves the analytic Gaussian coefficient as a citation to row 2212 and requires only a one-sided upper-end interacting error $o(\sqrt\beta)$. Row 2311 also leaves (14) open and confirms that the projection-rate comparison concerns the specified one-character resets. Neither check reviews (2) or (8) of this note. The row-2310 source is at `9d9d9e622`, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtel-checkcrossover-opus.md`, lines 176–225 and 314–321. The row-2311 source is at `738a40006`, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtel-check-crossover.md`, lines 371–389 and 419–442.

## No-Go Discipline Gate

- **N1–N2 (ATTEMPTED).** The failed estimate quantifies over all even events in the one rooted temporal chart, at $s=q,\ b=\beta$. Equation (11) supplies a single explicit cylinder event for every sufficiently large $\beta$. The open sufficient condition for the positive claim is (9). The failed TV comparison is one attempted proof of it.
- **N3–N4 (matched witness).** The comparison uses the compact principal log and the *unwrapped* Gaussian of the same finite quadratic action. Row 2298, lines 255–261, concerns this same coordinate, height and width. Row 2294's two fixed heights and row 2303's aligned height-two chart are different domains. [Row 2298](cmtek-crossover-openai.md#L255 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtek-crossover-openai.md:255") · [Row 2294](cmtej-signed-stiffness.md#L66 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-signed-stiffness.md:66")
- **N5–N6 (resolution and partial closure).** Projection to one neighbor component already bounds the even-event supremum from below. That event gives no sign for the specific mixed covariance. The positive result for that chart is (2), and (8) holds on compact group variables at every side.
- **N7–N8 (alternative and prior check).** One can condition on a blocking surface and bound the insertion directly. The law of total covariance then includes $\operatorname{Cov}(\mathbb E[ba^2-c\mid\mathrm{cut}],\mathbb E[W_b\mid\mathrm{cut}])$, which a comparison at the identity cut does not bound. The height-two tail proved in row 2303 and checked by Claude Opus in row 2308 controls a chart complement for all spatial widths. Its proof uses the two temporal links of that slab, and it leaves the current covariance open. Thus a multiscale compact-field estimate remains a possible route. [Row 2303, lines 136–151 and 168](cmtek-wall-tail.md#L136 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtek-wall-tail.md:136") · [Row 2308, line 126](cmtek-checkwalltail-opus.md#L126 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtek-checkwalltail-opus.md:126")

**CHECKED (kernel scope).** The new estimates use analytic inequalities and Taylor expansions. The numerical guides are not proof inputs. For the strict constant margin, the existing Lean 4.36.0 kernel record checks exactly the natural-number comparison $3\cdot22^2\cdot81 < 4\cdot11\cdot56\cdot7^2$ by $\mathtt{decide}$. The passage from the rational bounds for $\pi,\log2$ is analytic. Its recorded axiom output for that theorem is verbatim

~~~text
'Row2298.dyadicSlopeMargin' does not depend on any axioms
~~~

No new kernel theorem or replay is claimed. An SSH memory preflight for the specified Mini was denied by the environment before launch. The polynomial comparison is an analytic proof. The uniform bound (9) is open. [Slope lemma, lines 3–6](../ym4d-cmtek-crossover-openai/R2298.lean#L3 ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtek-crossover-openai/R2298.lean:3") · [Recorded kernel output, lines 2–3](../ym4d-cmtek-crossover-openai/lean.log#L2 ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtek-crossover-openai/lean.log:2")

RESULT: PROVED by hand, using the cited one-wall Gaussian coefficient, the calibrated Wilson decrement $g_1\log(r/p)+O(1)$ from $p=\lfloor\beta^{1/30}\rfloor$ to $r=\lfloor(\beta/\log^4(2+\beta))^{1/15}\rfloor$, and the exact coupling identities (8) and (10). The even single-chart comparison fails at $q=\lceil e^{\sqrt\beta}\rceil$. Neither (14) nor a decrement beyond all powers of $\beta$ was proved or refuted. The first unproved step on the coupling route is (9), the lower bound $\mathcal I_q(b)\ge-C(1+\log q)^2/b^2$ uniformly for $\beta\le b\le q^{16}$. The carry at $r$ is the pinned boundary curvature. The neutral-gap exit remains open.
