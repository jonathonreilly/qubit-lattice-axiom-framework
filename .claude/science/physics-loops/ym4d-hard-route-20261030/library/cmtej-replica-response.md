# cmtej replica response (FINISH row 2288)

Status: done 2026-12-06. Labels: PROVED, CHECKED, ARGUED, GUESSED, CITED. Floating-point results are guides, never proof steps.

Record read: `~/ym4d-lead/clone` at `4f6c469b04757eaff3667516622c48425a5472e8`; `L` = `.claude/science/physics-loops/ym4d-hard-route-20261030`.
Read in full: `L/library/cmtei-signedseams-astra62.md` (row 2272), `L/library/cmteh-signedext-opus.md` (row 2249).
Author: Claude Opus 5.5, laptop subagent. Nobody else has checked this note.

## 0. Answer in brief

No D-uniform bound on the signed integral over Q was obtained. The obstruction is precise.

1. **PROVED (sign on the diagonal corner squares).** For the homogeneous Wilson action, the interpolated seam operator $S_s$ is a positive operator for $0\le s\le\frac12$, and $S_s=S_{1-s}\Sigma$ with $\Sigma$ the replica swap. Hence, for every $D\ge3$, $\beta\ge0$ and $0\le a\le\frac12$,
   $$\int_0^a\!\!\int_0^a\operatorname{Cov}_{s,t}(J_0,J_h)\,ds\,dt=-\log\cos^2\theta_a\ \ge 0,$$
   where $\theta_a$ is a Hilbert–Schmidt angle (§3). The same holds on $[1-a,1]^2$. Also $\operatorname{Cov}_{s,s}(J_0,J_h)\ge0$ for all $s$. So the integral over $Q$ is $2\Delta(1/8)\ge0$, with no interpolation remainder and no contact term. This step uses the exponential Wilson action.
2. **PROVED (the corner value).** At $(0,0)$ the wrong-sheet marks drop out, and $\operatorname{Cov}_{00}(J_0,J_h)=2\beta^2\,\partial_{b_0}\partial_{b_h}\log Z_D$. This equals $2\beta^2$ times the transfer correlator of the electric multiplier $N=\sum_e\nu(j_e)$, $\nu(j)=-1+2j/\beta+I_{2j+2}(\beta)/I_{2j+1}(\beta)$. It is nonnegative for every $D$ (§2).
3. **ARGUED, with exact controls (Q is not a weak-seam region).** On $Q$ the seam is not a small perturbation. The tilt changes the local law once $s\beta\gtrsim1$, and after that the replicas stay locked with a stiffness of relative size $s(1-s)$, which acts as a relevant defect at box scale. In the exact two-state chain control the $Q$-integral rises with $D$ and exceeds the whole-square value (§5). The corner Taylor value overestimates it by a factor of 2.6 there. A bound on $Q$ is therefore a bound on a physical replica-locking correlation in the box of side 4. It is not easier than the whole-square entrance.
4. **First unproved step.** An upper bound $\sin^2\theta_{1/8}\le 1/6001$ (equivalently $\Delta(1/8)\le1/6000$) for the dressed seam vectors at $D=4/a_N$, $\beta=\beta_{N,P}$. It requires a per-translate $O(D^{-3})$ decay of the locked-seam response at physical separation 2. No proved step pays the $D^3$ translates.

## 1. Setting (re-derived)

Notation is that of row 2272 (1)–(3). Time direction $i$, period $n=D$, $h=\lfloor D/2\rfloor$. At a cut $u$ and positive edge $e$, sheet $b$ has the transported lower link $B^b=(H^b_{u,x})^{-1}U^b_{u,e}H^b_{u,y}$ and upper link $C^b=U^b_{u+1,e}$, as unit quaternions in $\mathbb R^4$. The swap changes the log weight by $j_{u,e}=-\beta(B^0-B^1)\cdot(C^0-C^1)$.

**PROVED (rewriting the interpolated seam).** The log weight at parameter $s$ on edge $e$, apart from the constant $-2\beta$, is
$$\beta\sum_{b,b'}M_{bb'}(s)\,B^b\cdot C^{b'},\qquad M(s)=\begin{pmatrix}1-s&s\\ s&1-s\end{pmatrix}.$$
Check: $(1-s)(B^0C^0+B^1C^1)+s(B^0C^1+B^1C^0)$ minus the straight value is $-s(B^0-B^1)\cdot(C^0-C^1)=s\,j/\beta$. $M(s)$ has eigenvalues $1$ (vector $(1,1)$) and $1-2s$ (vector $(1,-1)$). It is positive semidefinite exactly for $s\le\frac12$, and $M(1-s)=M(s)P_\Sigma$ with $P_\Sigma$ the $2\times2$ swap.

## 2. Controls before any bound

### 2.1 Common random sign (PROVED)

Let $\sigma=\pm1$ with probability $\frac12$ each. Let $X=a\sigma+\xi$, $Y=b\sigma+\eta$, with $\sigma,\xi,\eta$ independent and $\xi,\eta$ centred. Then $\operatorname{Cov}(X,Y\mid\sigma)=0$, while $\operatorname{Cov}(\mathbb E[X|\sigma],\mathbb E[Y|\sigma])=ab$. So $\operatorname{Cov}(X,Y)=ab$. An estimate that keeps only the conditional covariance returns $0$. It fails whenever $ab\ne0$.

In row 2272 (8) the second sum is this term. The identity of §3 below does not split the covariance. It is an endpoint resummation. It therefore keeps both terms automatically. The two-state chain of §5 is this control with $\sigma$ the slow spin. Its whole response comes from the common sign.

### 2.2 Independent sheets at (0,0) (PROVED)

At $(0,0)$ the two sheets are independent ordinary $D^4$ tori. Take $D\ge4$, so $2\le h$ and $h+1\notin\{0,1\}$ mod $D$.

- A wrong-sheet term at cut $0$ is $B^0\cdot C^1$ or $B^1\cdot C^0$. Apply the centre gauge flip $-1$ on the *other* sheet at the upper endpoint $y$ of $e$ in layer 1. That sheet's Wilson law and Haar measure are invariant. The term changes sign. No term at cut $h$ changes, because layers $h,h+1$ do not contain layer 1. So the covariance of a wrong-sheet term at cut 0 with any term at cut $h$ is $0$, and its mean is $0$. The same argument at layer $h+1$ removes wrong-sheet terms at cut $h$.
- Cross-sheet covariances of straight terms vanish by independence.

Hence, with $u(P)$ the half trace of the ordinary temporal plaquette,
$$\operatorname{Cov}_{00}(j_{0,e},j_{h,f})=2\beta^2\operatorname{Cov}_D\bigl(u(P_{0,e}),u(P_{h,f})\bigr),\qquad
\operatorname{Cov}_{00}(J_0,J_h)=2\beta^2\operatorname{Cov}_D(E_0,E_h),$$
where $E_u=\sum_e u(P_{u,e})$ is the sum over the $3D^3$ temporal plaquettes of slice $u$. This agrees with row 2272 line 286.

**PROVED (the plane sum as a source response).** Give the temporal plaquettes of slice $u$ their own coupling $b_u$. Then $\partial_{b_u}\log Z_D=\langle E_u\rangle-3D^3$, so $\operatorname{Cov}_D(E_0,E_h)=\partial_{b_0}\partial_{b_h}\log Z_D$ at $b_0=b_h=\beta$.

**PROVED (transfer spectral form).** Let $c_j(b)=\int w_b\chi_j/d_j\,dg$. The Haar density $(2/\pi)\sin^2\theta$ and $\chi_j=\sin((2j+1)\theta)/\sin\theta$ give $\int e^{b\cos\theta}\chi_j=I_{2j}(b)-I_{2j+2}(b)=2(2j+1)I_{2j+1}(b)/b$. So $c_j(b)=2e^{-b}I_{2j+1}(b)/b$. With $I_n'=I_{n+1}+(n/b)I_n$,
$$\nu(j):=\partial_b\log c_j(b)=-1+\frac{2j}{b}+\frac{I_{2j+2}(b)}{I_{2j+1}(b)} .$$
The slice kernel is $T_b=M^{1/2}PK_bPM^{1/2}$ (row 2272 line 50), with $K_b=\otimes_e k_b$ diagonal in the electric basis. Then $\partial_bK_b=K_bN$ with $N=\sum_e\nu(j_e)$. $N$ is a function of the link Casimirs, so it commutes with $K_b$, with $P$ and with $M$. Put $A=M^{1/2}PK^{1/2}$, so $T=AA^*$, and $\check T=A^*A\ge0$. Cyclicity gives
$$\operatorname{Cov}_D(E_0,E_h)=\frac{\operatorname{Tr}(N\check T^{\,h}N\check T^{\,D-h})}{\operatorname{Tr}\check T^D}-\Bigl(\frac{\operatorname{Tr}N\check T^D}{\operatorname{Tr}\check T^D}\Bigr)^2
=\sum_{a,b}\frac{|N_{ab}|^2\lambda_a^{D-h}\lambda_b^{h}}{Z}-\langle N\rangle^2 .$$
($\nu$ grows only linearly in $j$ and $c_j$ decays faster than any exponential, so all traces converge.)
Only zero-momentum, gauge-invariant, cubic- and centre-invariant states $a,b$ contribute, because $N$ has all these symmetries.

**PROVED (sign).** Symmetrize in $a\leftrightarrow b$ and use AM–GM, then keep the diagonal and use Cauchy–Schwarz with weights $\lambda_a^D/Z$:
$$\operatorname{Cov}_D(E_0,E_h)\ \ge\ \sum_{a,b}\frac{|N_{ab}|^2(\lambda_a\lambda_b)^{D/2}}{Z}-\langle N\rangle^2\ \ge\ \sum_a\frac{N_{aa}^2\lambda_a^D}{Z}-\langle N\rangle^2\ \ge0 .$$
So the integrand at the corner is nonnegative for every $D$.

**ARGUED (weak-coupling form).** From $c_j\approx b^{-3/2}e^{-j(j+1)/b}$, $\nu(j)=-\tfrac3{2\beta}+j(j+1)/\beta^2+O(\beta^{-2})$ in the $j$-independent part. So $2\beta^2\operatorname{Cov}(E_0,E_h)\approx 2\beta^{-2}$ times the zero-momentum correlator of the electric energy $\sum_e j_e(j_e+1)$ at separation $h$. This is a dimension-four operator. In a continuum picture its plane-sum correlator at separation $D/2$ falls like $D^{-2}$ up to logarithms. That is GUESSED from dimension counting only. No bound is proved.

**What the corner value can and cannot do.** The integrand at $(0,0)$ is small in this picture. But §4–§5 show that the integrand on $Q$ is not close to it. A Taylor expansion from the corner has remainder $\partial_s\operatorname{Cov}=\kappa_3(J_0,J_0,J_h)$, a third cumulant with $D^9$ placement terms. The probability-law contact is in this third cumulant. Nothing here bounds it on $Q$.

## 3. Both cut sources on: positivity and the angle identity

**Lemma 1 (PROVED).** Let $\mathcal H=L^2$ of the spatial links of one slice on both sheets, with Haar probability. Let $\Pi=P\otimes P$ be the projection onto functions invariant under *independent* vertex gauges on the two sheets. Define the kernel
$$K^s_0(X,Y)=\prod_e\exp\Bigl(\beta\sum_{b,b'}M_{bb'}(s)\,X^b_e\cdot Y^{b'}_e\Bigr)$$
and $S_s=\mathcal M^{1/2}\Pi K^s_0\Pi\,\mathcal M^{1/2}$, where $\mathcal M=M\otimes M$ multiplies by the spatial plaquette weights of the slice on both sheets (half on each side of the layer). Write $\mathbb T=S_0=T\otimes T$. Then

(a) $Z(s,t)\,e^{\text{const}}=\operatorname{Tr}\bigl(S_s\,\mathbb T^{h-1}S_t\,\mathbb T^{D-h-1}\bigr)$;

(b) $S_s\ge0$ for $0\le s\le\frac12$;

(c) $S_s=S_{1-s}\Sigma=\Sigma S_{1-s}$ for all $s$, where $\Sigma$ exchanges the two sheets; in particular $S_{1/2}=S_{1/2}\Sigma$.

*Proof.* (a) At cut $u$ the time links $H^b_{u,x}$ occur only in that layer. They act on sheet $b$ of the lower slice as an independent vertex gauge, $B^b=H^b\cdot X^b$. So integrating them applies $\Pi$ to the lower argument of $K^s_0$. The time links of the next layer apply an independent gauge on each sheet of the upper slice, so the next operator $O$ satisfies $O=\Pi O$. This inserts the second $\Pi$. The constant $e^{-2\beta}$ per edge is the same in both wirings and is omitted. Ordinary layers are the case $s=0$. The spatial weights are split as in row 2272 line 50.

(b) Put $\Phi(X)=(M(s)^{1/2}\otimes I_4)\,(X^b_e)_{b,e}$, a real vector. Then the exponent is $\beta\langle\Phi(X),\Phi(Y)\rangle$. The exponential of a positive semidefinite inner-product kernel is a positive definite kernel (power series with nonnegative coefficients and the Schur product theorem). The kernel is continuous on a compact space, so $K^s_0$ is a positive integral operator. Then $\langle f,S_sf\rangle=\langle\Pi\mathcal M^{1/2}f,K^s_0\,\Pi\mathcal M^{1/2}f\rangle\ge0$, since $\Pi$ is an orthogonal projection and $\mathcal M^{1/2}$ is a positive multiplication operator.

(c) $M(1-s)=M(s)P_\Sigma$, so $K_0^{1-s}(X,\Sigma Y)=K_0^s(X,Y)$. $\Pi$ and $\mathcal M$ commute with $\Sigma$. The symmetric matrix $M(s)$ also gives $K_0^s(\Sigma X,\Sigma Y)=K_0^s(X,Y)$, which gives the second equality. ∎

Note that $K_0^s$ is invariant only under the *diagonal* gauge group (the same $h$ on both sheets, an orthogonal map of $\mathbb R^4$ applied to all four vectors). This is the common-frame statement of row 2272 line 35. Lemma 1 does not need more.

**Theorem 2 (PROVED).** Let $X=\mathbb T^{h-1}$, $Y=\mathbb T^{D-h-1}$ (both $\ge0$; for $D=3$, $X=\Pi$). For $s\in[0,\frac12]$ put $V_s=X^{1/2}S_sY^{1/2}$ in the Hilbert–Schmidt space. Then $Z(s,t)=\langle V_s,V_t\rangle_{HS}$ for $s,t\in[0,\frac12]$. Consequently, for every integer $D\ge3$, every $\beta\ge0$ and every $a\in[0,\frac12]$:

1. $\displaystyle\Delta(a):=\int_0^a\!\!\int_0^a\operatorname{Cov}_{s,t}(J_0,J_h)\,ds\,dt=\log\frac{Z(a,a)Z(0,0)}{Z(a,0)Z(0,a)}=-\log\cos^2\theta_a\ \ge0$, with $\cos\theta_a=\langle V_a,V_0\rangle/(\|V_a\|\|V_0\|)$;
2. $\displaystyle\int_{1-a}^1\!\!\int_{1-a}^1\operatorname{Cov}_{s,t}\,ds\,dt=\Delta(a)$;
3. $\operatorname{Cov}_{s,s}(J_0,J_h)\ge0$ for every $s\in[0,1]$;
4. $\displaystyle\int_Q\operatorname{Cov}_{s,t}(J_0,J_h)\,ds\,dt=2\Delta(1/8)\ge0$.

*Proof.* $\operatorname{Tr}(S_sXS_tY)=\operatorname{Tr}\bigl((Y^{1/2}S_sX^{1/2})(X^{1/2}S_tY^{1/2})\bigr)=\langle V_s,V_t\rangle$, with $S_s$ self-adjoint. All kernels are real, so $Z(a,0)=Z(0,a)$. Part 1 is the corner difference of (3) of row 2272, followed by Cauchy–Schwarz. For part 2, $Z(s,t)=\operatorname{Tr}(S_{1-s}\Sigma XS_{1-t}\Sigma Y)=Z(1-s,1-t)$, because $\Sigma$ commutes with $X,Y$ and $\Sigma^2=1$. For part 3 on $[0,\frac12]$, $s\mapsto V_s$ is smooth, and
$\partial_s\partial_t\log\langle V_s,V_t\rangle|_{s=t}=(\|V_s'\|^2\|V_s\|^2-\langle V_s',V_s\rangle^2)/\|V_s\|^4\ge0$. Part 2's symmetry extends it to $[\frac12,1]$. Part 4 is parts 1–2 with $a=1/8$. ∎

**How the sign survives integration.** The off-diagonal integrand $\operatorname{Cov}_{s,t}$, $s\ne t$, has no proved sign. In the spin control (§5) it is negative on part of $[0,\frac12]\times[\frac12,1]$. The integral over each diagonal corner square is still a Cauchy–Schwarz defect. No localization, no conditional split and no Taylor remainder enter. On the off-diagonal squares Lemma 1 gives $Z(s,t)=\operatorname{Tr}(S_sXS_{1-t}\Sigma Y)$, and $\Sigma Y$ is not positive. No sign follows there.

**Which step uses the exponential Wilson action.** Lemma 1(b). The interpolated log weight is linear in $s$, and the weight is the exponential of a bilinear form in the quaternion vectors. Then the geometric interpolation of the straight and swapped weights is the exponential of the symmetric form $M(s)$. For a general positive class function $w$ the interpolated seam is $w(B^0\cdot\cdot)^{1-s}w(\cdot)^s$, which is not of this form. For the coexistence mixture $w=\sum_lp_le^{\beta_l x}$ with labels kept on the departing plaquette (row 2272 line 292), the seam becomes $\prod_b w\bigl(B^b\cdot((1-s)C^b+sC^{\bar b})\bigr)$. For $0<s<1$ and a non-exponential $w$ this kernel is not a function of the symmetric form $\sum M_{bb'}B^b\cdot C^{b'}$, so the proof of Lemma 1 does not apply (ARGUED; I did not test whether the resulting operator is positive by another route). The proof uses $w(x)w(y)=w(x+y)$, which among continuous positive weights holds only for exponentials.

**Disconnected-slab check (PROVED).** Delete the temporal couplings on one unmarked layer in each arc. Its time links then integrate to one, so its kernel is the constant $1$ on each sheet. With the half weights, its operator is $|m\rangle\langle m|$, $m=\mathcal M^{1/2}\mathbf 1$, of rank one. Then $X$ and $Y$ have rank one, every $V_s$ is a multiple of the same rank-one operator, $\cos\theta_a=1$ and $\Delta(a)=0$. This agrees with row 2272 line 288.

**Remark (the whole square).** For even $D$, $Z(s,t)=Z(t,s)$ by the half-period shift. With $\Delta_{LR}=2\log Z(\frac12,0)-\log Z(0,1)-\log Z(\frac12,\frac12)$ (using $Z(\frac12,1)=Z(\frac12,0)$ from (c)), $2A_0=2\Delta(\frac12)+2\Delta_{LR}$. $\Delta(\frac12)\ge0$ is proved. $\Delta_{LR}$ has no proved sign. In the spin control $\Delta_{LR}<0$, so the diagonal corners can exceed the whole.

## 4. Size on Q: what an upper bound must show

### 4.1 The weak-seam window has vanishing area (ARGUED, elementary parts PROVED)

**PROVED.** $|j_{u,e}|\le4\beta$, so on one edge the tilt $e^{sj}$ changes the conditional weight by a factor in $[e^{-4\beta s},e^{4\beta s}]$. For $4\beta s\ll1$ the seam is a small perturbation of each edge.

**ARGUED.** At $(0,0)$ the two sheets are independent, and the transported links $B^0,B^1$ are in unrelated gauge orbits. So $|B^0-B^1|$ and $|C^0-C^1|$ are of order one, and $j$ fluctuates on the scale $\beta$, not $1$. The local law therefore changes by order one once $s\beta\gtrsim1$. On the October family $\beta_{N,P}\sim c_*\log(1/a_N)$ with $c_*=11/(3\pi^2)$ (CITED, row 2272 line 244). The window $s\lesssim1/(4\beta)$ has area $O(1/\log^2 D)$ and tends to zero. The rest of $Q$ has positive area and no small parameter.

**ARGUED (what the seam does for $s\beta\gg1$).** Per edge and sheet the seam weight is $\exp(\beta\rho\,B^b\cdot\hat C^b)$, where $\hat C^b$ is the unit direction of $(1-s)C^b+sC^{\bar b}$ and $\rho^2=1-s(1-s)|C^0-C^1|^2$ (the same $\rho$ for both sheets). Integrating $B^b$ against this gives a cost $\beta(1-\rho)\approx\frac\beta2 s(1-s)|C^0-C^1|^2$ per sheet. With $\Pi$ on the upper side the comparison is modulo a relative gauge. So the seam forces the two upper slices to be gauge-equivalent, with stiffness $\beta s(1-s)$ against the bulk stiffness $\beta$. The ratio $s(1-s)$ does not depend on $\beta$. At the box scale a defect with an order-one relative stiffness acts like a delta mass on the difference field, which is relevant. It flows to full locking. So for fixed $s\in(0,1)$ and $D\to\infty$ the seam tends to a locking defect. The $Q$-integral then tends to
$$2\Delta_{\rm lock}=2\log\frac{Z_{\rm LL}\,Z_{00}}{Z_{\rm L0}^2},$$
with $Z_{\rm LL}$ the two-replica partition function with the slices locked at both cuts and $Z_{\rm L0}$ with one cut locked. This is a physical quantity of the box of side 4. It does not contain the small width of $Q$.

### 4.2 Where the $D^3$ translates are paid (PROVED for the control, ARGUED in general)

In Theorem 2 the $D^3$ translates of the first mark are inside one Hilbert–Schmidt angle. No proved step pays them.

**PROVED (control).** For a model with independent transverse sites (the two-state chain of §5) $V_a$ is a tensor product over sites. Then $\cos\theta_a=\prod_x\cos\theta_a^{(x)}$ and $\Delta(a)=D^3\Delta^{(1)}(a)$ exactly. The translates multiply.

**ARGUED (Wilson).** Any cluster or gap argument gives $-\log\cos^2\theta_a\approx\sum_x(\text{local term})$. A $D$-uniform bound $\Delta(1/8)\le1/6000$ therefore needs a per-site value at most $1/(6000D^3)$ at separation $h=D/2$ lattice steps, which is physical distance 2. In a continuum scaling regime the per-site value is $a^3$ times a physical density. A lattice proof must produce this $a^3$, at couplings $\beta\sim c_*\log D$. That is a quantitative mass gap at the physical scale. It is the same input as the whole-square entrance (row 2249 Lemma B; row 2272 (10)).

### 4.3 The cited per-site bound does not transfer to Q

Row 2272 (11) gives $0\le2A_0\le2C_\sigma D^3\beta^{-\sigma}$. Theorem 2 gives no comparison $\Delta(1/8)\le C\cdot A_0$. In the spin control $2\Delta(1/8)$ exceeds $2A_0$ at large $D$ (§5). So even the cited $D^3\beta^{-\sigma}$ does not bound $Q$ without a new comparison. **No gain in the power of $D$ is proved here.**

### 4.4 Transfer form of the needed estimate (PROVED reformulation)

For any real $c$, $\sin^2\theta_a\le\|V_a-cV_0\|^2/\|V_a\|^2$, and $\Delta(a)=-\log(1-\sin^2\theta_a)$. With $\Omega$ the top vector of $T$ and $\mu_n$ the eigenvalues of $\mathbb T$, the leading part of $\|V_a-cV_0\|^2$ is $\sum_{n\ne0}(\mu_n/\mu_0)^{h-1}|\langle n|S_a|\Omega\Omega\rangle|^2$ times $\mu_0^{D-h-1}$, relative to $|\langle\Omega\Omega|S_a|\Omega\Omega\rangle|^2$ (ARGUED expansion; exact identity only before truncation). ARGUED: an operator-norm gap bound does not suffice. $S_a|\Omega\Omega\rangle$ is far from $|\Omega\Omega\rangle$, and $\|S_a\Omega\Omega\|^2/\langle\Omega\Omega|S_a|\Omega\Omega\rangle^2$ is of order $e^{cD^3}$, because $S_a$ acts on all $3D^3$ edges. The sum must be controlled with the cluster structure of the excited states. PROVED: for even $D$ ($X=Y$) and $0\le C\le B$, $\operatorname{Tr}(BXBX)-\operatorname{Tr}(CXCX)=\operatorname{Tr}((B-C)X(B+C)X)\ge0$, because the trace of a product of two positive operators $X^{1/2}(B-C)X^{1/2}$, $X^{1/2}(B+C)X^{1/2}$ is nonnegative. So $\kappa'\mathbb T\le S_a\le\kappa\mathbb T$ gives $\Delta(a)\le2\log(\kappa/\kappa')$. ARGUED: the best constants are extensive, $\kappa/\kappa'=e^{cD^3}$, so this route gives nothing.

### 4.5 The two families

Lemma 1 and Theorem 2 hold for every $D\ge3$ and $\beta\ge0$. They apply verbatim to the October meshes $D=4/a_N$, $\beta=\beta_{N,P}$, and to the largest-root family $a=L^{-K}$, $D=4L^K$, $\beta=\beta_K$, with the same bare $\beta$ on every box. No estimate uniform in $D$ on either family is proved.

### 4.6 Localization (CITED, not used)

Row 2272 lines 231–240 give a pointwise error, uniform in $(s,t)$, between $\operatorname{Cov}_{s,t}(j_{0,e},j_{h,f})$ and the localized $\operatorname{Cov}_{s,t}(g_{0,e},g_{h,f})$. Restricting its integral to $Q$ multiplies the whole-cut error $E_\ell$ of its (9) by $|Q|=1/32$. I did not re-derive that bound, because no proved statement here uses it. Theorem 2 is an exact identity in the full joint law. The localized residual on $Q$ would still be the signed sum (10) of row 2272 restricted to $Q$. It is the same open quantity.

## 5. Controls with exact transfer computations (numerical guide only)

Scripts and outputs are in `cmtej-replica-response/` next to this file: `spinchain.py`, `spinchain.out`, `gauss.py`, `gauss.out`. Runs used `nice -n 15`, one BLAS/OMP thread, and well under 100 MB.

### 5.1 Two-state chain (the gapless control of row 2272 line 290)

Each transverse site carries an independent chain, kernel $1+\rho ab=e^{\alpha+\kappa ab}$ with $\tanh\kappa=\rho$, uniform reference. This kernel is exponential-bilinear, so Lemma 1 and Theorem 2 apply to it (the seam matrix $M(s)$ multiplies $\kappa$). $\rho=2^{-1/D}$. Per chain, the whole square is $2\log(9/5)=1.17557$ for every $D$.

| $D$ | whole $2A$ | $Q=2\Delta(1/8)$ | $Q$/whole | $|Q|\cdot\operatorname{Cov}_{00}$ | $\Delta(1/2)$ |
|---|---|---|---|---|---|
| 4 | 1.17557 | 0.1515 | 0.129 | 0.172 | 0.4766 |
| 16 | 1.17557 | 0.3219 | 0.274 | 0.409 | 0.5845 |
| 64 | 1.17557 | 0.5107 | 0.434 | 0.757 | 0.6222 |
| 256 | 1.17557 | 0.6847 | 0.582 | 1.212 | 0.6325 |
| 1024 | 1.17557 | 0.8305 | 0.707 | 1.774 | 0.6351 |
| 4096 | 1.17557 | 0.9461 | 0.805 | 2.443 | 0.6358 |

Findings.
- $\Delta(1/8),\Delta(1/2)\ge0$ at every tested $D$, and $\operatorname{Cov}_{s,s}\ge0$ at every tested $s$ ($D=64$), as Theorem 2 requires. The seam has smallest eigenvalue $0.419,0.196,0$ at $s=1/8,1/4,1/2$ and $-0.196$ at $s=3/4$ ($\rho=0.9$), as Lemma 1 requires.
- At $D=64$ the integrand is negative at all tested points of $[0,0.25]\times[0.75,1]$ and the mirror region. The signed cancellation is real.
- **Q is not a weak-seam region.** $Q/\text{whole}$ rises with $D$. Locked-limit value (PROVED by direct evaluation, $T^n(a,b)=(1+\rho^nab)/2$, $\rho^h=2^{-1/2}$, $\rho^D=\frac12$): $Z_{\rm LL}Z_{00}/Z_{\rm L0}^2=(17/16)(9/4)/(81/64)=17/9$, so $2\Delta_{\rm lock}=2\log(17/9)=1.2720>2\log(9/5)$. $\Delta(1/2)$ already equals $\log(17/9)=0.63599$ to four digits, and $Q$ approaches $1.272$ slowly, at the rate set by $(1-\rho)^{2s}\sim D^{-1/4}$ (ARGUED). So the diagonal corners carry more than the whole, and $\Delta_{LR}<0$.
- **The corner Taylor value fails.** $|Q|\operatorname{Cov}_{00}$ exceeds the true $Q$ by a factor of 2.6 at $D=4096$. Along the diagonal at $D=64$, $\operatorname{Cov}_{s,s}$ falls from 23.2 at $s=0.02$ to 0.57 at $s=0.25$.
- With $D^3$ independent sites the value is $D^3$ times the column (§4.2).

### 5.2 Gaussian two-replica scalar (guide for the locking picture)

A free scalar of physical mass $m$ on $D^4$, physical side 4. In $\phi^\pm=(\phi^0\pm\phi^1)/\sqrt2$, the seam leaves $\phi^+$ unchanged and multiplies the $\phi^-$ hopping across the cut by $1-2s$ (exact). The mixed differences are then $-\frac12$ log-determinant differences, summed over transverse modes.

| $m$ | $D$ | whole | $Q$ | $Q$/whole |
|---|---|---|---|---|
| 1 | 8 | 1.042e-1 | 1.250e-2 | 0.120 |
| 1 | 32 | 9.120e-2 | 4.089e-2 | 0.448 |
| 2 | 8 | 5.008e-3 | 2.603e-4 | 0.052 |
| 2 | 32 | 2.740e-3 | 6.880e-4 | 0.251 |
| 4 | 8 | 3.511e-5 | 1.216e-6 | 0.035 |
| 4 | 32 | 2.579e-6 | 3.203e-7 | 0.124 |

The whole square tends to a $D$-independent value fixed by $m$ times the box size. The share of $Q$ grows with $D$. This is the locking picture of §4.1: for fixed $s$ the defect strength $2s$ is relevant and becomes Dirichlet for $\phi^-$ at the box scale. **Caveat.** The scalar's swap score is a dimension-2 product $\phi^0\phi^1$. No gauge flip removes it at $(0,0)$, so this model's corner value grows with $D$. In the Wilson case §2.2 removes the wrong-sheet terms, and the corner value is the dimension-4 plaquette correlator. The scalar guide says nothing about the Wilson corner value.

## 6. Coexistence weight (ARGUED)

Take the mixture $w_b+e^\tau w_{Rb}$ at a coexistence point (row 2272 line 292). The cited result gives $\Phi_2(D)>1/100$ for every $D\ge3$. Conditional column memory there is short (fixed $B'=Rb$), and the localization error tends to zero faster than any power. So no estimate that uses only short memory plus localization can bound the whole square.

On $Q$ the phase picture gives the same failure. Each replica is in one of two phases on the whole torus, because a time-tunnelling interface costs an area $D^3$. A seam at $s=1/8$ locks the two replicas' slices with an order-one stiffness per edge, so a mismatched phase pair costs $e^{-cD^3}$ there. Then $Z_{00}\approx4Z_1^2$, $Z(a,0)\approx2\kappa Z_1^2$, $Z(a,a)\approx2\kappa^2Z_1^2$, and $\Delta(1/8)\approx\log2$. Here $Q$ carries $2\log2$, the whole failure. This is ARGUED only. Lemma 1 does not cover this weight (§3), so even $\Delta\ge0$ is not proved for it.

**Small boxes at Wilson weight (ARGUED).** In the regime of row 2272 (4), $\beta\ge10^3D^3$, each replica sits near one of eight centre-related holonomy vacua. A locking seam forces the two replicas to the same one. The same counting gives $\Delta(1/8)\approx\log8$, consistent with the proved violation (4) of the whole square.

## 7. Answers to the brief's specific questions

| Item | Status |
|---|---|
| Common-sign control | PROVED (§2.1). The identity of Theorem 2 passes it, being an endpoint resummation. |
| Wrong-sheet marks at $(0,0)$ | PROVED zero by a centre flip on the other sheet at one upper vertex (§2.2). |
| Surviving plane covariance | PROVED: $2\beta^2\partial_{b_0}\partial_{b_h}\log Z_D=2\beta^2$ times the transfer correlator of $N=\sum_e\nu(j_e)$; nonnegative (§2.2). |
| Both cut sources | PROVED: $\int_{[0,a]^2}\operatorname{Cov}=-\log\cos^2\theta_a\ge0$ for $a\le\frac12$, both corners; $\int_Q=2\Delta(1/8)$ (§3). |
| Upper bound on $Q$, $D$-uniform | **FAILED.** Not proved on either family. |
| Interpolation remainders, contacts | None in Theorem 2 (exact). A corner Taylor route has remainder $\kappa_3(J_0,J_0,J_h)$, unbounded here; in the spin control it is off by a factor 2.6. |
| Zero-area boundaries | The weak-seam window has area $O(\log^{-2}D)$ (ARGUED); it earns nothing. |
| Exponential Wilson action | Used in Lemma 1(b) and in $\nu(j)$ (§2.2, §3). |
| How the sign survives | Cauchy–Schwarz in Hilbert–Schmidt space on the diagonal corner squares; no sign off them. |
| Where the $D^3$ translates are paid | Not paid. They sit inside one angle; a bound needs per-site $O(D^{-3})$ decay at physical separation 2 (§4.2). |
| Gain in the power of $D$ | None proved. The cited $D^3\beta^{-\sigma}$ for $2A_0$ does not transfer to $Q$ (§4.3). |
| Independent sheets | Reproduces $2\beta^2\operatorname{Cov}_D(E_0,E_h)\ge0$ at the corner; disconnected slabs give $\Delta\equiv0$ (§3). |
| Coexistence weight | Short memory, yet $Q\approx2\log2$ (ARGUED, §6). Lemma 1 does not apply to it. |

## 8. Verification and process

- No exact finite computation is a proof step. Lemma 1, Theorem 2 and §2 are analytic. So no Lean job was started and there is no kernel output. The Mac mini was not used.
- Python numerics are guides only (§5). The locked spin value $17/9$ is a hand evaluation; the floating runs agree with it to four digits.
- Nobody else has checked this note. The positivity lemma is new here and should get an independent check before any use. The points to check are: the placement of the two $\Pi$'s in (a), the PD argument in (b), and the claim $Z(a,0)=Z(0,a)$ for odd $D$ (real symmetric kernels and cyclicity).

RESULT: PROVED for every $D\ge3$, $\beta\ge0$ with the homogeneous Wilson weight: the interpolated seam operator is positive for $s\le\frac12$ and $S_s=S_{1-s}\Sigma$; hence $\int_{[0,a]^2}\operatorname{Cov}_{s,t}(J_0,J_h)=\int_{[1-a,1]^2}\operatorname{Cov}=-\log\cos^2\theta_a\ge0$ for $a\le\frac12$, $\operatorname{Cov}_{s,s}\ge0$, and $\int_Q=2\Delta(1/8)\ge0$ exactly, with no interpolation remainder; at $(0,0)$ the wrong-sheet marks vanish and the covariance is $2\beta^2$ times the nonnegative zero-momentum transfer correlator of the electric multiplier $N=\sum_e\nu(j_e)$, $\nu(j)=-1+2j/\beta+I_{2j+2}/I_{2j+1}$. FAILED: no upper bound on $Q$ independent of $D$ on the October or largest-root meshes, and no gain in the power of $D$; the exact spin control shows $Q$ rises with $D$ above the whole square ($2\log(17/9)>2\log(9/5)$) and the corner Taylor value is off by 2.6, and on $Q$ the seam is a locking defect, not a weak one (ARGUED). First unproved step: $\Delta(1/8)=-\log\cos^2\theta_{1/8}\le1/6000$ at $D=4/a_N$, $\beta=\beta_{N,P}$, which needs a per-site $O(D^{-3})$ decay of the locked-seam response at physical separation 2, the same mass-gap input as the whole-square entrance.
