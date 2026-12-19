# Row 2285 · Check of the column, seam and neutral-crossing tools of rows 2261 and 2272

Checker: Claude Opus 5.5 (laptop subagent), cross-provider on two gpt-6.2-astra max notes. No other model took part in this check.
Record read at `~/ym4d-lead/clone`, commit `80368e2cbf061170e8fbbbc5eced5265fd67d8a1`.
LANE = `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`.
Objects: `LANE/library/cmtei-boxgap-astra62.md` (row 2261, "BG") and `LANE/library/cmtei-signedseams-astra62.md` (row 2272, "SS").
Not checked, as the brief says: the claim at the single coupling 0.816009492 (SS lines 7 and 89–163).

Labels: PROVED = re-derived here line by line. CITED = file and line given, with its check status. GUIDE = numerics, never a proof step.

## Object A (row 2261)

| Step | Verdict | Evidence (summary; details below) |
|---|---|---|
| A1. Eq. (1), contraction by $\tanh\beta$, scale | **HOLDS** | Re-derived. One step is Birkhoff's projective contraction: a kernel whose four-point log cross ratio is at most $\Delta=4\beta$ contracts the Hilbert oscillation by $\tanh(\Delta/4)=\tanh\beta$. The secant bound $(1-l)(u-1)/(u-l)$ and its AM–GM maximum $(\sqrt R-1)/(\sqrt R+1)$ are exact (maximiser $u=\sqrt R$). Cross ratio $\Rightarrow$ (1) by integrating $p(x,y)p(x',y')\le e^{\epsilon}p(x,y')p(x',y)$. Scale: $\epsilon_C\le 12\beta V\exp(-2(D-1)e^{-2\beta})$, and $e^{-2\beta}\ge D^{-2\kappa}$ with $2\kappa<1$ eventually. Scope note C1. |
| A2. Eqs. (2)–(5) | **HOLDS** | Re-derived. (2): transverse eigenvalue $\mathbb E\sin^2\theta/3$, mixed entries zero; the angular-integral bounds are correct. (3): uniqueness of the word containing both marks, no shared plaquette, ANOVA interaction part $2(x-\mathbb Ex)^{\mathsf T}R(y-\mathbb Ey)/\sqrt{2V}$, $\operatorname{tr}(P_{v^\perp}P_{w^\perp})=2+(v\cdot w)^2$, $\kappa\le6\beta$. (4): $1-\cos z\ge\frac{11}{24}z^2$ on $\lvert z\rvert\le1$, Fejér kernel, $1/d\le1/b$. (5): exterior contains slice 0. Optional sharpening C2. |
| A3. T4 at fixed coexistence actions | **HOLDS WITH CORRECTION (scope)** | The crossing half is re-derived here (one-link density $\ge(m/M)^6$ Haar, so covariance $\succeq(m/M)^6I/4$, $\sigma_\eta^2\ge c_0(m/M)^{12}/2$). The "entrance fails" half is CITED: Lemma TW, row 2241, author only (Opus). Its inputs are checked rows 1953/1958, 1948/1952 and 2206. Its J = 4 integer step was kernel-checked again here. What is refuted is only the implication from the restricted crossings. The full neutral infimum (9) of row 2252 is not refuted, and neither is the ordinary sign test. See the A3 section. Corrections C3–C4. |
| A4. Gaussian Maxwell, $\operatorname{Var}G\le C/\beta^2$ | **HOLDS** | Re-derived. $F=dA\sim N(0,\beta^{-1}P_{\mathrm{im}\,d})$. The chair loop bounds two faces, so its trace is $2\cos(\ell\cdot F)$ with $\lvert\ell\rvert^2=2$. Gaussian Poincaré gives $\operatorname{Var}f\le\mathbb E[\nabla f^{\mathsf T}\Sigma\nabla f]\le\beta^{-1}\mathbb E\lvert\nabla f\rvert^2$. Face-wise Cauchy–Schwarz gives $\mathbb E\lvert\nabla G\rvert^2\le C/\beta$. The bound is uniform in the torus and holds for every $\beta>0$. |

## Object B (row 2272)

| Step | Verdict | Evidence (summary; details below) |
|---|---|---|
| B1. Two-cut identity and $\partial_s\partial_t\log Z$ | **HOLDS** | Re-derived. Half trace of (1) $=B^b\cdot C^{b\oplus\epsilon_u}$. The swap increment is $-\beta(B^0-B^1)\cdot(C^0-C^1)$. Layer relabelling $d_u$ sends $\epsilon_u\mapsto\epsilon_u\oplus d_u\oplus d_{u+1}$, which preserves Haar and the parity of $\sum\epsilon$. So $Z(0,0)=Z(1,1)=Z(n,\Sigma)^2$ and $Z(0,1)=Z(1,0)=Z(2n,\Sigma)$. The action is affine in $(s,t)$ because $J_0,J_h$ live on distinct temporal layers. The corner sum gives $2[2F(n)-F(2n)]=2A_i$. |
| B2. Eq. (8) and the price $48V\beta^2k_{n,\beta}$ | **HOLDS** | Re-derived. Gaussian identities: $e^{-2\beta}\int e^{w\cdot(A+B)}d\gamma_\beta=e^{-\beta(1-A\cdot B)}$, and $w\cdot(U_1U_2)=(U_1^{-1}w)\cdot U_2$. Given $E$, the edge histories are independent. The total-covariance split is exact. There are four open arcs of lengths $h-1,h-1,n-h-1,n-h-1$. Then TV $\le\tanh(\Lambda/2)$, and Popoviciu gives $\frac14(8\beta)(8\beta k)=16\beta^2k$, times $3V$ edges. |
| B3. Localization, eq. (9), eq. (10) | **HOLDS** | Re-derived. Each free-end message differs from a pinned one by log oscillation $\le\Delta_\ell$. Four messages give joint oscillation $\le4\Delta_\ell$, so TV $\le\tanh\Delta_\ell$ and $\lvert m-\widehat m\rvert\le8\beta\tanh\Delta_\ell$. Two replacements cost $\le2\cdot8\beta\tanh\Delta_\ell\cdot4\beta$, times $(3V)^2$ pairs, which is $576V^2\beta^2\tanh\Delta_\ell$. (10) is exact: given all links $U$, the auxiliaries of distinct plaquettes are independent, and the two collars use disjoint layers. Use note C6. |
| B4. Mesh section, $D^ME_\ell\to0$ | **HOLDS** (given the cited bare inputs) | Re-derived: $\Delta_\ell\le4\beta e^{-2(\log D)^2}$, $k_{n,\beta}\le\Delta_{h-1}\le4\beta\exp(-2D^{-2\kappa}(h-2))$, $\ell=o(D)$, and the bounds are monotone in $\beta\le\kappa\log D$, so uniform in $P$. Bare inputs: October running uniform in the period, read in the release source at the pinned revision (not kernel-replayed). $1/a_N$ is an odd integer, so $D=4/a_N\in\mathbb Z$. SA slope on the full tail via a kernel-checked theorem. See C5. |

No step FAILS. No K2.

---

## A1 in detail

**PROVED (checker).** Freeze $\eta$. In the temporal-gauge cylinder law of row 2252, eq. (2), a selected column $e$ has pair factor $\exp(\beta x_u\cdot x_{u+1})$. With temporal links kept, the factor is $\exp(\beta x\cdot R_jy)$ with $R_j$ orthogonal. The other factors are one-time fields: no spatial plaquette meets two selected edges, and a temporal plaquette meets only two copies of one edge. Columns are therefore independent given $\eta$.

Contraction. Fix outputs $w,w'$. The row ratio $z\mapsto K(z,w)/K(z,w')$ has $\operatorname{osc}\log=\operatorname{osc}_z\,\beta z\cdot R(w-w')=2\beta\lvert w-w'\rvert\le4\beta$. Interpolate $h_s=g(f/g)^s$. Then $\partial_s\log(Kh_s)(w)=\mathbb E_{w,s}[\log(f/g)]$. The two tilted laws at $w,w'$ have likelihood ratio with max/min $\le R=e^{4\beta}$. For a ratio $\lambda\in[l,u]$ of $Q$-mean one, $(\lambda-1)_+\le(u-1)(\lambda-l)/(u-l)$ by convexity. So TV $\le(u-1)(1-l)/(u-l)$. With $l=u/R$ this is $(u-1)(R-u)/(u(R-1))$. Its maximum over $u$ is at $u=\sqrt R$, with value $(\sqrt R-1)/(\sqrt R+1)=\tanh(\tfrac14\log R)=\tanh\beta$. Hence $\lvert\partial_s[\log Kh_s(w)-\log Kh_s(w')]\rvert\le\tanh\beta\cdot\operatorname{osc}\log(f/g)$. Integrating in $s$ gives the contraction. One-site fields multiply both rows and cancel. The first bond gives $4\beta$ and $t-1$ further bonds contract it, so $\lvert\log\text{cross ratio}\rvert\le4\beta\rho^{t-1}$ per column. Cross ratios multiply over columns, giving $\epsilon_C=4\beta\lvert C\rvert\rho^{t-1}$. Integrating $p(x,y)p(x',y')\le e^{\epsilon_C}p(x,y')p(x',y)$ over $(x',y')$ gives $p\le e^{\epsilon_C}p_0\otimes p_t$, and the reverse inequality gives the lower bound. This is (1).

Scale. $\log\tanh\beta=-2\operatorname{artanh}(e^{-2\beta})\le-2e^{-2\beta}$. On both calibrated families $\beta\le\kappa\log D$ eventually, for any $\kappa\in(g_1,1/2)$ (sources under B4). With $\lvert C\rvert\le3V\le24D^3$: $\epsilon_C\le96\kappa D^3\log D\,\exp(-2(D-1)D^{-2\kappa})$, which is $o(D^{-M})$ for every $M$. The colouring construction for $C$ is correct: a level set of $(c_2+c_3)\bmod3$ with proper cycle colourings in $\{0,1,2\}$ has no two transverse neighbours.

GUIDE (G1, G2 in `guide.out`): on random 300-point subsets of $S^3$ with random orthogonal $R$ and random fields, the worst one-step ratio was well below $\tanh\beta$ at $\beta\in\{0.1,\dots,4\}$. The $t$-step cross ratio stayed $\le4\beta\tanh^{t-1}\beta$ (max 0.991 of the bound, at $t=1$). No counterexample was found.

## A2 in detail

**PROVED (checker).**
- (2). Put $x=n\cos\theta+u\sin\theta$ with $u$ uniform on $S^2\subset n^\perp$, independent of $\theta$. Then $\operatorname{Cov}=\operatorname{diag}(\operatorname{Var}\cos\theta,\ \tfrac13\mathbb E\sin^2\theta\,I_3)$. The angular density is $\propto\sin^2\theta\,e^{-\kappa(1-\cos\theta)}$. The denominator is $\le C(1+\kappa)^{-3/2}$. The numerator is $\ge c(1+\kappa)^{-5/2}$ on $[s_0/2,s_0]$, where $\kappa(1-\cos\theta)\le1/2$. This is BG's argument and it is correct.
- (3). Positive translate $b$: the direction-2 and direction-3 edges have base $(b_2,b_3)$ in coordinates 2,3, with first coordinates $\{b_1,b_1+1\}$. Containing $e=(a,2)$ forces $b_1\in\{a_1,a_1-1\}$. Containing $f=(a+e_1,3)$ forces $b_1\in\{a_1,a_1+1\}$. Both force $b_1=a_1$ when the period is at least 3. Inverted translate: the direction-2 bases have $(b_2-1,b_3)$ and the direction-3 bases have $(b_2,b_3-1)$, so it cannot contain both marks. A $(2,3)$ plaquette has constant first coordinate, so $e,f$ share no plaquette. The loop product is $xAyB$. Then $\operatorname{Re}(xAyB)=x\cdot\overline{AyB}=x^{\mathsf T}Ry$, where $y\mapsto\bar B\bar y\bar A$ is orthogonal. The interaction part of $F_j$ under independent $x_j,y_j$ is exactly $2\delta x^{\mathsf T}R\delta y/\sqrt{2V}$, with squared norm $(2/V)\operatorname{tr}(K_xRK_yR^{\mathsf T})$. By (2) and $\kappa\le6\beta$ this is $\ge(2/V)\,c_1^2(1+6\beta)^{-2}\,(2+(v\cdot w)^2)$. Summing over $\ge c_0V$ packed pairs (greedy, bounded conflict degree) gives (3).
- (4). For $\lvert u\rvert\le1/b$, $\lvert u(F_j-F_j')\rvert\le1$ and $1-\cos z\ge\frac{11}{24}z^2$ there. So $1-\lvert\varphi_j\rvert^2\ge\frac{11}{12}u^2\operatorname{Var}F_j$ and $\lvert\varphi_\eta(u)\rvert\le\exp(-\frac{11}{24}u^2\sigma_\eta^2)$. The interval bound uses $K(v)=(\sin(v/2)/(v/2))^2\ge(2\sin\frac12)^2>0.91$ on $\lvert v\rvert\le1$, and $d=w+b\ge b$, so the whole frequency window $\lvert u\rvert\le1/d$ lies where line 1 holds. Then $\int e^{-cu^2\sigma^2}du=C/\sigma$.
- (5). $\eta$ contains $X_0$, so $Q_B=\mathbb E[1_{A_I}(X_0)\,\mathbb P(G(X_t)\notin I\mid\eta)]\ge p_B(1-\epsilon)$, and $Q_B/(p_B(1-p_B))\ge1-\epsilon$. Take $\delta_*=1/(4C')$; since $(1+\beta_k)V^{-1/2}\to0$, the ratio is eventually $\ge1/2$.

## A3 in detail: truth and exact scope

**PROVED (checker), the crossing half.** Let $w$ be a continuous, strictly positive class-function plaquette weight with $m\le w\le M$ on the half-trace interval. This holds for the row-1953 weight $w_{b_*}+e^{t_*}w_{Rb_*}$ and the row-1948 weight $\exp(bx+J_pV_p(x))$. Take any cylinder or torus law in which the marked slice $t\ne0$ is interior, so each marked link has its six plaquettes. The one-link conditional density against Haar is $\prod_{p\ni e}w/\int\prod w\ge(m/M)^6$. For every $\ell$, $\ell^{\mathsf T}K\ell=\min_c\mathbb E_h(\ell\cdot x-c)^2\ge(m/M)^6\lvert\ell\rvert^2/4$. The packing, the independence and the unique mixed word are geometric and do not depend on the action. So $\operatorname{tr}(K_xRK_yR^{\mathsf T})\ge4\lambda_x\lambda_y$ gives $\sigma_\eta^2\ge c_w:=c_0(m/M)^{12}/2$, uniformly in volume, exterior, $t\ge1$ and box. Then (4)–(5) give $Q/(p(1-p))\ge1-C_w(\lvert I\rvert+V^{-1/2})$. For (6), take $q=\lceil\sqrt{2V}/\log(2+V)\rceil$ (correction C3); then $u\asymp\log V\to\infty$ and $u/\sqrt V\to0$, so the ratio tends to 1.

**CITED, the entrance half.** "$\Phi_2(D)>1/100$ for every integer $D\ge3$" at these fixed weights is Lemma TW in `LANE/library/cmteg-exit-opus.md` lines 72–83 (row 2241). That row is author only (Claude Opus 5.5) and has not been checked by another model. Its inputs:
- Row 1953 gives $S(a;(2a)^3)\ge1/5041$ for all $a\ge3$ (`gap-wpar-astra62.md` lines 161–171). Row 1958 (Opus) checked it: HOLDS WITH CORRECTION.
- Row 1948 gives (9) (`gap-select-astra62.md` lines 431–444). Row 1952 (Opus) checked it: HOLDS WITH CORRECTION. That check did not re-derive Lemma REG, Theorem S or COV.
- The small-defect contraction $\Phi_2(D)\le1/100\Rightarrow\Phi_2(2^JD)\le16(7/10)^{2^J}/1050$ was checked in row 2206 (`cmte-contraction-opus.md` lines 89–90).

The logic of TW checks out here. By the telescope $\Phi_2=\sum2^{3-i}b_i$ with $b_i\ge0$, and $b_3\ge\log(1+s_D((2D)^3))$ (row 2252 eq. (1)), we get $\Phi_2\ge\log(1+1/5041)\ge1/5042$. Then $J=4$ contradicts $\Phi_2(D)\le1/100$. The integer step was replayed in the kernel here; see the Lean section.

**Exact scope.**
- *Refuted implication.* In the class of positive, continuous, isotropic one-plaquette SU(2) weights on the untwisted 4D torus with positive transfer, the following implication is false:

  > [∃ $\delta>0$ such that, on all four boxes $\Sigma_i(D)$, at every $t\ge1$, every interval event $\{G\in I\}$ with $\lvert I\rvert\le\delta$ has $Q/(p(1-p))\ge1/2$, and the alternating events (6) have ratio $\ge1-o(1)$] $\Rightarrow$ $\Phi_2(D)\le1/100$.
- *Counterexample model and quantifiers.* The weight is fixed independent of $D$: either row 1953 at any $R\ge2^{512}$, $y\ge R$, or row 1948 at any $p\ge p_0(b,d)$. There are $\delta_w>0$ and $D_w$ such that the hypothesis holds for every $D\ge D_w$. Yet $\Phi_2(D)>1/100$ for every integer $D\ge3$. This is a stronger hypothesis than Wilson satisfies, because at calibrated Wilson couplings the width is only $\delta_*/(1+\beta_k)\to0$.
- *What is not refuted.*
  1. The full neutral infimum (9) of row 2252 over family (7). Nothing in the record shows that the twins pass (9). By 2252 (10), (9) is equivalent to a neutral gap on the four boxes. That gap is necessary for the entrance by 2252 (1). GUESSED: (9) fails at a coexistence weight, through a phase-label order parameter with tunnelling-suppressed crossing. This is not proved anywhere in the record.
  2. The ordinary sign test $\{G>0\}$, which needs (7) of BG. Its status at the twins is unknown.
  3. Anything about the homogeneous Wilson law. The twins are not Wilson, and the restricted crossings are true for Wilson too.
- *What the obstruction does establish.* Any crossing estimate whose proof uses only conditional anti-concentration of a sum of independent local fluctuations given an exterior is not selective. Such a proof has constants that depend on the action only through a uniform one-link Haar-density ratio, and it passes at every positive isotropic weight. That covers the narrow-interval and high-frequency tests here, and the private-link loop tests (8) of row 2252. So briefing crossing tests of this kind as a route to the criterion should stop. Stopping all event-crossing work is not justified by A3. The full (9) stays a necessary condition. The step from (9) to the entrance (thermal multiplicity, electric flux) is a separate open step that A3 does not touch.

## A4 in detail

**PROVED (checker).** On $(\ker d)^\perp$, $d$ is injective onto $\operatorname{im}d$. The change of variables gives $F\sim N(0,\beta^{-1}P_{\operatorname{im}d})$. The chair $a\pm C$ bounds the two faces $P_{12},P_{13}$ glued along the edge $(a,1)$ (respectively $(a-e_1,1)$). So $\operatorname{tr}U=2\cos(\ell\cdot F)$ with $\ell$ a signed sum of two faces and $\lvert\ell\rvert^2=2$. Write $(\nabla G)_p=(2V)^{-1/2}\sum_{\ell\ni p}\mp2\sin(\ell\cdot F)\ell_p$ with at most $N_0$ terms per face. Cauchy–Schwarz gives $\lvert\nabla G\rvert^2\le(2N_0/V)\sum_\ell2\sin^2(\ell\cdot F)$, and $\mathbb E\sin^2(\ell\cdot F)\le\ell^{\mathsf T}\Sigma\ell\le2/\beta$. Poincaré for $X=\Sigma^{1/2}Z$ gives $\operatorname{Var}G\le\beta^{-1}\mathbb E\lvert\nabla G\rvert^2\le C/\beta^2$, with $C$ independent of the torus.

## B1–B3 in detail

**PROVED (checker).** The derivations are the ones summarised in the table. Specific points checked:
- *B1.* $\operatorname{Re}(HU'H_y^{-1}U^{-1})=U'\cdot(H^{-1}UH_y)$ by cyclicity and $\operatorname{Re}(pq)=p\cdot\bar q$. The relabelling maps the layer-$u$ plaquette at sheet $b$ to sheet $b\oplus d_u$ with partner $b\oplus d_u\oplus\epsilon_u\oplus d_{u+1}$. The relabelling $d=\mathbf 1_{[1,h]}$ also gives $Z(s,t)=Z(1-s,1-t)$, because each seam layer factor is $L(0)^{1-s}L(1)^s$.
- *B2.*
  - The auxiliary weights do not depend on the links, because $\lvert U_1^{-1}w\rvert=\lvert w\rvert$.
  - The seam factors $e^{sj_{0,e}}$ depend only on $Y=\{U^b_{0,e},U^b_{1,e}\}$ and time links.
  - The four arcs carry no seam because $\epsilon_u=0$ for $u\ne0,h$.
  - $k_{n,\beta}$ does not depend on $(s,t)$ or $E$.
  - The bound needs $h\ge2$; at $n=3$ the note uses $k=1$.
- *B3.* The collars $[-\ell,1+\ell]$ and $[h-\ell,h+1+\ell]$ are disjoint iff $2\ell+2\le h$. The wrap-around side needs $2\ell+h+1<n$, which follows. The Markov property of the column pair given $E$ and the four pins gives the central law as seam × fields × four messages. The pinned-versus-free message bound: for each $p'$, $K(p',y')/K(p',y)\in[e^{-\Delta},e^{\Delta}]\,K(p,y')/K(p,y)$, and mixing over $p'$ preserves this. (10): conditional on all links, the auxiliary law factorises over plaquettes, does not depend on $(s,t)$, and the two readings use plaquettes in disjoint layers.

GUIDE (G5): a single-sheet $S^1$ chain with random fields and a random bounded central score gave $\lvert m-\widehat m\rvert\le0.04\cdot\operatorname{osc}(j)\tanh(\Delta_\ell/2)$, against the two-message analogue of the bound. G4: random likelihood ratios attain the secant–AM–GM bound (ratio 1.000000) and never exceed it.

## B4 in detail, and the bare inputs

**PROVED (checker), given the inputs.** $\ell-1\ge e^{2\beta}(\log D)^2$, so $\Delta_\ell\le4\beta e^{-2(\log D)^2}$. Also $k_{n,\beta}\le\tanh\Delta_{h-1}\le4\beta\exp(-2D^{-2\kappa}(\lfloor D/2\rfloor-2))$. So $E_\ell\le C D^3\beta^3e^{-cD^{1-2\kappa}}+C D^6\beta^3D^{-2\log D}$. Every bound used is nondecreasing in $\beta$ on $(0,\kappa\log D]$, and $2\ell+2\le h$ holds uniformly there. So $D^ME_\ell\to0$ uniformly in the period.

**Bare inputs checked.**
- *October family (CITED; release source read at the pinned revision `3456e5e7…`, fetched with `gh api` into `cmtej-checkcolumntools/openai-src/`; not kernel-replayed).*
  - `PublicWilson.lean` L25–34: the energy is $1-\operatorname{Re}\operatorname{tr}U_p/(n+1)$, the normalized half trace for SU(2).
  - `ChallengeSpec.lean` L11–15: `running` is "∀ᶠ N, ∀ p, $\lvert\beta(N,p)/\log(\mathrm{mesh}\,N)^{-1}-\mathrm{slope}\rvert<\varepsilon$", which is uniform in the period.
  - `HierarchyBridge.lean` L16–24 (`regular`) fixes the slope as $2b_0$.
  - `RawAxis.lean` L13–14: $b_0=11C_A/(48\pi^2)$.
  - `Colors.lean` L180–184: $C_A=-\sum_i\operatorname{tr}(\mathrm{ad}_{b_i}^2)/\dim$. Physical unit colours map to matrices of Frobenius norm² 2, that is $i\sigma_a$. $\mathrm{ad}_{i\sigma_a}$ has eigenvalues $\pm2i,0$, so $C_A=24/3=8$ and the slope is $11\cdot8/(24\pi^2)=11/(3\pi^2)<1/2$ (checker's own calculation).
  - $1/a_N=\prod B_i$ is an odd integer, so $D=4/a_N\in\mathbb Z$ (row 2242 lines 11–13, CITED).
- *Sussman–Alpöge family (CITED, kernel-checked by others).* `su2_fixed_observable_cutoffs_at_fixed_offset` (`PurIo.lean` L392–405): every infinite set $A$ of depths contains a strictly increasing $K_j$ with $\beta_{K_j}/(K_j\log L)\to11/(3\pi^2)$. `lean/gapchain/RECEIPT-purio.md` L47 records `[propext, Classical.choice, Quot.sound]` (Lean 4.33.1). The full-tail limit follows by the subsequence argument stated in SS. Checked here: a set with ratio at distance $\ge\varepsilon$ would itself be a valid $A$. With $D=rL^K$, $\log D=\log r+K\log L$.

---

## Corrections and use notes

- **C1 (A1, scope).** Eq. (1) is for the open cylinder. On a time circle of period $n$ the second arc adds to the cross ratio: $\epsilon_C=4\beta\lvert C\rvert(\rho^{t-1}+\rho^{n-t-1})$. Eq. (1) is conditional on all other columns and all temporal links. As a "paid term" it pays only the diagonal (first) sum of SS (8). The K3 of BG line 52 on discarding conditional means stands.
- **C2 (A2, optional).** The constant in (2) can be explicit. The transverse eigenvalue equals $I_2(\kappa)/(\kappa I_1(\kappa))\ge1/(2+\sqrt{\kappa^2+4})\ge1/(4(1+\kappa))$. This uses Amos's bound $I_{\nu+1}/I_\nu(x)\ge x/(\nu+1+\sqrt{x^2+(\nu+1)^2})$ (CITED: D. E. Amos, Math. Comp. 28 (1974)). GUIDE G3: $\min_\kappa(1+\kappa)I_2/(\kappa I_1)=0.25000$, attained as $\kappa\to0$. The proof does not need this.
- **C3 (A3, notation).** In (6) at a non-Wilson weight, replace $(1+\beta)$ by $1$. Any $u\to\infty$ with $u=o(\sqrt V)$ works once $\sigma_\eta^2\ge c_w$.
- **C4 (A3, scope).** "Event-crossing tests of this kind are not selective" holds for the restricted, local-fluctuation class only (see the A3 section). It does not cover the full neutral infimum (9) of row 2252. The entrance-failure half rests on Lemma TW, row 2241, which is author only. Row 2252's padded cylinder was built from the Wilson kernel. For the twins, any cylinder or torus with the slice in the interior gives the same crossings.
- **C5 (B4).** The October running input is the release's `WilsonRegularity.running`, as constructed by `regular` under `C.Makes`. It has not been replayed in the kernel by the lane.
- **C6 (use of (10)).** $R_\ell$ is a covariance in the **fractional two-sheet law** $\nu_{s,t}$, integrated over $[0,1]^2$. It is not an ordinary single-copy Wilson correlation except at $s=t=0$. The required precision is whole-cut: $R_\ell\le1/750-E_\ell$ on the cube, about $1/(2250D^3)$ per oriented edge against the whole opposite cut. The functions $g_{0,e}$ depend on $s$ and $g_{h,f}$ on $t$.

## Lean (Lean 4.36.0 on the Mac mini, folder `/Volumes/SANDISK SSD/lean-replay/r2285`, file `R2285.lean`; memory free 68% before the run; `lean -j1 -M 4000`, exit 0)

The kernel checked exactly these statements, by `decide` over `Nat`:
- `r2285_tw_J4 : 16 * 7 ^ 16 * 5042 < 10 ^ 16 * 1050`. This is the cleared-denominator form of $16(7/10)^{16}/1050<1/5042$, the J = 4 step of Lemma TW used in the A3 entrance half.
- `r2285_tw_J3_fails : ¬ (16 * 7 ^ 8 * 5042 < 10 ^ 8 * 1050)`. This is the control that J = 3 is not enough.

Verbatim `#print axioms` output:
```text
'r2285_tw_J4' does not depend on any axioms
'r2285_tw_J3_fails' does not depend on any axioms
```
Every other step above is an analytic derivation. No other finite computation is a proof step. The lead had already replayed the same inequality in R2241Twin.lean. This replay uses the same method, so it is not an independent check of it.

## GUIDE files

Script `cmtej-checkcolumntools/guide.py`, output `cmtej-checkcolumntools/guide.out`, both under this scratchpad. Run with niceness 15, one BLAS/OMP thread, peak RSS 189 MB, 1 s. Checks G1–G5: contraction, $t$-step cross ratio, vMF transverse constant, TV bound, localization. None found a counterexample. None is a proof step.

RESULT: PROVED by the checker's own derivation that A1 (eq. (1), contraction by $\tanh\beta$, super-polynomial decay of $\epsilon_C$ at $t=D$), A2 (eqs. (2)–(5)), A4 ($\operatorname{Var}G\le C/\beta^2$), B1 (two-cut identity and $\partial_s\partial_t\log Z=\operatorname{Cov}(J_0,J_h)$), B2 (eq. (8), price $48V\beta^2k_{n,\beta}$), B3 (eqs. (9) and (10)) and B4 ($D^ME_\ell\to0$ uniformly, given the cited October running input, which was read in the release source but not kernel-replayed, and the kernel-checked SA slope) all HOLD. Nothing FAILED; no K2. A3 HOLDS WITH a scope CORRECTION. At each fixed coexistence weight of rows 1948/1953, the narrow-interval and alternating-interval crossings of $G$ hold uniformly in volume (PROVED here). $\Phi_2(D)>1/100$ for all $D\ge3$ (CITED: Lemma TW, row 2241, author only; its J = 4 integer step kernel-checked, no axioms). So the refuted implication is "restricted local-fluctuation crossings of $G$ ⇒ entrance" in the class of positive isotropic SU(2) plaquette weights. Neither the full neutral infimum (9) of row 2252 nor the ordinary sign test is refuted, and nothing about the Wilson law is. The first unproved step left after these paid terms is a signed upper bound on $R_\ell$ in (10) of row 2272 on the cube (whole-cut allowance $1/750-E_\ell$) at $D=4/a$, in the fractional two-sheet law.
