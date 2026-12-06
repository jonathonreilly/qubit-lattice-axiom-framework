# Row 2290 · Transfer of the nested loop witness to the homogeneous SU(2) Wilson law

Committee Phase J probe. Record checkout `~/ym4d-lead/clone` at `4f6c469b04757eaff3667516622c48425a5472e8`. Primary sources: `library/cmtei-loopwitness-astra62.md` (row 2273), `library/cmtei-checkformL-astra62.md` (row 2266), `library/gap-forml3-astra62.md` (row 2073), `library/gap-crux-sketch-astra62.md` (row 2045), all under `.claude/science/physics-loops/ym4d-hard-route-20261030/`. Author of this probe: Claude Opus 5.5 (laptop subagent). Every PROVED item below is a hand proof by this author unless a checker is named. No independent review.


**Verdict.** Yes. The nested finest-shell obstruction survives passage to the actual homogeneous SU(2) Wilson law, on every weak trajectory with $\beta_R\to\infty$ and $(1+\log\beta_R)^2\le N$ (and in fact whenever $\log\beta_R=o(2^R)$). I re-derived the nested replacement test and row 2273's free-energy transfer (7W) line by line and found no error. The loss from the Gaussian value is volume-uniform. It is smaller than the margin once $\log\beta\ge2^{19}$ with sharp constants, or $\log\beta\ge2^{22}$ with row 2273's constants. The Lean kernel checked both explicit thresholds. The free margin is re-derived by a real-space projection, a different calculation from row 2273's Fourier/Jensen bound. It gives $\kappa^2\ge49/307$, slightly better than $1/7$. Both witnesses survive. The result is an exclusion at the last shell, one cutoff at a time. It gives no many-shell statement at one cutoff.

**Independence.** The Gaussian margin uses a different data path (real-space test potential, exact integers, Lean). The Wilson transfer uses the same method as row 2273 (tilted free energies on periodic torus and cut boxes, boundary-rank determinant). The brief proposed that method. My check is a second derivation of the same argument by a different author. By the working rules it is **not** an independent derivation. I tracked every constant myself and record where my constants differ.

## 1. The nested replacement test, with centering for arbitrary packet marginals

**PROVED (author's re-derivation; agrees with row 2273 lines 49–96 and row 2266 (I)–(III)).**

*Law and the two boundary normalizers.* Let $P_0=\bigotimes_{(p,s)}\rho_{p,s}$ be any positive product over register–shell packets, with arbitrary joint law inside each packet. For cell $x$ let $\sigma_x=\bigotimes_{p\ni x}\rho_p$, $W^\pm_x=\bigotimes_{p\ni x}\rho_p^{(h^\pm_{p,x}-1)/32}$, $B_x=(W^-_x)^{-1}T_x(W^+_x)^{-1}$. In the diagonal frame presentation of row 2073, $B_x$ is diagonal with entries $\sigma_x^{1/16}f_x$, $f_x>0$ local (row 2073 (1); row 2273 line 17). On one register the exponents at a visit add to $(h^-+h^+)/32$. Around the colour circuit the gaps sum to 16 in each direction, so the visits of $p$ give total exponent $32/32=1$. Hence the sewn law is exactly
$$
 dW=\frac{\prod_x f_x}{Z}\,dP_0,\qquad Z=\mathbb E_{P_0}\prod_xf_x .
$$
The two normalizers $W^\pm$ therefore cancel exactly against the packet weights. Only $Z$ survives, and it enters below through the deletion ratios. Physical Haar frame factors have norm one and drop out (row 2073 (7)).

*Cost of returning a cell to the reference.* Two costs appear. Replacing the finest-shell dependence of $f_x$ by its reference conditional mean $\bar f_x=\mathbb E_{P_0}[f_x\mid\mathcal F_{x,<R}]$ costs
$$
 d_x=\|f_x-\bar f_x\|_{L^{16}(\sigma_x)}\le 2\|f_x-1\|_{16}\le2\epsilon,\qquad \epsilon=\frac1{100(\Delta+1)}
$$
(subtract the conditional mean of $f_x-1$; conditional Jensen). Deleting a cell entirely ($f_v\to1$) changes the normalizer by $Z(T-v)/Z(T)\le\exp[1/(50(\Delta+1))]$ inside the ball (row 2273 lines 79–83, checked in row 2266 lines 24–37).

*The test.* Let $X$ be the finest face packet holding the stored chord of the elementary plaquette $P$ at $o=(4,4,0,4)$. Let $Y$ be the shell-$(R-1)$ packet holding the stored chord of the nested $2\times2$ square $W$ at $o$. Both chords lie in one coarse face; both packets are visited by the same two face cells $A_*$. Both stored words carry the same outer conjugation $K_o$ (row 2273 line 13). Put $u(z)=ze^{-|z|^2/2}$ on $\mathbb R^3$, $\phi=u(X_\beta(P)/\sqrt{v_1})$, $\psi=u(X_\beta(W)/\sqrt{v_2})$, and
$$
 c=\mathbb E_{\rho_X}\phi\in\mathbb R^3\ \ (\text{any reference marginal}),\qquad h=(\phi-c)\cdot\psi .
$$
1. Replace $f_x$ by $\bar f_x$ at both $x\in A_*$ and call the normalized law $Q_0$. No factor then reads $X$, so $X\sim\rho_X$ independently of everything else. Hence $\mathbb E_{Q_0}h=(\mathbb E_{\rho_X}\phi-c)\cdot\mathbb E_{Q_0}\psi=0$. This uses nothing about $\rho_X$. It needs no symmetry of the reference, and it needs no statement about the mean of $\psi$ under $Q_0$.
2. Under $W$, a Haar gauge rotation at $o$ rotates $\psi$ and leaves the law invariant, so $\mathbb E_W\psi=0$. Therefore $\mathbb E_Wh=\mathbb E_W[\phi\cdot\psi]=:\mu_W$. The dot product is invariant under the common conjugation $K_o$, so $\mu_W$ is the physical expectation of the physical words.
3. Telescope the two replacements in the unnormalized integral. Use Hölder over the 16 parity colours; cells of one colour read disjoint packets. Then expand the unmarked cells and bound the partition-function ratios by deletion (row 2273 (2), with $M=A_*$, $m=2$):
$$
 |\mu_W|\le C_2\|h\|_\infty\sum_{x\in A_*}d_x,\qquad C_2=(1+\epsilon)e^{2/50+2/94}\le1.0635\ (\Delta\ge32),\qquad \|h\|_\infty\le2/e .
$$
In the ball this gives $|\mu_W|\le (8C_2/e)\epsilon\le3.13\,\epsilon$. The conservative bound $6.28\,\epsilon=6.28/[100(\Delta+1)]$ in the brief is therefore valid with a factor-two slack. Row 2273's "$3.14\max d$" is $2\times$ the sharp $4C_2/e<1.567$; both are upper bounds. At $\Delta=32$, $6.28\epsilon=628/330000<0.0019031$.

*Graph.* $\Delta=80$ for the padded frame graph, $64$ after deleting frame wires (row 2273 line 15). $C_2$ depends on $\Delta$ only through $\epsilon$, and $\epsilon$ decreases in $\Delta$. So every bound proved at $\Delta=32$ holds at 64 and 80.

## 2. The free margin by a different calculation

**PROVED (author; different data path from row 2273's Fourier–Jensen bound and from row 2266's heat-kernel bound).** In one colour of the torus Gaussian, the curvature $F$ is standard Gaussian on $\operatorname{im}d$ (gauge and the four harmonic modes removed). Let $P_T$ be the orthogonal projection onto $\operatorname{im}d$ and let $v$ be the sum of the four positively oriented plaquette basis vectors of the $2\times2$ square.

- $v_1=(P_T)_{pp}=(1-1/V)/2$ exactly. The rank of $d$ on 1-forms is 3 at each nonzero momentum and 0 at zero momentum, so $\operatorname{tr}P_T=3(V-1)$. Translations and axis permutations of the cubic torus make the $6V$ diagonal entries equal.
- $c=\langle e_P,P_Tv\rangle=v_2/4$. The two midline reflections of the square are torus symmetries. Each maps the four subplaquettes into each other and flips the orientations of the subplaquette and of $v$ together.
- $v_2=\|P_Tv\|^2\ge\langle da,v\rangle^2/\|da\|^2$ for **every** integer link field $a$, by Cauchy–Schwarz, since $da\in\operatorname{im}d$. The support of $a$ below fits in a box of side 5, so the bound holds on every torus with $L\ge48$ without wrap-around.

Two explicit fields (Lean-checked, §6):

| Field $a$ | Support | $\langle da,v\rangle$ | $\|da\|^2$ | $v_2\ge$ |
|---|---:|---:|---:|---:|
| 1 on the 8 boundary links, oriented along the loop | 8 | 8 | 56 | $8/7$ |
| 7 on the boundary links; 1 on their 32 copies displaced by $\pm e_3,\pm e_4$; 1 on their 8 in-plane outward copies | 48 | 56 | 2456 | $392/307\approx1.2769$ |

The first row reproduces row 2273's value $8/7$ in real space. The Fourier Jensen bound under weight $B/8$ is exactly this Cauchy–Schwarz test, written in momentum space. The second row improves it. The optimum over larger windows approaches the infinite-volume value $1.369$ (guide only, `testpot.py`).

Then $\kappa=c/\sqrt{v_1v_2}=\sqrt{v_2}/(4\sqrt{v_1})$ and $v_1\le1/2$ give $\kappa^2\ge v_2/8\ge49/307$. With three independent colours the Gaussian nested mean is $M(\kappa)=3\kappa(4-\kappa^2)^{-5/2}$ (row 2273 line 44; I re-derived the determinant $(4-\kappa^2)^{-1/2}$ and the tilted cross-covariance $\kappa/(4-\kappa^2)$). $M$ is increasing on $[0,1]$, since $\frac{d}{d\kappa}[\kappa(4-\kappa^2)^{-5/2}]=(4+4\kappa^2)(4-\kappa^2)^{-7/2}>0$. Therefore, on every torus $L=6N\ge48$:
$$
 \mu_G=M(\kappa_L)\ \ge\ 0.0414\ \ (\kappa^2\ge49/307),\qquad \mu_G\ge0.0388\ \ (\kappa^2\ge1/7),
$$
and the free margins over the ball bound are at least $0.0414-0.0019>0.0395$ and $0.0388-0.0019>0.0369$. CHECKED in Lean (cleared denominators): $0.0414^2\le9s/(4-s)^5$ at $s=49/307$, $0.0388^2\le 9s/(4-s)^5$ at $s=1/7$, both above $628/330000$.

## 3. The interacting law: tilted free energies on periodic and cut boxes

**PROVED (author's re-derivation of row 2273 §§1–4; same method; all steps rechecked).** Write $\ell=\log\beta$, $V=L^4$, $H_z$ for the nested read translated to site $z$, $Z_L(t)=\int e^{-\beta S+t\sum_zH_z}d\mathrm{Haar}$, $\mu_W=\mathbb E_WH_o$, $\mu_G$ its same-torus Gaussian value.

*Measuring the mark.* Translation invariance of the periodic Wilson law and Jensen give $t\mu_W\le V^{-1}\log[Z_L(t)/Z_L(0)]$ for **both** signs of $t$. Only an upper bound on $Z_L(t)$ and a lower bound on $Z_L(0)$ are needed. The scalar factor between $e^{-\beta S}$ and $e^{\frac\beta2\sum\operatorname{tr}U_p}$ cancels in the ratio. So does every chart normalization below (the factor $(\beta^{-3/2}/2\pi^2)^h$ inside $I_m$).

*Gauge fixing and torons.* Partition the torus into boxes of side $m\mid L$. In each box fix the coordinate-path tree to the identity. This is an exact change of variables of all non-tree links, crossing links included, conditional on the tree links. It preserves product Haar and leaves the gauge-invariant integrand unchanged. There is no Faddeev–Popov factor and no Gribov issue. It is a forest, so it imposes no condition on holonomies around the torus. Torons enter $Z_L(t)$ only through the upper bound, where dropping the crossing plaquettes removes every global constraint. In the lower bound I restrict to a neighbourhood of the trivial connection, which is legitimate for a lower bound. Toron sectors are subextensive and never need separate pricing.

*Upper bound on $Z_L(t)$ (cut boxes).* $S\ge0$, so the crossing plaquettes can be dropped. Then the crossing links integrate to one. Marks not contained in the box of their base are dropped. For the nested read a mark at $z$ survives iff $z_1,z_2\le m-3$ in box coordinates, so at most $4m^3$ marks per box are lost; row 2273 allows $16m^3$. *Large fields.* Under the tilted box law, Gibbs' variational identity and a Haar cap of angle $\beta^{-1/2}$ (mass $\ge c_H\beta^{-3/2}$, $c_H=8/(3\pi^3)$) give $\beta\mathbb E S_m\le m^4(48+4|\log c_H|+6\ell+2|t|B)$. Then Markov with $1-\cos r\ge2r^2/\pi^2$ gives (4W): the probability of a plaquette angle above $\delta=\beta^{-2/5}$ **in that box** is at most $p_{\rm bad}$. So a box costs at most twice its good part. A union bound over the torus would fail on the physical trajectory, where $\beta^{1/5}\ll\log V$. That is why the cost is priced per box. On the good part every chord is a product of at most $3m$ conjugated internal plaquettes, so $|u_e|\le\eta=4m\delta$. Word logs differ from signed sums by at most $200\eta^2$ (I get $84\eta^2$). The action error is at most $2000\eta^3$ per plaquette. *Haar Jacobian.* The chart density $(\sin r/r)^2$ is between $e^{-2\eta^2}$ and 1. The mark error is at most $400K\sqrt\beta\eta^2$. Enlarging to the full Gaussian gives (5W).

*Lower bound on $Z_L(0)$ (periodic seams kept).* Crossing links go into caps of angle $\beta^{-1/2}$. Crossing plaquettes cost at most $12$ per crossing link plus $12\sum_{\partial E}|A_e|^2$, with $|\partial E|\le64m^3$. *Determinant by boundary rank.* $Q_+=Q+24\Pi_{\partial E}$ and $\det Q_+/\det Q=\det(I+24Q^{-1/2}\Pi Q^{-1/2})\le(1+1536m^6)^{|\partial E|}$. This uses rank $\le|\partial E|$ and $\|Q^{-1}\|\le64m^6$ (chord $\le4m\|dA\|_2$). The cost per site is $(96/m)\log(1+1536m^6)$, not a bulk logarithm. The good event under the penalized Gaussian fails with probability at most $48m^8\beta^{-1/5}$. This gives (6W).

*Gaussian side (periodic vs cut).* $\operatorname{rank}(P_T-P_B)\le2s$, $s\le12V/m$, and $\|P_T-P_B\|\le1$. Common noise therefore couples torus and box curvatures with $\mathbb E\|F^T-F^B\|^2\le6s$. I re-derived the rank bound: both images lie in $\operatorname{im}P_B\oplus\mathbb R^s$ with codimension $\le s$, and the projections agree on the intersection and on the complement. $\sum_z|J_zF|^2\le17\|F\|^2$. Gaussian concentration for a $K\sqrt{17V}$-Lipschitz function gives $\log\mathbb E_0e^{tS^0_H}\le t\mathbb E_0S^0_H+17K^2t^2V/2$ (interpolation derivation rechecked). *Scalar normalizations.* $\log I_m$ cancels exactly between (5W) and (6W).

*Result.* For $0<t\le1$, once $\eta\le1/32$, $p_{\rm bad}\le1/2$ and $48m^8\beta^{-1/5}\le1/2$,
$$
 |\mu_W-\mu_G|\le \xi_m+\frac{E_{\beta,m}}t+\frac{17K^2}2t,\qquad
 \xi_m=\frac{2\lambda B}m+K\sqrt{\frac{1224}m},
$$
$$
 E_{\beta,m}=2e_\beta+\frac{2\log2}{m^4}+\frac{96}m\log(1+1536m^6)+\frac4m\Big(12+\tfrac32\ell+|\log c_H|\Big),\quad
 e_\beta=12000\beta\eta^3+8\eta^2+400K\sqrt\beta\,\eta^2 ,
$$
with lost-mark constant $\lambda$ ($\lambda=16$ in row 2273, $\lambda=4$ suffices for the nested read). This is (7W) exactly when $\lambda=16$. **(7W) holds as stated.** No constant depends on the number of boxes, so the bound is uniform in $L$. At $t=\sqrt{2E/(17K^2)}$ the last two terms are $K\sqrt{34E}$.

*Lipschitz dependence on the $\beta$-dependent observable.* $H(x,y)=u(x/\sqrt{v_1})\cdot u(y/\sqrt{v_2})$ in the rescaled variables $X_\beta=\sqrt\beta\log U$. Since $\|Du\|\le1$ (eigenvalues $e^{-r^2/2}$ and $(1-r^2)e^{-r^2/2}$) and $|u|\le e^{-1/2}$,
$$
 B\le e^{-1},\qquad K^2\le e^{-1}\big(1/v_1+1/v_2\big)\le0.3679\,(2.0001+307/392)\le1.0404 .
$$
Row 2273's $B=1$, $K=3$ are valid but loose. In group variables the Lipschitz norm grows like $K\sqrt\beta$. It is paid only in the chart term $400K\sqrt\beta\eta^2=6400Km^2\beta^{-3/10}$, which vanishes when $m\ll\beta^{3/20}$. A mark whose $K$ grows with $\beta$ (for example the stacked sign with smoothing $\delta\to0$) is covered if $K=o(\sqrt m)$, $K^2E\to0$ and $Km^2\beta^{-3/10}\to0$.

*Boxes of side $(1+\log\beta)^2$.* The constraints are $\ell\ll m$ (seam caps $6\ell/m$) and $m\ll\beta^{1/40}$ (from $48m^8\beta^{-1/5}\le1/2$, $p_{\rm bad}$, $\eta$). Row 2273's choice $m\in[\tfrac12(1+\ell)^2,(1+\ell)^2]$ meets both. It is not the only choice: any $m\mid L$ in that window works, for example $m\approx\beta^{1/40}$. Larger boxes lower the threshold (guide below).

## 4. Explicit "eventually", and adverse sequences

**CHECKED (Lean 4.36.0 kernel, exact rational arithmetic; the hand reduction is PROVED here).** Write $q=1+\ell$ and assume $q^2\le N$, with $m$ the largest power of two $\le q^2$, so $q^2/2\le m\le q^2$. Each term of the loss has a majorant that decreases for $\ell\ge80$:

- $2\lambda B/m\le4\lambda B/q^2$ and $K\sqrt{1224/m}\le K\sqrt{2448}/q$;
- $(96/m)\log(1+1536m^6)$ decreases in $m$ for $m\ge1$, so it is at most $(192/q^2)\log(1+24q^{12})$;
- $(4/m)(12+\tfrac32\ell+|\log c_H|)\le(8/q^2)(14.8+\tfrac32\ell)$;
- $e_\beta\le(768000q^6+128q^4+6400Kq^4)e^{-\ell/5}$, and the side conditions are $4q^2e^{-2\ell/5}\le1/32$, $5q^8(48+4\cdot2.8+6\ell+2B)e^{-\ell/5}\le1/2$, $48q^{16}e^{-\ell/5}\le1/2$.

The stand-ins are $\log2\le7/10$, $|\log c_H|=\log(3\pi^3/8)\le\log16\le2.8$, $\pi^2\le10$, $\sqrt{2448}\le49.48$, $e^{-1}\le0.3679$, and $e^{-x}\le k!/x^k$ with $k=30$. A check at $\ell_0$ therefore covers all $\ell\ge\ell_0$. The kernel certifies:

| Constants | $\ell_0=\log\beta$ | Loss majorant | Margin |
|---|---:|---:|---:|
| sharp: $K\le1.02$, $B\le0.3679$, $\lambda=4$, $\kappa^2\ge49/307$ | $2^{19}$ | below margin (guide 0.0286) | $0.0414-628/330000>0.0394$ |
| row 2273: $K=3$, $B=1$, $\lambda=16$, $\kappa^2\ge1/7$ | $2^{22}$ | below margin (guide 0.0296) | $0.0388-628/330000>0.0368$ |

The comparison "loss majorant < margin" is checked by squaring after subtracting the two rational terms. So **on every weak trajectory with $(1+\log\beta_R)^2\le N$, the nested Wilson mean exceeds the ball bound at every $R$ with $\log\beta_R\ge2^{19}$**. The ball therefore fails at every such cutoff, for every product reference of the class in §5. With boxes $m\approx\beta^{1/40}$ (needs $m\le2N$) the guide threshold drops to $\log\beta\approx830$. That value is not Lean-checked.

*Adverse sequences.*
- **At the stated growth boundary**, $\beta_R=\exp(2^{R/2}-1)$, so $(1+\ell)^2=N$ and $m=N$. The certified threshold is reached at $R\ge40$. Here the boundary is harmless.
- **The method's true boundary is $\log\beta\asymp N$, not $(\log\beta)^2\asymp N$.** Any $m\le2N$ dividing $L=6N$ is admissible. So the proof works whenever $\log\beta_R=o(2^R)$: take $m$ the largest power of two $\le\min(2N,(1+\ell)^2)$. Past that point, for example $\beta_R=\exp(2^R)$, the seam-cap cost $(4/m)\tfrac32\ell\ge\ell/N$ stays of order one. (7W) then gives nothing. This is a limit of the method, not a counterexample. At fixed $L$ and $\beta\to\infty$ the Wilson law tends to a toron mixture of twisted Gaussians, whose value differs from $\mu_G(L)$ by a finite-size amount. I did not bound that amount.
- **Slow growth.** For any $\beta_R\to\infty$ the bound tends to zero. The threshold is the only cost.
- **Literal physical trajectory.** $\beta_R=1+\frac{11}{3\pi^2}R\log2\approx0.2575R$ (the one-loop asymptotic-freedom form used by row 2273) needs $R\gtrsim e^{2^{19}}$ for the certified threshold, and about $e^{830}$ with large boxes (guide). This is enough for the logic: the ball must hold at all (or cofinally many) cutoffs, and it fails at all large ones. It is far from any practical cutoff.

## 5. What is excluded, and on which trajectories

**PROVED (author), from §§1–4 and row 2273's stacked extension (lines 218, which I rechecked).** Both witnesses survive. Each excludes a different product class.

- **Nested witness.** It excludes every positive reference $P_0=\bigotimes_{(p,s)}\rho_{p,s}$ in the row-2073 frame presentation such that the finest face packet of $P$ (shell $R$) and the shell-$(R-1)$ packet of $W$ are **different independent factors**. The law inside each factor is arbitrary and may depend on the cutoff. Positive local cell factors with exact sewing, shares, compensators and normalizations are all allowed. The excluded statement is $\|f_y-1\|_{16}\le1/[100(\Delta+1)]$ for all cells, at all cutoffs with $\log\beta_R\ge2^{19}$. It survives grouping all same-shell face labels into one packet. A joint fine–coarse packet on that face escapes it.
- **Stacked witness.** It excludes product references in which the ridge and face **finest-shell registers** are independent factors, at the same thresholds after the smoothing argument (loss $\le16\delta+o(1)$; margin $\ge16/(81\pi)-18.256\epsilon$). A joint ridge–face finest packet escapes it, but that packet is still excluded by the nested witness unless the shells are also joined.
- References that share correlated variables between the tested packets, or recodings that change which variables carry the correlation, are outside both. Their existence is compatible with this result.

**Trajectories.** The geometry ($6^4$ periodic array, $N=2^R$, $P$ and $W$ at $o=(4,4,0,4)$ on one coarse face, distinct shell packets, common $K_o$) is literal for every $R\ge3$. The coupling hypotheses define a **class of weak trajectories**: $\beta_R\to\infty$ and $\log\beta_R=o(2^R)$. The explicit bare sequence above is a member. No scale-setting theorem is used. A literal physical cutoff family (bare couplings tuned to hold a quantity at length $b$ fixed) lies in the class iff its bare couplings diverge, i.e. iff row 2045's U1 holds for it. If they do, $\log\beta_R=O(\log R)$ and the growth condition is automatic. This is ARGUED from U1, which is GUESSED (open) in row 2045. The obstruction itself uses only ultraviolet input, $\beta\to\infty$. The physical size of $b$ plays no role.

**Scope.** This is a last-shell statement at each cutoff. Applying it at different cutoffs gives one large $d_{x,R}$ per cutoff. It gives no lower bound on $\sum_{s>r_0}\|D_{x,s}\|_{16}^2$ at one cutoff. A triangular array with one nonzero term per cutoff is consistent with it (row 2273 line 226).

## 6. Verification

**CHECKED (Lean 4.36.0 kernel on the Mac mini, folder `/Volumes/SANDISK SSD/lean-replay/r2290`).** File `R2290.lean`, SHA-256 `6ca1283790dfa7ddefc9e70e2561a9fd8cd29d3f81c93ad3828218b486ecc4dc`; local copy in the scratch folder `cmtej-loop-transfer/`. Command `~/.elan/bin/lean -j1 -M 4000 R2290.lean`. Free memory before each run was 68%. The first run failed: the 48-link potential hit the default recursion depth and the theorem fell back to `sorryAx`. I added `set_option maxRecDepth 100000 in` for that theorem and renamed one unused binder. The final run exited 0 in 5.4 s. Plain `decide` only; no `native_decide`, no `sorry`. A negative-control file `R2290neg.lean` states three false variants (margin $0.0420$ at $s=49/307$; the loss check at $\ell_0=2^{15}$; $\|da\|^2=2455$). `decide` refuted all three (exit 1, three "proved that the proposition … is false" errors). The final axiom report, verbatim:

```text
'R2290.boundary_potential' does not depend on any axioms
'R2290.improved_potential' does not depend on any axioms
'R2290.improved_ratio' does not depend on any axioms
'R2290.margin_two_sources' does not depend on any axioms
'R2290.margin_projection' does not depend on any axioms
'R2290.margins_exceed_ball' does not depend on any axioms
'R2290.lipschitz_sq' does not depend on any axioms
'R2290.jbits_ok_sharp' does not depend on any axioms
'R2290.jbits_ok_2273' does not depend on any axioms
'R2290.threshold_sharp' does not depend on any axioms
'R2290.threshold_2273' does not depend on any axioms
```

What Lean certifies: the two integer test-potential evaluations; the cleared margin inequalities; the Lipschitz arithmetic; the threshold majorants at $\ell_0$. What it does not certify: Cauchy–Schwarz in $\operatorname{im}d$, the exact $v_1$ and $c=v_2/4$, the monotonicity of the majorants, the transcendental stand-ins, and the whole analytic derivation of (7W). Those are hand proofs above. Python files (`testpot.py`, `family*.py`, `threshold.py`, `thrcheck.py`) are guides only, run with `nice` and one BLAS thread. No floating-point value is a proof step.

## 7. Corrections to the record

- Row 2273, "$|M|\le3.14\max_{A_*}d_x$": valid, but the sharp centered constant is $4C_2/e<1.567$. The table's $6.28/[100(\Delta+1)]$ is a valid conservative bound with factor-two slack.
- Row 2273, (7W): correct as stated. Its constants $B=1$, $K=3$, $16m^3$ are loose; $B\le e^{-1}$, $K\le1.02$, $4m^3$ suffice for the nested read.
- Row 2273, growth hypothesis $(1+\log\beta_R)^2\le N$: sufficient. The proof works under $\log\beta_R=o(2^R)$.
- Row 2273, "eventually": the certified threshold is $\log\beta\ge2^{19}$ (sharp) or $2^{22}$ (its constants). On the one-loop trajectory this is $R\gtrsim e^{2^{19}}$.

RESULT: PROVED (author's re-derivation of row 2273's method; not an independent derivation): the nested finest-shell obstruction transfers to the homogeneous SU(2) Wilson law. On every trajectory with $\beta_R\to\infty$ and $\log\beta_R=o(2^R)$, the bound $|\mu_W-\mu_G|\le\xi_m+K\sqrt{34E_{\beta,m}}$ ((7W)) holds uniformly in volume. The Lean kernel certifies that this loss is below the free margin once $\log\beta\ge2^{19}$ (sharp constants) or $2^{22}$ (row 2273's constants). The free margin $\mu_G\ge0.0414$ ($\kappa^2\ge49/307$) comes from a real-space projection, a different data path, also Lean-checked. So the stated register–shell product class cannot meet the ball $1/[100(\Delta+1)]$ at any such cutoff; both witnesses survive. Nothing failed; (7W) is correct with loose constants. First unproved step: a lower bound on many shells at one cutoff ($\sum_{s>r_0}\|D_{x,s}\|_{16}^2\to\infty$), which the last-shell result does not give. Also open: whether a calibrated physical family is weak (row 2045 U1), and the behaviour beyond $\log\beta\asymp N$. The Jaffe–Witten mass gap is not addressed.
