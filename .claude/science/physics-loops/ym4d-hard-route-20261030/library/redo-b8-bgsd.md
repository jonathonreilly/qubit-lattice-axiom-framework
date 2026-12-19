gpt-6.2-astra, max (FINISH row 2375), commit `79eb6f2af`, not an audit.

## Repo search

**CHECKED (this run).** There is no target-specific prior note or matching owner in `library/open-registry.md`. The lead's November 8 search covered main and PRs 10114, 10133, 10134 and 10141. I checked its flat-fibre hit on PR 10141 and main's two plaquette SD hits. They address a linear averaging identity, central-plaquette agreement and a different plaquette SDP optimum, respectively. Searching those five refs by the engine's names gave no hit. See `prior/repo-search-2026-11-08.md:21–35,401–421`, `pr/10141:research/ym4d/library/fp1.md:142–168`, `origin/main:research/mass-gap/library/gap-mid-max.md:81–87` and `origin/main:docs/INDUSTRIAL_SDP_BOOTSTRAP_LATTICE_BRACKET_NOTE_2026-05-03.md:32–48`. Unqualified note filenames below are relative to the lane's `library/`.

**CITED.** Row 1835 located freedom in disconnected straight-pin moments. Row 1851 left the calibrated case open. Checks 2023/2024 restrict the width failures to the tested truncations, and check 2022 G1 removes the numerical twin veto. Row 2029 chose W11. Row 1859 supplied the normalized polar kernel. Rows 1918/1919 studied a different eight-strand average with a factor-of-two readout correction and left the SU(2) enclosure open. See `gap-bgsd-sdp-astra62.md:34–42,78–102`, `gap-bgsd-reconcile-opus.md:89–101`, `gap-obscheck-weak-astra62.md:26–32`, `gap-obscheck-openai-a-opus.md:81–105,120–124`, `gap-obscheck-strong-astra62.md:14–24`, `gap-weak-reopen-fable.md:18–30`, `gap-weak-step2-fable.md:49–71`, `gap-middle-agy.md:245–258`, `gap-middle-agy-check-opus.md:200–275` and `test-registry-check.md:41`.

## Outcome (iii)

**PROVED, author only.** The dyadic averaged block below is tree-calibrated with the original impedance subtraction. At $\beta=2$ and **every** $0<s\le6/5$, the true SU(2) decrement satisfies $\Delta y\ge21/80>y/2=1/4$. No sound enclosure can meet the requested window there.

**PROVED, author only.** At $s=\beta$ for each $\beta\in\{2,4,8\}$, the finite SD and reflection-positivity system below admits a moment vector with $\Delta y\ge19\beta/112>y/2$, even with disconnected pins at every displacement and a spatial plaquette SD equation. A further spatial equation excludes this vector. For the true stiff Wilson law the first open step is to decide whether $r=u-sC_\pi$ reaches $2/3$ at $\beta=2$. The force equation below identifies the uncontrolled correlation. The actual U(1) law has sound outer intervals containing zero at 4 and 8. The result leaves stronger spatial SD systems open.

## Block and test fixed before sampling

**CHECKED (definition, this run).** Use the side-eight fine torus, side-four coarse torus, $R=1$ and $s=\beta$. Directions 1, 2, 3 are spatial and 4 is time. For each positively oriented coarse bond let $P_0$ be its straight two-link transporter. For each transverse **spatial** direction use both detours that step out by one fine unit, run two units parallel to the bond and step back. All paths have the same endpoints. Put $M=pP_0+(1-p)\operatorname{mean}P_{\rm detour}$, $W=M/|M|$, with $p=(1+\sqrt{185})/23$. Reverse bonds use inverse transport. Use the real quaternion scalar part for SU(2), and the real part of the phase for U(1). This choice preserves spatial signed permutations and gives the time reflection cut used below.

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, give the quaternion kernel and site-cut factorization in their outline at 2775–2794 and 2811–2818. Their transported logarithmic average is at 7957–7987. A4 at 3898–3906 requires additional control to transfer between averages. Their complete account I at 786–801 and 828–842 uses an odd block and an off-chart extension of Tadeusz Bałaban's map. These inputs were located through `sa-index/chunk-03.md`, `chunk-04.md`, `chunk-07.md` and `obligations.md`, and checked in the two sources at `31a47c543775`.

**ARGUED (GUIDE criterion fixed in advance).** Record the one-pin mean $u$, the variance per coarse site $C_\pi$ of the full alternating transverse pin sum, and $r=u-sC_\pi$. Use $y'=sr/[16(1-r)]$, $y=\beta/4$. At $s=\beta$, $r<2/3$ puts the decrement above $y/2$. The value $r=4/5$ gives zero decrement in the U(1) comparison. Compute hot and cold starts, batch scatter and the longitudinal SD residual. The estimates serve only as guides.

**CHECKED (GUIDE only, this run).** Each entry is the pair of hot/cold estimates on the same block. The transverse variance includes all pairs, including different time slices. For each coupling and group the two independent chains used 360 discarded sweeps and 16 batches of 48 sweeps. Each third sweep proposed a Wilson overrelaxation. The others proposed the one-link Wilson heat bath. Both used the floating-point change in the polar pin term for acceptance. All spatial permutations and all colour components were averaged. The longitudinal check is $u-sC_{\parallel}=0$, from coarse gauge invariance. Each of the ten chain-mean residuals was within two batch standard errors of zero. These errors do not bound equilibration bias.

| Group | $\beta$ | $u$, hot / cold | $C_\pi$, hot / cold | $r$, hot / cold | $\Delta y$, hot / cold | $y/2$ |
|---|---:|---:|---:|---:|---:|---:|
| SU(2) | 2 | .5203 / .5164 | .2005 / .2002 | .1194 / .1161 | .4831 / .4836 | .25 |
| SU(2) | 4 | .8486 / .8484 | .0611 / .0594 | .6044 / .6106 | .6181 / .6079 | .5 |
| SU(2) | 8 | .9293 / .9294 | .0278 / .0275 | .7068 / .7094 | .7947 / .7793 | 1 |
| U(1) | 4 | .9532 / .9530 | .0484 / .0492 | .7598 / .7562 | .2093 / .2247 | — |
| U(1) | 8 | .9771 / .9771 | .0243 / .0257 | .7825 / .7712 | .2015 / .3146 | — |

**ARGUED.** At $\beta=2$ even the measured one-pin mean is below the necessary $2/3$. At $\beta=4$ it is the subtraction of the two-pin variance that takes the guide below $2/3$. This suggests distinct inexpensive targets for an exact certificate. The U(1) interval below follows from SD.

## Calibration and the two-pin observable

**PROVED (hand).** Each term in $M$ is a unit quaternion with the endpoint gauge transformation of $P_0$. The reverse triangle inequality gives $1\ge |M|\ge 2p-1>1/4$, since $p$ is the positive root of $23p^2-2p-8=0$ between $5/8$ and $2/3$. Thus $W$ is smooth on the entire fine configuration space and the Haar integral over $V$ of $\exp(s\,c(V^*W))$ is the same $z(s)$ for every $U$. Here $c$ is the normalized real trace. Time reflection about an even fine time slice reverses temporal paths and preserves the detour weights. With the opposite cut four fine units away, every plaquette and pin term lies in a closed half or in the boundary. Conditional on the spatial boundary links the two reflected half-integrals factor. The time-site reflection form is an integral of absolute squares. Only these proved mirrors enter the test.

**PROVED (full quadratic minimum).** Write $Q=dW|_I$, the weighted sum of oriented path rows, and $b_{z,\mu}=(-1)^{z_1}\mathbf1_{\mu=2}$. Use counting inner products on both tori, $N=4^4$. Put $J=Q^*b$. The starting and ending detours cancel in $J$ after a coarse translation along direction 2. The current is entirely in direction 2, constant in $x_2$, mean zero and divergence free. Thus the inverse $H^+$ of $H=d^*d$ on this current is the scalar inverse Laplacian, colour by colour. The only fine momenta are $k_1=\pm\pi/2,\ k_2=0,\ k_3,k_4\in\{0,\pi\}$. Write $j=\mathbf1_{k_3=\pi}+\mathbf1_{k_4=\pi}$. The eigenvalue is $2(1+2j)$. The direction-2 path gives Fourier amplitude $2N F$ for the unnormalized transform, where $F=p+(1-p)(\cos k_1+\cos k_3)/2$. The side-eight fine volume is $16N$. Parseval therefore gives

$$
4G=4\langle J,H^+J\rangle/N
=\tfrac43[(1+p)/2]^2+\tfrac8{15}[(3p-1)/2]^2
=(23p^2-2p+7)/15=1.
$$

For $a=H^+J$, every other component of $Qa$ vanishes. The straight segment there sees no direction-2 field, and the two opposite direction-2 detours cancel because $a$ is independent of $x_2$. The active component has the single coarse mode $b$, so $Qa=Gb$. For unit source, the full fine quadratic functional is $\tfrac12\beta\langle A,HA\rangle+\tfrac12s\|QA-b\|^2$. Its gradient vanishes at $A=s\,a/(\beta+sG)$. It is a sum of positive semidefinite quadratics, so this solves the minimization even with gauge null vectors present. Its minimized stiffness is $D_{\rm tree}=s\beta/(\beta+s/4)$. The original subtraction gives $y'_{\rm tree}=\beta/4$ in **both** groups. The scalar ansatz alone would only have given a trial energy.

**PROVED (finite response).** Use $H_0=\beta\sum_{p_f}c(U_{p_f})+s\sum_{e_c}c(W_{e_c})$ for the flat log density. For one Cartan component $v_z$ of $W_{z,2}$, set $t_z=(-1)^{z_1}$, $X=\sum t_zv_z$, $u=E c(W_{0,2})$ and $C_\pi=E X^2/N=\sum_z t_z E[v_0v_z]$. Conjugation gives $E X=0$ (complex conjugation in U(1)). For $V_{z,2}=\exp(t_z\theta T/4)$, differentiate the finite integral twice. Sixteen times the second derivative of $-N^{-1}\log[Z(\theta)/Z(0)]$ is $D=s u-s^2 C_\pi$, so $r=D/s$. This includes pairs whose fine-path supports are disjoint. At $s=\beta$ a passing interval in $r$, say $[l,h]$, must satisfy

$$
 2/3\le l\le h\le(500\beta-64)/(625\beta-64),\qquad
 \frac{\beta(h-l)}{16(1-l)(1-h)}<8/125 .
$$

The comparison below violates the lower endpoint. The one-spin SD bound proves the inverse denominator is positive.

## A physical exclusion at moderate pin strength

**PROVED (two-site moment bound).** This part uses the true pinned law. Average the gauge-invariant fine Wilson law over gauge transformations $g_x$ at the coarse endpoints before applying the pins. Conditionally on the fine links, the endpoint spins have weight proportional to $\exp(s\sum_{xy}c(g_x W_{xy}g_y^{-1}))$. The fine marginal in this representation is tilted by the spin partition function. The following estimates hold pointwise in the base fine field, so require no bound on that marginal. On one parity sublattice, conditionally on the opposite parity, the spins are independent. Each is a unit vector on $S^3$ with density proportional to $\exp(k x_0)$ in a suitable frame, $0\le k\le8s$. Its mean has length $m(k)\ge0$ (pair opposite signs), directed along that frame. Spherical integration by parts on $x_0$, using $-\Delta x_0=3x_0$ and $|\nabla x_0|^2=1-x_0^2$, gives $3m(k)=kE(1-x_0^2)\le8s(1-m(k)^2)$.

Take a common upper bound $m$ for these lengths. At an even site the six spatial incident terms have sum $g_x\cdot F_x$, where $F_x$ sums six orthogonal images of its odd neighbours. Integrating the even spin gives at most $m E|F_x|$. Conditioning instead on the even sublattice, the six odd sites are distinct on side four. The two-neighbour terms of $E|F_x|^2$ are bounded above by $m^2$ by conditional independence, so $E|F_x|^2\le6+30m^2$. Count each spatial edge at its even endpoint. Spatial permutation symmetry and Cauchy–Schwarz give

$$
 r\le u\le m\sqrt{(1+5m^2)/6}.
$$

For $s\le1$, $m=5/6$ suffices, hence $r\le13/18$ and $y'\le13/80$. For $s\le6/5$, $m=6/7$ suffices, hence $r\le19/25$ and $y'\le19/80$. The decreasing right side of the one-spin inequality justifies testing each rational endpoint. Thus at $\beta=2$ the true $\Delta y$ is at least $21/80>1/4=y/2$ for **every** $0<s\le6/5$, and at least $27/80$ when $s\le1$. In particular the three-coupling prescription $s=\beta/2$ cannot pass B8 at any truncation. This is independent of the Monte Carlo runs. It uses the group, the coarse graph, endpoint covariance, equal spatial means and the stated calibration/readout. It does not reach $s=\beta=2$.

**PROVED (U(1) outer intervals).** On $S^1$ the same one-spin SD identity has coefficient one. For each conditional mean length $m=m(k)$, the identity gives $n m\le8s(1-m^2)\le16s(1-m)$, with $n=1$ for U(1) and $n=3$ for SU(2). One endpoint integration gives $r\le u\le16s/(n+16s)<1$. Monotonicity of $sr/[16(1-r)]$, whose infimum for $r<1$ is $-s/16$, gives the sound outer interval $[y-s^2/n,\ y+s/16]$. For U(1) at $s=\beta=4,8$ these are $[-15,5/4]$ and $[-62,5/2]$. Both contain zero. They establish neither zero true flow nor feasibility of zero as an optimizer of a stronger SDP.

## A finite spatial and temporal SD test at $s=\beta$

**CHECKED (specification, this run).** Moment coordinates are real expectations of the following functions and of the entries generated by these finite rows. The Gram list consists of 1, all four components of each coarse pin, all products of two such components at arbitrary displacements, and each normalized fine plaquette trace. In U(1) use its two components. Impose the ordinary Gram matrix and its time-site reflected matrices on the members supported in a closed half, all coarse translations, spatial signed permutations, trace and pointwise identities on the listed functions, and normalization. For every test $f$ in this list use first-order endpoint gauge SD at every coarse site. Also impose fine-link SD with the **full** score $D_\ell H_0$, at every temporal link and every spatial link at odd fine time, for each of these tests and their first derivatives on that link. Thus disconnected two-pin terms are present both in the SDP and in the objective. For example, if $B_{xe}$ is $+1$ at the start and $-1$ at the end, endpoint SD gives $s\sum_e B_{xe}E[v_ev_f]=B_{xf}E[c(W_f)]$ for any distant $f$, with the same Cartan component throughout. Include the following even-time spatial rows as well.

Fix an oriented coarse spatial plaquette with a distinguished bond $c$, and put $f=c(W_\square)$, using $c(\cdot)$ for normalized trace. Choose the third spatial axis $\rho$, transverse to the plaquette. Take as $\ell$ the first parallel fine link on the $+\rho$ detour of the distinguished bond, transporting orientations as necessary. Among the four bonds of the plaquette, $\ell$ occurs just in that detour. Its other spatial pin is the parallel bond one coarse step away in direction $\rho$, on that bond's $-\rho$ detour. It cannot be an endpoint connector, since neither endpoint of $\ell$ is a coarse site. Include translates, signed spatial permutations and all choices of distinguished side. Write $P$ for the affected path, $q=(1-p)/4$, $\kappa=q/|M_c|$, $d=\langle P,W_c\rangle$. For the three orthonormal left Haar derivatives of this fine link put

$$
 J_c=\sum_a |D_a W_c|^2=\kappa^2(2+d^2)>0,\qquad
 L_e^J f=\frac{\Delta_e f+\langle\nabla_e H_0-\nabla_e\log J_c,\nabla_e f\rangle}{J_c}.
$$

Indeed the three $D_aP$ are an orthonormal basis of $P^\perp$ in $\mathbb R^4$, and $D_aW_c=\kappa\,\mathrm{proj}_{W_c^\perp}D_aP$. The sum of the squared projected lengths is $2+d^2$. **Impose $E L_e^J f=0$**. This is spatial Wilson SD, obtained by integrating the divergence of $e^{H_0}\nabla_e f/J_c$. Its score contains the six adjacent fine Wilson plaquettes and the two affected pins. Use the same positive coefficient $J_c=\kappa^2(2+d^2)$ in the U(1) test. Its interpretation as the squared Jacobian above is specific to SU(2).

**PROVED (a feasible comparison).** On each coarse spatial time slice require every spatial plaquette holonomy to be $\eta I$, and every straight spatial winding of length four to be $-I$, with one common $\eta=+1$ or $-1$. The sign fields exist. At spatial site $x$ let the positive bond in direction $i$ carry the seam sign $(-1)^{\mathbf1_{x_i=3}}$. For $\eta=-1$, also multiply by $(-1)^{\sum_{j<i}x_j}$. Opposite parallel edges of the square cancel the seams and each winding crosses one. This is the fully frustrated layer of Fable's Proposition FF with the side-four seam choice of the later check. Their result concerns the adjacency of a fixed layer. Here the layer supplies a positive moment vector for the specified **fine pinned** equations. [Proposition FF, lines 153–161](gap-dia-fable.md#41-proposition-ff-the-fully-frustrated-layer-proved), [side-four check, line 127](gap-obscheck-medium-astra62.md#layer-and-time-decay-arguments).

These configurations lift through this particular averaged block. Put the prescribed centre sign on the first fine link of each spatial straight path, and $I$ on all other links. These first links are distinct. Every detour is centre-valued. The straight weight exceeds one half, so its sign is exactly the sign of the polar part. Thus both joint constraints have nonempty zero sets. To obtain a probability law, subtract $K F_\eta$ from $H_0$, where $F_\eta$ sums $1-\eta c(W_\square)$ and $1+c(W_{\rm wind})$ over all the indicated slices, faces and windings. For each $K>0$ this is a positive fine-link measure. Every neighbourhood of a zero of $F_\eta$ has positive original measure. Comparing the integral on $F_\eta\ge\epsilon$ with that on $F_\eta<\epsilon/2$ bounds the first probability by a constant times $\exp(-K\epsilon/2)$. Compactness gives a limiting measure $\nu_\eta$ supported on the requested holonomies.

$F_\eta$ is coarse-gauge invariant and depends only on even-time **spatial** links. Thus all endpoint identities and all the temporal and odd-time spatial fine-link identities above hold unaltered, including those tested against separated pins. The extra factors live on individual time slices and have the same site-reflection factorization as the original weight. Gram, RP and the stated symmetries survive the limit for the continuous functions in the test. For the even-time spatial row the trace of the plaquette is the height function of $W_c$ relative to a unit quaternion fixed as $\ell$ varies. At a centre value $f=\eta$, $\nabla_e f=0$ and $\Delta_e f=-\eta J_c$, by differentiating $|W_c|^2=1$ twice. Hence $L_e^J f=-\eta$ pointwise there. The equal mixture $\nu=(\nu_-+\nu_+)/2$ meets the spatial row **exactly**, including its Wilson score. This last assertion is an equality for those particular tests. The deformation changes the Wilson law.

**PROVED (location failure).** For any supported configuration let $T_i$ be the forward spatial shift with parallel transport by $W_i$ on a coarse time slice. It is unitary. The winding gives $T_i^4=-I$, hence $(T_i+T_i^*)^2=2I$. For $\eta=-1$ distinct shifts anticommute, also with their inverses, by the plaquette condition. The square of $A=\sum_{i=1}^3(T_i+T_i^*)$ is then $6I$. For $\eta=+1$ the triangle inequality gives $\|A\|\le3\sqrt2$. On a constant unit spinor the normalized real Rayleigh quotient of $A$ is six times the mean spatial bond trace, since $W+W^*=2c(W)I$. Spatial symmetry makes that mean equal to $u$ after expectation. Thus

$$
 r_\nu\le u_\nu\le\tfrac12(1/\sqrt6+1/\sqrt2)
 \le\tfrac12(5/12+17/24)=9/16.
$$

The two-pin term in this bound is the actual nonnegative $E_\nu X^2/N$. At $s=\beta$ this is $\Delta y_\nu\ge19\beta/112>\beta/8$ at each coupling. The listed relaxation cannot locate its entire range in the requested window at **any** width. If a separate valid constraint $r\ge0$ is supplied, the same location test fails whenever that intersection is nonempty. Join the exhibited point to any point in the intersection and stop at zero if necessary. This argument concerns the one tested mode. Additional fine spatial identities or additional proved RP planes can change the feasible set.

## What the next spatial equations do

**PROVED (the square test removes the comparison).** Keep the same spatial plaquette and fine link. Integration of $\operatorname{div}_e(e^{H_0} f\nabla_e f/J_c)$ gives

$$
 E\{|\nabla_e f|^2/J_c+f L_e^J f\}=0.
$$

The integrand is $-1$ on **both** supports of $\nu$, so this additional Wilson SD row excludes the exhibited vector. In the true law it even supplies a strictly positive lower bound on $E(1-f^2)$. Here are explicit constants, also used in the two-pin equation below. Write $v=\langle W_c,b\rangle$ for any fixed unit quaternion $b$ with respect to the moving link. This covers the plaquette trace and a pin component. Put $L_e^J v=-v+B_e(v)$. Then

$$
 |B_e(v)|\le B\sqrt{1-v^2},\qquad |\nabla_e v|^2/J_c\le(1-v^2)/2,\qquad
 B=39+36\beta+6s .
$$

To verify it, $1/12\le\kappa\le3/8$. Project $\Delta_e W_c$ onto the tangent space of $W_c$. From $M_c=|M_c|W_c$ and $\Delta_e M_c=-3qP$ its norm is at most $3\kappa+6\kappa^2$. Its normal component is $-J_c W_c$. The operator norm of $D_eW_c$ is at most $\kappa$. Also $|\nabla\log |M_c||\le\kappa$, $|\nabla d|\le1+\kappa$, hence $|\nabla\log J_c|\le1+3\kappa\le3$. The six fine Wilson plaquettes each contribute at most $\beta$ to the score norm. The two affected pins give at most $2s(3/8)\le s$. Dividing by $J_c\ge2\kappa^2$ bounds the tangential Laplacian by 21 and the remaining score contribution by $6(6\beta+s+3)$, before pairing with the tangent projection of $b$. This proves the displayed bounds. With $v=f$ and $w=E(1-f^2)$, the square row now yields $1\le3w/2+B\sqrt w$, hence $w\ge(B+2)^{-2}$. This positive floor is for a local coarse plaquette. It gives no signed value for the alternating transverse pin sum.

**PROVED (a spatial SD row that reads the disconnected term directly).** For each active direction-2 bond $c=(z,2)$, take $e$ on its first parallel link in the $+3$ detour. The other affected pin is $c'=(z+\hat3,2)$. Their signs $t_z$ agree. Use the actual even-time fine-link test $X\nabla_e v_c/J_c$, with $X$ the entire alternating sum. Applying SD and averaging the signed equations gives

$$
 C_\pi=A+M_{\rm force},\quad
 A=\frac1N\sum_z E\frac{\langle\nabla_e v_c,\nabla_e v_c+\nabla_e v_{c'}\rangle}{J_c},\qquad
 M_{\rm force}=\frac1N\sum_z t_z E[X B_e(v_c)] .
$$

In particular the Wilson score must be correlated with a sum over the **whole box**. Estimating only two adjacent pins loses this term. With $\kappa_{c'}/\kappa_c\le4$ the above derivative bounds give $|A|\le5/2$ and $M_{\rm force}^2\le N B^2 C_\pi$ by Cauchy–Schwarz. These norm estimates lose all resolution on $C_\pi$. For any $0\le C_\pi\le N$, assigning $A=0,\ M_{\rm force}=C_\pi$ meets the scalar equation, the interval bound and its $2\times2$ Gram bound. This is a witness for the **projected** constraints only. We do not have a joint witness after adding the square row and the unprojected spatial pin-force moments.

**CHECKED (force measurement, GUIDE only, this run).** A separate run differentiated the affected transported path and the nearby six-plaquette Wilson score in the actual sampler. The estimates below average the three colour components and the six ordered spatial profiles. Each chain had an independent seed, 400 warm-up sweeps and 16 batches of 48 more. The last column is one estimated standard error for $C_\pi-A-M_{\rm force}$ across batches. The cancellation is sizeable even at $\beta=2$.

| $\beta$ | Start | $C_\pi$ | $A$ | $M_{\rm force}$ | Residual | Batch SE |
|---:|---|---:|---:|---:|---:|---:|
| 2 | hot | .2082 | .3222 | −.1646 | .0506 | .0382 |
| 2 | cold | .2031 | .3214 | −.1277 | .0094 | .0227 |
| 4 | hot | .0610 | .5152 | −.4795 | .0253 | .0294 |
| 4 | cold | .0603 | .5145 | −.4074 | −.0468 | .0294 |
| 8 | hot | .0268 | .5918 | −.5180 | −.0470 | .0266 |
| 8 | cold | .0272 | .5915 | −.5274 | −.0369 | .0387 |

**ARGUED (first open step at stiff pinning).** Already at $\beta=s=2$ one needs a sound one-sided bound deciding $u-2(A+M_{\rm force})$ against $2/3$. For a refutation at this strength an upper bound below $2/3$ suffices, and $u<2/3$ alone would suffice. For a passing enclosure one first needs the opposite lower bound, then the upper endpoint and width given above. The available bounds leave both possibilities open. We have tested gauge SD, time-site RP, spatial Wilson SD and the norm relaxation of the spatial two-pin SD. The last relaxation loses precisely the sign and size of the mixed correlation. The guide is consistent with a failed physical window, but cannot supply this missing inequality.

## Consequence for the weak side

**CITED / ARGUED.** A finite bare-action step on this side-eight torus supplies no return on the calibrated trajectory. An iterated version needs the blocked action, including its non-Wilson terms, to re-enter a class on which the same coupling and signed estimate apply uniformly. To reach the seed it must also transport that class to a bound on the centre-neutral purity $Z_+(2t)/Z_+(t)^2\ge457/625$, with $n=\ell L^K$, $t=n/512$, one admissible calibration and fixed $1024\mid\ell$, on the prescribed cubes for infinitely many cutoffs $K$. Direct transport from the stiffness data to this purity would also suffice. Keeping the total mass of a block integral does not bound this ratio. Neither return nor transport is supplied here. The recorded weak floor $y_F>2^{2800}$ uses the ledger's bare-$\beta$ convention. The finite test above uses $y=\beta/4$. See `gap-weak-step2-fable.md:129–138`, `gap-weak-reopen-fable.md:18–30`, `gap-k2-tool-design-fable.md:100–120` and `gap-band-ledger-opus.md:187–202`.

## Replay and scope

**CHECKED by this run.** The local Lean 4.36.0 kernel, build `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, accepted every theorem in the source below with plain `decide`, using only `Init`. The final run used `~/.elan/bin/lean -j1 -M 4000 B8.lean` with 73 percent free memory at launch. It checked the alias coefficients, the complete fine-cell Hessian equations, both coarse readout values in the period cell (all four components), the two sign fields on every spatial face/winding, the fine-link incidence on the full torus, and the rational endpoint and score constants. In the direct stencil test `field` is $240H^+Q^*b$, `row` is $12Q$, and the indeterminate `z` represents $p$. The Hessian residual is affine in $p$ and vanishes at 0 and 1. The readout residual is quadratic and its coefficients are a multiple of $23p^2-2p-8$. Periodicity extends the $4\times2\times2\times2$ cell to the side-eight torus. This second calculation constructs the curl Hessian, straight paths and signed detours directly. No optimizer, generated moment vector or sampled number enters any theorem. The Haar, SD, RP and compactness arguments are written proofs by the author. A cross-provider check is outstanding.

Verbatim `#print axioms` output from the final kernel run follows.

```text
'B8.aliasSum' does not depend on any axioms
'B8.polarBracket' does not depend on any axioms
'B8.fluxFields' depends on axioms: [propext, Classical.choice, Quot.sound]
'B8.shiftCaps' does not depend on any axioms
'B8.objective' does not depend on any axioms
'B8.twoStar' does not depend on any axioms
'B8.strengthWindow' does not depend on any axioms
'B8.twinBrackets' does not depend on any axioms
'B8.fluxJetConstants' does not depend on any axioms
'B8.Tree.stationarity' depends on axioms: [propext, Classical.choice, Quot.sound]
'B8.Tree.calibration' depends on axioms: [propext, Classical.choice, Quot.sound]
'B8.Touch.privateLink' does not depend on any axioms
'B8.residuals' does not depend on any axioms
```

The local replay source and log are in `/Volumes/SANDISK SSD/lean-replay/r2375/`. The source SHA-256 is `348c2ff4b7c907ae8adda74d961f40f9c7d8671ba2cba7db38dfb23b6d35147b`. The two C++ guides, per-chain CSVs, and `summary.log` and `force_summary.log` are in `/tmp/sa-redo-b8-bgsd.11KzO7/`. The sampler and direct-force source hashes are `fe6cd7f2c161a8692f458264c37bedf328c5ecaef20641440569b8055545140b` and `35b82ae99c73c708daebf9e782360a2d95e278c52e9583ca79e64a79c6a9be15`. Quantities in the two sampling tables are floating-point guides.

<details>
<summary>Complete Lean replay source</summary>

```lean
import Init

namespace B8
-- Exact fractions. The comparisons also check that both denominators are positive.
structure Fr where
  n : Int
  d : Int
instance (n : Nat) : OfNat Fr n := ⟨⟨n,1⟩⟩
instance : Neg Fr := ⟨fun x => ⟨-x.n,x.d⟩⟩
instance : Add Fr := ⟨fun x y => ⟨x.n*y.d+y.n*x.d,x.d*y.d⟩⟩
instance : Sub Fr := ⟨fun x y => x + -y⟩
instance : Mul Fr := ⟨fun x y => ⟨x.n*y.n,x.d*y.d⟩⟩
instance : Div Fr := ⟨fun x y => ⟨x.n*y.d,x.d*y.n⟩⟩
def eqQ (x y : Fr) : Prop := 0 < x.d ∧ 0 < y.d ∧ x.n*y.d = y.n*x.d
def ltQ (x y : Fr) : Prop := 0 < x.d ∧ 0 < y.d ∧ x.n*y.d < y.n*x.d
instance (x y : Fr) : Decidable (eqQ x y) := inferInstanceAs (Decidable (_ ∧ _ ∧ _))
instance (x y : Fr) : Decidable (ltQ x y) := inferInstanceAs (Decidable (_ ∧ _ ∧ _))
local infix:50 " ≃ " => eqQ
local infix:50 " ≺ " => ltQ
def sq (x : Fr) := x*x
-- Coefficients of 60 times 4G, from each of the four spectator aliases.
def piece (b c : Bool) : Int × Int × Int :=
  let j : Nat := (if b then 1 else 0) + (if c then 1 else 0)
  let w : Int := 15 / (1+2*(j:Int))
  let a : Int := if b then -1 else 1
  let k : Int := if b then 3 else 1
  (w*a*a,2*w*a*k,w*k*k)
def plus (x y : Int × Int × Int) :=
  (x.1+y.1,x.2.1+y.2.1,x.2.2+y.2.2)
theorem aliasSum : plus (plus (piece false false) (piece false true))
    (plus (piece true false) (piece true true)) =
    (60 + 4*(-8),4*(-2),4*23) := by decide
#print axioms aliasSum

def poly (x : Fr) := 23*sq x-2*x-8
theorem polarBracket : poly (5/8) ≺ 0 ∧ 0 ≺ poly (2/3) ∧
    1/4 ≃ 2*(5/8)-1 ∧ 1/12 ≃ (1-2/3)/4 ∧ (1-5/8)/4 ≃ 3/32 := by decide
#print axioms polarBracket

-- On the spatial coarse torus use n = x + 4*y + 16*z.
def coord (n i : Nat) := (n / 4^i) % 4
def step (n i : Nat) :=
  if coord n i == 3 then n - 3*4^i else n + 4^i
def sign (ff : Bool) (n i : Nat) : Int :=
  let before := ((List.range i).map (coord n)).sum
  let e := (if ff then before else 0) + (if coord n i == 3 then 1 else 0)
  if e % 2 == 0 then 1 else -1
def face (ff : Bool) (n i j : Nat) :=
  sign ff n i * sign ff (step n i) j * sign ff (step n j) i * sign ff n j
def wind (ff : Bool) (n i : Nat) :=
  let m := step n i
  let k := step m i
  sign ff n i * sign ff m i * sign ff k i * sign ff (step k i) i
def torusOK (ff : Bool) : Bool :=
  (List.range 64).all fun n => (List.range 3).all fun i =>
    wind ff n i == -1 && (List.range 3).all fun j =>
      i == j || face ff n i j == (if ff then -1 else 1)
set_option maxRecDepth 16000 in
theorem fluxFields : torusOK false = true ∧ torusOK true = true := by decide
#print axioms fluxFields

theorem shiftCaps : 1/6 ≺ sq (5/12) ∧ 1/2 ≺ sq (17/24) ∧
    (5/12+17/24)/2 ≃ 9/16 ∧ 9/16 ≺ 2/3 := by decide
#print axioms shiftCaps

def yp (s r : Fr) := s*r/(16*(1-r))
theorem objective : ([2,4,8] : List Fr).all (fun b =>
    decide (yp b (2/3) ≃ b/8 ∧ yp b (4/5) ≃ b/4 ∧
            b/4 - yp b (9/16) ≃ 19*b/112 ∧ b/8 ≺ 19*b/112 ∧
            b/4 - yp b ((500*b-64)/(625*b-64)) ≃ 4/125)) = true := by decide
#print axioms objective

theorem twoStar : 8*(1-sq (5/6)) ≺ 3*(5/6) ∧
    sq (5/6)*(1+5*sq (5/6))/6 ≺ sq (13/18) ∧
    (48/5)*(1-sq (6/7)) ≺ 3*(6/7) ∧
    sq (6/7)*(1+5*sq (6/7))/6 ≺ sq (19/25) := by decide
#print axioms twoStar

theorem strengthWindow : 1/2-yp 1 (13/18) ≃ 27/80 ∧
    1/2-yp (6/5) (19/25) ≃ 21/80 ∧ 1/4 ≺ 21/80 ∧ 1/4 ≺ 27/80 := by decide
#print axioms strengthWindow

theorem twinBrackets : 4/4-sq 4 ≃ -15 ∧ 4/4+4/16 ≃ 5/4 ∧
    8/4-sq 8 ≃ -62 ∧ 8/4+8/16 ≃ 5/2 := by decide
#print axioms twinBrackets

theorem fluxJetConstants : (3/32)/(1/4) ≃ 3/8 ∧ (1/12)*12 ≃ 1 ∧
    3/(2*(1/12))+3 ≃ 21 ∧ 1+3*(3/8) ≺ 3 ∧ 2*(3/8) ≺ 1 ∧
    1/(2*(1/12)) ≃ 6 ∧
    ([2,4,8] : List Fr).all (fun b => decide (21+6*(6*b+b+3) ≃ 39+42*b)) = true := by decide
#print axioms fluxJetConstants
-- Independent stencil replay. The fine period cell is 4 by 2 by 2 by 2.
namespace Tree
def stride (i : Nat) := if i == 0 then 1 else 2^(i+1)
def size (i : Nat) := if i == 0 then 4 else 2
def digit (x i : Nat) := (x/stride i)%size i
def mv (x i : Nat) (pos : Bool) :=
  let h := stride i
  let k := size i
  if pos then (if digit x i+1 == k then x-(k-1)*h else x+h)
  else (if digit x i == 0 then x+(k-1)*h else x-h)
abbrev Cochain := Nat → Nat → Int
def bond (f : Cochain) (x i : Nat) (pos : Bool) :=
  if pos then f x i else -(f (mv x i false) i)
def straight (f : Cochain) (x m : Nat) := f x m + f (mv x m true) m
def detour (f : Cochain) (x m n : Nat) (pos : Bool) :=
  let y := mv (mv x m true) m true
  bond f x n pos + straight f (mv x n pos) m - bond f y n pos
def row (z : Int) (f : Cochain) (x m : Nat) : Int :=
  12*z*straight f x m + (if m == 3 then 2 else 3)*(1-z)*
    ((List.range 3).map fun n =>
      if n == m then 0 else detour f x m n true + detour f x m n false).sum
def alt (n : Nat) : Int := if n%2 == 0 then 1 else -1
def field (z : Int) (x m : Nat) : Int :=
  if m != 1 || digit x 0 % 2 == 1 then 0 else
    alt (digit x 0 / 2) * ((List.range 4).map fun i =>
      let b : Nat := i%2
      let c : Nat := i/2
      let w : Int := 15/(1+2*Int.ofNat (b+c))
      w * (if b == 0 then 1+z else -1+3*z) * alt (b*digit x 2+c*digit x 3)).sum
def curl (f : Cochain) (x m n : Nat) :=
  f x m + f (mv x m true) n - f (mv x n true) m - f x n
def hess (f : Cochain) (x m : Nat) :=
  ((List.range 4).map fun n => curl f x m n - curl f (mv x n false) m n).sum
def divergenceOK (z : Int) (x m : Nat) : Bool :=
  let unit : Cochain := fun y i => if y == x && i == m then 1 else 0
  hess (field z) x m == 20*(row z unit 0 1 - row z unit 2 1)
def readoutOK (x m : Nat) : Bool :=
  let b : Int := if m == 1 then alt (x/2) else 0
  let f := fun z => row z (field z) x m - 720*b
  let cc := f 2 - 2*f 1 + f 0
  let bb := 2*(f 1-f 0) - cc
  23*(2*f 0) == -8*cc && 23*bb == -2*cc
set_option maxRecDepth 60000 in
set_option maxHeartbeats 4000000 in
theorem stationarity : (List.range 32).all (fun x => (List.range 4).all fun m =>
    divergenceOK 0 x m && divergenceOK 1 x m) = true := by decide
#print axioms stationarity
set_option maxRecDepth 60000 in
theorem calibration : [0,2].all (fun x => (List.range 4).all (readoutOK x)) = true := by decide
#print axioms calibration
end Tree
namespace Touch
def digit (x i : Nat) := (x/8^i)%8
def mv (x i : Nat) (pos : Bool) :=
  let h := 8^i
  if pos then (if digit x i == 7 then x-7*h else x+h)
  else (if digit x i == 0 then x+7*h else x-h)
def base (z : Nat) :=
  ((List.range 4).map fun i => 2*((z/4^i)%4)*8^i).sum
-- The selected positive fine edge starts at +e3 and points in direction 2.
def hit (x m : Nat) (pos : Bool) : Nat :=
  if m == 1 && (if pos then x else mv x m false) == 64 then 1 else 0
def straight (x m : Nat) := hit x m true + hit (mv x m true) m true
def touches (x m n : Nat) (pos : Bool) :=
  hit x n pos + straight (mv x n pos) m + hit (mv (mv x m true) m true) n pos
def privateOK (z m : Nat) : Bool :=
  let x := base z
  straight x m == 0 && (List.range 3).all fun n =>
    n == m || [true,false].all fun pos =>
      touches x m n pos ==
        (if m == 1 && n == 2 && ((z == 0 && pos) || (z == 16 && !pos)) then 1 else 0)
set_option maxRecDepth 60000 in
set_option maxHeartbeats 4000000 in
theorem privateLink : (List.range 256).all (fun z => (List.range 4).all (privateOK z)) = true := by decide
#print axioms privateLink
end Touch

theorem residuals : (1 + (-1))/2 ≃ 0 ∧ ((-1)*1 + 1*(-1))/2 ≃ -1 ∧
    (1+4)/2 ≃ 5/2 ∧ 4^4 = (256 : Nat) := by decide
#print axioms residuals
end B8
```

</details>

RESULT: PROVED tree calibration and failure of the physical SU(2) window at β=2 for 0<s≤6/5. At s=β the tested two-pin SD and time-site RP system fails the location test at β=2,4,8. The square-plaquette SD row removes its comparison witness. The first unproved step for the actual stiff block is a signed Wilson bound deciding u−2Cπ against 2/3 at β=2. The U(1) outer intervals contain zero. The weak-side return or transport to the neutral seed is open.
