# Row 2322 · The eighth inverse moment of a local stress insertion

**Scope.** The record is pinned at `7219bbd17acd0496ee2a2a2c26a6706d6104bb35`. Take penalty one and the full input order in the October existence theorem. Fix one resulting family $C$, one refinement $q$, and its table $S$, final object $F$ and phase data for the whole row. Use the periodic, mesh-first reading, physical time unit one, and a real test of fixed compact spatial support. The moment refers to positive energies of the vector for the Ward-normalized spatial difference $X=J_{11}-J_{22}$.

**PROVED (extent of the estimate).** For the nonzero smear (2), the continuum stress laws give a uniform phase bound $\nu_{i,f}((0,u])\le C_f u^6$ and hence finite inverse moments of every order $0<q<6$. At finite Wilson cutoff the two temporal arcs have the positive representation (7). Integrating alternating columns gives a summably small error (15) at growing separation. The signed covariance of the two remaining conditional means in (21) is still uncontrolled at order eight. No pressure or neutral trace estimate is assumed.

**Rejection criteria fixed before the Wilson estimate.** Reject an argument if it gives a finite sum for the local four-dimensional free Maxwell stress difference, fails to annihilate an exactly static addition, or excludes a massive free stress insertion. Require positivity for the two-sided reflected difference. A bounded contribution at each dyadic scale, a finite list of times, and a rearrangement into a covariance or flux of the same unknown size all leave the upper-index-uniform estimate open. Test also that a finite inverse moment can coexist with spectral support down to zero. None of these controls is an input about Wilson infrared dynamics.

## The family, the field and a fixed test

**CHECKED (Codex, theorem search at the two pins).** I found no theorem giving this moment for the periodic reading on this family. The nearest quantitative October theorem, *EveryPhase.light_bound*, bounds the weight of $0<E\le u$ by $M_w u^2$, uniformly in the character, for compactly supported **real-time** field words. Its *inverse_square* corollary bounds the connected heat pairing by $M'_w/t^2$. The index in that theorem describes decay in time. Row 2245 obtains exponential decay by assuming a per-period pressure estimate at the October couplings. Row 2260 checks that extra hypothesis. Fixed-lattice gaps and the strong-coupling results I found give no uniform estimate on the present refinement. [October low-energy bound, lines 208–232][light] · [heat bound, lines 173–192][decay] · [word domain, lines 83–85][words] · [row 2260, lines 13–39, 173–183][checkthermal] · [October release scope, line 26][scope] · [a fixed-cutoff spectral theorem and its continuum criteria, abstract](https://arxiv.org/abs/2611.11534)

**CITED (what is inserted).** Use the defining representation, probability Haar on each link, and one factor $\exp[-\beta(1-\mathrm{ReTr}\,U_p/2)]$ per geometric square, counted once using increasing directions. Write $P=(C.S.\mathrm{period}\ p).\mathrm{val}$, $a=1/d_N$, $n=Pd_N$, and $\beta=C.\mathrm{path}.\beta\,N\,p\,N$. The periodic reading is the public `none` correlation, with `some i` denoting a phase and $i_*=F.\alpha.\mathrm{atPoint}$ the selected phase. The quotient field is $X=F.\mathrm{sector.energy}\,1\,1-F.\mathrm{sector.energy}\,2\,2$, with time index 3 and spatial directions $0,1,2$. The translation Ward normalization is $-\sum_a\int(\partial_a\chi)\langle J_{ab}(y)B(x)\cdots\rangle\,dy=\langle(\partial_b B)(x)\cdots\rangle$ for the specified shell. The trace short-distance coefficient in the public statement is for the centered trace. [Defining SU(2), lines 7–18][su2] · [construction, lines 13–40][construction] · [full order and refinement, lines 26–42][orders] · [Wilson law, lines 20–46][law] · [family implementation, lines 20–45][bridge] · [coordinates, lines 49–64][axes] · [row 2296, §2, lines 22–32][mixedfield] · [stress laws, lines 57–96][stress] · [final object, lines 33–47][final] · [trace, lines 145–149, 168–181][trace]

**CITED (literal lattice representative).** Set $u=S.\mathrm{representative}\ 4\ X$, a linear section of the quotient projection. The token is $(4,u)$. Put $F_4=C.\mathrm{labels.level}\ 4$, $S_4=C.\mathrm{localSection}\ 4$, $L=C.\mathrm{factory}\ 4\ N\ p$, and $h_N=C.\mathrm{path.levels.clock.threshold}\ N$. At the site $o$ the exact insertion is

$$
 O(u,o)=a^{-4}S_4.\mathrm{places}
       \big(F_4.\mathrm{scaled}(h_N^{-1})(L.\mathrm{terminal}^{-1}u),o\big).
 \tag{1}
$$

The scaled frame multiplies coordinate $k$ by $h_N^{-(F_4.\mathrm{grades}\,k)_2}$. At the level $C.\mathrm{ref}\ 4$ the coefficient read from the entries for $L.\mathrm{terminal}^{-1}u$ is exactly $u$. The stencil is the witness's finite integer set $S_4.\mathrm{stencil}$, with all forward edges **whose two endpoints belong to it**, wrapped and translated by $o$. The map $\mathrm{evalC}$ gives its polynomial in link entries and their conjugates. The stencil is signed-permutation stable. These witness data specify (1) without prescribing a numerical list of plaquettes. A single smear has $a^4\sum_o$, and a pair has $a^8\sum_{o,o'}$. [Section and stencil, lines 91–146][local] · [initial and inverse terminal map, lines 71–114][insertion] · [normalized read and exact translates, lines 38–42, 62–98][family] · [frame scaling, lines 58–65][frame] · [quotient section, lines 84–91][section] · [separated smears, lines 73–90][smears]

**PROVED (a real, symmetric representative for the calculation).** Write $c$ for coordinate conjugation, $m$ for the raw signed time mirror and $s$ for exchange of directions 1 and 2. These are commuting real-linear involutions. Fix $u_0=(1+c)(1+m)(1-s)u/8$. Its projection is $X$, by the reality and tensor laws and covariance of projection. This is a fixed linear combination of actual grade-four tokens on the same stencil, with the terminal inverse in (1) applied to each. It makes the cylinder real, time-even and exchange-odd at the transformed anchor, exactly at $N\ge C.\mathrm{ref}\ 4$. For the literal section $u$ the site-reflected token is $mc\,u$. Its finite values need not equal $u$'s. The finite reflection is always $\Theta A(U)=\overline{A(\vartheta^* U)}$ for $\vartheta(\mathbf x,k)=(\mathbf x,-k)$, including the inverse of the time link based at $\vartheta x-e_3$. The public convergence theorem gives the same ordered limits for the projected and original representatives in every separated term, by multilinearity and descent to the quotient. All finite estimates below use the specified $u_0$. [Real and signed covariance, lines 74–98][family] · [descent of conjugation and mirrors, lines 138–166][descent] · [raw reflected token, lines 17–19][reflect] · [quotient rotation and tensor laws, lines 29–48, 57–70][stress] · [public projection and limit, lines 27–55, 89–95][hierarchy] · [row 2245, lines 58–89][thermal]

**PROVED (one explicit $f$ before any cutoff).** Let $\phi(s)$ be the unit-integral bump proportional to $\exp[-1/(1-256(s-1/2)^2)]$ on $|s-1/2|<1/16$, extended by zero. Let $\rho$ be the unit-integral radial bump proportional to $\exp[-1/(1-128^2|\mathbf x|^2)]$ on $|\mathbf x|<1/128$, extended by zero. For $1\le b\le2$, put $\rho_b(\mathbf x)=b^{-3}\rho(\mathbf x/b)$, $\check\rho_b(\mathbf x)=\rho_b(-\mathbf x)$. Fix

$$
 \psi=\int_1^2\rho_b*\check\rho_b\,db,\qquad f(\mathbf x,s)=\psi(\mathbf x)\phi(s).
 \tag{2}
$$

It is real, nonnegative, smooth, of integral one, exchange symmetric, supported in the spatial ball of radius $1/32$ and in time $[7/16,9/16]$. Moreover $\widehat\psi(\mathbf p)=\int_1^2|\widehat\rho(b\mathbf p)|^2db>0$ at every real $\mathbf p$. A zero would make the entire function $b\mapsto\widehat\rho(b\mathbf p)$ zero on an interval, whereas its value at zero is one.

**PROVED (the smear excites the periodic reading).** Row 2296 proves $X\ne0$ in the field quotient and $\omega_i(X)=0$ for every character by axis exchange. The selected Wightman field is nonzero as an operator-valued distribution by injectivity and faithfulness. It has a nonzero vacuum two-point measure. Indeed, if its positive two-point measure vanished, $X(g)\Omega=0$ for every compact spacetime smear. Locality then makes $X(g)$ vanish on the vectors generated in an open region spacelike to $\mathrm{supp}\,g$, dense by Reeh–Schlieder. The common-domain adjoint identity makes $X(g)$ closable, so it vanishes on its domain. Compact test approximation and temperedness then contradict faithfulness. The spatial components used here have the real, time-even adjoint. [Row 2296, lines 171–181][mixed] · [row 2304, lines 105–136][checkmixed] · [faithfulness, lines 117–143][reconstruction] · [common domain, adjoints, locality and faithfulness, lines 126–161][domain] · [Reeh–Schlieder and its separating consequence, §II, especially (2.16)](https://arxiv.org/pdf/1803.04993#page=12)

**PROVED.** In the selected phase let $d\sigma_X(E,\mathbf p)$ be that positive tempered vacuum two-point measure on the forward cone. Translation covariance and positivity give the Fourier representation of the two-point distribution. At a strictly positive time separation $s$ its imaginary-time continuation is the spatial Fourier transform of $e^{-sE}d\sigma_X$. The cone bound makes this integral convergent with every polynomial weight. The spectral continuation agrees with the selected ordered Euclidean two-point function by the reconstruction (equivalently by uniqueness of the positive-energy tube continuation with this boundary). Thus the norm squared of (2) is the integral of $|\widehat\psi(\mathbf p)|^2|\int\phi(s)e^{-sE}ds|^2$ against $d\sigma_X$, strictly positive. The zero-energy subspace in this phase is its vacuum and the phase mean is zero. The same observation gives a strictly positive norm for the **differenced** smear in this phase. On the compact metric character space, continuity of each separated correlation and the common bound on a reflected pair allow dominated convergence along every convergent sequence. The smeared squared norm is therefore continuous and phasewise nonnegative. The phase-average formula and full support therefore make the differenced squared norm strictly positive in the periodic reading. This step works even if the selected character has measure zero. [Character space, lines 34–41][characters] · [reconstruction and phase average, lines 117–143][reconstruction] · [reconstruction for this witness, lines 18–23][reconcore] · [phase heat and vacuum, lines 51–69][every] · [uniform kernel bound, lines 58–73][cap] · [attachment heat pairing, lines 91–108][heatpair]

## Spectral test and controls

**PROVED (scale and sign).** For the periodic continuum OS vector $v_f$, write $d\nu_f(E)=d\langle v_f,P_H(E)v_f\rangle$. The same fixed padding in both halves gives $C_f(t)=\int e^{-tE}d\nu_f(E)$ for $t\ge0$. Translating the right half by $+1$ translates its reflected copy by $-1$. Applying $1-e^{-H}$ on both halves gives

$$
 D_f(t)=\int e^{-tE}(1-e^{-E})^2\,d\nu_f(E)\ge0.
 \tag{3}
$$

It is decreasing. Any phase-dependent static component, including a random constant correlated with the original field, disappears at the level of each differenced vector. If $S_J=\sum_{j=0}^J 2^{10j}D_f(2^j)$, $b_{10}=(2^{10}-1)/10$, interval integration gives

$$
 b_{10}2^{-10}(S_{J+1}-D_f(1))\ \le\
 \int_1^{2^{J+1}}t^9D_f(t)\,dt\ \le\ b_{10}S_J .
$$

By Tonelli the integral to infinity has positive-energy kernel $(1-e^{-E})^2E^{-10}\int_E^\infty u^9e^{-u}du$. On $0<E\le1$ this is comparable with $E^{-8}$, since $1-e^{-E}$ is between $e^{-1}E$ and $E$ and the integral is between two positive finite constants. For $E\ge1$ the kernel is bounded, and $\nu_f$ is finite. The atom at zero contributes exactly zero by (3). Thus boundedness independently of $J$ is equivalent to $\int_{(0,\infty)}E^{-8}d\nu_f(E)<\infty$, or $P_{(0,\infty)}v_f$ belonging to the domain of $H^{-4}$. A $(1+j)^{-1-\epsilon}$ envelope for the weighted terms, or an eventual factor $2^{-10-\eta}$ under doubling for $D_f$, suffices by direct summation. [OS time translation on the positive half, lines 57–71][chamber]

**PROVED (free Maxwell, canonical action $\int F^2/4$).** In this control $X=F_{10}^2+F_{13}^2-F_{20}^2-F_{23}^2$ with squares Wick ordered. The common $F_{12}^2$ and trace terms cancel. Differentiate the photon covariance $\delta_{\mu\nu}/(4\pi^2|x|^2)$ at separated points. At $x=t e_3$ the four listed components have diagonal cross-covariance, each of magnitude $1/(\pi^2t^4)$, positive for spatial pairs and negative for time pairs. Wick's two cross-pairings for each square give $8/(\pi^4t^8)$. Independently, contracting the invariant two-point form with $Q=e_1e_1^\top-e_2e_2^\top$ gives $C_T|x|^{-8}\operatorname{tr}(Q I(x)Q I(x))$, $I(x)=1-2xx^\top/|x|^2$. On the time axis the contraction is $2C_T|t|^{-8}$, and their free-vector value $C_T=16/(2\pi^2)^2$ gives the same coefficient. The ordinary Maxwell trace vanishes at separated points. [Osborn and Petkou, tensor form (2.23)](https://arxiv.org/pdf/hep-th/9307010#page=8) · [free-vector normalization (5.16)](https://arxiv.org/pdf/hep-th/9307010#page=20)

**PROVED.** In (2) the separation has the form $(\mathbf y-\mathbf x,t+s+s')$ with bounded offsets. The separated tensor kernel is smooth and homogeneous of degree $-8$. For time derivatives of orders zero and two, expansion about $t e_3$ gives the leading axial derivative with a uniform error $O_f(t^{-9-k})$ at order $k$, by the mean value theorem on a compact angular neighborhood. Integrating the second derivative over the unit square of the two difference parameters gives

$$
 C_f^{\rm Max}(t)=\frac{8}{\pi^4}t^{-8}+O_f(t^{-9}),\qquad
 D_f^{\rm Max}(t)=\frac{576}{\pi^4}t^{-10}+O_f(t^{-11}).
 \tag{4}
$$

Each weighted dyadic term tends to $576/\pi^4>0$. A spatially constant zero-momentum projection per unit volume integrates the relative spatial displacement over all of $\mathbb R^3$ and instead scales as $t^{-5}$ before differencing, $t^{-7}$ afterwards. Its coefficient is nonzero. At fixed $|\mathbf x|$ the angular average of the tensor factor is $2-8z/3+16z^2/15>0$ on $0\le z=|\mathbf x|^2/(t^2+|\mathbf x|^2)\le1$.

**PROVED (three further controls).** For a free real scalar of mass $m>0$, use its canonical stress difference $:(\partial_1\varphi)^2-(\partial_2\varphi)^2:$. Its vacuum vector has two-particle energy at least $2m$. Its pair-creation amplitude contains $p_1q_1-p_2q_2$, nonzero on an open set, multiplied by the strictly positive spatial Fourier and temporal Laplace factors of (2). Hence $0<D_f(t)\le e^{-2mt}\|v_f\|^2$ and the moment is finite. For a static square-integrable real random variable $Z$, $C_f(t)=\mathbb E Z^2$ and $D_f(t)=0$ exactly. Finally $d\nu=\mathbf1_{(0,1)}(E)E^8dE$ gives $\int E^{-8}d\nu=1$ and positive mass in every interval $(0,\delta)$. These four controls test the criterion only.

## The signed Wilson response on a target torus

**PROVED (sources on separated slabs).** Write $h=d_N$, $k=t d_N$, so one unit and every dyadic $t=R_j$ are exact integer shifts on every mesh. Write $\tau_r$ for translation by $r$ **lattice steps** in this section. Let $r_4=\max_{z\in S_4.\mathrm{stencil}}\|z\|_\infty$. For the undifferenced real smear $W=a^4\sum_o f(\mathrm{place}\,o)O(u_0,o)$ take symmetric endpoint slices

$$
 l=\lfloor7h/16\rfloor-r_4,\qquad u=h-l,\qquad w=u-l .
$$

Both ends of every link fit in $[l,u]$. Take $N\ge C.\mathrm{ref}\ 4$ fine enough that $al\ge1/4$. Use $Y=W-\tau_hW$, $A=\Theta Y$, $G=\tau_kY$. Their intervals are $[-u-h,-l]$, $[l+k,u+h+k]$. Their two empty arcs have lengths $d=2l+k$, $d'=n-2u-2h-k$ between endpoint slices. For all $j\le J$, choose one cofinal tail of the given periods with $P\ge4(R_J+3)$ and a strict spatial margin for the ball and stencil. This leaves both arcs open, $d'\ge d$, and all anchors strictly in the public coordinate chart. The same slabs and padding work at $t+1,t+2$ for the three undifferenced readings. [October schedule, lines 28–41, 67–76, 99–109][schedule] · [row 2245, lines 70–91][thermal]

**PROVED.** At zero sources let $\mathbb E$ be the finite periodic expectation, $C_{N,p}(t)=\mathbb E[\Theta W\,\tau_k W]$. Form the finite Haar integral with exponent $-\beta\sum_p q_p+zA+yG$, where $q_p=1-\mathrm{ReTr}\,U_p/2$. Equation (1) is continuous on a compact configuration space. On a fixed bounded real source neighborhood all first and mixed derivatives are dominated by an integrable constant depending on $N,p$. The integral is strictly positive. Differentiating its logarithm at $z=y=0$ gives $\operatorname{Cov}(A,G)$. Both means vanish by translation of the entire marked term, independently of its undifferenced mean. Reflection carries $\tau_h$ to $\tau_{-h}$. Translating the left shifted term forward by $h$ gives, exactly,

$$
 \partial_z\partial_y\log Z(0,0)
 =\mathbb E[AG]= C_{N,p}(t)-2C_{N,p}(t+1)+C_{N,p}(t+2)=D_{N,p}(t).
 \tag{5}
$$

All derivatives have been taken before any cutoff limit. If one varies anisotropic bare plaquette couplings one differentiates a different polynomial. For signed substitute sources $A',G'$ the mismatch in the Hessians of *linear* sources is exactly $\operatorname{Cov}(A-A',G)+\operatorname{Cov}(A',G-G')$. A nonlinear action deformation also has the expectation of its mixed derivative in the exponent. One needs matching to (5) on these separated smears, including normalization, on the same path.

### Positive transfer and the closing arc

**PROVED (finite Wilson positivity for this insertion).** On a spatial slice write $V,V'$ for its links, $s_x$ for the layer's time links, $A_{\rm sp}(V)$ for the product of spatial Wilson factors and $b_\beta(g)=e^{-\beta}\exp[(\beta/2)\operatorname{Tr}g]$. The trace of an SU(2) matrix is real. A layer weighs

$$
 A_{\rm sp}(V)^{1/2} A_{\rm sp}(V')^{1/2}
 \prod_{e=(x,x+\hat\imath)} b_\beta(V_e s_{x+\hat\imath} (V'_e)^{-1}s_x^{-1}).
$$

Gluing the layers cyclically counts all the plaquettes once. For $\beta\ge0$ the exponential series expresses $b_\beta$ as a nonnegative sum of characters of tensor powers of the defining representation, so it has positive type. The expansion is uniformly convergent. Each character kernel is positive by its finite-dimensional matrix-coefficient Gram formula. Thus convolution with the edge product is positive on the slice $L^2$. Integrating the $s_x$'s inserts the orthogonal gauge-average projection, commuting with the convolution by centrality and Haar invariance. Multiplication on each side by $A_{\rm sp}^{1/2}$ preserves positivity. The resulting continuous symmetric kernel $T$ is Hilbert–Schmidt. The fine tail has $\beta>0$. Its positive normalization is immaterial, provided every marked layer uses the same factor. Denote $Z_*=\mathrm{Tr}(T^n)>0$. [Wilson law, lines 20–33][law] · [gluing, row 2245, lines 80–108][thermal] · [transfer check, row 2260, lines 83–106][checkthermal]

**PROVED.** Let $B$ integrate the $w$ layers from $l$ to $u$ with $W$ inserted, including the time links it uses. End slices are its two arguments. The kernel is bounded by $\|W\|_\infty T^w(V,V')$. Traversing the slab backwards, inverting time links and conjugating the marked function gives $B^*$ by Haar invariance. Here $B=B^*$ because the finite cylinder for $u_0$ is real and time-even, and reflection about $k=h/2$, namely $k\mapsto h-k$, preserves both (2) and the endpoints. This uses exact link reflection even when the center is a half-integer. Spatial axis exchange acts by a unitary involution $S_{12}$ commuting with $T$ and satisfying $S_{12}BS_{12}=-B$. Equivalently the signed slab has kernel $BT^h-T^h B$ in forward order, and its reflected kernel is the adjoint. Positive transfer powers on both empty arcs give its nonnegative reflected trace. Nothing here identifies a finite thermal trace with a vacuum matrix element.

**PROVED (exact spectral formula).** For the unsigned pair put $g_0=2l$, $g'_0=n-2w-2l$. Gluing gives $Z_* C_{N,p}(t)=\operatorname{Tr}(B^*T^{g_0+k}BT^{g'_0-k})$. Choose an orthonormal eigenbasis of the compact positive transfer, also diagonalizing $S_{12}$ on each eigenspace. Group two orders of an unordered pair with $0<\lambda_m<\lambda_b$ and put

$$
 x=d_N\log(\lambda_b/\lambda_m),\qquad
 d\alpha_{N,p}(x)=Z_*^{-1}\sum_{\lambda_m<\lambda_b}
 |B_{mb}|^2\lambda_m^{g_0}\lambda_b^{g'_0}\,\delta_{d_N\log(\lambda_b/\lambda_m)}(dx).
 \tag{6}
$$

The sum defining (6) uses positive eigenvalues only. Zero eigenvalues contribute zero because both gaps, including the shifted gaps, are strictly positive. Equal eigenvalues give a constant term in the unsigned pair, killed by the difference. Positive terms justify the sums, and $B=B^*$ makes the reversed matrix element have the same modulus. The total weight in (6) is at most $C_{N,p}(0)$. Each contributing pair has **opposite** exchange parities. The identity $u+l=h$ gives $g'_0-g_0=n-2h$. The direct term in the unsigned pair has factor $e^{-tx}$ and the reverse term has factor $e^{-(P-2-t)x}$, measured against (6). Taking both forward differences yields

$$
 \boxed{\displaystyle
 D_{N,p}(t)=\int_{(0,\infty)} (1-e^{-x})^2
       \big[e^{-tx}+e^{-(P-4-t)x}\big]\,d\alpha_{N,p}(x).}
 \tag{7}
$$

The second exponential is the closing arc of the **signed** insertion. The variable $x$ is a difference between two transfer energies per physical unit. Both states may be excited. No estimate of their total thermal population has been inserted.

**PROVED (positivity for the literal section as well).** For the bare $u=S.\mathrm{representative}\ 4\ X$, use its own slab operator $B_u$ and let $M_u=B_uT^h-T^hB_u$. Gluing the reflected token $mc\,u$ gives $Z_*D^u_{N,p}(t)=\|T^{d/2}M_u T^{d'/2}\|_{\mathrm{HS}}^2$, including complex conjugation. This proves finite positivity without assuming $u=mc\,u$. In (7) the direct measure for this choice has the coefficients $|(B_u)_{mb}|^2$ of (6), and the return measure has $|(B_u)_{bm}|^2$ in the same formula. The latter is bounded in total mass by $C_{mc\,u,N,p}(0)$, since reflection about the midpoint turns $B_u$ into $B_u^*$ on the same smear. These two zero-shift pairings have the same ordered continuum limit. The real, projected token $u_0$ used in (5)–(7) makes the two measures identical already at finite cutoff.

**PROVED (a cutoff estimate that does survive at growing separation).** For $P\ge2R_J+4$ and the stated fit, the return exponential is at most the direct one at each $R_j$, $j\le J$. For $x>0$ the intervals $[2^{j-1}x,2^jx]$ have disjoint interiors and
$\int_{y/2}^y z e^{-z}dz\ge(3/8)y^2e^{-y}$. Since $1-e^{-x}\le x$, (7) gives the finite-torus estimate

$$
 \sum_{j=0}^J R_j^2 D_{N,p}(R_j)\le \tfrac{16}{3}C_{N,p}(0).
 \tag{8}
$$

The constant is independent of $N,p,J$. The norms $C_{N,p}(0)$ are bounded by a common constant for all sufficiently large refined periods and for $N\ge N_0(p)$, because the separated $t=0$ pair has a full row limit, and those row limits converge to $C_f(0)$. This specifies the quantifiers on the unnormalized estimate. Also, for $L=P-4-t>0$ the return term alone is at most $4e^{-2} C_{N,p}(0)/L^2$ by maximizing $x^2e^{-Lx}$. For the tenth-power partial sum its total cost is at most

$$
 \frac{4e^{-2}}{1-2^{-10}}\,
 C_{N,p}(0)\frac{R_J^{10}}{(P-4-R_J)^2}.
 \tag{9}
$$

Thus making the period large at fixed $J$ disposes of the closing arc even at the requested power. At jointly growing separations this bound also tends to zero when $R_J^5/(P-4-R_J)\to0$ on the stated mesh tails.

**PROVED (what the transfer estimate leaves).** The exact remaining quantity at finite $J$ is $\int K_J\,d\alpha_{N,p}$, with $K_J(x)=(1-e^{-x})^2\sum_{j=0}^J R_j^{10}e^{-R_jx}$. The total weight bound used in (8) gives no eighth inverse power of a positive, small transfer energy difference. Oddness deletes the same-parity matrix elements and the temporal difference kills all exact degeneracies. Matrix elements at *unequal*, arbitrarily close opposite-parity levels still enter with positive weight. After the ordered limits, (3) gives the equivalent annular requirement

$$
 \sum_{j\ge0}2^{8j}\nu_f\big((2^{-j-1},2^{-j}]\big)<\infty .
 \tag{10}
$$

Indeed $E^{-8}$ lies between $2^{8j}$ and $2^{8j+8}$ on the indicated interval. A new estimate on these weights or on the dyadic matrix elements is required for the tenth-power sum.

### Integrating alternating Wilson columns at the October couplings

**PROVED (conditioning that respects axis exchange).** Delete direction-0 links on all time columns with $n_1+n_2$ even. Direction 0 is spatial. The transverse checkerboard closes because $4\mid n$, and it is invariant under $1\leftrightarrow2$. Let $V$ contain all retained links, $\pi$ their actual Wilson marginal. A spatial $0j$ square, $j=1,2$, contains at most one deleted link. A $03$ square couples the consecutive deleted variables $x_i,x_{i+1}$ on a *single* column. Consequently at fixed $V$ the columns are independent **rings**, with positive site weights $w_i(x_i)$ and nearest-neighbor factors

$$
 K_i(x,y)=\exp\{\beta\chi(x\,b_i y^{-1}c_i^{-1})\},\qquad
 \chi(g)=\mathrm{ReTr}\,g/2 .
$$

Here $b_i,c_i$ are the two retained time bonds, and $K_{n-1}(x_{n-1},x_0)$ is included. Every constant factor from the Wilson action cancels in the normalized conditional law. This is a direct plaquette decomposition on the October torus. Row 2216 used the infinite-volume state at each **SA** cutoff. [Wilson plaquettes, lines 20–33][law] · [parity of the October side, lines 28–41, 67–76][schedule] · [row 2216, lines 73–95][columns]

**PROVED (both marks survive).** Put $F_A=\mathbb E[A\mid V]$, $F_G=\mathbb E[G\mid V]$, with $A,G$ the signed marks of (5). The law of total covariance gives

$$
 D_{N,p}(t)=\operatorname{Cov}_\pi(F_A,F_G)
             +\mathbb E_\pi[\operatorname{Cov}(A,G\mid V)] .
 \tag{11}
$$

In particular $F_A$ is the difference of two reflected conditional means, and $F_G$ the difference of two translated conditional means. Time translations and the site mirror act on this same retained sigma-algebra. Equation (11) also follows by differentiating the conditional generating integral with both marks, then integrating against $\pi$ and differentiating its logarithm. The mixed derivative of the **conditional** log is precisely the second term. [Row 2216, lines 73–93, 127–158][columns]

**PROVED (two paths around each ring).** In a column segment with fixed endpoints, propagate towards the right endpoint. Each normalized transition has the form $K_i(x,y)w_{i+1}(y)H_{i+1}(y)dy/H_i(x)$, with $H$ the actual remaining partition integral. Two different left endpoints give row likelihood ratios with maximum-to-minimum ratio at most $e^{4\beta}$, since $e^{-\beta}\le K_i\le e^\beta$. For a unit-mean likelihood ratio in $[l_0,u_0]$, bounding its positive excess over 1 by the secant line gives total variation at most $(1-l_0)(u_0-1)/(u_0-l_0)$. At fixed $D=u_0/l_0$ maximizing over $l_0$ gives $(\sqrt D-1)/(\sqrt D+1)$, by $D l_0+1/l_0\ge2\sqrt D$. Thus one step contracts total variation by at most $q=\tanh\beta<1$, also backwards. With the opposite endpoint held fixed, the law on an entire observed interval changes by at most $q^r$ when a boundary variable $r$ steps away changes. To obtain this bound, propagate to the near end of the interval, then apply the common conditional future kernel. Positive beta on the fine tail suffices here.

**PROVED.** Condition on the shared columns' hidden variables throughout $I_A=[-u-h,-l]$. Their complement on each ring is a bridge from the final to the initial value of that interval, containing $I_G=[l+k,u+h+k]$. Vary one endpoint, then the other. The variation on $I_G$ is at most $q^d+q^{d'}$ per shared column. Product measures differ by at most the sum of their variations, and columns used on only one side may be integrated first. The oscillation of the conditional $G$-mean is at most $2M_G n_\cap(q^d+q^{d'})$, where $M_A=\|A\|_\infty$, $M_G=\|G\|_\infty$ and $n_\cap$ counts shared deleted columns. Multiplying its deviation from its mean by $A$ proves

$$
 |\operatorname{Cov}(A,G\mid V)|
 \le 2M_A M_G n_\cap(q^d+q^{d'}).
 \tag{12}
$$

Independence of the hidden columns is used **conditionally**. The two arc distances enter separately, without replacing the closure by an independent boundary.

**PROVED (localized retained means).** Take $L_0=\lfloor\min(d,d')/3\rfloor$. Let $f_A,f_G$ be the conditional means of the signed sources given only the retained data they use and the retained staples of their columns in their time intervals padded by $L_0$ on each end, including transitions to the endpoints. The extra staple layer costs at most one further time step, so take $d,d'$ large enough to leave the two padded windows disjoint. There is just a one-plaquette enlargement in the transverse directions. Given those local data, the laws on the observed deleted links for different remote data are mixtures of bridges between the nearby endpoints. By the preceding two-endpoint bound their expectations have diameter at most $4M_A n_A q^{L_0}$, where $n_A$ is the number of participating columns, and likewise for $G$. Therefore these are bounds on $\|F_A-f_A\|_\infty,\|F_G-f_G\|_\infty$. The exact signed error is

$$
 \begin{split}
 D_{N,p}(t)&=\operatorname{Cov}_\pi(f_A,f_G)+\mathcal E_{N,p}(t),\\
 \mathcal E_{N,p}
 &=\mathbb E_\pi\operatorname{Cov}(A,G\mid V)
   +\operatorname{Cov}_\pi(F_A-f_A,F_G)
   +\operatorname{Cov}_\pi(f_A,F_G-f_G),\\
 |\mathcal E_{N,p}|&\le M_AM_G
 \big[2n_\cap(q^d+q^{d'})+4(n_A+n_G)q^{L_0}\big].
 \end{split}
 \tag{13}
$$

The last line uses Cauchy–Schwarz and the sup norm bound for a standard deviation. Both local means have mean zero in $\pi$. [Row 2216, lines 114–158, especially (9)][columns]

**PROVED (the running slope and the price of the actual token).** Two October estimates are needed before converting (13) to a cutoff-uniform bound. First, the actual bare Wilson coefficient obeys $\beta/\log d_N\to b_*=2b_0=11/(3\pi^2)<1/2$, uniformly in $p$. In the defining SU(2) colors the orthonormal inner product is $-\mathrm{Tr}(XY)/2$. The matrices $i\sigma_j$ are orthonormal, and their brackets have coefficients $-2\varepsilon_{ijk}$. Hence the Casimir is $-\sum_j\operatorname{tr}(\operatorname{ad}_j^2)/3=8$, and the source slope is $11 C_A/(24\pi^2)$. This calculation fixes the normalization on these tori. Choose any $b_*<c_*<1/2$. Uniformly for all fine $N$,

$$
 \gamma_{N,p}=-a^{-1}\log\tanh\beta
 =a^{-1}\log\frac{1+e^{-2\beta}}{1-e^{-2\beta}}
 \ge 2a^{-1}e^{-2\beta}\ge 2a^{2c_*-1}.
 \tag{14}
$$

The logarithm bound follows by integrating $2/(1-y^2)$ from 0 to $e^{-2\beta}$. [Public slope proof, lines 16–25][hierarchy] · [one-loop coefficient at the actual level, lines 13–28][running] · [color normalization, lines 39–62 and 179–184][colors] · [row 2313, lines 268–274][anchor]

**PROVED.** Second, for every fixed $\delta>0$ the signed smear satisfies $M_A,M_G\le C_{f,\delta}a^{-4-\delta}$ uniformly in $p,k$ on the fine tail. At grade four, *terminal_ball* gives $\|L.\mathrm{terminal}^{-1}u_0\|\le a^{-\delta/2}$ there. The maximum over frame indices of $h_N^{-(F_4.\mathrm{grades}\,i)_2}$ is $O_\delta(a^{-\delta/2})$, since $h_N^{-1}\le\sqrt{\widehat\beta_N}$, $\widehat\beta_N=\mathrm{bar}+b_*\log d_N$, and the set of indices is fixed and finite. Each basis section polynomial has a fixed sup bound from the sum of its absolute coefficients, since all link entries have modulus at most one. Equation (1), linearity, and $a^4\sum_o|f(\mathrm{place}\,o)|=O_f(1)$ prove the claim for each of the two translates. The number of columns meeting the spatial ball and its fixed stencil is $O_f(a^{-3})$. This argument accounts for the inverse terminal map even where single-cutoff sup norms diverge. [Terminal inverse, lines 65–125][terminal] · [calendar and threshold, lines 75–86][threshold] · [scale, lines 99–115][scale] · [polynomial section, lines 91–114][local]

**PROVED (a Wilson gain, with its range).** Since $d'\ge d$, $ad\ge t+1/2$, and $q^{-1}$ is bounded on the fine tail, (13)–(14) give

$$
 |\mathcal E_{N,p}(t)|
 \le C_{f,\delta} a^{-11-2\delta}
      \exp[-\gamma_{N,p}(t+1/2)/3]
 \le \varepsilon_{a,m}\,e^{-mt}
 \tag{15}
$$

for every fixed $m>0$, all sufficiently fine meshes, all grid separations $t\ge0$ with $P\ge 2t+4$ and the stated fit. One can take $\varepsilon_{a,m}=C_{f,\delta}a^{-11-2\delta}\exp[-a^{2c_*-1}/3]$ once $2a^{2c_*-1}/3\ge m$. It tends to zero faster than every power of $a$. In particular the **error** in the requested partial sum costs at most $\varepsilon_{a,m}\sum_{j\ge0}2^{10j}e^{-m2^j}$, independently of the upper index. This gain uses the Wilson crossing kernel and its actual running. The exact remainder after exploiting the gain is $\operatorname{Cov}_\pi(f_A,f_G)$ in (13), under the interacting retained-link marginal.

**PROVED (attempt on the odd part of that remainder).** The Wilson law and both retained windows are invariant under $s=1\leftrightarrow2$, and all time shifts commute with $s$. Since both sources are odd, changing variables in each conditional expectation gives versions with $f_A(sV)=-f_A(V)$, $f_G(sV)=-f_G(V)$. In particular $(I-s)/2$ on **each** mean preserves the entire desired covariance. Explicitly it equals $\frac14\int(f_A(V)-f_A(sV))(f_G(V)-f_G(sV))\,d\pi(V)$. The integrand is even. The direction-0 checkerboard achieves this without averaging two different marginal laws. If deleting directions 1 and 2 instead, toss a fair independent choice and let $s$ exchange the two tagged marginal spaces. The conditional means are then odd on their disjoint union, with the product still inside the same expectation. Replacing that expectation by a product of the two zero means loses the response.

**PROVED (a second slab integration).** Put cuts in *both* blank arcs between the localized windows. Lift both local means to the original Wilson configurations. Given all spatial boundary links on both cuts, the two interiors factor by layer gluing. For a local spatial box, condition also on all lateral and outside data $\eta$. Denote the seam variables by $z$. The joint law $\Pi$ includes both slab partition integrals, with density in $z$ proportional to $K_-(\eta,z)K_+(z,\eta)$. Integrating the marked slabs yields exactly $\operatorname{Cov}_\pi(f_A,f_G)=\operatorname{Cov}_\Pi(K_-^{f_A}/K_-,K_+^{f_G}/K_+)$. This is the two-sided response of row 2216 (12). Across a whole blank slice of $b$ spatial bonds, the crossing Boltzmann product lies between $e^{-b\beta}$ and $e^{b\beta}$ after removal of constants. Repeating the likelihood-ratio bound gives $\tanh(b\beta)$ per step. A box covering even our fixed physical support takes $b\gtrsim a^{-3}$, so its guaranteed physical rate $-a^{-1}\log\tanh(b\beta)\to0$ by (14)'s logarithm formula. Cutting a smaller part leaves the joint exterior covariance. This estimate stops with the two odd conditional means coupled through $\Pi$. [Row 2216, lines 183–233, equations (12)–(15)][columns]

### Testing conservation against the same response

**PROVED (finite-region flux).** Against spectators on the other separated slab set $K_\mu(x)=x_1J_{\mu1}(x)-x_2J_{\mu2}(x)$. Conservation and the product rule give $\partial_\mu K_\mu=X$ (summed over $\mu$). For a region $Q$ away from the spectator support,

$$
 \int_Q fX=\int_{\partial Q}f\,n_\mu K_\mu\,dS-\int_Q(\partial_\mu f)K_\mu\,dx .
 \tag{16}
$$

Here one may first pair the other slab, so the kernel on $Q$ is smooth. A smooth cutoff gives the corresponding shell integral. A box strictly containing the support of $f$ has zero surface term and leaves the second integral at full strength. In fact $\int -x_b\partial_\mu f=\delta_{\mu b}$ for this unit-integral compact smear. Thus the weights multiplying the diagonal stresses still have a nonzero zero-momentum read. When the surface meets the smear, its flux must also be retained. Apply (16) to the **difference** on each slab, with the time shifts acting on every term. [Conservation and shell normalization, lines 57–96][stress]

**PROVED (exact mesh defect).** Choose real lattice representatives $J^a_{\mu b}$ for the stress multiplet using (1). Average the whole multiplet over conjugation, the time mirror and the axis exchange with their tensor actions on its indices, so $J^a_{11}-J^a_{22}$ uses exactly $u_0$. On a chart avoiding the period seam put $\nabla^-_\mu h(x)=[h(x)-h(x-ae_\mu)]/a$, $\mathcal R_b^a=\sum_\mu\nabla^-_\mu J^a_{\mu b}$, and

$$
 K_\mu^a(x)=(x_1+a\delta_{\mu1})J^a_{\mu1}(x)
             -(x_2+a\delta_{\mu2})J^a_{\mu2}(x).
$$

Direct subtraction gives

$$
 X^a=\sum_\mu\nabla^-_\mu K_\mu^a-x_1\mathcal R^a_1+x_2\mathcal R^a_2 .
 \tag{17}
$$

Summing with $a^4 f$ over lattice sites of $Q$ gives an interior term $-a^4\sum_{x,x+ae_\mu\in Q}(\nabla^+_\mu f)(x)K_\mu^a(x)$. Every crossing edge adds $a^3 f(x_{\rm in})K_\mu^a(x_{\rm base})$ with outward sign, plus the volume sum of the two displayed defects with their signs. A global use of $x_b$ on the torus would add its jump at the seam. For separated smooth tests, summation by parts moves the defect onto differences of test functions. At fixed suitable $P$ these converge in $C^\infty$ on a common compact set to the derivatives. The finite-smear functionals there are pointwise convergent by the full mesh theorem and hence equicontinuous by uniform boundedness on $C^\infty_K$. This justifies replacing those difference tests in the mesh limit. After the period limit the defect vanishes against fixed separated spectators by continuum conservation. At variable separation or for a truncated region one must keep (17), including its boundary term. Spatial exchange makes Maxwell’s stress difference odd as well, and the Maxwell stress obeys the same conservation identity. Equations (4) and (16) therefore exhibit a nonzero response at the marginal dyadic power even with both identities imposed. [Derivatives at a separated slot, lines 118–140][slot] · [fixed-smear convergence, lines 73–90][smears] · [row 2260, lines 100–116][checkthermal]

## How far the continuum infrared estimates go

**PROVED (applying the existing word estimate to this Euclidean smear).** In each phase use the same $f$ as a compact real-time test $g$, so its Fourier transform is one at zero. On the part of the forward cone with $E\le u_*$, for some fixed $u_*>0$, $|\widehat g|\ge1/2$. The Euclidean multiplier from (2) has modulus at most one there. The two measures are obtained from the same positive Wightman two-point measure by these respective squared multipliers. Consequently the October $M_g u^2$ bound transfers to $\nu_{i,f}((0,u])\le4M_g u^2$ for $0<u\le\min(1,u_*)$. In particular it gives $D_f(t)=O_f(t^{-4})$ after the limits, since the connected heat kernel is $O(t^{-2})$ by integration of this sublevel bound, and $E^2 e^{-tE/2}=O(t^{-2})$. The constants are uniform in the characters. Below, the tensor and conservation laws improve this estimate for $X$. [October word estimate, lines 197–232][light] · [phase contours and attachments, lines 117–132][almanac] · [continued physical stress, lines 81–95][force]

**PROVED (a stress-specific lower moment and a scalar spectral remainder).** Use $s=E^2-|\mathbf p|^2$. In a phase let $d\rho_0(s),d\rho_2(s)$ denote the two positive invariant-mass measures on $s>0$ in the following normalization. Absorb all constant shell normalization factors into the measures. With $\Delta=p_1^2-p_2^2$, $r=|\mathbf p|$, the *unsmeared* positive-energy spectral measure of $X$ on the timelike cone reads

$$
 \frac{d^3\mathbf p}{2\sqrt{s+r^2}}\left[
      L_0(s,\mathbf p)\,d\rho_0(s)+L_2(s,\mathbf p)\,d\rho_2(s)\right],
\quad L_0=\Delta^2,\quad L_2=2s^2+2s(p_1^2+p_2^2)+\tfrac23\Delta^2 .
 \tag{18}
$$

For clarity, in the rest frame conservation leaves a symmetric spatial tensor. Rotation invariance splits its positive spectral form on scalar and traceless symmetric tensors, with one positive measure on each irreducible summand. Boost the two projectors and absorb the common inverse $s^2$ from their two transverse projectors into the two rest measures. Equivalently use the polynomial spatial block $P_s=sI+\mathbf p\mathbf p^\top$. Contracting with $Q=\mathrm{diag}(0,1,-1)$ gives $(\operatorname{tr}(Q P_s))^2$ and $\operatorname{tr}(Q P_s Q P_s)-(\operatorname{tr}(Q P_s))^2/3$. Expanding the rank-one term gives (18). This uses the measure form of the stress Källén–Lehmann representation, allowing massive atoms. The October continuation multiplies *both* spatial diagonals by $-1$ in its Minkowski-normalized stress. This common sign disappears in (18). [Stress spectral representation, Karateev (3.49)–(3.52)](https://arxiv.org/pdf/2012.08538#page=22) · [October Wick factors, lines 19–32, 205–231][tensor] · [phase tensor, positivity and conservation, lines 81–95][force]

**PROVED (the null orbit).** Besides the discarded zero four-momentum, the light cone can contribute $\kappa\Delta^2\,d^3\mathbf p/(2r)$, $\kappa\ge0$. To see completeness of this term, restrict the positive tensor-valued spectral measure to the nonzero null orbit. It has a covariant density relative to invariant shell measure. Indeed, convolution with a smooth unit-integral compact group test, acting on the measure *and* its tensor indices, preserves the equivariant measure and smooths it along this transitive orbit. In local coordinates this is integration along the fibers of the submersion $g\mapsto gp$. At a fixed null $p$, conservation puts the range of the positive matrix density in $\mathrm{Sym}^2(p^\perp)$. Each null rotation preserves the density by congruence, hence acts unitarily in its inverse metric on its range. Such a rotation is unipotent on finite tensors, so it fixes the range pointwise. In a basis $p,e_1',e_2'$ of $p^\perp$, the null rotations send $e_a'\mapsto e_a'+c_a p$ with the two $c_a$'s arbitrary. The only symmetric quadratic tensors fixed by all these substitutions are multiples of $p\otimes p$, by equating the coefficients linear in $c_1,c_2$. Positivity and Lorentz transport therefore give exactly the stated nonnegative multiple on the orbit. This handles a possible massless pole explicitly.

**PROVED (uniform order six for the cumulative weight).** Multiply (18) and the null term by the squared multiplier of (2). On a fixed compact momentum patch with $1\le p_1\le3/2$, $|p_0|,|p_2|\le1/4$ (here $p_0$ is the *spatial* source coordinate 0), and $0\le s\le1$, this multiplier has a positive minimum. Both $L_0,L_2$, and the light-cone $\Delta^2$, have positive lower bounds on the patch. Its shell volume also has a uniform positive lower bound. Hence

$$
 \kappa+\rho_0((0,1])+\rho_2((0,1])\ \le\ C_f\|v_{i,f}\|^2.
$$

These norms have a common upper bound by the separated phase kernel estimate for (2). For $0<E\le u\le1$, both polynomials in (18) are at most $C u^4$, the light-cone polynomial obeys the same bound, and on each shell the volume in the spatial ball $r\le u$ is at most $\int_{r\le u}d^3\mathbf p/(2r)=O(u^2)$. The multiplier is bounded by one. Combining these estimates gives

$$
 \nu_{i,f}((0,u])\le C_f u^6,\qquad
 \int_{(0,1]} E^{-q}d\nu_{i,f}<\infty\quad(0<q<6).
 \tag{19}
$$

The second assertion follows by summing on the dyadic energy shells. The bounds hold uniformly in phase and hence also in the periodic reading. Integrating the cumulative estimate against $t e^{-tu}$ gives $C_f(t)-\nu_f(\{0\})=O_f(t^{-6})$ for $t\ge1$, with the finite norm bounding the high-energy part exponentially. Splitting the heat factor in (3) in half then gives $D_f(t)=O_f(t^{-8})$ in the continuum. This gain uses covariance, positivity and conservation of the registered stress. Maxwell satisfies it too. [Uniform separated estimate, lines 58–73][cap]

**PROVED (the two powers still needed).** For $s>0$ small, the shell integral of $E^{-8}L_b$ with the multiplier of (2) and $E\le1$ is comparable to $s^{-1}$ for **each** $b=0,2$. For the upper bound use $L_b=O(E^4)$ and
$\int_0^\infty r^2(s+r^2)^{-5/2}dr=\mathrm{const}/s$.
For the lower bound use $\sqrt{s}\le r\le2\sqrt{s}$ and a fixed angular patch where $|\Delta|\ge c r^2$. The multiplier is bounded below near zero, $L_b\gtrsim s^2$, $E^{-8}\gtrsim s^{-4}$, and the patch has shell volume $\gtrsim s$. A nonzero null coefficient gives the divergent radial integral $\int_0^\delta r^{-3}dr$ on the same angular patch. Thus a second exact form of the missing Wilson estimate is

$$
 \kappa=0,\qquad
 \int_{(0,1]}\frac{d\rho_0(s)+d\rho_2(s)}{s}<\infty .
 \tag{20}
$$

For the mixture one averages these positive shell contributions, equivalently using its averaged measures. For a single phase the measures are that phase's. Local finiteness at $s=0$ in (19) falls short of (20). The short-distance OPE is quantified at $r\downarrow0$ with separated spectators and supplies no bound on this inverse invariant-mass weight. [October OPE quantifiers, lines 70–80][ope]

**PROVED (size of the missing gain).** Write $G(z)=\rho_0((0,z])+\rho_2((0,z])$. Tonelli applied to $s^{-1}=1+\int_s^1 dz/z^2$ gives $\int_{(0,1]}dG(s)/s=G(1)+\int_0^1G(z)\,dz/z^2$. Thus $\kappa=0$ and $G(z)\le C_f z/[\log(e/z)]^{1+\epsilon}$ for all sufficiently small $z$, with a fixed $\epsilon>0$, would suffice. In free Maxwell, tracelessness removes the timelike scalar channel. The homogeneous stress two-point measure scales as $\sigma_X(\lambda B)=\lambda^8\sigma_X(B)$. The shell measure scales as $\lambda^2$ and each polynomial in (18) as $\lambda^4$. Hence the null coefficient vanishes by homogeneity and the timelike spin-two measure satisfies $\rho_2(\lambda^2 A)=\lambda^2\rho_2(A)$. Its finite cumulative mass on $(0,z]$ is exactly $cz$, with $c>0$ by (4). The invariant-mass integral diverges logarithmically, in agreement with the local time calculation. Equation (15) gives the Wilson gain on the integrated columns only. Obtaining even the indicated logarithmic improvement for the remaining full-law response is open.

## Common refinement, phase inference and iteration

**PROVED (partial sums on a common refinement).** Let $p_m$ denote the volume index of the single refined October order. For a given finite $J$ take its tail with $P_m\ge4(R_J+3)$. At each such $p_m$ take the full tail in $N$ that fits the fixed degree-four stencil, mirrors and all the translates through $R_J+2$. The shifts are integers times $d_N$, the coordinate chart is strict, and all two-point products are tests on separated compact sets. Thus they are literally the same fixed tests in the public mesh limit. The bump widths and source normalization are fixed throughout. The two differences are finite linear combinations. In particular

$$
 S_J=\lim_{m\to\infty}\lim_{N\to\infty}\sum_{j=0}^J R_j^{10}D_{N,p_m}(R_j)
    =\lim_{m\to\infty}\lim_{N\to\infty}\sum_{j=0}^J R_j^{10}
         \operatorname{Cov}_{\pi_{N,p_m}}(f_{A,j},f_{G,j}).
 \tag{21}
$$

In the second equality the error in (15) already tends to zero at fixed suitable $P_m$. By (9) the same $S_J$ is obtained by taking the outer limit of the **inner limsup**, or the inner liminf, of $\int K_J\,d\alpha_{N,p_m}$. That conclusion requires no separate mesh limit for the direct and return pieces. For weights $R_j^{q+2}$, $0<q<6$, (19) gives a common bound after these ordered limits, since $\sum_j R_j^{q+2}D_f(R_j)\lesssim_f\sum_j2^{(q-6)j}$. For weights $R_j^{10}$, a common bound on the last member of (21) would prove the desired result by monotone convergence in $J$. No such bound was obtained. [Full mesh before volume, lines 83–90][smears] · [single witness and full mesh sequence, lines 13–39][construction] · [check of the limit order, row 2260, lines 108–116][checkthermal]

**PROVED (what reaches a phase).** Uniform domination on each fixed separated support permits Fubini in the mixture formula. In particular $D_f(t)=\int D_{i,f}(t)\,d\mu(i)$ with each integrand nonnegative. Equivalently the spectral weights of the differenced vectors average, by uniqueness of Laplace transforms of finite positive measures. The phase means of $X$ are zero. Thus even $C_f(t)\to0$ here by phase vacuum uniqueness and domination by the common reflected norm. For a field with nonzero phase-dependent means the difference in (3) still kills their contribution exactly. A finite periodic eighth moment would give finiteness in almost every phase by Tonelli. It would reach the particular selected point, for example, if its singleton has positive measure or if a common bound on partial sums is proved on a full-measure set of characters. In the latter case continuity of each finite partial sum and full support extend the bound everywhere. Finiteness of the integral by itself gives neither of these extra hypotheses. The full-support step used to prove a *strictly positive* periodic norm in (2) does not yield a pointwise upper bound for an infinite sum. [Full support, continuity and mixture, lines 123–134][reconstruction] · [phase vacuum and heat, lines 51–69][every]

**ARGUED (what would justify iteration).** An estimate for one $X$ would bound the weight of its low-energy intervals. To reach order $q>8$ one needs a common bound on partial sums with $R_j^{q+2}$, or an estimate on the new vector obtained by applying $H^{-4}$ to the excited part of $v_f$. That vector need not have a known localized lattice representative. Even finiteness of every inverse moment of a single vector permits spectral support down to zero, as $e^{-1/E}\mathbf1_{(0,1)}dE$ illustrates. A sufficient mass criterion is $\int_{E>0} E^{-2k}d\nu_w\le C_w m^{-2k}$ for all $k$, one $m>0$, on a dense set of centered joint words in one identified phase. Indeed $\nu_w((0,b])\le C_w(b/m)^{2k}$ for $b<m$, and the bounded spectral projections then vanish on the whole excited space by density. None of the single-stress estimates gives this common scale or controls the other words.

**CHECKED (Codex, verification scope).** The two independent Maxwell calculations are the axial Wick contraction and contraction of the tensor two-point form. The new analytic bounds are written proofs. On the specified Mac mini the SSH alias did not resolve and loopback SSH failed host-key verification. I used the local machine's installed Lean 4.36.0 directly, in the assigned replay directory, with one job and the 4000 MB cap. The final preflight showed 68 percent free memory, and the kernel exited 0. The six finite stress and color identities and the coefficient check of the linear torus exponents are in [R2322.lean](../ym4d-cmten-infrared-stress/R2322.lean), with [the full kernel output](../ym4d-cmten-infrared-stress/R2322.log). No numerical sampling or new build of the October release was used. No independent review of the new Wilson or tensor estimates was performed in this row.

```text
'R2322.wickAxial' does not depend on any axioms
'R2322.maxwellDifference' does not depend on any axioms
'R2322.spatialTraces' does not depend on any axioms
'R2322.angularNumerators' does not depend on any axioms
'R2322.colorTrace' does not depend on any axioms
'R2322.slopeArithmetic' does not depend on any axioms
'R2322.arcCoefficients' does not depend on any axioms
```

[light]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/EveryPhase/Light.lean#L197-L232
[decay]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/EveryPhase/Decay.lean#L173-L192
[words]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/EveryPhase/Polynomials.lean#L83-L85
[scope]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/README.md#L26
[orders]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Extraction/Orders.lean#L26-L42
[construction]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/Construction.lean#L13-L40
[law]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/PublicWilson.lean#L20-L46
[bridge]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/WilsonBridge.lean#L20-L45
[axes]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/PublicTheory.lean#L49-L64
[stress]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Euclid/Stress.lean#L29-L96
[final]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Spec/Closed.lean#L33-L47
[trace]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/ChallengeSpec.lean#L145-L181
[local]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Source/Local.lean#L91-L146
[insertion]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Source/Insertion.lean#L71-L114
[family]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Source/Construction.lean#L38-L98
[frame]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Labels/Reference.lean#L58-L65
[section]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Euclid/Null.lean#L84-L91
[smears]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/PublicWilson.lean#L73-L90
[reflect]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Extraction/Pairs.lean#L17-L19
[hierarchy]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/HierarchyBridge.lean#L16-L95
[characters]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/ChallengeSpec.lean#L34-L41
[reconstruction]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/ChallengeSpec.lean#L117-L143
[domain]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/PublicTheory.lean#L126-L161
[every]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/EveryPhase/Extension.lean#L51-L79
[cap]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Work/B11.lean#L58-L73
[heatpair]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/EveryPhase/Projection.lean#L91-L108
[schedule]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Lattice/Scale.lean#L28-L109
[running]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Pert/Asymptotics/RawAxis.lean#L13-L28
[colors]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Gauge/Colors.lean#L39-L184
[terminal]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Work/D01.lean#L65-L125
[threshold]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/History.lean#L75-L86
[scale]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Lattice/Scale.lean#L99-L115
[almanac]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/EveryPhase/Pack.lean#L117-L132
[force]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/EveryPhase/Implement.lean#L81-L95
[tensor]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/EveryPhase/Tensor.lean#L19-L231
[ope]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/ChallengeSpec.lean#L70-L80
[descent]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Euclid/Null.lean#L138-L166
[chamber]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/OS/Dynamics.lean#L57-L71
[su2]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/ConcreteSU2.lean#L7-L18
[slot]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Euclid/Differential.lean#L118-L140
[reconcore]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Independent/Core.lean#L18-L23
[checkthermal]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/7219bbd17acd0496ee2a2a2c26a6706d6104bb35/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-checkthermalport-opus.md?plain=1#L13-L183
[mixedfield]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/7219bbd17acd0496ee2a2a2c26a6706d6104bb35/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-mixed-growth.md?plain=1#L22-L32
[mixed]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/7219bbd17acd0496ee2a2a2c26a6706d6104bb35/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-mixed-growth.md?plain=1#L171-L191
[checkmixed]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/7219bbd17acd0496ee2a2a2c26a6706d6104bb35/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtek-checkmixedgrowth.md?plain=1#L105-L136
[thermal]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/7219bbd17acd0496ee2a2a2c26a6706d6104bb35/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-thermalport-astra62.md?plain=1#L58-L108
[columns]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/7219bbd17acd0496ee2a2a2c26a6706d6104bb35/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-localspec-astra62.md?plain=1#L73-L233
[anchor]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/7219bbd17acd0496ee2a2a2c26a6706d6104bb35/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtel-october-anchor.md?plain=1#L268-L274

RESULT: PROVED a nonzero periodic stress vector, the eighth-moment criterion and its free controls, the exact positive Wilson two-arc formula (7), the uniform conditional-error estimate (15), and finite inverse moments of every order $0<q<6$ for the local stress after the ordered limits. The eighth inverse moment remains open. The first unproved Wilson step is a bound independent of $J$ on the signed odd retained-link covariance sum in (21), equivalently suppression of low positive-energy stress weight as in (10) or (20).
