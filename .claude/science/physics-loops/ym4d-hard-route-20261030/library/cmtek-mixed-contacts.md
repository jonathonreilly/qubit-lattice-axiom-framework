# Row 2305 · Contact growth for one traceless stress insertion (cmtek-mixed-contacts)

Author: one Claude lane (Opus 5.5). Nobody else checked this file. Labels follow the brief: PROVED (complete written proof here), CHECKED (by whom), ARGUED, GUESSED, CITED (file and line).

**Pins.** Construction: `yang-mills-group/OpenAI-YM-20261028` at `3456e5e75cf8d4cd558955a5c7638fba2d68f464`. Adapter: `yang-mills-group/YM` at `319ecd5274241200b27bb5b143a59133fd670ea6`. CHECKED (me, `git rev-parse HEAD` on both clean checkouts in `scratchpad/cmtek-src/{oct,adapter}`). Every file:line below is at these pins. I read the Lean source. I did not compile the October development.

## Verdict in short

1. **Flat OS domain: growth already holds.** On the adapter's domain (`ZeroDiagonalSchwartz`, all jets zero on every pairwise diagonal) the one-$X$ family obeys row 2296's bound (6): $|S_v(f)|\le\beta_h^n(n!)^{-h}P_{n,5+A+h}(f)$. No contact datum enters. The OS formulation on diagonal-flat tests needs nothing more for growth.
2. **The designated distribution is a subtraction family, not one object.** `contactDistribution` builds $D_v$ as a BPHZ-type Taylor-forest subtraction. Each collision node has exactly five levels: OPE grade $w$ and Taylor order $4-w$, $w=0,\dots,4$. The subtraction length is $s_n=\min(1,\mathrm{clearance}(4n))/4$. The construction's own theorem accepts **every** $s\in(0,B_n/2]$. The extensions $D^{(s)}_v$ differ by explicit local terms.
3. **The brief's traceless second-derivative freedom is realised inside the construction.** At $n=2$, for the word $(X,\Theta)$, changing $s$ changes $D$ by exactly $a_2\,(\partial_1^2-\partial_2^2)\delta+a_4\,(\partial_1^2-\partial_2^2)\Delta\delta$ in the relative variable. The formulas for $a_2,a_4$ are explicit (Section 4).
4. **First genuinely unspecified contact datum.** The arity dependence of $s_n$. The source fixes $\mathrm{clearance}(d)=\min_{e\le d}\mathrm{aperture}(e)$, where $\mathrm{aperture}(e)$ is `Classical.choose` of an existence statement that gives only positivity. The datum first matters for growth at $n=4$. There the identity-channel coefficient of a colliding $\Theta\Theta$ pair, of size $\asymp s^{-4}\log^{-2}(1/s)$ (ARGUED), multiplies the selected $\langle X\Theta\rangle$, which is nonzero (PROVED, Section 4.3).
5. **Arity inequality (7) for the actual $D_v$: not decided by the construction.** (7) needs two inputs that the source does not supply:
   - (I1) a polynomial lower bound $\mathrm{clearance}(4n)\ge c\,n^{-p}$, or the $n$-independent alternative length $s_*$;
   - (I2) an $n$-uniform block-remainder estimate.

   For every extension that the public clause admits, (7) is false (PROVED). Under (a) and (b) of Proposition 6.3, slower-than-polynomial decay of the clearance would make (7) fail for the designated choice (ARGUED).

## 0. What the brief asks, and the domains

Target (7) of row 2296, restricted to words $v$ with one $X=J_{11}-J_{22}$ and $n-1$ copies of $\Theta=\sum_aJ_{aa}-\omega_{i_*}(\sum_aJ_{aa})\mathbf 1_4$. It asks for compact smooth joint tests $\phi$, including tests that cross diagonals:
$$|D_v(\phi)|\le A\,B^n(n!)^\gamma P_{n,s}(\phi),\qquad P_{n,s}(\phi)=\max_{0\le k,\ell\le ns}\sup_x\|x\|^k\|D^\ell\phi(x)\|.$$
Three domains must be kept apart:

- the flat domain (Section 1);
- general compact tests for the designated $D_v$ (Sections 2–6);
- overlapping Wilson smears (Section 7).

## 1. The existing flat estimate and its actual domain

**CHECKED (me, against source).** `Spread.AllCopy` is `∀ D R, ∃ C A, 0<C ∧ ∀ w d, constrained D R w → Slab a d w → ∀ r, 0<r → r≤1 → buffer a r d w → ‖place d w‖ ≤ radius C A w r` [YM/OS/Slabs.lean:111–113]. `Work.B11.phase_cap` fixes $C,B$ before every receiving phase and every word [YM/Work/B11.lean:60–66]. Words with one $X$ and $n-1$ copies of $\Theta$ are `constrained 4 R` with $R=\max(\|u_\Theta\|,\|u_X\|)$. Row 2296's (3), and (5)–(6) after it, therefore hold for this family with constants independent of $n$, of the placement of $X$ and of the phase.

**CITED (domain).** The OS growth clause `OSArityLinearGrowthCondition` is stated on `ZeroDiagonalSchwartz 3 n`: every jet vanishes on each pairwise spacetime diagonal [adapter checks/YangMills/OSRecon/Vendored/ZeroDiagonal.lean:105–115, Growth.lean:90–107]. Equal times at distinct spatial points are not diagonals.

**PROVED (row 2296 Section 7, re-derived).** On compact flat tests the designated $D_v$ equals the flat pairing $S_v$. Cut off pair differences at radius $\epsilon$. For every $M$, the jets of a flat test are $O(\epsilon^M)$ near the diagonals. $D_v$ is continuous of finite order on each compact set. **Statement for the flat OS formulation:** ordinary OS growth (E0′) for the mixed one-$X$ family already follows on its stated domain, from (6) with $s=5+A+h$, $\gamma=-h$. No contact datum and no spectral gap is used.

## 2. The designated distribution: exact prescription

**CITED.** `constructed` gives `(hierarchy F Q).Contacts` by `contactDistribution F M contacts` [Construction.lean:22,38]. In the proof [ContactBridge.lean:14–29], $P=\mathrm{id}$, $g=\mathrm{univ}$, $o=0$, $d_j=4$ for every slot, $B=\min(1,M.\mathrm{clearance}(\sum_jd_j))=\min(1,\mathrm{clearance}(4n))$ and $r=B/4$. The output is `R.record` for `Charge (majorKernel P g M t α 0 r) ⊤ (totalTestOrder d g)` [Solstice/Venue.lean:30–51,59–64]. So
$$D_v(\phi)=\int \mathrm{read}_{i_*}\Big[\textstyle\sum_{\pi\in\Pi([n])}\prod_{b\in\pi}\mathrm{cum}_s(b)\Big](\phi)(x)\,dx,\qquad s=s_n=\tfrac14\min(1,\mathrm{clearance}(4n)),$$
with these pieces:

- `full = totalForm cumulant` [Score/Formula.lean:53; Score/Subdivide.lean:32].
- $\mathrm{cum}_s(\{i\})=\mathrm{field}_i\otimes1$.
- For $|b|\ge2$: $\mathrm{cum}_s(b)=-\sum_{w<\mathrm{depth}(b)}R^w_b(\mathrm{punct}_s(b))\otimes\tau^{s,\mathrm{depth}(b)-1-w}_b$ and $\mathrm{punct}_s(b)=\sum_{\pi<\top_b}\prod\mathrm{cum}_s$ [Formula.lean:39–51].
- $\mathrm{depth}(b)=\sum_{i\in b}d_i+1-4(|b|-1)$ [Formula.lean:39–41; Harvest/Yield.lean:27].
- $R^w_b=M.\mathrm{insertRow}(\mathrm{centroid}_b,w)$ [Yield.lean:39–40].
- $\tau^{s,m}_b=\mathrm{mask}(\mathrm{window}_b(s))\circ\mathrm{jet}_b(m)$: a Taylor jet of order $m$ of the test in the normal (relative) coordinates of $b$, times $\chi(\|K_bx\|^2/s^2)$. Here $\chi$ is `ContDiffBump` with radii $(1,4)$, so the factor is $1$ for $\|K_bx\|\le s$ and $0$ for $\|K_bx\|\ge 2s$ [Normal/Subtractions.lean:65–69; MultipleContact/Taylor.lean:17–18].
- The pairing is `action x φ (a⊗U) = (Uφ)(x)·a(x)` [Score/Tape.lean:34–41].

**PROVED (orders per node).** For grade-four letters, $\mathrm{depth}(b)=4|b|+1-4(|b|-1)=5$ for every block size. So each collision node has exactly the channels $w=0,\dots,4$ with Taylor order $4-w$. Grade plus Taylor order is $4$ at every node (Lean: `levels_five`, `grade_plus_order`). Nested nodes compose jets: inner Optical operators act after the outer $\tau_b$. Window derivatives act on no derivative of $\phi$. So the structural derivative order on $\phi$ is at most $4$ per node and at most $4(n-1)$ along a nesting chain. ARGUED: an estimate needs one more derivative per node for the Taylor remainder, so $5(n-1)$, still **linear in $n$**. The source's sufficient order `totalTestOrder` $=(2+4n)n$ [Solstice/Skies.lean:48] is quadratic.

**CITED (the projections).** These facts fix how the projection works:

- `insertRow x w` uses `M.base w` on `shiftExpr (-x)`.
- `base` is the $O(4)$-Haar average of a finite detector decode, then real-symmetrised [Contacts/Tomography.lean:110–114,169–193]. It is equivariant (`base_spin`, line 198).
- It reads the **unselected** table $S$ (`readExpr D S`, line 112) on the part of the expression inside the closed ball of radius $\mathrm{aperture}(w)$ (`keep (O d)`).
- $\mathrm{aperture}(d)=(\texttt{detector\_clearance}(M.\mathrm{tests}\ d)).\mathrm{choose}$ [Tomography.lean:93].
- The spec of `detector_clearance` is only $\exists\delta>0$ with $2\delta\le$ every probe offset [MultipleContact/Detector.lean:64–72].
- $\mathrm{clearance}(d)=\min_{e\le d}\mathrm{aperture}(e)$ [Contacts/Coherent.lean:137–142].

The selected phase enters only through `readExpr … (spectator F s)`.

**CITED (disclaimers).** The file header says the extension does not establish "contact Ward identities for arbitrary subtractions" or reflection positivity on overlapping supports [Solstice/Result.lean:6]. The adapter lists "contact/dilation Ward identities and improvement uniqueness" as non-clauses [adapter checks/AcceptanceSpec.lean:18–20]. The construction's Ward identity is the field-quotient divergence `Conserved.divergence` [YM/Euclid/Stress.lean:59–63], with "no near-diagonal contact term" [Stress.lean:8–10].

## 3. Existential choices, and an explicitly consistent alternative family

**PROVED (by reading the proof term).** `MultipleLight.distribution` takes any $s$ with $0<s$, $2s\le B$ [Solstice/Result.lean:61–64]. The proof of `contactDistribution` uses $r=B/4$ only through these two inequalities. So for each $n$, $v$ and $s\in(0,B_n/2]$, the same argument yields $D^{(s)}_v$ with every property proved for $D_v$: continuity, and agreement with the kernel on separated supports. $D_v=D^{(s_n)}_v$.

**PROVED (public clause).** `Hierarchy.Contacts` is the proposition $\forall s\,n\,v\,\exists D$ [ContactSpec.lean:10–14]. A consumer of `constructed` receives only existence. A choice function on that proposition designates no particular contact term. The specific object is the witness in the proof, with its opaque $s_n$.

**ARGUED (an $n$-independent alternative).** The projections read grades $w\le4$ only. So $B=\min(1,\mathrm{clearance}(4))$ should suffice for grade-four words, giving $s_*=\min(1,\mathrm{clearance}(4))/4\ge s_n$. The source's hypothesis `r.Authority M d` asks for $\mathrm{clearance}(\sum d)$ [Harvest/Reader.lean:57]. Using $s_*$ requires re-proving `global_charge` with the smaller index. I did not do this.

## 4. First collision, $n=2$, word $(X,\Theta)$: explicit coefficients and orders

### 4.1 The exact change identity

**PROVED (from the definitions in Section 2).** Put $x_1=z+y/2$, $x_2=z-y/2$ (Jacobian 1) and $\Phi(z,y)=\phi(x_1,x_2)$. In `Points 2` (an $L^2$ product, PublicWilson.lean:10), $\|K x\|=|y|/\sqrt2$. Translation invariance of the shifted projection and of the selected reading makes
$$R_w(y):=\mathrm{read}_{i_*}\big(\mathrm{insertRow}(z,w)(X(z+\tfrac y2)\Theta(z-\tfrac y2))\big)$$
independent of $z$. For $0<s,s'\le B_2/2$, the integrand of $D^{(s)}-D^{(s')}$ is supported where $\min(s,s')\le|y|/\sqrt2\le2\max(s,s')$. There $R_w$ is smooth, so the integrand is integrable. Hence
$$D^{(s)}(\phi)-D^{(s')}(\phi)=-\sum_{w=0}^4\int dz\int dy\,R_w(y)\,\delta\chi(|y|)\sum_{j\le4-w}\frac1{j!}\,\partial_y^j\Phi(z,0)[y^{\otimes j}],\qquad \delta\chi(r)=\chi_s(r/\sqrt2)-\chi_{s'}(r/\sqrt2).$$

### 4.2 Reduction by the full tensor

**PROVED.** The inputs are:

- `base_spin`;
- `Tensorial`/`Oriented` covariance [Stress.lean:46–48,64–66];
- `sameRotation`;
- $O(4)$-invariance of the selected one-point values (row 2296, Section 5).

With these, the multiplet obeys $R^{ab}_w(Uy)=\sum U_{ai}U_{bj}R^{ij}_w(y)$ under $U\in O(4)$. Hence $R^{ab}_w=A_w(r)\delta_{ab}+B_w(r)\hat y_a\hat y_b$ and $R^X_w=B_w(r)(\hat y_1^2-\hat y_2^2)$. The window is radial. On $S^3$:

- $\langle(u_1^2-u_2^2)(u\cdot\xi)^2\rangle=\tfrac1{12}(\xi_1^2-\xi_2^2)$;
- $\langle(u_1^2-u_2^2)(u\cdot\xi)^4\rangle=\tfrac1{16}(\xi_1^2-\xi_2^2)|\xi|^2$;
- odd moments and the $j=0$ moment vanish.

(Lean: `sphere_moments`, `sphere_moments_six`, `prefactors`.) Therefore
$$\boxed{D^{(s)}_{X\Theta}-D^{(s')}_{X\Theta}=a_2\!\int(\partial_{y_1}^2-\partial_{y_2}^2)\Phi(z,0)\,dz+a_4\!\int(\partial_{y_1}^2-\partial_{y_2}^2)\Delta_y\Phi(z,0)\,dz}$$
with
$$a_2=-\frac{\pi^2}{12}\sum_{w\le2}\int_0^\infty B_w(r)\,r^5\,\delta\chi(r)\,dr,\qquad a_4=-\frac{\pi^2}{192}\int_0^\infty B_0(r)\,r^7\,\delta\chi(r)\,dr.$$
Only two traceless contact channels exist: orders 2 and 4. The trace components carry their own coefficients $A_w$. These are invisible to $X$, as the brief anticipated. A $\Theta$-only (scalar) polarisation sees $A_w+B_w/4$ and never $a_2$.

### 4.3 $\langle X\Theta\rangle_{i_*}$ is nonzero, with explicit short-distance form

**PROVED from cited construction facts.** The facts are:

- (i) $O(4)$ covariance of the selected tensor two-point kernel;
- (ii) symmetry and off-diagonal divergence $\sum_a\partial_aJ_{ab}=0$ [Stress.lean:59–63] with the derivative-slot law;
- (iii) $\sum_aJ_{aa}=\Theta+m_*\mathbf1$ and $\omega_{i_*}(\Theta)=0$;
- (iv) `TraceTest.shortDistance`, $r^8\log^2(1/r)\,G(r)\to c=3\dim\mathfrak{su}(2)/\pi^4=9/\pi^4$, where $G(r)=\mathrm{traceTwo}(r)$, extended to all directions by (i) [ChallengeSpec.lean:145–175];
- (v) smoothness off the diagonal [ChallengeSpec.lean:128–129].

Write $K^{ab}(y)=\langle J_{ab}(y)\Theta(0)\rangle=A\delta_{ab}+B\hat y_a\hat y_b$. Divergence: $\partial_a(B\hat y_a\hat y_b)=(B'+3B/r)\hat y_b$ (Lean: `divergence_coeff`), so $A'+B'+3B/r=0$. Trace: $4A+B=G$. Together: $(r^4B)'=-r^4G'/3$. Integrate by parts from $r$ to $r_0$:
$$r^4B(r)=C_0-\tfrac13r^4G(r)-\tfrac43\int_r^{r_0}\rho^3G(\rho)\,d\rho .$$
By (iv) and l'Hôpital, $\int_r^{r_0}\rho^3G=\tfrac c4r^{-4}L^{-2}(1+o(1))$ with $L=\log(1/r)$. Hence
$$B(r)=-\tfrac23\,G(r)(1+o(1)),\qquad A=\tfrac5{12}G(1+o(1)),\qquad K_{X\Theta}(y)=B(|y|)\frac{y_1^2-y_2^2}{|y|^2}$$
(Lean: `ode_constants`). So $K_{X\Theta}\ne0$ wherever $y_1^2\ne y_2^2$ at small $|y|$. Its absolute integral against a test that crosses the diagonal diverges. Even the one-$X$ pairing at $n=2$ needs an extension. A floating-point guide (not a proof step) integrates the ODE for $G=r^{-8}L^{-2}$: $B/G=-0.694,-0.679,-0.673,-0.670$ at $r=10^{-3},10^{-6},10^{-12},10^{-24}$, with the expected $1/L$ drift [`cmtek-mixed-contacts/ode_guide.log`].

### 4.4 Size of the $n=2$ coefficients

**ARGUED.** Assume the leading part of $B_0$ is the $\langle X\Theta\rangle$ profile of Section 4.3. $R_0$ is a detector reading in the unselected table. The assumption needs the identity-channel UV coefficient to be phase-independent, and the probe-connected part to be subleading. Neither is proved here. Then, as $s\to0$ with $s'$ fixed,
$$a_2(s,s')=-\frac{\kappa_\chi}{4\pi^2}\,\frac{s^{-2}}{\log^2(1/s)}\,(1+o(1)),\qquad \kappa_\chi=\int_1^\infty t^{-3}(1-\chi(t^2))\,dt\in[\tfrac18,\tfrac12],$$
while $a_4(s,s')$ has a finite limit, because $\int_0 r^{-1}\log^{-2}(1/r)\,dr<\infty$. The order-four channel is softened by the asymptotic-freedom $\log^{-2}$. The order-two channel is not.

### 4.5 Ward and normalisation check of the traceless $\delta''$ addition

**PROVED.** Three additions were checked.

- (a) Adding only $c(\partial_a\partial_b-\tfrac14\delta_{ab}\Delta)\delta$ to $\langle J_{ab}\Theta\rangle$ gives divergence $\tfrac34c\,\partial_b\Delta\delta\ne0$. A contact translation Ward identity excludes it. In the selected phase that identity reads $\partial_a\langle J_{ab}(x)\Theta(y)\rangle=0$ including contacts, since every one-point term carries $\omega_{i_*}(\Theta)=0$. The construction states no such identity (Section 2). So the addition is admissible for every October clause, but not for a contact-Ward-normalised theory.
- (b) The transverse completion $c(\partial_a\partial_b-\delta_{ab}\Delta)\delta$ adds $-3c\Delta\delta$ to $\langle\Theta\Theta\rangle$ and the same $(\partial_1^2-\partial_2^2)\delta$ to $\langle X\Theta\rangle$. It is divergence-free. It is $O(4)$-covariant with the full multiplet and real for real $c$. It is zero on flat tests. It leaves the separated `traceTwo` limit, the centering, and the off-diagonal flux normalisation of $\Theta$ unchanged. It is invisible to two-point reflection positivity, since reflected and positive supports never meet. So at $n=2$ it is an admissible addition even under a contact Ward identity.
- (c) The construction's own $s$-family is generally **not** transverse. The kernel $R_0$ is conserved off-diagonal: the divergence passes through the linear, translation-invariant projection. Integrating by parts against the window still leaves a boundary term $\int R_0^{ab}\partial_a\delta\chi\,\cdots$. Its order-one part is $\propto\int\big((A_0+B_0)r^4\big)'\delta\chi\,dr$. With $A_0+B_0\approx-\tfrac14G$ this is of size $s^{-4}$ (ARGUED). So at most special values of $s$ satisfy a contact Ward identity, and the source does not show that $s=B_2/4$ is one.

## 5. Recurrence for the contact coefficients, $n=3$ and $n=4$

**PROVED (exact algebraic recurrence, by linearity of the score algebra).** For $s,s'$ write $\Delta F=F_s-F_{s'}$. Then
$$\Delta\,\mathrm{cum}(b)=-\sum_{w\le4}\Big[R^w_b(\Delta\,\mathrm{punct}(b))\otimes\tau^{s,4-w}_b+R^w_b(\mathrm{punct}_{s'}(b))\otimes(\tau^{s,4-w}_b-\tau^{s',4-w}_b)\Big],$$
$$\Delta\,\mathrm{punct}(b)=\sum_{\pi<\top_b}\Big(\prod_{c\in\pi}\mathrm{cum}_s(c)-\prod_{c\in\pi}\mathrm{cum}_{s'}(c)\Big).$$
The recursion runs on $|b|$. The new local terms at node $b$ are supported in the annulus $\min(s,s')\le\|K_bx\|\le2\max(s,s')$. Their coefficients are the pairings of $R^w_b(\mathrm{punct}_{s'}(b))$ with $y_b^\alpha\delta\chi$, $|\alpha|\le4-w$. They are inserted into the **renormalised** product of the remaining fields with the grade-$w$ field at $z_b$, because the outer nodes still act. Near a collision partition $Q$ whose blocks are mutually separated, $D^{(s)}=\int\mathrm{read}\prod_{b\in Q}\mathrm{full}_s(b)$ exactly (`refines`, Formula.lean:92–101).

Translation of a collision changes nothing. The selected reading is translation-invariant, and the spectator part is bounded by row 2296's (3) at unit separations. Polynomial weights are needed only to integrate over the stratum.

Combinatorics. The number of nested partitions is a Schröder-type count, at most $n!\,C^n$. So the bookkeeping costs one factorial power ($\gamma\ge1$) and no more (ARGUED).

**PROVED (identity-channel cancellations at $n=3$).** For $(X,\Theta,\Theta)$ in the selected phase:

- The $w=0$ counterterm of the pair $\{\Theta,\Theta\}$ reads $c_0(y)\,\omega_{i_*}(X)=0$ (row 2296 Section 5: $\omega_i(X)=0$).
- That of a pair $\{X,\Theta\}$ reads $c_0(y)\,\omega_{i_*}(\Theta)=0$ (centering).

At $n=3$ the strongest $s$-sensitivity is therefore ARGUED to be:

- $s^{-2}$ from the triple node: identity channel, the $X$ angular selection kills orders $0,1,3$;
- $\log$-type from the pair $w=4$ channels: the grade-four field at $z_p$ with the spectator.

**First $s^{-4}$ datum, $n=4$ (ARGUED on the size, PROVED on the structure).** For $(X,\Theta,\Theta,\Theta)$, a colliding pair $\{\Theta_a,\Theta_b\}$ with $x_1,x_4$ separated gives the identity-channel term
$$a_{0,0}^{\Theta\Theta}(s,s')\cdot\int\psi(z,z)\,dz\cdot S_{X\Theta}(\eta),\qquad a_{0,0}^{\Theta\Theta}(s,s')=-\int R^{\Theta\Theta}_0(y)\,\delta\chi\,dy\approx\frac{9\kappa'_\chi}{2\pi^2}\,\frac{s^{-4}}{\log^2(1/s)},\qquad \kappa'_\chi=\int_1^\infty t^{-5}(1-\chi(t^2))\,dt .$$
This holds for $\phi=\psi(x_a,x_b)\eta(x_1,x_4)$. Its spectator $S_{X\Theta}(\eta)$ is nonzero for suitable separated $\eta$ by Section 4.3. Along $n=2k+2$ (Lean: `pair_count`), with $k$ disjoint $\Theta\Theta$ pairs and one $X\Theta$ pair, the expansion of $\prod_p(\Theta\Theta)^{\rm ren}_s(\psi)$ has top term $a_{0,0}(s_n,s')^k(\int\psi_{\rm diag})^kS_{X\Theta}(\eta)$. That is about $s_n^{-2(n-2)}$.

## 6. The arity inequality: what the evidence decides

**Theorem 6.1 (PROVED; for every extension the public clause admits).** (7) is not implied by `Hierarchy.Contacts`, nor by covariance, reality and a contact translation Ward identity. At arity $n$ with $X$ in slot $j$, add
$$c_n\int\big[(\partial_a\partial_b-\delta_{ab}\Delta)_{x_j}\phi\big](y,\dots,y)\,dy$$
to the multiplet. This addition has these properties:

- zero on flat tests and separated supports;
- $O(4)$-covariant and real;
- divergence-free in the $x_j$ slot.

Its $X$ component is $c_n\int(\partial_{1}^2-\partial_{2}^2)_{x_j}\phi|_{\rm diag}$. Fix a test $\phi_n$ on which this component is nonzero. Let $\lambda_n\ne0$ be the value of the added functional at $c_n=1$ on $\phi_n$. Choose $|c_n|>n^n(n!)^n[1+P_{n,n}(\phi_n)+|D_v(\phi_n)|]/|\lambda_n|$. Then the argument of row 2296 Section 6 defeats every $(s,A,B,\gamma)$. Reflection positivity on overlapping supports was not checked for this family.

**Theorem 6.2 (PROVED by reading).** $D_v=D^{(s_n)}_v$ with $s_n=\tfrac14\min(1,\mathrm{clearance}(4n))$. The construction proves $\mathrm{clearance}(4n)>0$ and that it is antitone, and nothing more [Coherent.lean:137–142; Detector.lean:64–72; Thresholds only adds upper bounds, Solstice/Gates.lean:23–28]. So any claim that needs $\inf_n n^p\,\mathrm{clearance}(4n)>0$ is not provable from the source's statements. `Classical.choose` fixes a witness but not its value.

**Proposition 6.3 (ARGUED; dichotomy for the designated choice).** Assume:

- (a) the pair asymptotic $a_{0,0}^{\Theta\Theta}(s)\asymp s^{-4}\log^{-2}(1/s)$;
- (b) (7) for the alternative $D^{(s_*)}$ on the label set enlarged by the grade-$\le4$ fields;
- (I2) an $n$-uniform block remainder: the analogue of `Sunshine.remainder`/`Achieves` with constants $C^{|b|}(|b|!)^{\gamma_1}$ in place of `∃ C` [Result.lean:23–46].

Then:

- If $\mathrm{clearance}(4n)\ge c\,n^{-p}$, then $D_v$ satisfies (7) with $\gamma$ raised by $O(p)$ and slope $s\ge5$. Window derivatives cost at most $(C/s_n)^{4(n-1)}$ and annulus coefficients at most $s_n^{-4}$ per node.
- If $\limsup_n\log(1/\mathrm{clearance}(4n))/\log n=\infty$, then (7) fails along $n=2k+2$ through the term of Section 5.

**Answers to the brief's three cases.**

- (i) For the construction's own choice: undecided. It holds iff the opaque aperture sequence decays at most polynomially, given (I2). Neither is supplied.
- (ii) For every admissible choice: false (Theorem 6.1).
- (iii) For the explicitly consistent alternative $s_*$ (ARGUED admissible, Section 3): (7) reduces to (I2) alone. (I2) is open.

**Deliverable.** First controlled collision: $n=2$, $(X,\Theta)$. It has the order bound of 4 Taylor orders per node, and only two traceless contact channels (orders 2 and 4) with the explicit formulas for $a_2,a_4$ of Section 4.2. Its arity constant is not uniform, but none is needed at a single arity. First genuinely unspecified contact datum: the arity sequence $s_n$, entering $a_{0,0}^{\Theta\Theta}(s_4)\,S_{X\Theta}$ at $n=4$. Source: ContactBridge.lean:19–22 → Coherent.lean:137–139 → Tomography.lean:93 → Detector.lean:64–72. Identity needed to control it: a lower bound $\mathrm{clearance}(4n)\ge c\,n^{-p}$, or a re-proof of `global_charge` with $B\le\mathrm{clearance}(4)$ for grade-four words. Together with (I2).

## 7. Bounded extensions, the construction's choice, Wilson smears

- **Bounded extensions exist.** PROVED (row 2296 Section 7, Hahn–Banach on the flat subspace with the seminorm of (6)). Decided.
- **Equality with the construction's choice.** Not decided. $D_v$ minus any such extension is a distribution on the diagonals. Its coefficients depend on $s_n$, on the detector projections in the unselected table, and on selected one-point values. The construction's own family $D^{(s)}$ already shows that its clauses do not pin those coefficients.
- **Overlapping Wilson smears.** Not decided, and not addressed by this evidence. `WilsonFamily.Converges` concerns separated compact tests [ChallengeSpec.lean:173–181]. A lattice limit would carry its own contact terms. In general these differ from every $D^{(s)}$ by local terms of the type in Section 4. Identifying them needs regulator-uniform collision bounds and an identification of the limit.

The evidence decides only the first item, and the flat-domain growth of Section 1.

## 8. What transfers to a distinct candidate gapped phase

These transfer (PROVED or CITED, as in their sections):

- flat growth (6) with the same constants for every receiving phase (row 2296);
- the whole prescription of Section 2, which holds for every `Viewers` $\alpha$ [Result.lean:61–64];
- the same $s_n$ and the same detector coefficients, computed in the unselected table;
- $\omega_i(X)=0$ in every phase, so the $\{\Theta,\Theta\}$ identity-channel cancellation at $n=3$ persists.

These do not transfer:

- the selected UV coefficient (so the sizes in Sections 4.4 and 5 are ARGUED per phase);
- centering. A phase with $\omega_i(\Theta)=m_i-m_*\ne0$ loses the $\{X,\Theta\}$ cancellation at $n=3$, which brings an $s^{-2}$ channel forward.

A spectral gap bounds large-time connected readings. It says nothing about these short-distance contact coefficients. The aperture datum and (I2) are phase-independent obstacles.

## 9. Hypothesis provenance

| Used | Supplied by |
|---|---|
| uniform whole-word bound (2)/(3) | `Spread.AllCopy` via `phase_cap` [Slabs.lean:111–113; B11.lean:60–66], terms of `Final` from `constructed` |
| prescription, $s_n$, orders | ContactBridge.lean:14–29; Result.lean:52–66; Venue.lean:30–64; Skies.lean:27,48,55–59; Formula.lean:39–53,92; Yield.lean:27–40; Subtractions.lean:65–69; Taylor.lean:17–18 |
| aperture, clearance, equivariance | Tomography.lean:93,110–198; Coherent.lean:137–142; Detector.lean:64–72 |
| conservation, tensor covariance | Stress.lean:46–66 (`Oriented`, `Conserved`, `Tensorial`) |
| UV trace limit, centering | ChallengeSpec.lean:145–175 (`TraceTest`) |
| $\omega_i(X)=0$, flat agreement | row 2296 Sections 5 and 7 (library/cmtej-mixed-growth.md) |
| Ward/contact non-clauses | Result.lean:6; adapter AcceptanceSpec.lean:18–20 |

## 10. Lean and numerics

**CHECKED (Lean 4.36.0 kernel, commit 611c117…, on the Mac mini).** `memory_pressure` showed 65% free. The command was `~/.elan/bin/lean -j1 -M 4000 R2305.lean` in `/Volumes/SANDISK SSD/lean-replay/r2305`. Every theorem uses plain `decide`, with no `sorry` and no `native_decide`. Exit status was 0. Verbatim:
```text
'R2305.levels_five' does not depend on any axioms
'R2305.grade_plus_order' does not depend on any axioms
'R2305.divergence_coeff' does not depend on any axioms
'R2305.ode_constants' does not depend on any axioms
'R2305.sphere_moments' does not depend on any axioms
'R2305.divergence_degree' does not depend on any axioms
'R2305.pair_count' does not depend on any axioms
'R2305.sphere_moments_six' does not depend on any axioms
'R2305.prefactors' does not depend on any axioms
```
Sources and logs: `scratchpad/cmtek-mixed-contacts/R2305.lean`, `R2305.log`. The ODE guide is `ode_guide.py` and `ode_guide.log` (pure Python, floating point, guide only). The sphere-moment values themselves ($\langle u_1^4\rangle=3/24$, …) are the standard $S^{d-1}$ formulas with $d=4$. Lean checked only their arithmetic and the normalisation sums.

**Not done.** I did not compile the October development. I did not check reflection positivity of the $s$-family or of Theorem 6.1's family on overlapping supports. I did not prove (I2), the asymptotics (a), or the $s_*$ re-proof.

RESULT: PROVED that ordinary OS growth already holds on the adapter's diagonal-flat domain for the one-X family (row 2296 (6), constants rechecked against `AllCopy`/`phase_cap`). PROVED that the designated contact extension is the s = min(1, clearance(4n))/4 member of a construction-admissible family D^(s), with 5 subtraction levels (grade w, Taylor order 4−w) at every collision node. PROVED that at n = 2 the s-change of the (X,Θ) extension is exactly a₂(∂₁²−∂₂²)δ + a₄(∂₁²−∂₂²)Δδ, with explicit radial formulas. PROVED that ⟨XΘ⟩ ≈ −(2/3)G(r)(y₁²−y₂²)/r² is nonzero, from conservation, covariance and the trace limit. PROVED the exact recurrence and the n = 3 identity-channel cancellations. PROVED that (7) fails for some extension admitted by the public clause, even with covariance and a contact Ward identity (reflection positivity on overlapping supports not checked). FAILED to prove or refute (7) for the designated choice. The first unproved step is the arity dependence of s_n: aperture is `Classical.choose` with positivity only, and it enters the ΘΘ pair identity coefficient (≍ s⁻⁴log⁻²(1/s), ARGUED) against ⟨XΘ⟩ ≠ 0 at n = 4. Controlling it needs clearance(4n) ≥ c n^(−p), or the n-independent length s_* (re-proof of `global_charge`), together with an n-uniform block-remainder estimate (I2), which the source does not supply.
