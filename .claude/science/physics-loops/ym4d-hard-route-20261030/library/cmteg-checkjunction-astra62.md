# Row 2229 · Independent check of the SU(2) cell-junction obstruction

**CHECKED by OpenAI Codex (GPT-6.2 Astra).** The source revision for this check is `33f1229d73a49567270001d1b00327d4ff3e7639`. Throughout, `L` denotes the repository-relative directory `.claude/science/physics-loops/ym4d-hard-route-20261030`. Repository links resolve from `L/library/`. Source line numbers refer to the pinned revision. The claims under review are in `L/library/cmte-junction-fable.md` and `L/library/cmte-singlet-opus.md`, registered in `L/FINISH.md:2288,2292`. This is the Phase G check requested in `L/FINISH.md:2312`.

**CITED — target.** Jaffe and Witten ask for a nontrivial quantum Yang–Mills theory on four-dimensional Euclidean space for every compact simple gauge group, with the required axiomatic properties and a positive gap above the vacuum. Here the group is SU(2) and the statements concern particular lattice amplitudes and the proposed finite-volume inputs. [Official problem description, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6)

## 1. Positivity and transfer — HOLDS WITH CORRECTION

**PROVED.** Normalize the Wilson plaquette density to Haar mean one. Convolution with it multiplies a spin-$j$ matrix coefficient by $r_j=I_{2j+1}(\beta)/I_1(\beta)$, by Schur orthogonality. For $m=2j$, the unnormalized coefficient is $(2/\pi)\int_0^\pi e^{\beta\cos\theta}\sin\theta\,\sin((m+1)\theta)\,d\theta=2(m+1)I_{m+1}(\beta)/\beta$, by integration by parts. Division by $(m+1)c_0$ gives the multiplier above. The Bessel series is strictly positive at $\beta>0$. At zero coupling the multiplier is one on constants and zero on the other spins. The product convolution over slice links is positive in the Peter–Weyl basis. Vertex gauge averaging is an orthogonal projection commuting with it, so its restriction to physical states is positive. For the positive slice multiplier $M$, the cell form is $\langle M^{1/2}u,K_E M^{1/2}u\rangle\ge0$. [Row 2205, lines 32–43](cmte-junction-fable.md#L32-L43)

**PROVED.** Let $T=T^*\ge0$ be the transfer at the claimed spacing. For the bounded lattice transfer and closed orthogonal channels spanning the boundary vector, self-adjointness turns invariance into reduction ($P_cT=TP_c$). Thus $T^{n/2}P_c u$ still lies in channel $c$, and Pythagoras gives

$$
  \langle u,T^n u\rangle=\sum_c\|T^{n/2}P_c u\|^2
       =\sum_c|\langle P_cu,T^nP_cu\rangle|.
$$

For an unbounded positive transfer the same identity holds for vectors in the form domain of $T^n$ and projections commuting with its spectral resolution. On the lattice it applies to reflected copies of the same boundary state with the compatible action and boundary law, including a centered state or a vacuum-orthogonal projection when it enters in this form. Each summand is a lower bound on the total and can vanish. For an abstract reflection-positive measure the same proof works directly for its positive reflection form if the components are orthogonal *in that form*. To use powers of a single step, the appropriate positive transfer and compatible translations/reflections must exist at that spacing. If only site reflection positivity is given, positivity of a double step does not establish positivity of a single step. Interactions spanning several slices may require an enlarged boundary state. Conditioning on an arbitrary exterior need not preserve the reflection.

**PROVED — correction to the transfer claim.** A commuting symmetry supplies its isotypic projections. It can act trivially on an entire space of singlets with multiplicity greater than one, leaving arbitrary mixing there. Gauge invariance alone then supplies no projection onto an individual coupling, cap spin, or intertwiner. Even in the scalar capped column, multiplication by the cap couples the constant to the fundamental character, since their cap matrix element is $2r>0$. A reflection-positive gauge-invariant blocked action inherits the identity for the positive form and reducing projections actually established for that action. Transferring the isolated column's individual projections, or taking absolute values inside any one of their blocks, requires additional information. [Row 2205, lines 85–87 and 188–198](cmte-junction-fable.md#L188-L198)

**PROVED — boundary split versus a cut at the mirror.** For equality with the sum of boundary block diagonals for *every* state at a fixed $n$, polarization of the identity forces $P_cT^nP_{c'}=0$ for $c\ne c'$. For positive $T$ this also gives reduction of $T=(T^n)^{1/n}$. There is another positive sum at a literal middle cut. Once the reflected amplitude has been written as $\|v\|^2$, any orthogonal resolution of that middle state gives $\sum_c\|P_c v\|^2$. These summands need not equal the amplitudes obtained by projecting the original boundary state. In a full Wilson reflection double with one electric crossing, $v=K_E^{1/2}F$, where $F$ contains the entire half-box and its slice weights. Exact middle electric labels give $\sum_{\mathbf j}(\prod_e r_{j_e})\|\Pi_{\mathbf j}F\|^2$. Forming $F$ can itself require signed sums. [Full Wilson cut, row 2096, lines 16–22](gap-newmech-astra62.md#L16-L22)

## 2. The three junctions and the tree test — HOLDS WITH CORRECTION

**PROVED — shared edge.** Write $\chi=\chi_{1/2}$, $d=2$, $r=r_{1/2}$, and set $A=\alpha e,\ B=e^{-1}\eta,\ F=\chi(A)\chi(B)$. Conditional Haar integration over the common edge gives $P_0F=\chi(\alpha\eta)/2$, by matrix-element orthogonality. Both loop holonomies are independent Haar before the step (each has a private link), so $\|F\|^2=1$. The rim character also has unit norm. The remaining squared norm is $3/4$ in shared-edge spin 1, since $1/2\otimes1/2=0\oplus1$. The six unshared links each contribute $r$. The two shared-edge multipliers are 1 and $r_1$. Consequently

$$
 B_e=\tfrac14 r^6+\tfrac34 r^6 r_1 .
$$

This is the electric, uncapped, diagonal edge amplitude. For comparison, the corresponding off-diagonal element with $\chi(AB^{-1})=F-\chi(AB)$ at the other end has the same two contributions with the first sign reversed. This is a concrete cancellation even though the electric transfer is positive. [Row 2205, lines 67–79](cmte-junction-fable.md#L67-L79)

**PROVED — branch through a side face.** Insert the three boundary characters as cap faces. On a disk with fixed rim $V$, the two-face identity $\int\chi_i(Au)\chi_j(u^{-1}B)\,du=\delta_{ij}\chi_i(AB)/d_i$ sews face weights $d_j b_j\chi_j$ to the rim density $\sum_j d_j(\prod b_j)\chi_j(V)$. One can first gauge-fix a vertex tree and successively convolve the remaining plaquette variables on a dual tree of the disk. A fundamental character insertion has $b_{1/2}=1/2$ and all other $b_j=0$. With the side face removed, the main disk has seven ordinary faces and two inserted caps. It supplies $r^7\chi(V)/2$. The branch disk has four faces and one inserted cap, giving $r^4\chi(V)$. Restore the wall $f(V)$ and use $\chi^2=1+\chi_1$ and $\int f\chi_1=3r_1$. Hence

$$
 B_Y=\tfrac12 r^{11}(1+3r_1).
$$

This derivation integrates the boundary insertions and does not require independently assigned holonomies on intersecting lattice edges. The two fusion terms on this seam are nonnegative. [Row 2205, lines 110–117](cmte-junction-fable.md#L110-L117)

**PROVED — vertex and choice of observable.** Gauge-fix the two loops to holonomies based at their only common vertex. The eight electric links are disjoint. A matrix coefficient of each loop of spin $j$ acquires $r_j^4$. The gauge transformation at the shared base point conjugates both holonomies together. With separate Wilson caps the operator is therefore the restriction of $D\otimes D$ to simultaneous invariants, where $C$ is one-link convolution by $f$ and $D=M_f^{1/2}C^4M_f^{1/2}$. Write the single-loop representation of conjugation as $\bigoplus_L H_L\otimes V_L$. Only equal $L$'s couple to a singlet, once in $V_L\otimes V_L$. The resulting block is $D_L\otimes D_L$, acting on $H_L\otimes H_L$. Let $\lambda_0,\lambda_1$ be the largest and second largest scalar eigenvalues, and $\mu_0$ the largest vector eigenvalue on its multiplicity space. The compact single-loop kernel is strictly positive pointwise. Taking absolute values in a maximal Rayleigh quotient shows its top eigenfunction can be chosen positive, and equality forces constant phase for every maximizer. The top is simple, and conjugation preserves its positive normalized eigenfunction. Thus the two-loop vacuum has eigenvalue $\lambda_0^2$. The particular extra-singlet price is $B_x=(\mu_0/\lambda_0)^2$. The product of two connected scalar path rates is $A_{\rm cap}^2=(\lambda_1/\lambda_0)^2$. These are spectral prices on the isolated capped column. A chosen boundary vector measures its overlaps and can have zero overlap with the leading vector mode. [Row 2205, lines 59 and 81–106](cmte-junction-fable.md#L81-L106)

**PROVED — correction to the sign attribution.** Set $y=\chi=2\operatorname{Re}U$. Haar moments obey $E[y^2]=1,\ E[y^4]=2$. The spin-1 character is $y^2-1$. Its diagonal entry in the first scalar mode $y$ is $1$. In one first vector mode the radial weight is proportional to $4-y^2$, so its entry is $E[(4-y^2)(y^2-1)]/E[4-y^2]=-1/3$. Orthogonality excludes higher cap spins from these entries. The Wilson cap entries are $1+3r_1$ and $1-r_1$. In particular $\mu_0\ge r^4(1-r_1)$ by the Rayleigh principle on $C^2M_fC^2$. Line 87 incorrectly identifies the sign of the vector entry with that of the *bare* standard Wigner symbol $\{\tfrac12\,\tfrac12\,1;\tfrac12\,\tfrac12\,1\}$. Its four triangle factors multiply to $1/36$ and its only Racah summand is $+6$, giving $+1/6$. A recoupling coefficient includes phases and dimension factors. The cap integral gives the reported negative sign. [Row 2205, line 87](cmte-junction-fable.md#L87) · [Racah formula](https://dlmf.nist.gov/34.4.E2)

**PROVED — the product bound fails at $\beta=2$.** The spectral enclosure in the appendix gives

$$
  \frac{18543}{10000}<\frac{B_x}{A_{\rm cap}^2}
       =\left(\frac{\mu_0}{\lambda_1}\right)^2<\frac{18545}{10000}.
$$

This proves the counterexample and the factor 1.85 rounded to two decimal places. Row 2205's two numerical implementations evaluate these sectors by a Gegenbauer-basis truncation and by angular quadrature of the convolution kernel. Their agreement did not bound the infinite spin tail or the error in the second scalar eigenvalue. The enclosure here includes both. [Character implementation, lines 27–42](../ym4d-cmte-junction/numerics.py#L27-L42) · [Angular implementation, lines 12–24](../ym4d-cmte-junction/direct_column.py#L12-L24) · [Recorded comparison](../ym4d-cmte-junction/direct_column.log)

**PROVED — what the 21 Lean theorems establish.** The original file has no column matrix or eigenvalue. With $H=10!13!$, its `div1`, `div2`, `div3` certify that the first eleven terms of $H I_\nu(2)$ are integers, $\nu=1,2,3$. After $k=10$ the ratio of successive Bessel terms is $1/[(k+1)(k+\nu+1)]<1/2$. Thus the tail is at most twice the first omitted term. The three `tail` decisions bound that quantity, multiplied by $H$, by 3. The four ratio decisions then put $10^6r$ in $(433127,433128)$ and $10^6 r_1$ in $(133745,133746)$. The conclusions use the series and its positive denominator. [Original Lean, lines 5–55](../ym4d-cmte-junction/Junction2205.lean#L5-L55)

**PROVED — interpretation of the tree test.** Set $A=r^4,\ \kappa=1+3r_1$. A plaquette has two transverse axes with two signs each. Removing the reverse move leaves three continuations. There are four side plaquettes for a branch, each with three allowed outward moves in the model, giving twelve choices. The rooted enumeration treats the continuation and the branch as independently optional. With a size marker $z$, its generating function solves $T=zA(1+3T)(1+12\kappa T)$. Equivalently $1/(zA)=1/T+3+12\kappa+36\kappa T$. On $T>0$ the minimum is $3+12\kappa+12\sqrt{\kappa}$. The branch from $T=0$ has its first square-root singularity there. The reciprocal radius is $\Theta=A(\sqrt3+\sqrt{12\kappa})^2$. The original `sigma_sq` bounds $\sqrt{\kappa}$ below by $11837/10^4$. Substitution of the lower bounds in the preceding expression is exactly `theta_exceeds_one`. With the triplet omitted, `count27` and `theta_single_channel_below_one` give $27r^4<1$. Thus $\Theta(2)>1$ and exponential decrease by size fails in this enumeration. It overcounts embedded self-avoiding trees and does not account for intersections or the exterior. Failure of this majorant gives no lower bound on the embedded sum or on a Wilson correlation. [Row 2205, lines 129–131 and 144–162](cmte-junction-fable.md#L144-L162) · [Original Lean, lines 58–69](../ym4d-cmte-junction/Junction2205.lean#L58-L69)

**CHECKED by Codex.** Of the seven remaining decisions, `turan` proves $r_1<r^2$ at this coupling, `joined_connected_pos` proves $1+3r_1>4r^2$, and `extra_ratio` bounds the *leading* cap ratio. The four pairing decisions check a two-dimensional Gram inverse, two specified contractions, and two roots of a characteristic polynomial. None compares $\mu_0$ with $\lambda_1$, derives a Haar gluing, counts embedded trees, or locates a threshold at other couplings. The new certificate discharges the eigenvalue comparison at the stated coupling. [Original Lean, lines 71–98](../ym4d-cmte-junction/Junction2205.lean#L71-L98)

## 3. What the two twins test — HOLDS WITH CORRECTION

**CITED inputs.** For each fixed $b>0$ and finite degree $d$, row 1948 chooses one transition weight $w_p$ for each sufficiently large $p$. It gives coexistence and failure of the cubic seed on every $N\ge3,\ q\ge256$ at this same weight. It gives $w_p\to e^{bx}$ in Haar $L^s$ for $1\le s<2$ and total variation convergence on each fixed finite set of unpinned free faces. Exact matching through degree $d$ is for the **log weight**. The neutral-purity conclusion has an additional sector-lemma dependency recorded by row 1952. The cubic counterexample suffices here. [Row 1948, lines 233–251](gap-select-astra62.md#L233-L251) · [Cubic failure, lines 430–444](gap-select-astra62.md#L430-L444) · [Limits and their proof, lines 850–924](gap-select-astra62.md#L850-L924) · [Row 1952, lines 163–171 and 338–355](gap-select-astra62-check-opus.md#L338-L355)

**PROVED from those inputs — fixed collars.** The point of a *free* collar in the cited proof is that in a product of $s\ge1$ perturbing face factors, the free-face integration lemma supplies at least $(s+1)/2$ successive Haar integrations. With $v_1,v_\infty$ the one-face bounds of row 1948, the integral is at most $(v_1/v_\infty)^{1/2}(v_1v_\infty)^{s/2}$, which tends to zero for each fixed $s$. There are finitely many subsets of the fixed collar, and its limiting normalizer is positive. For a bounded insertion $H$ on that collar,

$$
 |\mathbb E_pH-\mathbb E_WH|\le2\|H\|_\infty\,d_{\rm TV}(\mathbb P_p,\mathbb P_W).
$$

The estimate is uniform over the unit ball of bounded insertions on each fixed collar. It covers each fixed-length unpinned column correlator, its finite connected subtractions and normalized ratios with nonzero limiting denominator. It also covers unnormalized finite products via the pre-normalization $L^1$ estimate at lines 917–923. Separately, normalized one-face weights $f_p=w_p/\int w_p$ converge to $f$ in $L^1$, and $|\chi_j|/d_j\le1$ gives $|r_j(p)-r_j|\le\|f_p-f\|_1$. Thus $A,B_e,B_Y,\kappa,\Theta$ converge directly. For any fixed **finite list** of these tests and positive tolerances, take the largest of their finitely many cutoffs in $p$. This is simultaneous approximation to the prescribed tolerances. For example at $b=3/2$, termwise comparison of the Bessel series gives $I_{\nu+1}/I_\nu\le b/[2(\nu+1)]$. Hence $r\le3/8,\ r_1\le3/32,\ \sqrt\kappa<5/4$, and $\Theta\le(3/8)^4(147/4)<1$. The same strict test passes on the transition weights for sufficiently large $p$. [Row 2205, lines 180–184](cmte-junction-fable.md#L180-L184) · [Scope in row 1948, lines 927–942](gap-select-astra62.md#L927-L942)

**PROVED — spectral prices need a separate argument.** $A_{\rm cap}$ and $B_x$ involve an infinite-length limit. Fixed-length total variation alone does not justify exchanging limits. Here row 1948 also supplies $f_p\to f$ in $L^{4/3}$. Put $h_p=f_p*f_p$. Then $h_p\to f*f=h$ in $L^2$, by $\|a*b\|_2\le\|a\|_{4/3}\|b\|_{4/3}$. For this inequality, apply Hölder with exponents $2,4,4$ to $|ab|^{2/3}|a|^{1/3}|b|^{1/3}$ in the convolution, square and integrate over the output. Also $\|\sqrt{f_p}-\sqrt f\|_2^2\le\|f_p-f\|_1$. The kernel of $X_p=M_{f_p}^{1/2}C_{f_p}^2$ is $\sqrt{f_p(u)}h_p(uv^{-1})$. Haar translation gives

$$
 \|X_p-X\|_{\rm HS}\le\|\sqrt{f_p}-\sqrt f\|_2\|h_p\|_2+\|\sqrt f\|_2\|h_p-h\|_2\longrightarrow0 .
$$

Thus $D_p=X_pX_p^*$ and $X_p^*X_p$ converge in operator norm on this **one-plaquette cross-section**. The same holds on each conjugation sector. Min–max gives convergence of the ordered eigenvalues, hence of the stated signed spectral ratios at $b>0$, where the Wilson multipliers on all degrees are strictly positive and the cap is bounded below. In particular the scalar block has more than one positive eigenvalue. This is stronger than fixed-length convergence on this particular column.

**PROVED — the cap-spin absolute comparison in row 2205's table also has a limit.** Write $m=2j,\ X_m(y)=\chi_{m/2},\ c_m=m(m+2)$. In the first vector angular sector the matrix element of $X_k$ between radial modes $m,n\ge1$ is

$$
 \frac{c_m+c_n-c_k}{2\sqrt{c_mc_n}}\int X_m X_n X_k\,dU .
$$

Indeed the character differential operator $\mathcal L=-(4-y^2)\partial_y^2+3y\partial_y$ has eigenvalue $c_m$ on $X_m$. Integrating its product rule against $X_k$ gives the formula for the normalized derivative basis of the appendix. The triple integral is the fusion multiplicity. To bound the absolute prefactor for admissible $k$, observe that $c_k$ increases from $c_{|m-n|}$ to $c_{m+n}$. For $m\ge n$ the two extreme numerators divided by 2 are $n(m+2)$ and $-mn$, both bounded in magnitude by $\sqrt{c_mc_n}$. Thus the absolute prefactor is at most one. All the twin's character coefficients are nonnegative. Consequently its vector matrix with each cap-spin term taken absolutely, including the electric multipliers on both sides, is entrywise dominated by its scalar matrix $X_p^*X_p$ in the character basis (indices restricted to $m,n\ge1$). Each finite entry converges by $L^1$ because the fusion sum for fixed $m,n$ is finite. The scalar matrices converge in norm to a compact operator, so their tails outside a fixed square of indices tend uniformly to zero as that square grows and $p$ is large. Entrywise domination by the nonnegative scalar tail bounds the vector tail in operator norm, by applying the scalar matrix to the coordinatewise absolute value of a vector. This proves convergence of the cap-spin absolute spectral price and its positive-denominator ratio as well. [Definition of the absolute cap matrix, lines 26–42](../ym4d-cmte-junction/direct_column.py#L26-L42)

**PROVED from row 1953(b) — a coexisting weight passes the truncated test.** Take $y=R\ge2^{512}$. Write $\alpha=e^{t_*}$ at coexistence, $z_s=\int e^{-s(1-x)}dU$, $x=\operatorname{Re}U$. Put $t_0=\tfrac34\log R$. Since 3 is a subgradient at $t_*$, the shifted pressure $P_b(t)+\tfrac92\log b-3(t-t_0)$ attains its minimum there. Row 1953's two pressure bounds put this minimum above $3|t_*-t_0|-38\log2$ and below the upper bound $6\log2$ at $t_0$. Hence $|t_*-t_0|\le(44/3)\log2<15\log2$. In particular $2^{-15}R^{3/4}\le\alpha\le2^{15}R^{3/4}$. The broad stiffness is

$$
 b=\frac{R(1+\alpha)}{1+R\alpha}=1+\frac{R-1}{1+R\alpha}
      \le1+2^{15}R^{-3/4}<5/4 .
$$

The stiff-to-broad odds **after Haar normalization** are $\rho=\alpha z_{Rb}/z_b$. The Haar density of $u=1-x$ is $2\sqrt{2u-u^2}/\pi$. Bounding it by $(2\sqrt2/\pi)\sqrt u$ and integrating against $e^{-Rb u}$ gives $z_{Rb}\le2(Rb)^{-3/2}$. Jensen gives $z_b\ge e^{-b}>1/9$ since $b<2,\ e<3$. Hence $\rho<18\cdot2^{15}R^{-3/4}<1/64$. Every normalized character moment is a convex mixture of the two Wilson moments, with coefficients $1/(1+\rho),\rho/(1+\rho)$. In particular

$$
 0\le r_{\rm mix}\le b/4+\rho<5/16+1/64<1/3,\qquad
 0\le (r_1)_{\rm mix}\le1,\qquad
 \Theta_{\rm mix}<75/3^4<1 .
$$

Here $b/4$ follows from the same termwise Bessel bound, and 75 is $(\sqrt3+\sqrt{48})^2$. This proves the claimed example without a decimal estimate at $\beta\simeq1$. It uses the normalized Haar odds even though the stiff summand dominates the value at the identity. Row 1953 gives two Gibbs states and failure of its full strict thermal seed at every side $a\ge3$ for this same weight. Passage of the truncated test was shown here at $y=R$. [Row 1953, lines 25–43, 123–130, 144–161 and 173–186](gap-wpar-astra62.md#L173-L186) · [Independent check of its coexistence and transition window, row 1958, lines 12–18](gap-wpar-astra62-check-opus.md#L12-L18)

**PROVED — logical scope.** On a class containing these twins, a Wilson-accepting open test of the specified data also accepts a weight that fails the named seed. The quantifiers fix the observations, margins and free geometries before choosing the transition weight. The argument cannot decide every statement involving a finite collar. An exact Wilson identity, a test at a boundary point of its acceptance set, an additional premise restricting the actions to Wilson, an exterior-conditioned estimate, or a bound simultaneous in growing widths has different hypotheses. The twin proof gives no necessity theorem that every successful proof must use both a prescribed spin-tail test and an exterior test. The independent spectator product preserves normalized observables on the SU(2) factor exactly by factorization, but enlarges the group. The recorded seed failure supplies the obstruction. The mass spectrum of each pure phase is a separate question.

## 4. G1, G2 and G4 on a circle — HOLDS WITH CORRECTION

**PROVED — the circle integral.** In geometry G all plaquettes outside the isolated chain have coupling zero. Integrate three of the four longitudinal links of one tube. The two-face identity in item 2 identifies the four face spins and supplies three factors $1/d_j$. On the last link the conjugacy average of $D^j(l)D^j(V)D^j(l)^{-1}$ is the scalar $\chi_j(V)/d_j$. Thus a tube with end holonomies $U,V$ has normalized kernel $\sum_j a_j^4\chi_j(U)\chi_j(V)$. Each shared circle now has only one Haar holonomy. Integrating its two tube characters with its wall $f_s/c_0$ gives

$$
 K(j,j')=\sum_w d_w a_w \int\chi_j\chi_{j'}\chi_w
       =\sum_{w=|j-j'|}^{j+j'}(2w+1)a_w ,
$$

in unit steps with the indicated parity. The second equality follows by multiplying SU(2) characters (the tensor-product rule is multiplicity one) and integrating against $\chi_w$. For $s>0$ all $a_w>0$ by their series, and at $s=0$ only $a_0=1$ survives. This **entrywise, term-by-term** conclusion uses the character expansion and fusion rule. Positive definiteness of the total Gram matrix would give a quadratic-form inequality only. [Row 2209, geometry and hypotheses, lines 10–30](cmte-singlet-opus.md#L10-L30) · [Sewing and local claims, lines 36–58](cmte-singlet-opus.md#L36-L58)

- **PROVED, G1.** The signed sum equals the sum of moduli. Every nonzero entry has ratio one, so it violates the proposed factor $1/2$. A zero entry gives $0=0$ and has no ratio. All uninserted spin configurations of the isolated chain have nonnegative product weights. A connected subtraction or signed boundary insertion is a further operation.
- **PROVED, G2.** The tube-only value is $N(j,0,j')=\delta_{jj'}$. On the diagonal $j\ge1/2$ the terms $w=0,1$ already give $1+3a_1$, with equality for $j=1/2$. For $s>0$ there is strict amplification, and $K(j,j')>0$ even off the diagonal. For $j=0$, $K(0,0)=1$. At $s=0$, $K$ is the identity. G2 is refuted on the positive-coupling interval and holds as an equality at its zero endpoint.
- **PROVED, G4 in G.** In the positive chain law the other factors cancel from the conditional wall weights given its two tube spins. For a fundamental pair the allowed wall spins are just 0 and 1, with weights $1,3a_1$. Since $a_1=\mathbb E_{f_s/c_0}[(4x^2-1)/3]<1$ (the density is positive and $|x|<1$ almost everywhere), their pass-through fraction is $1/(1+3a_1)>1/4$ at every finite $s>0$. This conditioning event then has positive probability. At $s=0$ the entire unforced chain is at spin zero, so the prescribed fundamental pair is a null event. The local normalized kernel with those labels *imposed*, or its continuous limit as $s\downarrow0$, gives 1. A conditional probability under the unforced chain at $s=0$ has no uniquely determined value there. Row 2096 conditions different electric labels on a different complex. This all-coupling formula belongs to G. [Row 2096, lines 18–24](gap-newmech-astra62.md#L18-L24) · [Row 2099's check, lines 55–59](gap-newmech-check-opus.md#L55-L59)

**PROVED — geometric extension.** The same termwise positivity holds for orientable plaquette sheets sewn along disjoint circles when the regular links can first be integrated to separate boundary characters and the face coefficients are nonnegative. Merging regular edges gives positive dimension factors by Schur orthogonality. At each independent circle, Haar integration of the product of characters is the trace of the orthogonal projector onto the invariant tensor space, hence its nonnegative multiplicity. This proves absence of a sign gain in that seam resolution. Merely finding three incident faces somewhere does not establish the required factorization. The specific amplification and conditional fraction above use the Wilson wall and tube labels stated in G. [Row 2205, lines 114–117](cmte-junction-fable.md#L114-L117)

## 5. Compatibility in the Wilson exterior — HOLDS

**PROVED — the exterior exception is compatible with Lemma 2.** In the bulk of the four-dimensional hypercubic Wilson lattice a link has three transverse axes and a plaquette on each side in each of those directions. The Haar integral on the link is a projector onto the invariant space of the incident representations, with duals for reversed orientations. When several sites wire the invariant indices in different orders, contractions involve overlaps between intertwiner bases. Positive semidefiniteness of a projector places no sign restriction on those overlaps. For example, for integer $0\le k\le2j$, the Racah sum for $\{j\,j\,0;j\,j\,k\}$ has just $z=2j+k$. The two pairs of triangle factors give $(2j-k)!(k!)^2/[(2j+1)(2j+k+1)!]$. Multiplying by the unique signed factorial term gives $(-1)^{2j+k}/(2j+1)$. This gives $-1/2$ for $j=1/2,k=0$ and $-1/3$ for $j=1,k=1$ in the stated convention. A phase choice can move signs between tensors. The sign of a single symbol neither evaluates a closed amplitude nor gives a quantitative saving. The word “only” at the end of row 2209 concerns its isolated character sum. Other resolutions already show interference in row 2205. [Row 2209, lines 123–131](cmte-singlet-opus.md#L123-L131) · [Racah formula](https://dlmf.nist.gov/34.4.E2)

**PROVED — direction of Cauchy–Schwarz.** For a genuine positive double,

$$
 |\langle v,T^n u\rangle|
 \le \|T^{n/2}v\|\,\|T^{n/2}u\|.
$$

There is no positive lower bound on the left from the right. Take $T=I,\ u=e_1+e_2,\ v=e_1-e_2$. The reducing coordinate channels contribute $+1,-1$. Both diagonal forms are 2 and the mixed amplitude vanishes. There can even be interference *inside a diagonal* if its internal labels are mixed. On two copies of the trivial representation let $T=\left(\begin{smallmatrix}3&-2\\-2&3\end{smallmatrix}\right)$. Its form is $|x_1|^2+|x_2|^2+2|x_1-x_2|^2$. For $u=(1,1)$ the total is 2, below either single coordinate diagonal 3. The coordinate projections do not reduce this positive, gauge-equivariant example. Both examples test the logical consequences of positivity.

**PROVED — a signed pair in an actual full Wilson trace.** On a finite periodic box large enough for the two spatial squares of item 2, use the time transfer and cyclically write the normalized partition function as $\operatorname{Tr}[(K_E M)^N]$ on gauge-invariant states, with $N$ time slices and a common positive plaquette normalization removed. At finite volume $K_E$ has finite trace, bounded by $\prod_e\sum_jd_j^2r_j$, and $\sum_jd_j^2r_j=f(1)<\infty$ majorizes each expanded spatial factor. Consequently the trace expansion in an orthonormal electric basis is absolutely summable on this fixed lattice. Such a basis may include the normalized vector singlet $u\propto\vec p\cdot\vec q$ on those squares. This state is linear in each of the eight distinct spatial link matrices, so $K_Eu=r^8u$. Choose $u$ on every slice and expand every spatial plaquette factor of $M$ in characters. Select spin zero on all these plaquettes except for one cap $P$ at one time. Spin zero at $P$ contributes $r^{8N}$. Spin one at $P$ contributes $r^{8N}\,3r_1\langle u,\chi_1(P)u\rangle=-r_1 r^{8N}$. Haar averaging the other loop in $|\vec p\cdot\vec q|^2$ leaves a constant times $|\vec p|^2$, precisely the vector cap integral in item 2. Higher cap spins have zero matrix element. For finite positive coupling $0<r_1<1$, so summing this pair gives a factor $1-r_1$ against $1+r_1$ with termwise moduli. The other spatial faces were set to their spin-zero **terms** in the full Wilson expansion. Every Wilson factor is present in the partition function. If $Z_{\rm norm}=\sum_\gamma z_\gamma$ denotes this trace expansion, the triangle inequality on the remaining histories gives $\sum_\gamma|z_\gamma|-|Z_{\rm norm}|\ge2r_1r^{8N}>0$. This is an absolute difference in one resolution at fixed volume. Its size relative to the full sum, and its effect on the subsequent difference of logs, remain undetermined. [Row 2205's local vector channel, lines 81–87](cmte-junction-fable.md#L81-L87) · [Full periodic trace, row 2206, lines 64–75](cmte-contraction-opus.md#L64-L75)

**PROVED — consequence for the requested expansion.** The target full-torus defect $\Phi_q=q^4\log Z_N-\log Z_{qN}$ involves a subtraction. Differentiating the Wilson integrals produces $6(qN)^4(\langle P\rangle_N-\langle P\rangle_{qN})$. Boundary contractions with unequal end states, connected cluster weights, or intermediate recouplings inside either term need not be positive reflection diagonals. Even if a proof only needs an operator norm, a diagonal lower bound must come from a channel of the *actual* transfer with a sufficiently large Rayleigh quotient. No free-collar quotient in item 2 supplies that lower bound for the full Wilson law. Applying Schwarz first supplies an upper bound that can be loose even for a vanishing mixed amplitude. Signed recoupling **can** reduce terms relative to their termwise moduli in the class of contractions the expansion uses. A saving of sufficient size for a specified full-exterior family, including its transverse count, remains unproved. [Row 2205, lines 193–199](cmte-junction-fable.md#L193-L199) · [Row 2209, lines 113–127](cmte-singlet-opus.md#L113-L127) · [Full-torus consumer, row 2206, lines 54–66 and 87–92](cmte-contraction-opus.md#L54-L66)

## Combined scope (PROVED under the stated hypotheses)

The obstruction excludes exactly: a strict saving from summing the nonnegative fusion channels of an isolated Wilson circle junction or a factorized disjoint seam before taking moduli, the three frozen local gains G1, G2 and G4 on the nondegenerate domains in item 4, and destructive interference between reducing orthogonal channel contributions to a genuine positive reflection diagonal. In the stated free geometries it also excludes the unit-constant product bound for the capped vertex price at $\beta=2$ and exponential decrease at that coupling for row 2205's abstract tree enumeration with its specified local weights and counts. On action classes containing the twins it excludes deducing the specified seed from Wilson-accepting open tests of finitely many of the matched free-collar data alone. The fixed-cross-section spectral prices are matched by the separate norm argument in item 3.

It does not exclude: cancellation within a reducing sector, among internal recouplings, between unequal boundary states, or in connected or subtracted exterior amplitudes. A smaller embedded-tree or reorganized expansion, a Wilson-specific identity, a test outside the twin comparison, and an estimate uniform in exterior law, spin tail and growing transverse geometry all remain possible. Whether such a saving beats the required path and junction count in the full 4D Wilson theory is open. These results decide neither existence nor a mass gap for continuum SU(2).

## Appendix. Enclosure of the two eigenvalues at $\beta=2$

**PROVED — truncation with a bound on every omitted spin.** Use $m=2j$, $a_m=I_{m+1}(2)/I_1(2)$ in this appendix. Write $P$ for the Peter–Weyl projection onto $0\le m\le3$. Termwise comparison in the Bessel series gives $I_{\nu+1}(2)\le I_\nu(2)/(\nu+1)$. Thus $a_m\le1/(m+1)!$. The Wilson cap $f=e^y/Z$ has $Z\ge1$ by Jensen, so $\|f\|_\infty<9$, using $e<3$ from its series. In $D=M_f^{1/2}C^4M_f^{1/2}$, replacing $C^4$ by $PC^4P$ has operator error at most $9/(5!)^4$. The finite-rank result and $P C^2 M_f C^2 P$ have the same nonzero spectrum, since they are $YY^*$ and $Y^*Y$ for $Y=M_f^{1/2}C^2P$. This ordering avoids estimating the off-diagonal truncation error of $C^2M_fC^2$ by the much smaller tail of $C^4$.

**PROVED — a rational replacement of the cap.** Put $p(y)=\sum_{k=0}^{20}y^k/k!$ and $\hat f=p/\int p$. On $[-2,2]$, $|e^y-p(y)|\le 2\cdot2^{21}/21!<10^{-13}$ by a geometric tail. At negative $y$ the Taylor remainder has negative sign, so the even Taylor polynomial exceeds $e^y$. At $y\ge0$ its constant term alone gives positivity. Both normalizers are at least one by symmetry of Haar and the even terms. Thus $\delta=\|f-\hat f\|_\infty<10^{-12}$ and $\|\hat f\|_\infty<10$. Both convolution operators are contractions by Haar averaging, with $\|C-\hat C\|\le\delta$. Telescoping $C^2M_fC^2-\hat C^2M_{\hat f}\hat C^2$ costs at most $(2\cdot9+1+2\cdot10)\delta$. Compression cannot increase this error. By min–max, the ordered eigenvalues in either sector of $D$ differ from those of the finite $P\hat C^2M_{\hat f}\hat C^2P$, at the indices tested, by less than

$$
 \frac9{(5!)^4}+\frac{39}{10^{12}}<10^{-7}.
$$

**PROVED — finite matrices used by the kernel.** For $y=2\operatorname{Re}U$, the Haar density is $\sqrt{4-y^2}/(2\pi)$. Its odd moments vanish. Integration by parts gives $\mathbb E y^{2k}/\mathbb E y^{2k-2}=2(2k-1)/(k+1)$, hence $\mathbb E y^{2k}=(2k)!/[k!(k+1)!]$. The scalar characters of degrees 0 through 3 are $X_m=1,y,y^2-1,y^3-2y$. They are Haar-orthonormal. For one vector component take $2\sqrt3\,v_iX'_m(y)$, $m=1,2,3$, where $v_i$ is an imaginary quaternion coordinate. A left infinitesimal rotation differentiates $X_m$ into a constant times $v_iX'_m$ and keeps it in Peter–Weyl degree $m$. Conjugation rotates these three coordinates as a vector. Each degree $m\ge1$ contains precisely one vector copy, by $V_{m/2}\otimes V_{m/2}^*=\bigoplus_{L=0}^m V_L$. At fixed $y$, the angular mean of $12v_i^2$ is $4-y^2$. The radial Gram product is thus $(4-y^2)X'_m X'_n$. Integration by parts for the operator $\mathcal L$ in item 3 gives the Haar squared norms $\gamma_m=m(m+2)$ with zero cross terms. Its character eigenvalue follows by differentiating $X_m(2\cos\theta)=\sin((m+1)\theta)/\sin\theta$. In the scalar basis $\gamma_m=1$.

With $S=20!\int p,\ u_m=20!\int pX_m,\ v_m=(m+1)S$, the normalized electric multiplier is $u_m/v_m$. Let $G_{mn}$ be $20!$ times the Haar integral of $p$ against the corresponding radial Gram product (scalar $X_m X_n$). All these entries are integers computed from those Haar moments. At test value $t/10^7$, positive scaling by $10^7 S$ and diagonal congruence by $\operatorname{diag}(v_m^2)$ turn the quadratic form minus the test value times the norm into the integer pencil

$$
   10^7 u_m^2 u_n^2\,G_{mn}-\delta_{mn}t S\gamma_m v_m^4 .
$$

If its leading minors $d_0=1,d_1,\ldots,d_h$ are nonzero, symmetric elimination gives successive pivots $d_i/d_{i-1}$. Each positive pivot counts one eigenvalue above the test value, by congruence. The kernel evaluates the determinants by Laplace expansion and checks the count, including the absence of zero pivots. The input is the Taylor cap and Haar moments, independent of both floating-point eigensolvers. [Certificate source](../ym4d-cmteg-checkjunction/CheckJunction2229.lean)

| Sector | Lower $t$ | Number above $t/10^7$ | Upper $t$ | Number above $t/10^7$ |
|---|---:|---:|---:|---:|
| Scalar, degrees 0–3 | 225049 | 2 | 225051 | 1 |
| Vector, degrees 1–3 | 306463 | 1 | 306465 | 0 |

**CHECKED by Codex in Lean 4.36.0.** Widening the finite enclosure by $10^{-7}$ gives $225048<10^7\lambda_1<225052$ and $306462<10^7\mu_0<306466$. The two integer cross-products in `junctionRatio` yield item 2. The min–max, truncation, integration, and identification of the pencil with the column are the written proof above. The kernel checks the finite arithmetic.

## Replay and remaining obligations

**CHECKED by Codex.** Both sources ran sequentially with `lean -j1 -M 4000` under Lean 4.36.0, release commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. The SSH alias did not resolve from the assigned Mac mini. I verified its local hardware was a Mac mini and ran the kernel there directly, in the row-specific SSD scratch directory. The original replay started at 64% free memory and the final new certificate at 65%, measured by `memory_pressure`. The general model-floor preflight listed an older checker roster. The machine preflight passed, and I used the model explicitly assigned in row 2229. Each theorem uses plain `decide` followed by `#print axioms`. [Assigned row](../FINISH.md#L2312) · [Lane roster, lines 87–88](../GOAL.md#L87-L88)

**CHECKED — original source SHA-256** `eed0ff92a9f25e457efaaf3ddd64bc604adc9ccc64ce4e1585f5d4eac841f5dc`. Verbatim kernel output follows. [Replay output](../ym4d-cmteg-checkjunction/Junction2205.replay.out)

```text
'R2205.div1' does not depend on any axioms
'R2205.div2' does not depend on any axioms
'R2205.div3' does not depend on any axioms
'R2205.tail1' does not depend on any axioms
'R2205.tail2' does not depend on any axioms
'R2205.tail3' does not depend on any axioms
'R2205.r_lo' does not depend on any axioms
'R2205.r_hi' does not depend on any axioms
'R2205.r1_lo' does not depend on any axioms
'R2205.r1_hi' does not depend on any axioms
'R2205.sigma_sq' does not depend on any axioms
'R2205.theta_exceeds_one' does not depend on any axioms
'R2205.theta_single_channel_below_one' does not depend on any axioms
'R2205.count27' does not depend on any axioms
'R2205.turan' does not depend on any axioms
'R2205.joined_connected_pos' does not depend on any axioms
'R2205.extra_ratio' does not depend on any axioms
'R2205.gram_weingarten' does not depend on any axioms
'R2205.strand_aa' does not depend on any axioms
'R2205.strand_ab' does not depend on any axioms
'R2205.abs_operator' does not depend on any axioms
```

**CHECKED — new certificate SHA-256** `220b24c4418f2b11a26f473b6c71b9a42425ac91270d7eea3774f7c5364aebd4`. Verbatim kernel output follows. [Certificate output](../ym4d-cmteg-checkjunction/CheckJunction2229.out)

```text
'R2229.scalarBelow' does not depend on any axioms
'R2229.scalarAbove' does not depend on any axioms
'R2229.vectorBelow' does not depend on any axioms
'R2229.vectorAbove' does not depend on any axioms
'R2229.taylorRemainder' does not depend on any axioms
'R2229.columnError' does not depend on any axioms
'R2229.junctionRatio' does not depend on any axioms
'R2229.twinBounds' does not depend on any axioms
'R2229.fourthTwinTest' does not depend on any axioms
'R2229.wignerPhases' does not depend on any axioms
'R2229.firstCapEntries' does not depend on any axioms
'R2229.interference' does not depend on any axioms
```

**CITED dependencies and unchecked steps.** This check uses the transition and seed-failure results of rows 1948 and 1953(b). I followed their free-law and pressure estimates to the two tests here. I did not replay their contour theorems or the separate neutral-purity sector extension. The extra column norm estimate proves the specific fixed-cross-section limit. No bound in these notes compares the free collar to all Wilson exteriors, sums the remaining signed histories with their entropy, or controls the full periodic-cylinder rate uniformly in its transverse size. The floating-point threshold scans at other couplings and the U(1) phase comparison are outside these five verdicts. The new evidence establishes the capped ratio at the requested coupling only. [Row 1948, lines 909–941](gap-select-astra62.md#L909-L941) · [Row 1953, lines 159–184](gap-wpar-astra62.md#L159-L184) · [Row 2209, lines 123–127](cmte-singlet-opus.md#L123-L127)

RESULT: 1 HOLDS WITH CORRECTION, 2 HOLDS WITH CORRECTION, 3 HOLDS WITH CORRECTION, 4 HOLDS WITH CORRECTION, 5 HOLDS. PROVED under the stated hypotheses are the local no-saving results, the capped product counterexample at beta 2, failure of the abstract tree test there, and the two twin tests. The first failing inference is the unconditional reading of row 2205 lines 43 and 193 that carries the local singlet split to an arbitrary blocked or exterior transfer without establishing commutation. The first literal sign error is at row 2205 line 87. The first unproved physical step is a full Wilson exterior estimate uniform in transverse geometry and strong enough to beat the count.
