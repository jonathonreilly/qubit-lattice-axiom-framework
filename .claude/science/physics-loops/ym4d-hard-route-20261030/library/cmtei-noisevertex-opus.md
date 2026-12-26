# FINISH row 2276: independent noise registers on an open face, and the first Wilson vertex

Claude Opus 5.5, laptop subagent, 2026-12-06. Committee Phase I probe, brief `brief-noise-vertex.txt`. Author's research note. No other model has checked it. Lane paths are relative to `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030/` at clone head `6562b45fc`. Scripts and outputs: `cmtei-noisevertex-opus/` next to this note (scratch copy; §9).

**Labels.** PROVED: a complete written proof here. CHECKED: by whom. ARGUED: a derivation with a named missing step. GUESSED: an open estimate. CITED: file and line. GUIDE: a floating-point or Monte Carlo number; never a proof step.

**Decision in one paragraph.** Independent finite-range noises fix the free problem completely. On every fine shell the free cell factor is exactly one. Both physical loop-pair covariances (ridge plaquette with face plaquette, plaquette with the nested 2×2 loop) are recovered exactly on sewing. They are carried by shared noise registers, each visiting at most 16 cells of distinct colours. The free density leaks only into the retained factor: the Fejér remainder is massless (cross-cell covariance $\pm1/(\pi^2D^4)$ between same-colour cells, which share no register) and rough at the lattice scale. The first non-Abelian variation then gives a definite answer in two parts. (i) **Obstruction for shares and face factors.** If the variables stay fixed, no share, face factor, compatible counterterm or inverse neighbour factor can remove the cubic. The first-order shell residual of every cell is bounded below by an *extensive* coefficient, $\|D^{(1)}_{x,s}\|_{16}\ge c\,(b/n_s)^2$. On the finest shell, $c\,b^2$ is PROVED with an exact rational $c$, checked by the Lean kernel. This is far worse than the harmonic scenario. (ii) **Compatible cancellation by a change of variables.** A triangular Stein (Malliavin) shift of each fine noise, $\eta_s=\xi_s+g\sum_k\nabla_{\xi_s}F^{(s)}_k/k$, removes the cubic on every fine shell simultaneously, in every incident cell. Its Jacobian has zero first-order term and it needs no neighbour factor. The first-order coefficient of $D_{x,s}$ is then exactly zero for every fine shell. Only the retained field's own cubic is left, in factor 0. The one-vertex result does not extend to (7) of row 2045. After the shift, the order-$g^2$ coefficient is again extensive. A lemma (W) shows the general reason: the first non-vanishing order $k$ with a nonzero local density gives $\|D_s\|\ge c_kg_s^k(b/n_s)^2$. So (7) needs an *exact* non-perturbative multiscale transport. A finite-order cancellation is not enough. Large fields cannot be excluded either: conditional on the running rate (10) of row 2045, a fixed physical cell contains on average $\gtrsim(b/a)^{4-2.23(1-\cos(\delta/2))}$ finest plaquettes with angle at least $\delta$, for every $\delta<4.97$.

## 0. Sources read

- **CITED.** Row 2045, `library/gap-crux-sketch-astra62.md`. The one-cell comparison (1) is at lines 36–50, the colour contraction (2) at 52–59 and the ball (4) at 71–77. The shell martingale (6) with $D_s=B_s-B_{s-1}\otimes\tau_s^{1/q}$, $\Pi_sD_s=0$ is at 114–138. The fine-shell target (7) and its "three parts" recipe are at 142–149. The running rate (10) is at 219–227. The Fejér identity (8), the noise registers ("at most sixteen cubes, all of distinct parity colours", $D\le80$) and "massless pole" are at 159–172. The cubic diagnostic $\langle Z,[X,Y]\rangle$ is at line 174.
- **CITED.** Row 2073, `library/gap-forml3-astra62.md`. The share rule (1) is at lines 22–29. The frame identity (7) is at 131–138. The decorrelation method (3) is at 74–83. The polynomial-regulator density factor $(1-e^{-2\beta})^{-6}$ is at line 158.
- **CITED.** Row 2244, `library/cmteh-dressedshell-opus.md`. The diagonal reduction $\|D_{x,s}\|_{16}=\|\mathbb E[f_x|\mathcal F_{\le s}]-\mathbb E[f_x|\mathcal F_{<s}]\|_{L^{16}(\sigma_x)}$ is at lines 19–26. The ridge/face geometry is at 44–49. The value $G(e_4)-G(e_1+e_4)=0.017219$ is at line 131. Line 120 lists "padding by finite-range Gaussian noise registers" as not covered.
- **CITED.** Row 2256, `library/cmteh-windowtool-opus.md`. Lemma 1 (L1) is at lines 118–136. The nested-loop covariance $V(2)/4=0.342328$ is at line 54. Line 344 GUESSES that in a noise presentation "Lemma 1' would test the order-g cross-shell three-point function … a nonzero value would give tail ≥ c g_{r_0}, the harmonic scenario". §4–§6 below replace that guess.
- **CITED.** Row 968, `library/gap-avgcurv-max.md` line 553 (RESULT): the Polchinski-flow (Bauerschmidt–Bodineau–Dagallier) and Chen–Eldan criteria "both need a supremum over the field or tilt". Row 1218 index, `library/gap-afield-a-max.md` line 183: "the supremum form is false by Theorem D2 (row 977)". I use these only to price §8.
- A bounded grep of `library/` for Malliavin, Stein shift, Knothe and noise registers found no owner of a register-compatible transport of the Wilson vertex. No search of `origin/main` or PR refs was made. This is a gap in the search.

## 1. The construction: which independent variable visits which cell

**Lattice and cells.** Fine spacing $a=1$. Cells are the half-open cubes $[cb,(c+1)b)^4$ of side $b$ (an integer, the cutoff ratio $b/a$), with an even number $\ge6$ per direction on the torus. A plaquette is owned by the cell containing its base point. A cell reads a variable if a plaquette it owns (or a mark it carries) depends on it.

**Regular chart and gauge (frames kept).** Write $U_e=\Omega_v\exp(g\,a_e\!\cdot\!T)\Omega_w^{-1}$ with $T_k=i\sigma_k/2$, $a_e\in\mathbb R^3$, and site frames $\Omega_v$ Haar-distributed. Here $\beta=4/g^2$ and $S=\beta\sum_p(1-\tfrac12\operatorname{tr}U_p)$. Use the *averaged* Faddeev–Popov identity. For any positive weight $w$ and $N(U)=\int d\Omega\,w(U^\Omega)$ (gauge invariant), $\int dU\,e^{-S}O=\int dU\,e^{-S}O\,w/N$ for gauge-invariant $O$. This is exact and positive, so there is no Gribov sign problem. Take $w=\exp(-\tfrac12|d^*a|^2)$. In the exponential chart the law of $a$ has density
$$
\mu(da)\ \propto\ e^{-\frac12\langle a,-\Delta a\rangle}\;e^{-(S(e^{ga})-\frac12|da|^2)}\;J(ga)\;N_0/N(e^{ga}),
$$
with $J$ the Haar density in exponential coordinates. The longitudinal part of $a$ (the image of $d$ on 0-forms) is the **extra Gaussian variable** of this redundant parametrization. Its weight $\tfrac12|d^*a|^2$ combines with $\tfrac12|da|^2$ into the Feynman form $\tfrac12\langle a,-\Delta a\rangle$, $-\Delta=8(1-P)$. The frames are independent Haar registers at sites, visiting the cells that own a plaquette with a corner at that site. As in row 2073 (7), they drop out of every unmarked cell factor exactly. They matter only for open-index marks.

**Noises.** By row 2045 (8), with $N$ dyadic,
$$
a=\sum_{n=1,2,\dots,N/2}\tfrac n4 f_n(P)\,\xi_n\;+\;r,\qquad \operatorname{Cov}(r)=\tfrac18 f_N(P)(1-P)^{-1}\ \text{(non-constant spectrum)},
$$
per colour and direction. Here $\xi_{n,\mu,c}(w)$ are independent unit white noises and $r$ is an independent Gaussian. Take $N/2=n_{\max}\le b/8$. The noise $\xi_{n,\mu}(w)$ enters $a_\mu(y)$ only for $|y-w|_1\le n-1$ ($f_n$ has degree $n-1$). Its readers have base points within $\ell^\infty$ distance $n$ of $w$, so it visits at most $2^4=16$ cells, all of distinct parity colour. Neighbours lie in the $3^4$ block, so $D\le80$ (row 2045 line 172). The **residual** $r$ and the **constant mode** of $a$ are read by every cell. They form factor 0. On a torus of volume $|\Lambda|$, the unprojected noises give the constant mode of $a$ the Gaussian variance $\sum_{n<N}n^2/(16|\Lambda|)$ per component. This is not the physical toron law (§8).

**Normalization.** With $\theta_p$ defined by $U_p=e^{\theta_p\cdot T}$, $S_p=(4/g^2)(1-\cos(|\theta_p|/2))$. The free term is $\tfrac12|F_p|^2$ with $F=da$ per colour, so $\operatorname{Var}F_p=\tfrac12$ per colour in infinite volume.

**Ridge geometry (`visiting.out`, $b=16$).** Use the plane-(1,2) plaquette $p_1$ at base $(2,2,0,0)$ on the ridge $z_3=z_4=0$, owned by cell $(0,0,0,0)$. Its translates $p_1+e_4$ (same cell), $p_1-e_4$ (cell $(0,0,0,-1)$, across the face $z_4=0$) and $p_1-e_3-e_4$ (cell $(0,0,-1,-1)$, across the ridge) are also used, together with the 2×2 loop $W$ at the same base and the plane-(1,4) plaquette at the same base. The four ridge cells $(c_3,c_4)\in\{-1,0\}^2$ are the adjacent cells needed for sewing. Here are the registers on this geometry.

| variable | visits |
|---|---|
| level-1 noise on each link of $p_1$ | the 3 ridge cells $(0,0),(-1,0),(0,-1)$ |
| level-2 noises read by both $p_1$ and $p_1-e_4$ | 8 registers, each visiting 4 cells |
| level-4 noises read by both | 208 registers, visiting 4–13 cells |
| level-8 noises read by both | 4256 registers, visiting 8–16 cells |
| frames at the corners of $p_1$ | the cells owning plaquettes at that corner (≤16) |
| residual $r$, constant mode | all cells (factor 0) |

## 2. Free sewing: exact, with the leak confined to the retained factor

**PROVED (free cell factors).** Take the product reference $P=\gamma$, the standard Gaussian on all fine noises, with the residual at its own Gaussian law. At $g=0$ the physical law of the noises *is* $P$. So the free cell factors are $f^{(0)}_x\equiv1$ on all fine registers, with any shares. By row 2244 lines 19–26, $D^{(0)}_{x,s}=0$ for every fine shell $s$ and every cell, with no closure of any side. The open weighted norm of the fine part is $\|B^{\rm fine}_x-\tau^{1/16}\|_{16}=0$. This is the change the brief asked for. The independent variables are the noises, not the loops. A noise is shared by every cell it reaches, so the cross-register correlation of rows 2244 and 2256 never has to be produced by cell factors.

**PROVED (exact covariance recovery) and the per-level ledger.** With $f\equiv1$, $\mathbb E_P[\Phi(\ell)\Phi(\ell')]$ equals the physical free covariance, by (8). The level contributions $\tfrac{n^2}{16}\langle d^*v,f_n(P)^2d^*v'\rangle$ are exact rationals (`levels.py`). The totals use the infinite-lattice Green function (GUIDE). Per colour:

| pair | level 1 | level 2 | level 4 | level 8 | residual $f_{16}/(1-P)$ | total |
|---|---|---|---|---|---|---|
| $\operatorname{Var}F_{p_1}$ | 1/4 | 7/32 | 11/512 | 0.007381 | 0.00238 | 0.5 |
| $p_1$, $p_1\pm e_4$ (face) | 0 | 7/128 | 703/65536 | 0.002667 | 0.00079 | 0.068875 |
| $p_1$, $p_1-e_3-e_4$ (ridge) | 0 | 1/128 | 657/65536 | 0.001673 | 0.00041 | 0.019923 |
| $p_1$, nested 2×2 loop $W$ | 1/8 | 87/512 | 19107/524288 | 0.008288 | 0.00267 | 0.342328 |
| $p_1$, (1,4)-plaquette at same base | 1/16 | 21/512 | 705/262144 | 0.001179 | 0.00040 | 0.107781 |

The face pair is the row-2244 pair ($4(G(e_4)-G(e_1+e_4))=0.06887$; row 2244 line 131 gives $G$-difference 0.017219). The nested pair is row 2256's $V(2)/4=0.342328$. Both are reproduced. Across the face and across the ridge the level-1 contribution is exactly 0 (no shared link). The covariance is carried by levels $\ge2$ noises that visit both owner cells.

**The leak (offending open terms and sizes).**
1. *Massless retained law* (GUIDE `residual_far.out`). Fine levels have range below $2b$. Hence the covariance of $F_{p_1}$ with its translate by $D=2b$ (a same-colour cell, sharing no register) is carried by $r$ alone. Numerically $D^4\operatorname{Cov}=\mp0.1014$ for $b=16,32,64$, which is the continuum $1/\pi^2$. A presentation inside the ball (1), (3) of row 2045 gives exponential clustering (row 2045 lines 96–98). So the *free* retained factor cannot be put in registers, for any presentation. This is the expected absence of a free mass gap. The noise construction does not move it: steps 2–3 of row 2045 stay as they were.
2. *Rough residual* (GUIDE, table column "residual"). $\operatorname{Var}F^{\rm res}_p\approx0.25,\,0.031,\,0.0098,\,0.0024$ for $N=2,4,8,16$, i.e. $\approx0.6/N^2$, not $O(N^{-4})$. The Fejér remainder obeys $f_N(x)/(1-x)\le2/(N^2(1-x)^2)$, which decays only algebraically in frequency. The retained factor therefore keeps lattice-scale content of relative size $N^{-1}$. A sharper polynomial (Jackson-type powers) would need a different telescoping identity. I did not construct one.
3. *Zero modes.* The non-Abelian vertex sees the constant mode of $a$, which the curl kills only in the Abelian part. Its noise-induced variance is $O(N^2/|\Lambda|)$, and its effect on one cell is $O(1/L)$. The physical toron law is non-Gaussian. Take the infinite volume first, or keep the torons in factor 0.

## 3. The first non-Abelian variation in the chart

**PROVED (the vertex).** For $U_p=U_1U_2U_3^{-1}U_4^{-1}$, BCH gives $\theta_p=g(F_p-\tfrac g2Q_p)+O(g^3)$ with $Q_p=\sum_{i<j}s_is_j\,a_i\times a_j$, $s=(+,+,-,-)$ (the sign follows from $[T_j,T_k]=-\epsilon_{jkl}T_l$). Also $1-\cos x$ has no cubic term. So $S_p=\tfrac12|F_p|^2+g\,\hat v_p+O(g^2)$ with
$$
\hat v_p=-\tfrac12\langle F_p,Q_p\rangle=-\tfrac12\sum_{i<j<t}s_is_js_t\det(a_i,a_j,a_t).
$$
The second form uses $\langle a_k,a_i\times a_j\rangle=\det(a_k,a_i,a_j)$: terms with a repeated link vanish, and for each triple the three placements add to one determinant. GUIDE `cubic_check.py` confirms the coefficient $-1/2$ to six digits on random SU(2) data. So $\hat v_p$ is **multilinear in the four link vectors**, and $V=g\sum_p\hat v_p$ is the $\langle Z,[X,Y]\rangle$ vertex of row 2045 line 174. The Haar Jacobian is $J=1+O(g^2)$ (even). The averaged gauge factor satisfies $\log N=\text{const}+O(g^2)$. This last claim is ARGUED: in the saddle expansion of the $\Omega$ integral the $O(g)$ terms are odd in the fluctuation or are colour traces of $\operatorname{ad}$. The missing step is a non-perturbative control of $N$ (§8). Hence, to first order,
$$
\rho_g:=\frac{d\,\text{physical}}{dP}=1-g\hat V+O(g^2),\qquad \hat V=\sum_p\hat v_p,\qquad \mathbb E_P\hat V=0 .
$$
Here $O(g^2)$ is a statement about Taylor coefficients. The chart remainder is priced in §8.

**PROVED (all contractions vanish).** Every Gaussian contraction inside $\hat V$ vanishes. Pairing two of the three vectors of a determinant with the colour-diagonal covariance gives $\epsilon_{aab}=0$. Hence conditional expectations over finer noises just set them to zero: $\mathbb E[\hat V\,|\,\mathcal F_{\le s}]=\hat V(a_{\le s})$. Here $a_{\le s}$ keeps the residual and the levels $n\ge n_s$, and $\mathcal F_{\le s}$ is generated by them. With owner shares $\varphi_x=\sum_{p\text{ owned by }x}\hat v_p$:
$$
D^{(1)}_{x,s}\;\widehat=\;-\big[\varphi_x(a_{\le s})-\varphi_x(a_{<s})\big],
$$
which is the part of the cell vertex with at least one level-$s$ field. Its conditional mean given $\mathcal F_{<s}$ is zero and its norm is not. This is the cubic diagnostic of row 2045 on the actual open cell. As GUIDE: the ridge plaquette alone has finest-shell coefficient $\|\delta_R\hat v_{p_1}\|_2=0.1415$ (`plaq_coeff.out`).

## 4. Face factors cannot absorb it: the private-register lemma

**Class $\mathcal N_0$.** The noises of §1 are the fixed variables, with product reference $P$. Cell factors $f_x(g)$ depend only on registers visiting $x$, with $f_x(0)=1$ and $f_x(g)=1+g^k\varphi_x+o(g^k)$ in every $L^p(P)$. Exact sewing is required: $\prod_xf_x(g)=Z_g\rho_g$ with $\rho_g=1+g^kR+o(g^k)$. Any shares, face factors with their inverse on the neighbour, compatible counterterms and cell scalars are allowed. A register is *private* to $x$ if $x$ is the only cell that reads it. Let $\Pi_{x,s}$ be the private shell-$s$ registers of $x$, $\mathcal G$ the $\sigma$-algebra of all other variables, $\delta_sX=\mathbb E[X|\mathcal F_{\le s}]-\mathbb E[X|\mathcal F_{<s}]$, and
$$
W_{x,s}:=\delta_sR-\mathbb E[\delta_sR\,|\,\mathcal G].
$$

**Lemma W (PROVED).** In $\mathcal N_0$, $\|\delta_s\varphi_x\|_2\ge\|W_{x,s}\|_2$. Hence $\|D_{x,s}\|_{16}\ge\|D_{x,s}\|_2=g^k\|\delta_s\varphi_x\|_2+o(g^k)\ge g^k\|W_{x,s}\|_2+o(g^k)$.

*Proof.* Expanding the product gives $\sum_y\varphi_y=R+z$ with $z$ a constant. For $y\ne x$, $\varphi_y$ does not depend on $\Pi_{x,s}$. Conditional expectations onto the coordinate $\sigma$-algebras $\mathcal F_{\le s},\mathcal F_{<s}$ only integrate coordinates out, so $\delta_s\varphi_y$ is $\mathcal G$-measurable. Since $\mathbb E[W|\mathcal G]=0$, $\mathbb E[W\delta_s\varphi_y]=0$ for $y\ne x$, and $\delta_sz=0$. So $\mathbb E[W\delta_s\varphi_x]=\mathbb E[W\delta_sR]=\|W\|_2^2$, because $\delta_sR-W$ is $\mathcal G$-measurable. Cauchy–Schwarz finishes the proof. The diagonal reduction of row 2244 (lines 19–26) identifies $D_{x,s}$ with $\delta_sf_x$ in $L^{16}(\sigma_x)$, and $L^2\le L^{16}$ on a probability space. $\square$

A face factor lives on shared registers. The extensive part of the vertex lives on private registers, so a face factor cannot reach it. This is the precise form of "a scalar expectation loses the cubic while the norm sees it".

**Theorem 1 (PROVED; finest shell, exact constant).** In $\mathcal N_0$ with $k=1$, $R=-\hat V$, the finest shell $s=R$ (level $n=1$) and every cell,
$$
\|W_{x,R}\|_2^2\ \ge\ 4b(b-1)^3\cdot\frac{20043}{2097152},\qquad\text{so}\qquad
\|D_{x,R}\|_{16}\ \ge\ 0.1955\,g\,\sqrt{b(b-1)^3}+o(g).
$$

*Proof.* (a) Level 1 has $f_1=1$, so $\xi_{1,\mu}(w)$ is the noise $\xi_e/4$ on the single link $e=(w,\mu)$. Its readers are the six plaquettes with bases $w$ and $w-e_\nu$ ($\nu\ne\mu$). It is private to the cell $[0,b)^4$ if and only if $w$ lies in the cell and $w_\nu\ge1$ for all $\nu\ne\mu$. There are $4b(b-1)^3$ such links (brute-force count for $b=3,4$ in Lean, `priv3`, `priv4`).
(b) For a private link $e$, let $h_e:=\mathbb E[W|\xi_e,\mathcal G]$. The $h_e$ are mutually orthogonal: they are conditionally independent given $\mathcal G$ with conditional mean zero. They are projections of $W$ onto orthogonal subspaces, so $\|W\|^2\ge\sum_e\|h_e\|^2$ (Bessel).
(c) $\hat V$ is multilinear in links and contractions vanish. So $\mathbb E[\hat V|\xi_e,\mathcal G]$ is $\hat V$ with the other private finest noises set to 0, and $h_e=\pm\tfrac12\langle\xi_e/4,\tilde Y_e\rangle$. Here $\tilde Y_e=\sum\sigma\,\tilde a_i\times\tilde a_j$ is the 18-term sum over the other links of the six plaquettes, and $\tilde a$ is $a$ without private level-1 noises. So $\|h_e\|^2=\mathbb E|\tilde Y_e|^2/64$.
(d) *Monotonicity.* Write $\tilde a=b+c$ with $b,c$ independent, colour-diagonal Gaussians, and $\tilde Y=B(\tilde a,\tilde a)$ bilinear. Then $\mathbb E|B(\tilde a,\tilde a)|^2=\mathbb E|B(b,b)|^2+\mathbb E|B(c,c)|^2+\mathbb E|B(b,c)+B(c,b)|^2+2\langle\mathbb EB(b,b),\mathbb EB(c,c)\rangle$. The odd terms vanish, and $\mathbb EB(b,b)=0$ because $\mathbb E[b_i\times b_j]=0$. So the left side is at least $\mathbb E|B(b,b)|^2$. Keep only the level-2 field $b=(1+P)\xi_2/4$, with per-colour covariance $C_2=(1+P)^2/16$. Its values are $9/128,\,1/64,\,1/512,\,1/1024$ at $0,\ e_\mu,\ e_\mu\pm e_\nu,\ 2e_\mu$ and zero elsewhere.
(e) $\mathbb E[(b_i\times b_j)\cdot(b_k\times b_l)]=6(C_{ik}C_{jl}-C_{il}C_{jk})$ for three colours. The 18-term sum gives $\mathbb E|Y^{(2)}_e|^2=20043/32768$ for every direction (`q2_exact.py`). Lean recomputes the sum from the term list with its own covariance table (`Qsum_val`, `EY2_val`). Hence $\|h_e\|^2\ge20043/2097152$. $\square$

**Size on every fine shell** (exact for $n\le2$, GUIDE for $n=4$, `levelscale.out`). Use the same projection with only the next coarser level $2n$ kept. The per-private-site coefficient is $\|h_w\|^2=0.009557,\ 9.160\cdot10^{-4},\ 5.610\cdot10^{-5}$ for $n=1,2,4$, i.e. $n^4\|h_w\|^2=0.0096,\,0.0147,\,0.0144$. The exact values for $n=1,2$ are $20043/2097152$ and $257833286595/281474976710656$. Readers of $\xi_n(w)$ have bases within $\ell^\infty$ distance $n$ of $w$, so at least $4(b-2n)^4$ level-$n$ sites are private. Hence, PROVED for $n=1,2$ and GUIDE beyond,
$$
\|D^{(1)}_{x,s}\|_{16}\ \gtrsim\ 0.24\,g\,(b/n_s)^2\qquad\text{on every fine shell }n_s\le b/8 .
$$
With the full coarse covariance (GUIDE `yfull.out`) the finest per-link value is $0.01704$, larger by the factor 1.78.

## 5. A compatible cancellation: the triangular Stein shift

**Class $\mathcal N_T$.** This is $\mathcal N_0$ plus changes of the independent variables. The change is triangular from coarse to fine and local, and its Jacobian is included.

Fix a fine shell $s$ (level $n_s$). Put $F^{(s)}:=\hat V(a_{\le s})-\hat V(a_{<s})$, a polynomial in $\xi_s$ with coefficients in the coarser variables. Split it by degree in $\xi_s$: $F^{(s)}=F^{(s)}_1+F^{(s)}_2+F^{(s)}_3$. Define
$$
\eta_s=\xi_s+g\,u_s,\qquad u_s=\sum_{k=1}^3\tfrac1k\nabla_{\xi_s}F^{(s)}_k .
$$

**Theorem 2 (PROVED, first order).** (a) $\Delta_{\xi_s}F^{(s)}_k=0$, so $\operatorname{div}u_s=0$. Each $F^{(s)}_k$ lies in the $k$-th Wiener chaos of $\xi_s$, and $\langle\xi_s,u_s\rangle-\operatorname{div}u_s=F^{(s)}$. (b) The Jacobian of the triangular map is $1+g\sum_s\operatorname{div}u_s+O(g^2)=1+O(g^2)$. (c) In the variables $(\eta,r)$ the physical density relative to $\gamma\otimes{\rm law}(r)$ is $1-g\hat V(r)+O(g^2)$. So with any shares of $\hat V(r)$, the first-order coefficient of $D_{x,s}$ is **zero for every fine shell and every cell**. The first-order cell factors depend on factor 0 only. (d) For $n_{\max}\le b/8$ the presentation remains register-compatible: $\eta_m(w')$ is needed only by cells with plaquette bases within $\ell^\infty$ distance $3m\le3b/8$ of $w'$. That is at most 16 cells of distinct colours, $D\le80$.

*Proof.* (a) A second derivative in one coordinate replaces two vectors of a determinant by parallel vectors, which gives zero. A harmonic homogeneous polynomial of a Gaussian lies in its top chaos. Then $\delta(\nabla F_k/k)=-L F_k/k=F_k$ for the Ornstein–Uhlenbeck generator $L$ (Euler's identity plus harmonicity). (b) The map is block-triangular, so its determinant is the product of the diagonal blocks $\det(1+g\nabla_{\xi_s}u_s)$. (c) Push forward $\gamma(\xi)(1-g\hat V)$: the density at $\eta$ is $\gamma(\eta)(1+g\langle\eta,u\rangle-g\operatorname{div}u-g\hat V)+O(g^2)=\gamma(\eta)(1-g\hat V+g\sum_sF^{(s)})+O(g^2)$. Since $\sum_sF^{(s)}=\hat V-\hat V(r)$, this is $\gamma(\eta)(1-g\hat V(r))+O(g^2)$. (d) $u_s(w)$ reads the coarser-or-equal fields on links within $\ell^\infty$ distance $n_s+1$ of $w$. A level-$m$ noise reaches those links from $w'$ with $|w'-w|_\infty\le n_s+m$. A reader of $\xi_s(w)$ has its base within $n_s$ of $w$. Hence the distance is at most $2n_s+m\le3m$. The ball of side $6m+1\le b$ meets at most two cells per direction. $\square$

GUIDE (exact symbolic, `transport_check.out`): on two plaquettes sharing a link, with three shared noise sites and random rational couplings, sympy confirms $\operatorname{div}u=0$, $\Delta F_k=0$ and $\delta(u)=F$.

So **the answer to the brief's absorption test is yes for a change of variables, and no for a face factor** (Lemma W). No inverse factor on the neighbour is needed: the shifted variable is one register, read by all its cells with the same formula. The cubic of the retained field, $\hat V(r)$, stays in factor 0, where it belongs to the retained law.

## 6. The next order and what a one-vertex result buys across scales

**Theorem 3 (PROVED, order $g^2$ after the shift).** Take the presentation of Theorem 2 with the Gaussian reference. Choose the first-order cell factors independent of the fine registers (otherwise $D^{(1)}\ne0$ already). Allow any $O(g^2)$ shares, face factors or counterterms. Then the order-$g^2$ coefficient of the finest-shell residual is extensive:
$$
\|D_{x,R}\|_{16}\ \ge\ g^2\,\frac{\sqrt{120}}{4096}\sqrt{4b(b-1)^3}+o(g^2)\ =\ 0.00535\,g^2\sqrt{b(b-1)^3}+o(g^2).
$$

*Proof.* The first-order cell factors depend on factor 0 only. Hence $\delta_R\sum_y\varphi^{(2)}_y=\delta_RR_2$, and Lemma W applies with $k=2$. Let $K_e$ be the 4th Wiener chaos of the private finest noise $\xi_e$ alone, with constant coefficients. These spaces are mutually orthogonal, lie in the range used in Lemma W, and are orthogonal to $\mathcal G$-measurable functions. So $\|W^{(2)}\|^2\ge\sum_e\|{\rm proj}_{K_e}R_2\|^2$. In $R_2$ only one term has degree 4 in $\xi_e$: the quartic $+\tfrac1{96}|F_p|^4$ of $1-\cos$ in the six plaquettes through $e$, giving $\tfrac6{96}|\xi_e/4|^4=|\xi_e|^4/4096$. The other $O(g^2)$ terms have degree at most 2 in $a_e$. This holds for $\tfrac12\hat V^2$ ($\hat V$ is linear in $a_e$), for the BCH terms ($\langle a_e,[a_e,X]\rangle=0$ and $a_e\times a_e=0$), for $J$, for the transport terms ($u_e$ does not depend on $\xi_e$, and the other $u_j$ are linear in it), and for $\log N$ (brackets with $a_e$ are linear in it). The projection of $|\xi|^4$ ($\xi\in\mathbb R^3$) onto its 4th chaos has squared norm $\|\nabla^4|\xi|^4\|^2/4!=64(3\cdot9+6\cdot3)/24=120$ (Lean `chaos4`, `quartic_coeff`). $\square$

This particular term can be removed by changing the reference of each finest noise to a non-Gaussian product $\gamma\cdot(1+g^2\,{:}|\xi|^4{:}/4096)$, or by a one-link second-order shift. Multi-link order-$g^2$ chaos (for example from $\tfrac12\hat V^2$) can also be removed by a second-order shift. Removal by product references alone is not possible. This is ARGUED, not computed term by term.

**General rule (PROVED from Lemma W).** Suppose that in some presentation the first non-vanishing order of the fine-shell part of $\rho_g$ is $k$, and its projection onto private shell-$s$ registers has a translation-invariant local density with per-site coefficient $c_k(n_s)>0$. Then $\|D_{x,s}\|_{16}\ge g^k\sqrt{\#\Pi_{x,s}\,c_k}+o(g^k)\asymp g^k(b/n_s)^2$.

**How far the one-vertex result extends (the requested statement).**
- *Without the shift* ($\mathcal N_0$). The first-order coefficient is $\gtrsim0.24\,(b/n_s)^2$ on **every** fine shell, not on a sparse set. With $2^{r}=b/n_s$, the tail cost is $15\sum_s\|D_s\|^2\gtrsim15\sum_rg_r^2\,0.06\cdot16^r$, which diverges geometrically. The harmonic scenario of row 2256 line 344 does not occur. The truth is much worse.
- *With the shift* ($\mathcal N_T$). The first-order coefficient vanishes on **all** fine shells $n_s\le b/8$ at once, in every incident cell, with one formula. This is exactly the extent of the one-vertex result. It says nothing about (7). The order-$g^2$ coefficient is extensive (Theorem 3), and by the general rule a truncation at any finite order $K$ leaves $\|D_s\|\gtrsim c_{K+1}g_s^{K+1}4^{r}$. With $g_s^2\asymp1/s$ this grows like $4^rr^{-(K+1)/2}$. So neither "uniform $O(g_s^2)$" nor "$O(g_s)$ on a positive density of shells" describes the noise class. Each order is either zero or extensive.
- *Consequence for the sufficient criterion.* For (7) in a noise presentation, every perturbative order must vanish on the fine shells. The non-perturbative per-block discrepancy at scale $n$ must also be $o\big((n/b)^2\big)$, i.e. geometrically small in the scale ratio, faster than any power of $g_s$. Equivalently, the presentation must be an *exact* coupling of the conditional Wilson law of each fine shell (given the coarser ones, with finer shells integrated) with the product reference, up to errors summable after multiplication by $16^r$. Theorem 2 is the first-order term of such a coupling. It is formally a Knothe–Rosenblatt or Polchinski-type transport. Formal order-by-order existence is ARGUED. At order $K$ the reach is about $(2K+1)n_{\max}$, so $n_{\max}\le b/(4K+4)$ keeps 16-cell visiting sets.

## 7. The observable that pairs with the residual

For $\mathcal N_0$ the pairing test is $W_{x,s}$ itself. On the finest shell it is the explicit sum $\sum_{e\ \rm private}\pm\tfrac18\langle\xi_e,\tilde Y_e\rangle$, an open observable on the private registers of one cell with the boundary indices fixed. It is a polynomial, not bounded. A bounded per-link version $\operatorname{sgn}(\xi_e\cdot\tilde Y_e)$ also pairs nontrivially with $D^{(1)}$, but it loses the extensive factor (as in row 2256's $L^\infty$ Lemma 1). For $\mathcal N_T$ at first order nothing pairs: the coefficient is zero. At second order (Gaussian reference) the test is $\sum_e{\rm proj}_{K_e}|\xi_e|^4$.

## 8. Prices for the actual compact Wilson measure

1. **Exact fine-shell transport (rough-field estimate, GUESSED).** The task is to construct, for each fine shell, a local transport $\xi_s\mapsto\eta_s$ (range $<b/2$ after composition) of the physical conditional law to $\gamma$. Its $L^{16}$ error must be summable after the factor $16^{r}$. The Polchinski-flow route (Bauerschmidt–Bodineau–Dagallier) needs a supremum-type convexity or log-Sobolev bound over fields or tilts. Row 968 (line 553) found that such bounds need a supremum, and the index of row 1218 records that the supremum form is false (row 977). Dobrushin-type quasi-locality needs uniform bounds, which unbounded Gaussian noises and the cubic do not give.
2. **Large fields are dense at the cutoff (PROVED inequality; the divergence is conditional on row 2045 (10)).** Take the exponential Wilson action with $\beta=4/g^2$. Conditional on all other links, $U_e$ has density $\propto e^{\beta\langle u_e,\omega\rangle}$ with $|\omega|\le6$ (six staples, unit quaternions). The event $\theta_p\ge\delta$ is the complement of a cap of $S^3$-radius $\delta/2$. It contains a subset of Haar measure $m_{\rm ann}(\delta,\epsilon)>0$ (an annulus measure) at angle at most $\delta/2+\epsilon$ from the maximizer. Hence $\mathbb P(\theta_p\ge\delta\,|\,\text{rest})\ge m_{\rm ann}\,e^{-(24/g^2)(1-\cos(\delta/2+\epsilon))}$, and
$$
\mathbb E_W\#\{p\subset x:\theta_p\ge\delta\}\ \ge\ 6b^4m_{\rm ann}\,e^{-(24/g^2)(1-\cos(\delta/2+\epsilon))}.
$$
For the polynomial regulator with $M\ge8\beta$, the six local tail bounds of row 2073 (line 158), applied to numerator and denominator, change this by a factor at least $(1-e^{-2\beta})^{12}$. If the trajectory obeys (10), then $1/g^2\le(2b_0+o(1))\log b+C$ with $b_0=22/(48\pi^2)$. The count is then $\gtrsim b^{4-2.229(1-\cos(\delta/2))-o(1)}\to\infty$ for every $\delta<4.97$ rad. Examples: exponent 3.35 at $\delta=\pi/2$, 1.77 at $\delta=\pi$ (constants GUIDE). So a chart-based (Taylor) transport is wrong on $\gtrsim b^{3.3}$ plaquettes of every cell. The transport of item 1 must be exact on large fields and work on the compact group, not in the exponential chart.
3. **Gauge fixing (ARGUED).** $N(U)$ is positive, so the averaged identity has no Neuberger-type zero. But $\log N$ is non-local from order $g^2$: the ghost loop $\operatorname{tr}(\Delta_0^{-1}M_1\Delta_0^{-1}M_1)$ and a tree-level quartic with $\Delta_0^{-1}$ kernels. Splitting $\Delta_0^{-1}$ by the same Fejér identity leaves a coarse kernel that couples fine fields of different cells. This is a second leak, at order $g^2$, of unknown size. Non-perturbatively, gauge excursions away from the constant frame have weight $e^{-c/g^2}$ per site and, by the count in item 2, are not rare per cell.
4. **Retained modes (GUESSED, unchanged from row 2045 steps 2–3).** Factor 0 holds the massless Fejér remainder (with its rough tail $\approx0.6/N^2$), its own cubic $\hat V(r)$ and the zero modes. It is not register-presentable at $g=0$ (§2 leak 1). The enclosure of step 2 must also cover the rough tail. Nothing in this probe produces a mass.
5. **Finite rank.** Gaussian registers are continuous. The colour Hölder (2) and the martingale inequality (6) of row 2045 hold in the commutative $L^q$ form used here. A finite-rank version needs quadrature, which is not exact for the non-polynomial chart action. That error is not estimated.

## 9. Verification

Scripts and outputs are in the scratch folder `cmtei-noisevertex-opus/` (floating point is GUIDE only; Python with `OPENBLAS_NUM_THREADS=1`):
- `cubic_check.py`: order-$g$ coefficient $-1/2$ (ratio $-0.49999$ in 3 trials).
- `levels.py` → `levels.out`: exact per-level covariances and Green totals (§2 table).
- `residual_far.py` → `residual_far.out`: $D^4\operatorname{Cov}=\mp0.1014$.
- `visiting.py` → `visiting.out`: register visiting sets (§1 table).
- `q2_exact.py`: $\mathbb E|Y^{(2)}_e|^2=20043/32768$ (exact, all four directions).
- `yfull.py` → `yfull.out`: full-covariance value 1.0908.
- `levelscale.py` → `levelscale.out`: $n^4\|h_w\|^2$ for $n=1,2,4$.
- `plaq_coeff.py` → `plaq_coeff.out`: 0.1415.
- `transport_check.py` → `transport_check.out`: symbolic Stein-shift identities.
- `green.py`: $G(0)-G(e_1)=0.125000000$ (exact $1/8$).

**Lean (Mac mini, `/Volumes/SANDISK SSD/lean-replay/r2276/R2276.lean`, SHA-256 `cc55e474708c3850418688fdf503eb0fab04c77986d6dc19bd156c5a356b7f19`, 67% memory free).** The run was `~/.elan/bin/lean -j1 -M 4000 R2276.lean` with Lean (version 4.36.0, arm64-apple-darwin24.6.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release), core only, plain `decide`, `set_option maxRecDepth 200000`. It exited 0 in 1.1 s. The first run, without the recursion option, failed with "maximum recursion depth" and is not used. The kernel checked:
- `Qsum_val`: the 18×18 sum over the generated term list with Lean's own $C_2$ table equals 106896 (units $1024^{-2}$). The term list itself was generated by `common.py`, so the geometry is not independently checked.
- `EY2_val`, `hlink`: the arithmetic giving $20043/32768$ and $20043/2097152$.
- `priv3`, `priv4`: brute-force private-link counts $4b(b-1)^3$ for $b=3,4$.
- `chaos4`: the value 120.
- `quartic_coeff`: the value $1/4096$.

Axiom report, verbatim:
```
'Qsum_val' does not depend on any axioms
'EY2_val' does not depend on any axioms
'hlink' does not depend on any axioms
'priv3' depends on axioms: [propext]
'priv4' depends on axioms: [propext]
'chaos4' does not depend on any axioms
'quartic_coeff' does not depend on any axioms
```

**Not machine-checked.** Lemma W, Theorems 1–3, the monotonicity step, the Stein-shift identities (only spot-checked symbolically), the chaos facts, the large-field inequality, and the statement $\log N=\text{const}+O(g^2)$ (ARGUED). Lemma W and Theorem 3's enumeration of degree-4 sources are the load-bearing new steps and should get one line-by-line check. No other model has checked anything here.

RESULT: PROVED that unprojected finite-range noise registers (each fine noise visits ≤16 cells of distinct colour, $D\le80$) give free cell factors exactly 1 on every fine shell. Both physical loop-pair covariances (ridge–face 0.06887, plaquette–nested loop 0.34233) are recovered exactly on sewing through shared registers. The open fine-shell norm is 0. The free density leaks only into factor 0: the Fejér remainder is massless ($\pm1/(\pi^2D^4)$ between same-colour cells, GUIDE) and rough ($\approx0.6/N^2$, GUIDE). PROVED (Lemma W, Theorem 1, Lean-checked constant): with fixed variables, no share, face factor or counterterm removes the order-$g$ vertex. The first-order finest-shell residual is $\ge0.1955\,g\sqrt{b(b-1)^3}$, extensive like $(b/n_s)^2$ on every shell. PROVED (Theorem 2): a triangular Stein shift with zero first-order Jacobian cancels the cubic on all fine shells in every incident cell at once, leaving only the retained cubic. PROVED (Theorem 3): after that shift the order-$g^2$ coefficient is again extensive, so the one-vertex result extends to the first-order coefficient on all fine shells and to no shell of (7). FAILED: no uniform bound on any shell. First unproved step: an exact, local, non-perturbative transport of each fine shell's conditional Wilson law to the product reference, with $L^{16}$ error $o((n/b)^2)$ per block. It must hold on the large-field plaquettes, which, conditional on (10), number $\gtrsim(b/a)^{3.3}$ per cell at angle $\pi/2$.
