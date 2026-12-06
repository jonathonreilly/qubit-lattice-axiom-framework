# Row 2284 · Thermal pressure and neutral purity

Review of rows 2262 and 2271 at `f439f7e18798de22871b99687b7ddeb8cd60b66e`. In this note, `LANE` denotes the repository-relative directory `.claude/science/physics-loops/ym4d-hard-route-20261030`. Source line numbers refer to this revision. The physical target is the SU(2) case of Yang–Mills existence and mass gap on four-dimensional Euclidean space. [Jaffe and Witten, §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)

**Object A.** The first unsupported inference is A3, lines 127–130. One rotor reading and a photon thermal sum do not bound every neutral event. The full free-product calculation below repairs that inference at fixed coupling. The small-box SU(2) assertion remains ARGUED. The pressure ledger and all three cube consequences hold. [2262, lines 83–141](cmtei-boxgap-fable.md#L83)

**Object B.** The first proof slip is B3, lines 253–255, where the citation estimates another vector. Its conclusion has a direct proof. B5's first false assertion assigns a $1/a$ rate to the unrestricted supremum. That rate belongs to the sampled sum. The supremum is already infinite in one Gaussian oscillator. B6 also uses the wrong bin weights under ordinary conditioning. [2271, lines 249–257, 335–365 and 430–435](cmtei-neutralslice-opus.md#L249)

**Status.** CHECKED means checked here by Codex against the pinned mathematical sources. PROVED refers to the written derivations below, CITED identifies an imported input, and ARGUED or GUESSED marks a physical extrapolation. Numerical results are CHECKED as guides only. The last section identifies the exact scope of the kernel evidence. The row identifiers and authors appear in [FINISH, lines 2297, 2330, 2335, 2345–48, 2354 and 2367](../FINISH.md#L2297).

## Object A · Full periodic pressure

Write $W_{\rm th}=8\theta_0+4\theta_1+2\theta_2+\theta_3$ and $V_{\rm vac}$ for the vacuum contribution. The four transfers use the same bare coupling. Each $\theta_j$ is the full excited thermal sum in units of its own box vacuum, including multiplicities and all electric sectors.

| Step | Verdict | Evidence and scope |
|---|---|---|
| A1 · Lemma E | **HOLDS** | PROVED from the positive rectangular transfer traces. $W_{\rm th}\le1/200$ suffices. The entrance forces $W_{\rm th}\le50/9801$. |
| A2 · E1 | **HOLDS** | PROVED. $\rho\le\theta_0<1/1568$. The sum of the seven temporal twist deficits is $8\rho/(1+\rho)\le1/196$. The twist identification was only ARGUED in row 2214. |
| A2 · E2 | **HOLDS** | PROVED. $V_{\rm vac}\le21/2000$. Both the cited contraction and a direct bound from the last rectangular box give the required doubled-cube estimate. |
| A2 · E3 | **HOLDS** | PROVED for the stationary neutral crossing on the cube at the entrance side. Finite caps cost $C_\delta^{-3}$. The other shapes have their own weights. Row 2263 had already checked (10). |
| A3 · Free crossing constant and free side | **HOLDS WITH CORRECTION** | PROVED for the Gaussian model and quantifiers specified below. The single-mode computation alone gives one eigenvalue. The SU(2) small-box extension is ARGUED. |
| A4 · G1–G2 | **HOLDS** as a guide | CHECKED by a separate folded lattice sum. The extrapolated vacuum defect is about $25.13$ and the thermal limit about $0.02649$. Both depend on lattice size at finite $D$. |

### A1 · One transfer and the telescope

**PROVED.** Let $x_j$ have its first $j$ periods equal to $2D$ and its remaining periods equal to $D$. Write $F_j=\log Z(x_j)$ and $a_{j+1}=2F_j-F_{j+1}$. Expanding
$8(2F_0-F_1)+4(2F_1-F_2)+2(2F_2-F_3)+(2F_3-F_4)$ cancels all three intermediate terms. The transfer normal to the next doubled axis has the *same* spatial box in both traces. Writing $p_i=\lambda_i^D/\sum_k\lambda_k^D$ in decreasing order gives

$$
 P=\sum_i p_i^2=e^{-a},\qquad
 \theta=\sum_{i>0}p_i/p_0=(1-p_0)/p_0 .
$$

Thus $0\le a\le-2\log p_0\le2\theta$ globally. For the converse, $P\le p_0$ gives $p_0\ge e^{-a}\ge1-a$. Also $1-P=\sum_{i\ne k}p_ip_k\ge2p_0(1-p_0)=2p_0^2\theta$. On the sublevel every $a\le\Phi_2\le1/100$. Hence $2(99/100)^2\theta\le1-e^{-a}\le a$. Weighting the four estimates proves $(9801/5000)W_{\rm th}\le\Phi_2\le2W_{\rm th}$. The unconditional upper bound proves sufficiency. The ratio of necessary to sufficient thresholds is $10000/9801$. The sole structural input beyond probability algebra is the rectangular trace representation in each direction, which identifies the two traces in an axis doubling. This accounts for the positivity hypothesis in Lemma E. [2262, lines 83–101](cmtei-boxgap-fable.md#L83) · [2214, lines 20–41 and 127–130](cmte-pressure-opus.md#L20)

### A2 · Flux, vacuum and neutral crossing

**E1, PROVED.** On the cube denote the neutral trace by $Z_{\rm n}$, the untwisted trace by $Z$, and put $\rho=(Z-Z_{\rm n})/Z_{\rm n}$. The positive, simple vacuum is neutral by centre invariance. Thus $1+\theta_0=(Z_{\rm n}/\lambda_0^D)(1+\rho)$ with the first factor at least one. Now $8\theta_0\le W_{\rm th}\le50/9801<1/196$. For a temporal twist $\tau$, sewing the time seam inserts the spatial centre flip $C_\tau$ in the trace because crossing its sheet changes the sign of just the corresponding temporal plaquettes. The neutral projector is the average of the eight flips. Linearity gives $Z_{\rm n}=\sum_\tau Z^\tau/8$, including $Z^{0}=Z$. Summing the deficits gives $8-8Z_{\rm n}/Z=8\rho/(1+\rho)$. This supplies the seam identification marked ARGUED in row 2214. Its cited Lean theorem sums electric sectors at zero electric twist. The forward zero-character average uses the Fourier definition as well. Row 2214 introduces its formal cubic-sector notation with $4\mid D$; the direct finite Wilson seam proof applies for the periods $D\ge3$ under review. [2262, lines 103–106](cmtei-boxgap-fable.md#L103) · [2214, lines 134–161](cmte-pressure-opus.md#L134) · [2247, lines 111–143](cmteh-nexitc-astra62.md#L111) · [2257, lines 69–82](cmteh-fluxbridge-opus.md#L69) · [Stage4.lean, lines 1033–1045, 1073 and 1277–1279](../lean/gapchain/GapChain/Stage4.lean#L1033)

**E2, PROVED.** On either cube $\log Z(n^4)=n\log\lambda_0(n)+\log(1+\theta_0(n))$. Consequently

$$
 V_{\rm vac}=2D[8\log\lambda_0(D)-\log\lambda_0(2D)]
 =\Phi_2-16\log(1+\theta_0(D))+\log(1+\theta_0(2D)).
$$

This is exactly row 2214's neutral-plus-charged ledger. Its (2) gives $\Phi_2(2D)\le70\Phi_2(D)^2\le7/1000$ (use the non-strict version also at zero). There $a_1\le7/8000$ and A1 gives $\theta_0(2D)\le(5000/9801)(7/8000)<1/2000$. Use $\log(1+z)\le z$ to obtain $21/2000$. An independent check avoids contraction entirely. The last axis at $D$ already has spatial side $2D$, hence $\theta_0(2D)=\sum_{i>0}u_i^{2D}\le(\sum_{i>0}u_i^D)^2=\theta_3(D)^2\le W_{\rm th}^2$, where $u_i=\lambda_i/\lambda_0$ on that box. The bounded quantity $V_{\rm vac}/(16D^4)$ is exactly the difference of the two finite-spatial-volume vacuum log-eigenvalue densities. A thermal pressure with both time periods finite also contains the excited-state terms displayed above. [2262, lines 108–115](cmtei-boxgap-fable.md#L108) · [2214, lines 29–41 and 139–153](cmte-pressure-opus.md#L29)

**E3, PROVED.** The largest excited neutral ratio $q$ obeys $q^D\le\theta_0$. For a nontrivial neutral event $A$ in the stationary chain of row 2252, let $f=\mathbf1_A-p(A)$. Its crossing ratio is $1-\langle f,M^Df\rangle/\|f\|^2\ge1-q^D$. Taking the infimum proves $g(D)\ge1567/1568$. Comparing the joint probability and each of the two marginal factors separately under the cap density bound (4) gives $g_B(D)\ge C_\delta^{-3}g(D)$. The other direction in (10), $g^2/8\le1-q^D$, does not invert the near-one bound at the same constant. This inference gives a *necessary* consequence. Even an accurate crossing estimate has no multiplicity information. On shape $j$ the direct conclusion is $q_j^D\le W_{\rm th}/2^{3-j}<1/(196\cdot2^{3-j})$. The $1567/1568$ constant in E3 is for $j=0$. These consequences hold at $r'=r$ on the entrance indices themselves. An additional specified infinite set of stiffness indices must contain the claimed witnesses. [2262, lines 117–120](cmtei-boxgap-fable.md#L117) · [2252, lines 63–81 and 139–171](cmteh-nexito-astra62.md#L139)

**Check provenance.** Row 2262 calls (10) unchecked. The pinned primary review by Claude Opus already derives both comparisons, including the Cheeger direction, and records the same-index qualification. E3 here needs only the indicator and cap comparisons just proved. The row 2214 note as a whole was logged as awaiting another model's check. Its contraction input also has the earlier row 2206 check. The calibrated entrance and the Wilson small-box lower bound remain open. [2263, lines 109–130](cmtei-checkcrossing-opus.md#L109) · [2206, lines 26–33](cmte-contraction-opus.md#L26)

### A3 · What a free threshold can certify

**Rotor calculation, PROVED.** Work in the free, zero-magnetic-flux sector with independent transverse photons and compact heat-kernel holonomies. On an $s$-dimensional spatial cube the uniform direction-link angle is $\alpha/n$. Summing its temporal action over the $n^s$ links gives $I(\Delta\alpha)^2/2$ with $I=\beta n^{s-2}$. Periodizing the one-dimensional Gaussian gives eigenvalue ratios $\exp[-k^2/(2I)]$ by its Fourier transform. At time $n$ the centre-even, reflection-even reading $\cos(2\alpha)$ has ratio $\exp[-2n^{3-s}/\beta]$. This gives $e^{-2/\beta}$ in three spatial dimensions and $e^{-2/(\beta n)}$ in four. Neutrality of this reading means invariance under the **half-period centre shift** used in the comparison. If one projects out all continuous U(1) electric characters, only the constant rotor function survives. An unwrapped, undivided flat coordinate has no normalizable vacuum for this construction. [2252, line 200](cmteh-nexito-astra62.md#L200) · [2262, lines 122–141](cmtei-boxgap-fable.md#L122)

**All events on the four boxes, PROVED in that free model.** A single eigenvalue bounds the largest excited ratio from below. For the needed upper bound write the three sides as $N_i=A_iD$, $A_i\in\{1,2\}$, and $v=\prod_i A_i$. Now $I_i=\beta Dv/A_i^2$. A nonconstant half-period-invariant Fourier mode has at least one $|k_i|\ge2$. Its time-$D$ exponent $\sum_i k_i^2 A_i^2/(2\beta v)$ is at least $1/(4\beta)$. A transverse nonzero mode has one-step energy

$$
 \epsilon_n=2\operatorname{arsinh}\sqrt{\sum_i\sin^2(\pi n_i/N_i)}.
$$

In the centred Brillouin zone $\sin(\pi |n_i|/N_i)\ge 2|n_i|/N_i$. With $z^2=\sum_i\sin^2(\pi n_i/N_i)\le3$, $\operatorname{arsinh}z\ge z/\sqrt{1+z^2}$ gives $D\epsilon_n\ge1$. Products of Fourier and oscillator eigenfunctions span the free-product Hilbert space. All excited neutral stationary time-$D$ ratios are therefore bounded by $\max(e^{-1/(4\beta)},e^{-1})<1$. On the cube the soft photon ratio is $\exp[-2D\operatorname{arsinh}(\sin(\pi/D))]$, tending to $e^{-2\pi}$. The latter is a limit of a single-particle ratio, whereas G2 measures a thermal sum.

The finite-cap distinction in (9) can also be resolved **in this model**. Use the open symmetric spatial half-weights of the quadratic action, with the cap flat in each rotor angle. For each photon, integration through the cap leaves an endpoint factor proportional to $e^{-b x^2/2}$ with $b\ge0$. One Gaussian integration updates a curvature $b$ to $\alpha-\gamma^2/(\alpha+b)\ge0$ for the positive Mehler parameters $\alpha>\gamma>0$. At separation $D$ the two standardized endpoints are normal with correlation

$$
 c_n=\gamma_D/(\alpha_D+b)\le\gamma_D/\alpha_D=\operatorname{sech}(D\epsilon_n).
$$

The Mehler coefficients are derived under B4 below. Conditional expectation on the Hermite polynomial of degree $k$ has eigenvalue $c_n^k$, by conditioning its generating function $e^{sY-s^2/2}$. The rotor endpoint distribution stays Haar. Fourier and Hermite completeness, independence, and the centred-indicator argument of E3 now give, for *every* nontrivial neutral event and every one of the four shapes,

$$
 Q_B(A)/[p_B(A)(1-p_B(A))]\ \ge\
 h_\beta=1-\max\!\left(e^{-1/(4\beta)},\operatorname{sech}1\right)>0.
$$

This holds for all admissible $D$ and all symmetric cap padding in this product, hence on any common infinite sequence at fixed finite $\beta>0$. Row 2252's compact Wilson pointwise minorization is unnecessary for this Gaussian proof. [2252, lines 54–81 and 139–153](cmteh-nexito-astra62.md#L63) · [2271, lines 271–299](cmtei-neutralslice-opus.md#L271)

**Scope of the exclusion.** At fixed $r'$, (10) still measures a scale. Write $\mu_{i,j}=-a_j^{-1}\log q_{i,j}$. A common lower bound $h$ in (9) implies $r'\mu_{i,j}\ge-\log(1-h^2/(8C_\delta^6))$ on those four shapes and indices. Conversely $r'\mu_{i,j}\ge\gamma>0$ gives $h=C_\delta^{-3}(1-e^{-\gamma})$. Allowing $h$ and $r'$ to be chosen certifies a finite-volume relaxation bound at the chosen side. The free model passes the existential fixed-side, positive-$h$ crossing test although its infinite-volume photon spectrum reaches zero. Choose one sufficiently large *fixed* $\beta$ such that $e^{-2/\beta}>1/1568$. The cube's one neutral rotor already violates the necessary thermal bound at **every** $D$. Thus even the all-event crossing property at the same side can coexist with failure of the spectral entrance target. If instead $\beta_j\to\infty$, that rotor ratio tends to one. Its angular increment tends to zero in probability, so the crossing of the set $\{\cos(2\alpha)>0\}$ tends to zero while its marginal stays $1/2$. There is no uniform positive $h$ for that rotor along those couplings. These statements test (9) alone. The calibrated implication from the Wilson stiffness and action hypotheses on their specified indices remains open. [2252, lines 33, 139–169 and 191–200](cmteh-nexito-astra62.md#L139)

Even at a prescribed large crossing constant the neutral multiplicities need their own estimate. For the refresh chain $T=q^{1/D}I+(1-q^{1/D})\Pi$ on $m$ equiprobable neutral states, $\Pi$ averages over states. Every stationary event at time $D$ has crossing ratio $1-q$ while the excited sum is $(m-1)q$. This is a transfer-level obstruction. For Wilson, a small fixed physical box is **ARGUED** to have a positive dimensionless neutral gap of order $g(r')^{2/3}$. The small-volume perturbative expansion supports that expectation. A lower bound on the regulated four-box family at fixed $r'$ and a common infinite Wilson subsequence remains unproved. The extension to every $r'>0$ is GUESSED. [2252, line 171](cmteh-nexito-astra62.md#L171) · [2262, lines 127–141](cmtei-boxgap-fable.md#L127) · [M. Lüscher, *Some analytic results concerning the mass spectrum of Yang–Mills gauge theories on a torus*, §1](https://doi.org/10.1016/0550-3213(83)90436-4)

### A4 · Independent photon guide

**CHECKED numerically, guide only.** For the two transverse polarizations, with the flat mode removed, $E_0(D)=\sum_{n\ne0}\epsilon_n$, $V_{\rm vac}=2D[E_0(2D)-8E_0(D)]$ and $\log(1+\theta_0)=-2\sum_{n\ne0}\log(1-e^{-D\epsilon_n})$. The implementation folds the Brillouin zone by permutations and signs, treating the Nyquist planes separately, and uses compensated summation. In the order $(D,V_{\rm vac},\theta_0)$ it gives $(8,25.814251,0.038830250)$, $(32,25.164407,0.027142683)$, $(64,25.135636,0.026649531)$ and $(128,25.128487,0.026527337)$. The continuum thermal sum with energies $2\pi|n|_2$ through $\|n\|_\infty=12$ gives $0.026486701$. Row 2262's finite values reproduce. The guide suggests about $25.13$ and $0.02649$ in the limit. Its original $0.0266$ is close to the value at $D=64$. This calculation excludes compact holonomy and magnetic-flux contributions. [2262, lines 43–49 and 62–68](cmtei-boxgap-fable.md#L43) · [independent program](../ym4d-cmtej-checkledgers/photon_guide.py) · [full output](../ym4d-cmtej-checkledgers/photon_guide.out)

**First unproved Wilson step in A.** Row 2262's $(\Sigma\text{-}2)$ asks for a single integer $J$, independent of the cutoff, reaching $\Phi_2(2^J r_0 L^k;\beta_k)\le1/100$ from a bounded ultraviolet value at $r_0L^k$ on infinitely many $k$. The ultraviolet anchor is itself GUESSED. With that anchor the proposed conclusion is the entrance at $r=2^Jr_0$. One sufficient target for proof is $W_{\rm th}(rL^k;\beta_k)\le1/200$ on a common infinite set. Proving it would already control the neutral weight. [2262, lines 143–157 and 212–218](cmtei-boxgap-fable.md#L143) · [2214, lines 111–130](cmte-pressure-opus.md#L111)

## Object B · Neutral purity on a time slice

Here $D=2h$, $K_j$ denotes the kernel of $P_0T^j$ and $Z_0=\operatorname{Tr}(P_0T^D)$. Write $V_{\rm n}$ for row 2271's $V$. The quantity $W(B)$ is a conditional Hilbert-space variance. The pressure ledger $W_{\rm th}$ above counts excited thermal eigenvalues in vacuum units.

| Step | Verdict | Evidence and scope |
|---|---|---|
| B1 · Two-sided purity test | **HOLDS** | PROVED by sewing, the Rayleigh bound and the positive vacuum overlap. The tests agree up to the stated bounds. |
| B2 · Coarse/fine split | **HOLDS** | PROVED for every finite observation on both slices of the symmetric sewn law. The correct within-cell sampling weights are $p_b$. |
| B3 · Symmetry and odd chair | **HOLDS WITH CORRECTION** | PROVED, including the claimed bound for the chair itself. The cited Rayleigh estimate uses a different vector. |
| B4 · Maxwell budget | **HOLDS** | PROVED for every cutoff of the specified transverse, zero-mode-removed model. Exact low coordinates are continuous. A finite observation needs sufficiently fine bins and overflow control. |
| B5 · Single-link response | **HOLDS WITH CORRECTION** | PROVED for the exact Gaussian analogue. The pin-sampled root mean square is of order $1/a$. The unrestricted Gaussian supremum is infinite already at fixed cutoff. Row 2247's Wilson (14) is open. |
| B5 · Identification with row 2247 (14) | **FAILS** | The exact Gaussian response is an analogue of Wilson's untruncated four-kernel log ratio. Equation (14) tests a truncated neutral Wilson staple over compact pins. |
| B6 · Mixed identity | **HOLDS** | PROVED on a finite Wilson lattice, $D\ge2$, including the random neutral seam in the covariance. |
| B6 · (CS) as printed | **FAILS** | Ordinary conditioning of two independent pins on equal labels weights a cell by $p_b^2/\sum_c p_c^2$. Sampling the cell with weight $p_b$ repairs the inequality. |

### B1 · Comparison in both directions

**PROVED.** Set $g(x)=\sqrt{K_D(x,x)}$, $p(dx)=g(x)^2dx/Z_0$, $v_x=K_h(x,\cdot)/g(x)$, and $S=P_0T^h$. Sewing gives $\|v_x\|=1$ and $\langle v_x,v_{x'}\rangle=\rho(x,x')=K_D(x,x')/[g(x)g(x')]$. Thus

$$
 1-V_{\rm n}=\|\mathbb E_p v_X\|^2=\|Sg\|^2/Z_0^2
 \le\lambda_0^D/Z_0=t .
$$

For the other direction take the positive unit vacuum $u$. Cauchy–Schwarz on the kernel row gives $\lambda_0^h u(x)=\langle K_h(x,\cdot),u\rangle\le g(x)$. Hence $\langle u,g\rangle\ge\lambda_0^h$ and $\|Sg\|^2\ge|\langle Su,g\rangle|^2\ge\lambda_0^{2D}$. This proves $1-t\le V_{\rm n}\le1-t^2$ without a diagonal Mercer expansion. With $\Theta_{\rm n}=1/t-1$ it gives $\Theta_{\rm n}\le V_{\rm n}/(1-V_{\rm n})$ and $V_{\rm n}\le 2\Theta_{\rm n}$. In particular $V_{\rm n}\le1/7689$ implies $\Theta_{\rm n}\le1/7688$. On the entrance cube, $t\ge1/(1+\theta_0)\ge(1+1/1568)^{-1}$. The normalized neutral spectral purity $\operatorname{Tr}[(P_0T^D/Z_0)^2]$ is at least $t^2$. [2271, lines 43–94](cmtei-neutralslice-opus.md#L43)

### B2 · The joint bin probabilities determine the coarse term

**PROVED.** Let $P(dx,dy)=K_h(x,y)^2dx\,dy/Z_0$. It is symmetric with both marginals $p$. For the following Hilbert norms use the *independent* reference measure $p\otimes p$, and set $w=\sqrt{dP/d(p\otimes p)}$. Then $v_x(y)=\sqrt{dp/dy}\,w(x,y)$. Put $p_b=p(B=b)$, omit null cells, and use $P_x,P_y$ for averaging a coordinate inside its cell. Write $E_x$ for averaging $x$ without observing a cell. These are orthogonal projections. Directly,

$$
 V_{\rm n}=\|(I-E_x)w\|^2,\qquad W(B)=\|(I-P_x)w\|^2,\qquad
 V_{\rm n}=W(B)+\|(P_x-E_x)w\|^2 .
$$

The last term uses a fine opposite slice. For $\pi(b,c)=P(B(X)=b,B(Y)=c)$ put
$d_{bc}=\sqrt{\pi(b,c)/(p_bp_c)}$. This is the root mean square of $w$ in the product cell. Hence $V_\pi=\|(I-E_x)d\|^2=1-\sum_c(\sum_b p_b\sqrt{\pi(c|b)})^2$.

For the lower bound, take the $L^2(p|c)$ norm of $\mathbb E_xw(x,\cdot)$. The triangle inequality followed by conditional Cauchy–Schwarz bounds it by $\sum_b p_b d_{bc}$. Square and sum with weights $p_c$ to get $1-V_{\rm n}\le1-V_\pi$. For the upper bound let $m=P_xP_yw$. On each cell $0\le m\le d$ and $\mathbb E[(w-d)^2]\le2\mathbb E[(w-m)^2]$, by expansion and $m\le d$ (including $d=0$). The projections commute, so

$$
 \|w-m\|^2=\|(I-P_x)w\|^2+\|P_x(I-P_y)w\|^2\le 2W(B).
$$

The second coordinate has the same error by symmetry. Applying $I-E_x$ and the triangle inequality yields $\sqrt{V_{\rm n}}\le\sqrt{V_\pi}+2\sqrt{W(B)}$. This independently proves the requested weaker coefficient $2\sqrt2$. In the source proof the two separate conditional root-mean-square replacements each cost at most $\sqrt{2W(B)}$. The exchange of coordinates at line 201 requires the same $B$ and the symmetric joint law. The stated split budgets $V_\pi\le1/(4\cdot7689)$ and $W(B)\le1/(32\cdot7689)$ each spend half the allowed square-root bound. [2271, lines 123–148 and 155–217](cmtei-neutralslice-opus.md#L123)

The within-cell pair law used by this proof is

$$
 {\cal J}_B(dx,dx')=\sum_b p_b\,p(dx\mid b)p(dx'\mid b),\qquad
 W(B)=\mathbb E_{{\cal J}_B}[1-\rho(X,X')].
$$

One may sample $X\sim p$ and resample $X'$ independently within $B(X)$. Arbitrary finite $B$ is permitted for the sewn pair $P$. Its interpretation as readings of the underlying one-seam neutral torus uses centre-invariant readings or the centre-randomized representative specified in the source. [2271, lines 57–66 and 125–139](cmtei-neutralslice-opus.md#L57)

### B3 · Which symmetry channels stay within a cell

**PROVED.** Let $P_G$ average the unitary action of the finite spatial symmetry group. Commutation with the transfer and invariance of $p$ give $v_{gx}=U_gv_x$. If $B(gx)=B(x)$ then each conditional mean lies in the range of $P_G$. Moreover

$$
 \mathbb E_p |v_X\rangle\langle v_X|=S^2/Z_0,\qquad
 W(B)\ge \mathbb E\|(I-P_G)v_X\|^2
       =\operatorname{Tr}[(I-P_G)P_0T^D]/Z_0 .
$$

The first identity follows by integrating the two kernel rows and cancelling $g^2$. The second counts *all* non-invariant neutral thermal weight, including multiplicities. Invariant weight can also remain within a cell. A translation- and cubic-invariant plaquette histogram satisfies the hypothesis for that group. For a single fixed plaquette class reading, inversion followed by a compensating translation fixes the reading and reverses the translation-invariant odd chair. This also kills its conditional mean given any bin of that reading. A jointly labelled array of plaquettes needs its own symmetry check. [2271, lines 229–260](cmtei-neutralslice-opus.md#L229) · [2247, lines 489–521](cmteh-nexitc-astra62.md#L489)

**Unit-vector correction, PROVED.** The source's chair $G$ is a normalized sum of translated six-link traces minus their inversions. Distinct supports give Haar orthogonality by a flip of an unpaired link, and a single trace has Haar second moment one. Contractibility gives neutrality. From the preceding covariance identity, $W(B)\ge\langle G,P_0T^DG\rangle/Z_0$ for a bin invariant under a symmetry that reverses the chair. Row 2247's written Rayleigh estimate tests $H^{-1}G$, where $H$ is multiplication by the spatial half-weight. Row 2271 applies it to $G$. To repair the missing step use $T=H C H$, $C\ge0$ and $CG=r_\beta^6 G$ in the source normalization. Each of the six distinct fundamental links contributes one $r_\beta>0$ at $\beta>0$. Project $HG$ onto $G$ to obtain

$$
 \langle G,TG\rangle\ge r_\beta^6|\langle G,HG\rangle|^2
 \ge r_\beta^6 e^{-2\beta P},
$$

where $P$ is the number of spatial plaquettes and $H\ge e^{-\beta P}$. Spectral Jensen on the unit $G$ gives $\langle G,T^DG\rangle\ge\langle G,TG\rangle^D>0$. The numerator has this lower bound. The bound for $W(B)$ still includes $1/Z_0$. At $\beta=0$ the strictly positive odd contribution disappears. [2247, lines 489–511 and 523–537](cmteh-nexitc-astra62.md#L523) · [2271, lines 249–257](cmtei-neutralslice-opus.md#L249)

### B4 · Resolving the massless transverse modes

**PROVED in the stated comparison.** Work on the cubic spatial torus in a real orthonormal mode basis. There are two transverse polarizations at each nonzero momentum, counting real sine/cosine partners and self-conjugate lattice momenta with their proper real multiplicities. The exactly flat $n=0$ mode was removed in the model definition. All nonzero soft photons remain. Write $\epsilon=2\operatorname{arsinh}(\omega/2)$, $u=D\epsilon$. Integrating a common endpoint in two kernels of the form $\exp[-\alpha_j(x^2+y^2)/2+\gamma_jxy]$ gives cross coefficient $\gamma_j\gamma_l/(\alpha_j+\alpha_l)$ and first diagonal coefficient $\alpha_j-\gamma_j^2/(\alpha_j+\alpha_l)$. Starting with $(\cosh\epsilon,1)$, the hyperbolic addition formulas give

$$
 \alpha_j=\sinh\epsilon\,\coth(j\epsilon),\qquad
 \gamma_j=\sinh\epsilon/\sinh(j\epsilon).
$$

The omitted scalar factor cancels in the normalized laws. On the diagonal, $p$ is normal of variance $\sigma^2=[2\sinh\epsilon\,\tanh(u/2)]^{-1}$. Dividing the off-diagonal kernel by the diagonal square roots yields $\rho(x,x')=\exp[-\gamma_D(x-x')^2/2]$. For independent Gaussian pins, their difference has variance $2\sigma^2$, so

$$
 \mathbb E\rho=(1+2\gamma_D\sigma^2)^{-1/2}
              =\sqrt{1-\operatorname{sech}u}.
$$

The factors multiply over independent real modes. The oscillator thermal trace factor is $(1-e^{-u})^{-1}$ from its Hermite levels. [2271, lines 271–293](cmtei-neutralslice-opus.md#L271)

Take $B_S$ to return the exact coordinates with $0<\|n\|_\infty\le11$. Under $\mathcal J_{B_S}$ the observed coordinates coincide, and the others are independent between copies. Conditional resampling makes sense also for this continuous observation. Therefore

$$
 W(B_S)=1-\prod_{k\notin S}\sqrt{1-\operatorname{sech}u_k}
 \le\sum_{k\notin S}\operatorname{sech}u_k
 \le4\sum_{m\ge12}(24m^2+2)e^{-2m},
$$

where $k$ includes polarization. For the final inequality, $\sin(\pi |n_i|/D)\ge2|n_i|/D$ and the arcsinh bound in A3 give $u_k\ge2\|n\|_\infty$. A full integer shell has $(2m+1)^3-(2m-1)^3=24m^2+2$ points. A Brillouin zone can only cut this count. The two polarizations and $\operatorname{sech}u\le2e^{-u}$ supply the factor four. At $m=12$ the shell count is at most $2^{12}$. For $m=k+3$ the difference of twice the count at $m$ and the count at $m+1$ is $24k^2+96k+50\ge0$, so the bound propagates. The positive exponential series through degree five gives $e^2>7$. The resulting geometric sum is bounded by

$$
 A_* =4(7/5)(2/7)^{12}<1/(32\cdot7689).
$$

The strict margin is uniform in $D$, including cutoffs with an empty tail. This derivation checks the analytic use of the shell count, the dispersion, and the Gaussian law. Row 2271's Lean file checks the integer margins and a polynomial step. [2271, lines 295–325](cmtei-neutralslice-opus.md#L295) · [R2271Budget.lean, lines 14–44](../ym4d-cmtei-neutralslice/R2271Budget.lean#L14)

**Finite bins, PROVED.** Standardize each retained coordinate by its own $\sigma_k$. Use width $\eta$ up to $R$ and two overflow bins. In an interior bin $\mathbb E[(X-X')^2\mid b]=2\operatorname{Var}(X\mid b)\le(\eta\sigma_k)^2/2$. Since $1-e^{-z}\le z$ and $\gamma_D\sigma_k^2=[4\sinh^2(u_k/2)]^{-1}$, its contribution is bounded by $\eta^2/[16\sinh^2(u_k/2)]$. The total overflow contribution for that coordinate is at most $\Pr(|Z|>R)$ for a standard normal $Z$. There are at most $2(23^3-1)$ retained coordinates and $u_k\ge2$ there. Choose $R$ large and then $\eta$ small so the sum of these errors is below $1/(32\cdot7689)-A_*$. Both choices are independent of the cutoff in standardized units. Arbitrary bin widths have no such guarantee. The retained modes $n=\pm e_i$ alone have $\Theta\ge12e^{-2\pi}$ for $D\ge3$. B1 gives $V_{\rm n}\ge12/(e^{2\pi}+12)$ and B2 gives $\sqrt{V_\pi}\ge\sqrt{V_{\rm n}}-2\sqrt{2W(B)}$. This locates the massless contribution in the resolved observations even though the omitted tail has positive weight at larger cutoffs. [2271, lines 317–333](cmtei-neutralslice-opus.md#L317)

### B5 · The Gaussian response and row 2247's observable

**PROVED for the Gaussian kernel.** Use a fixed, nonzero shift $\delta$ of one coordinate in lattice field units. In the scalar model this is one site. For the transverse photon comparison use the orthogonal projection of a link shift onto the retained transverse, zero-mean space. In a real orthonormal mode basis the exact four-pin log response of the height-$h$ kernel is

$$
 R_e=\delta\sum_k\psi_k(e)\gamma_h(k)(y_k-y'_k).
$$

All terms depending on just one end cancel. Take $y,y'$ independent from the period-$D$ diagonal law $p$ and $h=D/2$. For $s_e=\operatorname{sgn}\psi_{k_*}(e)$, independence of the modal pin differences gives

$$
 \left\|\sum_e |R_e|\right\|_{L^2(p\otimes p)}^2
 \ge \left\|\sum_e s_eR_e\right\|_2^2
 \ge\delta^2\|\psi_{k_*}\|_1^2
 \frac{\sinh\epsilon_{k_*}}
      {\sinh^2(h\epsilon_{k_*})\tanh(h\epsilon_{k_*})}.
$$

Here the last fraction is $2\gamma_h^2\sigma_{k_*}^2$. For a transverse fundamental wave $\|\psi\|_1\ge1/\|\psi\|_\infty\ge D^{3/2}/\sqrt2$, $2/D\le\epsilon\le2\pi/D$. The stated lower bound $|\delta|D/\sinh\pi$ follows. This shift calculation concerns the projected Gaussian coordinate. [2271, lines 335–348](cmtei-neutralslice-opus.md#L335)

For the massive scalar the projector is the identity. Include $k=0$, fix $m,r>0$, set $D=r/a$ and take $ma\le1$. The constant normalized vector has $\|\psi_0\|_1=D^{3/2}$. Its energy is $\epsilon_0=2\operatorname{arsinh}(ma/2)\in[2ma/\sqrt5,ma]$. Bounding $\sinh\epsilon_0$ below by $\epsilon_0$ and $\tanh(h\epsilon_0)$ above by one gives exactly

$$
 \left\|\sum_e|R_e|\right\|_2\ge
 \frac{|\delta|r^{3/2}\sqrt{2m/\sqrt5}}{a\,\sinh(mr/2)} .
$$

An upper bound confirms the rate for this *sampled* observable. Cauchy–Schwarz in the sites and orthonormality give its square at most $\delta^2D^3\sum_k2\gamma_h(k)^2\sigma_k^2$. With $u_k=D\epsilon_k$, $u_k\ge\max(2mr/\sqrt5,2\|n\|_\infty)$ by monotonicity in the mass and B4. The lattice energies are bounded above at $ma\le1$, so $\sinh\epsilon_k\le C u_k/D$. For $u\ge2mr/\sqrt5>0$, $1/[\sinh^2(u/2)\tanh(u/2)]\le C_{mr}e^{-u}$. Thus the sum is $O_{mr}(D^{-1}\sum_{n\in\mathbb Z^3}e^{-\|n\|_\infty})=O_{mr}(D^{-1})$, proving order $D=r/a$. Meanwhile

$$
 V_{\rm n}\le 2\sum_{n\in\mathbb Z^3}
          \exp[-\max(2mr/\sqrt5,2\|n\|_\infty)] .
$$

The right side tends to zero as $mr\to\infty$ by summable domination. Given any purity allowance, first fix $m,r$ with product sufficiently large. Then it holds uniformly over the refinements with $ma\le1$, while the response diverges. Uniform *smallness* requires the choice of $mr$. [2271, lines 279–292 and 349–359](cmtei-neutralslice-opus.md#L349)

**Smallest counterexample to a finite supremum rate.** In one real massive oscillator at any finite height, $R=\delta\gamma_h(y-y')$ and $\gamma_h>0$. Taking $y-y'$ arbitrarily large gives $\sup|R|=\infty$ already at that cutoff. In the scalar spatial lattice one can also violate the required power using *bounded* pins at both heights $h=\lfloor D/2\rfloor,\lceil D/2\rceil$. Set $x=0$, $y$ equal to a fixed constant $b\ne0$ at every site, and $y'=0$. Both $|b|$ and $|\delta|$ may be fixed arbitrarily small. Only the zero mode contributes and

$$
 |R_e|=|\delta b|\,\frac{\sinh\epsilon_0}{\sinh(h\epsilon_0)}
       \ \sim\ \frac{|\delta b|ma}{\sinh(mr/2)} .
$$

For every fixed $m,r>0$ this single-site response exceeds $1/(192D^3)$ for all sufficiently small $a=r/D$. Its sum over $D^3$ sites grows as $D^2$. One orientation, or a scalar copy on that orientation, suffices. Thus the all-pin upper inequality is false in exact Gaussian form even after bounding each far coordinate by a fixed positive constant. The $1/a$ root-mean-square rate and the $D^2$ coherent-pin lower bound refer to different choices of pins.

**What (14) actually measures, CHECKED.** Row 2247 fixes an SU(2) link, changes $x_e$ to an SU(2) link $x'_e$, averages the positive degree-$(k-1)$ staple polynomial $P_v(s)$, $v=x'_e-x_e$, in the *neutral Wilson bridge*, and compares its two log means. It takes the supremum over both full far pins, the near pin and the replacement. Its bound is per link at $N=rL^K$, $\beta=\beta_K$, both half-heights, for one fixed $r$ on infinitely many largest-root cutoffs. Cubic symmetry makes the sum of the $3N^3$ suprema at most $1/64$ precisely when the per-link bound holds. Wilson's **untruncated** staple $F_v=e^{\beta v\cdot s}$ gives exactly the four-kernel difference, since the spatial half-weight cancels. The truncation changes each supremum by at most $-\log(1-2^{-k})$ and their sum by at most $1/128$, using bounded unit staples. The Gaussian calculation uses the exact kernel, real pins and no Wilson polynomial or neutral seam. No estimate transfers its response to that Wilson observable. [2247, lines 148–198 and 575–599](cmteh-nexitc-astra62.md#L148) · [2271, lines 356–365](cmtei-neutralslice-opus.md#L356)

**Comparison with row 2265.** Its coherent far pin displaces a whole link orientation. Restoring a kinetic prefactor $\beta$ in the unrescaled Gaussian action multiplies the cross coefficient by $\beta$, giving order $\beta/N$ per link and $\beta N^2$ on summation in that calculation. This agrees with the coherent Gaussian response above. The sampled pin response in row 2271 gives a weaker obstruction with a different power. Row 2265's neutral projection, compact gauge identifications and control of the weak-coupling approximation remain outstanding for Wilson. **K2 for the Gaussian all-pin base case** and for a literal finite $1/a$ rate of its unrestricted supremum. Dropping (14) as a *Gaussian-supported* Wilson base case is justified. Its truth on the specified SU(2) family remains OPEN. [2265, lines 108–128](cmtei-checkblocktest-opus.md#L108)

### B6 · Mixed end forces and the cell law in (CS)

**Identity, PROVED.** Let $F(x,z)=\log K_D(x,z)$. The strictly positive finite Wilson integral is real analytic in the boundary links by integration of the analytic Wilson weights over compact interior groups and a finite seam sum. For a piecewise smooth path $\gamma$ from $x$ to $x'$, integrate $\partial_s\partial_t F(\gamma(s),\gamma(t))$ over the unit square. Its four corner values give

$$
 L=F(x,x)+F(x',x')-F(x,x')-F(x',x)=-2\log\rho(x,x')\ge0 .
$$

Symmetry identifies the off-diagonal corners. The sign follows from Cauchy–Schwarz for the sewn rows. To differentiate $F=\log\int e^{S}$, the mixed derivative is the mean of the mixed derivative of $S$ plus the covariance of its two first derivatives. When $D\ge2$ no plaquette contains links at both ends. Each end's spatial half-weight is deterministic at its own pin, so it drops out of the covariance. Each boundary spatial link has one adjacent temporal plaquette. The mixed block in left-invariant tangent directions is therefore $\beta^2\operatorname{Cov}^{\rm n}_{x\to z}(J_e,J'_{e'})$, including the seam label and its posterior in the bridge. At height one the contact derivative of a shared plaquette would also be present. This proves the path identity and its sign after integration. [2271, lines 414–431](cmtei-neutralslice-opus.md#L414) · [2247, lines 111–129 and 148–165](cmteh-nexitc-astra62.md#L111)

**Corrected (CS), PROVED.** Gauge invariance at each pin preserves both $\rho$ and $L$ after any measurable alignment $g_*(X,X')$ of the second pin. Pointwise $1-\rho=1-e^{-L/2}\le L/2$. B2 thus gives

$$
 \boxed{\quad W(B)\le\tfrac12\sum_b p_b\,
       \mathbb E_{p(\cdot|b)\otimes p(\cdot|b)}
          L(X,g_*X')\quad}.
$$

With independent $p$-pins conditioned on the single event $B(X)=B(X')$, the coefficients in this display become $p_b^2/\sum_c p_c^2$. The weights coincide for equiprobable bins. With unequal bin masses the ordinary conditioning can underweight precisely the cells carrying the variance. If the conditional bar in (CS) was intended as shorthand for resampling within the first pin's cell, the boxed equation specifies that interpretation. In the Gaussian model its right side sums $\gamma_D\sigma_k^2$ over unresolved modes. The exact product for $W$ in B4 comes from retaining $1-e^{-L/2}$ in the expectation. [2271, lines 125–139 and 425–444](cmtei-neutralslice-opus.md#L433)

**Smallest counterexample to the printed conditioning, PROVED.** Use three atoms with counting measure, $h=1$, $D=2$, and $K_h=\mathbf1\mathbf1^{\mathsf T}+\operatorname{diag}(s,1,1)$, $s>0$. This is positive definite, entrywise positive and symmetric. Sew $K_D=K_h^2$. Bin the first atom alone and put the last two in one cell of mass $w$. The two normalized rows there are fixed, positive, distinct unit vectors with overlap $c\in(0,1)$. Their pin probabilities are equal. The squared row norm of the first atom tends to infinity with $s$, so $w\to0$. Exactly

$$
 W=\frac{w}{2}(1-c),\qquad
 \tfrac12\mathbb E_{p\otimes p}[L\mid B(X)=B(X')]
 =\frac{w^2}{w^2+(1-w)^2}\,\frac{-\log c}{2}.
$$

The right side is of order $w^2$ and the left side of order $w$. This analytic family disproves the literal inequality. With at most two atoms a deterministic partition is either trivial or resolves every atom, and the two cases obey (CS).

The failure can also occur for finite observations of the actual Wilson slice at $\beta>0$. By B3 the continuous normalized row map is nonconstant. On the compact gauge-and-centre quotient choose disjoint sets $U,V$ of the same positive pin mass $s$ on which $1-\rho(x,y)\ge d>0$ for $x\in U,y\in V$, leaving an open set in reserve. The quotient law is nonatomic because a single plaquette trace has a continuous law under Haar (condition on its other links) and $p$ has a positive density. In the reserved set choose a cell $A$ of positive mass with $\sup_{A\times A}L/2<sd/2$, possible by continuity and $L(x,x)=0$. Split $U,V$ into $n$ equal pieces each and pair the corresponding pieces into $n$ cells. Split the rest outside $A$ into cells of mass at most $1/n$. Under $\mathcal J_B$ the mixed cells alone give $W\ge sd$. Under ordinary conditioning on agreement the probability of a cell other than $A$ tends to zero, since the sum of their squared masses is $O(1/n)$ and $p_A>0$ is fixed. The global $L$ is bounded on the compact finite slice. With the identity alignment, the printed right side is consequently less than $sd$ for all sufficiently large finite $n$. A finite gauge- and centre-invariant observation is enough. The repaired formula is valid for every such observation.

The first open Wilson estimate in B is the bound $1/(32\cdot7689)$ for the mixed-force average in (8.1) **under $\mathcal J_{B_\star}$**, followed by the actual joint-bin estimate at the same cutoffs. Ordinary independent-pin agreement would require a further comparison of the two bin laws. Neither estimate is evaluated here. [2271, lines 438–447 and 485–498](cmtei-neutralslice-opus.md#L438)

## No-Go Discipline Gate

- **N1–N2 · Quantifiers and dependence.** B5 tests a fixed nonzero lattice-coordinate displacement, every fixed $m,r>0$, and both half-heights of the exact massive Gaussian kernel. The oscillator, coherent-pin and pin-sampled derivations above test the same per-coordinate response. The coherent-pin argument alone rules out the claimed bound after uniform coordinate clipping. The K2 needs only one of these witnesses.
- **N3–N4 · Hypotheses and matching sources.** Uniform small purity uses sufficiently large fixed $mr$. The scalar projection is the identity. The only role of the neutral Wilson seam and polynomial is to define the target of the comparison. Row 2265 tests the coherent zero mode heuristically. Row 2247 defines the separately truncated observable and proves its truncation margin. Neither supplies a Wilson violation. [2265, lines 110–128](cmtei-checkblocktest-opus.md#L110) · [2247, lines 167–198](cmteh-nexitc-astra62.md#L167)
- **N5–N6 · Resolution and repair.** One oscillator suffices for the infinite pin supremum. One coordinate and the spatially constant field suffice for the power-law violation with bounded pins. The thermal RMS rate uses the whole slice. The within-cell second-order comparison is an alternative observable with a proved Gaussian tail estimate and an open Wilson bound under the corrected bin law.
- **N7–N8 · Strongest Wilson objection and prior check.** Compact gauge equivalence can identify coherent far pins, and averaging the neutral seam can suppress their response. Settling that objection requires a lower or upper estimate for the actual log staple means at $\beta_K$ on the selected boxes. Row 2265 explicitly leaves that question open. Its observation that a pin-averaged test could avoid the supremum is consistent with B1–B2. The K2 attaches to the exact Gaussian all-pin inequality alone. [2265, lines 113–128](cmtei-checkblocktest-opus.md#L113) · [2247, lines 577–599](cmteh-nexitc-astra62.md#L577)

## Verification record

**Numerical guide.** The separate standard-library Python implementation ran with inherited nice value 15, one BLAS/OpenMP thread, and peak resident memory below 18 MB. The expected approximate limits were supplied in the brief. The guide uses sign and permutation orbits and an independent continuum thermal sum. An unfolded sum using the equivalent arccosh dispersion agreed at $D=5,8,11$ to relative tolerance $10^{-13}$. No floating-point value is a proof premise. [program](../ym4d-cmtej-checkledgers/photon_guide.py) · [output and resource measurement](../ym4d-cmtej-checkledgers/photon_guide.out)

**Row 2284 Mini replay pending.** The SSH memory probe and the subsequent guarded replay were denied at the connection step by the sandbox (“Operation not permitted”, replay exit 255). The remote memory reading, directory creation and Lean process were never reached. There is no row 2284 axiom output to quote. The source contains nine core natural-number theorems, each using plain `decide` with an immediate `#print axioms`. Its SHA-256 is `8be1bcfecf12f996ff72e873d3372abcfbb1c88a12ac8f5750fd6ff10b942a03`. Running `sh replay.sh` from its folder checks the 40% free-memory threshold and the Lean 4.36.0 version before invoking `lean -j1 -M 4000 R2284Ledgers.lean` in the assigned directory. [R2284Ledgers.lean](../ym4d-cmtej-checkledgers/R2284Ledgers.lean) · [replay script](../ym4d-cmtej-checkledgers/replay.sh)

These are the exact *prepared* row 2284 statements over Nat, with denominators cleared. All spectral, Gaussian and Wilson derivations are hand proofs.

~~~text
purityCoefficient : 2*99^2*5000 = 9801*100^2
pressureThresholds : 2*100=200 ∧ 100*50=5000 ∧ 50*196<9801 ∧ 8*196=1568 ∧ 1568-1=1567
doubledCube : 70*1000=7*100^2 ∧ 5000*7*2000<9801*8000 ∧ 2000+100=21*100 ∧ 2000<196^2
neutralBudgets : 7689-1=7688 ∧ 8*(4*7689)=32*7689
exponentialMargin : 120+2*120+2^2*60+2^3*20+2^4*5+2^5=872 ∧ 7*120<872
shellBase : 24*12^2+2 ≤ 2^12
tailBudget : 4*7*2^12*(32*7689) < 5*7^12
photonMargin : 3^8+12 < 12*7689 ∧ 3^8 < 12*1568
cubicLinkBudget : 3*64=192
~~~

**CITED prior Lean 4.36.0 evidence, checked against the pinned sources.** The core constants used in the original proofs of A1–A2, B1–B2 and B4 already have Mini replays in this record. For A, the seven propositions in order are $2\cdot99^2\cdot5000=9801\cdot100^2$, $5000\cdot196<9801\cdot100$, $5000\cdot1568<9801\cdot800$, $70\cdot1000=7\cdot100^2$, $5000\cdot7\cdot2000<9801\cdot8000$, $2000+100=21\cdot100$ and $8\cdot196=1568$. The prior axiom output is reproduced verbatim. [R2262LemmaE.lean, lines 3–29](../ym4d-cmtei-boxgap-fable/R2262LemmaE.lean#L3) · [recorded output](../ym4d-cmtei-boxgap-fable/lean.out)

~~~text
'e_const' does not depend on any axioms
'e_W_bound' does not depend on any axioms
'e_theta0' does not depend on any axioms
'e_contract' does not depend on any axioms
'e_theta0_2D' does not depend on any axioms
'e_casimir' does not depend on any axioms
'e_twist' does not depend on any axioms
~~~

For B, the prior kernel checked the following Nat statements. The comparison margin is $7689-1=7688$ together with $1\cdot7689=7689\cdot1$. The split margin is $8(4\cdot7689)=32\cdot7689$. The exponential margin is the fifth-order partial sum times $120$ equal to $872>7\cdot120$. The two shell counts test only $m=10,12$. The paired base cases are $24\cdot10^2+2\le3\cdot2^{10}$ and $24\cdot12^2+2\le2^{12}$. The step states $24(k+4)^2+2\le2[24(k+3)^2+2]$ for every natural $k$. The last two inequalities are $4\cdot3\cdot7\cdot2^{10}(2\cdot7689)<5\cdot7^{10}$ and $4\cdot7\cdot2^{12}(32\cdot7689)<5\cdot7^{12}$. Only the latter shell budget is needed here. The pinned file hash agrees with the one in row 2271. Its reported axiom output is verbatim below. [R2271Budget.lean, lines 5–44](../ym4d-cmtei-neutralslice/R2271Budget.lean#L5) · [2271, lines 500–528](cmtei-neutralslice-opus.md#L500)

~~~text
'R2271.comparison_margin' does not depend on any axioms
'R2271.split_budget' does not depend on any axioms
'R2271.e2_partial_sum' does not depend on any axioms
'R2271.shell_counts' does not depend on any axioms
'R2271.shell_bases' does not depend on any axioms
'R2271.shell_step' depends on axioms: [propext, Quot.sound]
'R2271.gauss_budget_half' does not depend on any axioms
'R2271.gauss_budget_split' does not depend on any axioms
~~~

The per-link conversion $3\cdot64=192$ is the last conjunct of the previously checked `R2247.link_constants`. Its recorded axiom line is `'R2247.link_constants' does not depend on any axioms`. The new file also includes supplemental comparisons for the direct doubled-cube bound and the photon guide. The hand proofs of the requested pressure and Maxwell tail bounds above use the already checked source margins. [R2247Margin.lean, lines 31–33](../ym4d-cmteh-nexitc/R2247Margin.lean#L31) · [2247, lines 619–639](cmteh-nexitc-astra62.md#L619)

RESULT: PROVED the two-sided thermal ledger, its three necessary cube consequences, the two-sided neutral purity test, the coarse/fine estimate, the repaired chair bound, the Gaussian tail budget and the mixed-end identity. A3's first unsupported all-event inference is repaired for a fixed-coupling Gaussian product. Small-box SU(2) remains ARGUED. B3's first citation slip is repaired. B5 incorrectly assigns the sampled 1/a rate to the all-pin supremum. The exact Gaussian base case fails. Wilson (14) remains open. B6's ordinary agreement conditioning fails. Cell resampling proves the corrected (CS). The first unproved Wilson inputs are the fixed-side pressure entrance (row 2262's cutoff-independent doubling step, given the ultraviolet anchor) and, on the coarse/fine route, (8.1) under the corrected law. The fresh row 2284 Mini replay remains pending.
