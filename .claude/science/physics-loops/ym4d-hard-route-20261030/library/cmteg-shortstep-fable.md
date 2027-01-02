# FINISH row 2235 — a four-dimensional short step through order-one stiffness (Fable lane)

Status: COMPLETE for this round (2026-12-05). One lane, no second reader. The final line is the RESULT line. §0 is a summary; §8 is the verification record.

Labels: PROVED (complete written proof here), CHECKED (by whom), ARGUED, GUESSED, CITED (file and line).

## 0. Summary

Reading of the step: $H(d,n;\beta)\to H(s'd,n;\beta)$ at the same spatial side $n$ and coupling (the form of the sewing identity (3.6) of row 2078).

1. Class (item 1). $\mathcal C_{\rm pin}$: one-wall slabs with a flat twisted wall and an arbitrary pin on the far slice. It contains the homogeneous Wilson slabs and is closed under the conditioning of the height step (PROVED, §1).
2. Exact structure (PROVED, §2). The twist is a holonomy: $Z_d(\theta)=F_d(e^{n\theta X})$ with $F_d$ a class function. $F_d=\sum_ja_j\chi_j$ with $a_j\ge0$, so $H(d,n;\beta)=\frac dn\langle k^2\rangle\ge0$: the stiffness is $d/n$ times the variance of the charge of the wall rotation. Height one is the three-dimensional O(4) model.
3. Item 2 is false for small $\varepsilon_0$ (PROVED, §3). $H_z(d,n;\beta)=16\,d\,n\,(\beta/4)^{3n}(1+O_n(\beta))$ for all $d\ge4$ and all pins. So $H(s'd,n;\beta)/H(d,n;\beta)\to s'$ as $\beta\downarrow0$: the height step raises the stiffness. For every $s'\ge2$ there is $\varepsilon_*(s')>0$ such that the inequality of item 2 fails for every $c>0$ and every $\varepsilon_0<\varepsilon_*(s')$, in every class that contains the homogeneous Wilson slabs. The counterexample is the homogeneous slab with $d=4$, $n=4s'$ and small $\beta$. The mechanism is non-Abelian: in U(1) the same ratio tends to 0 (Proposition 7).
4. What is not proved. No decrement at order-one stiffness is proved. The statement on a window $\varepsilon_0\le H\le h_1$ with $\varepsilon_0\ge\varepsilon_*(s')$ is neither proved nor refuted (§5). The threshold $\varepsilon_*$ that the proof gives is astronomically small; the true one is not known.
5. Template audit (item 4, §4). Ten steps listed. The algebra (adjoint identity, Ward factor 2) has a four-dimensional form (Lemma 10). The induction "pin-uniform ceiling in, smaller pin-uniform ceiling out" fails for the two transcriptions examined: in the one-wall class the conditional mean current is zero and the sewing identity carries a factor $s'$ (S4); for a shared twist the constant twist of a slice is not a symmetry (S2, S3, S8; Lemma 8). This is K3 for these two transcriptions only, not for every class.
6. Controls (§6). C1: the refutation fails for U(1) at the evaluation step of Lemma D, which uses $\tfrac12\otimes\tfrac12\ni1$. C2: the ordered three-dimensional O(4) model is the member of height one; the step that separates it is the integration over the cut slices when the height grows. C3 and C4: §6.
7. F0 (§7, guide only). Of the 36 pairs fixed before the run, 30 satisfy "$H(2d)\le H(d)-0.05\min(H(d),1)$", none violates it, 6 are unresolved (4 at the noise level, 2 doublings that end at a cube at $\beta=4$). Tall slabs at $n=4$ (outside the brief's range): the stiffness grows with the height at order-one coupling, for example $H(8)=0.234(5)$, $H(16)=0.476(9)$ at $\beta=2.0$.
8. First unproved step: the sharing estimate (S) of §5.5 on a window, with $n\ge As'd$.

## F0 plan, fixed before any run (written 2026-12-05, before the simulation code was first executed)

- Model: 4D SU(2) Wilson slab $\{0,\dots,d\}\times(\mathbb Z/n)^3$, weight $\exp(\beta\sum_p\operatorname{Re}U_p)$, both walls flat ($\theta=0$).
- Estimator (exact identity, §2 of row 2218): $H(d,n;\beta)=\frac d{n^3}\big\{\beta\,\mathbb E\sum_x\operatorname{Re}P_x-\tfrac13\beta^2\,\mathbb E|\sum_x\operatorname{Im}P_x|^2\big\}$, $P_x$ the wall time-$s$ plaquette. Averaged over the three directions $s$ and the two walls (time reflection).
- Sizes: $n=4$: $d\in\{1,2,4\}$; $n=6$: $d\in\{1,2,3,6\}$; $n=8$: $d\in\{1,2,4\}$.
- Couplings: $\beta\in\{1.0,\,1.5,\,2.0,\,2.5,\,3.0,\,4.0\}$. Validation only (not part of the test): $n=4$, $\beta\in\{4,8\}$, $d\in\{1,2\}$ against row 2090's values $3.398,\,3.052$ and $7.407,\,7.083$.
- Sweeps: one sweep = one heat-bath pass and one over-relaxation pass over all free links. Thermalization 5000 sweeps. Measurements after every sweep: $4\times10^5$ ($n=4$), $10^5$ ($n=6$), $10^5$ ($n=8$). Errors from 50 bins.
- Comparison, fixed now: for each pair $(d,2d)$ at the same $n$ and $\beta$ with $H(d)\le 4$: "$H(2d)\le H(d)-c_0\min(H(d),1)$ with $c_0=0.05$". Pairs: aspect $n/(2d)=1$: $(2,4)_{n=4}$, $(3,6)_{n=6}$; aspect 2: $(1,2)_{n=4}$, $(2,4)_{n=8}$; aspect 3: $(1,2)_{n=6}$; aspect 4: $(1,2)_{n=8}$.
- Reading rule, fixed now: a pair is called VIOLATED if $H(2d)-H(d)+c_0\min(H(d),1)$ exceeds three combined standard errors, SATISFIED if it is below minus three, UNRESOLVED otherwise. A Monte Carlo estimate bounds nothing.

## F0b plan (tall-slab saturation guide), fixed before its run and before any F0 number was read

- Purpose: Theorem 5 below predicts, at strong coupling, that the wall-charge variance $q_d:=\frac nd H(d,n;\beta)$ stops falling with $d$, so that $H(2d,n)/H(d,n)\to2$. This run looks for the same saturation at order-one coupling. It is outside the brief's range $n\ge s'd$ and is a guide to the mechanism only.
- Sizes: $n=4$, $d\in\{8,16\}$ (added to the F0 values $d\in\{1,2,4\}$). Couplings $\beta\in\{1.5,2.0,2.5,3.0\}$. Thermalization 5000 sweeps, $4\times10^5$ measurement sweeps, 50 bins.
- Reported: $q_d$ for $d=1,2,4,8,16$ and the ratios $H(2d)/H(d)$. Reading rule fixed now: "saturation seen" at a coupling if $H(16)/H(8)$ is within three standard errors of 2 and $H(8)/H(4)>1$ by three standard errors.

---

## 1. Setting, conventions and the class

Lane: Claude Fable 5.2, laptop subagent, 2026-12-05. Research text. It grants no status. No other model has read it.

SU(2) is the group of unit quaternions, $\operatorname{Re}q=\tfrac12\operatorname{tr}q$. $X$ is a unit imaginary quaternion; $e^{\varphi X}=\cos\varphi+X\sin\varphi$ has period $2\pi$ in $\varphi$. $\chi_j$ is the character of the spin-$j$ representation, $j\in\tfrac12\mathbb N$, $d_j=2j+1$, $\chi_j(e^{\varphi X})=\sum_{m=-j}^{j}e^{2im\varphi}$.

Slab: sites $(t,x)$, $t\in\{0,\dots,d\}$, $x\in(\mathbb Z/n)^3$, $n\ge3$. Temporal links $U_0(x,t)$, $0\le t<d$. Spatial links $U_\mu(x,t)$, $\mu=1,2,3$. Weight $\exp(\beta\sum_p\operatorname{Re}U_p)$ over the plaquettes that contain a free link, product Haar probability on free links. This is the brief's weight up to a constant.
Wall $t=0$: $U_1(x,0)=e^{\theta X}$, $U_2=U_3=1$. Level $d$: a prescribed slice $z$ (a "pin"); $z=\mathbf 1$ is the flat wall. $k_d(\theta X,z)$ is the integral over all free links. $Z_d(\theta)=k_d(\theta X,\mathbf 1)$.
$$H(d,n;\beta)=\frac d{n^3}\,\partial_\theta^2\big[-\log Z_d(\theta)\big]_{\theta=0},\qquad u_d(z)=-\partial_\theta^2\log k_d(\theta X,z)\big|_{\theta=0},\qquad H_z(d,n;\beta):=\frac d{n^3}u_d(z).$$

**The classes.**
- $\mathcal C_{\rm hom}$: the homogeneous Wilson slabs, one for each $(d,n,\beta)$, with stiffness $H(d,n;\beta)$.
- $\mathcal C_{\rm pin}$: all one-wall pinned slabs $(d,n,\beta,z)$: twisted flat wall at $t=0$, arbitrary pin $z$ at $t=d$, stiffness $H_z$. It contains $\mathcal C_{\rm hom}$ ($z=\mathbf 1$).
- Closure (PROVED; it is the Markov property of a nearest-layer weight, row 2078 Theorem 3.2, checked by row 2082). In the slab of height $s'd$, condition on the slice at height $d$. The lower part is the member $(d,n,\beta,z)$ of $\mathcal C_{\rm pin}$, and $H(s'd,n;\beta)=\frac{s'd}{n^3}\,\mathbb E_P\,u_d(z)$ with $P(dz)\propto k_d(0,z)\,k_{(s'-1)d}(z,\mathbf 1)\,dz$. So $\mathcal C_{\rm pin}$ is closed under the conditioning that the height step uses.

Every statement of §3 and §4 is made for $\mathcal C_{\rm hom}$ and for all of $\mathcal C_{\rm pin}$. A class "that contains the homogeneous Wilson slabs" contains $\mathcal C_{\rm hom}$, so a failure on $\mathcal C_{\rm hom}$ is a failure for every admissible class.

**Reading of item 2 used here.** For a homogeneous member the step is $H(d,n;\beta)\to H(s'd,n;\beta)$ at the same $n$ and $\beta$. This is the form of the sewing identity (3.6) of row 2078 and of the open band lemma P4-1W-BAND (library/gap-p4-band-carbon.md L288-L293). §5 discusses the other reading, $(d,n)\to(s'd,s'n)$.

## 2. Three exact facts about the one-wall stiffness

### Theorem 1 (holonomy form; PROVED)

For $g\in$ SU(2) let $F_{d,z}(g)$ be the slab integral with far slice $z$ and the following wall at $t=0$: the links from $x_1=n-1$ to $x_1=0$ (the "seam") equal $g$, every other wall link equals 1. Then for every $\theta$, $d\ge1$, $n\ge3$, $\beta\ge0$ and pin $z$:
$$k_d(\theta X,z)=F_{d,z}\big(e^{n\theta X}\big),\qquad F_{d,z}(hgh^{-1})=F_{d,z}(g)\ \ \forall h .$$
Hence, with $f_{d,z}(\varphi):=F_{d,z}(e^{\varphi X})$ (even, $2\pi$-periodic, real analytic),
$$u_d(z)=n^2\,\big(-\log f_{d,z}\big)''(0),\qquad H_z(d,n;\beta)=\frac dn\,\big(-\log f_{d,z}\big)''(0).$$

*Proof.* Substitute $U_0(x,0)=e^{-x_1\theta X}\tilde U_0(x,0)$, $x_1\in\{0,\dots,n-1\}$. Haar measure is preserved. Only layer-0 time plaquettes contain these links. The time-1 plaquette at $x$ is $\operatorname{Re}(e^{\theta X}U_0(x+\hat1,0)U_1(x,1)^{-1}U_0(x,0)^{-1})$. For $x_1\le n-2$ it becomes $\operatorname{Re}(e^{x_1\theta X}e^{\theta X}e^{-(x_1+1)\theta X}\tilde U_0(x+\hat1)U_1(x,1)^{-1}\tilde U_0(x)^{-1})$ by cyclicity, and the prefactor is 1. For $x_1=n-1$ the prefactor is $e^{(n-1)\theta X}e^{\theta X}=e^{n\theta X}$. A time-$j$ plaquette, $j=2,3$, has both temporal links at the same $x_1$, so the two factors cancel by cyclicity. (For $d=1$ read $z$ for the level-1 links.) The wall's own plaquettes equal 1 in both descriptions. This gives the first identity. The second is Lemma 1 of row 2218: substitute $\tilde U_0(x,0)\mapsto h\,\tilde U_0(x,0)$ for all $x$. A class function restricted to $e^{\varphi X}$ is even. Analyticity: the integrand is analytic in $g$ and the domain is compact. $\square$

So the twist is a boundary condition on one number, the holonomy $e^{\varphi X}$, $\varphi=n\theta$, of the wall around the spatial cycle that carries the twist. Locally the twisted wall is a pure gauge.

### Theorem 2 (positivity and the charge formula; PROVED for the Wilson weight)

For the homogeneous slab ($z=\mathbf 1$), every $d\ge1$, $n\ge3$, $\beta\ge0$:
$$F_d(g)=\sum_{j\in\frac12\mathbb N}a_j\,\chi_j(g),\qquad a_j=a_j(d,n,\beta)\ge0,\quad a_0>0,\quad \sum_ja_jd_j=F_d(\mathbf 1)<\infty .$$
Equivalently $f_d(\varphi)=\sum_{k\in\mathbb Z}\hat c_k\,e^{ik\varphi}$ with $\hat c_k=\hat c_{-k}\ge0$. With the probability weights $p_j=a_jd_j/F_d(\mathbf 1)$ on $\tfrac12\mathbb N$ and $\pi_k=\hat c_k/f_d(0)$ on $\mathbb Z$:
$$\boxed{\,H(d,n;\beta)=\frac dn\sum_{k\in\mathbb Z}k^2\,\pi_k=\frac{4d}{3n}\sum_jj(j+1)\,p_j\ \ \ge\ \frac dn\,(1-p_0)\ \ge0 .\,}$$

*Proof.* Let $\Sigma=\{0,\dots,d\}\times(\mathbb Z/n)^2$ be the cross-section (coordinates $t,x_2,x_3$). A slice configuration $\omega$ is the set of free links inside $\{x_1=a\}\times\Sigma$ (directions 0, 2, 3); $\Omega$ is the product of the corresponding copies of SU(2). The direction-1 links from $x_1=a$ to $a+1$ are $V_a(\sigma)$, $\sigma\in\Sigma$: free for $1\le t\le d-1$, equal to 1 at $t=d$, and at $t=0$ equal to $h_a=1$ for $a\ne n-1$ and $h_{n-1}=g$.
For $v$ a function on the interior sites of $\Sigma$ and $h\in$ SU(2), put $\hat v=v$ on interior sites, $\hat v=h$ at $t=0$, $\hat v=1$ at $t=d$, and $\omega^{(v,h)}(e)=\hat v(\sigma)\omega(e)\hat v(\sigma')^{-1}$ for a link $e=(\sigma,\sigma')$. Links inside the walls stay equal to 1. Put $(R(v,h)\psi)(\omega)=\psi(\omega^{(v,h)})$, unitary on $L^2(\Omega)$; $P=\int R(v,1)\,dv$, the projection on functions invariant under interior gauge transformations; $R_0(h)=R(1,h)$. $R_0$ commutes with $P$.
The plaquette spanned by direction 1 at $a$ and a link $e=(\sigma,\sigma')$ of $\Sigma$ is $V_a(\sigma)\omega_{a+1}(e)V_a(\sigma')^{-1}\omega_a(e)^{-1}=\omega_{a+1}^{(V_a)}(e)\,\omega_a(e)^{-1}$. Let $K_0$ have the kernel $\prod_e\kappa(\omega(e)\omega'(e)^{-1})$, $\kappa(u)=e^{\beta\operatorname{Re}u}$, product over the free links of $\Sigma$. Let $W(\omega)=\exp(\beta\sum\operatorname{Re}\omega_p)$ over the plaquettes of $\Sigma$ with a free link. $K_0$ and $W$ are invariant under every $R(v,h)$ because $\kappa$ and traces are class functions and the wall links are 1. Integrating the $V_a$ and using cyclicity of the trace,
$$F_d(g)=\operatorname{Tr}\big[T^{\,n}R_0(g)\big],\qquad T=W^{1/2}\,K_0P\,W^{1/2},\qquad [T,R_0(h)]=0 .$$
$T$ has a continuous strictly positive kernel on a compact space. $\kappa=\sum_jb_j\chi_j$ with $b_j=\frac{2(2j+1)}\beta I_{2j+1}(\beta)>0$, so convolution by $\kappa$ is a positive operator on $L^2(\mathrm{SU}(2))$ (eigenvalue $b_j/d_j$ on the spin-$j$ block), $K_0\ge0$, $K_0P=PK_0P\ge0$ and $T\ge0$. A positive operator with continuous kernel is trace class (Mercer) and its trace is the integral of the kernel on the diagonal. $h\mapsto R_0(h^{-1})$ is a unitary representation commuting with $T$. On its spin-$j$ isotypic subspace, with projection $\Pi_j$, $T$ acts as $1\otimes T_j$ by Schur's lemma and $R_0$ as $D^j\otimes1$. So $F_d(g)=\sum_j\chi_j(g)\operatorname{Tr}[T^n\Pi_j]/d_j$, and $a_j=\operatorname{Tr}[T^n\Pi_j]/d_j\ge0$. $a_0>0$ because the constant function is in the range of $\Pi_0$ and $\langle1,T^n1\rangle>0$. $\sum_ja_jd_j=\operatorname{Tr}T^n=F_d(\mathbf 1)$.
Restriction to the circle $e^{\varphi X}$ gives $\hat c_k=\sum_{j\ge|k|/2,\ 2j\equiv k\ (2)}a_j\ge0$. $f_d$ is real analytic, so $\sum_kk^2\hat c_k=-f_d''(0)<\infty$, and $f_d'(0)=0$. Then $(-\log f_d)''(0)=\sum_kk^2\hat c_k/\sum_k\hat c_k$, and Theorem 1 gives the first formula. For the second, $-\partial_\varphi^2\chi_j(e^{\varphi X})|_0=4\sum_{m=-j}^jm^2=\tfrac43j(j+1)(2j+1)$. Last, $j(j+1)\ge\tfrac34$ for $j\ge\tfrac12$. $\square$

Remarks.
1. (CITED, cross-check.) At $d=n$ the last inequality is "$1-p_{00}\le H_{1w}(na;\beta)$" of row 2078, Theorem 5.1 (5.3) (library/gap-p4-band-carbon.md L226-L231). Theorem 2 extends it to every height with the factor $d/n$ explicit.
2. The proof uses the Wilson weight only through $b_j>0$. It holds for U(1) with $\chi_j$ replaced by $e^{ik\varphi}$ and $I_{2j+1}$ by $I_k$.
3. Reading. View $x_1$ as a Euclidean time of period $n$. $T$ is the transfer matrix of a 2+1-dimensional system on the slab cross-section, and $k$ is the charge of the wall rotation $R_0$. Then $H=\frac dn\,\langle k^2\rangle$ is $d/n$ times the thermal variance of the wall charge at temperature $1/n$. In capacitor language the wall is a plate, $n\langle k^2\rangle$ is its capacitance, and $H$ is the dielectric constant measured by a plate separation $d$. Two regimes follow. If $\langle k^2\rangle\gg1$ many charge sectors are populated (classical regime; this needs $H\gg d/n$). If $\langle k^2\rangle\ll1$ the sum is dominated by the lightest charged state of $T$ (discrete regime; $H\ll d/n\le1/s'$).
4. For a rough pin $z$ the expansion $F_{d,z}=\sum_j\alpha_j(z)\chi_j$ has real coefficients of either sign (no reflection in $x_1$), and $u_d(z)$ can be negative. Example: for a flat pin with holonomy $h$ around the same cycle, the two wall rotations act separately, so $F_{d,h}(g)=\sum_{j,j'}A_{jj'}\chi_j(g)\chi_{j'}(h)$ and $\alpha_j=\sum_{j'}A_{jj'}\chi_{j'}(h)$; the factor $\chi_{1/2}(h)$ of the wall-to-wall term is negative for $h$ near $-1$.

### Theorem 3 (height one is the 3D O(4) model; PROVED, an identification)

At $d=1$ the only free variables are the temporal links $T_x=U_0(x,0)$ and the weight is $\exp\big(\beta\sum_x[\operatorname{Re}(e^{\theta X}T_{x+\hat1}T_x^{-1})+\operatorname{Re}(T_{x+\hat2}T_x^{-1})+\operatorname{Re}(T_{x+\hat3}T_x^{-1})]\big)$. With $T_x\in S^3\subset\mathbb R^4$ and $\operatorname{Re}(T_yT_x^{-1})=T_x\cdot T_y$ this is the nearest-neighbour O(4) spin model on $(\mathbb Z/n)^3$ at inverse temperature $\beta$, with the bonds in direction 1 twisted by the left rotation $e^{\theta X}$. So $H(1,n;\beta)$ is exactly the helicity modulus $\Upsilon_n(\beta)$ of the three-dimensional O(4) model on the periodic cube, and $\mathcal C_{\rm hom}$ contains the model of control C2 as its members of height one. (Row 2218 §5 item 1 uses the same identification.)

(Numbering: there is no Theorem 4. The tall-slab statement that had this number is the Addendum to Theorem 5 at small $\beta$, PROVED, and §5.2 at general $\beta$, ARGUED.)

## 3. The height step in a fixed box fails at small stiffness (PROVED)

### Theorem 5 (strong-coupling asymptotics, uniform in the pin)

Let $d\ge4$ and $n\ge3$. Then, as $\beta\downarrow0$, uniformly in the pin $z$,
$$H_z(d,n;\beta)=16\,d\,n\,\Big(\frac\beta4\Big)^{3n}\big(1+O_{d,n}(\beta)\big).$$
In particular $H(d,n;\beta)=16\,d\,n\,(\beta/4)^{3n}(1+O_{d,n}(\beta))$: at fixed $n$ the leading term is proportional to the height.
For $d=1,2$ the same proof gives $H(d,n;\beta)=4\,d\,n\,(\beta/4)^{nd}(1+O(\beta))$, and for $d=3$, $H(3,n;\beta)=60\,n\,(\beta/4)^{3n}(1+O(\beta))$ (flat pin).

*Proof.* Work in the seam form of Theorem 1. Expand every plaquette factor: $e^{\beta\operatorname{Re}u}=\sum_jb_j(\beta)\chi_j(u)$, $b_j=\int e^{\beta\operatorname{Re}u}\chi_j(u)\,du=\frac{2(2j+1)}\beta I_{2j+1}(\beta)$, so $0<b_j\le e^{\beta^2/4}(\beta/2)^{2j}/(2j)!$, $b_0=1+O(\beta^2)$, $b_{1/2}=\frac4\beta I_2(\beta)=\frac\beta2(1+O(\beta^2))$, and $b_{1/2}/(2b_0)=I_2(\beta)/I_1(\beta)=\frac\beta4(1+O(\beta^2))$. Let $\mathcal P$ be the finite set of plaquettes with a free link. Then
$$F_{d,z}(g)=\sum_{\mathbf j:\mathcal P\to\frac12\mathbb N}\ \prod_pb_{j_p}(\beta)\ I_{\mathbf j}(g),\qquad I_{\mathbf j}(g)=\int\prod_p\chi_{j_p}(U_p)\,dU,\qquad|\mathbf j|:=\sum_p2j_p .$$
The series converges absolutely and uniformly ($|I_{\mathbf j}|\le\prod d_{j_p}$, $\sum_jb_jd_j=e^\beta$). $I_{\mathbf j}(e^{\varphi X})$ is a trigonometric polynomial of degree at most $|\mathbf j|$, so $|\partial_\varphi^2I_{\mathbf j}|\le|\mathbf j|^2\prod d_{j_p}$ (Bernstein). Hence for every $m$ the terms with $|\mathbf j|>m$ contribute $O(\beta^{m+1})$ to $f_{d,z}$ and to $f_{d,z}''$, uniformly in $z$ and $\varphi$.

For $a\in\mathbb Z/n$ and a link $e$ of the cross-section $\Sigma=\{0,\dots,d\}\times(\mathbb Z/n)^2$ let $p(a,e)$ be the plaquette spanned by $e$ and the step $x_1=a\to a+1$. These plaquettes are distinct for distinct $(a,e)$. They are in $\mathcal P$ unless $e$ lies inside a wall. Let $G_a(\mathbf j)$ be the set of links $e$ of $\Sigma$ with $j_{p(a,e)}\ne0$.

*Lemma A (winding).* If $I_{\mathbf j}$ is not constant in $g$, then for every $a$ the set $G_a$ contains a link $(0,y)(1,y)$ from the twisted wall to level 1.
Proof. Substitute $U_0(x,0)=h(x_1)\tilde U_0(x,0)$ with $h=g$ for $x_1\in\{a+1,\dots,n-1\}$ and $h=1$ otherwise. As in Theorem 1, every plaquette trace goes to the trace of the same plaquette, with the wall link at $x_1\to x_1+1$ replaced by $h(x_1)^{-1}w(x_1)h(x_1+1)$: this is 1 except at $x_1=a$, where it is $g$. So $I_{\mathbf j}(g)$ equals the same integral with the seam at position $a$. There $g$ occurs only in the layer-0 time-1 plaquettes at position $a$, which are the $p(a,(0,y)(1,y))$. If all of them have $j=0$ the integral does not contain $g$. $\square$

*Lemma B (coverage).* If $I_{\mathbf j}\not\equiv0$, no free link lies in exactly one plaquette with $j_p\ne0$.
Proof. A plaquette contains a given link at most once ($n\ge3$). Integrate that link first: $\int\chi_j(UC)\,dU=0$ for $j\ne0$. $\square$

*Lemma C (three links per position).* Let $d\ge3$ and let $I_{\mathbf j}$ be non-constant in $g$. Then $|G_a|\ge3$ for every $a$. If $|G_a|=3$ then $G_a$ is a "U", $\{(0,y)(1,y),\ (1,y)(1,y'),\ (1,y')(0,y')\}$ with $y,y'$ adjacent in $(\mathbb Z/n)^2$, or ($d=3$ only) a column $\{(t,y)(t+1,y):t=0,1,2\}$.
Proof. The direction-1 link above the site $\sigma=(t,y)$ at position $a$ is free exactly when $1\le t\le d-1$, and the plaquettes that contain it are the $p(a,e)$ with $e$ incident to $\sigma$. By Lemma B no interior site of $\Sigma$ has exactly one incident link in $G_a$. By Lemma A there is $e_0=(0,y_0)(1,y_0)\in G_a$. Walk: $\sigma_0=(0,y_0)$, $\sigma_1=(1,y_0)$; at an interior site $\sigma_k$ reached through $e_{k-1}$ leave through some $e_k\in G_a$, $e_k\ne e_{k-1}$. Stop when the next site is a wall site or was visited before. Until then the sites, hence the links, are distinct. (i) The walk ends on the far wall: it has at least $d\ge3$ links, exactly $d$ only for a column. (ii) It ends on the twisted wall at $(0,y')$: the only link from the interior to $(0,y_0)$ is $e_0$, so $y'\ne y_0$, and the walk is $e_0$, a path of at least one link in levels $\ge1$, and $(1,y')(0,y')$: at least 3 links, exactly 3 only for a U. (iii) It returns to an interior site: it contains a cycle of $\Sigma$ and $e_0$. A cycle of $\Sigma$ has at least $\min(4,n)\ge3$ links (for odd $n$ the graph is not bipartite; at $n=3$ a level has cycles of length 3). So there are at least 4 links. $\square$

*Lemma D (order $3n$).* Let $d\ge4$. If $I_{\mathbf j}$ is non-constant in $g$ then $|\mathbf j|\ge3n$. If also $|\mathbf j|=3n$, there is an adjacent pair $\{y,y'\}$ with $j_{p(a,e)}=\tfrac12$ for all $a$ and all $e$ in the U over $\{y,y'\}$, and $j_p=0$ otherwise. For this $\mathbf j$, for every pin $z$,
$$I_{\mathbf j}(g)=2^{-3n}\,\chi_{1/2}(g)^2 .$$
Proof. $|\mathbf j|\ge\sum_a\sum_{e\in G_a}2j_{p(a,e)}\ge\sum_a|G_a|\ge3n$ by Lemma C. Equality forces $j=\tfrac12$ on each $G_a$, $G_a$ a U over some $\{y_a,y_a'\}$, and $j_p=0$ on every plaquette that is not a $p(a,e)$. The temporal link at $(x_1,y)=(a+1,y_a)$ between levels 0 and 1 lies in $p(a,\cdot)$, in $p(a+1,\cdot)$ over the same link of $\Sigma$, and in four plaquettes with $j=0$. By Lemma B, $(0,y_a)(1,y_a)\in G_{a+1}$; the same for $y_a'$. So $\{y_a,y_a'\}$ does not depend on $a$.
Evaluation. Name the links: $\tau_a,\tau_a'$ the temporal links at $(a,y),(a,y')$ between levels 0 and 1; $\lambda_a,\lambda_a'$ the level-1 links from $a$ to $a+1$ over $y,y'$; $\mu_a$ the level-1 link from $(a,y)$ to $(a,y')$; $w_a\in\{1,g\}$ the wall link, the same over $y$ and $y'$. All of $\tau,\lambda,\mu$ are free, do not touch the pin ($d\ge3$), and each lies in exactly two of the $3n$ plaquettes. The three plaquettes at position $a$ are $\chi(w_a\tau_{a+1}\lambda_a^{-1}\tau_a^{-1})$, $\chi(\lambda_a\mu_{a+1}\lambda_a'^{-1}\mu_a^{-1})$, $\chi(w_a\tau'_{a+1}\lambda_a'^{-1}\tau_a'^{-1})$, $\chi=\chi_{1/2}$. Use $\int\chi(AU)\chi(U^{-1}B)\,dU=\tfrac12\chi(AB)$, $\int\chi(U^{-1}AUB)\,dU=\tfrac12\chi(A)\chi(B)$ and $\chi(u^{-1})=\chi(u)$. Integrating $\lambda_a$ and $\lambda_a'$ gives $\tfrac14\chi(M_a^{-1}w_aM_{a+1}w_a^{-1})$ with $M_a=\tau_a\mu_a\tau_a'^{-1}$. The $M_a$ are independent Haar variables. Integrating $M_1,\dots,M_{n-2}$ gives $2^{-(n-2)}\chi(M_0^{-1}M_{n-1})$; then $M_{n-1}$ gives $\tfrac12\chi(M_0^{-1}gM_0g^{-1})$; then $M_0$ gives $\tfrac12\chi(g)^2$. The power of $\tfrac12$ is $2n+(n-2)+1+1=3n$. $\square$

*End of the proof of Theorem 5.* There are $2n^2$ adjacent pairs. By Lemmas A-D and the tail bound,
$$F_{d,z}(g)=c_z(\beta)+2n^2\,b_0^{|\mathcal P|-3n}\Big(\frac{b_{1/2}}2\Big)^{3n}\chi_{1/2}(g)^2+O(\beta^{3n+1}),$$
where $c_z(\beta)$ collects the terms that are constant in $g$, and $F_{d,z}(\mathbf 1)=1+O(\beta)$ uniformly in $z$. $\chi_{1/2}(e^{\varphi X})^2=2+2\cos2\varphi$, whose second derivative at 0 is $-8$. So $(-\log f_{d,z})''(0)=16n^2(\beta/4)^{3n}(1+O(\beta))$ and Theorem 1 gives the claim. For $d\le3$ the minimal configurations are the $n^2$ columns ($d=1,2$), or the columns and the U's ($d=3$); a column is a cylinder of $nd$ plaquettes between the two walls with $I=2^{1-nd}\chi_{1/2}(g)$ at the flat pin, and $-\partial_\varphi^2(2\cos\varphi)=2$. $\square$

### Addendum to Theorem 5 (the error is uniform in the height; PROVED)

For every $n\ge3$ there are $\beta_0(n)>0$ and $C(n)<\infty$ such that for all $\beta\in(0,\beta_0(n)]$, all $d\ge4$ and all pins $z$,
$$\Big|\frac{H_z(d,n;\beta)}{16\,d\,n\,(\beta/4)^{3n}}-1\Big|\le C(n)\,\beta .$$
Consequences, with $\beta_1(n)=\min(\beta_0(n),1/(4C(n)))$ and $\beta\le\beta_1(n)$:
(a) the wall-charge variance has a positive floor at every height: $q_d(z)=\frac ndH_z(d,n;\beta)\ge12\,n^2(\beta/4)^{3n}$ for all $d\ge4$ and all pins;
(b) $H(d',n;\beta)>H(d,n;\beta)$ whenever $d\ge4$ and $d'\ge2d$: every height step with ratio $s'\ge2$ from a height $d\ge4$ raises the stiffness.

*Proof.* Let $D\ge4$ and let $z'$ be the pin at level $D$. Condition on the slice $z$ at level 4 (closure, §1). The seam substitution of Theorem 1 touches only the temporal links of layer 0, so $F_{D,z'}(g)=\int F_{4,z}(g)\,w(dz)$ with the positive measure $w(dz)=k_{D-4}(z,z')\,dz$ ($w=\delta_{z'}$ if $D=4$). The proof of Theorem 5 at $d=4$ gives, uniformly in $z$, with $B=b_0^{|\mathcal P_4|}$ and $A=16n^2(b_{1/2}/(2b_0))^{3n}B$:
$f_{4,z}(0)=B(1+r_1(z))$ and $-f_{4,z}''(0)=A(1+r_2(z))$, $|r_i(z)|\le C_4(n)\beta$. (First: the terms with $\mathbf j\ne0$ sum to at most $e^{\beta|\mathcal P_4|}-b_0^{|\mathcal P_4|}$. Second: the terms constant in $g$ have zero derivative, the $2n^2$ U's give $A$, and the tail is bounded by Bernstein.) Both are continuous in $z$, so differentiation under the integral is allowed and
$$\big(-\log f_{D,z'}\big)''(0)=\frac{\int-f_{4,z}''(0)\,w(dz)}{\int f_{4,z}(0)\,w(dz)}\in\Big[\frac AB\cdot\frac{1-C_4\beta}{1+C_4\beta},\ \frac AB\cdot\frac{1+C_4\beta}{1-C_4\beta}\Big]$$
($f'_{D,z'}(0)=0$ because $F$ is a class function). The bounds do not depend on $D$ or $z'$. $A/B=16n^2(\beta/4)^{3n}(1+O_n(\beta^2))$. Theorem 1 gives the claim. (a) and (b) follow: $1-C\beta\ge\tfrac34$, and $\frac{d'}d\cdot\frac{1-C\beta}{1+C\beta}\ge2\cdot\frac35>1$. $\square$

### Corollary 6 (the brief's inequality fails below a positive threshold; PROVED)

For every integer $s'\ge2$ there is $\varepsilon_*(s')>0$ such that for every $c>0$, every $\varepsilon_0\in(0,\varepsilon_*(s'))$, every $h_1\ge\varepsilon_0$, and every class that contains the homogeneous Wilson slabs, statement 2 of the brief is false: there is $\beta$ with
$$H(4,4s';\beta)=\varepsilon_0\in[\varepsilon_0,h_1]\qquad\text{and}\qquad H(4s',4s';\beta)>H(4,4s';\beta).$$
The same holds with the supremum over pins on both sides: $\sup_zH_z(4s',4s';\beta)>\sup_zH_z(4,4s';\beta)$. More generally, for $d\ge4$ and every $n\ge3$: $\lim_{\beta\downarrow0}H(s'd,n;\beta)/H(d,n;\beta)=s'$, and the same for $\sup_z$ and $\inf_z$ over pins.

*Proof.* Theorem 5 at heights $d=4$ and $s'd$ with $n=4s'$ gives the ratio $s'(1+O(\beta))$, uniformly in the pins. Choose $\beta_1>0$ with ratio $>1$ and $H(4,4s';\beta)>0$ on $(0,\beta_1]$. $\beta\mapsto H(4,4s';\beta)$ is continuous and tends to 0 at 0; put $\varepsilon_*=H(4,4s';\beta_1)$ and use the intermediate value theorem. Then $H(s'd)>H(d)\ge H(d)-c\min(H(d),1)$. $\square$

So a decrement $c\min(H,1)$ per height step cannot hold "down to a small value" in the sense of the two-dimensional template (which reaches $B^{-D}$ for every $D$). It can hold at most on a window $[\varepsilon_0,h_1]$ with $\varepsilon_0\ge\varepsilon_*(s')$. The threshold that this proof gives is far below any value of use; §5 estimates the true one.

### Proposition 7 (the mechanism is non-Abelian; PROVED)

In U(1) with the Wilson weight, for every $d\ge1$, $n\ge3$: $H^{U(1)}(d,n;\beta)=2\,d\,n\,(\beta/2)^{nd}(1+O(\beta))$ as $\beta\downarrow0$, so $H^{U(1)}(s'd,n;\beta)/H^{U(1)}(d,n;\beta)\to0$.

*Proof.* Theorem 1 holds for U(1) with $F(e^{i\varphi})$, $\varphi=n\theta$. Expand $e^{\beta\cos\vartheta}=\sum_{q\in\mathbb Z}I_q(\beta)e^{iq\vartheta}$. For a charge assignment $\mathbf q$ on plaquettes the integral over a free link vanishes unless the signed sum of the charges of the plaquettes through it is zero. Orient the links of $\Sigma$; at position $a$ the 1-chain $c_a=\sum_eq_{p(a,e)}e$ then has zero divergence at every interior site of $\Sigma$. So its flux through a level, $\kappa_a$, is the same at every level, and (move the seam to $a$) the integral is proportional to $e^{i\kappa_a\varphi}$. A term depends on $\varphi$ only if $\kappa_a\ne0$ for every $a$, which needs at least $d$ charged plaquettes at each of the $n$ positions. Order $nd$ is reached by the $n^2$ columns with charge $\pm1$, with total contribution $2n^2(I_1/I_0)^{nd}\cos\varphi\cdot I_0^{|\mathcal P|}$. So $(-\log f)''(0)=2n^2(\beta/2)^{nd}(1+O(\beta))$. $\square$

The U of Lemma D carries charges $q$ and $-q$ on its two wall circles in U(1) and gives $e^{iq\varphi}e^{-iq\varphi}=1$. In SU(2) the same surface gives $\chi_{1/2}(g)^2=1+\chi_1(g)$: two fundamental charges on the wall fuse to an adjoint charge of the wall rotation. This adjoint wall charge has a mass that does not depend on the height, so its thermal weight $e^{-(\text{mass})\,n}$ does not fall when the far wall recedes.

## 4. The two-dimensional template, step by step (task item 4)

Source for the template: library/cmte-spintemplate-astra62.md (row 2200), the sections "Conventions and the pinned class" and "O(4) from the ring Hessian to a stiffness gain" (L21-L125), which cite OpenAI's O(4) preprint (3.4)-(3.54). I did not open the preprint; every statement about it below is CITED through row 2200. The wall of the four-dimensional slab has dimension $D_w=3$; the template has $D_w=2$.

| # | Template step (2D O(4)) | Depends on | Four-dimensional status |
|---|---|---|---|
| S1 | Pinned class: all boundary spins prescribed; complete rings make interiors independent; a rotated ring is again a pin ((3.4)-(3.6), §3.3). | group: the symmetry acts on pins | Markov closure holds (PROVED, §1). The group that acts on pins is the whole gauge group of the slice, and the cell integral is invariant under all of it, not only under constants. See S3. |
| S2 | Ceiling for every pin, $H_c\preceq bI$: contact $\le b|A|^2$, variance subtracted ((3.7)-(3.8)). | group | Height 1: $H_z(1)\le\beta$ for every pin (PROVED, row 2082). Height $d\ge2$, wall twist: the contact gives $H_z(d)\le d\beta$ only (PROVED: $\beta\sum_x\operatorname{Re}P_x\le\beta n^3$). No pin-uniform ceiling $C\beta$ is known. Shared twist: the contact contains a commutator term with no gradient (S3). |
| S3 | Hessian along ring rotations, (3.16): $D_u^2S_g(\omega)=\ell^{-2}\sum_cH_c(a\,d_Su,a\,d_Su)$. Only the gradient of $u$ enters, because a constant rotation of a ring is an exact symmetry of each cell. | group | FAILS as stated; see Lemma 8. A gauge rotation of a slice has zero response for every profile. The physical twist of an interior slice is not a symmetry even with a constant coefficient. |
| S4 | Total variance with Gaussian augmentation, (3.19): $H_S(A,A)=v|A|^2-\operatorname{Var}J(A)$; the gain is the variance of the conditional mean current. | none, given S2 | With the wall twist the conditional mean current given the cut is identically zero (Lemma 9), and the sewing identity reads $H(s'd)=s'\,\mathbb E_PH_z(d)$ with a factor $s'$. A pin-uniform input $H_z(d)\le h$ returns $H(s'd)\le s'h$, and by Theorem 5 this is sharp at small $\beta$. |
| S5 | Adjoint identity (3.20)-(3.21) in ring coordinates. | none | Dimension-free. Its four-dimensional form is Lemma 3 of row 2218. |
| S6 | Ward signal, (3.29), (3.43): $\partial_uj(F)=2j(uF')+\dots$, $F'=-a\times F$. | group: factor 2 for O(4), 1 for O(3), 0 for O(2) | The algebra survives (Lemma 10: gauge covariance gives $V_u(D_FS)=-D_{[u,F]}S$ exactly, for every local $u$). The bracket vanishes for U(1). What is lost is the next step. |
| S7 | Same-frequency pairing: the longitudinal part of the rotated test is an exact gradient with zero boundary values, so its current has the full contact covariance $v$ ((3.8), (3.35)); annulus symmetry keeps the fraction $1/D_w=1/2$. | dimension ($1/D_w$); structure | In the gauge slab the "exact" directions are the left velocities on free links, and the gauge directions have zero current. The rotated wall current is carried by pinned links. Its transport into the slab is the field $R_c$ of row 2218, with the commutator term of S3. No pairing with a known covariance is available. |
| S8 | Hessian cost, (3.25): $\partial_u^2V\le(v+B^{-N})\|\nabla u\|^2$. | S2, S3 | Fails with S3 for the physical twist; is trivially zero for gauge directions. |
| S9 | Crossed terms (3.45), weighted current estimate (3.42), current moments (Lemma 3.2). The bound uses $\sum_{|k|\le|n|/2}(|n||k|)^{-1}\le C$ in two dimensions. | dimension | On a three-dimensional wall the same sum is of order $|n|$. In a fixed band it is a finite constant, but the band sums scale with a power of the band instead of a logarithm. Not redone here. |
| S10 | Classical scaling inside (3.19): $\ell^{D_w}$ cells, each with twist gradient $1/\ell$, and the normalization $S^{2-D_w}$. For $D_w=2$ the parent ceiling is the average of the cell ceilings. | dimension | Wall of dimension 3 at fixed height: the parent's dimensionless stiffness is $\ell$ times the cell average. This is the step where control C2 must fail (§6). With the height enlarged too, the twist is shared among the sub-slabs and the count is marginal again ($\ell^4\cdot\ell^{-2}$ cells against the normalization $\ell^{-2}$). |

**Lemma 8 (PROVED): a constant twist of a slice is not a symmetry.** Let $\mathsf X,\mathsf E$ be unit quaternions and $E(\varphi)=\operatorname{Re}(e^{\varphi X}\mathsf Xe^{-\varphi X}\mathsf E^{-1})$, the energy of an $(s,j)$ plaquette when both of its $s$-links are multiplied on the left by $e^{\varphi X}$ (in any common frame). Then $E'(0)=2X\cdot(\operatorname{Im}\mathsf X\times\operatorname{Im}\mathsf E)$. For $\mathsf X=e^{aY}$, $\mathsf E=e^{bZ}$ with $X,Y,Z$ orthonormal, $|E'(0)|=2|\sin a\sin b|\ne0$. In U(1), $E'\equiv0$. In the O(4) model the corresponding energy is $\operatorname{Re}(e^{\varphi X}q_y\,(e^{\varphi X}q_x)^{-1})$, independent of $\varphi$.
Proof. Conjugation by $e^{\varphi X}$ rotates $\operatorname{Im}\mathsf X$ about $X$ by the angle $2\varphi$ and fixes $\operatorname{Re}\mathsf X$; $\operatorname{Re}(pq^{-1})=\operatorname{Re}p\operatorname{Re}q+\operatorname{Im}p\cdot\operatorname{Im}q$. $\square$
So the second derivative of the action along the shared twist of row 2218, Theorem A, has the term $4\beta\sum_tc(t)^2\sum_{x,j\ne s}[\operatorname{Im}\mathsf X\cdot\operatorname{Im}\mathsf E]_{\perp X}$ with the coefficient $c(t)$ itself and not its difference. Size (CITED, row 2218 Table 1, double-precision guide): at Gaussian order it adds $2.46$ to the contact ceiling at $D=2$ and about $0.44D^3$ at height $D$. It is cancelled by the variance of the orbital current only to the accuracy to which that variance is known. This is the lattice form of the quadratically divergent $\langle A^2\rangle$ term whose cancellation is the transversality of the vacuum polarization (ARGUED).

**Lemma 9 (PROVED; row 2218, Lemma 4 item 1).** For the wall twist, $\mathbb E[J\mid z,\omega_{\rm up}]=\partial_\theta\log k_d(\theta X,z)|_0=0$ for every cut $z$. By Theorem 1 this is $f_{d,z}'(0)=0$, the derivative of a class function at the identity.

**Lemma 10 (PROVED).** Let $S(\omega)=-\log$ of a cell integral as a function of its pinned links $\omega$. For $F$ an assignment of a fixed $F_\ell\in\mathfrak{su}(2)$ to each pinned link let $D_F$ be the derivative along the left velocities $F$ ($\omega_\ell\mapsto e^{\epsilon F_\ell}\omega_\ell$). For $u$ an su(2)-valued function on the pinned sites let $V_u$ be the generator of the gauge transformation $\omega_\ell\mapsto e^{\epsilon u(x)}\omega_\ell e^{-\epsilon u(y)}$, $\ell=(x,y)$. Then at every pin
$$V_uS=0,\qquad V_u(D_FS)=-D_{F^u}S,\qquad F^u_\ell=[u(x),F_\ell]=2\,u(x)\times F_\ell\quad(x\text{ the initial site of }\ell).$$
The current $D_FS$ is rotated by the gauge direction with the factor 2 of the template, for every local $u$.
Proof. $S(\omega^g)=S(\omega)$ for every gauge transformation $g$ of the pinned sites: absorb $g$ into the free links at those sites. So $V_uS\equiv0$, and $V_u(D_FS)=[V_u,D_F]S$. On the link $\ell$, $V_u$ is the left velocity $a(\omega)=u(x)-\operatorname{Ad}_{\omega_\ell}u(y)$ and $D_F$ the constant left velocity $F_\ell$. For left-velocity fields $a,b$ on a group the commutator is the left-velocity field $(a\cdot\nabla)b-(b\cdot\nabla)a-[a,b]$. Here $(a\cdot\nabla)F=0$, $(F\cdot\nabla)a=-[F_\ell,\operatorname{Ad}_{\omega_\ell}u(y)]$, and the sum is $-[u(x),F_\ell]$. Different links do not mix because $F$ is constant. For imaginary quaternions $[u,v]=2u\times v$. $\square$

**What the audit shows.** The algebraic heart of the template (S5, S6) has a four-dimensional form. The geometric steps do not: in the spin model a twist is a rotation, a rotation with constant angle is a symmetry of every cell, and a rotation that vanishes on the boundary is a change of variables; these three facts give S2, S3, S7 and S8. In the gauge slab the group that acts on a slice is the gauge group and has no response at all, and the twist that has a response is not a symmetry direction at any interior slice. For the two transcriptions examined here the template's induction "pin-uniform ceiling in, smaller pin-uniform ceiling out" is not available:
- one-wall class $\mathcal C_{\rm pin}$: S4 fails (zero conditional current; factor $s'$; sharp by Theorem 5). PROVED.
- shared twist with two rough pins: S2, S3, S8 fail by the commutator term of Lemma 8. The identity is PROVED; that no other frame removes the term is ARGUED (row 2218 §6: the lowest eigenvalue of the adjoint covariant Laplacian of a slice is of order $1/\beta$ per site).
This is a K3 statement for these two transcriptions. It is not a proof that no class exists: a class in which the twist of a rough interface is defined with its own transversality built in is not excluded.

## 5. What is left of the short step: the window, and the first unproved step

**5.1 The equivalent form of the step (PROVED equivalence).** Put $q_d:=\frac ndH(d,n;\beta)=\langle k^2\rangle_d$, the variance of the wall charge (Theorem 2), and $q_d(z):=\frac nd H_z(d,n;\beta)$. By (3.6) of row 2078, $q_{s'd}=\mathbb E_P\,q_d(z)$. So for a homogeneous member the inequality of item 2 is
$$\mathbb E_P\,q_d(z)\ \le\ \frac1{s'}\,q_d(\mathbf 1)\,\Big(1-c\min\big(1,\tfrac1{H(d)}\big)\Big).\tag{S}$$
The factor $1/s'$ is the classical series law: the twist is shared among $s'$ layers. It is not produced by a pin-uniform bound. It is produced by the cut law $P$: typical cuts have a pinned charge variance $s'$ times smaller than the flat pin has (in SU(2) through the wall-rotation average inside $u_d(z)$, row 2218 §1). The decrement asked for is a further definite fraction. In capacitor language (Remark 3) the claim is that the dielectric constant measured at plate separation $s'd$ is smaller, by a definite fraction, than at separation $d$: quantitative anti-screening at order-one coupling.

**5.2 Why the window has a floor (ARGUED, beyond Corollary 6).** At fixed $(n,\beta)$ the kernel $k_d(\cdot,\cdot)$ is the $d$-th power of the positive time-transfer operator, whose top eigenvector $\psi_0$ is simple. So $F_d(g)/F_d(\mathbf 1)\to\psi_0(A_g)/\psi_0(A_{\mathbf 1})$ as $d\to\infty$, $q_d\to q_\infty(n,\beta):=-\partial_\varphi^2\log\psi_0(A_{e^{\varphi X}})|_0\ge0$, and $H(d,n;\beta)\approx\frac dn\,q_\infty$ for tall slabs: linear growth in $d$. For $\beta\le\beta_1(n)$ the Addendum to Theorem 5 proves $q_d\ge12n^2(\beta/4)^{3n}$ for every $d\ge4$, so the floor is positive there (PROVED), and $q_\infty=16n^2(\beta/4)^{3n}(1+O_n(\beta))$. For larger $\beta$, "$q_\infty>0$" is ARGUED. The step (S) fails as soon as $q_d$ is within the factor $s'$ of its floor $q_\infty$. Two regimes (Remark 3):
- discrete regime, $q_d\ll1$, that is $H\ll d/n\le1/s'$: $q_d$ is the Boltzmann weight $e^{-n\,m_1(d)}$ of the lightest state charged under the wall rotation. (S) then asks that $m_1(s'd)-m_1(d)\ge\frac1n\log\frac{s'}{1-c}$. A wall-to-wall flux state has a mass that grows with $d$. The adjoint state bound to the wall (two fundamental fluxes that leave the wall and rejoin, Lemma D) has a mass independent of $d$. Once it is the lightest, (S) fails.
- classical regime, $q_d\gg1$: (S) can fail only if the response of the wall is screened within a length shorter than $d$ at "temperature" $1/n$. At Gaussian order this is the tall-slab effect found by rows 2212 and 2218 ($h_1(D,n)$ increasing for $D\gtrsim0.75n$). It needs $s'd$ comparable to $n$.
The proof of Corollary 6 gives a threshold $\varepsilon_*(s')$ that is astronomically small. I could not compute the true floor in the brief's range. F0b (§7.4) sees the floor at $n=4$ in tall slabs: $q_\infty(4;2.0)\approx0.118$, and $H(16,4;2.0)=0.476(9)>H(8,4;2.0)=0.234(5)$ (guide).
Size of the floor near the continuum (GUESSED, continuum heuristics, no proof): a fundamental flux from wall to wall costs about $\sigma D$ per unit length of the twisted cycle ($\sigma$ the string tension, $D=da$), and the adjoint state bound to the wall costs a mass $m_w$ that does not depend on $D$. The wall is a boundary and not a point source, so $m_w$ should be finite in physical units. Then the floor takes over at $D_*\approx m_w/\sigma$, and with $L=na\ge s'D$ the stiffness there is of the order of $\frac DL(m_wL)^2e^{-m_wL}\le e^{-s'm_w^2/\sigma}$ times a power. That number is fixed in physical units. It is small, but it is not zero and not astronomically small. A window statement along a calibrated trajectory must keep $\varepsilon_0$ above it.

**5.3 Consequences for the route (ARGUED, from the proved formulas).**
1. The short step must be stated with an explicit lower threshold $\varepsilon_0$ (the exit value), never as "multiplicative decay below one". The band lemma P4-1W-BAND, clause 2 (library/gap-p4-band-carbon.md L292), has the right form: it asks only that the stiffness stays below $h_{\rm exit}$. Corollary 6 does not contradict it: in the regime of Theorem 5 both sides of clause 2 are far below $h_{\rm exit}$.
2. The exit does not need a small stiffness at the cube. By Theorem 2, at every height, the weight of the wall states that are not singlets is at most $\frac nd H(d,n;\beta)$. (At $d=n$ this is row 2078 (5.3).)
3. In the discrete regime the exit quantity itself, $1-p_0\approx\frac{3n}{8d}H$, stops falling with the height: it is $p_1\approx e^{-n\,m_1}$, set by the spatial side $n$ alone. More height steps do not help there. A larger $n$ does.
4. Large $s'$ and a wide box ($n\ge A\,s'd$, $A>1$) keep the floor away from the window: the floor of the discrete regime is of the order of $(nm)^2e^{-nm_1}$ at $n\ge As'd$ with $d$ at least a few correlation lengths. A doubling that ends at a cube has no such protection.

**5.4 The other reading, $(d,n)\to(s'd,s'n)$.** Theorem 5 is consistent with it: $H(s'd,s'n;\beta)/H(d,n;\beta)=s'^2(\beta/4)^{3n(s'-1)}(1+o(1))\to0$. Nothing is proved for it at order-one coupling. It is the reading that matches the template, which enlarges every side of a cell (§6, C4). No sewing identity on the record relates $H(d,n)$ to $H(s'd,s'n)$: (3.6) keeps the spatial torus fixed, and a spatial tiling needs cells that are pinned on spatial faces, a class not constructed here.

**5.5 First unproved step, exactly.** *The sharing estimate (S) on a window: there are $s'\ge2$, $A\ge1$, $c>0$ and $0<\varepsilon_0<h_1$ such that for all $d\ge1$, $n\ge As'd$ and $\beta$ with $\varepsilon_0\le H(d,n;\beta)\le h_1$, the cut law $P$ at height $d$ of the slab of height $s'd$ satisfies $\mathbb E_Pu_d(z)\le\frac1{s'}u_d(\mathbf 1)(1-c\min(1,1/H(d,n;\beta)))$.* By Corollary 6, $\varepsilon_0\ge\varepsilon_*(s')>0$ is necessary. Neither a proof nor a counterexample on such a window is given here. The template does not reach (S): by §4 its ceiling-and-variance induction has no form on $\mathcal C_{\rm pin}$ (S4) and no pin-uniform ceiling for the shared twist (S2, S3). The first estimate that a transcription with a shared twist would need is: *a bound, uniform in the two rough pins of a cell, for the transverse part of the cell's response to a twist of its lower pin, that is the commutator term of Lemma 8 minus the variance of the orbital current that cancels it.* In the flat-wall case this is the open local-moment bound of row 2218 (its "first unproved step"); at rough pins not even a Gaussian value is on record.

## 6. Controls C1-C4

This note contains two arguments: the proof of the failure at small stiffness (Theorem 5, Corollary 6), and no proof of a decrement. The controls are applied to the first, and to the requirements on any proof of (S).

**C1, four-dimensional U(1).**
- The refutation fails for U(1), at a named step, and the step is non-Abelian (PROVED, Proposition 7). Lemmas A, B, C hold for U(1). The step that fails is the evaluation in Lemma D: the U-shaped surface gives $\chi_{1/2}(g)^2=1+\chi_1(g)$ in SU(2) and $e^{iq\varphi}e^{-iq\varphi}=1$ in U(1). The input is the fusion $\tfrac12\otimes\tfrac12\ni1$, the representation-theoretic form of the bracket. So the control passes for the refutation: it does not predict a false growth of the U(1) stiffness.
- Theorems 1 and 2 hold for U(1) and say nothing about decay, so they are not in conflict with a massless phase. In U(1) $H=\frac dn\langle k^2\rangle$ with $k$ the electric flux between the plates; a massless photon gives $\langle k^2\rangle\approx\beta_Rn/d$ at every $d$ (ARGUED). That 4D U(1) has a massless phase at weak coupling is RECALLED (Guth 1980; Fröhlich-Spencer 1982), not checked.
- Requirement on a proof of (S): it must fail for U(1). In the audit of §4 the only group-dependent gain step is S6, and its bracket $[u,F]$ vanishes identically for U(1) (Lemma 10). Rows 2204, 2215 and 2218 found the same for their gain terms (CITED). No proof of (S) is proposed here, so no K1 arises.

**C2, three-dimensional O(4) with long-range order.**
- The model is inside the class: it is the member of height one (Theorem 3). Long-range order at large $\beta$ is CITED from Fröhlich-Simon-Spencer, Comm. Math. Phys. 50 (1976) 79-95; I saw only the abstract (it names the classical isotropic Heisenberg models in three or more dimensions) through a web search; that the proof covers O(4) is RECALLED. That long-range order gives $\inf_nH(1,n;\beta)>0$ is ARGUED (standard, not proved here). F0 guide: $H(1,n;\beta)$ at $n=4,6,8$ is $0.860,0.817,0.799$ at $\beta=1.5$; $1.380,1.340,1.323$ at $\beta=2$; $2.394,2.357,2.341$ at $\beta=3$. It converges to a positive limit. At $\beta=1.0$, just above the critical coupling, it is $0.303,0.234,0.205$.
- The refutation does not contradict order at height one: for $d=1$ Theorem 5 gives $H(s',n)/H(1,n)\to0$ at small $\beta$, and it says nothing at large $\beta$.
- Named step for any proof of a decrement. An argument that enlarges only the spatial block at fixed height would give $H(1,\ell n)\le H(1,n)-c\min(H(1,n),1)$ for all $n$, hence $H(1,n;\beta)\to0$, which is false at $\beta\ge1.5$ by the item above. In the template the step that must fail is S10: for a wall of dimension 3 at fixed height the parent's dimensionless stiffness is $\ell$ times the average of the cells' before any gain, so a gain of order $\min(v,1)$ cannot lower it when $v\gg1$.
- The four-dimensional input that separates the two cases: the height is enlarged, and the cut slices between the sub-slabs are integrated. Then the twist is shared among $s'$ layers: $u_{s'd}(\mathbf 1)=\mathbb E_Pu_d(z)$ with $\mathbb E_Pu_d(z)\approx u_d(\mathbf 1)/s'$ classically, which cancels the factor $s'$ of the normalization. At height one with nothing above it there is no cut to integrate. F0 guide for this input: at $\beta=1.5$ the slab of height one is ordered ($H\approx0.80$ at $n=8$) and the slab of height two is not: $H(2,n;1.5)=0.122,0.025,0.008$ at $n=4,6,8$.

**C3, five-dimensional SU(2) at weak coupling (heuristic, as the brief says).**
- Theorems 1, 2 and 5 do not depend on the dimension of the wall (ARGUED: the proofs use one twisted cycle and a transverse lattice; with a wall of dimension $D_w$, $H=\frac d{n^{D_w-2}}\langle k^2\rangle$ and the leading term is $8(D_w-1)\,d\,n\,(\beta/4)^{3n}$). So the failure of the height step at small stiffness is not special to four dimensions. It is also not an input that fails in five dimensions; it holds there too.
- For a proof of (S): at Gaussian order in five dimensions $h_1\approx-0.946+0.615/D$ (CITED, row 2218 §8, guide), so the decrement of a step is of order $1/d$ and summable. (S) on a fixed window is false there if the weak-coupling phase is a Coulomb phase (GUESSED; no theorem on file). The input that must fail is marginality: in $D$ dimensions the dimensionless stiffness of a block of size $d$ is $d^{D-4}H$, and a fluctuation gain of order $\min(v,1)$ in that variable is $d^{4-D}\min(\cdot)$ in $H$. In the template this is S10 together with the band sums of S9.

**C4, two-dimensional O(4).**
- Specialization. With a wall of dimension 2 the slab of height one is the two-dimensional O(4) model (Theorem 3 with one dimension less). OpenAI's short step enlarges the spatial side of a fully pinned cell at this fixed height. The brief's step enlarges the height at a fixed spatial side. The two are different steps; neither specializes to the other.
- Agreement where both speak. On tori, Theorem 5 with a two-dimensional wall and $d=1$ gives $H^{O(4)}(1,n;\beta)=4n(\beta/4)^n(1+O(\beta))$ (ARGUED: same proof, $n$ columns instead of $n^2$, normalization $n^0$). Under $n\to\ell n$ this falls faster than any multiplicative rate. That agrees with OpenAI's $h_{\rm next}\le h-c\min(h,1)$ down to arbitrarily small $h$ (CITED, row 2200 L125).
- Where the brief's form is weaker than the template. The template's multiplicative decay to arbitrarily small values holds because every side of the cell grows. In a fixed box it is false in SU(2) gauge theory (Corollary 6). So the statement of item 2 agrees with OpenAI's short step only in the reading of §5.4, or with a floor $\varepsilon_0\ge\varepsilon_*(s')$.


## 7. F0: Monte Carlo guide

Everything in this section is a guide. A Monte Carlo estimate bounds nothing. The runs were made exactly as fixed in the two plans at the top of this file. §7.5 lists runs that were added later; they are marked.

**7.1 Code and validation.** Code: `cmteg-shortstep-fable/slab.c` (C, quaternion links; one sweep = one heat-bath pass, Kennedy-Pendleton or Creutz, and one over-relaxation pass over all free links; estimator of the F0 plan, averaged over the three wall directions and the two walls; errors from 50 bins). I wrote it for this row. No other model has read it. Its checks are:
- the validation points of the plan, against row 2090's values (another lane, another code; CITED through library/cmte-wilsonsew-fable.md L151, which quotes a batch standard error 0.05 at $\beta=4$ and 0.10 at $\beta=8$ for the difference $H(1)-H(2)$): at $n=4$, $\beta=4$: $H(1)=3.4001(1)$ against $3.398$, $H(2)=3.0411(29)$ against $3.052$; at $\beta=8$: $H(1)=7.4084(2)$ against $7.407$, $H(2)=7.0763(57)$ against $7.083$. The differences $H(1)-H(2)$ are $0.359(3)$ against $0.346(50)$ and $0.332(6)$ against $0.324(100)$. Agreement within the quoted errors.
- reproducibility: the F0 point $(n,d,\beta)=(4,2,4)$ with another seed gave $3.0461(26)$; the two runs differ by $0.0050(39)$.
- the strong-coupling formulas of Theorem 5 (§7.5 items 4 to 6).

**7.2 F0 table.** $H(d,n;\beta)$, standard error in brackets (file `cmteg-shortstep-fable/run_f0.jsonl`).

| beta | n | H(d=1) | H(d=2) | H(d=3) | H(d=4) | H(d=6) |
|---|---|---|---|---|---|---|
| 1.0 | 4 | 0.3025(0.0003) | 0.0008(0.0003) |  | -0.0013(0.0006) |  |
| 1.0 | 6 | 0.2342(0.0004) | -0.0001(0.0005) | 0.0007(0.0010) |  | -0.0013(0.0017) |
| 1.0 | 8 | 0.2052(0.0004) | -0.0007(0.0006) |  | -0.0007(0.0011) |  |
| 1.5 | 4 | 0.8605(0.0002) | 0.1222(0.0007) |  | 0.0046(0.0009) |  |
| 1.5 | 6 | 0.8174(0.0003) | 0.0254(0.0013) | 0.0012(0.0021) |  | 0.0031(0.0044) |
| 1.5 | 8 | 0.7994(0.0003) | 0.0076(0.0014) |  | -0.0019(0.0029) |  |
| 2.0 | 4 | 1.3795(0.0002) | 0.9083(0.0012) |  | 0.3446(0.0024) |  |
| 2.0 | 6 | 1.3397(0.0003) | 0.8284(0.0024) | 0.4432(0.0033) |  | -0.0021(0.0066) |
| 2.0 | 8 | 1.3234(0.0003) | 0.7970(0.0022) |  | 0.0124(0.0052) |  |
| 2.5 | 4 | 1.8885(0.0002) | 1.4810(0.0016) |  | 1.2833(0.0033) |  |
| 2.5 | 6 | 1.8501(0.0003) | 1.4070(0.0027) | 1.1763(0.0052) |  | 0.9274(0.0114) |
| 2.5 | 8 | 1.8348(0.0003) | 1.3789(0.0028) |  | 0.9657(0.0066) |  |
| 3.0 | 4 | 2.3939(0.0001) | 2.0112(0.0018) |  | 1.8941(0.0043) |  |
| 3.0 | 6 | 2.3569(0.0003) | 1.9446(0.0040) | 1.7337(0.0058) |  | 1.5672(0.0117) |
| 3.0 | 8 | 2.3414(0.0003) | 1.9087(0.0044) |  | 1.5552(0.0079) |  |
| 4.0 | 4 | 3.4000(0.0001) | 3.0461(0.0026) |  | 2.9963(0.0055) |  |
| 4.0 | 6 | 3.3637(0.0003) | 2.9728(0.0050) | 2.7829(0.0095) |  | 2.6920(0.0216) |
| 4.0 | 8 | 3.3487(0.0002) | 2.9447(0.0051) |  | 2.6194(0.0117) |  |

**7.3 The fixed comparison.** All 36 pairs have $H(d)\le4$. Verdicts by the reading rule fixed before the run: SATISFIED 30, UNRESOLVED 6, VIOLATED 0.

| n | d | 2d | aspect n/(2d) | beta | H(d) | H(2d) | H(d)-H(2d) | c0*min(H(d),1) | verdict |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 2 | 4 | 1 | 1.0 | 0.0008(0.0003) | -0.0013(0.0006) | 0.0021 | 0.0000 | SATISFIED |
| 4 | 2 | 4 | 1 | 1.5 | 0.1222(0.0007) | 0.0046(0.0009) | 0.1176 | 0.0061 | SATISFIED |
| 4 | 2 | 4 | 1 | 2.0 | 0.9083(0.0012) | 0.3446(0.0024) | 0.5637 | 0.0454 | SATISFIED |
| 4 | 2 | 4 | 1 | 2.5 | 1.4810(0.0016) | 1.2833(0.0033) | 0.1977 | 0.0500 | SATISFIED |
| 4 | 2 | 4 | 1 | 3.0 | 2.0112(0.0018) | 1.8941(0.0043) | 0.1171 | 0.0500 | SATISFIED |
| 4 | 2 | 4 | 1 | 4.0 | 3.0461(0.0026) | 2.9963(0.0055) | 0.0498 | 0.0500 | UNRESOLVED |
| 6 | 3 | 6 | 1 | 1.0 | 0.0007(0.0010) | -0.0013(0.0017) | 0.0020 | 0.0000 | UNRESOLVED |
| 6 | 3 | 6 | 1 | 1.5 | 0.0012(0.0021) | 0.0031(0.0044) | -0.0019 | 0.0001 | UNRESOLVED |
| 6 | 3 | 6 | 1 | 2.0 | 0.4432(0.0033) | -0.0021(0.0066) | 0.4453 | 0.0222 | SATISFIED |
| 6 | 3 | 6 | 1 | 2.5 | 1.1763(0.0052) | 0.9274(0.0114) | 0.2489 | 0.0500 | SATISFIED |
| 6 | 3 | 6 | 1 | 3.0 | 1.7337(0.0058) | 1.5672(0.0117) | 0.1665 | 0.0500 | SATISFIED |
| 6 | 3 | 6 | 1 | 4.0 | 2.7829(0.0095) | 2.6920(0.0216) | 0.0909 | 0.0500 | UNRESOLVED |
| 4 | 1 | 2 | 2 | 1.0 | 0.3025(0.0003) | 0.0008(0.0003) | 0.3017 | 0.0151 | SATISFIED |
| 4 | 1 | 2 | 2 | 1.5 | 0.8605(0.0002) | 0.1222(0.0007) | 0.7383 | 0.0430 | SATISFIED |
| 4 | 1 | 2 | 2 | 2.0 | 1.3795(0.0002) | 0.9083(0.0012) | 0.4712 | 0.0500 | SATISFIED |
| 4 | 1 | 2 | 2 | 2.5 | 1.8885(0.0002) | 1.4810(0.0016) | 0.4075 | 0.0500 | SATISFIED |
| 4 | 1 | 2 | 2 | 3.0 | 2.3939(0.0001) | 2.0112(0.0018) | 0.3827 | 0.0500 | SATISFIED |
| 4 | 1 | 2 | 2 | 4.0 | 3.4000(0.0001) | 3.0461(0.0026) | 0.3539 | 0.0500 | SATISFIED |
| 8 | 2 | 4 | 2 | 1.0 | -0.0007(0.0006) | -0.0007(0.0011) | -0.0001 | 0.0000 | UNRESOLVED |
| 8 | 2 | 4 | 2 | 1.5 | 0.0076(0.0014) | -0.0019(0.0029) | 0.0096 | 0.0004 | UNRESOLVED |
| 8 | 2 | 4 | 2 | 2.0 | 0.7970(0.0022) | 0.0124(0.0052) | 0.7846 | 0.0399 | SATISFIED |
| 8 | 2 | 4 | 2 | 2.5 | 1.3789(0.0028) | 0.9657(0.0066) | 0.4132 | 0.0500 | SATISFIED |
| 8 | 2 | 4 | 2 | 3.0 | 1.9087(0.0044) | 1.5552(0.0079) | 0.3535 | 0.0500 | SATISFIED |
| 8 | 2 | 4 | 2 | 4.0 | 2.9447(0.0051) | 2.6194(0.0117) | 0.3253 | 0.0500 | SATISFIED |
| 6 | 1 | 2 | 3 | 1.0 | 0.2342(0.0004) | -0.0001(0.0005) | 0.2343 | 0.0117 | SATISFIED |
| 6 | 1 | 2 | 3 | 1.5 | 0.8174(0.0003) | 0.0254(0.0013) | 0.7920 | 0.0409 | SATISFIED |
| 6 | 1 | 2 | 3 | 2.0 | 1.3397(0.0003) | 0.8284(0.0024) | 0.5113 | 0.0500 | SATISFIED |
| 6 | 1 | 2 | 3 | 2.5 | 1.8501(0.0003) | 1.4070(0.0027) | 0.4432 | 0.0500 | SATISFIED |
| 6 | 1 | 2 | 3 | 3.0 | 2.3569(0.0003) | 1.9446(0.0040) | 0.4124 | 0.0500 | SATISFIED |
| 6 | 1 | 2 | 3 | 4.0 | 3.3637(0.0003) | 2.9728(0.0050) | 0.3909 | 0.0500 | SATISFIED |
| 8 | 1 | 2 | 4 | 1.0 | 0.2052(0.0004) | -0.0007(0.0006) | 0.2059 | 0.0103 | SATISFIED |
| 8 | 1 | 2 | 4 | 1.5 | 0.7994(0.0003) | 0.0076(0.0014) | 0.7918 | 0.0400 | SATISFIED |
| 8 | 1 | 2 | 4 | 2.0 | 1.3234(0.0003) | 0.7970(0.0022) | 0.5264 | 0.0500 | SATISFIED |
| 8 | 1 | 2 | 4 | 2.5 | 1.8348(0.0003) | 1.3789(0.0028) | 0.4559 | 0.0500 | SATISFIED |
| 8 | 1 | 2 | 4 | 3.0 | 2.3414(0.0003) | 1.9087(0.0044) | 0.4327 | 0.0500 | SATISFIED |
| 8 | 1 | 2 | 4 | 4.0 | 3.3487(0.0002) | 2.9447(0.0051) | 0.4040 | 0.0500 | SATISFIED |

The six unresolved pairs are of two kinds.
- Four have a stiffness at or near the noise level at height $d$ or $2d$: $(3,6)_{n=6}$ at $\beta=1.0,1.5$ and $(2,4)_{n=8}$ at $\beta=1.0,1.5$. They are below any window. They say nothing.
- Two are doublings that end at a cube ($n=2d$) at the largest coupling, $\beta=4$: $(2,4)_{n=4}$ has the decrement $0.0498(61)$ against the required $0.0500$, and $(3,6)_{n=6}$ has $0.091(24)$ against $0.050$.

One of the 30 SATISFIED verdicts is also at the noise level and carries no information: $(2,4)_{n=4}$ at $\beta=1.0$, with $H(2)=0.0008(3)$ and $H(4)=-0.0013(6)$ (the true value is nonnegative by Theorem 2); it passed the rule by 3.1 standard errors.

What the table suggests (guide only, at these sizes).
1. Doublings that end at a cube lose their decrement as the stiffness grows: at $n=4$ the decrement of $(2,4)$ is $0.564,\,0.198,\,0.117,\,0.050$ at $\beta=2,2.5,3,4$ ($H(2)=0.91,1.48,2.01,3.05$); at $n=6$ the decrement of $(3,6)$ is $0.445,\,0.249,\,0.167,\,0.091$. This agrees with the Gaussian-order finding that a doubling that ends at a cube has no decrement (CITED: row 2218 §9, decrement $-0.0044$ at $n=8$ and $n=16$; rows 2212, 2218). So the brief's range "$n\ge s'd$" with equality allowed and $c_0=0.05$ is at its edge already at $H\approx3$, $n=4$. A window statement should require $n\ge As'd$ with $A>1$ (as in §5.5), or a smaller $h_1$.
2. With aspect $n/(2d)\ge2$ every resolved pair with $0.2\le H(d)\le3.4$ has a decrement between $0.21$ and $0.79$, four to sixteen times $c_0$. The smallest are at height one near the critical coupling of the three-dimensional O(4) model ($\beta=1.0$: $0.30,0.23,0.21$ at $n=4,6,8$, there equal to $H(1)$ itself); at $\beta\ge2.5$ the decrements are $0.33$ to $0.46$, of the order of the Gaussian values ($0.307$ for $(1,2)_{n=4}$, CITED library/cmte-wilsonsew-fable.md L151; $g_1\log2=0.257$ for a long doubling).
3. The crossover in the height is sharp. At $\beta=2.0$, $n=8$: $H=1.323,\,0.797,\,0.012$ at $d=1,2,4$. At $\beta=1.5$ the slab of height one is ordered and the slab of height two is not (§6, C2).
4. No pair in the plan sits in the regime of Corollary 6. There the stiffness is far below the noise: at $n=4$ the leading term of Theorem 5 is $256\,(I_2/I_1)^{12}=7\times10^{-4}$ at $\beta=1.5$ and $9\times10^{-6}$ at $\beta=1.0$. F0b (§7.4) looks for the same mechanism at order-one coupling.

**7.4 F0b: tall slabs at $n=4$ (run as fixed).** File `cmteg-shortstep-fable/run_f0b.jsonl`; $d=1,2,4$ from F0. These heights have $n<s'd$; they are outside the brief's range.

| beta | H(d=1) | H(d=2) | H(d=4) | H(d=8) | H(d=16) |
|---|---|---|---|---|---|
| 1.5 | 0.8605(0.0002) | 0.1222(0.0007) | 0.0046(0.0009) | 0.0059(0.0026) | 0.0105(0.0052) |
| 2.0 | 1.3795(0.0002) | 0.9083(0.0012) | 0.3446(0.0024) | 0.2343(0.0050) | 0.4756(0.0089) |
| 2.5 | 1.8885(0.0002) | 1.4810(0.0016) | 1.2833(0.0033) | 1.7838(0.0069) | 3.1088(0.0156) |
| 3.0 | 2.3939(0.0001) | 2.0112(0.0018) | 1.8941(0.0043) | 2.7412(0.0078) | 5.1064(0.0175) |

| beta | q_1 | q_2 | q_4 | q_8 | q_16 |
|---|---|---|---|---|---|
| 1.5 | 3.4421(0.0006) | 0.2445(0.0014) | 0.0046(0.0009) | 0.0029(0.0013) | 0.0026(0.0013) |
| 2.0 | 5.5180(0.0007) | 1.8166(0.0024) | 0.3446(0.0024) | 0.1171(0.0025) | 0.1189(0.0022) |
| 2.5 | 7.5541(0.0007) | 2.9621(0.0032) | 1.2833(0.0033) | 0.8919(0.0035) | 0.7772(0.0039) |
| 3.0 | 9.5755(0.0006) | 4.0224(0.0035) | 1.8941(0.0043) | 1.3706(0.0039) | 1.2766(0.0044) |

| beta | H(2)/H(1) | H(4)/H(2) | H(8)/H(4) | H(16)/H(8) | (H(16)/H(8)-2)/se | (H(8)/H(4)-1)/se | verdict |
|---|---|---|---|---|---|---|---|
| 1.5 | 0.142(0.001) | 0.038(0.008) | 1.270(0.627) | 1.784(1.196) | -0.2 | +0.4 | not seen |
| 2.0 | 0.658(0.001) | 0.379(0.003) | 0.680(0.015) | 2.030(0.058) | +0.5 | -20.9 | not seen |
| 2.5 | 0.784(0.001) | 0.867(0.002) | 1.390(0.006) | 1.743(0.011) | -23.3 | +60.4 | not seen |
| 3.0 | 0.840(0.001) | 0.942(0.002) | 1.447(0.005) | 1.863(0.008) | -16.5 | +84.9 | not seen |

Here $q_d=\frac ndH(d,n;\beta)$ is the variance of the wall charge (Theorem 2).

Verdict by the rule fixed before the run: "saturation seen" at none of the four couplings. The rule asked for two things at once, and each coupling met at most one of them. I report that verdict as it is. The following reading was made after the numbers were seen.
- $\beta=2.0$: $q_8=0.1171(25)$ and $q_{16}=0.1189(22)$ agree. The charge variance has stopped falling, $H(16)/H(8)=2.03(6)$, and $H(16)=0.476(9)>H(8)=0.234(5)$. The second condition failed because $q$ still fell by a factor 2.9 from $d=4$ to $d=8$.
- $\beta=2.5$ and $3.0$: the stiffness rises with the height from $d=4$ on: $1.283\to1.784\to3.109$ and $1.894\to2.741\to5.106$. The ratios $1.39,1.74$ and $1.45,1.86$ are below 2 because $q$ still falls slowly ($0.892\to0.777$, $1.371\to1.277$).
- $\beta=1.5$: at the noise level. $q_8=0.0029(13)$, $q_{16}=0.0026(13)$; the leading term of Theorem 5 is $7\times10^{-4}$.

So at $n=4$ the map $d\mapsto H(d,4;\beta)$ is not monotone at order-one coupling: it has a minimum near $d=4$ ($\beta\ge2.5$) or $d=8$ ($\beta=2.0$) and then grows linearly, as §5.2 argues. At $\beta=2.0$ the floor of the charge variance is $q_\infty(4;2.0)\approx0.118$, about ten times the leading strong-coupling term $256(I_2/I_1)^{12}=0.011$ (no surprise: $\beta=2$ is not small). In stiffness units the floor is $H\approx0.03\,d$ at $n=4$, $\beta=2.0$: not an astronomically small number. The dependence of $q_\infty$ on $n$ was not measured (expected: $n^2e^{-nm}$ with $m$ the mass of the adjoint state bound to the wall; GUESSED). Whether a floor of this kind enters the brief's range $n\ge s'd$ at some coupling is not decided by these runs: every F0 pair in that range passed.

**7.5 Guide checks of §3 (added after the two plans; not part of F0 or F0b).** Files in `cmteg-shortstep-fable/`: `lemmaC_enum.py`, `lemmaD_tensor.py`, `lemmaD_haar.py`, `lemmaD_haar_rerun.py`, `run_checks.sh`, `run_checks2.sh`, `run_checks3.sh`, `run_checks.jsonl`. All are finite examples or floating-point computations. None is a proof step. $u:=I_2(\beta)/I_1(\beta)=\frac\beta4(1+O(\beta^2))$.

1. Lemma C by enumeration. On the cross-section with side $m$ and height $d$ the script lists every set of at most three links that contains a link from the twisted wall and leaves no interior site with exactly one link. Output: $(m,d)=(3,3)$: 18 U's and 9 columns; $(3,4)$: 18 U's; $(4,4)$: 32 U's; $(3,5)$: 18 U's; no set of size one or two for $d\ge3$. This agrees with Lemma C and with the count $2n^2$.
2. Lemma D by exact contraction (`lemmaD_tensor.py`). Every link of the U-channel occurs in exactly two traces, so each link integral is a second moment, and the quaternion group $Q_8$ reproduces the second moments of Haar measure on SU(2). The script builds each link tensor as the average over $Q_8$ and contracts the network. For $n=3,4$, five angles and three axes the result equals $2^{-3n}\chi_{1/2}(g)^2$ with difference $0.0$ in double precision (the tensors are dyadic). A wrong candidate, $2^{-3n}\chi_1(g)$, differs by $2^{-9}$ at $n=3$. This check shares with the hand proof only the list of the $3n$ traces.
3. Lemma D by Haar sampling at $n=3$ (15 Haar variables, $4\times10^7$ samples per angle): $\varphi=0$: $0.007750(170)$ against $0.007812$; $\pi/3$: $0.001931(137)$ against $0.001953$; $2.0$: $0.001414(148)$ against $0.001353$; $\pi/2$: $0.000378(145)$ against $0$, which is 2.6 standard errors off. A rerun with another seed and $8\times10^7$ samples gave $0.000149(96)$ at $\pi/2$ (1.6 standard errors, same sign) and $0.007810(108)$ at $0$. The two runs together are 2.7 standard errors from zero at $\pi/2$. Sampling does not settle this point. The exact contraction of item 2 gives $0$ there. I read the sampling result as a fluctuation; the reader may weigh it otherwise.
4. Height one, where the series is easy. Theorem 5 gives $H(1,4;\beta)=16u^4(1+O(\beta))$. The next term is $24u^2$ (ARGUED: 384 loops of length 6 that wind once, counted by hand). Monte Carlo: $\beta=0.25$: $2.67(6)\times10^{-4}$ against $2.42\times10^{-4}$ (leading) and $2.64\times10^{-4}$ (two terms). $\beta=0.5$: $5.857(22)\times10^{-3}$ against $3.75\times10^{-3}$ and $5.13\times10^{-3}$; the remaining 14 percent has the size of a $u^4$ term with a coefficient near 600, which is 0.9 percent at $\beta=0.25$.
5. The U-channel, end to end ($n=3$, $d=4$, leading term $192u^9$). $\beta=1.0$: Monte Carlo $5.87(74)\times10^{-4}$ ($2\times10^7$ sweeps) against $5.11\times10^{-4}$: ratio $1.15(14)$. $\beta=1.5$: $0.03596(43)$ against $0.01300$: ratio $2.77$; $\beta=1.5$ is not small and the corrections were not computed. The wall-to-wall term alone (the only one that U(1) has) would be $48u^{12}=1.8\times10^{-6}$ at $\beta=1.0$.
6. Linear growth in the height (Addendum (b); $n=3$, $\beta=1.5$, $4\times10^6$ sweeps each): $H(8)=0.06972(76)$, $H(4)=0.03596(43)$, ratio $1.939(31)$, two standard errors below 2. $H(8)>H(4)$ by 39 standard errors. Whether $\beta=1.5$ is below $\beta_1(3)$ is not known, so this is a guide that the growth extends to that coupling.

## 8. Verification record and limits

**Who checked what.** One lane wrote this note (Claude Fable 5.2, laptop subagent). No other model and no person has read it. Nothing here is CHECKED in the sense of the label. Every "PROVED" means: a complete proof is written above and I re-read it once after writing.

**Lean.** No Lean job was run and the folder for this row on the Mac mini was not created. No proof step in this note is a finite computation: Theorems 1, 2, 5, the Addendum, Corollary 6, Proposition 7 and Lemmas 8-10 are written arguments. The finite computations (§7.5 items 1 and 2) are guides to hand proofs. If a checker wants Lemma C or the Lemma D integral in the kernel at a fixed small $n$, both are finite: Lemma C is an enumeration of link sets, and the Lemma D integral is a contraction of dyadic tensors (denominators are powers of 2, so it clears to integers).

**Errors found and fixed during the run.**
1. Normalization of the character coefficients. I first wrote $b_j=\frac2\beta I_{2j+1}(\beta)$, which gave $(\beta/8)$ per plaquette in Theorem 5. A comparison with the single-bond expectation $I_2/I_1$ of the O(4) model and with the height-one Monte Carlo exposed it. Correct: $b_j=\frac{2(2j+1)}\beta I_{2j+1}(\beta)$ and $(\beta/4)$. §7.5 items 4 and 5 test the corrected constants. The ratio statements (Corollary 6) never depended on this constant.
2. Remark 4 of Theorem 2 first claimed a product form for the coefficients at a pin with holonomy. It is now the general double expansion.
3. Lemma 10 first had a sign slip and a needless restriction to flat walls. It was recomputed from the commutator of left-velocity fields.
4. Lemma C, case (iii), first said that the cross-section graph is bipartite. That is false for odd $n$ (at $n=3$ a level has cycles of length 3). The bound "at least 4 links" still holds and the lemma is unchanged. Found on re-reading.

**What a checker should attack first.**
- Theorem 2: the operator $T=W^{1/2}K_0PW^{1/2}$, its positivity, the use of Mercer's theorem, and the decomposition under the wall rotation. The conclusion $a_j\ge0$ carries the charge formula and the reading of §5.
- Theorem 5: the uniformity in the pin of the tail bound, and Lemma C. The Addendum then rests on the uniformity in the pin at height 4 only.
- §4: the audit is relative to row 2200's reading of the template. I did not open OpenAI's preprints.

**What is not established.**
- No decrement of $H$ at any height $d\ge2$ at order-one coupling. The window statement of §5.5 is open in both directions.
- The threshold $\varepsilon_*(s')$ of Corollary 6 is not computed. The value from the proof is astronomically small. The size of the true floor in the brief's range $n\ge s'd$ is GUESSED (§5.2).
- The K3 statement of §4 covers two transcriptions. It is not a statement about every class.
- For $\beta>\beta_1(n)$: the limit $q_\infty>0$ is ARGUED. That long-range order gives $\inf_nH(1,n;\beta)>0$ is ARGUED.
- CITED without reading the source: Fröhlich-Simon-Spencer 1976 (abstract only, through a web search; that it covers O(4) is RECALLED); the massless phase of four-dimensional U(1) (RECALLED); OpenAI's template (through row 2200); rows 2204, 2210, 2212, 2213, 2215, 2219 (row text only). Row 2078's sewing identity and row 2218's lemmas were read in the library files.
- The Monte Carlo code was validated only as §7.1 and §7.5 say. A Monte Carlo estimate bounds nothing; agreement at the computed sizes shows nothing beyond them.
- C3 is heuristic, as the brief says.

**Files.** Note: this file. Scripts and data: the folder `cmteg-shortstep-fable/` next to it (`slab.c`, `run_f0.sh`, `run_f0.jsonl`, `run_f0_validation.jsonl`, `run_f0b.jsonl`, `analyze_f0.py`, `analyze_f0b.py`, and the files of §7.5). Nothing was committed, pushed or posted. No repository was edited.

RESULT: PROVED: the class $\mathcal C_{\rm pin}$ (one-wall slabs with an arbitrary far pin) contains the homogeneous Wilson slabs and is closed under the height step; $H(d,n;\beta)=\frac dn\times$(variance of the wall-rotation charge)$\ \ge0$ with nonnegative character coefficients; $H_z(d,n;\beta)=16\,d\,n\,(\beta/4)^{3n}(1+O_n(\beta))$ uniformly in pins and in heights $d\ge4$, so $H(s'd,n;\beta)/H(d,n;\beta)\to s'$ as $\beta\downarrow0$ and the inequality of item 2 is false for every $s'\ge2$, every $c>0$ and every $\varepsilon_0$ below a positive threshold $\varepsilon_*(s')$, in every class that contains the homogeneous Wilson slabs (counterexample: homogeneous slab, $d=4$, $n=4s'$, small $\beta$); the mechanism is non-Abelian (U(1): the same ratio tends to 0). FAILED: no decrement at order-one stiffness is proved; item 2 with some $\varepsilon_0\ge\varepsilon_*(s')$ is neither proved nor refuted; the two-dimensional template's induction has no form for the two transcriptions examined (one-wall class: zero conditional current and a factor $s'$; shared twist: the constant twist of a slice is not a symmetry), which is K3 for those two only; F0 (guide) found 30 of 36 fixed pairs satisfied with $c_0=0.05$, none violated, 6 unresolved. FIRST UNPROVED STEP: the sharing estimate (S) of §5.5, $\mathbb E_Pu_d(z)\le\frac1{s'}u_d(\mathbf 1)\,(1-c\min(1,1/H(d,n;\beta)))$ for $\varepsilon_0\le H(d,n;\beta)\le h_1$ and $n\ge As'd$.
