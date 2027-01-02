# FINISH row 2205: signed singlet recoupling at one cell junction (Claude Fable 5.2, laptop subagent)

Author only. Nobody has checked this note. Labels: PROVED (complete written proof here), CHECKED (by whom), ARGUED, GUESSED, CITED (file and line). Floating-point numbers are guides and are never proof steps.

Files (all in `<tmp>):
`exact_quaternion.py` (+ `.log`, 40 exact checks, all pass), `numerics.py` (+ `.log`), `direct_column.py` (+ `.log`), `extra.log`, `Junction2205.lean` (21 theorems; compiled on the Mac mini in `~/lean-replay/r2205/`, output in section 9).

## 0. Verdict in five lines

1. The signed sum over singlet couplings at a junction is the exact Haar projector. In every junction computed here it produces no cancellation in reflection-symmetric amplitudes. The second singlet adds a positive term. (PROVED for the stated geometries.)
2. A signed gain exists only against bad absolute forms: factor 3/7, 3/13 (worst case 1/3) against the pairing (strand) form of four fundamental lines; factor about $(1-r_1)/(1+r_1)$ per cell in the extra-singlet channel against a cap-spin-by-cap-spin form. 4D U(1) has ratio 1 in all of them, and has no extra singlet. (PROVED exact ratios; Lean for the arithmetic.)
3. After the gain, the extra-singlet junction is still larger than the product of two path amplitudes: $B_x/A^2 = 1.85$ at $\beta=2$ (1.11 at 0.8, 2.55 at 2.5). The inequality "junction $\le$ product of paths" is refuted. (Floating point, two derivations agree to 10 digits; PROVED part: $\mu_0\ge r^4(1-r_1)$; the leading-order comparison with $\lambda_1$ is ARGUED from $r_1<r^2$.)
4. The path-and-junction sum with exact signed amplitudes, in the tube-tree family of section 6, has test value $\Theta(\beta)=r^4(\sqrt3+\sqrt{12\kappa})^2$, $\kappa=1+3r_1$. $\Theta(2)>1$ (Lean). The second singlet is what moves it above 1: with $\kappa=1$ the value is $27r^4<1$ at $\beta=2$ (Lean). Threshold $\beta_*\approx1.90$ ($r_*\approx0.416$). U(1) with the same estimate: threshold $\beta'_*\approx0.96$ ($t_*\approx0.432$), just below its bulk transition near 1.011. SU(2) is not better than U(1) in this estimate; it is slightly worse. (Model sum: ARGUED. Each amplitude: PROVED.)
5. First test of the conjecture: NEGATIVE in the tested form. Avoiding the absolute-value loss at one junction gains a bounded constant against some absolute forms and nothing against the orthonormal channel form. It does not make the sum decrease. No finite-collar statement built from these amplitudes can be an exit: the fourth twin of row 1948 shares all of them, and the twin of row 1953 (b) passes the truncated test. The objection on file stands for this form of the expansion.

## 1. Setting, stand-in, and what I chose

**Stand-in (task 3).** The effective action at the crossover scale is not known. I use the bare SU(2) Wilson weight $w(U)=e^{(\beta/2)\operatorname{tr}U}$ with $\beta=2$ as the main value (table for $0.8\le\beta\le4$). Cells have side one. Write $f=w/c_0$, $c_0=2I_1(\beta)/\beta$, so that
$$f=\sum_{j}d_j r_j\chi_j,\qquad d_j=2j+1,\qquad r_j=I_{2j+1}(\beta)/I_1(\beta),\qquad r:=r_{1/2},\quad r_1=I_3/I_1 .$$
For U(1): $f=\sum_n t_n e^{in\theta}$, $t_n=I_n(\beta)/I_0(\beta)$.

At $\beta=2$: $0.433127<r<0.433128$ and $0.133745<r_1<0.133746$ (PROVED; series $I_\nu(2)=\sum_k 1/(k!(k+\nu)!)$, tail bound by hand, arithmetic in Lean: `r_lo`, `r_hi`, `r1_lo`, `r1_hi`). A second route (class-angle quadrature, no Bessel functions) gives the same 12 digits (`numerics.log`).

**Geometry.** Coordinates $x_0,\dots,x_3$. Cell $C_1=[0,1]^4$. Faces of a cell are unit 3-cubes. $F^\mp=\{x_0=0\},\{x_0=1\}$ are opposite faces. A unit cell has no interior link. Its 24 plaquettes are 6 in $F^-$, 6 in $F^+$ and 12 "time-like" ones. The 12 time-like plaquettes are exactly the plaquettes of the six other faces that are not in $F^\pm$.

**Collar.** I use finite collars with free boundary outside them: (i) the bare cell (the 12 time-like plaquettes, "electric step"); (ii) a column of 3-cubes over one plaquette with its cap plaquettes; (iii) two such columns joined along a shared edge or a shared vertex. **I do not bound the replacement error against the two-box Wilson exterior law.** Section 8 shows why no statement of this finite-collar type can be an exit, whatever that error is.

**Carriers.** Adjacent faces of a unit cell share a square, so "which face a loop is on" is not well defined at side one. I therefore use plaquette loops as carriers: a spin-$j$ loop on a plaquette $p\subset F^-$, arriving on $p+e_0\subset F^+$. This keeps the truncation "spin 0, 1/2, 1" of the proposal.

**What "signed" and "absolute" mean here.** Signed: the Haar integral over the glued links is done exactly (all singlet couplings summed with their signs). Absolute: the same integral is first written as a sum over terms in a named basis, and each term is replaced by its absolute value. I use four bases: (a) pointwise $|\cdot|$ of the boundary functions; (b) orthonormal recoupling channels (spin-network / conjugation sectors), with the cap spin as an extra label; (c) the Mandelstam loop basis; (d) pairings (strands) with Weingarten weights. The answer depends on the basis. That dependence is the main structural finding.

## 2. Two lemmas used throughout

**Lemma 1 (electric step). PROVED.** Let $\Gamma$ be a finite graph (one time slice). Put
$K_E(U,U')=\int\prod_x dg_x\prod_{\ell=(x\to y)}f(U_\ell\,g_y\,U'^{-1}_\ell g_x^{-1})$.
On gauge-invariant functions whose dependence on each link $\ell$ lies in the spin-$j_\ell$ block, $K_E$ acts as the scalar $\prod_\ell r_{j_\ell}$.
*Proof.* $\int d_j\chi_j(UV^{-1})D^k_{mn}(V)dV=\delta_{jk}D^k_{mn}(U)$, so the product of one-link convolutions $K_0$ multiplies by $\prod r_{j_\ell}$. $K_E$ is $K_0$ followed by gauge averaging, and gauge transformations preserve each block. $\square$
*Direct quaternion form (second derivation, `exact_quaternion.py` T1, exact).* With $r=\int f(W)w_0\,dW$ and $r_1=\int f(W)(4w_0^2-1)/3\,dW$, and only the moments $E v_0^2=1/4$, $E v_0^4=1/8$, $E v_0^2v_1^2=1/24$ on $S^3$:
$\int f(UV^{-1})v_i\,dV=r\,u_i$ and $\int f(UV^{-1})v_iv_j\,dV=\delta_{ij}/4+r_1(u_iu_j-\delta_{ij}/4)$.

**Lemma 2 (positivity). PROVED.** $r_j>0$, so $K_E\ge0$. With $M=\prod_{p}f(U_p)>0$ over the plaquettes of the slice, the cell operator $T=M^{1/2}K_EM^{1/2}$ is positive. If orthogonal subspaces $\mathcal H_c$ (channels) are each invariant under $T$, then for every $\psi=\sum_c\psi_c$ and $n\ge1$: $\langle\psi,T^n\psi\rangle=\sum_c\langle\psi_c,T^n\psi_c\rangle$ with every term $\ge0$. So in a reflection-symmetric amplitude the signed sum over channels equals the channelwise absolute sum, and it is at least the contribution of any one channel. Cancellation between channels can occur only in off-diagonal amplitudes $\langle\phi,T^n\psi\rangle$, and Cauchy-Schwarz bounds those by the diagonal ones. $\square$

Lemma 2 needs only a positive transfer operator and a symmetry that splits the channels. It transfers to any reflection-positive gauge-invariant blocked action. The numbers below do not transfer.

## 3. Quantity A (one cell, two opposite faces)

**Definition.** $A_j:=\langle\chi_j(U_p),K_E\,\chi_j(U_{p})\rangle$: a spin-$j$ loop on $p\subset F^-$ arrives on the parallel plaquette of $F^+$; the 8 time-like links and the 12 time-like plaquettes of the cell are integrated; free boundary.

**Result. PROVED, two ways.** $A_j=r_j^4$. Character side: Lemma 1 (four links at spin $j$). Quaternion side: $\chi_{1/2}(U_p)$ is linear in each of its four link quaternions; each one-link convolution multiplies by $r$ (T1). The amplitude is connected, since $\langle\chi_j\rangle=0$ in this collar.
Moreover $\|K_E\|$ on the orthogonal complement of the constants equals $r^4$ on any slice graph of girth 4: a nontrivial gauge-invariant labelling has no vertex with exactly one nonzero spin, so it contains a cycle, of length at least 4, and $r_j\le r$ (CITED, standard: $I_{\nu+1}<I_\nu$).

| $\beta$ | 0.8 | 1.0 | 1.5 | 2.0 | 2.2 | 2.5 |
|---|---|---|---|---|---|---|
| $r$ | 0.194871 | 0.240194 | 0.344144 | 0.433127 | 0.464479 | 0.507195 |
| $r_1$ | 0.025644 | 0.039225 | 0.082283 | 0.133745 | 0.155493 | 0.188488 |
| $A=r^4$ | 0.001442 | 0.003328 | 0.014027 | 0.035194 | 0.046544 | 0.066176 |
| $A_{\rm cap}=\lambda_1/\lambda_0$ | 0.001333 | 0.002948 | 0.010720 | 0.021912 | 0.026296 | 0.031888 |

$A_{\rm cap}$ is the connected amplitude per cell of the column with its cap plaquettes: $D=f^{1/2}C_4f^{1/2}$ on class functions, $C_4$ = fourfold convolution with $f$ (row 2103 uses the same $D$; CITED `library/gap-newmech2-astra62.md` line 29). Floating point. Two derivations agree to 10 digits (`direct_column.log`): (i) character basis, $C_4=\operatorname{diag}(r_j^4)$, cap matrix by fusion; (ii) direct integration on $S^3$ with the Funk-Hecke kernel $K_L(\theta,\theta')=\tfrac12\int_{-1}^1f(\cos\theta\cos\theta'+\sin\theta\sin\theta' c)P_L(c)\,dc$ and no characters. At $\beta=2$: $\lambda_0=1.0270682469$, $\lambda_1=0.0225050074$.

**Signed against absolute for A.** A path has two-valent gluings only. There is one singlet ($j\otimes j\to0$). Forms (b), (c), (d) equal the signed value. Ratio 1, for SU(2) and for U(1). Form (a) (pointwise absolute value before gluing) is not a junction effect: each loop is Haar distributed in this collar and $E|\chi_{1/2}|=8/(3\pi)$, so the absolute amplitude tends to $(8/3\pi)^2\approx0.72$ as the length $n$ grows, while the signed one is $r^{4n}$. U(1) shares this ($E|\cos\theta|=2/\pi$).

## 4. Quantity B (two joined cells, the junction)

Cells $C_1=[0,1]^4$ and $C_2=[0,1]\times[1,2]\times[0,1]^2$ share the face $G=\{x_1=1\}$. $P$ is the (1,2)-plaquette of the bottom face of $C_1$ at $x_3=0$. I use three junctions. My reading of "three faces": the amplitude runs through the $P$-column in $C_1$, the $Q$-column in $C_2$, and the common face $G$, which holds the shared link or plaquette where the second singlet lives. $B_Y$ is a literal three-loop amplitude.

### 4.1 $B_e$: columns that share an edge (second singlet = spin 1 on the shared time-like plaquette in $G$)

$Q$ = the (1,2)-plaquette of the bottom face of $C_2$ at $x_3=0$. $P$ and $Q$ share the edge $e\subset G$. The time-like plaquette over $e$ lies in $G$. Seven time-like plaquettes. Write $A=\alpha e$, $B=e^{-1}\beta$ for the two holonomies; they are independent Haar variables.

**PROVED, two ways.**
- Character side: $\chi(A)\chi(B)=\tfrac12|0\rangle+\tfrac{\sqrt3}{2}|1\rangle$, where $|k\rangle$ is the normalised spin network with spin $k$ on $e$; $|0\rangle=\chi(AB)$ is the rim loop. Lemma 1 gives eigenvalues $r^6$ and $r^6r_1$.
- Quaternion side (T2, T3, exact): the degree-(1,1) invariants are spanned by $a_0b_0$ and $\vec a\cdot\vec b$; $E(a_0b_0)^2=1/16$, $E(\vec a\cdot\vec b)^2=3/16$; and the one-link step on $e$ is $K_0[\operatorname{tr}(Xe)\operatorname{tr}(e^{-1}Y)]=r_1\operatorname{tr}(Xe)\operatorname{tr}(e^{-1}Y)+\tfrac{1-r_1}{2}\operatorname{tr}(XY)$. Hence $K_E[\chi(A)\chi(B)]=r^6\big[r_1\chi(A)\chi(B)+\tfrac{1-r_1}{2}\chi(AB)\big]$.

$$B_e:=\langle\chi(A)\chi(B),K_E\,\chi(A)\chi(B)\rangle=\underbrace{\tfrac14r^6}_{k=0}+\underbrace{\tfrac34r^6r_1}_{k=1}=\tfrac14r^6(1+3r_1).$$
At $\beta=2$: $0.001651+0.000662=0.002313$. The two unjoined columns give $r^8=0.001239$; the connected part $r^6[(1+3r_1)/4-r^2]$ is positive (Lean `joined_connected_pos`).

Signed against absolute: both channels are positive. Ratio 1 in form (b). In the Mandelstam loop basis, form (c), the twisted loop $\chi(AB^{-1})=\chi(A)\chi(B)-\chi(AB)$ gives a real cancellation:
$\langle\chi(AB^{-1}),K_E\chi(A)\chi(B)\rangle=\tfrac14r^6(3r_1-1)$ (channels $-\tfrac14$ and $+\tfrac34r_1$), ratio $|3r_1-1|/(3r_1+1)=0.427$ at $\beta=2$. This is an off-diagonal amplitude between non-orthogonal loop states ($\langle\chi(AB),\chi(AB^{-1})\rangle=-\tfrac12$, T2). By Lemma 2 it is bounded by the diagonal ones, which have no cancellation.

### 4.2 $B_x$: columns that share only a vertex (the extra singlet $\vec p\cdot\vec q$)

$Q$ = the (1,3)-plaquette of the bottom face of $C_2$ at $x_2=1$. $P\cap Q$ is the vertex $(1,1,0)$; the time-like link over it lies in $G$. This is the geometry of the brief's marker (row 2103 used it: "two squares sharing a vertex carry a second singlet").

**PROVED (structure).** Gauge-invariant functions are functions of $(P,Q)$ invariant under simultaneous conjugation. With caps, $T=D\otimes D$ on these, $D=f^{1/2}C_4f^{1/2}$ on all of $L^2(SU(2))$. $D$ commutes with conjugation. Split $L^2(SU(2))=\bigoplus_L\mathcal H_L\otimes V_L$ by conjugation spin $L$. Then the invariants are $\bigoplus_L\mathcal H_L\otimes\mathcal H_L$, each summand is $T$-invariant, and $T=D_L\otimes D_L$ on it. $L=0$: products of class functions (the product channel). $L=1$: the extra singlet $s=\vec p\cdot\vec q=(\chi(PQ^{-1})-\chi(PQ))/4$ times class functions. $L=2$: the traceless-tensor singlet.
Electric step alone: both singlets of the $(1/2,1/2)$ block have the same eigenvalue $r^8$. The second singlet doubles the trace.
Caps: on the vector part of the spin-1/2 block the cap character $\chi_1$ has the value $-1/3$; on the scalar part $+1$ (T4, exact; this is the sign of $\{\tfrac12\,\tfrac12\,1;\tfrac12\,\tfrac12\,1\}$). So the leading cap factor is $1+3r_1$ in the product channel and $1+3r_1\cdot(-\tfrac13)=1-r_1$ in the extra-singlet channel. **This is the one place where a sign from recoupling enters a junction amplitude.**

**Numbers (floating point, two derivations agree to 10 digits).** $\mu_0$ = top eigenvalue of $D_1$, $\nu_0$ of $D_2$.

| $\beta$ | 0.8 | 1.0 | 1.5 | 2.0 | 2.2 | 2.5 |
|---|---|---|---|---|---|---|
| $A_{\rm cap}^2=(\lambda_1/\lambda_0)^2$ (two paths) | 1.778e-6 | 8.691e-6 | 1.149e-4 | 4.801e-4 | 6.915e-4 | 1.017e-3 |
| $B_x=(\mu_0/\lambda_0)^2$ (extra singlet, signed) | 1.974e-6 | 1.021e-5 | 1.639e-4 | 8.904e-4 | 1.449e-3 | 2.596e-3 |
| $B_x/A_{\rm cap}^2$ | 1.110 | 1.175 | 1.426 | 1.854 | 2.096 | 2.553 |
| $B_x^{\rm abs}$ (each cap spin taken absolutely) | 2.187e-6 | 1.195e-5 | 2.278e-4 | 1.522e-3 | 2.701e-3 | 5.518e-3 |
| signed/absolute $=B_x/B_x^{\rm abs}$ | 0.9025 | 0.8547 | 0.7193 | 0.5851 | 0.5364 | 0.4704 |
| leading form $((1-r_1)/(1+r_1))^2$ | 0.9025 | 0.8547 | 0.7190 | 0.5838 | 0.5342 | 0.4662 |
| $(\nu_0/\lambda_0)^2$ ($L=2$) | 1.7e-13 | 5.0e-12 | 1.6e-9 | 6.3e-8 | 1.9e-7 | 7.3e-7 |

At $\beta=2$: $\mu_0=0.0306463847$, $\mu_0^{\rm abs}=0.04006425$; $(1-r_1)/(1+r_1)\in(0.7640,0.7641)$ (Lean `extra_ratio`).

**What this says.**
- There is a non-abelian signed gain at this junction: 0.585 at $\beta=2$ against the cap-spin absolute form. U(1) has no such channel at all.
- The gain does not help. By Lemma 2 the extra-singlet sector contributes a positive amount to every diagonal amplitude. And $\mu_0>\lambda_1$ at every $\beta$ in the table (floating point): the extra singlet decays more slowly than two independent connected loops. PROVED: $\mu_0\ge r^4(1-r_1)$ (Rayleigh quotient on the first vector state; its cap entry is exactly $1-r_1$ because only cap spins 0 and 1 reach the spin-1/2 block). ARGUED (2 by 2 truncation of the scalar sector): $\lambda_1\lambda_0\approx r^4(1+3r_1)-4r^6$, where $-4r^6$ is the vacuum subtraction, so $\mu_0-\lambda_1\approx4r^4(r^2-r_1)>0$ because $r_1<r^2$ (Turan-type; Lean `turan` at $\beta=2$). The extra singlet needs no vacuum subtraction; that is why it wins. I have no proved upper bound on $\lambda_1$.
- So "junction amplitude $\le$ product of the two path amplitudes" is false. A factorised bound underestimates this junction by 1.85 at $\beta=2$.

**The marker.** $h=1-\tfrac12\operatorname{tr}(PQP^{-1}Q^{-1})=2(|\vec p|^2|\vec q|^2-(\vec p\cdot\vec q)^2)=\tfrac12|PQ-QP|^2$ (T5, exact), $E\,h=3/4$ under Haar. It reads the angle between the two colour axes. It has components in $L=0$ and $L=2$ only. Its U(1)-blind part therefore propagates with $(\nu_0/\lambda_0)^2=6.3\cdot10^{-8}$ per cell at $\beta=2$. The U(1)-blind object that propagates strongly is $s=\vec p\cdot\vec q$ itself ($L=1$), with $B_x$.

### 4.3 $B_Y$: a three-loop junction (pair of pants)

Add $C_3=[1,2]\times[0,1]^3$ above $C_1$. A fundamental tube runs over $P$ from $x_0=0$ to $x_0=2$. At the side plaquette $q$ (plane (0,1), $x_0\in[1,2]$, $x_2=0$, $x_3=0$) a second tube leaves in direction $x_3$. Three loops on three faces: $\{x_0=0\}$, $\{x_0=2\}$, $\{x_3=1\}$. Eleven plaquettes plus $q$.

**PROVED, two ways.** Glue the three pieces along $\partial q$ with holonomy $V$: the main piece (7 plaquettes, three boundary circles, Euler characteristic $-1$), the branch (4 plaquettes, annulus), and the disc $q$ with any spin $k$:
$$B_Y=\tfrac12r^{11}\int\chi(V)^2\sum_kd_kr_k\chi_k(V)\,dV=\tfrac12r^{11}(1+3r_1).$$
Quaternion side (T4): $\int4v_0^2\,(1+3r_1(4v_0^2-1))\,dV=1+3r_1$. The two singlets of the four fundamental lines on $\partial q$ are $k=0$ (smooth pants) and $k=1$ (triplet membrane). Both are positive. At $\beta=2$: $5.03\cdot10^{-5}+2.02\cdot10^{-5}=7.05\cdot10^{-5}$. Signed = absolute in form (b).
More generally (PROVED by the same gluing): for an orientable plaquette surface whose singular links form disjoint closed seams, the amplitude is $\prod d^{\chi}r^{\rm area}$ times a fusion multiplicity $N\ge0$ per seam. Every channel is nonnegative. A second singlet at a seam raises $N$ from 1 to 2.

### 4.4 Four fundamental lines on one link in the pairing (strand) form

This is the form of row 2097's vertex projector. Exact, from $S^3$ moments (T6) and Lean (`gram_weingarten`, `strand_aa`, `strand_ab`, `abs_operator`): the Haar projector on $(\mathbb C^2)^{\otimes4}$ has trace 2; with the two non-crossing pairings $a,b$: $\langle a|a\rangle=4$, $\langle a|b\rangle=\mp2$, Weingarten weights $\tfrac13,\tfrac13,\pm\tfrac16$.
- $\langle a|P|a\rangle$: signed 4, absolute $28/3$, ratio $3/7$.
- $|\langle a|P|b\rangle|$: signed 2, absolute $26/3$, ratio $3/13$.
- As operators: the signed projector has norm 1; the absolute form has eigenvalues 3 and $1/3$. Worst-case loss 3 per four-line link.
U(1): one-dimensional representations, no pairing sum, ratio 1.

## 5. The inequality (task 1) and the ratio (task 4)

**Inequality tested.** For tube trees $\tau$ with $n$ segments through a fixed plaquette, with exact signed amplitudes $a(\tau)$:
$$\textbf{(J)}\qquad\sum_{\tau\ni p_0,\ |\tau|=n}|a(\tau)|\le C\theta^n,\ \theta<1,\qquad\text{in the model of section 6:}\quad\Theta(\beta):=A\big(\sqrt{N_1}+\sqrt{N_J\kappa}\big)^2<1,$$
with path amplitude $A=r^4$, path count $N_1=3$, junction count $N_J=12$, junction factor $\kappa=1+3r_1$ (signed sum of the two singlets). The gain inequality asked for is $\kappa_{\rm signed}<\kappa_{\rm abs}$ by enough to bring $\Theta$ below 1.

**Ratio of signed to absolute amplitudes.**

| junction | form of the absolute value | SU(2) signed/absolute | U(1) |
|---|---|---|---|
| path step $A$ | channels, loops or strands | 1 | 1 |
| $B_e$, $B_Y$ (seam, second singlet = spin-1 sheet) | orthonormal channels | 1 (both channels positive) | 1 |
| $B_e$ off-diagonal | Mandelstam loops | $\lvert3r_1-1\rvert/(3r_1+1)$ = 0.427 at $\beta=2$ | no twisted state |
| $B_x$ (extra singlet $\vec p\cdot\vec q$) | channels with cap spin | 0.585 at $\beta=2$ | channel absent |
| four lines on a link | pairings | 3/7, 3/13; worst case 1/3 | 1 |
| any | pointwise before gluing | decays like $r^4$ per step | same |

## 6. The sum over paths and junctions against length (task 4)

**Family (model, ARGUED).** A tube walk moves a plaquette by one step in a direction normal to its plane: 4 moves, 3 without backtracking; each step adds 4 plaquettes. A branch leaves through one of the 4 side plaquettes of a segment in one of 3 new directions: 12 sites. For a closed tube tree with $n$ segments and $b$ branches the area is $4n+2$ (each branch removes one side plaquette, each end adds a cap), the surface is a sphere, and with the optional triplet membrane at each neck
$$z=4\,r^{4n+2}\,\kappa^{\,b},\qquad\kappa=1+3r_1\quad(\text{PROVED for each embedded tree, by 4.3}).$$
All terms are positive. The rooted generating function obeys $T=A\,(1+3T)(1+12\kappa T)$, which has a finite positive solution iff $\Theta=A(\sqrt3+\sqrt{12\kappa})^2\le1$. The sum over trees of size $n$ grows like $\Theta^n$. The two-point sum decays with length iff $\Theta<1$.
Not controlled: self-avoidance and overlaps (the generating function counts all trees); other surfaces; higher spins; several branches per segment; spin-1 membranes at straight joints (including them replaces $A$ by $A\kappa$ and lowers the threshold to $\beta\approx1.75$).

**Count that the gain must beat.** $(\sqrt3+\sqrt{12\kappa})^2$: 27 at $\kappa=1$ (Lean `count27`), 34.0 at $\beta=2$. Paths alone give $3A$, which is below 1 up to $\beta\approx5.9$. The 12 junction sites per segment carry the count, not the 3 path continuations.

| $\beta$ | 0.8 | 1.0 | 1.5 | 1.8 | 2.0 | 2.2 | 2.5 |
|---|---|---|---|---|---|---|---|
| $3A$ (paths only) | 0.004 | 0.010 | 0.042 | 0.076 | 0.106 | 0.140 | 0.199 |
| $\Theta$ ($\kappa=1+3r_1$, exact signed junction) | 0.041 | 0.097 | 0.440 | 0.838 | 1.197 | 1.635 | 2.435 |
| $g^*$: factor on $\kappa$ needed for $\Theta=1$ | 46.8 | 18.1 | 3.01 | 1.28 | 0.770 | 0.479 | 0.247 |

- **PROVED (Lean `theta_exceeds_one`, with `sigma_sq`):** $\Theta(2)>1$. So in this family the sum of exact signed amplitudes does not decrease with length at $\beta=2$.
- **PROVED (Lean `theta_single_channel_below_one`):** with the second singlet dropped ($\kappa=1$), $27r^4<1$ at $\beta=2$. The signed sum over the two singlets is what moves the test from below 1 to above 1.
- Thresholds (floating point): $\Theta=1$ at $\beta_*=1.896$ ($r_*=0.4158$); with $\kappa=1$ at $2.034$.
- A gain would have to multiply the exact junction factor by $g^*=0.77$ at $\beta=2$, $0.48$ at $2.2$, $0.25$ at $2.5$. The exact signed junction factor is not reduced at all; it is $\kappa>1$. A perfect gain ($\kappa\to0$) would leave $3A<1$, so the junction factor is the whole question in this family, and its sign is fixed by positivity.

**Answer.** With signed recoupling the sum over paths and junctions decreases with length only for $\beta<\beta_*\approx1.9$ in this model. Signed recoupling does not extend that range; the second singlet shortens it from about 2.03.

## 7. Controls (task 5)

**4D compact U(1), same estimate, same hypotheses.** Same tube trees; unit charge; $A=t_1^4$; at a neck the membrane charge is 0 or 2, so $\kappa_{U(1)}=1+t_2$; all terms positive; no extra singlet; $h\equiv0$.

| $\beta'$ | 0.5 | 0.8 | 0.96 | 1.011 | 1.2 | 1.5 | 2.0 |
|---|---|---|---|---|---|---|---|
| $t_1$ | 0.2425 | 0.3711 | 0.4320 | 0.4503 | 0.5128 | 0.5961 | 0.6978 |
| $3A$ | 0.010 | 0.057 | 0.105 | 0.123 | 0.207 | 0.379 | 0.711 |
| $\Theta_{U(1)}$ | 0.095 | 0.537 | 1.003 | 1.190 | 2.046 | 3.869 | 7.662 |

- $\Theta_{U(1)}=1$ at $\beta'_*=0.959$ ($t_*=0.4317$). The bulk transition of 4D compact U(1) is near $\beta'=1.011$ (CITED from memory, numerical literature, not re-read in this run; the massless phase at weak coupling is Guth 1980 and Froehlich-Spencer 1982, with no explicit threshold). The full estimate therefore claims decay only inside the confining phase: no false implication from it.
- The paths-only estimate $3A<1$ holds up to $\beta'=2.45$, well inside the massless phase. **Any estimate that keeps paths and drops or discounts junctions is a false implication.** The junction count is not optional.
- Comparison: SU(2) loses the test at character ratio $r_*=0.416$; U(1) loses it at $t_*=0.432$, next to its real transition. At the ratio of the U(1) transition (SU(2) $\beta=2.11$) the SU(2) value is larger than the U(1) value. At equal ratio 0.433 the second-channel weights are $3r_1=0.401$ for SU(2) and $t_2=0.100$ for U(1). The estimate does not see any property that keeps SU(2) confining where U(1) deconfines. The non-abelian structure makes the junction heavier.

**Spectator product. PROVED (trivial).** For SU(2) times an independent gapless factor, every amplitude between SU(2) loop states is unchanged. A statement about the truncated amplitudes (spins 0, 1/2, 1) therefore holds for the product whenever it holds for SU(2), and cannot imply a gap. An exit statement must bound all boundary amplitudes orthogonal to the vacuum. That statement fails for the product, as required.

**Fourth twin of row 1948 (check 1952).** CITED `library/gap-select-astra62.md` lines 233-250 and 850-861: for every Wilson coupling $b>0$ and degree $d$ there are positive-type weights $w_p$ with first-order coexistence at a fixed transition weight, with $w_p\to e^{bx}$ in $L^r$ ($r<2$), and with the joint link law on each fixed finite set of free faces converging in total variation to the Wilson law. Every quantity in sections 3 to 6 is an expectation of a bounded function under a finite free collar, or a function of $r,r_1$, which are $L^1$-continuous. So (ARGUED, one step from the cited limits) the twin shares $A$, $B_e$, $B_Y$, the finite-length column amplitudes, all ratios, and $\Theta$, to any tolerance, at $b=2$ or at any other coupling. **Hence no open condition on these finite-collar amplitudes can be an exit.** In particular "$\Theta(b)<1$" at $b=1.5$ holds for the twin and for Wilson alike, and the twin has two phases. A valid exit must contain what the twin fails: the full spin tail (the twin stays a fixed distance from Wilson in $L^2$) and uniformity in the exterior law.

**Twin of row 1953 (b) (check 1958).** CITED `library/gap-wpar-astra62.md` lines 25-37, 43, 123-127, 175: the weight is $w_b+e^tw_{Rb}$ ($w_s=e^{-s(1-x)}$), $R\ge2^{512}$, head slope $y\ge R$, $b(t)=y(1+e^t)/(1+Re^t)\in[y/R,y]$, transition near $t_0=\tfrac34\log R$, two Gibbs states. For Wilson at head $y$ the test fails ($r,r_1\to1$, $\Theta\to(\sqrt3+\sqrt{48})^2=75$). For the twin it does not behave the same way. ARGUED (my reading of the cited lines; not checked by anyone): near $t_0$ the soft part has stiffness $b\approx y/R$ and the stiff part has relative Haar mass of order $R^{-3/4}$ on one plaquette, so the twin's $r,r_1$ are those of Wilson at $\beta\approx y/R$ up to $O(R^{-3/4})$. With $y=R$ this is $\beta\approx1$, where $\Theta\approx0.1<1$. **So the truncated test (J) passes for a weight with two coexisting Gibbs states.** The sup-norm closeness to Wilson at head $y$ is closeness of weights normalised at the identity; it does not carry over to normalised expectations. Conclusion: (J), where it holds, is not an exit statement. The requirement that an exit statement fail on the twins is met only by a statement that includes all spins (the stiff part lives in the high spins) and the exterior.

## 8. What the first test decides, and what it does not

**Decided here.**
- Summing singlet couplings before taking absolute values is the exact Haar projector. In diagonal amplitudes it cannot be smaller than one channel (Lemma 2, 4.1, 4.2, 4.3). The absolute-value loss it avoids exists only in non-orthogonal bases (pairings, Mandelstam loops) or when the cap spin is treated as a label in a non-scalar sector. All such losses are bounded constants per junction (at most 3 in the pairing form). They are not exponential in length.
- The second singlet is an additional positive channel. At a shared vertex it is the dominant two-tube channel ($B_x>A_{\rm cap}^2$).
- The smallness in the expansion comes only from the path amplitude $A$, which is a property of the measure inside the collar. The junction supplies none. This is the objection on file ("an expansion between cells can pass a disorder bound on, but cannot create one") in the form tested. It is no longer only ARGUED for these junctions: the positivity half is PROVED here; the insufficiency of finite-collar statements rests on the CITED twin.

**Transfer to a blocked action.** Would transfer: Lemma 2 (needs a positive transfer operator and gauge invariance); the split into conjugation sectors; the group-theory signs ($+1$ and $-1/3$ for $\chi_1$ on the two parts of the spin-1/2 block); the pairing ratios; the fact that seams carry nonnegative fusion multiplicities. Would not transfer: every number that contains $r$, $r_1$, $\lambda$, $\mu$; the tube-tree count (a blocked action has non-plaquette terms and other carriers); the value of $\beta_*$.

**Not decided, not done.**
- No bound on the replacement error between a free collar and the two-box exterior law.
- The full unit-cell operator on the cube graph (all six face plaquettes, all spin networks) was not computed. $B_e$ with caps was not computed.
- Signs that this probe did not sum: non-orientable surfaces (first sign: $\langle\chi(AB),\chi(AB^{-1})\rangle=-\tfrac12$, a projective-plane weight $-2r^{\rm area}$; minimal lattice area not computed), singular vertices where seams meet (6j products beyond the column sectors), and handles (factor $d^{-2}=\tfrac14$ per handle in SU(2), 1 in U(1)). These are the only non-abelian sign or weight differences from U(1) that I found. None sits at a tree junction. GUESSED: they are too high in area to move a count of 27 to 34 per segment at $\beta\approx2$.
- Divergence of a positive polymer sum is not non-decay of correlations. (J) is the sufficient condition the proposal named; its failure does not show that SU(2) has no gap at $\beta=2$.

## 9. Lean receipt (Mac mini, Lean 4.36.0, `~/.elan/bin/lean -j1 -M 4000 Junction2205.lean`, memory free 68 percent before the run; plain `decide`, no `native_decide`, no `sorry`)

```
'R2205.div1' does not depend on any axioms
'R2205.div2' does not depend on any axioms
'R2205.div3' does not depend on any axioms
'R2205.tail1' does not depend on any axioms
'R2205.tail2' does not depend on any axioms
'R2205.tail3' does not depend on any axioms
'R2205.r_lo' does not depend on any axioms
'R2205.r_hi' does not depend on any axioms
'R2205.r1_lo' does not depend on any axioms
'R2205.r1_hi' does not depend on any axioms
'R2205.sigma_sq' does not depend on any axioms
'R2205.theta_exceeds_one' does not depend on any axioms
'R2205.theta_single_channel_below_one' does not depend on any axioms
'R2205.count27' does not depend on any axioms
'R2205.turan' does not depend on any axioms
'R2205.joined_connected_pos' does not depend on any axioms
'R2205.extra_ratio' does not depend on any axioms
'R2205.gram_weingarten' does not depend on any axioms
'R2205.strand_aa' does not depend on any axioms
'R2205.strand_ab' does not depend on any axioms
'R2205.abs_operator' does not depend on any axioms
rc=0
```
Scope of the Lean file: integer arithmetic only. It does not contain the Bessel series, the tail bound, the Haar integrals or the generating function; those are by hand above (the Haar moments are also checked exactly in `exact_quaternion.py`). The eigenvalues $\lambda_0,\lambda_1,\mu_0,\nu_0$ and all thresholds are floating point.

RESULT: PROVED: the exact one-cell amplitude $A_j=r_j^4$ (norm $r^4$ off the vacuum) and three junction amplitudes, each by character expansion and by direct quaternion integration: $B_e=\tfrac14r^6(1+3r_1)$ (channels $\tfrac14r^6$, $\tfrac34r^6r_1$), $B_Y=\tfrac12r^{11}(1+3r_1)$, and the sector form $T=\bigoplus_LD_L\otimes D_L$ for $B_x$ with cap signs $+1$ and $-1/3$; positivity (Lemma 2), so the signed sum over singlet channels never cancels in diagonal amplitudes; exact signed-to-absolute ratios 1 (orthonormal channels), 3/7 and 3/13 (pairings), $(1-r_1)/(1+r_1)$ per cap at leading order in the extra-singlet channel, and 1 for U(1); Lean (21 theorems, no axioms) for the $\beta=2$ enclosures of $r,r_1$, for $\Theta(2)>1$ with the exact junction factor and $27r^4<1$ without the second singlet. FAILED: the first test of the conjecture in this form; signed recoupling gives no gain that makes the path-and-junction sum decrease (threshold $\beta_*\approx1.90$, lowered from about 2.03 by the second singlet), "junction $\le$ product of paths" is false ($B_x/A_{\rm cap}^2=1.85$ at $\beta=2$, floating point), and U(1) runs the same estimate with a threshold at a larger character ratio, next to its own transition. FIRST UNPROVED STEP: a bound on the full vacuum-orthogonal cell amplitude, all spins, uniform in the exterior law, at a cell size where it beats the path-and-junction count; the fourth twin of row 1948 shows that no finite-collar statement of the kind computed here can stand in for it, so that bound is the open disorder input itself and this expansion does not create it.
