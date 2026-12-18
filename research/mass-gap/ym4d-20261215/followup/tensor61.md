# TT61. A Wilson bridge separates local and collective prediction

18 December 2026 UTC. Same-lineage working arguments. Supplied ordinary isotropic Wilson SU(2), probability Haar, action $V=\beta\sum_p(1-\tfrac12\operatorname{ReTr}U_p)$, periodic spatial side $n=4d$, time period $2d$, $d\ge512$, $\beta\ge2$. The first two findings concern [TT60 (6)–(7)](tensor60.md). At some true displays, even sums of arbitrary bounded local tests capture a vanishing fraction of the available loss. At every display a ratio of two finite tensor sums attains the nonlinear optimum within an explicit additive allowance. Its required average is still unknown. A separate two-sided estimate (9) gives the exact power and logarithmic factor in fixed-volume heat and quantifies the small odds at the special display.

## 1. The prediction

Use the two independent circles of TT60, with eligible positive product grids on the free spatial links after gauging a tree at times $0,d$, and all other variables continuous. Under the independent fair sign $\sigma=+1$ disclose the first circle's zero row $Y$, under $-1$ disclose the other circle's zero row. Always take the pair $X_i$ at times $\pm i$ from the first circle, $D_i=(Y,X_i)$ and $F_i=E[\sigma\mid D_i]$. For $2\le i<d$ let $S$ consist of the two spatial rows $X_{i-1}$ transported one temporal step to the frames of $X_i$. Then
$$
 E[\sigma\mid D_i,S]=F_{i-1}.
$$
Cutting at $X_{i-1}$ makes the outer variables and the transports independent of the sign given $D_{i-1}$. Also $F_{i-1}$ is separately gauge invariant in the two free rows, so it is readable from $Y,S$. With primes denoting independent copies conditional on the **same** display $D=D_i$, define
$$
 L_D(z)=E[(\sigma-\sigma')(z-z')-\tfrac12(z-z')^2\mid D]
 =\operatorname{Var}(F_{i-1}\mid D)-\operatorname{Var}(F_{i-1}-z\mid D).
 \tag{1}
$$
Here $z=z(D,S)$. The variance identity follows by expanding the two differences and projecting the sign. In a linear space $\mathcal P$ of tests, optimizing also over scalar multiples gives
$$
 B_D(\mathcal P)=\sup_{z\in\mathcal P} L_D(z)
 =4p^2(1-p)^2\sup_{z\in\mathcal P}
 \frac{(E_+z-E_-z)^2}{\operatorname{Var}(z\mid D)},\quad
 p=\Pr(+\mid D),
 \tag{2}
$$
where $E_\pm$ also condition on $D$, with zero terms for constant tests. In particular $0<p<1$ at every display with $Y$ a positive grid letter. The potentially tiny prefactor must be retained.

## 2. A conditional obstruction for local tests

Take even $d$, $i=d/2$, $N=n^3$. Rotate the grid at zero to include the all-identity letter $I$, and take $D=(I,(I,I))$. Use the continuous conditional densities at this point. Let $\mathcal P_r$ be finite **sums** of bounded measurable functions, each of transported quaternions with base vertices in a single spatial ball of radius $r$ in lattice units, either or both rows. Centers, coefficients and functions are unrestricted, with no common bound. Include all linear tests even at $r=0$. Set
$$
 Z=\frac{\beta}{N}\left|\sum_x\operatorname{Im}S_{x,1}^{\rm left}\right|^2
$$
on the row next to the left endpoint. Here $\operatorname{Im}$ is the three-vector part. This is a quadratic across the whole slice. It can be extended gauge invariantly by closing each edge against its displayed spatial link and carrying the imaginary part to a common root by displayed links along a tree.

For all sufficiently large even $d$ and $0\le r\le n$ integer,
$$
 \limsup_{\beta\to\infty}
 \frac{B_D(\mathcal P_r)}{B_D(\operatorname{span}\{Z\})}
 \le C\frac{(r+1)^3}{N}.
 \tag{3}
$$
The constant is absolute. The limit takes $\beta$ large **first** at each fixed $d,r$. The denominator is positive eventually. Thus for $r=o(n)$ the local fraction tends to zero in this iterated bound even against one explicit quadratic, hence also against the full nonlinear loss. At each such finite cutoff the strict versions persist on positive-probability neighborhoods of $X_i=(I,I)$ at the same letter $Y$. Indeed both conditional densities of the transported rows are continuous and strictly positive on a compact product. A small display change gives uniformly small relative changes. This compares all variances via infima over constants and changes the signed mean difference uniformly little on tests centered and normalized in the original mixture, by Cauchy at its fixed positive odds. There is no uniform lower on the mass of these neighborhoods.

### The actual two bridges

Under $+$ the two inner sides are independent identity-to-identity cylinders of length $i$. Under $-$ there is a single cylinder of length $2i$ with a grid at its midpoint. The outside at the given $X_i$ cancels for both laws separately. The second circle enters the odds $p$.

We may use a continuous midpoint for the minus-law moment limits. Indeed the joined one-link tilt has length at most $6\beta$. Write it as $A\exp(r_0(\cos\theta-1))$. For the TT60 degree $D_0$ and logarithm $L_0=\log(8(2N+1)C_\beta/\eta)$, $C_\beta=12e^3\beta^{3/2}$, use fixed $\eta=10^{-4}$ and $s=\sqrt{24\beta L_0}/(12\beta)\le1$ eventually. The Poisson-difference tail used in TT60 is at most
$$
 2\exp(-sD_0+6\beta(\cosh s-1))\le 2e^{-1.4L_0}
$$
since $\cosh s-1\le0.6s^2$. This follows by expanding $E\cos(J\theta)$ with $J$ the difference of independent Poisson variables of mean $r_0/2$. Keeping $|J|\le D_0$ gives a polynomial. Its uniform error times two bounds the integration error, and the cap $\theta\le\beta^{-1/2}$ gives integral at least $A/C_\beta$. Thus the relative error tends to zero at fixed $n$ even after all free midpoint links are replaced. The tree change is valid at the integrated midpoint by rotating its incident temporal links also. It leaves the tested rows unchanged. The comparison holds pointwise in the transported rows, so their normalized densities differ by relative $o(1)$ uniformly. This does not replace the discrete letter in the plus law.

For a continuous cylinder of length $l$ gauge away temporal links from the left. More precisely change the intermediate spatial rows by cumulative temporal transports, with product Haar preserved conditional on these transports. The endpoint at time $l$ becomes $h_xh_{x+e}^{-1}$ on edge $(x,e)$, with $h_x$ independent Haar at the reference level. Write $h_x=g_x h_*$ with $g_*=1$ at a fixed root. The remaining global $h_*$ is independent Haar. Zero action forces all intermediate spatial links and all $g_x$ to be identity by the temporal faces. With tangent variables scaled by $\sqrt\beta$, the limiting quadratic action is
$$
 \frac12\sum_{t=1}^l\|A_t-A_{t-1}\|^2+
 \frac12\sum_{t=1}^{l-1}\|\operatorname{curl} A_t\|^2,
 \qquad A_0=0,\quad A_l=\nabla b,\quad b_*=0.
 \tag{4}
$$
Use the convention $(\nabla b)_{x,e}=b_x-b_{x+e}$. Each plaquette has scalar deficit half its squared quaternion chord. Its first vector variation is the indicated oriented difference. The temporal term is positive definite on these variables. In a fixed neighborhood the unscaled action dominates a positive multiple of squared distance to the minimum by the Hessian, and the compact complement has a strictly positive minimum. Scaling coordinates in Haar charts and using Gaussian domination proves convergence of all fixed polynomial moments there, with exponentially small complement after polynomial rescaling. Constants in this argument may depend on the cylinder. In particular $\sqrt\beta\operatorname{Im}S$ tends at the endpoints to $A_1$ and $A_{l-1}-A_l$ in the right frame, the latter conjugated by $h_*^{-1}$. Also $\beta(1-\operatorname{Re}S)$ tends componentwise to half the squared tangent norm.

On gradients, integration over the free $b$ gives independent standard Gaussian increments because the change from $b$ to its gradient has constant Jacobian. On their orthogonal complement the endpoint is zero. At wave number $m$ with signed representatives $|m_j|\le n/2$ the curl square has eigenvalue $\lambda_m=4\sum_j\sin^2(\pi m_j/n)$ on this complement by the symbol of the exterior difference, with transverse dimension two at nonzero $m$ and three at zero per color. Put $\omega_m=2\operatorname{arsinh}(\sqrt{\lambda_m}/2)$. In one mode the first-site variance and covariance with the last interior site are
$$
 G_l=\frac{\sinh((l-1)\omega_m)}{\sinh(l\omega_m)},\qquad
 C_l=\frac{\sinh\omega_m}{\sinh(l\omega_m)}
$$
by solving the tridiagonal system of diagonal $2+\lambda_m$ and off-diagonal $-1$ with zero endpoints. Take continuous values at zero. In fact the first inverse column is $\sinh((l-t)\omega_m)/\sinh(l\omega_m)$.

Write $\Gamma$ for the joint plus covariance on both tangent rows. It dominates $cI$ with $c=1/14$ by the first diagonal of the inverse, since $\lambda_m\le12$. Before right color rotation the minus covariance is $\Gamma+K$, with block
$$
 K_m=C_{2i}\begin{pmatrix}1&1\\1&1\end{pmatrix}
$$
on each transverse mode, since $G_{2i}-G_i=C_{2i}$, and zero on gradients. After rotation the same statement holds with $K_R$ the rotated positive matrix because $\Gamma$ is invariant. Uniformly in this rotation,
$$
 \operatorname{tr} K_R\le C/i,\qquad \max_{a,b}|(K_R)_{ab}|\le C/(iN).
 \tag{5}
$$
Indeed $C_{2i}\le (C/i)e^{-i\omega_m}$ using bounded $\omega_m$ and bounded $x e^x/\sinh(2x)$ at $x=i\omega_m$. The sum converges uniformly since $\omega_m\ge c'|m|/n$ and $n=8i$. Spatial translation invariance bounds each diagonal by the trace divided by $N$. Use positivity for off-diagonals.

### Uniformity over local sums

In the limit the minus density is at least $e^{-C/i}$ times the plus density. For each rotation use $(\Gamma+K_R)^{-1}\le\Gamma^{-1}$ and $\log\det(I+\Gamma^{-1/2}K_R\Gamma^{-1/2})\le c^{-1}\operatorname{tr}K_R$. Thus mixture variance dominates plus variance times this factor for **every** posterior probability.

Denote the limiting plus law by $\gamma$ and the limiting minus law by $\nu$. The ratio $\rho=d\nu/d\gamma$ belongs to $L^2(\gamma)$ for large $i$. Indeed (5) gives $\Gamma+K_R\le(1+C/i)\Gamma$ uniformly, so the square of each density divided by the plus density has negative definite Gaussian exponent.

Here is the justification for passing to the limit in (2), including for $\beta$-dependent nonlinear tests.

* Both sign probabilities exceed an inverse power of $\beta$ at fixed $d$ for large $\beta$. In the two unnormalized sign branches discard the common factors including the grid weight of $Y$. Both masses are at most one using the positive action. Compare every remaining integrated grid row to continuous Haar as above. Placing all free links in $\beta^{-1/2}$ caps at identity costs only an inverse power at fixed size and bounds the full action by a constant.
* On the chart of positive scalar parts put $y=\sqrt\beta\operatorname{Im} S$. On the box $\|y\|_\infty\le T=\beta^{1/20}$ the two chart densities relative to $\gamma,\nu$ respectively converge uniformly to one. The omitted probabilities are $O(e^{-c_d T^2})$. To see the relative statement, take the transported endpoint neighbors themselves as coordinates in the continuous cylinders, translating the final neighbor by the already specified $h$ at its ends. The two neighbors are distinct. This conditional Haar change is smooth, and the quadratic action remains positive definite in the new variables uniformly in the compact root rotation. On the box with all remaining scaled coordinates bounded by $A T$ for fixed $A$, the Taylor remainder in the exponent is $O_{d,A}(T^3/\sqrt\beta)$ and the Haar chart Jacobians relative to their values at zero tend uniformly to one. Outside the latter cutoff the remaining integral in scaled coordinates is $O_d(e^{-c_d A^2T^2})$ by the local lower bound and compact complement, for both the Taylor Gaussian and the true integrand. Choose $A$ large since the Gaussian marginal on the box is at least $c_d e^{-C_dT^2}$. Integrate the rotation and restore the midpoint comparison. The same local lower bound gives the omitted probabilities.
* Along any sequence take tests centered and normalized to variance one in their display mixture. Contributions outside the chart box to either sign mean are $o(1)$ by Cauchy, the polynomial odds and the omitted probabilities. In $y$ coordinates extend each test by zero off the box. Its $L^2(\gamma)$ norm is at most $e^{C/(2i)}+o(1)$ by the density lower bound. Pass to a weakly convergent subsequence with limit $P$. The signed difference of means converges to $\int P(1-\rho)d\gamma$, since the chart densities relative to $\gamma$ on the expanding boxes converge strongly in $L^2(\gamma)$ to $1,\rho$. This step works also without any locality constraint.
* For a local sum, any mixed derivative with indices not lying in one allowed ball vanishes distributionally in the box interior, by differentiating each summand in a missing variable. Every fixed compactly supported smooth test eventually lies in that interior. Weak convergence against this test and its derivatives divided by the Gaussian density passes the identity to $P$.

Expand $P$ in symmetric coefficient tensors $a_j$ multiplying the Wick polynomials generated by $\exp(t\cdot y-t^T\Gamma t/2)$. The coefficient of order $j$ is $1/j!$ times the distributional $j$-th derivative of $P$ paired with the Gaussian density. Indeed translating the Gaussian by $h$ pairs $P$ with $\exp(h^T\Gamma^{-1}y-h^T\Gamma^{-1}h/2)$ against $\gamma$ and differentiating its expectation at zero extracts $j!a_j$. Pairing with the density is justified by smooth compact cutoffs tending to one with bounded derivatives and Gaussian tails, using $P\in L^2(\gamma)$. Polynomial completeness follows since the Gaussian Laplace transform of an orthogonal function is entire with all derivatives zero, so its Fourier transform vanishes. Thus every index after the first in a nonzero coefficient lies within $2r$ of its base. Multiplying two generating functions and taking plus expectation gives $\exp(t^T\Gamma u)$, hence
$$
 \operatorname{Var}_+P=\sum_{j\ge1} j!\langle a_j,\Gamma^{\otimes j}a_j\rangle
 \ge\sum_{j\ge1}j!c^j\|a_j\|^2.
$$
Under a rotated minus Gaussian the generating expectation is $\exp(t^TK_R t/2)$. For $j=2h\ge2$ the moment tensor has entries bounded by $(2h-1)!!(C/(iN))^h$, odd orders zero. The support count at order $j$ is at most $18N M^{j-1}$ with $M=18(4r+1)^3$. Cauchy therefore gives
$$
 \frac{|E_-P-E_+P|^2}{\operatorname{Var}_+P}
 \le \frac{18N}{M}\sum_{h\ge1}
 \frac{((2h-1)!!)^2}{(2h)!}\left(\frac{C M}{c iN}\right)^{2h}
 \le \frac{C'(r+1)^3}{i^2N}.
 \tag{6}
$$
The factorial fraction is at most one. The geometric ratio is small for large $i$ even for $r=n$. Averaging over the color rotation preserves the estimate.

Applying (6) to the weak limits above gives the same upper times $e^{C/i}$ for the limsup of the supremum in (2) after cancelling its exact prefactor. If the weak limit is constant, its signed difference vanishes.

Finally $Z$ tends to the squared norm of the three colors of a constant mode, with mean difference $3/(2i)$ and mixture variance at most $6+9/(16i^2)$, by $G_l(0)=(l-1)/l$. Division yields (3). In particular this is an obstruction to a uniform local normal-equation estimate on each actual conditioning, even allowing small closed loops. It leaves open the integrated estimate and nonlinear combinations across distant balls.

### The leading nonlinear loss at this display

A particular collective quadratic attains the leading term. With $\overline K=E_R K_R$, define
$$
 W(y)=\tfrac12(y^T\Gamma^{-1}\overline K\Gamma^{-1}y-\operatorname{tr}(\Gamma^{-1}\overline K)),\qquad
 J=\tfrac12\operatorname{tr}[(\Gamma^{-1}\overline K)^2]
   =3\sum_m r_m (C_{2i}/G_i)^2,
$$
where $r_m=2$ off zero and $r_0=3$ are the transverse dimensions. The independent global color rotation has zero matrix mean by rotational symmetry, erasing the off-diagonal blocks. Each of the two marginal blocks remains. Consequently $J\asymp i^{-2}$ by (5) and the constant mode.

For both all bounded tests and the span of $W(\sqrt\beta\operatorname{Im} S)$,
$$
 \limsup_{\beta\to\infty}
 \left|\frac{B_D}{4p^2(1-p)^2}-J\right|\le C/i^3.
$$
Indeed $W$ is exactly the degree-two Gaussian Wick component of $\rho-1$, by pairing with $yy^T-\Gamma$. Its squared norm is $J$ by diagonalizing the quadratic form in standard Gaussian coordinates. The rest has squared norm $O(i^{-4})$ by the proof of (6) on all coordinates starting at $h=2$ and duality. Thus for arbitrary normalized tests the weak-limit upper is $e^{C/i}(J+O(i^{-4}))$. Conversely $W$ has Gaussian sign mean difference of magnitude $J$ and fourth moment $O(J^2)$ under $\gamma$ by expanding independent centered Gaussian squares. Its variance in any limiting sign mixture is $J+O(i^{-3})$ by Cauchy against $\rho-1$. Polynomial moment convergence therefore supplies the matching lower uniformly along subsequences of the odds. The quadratic has a small relative error at these displays even if the actual loss has tiny absolute size.

## 3. A finite nonlinear upper valid on all displays

Put $q=200^{-1/(d-2)}$, $a=q/(1-q)$, and choose $i\in\{2,\ldots,d-1\}$ with probabilities $(1-q)q^{d-1-i}/(1-q^{d-2})$. Write $\mathscr S(z)=E[F_i^2-a L_{D_i}(z)]$ for the nonlinear version of TT60 (7), $\mathscr S_*$ for its infimum. For $0<\epsilon<1$, put
$$
 H=16dn^3,\quad b=\epsilon/(4H),\quad
 L=\log(2\sqrt{C_\beta}/b),\qquad
 m=\left\lceil\max\{\sqrt{24\beta L},2L\}\right\rceil.
$$
There are explicit $|z(D,S)|,|u(D)|\le1$ with $z$ a ratio of polynomials of separate degree at most $2m$ in each transported link, assigned zero at zero denominator, such that for every display
$$
 E[(F_{i-1}-z)^2\mid D]\le16\epsilon^2,
 \qquad |F_i-u|^2\le16\epsilon^2.
 \tag{7}
$$
In particular $0\le\mathscr S(z)-\mathscr S_*\le16a\epsilon^2$. An upper using just the ordinary signed experiment, without a posterior redraw, is
$$
 U=(1+a)(2\sigma u-u^2)-a(2\sigma z-z^2),\qquad
 EU-16a\epsilon^2\le\mathscr S_*\le\mathscr S(z)
 \le EU+16(1+a)\epsilon^2.
 \tag{8}
$$
To see the last line, $E(2\sigma v-v^2)$ equals the squared norm of the corresponding conditional mean minus its squared prediction error. Use (1) and note $\mathscr S_*=(1+a)Ev_i-aEv_{i-1}$, $v_j=E F_j^2$ with the remaining average over $i$.

**Construction.** At fixed display use both original circles. The disclosed zero row is fixed on the appropriate circle in each sign branch, and the other zero row is summed with its actual grid weights. Gauge transform each inner neighbor row by its intervening temporal links, absorbing the change in its other adjacent temporal links too. This leaves $S$ as ordinary Haar coordinates, with the intervening links identity. Conditional on the eliminated temporal links the substitutions preserve product Haar by left and right invariance. No grid row changes. The reference consists of a fair sign, the remaining actual grid references and at most $H$ free Haar variables. The common weight of $Y$ cancels. Use the unnormalized amplitude $f=\exp[-(V_1+V_2)/2]$ including both circles in each branch. Their normalizers are identical before pinning. Do not normalize the branches separately.

For each free Haar variable take a positive probability cubature $Q$ through degree $2m$, for instance the TT60 product of circle rules and a Gauss rule. For an orthonormal polynomial-restriction basis $p_j$ through degree $m$ set
$$
 T v(x)=\sum_j p_j(x)\sum_{\xi\in Q} w_\xi p_j(\xi)v(\xi).
$$
It is a contraction from discrete $L^2(Q)$ to Haar $L^2$ and reproduces this polynomial space, because the basis remains orthonormal on $Q$. This is spherical hyperinterpolation.

At fixed other coordinates the amplitude has form $A\exp[r_0(\cos\theta-1)/2]$ with $r_0\le6\beta$ by the six incidences. Its Haar norm is at least $A/\sqrt{C_\beta}$ by the cap bound above. As in §2 use the two Poisson tails with parameter now $r_0/2$ in total, taking $s=\min(1,m/(12\beta))$. The error of a degree-$m$ polynomial in sup norm is at most $2A\exp[-\min(m^2/(24\beta),m/2)]\le b\|f\|_2$ on this slice. Subtract the polynomial and use reproduction, giving
$$
 \|T(f|_Q)-f\|_2\le2b\|f\|_2,\qquad
 \|f|_Q\|_Q\le(1+2b)\|f\|_2.
$$
For the second bound compare the polynomial's equal discrete and continuous norms. Both estimates hold with any fixed mixed grid and continuous values of the other variables.

Restrict $f$ on all free variables and apply the tensor product of their $T$'s, obtaining $g$. Compare successive approximants with just the first $j$ coordinates restricted and extended. Before extending the first $j-1$ coordinates their mixed norm costs at most $(1+2b)^{j-1}$ times the original by the second bound. Apply the first bound in coordinate $j$, then contract the earlier discrete coordinates. Thus
$$
 \|g-f\|_2\le[(1+2b)^H-1]\|f\|_2\le\epsilon\|f\|_2 .
$$
This uses the single-link bound on the original amplitude throughout. A partially projected amplitude need not be a positive one-link tilt.

Take $z$ to be the mean sign calculated with $g^2$ at fixed $S$ and $u$ its mean with $S$ integrated also. All the remaining continuous integrals of $g^2$ are exact finite cubature sums. For nonzero vectors $f,g$ and the multiplication operator $J$ by the sign, the two normalized quadratic forms differ by at most $4\|f-g\|/\|f\|$, by comparing unit vectors. The same bound holds assigning zero to the form at $g=0$. Apply this both to the full vectors and at each $S$ before integrating against its true marginal $\|f(S,\cdot)\|^2/\|f\|^2$. This proves (7), without a lower bound on the probability of a sign or pin. The error in $z$ is conditional mean square, with no pointwise claim in $S$.

**Cost and dependence.** Let $Q_*$ be the maximum number of nodes of any single-link rule used including the original grids. New rules can have $O((m+1)^3)$ nodes. Squaring $g$ introduces two grid paths per circle. For each integrated continuous variable the two extension kernels contract to $\sum_j p_j(\xi)p_j(\zeta)$ by orthonormality. At a tested variable evaluate the two kernels at its actual value. The original grid-only variables are shared inside each square. Summing in temporal order therefore uses $d\,\operatorname{poly}(n,m)Q_*^{O(n^3)}$ real arithmetic and kernel evaluations per pair $u,z$ since only adjacent slices, their joining links and a closing slice need be held. This permits cancellation and gives no bit-complexity guarantee. The squared amplitude uses the same hidden argument on both sides. Equation (1) requires independent conditional draws.

For (8) draw a fresh pair of true grid circles and a fair sign per trial. Direct rejection against $e^{-V}$ uses at most $e^{24\beta dn^3}$ expected proposals per circle, $O(dn^3)$ link and face operations per proposal. The bisection of TT60 §3 gives a smaller cost. Since $|U|\le 3+4a$, $M_0$ independent trials have mean variance at most $(3+4a)^2/M_0$. A direct draw of (1) would additionally need a conditionally fresh sign and inner path at the common display. TT60 §3 gives an upper $O(d n^3)e^{45\beta n^3}$ for that full experiment excluding prediction. Copying the hidden values would erase both differences. Reusing a single original circle in place of the two independent circles also changes the law.

## 4. What the test decides

The remaining upper is $EU+16(1+a)\epsilon^2\le1/199$, for instance with $\epsilon=10^{-3}/\sqrt d$. Indeed (1) gives $E L_{D_i}\le v_{i-1}-v_i$ at each fixed $i$. The weights telescope to
$$
 \mathscr S_*=\frac{v_{d-1}-v_1/200}{199/200}.
$$
Thus the proposed upper implies $v_d\le v_{d-1}\le1/100$. The nonlinear approximation removes the choice of the predictor as an open premise. It leaves the physical size of $v_{d-1}$ unresolved.

Use the positive gauge-projected symmetric Wilson transfer with half spatial weights normalized to spectral norm one, $R=T_{\rm W}/\|T_{\rm W}\|$. With the TT60 row grids at $\eta=10^{-4}$, TT60 (2)–(3) then give $x_{2d}=\operatorname{Tr}R^{2d}-1<1/44$. Every hidden eigenvalue with $R^d$ eigenvalue tending to one forces $v_d\ge1-e^{2\eta}/\sqrt2-o(1)$ and violates the upper. For spacing $a_{\rm lat}\downarrow0$, $d\to\infty$, $a_{\rm lat}d\le D_*$, the implication to a physical rate $(\log44-3.775)/(2D_*)$ still needs [HD54](hard54.md), [PE55](period55.md), [PB55](pinned55.md), first enlarging at each fixed coupling. To obtain a unique time vacuum and this bound on the full orthogonal complement after arbitrary waits requires nontrivial strongly continuous reconstruction with common convergent means and reflected Gram data on a total family. Neither this matching nor [GA30](activation30.md)'s separate logarithmic-period bound follows here.

As controls outside Wilson, use the reversible bit with rare probability $b_0$, half-period transition $tI+(1-t)\mathbf1(1-b_0,b_0)$ and one-step parameter $t^{1/d}$. At a fixed physical half-period the extra eigenvector has norm ratio $t$ after any wait. With $b_0=1/2$ and $t=1/16$, $v_{d-1}\to v_d=0.00389099\ldots$ since the two rows separated by two steps coalesce and the finite triangular-discrimination terms extend continuously at zero mass. This passes (8) with exact predictors and the stated allowance eventually. With $b_0\to0,t\to1$ the thermal endpoint table tends to equal diagonal masses and $v_d\to1/3$, while the stationary pair tends to a single atom. Using the stationary pair would hide this failure.

**Decision.** Drop uniform estimates by sums of local functions in (2). Test collective quadratics transported to common frames or the conditional finite tensor upper (8) on the actual thermal distribution. A lower on the probability of displays like §2 would have to include their odds and loss sizes to refute an averaged claim. The iterated weak-coupling example alone does not do so.

## 5. The size of the odds and the full heat

Here the time period $u$ and spatial side $n$ may be arbitrary integers at least four. Put $N=n^3$, $V_0=Nu$ sites and $Z_u=\operatorname{Tr} T_{\rm W}^u$ for the **continuous** partition function. For $\beta\ge2$ an absolute $C$ gives
$$
 e^{-CV_0}\beta^{3/2}\log\beta
 \ \le\ \operatorname{Tr}R^u
 \ \le\ e^{CN}\beta^{3/2}\log\beta .
 \tag{9}
$$
The same bounds hold with a changed constant on the flat-neutral restriction by the eight-twist average of [T10](tube10.md). This sharpens the fixed-volume order there. The exponential constants are too large at a growing physical box.

**Four holonomies.** For four independent Haar quaternions $H_j$ set $v_j=\operatorname{Im} H_j$. The squared chord of the group commutator from identity equals $4|v_j\times v_k|^2$, by subtracting the two ordered quaternion products. With $t\ge0$,
$$
 I(t)=E\exp\big[-t\sum_{j<k}|v_j\times v_k|^2\big]
 \asymp (1+t)^{-3}\log(2+t).
$$
For large $t$ choose a largest radius $r=|v_1|$, up to permutation. Its unconditioned radial measure is proportional to $r^2dr/\sqrt{1-r^2}$. Keep just its three pair penalties for the upper bound. For $r\le1/2$ the other three integrals restricted to magnitudes at most $r$ each cost at most $C\min(r^3,1/(tr))$, since the vector density is bounded there and the transverse Gaussian has area $\pi/(tr^2)$. For larger $r$ each costs at most $C/t$ since two coordinates of a uniform three-sphere point are uniform on the unit disk. Integrate, splitting at $t^{-1/4}$. The middle interval contributes $O(t^{-3}\int_{t^{-1/4}}^{1/2} dr/r)$. For a matching lower on that interval restrict each other vector to longitudinal absolute value at most $r/4$ and transverse norm at most $1/(4r\sqrt t)$. All six penalties are bounded in total and each vector volume is a constant times $1/(tr)$. Bounded $t$ follows by positivity.

**The remaining coordinates.** Gauge to identity on the nonwrapping tree of all forward nonwrapping $j$-links based at sites with every coordinate above $j$ zero. Each site other than the origin has its unique incoming tree edge in its highest nonzero coordinate. Take as $H_j$ the wrap link on the $j$-axis, so it is the based period holonomy. Besides these four links there are $3V_0-3$ free links with independent reference Haar.

For an upper on $Z_u$ change these latter links to as many distinct face products preserving product Haar. For every nontree nonwrapping $j$-link take the plaquette one step below it in the highest nonzero coordinate $k>j$. The two $k$-links are tree links, and the preceding $j$-link lies at a smaller coordinate sum. Next, for each remaining wrap $j$-link choose a nonzero transverse coordinate and the plaquette one step below in this coordinate. Its transverse links do not wrap and the preceding wrap $j$-link is earlier in the same order. Each successive product uses its new variable once, possibly inverted, with just previously available links. Thus the change is triangular. Separately, the commutator of two based periods is the holonomy of the boundary of the full coordinate rectangle. Interchanging adjacent steps across each square gives a product of conjugated face holonomies. The squared chord of the commutator is at most the area times the sum of squared face chords by the triangle inequality and Cauchy. The area is at most $V_0$. Use half the action on the selected faces and half on this commutator bound. A one-link integral of the chord Gaussian at strength $\beta$ is comparable to $\beta^{-3/2}$ by the radial density. Consequently
$$
 Z_u\le e^{CV_0}\beta^{-3(3V_0-3)/2}I(c\beta/V_0).
$$
For the lower keep the four holonomies arbitrary. Put each remaining free link in a $\beta^{-1/2}$ cap about identity on nonwraps or $H_j$ on wraps of direction $j$. The reference faces are identity or commutators up to inversion or conjugation. The actual chords differ by at most $4/\sqrt\beta$. Therefore
$$
 Z_u\ge e^{-CV_0}\beta^{-3(3V_0-3)/2}I(C\beta V_0).
$$
Absorb polynomial volume factors into $e^{CV_0}$ to obtain $Z_u=\beta^{-9V_0/2+3/2}(\log\beta)e^{O(V_0)}$.

Before gauge projection the symmetric transfer is product temporal convolution between two spatial half weights. It has continuous strictly positive kernel and commutes with spatial gauge transformations. A top nonnegative eigenfunction exists by compactness and taking absolute values in the top Rayleigh quotient, and its gauge average is nonzero with the same eigenvalue. Thus the norm is unchanged by projection. Row convolution mass bounds it above by $e^{CN}\beta^{-9N/2}$. Test before projection on the indicator of all $3N$ links in $\beta^{-1/2}$ caps at identity. Between any two such rows all action terms sum to at most $CN$ including the coupling, and the quotient costs one row cap mass. This gives the reverse bound with $e^{-CN}$, proving both inequalities first with volume $V_0$ in the exponent. For the upper take $u=4$ and use positivity and the normalization of the spectrum to obtain $\operatorname{Tr}R^u\le\operatorname{Tr}R^4$ for every $u\ge4$. This yields (9) after adjusting $C$. In particular the log heat costs $O(n^3+\log\beta)$ uniformly in period. Its volume term still exceeds the threshold in GA30.

**Return to (2).** Write $k_l=T_{\rm W}^l(I,I)$. Counting the $(l-1)3N$ intermediate links and $N-1$ endpoint frame variables in the nondegenerate integral (4) gives $k_l\asymp_{n,l}\beta^{-3(3N(l-1)+N-1)/2}$. At the special display, replacing the undisclosed grid rows using the relative $o(1)$ comparison of §2 and cancelling the common exterior yields
$$
 \frac p{1-p}=(1+o(1))\frac{k_i^2 Z_{2d}}{k_{2i} k_{2d}}
 \asymp_{n,d}\beta^{3/2}\log\beta .
$$
The free second circle gives $Z_{2d}$ under plus and its pinned diagonal gives $k_{2d}$ under minus. Thus the actual maximal conditional loss at each fixed sufficiently large even $d$ is of order $\beta^{-3}(\log\beta)^{-2}$ with size-dependent constants, even as local tests lose a large relative fraction. A pointwise lower on this loss comparable to $F_i^2/d$ is impossible, since $F_i=2p-1\to1$. This does not contradict a lower in thermal average.

## 6. Readings, search and replay

I used the [saved reading](reading-openai.md), TT60 §5 and fresh selected original LaTeX passages by OpenAI at [d8a83e95](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints). The following describes the proof steps examined and the limits of the analogy. The upstream theorems of the papers are not premises here.

* [Euclidean geometry, curvature.tex 214–261](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L214-L261). Applying the midpoint inequality at two opposite vertices bounds the sum of the squared diagonals by the sum of the four squared sides. Equality forces a common midpoint. The rectangle argument then uses the diagonal inequality again for the lower distance between matched side points. In (1) both differences belong to one conditional Hilbert space. Their square completion has an exact residual.
* [Arithmetic tensor geometry 2419–2465](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2419-L2465). The averaged-functional corollary first pays the cosine cost at each individual support width before multiplying corrected tests. After division by the tensor power the remaining cosine contribution vanishes at fixed multiplicities. Separation and compactness then combine the tests assuming the modular spectral flat. Equation (6) counts support separately at each order before summing the losses. Width of the union alone would allow the global quadratic.
* [Adelic comparison 14559–14602](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14559-L14602). Under swap equality a common midpoint, Busemann convexity and contraction yield the lower estimate in (H5). Squaring the path through the known corner gives the excess at most the main squared displacement divided by $H-1$, once the large external square is removed. In (2) the common small odds factor can be divided out for the local-to-global comparison. It has to be restored for the original score.
* [Simultaneous comparison 10354–10412](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L10354-L10412). In the proof of M1 the output radii shrink together for descent while keeping their ratio. Each admissible input radius $\rho$ then supplies $h\min(\rho/\ell,U)\ge hr$ separately because $\rho\ge\ell r$ and $r<U$. This uses the preceding descent and separation hypotheses. In (7) the slice bounds hold separately at every placement of all other variables including mixed reference laws. The continuous tensor projection is applied after that comparison.
* [Dedekind application 7395–7450](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7395-L7450). The initial independent diagonal and each independent unread factor supply successive lower terms before the authors subtract the upper charge and the residue allowance. Independence of whole factors there allows dependence within the digit vectors. In (1) the whole draw must be fresh conditional on the display. In §3 a common integrated argument in $g^2$ computes a density instead. Real Wilson weights supply no arithmetic height, descent or divisibility certificate. No zeta-function result, including a separate Alpöge or December project claim, is used.

For the cylinder compare Martin Lüscher, Rajamani Narayanan, Peter Weisz and Ulli Wolff, [The Schrödinger Functional, §4.2 (4.4)–(4.7)](https://arxiv.org/pdf/hep-lat/9207009#page=24). Their fixed-boundary lattice integral has half boundary spatial weights and permits independent changes of boundary gauge by change of the integrated links. Their conventions sum oriented faces. Here the action counts each elementary square once and the boundary spatial deficits at identity vanish. Equation (4) is a direct fixed-cylinder Laplace calculation. For the discrete polynomial operator see Ian H. Sloan, [Polynomial Interpolation and Hyperinterpolation over General Regions](https://www.sciencedirect.com/science/article/pii/S0021904585711197), and T. Le Gia and I. H. Sloan, [§3 (5)–(6) and Lemma 3.1](https://web.maths.unsw.edu.au/~qlegia/LG_SloanCA01.pdf#page=5). Their degree-$2m$ quadrature gives the same orthonormality calculation. Here Haar has mass one and we extend the square root of the whole density, including interacting links.

Searches covered Wilson posterior, conditional normal equations, polynomial posterior, Gaussian temporal gauge bridges, posterior conditioning and Wick expansions. The default-branch and open PR queries located [#10114](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10114) on the broad posterior query, whose summary concerns a distinct conditional chart calculation. I found no matching result by these searches. I compared [AL26P §1](alpoge26-poly.md) on full positive polynomial proposals, [TT57 §2](tensor57.md) on two smoothed outputs and [TT60](tensor60.md) on the actual grids and sign. Literature searches included lattice gauge tensor truncation, Schrödinger functional boundary conditions, spherical hyperinterpolation and square-root density approximations.

I also searched the default branch and open PRs for “Wilson commuting holonomies” with no hits, and the literature for SU(2) torons and logarithmic divergence of the four-matrix integral. Compare Yuhma Asano and Jun Nishimura, [The dynamics of zero modes in lattice gauge theory, (2.1), §4 (4.1)](https://doi.org/10.1007/JHEP11(2023)204). They explain a logarithmic divergence in the reduced model through the power-one tail in four dimensions at two colors. Equation (9) uses a direct compact integral and an ordinary Wilson transfer comparison, independently of that tail input.

Run [tensor61.py](tensor61.py) with Python 3 and NumPy. The conditional innovation and single-sample identities use rational arithmetic. A separate check builds all face incidences on three small tori and verifies that every selected face introduces exactly one new link. Floating diagnostics invert tridiagonal systems, sum the limiting covariance modes, compare the squared norm of the full tangent array against $J$ using plus variance, and evaluate the two bit controls at $d=512$. The small radial interpolation example has Haar scalar coordinates $x,y$ on two independent unit quaternions at reference and amplitudes $\exp[-5(3-x-y\mp xy)]$. It uses degree eight and a separate 80-point Chebyshev second-kind quadrature in each variable for diagnostics. These finite computations do not estimate the large-coupling Wilson average.
