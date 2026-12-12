# Row 2292 · Averaging the adverse SU(2) backgrounds in the electric twist deficit

Lane: Claude Opus 5.5, laptop subagent, 2026-12-06, FINISH row 2292 (committee Phase J probe).
Record read at `~/ym4d-lead/clone` revision `7ed87ccc3`. Sources read in full: `library/cmtei-su2fluxorder-astra62.md` (row 2264), `library/cmtei-periodicflux-astra62.md` (row 2277), `library/cmteh-fluxbridge-opus.md` (row 2257). Equation numbers (1)–(19) without a prefix refer to row 2277. "2264 (n)" refers to row 2264. New displays here are numbered (A1), (A2), ...
Research text. No other model has read it.


## Summary of findings

1. **CHECKED (this row, line by line).** The $4^4$ obstruction of row 2264 holds as written. At $P=4$ and every $\beta\ge L^{32L}$, $L=100\cdot4^4$, the transverse adjoint line has $\langle\chi_1(h_2)\rangle^{e_1}>\langle\chi_1(h_2)\rangle^{0}$, and the torus/slab comparison holds strictly, $R_1>S_1(d)$ for every $1\le d\le4$. Row 2277 (4) gives the strict comparison already for $\beta>11197$ at $P=4$. Row 2277 (9) gives positive-measure adverse pins at the same couplings. All three facts hold at one box and one coupling.
2. **PROVED.** At that box and coupling, $\operatorname{Cov}_\mu(\rho_1,\chi_1(h_2))>0$ in the physical slice law. This rules out every ordering that forces this covariance to be $\le0$: a nonincreasing conditional mean $\mathbb E_\mu[\rho_1\mid\chi_1(h_2)]$, an FKG coupling with $\rho_1$ decreasing in transverse adjoint order, and the termwise sector inequality for transverse lines. It does not rule out (FU-B), the integrated form (14), or orderings in the longitudinal holonomy.
3. **PROVED (exact pairing; new negative result on the method).** The centre-sum pairing (the Edwards–Sokal form of (15)) has an explicit law, normalization, Jacobian and unpaired weights, (A1)–(A4). It gives $R=(1-b^1)/(1-b^\tau)$ exactly. For $\mathbb Z_2$ the bound $\delta\le b^1$ is an equality. For SU(2) at fixed $P$ and $\beta\downarrow0$ it loses the factor $b^1/\delta\to\tfrac12[1+\sum_{j\in\mathbb N}(8\hat g_j/d_j)^{P^2}]\ge\tfrac12(16/3\pi)^{P^2}$, (A6). The loss is the centre-even part $\tfrac12|\cos\theta_p|$ of each activation. The deficit is the difference of the two unpaired weights. At large $\beta$ both unpaired weights tend to one. The pairing therefore cannot give a unit-coefficient comparison, and it cannot reach $\beta=1$.
4. **PROVED (Abelian pointwise control, new).** For the $\mathbb Z_2$ Wilson theory, every pair of slab walls satisfies $\rho(w_b,w_t)\ge S(d)$, at every $\beta\ge0$ and every $1\le d$, (A7). Hence $R\ge S(d)$ for every $1\le d\le N$ (not only divisors). The proof is a doubled Ginibre sum in which the walls enter as sign couplings. For SU(2) the adverse noncommuting pin of row 2277 (9) is an explicit point where the corresponding doubled SU(2) sum is negative. This locates the SU(2) assumption in three places: the product of plaquette trace signs over a closed surface is not identically $+1$ (frustration, twisted-only backgrounds); SU(2) has no duplication lemma even for sign-only couplings (witnessed by the $4^4$ reversal); and noncentral pins change the coupling functions.
5. **PROVED (budget endpoint moved, Lean-checked arithmetic).** $\sum_i\delta_i\le2/6001$ holds on all four shapes $(2D)^jD^{3-j}$, every $D\ge3$, for $0\le\beta\le1/240$, (A9). This replaces $\beta\le1/6400$ in (16). It does not reach $\beta=1$. It gives no neutral control, and row nexitc already pays $\Theta_{\rm all}$ directly at $\beta\le1/36$, $N\ge64$.
6. **OPEN.** The unit-coefficient comparison $R_i\ge S_i$ at $\beta=1$ for all $P\ge3$, and any bound $\delta_i\le C_i(1-S_i)+\varepsilon_i$ with explicit uniform constants at $\beta=1$. No counterexample. Every method in this note and in rows 2257/2264/2277 fails at $\beta=1$ for an identified reason (Section 6).

## 1. The $4^4$ obstruction: an independent check of both signs

Conventions as in row 2264: unit quaternions, $\operatorname{Re}U=\tfrac12\operatorname{tr}U=\cos\theta$, action $S_\sigma=\sum_p(1-\sigma_p\operatorname{Re}U_p)=\tfrac12\sum_p|U_p-\sigma_p|^2$, normalized Haar.

### 1.1 The transverse adjoint line reverses (row 2264 §1–2)

**CHECKED (this row, every step re-derived).**
- $3-\chi_1(q)=4|v(q)|^2$: with $q=\cos\theta+\mathbf n\sin\theta$, $\chi_1=4\cos^2\theta-1$. Correct.
- Swap estimate: two path products that differ by one plaquette differ in chord norm by $|U_p-\sigma_p|$ after the central sign is inserted. Interchanging two full cycles uses each plaquette of their 2-torus once. With the sheet on the doubly wrapping $01$ plaquette of each $(x_2,x_3)$, the product of signs is $-1$ for $01$ and $+1$ for $02,12$. Hence $|ab+ba|,|ac-ca|,|bc-cb|\le\delta$. Cauchy–Schwarz would give $\delta=P\sqrt{2S_\sigma}$; the note uses the weaker $P^2\sqrt{2S_\sigma}$. Correct.
- $ab-ba=2v(a)\times v(b)$ and $|ab-ba|^2+|ab+ba|^2=4$ (parallelogram law, $|ab|=|ba|=1$). The vector inequality $|u\times v||w|\le|u||v\times w|+|v||u\times w|$ follows by splitting $v$ along $w$. This gives $|v(c)|\le2\delta/\sqrt3$ and (1) of row 2264, with room ($\tfrac{32}{3}P^4S_\sigma$ suffices). Correct.
- The zero-action twisted field ($\mathbf i$ on wrapping $0$-links, $\mathbf j$ on wrapping $1$-links): the doubly wrapping plaquette is $\mathbf{iji^{-1}j^{-1}}=-1$, matching $\sigma=-1$; singly wrapping plaquettes are $1$. Correct.
- Haar bounds (2): angle density $(2/\pi)\sin^2\theta$, $|g-1|=2\sin(\theta/2)$. The three constants $8/(3\pi^3)$, $\pi^2/6$, $\pi^{5/2}/16$ are each below $L$ or above $L^{-1}$. Correct.
- Entropy bound $\beta\langle S_\sigma\rangle\le-\log I_\sigma$ (relative entropy to Haar is nonnegative). Correct.
- Untwisted lower bound: tree gauge, closing links $h_\mu$, the bound $|U_e-W_e(h)|\le4P^2\max_p|U_p-1|$, and the two-sided estimate $\Pr_0\{\max_\mu|v(h_\mu)|\le r\}\le e^{18M}L^{8+8N}\beta^3r^{12}$. The commutator bound $|h_\mu h_\nu-h_\nu h_\mu|\le2|h_\mu-1||h_\nu-1|$ follows from $(h_\mu-1)(h_\nu-1)-(h_\nu-1)(h_\mu-1)$. Axis permutation symmetry of the untwisted isotropic law gives (4). Correct.
- Final comparison: ratio of (3) to (4) is at most $8L^{6L+3}\beta^{-1/4}<1$ at $\beta\ge L^{32L}$. Correct.

**ARGUED (a remark on scales, not needed for the proof).** The true untwisted scale is larger than the bound (4) suggests. The one-loop density on commuting holonomies $h_\mu=e^{\theta_\mu X}$ is proportional to $\det(\Delta^{2\theta}_0)^{-2}$, the twisted scalar Laplacian for the charged adjoint pair in four dimensions. Its $k=0$ eigenvalue is $\sum_\mu4\sin^2(\theta_\mu/P)$, so the density behaves like $|\theta|^{-4}d^4\theta$ near the trivial connection. This is logarithmically divergent and is cut off at $|\theta|\sim\beta^{-1/4}$ by the quartic commutator action. Hence the untwisted holonomy law concentrates at the trivial connection only logarithmically, $\langle\sin^2\theta_2\rangle^0\asymp1/\log\beta$, while the twisted value is $O(\log\beta/\beta)$. The reversal survives with room. The lower bound (4) of row 2264 ($\beta^{-1/2}L^{-6L}$) is consistent with this.

### 1.2 The strict torus/slab comparison at the same couplings

**CHECKED (this row).** Two independent derivations exist in the record, and I re-derived both.
- Row 2264 (5): every twisted-wall slab field has ordinary action at least $2P/d$ (per strip, the two wall-and-temporal paths differ by $2$ in chord; Cauchy–Schwarz over $Pd$ faces; $P^2$ disjoint strips). With $R_t\ge I_\sigma\ge e^{-8M}L^{-E}\beta^{-3E/2}$ (using $I_0\le1$), $R_s<R_t$ for $\beta\ge H_P=16L\log L$. Correct.
- Row 2277 (2)–(4): the twisted slab minimum is exactly $\Delta_i(d)=Vd[1-\cos(\pi/n_id)]$ (cylinder angle sum $\ge\pi$ by the triangle inequality for the bi-invariant distance, then convexity), and the explicit window (4). At $P=4$: $(12/5)\cdot256\cdot\log(648\pi^3 4^6)=614.4\times18.23<11197$. Correct. The chord constants $1-\cos x\ge4x^2/\pi^2$ on $[0,\pi/2]$ and $h(r)\ge8r^3/(3\pi^3)$ check.

So at $P=4$: $R_1>S_1(d)$ for all $\beta>11197$ and $1\le d\le4$, and the transverse reversal holds for $\beta\ge L^{32L}$. The two signs coexist on $[L^{32L},\infty)$.

### 1.3 The adverse pin at the same couplings

**CHECKED (this row, the action inequality (9) of row 2277).** I re-derived: the untwisted trial cost $\le2P^4\sin^4\epsilon$ from the $23$ commutators, $|[H,h]-1|=2|\sin\theta\sin b||\mathbf n\times\mathbf m|$; the twisted cylinder bound $I\ge\Delta_1(P)$ with endpoint holonomies $-1,1$; the choice of a face of angle in $[\pi/P^2,2\pi/3]$; the sweep of at most $4P^2$ mixed faces giving $e\ge s_P^2\sin^2(P\epsilon)/(4\pi^2P^4)$; and the final $\kappa=s_P^4/(8\pi^8P^8)$. The arithmetic $s_P^2\epsilon^2/(\pi^4P^2)-2P^4\epsilon^4=\kappa$ at $\epsilon=s_P/(2\pi^2P^3)$ holds. The threshold and ball estimate (10) were read but **not** re-derived line by line. The bound $\log(\rho/S)\le-\beta(\kappa-8Qa)+2L'\log(1/h(a))$ is monotone in $\beta$, so the adverse open set persists for every $\beta\ge2^{68}$, in particular at $\beta\ge L^{32L}$.

## 2. Which pointwise orderings the obstruction rules out

**PROVED (slice form of the reversal).** Let $O$ be a bounded slice observable at time $0$ with $O(c_1w)=O(w)$. Cut the twisted trace at the slice: $Z^{e_1}=\int K_P(c_1w,w)\,dw$ and the twisted mean of $O$ is $\int O(w)K_P(c_1w,w)\,dw/Z^{e_1}$. Hence
$$
 \langle O\rangle^{e_1}-\langle O\rangle^{0}
   =\frac{\mathbb E_\mu[\rho_1O]}{\mathbb E_\mu[\rho_1]}-\mathbb E_\mu[O]
   =\frac{\operatorname{Cov}_\mu(\rho_1,O)}{R_1}. \tag{A0}
$$
With $O=\chi_1(h_2)$ and Section 1.1, at $P=4$, $\beta\ge L^{32L}$:
$$
 \operatorname{Cov}_\mu\big(\rho_1,\chi_1(h_2)\big)>0 .
$$

**PROVED (consequences).** At that box and coupling:
- (a) No version of $\mathbb E_\mu[\rho_1\mid\chi_1(h_2)]$ is a nonincreasing function of $\chi_1(h_2)$. For a nonincreasing $\varphi$, $\operatorname{Cov}(\varphi(X),X)\le0$ (Chebyshev's sum inequality in integral form: $\int\!\!\int(\varphi(x)-\varphi(y))(x-y)\,d\mu d\mu\le0$).
- (b) There is no positively associated law (FKG/Harris) for a partial order in which $\chi_1(h_2)$ is increasing and $\rho_1$ is decreasing. Such a law would give the covariance $\le0$.
- (c) The termwise sector inequality (G-SU2) of row 2257 fails for the transverse line (row 2264), equivalently $O_+>O_-$ for this line.
- (d) Through (A0), the $K$-path of any centre-blind source that contains a transverse adjoint line with a positive coefficient, and nothing else, starts with $\partial_K\log R_K>0$. So pointwise-in-$K$ monotonicity fails for such sources.

**PROVED (what it does not rule out).**
- (FU-B) at the same coupling: it holds strictly (Section 1.2).
- The integrated identity (14): its integrand may change sign while the integral is positive; this is the case here.
- Orderings in the longitudinal holonomy alone, such as (11) of row 2277: the reversal concerns a line invariant under $c_1$ and gives no information on longitudinal dependence. The mechanism is explicit: the twisted zero-action slices have longitudinal holonomy of angle $\pi/2$ and central transverse holonomies; there $w$ and $c_1w$ are gauge equivalent and $\rho_1=1$. The most favourable pins are the most transversely ordered ones. The flat pin $1$ has the same transverse order but $\rho_1(1)=S_1$.
- The pointwise domination $\rho_1\ge S_1$ is logically independent of the reversal. It is refuted at the same box and coupling by row 2277 (9) (Section 1.3), not by the reversal.

**ARGUED (the full source of (14) at $K=0$, large $\beta$).** For the source of (14) (spatial plaquettes plus $(\tfrac12\operatorname{tr})^2$ of three fundamental lines), the twisted zero-action slices give $\cos^2\theta=0$ on the longitudinal line and $1$ on the two transverse lines. The untwisted law gives $3\,\mathbb E^0[\cos^2\theta]$. The sign of $\partial_K R_K$ at $K=0$ is therefore the sign of $2-3\,\mathbb E^0_\beta[\cos^2\theta]$ up to $O(1/\beta)$ plaquette terms. By the logarithmic concentration of Section 1.1, $\mathbb E^0_\beta[\cos^2\theta]\to1$, so the total sign at $K=0$ should become favourable at very large $\beta$, after a possible adverse window. Not proved.

## 3. The centre-sum pairing, integrated over SO(3) backgrounds

This is the first candidate method of the brief: pair centre sums exactly, then integrate the SO(3) backgrounds with their true weights before assigning a sign.

### 3.1 Law, normalization, Jacobian, unpaired weights

**PROVED.** Work on a geometry $X$ (torus, or slab with fixed walls and omitted wall plaquettes). Let $F$ be the plaquettes with a free link, $E$ the free links, $\xi\in\{1,\tau\}$ the plaquette signs with $\tau=-1$ exactly on the twist sheet. On $\mathrm{SU}(2)^E\times2^F$ with product Haar times counting measure put
$$
 W_\xi(U,A)=\prod_{p\in F}e^{-\beta|\operatorname{Re}U_p|}
 \prod_{p\in A}\big(e^{2\beta|\operatorname{Re}U_p|}-1\big)\,
 \mathbf 1[\xi_p\operatorname{Re}U_p>0]. \tag{A1}
$$
*Normalization.* $\sum_AW_\xi(U,A)=\prod_pe^{\beta\xi_p\operatorname{Re}U_p}$, because for each $p$ the two choices sum to $e^{-\beta a}+(e^{\beta a}-e^{-\beta a})\mathbf 1[\xi_p\operatorname{Re}U_p>0]$ with $a=|\operatorname{Re}U_p|$. So $\int\sum_AW_\xi=Z^\xi_X$ and $P_\xi=W_\xi/Z^\xi_X$ is a probability law whose $U$-marginal is the true Wilson law with signs $\xi$. Given $U$, the faces with $\xi_p\operatorname{Re}U_p>0$ are activated independently with probability $1-e^{-2\beta|\operatorname{Re}U_p|}$.

*Pairing and Jacobian.* Let $B(A)$ be the restrictions to $A$ of link coboundaries $\delta\varepsilon$, $\varepsilon\in\{\pm1\}^E$, and $G=\{A:\tau|_A\in B(A)\}$. For $A\in G$ fix $\varepsilon_A$ (first in a fixed order). The map $U\mapsto\varepsilon_AU$ (linkwise product) is a bijection of $\mathrm{SU}(2)^E$ with Haar Jacobian $1$. It preserves every $|\operatorname{Re}U_p|$ and multiplies $\operatorname{Re}U_p$ by $\tau_p$ on $A$. Hence $W_\tau(\varepsilon_AU,A)=W_1(U,A)$ and
$$
 Z_X\,P_1(G)=Z^\tau_X\,P_\tau(G). \tag{A2}
$$
*Unpaired weights.* With $b^\xi_X=P_\xi(G^c)$,
$$
 \frac{Z^\tau_X}{Z_X}=\frac{1-b^1_X}{1-b^\tau_X},\qquad
 1-\frac{Z^\tau_X}{Z_X}=\frac{b^1_X-b^\tau_X}{1-b^\tau_X}. \tag{A3}
$$
So $R_i-S_i=\frac{1-b^1_T}{1-b^\tau_T}-\frac{1-b^1_S}{1-b^\tau_S}$, all four weights under the true laws. This is (13) with the centre sums already paired. Equation (15) is the bound $\delta\le b^1_T$ obtained by dropping $b^\tau_T$.

*SO(3) form.* Fix a Borel section $s:\mathrm{SO}(3)\to\mathrm{SU}(2)$ and write $U_\ell=\sigma_\ell s(h_\ell)$. The map $(h,\sigma)\mapsto\sigma s(h)$ pushes Haar$\times$uniform to Haar (Haar on SU(2) is centre invariant and projects to Haar on SO(3)), Jacobian $1$. Then $|\operatorname{Re}U_p|=a_p(h)$ and $\operatorname{Re}U_p=a_p\eta_p(\delta\sigma)_p$ with the frustration $\eta_p(h)=\pm1$ of (12). Summing $\sigma$ gives
$$
 Z^\xi_X=\int dh\sum_{A}\varphi_h(A)\,2^{-r(A)}\,\mathbf 1[\xi\eta|_A\in B(A)],\qquad
 \varphi_h(A)=\prod_{F}e^{-\beta a_p}\prod_{A}(e^{2\beta a_p}-1), \tag{A4}
$$
with $r(A)$ the rank of $\varepsilon\mapsto(\delta\varepsilon)|_A$ over $\mathbb F_2$. For $A\in G$ the two indicators coincide (paired). For $A\notin G$ at most one of $\eta|_A,\ \eta\tau|_A$ lies in $B(A)$. The pair $(h,A)$ is *untwisted-only* if $\eta|_A\in B(A)$, *twisted-only* if $\eta\tau|_A\in B(A)$, and contributes to neither otherwise. Their total weights are $Z_Xb^1_X$ and $Z^\tau_Xb^\tau_X$.

**PROVED (Abelian case).** For $\mathbb Z_2$ there is no SO(3) part, $\eta\equiv1$, and $\tau|_A\notin B(A)$ for $A\notin G$. Hence $b^\tau=0$ and $\delta=b^1$ exactly. Equivalently, the product of the plaquette variables over any closed $\mathbb Z_2$ surface is $+1$. For SU(2), $\prod_{p\in\Sigma}\operatorname{sign}\operatorname{Re}U_p$ over a closed surface $\Sigma$ is the SO(3) $\mathbb Z_2$ flux through $\Sigma$ (monopoles or $w_2$), and it takes both values. This is the first place where SU(2) enters: it creates twisted-only backgrounds.

**ARGUED (no further exact pairing of SO(3) backgrounds by gauge maps).** A non-liftable SO(3) gauge transformation (antiperiodic SU(2) lift in direction $j$) acts on lifts by multiplying every $j$-link across the $j$-seam by $-1$ at every time. This is the global centre flip, which commutes with $T$ and preserves each $Z^\xi$. It does not change the $w_2$ class of a monopole-free background. So the only exact pairing available is the centre-sum pairing (A2). The twisted-only class cannot be paired by symmetry.

### 3.2 Near $\beta=0$: the pairing loses an exponential factor

**PROVED (fixed cubic $P\ge3$, torus, $\beta\downarrow0$).** Let $\hat g_j=\int(\cos\theta)_+\chi_j(U)\,dU$. Then
$$
 b^1_T=P^2(2\beta)^{P^2}\sum_j(\hat g_j/d_j)^{P^2}+O_P(\beta^{P^2+1}),\qquad
 b^\tau_T=P^2(2\beta)^{P^2}\sum_j(-1)^{2j}(\hat g_j/d_j)^{P^2}+O_P(\beta^{P^2+1}), \tag{A5}
$$
with $\hat g_0=2/(3\pi)$, $\hat g_{1/2}=1/4$, $\hat g_j=0$ for half-integer $j\ge3/2$, $\hat g_1=2/(5\pi)$. Consequently $b^1_T-b^\tau_T=2P^2(\beta/4)^{P^2}+O_P(\beta^{P^2+1})$, which is the leading $\delta_i$ of (17), and
$$
 \frac{b^1_T}{\delta_i}\ \longrightarrow\ \tfrac12\Big[1+\sum_{j\in\mathbb N}\big(8\hat g_j/d_j\big)^{P^2}\Big]
 \ \ge\ \tfrac12\Big(\frac{16}{3\pi}\Big)^{P^2}=\tfrac12(1.6977\ldots)^{P^2}. \tag{A6}
$$
At $P=3$ the factor is about $59$; at $P=10$ about $5\times10^{22}$.

*Proof.* (i) By the projection argument of (15) and (17), an odd cycle in $A$ has a component covering all $P^2$ base faces of the $(0,i)$ torus. With exactly $P^2$ faces, each base face has one lift, and even incidence at shared free edges forces one transverse position. So the odd cycles of size $\le P^2$ are the $P^2$ flat sheets $\Sigma_y$. (ii) For any fixed face set $S$, $P_\xi(S\subset A)=\mathbb E_\xi\prod_{p\in S}(1-e^{-2\beta(\xi_p\operatorname{Re}U_p)_+})\le(2\beta)^{|S|}$. In fixed volume there are finitely many odd cycles, so $b^\xi=\sum_yP_\xi(\Sigma_y\subset A)+O_P(\beta^{P^2+1})$ by inclusion–exclusion (pairs of sheets cost $\beta^{2P^2}$). (iii) $1-e^{-2\beta x_+}=2\beta x_++O(\beta^2)$ uniformly on $[-1,1]$, and the Wilson density relative to Haar is $1+O_P(\beta)$ uniformly. So $P_\xi(\Sigma\subset A)=(2\beta)^{P^2}\mathbb E_{\rm Haar}\prod_{p\in\Sigma}(\xi_p\cos\theta_p)_++O_P(\beta^{P^2+1})$. (iv) The sheet plaquettes use only links of one $P\times P$ two-torus. Expanding each class function in characters and integrating each link by Schur orthogonality gives $\mathbb E\prod_pg_p(U_p)=\sum_j\prod_p(\hat g_{p,j}/d_j)$ (Euler characteristic $0$; this is the ring computation in row 2277, "Two controls"). For the one face with $\xi_p=-1$, $(-\cos\theta)_+$ has coefficients $(-1)^{2j}\hat g_j$ because $\chi_j(-U)=(-1)^{2j}\chi_j(U)$. (v) $(\cos\theta)_+=\tfrac14\chi_{1/2}+\tfrac12|\cos\theta|$, and $|\cos\theta|$ is centre-even. This gives the half-integer coefficients. $\hat g_0=\tfrac12\mathbb E|\cos\theta|=\tfrac12\cdot\frac{4}{3\pi}$ and $\hat g_1=\frac2\pi\int_0^{\pi/2}\cos\theta(4\cos^2\theta-1)\sin^2\theta\,d\theta=\frac{2}{5\pi}$. $\square$

*Reading.* Each activated face carries a centre-odd part $\tfrac14\chi_{1/2}$ (the Wilson character; it produces the true deficit, with $u\sim\beta/4$ per face) and a centre-even part $\tfrac12|\cos\theta|$ (an SO(3) quantity, equal in both laws). The even part survives in $b^1$ and $b^\tau$ separately and cancels only in their difference. For $\mathbb Z_2$ the even part is the constant $\tfrac12$ and $b^\tau=0$; the twisted sheet probability vanishes because the plaquette product over a closed sheet is $+1$. So the pairing is exact for $\mathbb Z_2$ and exponentially lossy for SU(2). Any method that bounds $\delta$ by a probability of activated surfaces in the untwisted law alone inherits this loss.

### 3.3 Large $\beta$ at fixed period

**PROVED.** At fixed $P$, $b^1_T\to1$ and $b^\tau_T\to1$ as $\beta\to\infty$. Indeed $\beta\langle S_\xi\rangle_\xi\le-\log I_\xi=O_P(\log\beta)$ (row 2264, §1: chord balls of radius $\beta^{-1/2}$ about the zero-action twisted field for $\xi=\tau$, and about the identity for $\xi=1$), so $P_\xi(\xi_p\operatorname{Re}U_p<\tfrac12)\to0$ for every $p$. Then every face is activated with probability $\to1$, and $A=F\notin G$ on the torus. So (A3) is $0/0$ in the limit, and the pairing carries no sign information at large $\beta$.

**ARGUED (the favourable mass at large $\beta$, in background language).** At large $\beta$ the twisted torus numerator is carried by backgrounds near flat SO(3) connections with $w_2=\tau$ (anticommuting lifts of $h_0,h_1$), which are twisted-only. The slab with flat walls has no such background: its twisted minimum is $\Delta_i(d)>0$. This is the strict favourable excess of (2). It lives entirely in the twisted-only class that the pairing cannot match.

## 4. Abelian control and the location of the SU(2) assumption

### 4.1 Pointwise domination for $\mathbb Z_2$ at every pin

**PROVED.** Consider the $\mathbb Z_2$ Wilson slab of height $d\ge1$ on any periodic spatial shape, with fixed walls $(w_b,w_t)$ and omitted wall plaquettes. Write $k^o_\xi(w_b,w_t)$ for the slab sum with plaquette signs $\xi$, and $\rho(w_b,w_t)=k^o_\tau(w_b,w_t)/k^o(w_b,w_t)=k^o(c_iw_b,w_t)/k^o(w_b,w_t)$. Then for every $\beta\ge0$ and every pair of walls
$$
 \rho(w_b,w_t)\ \ge\ \rho(1,1)=S_i(d). \tag{A7}
$$
*Proof.* Moving the seam flip of the bottom wall into the bulk changes exactly the bottom-layer $(0,i)$ seam plaquettes, each of which contains one flipped link; spatial wall plaquettes contain two or none and are omitted anyway. Each plaquette $p$ with a free link has value $s_pf_p(x)$, where $f_p(x)$ is the product of its free spins and $s_p=s_p(w_b,w_t)=\pm1$ is the product of its wall spins. Put $Z_1=k^o_\tau(w)$, $Z_2=k^o(1)$, $Z_3=k^o(w)$, $Z_4=k^o_\tau(1)$, with the first factor in variables $x$ and the second in $y$. Only the sheet terms differ between $Z_1Z_2$ and $Z_3Z_4$:
$$
 Z_1Z_2-Z_3Z_4=\sum_{x,y}e^{C(x,y)}\,2\sinh\Big(\beta\sum_{p\in\rm sheet}\big(f_p(y)-s_pf_p(x)\big)\Big),\qquad
 C=\beta\sum_{p\notin\rm sheet}\big(f_p(y)+s_pf_p(x)\big).
$$
Every term has the form $f_p(y)+\epsilon f_p(x)$, $\epsilon=\pm1$, with the same character $f_p$ in both copies. Expand $e^C$ and the odd function $\sinh$ in power series; all coefficients are nonnegative. Each resulting term is $\sum_{x,y}\prod_a(f_a(y)+\epsilon_af_a(x))$. Substitute $x=yz$ (spinwise): it becomes $\sum_y\prod_af_a(y)\cdot\sum_z\prod_a(1+\epsilon_af_a(z))\ge0$, since the first sum is $0$ or positive (characters) and each factor of the second is $\ge0$. This is Ginibre's duplication (row 2257 §3, row 2277 "Abelian comparison cone") with $y$ as the first variable. Hence $Z_1Z_2\ge Z_3Z_4$, which is (A7). $\square$

**PROVED (corollary).** For the $\mathbb Z_2$ torus of time period $N$ and every $1\le d\le N$ (divisor or not), $R_i\ge S_i(d)$. Condition on the slices at times $0$ and $d$ (one slice if $d=N$). The twisted/untwisted ratio is $\mathbb E[\rho(w_0,w_d)]$ under the untwisted two-slice law, since the twist sheet lies in the first slab and the full spatial wall factors are common. Apply (A7). This removes the divisor condition and the relative-centre-class issue of (6)–(7) for $\mathbb Z_2$. The same proof works for U(1) when all wall links take values in $\{0,\pi\}$, using the U(1) duplication of row 2277. General U(1) wall phases give couplings $\cos(a\cdot x+\phi_p)$, outside the cone; (A7) is not claimed for them.

### 4.2 Where SU(2) breaks each step

**PROVED (three separate failures, each with a witness).**
- (S1) *Frustration.* The sign product over a closed surface is free in SU(2). This creates twisted-only backgrounds, $b^\tau>0$ (Section 3.1), and the even-part loss (A6).
- (S2) *Doubled positivity fails even for central couplings.* Suppose Ginibre's duplication lemma held for SU(2) with the family $\{\operatorname{Re}U_p\}\cup\{\operatorname{Re}h_2\}$ (normalized real traces), all couplings real multiples. Expanding exponentials as in row 2257 Step 2(ii) would give $\langle(\operatorname{Re}h_2)^2\rangle^0\ge|\langle(\operatorname{Re}h_2)^2\rangle^{e_1}|$. Row 2264 (Section 1.1) gives $\langle\chi_1(h_2)\rangle^{e_1}>\langle\chi_1(h_2)\rangle^0$ with $\chi_1=4(\operatorname{Re}h)^2-1$, a contradiction. So for SU(2) at $4^4$, $\beta\ge L^{32L}$, some finite product $\prod_a(f_a(x)\pm f_a(y))$ from this family has a negative doubled Haar integral. Hence (A7) has no SU(2) proof by duplication even for central (sign-only) pins.
- (S3) *Noncentral pins change the coupling functions.* For an SU(2) wall $w$ the wall-adjacent coupling in the $x$-copy is $\operatorname{Re}\operatorname{tr}(\text{wall word}\cdot\text{free word})/2$, a different function from the $y$-copy one, not a sign multiple. The doubled difference $D(w)=k^o_\tau(w)k^o(1)-k^o(w)k^o_\tau(1)$ satisfies $D(w)\ge0\iff\rho(w)\ge S$. At the noncommuting pin $w_\epsilon$ of row 2277 (9), $P=4$, $\beta\ge2^{68}$, $D(w_\epsilon)<0$ (Section 1.3). The mechanism is visible in the action: the twisted ramp $e^{X\pi t/m}$ on the longitudinal links must fail to commute with the transverse wall links $e^{\epsilon X},e^{\epsilon Y}$, which costs at least $\kappa$ above $\Delta_1(P)$. For $\mathbb Z_2$ and U(1) every ramp commutes. For U(1) with general wall phases (S3) already blocks the duplication proof pointwise (whether pointwise domination then fails is not decided here), yet the U(1) *average* holds by (8). So (S3) alone does not obstruct the average. (S1)–(S2) are the SU(2)-specific failures, and both act on the average, not only on pins.

## 5. The charged budget: the endpoint moves from $1/6400$ to $1/240$

**PROVED (rooted connected sets).** In a graph of maximum degree $\Delta$ with a fixed order of the neighbours at each vertex, the number of connected vertex sets of size $M$ containing a given root is at most $\binom{\Delta M}{M-1}$. *Proof.* Run breadth-first search inside the set from the root, scanning neighbour slots in the fixed order. It lists the set as $v_1,\ldots,v_M$ and assigns to each $v_k$ the set $C_k$ of slots in which it discovers new vertices; $\sum_k|C_k|=M-1$. The map from the set to $\{(k,s):s\in C_k\}\subset[M]\times[\Delta]$ is injective, because rerunning the search from the root with these slots rebuilds the list. $\square$ Edge-adjacent plaquettes in four dimensions have $\Delta=4\cdot5=20$. With $(M-1)!\ge((M-1)/e)^{M-1}$, $\binom{20M}{M-1}\le(20M)^{M-1}/(M-1)!\le(20eM/(M-1))^{M-1}$, which is at most $58^{M-1}$ for $M\ge16$ since $20e\cdot16/15<57.991$.

**PROVED (sharper form of (15)).** On any rectangular torus with time period $N$ and twist direction $i$, with $M=n_iN$ and $A_\perp=V/n_i$,
$$
 \delta_i\ \le\ A_\perp\binom{20M}{M-1}\big(1-e^{-2\beta}\big)^M. \tag{A8}
$$
This is the proof of (15) with the depth-first count $20^{2(M-1)}$ replaced by the breadth-first count. The remaining steps (activation independence given the field, the odd edge-connected component that covers all $M$ base faces, the $A_\perp$ lifts of the sheet face) were re-derived in Section 3.

**PROVED (four shapes).** Let $N=D\ge3$ and shape $(2D)^jD^{3-j}$, $j=0,1,2,3$. Short axes ($n_i=D$) have $M=D^2$, $A_\perp=2^jD^2$, and there are $3-j$ of them; long axes have $M=2D^2$, $A_\perp=2^{j-1}D^2$, and there are $j$. So $\sum_{\rm short}A_\perp\le4D^2$ and $\sum_{\rm long}A_\perp\le12D^2$ for all $j$. With $p=1-e^{-2\beta}\le2\beta\le1/120$ for $0\le\beta\le1/240$,
$$
 \sum_{i=1}^3\delta_i\ \le\ 4D^2\tbinom{20D^2}{D^2-1}p^{D^2}+12D^2\tbinom{40D^2}{2D^2-1}p^{2D^2}\ <\ \frac{2}{6001}. \tag{A9}
$$
*Check.* $D=3$: with $\binom{20M}{M-1}\le(20M)^{M-1}/(M-1)!$, the right side is at most $36\frac{180^8}{8!}120^{-9}+108\frac{360^{17}}{17!}120^{-18}=1.91\times10^{-4}$. $D=4$: with $58^{M-1}$ and $x=58/120\le29/60$, at most $64\cdot120^{-1}x^{15}+192\cdot120^{-1}x^{31}=9.8\times10^{-6}$. For $D\ge4$ each term $D^2p\,x^{D^2-1}$ (or with $2D^2$) decreases in $D$, since $\frac{(D+1)^2}{D^2}x^{2D+1}\le\frac{25}{16}x^9<1$. The three integer inequalities (cleared denominators), the factorials and the shape weights are checked by the Lean kernel below. By (19), $Z_{\rm charged}/Z_{\rm neutral}\le1/6000$ on all four shapes for every $D\ge3$ and $0\le\beta\le1/240$.

**Scope.** The previous endpoint was $\beta\le1/6400$ (16). The new endpoint is $1/240$, a factor $26.7$. It is still far from $\beta=1$: the asymptotic Peierls condition of (A8) is $(20e)(1-e^{-2\beta})<1$, i.e. $\beta<0.0093$, and (A6) shows the method loses $(16/3\pi)^{M}$ even as $\beta\to0$. The neutral bound is separate and not addressed here. In this range row nexitc (L409–420 of `library/cmteh-nexitc-astra62.md`) already pays $\Theta_{\rm all}\le1/7688$ directly for $\beta\le1/36$ but only for $N\ge64$. So (A9) adds the charged half of the split for $3\le D\le63$, $\beta\le1/240$, where no neutral bound is recorded. Worth-doing assessment: low; it is a by-product of Section 3.

**Lean (Mac mini, folder `/Volumes/SANDISK SSD/lean-replay/r2292`).** File `R2292Budget.lean` (sha256 `621d3257e9f2ee4e5a48c8d1e20b2431085cd38dfeb0419af053035f89f4279e`; copy in the scratch folder `cmtej-flux-average/`). Memory free 68 percent before the run. Lean 4.36.0 (arm64-apple-darwin24.6.0, commit 611c117bfaf7), `-j1 -M 4000`, plain `decide` over `Nat`, exit status 0. Verbatim `#print axioms` output:
~~~text
'R2292.fact8' does not depend on any axioms
'R2292.fact17' does not depend on any axioms
'R2292.budgetD3' does not depend on any axioms
'R2292.budgetD4' does not depend on any axioms
'R2292.stepRatio' does not depend on any axioms
'R2292.shapeWeights' does not depend on any axioms
~~~
The kernel checks: $8!$, $17!$; $6001(36\cdot180^8\cdot17!\cdot120^9+108\cdot360^{17}\cdot8!)\le2\cdot8!\cdot17!\cdot120^{18}$; $6001(64\cdot29^{15}60^{16}+192\cdot29^{31})\le240\cdot60^{31}$; $25\cdot29^9<16\cdot60^9$; the eight shape-weight inequalities. The bounds $1-e^{-2\beta}\le2\beta$, $(M-1)!\ge((M-1)/e)^{M-1}$ and $20e\cdot16/15<58$ are analytic and not in Lean.

## 6. The second candidate: the flat-conditioning source (14), and $\beta=1$

### 6.1 Pin-resolved strong coupling and the sector responses

**PROVED (fixed $P\ge3$, $d=P$, $\beta\downarrow0$, uniformly in the pin).** With $L_y(w)$ the $P^2$ straight $i$-lines of the slice,
$$
 \rho_i(w)=1-2(\beta/4)^{P^2}\sum_y\chi_{1/2}\big(L_y(w)\big)^2+O_P(\beta^{P^2+1})\quad\text{uniformly in }w. \tag{A10}
$$
The omitted-wall kernels are analytic in $\beta$ with Taylor coefficients continuous on the compact pin space. The odd part of $k^o(w,w)$ starts at the straight relative cylinders; the ring computation of row 2277 gives each the weight $u^{P^2}\chi_{1/2}(g)\chi_{1/2}(g')$ with boundary holonomies $g=g'=L_y(w)$, and the twist reverses the sign of $g$. The even normalization is $1+O_P(\beta)$. Hence $\rho_i(w)-S_i=2(\beta/4)^{P^2}\sum_y(4-\chi_{1/2}(L_y)^2)+O_P(\beta^{P^2+1})$. The adverse mass is $\mathbb E_\mu(S_i-\rho_i)_+=O_P(\beta^{P^2+1})$ and the favourable mass is $6P^2(\beta/4)^{P^2}+O_P(\beta^{P^2+1})$ (Haar mean of $\chi_{1/2}^2$ is $1$). This is the pin-resolved form of (17): at fixed $P$ the adverse fraction of the signed excess is $O_P(\beta)$. It is not uniform in $P$.

**ARGUED (the $K$-integrand of (14) at leading order).** Insert (A10) in (14): $-\operatorname{Cov}_{\mu_K}(\rho_i,O)=2(\beta/4)^{P^2}\sum_y\operatorname{Cov}^{(0)}_K(\chi_{1/2}(L_y)^2,O)+O_P(\beta^{P^2+1})$, where $\operatorname{Cov}^{(0)}_K$ is taken in $e^{KO}\,dw$ on one slice at $\beta=0$. The integral over $K$ is $2(\beta/4)^{P^2}\sum_y(4-1)$, the correct sign. Termwise in $K$ the sign is the monotonicity of $K\mapsto\mathbb E^{(0)}_K[\chi_{1/2}(L_y)^2]$ under the centre-blind source, an SU(2) correlation question on a single three-dimensional slice at zero coupling. At $K=0$ it holds: only $y=0$ correlates under Haar, with covariance $\tfrac14\operatorname{Var}(\chi_{1/2}^2)>0$. For $K>0$ it is not proved. Uniformity of the $O_P(\beta^{P^2+1})$ remainder in $K\in[0,\infty)$ is not proved either.

So (14) is favourable at strong coupling once integrated, may be favourable termwise there, and is adverse termwise at $4^4$ large $\beta$ in its transverse terms (Section 2). Neither regime gives a bound at $\beta=1$.

### 6.2 Status at $\beta=1$

**OPEN.** Neither $R_i\ge S_i$ nor any $\delta_i\le C_i(1-S_i)+\varepsilon_i$ with explicit uniform constants is proved at $\beta=1$ for any $P\ge3$. No counterexample was found or built. The reasons each available route stops, with the step that fails:

| Route | Step that fails at $\beta=1$ | Label |
|---|---|---|
| Centre-sum pairing, (15), (A8) | Peierls needs $20e(1-e^{-2\beta})<1$, i.e. $\beta<0.0093$; at $\beta=1$ the factor is $47$. Even at $\beta\to0$ the even part loses $(16/3\pi)^{P^2}$, (A6). | PROVED |
| Conditional $\mathbb Z_2$ given the SO(3) background | Backgrounds with $a_p\approx1$, $\eta$ a coboundary give a ferromagnetic $\mathbb Z_2$ gauge theory at coupling $\approx1$, above the self-dual point $\tfrac12\log(1+\sqrt2)\approx0.4407$, hence deconfined, with order-one conditional deficit. A bound uniform in backgrounds is impossible; the SO(3) disorder of the true law must be used. | ARGUED (self-duality CITED from memory: Wegner, J. Math. Phys. 12 (1971) 2259; not re-read) |
| Ginibre / $K$-path (row 2257, (14)) | No SU(2) duplication lemma; it fails at $4^4$ (Section 4.2, (S2)). | PROVED |
| Action minima, (2)–(4) | Window $\beta>\tfrac{12}{5}P^4\log(648\pi^3P^6)$, $\ge11197$ at $P=4$. | PROVED (window) |
| Fixed-period bound 2264 (6) | Constant $C(P)=2(4L)^{P^2}e^{6LH_P}$. | PROVED, useless at $\beta=1$ |
| Tomboulis–Yaffe / Kanazawa | Bounds loops by the deficit, not the deficit. | CITED (row 2277 L252) |

**GUESSED (size of the physical quantities at $\beta=1$).** Leading strong coupling with $u(1)=I_2(1)/I_1(1)=0.240194$ gives $\delta_i\approx2A_\perp u^M$. At $D=3$ the four shapes give $\sum_i\delta_i\approx1.44\times10^{-4}$, $1.92\times10^{-4}$, $1.92\times10^{-4}$, $1.5\times10^{-9}$ against the allowance $2/6001=3.33\times10^{-4}$. The first correction to the string tension, $e^{4u^4M}$, adds about $4\%$. For $D\ge4$ the sums are below $10^{-8}$. On the cube the leading ratio is $\delta_i/(1-S_i)\to1/4$, with the wall-bump enhancement ($u^3$ instead of $u^4$ next to a flat wall) pointing the same way. So the unit comparison and the charged budget are both expected to hold at $\beta=1$, the budget with a margin of only about $1.7$ at $D=3$. These numbers are a guide (strong-coupling series, not a proof); the `nums.py` script in the scratch folder computes them.

### 6.3 What the allowance and side range actually reached are

| Statement | Coupling | Sides | Shapes | Error allowance |
|---|---|---|---|---|
| $\sum_i\delta_i\le2/6001$ (A9) | $0\le\beta\le1/240$ | every $D\ge3$ | all four, common $\beta,D$ | $2/6001$ (realized $\le1.92\times10^{-4}$ at $D=3$) |
| $R_i\ge S_i(d)$, unit constant, $\varepsilon_i=0$ | all $\beta$ | all, any $1\le d\le N$ | any rectangular | $\mathbb Z_2$ (A7), U(1) by (8) |
| $R_i>S_i(d)$, SU(2), unit constant | $(0,\beta_0(P))$ non-explicit; $\beta>\tfrac{12}{5}P^4\log(648\pi^3P^6)$ | fixed $P$ | cube | $0$ |
| anything at $\beta=1$ | — | — | — | none |

The neutral control required by the split entrance is not addressed. A comparison with a large flat deficit at fixed $P$ (the large-$\beta$ window) does not pay (19), since there $\delta_i\to1$.

## 7. Tests of the new statements

| Test | Centre-sum pairing (A1)–(A6) | $\mathbb Z_2$ pointwise (A7) | Budget (A9) | Pin-resolved (A10) |
|---|---|---|---|---|
| $\beta\to0$, fixed $P$ | reproduces $\delta=2P^2(\beta/4)^{P^2}$ as $b^1-b^\tau$; loss factor (A6) | holds | holds | reproduces (17), adverse mass $O_P(\beta^{P^2+1})$ |
| large $\beta$, fixed $P$ | $b^1,b^\tau\to1$, no information | holds | not applicable | not applicable |
| Abelian ($\mathbb Z_2$) | exact, $b^\tau=0$ | the statement itself | same bound holds | — |
| adverse noncommuting pin $w_\epsilon$ | — | no SU(2) analogue: $D(w_\epsilon)<0$ | — | — |
| $4^4$, $\beta\ge L^{32L}$ | — | no SU(2) duplication (S2) | — | — |

## 8. Labels

- Section 1: CHECKED by this row (Claude Opus 5.5), line by line, for row 2264 §1–3 and row 2277 (2)–(4), (9). Row 2277 (10) read, not re-derived. Rows 2264 and 2277 were written by Codex gpt-6.2-astra, so this is a cross-provider check; it is a reading check, not an independent derivation, except where a step was re-derived by another route (noted in Section 1). The logarithmic-concentration remark: ARGUED.
- (A0) and its consequences (a)–(d): PROVED (given Section 1). The (14) source sign at large $\beta$: ARGUED.
- (A1)–(A4): PROVED. No further SO(3) pairing by gauge maps: ARGUED. (A5)–(A6): PROVED at fixed $P$ as $\beta\to0$. Section 3.3 limits: PROVED; background reading: ARGUED.
- (A7) and its corollary, U(1) with $\{0,\pi\}$ walls: PROVED. (S1)–(S3): PROVED as stated (each a consequence of a cited or checked witness).
- Breadth-first count, (A8), (A9): PROVED; integer arithmetic Lean-checked (output verbatim above). No floating-point step is used in a proof.
- (A10): PROVED at fixed $P$. Its use in (14): ARGUED.
- $\beta=1$ table: route failures PROVED or ARGUED as marked; physical sizes GUESSED.
- No other model has read this note.

Scratch files: `cmtej-flux-average/nums.py`, `nums2.py`, `nums3.py` (guides and exact rational checks of (A9)), `R2292Budget.lean`, `lean.out`.

Status: complete.

RESULT: PROVED/CHECKED that the 4^4 obstruction is valid: at P=4 and β≥(100·4^4)^(32·100·4^4) the transverse adjoint line reverses, R_1>S_1(d) strictly (already for β>11197), and adverse noncommuting pins have positive mass; this forces Cov_μ(ρ_1,χ_1(h_2))>0 and so rules out monotone/FKG orderings in transverse adjoint order, but not (FU-B), (14) integrated, or longitudinal orderings. PROVED the exact centre-sum pairing R=(1-b^1)/(1-b^τ) with law, Jacobian and unpaired twisted-only SO(3) backgrounds, and that it loses ½(16/3π)^{P^2} at β→0 and carries no sign at large β, so it cannot give a unit comparison. PROVED Z_2 pointwise domination ρ(w_b,w_t)≥S(d) for all pins, all β, all d, and located the SU(2) failures (closed-surface sign freedom; no SU(2) duplication, witnessed at 4^4; noncentral pins). PROVED (Lean-checked arithmetic) Σ_iδ_i≤2/6001 on all four shapes for every D≥3 at 0≤β≤1/240 (was 1/6400); no neutral control. FAILED to prove or refute R_i≥S_i, or any δ_i≤C_i(1-S_i)+ε_i with uniform constants, at β=1 for any P≥3 (strong-coupling guide: both hold, budget margin ≈1.7 at D=3). First unproved step: a sign-sensitive bound on the frustrated difference b^1_T−b^τ_T (equivalently the signed excess of (13)) at β=1 that keeps the centre-odd χ_{1/2} correlation and uses the SO(3) disorder of the true law.
