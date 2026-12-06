# Row 2278 · An isotropic Wilson height step after the physical cut average

Author: Claude Opus 5.5 (laptop session). Sources read in full: `library/cmteh-windowstep-astra62.md` (row 2253), `library/cmteh-wallfloor-astra62.md` (row 2248), `library/cmteh-checkwallcharge-astra62.md` (row 2255), all under `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030/`. Labels: PROVED (written proof here), CHECKED (by whom), ARGUED, GUESSED, CITED (file and line), GUIDE (simulation or floating point, never a proof step).

## 0. Declared band and aspect (fixed before any test)

- Scale ratio $s=2$. Band $[\varepsilon_0,h_1]=[0.05,3]$. Decrement constant $c=1/2$. Aspect $A=40$, so the domain is $n\ge 80d$.
- First test: $\beta=1$. Other couplings are reported where a statement holds on a coupling range.
- Conventions as in row 2253 §1: half spatial weight on each face of a cut, so a cut slice carries its spatial weight once; $q_d=nH_d/d$; (S) is $H_{2d}\le H_d-c\min(H_d,1)$, equivalently $2q_{2d}-q_d\le-c\min(q_d,n/d)$.

**Summary of findings.**
1. PROVED (Theorem V). For the isotropic Wilson slab at $0<\beta\le 0.2286$ (elementary) or $0<\beta<1/3$ (with a cited single-spin GHS inequality), every pinned curvature at every height obeys $|q_{m,z}(n,\beta)|\le B_1(n,\beta)=2\beta^2n^2\alpha^{\lfloor n/2\rfloor-1}/(1-\alpha)$, uniformly in the pin and in the magnetic coupling of the comparison family. This is (M) and (2) of row 2253 on a strong-coupling interval. With the declared $A=40$ the band is never entered for $\beta\le 3/20$ (elementary) or $\beta\le 1/5$ (cited GHS), so (S) holds there vacuously. The arithmetic for $A=40$ was checked by the Lean 4.36.0 kernel.
2. PROVED (Lemma R). Pins are unnecessary for this type of proof. A homogeneous bound $\sup_{D\ge s,\,n}q_D(n,\beta)\le Q$ gives (S) with $c=1/2$, $A\ge 2Q/\varepsilon_0$. Any fixed-thickness bound (2) implies this bound and is vacuous at heights $\ge m$: it can prove (S) only by keeping every parent of height $\ge m$ out of the band.
3. PROVED (§4). The exact $\lambda$-derivative of the joined homogeneous law contains a pin-law term $\operatorname{Cov}_P(q_{d,z},\Phi)$ that the supremum in (M) discards. At band parents of height $\ge m$ in $\beta\in[1,2]$, the $\lambda$-integral equals the full curvature up to $Cn^4\eta^{n-1}$. It is not a perturbation.
4. FAILED at the declared first test $\beta=1$. No uniform-in-$n$ upper bound on $H(2,n;1)$ better than the contact bound $H\le\beta d=2$ was obtained. The height-one cut cannot work at $\beta=1$ because its flat pin is the 3D O(4) model, whose GUIDE stiffness at $\beta=1$ stays near $0.18$ as $n$ grows, so $q_1\approx0.18n$. The first unpaid quantity is the homogeneous height-two wide-box curvature at $\beta=1$ (§3).
5. No counterexample on the band was found. GUIDE data from row 2253 favour (S) at every in-band pair measured.

## 1. Lemma R: the homogeneous reduction and the limit of fixed-thickness cuts

**PROVED (Lemma R).** Fix $\beta$, $s\ge2$, $0<\varepsilon_0<h_1$. Suppose
$$
 Q_s(\beta):=\sup_{D\ge s,\ n\ge3} q_D(n,\beta)<\infty \tag{R}
$$
for the **homogeneous** slab (flat far wall, no pin). If $A\ge 2Q_s(\beta)/\varepsilon_0$, then (S) holds at $\beta$ with $c=1/2$. *Proof.* Every child has height $sd\ge s$. On $n\ge Asd$, $H_{sd}=(sd/n)q_{sd}\le Q_s/A\le\varepsilon_0/2$. For a parent with $H_d\ge\varepsilon_0$, $H_d-\tfrac12\min(H_d,1)\ge H_d/2\ge\varepsilon_0/2$. $\square$

No pin and no supremum over pins enters (R). It is a statement about the physical joint law at every height.

**PROVED (fixed thickness implies (R) and is vacuous above its thickness).** If $\sup_{n,z}q_{m,z}(n,\beta)\le B$ (row 2253 (2) at one $\beta$), then sewing at height $m$ from the source wall gives $q_D=\mathbb E_P q_{m,z}\le B$ for every $D\ge m$ (row 2253 §1; row 2255 Addendum lines 109–115 for the cut identity at a general height). Hence (R) holds with $Q\le B$ when $s\ge m$. Also $H_d\le (d/n)B\le B/(As)$ for every parent with $d\ge m$. If $A>B/(s\varepsilon_0)$, no parent of height $\ge m$ is in the band. A proof by (2) therefore never certifies a decrement at an in-band parent of height $\ge m$. It certifies only that the band is entered below height $m$.

**ARGUED with GUIDE support (a coupling ceiling for every fixed thickness).** (2) at thickness $m$ fails for every $B$ at any $\beta$ where the height-$m$ slab keeps a positive wide-box stiffness, because then $q_m(n)=nH(m,n)/m$ grows linearly in $n$. Row 2253's table (lines 31–39) gives $H(2,n;1.8)=0.5127,0.4732,0.4644$ at $n=8,12,16$, so $q_2=2.05,2.84,3.72$, and $H(3,n;3.5)=2.17,2.14$ at $n=12,24$ (lines 63–65). At weak coupling the band $[0.05,3]$ is entered only at heights where the running stiffness has fallen to 3. These heights grow without bound as $\beta\to\infty$ (asymptotic freedom; GUESSED for the lattice slab). Consequently no fixed thickness and no fixed $s$ covers the weak-coupling end of the band by the vacuous route. There a genuine, scale-adapted step at in-band parents of unbounded height is unavoidable.

## 2. Theorem V: a uniform pinned bound at strong coupling

**Setting.** Cut any slab at height one. The lower part has free temporal links $T_x$, $x\in(\mathbb Z/n)^3$, between the source wall and a far pin $z$ (an arbitrary configuration of the level-one spatial links). Its weight is
$$
 \prod_{e=(x,y)}\exp\big(\beta\langle T_x,\ A_eT_yz_e^{-1}\rangle\big),
$$
with $\langle a,b\rangle=\operatorname{Re}(a\bar b)$ the inner product on $\mathbb R^4\supset S^3$. This is the plaquette $T_xz_eT_y^{-1}A_e^{-1}$; plaquettes inside the pin are angle-independent constants. It is the periodic 3D O(4) model with SU(2) bond twists $z$. It does not contain the magnetic coupling $\lambda$ of row 2253 (3), because the level-one spatial plaquettes belong to the cut weight.

**PROVED (Lemma G, variance of a von Mises–Fisher spin).** Let $\mu_h$ have density $\propto e^{\langle x,h\rangle}$ on $S^3$, $\kappa=|h|$, $A(\kappa)=I_2(\kappa)/I_1(\kappa)$. Then for every unit $\hat e$,
$$
 \operatorname{Var}_{\mu_h}\langle x,\hat e\rangle\le 1-\tfrac34 e^{-\kappa^2/4}.
$$
*Proof.* Rotate so $h=\kappa e_0$. The reflections $x_i\mapsto -x_i$ ($i\ge1$) and permutations of $x_1,x_2,x_3$ preserve $\mu_h$, so the covariance matrix is diagonal with $\operatorname{Var}x_1=\operatorname{Var}x_2=\operatorname{Var}x_3=\mathbb E x_1^2$, and $\operatorname{Var}\langle x,\hat e\rangle\le\max(\operatorname{Var}x_0,\mathbb Ex_1^2)$. The normalizer is $Z(\kappa)=\tfrac2\pi\int_0^\pi e^{\kappa\cos t}\sin^2t\,dt=2I_1(\kappa)/\kappa$ (row 2248 line 36). With $I_1'=I_2+I_1/\kappa$ and $I_2'=I_1-2I_2/\kappa$ ([DLMF 10.29.2](https://dlmf.nist.gov/10.29.E2)), $Z''/Z=1-3A/\kappa=\mathbb Ex_0^2$, so $\mathbb Ex_1^2=A/\kappa$. Termwise comparison of the power series gives $I_2\le(\kappa/4)I_1$ (since $(l+2)!\ge2(l+1)!$), so $\mathbb Ex_1^2\le1/4$. The first term of $I_2$ and $I_1\le(\kappa/2)e^{\kappa^2/4}$ give $A/\kappa\ge e^{-\kappa^2/4}/4$, so $\operatorname{Var}x_0\le\mathbb Ex_0^2\le1-\tfrac34e^{-\kappa^2/4}$. The right side is $\ge1/4$. $\square$

**CITED (sharper variance).** The law of $x_0$ has density $\propto e^{\kappa s}(1-s^2)^{1/2}$ on $[-1,1]$. Here $V(s)=-\tfrac12\log(1-s^2)$ is even with $V'$ convex on $[0,1)$ ($V'''=2s(3+s^2)/(1-s^2)^3\ge0$). By the single-spin GHS inequality for this class (Ellis, Monroe and Newman, Commun. Math. Phys. 46 (1976) 167–182), $\kappa\mapsto\mathbb E_\kappa x_0$ is concave on $\kappa\ge0$, so $\operatorname{Var}x_0$ is nonincreasing and $\le1/4$. Then $\operatorname{Var}\langle x,\hat e\rangle\le1/4$ for all $h$. GUIDE: a floating-point scan of $1-A^2-3A/\kappa$ and $A/\kappa$ on $\kappa\in(0,30]$ gave a maximum $0.2499990$ (`guide_constants.py`).

**PROVED (Dobrushin coefficient).** Let $\sigma(\beta)=(1-\tfrac34e^{-9\beta^2})^{1/2}$, or $\sigma=1/2$ under the cited GHS inequality, and $\alpha(\beta)=6\beta\sigma(\beta)$. The conditional law of $T_x$ given all other spins is $\mu_{\beta h}$ with $h$ a sum of six unit vectors, one per bond at $x$. Changing one neighbour $T_y$ changes one unit vector, so $|h'-h|\le2$, and the segment $h_\tau=h+\tau(h'-h)$ has $\beta|h_\tau|\le6\beta$. For $0\le f\le1$, $\tfrac{d}{d\tau}\mu_{\beta h_\tau}(f)=\operatorname{Cov}(f-\tfrac12,\beta\langle x,h'-h\rangle)$, which is at most $\tfrac12\cdot2\beta\sigma(\beta)$ in absolute value by Lemma G. Integration over $\tau$ bounds the total-variation influence by $C_{xy}\le\beta\sigma(\beta)$ for nearest neighbours and $C_{xy}=0$ otherwise. All row sums are at most $\alpha(\beta)$, uniformly in $n$ and in the twists $z$. Dobrushin's condition $\alpha<1$ holds for $\beta<0.22862$ (elementary $\sigma$; threshold by bisection, GUIDE) and for $\beta<1/3$ (cited $\sigma=1/2$).

**CITED (covariance estimate).** Under Dobrushin's condition, with $D=\sum_{k\ge0}C^k$ and $\delta_i(f)$ the oscillation of $f$ in the variable at $i$,
$|\operatorname{Cov}(f,g)|\le\tfrac14\sum_{i,j}\delta_i(f)D_{ij}\delta_j(g)$ (H. Föllmer, J. Funct. Anal. 46 (1982) 387–395; also H.-O. Georgii, *Gibbs Measures and Phase Transitions*, ch. 8). Only the form $\text{const}\cdot\delta D\delta$ is used below; the constant $1/4$ affects only $B_1$.

**PROVED (Theorem V).** If $\alpha(\beta)<1$, then for all $n\ge3$, all heights $m\ge1$, all far pins $z$ and every magnetic coupling $\lambda\ge0$ of the comparison family in row 2253 (3),
$$
 |q^{(\lambda)}_{m,z}(n,\beta)|\ \le\ B_1(n,\beta):=\frac{2\beta^2n^2\,\alpha^{\lfloor n/2\rfloor-1}}{1-\alpha}. \tag{V}
$$
*Proof.* At height one, put phases $e^{aX}$ on the seam $x_1=0$ and $e^{bX}$ on the seam $x_1=\ell=\lfloor n/2\rfloor$. The periodic change $T_x\mapsto a_{x_1}T_x$ moves both phases to one seam, so the integral depends on $a+b$ only (row 2253 §4, valid at $m=1$ with $B_{e,1}=z_e$). Hence $q_{1,z}=-\langle J_0J_\ell\rangle$ with $J_i=\beta\sum_{x_1=i}\langle T_x,XT_{x+\hat1}z^{-1}_e\rangle$ and $\langle J_i\rangle=0$ by a global left rotation of all $T$ (the pin is untouched). Each site with $x_1\in\{0,1\}$ lies on exactly one bond of seam $0$, so $\delta_x(J_0)\le2\beta$ there and $0$ elsewhere; likewise for $J_\ell$ on $x_1\in\{\ell,\ell+1\}$. The graph distance between the two site sets is at least $\ell-1$, since $n-\ell-1\ge\ell-1$. $(C^k)_{xy}=0$ when the distance exceeds $k$, and $\sum_y(C^k)_{xy}\le\alpha^k$. So $\sum_{y\in S_\ell}D_{xy}\le\alpha^{\ell-1}/(1-\alpha)$. Föllmer's estimate with $|S_0|=2n^2$ gives (V) at $m=1$. For $m\ge2$ or a homogeneous slab, sew at height one: $q^{(\lambda)}_{m,z'}=\mathbb E_{P}q_{1,z}$ under a positive pin law (row 2253 §1; row 2255 lines 109–115). The zero first derivative at each pin holds also at height one (row 2255 line 48). The bound on $q_{1,z}$ does not involve $\lambda$. $\square$

**Consequences (PROVED).**
- (V1) All heights. $0\le H(d,n;\beta)\le (d/n)B_1(n,\beta)$ for every $d\ge1$. Hence (R) holds with $Q=B^*(\beta):=\sup_{n\ge3}B_1(n,\beta)<\infty$, and the floor obeys $q_\infty(n,\beta)\le B_1(n,\beta)$. Together with row 2253 (8) this gives two-sided exponential bounds on the floor, $c_Ib_I^n\le q_\infty\le B_1$, on this interval.
- (V2) Row 2253 (M) and (2) hold on $(0,\beta_V]$ for every $\lambda_0$: $-\int_{\lambda_0}^1\operatorname{Cov}_{\lambda,z}(J_0J_\ell,V)\,d\lambda=q^{(1)}_{m,z}-q^{(\lambda_0)}_{m,z}\le2B^*$.
- (V3) Band not entered. $B_1$ is increasing in $\beta$. With the declared $A=40$, $s=2$, $\varepsilon_0=0.05$: if $B^*(\beta)<As\varepsilon_0=4$, every admissible parent and child has $H\le B^*/(As)<0.05$, and (S) holds vacuously for every $c$ and $h_1$.
  - Elementary: at $\beta=3/20$, $\alpha\le\tfrac9{10}(\tfrac14+\tfrac34\cdot\tfrac{81}{400})^{1/2}\le\tfrac{29}{50}$ (using $e^{-x}\ge1-x$), $n^2\alpha^{\lfloor n/2\rfloor-1}\le\tfrac{33}2$ for all $n\ge3$, so $B^*\le 2\cdot\tfrac9{400}\cdot\tfrac{33}{2}/\tfrac{21}{50}=1.77<4$. This covers $0<\beta\le3/20$.
  - With the cited GHS: at $\beta=1/5$, $\alpha=3/5$, $n^2\alpha^{\lfloor n/2\rfloor-1}\le18$, $B^*\le3.6<4$. This covers $0<\beta\le1/5$.
  - **CHECKED by the Lean 4.36.0 kernel** (Mac mini, folder `r2278`, one worker, `-M 4000`, 67% free memory before launch, exit 0): the rational inequality for $\alpha$, the bounds $2n^2\,29^{k}\le33\cdot50^{k}$ and $2n^2\,3^k\le36\cdot5^k$ with $k=\lfloor n/2\rfloor-1$ for **all** $n\ge3$ (decide for $n<11$, then an induction in steps of two from the ratio inequalities $29(n+2)^2\le50n^2$ and $3(n+2)^2\le5n^2$ for $n\ge7$), and the two final inequalities. Axiom output verbatim:
~~~text
'R2278.alpha_elem_bound' does not depend on any axioms
'R2278.ratio29' depends on axioms: [propext, Quot.sound]
'R2278.ratio3' depends on axioms: [propext, Quot.sound]
'R2278.small29' does not depend on any axioms
'R2278.small3' does not depend on any axioms
'R2278.all29' depends on axioms: [propext, Quot.sound]
'R2278.all3' depends on axioms: [propext, Quot.sound]
'R2278.final_elem' does not depend on any axioms
'R2278.final_ghs' does not depend on any axioms
~~~
  The analytic steps (Lemma G, the Dobrushin bound, (V)) are written proofs and were not formalized.
- (V4) Relation to earlier counterexamples. Rows 2235/2255 violate (S) at $\beta\downarrow0$, $d=4$, $n=\lceil4As\rceil$, with cutoff $\varepsilon_*(A,s)$. By (V1) any such witness at $\beta\le\beta_V$ has $\varepsilon_*\le B^*(\beta)/(As)$. A rare external pin cannot produce a violation here either, since (V) holds for every pin. Thus at $\beta\le\beta_V$ the further comparison asked for in the brief is supplied: perimeter floors and rare pins stay below the band once $A>B^*/(s\varepsilon_0)$.

**Controls (PROVED at the level of the argument).** (C1) Compact U(1): the same height-one Dobrushin argument applies and gives vacuity at small $\beta$. This is consistent with 4D U(1) confinement at strong coupling; the Coulomb phase lies at $\beta$ of order one, outside the range. (C2) Height one is the 3D O(4) model with flat pin: (V) gives $H(1,n)\le B_1/n\to0$ for $\beta<1/3$, consistent with its critical coupling near $0.936$ (literature value quoted from memory; GUESSED as context, not used). (C3) Spacetime dimension $D$: the height-one layer has $2(D-1)$ neighbours, so $\alpha=(D-1)\beta\sigma$; vacuity at small $\beta$ again matches strong-coupling confinement in every dimension. The argument does not distinguish 4D from 5D, so it cannot by itself say anything about the weak-coupling end.

**PROVED (why the method stops below $\beta=1$).** Any bound on $\sup_zq_{1,z}$ includes the flat pin $z=\mathbf1$, where $q_{1,\mathbf1}=nH(1,n)$. GUIDE (row 2253 lines 22–30): $H(1,n;1)=0.3046,0.1996,0.1777$ at $n=4,8,12$, so $q_1\approx0.18n$ grows. Hence height-one suprema cannot be bounded at $\beta=1$. At height two the joint Dobrushin matrix for $(T,B)$ has row sums up to $14\beta\sigma$ (a level-one link $B_e$ sees the two spins of its bond and the twelve other links of its four staples, each with influence $\le\beta\sigma$; a spin sees six spins and six links), which is worse. A proof at $\beta=1$ must use the physical law of the level-one links, not a supremum over them.

## 3. The declared first test at β = 1

**Which parents are in the band (GUIDE only).** Row 2253 lines 22–39: $H(1,n;1)\in[0.18,0.30]$ for $n=4,8,12$; $H(2,n;1)=-0.0009\pm0.0027,\ 0.0028\pm0.0050,\ -0.0019\pm0.0025$ at $n=8,12,16$; $H(4,n;1)$ is also consistent with zero. So at $\beta=1$ the flow is in the band at $d=1$ and leaves it after one doubling. The measured step $1\to2$ has $R>0$ with large margin. These are guides; no aspect $n\ge80d$ was sampled.

**PROVED (exact sufficient condition at β = 1, no pins).** By Lemma R with $s=2$, $\varepsilon_0=0.05$, $A=40$, $c=1/2$: (S) holds at $\beta=1$ on $[0.05,3]$ if
$$
 Q_2(1)=\sup_{D\ge2,\ n\ge3}q_D(n,1)\ \le\ A\varepsilon_0/2=1 . \tag{T1}
$$
Equivalently, every homogeneous wide-box stiffness at height $D\ge2$ obeys $H(D,n;1)\le D/n$. Condition (T1) also keeps all parents of height $\ge2$ out of the band. Only the homogeneous joint law enters.

**FAILED.** I did not prove (T1) or any $n$-uniform bound on $q_2(n,1)$. The best rigorous bound I have is the contact bound $H(D,n;\beta)\le\beta D$ (row 2253 line 16, row 2248 line 295), i.e. $q_D\le\beta n^2$.

**First unpaid quantity at the declared test.** The homogeneous child stiffness $H(2,n;1)$ on $n\ge80$, against the requirement $H(2,n;1)\le(1-c)H(1,n;1)$, which is at most $0.025$ at the band edge.
- In units of the desired decrease $c\,\varepsilon_0=0.025$: the rigorous bound is $H(2,n;1)\le2$, i.e. 80 units unpaid. GUIDE: $|H(2,n;1)|\le0.01$ at $n\le16$, i.e. at most 0.4 units.
- It concerns the **physical height step** (homogeneous, flat far wall). Pins are not needed (Lemma R). Pins enter only if one chooses the fixed-thickness route (2), which at $\beta=1$ needs $\sup_zq_{2,z}$ with the actual level-two law averaged out first, by §2's last paragraph.
- It does not yet concern any neutral or charged transfer to a mass-gap criterion.

**Coupling gap.** Theorem V closes (T1)-type bounds on $(0,1/5]$ (cited GHS) or $(0,3/20]$ (elementary) for $A=40$, and for any finite $A$ on $(0,1/3)$. The declared test sits at $\beta=1$. The interval $[1/3,1]$ is open. The next couplings after $\beta=1$ need a non-vacuous step: at $\beta=1.8$ the height-two slab is in the band (GUIDE $H(2,n;1.8)\approx0.46$–$0.51$) and its child is near zero (GUIDE $H(4,n;1.8)=-0.005\pm0.022,\ 0.022\pm0.019,\ 0.003\pm0.044$).

## 4. The joined law, differentiated in the magnetic coupling

Use row 2253's comparison family (3): spatial plaquettes at interior levels carry $\lambda\beta$, time–space plaquettes carry $\beta$, cut slices carry half weight on each side. $V_D=\beta\sum_{\text{interior spatial }p}\operatorname{Re}U_p$ in the homogeneous slab of height $D$.

**PROVED (two-seam formula for the whole homogeneous slab).** Row 2253 §4's seam shift uses only the source-wall transporters, so it holds for the homogeneous slab of any height: $q^{(\lambda)}_D=-\langle J_0J_\ell\rangle_{D,\lambda}$, with $\langle J_i\rangle=0$ and $\langle J_iV_D\rangle=0$ by colour rotation of $X$. Differentiating the normalized law,
$$
 \partial_\lambda q^{(\lambda)}_D=-\operatorname{Cov}_{D,\lambda}(J_0J_\ell,V_D)=-\kappa_3^{D,\lambda}(J_0,J_\ell,V_D). \tag{J1}
$$
The covariance equals the joint third cumulant because the first moments vanish.

**PROVED (pin response kept).** Cut the child of height $D=sd$ at the parent height $d$. Let $P^\lambda(dz)\propto k^\lambda_d(A_1,z)\,k^\lambda_{D-d}(z,A_1)\,dz$ with half-weight kernels, so the cut slice $z$ appears once on each side and its spatial weight is counted once. Write $\Phi(z)=\mathbb E^{\rm low}_{z}[V_{\rm low}]+V_{\rm cut}(z)+\mathbb E^{\rm up}_z[V_{\rm up}]$. Then $\partial_\lambda\log P^\lambda(z)=\Phi(z)-\mathbb E_P\Phi$ (the second term is the normalization derivative). Since $q_D=\mathbb E_{P}q_{d,z}$,
$$
 \partial_\lambda q_{sd}=\mathbb E_P\big[\partial_\lambda q_{d,z}\big]+\operatorname{Cov}_P\big(q_{d,z},\Phi\big). \tag{J2}
$$
The same follows from (J1) by the law of total covariance: given $z$, $(J_0J_\ell,V_{\rm low})$ is independent of $V_{\rm up}$ and $V_{\rm cut}$ is fixed; the conditional-mean term is $\operatorname{Cov}_P(-q_{d,z},\Phi)$. The signed height difference obeys
$$
 \partial_\lambda\big(s\,q_{sd}-q_d\big)
 =\big(s\,\mathbb E_P[\partial_\lambda q_{d,z}]-\partial_\lambda q_{d,\mathbf1}\big)
 +s\operatorname{Cov}_P(q_{d,z},\Phi). \tag{J3}
$$
(S) is $s q_{sd}-q_d\le-c\min(q_d,n/d)$ at $\lambda=1$.

**What (J2)–(J3) show.**
- PROVED: row 2253's (M) bounds only $\sup_z$ of the first term's integrand at fixed thickness. It discards $\operatorname{Cov}_P(q_{d,z},\Phi)$, the response of the pin law.
- ARGUED (no proof of sign): pins with more magnetic order (larger $\Phi$) are flatter and should have larger $q_{d,z}$, so this covariance should be $\ge0$, i.e. harmful. At weak coupling both heights shift $1/g^2$ by about the same amount, so the bracket in (J3) should nearly cancel and the step is decided by the $\lambda=1$ running, not by this derivative.
- PROVED (not a perturbation on the band): for $\beta\in[1,2]$ and parents of height $d\ge m$ (row 2253's $m$), row 2253 (4) gives $q^{(\lambda_0)}_d\le Cn^4\eta^{n-1}$, while a band parent has $q^{(1)}_d=nH_d/d\ge As\varepsilon_0=4$. So $\int_{\lambda_0}^1\partial_\lambda q_d\,d\lambda\ge4-Cn^4\eta^{n-1}$. The $\lambda$-path crosses the whole crossover. A bounded integral is useful only in the vacuous form of Lemma R; a decrement at a band parent of height $\ge m$ must come from the $\lambda=1$ law itself.
- PROVED: on $\beta\le\beta_V$ every term of (J2) is bounded by Theorem V, uniformly in $\lambda\ge0$; no sign is needed there.

## 5. An odd-only two-wall response discards the integer-spin curvature

Notation from row 2248 §3: $q_r=Q_-(r)+Q_+(r)$, odd and integer joint wall spins; $H_\pm(r)=(r/n)Q_\pm(r)$.

**PROVED (exact split of the step).**
$$
 H(sd)-H(d)=\underbrace{\tfrac dn\big(sQ_-(sd)-Q_-(d)\big)}_{\text{seen by odd-only data}}
 +\underbrace{\tfrac dn\big(sQ_+(sd)-Q_+(d)\big)}_{\Pi_+:\ \text{integer-spin price}} .
$$
The two-wall odd responses vanish identically when $p_-=Q_-=0$: row 2248 (8a) $q_r(\mathbf1)-q_r(-\mathbf1)=2(Q_--p_-q_r)/(1-2p_-)$ and (11). They carry no information on $Q_+$. A decrement certified only from them proves a decrement of $H_-$. The step of $H$ needs in addition $\Pi_+\le\frac dn(Q_-(d)-sQ_-(sd))-c\min(H_d,1)$ (row 2248 (16)).

**PROVED (what is discarded, at fixed $n,\beta>0$).** $Q_+(r)\ge F(n,\beta):=4b_0e^{-\beta-28\beta n}u^{3n}>0$ for all $r\ge2$ (row 2248 (12)), and $Q_-(r)\to0$ as $r\to\infty$ (row 2248 §5 after (20)). Hence $H_-(r)\to0$ while $H(r)\ge H_+(r)\ge(r/n)F\to\infty$. For every fixed box the odd-only quantity decreases while $H$ grows without bound at large heights: the two have opposite step signs there. This occurs outside $n\ge Asd$; inside the aspect window the sign of $\Pi_+$ is not determined by these bounds.

**PROVED (affordable where Theorem V applies).** For $\beta\le\beta_V$, $0\le Q_\pm\le q$, so $|\Pi_+|\le(sd/n)B_1\le B^*/A$, which is below $c\,\varepsilon_0$ once $A>B^*/(c\,\varepsilon_0)$. This is the only range where I can pay the integer-spin wall weight, and there the band is not entered at all.

**Not paid at β = 1.** The only rigorous bound is $\Pi_+\le H_+(sd)\le H(sd)\le\beta sd$. In units of $c\,\varepsilon_0$ at $d=1$: 80.

## 6. Does the physical flow enter the band?

- PROVED: not at $\beta\le3/20$ (elementary) or $\beta\le1/5$ (cited GHS) for $A=40$, $s=2$, $\varepsilon_0=0.05$; not at any $\beta<1/3$ once $A>B^*(\beta)/(s\varepsilon_0)$. There are no height restrictions in these statements.
- GUIDE (row 2253 tables): yes at $\beta=1$ ($d=1$ only), $\beta=1.8$ ($d=1,2$), $\beta=2.4$ ($d=1,2$), $\beta=2.0$ ($d=3$), $\beta=3.5$ ($d=3$, $H\approx2.15$). The 15 favorable primary pairs, the two favorable follow-up pairs at $\beta=2.0$ and the two unresolved $\beta=3.5$ pairs all had positive central decrements; the smallest resolved one was $0.1748\pm0.0053$. None was at $n\ge80d$.
- ARGUED: at weak coupling the band is entered only at heights that grow without bound with $\beta$ (§1). A proof uniform in $\beta$ must certify genuine decrements there, at the physical scale of the step.

## 7. Verification record

- Lean 4.36.0 kernel: `R2278.lean` (sha256 `e517888d7f291543d6a31524184a2e22ef8f4965318ee8116bb7e16110f3cd4b`), run in `/Volumes/SANDISK SSD/lean-replay/r2278/` with `-j1 -M 4000`; output in `cmtei-averagedstep-opus/replay.txt`. No `sorry`, no `native_decide`. The axioms `propext`, `Quot.sound` come from `omega`/`simp` in the ratio and induction lemmas.
- GUIDE scripts: `cmtei-averagedstep-opus/guide_constants.py`, `guide_constants2.py` (floating point, one thread, nice). They evaluate $B^*$, the Dobrushin thresholds and the variance scan. No proof step uses them.
- No new Monte Carlo was run. All simulation numbers are quoted from row 2253 and are guides.
- Every PROVED item is a written proof by this author and awaits an independent check. The citations to Föllmer and to Ellis–Monroe–Newman were not re-derived here; the elementary branch of Theorem V does not use Ellis–Monroe–Newman.

RESULT: PROVED a uniform pinned bound (V) for the isotropic SU(2) Wilson slab, $|q_{m,z}|\le2\beta^2n^2\alpha^{\lfloor n/2\rfloor-1}/(1-\alpha)$ with $\alpha=6\beta(1-\frac34e^{-9\beta^2})^{1/2}<1$ (elementary, $\beta<0.2286$) or $\alpha=3\beta$ ($\beta<1/3$, citing single-spin GHS and Föllmer's covariance estimate), for all heights, pins and magnetic couplings; hence row 2253's (M)/(2) on that interval, an exponential upper bound on the floor, and vacuous (S) for the declared band $[0.05,3]$, $s=2$, $c=1/2$, $A=40$ on $\beta\le3/20$ (Lean-checked arithmetic; $\beta\le1/5$ with GHS). PROVED that pins are unnecessary for this route (homogeneous condition (R)), that any fixed-thickness bound is vacuous above its thickness, and the exact $\lambda$-derivative (J2)–(J3) of the joined law including the pin-law covariance, which (M) discards and which is not a perturbation at band parents. PROVED that odd-only two-wall data cannot see the integer-spin price $\Pi_+$ and give the opposite step sign at large heights in a fixed box. FAILED at the declared test $\beta=1$ and found no counterexample. First unproved step: the homogeneous physical height step at $\beta=1$, namely $\sup_{D\ge2,n}q_D(n,1)\le1$ (equivalently $H(2,n;1)\le0.025$ on $n\ge80$ plus exclusion of heights $\ge2$); unpaid amount 80 units of the desired decrease $c\varepsilon_0$ (rigorous bound $H\le2$ versus GUIDE $\le0.01$); it concerns the physical height step, not pins and not the transfer to a mass-gap criterion.
