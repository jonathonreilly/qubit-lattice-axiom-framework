# Repo search

The checkout is pinned at `f0821ebaf`. The row-specific prior file is absent. The lead's 8 November digest covers thirteen earlier targets on main and four PRs. Its vacuum-slot and witness hits concern RG estimates. It lists no STEP-1 calculation. A fresh search for the row name, the pressure phrase and the quoted step coefficient gave no hit in the science and documentation on main at `8b11ae2bb9` or the Markdown and TeX outside this lane on PRs 10114, 10133, 10134, 10141 and 10144. The related registry rows TWO-PER and ANISO-TAIL change coupling or anisotropy at a given spatial size. Row 1826 is the assigned twin. I did not read its output. [Lead search](prior/repo-search-2026-11-08.md) · [Registry](open-registry.md)

The closest hit is row 1145, equations (5) and (11). It gives the coefficient of the leading **singular** weak-coupling term on each rectangle. It also bounds all seven electric twists. Row 1143 proves the logarithm from the four winding holonomies. Row 1146 checks both the determinant and the projection. These results are inputs here. Their error is relative $o_{n,t}(1)$. It does not resolve relative order $g^2$. Fable row 1818, sections 3, 5 and 6.4–6.5, specifies the consumer and recalls the bulk sign. Its line 110 fixes its sign convention. [Row 1143, §6](gap-solve-astra62.md) · [Row 1145, §§2, 4](gap-solve2-astra62.md) · [Check 1146, lines 396–427](gap-solve2-check-opus.md) · [Row 1818](gap-purity-direction-fable2.md)

I searched the outline index, its obligations and the CA-I 4.12–4.19 index for purity, pressure, twists, torons and electric flux. The nearby result is about the coefficient of the action. Outline lines 3986–4004 require the lattice trace with its zero-mode convention. Lines 21064–21092 reduce a background-action coefficient to a constrained determinant. Lines 31941–31953 say “Gaussian integration alone does not establish it.” CA-I 3898–3931 cites Balaban for a bound on accumulated local coupling increments. CA-I 42708–42714 concerns a restriction in an induction. None of these passages evaluates a projected thermal trace. Credit for the outline and the account goes to Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, at `31a47c543775`. [Index](sa-index/README.md) · [Obligations](sa-index/obligations.md) · [CA-I index](sa-index/ca-4.12-4.19/README.md)

## STEP-1 at aspect 512

Write $P(n,g)=Z_0(n,2u)/Z_0(n,u)^2$, $J=-\log P$, and $D=\log P+\log(625/457)$. Use lattice spacing one, $\rho=n/u=512$, and $\beta=4/g^2$. For the size step set $\delta_L H=H(Ln,g)-H(n,g)$. Both boxes use the same bare $g$.

**PROVED.** $\delta_L D=-\delta_L J$. Fable's rank 2 asks for $\delta_L J\le-\eta g^4\rho^3$. A positive step of **$J$** would kill its sign. A positive step of the brief's **$D$** goes in the direction Fable requires. The additive threshold drops out. The sign test survives for Fable's $J$ in the following precise sense. Exact windings give $3\log g-\log\log(4/g^2)+O_n(1)$ in log purity. After retaining those terms, the order-$g^2$ coefficient $K_n$ defined in (10) obeys

$$
 K_{Ln}-K_n=\frac{11}{8\pi^2}\log L+o_{\rho,L}(1)
$$

as $n\to\infty$ at fixed integer $L>1$. The size step in $J$ has the opposite sign. Equations (1)–(3) give the leading change of the actual finite-lattice trace. Equations (8)–(14) give the coefficient and its sign. A uniform estimate on the calibrated trajectory remains open.

## What the exact finite-box saddle gives

**CITED.** Fix integers $n,t\ge3$, $V=n^3t$. Denote the periodic integral by $Z^{(0)}$ and a temporal centre insertion by $Z^{(w)}$. With Haar probability and shifted Wilson action, the in-lane results above give

$$
 Z^{(0)}=c_{n,t}\,\beta^{-(9V-3)/2}\log\beta\,[1+o_{n,t}(1)],\qquad
 {Z^{(w)}\over Z^{(0)}}=O_{n,t}\!\left({\beta^{-3/2}\over\log\beta}\right)
 \quad (w\ne0).
$$

The limit is $\beta\to\infty$ at fixed sides. The logarithm comes from integrating the nearly commuting windings. In the chart of row 1143 the largest winding radius has measure proportional to $dr/r$ on the interval from $\beta^{-1/4}$ to fixed small radius. The seven other integrals have different saddles. Replacing the average by a common determinant for eight identical sectors would miss a factor eight. [Row 1143, (11)](gap-solve-astra62.md) · [Row 1145, lines 144–180](gap-solve2-astra62.md)

**PROVED from the cited inputs.** The exact projector gives $Z_0=2^{-3}\sum_{w\in\{0,1\}^3}Z^{(w)}$. Hence the twist contribution to $\log Z_0-\log Z^{(0)}+\log8$ is $O_{n,t}(g^3/\log(1/g))=o_{n,t}(g^2)$. This follows from the finite sum and $\log(1+x)\le x$ for $x\ge0$. It settles the twists through the requested order at each fixed box.

For $m\in(\mathbb Z/n)^3$ put

$$
 \omega_n(m)=2\operatorname{arsinh}\sqrt{\sum_{i=1}^3\sin^2(\pi m_i/n)},\qquad
 F(x)=\log\tanh(x/2),\qquad S_n=\sum_{m\ne0}F(u\omega_n(m)).
$$

Row 1145 gives $c_{n,t}=C_*(n/t)^{9/2}B_n^t\prod_{m\ne0}(1-e^{-t\omega_n(m)})^{-6}$. The same $C_*>0$ works for every rectangle. In the purity, $B_n^{2u}$ cancels. For each mode, $(1-z)^2/(1-z^2)=(1-z)/(1+z)$. The two powers of $\beta$ leave $\beta^{-3/2}$. The two logarithmic factors leave $1/\log\beta$. Thus, for every fixed $n=512u$, integer $u\ge3$,

$$
 \boxed{\displaystyle
 D(n,g)=-\tfrac32\log\beta-\log\log\beta+
 \log{625\cdot8\over457 C_*}-\tfrac92\log(2\rho)+6S_n+o_n(1).} \tag{1}
$$

In particular $D\to-\infty$. No finite $a_n,b_n$ can give $D=a_n+b_ng^2+o_n(g^2)$. This rules out the ordinary weak-coupling expansion assumed by the proposed pressure test on the specified finite tori. It leaves room for a coefficient of $g^2$ in an expansion that also contains powers and logarithms. The error in (1) cannot determine that coefficient.

## The change of size before interaction corrections

**PROVED from (1).** For each fixed integer $L>1$ and each $n=512u,\ u\ge3$, the same bare coupling in the four traces gives

$$
 \lim_{g\downarrow0}\delta_L D=6(S_{Ln}-S_n).
 \tag{2}
$$

There is a strict sign and a size for this effect. Put $q=2\pi m,\ R=|q|$ for $m\in\mathbb Z^3\setminus\{0\}$. Define

$$
 C_\rho={1\over4\rho}\sum_{m\ne0}
 {R^3+\sum_i q_i^4/R\over\sinh(R/\rho)}>0 .
$$

Then for fixed $\rho=512$, along integer multiples of $\rho$,

$$
 6S_n=6\sum_{m\ne0}F(R/\rho)-{C_\rho\over n^2}+O_\rho(n^{-4}),\qquad
 \lim_{g\downarrow0}\delta_L D
 ={C_\rho(1-L^{-2})\over n^2}+O_\rho(n^{-4}). \tag{3}
$$

The sum for $C_\rho$ converges by exponential decay. Its first term is positive.

Here are error bounds for the expansion. Use centred representatives $-n/2\le m_i<n/2$. Sine on $[0,\pi/2]$ lies above its endpoint chord. The function $\operatorname{arsinh}(s)/s$ has a positive minimum on $[0,\sqrt3]$. Thus $n\omega_n(m)\ge c R$ with an absolute $c>0$. When $0<R\le n^{1/3}$, Taylor's theorem gives

$$
 n\omega_n(m)=R-{R^3+\sum_iq_i^4/R\over24 n^2}+O(R^5/n^4).
$$

Indeed $\sum\sin^2(q_i/(2n))=R^2/(4n^2)-\sum q_i^4/(48n^4)+O(R^6/n^6)$. Expand the square root and then $\operatorname{arsinh}$ on this interval. Now $F'(x)=1/\sinh x$. On $x\ge c R/\rho$ with $R\ge2\pi$, its first two derivatives are bounded by $C(\rho)e^{-c'R/\rho}$. The summed remainder is bounded by $C(\rho)n^{-4}\sum_m(R^5+R^6)e^{-c'R/\rho}$. The tail $R>n^{1/3}$ of each sum is smaller than any power of $1/n$. This proves (3).

Consequently for each integer $L>1$, all sufficiently large multiples $n$ of 512, and all sufficiently small $g>0$ **depending on $n,L$**, the *actual* projected Wilson value has $\delta_L D>0$. The size in (3) survives at $g=0$ in the difference. Even Maxwell has this lattice effect. It cannot serve as a signed test of the commutator. No uniformity in a growing lattice follows from the fixed-box $o_n(1)$.

## The pressure calculation that Fable recalled

**PROVED as a formal continuum bulk diagram identity.** Take infinite spatial volume first. Subtract the vacuum and use translation-invariant dimensional regularization, which sets scaleless integrals to zero. This gives a well-defined comparison for the coefficient quoted in row 1818. It changes the infrared problem. A Gaussian determinant is one vacuum loop. The first interaction term in the pressure has **two** vacuum loops.

Use canonical fields, $f^{abc}=\epsilon^{abc}$, $d_A=3,\ C_A=2$, and Euclidean dimension $d$. In Feynman gauge the propagators of the gauge field and the periodic ghosts have denominator $P^2$. Write $I=\int_P1/P^2$, where $\int_P=T\sum_{k\in\mathbb Z}\int d^{d-1}p/(2\pi)^{d-1}$ and $P_0=2\pi kT$. The three connected terms in $(T/V_s)\log Z$, in units of $g^2 C_A d_A I^2$, are

$$
 -{d(d-1)\over4},\qquad {3(d-1)\over4},\qquad -{1\over4}. \tag{4}
$$

* The quartic action is $g^2 f^{abc}f^{ade} A_\mu^b A_\nu^c A_\mu^d A_\nu^e/4$, integrated over spacetime. Pairing colours within a bracket gives zero. The other two pairings give $d^2$ and $-d$, with colour factor $C_A d_A=\sum_{abc}(f^{abc})^2$. The action enters the exponential with a minus sign.
* For the two cubic vertices, take $P+Q+R=0$. The vertex tensor is $\delta_{\mu\nu}(P-Q)_\sigma+\delta_{\nu\sigma}(Q-R)_\mu+\delta_{\sigma\mu}(R-P)_\nu$. Its square is $3(d-1)(P^2+Q^2+R^2)$. The three vector differences sum to zero, so the cross terms remove one copy of their squared lengths. The symmetry factor is $3!/[2(3!)^2]=1/12$. Each cancelled denominator leaves $I^2$ by a shift of loop momenta.
* The quadratic term of the ghost log determinant gives $-g^2 C_A d_A/2$ times the sum of $P\cdot Q/[P^2Q^2(P-Q)^2]$. The two derivative factors and the trace of two real antisymmetric colour matrices give the same minus sign twice inside the trace. The log expansion supplies the remaining minus. Use $2P\cdot Q=P^2+Q^2-(P-Q)^2$. The sum is $I^2/2$.

The total is $-(d-2)^2/4$. In four dimensions the vacuum-subtracted $I=T^2/12$. To see this, periodicize $e^{-p|\tau|}/(2p)$ on a time circle of length $1/T$. At $\tau=0$ the nonzero images sum to $1/[p(e^{p/T}-1)]$. Integrate in three spatial dimensions and use $\sum_{k\ge1}k^{-2}=\pi^2/6$. The six free polarizations give $p_0=-6T\int\log(1-e^{-p/T})\,d^3p/(2\pi)^3=\pi^2T^4/15$, by the exponential series and $\zeta(4)=\pi^4/90$. Thus

$$
 {p_2\over T^4}=-{g^2\over24},\qquad {p_2\over p_0}=-{5g^2\over8\pi^2},\qquad
 (\log P)_{\rm bulk}^{[0,2]}=-{\pi^2\over8}\rho^3+{5\over64}g^2\rho^3 . \tag{5}
$$

In the last equation $tV_s p(1/t)$ is used at both periods. The factor is $2^{-3}-2=-15/8$. At fixed coupling (5) has zero size step through order $g^2$.

**PROVED as a formal one-loop continuum shell coefficient.** Here is a derivation of the running and its sign in Wilson's canonical convention. Absorb the coupling in the background field and use $F_{12}^3=B$, so the action density is $B^2/(2g^2)$. In background Feynman gauge the quadratic operator is $-D^2\delta_{\mu\nu}-2\,\mathrm{ad}(F_{\mu\nu})$. This follows by expanding $F(A+a)=F(A)+D_\mu a_\nu-D_\nu a_\mu+[a_\mu,a_\nu]$, adding $(D_\mu a_\mu)^2/2$ and integrating by parts. The ghost operator is $-D^2$.

The two charged adjoint components have charges $+1,-1$. For each charge the scalar heat trace per four-volume is $(4\pi s)^{-2}z/\sinh z$, $z=|B|s$. In gauge $A_2=Bx_1$, Fourier transform in $x_2$. The transverse oscillator has levels $(2k+1)|B|$, $k\ge0$. Counting allowed oscillator centres in a length $X_1$ with momentum spacing $2\pi/X_2$ gives density $|B|/(2\pi)$ per area in the bulk. Summing the geometric series and integrating the two remaining Gaussian momenta gives the stated trace. On vector indices the spin shifts are $0,0,2B,-2B$. Half the vector spin trace less one ghost is $\cosh(2z)$. The neutral colour cancels in the subtraction at $B=0$.

Use $\log\det M=-\int ds\,\mathrm{Tr}(e^{-sM})/s$ up to a field-independent constant. Since $z\cosh(2z)/\sinh z=1+11z^2/6+O(z^4)$, the two charges between proper times $a^2$ and $\ell^2$ give $-11B^2\log(\ell/a)/(24\pi^2)$. Equating the coefficient of $B^2/2$ gives

$$
 {d(1/g^2)\over d\log\ell}=-b,\qquad b={11\over12\pi^2},\qquad
 {dg^2\over d\log\ell}=b g^4\quad\text{at this order}.
$$

For fixed $L>1$, the bulk $g^2$ term in (5) therefore contributes

$$
  +{55\over768\pi^2}\rho^3g^4\log L
    \quad\hbox{to }\delta_L\log P,\qquad
  -{55\over768\pi^2}\rho^3g^4\log L
    \quad\hbox{to }\delta_L J . \tag{6}
$$

Evaluating the coupling at $u$ or $2u$ changes a finite $g^4$ constant at this order. Both scales acquire the same $\log L$ on dilation. Equations (4)–(6) derive the recalled numbers. Taking the spatial thermodynamic limit has removed the winding integral in (1). It gives no error bound at aspect 512.

## The Maxwell twin

**PROVED for free compact Maxwell theory.** Take the electric and magnetic fluxes of a spatial three-torus to be $q,m\in\mathbb Z^3$. The spatial holonomy angles have period $2\pi$. A uniform potential with angle $\theta_i$ on a spatial cycle has value $\theta_i/n$. Its kinetic action is $n\sum_i\int\dot\theta_i^2\,dt/(2e^2)$. Circle quantization gives electric energy $e^2|q|^2/(2n)$. Constant flux $2\pi m$ gives magnetic energy $2\pi^2|m|^2/(e^2n)$. The eight shifts by $\pi$ select $q\in(2\mathbb Z)^3$. If the full continuous centre is projected out, take $q=0$. Put

$$
 H_e(x)=\sum_{q,m}\exp[-x(e^2|q|^2/2+2\pi^2|m|^2/e^2)]
$$

with the chosen restriction on $q$. Taking a single magnetic sector works as well. The flux contribution to $\log P$ is exactly $\log H_e(2/\rho)-2\log H_e(1/\rho)$. It is independent of $n$.

Each transverse photon of frequency $\omega$ has purity $(1-e^{-u\omega})/(1+e^{-u\omega})$, by its geometric thermal series. The two transverse polarizations give $2S_n$ on the free nearest-neighbour lattice and $2\sum_{m\ne0}F(2\pi|m|/\rho)$ in the continuum. Thus the continuum size step vanishes for all $e>0$. On the Gaussian lattice the step is exactly $2(S_{Ln}-S_n)$, or one third of (3) to leading order. The interaction coefficient vanishes for Maxwell. A compact *Wilson cosine action* has additional lattice interactions. [Gaussian flux and oscillator spectrum, §4](gap-magdef-neon.md)

**PROVED for the order-two projection with the compact Wilson cosine.** This version also has an explicit cutoff correction. Use action $\sum_p(1-\cos\theta_p)/e^2$. On a fixed rectangle the periodic minima are flat. The link angles have constant Haar density. Exact abelian gauge fixing leaves the compact harmonic angles and a Gaussian with curl-square on the other modes. Local charts along the flat torus differ by translations, so the harmonic volume factors out. Away from this torus compactness gives a positive action cost. Every nontrivial half-period temporal twist has positive minimum too. The product of plaquettes over the twisted coordinate plane must be one for abelian links, whereas the product of the prescribed signs is minus one. Thus the twist corrections are exponentially small at fixed sides as $e\downarrow0$.

Write $s_\mu=V^{-1}\sum_{p\ne0}4\sin^2(p_\mu/2)/\lambda(p)$. The variance of one rescaled plaquette curl in the $\mu\nu$ plane is $s_\mu+s_\nu$. This follows by applying the Fourier curl to the free covariance $\delta_{\mu\nu}/\lambda(p)$. The first cosine correction in the exponential is $+e^2\sum (d a)_p^4/24$. Each Gaussian fourth moment is three times the squared variance. Thus the one-box log coefficient is exactly $V\sum_{\mu<\nu}(s_\mu+s_\nu)^2/8$. At fixed shape set $e_\mu=V(s_\mu-1/4)$. These numbers are bounded as the sides grow, by the degree-zero quadrature estimate below, and $\sum e_\mu=-1$ because the zero mode is omitted. The one-box coefficient is therefore $3V/16-3/8+(8V)^{-1}\sum_{\mu<\nu}(e_\mu+e_\nu)^2$. In log purity the volume cancels. The coefficient is $3/8+O_\rho(n^{-4})$, with size step $O_{\rho,L}(n^{-4})$. This exhibits the expected constant even when the compact lattice action is kept.

## Five dimensions

**PROVED at fixed lattice first, from the tree comparison on file.** Take four spatial sides $n$, period $t$, and the average of the sixteen centre translations. The winding logarithm in (1) changes to a convergent integral. Its coefficient gives a size step even before one inserts the thermal interaction. The tree comparison and the power of the five-winding integral are already in check 1384, lines 22–59. The following calculation keeps the shape of the coefficient. [Five-winding comparison](gap-selective-5d-check-astra62.md)

Use general side lengths $N_i\ge3,\ i=1,\ldots,5$, $V=\prod_iN_i$. After fixing a tree and five base wrapping links, the number of plaquette pivots is $M=4(V-1)$. The coordinates, Haar Jacobians and the fixed-shape domination used here are those of row 1143. Check 1384 extends its two action comparisons to five dimensions. Write each winding quaternion as $(x_i,v_i)$, and $r=\max|v_i|$. In the upper comparison the radial integral is bounded, up to fixed factors, by

$$
 \int {r^{14}\,dr\over\sqrt{1-r^2}(1+c\beta r^4)^4}.
$$

For $K\beta^{-1/4}<r<1/2$, it is at most $C\beta^{-4}\int_{K\beta^{-1/4}}^{1/2}r^{-2}\,dr\le C\beta^{-15/4}/K$. The remaining $r\ge1/2$ costs $O(\beta^{-4})$. These bounds also hold with the pivot Gaussian factor $O(\beta^{-3M/2})$. This follows by using half the selected-plaquette lower bound for the action and half the winding lower bound. The pivot variables $p_e=\exp(\xi_e/\sqrt\beta)$ have a Gaussian tail in $\xi_e$, since $1-\cos y\ge2y^2/\pi^2$ for $|y|\le\pi$.

In each of the $2^5$ equal centre charts put $v_i=\beta^{-1/4}b_i$. On bounded $b,\xi$, the measures become constant times Lebesgue measure after extracting $\beta^{-15/4-3M/2}$. The curvature in the action tends to $d_1 B_{\rm ins}\xi+S$, where $B_{\rm ins}$ inserts zeros at the tree and base links. To see this, first set all pivots to one. The seam commutator has scaled vector part $2b_i\times b_j$ on the double seam, from $h_i h_j-h_j h_i$. Other faces have zero curvature. Varying the pivots then gives the linear curl at identity by differentiation of the finite reconstruction words. Its matrix in the free-link variables is $d_1B_{\rm ins}$. The change from selected-face to free-link linear variables is triangular with unit absolute determinant. The uniform tails just proved allow the bounded sets to increase after taking the limit.

The residual of $S$ orthogonal to exact two-forms is its mean $2b_i\times b_j/(N_iN_j)$. In fact $S$ is closed, and at each nonzero momentum curl is exterior multiplication by $v=(e^{ip_j}-1)_j$. Contraction by $\bar v/|v|^2$ contracts this complex. Thus Gaussian integration leaves an integral with exponent $-2\sum_{i<j}V|b_i\times b_j|^2/(N_iN_j)^2$. Changing variables to $V^{1/4}b_i/N_i$ gives the Jacobian $V^{-3/4}$. The remaining integral is independent of shape, finite by the radial tail bound, and strictly positive.

For completeness, the scalar Gram determinant of $d_1B_{\rm ins}$ is $(\det'\Delta)^3/V^2$ in five dimensions. Adjoin to $B_{\rm ins}$ the gradients at all vertices except the root and the five closed seam one-forms. The combined matrix has absolute determinant one by tree reconstruction. The gradient columns have volume $(\det'\Delta/V)^{1/2}$ by the diagonal cofactor of the graph Laplacian. After projection off gradients, the seam columns are orthogonal constants of lengths $\sqrt V/N_i$, with product $V^{3/2}$. The squared volume of the remaining projected columns is $1/(V^2\det'\Delta)$. The curl-square on their span has four eigenvalues $|v|^2$ per nonzero momentum. Multiplication gives the claimed Gram determinant. Applying it in three colours supplies $V^3/(\det'\Delta)^{9/2}$.

Together these factors give constants $A_5,C_5>0$, independent of the sides, with

$$
 Z^{(0)}\sim C_5 A_5^V \beta^{-6V+9/4}
 {V^{9/4}\over(\det'\Delta)^{9/2}}.
$$

The normalized Haar density per pivot and the ordinary Gaussian constants have the form ${\rm const}\cdot A_5^V$, since $M=4(V-1)$. A one-plane twist is $O(\beta^{-9/4})$ relative to the periodic integral by check 1384. For several temporal twists pick an odd spatial winding $i$ and replace each other odd $h_j$ by $h_i^{-1}h_j$. Haar measure is preserved. Commuting the new words takes a bounded number of swaps of original letters, so their signed commutator action is at most a constant times the old one by the triangle inequality. The one-plane upper comparison applies as in row 1145. The neutral trace is therefore $Z^{(0)}[1+O_{n,t}(\beta^{-9/4})]/16$.

The temporal product at nonzero spatial momentum is $e^{t\omega}(1-e^{-t\omega})^2$. At zero spatial momentum its primed value is $t^2$. This follows by factoring $z^t-1$ at $z=e^{-\omega}$ and differentiating at $z=1$, respectively. Write $S_n^{(4)}$ for $S_n$ with four spatial momentum indices. With $\rho=n/u$ fixed the five-dimensional result is

$$
 \log P_5(n,g)=-\tfrac94\log\beta-\tfrac94\log n+
 \log(16/C_5)-\tfrac{27}4\log(2\rho)+9S_n^{(4)}+o_n(1). \tag{7}
$$

Indeed $V^{9/4}t^{-9}=n^9 t^{-27/4}$. All factors exponential in $t$ cancel in the ratio. The sine and exponential bounds used in (3) apply in four spatial dimensions. They give $S_{Ln}^{(4)}-S_n^{(4)}=O_\rho(n^{-2})$. Hence at every fixed integer $L>1$,

$$
 \lim_{\substack{n\to\infty\\512\mid n}}\lim_{g\downarrow0}
 \delta_L\log P_5=-\tfrac94\log L<0.
$$

This proves a reversed **finite-box** reading in this order of limits.

**PROVED for the five-dimensional bulk diagrams.** In (4) take $d=5$ and four spatial dimensions. The thermal tadpole is $I=\zeta(3)T^3/(4\pi^2)$, since the radial measure is $p^3\,dp/(8\pi^2)$ and $\int_0^\infty x^2/(e^x-1)\,dx=2\zeta(3)$. Thus $p_2=-A g_5^2T^6$, $A=27\zeta(3)^2/(32\pi^4)>0$. The two-period correction to $\log P_5$ is $A(2-2^{-5})\rho^4g_5^2/u$, where $g_5^2$ has units of length. Its size step is $-(1-L^{-1})$ times that positive correction. This bulk reversal has a different size from (7).

## The finite-lattice coefficient with the logarithms retained

There is another precise meaning for “the $g^2$ term.” First expand the **mass**, before taking its logarithm. After removing the leading power of $g$, extract the coefficient of $g^2\log(1/g)$. Divide it by the leading log coefficient of the mass. This gives the coefficient of $g^2(\log(1/g))^0$ in the log of the mass after organizing the expansion by powers of $g$, then by logarithms at each power. It is a different operation from fitting a line to $D$ as a function of $g^2$.

**PROVED, a local formula for that coefficient.** The following construction uses the Wilson lattice itself. It reduces the finite-box number to derivatives at the identity. Take a fixed rectangle and let $\mathcal A(U)=4\sum_p(1-\tfrac12\mathrm{tr}\,U_p)$. The weight is $\exp(-\mathcal A/g^2)$. Near a central flat connection, move its central windings to the identity with seam flips. In one chart write a link as

$$
 U_\mu(x)=\sqrt{1-|b_\mu(x)|^2/4}\,1+i\, b_\mu(x)\cdot\sigma/2 .
$$

Impose the linear lattice divergence condition $d^*b=0$. Write $b_\mu(x)=B_\mu+w_\mu(x)$, where $B_\mu$ is the site mean and $w$ has zero mean and zero divergence. Fix the transformation at one root vertex to one. At identity the derivative of the gauge condition on these transformations is proportional to $d^*d$ from based vertex fields onto mean-zero vertex fields. Its kernel is zero by the sum of squared edge differences. The dimensions agree. The inverse function theorem gives a smooth analytic slice with density $j(B,w)>0$. Concretely, $j$ is the product of link Haar factors $(1-|b_\mu(x)|^2/4)^{-1/2}$ times the absolute determinant of the derivative of $d^*b(U^h)$ in the based gauge parameter at $h=1$. A constant from linear coordinates cancels below. This determinant follows by inserting the gauge condition as a delta function and changing variables in the based gauge integral. Compactness of the based group and its free action give one local representative near the chosen orbit. The remaining constant colour rotation acts on all $B_\mu$ and is integrated.

At $w=0$, the quaternion commutator identity gives

$$
 \mathcal A(B,0)=\tfrac V2\sum_{\mu<\nu}|B_\mu\times B_\nu|^2 .
$$

Translation invariance makes the derivative in every mean-zero $w$ vanish there. Write $H(B)=\mathcal A_{ww}(B,0)$ on the transverse mean-zero space. At zero it is curl-square up to the coordinate convention and is positive. At nonzero momentum, zero curl and zero divergence imply zero field. The least eigenvalue stays positive on a sufficiently small fixed $B$-ball. Define

$$
 a(B)={j(B,0)\over j(0,0)}
       \sqrt{{\det H(0)\over\det H(B)}} ,\qquad
 b_*=\mathbb E\left[{j_{ww}[z,z]\over2j}
 -{j_w[z]\mathcal A_{www}[z,z,z]\over6j}
 -{\mathcal A_{wwww}[z,z,z,z]\over24}
 +{\mathcal A_{www}[z,z,z]^2\over72}\right]. \tag{8}
$$

All derivatives in $b_*$ are at $(0,0)$. The variable $z$ is a centred Gaussian of covariance $H(0)^{-1}$. Each expectation is a finite sum over Gaussian pairings. Let $a_4$ be the degree-four Taylor polynomial part of $a$, including $1/4!$.

To verify (8), set $w=gz$. Expand the density and exponential under the Gaussian. The odd terms vanish. The coefficient of $g^2$ at $B=0$ is exactly $b_*$. For small fixed $B$ the same calculation gives an analytic coefficient $b(B)$ with $b(0)=b_*$, after the common zero-background Gaussian factor is removed. Gaussian domination makes the expansion uniform on a smaller $B$-ball. In detail, cut at $|z|=g^{-1/12}$. Taylor remainders there are bounded by powers of $g$ times fixed polynomials in $|z|$ against a fixed Gaussian. Outside the cut, local positivity of $H$ bounds the integral by a Gaussian tail. One can expand two powers further to bound the error after order $g^2$. Away from the central flat connections the periodic flat locus is smooth. The commuting windings have a unique common colour axis up to sign. In that colour the kernel of the flat curl modulo based gradients has the four changes of the angles. The two global colour tilts also vary the based flat tuple. In each charged colour at least one holonomy character is nontrivial. Fourier transformation with these shifts contracts the flat complex by $\bar v/|v|^2$, so there are no further zero directions. On compact sets away from the central tuples the transverse Hessian has a positive lower bound. Ordinary Gaussian integration in the normal directions gives powers and no logarithm there. Outside a neighbourhood of the flat locus the action has a positive minimum.

Here is the remaining matrix integral. Put $B=\sqrt{g}\,V^{-1/4}X$ and view $X$ as a real $3\times4$ matrix. For a polynomial $Q$ of degree zero or four, let $\mathcal R(Q)$ be the log coefficient of its integral against $\exp[-\tfrac12\sum_{\mu<\nu}|X_\mu\times X_\nu|^2]\,dX$, divided by that for $1$. Cut off the largest singular value of $X$ at $R$ and take the coefficient of $\log R$. A ball defined by this singular value may be used for the central charts. All logarithmic coefficients in question are unchanged by a smooth cut outside a smaller such ball, by the regular flat-locus argument.

The functional $\mathcal R$ is explicit. Let $Y=XX^{\mathsf T}$, $U=(\mathrm{tr}\,Y)^2,\ W=\mathrm{tr}(Y^2)$. Average the polynomial over row and column rotations first. Its invariant part in degree four is a linear combination of $U,W$. Indeed on the diagonal singular-value matrix it is a symmetric quadratic in the three squared singular values. One has

$$
 \mathcal R(1)=1,\qquad \mathcal R(U)=3,\qquad \mathcal R(W)=-9. \tag{9}
$$

For the proof, order the eigenvalues $x>y>z>0$ of $Y$. The volume element in these variables is proportional to $(x-y)(x-z)(y-z)\,dx\,dy\,dz$. At a diagonal singular-value matrix, each pair of row and column rotations in the $ij$ plane has Jacobian $|s_i^2-s_j^2|$. Rotations into the fourth column give $\prod s_i$, which cancels the denominators in $ds_i=d(s_i^2)/(2s_i)$. Repeated or zero singular values have measure zero. Set $y=v/x,\ z=w/x$, and write $c=1/2$. The measure and weight become

$$
 {dx\over x}(v-w)e^{-c(v+w)}
 (1-v/x^2)(1-w/x^2)e^{-cvw/x^2}\,dv\,dw,\quad 0<w<v<x^2 .
$$

For large $x$ the upper cutoff on $v$ can be removed with an exponential error for every fixed moment. The bracket multiplying the leading weight is $1-(v+w+cvw)/x^2+O((1+v+w)^4/x^4)$ in integrated absolute error. In $U=x^2+2(v+w)+O((v+w)^2/x^2)$ and in $W=x^2+O((v+w)^2/x^2)$, take the constant power of $x$ after multiplication. For the probability density proportional to $(v-w)e^{-c(v+w)}$, $s=v+w$ has density proportional to $s^2e^{-cs}$. Conditional on $s$, $v-w$ has density $2d/s^2$ on $0<d<s$. Thus $\mathbb E s=3/c,\ \mathbb E(vw)=3/(2c^2)$. The two constants are $\mathbb E(s-cvw)=3$ and $-\mathbb E(s+cvw)=-9$. This proves (9). The negative value is the coefficient left after a power divergence in a positive integral.

Only $a_4$ and $b_*$ give a relative $g^2\log(1/g)$ in the mass with the leading power of $g$ removed. For clarity, a homogeneous Taylor term of degree $2k$ has factor $(g/\sqrt V)^k$. After angle averaging it is homogeneous of degree $k$ in $x,v/x,w/x$. Its large-$x$ radial powers are $x^{k-2l}\,dx/x$, $l\ge0$. A logarithm requires $k=2l$. The upper endpoint for $x$ is a fixed multiple of $\sqrt V/g$. Nonzero radial powers can generate lower powers of $g$ there, without a logarithm. To apply this count to an analytic density, choose a central ball strictly inside its radius of convergence. For $k\ge3$, expand the radial density on $x\ge1$ only through the first correction in $x^{-2}$. The leading two powers $x^k,x^{k-2}$ have positive exponent. The rest is bounded after integration in $v,w$ by a constant times $x^{k-4}$, with polynomial factors in $k$ for the first two Taylor remainders. This bound follows by keeping $v,w\le x^2$ and using their fixed exponential moments for the first two powers of $v,w$. The Taylor coefficients sum on a smaller ball, absorbing the polynomial factors. Integrating this remainder gives at most order $g^3$, $g^4|\log g|$, or $g^4$ for $k=3,4,$ or $k>4$, respectively, at fixed $V$. On $x<1$ the degree-$2k$ terms are $O(g^k)$. The degree-two term ($k=1$) has no log. The constant term in $g^2 b(B)$ does have a log. There is therefore no relative $g\log(1/g)$ in the mass.

It follows that the generalized $g^2(\log(1/g))^0$ coefficient in $\log Z_0(n,t)$ is

$$
 k(n,t)= b_*+{1\over V}\mathcal R(a_4). \tag{10}
$$

Both terms refer to this rectangle. The leading log is common to the numerator and denominator in $\mathcal R$. Constant terms at the same power of $g$ give inverse logs on taking $\log Z_0$. The square of a relative $g/\log(1/g)$ term has an inverse-log factor too. The twist estimate above starts later. Thus the corresponding coefficient in $D$ is $k(n,2u)-2k(n,u)$. It is an exact finite expression for every box. In fact it is rational in Wilson lattice units. Choose a rational basis for the kernel of the linear divergence and mean constraints. At the identity, the Taylor coefficients of the quaternion square root, plaquette products, relative Haar factor and relative gauge determinant are rational. The inverse Gaussian matrix is rational in this basis. Wick contractions are finite sums. To get the invariant quartic part, the angular moments of an orthonormal frame through degree four follow by projecting successive uniform unit vectors into orthogonal complements. Their second and fourth moments have denominators $d$ and $d(d+2)$ in dimension $d$. Equation (9) then gives a rational number. The formula gives exact values at small sides as well. Their signs at individual small sides are unclassified here. The summands have different signs. For instance, averaging a single quartic gives $\mathcal R(|X_4|^4)=(3+2(-9))/(4\cdot6)=-5/8$. The angular identity follows by squaring a quadratic form on the unit three-sphere and using its rotationally invariant fourth moment. A quadratic background potential squared can therefore enter (10) at the same coupling order as the vacuum graphs.

## The logarithm of the size in (10)

Here the coefficient is the generalized coefficient just defined. The order of operations is important. Extract it at **fixed lattice size**, then increase the size at fixed shape. Write $N=(n,n,n,rn)$, $r>0$ rational and fixed, with all sides integral. Let $V=\prod N_i$. In lattice units put

$$
 \lambda(p)=4\sum_\mu\sin^2(p_\mu/2),\quad
 I_N={1\over V}\sum_{p\ne0}{1\over\lambda(p)},\qquad
 J_N={1\over V}\sum_{p\ne0}{1\over\lambda(p)^2},\quad
 p_\mu={2\pi m_\mu\over N_\mu}.
$$

The logarithm below comes from $J_N$. With the spatial side as length unit,

$$
 J_N={1\over8\pi^2}\log n+j_r+o_r(1). \tag{11}
$$

Indeed $\lambda(p)^{-2}-|p|^{-4}=O(|p|^{-2})$ near zero and has a convergent Riemann sum there. The integral of $|p|^{-4}d^4p/(2\pi)^4$ on $1/n<|p|<1$ is $\log n/(8\pi^2)$. The sum less this integral has a limit. Rescale $p$ by $n$ and split into smooth shells of radii $2^j$. On shells of radius $R\ge1$ the sum minus integral for a smooth rescaled bump is $O_m(R^{-m})$ for any $m$, by Fourier series and $m+5$ integrations by parts. The normalized $|p|^{-4}$ shell has bounded total scale. The difference is summable. The cutoff at the origin contributes a fixed shape constant.

**Changing the gauge for the calculation.** In the based gauge integral used in (8), average the prescribed value of $d^*b$ against a mean-zero Gaussian of variance $g^2$ per orthonormal coordinate. This inserts $\|d^* b\|^2/2$ in $\mathcal A$. The Jacobian of the gauge condition must still use **based** gauge transformations. To verify this prescription, change variables from the based transformation to $d^*b(U^h)$ near the flat orbit before the Gaussian average. The part outside this coordinate neighbourhood costs $O(e^{-c/g^2})$ after localizing the orbit. On the regular flat locus one can keep the original slice. A change of chart or a cutoff away from the central tuples has no log as proved above. The Gaussian normalization is an exact power of $g$ times a constant. This change therefore gives the same (10) with $w$ now ranging over *all* mean-zero link fields. Its free covariance is $\delta_{\mu\nu}\delta_{ab}/\lambda(p)$. The constant-field action and (9) stay the same.

**PROVED, the singular terms of the vacuum diagrams.** Let $C_\mu=\mathrm{ad}\,B_\mu$. Use $\mathrm{tr}_{\rm ad}(\mathrm{ad}\,v\,\mathrm{ad}\,w)=-2v\cdot w$. First use ghosts with zero Fourier mode omitted. The homogeneous low-momentum terms of the lattice vertices are the vertices in (4). For a direct check, count a momentum and a link vector each as degree one. Write $A_\mu=i\,b_\mu\cdot\sigma/2$. The link is $1+A_\mu+A_\mu^2/2$ through degree two. Multiplication around a plaquette gives $1+\partial_\mu A_\nu-\partial_\nu A_\mu+[A_\mu,A_\nu]$ through degree two. Here a forward difference acts by $ip_\mu+O(|p|^2)$. Using $4(1-\mathrm{tr}\,U_p/2)=2|U_p-1|^2$ in quaternion norm, the action through degree four is $\sum_{\mu<\nu}|\partial_\mu b_\nu-\partial_\nu b_\mu+[b_\mu,b_\nu]|^2/2$. A choice of sign for all brackets changes both cubic factors. The linear ghost comes from $d^*(d+[b,\,\cdot\,])$. The quadratic ghost-link vertex from the square root has two differences. Its scalar part multiplies the *difference* of the endpoint gauge parameters, and $d^*$ supplies the other difference. It has no homogeneous degree-zero four-field vertex. The link Haar term at this order has just one propagator.

For the two three-point vertices, $p,q,p+q$ must all be nonzero. Replace the scalar denominators in the homogeneous numerator identity of (4) by the corresponding $\lambda$'s (for instance $p^2+q^2+(p+q)^2$ by $\lambda(p)+\lambda(q)+\lambda(p+q)$). The low-momentum leading term is unchanged. Cancelling one denominator now gives $V I_N^2-J_N$ because the omitted diagonal $p=\pm q$ contributes $J_N$. The quartic gluon vertex has two independent nonzero momenta. Its homogeneous part gives $-18 V I_N^2$. The cubic gluon and ghost graphs together give $12(V I_N^2-J_N)$. Their sum gives $-6 V I_N^2-12J_N$, plus the lattice remainders estimated below.

There is one more vacuum term. Identify a based vertex parameter with $s(x)-s(x_*)$ for mean-zero $s$. Constant gauge transformations rotate the link vector exactly. Thus the based ghost matrix differs from the mean-zero matrix by a term of the form $\pm\mathrm{ad}(d^*w)\,\mathrm{ev}_{x_*}$, linear in $w$. Call it $E$. The mixed quadratic log trace with the ordinary linear ghost vertex vanishes. The latter takes a gluon momentum $p-q$, while $E_{qp}$ takes momentum $q$. Pairing the gluons would force $p=0$. The linear trace vanishes by the colour trace. In the square of $E$, pairing sets $q=-p$ and cancels the two basepoint phases. With orthonormal Fourier coordinates, $\mathbb E[(d^*w)^a(p)(d^*w)^b(-p)]=\delta_{ab}$. The evaluation at the root gives a factor $1/\sqrt V$ per vertex. The colour trace is $-C_A d_A=-6$. Consequently $-\tfrac12\mathbb E\,\mathrm{Tr}(\lambda^{-1}E\lambda^{-1}E)=+3J_N$. The based correction is exact on this lattice. The net explicit term in $b_*$ is now **$-9J_N$**, besides $-6 V I_N^2$ and the lattice remainders.

**PROVED, the term from the windings.** Write $w_j(B)$ for the degree-$j$ Taylor part of $\log a(B)$ in this gauge. There is no linear part by colour invariance. Hence $a_4=w_4+w_2^2/2$. At constant $B$, $d^*B=0$, so the based ghost correction just computed is zero in $a(B)$.

First consider $w_2$. For collinear $B_\mu$, all four links commute. In left-translated tangent coordinates the flat curl and the gauge derivative at momentum $p$ are exterior multiplication by $v_\mu=e^{i(p_\mu+\phi_\mu)}-1$ in one charged colour, with $-\phi$ in the other. Here $\phi_\mu=2\arcsin(B_\mu^\parallel/2)$ is the signed adjoint angle. Harmless unit link phases do not change singular values. At $p\ne0$ and near $B=0$, split a vector into the longitudinal direction $v$ and its orthogonal complement. Integrating the gauge-fixing Gaussian in the longitudinal direction cancels its linear gauge determinant and supplies $|v|$. The three transverse Gaussian factors give $|v|^{-3}$. The net factor is $\lambda(p+\phi)^{-1}$ in that colour. Left translation has the Haar Jacobian at each link. The same matrix acts on each mode of that orientation, so the link-coordinate Jacobian cancels the Haar density at nonzero modes. The omitted constant mode leaves just one such density per direction. Thus the quadratic term, with the two charged colours included, is

$$
 w_2(B)=-\sum_{p\ne0}\partial_i\partial_j\log\lambda(p)\ B_i\cdot B_j+O(1)|B|^2 , \tag{12}
$$

where the last quadratic form is independent of the sides. Agreement on collinear vectors determines any colour-invariant quadratic form by polarization. The Brillouin-zone integral of each second derivative is zero. Opposite faces cancel, and on a sphere of radius $\epsilon$ the boundary integral is $O(\epsilon^2)$. Its singular part has degree $-2$. The quadrature estimate below shows that $n^{-2}w_2$ has a finite limit at fixed shape. In particular $V^{-1}\mathcal R(w_2^2)$ has a limit and has no $\log n$.

It remains to compute the singularity of $w_4$. At nonzero $p$ the determinant is finite dimensional in colour and vector indices. Each $B$-derivative of its leading low-momentum symbol can lower the degree in $p$ by one. Its degree $-4$ term is obtained from the continuum quadratic operators. All terms of higher degree are integrable in four dimensions. To see the degree count, scale $p,B$ by the same parameter $s$. The gauge-fixed Hessian and its ghost matrix start at $s^2$ times the continuum symbols, with analytic higher terms. For $|B|\le c|p|$, the inverse rescaled symbols are bounded uniformly in the direction of $p$. Taylor expansion there gives an error $O(|p|^{-3})$ in the fourth derivative at $B=0$. Local Haar factors have no singular momentum.

Here is the angular calculation. Put $D_\mu=ip_\mu+C_\mu$, $\Omega_{\mu\nu}=[C_\mu,C_\nu]$, $K=U-W=\sum_{\mu,\nu}|B_\mu\times B_\nu|^2$, using $U,W$ from (9) on $B$. The ungauged Hessian is $H^0_{\mu\nu}=-D^2\delta_{\mu\nu}+D_\mu D_\nu-2\Omega_{\mu\nu}$. Regard $D$ as a column. Use the row $G_s=(ip_\mu+s C_\mu)^*$, $H_s=H^0+G_s^*G_s,\ M_s=G_sD$. Write $W_s=\log\det M_s-\tfrac12\log\det H_s$, taking real parts for a conjugate pair of momenta. $s=0$ is the gauge used above. At $s=1$ the vector operator is $-D^2\delta-2\Omega$, and $M_1=-D^2$.

In degree four, average the single momentum direction on its unit sphere. This is legitimate for $\mathcal R$ at **each** momentum since $\mathcal R$ averages the spacetime indices of $B$. Let $A=\mathrm{tr}[(\sum_i C_i^2)^2]$, and $H=\sum_{ij}\mathrm{tr}(C_i C_j C_i C_j)$. Then $A-H=C_A K/2$ by expanding the commutator square. In $\mathrm{tr}\log(-D^2)$ the angular fourth-order term times $|p|^4$ is

$$
 -\tfrac12 A+A-(2A+H)/6=(A-H)/6=C_A K/12.
$$

Indeed expand with linear part $-2i\,\hat p\cdot C/|p|$ and quadratic part $-\sum C_i^2/|p|^2$. The sphere averages are $\delta_{ij}/4$ and $(\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})/24$, by invariance and contraction. In $W_1$ the scalar multiplicity is $1-4/2=-1$. The square of the spin term in the vector log gives $+\sum_{\mu\nu}\mathrm{tr}(\Omega_{\mu\nu}\Omega_{\nu\mu})/|p|^4=+C_A K/|p|^4$. The angular $W_1$ coefficient is therefore $11 C_A K/(12|p|^4)$.

To return to $s=0$, use $H^0D=\mathrm{ad}\,j_\mu$, $j_\mu=\sum_\nu[B_\nu,[B_\mu,B_\nu]]$, so that $\sum B_\mu\cdot j_\mu=K$. The operator identity follows by commuting $D_\mu$ through $D^2$. Differentiating the determinants gives

$$
 \dot W_s=\operatorname{Re}\mathrm{tr}\{\dot G_s H_s^{-1}(H^0D)M_s^{-1}\}.
$$

This follows from $H_sD=H^0D+G_s^*M_s$. In degree four the two inverses can both be evaluated at zero. Since $\dot G_{s,\mu}=-C_\mu$, the answer is $+C_A K/|p|^4$, independent of $s$. The angular $W_0$ coefficient is $-C_A K/(12|p|^4)$. By (9), $\mathcal R(K)=12$. We conclude that $V^{-1}\mathcal R(w_4)=-2J_N+c+o_r(1)$. Replacing $|p|^4$ by $\lambda(p)^2$ changes an integrable singularity. The remaining Brillouin-zone Riemann sum has a finite limit.

The two coefficients are $-9$ from the vacuum diagrams and $-2$ from the winding integral. Keeping the based gauge Jacobian and the winding response matters even for the size logarithm.

### Controlling the other lattice terms

**PROVED at the coefficient level.** The estimates below give a limit for the finite part as $n\to\infty$. Boundedness alone would not fix the sign between $n$ and $Ln$.

Here are details of the quadrature used in the argument. Write $h=1/n$. The reciprocal grid has fixed shape after division by $h$. Normalize every one-momentum sum by $1/V$, so that its integral is over the Brillouin torus with $dp/(2\pi)^4$. For a homogeneous function $H_j(p)$ of degree $j=-2,-1,0$, smooth in direction and cut off smoothly near zero, the sum (omitting zero) less the integral is

$$
 h^{4+j}\gamma_r(H_j)+O_{r,m}(h^m)
$$

for a cutoff equal to one near zero, for any fixed $m>4+j$. To prove this, rescale $p=hx$. The quadrature error for a smooth shell $|x|\asymp R\ge1$ is $O_{r,k}(R^{4+j-k})$ by Poisson summation. Indeed the nonzero dual frequencies are separated from zero, and integrating a smooth bump $k>4$ times by parts gives a summable frequency bound. The dyadic tail converges with arbitrarily high power, so the scaled discrepancy has a limit independent of the outer cutoff. On $|x|\le1$ omit $x=0$ in the sum and retain the integrable singularity in the integral. An odd $H_{-1}$ has zero discrepancy by reflection. A remainder of size $O(|p|)$ with $k$-th derivatives $O(|p|^{1-k})$ has discrepancy $O_r(h^5)$. Sum the smooth-shell bounds down to $R=h$, and bound the inner ball by its scale. This proves, in particular,

$$
 I_N=I_\infty+\alpha_r n^{-2}+\gamma_r n^{-4}+O_r(n^{-5}).
$$

The local homogeneous expansion used here is that of $1/\lambda$ through degree zero. The same estimate through leading order applies to (12).

For the remainder of a two-loop graph the amplitude has the form $V^{-1}\sum_{p,q}' f(p,q)$. Each numerator is a trigonometric polynomial from a finite plaquette or gauge derivative. There are at most three simple scalar propagators, on $p,q,p+q$, with precisely the zero modes of its lines omitted. This follows by pairing four fields at one vertex or three fields at each of two vertices. Contractions within a single cubic vertex give zero by the antisymmetric colour tensor. The two ghost vertices give the same three lines, and the quadratic ghost-link vertex has two lines. Subtract the homogeneous terms specified above, using the $\lambda$-numerators there. On scaling both momenta by $R$ near zero the remainder and its rescaled derivatives are $O(R^{-3})$ away from the three singular planes. The original degree is $-4$. The subtraction cancels that degree, by (4) after symmetrizing over permutations of the three lines in each cubic graph. These permutations preserve the momentum grid. On a unit rescaled shell the only remaining singularity at a plane is a single normal pole of order at most two. Analyticity of the rescaled vertices and the nonzero denominators off that plane give the same bounds for derivatives after removing that simple propagator.

For precision, split into smooth shells $\max(|p|,|q|)\asymp R$ at the common origin. In rescaled variables use three disjoint narrow neighbourhoods of the planes and a smooth complement. Near each plane a grid-preserving linear change takes its normal variable to $p$. The other variable is smooth on this piece. Taylor expand in the normal variable through homogeneous degree zero, multiplying each term by an even smooth cutoff equal to one at the plane. The degrees are $-2,-1,0$, with the middle term odd. The remainder is $O(|p|/R)$ in the rescaled bound. Apply the one-momentum estimate to the normal sum and smooth quadrature to the tangential sum. The smooth complement allows arbitrarily high powers by integration by parts. For $R\ge h$, there is a factor $V R^8R^{-3}=O_r(n^4R^5)$. The relative terms of order $(h/R)^2,(h/R)^4$ therefore give $n^2 A_R+B_R$, where $A_R=O_r(R^3)$ and $B_R=O_r(R)$ are independent of $n$. The error from $(h/R)^5$ is $O_r(n^{-1})$ per shell. For $R<h$ the integral times $V$ and the grid contribution are $O_r(h)$ in total. There are only boundedly many nonzero grid points there and none at smaller than a fixed multiple of $h$. The omitted tails $n^2\sum_{R<h}A_R$ and $\sum_{R<h}B_R$ are $O_r(h)$ too. This yields a volume term, an $n^2$ term, a constant, and an error $O_r((1+\log n)/n)$. Away from the common origin the same single-plane argument applies at fixed scale. A one-line Haar graph follows from the single-sum estimate. The explicit $V I_N^2$ has this form as well. In particular these remainders cannot supply another logarithm.

The apparent $n^2$ term cancels in the sum of vacuum graphs. Its coefficient comes only from the $1/|p|^2$ pole of a **single** soft line, with the other loop integrated. A soft ghost has an exterior difference from $d^*$ on its antighost end, so its constant numerator vanishes. The separately evaluated based term has only $J_N$. For a gluon the propagator at this order is $\delta_{ab}\delta_{\mu\nu}/|p|^2$. The factor $\gamma_r(|p|^{-2})$ thus multiplies the colour and vector trace of the one-loop constant-field quadratic form in infinite volume. The following marking argument identifies its coefficient, including the Haar term.

Mark the soft gluon contraction, remove its propagator and hold its two ends fixed as a constant field $B$. In the quartic vacuum term $-1/4!$, choosing the two constant-field slots gives $-6/4!=-1/4$. This is the linear log-determinant term in the part of the Hessian quadratic in $B$. At the two cubic vertices choose one slot at each for $B$ and pair the other two across. The factor is $3\cdot3\cdot2/[2(3!)^2]=1/4$, the quadratic log-determinant term in the Hessian linear in $B$. Marking the gluon at the two ghost vertices gives the quadratic term of the ghost log determinant. At its quadratic link vertex it gives the linear log trace. Marking the one Haar contraction gives the quadratic link-density term itself. This list exhausts the Wick terms in (8) in the averaged gauge. Equivalently, in a Wick pairing there is one marked term for each choice of the soft line. A term with two soft lines can be excluded from this argument by first keeping the other loop outside radius $\epsilon$. The integral of the soft-pole coefficient for that loop inside radius $\epsilon$ is $O(\epsilon^2)$, since its worst singularity is $O(|q|^{-2})$ by the same degree count. Then send $\epsilon$ to zero. The marked sum per volume is exactly the infinite-volume quadratic form computed in (12), up to the common trace contraction. Its value is zero. This also accounts for momentum-independent lattice measure terms, which individually can have a nonzero $n^2$ contribution.

It follows that $b_*=c_{\rm vol}V-9J_N+b_r+o_r(1)$, for a shape-independent Brillouin-zone volume density $c_{\rm vol}$ and a finite $b_r$. Equations (9)–(12) now give

$$
 k(n,rn)=c_{\rm vol}V-\frac{11}{8\pi^2}\log n+c_r+o_r(1). \tag{13}
$$

Here $c_r$ is defined by this convergent subtraction. It includes the finite lattice and winding contributions. No sign of $c_r$ is needed for the step.

Let $K_n=k(n,2u)-2k(n,u)$. At the aspect in the question, the generalized order-$g^2$ term in $D$ is $g^2 K_n$. Its finite value is (8)–(10). Its asymptotic size and size step are

$$
 \boxed{\begin{aligned}
 K_n&=\frac{11}{8\pi^2}\log n+c_{2/\rho}-2c_{1/\rho}+o_\rho(1),\\
 K_{Ln}-K_n&=\frac{11}{8\pi^2}\log L+o_{\rho,L}(1).
 \end{aligned}} \tag{14}
$$

Both are strictly positive for sufficiently large multiples $n$ of 512, for each fixed integer $L>1$. They have the opposite sign for $J=-\log P$. Formula (14) concerns a coefficient, with weak coupling taken first. It does not bound the change of the full remainder at fixed $g$ as $n$ grows.

### Size of the shape term

There is an order-of-limits effect even in the part proportional to spatial volume at high aspect. The following refinement specifies which part of the size in (14) the bulk calculation misses. Write $z=n/t$, with $t\to\infty$ at fixed rational $z>0$. Define the limits

$$
 u_z=\lim t^2(I_N-I_\infty),\quad h_z(B)=\lim {t^2\over V}w_2(B),\quad
 j_z=\lim\big[J_N-\log(t)/(8\pi^2)\big].
$$

Equations (11), (12) and the quadrature estimates give their existence. The variables $u_z$ and $h_z$ are determined by the continuum homogeneous symbols $1/p^2$ and $-\partial_i\partial_j\log p^2$, respectively. Smooth cutoff choices give the same quadrature errors at this order.

One can keep the shape dependence of the vacuum remainder explicitly. In the term $-6 V I_N^2$ separate $-6V(I_N-I_\infty)^2$. The remaining term linear in $I_N-I_\infty$ is a single-line quadrature with a constant numerator. Combine it with the other single-soft-line contributions in the shell proof. Their integrated soft numerator is a scalar after contraction with the Feynman propagator. Its constant term vanishes by the marking argument. Its Taylor coefficients through degree two exist under the hard integral. After subtraction of the homogeneous two-loop graph, the normal degree-zero coefficient is at worst $O(|q|^{-3})$ at the other loop's origin, by the shell bounds. One can take the expansion off $|q|<\epsilon$ and then let $\epsilon\downarrow0$. The Brillouin zone, the integrated vertices and a radial cutoff have all signed coordinate permutations as symmetries. Thus the quadratic Taylor polynomial of the traced numerator is a multiple of $|p|^2$. The degree-zero term after division by $\lambda(p)$ is a constant. The possible angular term from expanding $1/\lambda$ about $1/p^2$ multiplies the vanished constant numerator. For a smooth cutoff equal to one near zero, the discrepancy for a constant is just minus its omitted grid value divided by $V$, up to arbitrarily high inverse powers of $n$. This residual contribution is independent of shape after multiplication by $V$. The same reasoning applies to a soft ghost, whose mass numerator already vanishes. The nonzero-momentum remainder of $V^{-1}\mathcal R(w_4)+2J_N$ also has a shape-independent integral limit. Consequently there is a lattice constant $c_{\rm lat}$, independent of $z$, such that

$$
 k(n,t)-c_{\rm vol}V+\frac{11}{8\pi^2}\log t
 =c_{\rm lat}-11 j_z+
 z^3\left[-6u_z^2+\tfrac12\mathcal R(h_z^2)\right]+o_z(1). \tag{15}
$$

This also defines $c_{\rm lat}$ by convergent subtraction at $z=1$ using (8)–(12). At $z=512$ and $256$, (15) gives a finite-part prescription for the constant in (14).

For the large-$z$ coefficient one needs only

$$
 u_z=1/12+O(z^{-1}),\qquad
 h_z(B)=-|B_4|^2/3+O(z^{-1})|B|^2,\qquad j_z=O(1+z).
$$

Here is one way to check the errors. Measure lengths in units of $t$. For each nonzero temporal momentum $m=2\pi k$, spatial Poisson summation of $1/(p^2+m^2)$ gives image terms $e^{-|m|z|\ell|}/(4\pi z|\ell|)$ for nonzero $\ell\in\mathbb Z^3$. The Fourier transform follows by solving the radial equation $(-\Delta+m^2)G=0$ away from zero and imposing unit flux there. Differentiation in $m^2$ gives the squared denominator. Momentum numerators give spatial derivatives. These images sum to $O(e^{-c z})$ for $z\ge1$, with a fixed $c>0$, for all three stated symbols. One can first make these manipulations with proper time bounded away from zero and infinity. The exponential image bounds justify removal of the short-time cutoff and, for $k\ne0$, the long-time cutoff. The $k=0$ spatial sum with its origin omitted differs from its infinite-space counterpart by $O(z^{-1})$ for the degree $-2$ symbols, by the same homogeneous quadrature argument in three dimensions. For the squared denominator its whole static sum is $z\sum_{\ell\ne0}(2\pi|\ell|)^{-4}$. The $k\ne0$ infinite-spatial finite part for this denominator is a fixed constant after the ultraviolet log is removed. For example, integrating in three spatial dimensions gives $1/(8\pi |2\pi k|)$ per nonzero $k$, with harmonic divergence. A different local cutoff only changes a constant.

In infinite space the vacuum-subtracted tadpole is $1/12$ by (4). The three spatial entries of the quadratic holonomy form vanish, since spatial momenta can be translated in the integral. Equivalently, integrate the spatial derivatives of the thermal-minus-vacuum logarithm, whose spatial boundary term vanishes. The trace of the continuum symbol $-\partial_i\partial_j\log p^2$ is $-4/p^2$. This gives the time entry $-1/3$. Thus the two successive limits of the shape-dependent $z^3$ term in a single trace give

$$
 -6(1/12)^2+\tfrac1{18}\mathcal R(|X_4|^4)
 =-\tfrac1{24}-\tfrac5{144}=-\tfrac{11}{144}.
$$

For two periods this gives $+(55/384)\rho^3+O(\rho^2)$ in the finite part of $K_n$ when **first** $u\to\infty$ at fixed $\rho$, **then** $\rho\to\infty$. The extra $5/144$ in a single trace comes from the square of the quadratic time-holonomy potential. The error constant for the large-aspect expansion at 512 remains unevaluated. At the specified aspect the finite formula is (10) or the subtraction in (15). The large-$n$ sign in (14) requires no large-aspect approximation.

**Check from the coupling response.** The exact fixed-box limit is $g^2\partial_{g^2}D\to3/2$. To check the derivative without differentiating an $o(1)$, use convexity of $\log Z_0(t)$ in $\beta$, which follows from its representation as the log Laplace transform of a positive sum of eight Wilson measures. For $b'>1$, bound $\beta(\log Z_0)'$ between its backward secant to $\beta/b'$ and forward secant to $b'\beta$, with the corresponding factors $1/(1-1/b')$ and $1/(b'-1)$ on the log differences. The fixed-box mass formula gives the limit $-(9V-3)/2$ when $\beta\to\infty$ and then $b'\downarrow1$. Combining the two periods gives $\beta\partial_\beta D\to-3/2$. Multiplication by the derived running coefficient $b=11/(12\pi^2)$ gives $3b/2=11/(8\pi^2)$, agreeing with (14). This coupling check by itself would require a matching argument to predict a size step.

### Short periods and scope

The citations for (1) assume sides at least three. The slice argument also covers $u=1,2$ for the cubical Wilson action that counts one positively oriented plaquette per site and plane. Here are the details that extend the leading coefficient. The Fourier curl complex used above works with a one-site circle (its difference is zero) and a two-site circle (both oriented bonds are retained). The periodic flat tuples in a based gauge are the commuting cycle holonomies. To see this for short sides, lift to the cubical universal cover. Flat plaquettes allow two successive steps in different directions to be exchanged. Contract inverse steps and use the cycle holonomies to descend. This argument uses the plaquettes even when a lifted face has identified edges downstairs.

In the averaged gauge the based ghost determinant at zero is $V^{-3/2}(\det'\Delta)^3$. In one colour, projecting the $V-1$ coordinate vectors off constants has Gram matrix $I-\mathbf1\mathbf1^{\mathsf T}/V$ and determinant $1/V$. On mean-zero fields $d^*d$ then has determinant $\det'\Delta$. For $d$ spacetime directions the nonzero link Gaussians give $(\det'\Delta)^{-3d/2}$. Passing from the orthonormal constant coordinate to the mean $B$ supplies $V^{3d/2}$. Scaling $B$ to $X$ supplies $V^{-3d/4}$. Their product is $V^{3(d-2)/4}/(\det'\Delta)^{3(d-2)/2}$. The constants outside this expression depend only on $d$ through a fixed factor and a factor to the power $V$. The angular log coefficient in $d=4$ is independent of the chart radius. In $d=5$ the matrix integral converges. This recovers both leading coefficients with the same constants as on the larger boxes.

For a nonzero temporal twist choose an odd spatial cycle. Its holonomy and the time holonomy anticommute. Both are traceless unit quaternions on perpendicular axes. Other spatial holonomies commute with the first. The time relation forces them to be central for even cycles and equal up to sign to the first for odd cycles. There are finitely many conjugacy orbits, each of dimension three. The adjoint holonomies commute, with no common invariant vector. They split into characters, each nontrivial in at least one direction. The shifted Fourier complex has zero cohomology by the same contraction as above. Thus the Hessian is positive normal to each orbit after basing. The based link space has dimension $3((d-1)V+1)$, so Gaussian integration gives $O_N(g^{3(d-1)V})$. This proves the twist bounds also at short periods. It extends (1), (2), (7) and (10) to all integers $u\ge1$ at the stated aspect, with the same order of limits.

**ARGUED interpretation.** The fixed-box result rejects the ordinary pressure expansion for the projected trace. The generalized coefficient in (14) has the sign Fable asked for in $J$. It gives an entry test in the large-size limit of that coefficient. It supplies no positive $K$-independent $\eta$ for the full Wilson readout. In particular $g^2\rho\ll1$ bounds neither the fixed-box errors uniformly in $n$ nor $b g^2\log n$. At fixed bare $g$, an arbitrarily large scale change can leave a weak-coupling expansion. Even within that expansion, terms suppressed only by inverse logarithms of $g$ can exceed $g^2$. A sign for a coefficient and a sign for data along a cutoff trajectory need separate error estimates.

## Ladder update

**STEP-1.** Record a positive large-size coefficient step for $\log P$, hence a negative one for Fable's $J$. The factor $11/(8\pi^2)$ multiplies $g^2\log L$ in this fixed-box coefficient extraction. The recalled $55/(768\pi^2)$ multiplies $\rho^3 g^4\log L$ in the bulk pressure calculation. Maxwell has zero continuum size step, and five-dimensional Wilson SU(2) has a reversed leading finite-box step. These tests leave the uniform inequality on the trajectory **GUESSED**. The missing estimate must bound the full difference between sizes, including the lower powers and inverse logs, on the prescribed sequence of cutoffs.

Research text for FINISH row 1827 at `f0821ebaf`. The derivations use hand arguments. No computation is a proof input. The new results have no independent check and grant no status.

RESULT: For four-dimensional SU(2) Wilson with all eight centre insertions, every $n=512u$, integer $u\ge1$, has (1) as $g\downarrow0$ and the generalized $g^2$ coefficient $K_n=k(n,2u)-2k(n,u)$ from (10). For each fixed integer $L>1$, as $n\to\infty$ through these sides, $K_{Ln}-K_n$ tends to $+11\log L/(8\pi^2)$, with the opposite sign in Fable's $J$. For each such $L$, all sufficiently large such $n$ and all sufficiently small $g>0$ depending on $n,L$, the full step in $D$ is positive by (2)–(3). For every Maxwell coupling $e>0$ the continuum step at this fixed shape is zero. For five-dimensional SU(2) Wilson on $n^4$ spatial sites with sixteen insertions, the same $L,n$ sequence gives $-9\log L/4$ in log purity when $g\downarrow0$ first and $n\to\infty$ second. The uniform STEP-1 inequality and (PUR-io) remain open.
