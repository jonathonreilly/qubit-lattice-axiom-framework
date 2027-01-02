# Check of row 1928: `library/gap-middle-tr-input-astra62.md`

Checker: Claude (Opus 5.5), line by line, from the named files only. Complete.

Target: row 1928, `library/gap-middle-tr-input-astra62.md` (gpt-6.2-astra). Context read: Theorem TR and Remark CH (`library/gap-mid-max.md` L104-L134), Corollary TR1 (L150-L156), row 1867 (`library/gap-band-mid-fable.md` L149-L159), Proposition K2-TWIN and Corollary K2-TWIN-N (`library/gap-middle-solve-fable.md` section 4). Exact arithmetic was run with Python fractions in a scratch directory outside the repo. It is a check of the hand arithmetic, not a proof step.

## 1. Slope bound (2) for the Wilson levels: HOLDS

- Spatial tilt. The vectors $z_i=C_s^{1/2}M_s\psi_i/\sqrt{\lambda_i}$ are orthonormal, because $\langle M_s\psi_i,C_sM_s\psi_j\rangle=\lambda_i\delta_{ij}$. From $C_sM_s\psi_i=\lambda_iM_s^{-1}\psi_i$ one gets $\langle z_i,Hz_i\rangle=\lambda_i\langle\psi_i,e^{2hX}\psi_i\rangle$. I re-derived this. Jensen in the spectral measure of $X$, then $\langle z,H^tz\rangle\ge\langle z,Hz\rangle^t$ for $t\ge1$, then the trace over an orthonormal family, then $\operatorname{Tr}(A^*A)^t=\operatorname{Tr}(AA^*)^t$ with $AA^*=T(s+2h,s)$. All correct. $M$ and $C$ preserve the invariant space.
- Temporal tilt. The unshifted spin-$j$ link multiplier $2I_{2j+1}(w)/w$ is a series with nonnegative coefficients starting at $w^{2j}$. So $f_i(w)=\sum_n c_n(w)\|\Pi_nM_s\psi_i\|^2$ is a nonnegative series, entire in $w$. Its normalized coefficients at $s$ have mean $sf_i'(s)/f_i(s)=sk_i$. Jensen for $e^{yn}$ with $y=2h/s$ gives $f_i(se^{2h/s})\ge\lambda_ie^{2hk_i}$. Correct.
- Cauchy-Schwarz over $i$ and the normalization $r_i^te^{thd_i}=\lambda_i^te^{-te-the'}e^{th(m_i+k_i)}$ give (2). The vacuum term has $d_0=0$ by the first-order formula. Correct.
- Cited inputs opened: the trace formula (1) for real $t\ge4$ including crossings is `library/gap-r11-thermal-solve-fable-check-astra62.md` (i), "Real periods" (row 1523). U′ and B1 are `library/gap-vir-sc.md` section 4. I did not open row 1635 (`gap-vir-down-e2-neon.md`); the proof above does not use it.

## 2. Pressure estimate (3) and (4): HOLDS

- Reduction to the $20^4$ torus. $(\operatorname{Tr}T^t)^{1/t}$ is non-increasing in real $t\ge1$ (an $\ell^t$ norm of a nonnegative sequence). The same holds for the transfer in each spatial direction. That transfer is $MCM$ with positive convolutions (positive Bessel coefficients of $e^{cx}$) for both couplings $u,w$. So it is a positive operator. The side $2^{20}\ge20$ needs no divisibility. Correct.
- Hölder on the $n^4$ torus. A face in plane $(\mu,\nu)$ lies in the $n-1$ lists of direction $\mu$ whose cut is not its base layer, and in $n-1$ lists of direction $\nu$. That is $2(n-1)$ of $4n$ lists. With $p=2n/(n-1)$ the exponents give back each factor once. In one list, the far transverse edge of a face based in layer $k$ is the near edge only of a face based in layer $k+1$ of the same plane. For $k=c-1$ that face is in the cut layer, which is excluded. So reverse-order integration makes the holonomies of one list independent Haar. I checked this on the torus, not only on the free box of `library/gap-middle-number-astra62.md` L49-L60. Correct.
- $H(y)=\sum_k(y/2)^{2k}/(k!(k+1)!)\le\sum_k(y/2)^{2k}/(2^kk!)=e^{y^2/8}$. So each face contributes $(1/p)\log H(p\,c)\le pc^2/8$. Three spatial and three temporal faces per site give (3).
- The lower bound $e\ge3v\log H(s)$ matches `library/gap-crux-skeleton-check-astra.md` L100 (zero mean of the spatial action by the bond-parity argument) and `library/gap-wmix-obstruct-astra62.md` L29. $se'\ge e$ is convexity with $e(0)=0$ (rank-one transfer at $s=0$).
- Arithmetic, exact: $(3p/16)(25/9+2+4)=395/114$. $e^{4/3}<4$ from $\log2>2/3$. $3/(8+1/4)=4/11$. $(4/3)(4/11)=16/33$. $395/114-16/33=3737/1254<3$. The second part of (4) is $e^{-ts\cdot10sv/3+3tvs^2}=e^{-tvs^2/3}$. Correct.

## 3. Deleted-plaquette level and (5): HOLDS

- Thirteen faces: each of the four edges is in four spatial faces; two distinct edges of one square share only that square. So $16-3=13$.
- The rest operator is positivity improving on the other links (positive multiplication, convolution with a strictly positive kernel). Its top is simple and positive, and gauge transformations fix it. The character of spin one of the square holonomy times that top vector is gauge invariant and lies in spin one on each of the four links. Its deleted eigenvalue ratio is $(I_3/I_1)^4$. The product vacuum is the top of the deleted operator on the invariant space. Correct.
- Ordered-index comparison. The eigenvalues of $MT_{\rm del}M$ are the squared singular values of $MT_{\rm del}^{1/2}$, and $\sigma_j(AB)\le\|A\|\sigma_j(B)$. With $\|M\|,\|M^{-1}\|\le e^{13s/2}$ one gets $|E_j(T)-E_j(T_{\rm del})|\le26s$ at the same ordered index. Since $E_j(T)>0$, the index is an excited one. Correct.
- Bessel: $I_{\nu+1}\le\frac{s}{2(\nu+1)}I_\nu$ termwise. So $I_3/I_1\le s^2/24\le1/96$. And $I_3/I_1>s^2/48\ge3/625>1/256$ on $[12/25,1/2]$. The level lies in $(4\log96-13,\,4\log256+13)\approx(5.26,35.2)\subset(1,45)$. Correct (the stated $\log256<8$ is loose but true).
- (5): with $h=s/3$ and $D=10sv$, $thD\gg1$, so $xe^{-thx}\le De^{-thD}$ above $D$. With (4) the left side is at most $De^{-tvs^2/3}$. The right side is at least $2^{-60}e^{-45t}$. Exact checks: $vs^2/3-45>v/32$ at $s=12/25$, $5v<2^{63}$, $20v/32>123$. Correct.

## 4. Does (5) use a property TWIN lacks? K2-TWIN test: the claim is a remark only, and it is misplaced (HOLDS WITH CORRECTION)

I wrote (2)-(5) for the weight $e^{J\phi_q}$, $\phi_q=((1+x)/2)^q\in[0,1]$, $\mu_q=\int\phi_q\,dU$. This transcription is mine. Its lines are short. I did not write every constant.

- (2) goes through verbatim. $X=\sum\phi_p$ is bounded. $(1+x)/2=(2+\chi_{1/2})/4$ is a nonnegative combination of characters, so every power of $\phi_q$, and $e^{w\phi_q}$, has nonnegative character coefficients. The temporal multipliers are nonnegative series in $w$. Both Jensen steps hold.
- (3) goes through with Hoeffding in place of $H\le e^{y^2/8}$: $(1/p)\log\int e^{pc\phi_q}\le c\mu_q+pc^2/8$. So $\log Z_t/(tv)\le3\mu_q(u+w)+(3p/8)(u^2+w^2)$. Transfer positivity in each direction is (TM-gen), checked in row 1929.
- The lower bound is easier: $\phi_q\ge0$, so $e\ge3v\log\int e^{J\phi_q}\ge3vJ\mu_q$. With $h=J/3$ the linear terms leave less than $4.5\mu_qJ$ per site. So (4) holds with exponent $tv(3.47J^2+4.5\mu_qJ)$, and its second line holds above a threshold $D'=(12J+14\mu_q)v$.
- The deleted-square level exists for TWIN. The spin-one multiplier is positive (spin one occurs at order $J^1$ for $q\ge2$). The thirteen restored faces cost at most $e^{13J}$ since $0\le\phi_q\le1$. This gives an excited level with an energy bounded independently of the box.
- (5) then holds for TWIN on the same box, with changed constants, wherever $vJ^2$ is much larger than that energy. With $v=2^{60}$ this covers $[12/25,1/2]$ and any moderate $J$, including a neighbourhood of $J_t$.

So no line of (5) fails for TWIN. In (5), Wilson enters only through its constants. The sentence "its use of Wilson is quantitative ... thus change in the TWIN" is true, but the changed formulas still hold. This does not make (5) wrong. (5) is not (VIR_K). It bounds only the levels whose slope is of the order of the volume. K2-TWIN is about the full signed numerator. The note itself says that coexistence at $J_t$ "is compatible with (5)". Correction: drop the suggestion that (5) uses a property TWIN lacks. Say that (5) holds for TWIN too, and that it passes the TWIN test only because it is not a (VIR_K) proof.

The Wilson property the note names (the spin-$j$ coefficient first at degree $2j$) enters elsewhere. It is Lemma J behind Theorem U and U′ (`library/gap-vir-sc.md` section 3), and U′ is used in (7). The note says this correctly at its TR step ("Wilson's link character series enters U′").

**K2-TWIN test of the $2^{-73}$ step.** Write the step for TWIN with $x=J_t-2^{-73}$. It needs three lines: the entrance $G(A;B;x)<e^{-2500}$ with $m(x)\ge1/48$, which is (6); a slope bound of U′ type; and TR. Suppose the TWIN form of (6) held on all of $(0,J_t)$ on $B=(2^{20})^3$. Then $G(A;B;J_t)\le e^{-2500}$ by continuity in the coupling at fixed box (Lemma 4.1 of row 708, from (TM-gen)). That is $S(a;(2a)^3;J_t)<1/1650$ with $a=2^{19}$. The chain of Proposition K2-TWIN (two-stage line, Theorem SH, Corollary V′) then gives a contradiction. So **the line that fails for TWIN is the entrance (6)**. It cannot hold up to $J_t$. Its Wilson input is the von Mises-Fisher price $s/4$ per shared plaquette (`library/gap-vmf-lip.md` Theorem V), used at the first step of the square comparison. The TWIN conditional has no such linear field (the note's last paragraph of the entrance section). U′ may also fail for TWIN, since Lemma J fails there. That is not needed for the test. A failing line exists. The test is passed. The step is not refuted.

## 5. Cold entrance (6): HOLDS (boundary split checked at reading level)

Inputs traced:
- Hand edge $\beta_h=11733200000/23458086661$ (`library/gap-strong-bigblock-astra62.md` section 5.1). It bounds the **exact** infinite interior ratios: $q_{\rm hand}=1-174969/4993824889<1$. Check 1865 rederived it (75 exact checks; cylinder first-hit counts). `lean/strongedge/RECEIPT-BigBlockEdge.md` records the kernel check of `handMassEdge`, the arithmetic of section 5.1, with no axioms. The receipt says the analysis is not Lean-checked. Check 1865 is the check of the analysis. The scope of section 5.1 as written needs $N\ge2^{40}$. The note does not use that scope. It uses only the infinite interior ratios.
- Scaling to $s\le c$. The exact interior sums are power series in $x=s/4$ with nonnegative coefficients and no constant term (every history has its entry factor). So $q(s)\le(s/\beta_h)q(\beta_h)<s/\beta_h$. Exact: $c/\beta_h=0.97965\ldots<49/50$. HOLDS.
- Long words. Section 2 of the same note bounds the whole response to one event by 7 at $\beta'=51/100$, for terminal weights $1\le v_P\le3$, on every finite square and truncation. The part with at least $l$ physical steps costs at most $7\lambda^l$, $\lambda=s/\beta'\le49/51$. HOLDS.
- Boundary count. Twelve exterior events per vertex per input orientation (three planes, four faces each, one opposite parallel link each), at most $4N$ vertices per distance $d$, division by $n\ge N^2$ and by weight at least one. This is the count of `library/gap-strong-planar-astra62.md` section 5 with event cost 7 in place of 20, so $12\cdot7\cdot4=336$. Exact: $(336/N)(5+51/2)=10248/N$ and $10248/(2^{20}-2)=5124/524287<1/100$. Interior plus loss is $0.98943<99/100$. HOLDS.
- Short words. A word shorter than $d-4$ sees only interior incidences and maps injectively, with equal weight, to an infinite-square word with the same pins. Interior event counts divided by $n_P=N(N+1)$ and $n_N=2N^2$ are at most the bulk multiplicities. I checked this at the level at which check 1910 accepted the same split for row 1889 (it marked that split ARGUED, at reading level). The note uses ordinary single-link histories, for which the split is the same as section 4 of row 1854 (checked in 1865). I found no wrong line. I did not write the injection out in full.
- Fold. Row 1843 section 4 (checked in 1853): left weights $w^T=\mathbf1^T(I-\bar C/\theta)^{-1}$ with $w_iv_i\le\sum_jv_j/(1-q/\theta)$. Exact: $\theta=199/200$, $\sum v=6$, $w\le1194$. $\cosh(1/16)\le512/511$ termwise from $(2k)!\ge2^k$. $\theta\cosh(1/16)\le12736/12775$, and $39/12775>1/400$. Prefactor $4\cdot2\cdot1194\cdot400=3820800<2^{22}$. Time steps change midpoint time by at most $3/2$, since all square vertices are in one time layer. Bad layers are $0$ and $n-1$, at distance at least $(n-4)/2$. The rate is $e^{-(n-4)/48}$. HOLDS.
- Free energy. The derivative of $2\log Z(n)-\log Z(2n)$ is $2nv\sum_o(\bar x_o(n)-\bar x_o(2n))$, at most $12nv\cdot2^{24}e^{-(n-4)/48}$. Integrating over $[0,s]$ with $s<1$ gives $2^{28}nve^{-(n-4)/48}$ with room. $2G(n)-G(2n)\ge G(n)$. At $n=2^{17}$: $2^{105}e^{-32767/12}<e^{-2657}<e^{-2500}$. Taking roots as $n\to\infty$ gives $m\ge1/48$. HOLDS.
- Scope. Untwisted Wilson on the spatial cube $(2^{20})^3$, time period $n\ge6$. The square has $N=2^{20}-2$ vertices per side in two spatial directions. The two planar periods equal $N+2$, as required. The third spatial period ($2^{20}$) and the time period are at least six. The square comparison holds for every fixed sign set. The trace identity $Z(n)=\operatorname{Tr}T^n$ on the gauge-invariant space is untwisted. So the scope covers this cube. Its use of $Z(n)$ includes all spatial flux sectors of the invariant space, so $m$ is the full first gap.

## 6. The $2^{-73}$ TR step (7) and the characteristic (9): HOLDS (one wording correction)

- U′ (`library/gap-vir-sc.md` Corollary U′) is a bound on $s(DD(\psi)-DD(\psi_0))$ for **every** unit eigenvector orthogonal to $\psi_0$. That is exactly $s\,d_i$ in the note's notation. So it needs no branch argument. The shifted and unshifted weights give the same differences. On $[12/25,1/2]$: $1/(s\log(4/s))\le0.983<2$ and $9+12/\log(4/s)\le14.78<15$. HOLDS.
- Propagation of the gap. $(e^{2s}E)'\ge-15ve^{2s}$ on each analytic piece gives $m(x+h)\ge e^{-2h}m(x)-15vh$. Exact: $15v\delta=15/8192<1/256$ and $(15/16)/48-1/256=1/64$, with strict inequalities. So $m>1/64$ on $[x,x+\delta]$. HOLDS.
- Rate. $d_i\le2E_i+15v\le(2+960v)E_i$ for every excited $i$, so $\sum r_i^td_i\le Q\sum r_i^tE_i$ with $Q=2^{70}=1024v$. With (1) at real $t\ge20$ this gives (7). $Q\delta=1/8$. HOLDS.
- TR with $t_0=A=2^{17}$ on $[x,x+\delta]$: $G(Ae^{1/8};B;x+\delta)\le G(A;B;x)<e^{-2500}$. $Ae^{1/8}<a=2^{19}$. $S(a)\le e^{G}-1<2e^{-2500}<1/1650$. With $x=c$ the endpoint $49/100+2^{-73}$ is included. Corollary TR1's gap step then gives $m(L^3)\ge0.12/b$ for $L\ge2^{25}$ at that coupling, given Theorem SH. HOLDS.
- (9). Exact: on the first segment, $t$ goes from 20 to $20e^{L_0}=A$. The linear ramp down adds $1/16$. The ramp up on $[x-\delta,x]$ adds $Q\delta/2=1/16$. The flat part $[x,x+\delta]$ adds $1/8$. So the times are $A$, $Ae^{1/8}$, $Ae^{1/4}$, and $L_0+1/4=9.04<\log(a/20)=10.17$. On the first segment B1 with $m\ge1/48$ from (6) gives a rate at most $12800+720v<K_0=L_0 2^{90}$. Afterwards $t\ge A$, so $G(t(s);s)\le G(A;s)<e^{-2500}$. The lower bound $G(20;B;s_0)>e^{-1500}$ uses the spin-one-half deleted square: $I_2/I_1\ge s_0/8=1/204800>2^{-18}$, energy below $72\log2+26s_0<50<73$. The upper bound $0.00037$ is Corollary TR1 with $b=2^{20}$, $t_0=\lceil\log_2b\rceil=20$. HOLDS.
- (9) is an absolute comparison on the flat part, not literal (VIR_K). The note says this. Since the path value stays below $0.00037<0.000505$, the first-exit form (Remark BAND, checked in `library/gap-r11-thermal-solve-fable-check-astra62.md` (ii)) holds vacuously on the whole path. That is the same content as the direct seed and adds nothing beyond (6) and (7).
- Wording correction. The summary says the rate $2^{70}$ "spends 1/8 of the log-time budget". It spends log-time $1/8$, out of a budget $\log(a/20)\approx10.17$.
- Remark on content. (6) alone already gives the seed on this cube at every $s\le49/100$, so it already crosses $2419/5000$. Theorem TR adds only the last $2^{-73}$. The new mathematics in the row is the finite-square boundary loss in (6) at $N=2^{20}-2$, which the large-$N$ scopes of rows 1854 and 1889 did not give.

## 7. Does a band endpoint move for the Lean consumer? No.

- The Lean consumer (`lean/gapchain`, `Stage2.massGap_of_expClusters`, receipt RECEIPT-2) needs `ExpClusters` along the calibrated couplings, indexed by the cutoff. The row gives one fixed bare coupling interval, $(0,49/100+2^{-73}]$, on one cube family. It supplies zero calibrated passing cutoffs, as the strong-edge rows do.
- Strong bare Wilson edges on file (`library/gap-band-ledger-opus.md`): height $0.52021$ (two planar periods $\ge2^{31}+2$), wide scope $0.4838$. The row's endpoint $0.49+2^{-73}$ is below the height edge. It is above $0.4838$ only in the narrow scope of the untwisted cube $(2^{20})^3$ (seed) and of cubes $L\ge2^{25}$ (gap, through Theorem SH). That is a scope gain of the strong-coupling kind, not a band endpoint.
- The effective-action endpoint ($11/25$), the weak edge (above $2^{2800}$) and the middle are untouched. Literal (VIR-band) from $1/25600$ to $11/5$ stays open. The note says so.

## Process notes

- The note's new arithmetic has no in-repo compute or Lean receipt. My exact checks were scratch checks outside the repo. Under the lane rule of 11-13 they do not count as the verification of a landed proof.
- I did not open row 1635 (`library/gap-vir-down-e2-neon.md`). The note credits it but the proof of (2) does not use it.
- I did not open the TeX sources of the outline cited in the repo-search section.

## Summary table

| Item | Verdict |
|---|---|
| 1. Slope bound (2) | HOLDS |
| 2. Pressure (3), (4) | HOLDS |
| 3. Deleted-plaquette level, (5) | HOLDS |
| 4. "(5) uses a property TWIN lacks" | HOLDS WITH CORRECTION: a remark only, and misplaced. (5) holds for TWIN with other constants. The TWIN test is passed by the entrance (6), whose von Mises-Fisher price fails for TWIN; degree $2j$ enters U′, used in (7). |
| 5. Cold entrance (6) on $(2^{20})^3$ | HOLDS (scope covers the untwisted cube; boundary split at reading level, as in check 1910) |
| 6. TR step (7), endpoint (8), characteristic (9) | HOLDS WITH CORRECTION (wording "1/8 of the budget") |
| 7. Lean consumer | No endpoint moves |

VERDICT: HOLDS WITH CORRECTIONS. (2)-(5), the cold entrance (6) through 49/100 on the untwisted cube (2^20)^3 with m >= 1/48, the 2^-73 TR step (7) to 49/100 + 2^-73 and the characteristic (9) all hold (exact arithmetic rechecked; the boundary split of (6) accepted at reading level). The claim that (5) uses a property TWIN lacks is only a remark and is misplaced: (5) has a TWIN analog; the TWIN test is passed by the entrance (6), which must fail for TWIN below J_t. No band endpoint moves for the Lean consumer.
