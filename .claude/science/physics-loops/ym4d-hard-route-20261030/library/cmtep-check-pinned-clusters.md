# Row 2333 · Wilson pins selected by their return density

Review at `5062a62822ff819949ca2a470e3c62e15d1d0fe5`. Paths abbreviated by `LANE` are relative to the repository, with `LANE = .claude/science/physics-loops/ym4d-hard-route-20261030`. The object under review is `LANE/library/cmtep-pinned-clusters.md` (R2332). This check uses the row and the two specified predecessors, without committee plans or sibling returns.

## Verdicts

**PROVED** below means a written mathematical proof by the row 2333 reviewer. **CHECKED** identifies a source, computation or literal comparison inspected by this reviewer. **CITED** identifies an imported premise or the author's archived run. An **ARGUED** or **GUESSED** statement in R2332 receives no additional standing from its place in the note.

| Assertion in R2332 | Verdict | First failed step or supported conclusion |
|---|---|---|
| §§4.1–4.2, Wilson half-kernel and four-pin H1 | HOLDS | PROVED pointwise in quotient Haar, with a second proof of the CR constant directly from the density interval. |
| §4.2, symmetry and size of the return set | HOLDS WITH NARROWER SCOPE | PROVED closedness and symmetry. Inferring high vacuum or periodic probability from either property has no support. |
| §6, rounded symmetric and rare-state failure tests | FAILS | PROVED the exact symmetric endpoint exceeds $1/514$ and $4.01/515$ exceeds the log budget. The normalized rare mass decides H4. |
| §4.3, H1+H3 constrain every pin including the diagonal | HOLDS | PROVED $S\subseteq\{R_k\le65/8191\}\subseteq\{R_k\le1/126\}$. The $1/515$ vacuum-tail test suffices in the other direction. |
| §§2, 4.3, “largest admissible set” or intrinsic probability/optimality comparison | FAILS | Inferring maximality from two different thresholds fails. The two-state example has admissible mass one and return-set mass zero. |
| §4.4, H3 and restricted trace at most seven imply H2 | HOLDS | PROVED with numerical slack. Independently H3 alone implies H2 on $G_{\rm ret}$. |
| §4.5, periodic trace identity, period-$k$ ceiling and converse | HOLDS | PROVED at one specified period with different forward and reverse numerical budgets. The general-set forward argument also needs H1 and H3. |
| F5, stopping the original H1–H4 route by a half-time trace bound | FAILS | Replacing $\alpha_k(A)$ by $\alpha_{2k}(A)$ is unsupported. The positive-root counterexample passes H1–H4 and has $\theta(k)=1/64$. |
| Row 2329 L6, full-time trace on the specified return set | HOLDS | PROVED with H4 alone, giving $\theta(2k)\le281609/4345181175$. H4 then implies H3 and H2. |
| §7.1, common activities and cancellation of one-face terms | HOLDS WITH NARROWER SCOPE | PROVED as finite gas algebra and for the formal mixed coefficients. Summing the log identity needs a common convergence domain. |
| §7.2, exclusion of the specified linear KP test | HOLDS | PROVED at $5/2$ and above. Six nonzero neighbours handle deletion of a zero-activity test species. |
| §7.3, cube-path coefficient, sign and placements | HOLDS | PROVED by Haar contractions and the incompatibility path. Pin differences remain inside the position sum. |
| §7.3, inferring divergence from $\rho_c>1$ and two plotted angles | FAILS | The first missing inequality lower-bounds the range of $h^{*5}$ on the *same* allowed set. The new reflection and density proof supplies it on high-vacuum-mass sets along this family. |
| §7.3, obstruction to the formal absolute majorant on high-mass sets | HOLDS WITH NARROWER SCOPE | PROVED here for the specified expansion, uniform supremum on such sets and sufficiently fine lattices. Repeated interior cubes also prove fixed-lattice formal absolute divergence for pairs with nonzero difference when $\rho_c\ge1$. |
| §§7.3–7.4, a signed Wilson obstruction or an order-one perturbative remainder | FAILS | Identifying the divergent majorant, or its Gaussian leading term on another measure, with the exact signed log difference fails. The Gram bound proves the signed H1 estimate on the return set. The Wilson remainder estimate is open. |
| §§5.1–5.2, slow massive zero-mode pair and pair-average mode sum | HOLDS | PROVED for $0<M\le17.6$ and for the stated necessary mode-sum test, with real degeneracies. The script's stronger coefficient has a separate proof here. |
| §5, projected massless scalar | HOLDS WITH NARROWER SCOPE | PROVED failure with the flat mode removed. The claimed six independent fundamental modes on the cube require $L>2$. Three suffice even at $L=2$. |
| §5.3(ii), $M/L\le2$ on the whole stated domain | FAILS | Already $M=72,L=24$ violates the premise. The dispersion proof suffices at $M=46$. |
| §5.3, uniform massive pass | HOLDS | PROVED for the note's $G_R$ on all four shapes and every even $L\ge24$, by monotonicity of weights and escape threshold. The separate return-set corollary here bounds its different threshold. |
| §5, $21.5$–$23.8$ as a decided existence/failure interval | FAILS | Passing necessary tests leaves existence open, and exceeding budget with an upper bound leaves the true tail open. The computations guide finite-mesh tests. An independent second-moment lower bound establishes the particular $M=22$ return-set failure. |
| §9, a Wilson size decision at $r=8$ from Gaussian masses | FAILS | The first unsupported step transfers a Gaussian law or scale to Wilson pins. The note itself labels the scale extrapolations GUESSED. Wilson H3 and H4 remain unestimated. |
| §11, scope of the author's Lean evidence | HOLDS WITH NARROWER SCOPE | CITED archived integer decisions and CHECKED literal-to-formula correspondence. The analytic and physical steps have separate proof obligations. Fresh kernel replay is reported below. |

## Rejection tests and independent derivations before inspecting the scripts

1. **Pointwise test.** Reject the Wilson bound if gluing uses a ground-state density twice, the constant feature is misnormalized, or a four-pin result needs exceptional pins removed. Glue two half kernels in quotient Haar and divide each half at its external end. Their unit component is Ω. Their orthogonal parts have squared norm R_k. On the return sublevel the normalized density is in [1−d,1+d], so each direction of the ratio costs at most ((1+d)/(1−d))². The symmetric two-state chain attains this bound with d replaced by its eigenvalue u. Its exact positive endpoint is 1/(257+2√16512), strictly *above* 1/514. Test rounded claims against this endpoint.
2. **Size and escape test.** Reject maximality if one obtains only a necessary outer sublevel and a sufficient inner sublevel. Integrating the unlogged inequality with fixed x,y gives p(x,y) times a stationary two-slice probability at least 1−2q, bounded above by c. For escape, the squared row deviation is R_{2k}(x), at most R_k(x) by Markov contraction from the half row. Centering the indicator of A therefore gives escape at most q+√(d q(1−q)) on the return set. No external trace allowance enters this test.
3. **Period test.** Cutting a periodic trace at its marked slice gives τ_t(A)=(1+θ(t))α_t(A) with the *same* t. On G the diagonal at k costs at most 1+d, so (1−α_k)(1+θ(k))≤1+d. To test period substitution, give the resampling kernel sixteen identical excited eigenvalues, so the two traces are 16u and 16u². To test the original target, cover the complement of G² by two coordinate strips. Each strip costs at most τ_{2k}(A) for the squared deviation, while the good square costs d². The resulting bound is (d²+2α_{2k})/(1−2α_{2k}). These are different tests on the same event.
4. **Cluster test.** Reject a convergence or divergence claim if it uses a forbidden test polymer, unintegrated links for connectivity, or confuses a formal partial sum with log K. For the linear KP weight compare the six nonzero neighbouring spatial cubes of an interior spatial cube to its allowance 6a. For a straight time path the only connected spanning subgraph uses every edge, giving sign (−1)^{k−1}. Aligning the two pairs of pins squares each face difference. A growing closed-cube activity alone supplies no lower bound on that difference. Independently test spread in the coordinate t=cos(class angle), where Haar has bounded projected density and h(t)=exp(βt)/Z has slope at least β exp(−2β). Reflection pairing in the convolution should propagate a lower slope. Compare its exponential cost in β with the chain growth in d_N.
5. **Gaussian test.** Reject a common-set claim if the ellipsoid metric or periodic variance changes unnoticed. With opposite zero-mode tails the aligned defect is a sum of nonnegative squares. The independent-pair average includes each real coordinate once, including multiplicity. For the pass, first freeze M=46. Then u, c, c(1+u²)/(1−u²) and c(1−u²)=u decrease with M at fixed lattice, and the squared escape threshold R²(1−max u)² increases. The ellipsoid changes with M. A Chernoff upper bound above its budget is inconclusive. Test the massless Nyquist degeneracy at the smallest even side separately.

## The Wilson theorem and its probability content

**CITED (family).** Fix one October construction witness and refinement. At cofinally many refined periods $P=\mathrm{period}(p)\ge16$, use arbitrarily fine jointly good $N$, taking mesh before volume. Here $a_N=1/d_N, r=8, D=8d_N, k=D/2=4d_N$. The spatial shapes have $j$ sides $2D$ and $3-j$ sides $D$, for $0\le j\le3$. On all four use the *same* $\beta=C.\mathrm{path}.\beta\,N\,p\,N$ for this $N,p$, even when the time extent of the measuring torus changes. No identification of bare couplings across periods is used. The pointwise arguments hold already on each such finite lattice. [October entrance, lines 22–37](cmtei-checkthermalport-opus.md#L22) · [Running window, lines 11–24](cmteg-couplingwin-astra62.md#L11)

**PROVED (all pins, R2332 lines 65–105, 152–176).** Use the compact quotient $X$ of the complete spatial slice by its vertex gauges. The pushforward $dx$ of product probability Haar has full support. With spatial half-weights on both ends, the one-step Wilson integrand is continuous and strictly positive. Integrating *all* temporal links and changing Haar variables under the two independent endpoint gauges gives a continuous positive kernel on $X^2$. Time reflection gives symmetry. Compactness, positivity improvement and the positive-kernel top-eigenfunction theorem give a simple top eigenvalue and an everywhere positive top eigenfunction. Equivalently the eigen-equation gives its continuous representative, positive at every point from the positive integrand. Use $\int\Omega^2dx=1$. Repeated integration gives the continuous representative of each power at every pair. Equality between continuous representatives initially identified in $L^2$ extends by full support. This requires no smooth quotient coordinates, regular-orbit restriction, or choice of gauge for a singular orbit. [Transfer convention and factorization](cmtep-pinned-clusters.md#L65) · [Endpoint integration](cmteo-check-complete-cuts.md#L111)

For $h=k/2$ set $\phi_x(z)=K_h(x,z)/(\lambda_0^h\Omega(x))$ in the *real* space $L^2(dx)$. Gluing gives $\langle\phi_x,\phi_y\rangle=p_k(x,y)$ and the eigen-equation gives $\langle\phi_x,\Omega\rangle=1$. Thus $w_x=\phi_x-\Omega\perp\Omega$ and
$$
p_k(x,y)=1+\langle w_x,w_y\rangle,\qquad \|w_x\|^2=p_k(x,x)-1=R_k(x).
$$
With $\pi(dx)=\Omega(x)^2dx$, integration in the *other* endpoint gives $\int\phi_x(z)d\pi(x)=\lambda_0^{-h}\int K_h(z,x)\Omega(x)dx=\Omega(z)$, hence $\int w_x d\pi(x)=0$. These continuous bounded features are Bochner integrable. The equivalent $L^2(\pi)$ feature is $p_h(x,\cdot)-1=w_x/\Omega$, with constant unit vector 1. Its row mean vanishes. Every row of $p_t$ has integral one against $\pi$ and symmetry gives stationarity.

On $G=\{R_k\le d\}$ with $d=1/515$, Cauchy–Schwarz gives $1-d\le p_k\le1+d$ on the full good square. The ground-state and eigenvalue factors cancel in CR. The linear term of the mixed log difference is $\langle w_x-w_{x'},w_y-w_{y'}\rangle$, of absolute value at most $4d$. Integrating the derivative of $\log(1+t)-t$ gives error at most $t^2/[2(1-|t|)]$ per corner. Therefore
$$
 |\log CR|\le4d+2d^2/(1-d)=2058/264710\le255/32768\le\log(129/128).
$$
The last inequality is $z-z^2/2\le\log(1+z)$ at $z=1/128$. **Independent interval proof.** Bounding two numerators above and two denominators below gives $CR,CR^{-1}\le(516/514)^2=66564/66049<129/128$. Both proofs allow all coincidences and centre-related pins. A centre sheet preserves the transfer under simultaneous application to both arguments. Simplicity, positivity and normalization fix $\Omega$, so the diagonal sublevel is invariant, even when a centre-related orbit is distinct. The same observation applies to each measure-preserving slice symmetry commuting with $T$. Gauge invariance, closedness and Borel measurability give an unambiguous event. They give no lower bound on its mass, or even on its nonemptiness. Evaluation requires $\Omega$ and $\lambda_0$ as well as the pinned kernel. All momenta and centre sectors remain in the transfer.

A spectral cross-check uses an orthonormal eigenbasis $\psi_n$ in quotient Haar. The coefficient of $\phi_x$ along $\psi_n$ is $(\lambda_n/\lambda_0)^h\psi_n(x)/\Omega(x)$ by the eigen-equation, using continuous representatives for nonzero eigenvalues. Parseval gives $R_k(x)=\sum_{n>0}u_n|\psi_n(x)/\Omega(x)|^2$ pointwise, with zero eigenvalues contributing zero. Both the weights and these amplitudes can depend on the shape, mesh and coupling. Thus the spectral formula does not establish the claimed Wilson exclusion or growth rate for any specific coherent pin in R2332 lines 163–167. For aligned pins $a=w_x,b=w_{x'}$, the numerator of $CR-1$ after multiplication by $(1+\langle a,b\rangle)^2$ is $\|a-b\|^2+\|a\|^2\|b\|^2-\langle a,b\rangle^2\ge\|a-b\|^2$. This verifies the Gram sign in lines 145–147.

**PROVED (sharp interval endpoint).** For two equiprobable states, $p_k$ has diagonal $1+u$, off-diagonal $1-u$. Aligned pins attain the interval bound, including equality at
$$
u_*={\sqrt{129}-\sqrt{128}\over\sqrt{129}+\sqrt{128}}
=(\sqrt{129}-\sqrt{128})^2={1\over257+2\sqrt{16512}}.
$$
It lies strictly between $1/514$ and $1/513$. H1 fails precisely for $u>u_*$ on both states. R2332 lines 260–262 round in the wrong direction twice. The cubic upper Taylor bound on $\log(1+1/128)$ lies below $4.01/515$, and some $u>1/514$ still pass. The valid interval bound proves H1 at $1/515$. At $u=1/514$ the entire two-state space satisfies H1 and H3 while $G_{\rm ret}$ is empty. This also excludes a probability comparison between an admissible set and the return sublevel. For the rare two-state example in lines 252–259, singleton membership needs *both* diagonal tests. At bad mass $q$ the exact H4 failure condition is $q+(1-q)u^2>s(1+u^2)$ with $s=1/32768$. Comparing $u^2$ alone to a budget loses the normalization and the vacuum term. [Two-state claims](cmtep-pinned-clusters.md#L250)

**PROVED (outer and inner sublevels).** Write $c=129/128, \eta=1/16384$. For any measurable $S$ satisfying H1 and H3 let $a_x=P_k(x,S)$, $J=\int_S a_zd\pi(z)$. The stationary joint law gives $J\ge1-2\pi(S^c)\ge1-2\eta$. Integrating the cross-multiplied H1 inequality in $x',y'\in S$ gives $p_k(x,y)J\le c a_xa_y\le c$ for *fixed* $x,y\in S$, including $x=y$ even at a null singleton. Thus $p_k(x,y)\le8256/8191\le127/126$, and
$$
 S\subseteq\{R_k\le65/8191\}\subseteq\{R_k\le1/126\}.
$$
Necessarily $\pi(R_k>1/126)\le\eta$. Conversely $\pi(R_k>1/515)\le\eta$ suffices for H1 and H3 on $G_{\rm ret}$. The ratio of the stated outer and inner thresholds is $515/126\simeq4.0873$. These implications leave a threshold band. They give neither a largest admissible set nor a probability or optimal-threshold theorem. The sharp *universal four-corner interval test* above is a separate extremal result. [Integrated inequality, lines 110–121](cmtep-pinned-clusters.md#L110)

**PROVED (escape).** Put $A=G^c, q=\pi(A)$. The feature proof in R2332 gives $P_k(x,A)\le q+\sqrt{dq(\tau_k(A)-q)}$ on $G$. Under H3 and $\tau_k(A)\le7$ its coarser right side is at most $\eta+\sqrt{7d\eta}\simeq0.0009718612<0.000972<1/1024$, with slack about $4.70\cdot10^{-6}$ to the H2 ceiling. **Independent strengthening.** The Markov operator is a contraction in $L^2(\pi)$ by Jensen and stationarity. Symmetry and sewing give
$$
 \int(p_k(x,y)-1)^2d\pi(y)=R_{2k}(x)
 =\|P_h(p_h(x,\cdot)-1)\|_2^2\le R_k(x).
$$
Pair the centered row with $1_A-q$. On $G$, $P_k(x,A)\le q+\sqrt{d q(1-q)}\le\eta+\sqrt{d\eta(1-\eta)}<0.000406$ under H3 (both terms increase in this range). Thus **H3 alone implies H2 on the same return set**. There is no unconditional Wilson vacuum-tail receipt in the note. [Original escape estimate](cmtep-pinned-clusters.md#L123)



## The two periods give different trace implications

**PROVED (the trace identities).** Cutting the ordinary periodic path integral at one marked slice sews its two end half-weights to a full spatial weight. Its density relative to $dx$ is $K_t(x,x)/\operatorname{Tr}T^t$. The compact continuous half kernel is Hilbert–Schmidt, and for the even times here symmetry and composition identify its squared Hilbert–Schmidt norm with the integrated diagonal of its square. Thus
$$
 \int R_t\,d\pi=\theta(t),\qquad
 \tau_t(E)=\int_Ep_t(x,x)d\pi(x)=(1+\theta(t))\,\alpha_t(E).
$$
Here $\alpha_t$ marks one slice, with no union over time. It always tests the original event $A=\{R_k>d\}$ when used for the return set. Dividing by $\Omega$ carries the normalized transfer eigenfunctions to an orthonormal basis in $L^2(\pi)$, with the ground state mapped to 1. Put $u_n=(\lambda_n/\lambda_0)^k\ge0$. Then $\theta(k)=\sum_{n>0}u_n$ and $\theta(2k)=\sum_{n>0}u_n^2\le\theta(k)^2$ with all multiplicities. [R2332, lines 65–78 and 130–143](cmtep-pinned-clusters.md#L65) · [Earlier trace implication, L6–L7](cmteo-check-complete-cuts.md#L125)

**PROVED (period $k$).** Whenever $R_k\le b$ on $S$ and $s=\alpha_k(S^c)<1$, the *good* part of the trace gives
$$
 (1+\theta(k))(1-s)=\int_S(1+R_k)d\pi\le(1+b)\pi(S)\le1+b.
$$
At $s\le1/32768$, H1 and H3 on arbitrary $S$ allow $b=1/126$, giving $\theta(k)\le16447/2064321<0.00797<0.008$. Then $\theta(2k)<0.008^2=0.000064<1/4096$. For $G_{\rm ret}$ its definition gives $b=1/515$, without H1, H2, H3 or H4 as additional inputs. It gives $\theta(k)\le33283/16875005<0.00198$ and $\theta(2k)<0.000004$. Conversely on $A$, $1+R_k\le516R_k$ and $\pi(A)\le515\theta(k)$ by Markov. Hence $\alpha_k(A)\le516\theta(k)/(1+\theta(k))\le516\theta(k)$. For the displayed linear converse, $\theta(k)\le1/16908288$ (about $5.91\cdot10^{-8}$) suffices for the $1/32768$ periodic budget. The forward ceiling is about $1.9723\cdot10^{-3}$. These inequalities are not equivalent at a common numerical budget.

**PROVED (exact separation of periods).** On a common atom $c_0$ of mass $1-q$ and 16 rare atoms of mass $q/16$ each, take $q=2^{-17}$, $u=2^{-10}$. On $L^2(\pi)$ write $\Pi f=\int f\,d\pi$ and $P=\Pi+u(I-\Pi)$. The density is $1-u+u\,1_{x=y}/\pi(y)$. Thus $R_k(c_0)=1/134216704<1/515$, whereas on *each* rare atom $R_k=2097151/1024>1/515$. The defined return set is precisely $\{c_0\}$. H1 has CR one, H2's supremum is $(1-u)q=1023/134217728$, and H3 has bad mass $1/131072$. The positive root $\Pi+u^{1/k}(I-\Pi)$ is stochastic, self-adjoint and positive definite, with strictly positive entries. Its $k$th power is exactly $P$ by the orthogonal projections. This constructs a genuine semigroup at the specified lag.

At a period with nonconstant eigenvalue $v$, the common state's normalized periodic mass is $[(1-v)(1-q)+v]/(1+16v)$. Each rare state has $[(1-v)q/16+v]/(1+16v)$. In particular the *total* rare mass is $[(1-v)q+16v]/(1+16v)$.

| Period | $v$ | Common mass | Total rare mass (each has $1/16$ of it) | Excited trace |
|---|---:|---:|---:|---:|
| $k$ | $2^{-10}$ | $26843341/27262976$ | $419635/27262976>1/32768$ | $16u=1/64>0.008$ |
| $2k$ | $2^{-20}$ | $137437904897/137441050624$ | $3145727/137441050624<1/32768$ | $16u^2=1/65536<1/4096$ |

The spectrum and normalized diagonal prove this counterexample algebraically. H1–H4 on the canonical set imply neither the proposed half-time ceiling nor the period-$k$ tail in the class of positive reversible transfers with positive roots. This leaves open a *Wilson-specific* relation between the two measured laws.

**PROVED (period $2k$ suffices for the original target).** The squared Hilbert–Schmidt distance of $P_k$ from $\Pi$ is $\theta(2k)=\iint(p_k-1)^2d\pi\,d\pi$. On $G^2$ the feature bound costs at most $d^2\pi(G)^2$. On a strip $A\times X$ the squared, centered row integrates to $\int_A R_{2k}d\pi=\tau_{2k}(A)-q$. By symmetry the other strip costs the same, and dropping their overlap gives
$$
 \theta(2k)\le d^2+2(1+\theta(2k))\alpha_{2k}(A).
$$
Consequently H4 **alone** on this specified set gives
$$
 \theta(2k)\le {515^{-2}+2/32768\over1-2/32768}
 ={281609\over4345181175}\ <\ 1/4096 .
$$
This is about $6.4810\cdot10^{-5}$. Also $R_{2k}\ge0$, so $q\le(1+\theta(2k))\alpha_{2k}(A)<1/16384$ at that ceiling. Hence H4 would supply H3 and then H2 on the very same set. The strip argument needs neither as an input. [Earlier two-strip proof, lines 125–132](cmteo-check-complete-cuts.md#L125)

**F5 disposition.** For the half-time variant the unpaid input is $\alpha_k(R_k>1/515)\le1/32768$. Paying it would already give the stronger half-time estimate above. For the original trace it is enough to estimate $\alpha_{2k}(R_k>1/515)\le1/32768$ on the ordinary $B_j\times 2k$ torus. If one aims directly for H3, the unpaid quantity is the vacuum probability of that event. No one of these probability estimates is established for the prescribed Wilson family at $r=8$. F5 identifies the strength of the period-$k$ variant. It gives no ground to park the period-$2k$ route. [Earlier stopping rule, L7](cmteo-check-complete-cuts.md#L134)


## What fails in the character-polymer method

**PROVED (common gas).** Let $h=w/c_0$ with $c_0=\int w\,dU$, $f=h-1$. Pull the two faces' spatial half-weights outside the integral. Every interior spatial plaquette carries its full weight. Expand the finite product of $1+f$ over all temporal and interior spatial plaquettes. The connected components of a selected subset are connected by sharing an *integrated link*. Two components sharing only a pinned link still factor at fixed pins. Integration over product probability Haar therefore gives polymer activities $\rho(\gamma;x,y)=\int\prod_{p\in\gamma}f(U_p)\,d\nu$, a common list of polymers, and common hard-core incompatibility for all four pin choices. The $c_0$ powers are constants. The end half-weights factor by pin. Both cancel in the mixed log difference. The finite gas identity is exact at every $\beta$. Its Taylor–Mayer log at zero activity is a formal series. Identifying its sum term by term with the physical log and subtracting the four sums is justified in a common absolute-convergence domain connected to zero, as in a valid KP domain. Only connected clusters depending on both faces survive there. Formal coefficients still make sense outside that domain. [R2332, lines 268–289](cmtep-pinned-clusters.md#L268)

**PROVED (activities and the linear KP test).** For irrep dimension $n=2j+1$, write $\chi_n$ for its character and $a_n=I_n(\beta)/I_1(\beta)$. The class angle has probability density $(2/\pi)\sin^2\vartheta$. Integrating $e^{\beta\cos\vartheta}\chi_n$ uses $2\sin(n\vartheta)\sin\vartheta=\cos((n-1)\vartheta)-\cos((n+1)\vartheta)$ and integration by parts, yielding $n a_n$ after normalization. Subtracting 1 removes the trivial term. Matrix-entry orthogonality across each interior seam forces equal labels and contributes $1/n$. Closing the index loops supplies $n$ at each internal vertex. Equivalently, gluing two disk characters along their common integration gives the same one-factor $1/n$ contraction. On the sphere the net factor is $n^{F-E+V}=n^2$. On the disk the boundary indices form a single trace of the boundary holonomy, with remaining factor $n$. Thus the six-face closed cube has $\rho_c=\sum_{n\ge2} n^2a_n^6>0$, and the five-face box with fixed rim $P$ has $\rho_b(P)=\sum_{n\ge2}n a_n^5\chi_n(P)=h^{*5}(P)-1$. Here $*$ is group convolution with probability Haar. [R2332, lines 291–309](cmtep-pinned-clusters.md#L291)

With weight $a|\gamma|$, $a>0$, testing a one-plaquette polymer against one incompatible closed cube requires $\rho_c e^{6a}\le a$. Its own activity can vanish. If the gas retains only nonzero species, instead test one interior spatial cube boundary. Its six distinct spatial translates sharing a face are incompatible, nonzero, and already require $6\rho_c e^{6a}\le6a$. The spatial sides are at least eight, so these cubes are distinct and have integrated links. At $\beta=5/2$, $2I_2>I_1$ and $\rho_c\ge4a_2^6>1/16>1/(6e)=\max_a ae^{-6a}$. This excludes *every coefficient* $a$ for the specified linear KP weight. A different expansion or convergence criterion has a different test.

**PROVED (running coupling and crossing, independent repair of the first ARGUED step).** In particular $a_2=E_\beta[\cos\vartheta]$ for the single normalized Wilson class weight. Its derivative is the strictly positive variance, and the tilted measure concentrates at $\vartheta=0$ as $\beta\to\infty$. Thus the KP obstruction persists above $5/2$, and $\rho_c\ge4a_2^6\ge2$ eventually. More generally let $t=\cos\vartheta$. The integral of $e^{\beta t}(1-t^2)^{m-1/2}$ on $[-1,1]$ is proportional to $\beta^{-m}I_m(\beta)$. Expansion in even powers of $t$ and the beta integral give coefficients proportional to $1/[2^{2j+m}j!(m+j)!]$ for $\beta^{2j}$. Differentiating the power series shows its logarithmic derivative is $I_{m+1}/I_m$. This ratio is an expectation of $t$, increases strictly by the variance formula, and tends to one (every fixed interval away from 1 is exponentially suppressed relative to a closer interval of positive measure). Each $a_n$, $n\ge2$, is a product of these positive adjacent ratios and increases. The series for $\rho_c$ is continuous on compact positive $\beta$ intervals by the factorial tail. It increases strictly. These facts also imply $\rho_c\to\infty$ by taking successively larger finite subsums.

**CHECKED (R2333, exact bracket).** The author's summation truncates to $2\le n<400$ and uses floating-point root finding, giving $6.2368$ for $\rho_c=1$ and $2.4322$ for $\rho_c=1/(6e)$. Its plotted schedule is illustrative. Independently, the unique unit crossing lies between $6.2367$ and $6.2369$. For $x=\beta/2$, sum the positive $I_n$ series through $m=24$ and bound the remainder by the first omitted term divided by $1-x^2/[26(26+n)]$. Divide outward by the bounds for $I_1$. Round each coefficient outward to a $10^{-7}$ grid, raise to the sixth power and sum $n^2a_n^6$ for $2\le n\le10$. On the lower-$\beta$ side the omitted tail is at most the $n=10$ upper term because $I_{n+1}/I_n\le x/(n+1)$ term by term, hence successive weighted terms have ratio at most $(11/10)^2(x/11)^6<1/2$ for $n\ge10$. On the upper-$\beta$ side discard the positive tail. The resulting rational upper sum is below one and the lower sum is above one. Cross-products are in the new certificate. No fitted asymptotic or numerical crossing is needed for the running lower bound. **CITED** on this witness $h_N/2\le\beta\le2h_N$, $h_N=\bar\beta+c\log d_N,\ c>0$. Thus $\beta\to\infty$ and $\beta=O(\log d_N)$. [Floating-point activity receipt, lines 17–23](../ym4d-cmtep-pinned-clusters/bessel_polymers.out#L17) · [October contract, lines 13, 20–24](cmteg-couplingwin-astra62.md#L20)

**PROVED (spanning chain).** At one oriented spatial plane and site take the first and last open boxes and the $k-2$ intervening closed cube boundaries. Adjacent species overlap in a spatial plaquette with integrated links. Nonconsecutive species share no integrated link. The incompatibility graph is the path on $k$ vertices. Its only connected spanning edge subset is the path, giving Mayer sign $(-1)^{k-1}$. All species are distinct, so the ordered-tuple factorial cancels their permutations. With $H=h^{*5}$ the mixed activity is
$$
 (-1)^{k-1}\rho_c^{k-2}[H(P_x)-H(P_{x'})][H(P_y)-H(P_{y'})].
$$
Align $y=x,y'=x'$. There are three unoriented spatial coordinate planes and $2^jD^3$ sites, hence $3\cdot2^jD^3$ distinct placements, each counted in a fixed orientation. The magnitude of this signed subfamily equals its absolute sum. The test for failure of a uniform allowance is the existence of a *common admissible pair* for which $\rho_c^{k-2}\sum_{\rm pos}(\Delta H)^2>\log(129/128)$. One may use just one position with sufficient spread. A count of placements does not allow independently maximizing their endpoints. A single pair with all differences zero contributes zero at every coupling. [R2332, lines 311–335](cmtep-pinned-clusters.md#L311)

**PROVED (spread, new argument for the second ARGUED step).** Identify $SU(2)$ with the unit quaternions $S^3$, identity $e$, and let $t=e\cdot U=\operatorname{Re}\operatorname{tr}(U)/2$. A radial group convolution becomes $\int F(x\cdot z)G(e\cdot z)\,dz$ on the unit sphere. If $F,G$ are nondecreasing, this convolution is nondecreasing in $e\cdot x$. Indeed for $e\cdot x>e\cdot x'$ reflect $z$ through the hyperplane orthogonal to $x-x'$, with reflection $\sigma$ interchanging $x,x'$. Over the hemisphere $(x-x')\cdot z>0$, the integrand difference is
$$
 [F(x\cdot z)-F(x'\cdot z)] [G(e\cdot z)-G(e\cdot\sigma z)]\ge0 .
$$
If the two functions have lower secant slopes $l_1,l_2$, subtract $l_i t$ from each and expand bilinearly. For $l_i\ge0$ all residual convolution terms are nondecreasing, and $t*t=(e\cdot x)/4$ by $\int zz^\top dz=I_4/4$. Hence the lower slope of their convolution is at least $l_1l_2/4$. Now $h(t)=e^{\beta t}/Z$ has $h'(t)\ge\beta e^{-2\beta}$. Four successive convolutions show that **every** secant of $H(t)$ has slope at least
$$
 L_\beta=4^{-4}\beta^5 e^{-10\beta}.
$$
This implies strict decrease in the class angle with a quantitative estimate in its cosine, including near the two endpoints. Merely asserting strict decrease at each fixed coupling gives no such uniform scale.

To translate into pin spread, in the periodic theory condition on all links except one spatial link of the marked plaquette. The staples give a density proportional to $\exp(\kappa\,v\cdot U)$ relative to Haar for a unit quaternion $v$ and $0\le\kappa\le6\beta$. Its maximum is $\kappa e^\kappa/[2I_1(\kappa)]$ with the continuous value 1 at zero, and it is bounded by $e^{12\beta}$ just by comparing maximum and minimum integrands. Multiplying by the other three links, possibly inverting, preserves Haar. The same bound on a plaquette marginal holds in the vacuum. At fixed finite spatial lattice the marked-slice periodic marginal tends to $\pi$ as the time grows, by the simple top eigenpair and the normalized trace decomposition (all excited absolute eigenvalues are strictly smaller, dominated at even times by the time-two sum). Pass to the limit on bounded continuous tests, which yields the measure domination. The Haar density of $t$ is $(2/\pi)\sqrt{1-t^2}\le1$. For any pin set $S$ of vacuum mass $m>0$, its range of $t$ at this *one fixed position* must consequently have diameter at least $m e^{-12\beta}$, by enclosing the range in an interval. Therefore
$$
 \sup_{x,x'\in S}|H(P_x)-H(P_{x'})|
 \ \ge\ 4^{-4}m\beta^5e^{-22\beta}.
$$
The square of this bound times $\rho_c^{k-2}$ tends to infinity for $m\ge1-1/16384$ along the October meshes. Indeed $\rho_c\ge2$ eventually, $k=4d_N$, and the logarithmic loss is $O(\log d_N)$. A pair within half the sup suffices if the extrema are unattained. This closes the *uniform formal absolute-majorant* obstruction for high-mass sets. The author's single-link domination by itself is an upper bound on the mass of angle intervals. The missing bridge in lines 323–332 was a bound on the inverse image of a narrow $H$ interval. The plotted two angles need not both occur in $S$. No high-mass assumption has been proved for Wilson $G_{\rm ret}$ itself.

**PROVED (fixed-volume distinction).** If “divergence” means an infinite sum at one fixed lattice, growth of the single path as the mesh changes is logically insufficient. There is also a direct formal test here. Repeat one interior closed cube of the path $m$ times as a hard-core species. Its copies form a clique, both old neighbours meet every copy, and the two remaining path arms attach by single edges. Its chromatic polynomial is $(z)_m(z-m)^2(z-1)^{k-3}$, where $(z)_m$ is the falling factorial. Inclusion–exclusion over graph edges gives $\sum_{F\subset E}(-1)^{|F|}z^{\#\mathrm{components}(F)}$, so the coefficient of $z$ is exactly the connected Mayer edge sum. Its magnitude is $(m-1)!m^2$. The identical-copy factorial is $m!$, leaving magnitude $m$. For aligned endpoints at a position with $\Delta H\ne0$ the sequence of mixed terms has magnitudes $m\rho_c^{k-3+m}|\Delta H|^2$. For $\rho_c\ge1$ these do not tend to zero. Thus even at such a fixed lattice the unresummed absolute mixed log series diverges for those pins. This conclusion concerns that formal species expansion. It supplies no lower bound on the exact signed mixed free energy, no identification of a divergent series with the Wilson log, and no bound on a remainder after regrouping. The exact signed defect already obeys H1 on $G_{\rm ret}$. A Gaussian term large on a Gaussian high-mass set gives neither a comparable pair in a Wilson high-mass set nor a uniform perturbative remainder there. R2332 lines 337–346 leave both transfers of information unpaid.


## Gaussian size tests

**PROVED (which field and set).** Use the real scalar comparator with spatial sides $L_i=L$ or $2L$, $k=L/2$, $M=mr$, $ma=M/L$. There is one real coordinate per real Fourier degree of freedom. A non-self-conjugate pair of momenta contributes two real coordinates of the same frequency, a self-conjugate momentum contributes one. Summing over a full box of centered integer labels counts them correctly. Write $s_\ell=(M/L)^2+4\sum_i\sin^2(\pi n_i/L_i)$, $\omega_\ell=2\operatorname{arsinh}(\sqrt{s_\ell}/2)$, $u_\ell=e^{-k\omega_\ell}$, $c_\ell=u_\ell/(1-u_\ell^2)$. In variance-one vacuum coordinates the transfer sends $\xi_\ell$ to $u_\ell\xi_\ell+\sqrt{1-u_\ell^2}\,g_\ell$ with independent standard normals. Dividing its Gaussian density by the vacuum density gives log cross term $c_\ell\xi_\ell\zeta_\ell$. One-face terms cancel, giving the exact defect $\sum_\ell c_\ell(\xi_\ell-\xi'_\ell)(\zeta_\ell-\zeta'_\ell)$. The two sets have different weights and thresholds:
$$
 G_R=\{\sum_\ell c_\ell\xi_\ell^2\le R^2\},\qquad
 G_{\rm ret}=\{\sum_\ell e_\ell\xi_\ell^2\le T\},\qquad
 e_\ell={u_\ell\over1+u_\ell},\quad
 T=\log(516/515)+\tfrac12\sum_\ell\log(1-u_\ell^2).
$$
The second formula uses the full Mehler diagonal, including the determinant. The many-body excited trace is $\prod_\ell(1-u_\ell)^{-1}-1$, counting occupation numbers. The simpler sum $\sum c_\ell$ occurs in a *necessary pin test*. [Mehler formulas, lines 178–191](cmtep-pinned-clusters.md#L178)

**PROVED (failure tests for any high-mass set).** For $0<M\le17.6$, all four shapes and every positive even $L$, $k\omega_0=L\operatorname{arsinh}(M/(2L))\le M/2$. Each of the two constant-mode caps $\pm\xi_0\ge3.8$ has mass above $\eta$. Indeed $\int_z^\infty\phi\ge z\phi(z)/(1+z^2)$ by integration by parts, and the positive-series upper bound for $e^{7.22}$ with $\sqrt{2\pi}<2.5072$ gives the required strict comparison. Thus any $S$ with H3 meets both caps. Aligning the pair yields a sum of nonnegative squares at least $7.6^2 c_0\ge57.76e^{-M/2}\ge1/128>\log(129/128)$. The bound on $e^{8.8}$ used here is identified below. This does not assume that reflection of a selected point stays in $S$.

For independent vacuum pins conditioned on $S$, the mean of the aligned defect is $2\sum_\ell c_\ell\operatorname{Var}_S(\xi_\ell)$. For each coordinate $g$, $\int_{S^c}g^2d\pi\le\sqrt{3\eta}$, $|\int_Sg\,d\pi|^2\le\eta$, and $\pi(S)\ge1-\eta$. Thus $\operatorname{Var}_S(g)\ge1-\sqrt{3\eta}-\eta/(1-\eta)^2>0.986$, yielding the note's $1.97\sum c_\ell$ test. The script actually uses $1.9976\sum c_\ell$. **Independent justification of the stronger coefficient.** Bound $\int_{S^c} g^2d\pi\le16\eta+E(g^2-16)_+$. The excess equals $4\int_4^\infty z\Pr(g>z)dz\le4\int_4^\infty\phi(z)dz\le\phi(4)<1/7000$, by the upper Mills bound $\Pr(g>z)\le\phi(z)/z$. Now $16\eta+1/7000+\eta/(1-\eta)^2<0.0012$. The sharper coefficient follows. In the script's quantile test at the exact $\eta$ quantile one may approach the quantile from below to get a supremum, avoiding an unwarranted strict intersection at equal masses. [R2332, lines 189–207](cmtep-pinned-clusters.md#L189) · [Tests actually used](../ym4d-cmtep-pinned-clusters/gauss_G.py)

**PROVED (massless convention).** Drop the spatially constant flat mode in the massless noncompact scalar, which otherwise has no normalized vacuum. A real nonzero fundamental mode on a side $L_i\ge L$ satisfies $k\omega\le\pi$ by $\operatorname{arsinh} z\le z$ and $\sin z\le z$. The same two caps then give an aligned defect at least $57.76e^{-\pi}>2.3$. On the cube at even $L\ge4$ the fundamental shell has six real modes. The count six in line 242 fails at $L=2$ where opposite labels coincide. On *each* shape at every even $L\ge2$ there is at least one real fundamental coordinate along each of three axes. In fact the diagonal constant alone exceeds the return threshold:
$$
 -\tfrac12\sum_\ell\log(1-u_\ell^2)\ge\tfrac12\sum_\ell u_\ell^2
 \ge\tfrac32 e^{-2\pi}>3/(2\cdot24^2)>1/515>\log(516/515).
$$
Here $e^\pi<24$ follows from $\pi<22/7$ and the rational series bound. Thus $G_{\rm ret}$ is empty in this projected massless control, and every set passing H3 fails H1 by the pair test. This result concerns the specified scalar controls, not all gapless or gapped theories. [R2332, lines 240–248](cmtep-pinned-clusters.md#L240)

**PROVED (Theorem 5.3 after repairing its domain).** The theorem as *written in the note* uses $G_R$, $R^2=255/131072$, all $j=0,1,2,3$, and **every even $L\ge24$**. In the $c$ norm, two differences are each at most $2R$, with equality attained by antipodal aligned boundary pins. The supremum is $4R^2=255/32768\le\log(129/128)$. In 5.3(ii) the first inference “$L\ge24$, $ma\le2$” fails when $M>2L$, for instance $M=72,L=24$. The following proof only uses dispersion at **$M=46$**, where $46/24<2$.

At that base mass $s_\ell\le16$, and decreasing $\operatorname{arsinh}(z)/z$ on $[0,2]$ gives $\omega_\ell\ge0.72\sqrt{s_\ell}$ since $\operatorname{arsinh}2>1.44$. With centered labels, $\sin(\pi|n_i|/L_i)\ge2|n_i|/L_i$. Thus $k\omega_\ell\ge0.36\sqrt{46^2+4|n|_2^2}\ge0.324(46)+0.166|n|_1$ by $(0.9)^2+(0.4)^2\le1$ and $\sqrt3\,|n|_2\ge|n|_1$. Injection into $\mathbb Z^3$ includes all real multiplicities above. Summing three bilateral geometric series gives $\sum u_\ell\le1762e^{-14.904}$ and $u_{\max}\le e^{-14.904}$.

For nonnegative weights $w_\ell\le w_*$, use $t=1/(4w_*)$ in the Gaussian moment generating function. The chord bound $-\tfrac12\log(1-z)\le z\log2$ on $[0,1/2]$ gives
$$
 \Pr(\sum w_\ell g_\ell^2>T_0)\le
 \exp[-(T_0-2\log2\sum w_\ell)/(4w_*)].
$$
For H3 the weights are $c$ with threshold $R^2$. Sewing the $2k$ diagonal gives independent variances $v_\ell=(1+u_\ell^2)/(1-u_\ell^2)$, so H4 uses $cv$ with the same threshold. For H2 the $c$ norm of the conditional mean is at most $u_{\max} R$ at every pin of $G_R$. The noise test has weights $c(1-u^2)=u$ and threshold $R^2(1-u_{\max})^2$. All three weight lists obey $w_\ell\le(1+10^{-6})u_\ell$ at the base mass because even $cv/u=(1+u^2)/(1-u^2)^2$ obeys this bound for $u<1/2000$. It suffices that
$$
 (1+10^{-6})(2\cdot1762+60)(\log2)e^{-14.904}
 \le R^2(1-e^{-14.904})^2 ,
$$
as $4\log 32768=60\log2$. This is the meaning of the original rational certificate with $E=P_{60}(14.904)\le e^{14.904}$. For larger $M$ at **fixed lattice**, every actual $u_\ell$ decreases. The three weights $c,cv,u$ decrease and the escape threshold increases. Coupling the same independent standard normals carries each bound to the ellipsoid for the new $M$, including the supremum over its starting pins through the norm inequality. The conclusion for all $M\ge46$ holds, although the unbounded-$M$ linear dispersion estimate in the printed proof fails. [R2332, lines 209–235](cmtep-pinned-clusters.md#L209)

**PROVED (additional return-set corollary, separate from Theorem 5.3).** The slack also gives an independent uniform result for the *different* Gaussian $G_{\rm ret}$ on the same domain. Write $E_0=2000000< P_{60}(14.904)$. Monotonicity gives $u_*\le1/E_0$ and $\sum u_\ell\le1762/E_0$. Since $-\log(1-z)\le z/(1-z)$ and $\log(1+d)\ge d-d^2/2$,
$$
 T\ge d-d^2/2-881/(E_0^2-1)>0.0019 .
$$
The H3, H4, H2 weights are now $e_\ell,\ e_\ell v_\ell,\ e_\ell(1-u_\ell^2)$. They are dominated by the corresponding $c$ weights. In the $e$ norm the same escape argument uses threshold $T(1-u_*)^2$. Replacing $R^2$ in the last budget by $0.0019$ and $e^{-14.904}$ by $1/E_0$ still passes. The return-set H1 follows from its Gram representation (the Gaussian transition admits a reversible square root with coefficients $\sqrt{u_\ell}$ even when $L/2$ is odd). This corollary requires the determinant bound just given. Equality of the two ellipsoids would be an invalid reason for it.

**CHECKED (numerical window and directions).** At $L=64$ the printed necessary-test crossing is $21.53$ and the two sufficient Chernoff crossings are about $23.76$. At $L=32$ the corresponding values are $22.14$ and $24.46$–$24.47$. A necessary lower bound on the worst defect **above** its allowance rules out every high-mass set. A lower bound below it leaves existence open. A rigorously evaluated Chernoff upper bound below budget suffices for its specified set. One above budget, including log upper bound zero, does not imply the probability exceeds budget. Lines 235–238 infer too much from this last test. The numerical scripts drop weights below $10^{-18}$ times the maximum in their log-MGF summation. Omitted positive terms bias the numerical upper bound downward unless their contribution is bounded. The numerical ellipsoid uses $R^2=\log(129/128)/4$, slightly larger than the certified $255/131072$. These finite-mesh bisections are guides, with no certified threshold or proof of an interval where some admissible set works but $G_{\rm ret}$ fails. [Numerical tests](../ym4d-cmtep-pinned-clusters/gauss_G.py) · [Ellipsoid output, lines 69–70](../ym4d-cmtep-pinned-clusters/gauss_G.out#L69) · [Return-set output, lines 49–50](../ym4d-cmtep-pinned-clusters/gauss_Gret.out#L49)

**PROVED (independent adjudication of the $M=22$ example).** Although the cited *upper* bound does not prove H3 failure, a *lower* bound does prove it on $B_3$. For $M=22$, $2L$ sites on each side, and even $L\ge6$, take all distinct centered labels $n\in[-4,4]^3$. By the upper sine and arcsinh bounds and concavity of the square root,
$$
 k\omega_n\le\tfrac12\sqrt{22^2+\pi^2|n|^2}
 \le 11+(5/44)|n|^2 .
$$
Write $v_n=e^{-11-(5/44)|n|^2}\le e^{-11}$. Since $u/(1+u)$ increases, $e_n\ge v_n/(1+e^{-11})$. With $\mu=\sum_\ell e_\ell$, summing just those real labels gives $\mu>\mu_0=(125/60000)(1000/1001)>d$ because the one-dimensional sum $\sum_{i=-4}^4e^{-5i^2/44}>5$, and $1000<e^{11}<60000$. Exact exponential-series comparisons are in the new certificate. Set $Y=\sum e_\ell g_\ell^2$, $EY^2=\mu^2+2\sum e_\ell^2\le3\mu^2$. Since $T<d$, Cauchy–Schwarz applied to $E[Y1_{Y>d}]\ge\mu-d$ gives
$$
 \pi(A)\ge\Pr(Y>d)\ge(1-d/\mu_0)^2/3>1/16384 .
$$
Thus this *particular* failure is real. It does not follow from the printed log upper bound of zero, nor does it locate an optimal threshold. **GUESSED in R2332** are all transfers of Gaussian mass thresholds, string tensions or free-particle multiplicities to Wilson at $r=8$. No Wilson probability or calibration supporting a size conclusion at that radius is supplied. [Original physical extrapolation, lines 374–390](cmtep-pinned-clusters.md#L374)


## Exact certificates, correspondence and replay record

**CHECKED by the row 2333 reviewer.** The original sources in the replay packet are byte-identical to the pinned row. SHA-256 for the positive source is `ee0321865c40f4dcba739127f51a5a657452d0da6cc159bc221be9fb46341ce6`, for the negative source `bcce9cbce26705cee5a7a72078f25bb25a24bcce0a9a5ff7eeec4d4600627235`. The new Lean source has SHA-256 `8584e65fb7e37db7796f3e3e717ae4eefead7726b2e0399767212a0f2e9fbc86`. The checker independently reconstructs the mathematical fractions by integer series recurrence, reads the exact numerals from the author's Lean source, checks equality of their ratios to the intended left/right fractions, and verifies each comparison and all four false reversals. It then generates 63 plain `decide` propositions with `#print axioms` after each new theorem. The local calculation used only standard-library exact arithmetic, nice 15, one thread, and less than 18 MB peak RSS. The Gaussian grids and the floating-point Bessel search were inspected as archived guides. They were not rerun. [Original certificates](../ym4d-cmtep-pinned-clusters/R2332.lean) · [Independent reconstruction and certificate generator](../ym4d-cmtep-check-pinned-clusters/certificates.py) · [New propositions](../ym4d-cmtep-check-pinned-clusters/R2333.lean) · [Exact arithmetic log](../ym4d-cmtep-check-pinned-clusters/arithmetic.out)

For the following correspondence let $P_m(x)=\sum_{j=0}^m x^j/j!$ and $U_m(x)=P_m(x)+[x^{m+1}/(m+1)!]/[1-x/(m+2)]$. For $0\le x<m+2$ these bound $e^x$ from below and above by positivity and the geometric bound on successive omitted terms. All integers in the positive source were checked against these quantities, rather than trusting its comments.

| Author's theorem | Rational statement after undoing denominator clearing | Analytic step outside the kernel |
|---|---|---|
| h1Const | $2058/264710\le255/32768$ | Feature bound, Taylor remainder, lower bound for the log |
| delta2Le | $(129/128)(8192/8191)\le127/126$ | Both integrations and stationarity |
| h2Reduce | $7/(515\cdot16384)\le(1/1024-1/16384)^2$ | Nonnegative square root and the restricted-trace input |
| exp88 | $U_{40}(8.8)\le128(7.6)^2$ | Lower bound on the zero-mode defect |
| sqrt2pi, millsTail | $44/7\le2.5072^2$ and $15.44(2.5072)U_{40}(7.22)<16384(3.8)$ | $\pi<22/7$ and one-sided Mills lower bound |
| exp144, sqrt5 | $U_{30}(1.44)\le4.236$ and $2.236^2\le5$ | $\operatorname{arsinh}2=\log(2+\sqrt5)>1.44$ |
| invSqrt3, slope | $3(0.5773)^2\le1$ and $0.166\le0.288(0.5773)$ | Euclidean to $\ell^1$ exponent |
| latticeSum | $[(L_0+1)/(L_0-1)]^3\le1762$, $L_0=P_3(0.166)$ | Three full bilateral geometric sums |
| log2, suffFinal | $2\le P_{30}(0.6932)$ and $(1+10^{-6})(2\cdot1762+60)(0.6932)/E\le(255/131072)(1-1/E)^2$, $E=P_{60}(14.904)$ | Monotonic substitutions, dispersion at the base mass, Gaussian MGF and escape |
| besselKP | $\sum_{m=1}^{12}\lvert t_m\rvert+2(5/4)^{27}/(13!)^2<t_0$ | For $x=5/4$, $t_m=[2x/(m+2)-1]x^{2m+1}/[m!(m+1)!]$ in $2I_2-I_1$. Only $t_0$ is positive. For $m\ge13$ the absolute terms are bounded by $x^{2m+1}/(m!)^2$ with successive majorant ratio $x^2/(m+1)^2<1/2$. |
| eLower | $8/3<65/24=P_4(1)$ | $e>8/3$, optimization over the KP weight |

**CITED archived kernel output (fresh replay blocked).** The pinned report attributes the two runs to Lean 4.36.0 and records exits 0 and 1. The archived positive axiom output is verbatim below. The negative diagnostics follow verbatim. A fresh SSH connection from this sandbox returned exit 255 with “Operation not permitted” before the remote memory query. The mini's free-memory condition could not be checked. All three fresh kernel runs remain pending. The local folder contains both original inputs, the new certificates and a replay driver that checks the toolchain and at least 40% free memory before each job, captures full stdout/stderr and exit codes, and distinguishes the expected four negative failures. The driver passed shell syntax checking. These are prepared inputs, not a completed remote replay. [Recorded toolchain and exits, lines 403–434](cmtep-pinned-clusters.md#L403) · [Archived positive](../ym4d-cmtep-pinned-clusters/R2332.out) · [Archived negative](../ym4d-cmtep-pinned-clusters/R2332_neg.out) · [Replay driver](../ym4d-cmtep-check-pinned-clusters/replay.sh) · [Transport result](../ym4d-cmtep-check-pinned-clusters/replay-status.txt)

```text
'Row2332.h1Const' does not depend on any axioms
'Row2332.delta2Le' does not depend on any axioms
'Row2332.h2Reduce' does not depend on any axioms
'Row2332.exp88' does not depend on any axioms
'Row2332.sqrt2pi' does not depend on any axioms
'Row2332.millsTail' does not depend on any axioms
'Row2332.exp144' does not depend on any axioms
'Row2332.sqrt5' does not depend on any axioms
'Row2332.invSqrt3' does not depend on any axioms
'Row2332.slope' does not depend on any axioms
'Row2332.latticeSum' does not depend on any axioms
'Row2332.log2' does not depend on any axioms
'Row2332.suffFinal' does not depend on any axioms
'Row2332.besselKP' does not depend on any axioms
'Row2332.eLower' does not depend on any axioms
```

```text
R2332_neg.lean:3:59: error: Tactic `decide` proved that the proposition
  133152896 < 133152768
is false
R2332_neg.lean:4:111: error: Tactic `decide` proved that the proposition
  19558629953441744658756367842017280 < 17291953706518129628874214810234000
is false
R2332_neg.lean:5:1236: error: Tactic `decide` proved that the proposition
  603238761842756625406395351933902749760944194719187836724134585971339165454292918615216720715561075521339763726738708000301628863595769739327534278739837620768155142134713458751519501658665065037392934310725034675419337805971680336733043170385100585203603219647216547918009159292657062275929775636626920046011617098751596301298108454033606043300759124975646618257172578459681792721142448271992564194699688780944990468007177708557748426181803244132043164770736148479837453332680902394342264260417846888285888561775021221109867210776463233531525049127447469210738836004372986343251325698117502638695 <
    259394826022907725393949004774553173532478494604833362193271420263352888268114137088523637852444305910477346211318430298684865348937683369798628797894575138568587836868000837181312749661622367242778929636797521277411245253234827230964303164868452752462940550442787674222538800778449518208711594580829847055694027080157381304423530247921890529478646380704955019937205551249493515481198948739031005613087325936779490647148608822944070765623075286404205431802192832813159326503707057410413883147271008056122809648513793945312500000000000000000000000000000000000000000000000000000000000000000000000000
is false
R2332_neg.lean:6:56: error: Tactic `decide` proved that the proposition
  67501050 < 67436544
is false
```

**Scope of verification.** The archived kernel decided fifteen closed natural-number comparisons. The new exact local check verified their correspondence to the rational inequalities, the four negative reversals, and 63 additional rational comparisons. Neither the archived kernel nor the local arithmetic calculation proves Wilson kernel continuity, Haar sewing, the trace law, the Gaussian probability arguments, the cluster estimates, or any Wilson probability. The written proofs carry the first five analytic tasks. The Wilson probability remains a physical estimate to be obtained.

**Independence.** The interval extremizer tests the Taylor route. The half-row Markov contraction tests the restricted-trace escape route. The rank-16 resampling spectrum tests the proposed exchange of periods. Strip integration bypasses the half-time trace entirely. The convolution reflection and staple-density bounds test the assumed pin spread. The Bessel bracket uses rational series enclosures rather than the archived root finder. Mass monotonicity, the separate determinant bound, and the $M=22$ lower-tail argument test three distinct uses of the Gaussian comparator. Re-reading the author's output and rerunning an identical source have no status as independent derivations.

## Wilson statement to carry forward

**PROVED.** For the finite-volume untwisted Wilson transfer with the stated Haar and endpoint conventions, every four pins of $G_{\rm ret}=\{K_k(x,x)\le(516/515)\lambda_0^k\Omega(x)^2\}$ satisfy H1 on each prescribed shape. Its vacuum and ordinary periodic masses at the physical lag remain unestimated. H3 would imply H2 on the same set. H4 at $2k$ would imply the original trace budget, H3 and H2. A tail at period $k$ would instead force a small half-time trace with the stated forward ceiling and a much smaller sufficient reverse budget. F5 applies to that strengthened variant only.

RESULT: PROVED pointwise Wilson H1 and the same-set implications H3 ⇒ H2 and H4 ⇒ θ(2k) ≤ 281609/4345181175. The general inference from H1–H4 to θ(k) ≤ 0.008 fails. The first unpaid input for the original trace is the period-2k Wilson probability of {R_k > 1/515} on all four shapes at r = 8. The half-time variant needs the period-k probability of that same event. Fresh Lean replay remains blocked before the memory check.
