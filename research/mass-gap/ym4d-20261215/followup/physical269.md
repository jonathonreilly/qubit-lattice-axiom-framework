# PS269. One scalar action per block for bounded functions of plaquette sums

29 December 2026 UTC. Same-family working argument, OpenAI GPT-6.3 Astra at max. Uses [OC268 §§1–2](corner268.md), [CC247 §§2–3](critic247.md), [CC248 §§2–3](crit248.md) and [CC249 §§5–6](crit249.md) on their stated inputs. [Exact finite controls](physical269.py). No independent or formal verification.

## 1. Two comparisons without a scalar frequency restriction

Use OC268's unselected isotropic four-dimensional pure Wilson SU(2) with probability Haar and $H_p=\beta(1-\operatorname{Tr}U_p/2)$ on each positive face. Take stationary time first on periodic spatial sides divisible by eight, with both spatial halves, temporal links integrated and the true Perron divisor. Take a local spatial limit at each fixed $\beta$, then $\beta\to\infty$. Use its uniform moment, reflection, periodic mean and compact curl inputs. Write $\mu$ for that law, $\nu$ for any positive-mass joint translation-invariant restriction including $\mu$ itself. All centerings in the measurements use $\mu$.

For a finite real row matrix $u$ on the faces set
$$
 W_u=u(H-E_\mu H),\qquad W_u^0=u\big((|G_p|^2-3/2)/2\big)_p ,
$$
where $G$ has three independent Gaussian colors of covariance the full scalar lattice curl projection $P$. Superscript zero denotes a reference independent of the actual field. Its face covariance is $K=3(P\circ P)/2$, with entrywise product.

Take $ww^t=I_k$ and $b=\lfloor\beta^{1/160}\rfloor$. Fix **one grid** at the origin. Replace each row of $w$ by its average over the $6b^4$ faces based in each half-open grid cell $B=bz+[0,b)^4$ for $z\in\mathbb Z^4$. Call the resulting matrix $v$, and set $d=w-v$. Let $Y$ be the full link exterior at max distance at least $20b$ from the support of $w$. Let $\mathcal C_0$ retain the grid boundary links, those lying in its boundary hyperplanes. Define
$$
 U=W_v,\qquad M=E_\mu[U\mid\mathcal C_0].
$$
Thus $U$ reads just one sum of the $6b^4$ centered face actions per cell. The conditional reading $M$ uses only boundary links of those cells, via their ordinary finite Wilson integrals. An active link lies in one cell, and every face touching it has lower corner in that half-open cell. A face touching no active link is already fixed. The same conditional formula applies in every $\nu$ because invariant events are exterior measurable modulo null sets for any finite set of links, as in OC268 §3.

For some $\lambda>0$ depending on the strict rank margin we obtain, uniformly in the rows and restrictions, the following bounds in total variation.
$$
 d_{\rm TV}\big(\mathcal L_\nu(W_w,Y),\mathcal L_\nu(M+W_w^0,Y)\big)
  \le C\beta^{-\lambda} \qquad(k\le\beta^\gamma,\ 0<\gamma<3/1400), \tag{1}
$$
$$
 d_{\rm TV}\big(\mathcal L_\nu(W_w,Y),\mathcal L_\nu(U+W_d^0,Y)\big)
  \le C\beta^{-\lambda} \qquad(k\le\beta^\gamma,\ 0<\gamma<3/2240). \tag{2}
$$
In (2) add **fresh** noise to the actual scalar readings. No tightness of $M$ or $U$, pressure curvature, bound on row totals, scalar negative norm or size of support is required. In particular these estimates apply when the inverse-square cost of OC268 is of order $m^2$ at inverse lattice spacing $m$. They leave a possibly nontrivial scalar. Their spectral consequences use only bounded readings or the specified approximations below.

## 2. Subtract the block predictions before summing errors

Put $s=\beta^{-1/200}$, $e=b^4/\sqrt\beta$. We have $b^{-1}=O(s)$ and $e=O(\beta^{-1/10})$. Two applications of the **variance step** of OC268 §2 will be used. For any single row $r$ in either class below,
$$
             \operatorname{Var}_\nu(W_r)\le rKr^t+C s\|r\|_2^2 .       \tag{3}
$$
The first class is a row supported on the assigned faces of any one shifted $b$-cell. After normalization its total is $O(b^2)$. The integral in OC268 (1) is $O(b^2)$ by the supremum $Cb^2$ for its Fourier polynomial on the ball of radius $1/b$ and Parseval outside. Here $b^2\le\beta^{1/80}$. The second class has sum zero over all faces in each origin cell, as for each row of $d$. Pair the scalar sum over orientations against a lattice function $h$. Subtract the mean of $h$ in each cell, then apply Cauchy and the cell Poincaré inequality. The pairing is bounded by $Cb\|r\|_2\|\nabla h\|_2$. The cell inequality follows in one dimension by telescoping differences and averaging over both endpoints, then in four dimensions by successive coordinate means. By Fourier duality the integral of the squared scalar polynomial divided by $4\sum_i\sin^2(q_i/2)$ is at most $Cb^2\|r\|_2^2$ on normalized Haar. One can first test with the quotient by this symbol plus a positive constant, then let the constant decrease. This gives the second class of (3), with zero total. Also $E_\nu W_d=0$ by common orientation means.

Use a shifted grid $a$ for the proof, with frozen links $\mathcal C_a$, compact curl projection $P_a$ and $K_a=3(P_a\circ P_a)/2$. Write $D_a=\operatorname{diag}(P-P_a)$ for the diagonal matrix of deficits. By CC247 (3),
$$
                   0\le K-K_a\le3D_a.
$$
Choose $a$ so $\operatorname{tr}(wD_aw^t)\le Ck/b$ by averaging shifts. The sum of the diagonal deficits in **any** half-open $b$-cell is $O(b^3)$ by grid periodicity and the rank count in CC247 §2. Since $v$ is constant on each origin cell, $\operatorname{tr}(vD_av^t)\le Ck/b$ for every shift. The selected shift thus gives the bound for $d$ as well.

For $u=w,v,d$ let $M_a(u)=E_\nu[W_u\mid\mathcal C_a]$. Write
$V_a(u)=E_\nu|W_u-M_a(u)|^2$. Given the frozen grid the active cells are independent by the finite Wilson specifications. All statements about conditioning on an infinite grid follow by first conditioning outside the finitely many active cells involved and then taking conditional expectations, since the finite integrals depend only on their boundary links. Sum (3) on the assigned pieces of the rows. The resulting sum of within-cell $K$ forms is bounded above by the $K_a$ form plus $3\operatorname{tr}(uD_au^t)$ by applying the diagonal comparison separately on each piece. The unassigned faces have zero $K_a$ rows. Thus
$$
             V_a(u)\le\operatorname{tr}(uK_au^t)+Cks .              \tag{4}
$$
This step estimates a sum of conditional variances. Applying (3) to the whole $w$ would require the missing scalar control.

Sum CC247's centered block scores $Z_a(u)$ from (5) there. By conditional centering, independence and the integration by parts against $W_u$,
$$
 \left|E_\nu|Z_a(u)|^2-\operatorname{tr}(uK_au^t)\right|
 +\left|E_\nu\langle W_u,Z_a(u)\rangle-\operatorname{tr}(uK_au^t)\right|
 \le Cke .
$$
The same estimates apply to nonorthonormal $u$ here by the single-row homogeneous bounds and $\operatorname{tr}(uu^t)\le k$. By (4),
$$
 E_\nu|W_u-M_a(u)-Z_a(u)|^2\le Cks,\qquad
 V_a(u)\ge\operatorname{tr}(uKu^t)-Cks .                             \tag{5}
$$
The lower follows also by dropping the nonnegative squared error in the expansion. Apply (3) globally only to $d$. The variance decomposition and $E_\nu W_d=0$ now give
$$
                  E_\nu|M_a(w)-M_a(v)|^2\le Cks .                   \tag{6}
$$

## 3. A grid independent of the measurements

For $v$, (4) holds also on the origin grid. Freeze both grids, $\mathcal C_*=\mathcal C_a\vee\mathcal C_0$. We claim
$$
             E_\nu|U-E_\nu[U\mid\mathcal C_*]|^2
                      \ge\operatorname{tr}(vKv^t)-Cks .            \tag{7}
$$
In each $a$-cell use the scalar orthonormal curl basis $A$ and lift $Q$ of CC247 §2, $d_{\rm lat}Q=A$. Take a matrix $J$ with orthonormal columns spanning the vectors $h$ for which $Qh$ vanishes on the newly frozen links. Replace $A,Q$ by $AJ,QJ$ before repeating over colors. This costs at most $Cb^3$ columns per cell, the number of new constraints. The lifts still have norm $\le Cb$ and the new curls are orthonormal. The restricted projection $P_*$ has diagonal deficit of sum $O(b^3)$ per $a$-cell and also per origin cell, by periodicity of the joint pattern (or by covering by at most sixteen cells).

For clarity, in CC247 (4) the new scores and coordinates are orthogonal compressions of the old vectors, and the new Jacobian errors are compressed on the corresponding sides. The directions vanish on all frozen links and have the same zero Haar divergence, so the score identity is valid given $\mathcal C_*$. In CC247 §3 the matrices $T_i$ compress on both sides and the vectors $M_j$ there on one side. Their Hilbert–Schmidt and directional moment estimates continue to hold. The derivation of CC247 (5) uses only those bounds and the score identity, hence applies with $K_*=3(P_*\circ P_*)/2$. In particular the new scores $Z_*$ have conditional mean zero given both grids. Cross-cell terms vanish by conditioning on all other active cells. The lower from $2E_\nu\langle U,Z_*\rangle-E_\nu|Z_*|^2$ is at least $\operatorname{tr}(vK_*v^t)-Cke$. The diagonal comparison and cell constancy of $v$ give (7).

By nested orthogonal projections, (4) and (7) put both $M_a(v)$ and $M$ within $C\sqrt{ks}$ in second norm of the finer prediction. With (5)–(6) this yields
$$
          \|W_u-M-Z_a(u)\|_{L^2(\nu)}\le C\sqrt{ks}\qquad(u=w,v).    \tag{8}
$$
In replacing the scores below keep $M_a(u)$ until after the replacement. The variable $M$ need not be frozen on the $a$-grid.

## 4. The two noise comparisons

For a test $F(x,Y)$ with first and second derivatives in $x$ bounded in operator norm by $L_1,L_2$, the smooth comparison is
$$
 \left|E_\nu F(W_u,Y)-E_\nu F(M+W_u^0,Y)\right|
                    \le C L_1\sqrt{ks}+ C L_2 k e,\qquad u=w,v .   \tag{9}
$$
Indeed first replace $W_u$ by $M_a(u)+Z_a(u)$ using (5). Condition on the frozen $a$-grid and also on all links outside the finitely many active cells meeting the tested faces. The shift and $Y$ are then fixed. The same block kernels apply since $Y$ is disjoint from those cells and the conditional integrals depend only on the frozen boundaries. Apply the replacement in CC248 §3, subtracting the constant and linear terms separately in every block. Its Hessian price is $CeL_2$ times the sum of the squared coefficient masses, at most $CkeL_2$. The resulting independent compact quadratic form couples to the full reference with squared error $\operatorname{tr}(u(K-K_a)u^t)\le Ck/b$, by Gaussian orthogonal projection. Finally change the shift to $M$ by (6)–(8). Extra independent randomness in the test is allowed.

For (2) one needs to replace the common reference $W_w^0$ by a sum of **independent** references for $v,d$. The required loss is $CL_2k b^{-1/2}$. First $K$ has row sum $3/4$ since $P_{pp}=1/2$. For each origin cell $B$,
$$
       \sum_{p\in B,\ q\notin B} K_{pq}\le Cb^3 .
$$
Indeed $P_0$ has no entries between cells. For each $p$ the outside sum costs at most $3(P-P_0)_{pp}/2$ because $P-P_0$ is a projection. For any row $r$ constant in the origin cells, Jensen by rows and symmetry give
$$
 \|r(K-3I/4)\|_2^2
   \le C\sum_{p,q}K_{pq}|r_p-r_q|^2
   \le C b^{-1}\|r\|_2^2.
$$
In particular $\|vKd^t\|_{\rm op}\le Cb^{-1/2}$ since $vd^t=0$ and both matrices have norm at most one.

Represent the Gaussian curl on all required faces by a matrix times a standard finite normal. In this representation write $B_i,C_j$ for the symmetric matrices of the centered quadratic forms of $v_i,d_j$, respectively, with factor $1/2$ outside the quadratic. Thus $\operatorname{tr}(B_iC_j)/2=(vKd^t)_{ij}$. Compression by a contraction and repetition over three colors give $\|C_j\|_{\rm HS}\le C$ and $\|B_i\|_{\rm op}\le\max_p |v_{ip}|\le Cb^{-2}$. Give the two standard normal sources $X,X'$ cross covariance $tI$ for $0\le t\le1$. Differentiate the test on the sum of their quadratic forms, translated by $M$, keeping $Y$ fixed. The derivative is the expectation of the Hessian paired with the matrix of entries
$$
                       \langle B_i X,C_j X'\rangle .
$$
This follows by differentiating $X'=tX+\sqrt{1-t^2}Z$ with $Z$ independent and integrating by parts in $X,Z$, then taking the endpoint by continuity. The matrix mean has operator norm at most $C b^{-1/2}$, costing $CL_2k b^{-1/2}$. The centered entries have second norm at most $C\|B_iC_j\|_{\rm HS}\le Cb^{-2}$ by ordinary Gaussian pairing. Their matrix costs $CL_2 k b^{-2}$ when the test Hessian has Hilbert–Schmidt norm at most $L_2$. For operator norm alone the latter price is $CL_2 k^{3/2} b^{-2}$, also absorbed in the displayed loss in the stated ranks. Integrate from zero to one. Now use (9) for $v$ in reverse, with the independent $W_d^0$ in the test.

Smooth unit-bounded tests by an independent $\tau$ times a standard $k$-normal. Gaussian integration by parts gives $L_1\le C/\tau$ and the Hilbert–Schmidt Hessian bound $C/\tau^2$ by pairing with any unit matrix in that norm. The smooth costs are therefore at most
$$
       C\big[\tau^{-1}\sqrt{ks}+\tau^{-2}k(e+\mathbf1_{\text{comparison (2)}} b^{-1/2})\big].
$$
Remove this smoothing on $W_w$ by CC249 (8) keeping $Y$ fixed. For (1) do so on the independent reference given $M,Y$. For (2) orthonormalize the nonzero row spaces of $v,d$ separately. Write $v=A_1u_1,d=A_2u_2$ in these bases. Then $A_1A_1^t+A_2A_2^t=I$ by $vd^t=0$. Adding independent standard smoothings on the two bases gives exactly the required smoothing on their sum, even for rank-deficient parts. Apply CC249 (8) separately on $W_{u_1},Y$ and the independent $W_{u_2}^0$, omitting zero ranks. Its integration by parts touches only incident links, disjoint from $Y$ also after the cell enlargement. At no point is the full Jacobian estimate invoked given frozen grid links.

Take $t_0=\beta^{-a}$ in CC249 (8) with $a$ just above $\gamma/3$, the small exponent there sufficiently small, and $\tau=\beta^{-h}$ with
$$
        2\gamma/3<h<(D-\gamma)/2,\qquad
        D=1/200\ \text{in (1)},\qquad D=1/320\ \text{in (2)} .
$$
The smoothing removal powers are $\gamma-(3-\epsilon)a$, $(\gamma+(1+\epsilon)a)/2-h$ and $\gamma-(1-\epsilon)a-h$, all negative. The smooth costs also decay by powers. This proves (1) and (2).

## 5. Uniform loss in the error through arbitrarily small energies

Suppose now $\beta\asymp\log m$ and the supports lie in fixed physical boxes as on [UV235](outside235.md) with its own additional construction hypotheses. Put the two readings in a common even dyadic cube of side $\ell\asymp m$ with its near face at time zero. Let $V$ be its reflected Hilbert map, $R$ the normalized time contraction, and $E=-m\log R$ excluding the null transfer at finite energy. Write $\Pi$ for raw projection onto joint translation invariants. Use [VG264 §§1–2](vacuum264.md) and [MT200 §§1–4](match200.md) with their geometric inputs, without a compact heat bound.

For any varying measurable $|f|\le1$, take either one of the following pairs, in the respective rank ranges,
$$
   (X,h(X))=(M,E_0 f(M+W_w^0))\quad\text{or}\quad
             (U,E_0 f(U+W_d^0)).
$$
Here $E_0$ integrates only the independent reference. In both cases $|h|\le1$. For $z=f(W_w)-h(X)$ and $\epsilon=C\beta^{-\lambda}$ from the respective comparison, we have on the original, unselected law
$$
 \|\Pi z\|_2\le C\epsilon,\qquad
 \|1_{(0,q]}(E)Vz\|\le C q\epsilon^{1/4}\qquad(0<q\le1).           \tag{10}
$$
The same bounds hold after any additional forward wait. No comparison of exponentially small denominators after renormalizing survivors is made.

Indeed $|E_\nu z|\le 2\epsilon$ on every invariant restriction so $\|\Pi z\|_\infty\le2\epsilon$ by testing level sets. Its reflected zero-energy norm equals the raw static norm by VG264 §2. Also $|E_\mu z B|\le 2\epsilon$ for every $Y$-measurable $|B|\le1$. Translate the entire experiment, including its grid, for each translated copy of $z$. For a dyadic $D\asymp\epsilon^{-1/4}$ let $A_D$ average the $D^4$ copies with stride $\ell$ and indices in $\{0,\ldots,D-1\}^4$. Pairs separated by at least two grid steps in some coordinate cost $O(\epsilon)$ and at most $3^4 D^4$ ordered pairs remain. Thus
$$
                    \|A_D z\|_2\le C(D^{-2}+\sqrt\epsilon).
$$
For $qD\le c$ with $c$ sufficiently small, VG264 §2 applied to the enlarged $D\ell$-cube gives
$$
 \|1_{(0,q]}(E)V A_D z\|\le CDq\,\|A_D z\|_2 .
$$
On this band the time average multiplier is at least $e^{-D\ell q/m}$ and each spatial multiplier has modulus at least $1/2$ by the principal-angle cone $|\sin(p_i/2)|\le\sinh(q/(2m))$. The multipliers commute and take $Vz$ to $VA_Dz$ with unchanged near face. This proves (10) in this range. Otherwise $\|R^{\lceil 30b\rceil}Vz\|^2\le C\epsilon$ by the exterior estimate against the reflected copy, while the transfer power on the band is bounded below by $e^{-\lceil30b\rceil/m}$. Since $q>c/D$ this gives (10) too. In particular the error is small relative to the **norm scale $q$** even along arbitrarily rapidly shrinking bands.

Consequently the closed span of all uniformly bounded buffered $W_w$ readings in the rank range of (2) equals that of the corresponding scalar block sums, in the same [SH229 §3](shell229.md) completion. One inclusion uses (2) and the reflected error after the $30b$ wait, the other uses row orthonormalization within the block-constant span. Take all fixed physical boxes and positive buffers and include constants and time translates on both sides. A buffer can absorb the $O(b)$ extension of support. Equivalently, on any common extraction each bounded family has a bounded scalar representative with the same vector and no increase in the number of measurements. The representative can depend on the original test. This identifies the measured subspace, with its spectral projections and its projection of any bounded [UV235 (5)](outside235.md) target. It does not assert a nonzero overlap with that target. The unselected vacuum is simple on this subspace exactly when all the centered bounded scalar tests have vanishing static projections in the same limit, by VG264 §2 and its positive-band bound. For the latter step the $O(q^2)$ bound on squared weight in $(0,q]$ for fixed boxes excludes extra limiting mass at zero.

For raw second-norm units without uniform integrability, a nonvanishing overlap with a fixed **bounded** exterior target still forces a bounded scalar witness by clipping at a fixed large height $A$, at error at most $\|B\|_\infty/A$. Uniform integrability of the squares suffices for convergence of clipped approximations to the full buffered vector by contraction. The claim for arbitrary bounded families is distinct from equality of all unbounded raw-unit spaces.

## 6. Recovering smooth functions of the boundary action

For **fixed** $k$ the closure just identified also equals the closed buffered span of all uniformly bounded, uniformly Lipschitz functions of $M$, without even a tightness condition. Here the Lipschitz constant may depend on the family. The inclusion from $W_w$ follows from (1) and (10). To justify the regularity in this inclusion, replace $h(x)=E_0 f(x+W_w^0)$ by its convolution with a standard normal of width $\rho>0$. Its Lipschitz constant is $O(1/\rho)$, and the uniform error tends to zero as $\rho\downarrow0$ by CC249 (8) for the independent reference, first taking a small singular cutoff then $\rho$ small. Constants are uniform in the finite array at fixed $k$ for sufficiently large $\beta$.

For the other inclusion let $h$ be bounded by one with Lipschitz constant at most one, after a fixed rescaling. Let $\phi(t)=E_0 e^{it\cdot W_w^0}$. For a standard real normal source the variable $t\cdot W_w^0$ has the law $\frac12\sum_j a_j(Z_j^2-1)$ with independent normals and $\sum_j a_j^2=2t^t wKw^t t\le C|t|^2$. Hence
$$
                    |\phi(t)|=\prod_j(1+a_j^2)^{-1/4}
                                    \ge e^{-C|t|^2}.                \tag{11}
$$
All fixed derivatives of $\phi$ are bounded uniformly for fixed $k$. Indeed for unit $t$ the log moment generating function has its constant and linear terms canceled and is bounded by $C z^2\sum_j a_j^2$ at all sufficiently small real $z$ by the same normal product. This bounds all moments of each coordinate.

Take a real even smooth cutoff $\chi$ equal to one near zero with compact support, $T\ge1$. Use Fourier convention $\widehat g(t)=\int e^{-it\cdot x}g(x)\,dx$. Let $L_T$ have transform $\chi(t/T)/\phi(t)$. Its first norm is at most $C_k e^{C_k T^2}$ uniformly in the rows. Indeed bound the multiplier and its derivatives through order $2k+2$ by differentiating the reciprocal using (11) and the moment estimates. Integrate by parts in the inverse transform using $(1-\Delta)^{k+1}$ and absorb the support volume into the exponential. The kernel is real by conjugate symmetry. Put $f_T=h*L_T$. Then
$$
   \|f_T\|_\infty\le C_k e^{C_kT^2},\qquad
   \sup_x |E_0 f_T(x+W_w^0)-h(x)|\le C_k/T .                      \tag{12}
$$
The first convolution followed by noise has multiplier $\chi(t/T)$ by Fubini on the kernels. Its rescaled Schwartz kernel has integral one and absolute first moment $O_k(1/T)$, proving the second bound also for bounded $h$ outside $L^1$. Apply (1) and the reflected estimate to $f_T$ at fixed $T$, take the common cutoff limit first and then $T\to\infty$. This proves the converse inclusion. In particular bounded Lipschitz readings of the sparse boundary scalar suffice and are recoverable, even if the conditional action has an unbounded coherent part.

There is a simpler detector when $M$ **is** tight, for example if $\sup E_\mu |W_w|^2<\infty$ by (3) on $d$ and contraction. Suppose bounded $f(W_w)$ at fixed $k$ have correlations bounded away from zero along a subsequence with centered, uniformly bounded exterior targets, which may depend on cutoff. Then a single scalar block row with a bounded sine or cosine test does too on some subsequence. Indeed (1) and the uniform smoothing just used give a bounded uniformly Lipschitz reading of $M$ with a fixed correlation margin. On a large fixed cube extend these readings periodically after multiplying by a fixed cutoff equal to one on the cube, vanishing near the boundary of the larger period cell. Convolution with product Fejér kernels approximates uniformly to any fixed tolerance with a bounded number of modes, by the common modulus of continuity and concentration of those kernels. Their suprema remain bounded, so tightness pays for the outside. One nonconstant mode has nonvanishing correlation. Apply (9) in reverse for $v$ to that mode. The independent factor $E_0 e^{it\cdot W_v^0}$ is bounded below in modulus by (11) at the bounded chosen frequency since $\|v\|_{\rm op}\le1$. Take the larger real or imaginary part. This gives the single scalar row $t^t v$ of bounded coefficient norm. Without tightness the compact approximation in this last argument need not be uniform.

## 7. Controls, method and decision

Small per-cell variance excess can coexist with a surviving low-energy signal. Outside Wilson theory let $N$ cells have readings $\xi_i+N^{-1/2}B$ with independent standard normals $\xi_i$ and a fair sign $B$. The centered sum divided by $\sqrt N$ is a standard normal plus $B$. Conditional on the sign the noises are independent and the variance excess per cell is only $1/N$. Refresh the noises independently each time. If $B$ is static the bounded sine at frequency one has a nonzero static projection. If the transition keeps $B$ with probability $r=mj/(mj+1)$ and otherwise redraws it, that same projection onto the sign direction has energy $-m\log r\to1/j$ for fixed positive integer $j$. The sign is the only nonconstant positive-transfer mode in this example. The $j=1$ case has a positive limiting edge. Including independent signs for all $j$ gives simple vacuum on the product completion and zero edge by the finite-product sign basis. The extra signs can be invisible to the observed data. These examples leave the dynamics of the scalar and of the invisible sectors free. These are tests of the inference, with no claim of Wilson geometry. The inverse cost also matters. For standard normal noise any uniformly bounded function averaged over it has a response to a pure frequency suppressed by $e^{-|t|^2/2}$ in that mode for periodic tests, so (12) does not admit a uniform bounded-cost inverse on arbitrary frequencies.

For the outside method I inspected Jérôme Dedecker and Bertrand Michel, [Minimax rates of convergence for Wasserstein deconvolution with supersmooth errors in any dimension, §3.1, pp. 10–11, (22)–(23) and start of §3.1.1](https://arxiv.org/pdf/1302.6103#page=10). Their estimator divides a compactly supported multiplier by coordinate error transforms and the upper bound uses derivative growth of the reciprocals. Here the quadratic error coordinates need not be independent and the mixing laws need not have a common moment bound. Equation (12) acts on bounded tests and the inverse is proved directly. Also inspected Julia Slipantschuk, April Herwig, Oliver Junge and Péter Koltai, [From correlations to spectral measures, §3.1, Proposition 3.1 and proof, pp. 9–10, and §3.2, Theorem 3.6 and its construction plan, pp. 11–12](https://arxiv.org/pdf/2612.02649#page=9). Their low-mode estimate uses a cutoff error plus a weighted square sum and balances a growing mode count. Their sharpness construction uses a bounded oscillatory primitive with many modes. Here the multiplier division can cost exponentially in the squared cutoff and the variables live on $\mathbb R^k$. No circle transport exponent is imported. Targeted main searches for plaquette scalar block, conditional scalar curl, sparse boundary scalar and deconvolution Wilson, and the open PR search for Wilson with deconvolution, returned no direct hits. The broader Wilson scalar PR search included the open-gate and consolidation records. Compared [CA245 §2](calibration245.md), CC247–249 and OC268. This search gives no priority inference.

**Decision.** For the bounded finite-rank matching question retain only the conditional scalar action per cell and its coherent sums. In the tight case test the single scalar Fourier readings of §6 against the actual buffered targets and invariant labels on the same law. A positive test would identify survival in that subspace. A vanishing result there would still require checking tightness or using (12) for the larger class. No estimate here makes the residual scalar disappear, establishes totality or identifies an interacting field. After arbitrarily long waits, a fixed relative contraction on the entire complement, simple unselected vacuum on a total match and the general compact simple group problem remain open.
