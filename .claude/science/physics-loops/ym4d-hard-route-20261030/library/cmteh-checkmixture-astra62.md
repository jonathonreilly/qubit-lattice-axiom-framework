# Row 2254 · Independent check of the stiffness-only exit obstruction

**CHECKED** against commit `0e63beb26a45394b56d221b3812a529ebf883a93`. The claim under review is row 2241, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-exit-opus.md`. Throughout this report, `LANE` denotes `.claude/science/physics-loops/ym4d-hard-route-20261030`. Unqualified note filenames resolve under `LANE/library/`. Line numbers refer to that revision.

**CHECKED by Codex.** Theorem K is a valid conditional obstruction. At a block where every Wilson label profile is soft, the fixed twin is soft and fails the pressure entrance. A bound at one homogeneous Wilson coupling, even at every far-wall pin, has a different quantifier. The homogeneous-only exit remains open.

**CITED target.** The Clay problem asks for a nontrivial continuum Yang–Mills theory on $\mathbb R^4$ with a positive mass gap for every compact simple group. This check concerns the finite-volume $SU(2)$ entrance used by the release's fixed-observable scalar consumer. [Jaffe and Witten, §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf) · [Scalar consumer, L213–218](../ym4d-term/GapChain/CubicSeed.lean#L213)

## Verdicts

**CITED conventions.** With $x=\operatorname{tr}U_p/2$, write $w_s(x)=e^{s(x-1)}$ and $w_{b,t}(x)=w_b(x)+e^t w_{Rb}(x)$. A soft slab has $H=-(d/n^3)\partial_\theta^2\log Z_{\rm slab}(0)\le\epsilon_0$. The entrance is $\Phi_2(D;w)=16\log Z_w(D^4)-\log Z_w((2D)^4)\le1/100$ for the full untwisted torus with Haar probability on links. [Wilson window and slab, L21–29](cmteg-exit-opus.md#L21) · [Twin, L19–25](gap-wpar-astra62.md#L19) · [Pressure convention, L42–61](cmte-contraction-opus.md#L42)

The second column refers to the [row 2241 note](cmteg-exit-opus.md). I read that note and the original Phase G brief in full. The dispatch record identifies the brief. Its L25–39 fix the slab and calibration conventions, and L49–59 state the proposed hypotheses. [Dispatch and replay record, L2324](../FINISH.md#L2324) · [Row 2254 assignment, L2337](../FINISH.md#L2337)

| Item | Row 2241 lines checked | Verdict | Steps re-derived | Inputs relied on and first qualification |
|---|---|---|---|---|
| 1. MIX | 21–24, 38–57 | **HOLDS** | Differentiated the finite sum. Conjugation at the moving identity wall makes each profile even in the source for every fixed far wall. | Slab convention and factor $d/n^3$ in row 2082 L16–29. A generic source retains the signed upper bound. |
| 2. FS | 59–71 | **HOLDS** | Reconstructed the four period doublings, both telescope bounds, the factors 8 and 16, and the decaying bound with denominator 1050. | Row 2080 L57–74, 83–87, checked by 2206 L25–39, 66–90. Choose $J$ large for **both** inequalities at L67. |
| 3. TW | 73–83, 130–132, 139–141 | **HOLDS** | Followed the finite-volume balance to a fixed-parameter kink, checked REG's contradiction, and compared the two bounds at $16D$. Also checked row 1948 (9) at $q=2$. | Cited the contour bounds and Theorem S/COV. Row 1958 L65–75 checks that one limiting pair fails the strict seed at every $a\ge3$. Finite-volume balance itself has no such quantifier. |
| 4. K | 19–34, 85–106, 112–122 | **HOLDS** | Expanded the product, located every label coupling in the window, transferred the bound at the same block and kept the good indices on the original witnesses. | Uses TW and the release's positive asymptotic slope. The formal theorem ends at L97. Its premise on all profiles is conditional. The unrestricted normalization at L104–105 is addressed in item 5. |
| 5. Mixture principle | 103–106, 170–181, 238 | **HOLDS WITH CORRECTION** | A property satisfied by every generating profile and preserved by the mixture holds for a weight that fails the entrance. Checked the source, pin and normalization choices. | Uses TW. L104–105 overextends normalization. L174 requires the sourced decomposition. L175–176 overextends to model-dependent normalizations and separate typical-pin sets. |
| 6. Homogeneous and all-pin scope | 21–34, 99–122, 126–141, 172–189, 193–199, 238 | **FAILS** for the claimed extension to (a) or (b1) alone | Compared the quantifiers over profiles, pins and cutoffs. Exhibited a soft mixture with a stiff profile. | L115–119 correctly leaves (M) open. The blanket reading at L127–128 and the inference at L133–135 drop a needed premise. L104 explicitly says “with profiles.” |
| 7. Necessary susceptibility bound | 25–26, 178–189, 193–197 | **HOLDS** on the fixed-action doubling cubes | Obtained the strict seed from the entrance and summed the bounded-insertion covariance independently of the choice of $f$. | Theorem S and COV with a simple top and dominated insertion kernels, as in row 1917 L135–150 and row 1958 L75. L186–189 adds a claim about what a proof must carry. |
| 8. FU and its two parts | 11–14, 193–211, 238 | **HOLDS WITH CORRECTION** | Checked all four spatial shapes, the period, the factor $2(8+4+2+1)$ and the conversion between one- and two-wall stiffness. | Row 2214 L117–130, 272–275 gives the sufficient test. L206 uses the two-wall citation for a one-wall observable. The required periodic comparison and the neutral estimate are open. |
| 9. Lean | 78–80, 213–227 | **HOLDS** by source inspection | Matched the three declarations to the cleared inequalities and constant identity, including the negated control. Verified the source SHA-256. | Row 2241 L215–227 and the lead's replay record at L2324 of the ledger. A fresh Mini replay was unavailable in this run. |

## The slab and the pressure estimates

**PROVED (1).** Fix the far spatial links to any configuration $z$. For each label assignment, apply a constant $g\in SU(2)$ at every site of the **source** wall and the identity at every other site. This is a Haar change of the incident integrated temporal links. It preserves each individual plaquette half-trace after transforming the boundary data. The transverse source links stay at the identity and $e^{\theta X}$ becomes $e^{\theta\,\mathrm{Ad}_g X}$. Choose $g=i\sigma_1$ for $X=i\sigma_3$, giving $\mathrm{Ad}_g X=-X$. Thus $Z_\sigma(\theta,z)=Z_\sigma(-\theta,z)$ and $g_\sigma=\partial_\theta\log Z_\sigma(0,z)=0$, even for a rough fixed far wall. The argument uses neither time translation nor reflection symmetry of the couplings. At a generic background of the *moving* wall the symmetry need not fix the background.

**PROVED (1, 4).** For fixed positive coefficients and positive $C^2$ component integrals, put $g_\sigma=(\log Z_\sigma)'$. Then $Z'/Z=\bar g$ and $Z''/Z=\sum_\sigma\pi_\sigma(g_\sigma^2-h_\sigma)$ give

$$
 -(\log Z)''=\sum_\sigma\pi_\sigma h_\sigma-
 \sum_\sigma\pi_\sigma(g_\sigma-\bar g)^2,\qquad
 \pi_\sigma=\frac{c_\sigma Z_\sigma}{\sum_\tau c_\tau Z_\tau},
 \quad h_\sigma=-(\log Z_\sigma)'',\quad \bar g=\sum_\sigma\pi_\sigma g_\sigma .
$$

Here all values are taken at the same source and pin. Equality with the average holds exactly when the component scores agree. Multiplying by the positive common factor $d/n^3$ gives the brief's $H$. For the source above it gives an exact average at each $z$, with a posterior $\pi_\sigma(z)$ that can depend on $z$. For other sources it still gives the signed upper bound whenever the same mixture identity holds near the differentiation point. In the flat-wall convention which omits wall plaquettes the expansion in row 2241 L50 is exact. If they are included, each flat wall plaquette contributes $w(1)=1+e^t$. This constant cancels from $H$. A fixed rough far wall can instead be expanded along with the other plaquettes or absorbed into positive, source-independent coefficients. [Slab definition and gauge symmetry, L93–104, 116–123, 133–149](gap-p4-band-carbon.md#L93)

**PROVED from the cited contraction (2).** Use one fixed law on the full untwisted rectangles with counting trace (I1) in every direction, dropping any zero eigenvalues. Write $\Theta(t;\Sigma)=\sum_{\alpha\ge1}(\lambda_\alpha/\lambda_0)^t$, also denoted $S(t;\Sigma)$ in row 1953. On $\Sigma_r=(2N)^r N^{3-r}$ put $G_r(t)=\log(1+\Theta(t;\Sigma_r))$. Each eigenvalue ratio lies in $[0,1]$ and is counted with multiplicity, so $0\le G_r(2N)\le G_r(N)$. Doubling one period cancels the term $t\log\lambda_0(\Sigma_r)$ in the log trace. Doubling the four periods in turn gives exactly

$$
 \sum_{r=0}^3 2^{3-r}G_r(N)\ \le\
 \Phi_2(N)=\sum_{r=0}^3 2^{3-r}[2G_r(N)-G_r(2N)]
 \ \le\ 2\sum_{r=0}^3 2^{3-r}G_r(N).
$$

If $\Theta(N;N^3)\ge\eta>0$ at every $N\ge N_*$, the $r=0$ term alone gives the lower bound $8\log(1+\eta)$ there. At any side the $r=3$ term alone gives $\log(1+S(N;(2N)^3))$. Write $s_j=\Phi_2(2^jD)$ and $d_Q=\Phi_Q/Q^4$. The cited small-defect bound gives $s_{j+1}\le70s_j^2$ from $s_0\le1/100$. Induction gives $s_j\le(1/100)(7/10)^{2^j-1}$. The dyadic pressure telescope gives $d_Q(2^jD)\le s_j/15$ for every integer $Q\ge2$, with $1/15=\sum_{k\ge0}16^{-k-1}$. Taking $Q=2$ gives

$$
 \Phi_2(2^jD)=16d_2(2^jD)\le (16/1050)(7/10)^{2^j}.
$$

Choose $j$ large enough both for $2^jD\ge N_*$ and for this upper bound to be strictly below $8\log(1+\eta)$. This proves FS including an odd starting $D\ge3$. The checked Wilson theorem assumes finite $\beta\ge0$. Its hand proof transfers to the stated isotropic $w$ because every single-axis step uses the same full rectangular counting trace. A projected trace would require a new argument in the crossed directions. [Row 2080, L35–48, 57–74, 83–87](gap-phi-engine-astra62.md#L35) · [Row 2206, L42–61, 66–85, 89–92](cmte-contraction-opus.md#L42) · [Row 2082, L56–60](gap-p4-band-carbon-check-astra62.md#L56)

## The fixed coexistence weight

**CHECKED against rows 1953 and 1958 (3).** First fix any finite real $R\ge2^{512}$ and $y\ge R$. On sufficiently large **even, untwisted periodic** cubes of side $\ell$, balance the mean stiff-label fraction at $1/2$ by choosing $t_\ell$ and

$$
 b_\ell=b(t_\ell),\qquad b(t)=y(1+e^t)/(1+Re^t)\in[y/R,y].
$$

The bounded interval for $t_\ell$ at fixed $R,y$ gives a subsequence with $t_\ell\to t_*$, $b_\ell\to b_*=b(t_*)$. Fix this pair from now on. The two probability bounds on the balanced cubes persist in the following *pressure* argument. Tilting $t_\ell$ by $s$ at fixed $b_\ell$ gives the moment of $e^{6\ell^4 s m}$ for the stiff-label fraction $m$. The event $m\ge3/4$ for $s>0$, or $m\le1/4$ for $s<0$, has probability at least $7/16$. Logarithm and division by $\ell^4$ remove the constant probability cost. The uniform per-site Lipschitz comparison in the two parameters transfers the resulting inequalities to the pressure at fixed $b_*$. Its right derivative at $t_*$ is at least $9/2$ and its left derivative is at most $3/2$. The chessboard and contour estimates producing the event probabilities are cited inputs. [Row 1953, L25–45, 104–159](gap-wpar-astra62.md#L25) · [Row 1958, L62–75](gap-wpar-astra62-check-opus.md#L62)

**PROVED given the cited seed-to-regularity theorem (3).** Since $x=\chi_{1/2}/2$, the exponential series for each Wilson summand consists of tensor powers with nonnegative multiplicities. The dimension-weighted coefficient sum is its finite value at the identity, and positive linear combinations preserve both properties. The transfer on a spatial rectangle is a tensor product of the one-link convolutions, projected by vertex Haar integration and multiplied on both sides by positive spatial half-weights. Its cyclic trace is the full torus integral. The transfer is positive trace class and its pointwise strictly positive kernel has a simple top. Coordinate symmetry supplies every direction. If a single integer $a\ge3$ at the *fixed* pair had $S(a;(2a)^3)<1/5041$, continuity in $t$ at fixed $b_*$ would preserve a strict margin on a neighbourhood. Theorem S and bounded-insertion covariance on its doubling cubes bound $\ell^{-4}\operatorname{Var}(\sum_p h_{b_*,t}(u_p))$ there, where $h_{b,t}\in[0,1]$ is the conditional stiff-label probability. The other term in $\ell^{-4}\partial_t^2\log Z$ is at most $6/4$. The free-box limit is the same along the sides $2^{h+1}a$ for each nearby $t$, including for odd $a$. Uniform quadratic Taylor bounds then force differentiability of that pressure at $t_*$, contradicting the kink. Thus the same $w_{b_*,t_*}$ satisfies the non-strict lower bound on $S$ at **every** integer $a\ge3$. This is the step that removes the even-side and parameter-tuning restrictions of the finite-volume construction. [Row 1953, L130–137, 144–171](gap-wpar-astra62.md#L130) · [Row 1958, L71–75](gap-wpar-astra62-check-opus.md#L71) · [Row 1917, L135–150](gap-middle-fable-check-astra62.md#L135)

**PROVED (3).** The $r=3$ lower bound gives $\Phi_2(a)\ge\log(1+1/5041)\ge1/5042$, using $\int_0^x(1+u)^{-1}du\ge x/(1+x)$. If the entrance held at $D$, the upper bound at $a=16D$ would be strictly below $1/5042$ by the recorded integer comparison. This proves $\Phi_2(D)>1/100$ for every integer $D\ge3$. The $j=3$ comparison fails for this particular upper bound. The other twin in row 1948 has (9) for **all** $q\ge2,N\ge3$, even though its cubic consumer requires $q\ge256$. Taking $q=2$ cancels the factor $1/16$ and gives the same contradiction for its fixed transition weight. Its stiffness does not enter Theorem K. [Row 1948, L400–444](gap-select-astra62.md#L400) · [Row 1952, L131–151](gap-select-astra62-check-opus.md#L131)

**CHECKED numerically, diagnostic only (3).** At the smallest admissible starting side $D=3$, the proposed contraction upper bounds at sides 24 and 48 are respectively $0.000878445867$ and $0.0000506406561$. The comparison value $1/5042$ is $0.000198333994$. There is no directly evaluable small-box pressure for the actual twin in these inputs. They specify $t_*$ as a subsequential limit, and the coupled four-dimensional link integrals at that pair have no supplied finite evaluation. Balancing a small box numerically would evaluate a different action.

As a control on **which sizes** enter, I used the exactly summable rectangular trace $Z(V)=1+2^{-V/81}$, with two slots $1,2^{-|\Sigma|/81}$ for each spatial box. At $D=3$ its $S(3;6^3)=1/256$, and the direct defect $16\log(3/2)-\log(1+2^{-16})$ and the four-term telescope both give $6.48742647106$. At $D=6$ they both give $0.000244138762374$, already below the entrance threshold. A large thermal sum on just the first box would have given the wrong prediction for the second. This control tests the logic of the TW comparison and provides no measurement of $w_{b_*,t_*}$. [Diagnostic script](../ym4d-cmteh-checkmixture/tw_sanity.py) · [Output and resource use](../ym4d-cmteh-checkmixture/tw_sanity.txt)

**CHECKED correction to a supporting source (3).** Row 1952 L139–142 offers a stronger intermediate inequality. The sign at L140 is reversed because in any transverse box $B$, $\sqrt{Z(2N;B)}\ge\lambda_0(B)^N$, so $\log Z(N;B)-\tfrac12\log Z(2N;B)\le\log(1+S(N;B))$. The inequality is strict in the two-slot example above. Row 1948 (9) and row 2241 L82–83 need only $G_3(N)\le\Phi_2(N)$, proved by the four-direction telescope. The stronger comparison contributes no premise to TW. [Row 1952, L139–149](gap-select-astra62-check-opus.md#L139) · [Row 1948, L421–444](gap-select-astra62.md#L421)

## What the mixture actually refutes

**PROVED (4).** Take $R=y=2^{512}$, then choose the fixed pair from TW. This pair can be chosen before the slab, the cutoff, the bound $\epsilon_0$ and the test side $D$. For every slab, distributivity of the product gives the positive coefficient $c_\sigma=e^{t_*|\sigma|}$ for each assignment of its plaquettes to

$$
 \beta_p^\sigma=b_* \quad\text{or}\quad Rb_*,\qquad
 1\le b_*\le R,\qquad Rb_*\le R^2=2^{1024}.
$$

For every $\beta\ge R^2$, each such assignment is among the profiles in (b2). If their common bound is $\epsilon_0$ on this slab, MIX gives $H_w\le\epsilon_0$ there. TW gives $\Phi_2(D;w)>1/100$ independently for every integer $D\ge3$. Only these two-valued profiles are needed. The conclusion concerns the twin's scalar response. No family of arbitrary perturbations of the twin has been tested. [Row 2241, L87–97](cmteg-exit-opus.md#L87) · [Row 1953, L21–43, 123–137, 159–171](gap-wpar-astra62.md#L21)

**CHECKED (4).** Fix the release parameters and strictly increasing witness sequence $K_j$ first. Then fix $r,c,\epsilon_0$ independently of $j$, with admissible integer sides $D_j=rL^{K_j}$ and $N_j=cD_j$. The calibrated $\beta_j=\mathrm{betaAt}(L,M,K_j,g_0)$ obeys $\beta_j/(K_j\log L)\to11/(3\pi^2)>0$, so the window contains $\{b_*,Rb_*\}$ eventually. The hypothesis is **infinitely many $j$ at which every profile satisfies the bound on that same $N_j$**. Removing the finitely many early cutoffs preserves this set. The same $w$ then has small $H$ on all those $N_j$ and fails the entrance at all those $D_j$. Profile-dependent sets of good indices do not establish the hypothesis. Neither an $\epsilon_0$-soft block nor an infinite set of them is exhibited.

The twin is a homogeneous *plaquette weight*. Its head $y=R$ stays fixed while $\beta_j$ varies. In fact (5) gives $Rb(t)/y=1+(R-1)/(1+Re^t)>1$ at finite $t$. Forcing $y=\beta_j$ would put the upper component outside the proposed window. A theorem using the Wilson form or the release calibration as a hypothesis does not apply to this fixed twin. Decreasing per-site pressure with increasing period also gives failure of the cubic consumer threshold on the comparison class. Indeed, $d_q(D)\ge d_2(D)>1/1600$ for $q\ge2$, while $(q-1)/(81q^4)<1/1600$ for $q\ge256$. [Release witness definition, L298–309](../lean/gapchain/GapChain/Stage0.lean#L298) · [Cubic consumer, L169–172, 213–218](../ym4d-term/GapChain/CubicSeed.lean#L169) · [Row 2080, L83–87](gap-phi-engine-astra62.md#L83) · [Row 1948, L433–444](gap-select-astra62.md#L433)

**PROVED (5).** Suppose $P$ holds at the specified block for *every* generating profile, and simultaneous satisfaction by those profiles implies $P(w)$ for their plaquette mixture. Then $w$ is a counterexample to a class-wide $P\Rightarrow$ entrance, since its pressure fails at every side. This statement requires an instance of the premise. Closure under mixing by itself supplies none.

For a curvature bound this covers a fixed source deformation and a fixed pin such that $Z_w(\theta,z)=\sum_\sigma c_\sigma(z)Z_\sigma(\theta,z)$ throughout a neighbourhood, with coefficients independent of $\theta$. This includes common insertions and twists for which the facewise expansion commutes with sourcing. An upper bound on the **signed** curvature $-\partial_\theta^2\log Z$ then passes, with any common positive geometric normalization, and with a supremum over pins if the bound holds for all profiles at all those pins. When coefficients are themselves sourced, MIX applies to $c_\sigma(\theta,z)Z_\sigma(\theta,z)$, whose curvature can differ from the Wilson response. A typical-pin version needs, for example, a common good set of the required probability under the mixture's pin law. A mean bound can also pass if the pin law is the marginal of the same joint label/pin law and the component bounds are in that joint expectation. MIX alone proves no quantile comparison for different good sets. [Row 2241, L38–57, 103–106, 172–176](cmteg-exit-opus.md#L38)

**PROVED counterexamples to the unqualified inferences (5–6).**

- On the exactly integrable $d=n=1$ SU(2) slab, the only moving plaquette has half-trace $\cos\theta$. Hence $H_w=(\log w)'(1)$. For $w_s(x)=e^{s(x-1)}$, take $w=w_1+w_3$. The component curvatures are 1 and 3, while $H_w=2$. At threshold $5/2$ a profile is stiff and the mixture is soft. Even for the **actual** row 1953 twin on this slab, $H_w=y<Rb_*$, so the threshold $y$ gives the same counterexample to the converse in L133–134. These are tests of the averaging inference, independent of small calibrated thresholds and the entrance side restriction. For the claim about “any normalization” at L104–105 and L176, normalize the zero-angle curvature by the magnitude of the curvature at angle $\pi$, which equals $(\log w)'(-1)>0$ here. Every Wilson component has normalized value 1. The mixture has value greater than 1 since $(\log w)''(x)$ is the strictly positive posterior variance of $s$. Thus even a normalization made from another wall response can break the bound. [Single-site slab integral, L129](gap-p4-band-carbon.md#L129) · [Twin head and both label couplings, L123–134](gap-wpar-astra62.md#L123)
- For the typical-pin inference take $m\ge2$ equally likely labels and $m$ equally likely pins $z$, with $Z_\sigma(\theta,z)=\exp[-A{\bf1}_{z=\sigma}\theta^2/2]$. At zero source the label posterior is uniform for every $z$. Each profile has zero curvature on a set of pin probability $1-1/m$. The mixture has curvature $A/m$ at every pin. Choose $A>m\epsilon_0>0$. This is a finite positive-mixture counterexample to that inference from MIX, with even source functions and the same pin distribution in every component. It makes no claim about a particular Wilson pin law.

**CHECKED (6).** There are three distinct implications for steering.

| Induction input actually available | Conclusion for the twin |
|---|---|
| All profiles at the flat far wall, as in (b2) | Its single flat-wall $H$ is small. Wherever this premise is realized, even a class-wide exit that reads only that single number has a counterexample. |
| All profiles at every far-wall pin | Its $H$ is small at every such pin. This gives the analogous conditional obstruction to an all-pin exit. A single homogeneous law at all pins, (b1), does not supply the component premise. |
| A bound at the one homogeneous Wilson coupling, (a), or that law alone at every pin, (b1) | The twin's required small stiffness is undetermined. (M), or just domination of all the contributing flat-wall profiles by the homogeneous value, would suffice for (a). For (b1) one needs a comparison at the relevant pins or an independent bound there. |

At unit height, each of the $n^3$ moving plaquettes costs at most $b$ in the direct negative second derivative, and the score variance is subtracted. This gives the bare ceiling $H\le b$. Sewing the kernel of a time-stationary profile at height $d$ instead gives $H(d,n)-H(kd,n)=(d/n^3)[u_d(\mathbf1)-k\,\mathbb E_P u_d(z)]$, where $u_d(z)=-(\log k_d)''(0,z)$. Only the first slab has a source and $P$ is the cut law for the same profile. Neither estimate compares a mixed profile with a homogeneous endpoint on a physical-size block. Coordinatewise monotonicity would imply endpoint domination. Domination of the contributing profiles alone suffices for K. Even knowing both constant label profiles would omit nonconstant assignments. A Wilson-specific proof could use the fact that $\log w_s$ is affine in $x$, while the nontrivial mixture has strictly positive log curvature. This distinction supplies no exit by itself. It explains why K cannot prescribe an independent running neutral observable for homogeneous Wilson. [Row 2082, L12–31](gap-p4-band-carbon-check-astra62.md#L12) · [Row 2241, L113–119, 130–138](cmteg-exit-opus.md#L113) · [Row 1917, L150–156](gap-middle-fable-check-astra62.md#L150)

## Susceptibility and the proposed exit

**PROVED given Theorem S and COV (7).** Fix the action at which the entrance holds. At $a=16D$, the preceding bounds give

$$
 \log(1+S(a;(2a)^3))\le\Phi_2(a)<1/5042\le\log(1+1/5041).
$$

Choose $0<u<1$ with $5041S(a;(2a)^3)\le u$. On the doubling cube of side $B_h=2^{h+1}a$, Theorem S gives $\sigma_h=S(B_h/2;B_h^3)\le u^{2^h}/5041$, and the first excited eigenvalue ratio is at most $u^{1/a}$. For any measurable real plaquette class function $|f|\le1$, the insertion of $f(U_p)$ into a time layer has kernel bounded in modulus by the positive uninserted kernel. Thus its operator norm is at most $\lambda_0$. Choosing as time an axis that realizes the cyclic sup-distance $s\ge2$ between plaquette basepoints, COV bounds the absolute covariance by $2(1+\sigma_h)u^{(s-1)/a}+5\sigma_h$. For $s\le1$, use the bound 1. There are at most six orientations per basepoint, with $O(s^3)$ basepoints in a shell. The exponential is summable for fixed $a,u$, and $B_h^4\sigma_h$ stays bounded in $h$. Summing over the second plaquette, and then averaging over the $6B_h^4$ choices for the first, proves

$$
  \sup_h\,\sup_{|f|\le1}\frac{\operatorname{Var}_{w,B_h}
        (\sum_p f(U_p))}{6B_h^4}\le C(a,u)<\infty.
$$

The finitely many earlier doublings can be included by a finite bound. The dominated insertions, positive trace and simple top are available for Wilson and the twin. Bare rectangular eigenvalue lists would not by themselves control arbitrary insertions. Continuity in $t$ is needed to turn a strict seed into differentiability near the twin's kink. The bound at a single fixed action only needs the seed and the insertion estimate there. The constant here can depend on the entrance side and seed margin, so the argument supplies no cutoff-independent $C_0$ on the original blocks $N_j$. [Theorem S, L192–203](gap-crux-restate.md#L192) · [COV and its shell sum, L319–349](gap-crux-fp.md#L319) · [Row 1917, L135–150](gap-middle-fable-check-astra62.md#L135) · [Row 1953, L161–171](gap-wpar-astra62.md#L161) · [Row 1958, L75](gap-wpar-astra62-check-opus.md#L75)

**CHECKED scope of (c).** Row 1953 (11) gives $\operatorname{Var}(F)\ge3/16$ for $F=(6\ell^4)^{-1}\sum_p h_{b_\ell,t_\ell}(u_p)$ on the separately balanced cubes. There $\chi(\ell)\ge6\ell^4\operatorname{Var}(F)\ge(9/8)\ell^4$. Row 1953 L213 explicitly distinguishes these actions from the fixed transition action. Neither (11) nor a pressure kink proves this lower bound at $(b_*,t_*)$ on a prescribed sequence of periodic cubes. Thus L180–181 is valid on balanced cubes, while L193–194 has not established that (c) excludes the fixed twin on the blocks of K. Nor does the necessity implication in item 7 run backwards from seed failure to susceptibility divergence. [Row 1953, L203–213](gap-wpar-astra62.md#L203) · [Row 1958, L86–88](gap-wpar-astra62-check-opus.md#L86) · [Row 2241, L178–197](cmteg-exit-opus.md#L178)

**PROVED counterexample to the limit inference.** In the two-state partition sum $Z_V(t)=1+\exp(Vt-\sqrt V)$, the density reading $F$ is 0 or 1. At the balanced parameter $t_V=1/\sqrt V$ its variance is $1/4$. The limiting pressure $V^{-1}\log Z_V(t)\to\max(0,t)$ has a kink at $t_*=0$, yet at $t_*$, $V\operatorname{Var}(F)\le V e^{-\sqrt V}\to0$. This tests only passage from moving parameters to fixed ones. The fixed SU(2) twin's seed failure uses REG instead.

**CHECKED (8).** For an entrance at side $D=rL^{K_j}$, write $\Sigma_i=(2D)^iD^{3-i}$ for $i=0,1,2,3$. The four $\Theta(D;\Sigma_i)$ are at time $D$, with all eight periodic electric-flux sectors, all multiplicities, and the single top contribution removed. If each is at most $1/3000$, the upper telescope and $\log(1+x)\le x$ give

$$
 \Phi_2(D)\le 2\sum_{i=0}^3 2^{3-i}\Theta(D;\Sigma_i)
 \le 2(8+4+2+1)/3000=1/100 .
$$

This is row 2214's **sufficient spectral form** of R-E. R-E itself has a pressure premise. The four boxes in (FU) are correct with $N$ as the entrance side. If the stiffness input is at $N=cD$, taking boxes formed with $N$ proves the entrance at $N$. To get the originally specified $D$, use $c=1$, an admissible fixed relabelling when the physical side is free, or a proved change-of-side comparison. The brief fixes witnesses before asking for infinitely many $j$. Row 2214 also gives a different Offset consumer that can choose witnesses after an infinite set of cutoffs is supplied. [Row 2214, L112–130, 272–275](cmte-pressure-opus.md#L112) · [Cubic consumer, L213–218](../ym4d-term/GapChain/CubicSeed.lean#L213)

**CHECKED charged half (8).** The note's $p_d$ is $p_\partial=1-p_{00}$, the nonsinglet fraction for the two wall rotations at the identity pin. Row 2076 uses opposite **two-wall** angles. Its cube identity is $4H_{\rm 2w}=\sum p_{lm}(c_l+c_m)\ge2p_\partial$, since $l+m$ is even and the least nonzero cost is 2. The cited $p_\partial\le2H_{\rm 2w}$, together with $H_{\rm 1w}=2H_{\rm 2w}$ on the homogeneous reflection-symmetric cube, gives the sharper $p_\partial\le H_{\rm 1w}$. The weaker $p_\partial\le2H_{\rm 1w}$ is true there. L206 needs the conversion to cite it for the brief's $H$. The rectangular two-wall estimate contains $2A/(ST)$, and a general profile need not have equal wall Hessians. The discrete periodic flux sectors are different projections. Even a bound on the variation with a pin of the same slab observable would still need a comparison to the periodic charged trace on the indicated boxes. The cited $\beta<1/6$ result controls a periodic twist ratio through neighbouring-slice backgrounds. [Row 2076, L74–107, 117–138](gap-exit-check-astra62.md#L74) · [Row 2082, L52–56](gap-p4-band-carbon-check-astra62.md#L52) · [Identity L and strong-coupling twist bound, L377–390](gap-crux-fp.md#L377)

**CHECKED neutral half (8).** The variance bound tests correlations with bounded one-plaquette insertions. The full thermal sum counts every excited slot, including neutral states with no overlap with these readings. No upper estimate on the total neutral weight or its multiplicity follows in the cited argument. Removing the wall and controlling the neutral trace are distinct outstanding estimates. [Row 2076, L129–147](gap-exit-check-astra62.md#L129) · [Row 2241, L199–211](cmteg-exit-opus.md#L199)

## Kernel evidence

**CHECKED by source inspection (9).** `LANE/ym4d-cmteg-exit/R2241Twin.lean` has SHA-256 `35ddc34f5f0510d3f651d254be4872b11f85f192d75a417fe60595ed4e29a8e4`, matching L215. The positive numerals infer `Nat`. Each theorem uses plain `decide`, with the three axiom queries at L16–18. The actual declarations are

| Lean line | Declaration | Statement |
|---|---|---|
| 7 | `R2241.twin_J4` | $16\cdot7^{16}\cdot5042<10^{16}\cdot1050$ |
| 9 | `R2241.twin_J3_fails` | $\neg(16\cdot7^8\cdot5042<10^8\cdot1050)$ |
| 12 | `R2241.chain_const` | $1\cdot10\cdot1050=100\cdot7\cdot15$ |

The control is a successfully checked **negation**. The equality clears $(1/100)(10/7)/15=1/1050$. L79's reference to “section 6” should point to §7. [Lean source, L7–18](../ym4d-cmteg-exit/R2241Twin.lean#L7)

**CITED kernel transcript.** Row 2241 records Lean 4.36.0, exit 0, and the following output verbatim. The ledger also records the lead's replay. This run used the source-reading option after the sandbox denied the SSH memory preflight. I obtained no new memory reading or kernel transcript. The kernel evidence covers the three integer facts. The logarithmic inequality, transfer and coexistence arguments, MIX and K are hand mathematics. [Row 2241, L213–227](cmteg-exit-opus.md#L213) · [Lead replay, L2324](../FINISH.md#L2324)

```text
'R2241.twin_J4' does not depend on any axioms
'R2241.twin_J3_fails' does not depend on any axioms
'R2241.chain_const' does not depend on any axioms
```

## First failure and first unproved step

**CHECKED.** No step fails in MIX, FS, TW or the conditional Theorem K at L38–97. Read literally, “any normalization” at L104–105 is the earliest overextension. Common positive box factors do preserve the bound. The first explicit false converse is “exactly at those blocks” at L133–134. One stiff component falsifies the all-profile premise by definition. The mixture's own stiffness can still be small. The extension to homogeneous (a) or (b1) alone at L127–135, L175–176 and L238 has no premise controlling the other profiles. L115–119 correctly flags this issue for (a). The motivation at L28–34 proves neither profile domination nor a sewing identity for the bulk susceptibility.

**CHECKED open obligations.** For a homogeneous-only obstruction, the first missing step is to prove that the fixed twin meets the proposed stiffness bound on the relevant blocks. (M), a weaker comparison limited to the contributing profiles, or a direct stiffness estimate could supply that step. For the stronger proposed exit (c), the first unproved implication inside the note is **(FU)**, the implication from the given $H$ and $\chi$ bounds to the four full untwisted thermal-sum estimates at one fixed physical side on infinitely many of the specified witness cutoffs. Both the charged wall-to-periodic comparison and the neutral excited-state estimate remain open. The volume-uniform consequence in item 7 does not establish that an induction must track $\chi$ as a second input.

RESULT: 1 HOLDS | 2 HOLDS | 3 HOLDS | 4 HOLDS | 5 HOLDS WITH CORRECTION | 6 FAILS | 7 HOLDS | 8 HOLDS WITH CORRECTION | 9 HOLDS | first failing step: L104–105 extends MIX to arbitrary normalizations, and L133–135 infers exclusion from one stiff profile | scope of Theorem K: for beta >= 2^1024 a common bound on every generating Wilson profile at the same block gives the fixed twin small H while Phi_2(D) > 1/100 for all D >= 3. All-pin transfer requires the bound for each profile at every pin. The homogeneous-only Wilson exit remains open. The first unproved step for (c) is (FU).
