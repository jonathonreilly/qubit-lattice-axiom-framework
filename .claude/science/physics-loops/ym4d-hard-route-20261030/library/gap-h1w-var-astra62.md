# Repo search

Row 2090, research text at `9aff60092`. **CITED.** I searched `origin/main` (`8b11ae2b`) and `pr/10114`, `pr/10133`, `pr/10134`, `pr/10141` for `H_1w`, `H_{1w}`, one-wall stiffness or curvature, and the row names. The only literal matches were in `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/UIR2_55.md:144` on PRs 10114 and 10133. There $h_1w$ is a linear lift. The typeset one-wall symbol and the one-site wall/commutator search returned no hits. Method terms included helicity modulus, Schrödinger functional, Stein–Dirichlet, covariant ramp or commutator shift, and Wilson Gaussian domination.

- On main, `research/mass-gap/library/gap-phys-seed.md:202` identifies the response to constant Abelian boundary fields. Row 714 credits Lüscher, Narayanan, Weisz and Wolff for classical minimality in a fundamental domain and perturbative running. In `research/mass-gap/library/prior/`, `gap-fullread-1.md:65–67` states that scope. `gap-seed-lit.md:59` records numerical SU(2) and SU(3) step scaling with one-loop cutoff improvement. `gap-small-volume-lit.md:89` records the comparison with perturbative running through the small volumes probed.
- On PRs 10114 and 10133, `.claude/science/toe-ruleset-20261021/agents/ym4d-existence/EXISTENCE.md:1825–1836` identifies a missing global convex comparison. The session snapshots repeat it. The sibling `ym4d-proof/SESSION25_RESULTS.md:1614–1619` discusses one-direction Gaussian domination for a stress-tensor estimate. The spin-half helicity hits concern a different law. The November 8 digest in `library/prior/repo-search-2026-11-08.md` covers earlier soft-route and ultraviolet questions. I found no target-specific prior file or matching owner in `library/open-registry.md`.
- In this checkout, row 2078, Theorems 3.1–3.2, gives the bare start and exact identity (3.6). Row 2082 checks both. For $N=n^3$, the decrement is $[u_1(1)-2\mathbb E_{P_{1,1}}u_1]/N$. Row 2083, Theorem 3.1, gives cancellation for a move on the cut variables alone. Its Theorem 3.2(1) gives an exact conditional one-site kernel and then sets the spatial half-weight to one. The falsifier below tests that last step. Row 2085, §2 of `library/gap-next-neon.md`, supplies (V). Row 2089 selects the test.
- I searched the outline index, its obligations, and the supplied outline and account for the one-wall and Schrödinger-functional terms. Ethan Sussman and Levent Alpoge, with Claude and Codex, define the periodic Wilson plaquette at `YM4_sketch_500.tex:238–269` (supplied revision `31a47c543775`). Their Gaussian integration by parts at lines 27397–27403 concerns a latent Gaussian. Their fixed-torus coordinate at lines 32102–32126 matches bulk source correlations. Tadeusz Balaban's UV stability theorem, as quoted in `library/lit-balaban.md:147` and `theorem_0_complete_account_raw_I.tex:4209–4223`, assumes $0<g_k\le\gamma$ throughout. These scopes leave the band estimate open.

## Falsifier criteria fixed before the calculation

Use row 2078's generator and normalization at both thicknesses. Test $D=H_{1w}(a)-H_{1w}(2a)$ first on the one-site spatial torus. Include all three spatial plaquettes. Use $\beta=1,2,4,8$ for finite-coupling tests. The strict sign test fails at $D\le0$. A positive $D$ below $B=22\log(2)/(9\pi^2)$ passes the sign test and misses the size test. At equality the strict engine margin is zero. An enclosure decides a test only if it lies on the required side. A one-site result tests the proposed local mechanism. The named spatial periods start at four.

## Obligation

At each specified coupling, seek an explicit positive decrement uniform in $n\ge4$. Test the spatial action and Haar-divergence costs for a finite-range covariant interior field at $\beta=2$. Identify the part that vanishes for U(1).

## One-site falsifier with the spatial action

**PROVED, finite identity.** Write the three middle links as unit quaternions $q_i=c_i+v_i$. Put $r_i^2=1-c_i^2$. Two unit quaternions obey $1-\operatorname{Re}[q_i,q_j]=2|v_i\times v_j|^2$, where the brackets here denote the group commutator. Indeed $|q_iq_j-q_jq_i|^2=4|v_i\times v_j|^2$. Multiplication on the right by a unit quaternion identifies the same norm with $|[q_i,q_j]-1|^2$. Row 2078 (3.5) therefore gives the cut density, up to a constant, as

$$
 dP=Z^{-1}\exp\!\left(2\beta\sum_i c_i-2\beta\sum_{i<j}|v_i\times v_j|^2\right)\prod_i dq_i .
$$

The temporal Haar integral in row 2083 (3.8) still gives $u_1(q)=\beta c_1-\beta^2r_1^2/3$. Thus $D=\beta-2\beta\langle c_1\rangle+(2\beta^2/3)\langle r_1^2\rangle$. This uses the full isotropic measure above. For example, $q_1=i$ and $q_2=j$ give a spatial plaquette equal to $-1$. By continuity the spatial half-weight differs from one on an open set.

**ARGUED, numerical guide only.** Deterministic quadrature in `ym4d-h1w-var/one_site_guide.py` gave $D$ about $0.28518,-0.02313,-0.46724,-1.01705$ at $\beta=1,2,4,8$ in that order. Both tested orders gave the same displayed digits. This test suggests a sign change at the kill coupling. No proof uses these rounded values.

The one-site torus lies outside the claim. Before attacking (V), also test $n=4$ with the same sign and size criteria. For this Monte Carlo guide, use independent chains for the two heights. Estimate the errors from disjoint batches. Flag a sign or size only if three estimated standard errors clear the corresponding threshold. These intervals measure sampling variability and carry no proof weight.

**PROVED, exact sign of the spatial contribution.** Set $t=c_1$, $v_1=\sqrt{1-t^2}\,u$. Hold $u$ and the other links fixed. Put $K=\sum_{j=2,3}|u\times v_j|^2$. The conditional density of $t$ is proportional to $\sqrt{1-t^2}\exp(2\beta t-2\beta(1-t^2)K)$. Differentiate $(1-t^2)^{3/2}$ times the same exponential and integrate from $-1$ to $1$. Both endpoints vanish. The result gives

$$
 D=\beta\langle1-c_1\rangle-
 \frac{4\beta^2}{3}\left\langle c_1\sum_{j=2,3}|v_1\times v_j|^2\right\rangle . \tag{1}
$$

The subtracted term is strictly positive for every $\beta>0$. Pair $t$ with $-t$. The odd factor then gives $2t\sinh(2\beta t)>0$ for $0<t<1$. The remaining factors are positive on a set of positive Haar measure. For U(1) every spatial group commutator on this box equals one. This particular SU(2) contribution raises the two-layer stiffness.

There is also a strict comparison to row 2083's Bessel value at each of the four couplings. Given $s=|t|$, the conditional mean of $u_1$ equals $\beta s\tanh(2\beta s)-\beta^2(1-s^2)/3$. It increases strictly with $s$. The law of $s$ is the $K=0$ law tilted by $\exp(2\beta K s^2)$. Almost surely $K>0$. Two strictly increasing functions have positive covariance under this nondegenerate law, by integrating the product of their differences at two independent draws. Therefore $H(2a)$ is strictly larger than its $K=0$ value at every $\beta>0$.

**PROVED, sign and size in two limits of the falsifier.** At zero coupling the four components of each Haar quaternion have equal second moment $1/4$. Independent sign changes of the three quaternions leave the spatial action invariant. Differentiating the finite Haar integral gives $\langle c_1\rangle=\beta/2+O(\beta^2)$ and $\langle r_1^2\rangle=3/4+O(\beta)$. The finite integral is analytic near zero. Thus $D=\beta-\beta^2/2+O(\beta^3)$. There is also an explicit size test throughout $0<\beta\le1/8$. The sign average gives $0\le\langle c_1\rangle\le2\beta$ since $s\tanh(2\beta s)\le2\beta$. Hence $0<\beta-4\beta^2\le D\le\beta+2\beta^2/3\le13/96<B$. The last inequality uses $\pi^2<10$ and $\log 2>2/3$.

At the other end, the exponent has a unique maximum at the three identity links. Outside any fixed neighbourhood it loses a fixed multiple of $\beta$, since each $c_i\le1$ and the commutator penalty is nonnegative. Inside $|v_i|<1/2$, $c_i>0$, set $y_i=\sqrt\beta\,v_i$. The Haar chart factor is proportional to $1/c_i$. The rescaled density, after removal of its constant, tends to $\exp(-\sum_i |y_i|^2)$ and is bounded by a fixed multiple of it since $2(1-c_i)\ge |v_i|^2$. The normalization has order $\beta^{-9/2}$ by this same limit. The discarded part stays exponentially small with either polynomial weight in (1). Each limiting component has variance $1/2$. The first term of (1) tends to $\mathbb E|y_1|^2/2=3/4$. For $j\ne1$, independence gives $\mathbb E|y_1\times y_j|^2=9/4-3/4=3/2$. The subtracted term tends to $4$. Hence $D\to-13/4$. This disproves row 2083 (3.9) for the full isotropic one-site action. This limit alone gives no endpoint in the four-coupling test.

**ARGUED, exact finite arithmetic awaiting kernel replay.** At $n=1$, $\beta=2$, the proposed enclosure is $-1/40<D<-1/50$. The integer check in `ym4d-h1w-var/one_site_exact.py` passed. `ym4d-h1w-var/OneSite.lean` specifies both strict integer comparisons for Lean 4.36.0. This laptop has no callable Lean 4.36.0. No kernel receipt or axiom output is claimed. The analytic tests above and the in-range cost accounting below are independent of this enclosure.

Here is the specification for the replay. Write $x=2\beta=4$, $m_0=24$, $w_{ij}=|v_i\times v_j|^2$. Replace each of the three $e^{xc_i}$ and each of the three $e^{-xw_{ij}}$ by its Taylor polynomial through degree $m_0$. Put $\epsilon=x^{25}/25!$. The individual errors are at most $e^x\epsilon$ and $\epsilon$, respectively. The product error is at most $e^{3x}((1+\epsilon)^6-1)\le7\cdot3^{3x}\epsilon=:E_0$, since $\epsilon\le1/100$. The numerator observable is $F=\beta-2\beta c_1+(2\beta^2/3)(1-c_1^2)$, with $|3F|\le26$.

The three radial integrals use the Haar moment

$$
 \mathbb E[(1-c^2)^p c^{2v}]
 =\frac{(2p+1)!!(2v-1)!!}{2^{p+v}(p+v+1)!}.
$$

Odd moments vanish. Substituting $t=c^2$ into the semicircle integral gives this formula by the beta integral, with the empty product equal to one. For the three angular integrals put $v_i=|v_i|u_i$. At Taylor order $k$ a pair contributes a factor $(1-(u_i\cdot u_j)^2)^k$. Its coefficient times $(-x)^k/k!$ in the normalized spherical convolution eigenvalue of degree $2j$ is zero for $j>k$. For $0\le j\le k$ it equals

$$
 A_{kj}=\frac{(-1)^{k+j} x^k 2^{k-j} k!\binom{2j}{j}}
 {(k-j)!\,(2k+2j+1)!!}.
$$

To verify it, integrate $(1-z^2)^kP_{2j}(z)$ against $dz/2$ on $[-1,1]$. At $k=j$ the coefficient follows from the leading term of $P_{2j}$ and its squared norm $1/(4j+1)$. For $k>j$, integration by parts with the Legendre operator multiplies the preceding integral by $4k^2/[2k(2k+1)-2j(2j+1)]$. The spherical convolution formula follows by integrating $P_l(u\cdot w)P_m(w\cdot v)$ over uniform $w$. The result is a zonal eigenfunction in each argument. Distinct degrees give zero. At equal degrees, evaluation at $u=v$ gives $P_l(u\cdot v)/(2l+1)$. Thus a triangle with Taylor orders $k,l,m$ contributes $\sum_j(4j+1)A_{kj}A_{lj}A_{mj}$ times radial moments of orders $k+l,l+m,m+k$.

The two programs use exact integer multiples of these rational moments. Let $Z_*$ and $U_*$ be the polynomial integrals for mass and for $3F$. The comparisons to check are $Z_*>E_0$, $40U_*+3Z_*>(40\cdot26+3)E_0$, and $50U_*+3Z_*<-(50\cdot26+3)E_0$. Multiplication by the positive common denominators gives precisely the tests in `OneSite.lean`. Replay from the script folder with `lean -M 1800 OneSite.lean` on the stated toolchain under the numeric lock. Its intended trusted base is Lean's kernel with `Init` and ordinary `decide`. The file checks integer arithmetic only. The Haar, Legendre, and remainder arguments are on this page. The external integer run used less than a second.

**ARGUED, in-range guide.** `ym4d-h1w-var/four_site_guide.cpp` sampled the slab after fixing the first temporal links to one. At height one the temporal holonomies are SU(2) spins with nearest-neighbour Wilson weight. At height two the middle links carry their spatial Wilson weight and couple to the two outer slices. The estimator uses $d/N$ times the direct term minus the squared wall score. It averages over the three colour axes and the three spatial axes. Each chain discarded 400 sweeps and kept 24 batches of 90 sweeps.

| $\beta$ | $H(a)$ | $H(2a)$ | $D$ | Batch standard error of $D$ |
|---:|---:|---:|---:|---:|
| 1 | 0.30235 | 0.00526 | 0.29708 | 0.00743 |
| 2 | 1.38222 | 0.93835 | 0.44387 | 0.02384 |
| 4 | 3.39770 | 3.05155 | 0.34615 | 0.04635 |
| 8 | 7.40687 | 7.08251 | 0.32436 | 0.10270 |

All four clear zero by the stated guide criterion. The first three clear $B$. At eight the size test is inconclusive. A single period gives no uniform estimate.

## Trial at the kill coupling

Test a constant ramp plus a commutator on the middle links in the moving spatial direction. Fix bottom temporal gauge and write each such link as $B=c+v$. For a unit imaginary quaternion $h$, use left velocities $h$ and $v\times h$. Price both divergences and their cross term in (V) before choosing the two coefficients. The guide fails this family on the tested box if its minimal right-hand side exceeds the one-layer stiffness by three estimated standard errors. The analytic test needs a uniform bound with the opposite strict sign.

**ARGUED, trial guide.** At $\beta=2$, $n=4$, the two score derivatives per site were $1.267742$ and $0.693768$. The divergence Gram matrix per site had entries $5.248443$, $0.584952$, $2.085658$ in upper-triangular order. Optimizing both coefficients gave $0.211071$ and $0.273440$. The least trial upper bound was $1.620910$, above $H(a)$ by $0.238687$ with batch jackknife standard error $0.008724$. Thus this family fails its guide criterion even though the measured decrement is positive. These estimates apply to this field family on this box.

One further trial tests whether moving a free temporal link avoids that spatial cost. Use the incoming and outgoing electric plaquettes to choose its commutator velocity. Apply the same three-error criterion to the enlarged family. This trial changes only a free link of the same slab in (V).

**PROVED, local calculation.** Write $T_x$ for the first temporal link and $G_x$ for the ordered product of both temporal links. In the frame of the lower wall an oriented middle link is $B_e=T_x U_e T_y^{-1}$, $e=(x,y)$. Its temporal Wilson terms at zero source are $\beta\operatorname{Re} B_e$ and $\beta\operatorname{Re}(B_e F_e^{-1})$, where $F_e=G_xG_y^{-1}$. Its spatial plaquettes use the $B$ links. These changes preserve product Haar measure. Set $B_e=c_e+v_e$ and use the wall angle with score $S=\beta\sum_{e\parallel s} h\cdot v_e$. Reversing the source angle reverses the trial velocities and gives the same bound.

Let $R_e=h$ and $C_e=v_e\times h$ on these middle links, with zero velocity elsewhere. The vector is a left velocity, so $\dot B_e=K_e B_e$. In the original coordinates the left velocity of $U_e$ is $\operatorname{Ad}_{T_x^{-1}}K_e$. The construction is gauge covariant. In arbitrary wall frames close $B_e$ by the inverse lower wall link before taking its imaginary part. Transport incoming vectors to $x$ along that wall link. Then $v_e$ and $h$ transform by the same adjoint action at $x$. In the prescribed identity frame these operations give the displayed formulas. The commutator field equals half the Lie bracket of $v_e$ and $h$. It vanishes identically in U(1).

Let $L_e$ be the sum of the six unit staples. Orient them so the log density, as a function of $B_e$, equals $\beta\operatorname{Re}(B_e\overline{L_e})$ plus a constant. The bar denotes quaternion conjugation. Write $Y_e=\operatorname{Im}(L_e B_e^{-1})$. A left velocity $k$ changes $v_e$ by $c_e k+k\times v_e$. In a left orthonormal frame this gives $\operatorname{div}_{\rm Haar} C_e=-2h\cdot v_e$. The two weighted divergences are sums of

$$
 \delta_{R,e}=\beta h\cdot Y_e,\qquad
 \delta_{C,e}=\beta(v_e\times h)\cdot Y_e-2h\cdot v_e .
$$

For any trial field $X$, write $b_X=\langle XS\rangle/N$ and $Q_{XY}=\langle\delta_X\delta_Y\rangle/N$, with $N=n^3$. Put $m=\langle c_e\rangle$ on a lower electric plaquette. Global conjugation gives

$$
 b_R=\beta m,\qquad b_C=\frac{2\beta}{3}\langle1-c_e^2\rangle .
$$

For coefficients $w=(\lambda,\eta)$, the right side of (V) is $U(w)=2[b_R-2w\cdot b+w^TQw]$. The factor two is the doubled thickness. Its excess over $H(2a)$ is exactly $2\langle(S+\delta_V)^2\rangle/N$. Indeed, $S$ and $\delta_V$ have zero mean, the Hessian subtracts $\langle S^2\rangle$, and $\langle S\delta_V\rangle=-\langle VS\rangle$. Integration by parts also gives $NQ_{XY}=-\langle X\delta_Y\rangle$. This identity makes the cost local when the fields are local. Squaring a sum of local scores alone would leave distant pairs.

**PROVED, spatial cost of the ramp.** For a spatial plaquette in directions $s,j$, put $X=B_s(x)B_j(x+s)B_s(x+j)^{-1}$ and $E=B_j(x)$. Under the ramp its trace is $\operatorname{Re}(e^{th}Xe^{-th}E^{-1})$. Colour averaging its negative second derivative gives $(8/3)\operatorname{Im}X\cdot\operatorname{Im}E$, since the rotation angle is $2t$. Each of the two electric sides contributes $b_R$ per site by time reflection. Hence

$$
 Q_{RR}=2b_R+M,\qquad
 M=\frac{8\beta}{3N}\sum_{p\parallel(s,j),\,j\ne s}
              \langle\operatorname{Im}X_p\cdot\operatorname{Im}E_p\rangle .
 \tag{2}
$$

The field $R$ has zero Haar divergence. With $\lambda=1/2$, its upper bound is $b_R+M/2$. In U(1), conjugation by the ramp fixes $X$, so the spatial cost vanishes identically. The $4^3$ SU(2) guide gives $M=5.248443-2(1.267742)=2.712959$ per site, up to rounding and sampling error.

**PROVED, how much of the commutator gain survives.** Conditional on all other links, $B_e\in S^3$ has density proportional to $e^{kt}$ along the staple axis, where $0\le k=\beta|L_e|\le6\beta$. Let $r=\langle1-t^2\rangle/3$ in this conditional law. Its second-moment matrix is $rI+(1-4r)uu^T$, where $u$ is the staple axis. Integration of the derivative of $t(1-t^2)^{3/2}e^{kt}$ gives $1-4r=(k/3)\langle t(1-t^2)\rangle$. Pairing $t$ with $-t$ gives $0\le1-4r\le kr$. The same bounds hold at $k=0$ by Haar symmetry. The squared length $|v_e\times h|^2$ projects onto two orthogonal coordinates. Thus $b_C\ge 2\beta/(4+6\beta)$.

For $Q_{CC}$ differentiate the displayed $\delta_{C,f}$ with $C_e$. If $e=f$, then $|C_ev_e|\le 1$, $|C_e(v_e\times h)|\le1$, $|Y_e|\le6$ and $|C_eY_e|\le6$. This term costs at most $2+12\beta$. A different parallel link occurs in exactly one affected staple if it lies opposite $e$ on a spatial plaquette. Each such term costs at most $\beta$. There are four of them for $n\ge4$. All other derivatives vanish. Hence $Q_{CC}\le 2+16\beta$, uniformly. Put $b_*=2\beta/(4+6\beta)$ and $J_C=2+16\beta$. The explicit field $(b_*/J_C)C$ saves at least $2b_*^2/J_C$ in (V) against the direct value $2b_R$. At $\beta=2$ the field is $C/136$ and the saving is at least $1/272$. This pays its own spatial and Haar costs. The comparison also has to pay $2b_R-H(a)$.

**PROVED, temporal trial.** For the other field $T$, left-multiply the free lower temporal link at $x$ with velocity $J_x\times h$, where $J_x=v_{x,s}+v_{x-s,s}$. All spatial plaquettes are fixed by this change of the original temporal link. It is covariant and has finite range. Put $d_x=\sum_i(v_{x-i,i}-v_{x,i})$. The left derivative at $x$ changes the outgoing and incoming $s$ vectors in sum by $(c_{x,s}-c_{x-s,s})k+k\times J_x$. Thus its score derivative and its full divergence are

$$
 b_T=\frac{2\beta}{3N}\sum_x\langle|J_x|^2\rangle,\qquad
 \delta_T=\sum_x h\cdot(\beta d_x\times J_x-2J_x).
$$

The second term is the Haar divergence. Each summand is bounded by $4+12\beta$. It has zero conditional mean on integrating its own temporal link with all others fixed. Only that site and its six neighbours can depend on this link in the divergence at a second site. Therefore $Q_{TT}\le7(4+12\beta)^2$. The $4^3$ guide gives $b_T=1.212878$ and $(Q_{RT},Q_{CT},Q_{TT})=(2.495461,1.376489,7.569024)$. Optimizing all three coefficients gives $U=1.587738$. It still exceeds $H(a)$ by $0.205515$ with batch jackknife standard error $0.009964$. This field eliminates the spatial action cost on its own links. Its electric action and Haar divergence still enter the Gram matrix.

## Where the estimate stops at $\beta=2$

**PROVED, failure of the explicit cost bounds.** Equation (2) gives $M\le(16\beta/3)\sqrt{1-m^2}$. The dressed link $E$ has mean scalar part $m$ by spatial symmetry, and $|\operatorname{Im}X|\le1$. Bound the diagonal costs of $C,T$ by $J_C=2+16\beta$ and $J_T=7(4+12\beta)^2$. Bound the mixed cost entries by Cauchy–Schwarz using these diagonal ceilings and $J_R=2b_R+(16\beta/3)\sqrt{1-m^2}$. This gives a valid upper estimate in (V), with absolute values on mixed products.

Even this estimate with all coefficients optimized cannot certify a decrement. To check the arithmetic of the estimate, set $m=4/5$, a value the available slab bounds allow. This tests the bound as a function of $m$ and makes no assumption about the actual mean. The best ramp price with the spatial allowance is

$$
 2\left(b_R-\frac{b_R^2}{J_R}\right)=\frac83
 \qquad(\beta=2,\ b_R=8/5,\ J_R=48/5).
$$

The other two linear gains obey $b_C\le(2\beta/3)(1-m^2)=12/25$ and $b_T\le(8\beta/3)(1-m^2)=48/25$. The last bound uses $|v+w|^2\le2|v|^2+2|w|^2$. Drop all the nonnegative mixed allowances. Even granting the largest two linear gains, the resulting minimum of the **upper estimate** is at least

$$
 \frac83-\frac{2(12/25)^2}{34}-\frac{2(48/25)^2}{5488}
 >\frac83-\frac1{32}>2 .
$$

Each subtracted fraction is below $1/64$. Thus the spatial ramp cost plus the divergence allowances defeat this uniform estimate even against the bare ceiling of two. The $4^3$ guide puts the optimized bound below two and above the measured $H(a)$. The inferred residual score cost is $1.58774-0.93835=0.64939$, larger than the measured decrement $0.44387$.

**CITED, scope of the three proposed inputs.**

- Row 1949, GD1–GD3, checked in row 1954, applies to rectangular periodic Wilson tori with every side even and at least four. For $q_p=1-\operatorname{Re}U_p$, it bounds $\langle\exp(\sum t_p\beta q_p)\rangle\le\prod(1-t_p)^{-2}$ for $0\le t_p<1$, and $\beta\langle q_p\rangle\le2$. The time direction here has two fixed walls. A bound on periodic scalar deficits supplies neither the signed term in (2) nor the divergence Gram matrix. [Row 1949, §3](gap-wpar-fable.md#L128) · [Check 1954, §§1–2](gap-wpar-fable-check-astra62.md#L11)
- ISO-SD, rows 1787/1815, uses two loop equations and eight positivity blocks with isotropic moment identifications. At $\beta=2$ it gives $20365/157453\le\langle\operatorname{Re} U_p\rangle\le136665/166681$ on even 4D cubes of side at least 18. The corresponding limiting interval is $[719/5003,8123/9999]$. The walls break the rotations that identify spatial and temporal moments on those cubes. The isotropic system supplies no bound on the mixed local observable in (2). [Row 1787, §7](gap-sk-dual-neon.md#L304) · [Row 1815, certified bounds and hypotheses](gap-isosd-lean-astra62.md#L17)
- SHEET, rows 1801/1806, bounds the weighted sum over connected sets of plaquettes with $c_p\le-1+\delta$ on even periodic 4D cubes. At $\beta=2$, $\delta=1/20$ and exponential weight $e^{|\Gamma|/10}$, the fine sum through a given plaquette is at most $1/19$. The one-link cap estimate also applies when its pivot is free and its staple bound holds. Ordinary angles contribute to (2) and to $Q_{CC}$ even when the bad set is empty. [Row 1801, §§5–6](gap-su2-sheets-fable.md#L178) · [Check 1806, fine sum and corrected widths](gap-su2-sheets-fable-check-astra62.md#L36)

**PROVED, remaining comparison.** On the height-one slab let $g_x$ be its temporal links and $F_{xy}=g_xg_y^{-1}$. The exact zero-source density is proportional to $\exp(\beta\sum_e\operatorname{Re}F_e)$. The SU(2) colour average gives

$$
 H(a)=\beta\langle\operatorname{Re}F_{x,x+s}\rangle_1
      -\frac{\beta^2}{3N}\left\langle
         \left|\sum_x\operatorname{Im}F_{x,x+s}\right|^2\right\rangle_1 .
$$

Row 2082 gives its upper bound $H(a)\le\beta$. Substitution of that upper bound for $H(a)$ would reverse the needed inference. A surviving $1/272$ against the two-layer direct term therefore gives no positive $c(2)$. The calculation rules out the displayed cost estimate as a certificate. The data do not rule out every finite-range field.

**GUESSED, named inequality.** It remains open on $n\ge4$ at $\beta=1,2,4,8$. The benchmark for one doubling is $B=(2/3)g_1\log2=22\log2/(9\pi^2)$, about $0.1717$. The isolated allowance $1/272$ is below $B$ even before the one-layer comparison. A net decrement strictly above $B$ would give a positive margin for this bare doubling. No positive uniform decrement was certified at any of the four couplings. Row 2048, §§0a, 0b and 8, requires such margins along the calibrated sequence for the engine. The hand calculations in this research row await independent review and grant no status.

RESULT: Killed by the rule as a proof attempt at beta = 2. The spatial-plaquette and divergence costs leave no certified positive decrement relative to H(a). The named inequality on n >= 4 is neither proved nor refuted.
