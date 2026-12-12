# Row 2255 · Independent check of the one-wall stiffness

This is an independent check by OpenAI of the Wilson slab at revision `0e63beb26a45394b56d221b3812a529ebf883a93`. The source wall has $e^{\theta X}$ on its direction-1 links. At fixed far pin $z$, the stiffness is $H_z=(d/n^3)\partial_\theta^2[-\log k_d(\theta X,z)]_{\theta=0}$, with $H=H_{\mathbf1}$. Throughout $n\ge3$, $d\ge1$ and $\beta\ge0$ for Wilson slabs. The step multiplies the integer height by $s'\ge2$ at the same spatial side $n$ and coupling $\beta$. The verdicts refer to the statements as written. **CHECKED** identifies what this reviewer verified, **PROVED** introduces a written derivation, **CITED** identifies an input, and **ARGUED** and **GUESSED** retain the strength of the source's physical interpretations.

**CHECKED.** The homogeneous Wilson charge formula holds, including its normalization. The small-$\beta$ height step fails at any fixed finite aspect bound. The first correction is at L51, where sewing two kernels that omit boundary plaquettes requires the spatial weight of the cut.

## Verdicts

Line numbers refer to row 2235 unless another source is named.

| Item | Verdict | Lines checked | Re-derived and relied on | First defect or qualification |
|---|---|---|---|---|
| 1. Holonomy | **HOLDS** | L42–46, L59–69 | Re-derived the periodic site-frame substitution, independent wall conjugation and the $n^2$ chain rule from Haar invariance. | None. Arbitrary far pin. |
| 2. Charge formula | **HOLDS WITH CORRECTION** | L70–89, L105, L373–374 | Re-derived the twisted trace, positive transfer, spin multiplicity traces, circle variance, Casimir bound and Wilson coefficient. Used compact-group orthogonality and the Bessel identities below. | L74's converse needs a coefficient condition. L81's strict sign excludes $\beta=0$. L85 confuses a one-wall marginal with a two-wall joint weight. The formula in L75 holds as written. |
| 3. Height one | **HOLDS** | L90–95 | Reduced the integral to dot products of Haar $S^3$ spins, using the flat far wall. | None. |
| 4. Strong coupling and Addendum | **HOLDS WITH CORRECTION** | L98–141, L373, L376 | Re-derived the pin-uniform tail, minimal link sets, Haar integral, coefficient and height-four conditioning. Used Schur orthogonality and the positive physical cut law. | L134 gives a variance interpretation to a rough-pin curvature. L137 omits the cut plaquettes with L44's kernels. The stated uniform asymptotic survives. |
| 5. Corollary 6 | **HOLDS** | L142–151, with L209, L211, L213 for scope | Derived the ratio and used continuity to hit each prescribed cutoff. Applied the same result at $n=\lceil4As'\rceil$ for fixed $A$. | None in the corollary. L213 reuses the $A=1$ threshold when $A>1$. |
| 6. Abelian comparison | **HOLDS** | L152–159 | Re-derived divergence, flux counting, matching across positions and the column coefficient. Used the integer Fourier series of the U(1) Wilson weight. | None in Proposition 7. L158's height-independent mass interpretation goes beyond its calculation. |
| 7. Lemmas 8–10 and K3 | **HOLDS** | L160–192, L375 | Re-derived the plaquette derivative, the conditional mean and the sign of the gauge commutator. Used the two transcriptions specified there and checked row 2218 against row 2228. | None for the two stated transcriptions. L177's nonzero example requires $\sin a\sin b\ne0$. |
| 8. Sharing and the floor | **HOLDS WITH CORRECTION** | L193–214, especially L195–201, L209, L213 | Derived equivalence on the same domain, justified twice-differentiated Perron convergence, and checked strict positivity at fixed $n,\beta>0$ by a separate sector comparison. | L195 inherits L51's cut-law error. L197 assumes the desired sharing. L199's spectral argument alone gives a nonnegative limit. |
| 9. Lean 4.36.0 | **NOT CHECKED** | L117–118, L359, L370, L376 | Prepared a finite test of Lemma C on the odd $3\times3$ transverse torus at $d=3$. No finite computation is a premise of items 1–8. | No kernel run or axiom output. |

## Sources

Unqualified line numbers below refer to row 2235. The following paths start at the repository root.

| Source | Path and lines used |
|---|---|
| Row 2235, primary note | `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-shortstep-fable.md` L38–214, L240–247, L366–394. The complete note was read. |
| Record and original brief | `.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md` L2318 and L2338 identify the two briefs. Item 2 of the original short-step brief requires every $n\ge s'd$ and permits a fixed positive lower cutoff. |
| Row 2078, slab and sewing | `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-p4-band-carbon.md` L91–104, L131–149, L226–231, L242, L288–293 |
| Row 2082, check of sewing | `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-p4-band-carbon-check-astra62.md` L18–31 |
| Row 2218, wall current | `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-wilsonsew-fable.md` L25–46, L72–85, L217–223 |
| Row 2228, check of the conditional current | `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-checktwist-astra62.md` L15–30, L102–106 |
| Row 2200, cited two-dimensional template | `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-spintemplate-astra62.md` L21–35, L54–86, L96–108, L123–125 |
| Row 2235, implementation and guide scripts | `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmteg-shortstep/slab.c` L41–74, L124–176. The same directory contains `lemmaC_enum.py` L6–45, `lemmaD_tensor.py` L12–59, `lemmaD_haar.py` L17–33 and `analyze_f0.py` L4–18. L244 and L392 of the primary note give the wrong directory. |

## Boundary weights and the cut

**PROVED.** Let $k^o_h(A,B)$ denote precisely L44–46's integral, which omits plaquettes contained in either pin. Write $W_s(z)=\exp(\beta\sum_{p\subset z}\operatorname{Re}z_p)$ for the spatial weight of one slice and $M=W_s^{1/2}$. Counting plaquettes at an interior cut gives
$$
 k^o_{h+r}(A,B)=\int k^o_h(A,z)\,W_s(z)\,k^o_r(z,B)\,dz .
$$
Equivalently, $k_h(A,B)=M(A)k^o_h(A,B)M(B)$ sews against Haar $dz$ alone. Every seam wall $A_g$ has trivial spatial plaquettes, so $M(A_g)$ is constant in $g$. Both conventions give the same logarithmic curvature at every fixed far pin. L51 is the first incorrect equality with L44's convention and ordinary Haar $dz$. Neither factor in its product includes the spatial plaquettes of the cut. Taking the half-weight kernels gives exactly the cut law specified in the brief. One can also keep $k^o$ and put $W_s(z)$ in the cut measure. Conditioning on $z$ gives the advertised lower-slab law in either convention. L53's blanket statement about all pins must respect the explicit flat-pin hypotheses in L103 and L154. **CITED** for the independent record of this convention, row 2078 L133–149, row 2082 L20–29 and row 2218 L25–27, L39–41.

## 1–3. Holonomy, positivity and height one

**PROVED (1, L59–69).** Write $w=e^{\theta X}$. On the source wall use the site frame $h(x)=w^{x_1}$ on representatives $0,\ldots,n-1$ and extend it by the identity on every higher level. The transformed wall link $h(x)w h(x+\hat1)^{-1}$ is $1$ on internal bonds and $w^n$ on the wrap. Transverse links stay $1$. The induced substitutions on the first temporal links preserve product Haar measure and every plaquette trace. This works also when the next slice is the prescribed pin at $d=1$. A constant source-wall frame conjugates the seam while fixing that pin. Thus $F_{d,z}$ is central for every $z$. Conjugacy of $e^{\varphi X}$ and its inverse makes its restriction even. Compact integration of the analytic Wilson integrand gives analyticity. The factor $n^2$ in $u_d(z)$ comes from $\varphi=n\theta$.

**PROVED (2, L70–82).** Transfer around the periodic $x_1$ direction with both walls flat, using the seam of item 1. A direction-1 plaquette pairs an edge of the next slice, transformed by its endpoint frames, with the inverse edge of the current slice. Integration of the intervening direction-1 links is Haar averaging over the interior frames, hence the orthogonal projection $P$. The exceptional transition also applies the rotation of the lower endpoints. Plaquettes lying within one cross-section supply the positive multiplication $W$. The coupling between successive cross-sections is the tensor product $K_0$ of convolutions with $\kappa(U)=e^{\beta\operatorname{Re}U}$. Splitting $W$ equally between adjacent transitions gives $T=W^{1/2}K_0P W^{1/2}$ and $F_d(g)=\operatorname{Tr}(T^nR_0(g))$, up to inversion of $g$ under the opposite pullback convention. $R_0(g^{-1})$ is the representation with the convention in L78. Each irreducible SU(2) character has the same value at $g^{-1}$ and at $g$. Each endpoint action preserves the link convolution kernel by conjugation and preserves $W$ by gauge invariance. In particular $P$ commutes with $K_0$, and $R_0$ commutes with $T$.

**PROVED (normalization, L81, L105, L373).** Put $m=2j$ and use the Haar angle density $2\sin^2\alpha/\pi$ and $\chi_j=\sin((m+1)\alpha)/\sin\alpha$. Integration gives
$$
 b_j=\frac1\pi\int_0^\pi e^{\beta\cos\alpha}
 \{\cos(m\alpha)-\cos((m+2)\alpha)\}\,d\alpha
 = I_m(\beta)-I_{m+2}(\beta)
 =\frac{2(m+1)}{\beta}I_{m+1}(\beta).
$$
In particular $b_{1/2}/(2b_0)=I_2/I_1=\beta/4+O(\beta^3)$. For $\beta>0$ the coefficients are strictly positive. At $\beta=0$, L81's strict sign needs its removable-endpoint interpretation, $b_0=1$ and $b_{j>0}=0$. Then $F_d=1$ in the omitted-wall convention and $H=0$. The Bessel identities used here are the cosine integral, the first recurrence and the defining power series. [NIST DLMF 10.32.3](https://dlmf.nist.gov/10.32.E3) · [10.29.1](https://dlmf.nist.gov/10.29.E1) · [10.25.2](https://dlmf.nist.gov/10.25.E2)

**PROVED (trace and charge).** On one link convolution has eigenvalue $b_j/(2j+1)$ on the $(2j+1)^2$ matrix coefficients of spin $j$ by Schur orthogonality. Its trace is $\sum_j(2j+1)b_j=e^\beta$. The finite tensor product $K_0$ is positive trace class, $K_0P=PK_0P\ge0$, and bounded multiplication on both sides gives $T\ge0$ trace class. This verifies the trace-class assertion independently of Mercer. Mercer also applies to the continuous Hermitian kernel on the compact product with full-support Haar measure once operator positivity has been established. To justify the twisted trace directly, $T$ and $T^{n-1}R_0(g)$ are Hilbert–Schmidt and the trace of their product is the integral of their two kernels with arguments reversed. This is precisely the closed chain with one rotated transition. Pointwise positivity alone would not justify the operator sign.

On each isotypic summand $V_j\otimes\mathcal M_j$ the commuting transfer is $1\otimes T_j$, $T_j\ge0$. Hence $a_j=\operatorname{Tr}_{\mathcal M_j}T_j^n\ge0$ and $\sum_j(2j+1)a_j=\operatorname{Tr}T^n$. The invariant constant vector has positive matrix element against $T^n$ because its integral kernel is strictly positive, so $a_0>0$. Restriction to the circle puts one unit of multiplicity at each charge $k=-2j,-2j+2,\ldots,2j$. Thus $\pi_k=F_d(1)^{-1}\sum_{j\ge|k|/2,\,2j\equiv k\ ({\rm mod}\ 2)}a_j$. This distribution is symmetric and the analytic circle function permits two Fourier derivatives. With $p_j=(2j+1)a_j/F_d(1)$ this gives
$$
 H=\frac dn\operatorname{Var}_{\pi}k
 =\frac{4d}{3n}\sum_j j(j+1)p_j
 \ \ge\ \frac dn(1-p_0).
$$
Write $q_d=(n/d)H=\operatorname{Var}_{\pi}k$ for the homogeneous curvature in the holonomy angle. Here $4j(j+1)/3$ is the mean of $k^2$ within spin $j$, whose minimum over $j>0$ is $1$. L74's “equivalently” is a one-way implication if the circle criterion only requires nonnegative symmetric Fourier coefficients. For instance $3+2\cos(3\varphi)=3+\chi_{3/2}-\chi_{1/2}$ satisfies that criterion. For equivalence the nonnegative-frequency coefficients also need $\hat c_m-\hat c_{m+2}\ge0$ for $m\ge0$. The Wilson proof establishes the stronger character statement directly.

**CHECKED (scope of positivity and of $p_0$, L85–88).** The proof uses positive type of the cross-plaquette factor, the link-reflection positivity input in the transfer direction. Plain positivity of a Boltzmann density is insufficient. For example, take the strictly positive central weight $e^{-\lambda\operatorname{Re}U}$, $0<\lambda\ll1$, at height one and odd $n\ge3$. Its fundamental coefficient changes sign. The $n$-bond winding column computed below gives $a_{1/2}=2n^2(-\lambda/4)^n+O(\lambda^{n+1})<0$. This disproves an unrestricted extension. A particular geometry can still have nonnegative sector traces without this input. For example, an even power of a self-adjoint transfer is positive. In U(1) the coefficient is $I_k$ itself, as used in Proposition 7. A far pin also matters. Put $-1$ on the far seam and $1$ elsewhere on that wall. Multiply the direction-1 seam links at *every* height by $-1$, using a Haar substitution on the free links. Plaquettes crossing the seam receive two central signs. Hence $F_{d,z}(g)=F_{d,\mathbf1}(-g)$ at any height. For $\beta>0$ the homogeneous $a_{1/2}$ is strictly positive. Matrix elements of the open temporal transporter between walls give nonzero interior-gauge-invariant functions of source spin $1/2$. On the invariant space $K_0$ is positive and injective and $W^{1/2}$ is invertible, so the spin-$1/2$ trace of $T^n$ is positive. The far central seam therefore makes $\hat c_1$ negative even for $d\ge4$. Such a pin retains a central curvature but its circle coefficients cannot define the probability in item 2.

In L85 the one-wall singlet weight is the marginal $p_0=\sum_{j'}p_{0,j'}$. Row 2078 L226–231 uses the **joint** singlet weight $p_{00}$. A state with singlet lower wall and adjoint upper wall counts differently in the two bounds. The joint bound can be recovered at any height with two additional steps. Resolve both commuting wall rotations. Their diagonal central element $(-1,-1)$ acts trivially on the interior-gauge-invariant space, since the constant frame $-1$ at all sites acts trivially. Thus both spins are integers or both are half-odd-integers. Time reflection exchanges the walls, giving $2q_d=\sum_{j,j'}p_{j,j'}(c_j+c_{j'})$ with $c_j=4j(j+1)/3$. Outside $(0,0)$, two half-odd-integer spins contribute at least $2$, and a nonzero integer spin contributes at least $8/3$. Hence $1-p_{00}\le q_d$ also, by this additional argument. Row 2078 L242 uses precisely the parity restriction on the cube. L87's statement about domination by the lightest charged state requires spectral or multiplicity control beyond a small second moment.

**PROVED (3, L90–95).** At $d=1$ the only integrated variables are $T_x\in S^3$, with normalized surface measure. A bond has real trace $\operatorname{Re}(T_yT_x^{-1})=T_x\cdot T_y$. The direction-1 bond instead gives $T_x\cdot(e^{\theta X}T_y)$. This is the three-dimensional nearest-neighbor O(4) spin model on the periodic cube, with a uniform twist on those bonds or, by item 1, twist $e^{n\theta X}$ on the seam bonds. Left multiplication rotates two orthogonal real planes of $\mathbb R^4$. The free-energy curvature divided by $n^3$ is exactly the helicity modulus for this generator. The identification in L92 uses the flat far wall.

## 4. Leading surface and uniformity in the pin and height

**PROVED (L98–107).** Fix $d,n$ temporarily and let $N$ be the number of plaquettes in L106. For $r=2j$, the Bessel series gives
$$
 0\le b_{r/2}(\beta)\le e^{\beta^2/4}\frac{(\beta/2)^r}{r!}.
$$
For a spin assignment put $Q=\sum_p r_p$. The absolute value of the Haar integral is bounded by $\prod_p(r_p+1)$ for every pin, since all fixed link matrices are unitary. A plaquette containing a free link meets at most one source seam link. A first derivative on its spin matrix costs at most $r_p$ in operator norm, a second at most $r_p^2$. The product rule bounds the second derivative of the integral by $Q^2\prod_p(r_p+1)$, also for arbitrary pins. For $0\le\beta\le1$, pull $\beta^{m+1}$ out of the sum over $Q>m$. What remains is bounded by
$$
 e^{N/4}\sum_{r_1,\dots,r_N\ge0}
 (1+Q^2)\prod_{p=1}^N\frac{r_p+1}{2^{r_p}r_p!}<\infty .
$$
This gives the claimed uniform tail for the function and its second derivative. The constant at this stage depends on the finite box. The denominator $f_{d,z}(0)=1+O_{d,n}(\beta)$ uniformly, also directly from $e^{-N\beta}\le f_{d,z}(0)\le e^{N\beta}$.

**PROVED (L109–122, L376).** Move the source seam to each successive $x_1$-bond by a frame constant on every transverse section of the source wall. Thus each set $G_a$ for a nonconstant term contains a bottom vertical edge. If any free link occurs in just one nontrivial plaquette, its Haar integral is a single nontrivial matrix coefficient and vanishes. Here $n\ge3$ ensures an individual plaquette traverses a given link at most once. At a fixed longitudinal position the free longitudinal links then impose the condition that every touched interior vertex of $G_a$ has degree at least two.

Follow a non-backtracking walk from the bottom vertical edge until it reaches a boundary or first repeats a vertex. The far wall needs at least $d$ edges, with equality only for a straight column. A return to the source wall needs two different bottom vertical edges and a path of at least one edge between their tips. A three-edge return therefore has the shape of the U. A return to an interior vertex gives a simple cycle in addition to the initial bottom edge. The transverse torus has no loops or parallel edges for $n\ge3$. At $n=3$ a triangle has three edges in addition to the initial edge. This proves the bound of four in case (iii) also at odd $n$, without bipartiteness. Branching cannot evade a lower bound on the edges used by this walk. At $d\ge4$ the only three-edge possibility is the U, while $d=3$ also admits the column.

Since $Q\ge\sum_a |G_a|\ge3n$, equality uses only fundamental plaquettes, three per position, with every other plaquette trivial. Each free cross-sectional edge at position $a+1$ touched from the left must then be touched from the right by the identical edge. This forces the entire U to repeat around the circle, including at $n=3$. It also prevents changing from a U to a column at $d=3$. There are $2n^2$ distinct choices of its unoriented transverse bond.

**PROVED (L120–127, Haar integral).** Use the real fundamental character $\chi$. Schur orthogonality gives $\int\chi(AU)\chi(U^{-1}B)\,dU=\chi(AB)/2$. Reverse the orientation of the last trace in L123 using $\chi(u^{-1})=\chi(u)$. Integrating the two longitudinal links at the interior vertices of each U gives $4^{-1}\chi(M_a^{-1}w_a M_{a+1}w_a^{-1})$ with $M_a=\tau_a\mu_a(\tau'_a)^{-1}$. Conditional on the temporal links, multiplication on both sides preserves Haar on each independent $\mu_a$, so the $M_a$ are independent Haar.

The remaining contraction can be done without recursive character integrations. Write $m_a$ for the four real coordinates of $M_a$ on $S^3$, and $O_a$ for quaternion conjugation by $w_a$ on $\mathbb R^4$. Then $\chi(M_a^{-1}w_aM_{a+1}w_a^{-1})=2m_a^{\mathsf T}O_a m_{a+1}$. Isotropy and unit norm give $\int m_a m_a^{\mathsf T}\,dm_a=I_4/4$. Contracting the circle and including the first $4^{-n}$ gives
$$
 I_{\mathbf j}(g)
 =4^{-n}2^n4^{-n}\operatorname{tr}(O_0\cdots O_{n-1})
 =2^{-3n}\{2+2\cos(2\varphi)\}
 =2^{-3n}|\chi(g)|^2 .
$$
The trace has a scalar direction and the three-dimensional adjoint rotation through $2\varphi$. Thus $|\chi|^2=1+\chi_1$. Keeping just $\chi_1$ would miss the scalar at the level of the integral, even though its second derivative is the same. This is an adjoint contribution supported next to the source wall. The expansion does not identify an exact eigenvalue with height-independent mass at general coupling (L158, L200).

The U contribution to $-f''_{d,z}(0)$ is $8(2n^2)b_0^{N-3n}(b_{1/2}/2)^{3n}$. Evenness gives $f'_{d,z}(0)=0$, and multiplication by $d/n$ after division by $f_{d,z}(0)$ gives $16dn(\beta/4)^{3n}(1+O_{d,n}(\beta))$. The leading integral only uses levels zero and one. For the subsidiary flat-wall formulas in L103, the minimum at $d=1,2$ is $nd$. Equality forces one column at fixed transverse position by the same degree and matching argument. Across the $d$ links of a column the $d-1$ internal longitudinal-link integrations per position give $2^{-(d-1)n}$. The remaining fundamental convolution around the $n$-cycle has eigenvalue $1/2$ on its four matrix coefficients. A rotation of just one endpoint has trace $2\chi(g)$ there, so the column integral is $2^{1-nd}\chi(g)$. The $n^2$ columns contribute $4dn(\beta/4)^{nd}$ to leading order. At $d=3$ their coefficient adds to the U coefficient, giving $(4+16)3n=60n$.

**PROVED (Addendum, L129–140, corrected L137).** Write $Q_{h,z}=-f_{h,z}''(0)/f_{h,z}(0)=nH_z(h,n)/h$. For $D>4$ cut at height four, and set $w(dz)=W_s(z)k^o_{D-4}(z,z')\,dz$ with the omitted-wall convention. At $D=4$ use the point mass at $z'$. The exact identity is
$$
 Q_{D,z'}=
 \frac{\int Q_{4,z}\, f_{4,z}(0)\,w(dz)}
      {\int f_{4,z}(0)\,w(dz)} .
$$
The bounded derivatives on the finite height-four slab justify differentiation, and $w$ is positive and independent of the angle. Hence $Q_{D,z'}$ lies between the minimum and maximum of the height-four pin curvatures. Their common asymptotic is $16n^2(\beta/4)^{3n}(1+O_n(\beta))$. This proves uniform relative error for **all** $D\ge4$ and **all** $z'$ using only the height-four estimate. On the stated small-$\beta$ interval, $C(n)\beta\le1/4$ gives the lower bound $12n^2(\beta/4)^{3n}$. Multiplying the height by at least two then raises homogeneous $H$ by a factor at least $2(3/4)/(5/4)>1$. L134's pinned $Q_{h,z}$ is a curvature. Strict positivity here holds for rough pins at small $\beta$ too, but Theorem 2 constructs a charge probability only for the homogeneous slab.

## 5–6. Which short step fails

**PROVED (5, L142–151).** At any fixed $d\ge4$ and $n\ge3$ the leading constants at the two heights give $H(s'd,n;\beta)/H(d,n;\beta)\to s'$ as $\beta\downarrow0$. The common relative pin bounds give the same limit for ratios of suprema and of infima. Set $d=4$ and $n=4s'$. Choose $\beta_1>0$ so the denominator is positive and the ratio exceeds one throughout $(0,\beta_1]$. By analyticity of the finite-volume integral and its positive denominator, $H(4,n;\cdot)$ is continuous and starts at zero, so every $0<\varepsilon_0<H(4,n;\beta_1)$ is attained within that interval. The chosen endpoint itself is attained at $\beta_1$. Monotonicity in $\beta$ is unnecessary. For this slab $H(s'd)>H(d)=\varepsilon_0$, violating the proposed inequality for every $c>0$ and every $h_1\ge\varepsilon_0$, including $h_1=\varepsilon_0$. Any class containing the homogeneous slabs contains this witness. If the initial cutoff is imposed on the supremum over pins, tune the continuous supremum instead, using compactness of the pin space and the same uniform bounds.

**PROVED (wide boxes).** For *each fixed finite* $A\ge1$, take $d=4$, $n=\lceil4As'\rceil$. This is an allowed box, and the same fixed-$n$ limit and intermediate value argument give a positive $\varepsilon_*(A,s')$. Thus a fixed aspect requirement still permits counterexamples at arbitrarily small positive stiffness, including counterexamples at every sufficiently small prescribed lower endpoint. The particular $n=4s'$ witness lies outside $n\ge As'd$ when $A>1$. L213 cannot carry its numerical cutoff $\varepsilon_*(s')$ into that smaller family without new control in $n$. The wide-box deduction allows the witness and the cutoff to depend on $A$ and $s'$. The proof gives no common cutoff as $A$ grows, no order-one counterexample, and no conclusion on a trajectory restricted to different couplings. The brief's existential choice of a window with a higher lower endpoint remains open. A bounded exit condition of the type in row 2078 L288–293 also survives. L211's simultaneous enlargement of both $d$ and $n$ gives ratio $s'^2(\beta/4)^{3n(s'-1)}(1+o(1))$ for fixed $d\ge4,n$ and is a different scale change.

**PROVED (6, L152–159).** In the flat-wall U(1) model assign integer Fourier charges $q_p$ to plaquettes. Integration enforces signed conservation at every free link. In a cross-section this makes the vertical flux across every level equal to the seam charge $\kappa$. A nonconstant term has $\kappa\ne0$ and needs at least $|\kappa|d$ units of $\sum |q_p|$ at each longitudinal position. Equality at total degree $nd$ forces one vertical unit at each level, the same sign throughout, and no horizontal charges. Conservation at the interior vertices fixes the transverse position along each column. Conservation at the free transverse-section links fixes the same column and sign around the $x_1$-cycle. This also works for $d=1$. The $n^2$ columns and two signs therefore give $2n^2 I_0^N(I_1/I_0)^{nd}\cos\varphi$. The factorial tails of the Fourier series bound the twice differentiated remainder at fixed $d,n$, and $I_1/I_0=\beta/2+O(\beta^3)$. Hence $H^{U(1)}=2dn(\beta/2)^{nd}(1+O_{d,n}(\beta))$, with height ratio tending to zero. An outgoing and a returning wall flux have opposite Abelian phases and zero net charge. The surviving adjoint in the SU(2) U distinguishes the groups at precisely this order. This computation uses flat walls and does not use SU(2) stationarity at a rough Abelian pin.

## 7. The two transcriptions of the spin induction

**PROVED (L177–186).** Write $\mathsf X=x_0+\mathbf x$ and $\mathsf E=e_0+\mathbf e$. Conjugation rotates $\mathbf x$ by angle $2\varphi$ about $X$, so $E'(0)=2(X\times\mathbf x)\cdot\mathbf e$. This gives $2|\sin a\sin b|$ in absolute value, nonzero when the angles are chosen with nonzero sines. The example also works for the whole action. Set all $s$-links and temporal links to one. In an interior slice choose two consecutive $j$-links along an $s$-row to have values $e^{bZ},e^{aY}$, and all other links to be one. Only that consecutive pair contributes a nonzero first derivative under uniform left multiplication of the slice's $s$-links. The remaining time–$s$ plaquettes have zero derivative at the identity. Here $n\ge3$ keeps the two cyclic neighbors distinct. An Abelian conjugation or a simultaneous rotation of two O(4) spins gives zero.

At a fixed cut and upper configuration the lower law is the slab law with pin $z$. Its mean wall score is $k'_d(0,z)/k_d(0,z)=0$ by item 1, so the variance of that conditional mean vanishes. For the sign in Lemma 10, gauge invariance gives directly
$$
 (D_FS)(\omega^g)=(D_{\operatorname{Ad}_{g(x)^{-1}}F_\ell}S)(\omega)
$$
with the right-hand velocity taken at each link's initial site $x$. Differentiating $g=e^{\epsilon u}$ yields $V_u S=0$ and $V_u D_FS=-D_{[u(x),F_\ell]}S$. In imaginary-quaternion coordinates $[u,F]=2u\times F$. **CITED** for the original current identity and its previous check, row 2218 L31–46 and L217–223, row 2228 L15–30 and L102–106.

**CHECKED (L162–175, L188–192).** For the one-wall transcription, a pinwise ceiling $H_z(d)\le h$ yields $H(s'd)\le s'h$ under the true cut law. Item 4 shows the factor is sharp to leading order at small $\beta$. For the shared left twist the constant-profile action is periodic and nonconstant. An upper bound of zero on its second derivative at every translated configuration would make it constant by periodicity. Thus the gradient-only cell bound fails in that transcription. Lemma 10 supplies the factor two but supplies no variance gain by itself. The K3 conclusion at L191 is correctly restricted to these two implementations. Exclusion of every choice of frame, every cancellation against the orbital current, or every possible conditioning class would require further proof. The two-dimensional variance and boundary-gradient steps are **CITED** through row 2200 L23–34, L54–86, L96–108, L123–125. This review checks their two proposed transcriptions.

## 8. Sharing and the tall-slab limit

**PROVED (L193–197, L213).** In the physical cut law of row 2078, the zero first derivative at each pin gives
$$
 H(s'd,n)=\frac{s'd}{n^3}\mathbb E_Pu_d(z),\qquad
 H(d,n)=\frac{d}{n^3}u_d(\mathbf1).
$$
On the window $H(d,n)\ge\varepsilon_0>0$, division gives exactly
$$
 H(s'd,n)\le H(d,n)-c\min(H(d,n),1)
 \quad\Longleftrightarrow\quad
 \mathbb E_P u_d(z)\le
 \frac{u_d(\mathbf1)}{s'}\bigl[1-c\min(1,1/H(d,n))\bigr].
$$
The same equivalence holds in $q$ units since $u_d(z)=n^2 q_d(z)$. This is pointwise in the homogeneous starting parameters and uses the cut weight fixed above. L197 describes a reduction in the cut average that the proof would have to establish. A statement about typical pins does not follow from sewing. A theorem on $n\ge As'd$ for $A>1$ would only give the brief's inequality on that restricted domain. Likewise an estimate at the homogeneous starting pin does not prove the inequality starting from every rough pin of a larger class.

**CHECKED (what the argument at L199 establishes).** For fixed $n,\beta$, take the half-weight *physical-time* transfer $B$ of row 2078 L133, distinct from the transfer around $x_1$. Its smooth, strictly positive symmetric kernel on a compact space is positivity improving and compact. The Perron theorem for such kernels gives a simple positive top eigenfunction $\psi$ and a spectral ratio $\rho<1$ off its span. Differentiating mere pointwise convergence of kernels would be insufficient. For $D\ge2$, write $B^D(A,C)=\langle B(A,\cdot), B^{D-2}B(\cdot,C)\rangle$. The first two angle derivatives act only on the first kernel row, whose derivatives are bounded in $L^2$ along the compact source family. The spectral remainder after dividing by the top eigenvalue to the power $D$ is therefore $O_{n,\beta}(\rho^{D-2})$ also for these derivatives. Since $M(A_g)$ is constant, the omitted-wall normalization gives the same ratio. Thus
$$
 q_D\longrightarrow q_\infty
 =-\left.\partial_\varphi^2\log\psi(A_{e^{\varphi X}})\right|_0\ge0 .
$$
The sign follows from item 2. Theorem 5 gives strict positivity and the stated asymptotic at small positive $\beta$. Simplicity and positivity of $\psi$ alone do **not** imply strict curvature along flat connections. At $\beta=0$ the top eigenfunction is constant and $q_\infty=0$. The lightest-state argument at L200 does not supply the missing strictness for larger $\beta$.

**PROVED (separate check of strictness at fixed $n$ and $\beta>0$).** There is a direct Wilson comparison for that particular assertion of §5.2. In a homogeneous slab at any height $D\ge2$, delete the $3n^3$ time–space plaquettes between levels 1 and 2. The new integral factors into a lower slab on levels 0 and 1 with free upper slice and a factor independent of the source. Write a tilde for this deleted model. At $g=1$ the pointwise weight comparison gives $F_D(1)\le e^{3\beta n^3}\widetilde F_D(1)$. To compare *individual sector numerators*, return to the $x_1$ transfer from item 2. Deleting the longitudinal plaquettes in this layer replaces each affected one-link convolution by the projection onto constants (kernel $1$). The original convolution dominates this projection in operator order, since $b_0=\int e^{\beta\operatorname{Re}U}dU\ge1$ by Jensen and all its other eigenvalues are positive. Tensor products and compression by the same gauge projection give $C=PK_0P\ge\widetilde C$. In a cross-section there are $2n^2$ other deleted plaquettes, so $W\ge e^{-2\beta n^2}\widetilde W$ pointwise.

All these operators commute with the wall isotypic projections. On each isotype, min–max first bounds the eigenvalues of $W^{1/2}CW^{1/2}$ below by those of $W^{1/2}\widetilde C W^{1/2}$. The latter has the same nonzero eigenvalues as $\widetilde C^{1/2}W\widetilde C^{1/2}$, which dominates $e^{-2\beta n^2}\widetilde C^{1/2}\widetilde W\widetilde C^{1/2}$. Taking $n$th powers of the ordered *eigenvalues* and summing gives
$$
 \operatorname{Tr}(\Pi_1 T^n)\ \ge\
 e^{-2\beta n^3}\operatorname{Tr}(\Pi_1\widetilde T^n).
$$
Here $\Pi_1$ is the spin-one projection. In the deleted model its normalized weight $p_1^{\rm low}$ depends only on the lower slab, by the factorization for every $g$. To see strictness, set $M_y=\tau_y\mu_{yy'}\tau_{y'}^{-1}$ along an open U through level one. The two interior frames cancel, and a source frame $h$ sends $M_y$ to $hM_yh^{-1}$. The components of $\operatorname{Im}M_y$ therefore span a nonzero gauge-invariant spin-one space. On the gauge-invariant spin-one isotype the lower transfer has strictly positive quadratic form. Multiplication by $W^{1/2}$ is invertible and preserves gauge invariance. The finite product of Wilson link convolutions is positive and injective since each link eigenvalue $b_j/(2j+1)$ is positive for $\beta>0$. Consequently the spin-one trace of the lower transfer to the power $n$ is positive. Combining numerator and denominator,
$$
 q_D\ \ge\ \tfrac83 p_1(D)\ \ge\ \tfrac83 e^{-5\beta n^3}p_1^{\rm low}(n,\beta)>0 .
$$
This lower bound is independent of $D$. It verifies $q_\infty(n,\beta)>0$ at each fixed finite $n$ and $\beta>0$ by a different argument from L199–200. It gives no uniform lower bound as $n$ grows. Convergence to a positive limit implies $q_{s'd}/q_d\to1$ and hence eventual failure of the decrement for tall slabs at fixed $n,\beta$. L199's “as soon as” criterion would additionally need a comparison of $q_{s'd}$ to the limiting value. Convergence alone does not make the limit a lower bound at every height. The tall limit also eventually leaves $n\ge As'd$. The order-one and continuum interpretations at L200–203 and L208–209 remain **ARGUED** or **GUESSED**.

## Observable check and optional kernel replay

**CHECKED (observable only, L22–23 and L244–247).** In the source-wall frame a twist gives $-\partial_\theta^2 A=\beta\sum_x\operatorname{Re}P_x$ and $\partial_\theta A=-\beta X\cdot\sum_x\operatorname{Im}P_x$ for the log weight $A$. The conditional mean at zero is zero and colour isotropy averages the squared projection to one third of the squared *sum* of imaginary parts. The implementation fixes the walls, forms each vector sum before squaring, averages the two reflected walls and three directions, and multiplies by $d/n^3$ (`slab.c` L45, L132–145, L148–168). Under the stated Wilson law its expectation is precisely the homogeneous $H$. The Monte Carlo was outside the check. No sample, reported error bar, or floating-point guide is used in any verdict.

**9. NOT CHECKED in the kernel.** Prepared `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmteh-checkwallcharge/LemmaC33.lean`. The statement `WallCharge2255.minimal_sets_at_bottom_edge` lists *all* admissible sets of at most three edges containing the bottom edge numbered 0, for $n=d=3$. It tests all other 62 edges and all distinct pairs of them. Its right-hand side specifies no singleton, no admissible second edge alone, and five admissible pairs of extra edges. Four close a U in the four possible directions and one completes a vertical column. Translation takes any chosen bottom edge to edge 0. This is a finite case of Lemma C. The source uses naturals, ordinary `decide` and `#print axioms`. SSH to the specified Mini was denied by the session before the free-memory query could run. No Lean job started, no theorem was kernel-checked and there is no `#print axioms` output. The proof of item 4 above uses the graph argument for every $n\ge3$ and $d\ge3$ in Lemma C.

**CHECKED (guide to the pending input).** A local enumeration using vertex triples and incidence counts returned `[[], [], [(1, 27), (2, 31), (3, 28), (6, 40), (9, 18)]]` for zero, one, or two extra edges. This checks the proposed right-hand side by a separate enumeration of the graph. The measured peak resident size was 14,860,288 bytes. The kernel verdict remains NOT CHECKED.

## First failure and first unproved step

**CHECKED.** The first failing equality is the cut density at L51 with the kernels defined in L44–46. Restoring the spatial slice weight repairs L51, L137 and the use of $P$ in L195. Both the Wilson charge identity in L75 and the counterexample in L144–148 follow with their stated constants.

**First unproved step.** L213 asks for some integer $s'\ge2$, fixed finite $A\ge1$, $c>0$ and $0<\varepsilon_0<h_1$ such that the sharing estimate holds for every $d\ge1$, $n\ge As'd$ and $\beta$ such that $\varepsilon_0\le H(d,n;\beta)\le h_1$. For a sufficiently small lower cutoff depending on $A,s'$ the estimate fails. For an order-one window the required improvement of the true cut average over $u_d(\mathbf1)/s'$ is open. Strict positivity in the tall fixed-box limit gives no comparison on this domain.

RESULT: 1 HOLDS | 2 HOLDS WITH CORRECTION | 3 HOLDS | 4 HOLDS WITH CORRECTION | 5 HOLDS | 6 HOLDS | 7 HOLDS | 8 HOLDS WITH CORRECTION | 9 NOT CHECKED | first failing step: L51 omits the spatial weight of the cut for the kernels of L44–46 | scope of Corollary 6: at fixed spatial side the height step fails for all sufficiently small lower cutoffs, also for each fixed finite aspect bound A with a threshold depending on A and s'. The first unproved step is (S) on an order-one window.
