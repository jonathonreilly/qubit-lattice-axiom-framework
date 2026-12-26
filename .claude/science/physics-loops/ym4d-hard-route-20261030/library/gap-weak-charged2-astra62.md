# Repo search

**CITED.** FINISH row 1883, lane pin `1f08f2aa1`. Research text, with no audit status. The row-specific prior file was absent. I searched Markdown and TeX on `origin/main` (`8b11ae2bb95e`), `pr/10114` (`f76f6c649cff`), `pr/10133` (`89faef229ff6`), `pr/10134` (`1e70c7211a2c`) and `pr/10141` (`c73ad7b177d9`). Terms included “gap-weak-charged”, “bare Gaussian decrement”, “charged Brillouin”, “one-sided truncation”, “20/81”, “hard ternary”, “quaternion path mean”, “charged determinant sign” and “charged Bloch trace”.

- In PRs 10114 and 10133, the directory `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/` contains two relevant results. `UNIFORM_ONE_LOOP_COUPLING_ASTRA.md`, lines 699–720, reports a Wilson coefficient of $-3/16$ on a finite charged block and $-20/81$ on a neutral $3^4$ block. The latter uses wave density $3/4$. Neither calculation takes the bulk, small-external-momentum limit in this task. Its criteria file repeats the neutral test. The $-20/81$ hits in `ALIGN55.md` and `CODEX_REVIEW_ALIGN.md` concern a seam at depth four.
- In that directory, `CHARGED_DETERMINANT_SIGN_ASTRA.md`, CH1 and CH33–34, obtains a negative coefficient for sufficiently small *soft* penalty $\kappa$. The term in $C_L(\kappa)$ is $-7\log(1/\kappa)/(16\pi^2)$. The hard ternary constraint has no such parameter. The gate `gates/charged-sign-b1979a0173.md` records a partial check. The other broad quadrature hits concern different operators. The exact target names gave no hit on these five refs.
- A method search found `docs/NATIVE_UNIFORM_CUBIC_FLUX_DEFECT_STIFFNESS_NOTE_2026-09-08.md`, lines 491–496, on the five refs. It uses rational trigonometric enclosures for a cubic-flux calculation. A further search for charged Stieltjes or Herglotz matrices, an axial strip, and a strip or pole at $19/8$ gave no hit on the five refs. Pairing “charged”, “Bloch”, “ternary” or “Brillouin” with “cyclotomic”, “Galois orbit” or “field trace” found `docs/C3_BLOCH_ORBIT_IS_THREE_MENU_NOT_UNITAL_M3_BOUNDED_THEOREM_NOTE_2026-08-13.md` on each ref. Lines 14–16 give cyclotomic identities for one order-three orbit on $M_2(\mathbb C)$. The momentum grid here uses order 96.
- PR 10141, `research/ym4d/library/fp1.md`, Lemma 4, identifies the straight and plain flat curvature minima and gives $\|da\|^2\le E_k(a)\le256\|da\|^2$. This supplies a flat comparison. The target also differentiates the constraint. [Prior digest, §12](prior/repo-search-2026-11-08.md)
- A local Lean search for “stencil”, “charged matrix”, “cyclotomic” and “Laurent” found the straight-block checker. Its `su2_one` asserts that the sum belongs to $[-3545983,-3544679]/10^7$ under its `MeshBounds` hypothesis. Its `corner2_passes` is a local test on that earlier symbol. The ternary quaternion saddle and the mesh of this row have different entries. [Earlier Lean source, lines 123–157 and 4379–4392](../lean/floor/FL2bEnclosure.lean)
- In this lane, the bare test is $|b^0-c|\le1/16$ with $c=11\log 3/(3\pi^2)$. Row 1868 gives the full trace (8) and the neutral interval (13). Row 1879 checks $c-1/16-20/81>1/12$. Row 1880 gives the charged integrand, its one-coordinate strip bound, and an external four-point check. Its eight-point integer run stopped before the first node. The registry assigns the cumulative law to C-one-loop and OL-TRANSFER, and nonlinear errors to B3-NONLINEAR. I found no other owner of this bare first step. [Row 1868](gap-weak-gauss-astra62.md) · [Row 1879, F10–11](gap-weak-gauss-astra62-check-opus.md) · [Row 1880](gap-weak-charged-astra62.md) · [Registry](open-registry.md)

**CITED.** Sussman and Alpoge, with Claude and Codex, use an average of logarithms in QC3. RF10 asks for bounded partial sums and decay of successive Gaussian increments. RF12 and RF12c give the form and site determinants and a fixed-depth current cancellation. CA-I cites Bałaban for a finite bound $c_2$ on partial sums. CA-II expressly reserves the value of each increment. CA-III requires stationarity and offset hypotheses for convergence. These statements supply no first-step $1/16$ bound for the quaternion mean. [Outline index](sa-index/README.md) · [Obligations](sa-index/obligations.md) · [QC3](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L7976-L7987) · [RF10–12](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20348-L20412) · [RF12c](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L21306-L21322) · [CA-I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L3901-L3930) · [CA-II](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L27108-L27118) · [CA-III](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L36809-L36860) · [Bałaban record](lit-balaban.md)

A further index search for “Herglotz”, “Stieltjes”, “cyclotomic”, “midpoint rule” and a one-coordinate strip found a midpoint rule for spatial boxes. It fixes a cell and its concentric hull. It does not estimate a momentum integral. [CA-I, 46755–46761](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L46755-L46761)

## Result at this pin

**ARGUED, upper failure in the external integer check.** The full 4D Wilson bare decrement has the outward enclosure $[0.752295,0.796663]$. The upper allowance is $c+1/16\simeq0.47065$. **PROVED by hand.** The charged and full integrals each differ from their 48-point grid by less than $1/625$. Every folded node ran under the guard. The finite node bounds still require a Lean kernel check under the owner rule. Thus the formal bare-link decision remains open. [48-point run record](../ym4d-weak-charged/row1883-midpoint48.txt)

## Work plan

1. Read the goal, finish rules, index entries, earlier certificate and open registry. Identify the unresolved link and its normalization.
2. Test whether a one-sided estimate or a direct lower or upper bound can decide the link. Record each step and the assumptions it uses.
3. Check the decisive inequalities. Use the numeric lock and guard for numerical work. State the trusted base for any formal computation.
4. Trace the result through the row 1860 split, the three requested readings, and both band endpoints.

## Eight-point run

**CITED and checked algebraically.** Write $b^0=b_{\rm n}+b_{\rm ch}$ for the four-dimensional Wilson decrement. The charged pair contributes $b_{\rm ch}=\int f(k)\,dk/(2\pi)^4$ on the coarse Brillouin zone. Here $X=S^{-1}$ is the flat tree inverse on 244 links and four multipliers. For the external wave in direction $e_1$, write the odd vertex as $iB(p,k)$ with $B=A+pD+p^2E+O(p^3)$. The square term in $f$ is the real quadratic coefficient of $\operatorname{tr}[X(k+pe_1)B(p,k)X(k)B(p,k)^*]$ on real momenta. Subtract $\operatorname{Re}\operatorname{tr}(XC)$ for the even vertex and $8/27$ for the two raw lengths. Indeed the log determinant gives the square with positive sign in the decrement. Cosine and sine give two opposite shifts with weight one half. Translation in $k$ and cyclicity identify their integrals. The two charged colours supply the whole complex trace. Row 1868 justifies the current cancellation and plane-wave lift in this order of limits. $Q_N$ denotes the tensor midpoint average with $N$ points per axis. [Full trace (8) and lift](gap-weak-gauss-astra62.md) · [Vertices, normalization and folding](gap-weak-charged-astra62.md)

**ARGUED, exact finite check awaiting Lean.** The sparse checkout omitted the lock helper. I used the tracked `origin/main` copies of `scripts/lab_ops.py` and `scripts/automation_lock.py` at a scratch checkout root and acquired the default shared numeric lock. The row 1880 guard ran the existing integer checker at all $4^4=256$ folded nodes for $N=8$. For the two charged colours it gives

$$
\frac{1654332099}{3200000000}\le Q_8 f\le\frac{3571495311}{6400000000}.
$$

The neutral grid has endpoints $189491389/800000000$ and $3033901657/12800000000$. The process inherited nice $+15$. The guard confirmed that priority despite a denied priority change. Peak RSS was 99,958,784 bytes. There was no Lean kernel check. The hand estimate below uses 48 points per axis. [Checker](../ym4d-weak-charged/certify.py) · [Run output](../ym4d-weak-charged/row1883-midpoint8.txt)

## A test of the old strip and a reduction in one momentum

**PROVED.** The strip norm alone cannot certify the sign from the eight-point data. For even $N$ let $h(k)=a(1+\cos Nk_1)$. On every tensor midpoint $h=0$. Its mean is $a$. On the one-coordinate strips of row 1880, $|h|\le |a|(1+\cosh(N/128))$. At $N=8$ this permits $a=1$ with ample room in $2^{320}$. The functions $Q_8f+h$ and $Q_8f-h$ have the same grid mean and opposite shifts of the integral. A bound for the actual integrand must use its structure or more sample information. This example concerns the information in the strip hypothesis alone.

**PROVED.** There is an exact way to sum one alias index in the flat inverse (11). Fix the other fine momenta. Let $A$ be their sum of squared lattice differences, $g=2-2\cos k$ in the chosen coarse axis, and $x_j=2-2\cos((k+2\pi j)/3)$ for $j=0,\pm1$. Set $w_j=1-x_j/3$ and $P=A(A+3)^2+g$. Then
$$
\sum_j\frac{w_j^2}{A+x_j}=\frac{(A+3)^2-(A+4)g/3}{P},\qquad
\sum_j\frac{w_j^4}{A+x_j}=
\frac{27(A+3)^2-[4(A+3)^2+3(A+6)]g+g^2}{27P}.
$$
The formulas hold wherever the denominators are nonzero. For the first, expand $(3-x_j)^2=((A+3)-(A+x_j))^2$. Use $\prod_j(A+x_j)=P$ and its logarithmic derivative. For the second use $x_j(3-x_j)^2=g$ and $\sum_j(3-x_j)^4=81-12g$. The latter identity follows by expanding the fourth power of $1+2\cos((k+2\pi j)/3)$ and summing the three phases. Multiply the second sum by $A$ and use the first. Continuity gives the result also at $A=0$ when $P\ne0$. The first sum is the alias sum behind row 1868's neutral estimate. The second is needed when the link orientation equals the varied axis. For every high transverse alias $A\ge1$, its pole in $g$ lies at or below $-16$. The low alias and the four coupled constraint rows still need control. [Flat inverse and neutral identity](gap-weak-gauss-astra62.md)

**PROVED, transverse matrix in one variable.** Fix three real coarse momenta. Vary the fourth, in direction $j$. Use bond midpoints and put $b_i=2\sin(k_i/2)$ for $i\ne j$. Write $b$ for this three-vector. For $g\ne0$, use the independent coarse rows obtained by subtracting $b_i/(2\sin(k_j/2))$ times row $j$ from row $i$. These rows annihilate coarse gradients. By (11), their flat covariance is
$$
M(g)=\operatorname{diag}_{i\ne j}D_i+(D_j/g)bb^T .
$$
It acts on all three independent rows. In the notation of row 1880, $s_{mi}=(-1)^{m_i}w_{mi}\prod_h w_{mh}/3$. For one transverse alias set $x_i=4\sin^2(q_i/2)$, $w_i=1-x_i/3$, $A=\sum_{i\ne j}x_i$, and $u=(\prod_{i\ne j}w_i)^2/9$. Its contribution to $M$ is exactly
$$
u\left[
K_A\,S_2(A,g)+{bb^T\over A}\left({1\over g}-{4\over27}\right)
\right],\qquad
K_A=\operatorname{diag}(w_i^2)-{bb^T\over9A},
$$
where $S_2$ is the first alias sum above. This follows from $A S_4=1-4g/27-gS_2/9$ for the second sum. The displayed split is for $A>0$. At zero transverse momentum $b=0$ and the original diagonal expression applies.

Each $K_A$ is positive semidefinite. Indeed $b_i^2=9x_iw_i^2$ and Cauchy's inequality gives $(b^T v)^2\le9A\sum_i w_i^2 v_i^2$ for real $v$. Moreover
$$
 S_2(A,g)=-{A+4\over3}
 +{(A+3)^2[1+A(A+4)/3]\over A(A+3)^2+g}.
$$
Thus $-\operatorname{Im} M(g)$ is positive definite for $\operatorname{Im}g>0$. The two positive weights from the central transverse alias already have trivial common kernel, since its three $w_i$ are nonzero. The sign reverses below the real axis. At zero transverse momentum the diagonal formula has the same strict sign. For real $0<g<27/4$ all terms of the positive split are positive semidefinite, and their sum is definite. Here $3(A+3)^2/(A+4)\ge27/4$. In particular the three-row inverse has no pole off the real $g$ axis, or in this positive interval. This step uses the orientation factor in each actual straight row. The earlier neutral calculation alone does not give the matrix sign.

### The first pole in one momentum

**PROVED by hand.** With the other three momenta real, the flat tree inverse is holomorphic for
$$
 |\operatorname{Im} k_j|<t_* = \operatorname{arcosh}(19/8).
$$
The transverse constant mode attains this distance. The size on a smaller contour sets the error at a finite grid.

Here is the determinant test, including removable singularities. Use the low-alias elimination in row 1880. Write $a_m=\sum_i4\sin^2(q_{mi}/2)$, $v_i=2\sin(q_{0i}/2)$, $H_0=a_0I-vv^T$, and $B_i=s_{0i}$. Let $E$ be diagonal with entries $\sum_{m\ne0}s_{mi}^2/(B_i^2 a_m)$. The high unconstrained diagonal has entries $a_m$. The remaining inverse exists exactly when $I+H_0E$ is invertible. This is the matrix determinant lemma applied to the high form in row 1880. All high $a_m$ have positive real part here. Indeed $\operatorname{Re}a_m\ge1-2[\cosh(t_*/3)-1]>0$, since $\cosh(t_*/3)<3/2$ by the triple-angle formula. All $B_i$ are nonzero. The tree and high-divergence change of coordinates in row 1880 is consequently invertible throughout this larger strip as well.

Put $g_i=4\sin^2(k_i/2)$, so $g=g_j$. Let $D_i=B_i^2/a_0+B_i^2 E_{ii}$. With $\omega_0=\prod_i w_{0i}$ the determinant identity is
$$
 \det(I+H_0E)=\frac{\omega_0^2}{81\prod_i B_i^2}\,a_0^2\,g\det M(g).
$$
To verify it, first factor out $I+a_0 E$. Then use the rank-one subtraction $vv^TE$. Its remaining scalar factor is $\sum_i v_i^2 B_i^2/(a_0^2D_i)$. Here $v_i^2B_i^2=g_i\omega_0^2/81$. Finally $g\det M=\sum_i g_i\prod_{h\ne i}D_h$. The identity extends across every division used to derive it.

It remains to treat real $g=-\nu$ for $0<\nu\le 11/4$. Denote the central transverse value of $A$ by $A_0$. All other $A$ are at least one. For these high terms
$$
 0<S_2(A,-\nu)\le {8\over5A}.
$$
Indeed $A S_2\le[1+5\nu/48]/[1-\nu/16]<8/5$ since $(A+4)/(A+3)^2\le5/16$. Let $D_0'=\operatorname{diag}(w_{0i}^2)_{i\ne j}$, $u_0$ be the central weight, and $T=\sum_A u/A$, with aliases counted separately. First take $A_0>0$. Choose a real vector $v'$ proportional to $(D_0')^{-1}b$ with $b^Tv'=1$. Then $(v')^TK_{A_0}v'=0$ and $(v')^TD_0'v'=1/(9A_0)$. Since $w_i^2\le w_{0i}^2$, its quadratic form in $M$ is bounded above by
$$
 T\left[{8\over45A_0}{\sum_{A\ {\rm high}}u/A\over T}
               -{1\over\nu}-{4\over27}\right]<0 .
$$
For $A_0\ge1/2$, the positive term in brackets is at most $16/45$. For $A_0<1/2$, use $\sum u=1/9$ and $9u_0\ge(1-A_0/3)^2\ge25/36$. The high fraction is at most $(11/25)A_0$. Both cases give the strict sign. If $A_0(A_0+3)^2>\nu$, all $S_2$ are positive. Then $M$ is positive on $b^\perp$ and has this negative direction. It is nonsingular.

If $A_0(A_0+3)^2<\nu$, then $A_0<11/36<1/2$. The central term is negative definite. In the metric $D_0'$, $K_{A_0}$ and $bb^T/(9A_0)$ are complementary orthogonal projection forms. The central negative coefficients on both forms have magnitude at least $9u_0/\nu$. On the first form use $-S_2(A_0,-\nu)\ge9/\nu$. The total positive high contribution is at most $(8/5)(\sum_{\rm high}u)D_0'$. It is smaller since $(\sum_{\rm high}u)/u_0\le11/25$ and $9/\nu\ge36/11$. Thus $M$ is negative definite.

At equality the central $S_2$ has a simple pole with positive residue and $K_{A_0}$ has rank two. In a fixed basis ending with the central null vector $v'$, the other two entries on its diagonalized range have simple poles. The off-block entries are bounded. The last diagonal has the strict negative bound above. Hence $(g+A_0(A_0+3)^2)^2\det M$ has a finite nonzero limit. This is exactly the cancellation in $a_0^2\det M$, since the other two longitudinal aliases in the product $P$ stay nonzero. At $A_0=0$ only the central transverse alias has nonzero weight and $b=0$. Each transverse $D_i=(9/g-4/3)/9$. It vanishes at $g=27/4$ and nowhere else for $g\ne0$. Real $k$ with $g=0$ already have an invertible flat saddle.

For $k_j=x+it$, a nonreal $g$ is covered by the imaginary-part sign. At $x=0,\pi$ we have $2-2\cosh t\le g\le 2+2\cosh t$. The inequalities above therefore give the asserted strip. At $k_\perp=0$, $k_j=\pi+it_*$ gives $g=27/4$ and a singular tree saddle by the same determinant identity. Sharpness here concerns the inverse. It does not assert that every trace sees this pole.

### A norm bound on a usable contour

**PROVED by hand.** Put $t_o=\log(17/4)<t_*$. The tree inverse of row 1880 satisfies $\|X(k)\|<M_X=7800000$ on each one-coordinate strip of width $t_o$.

Fix the varied axis $j$. Write $z=e^{ik_j}$, $g=2-z-z^{-1}$. On a real fibre with $z\ne1$, fix fine axial gauge by setting the $j$ links to zero. The fine forward difference in that direction is invertible in this fibre. In each of the three time layers the other links form a vector in dimension $3\cdot27$. Their spatial curl form $L$ is positive semidefinite. On transverse alias $q_\perp$ it is $AI-v_\perp v_\perp^T$ in midpoint coordinates, with $|v_\perp|^2=A$. The time part is the ordinary squared forward difference. The three independent straight rows $C$ read the time sum with fixed transverse weights. They have full row rank from the central transverse alias. Their covariance in the unconstrained axial field is precisely $M(g)$. Indeed the fine axial inverse on one alias is $I/a_m+v_\perp v_\perp^T/(a_m x_j)$, where $x_j=4\sin^2(q_j/2)$. Use $s_{mi}v_i=\omega_m b_i/9$ in midpoint coordinates and $x_j s_{mj}^2=\omega_m^2g/81$. This gives the diagonal $D_i$ and the term $D_jbb^T/g$ in $M$.

Let $h_-,m,h_+$ be the three layers. Write $e=(h_-+h_+)/\sqrt2$ and $o=(h_+-h_-)/\sqrt2$. The two interior time bonds give $|e-\sqrt2m|^2+|o|^2$. The bond to the next cell gives $|(z-1)e-(z+1)o|^2/2$. This also checks the sharp pole directly. On a constant transverse mode the tangent condition is $m=-\sqrt2e$. In $(e,o)$ the determinant is $(9+g/2)(3-g/2)-g(4-g)/4=27-4g$.

Set $o=i\tan(k_j/2)u$. The augmented saddle on $(m,e,u,\lambda)$ now has a fixed Hermitian part and two variable forms
$$
 \frac g2|e-u|^2+\frac{g}{4-g}\langle u,(L+I)u\rangle .
$$
The constraint involves only $m+\sqrt2e$. This identity on real fibres defines a rational matrix in $g$. For $\operatorname{Im}g>0$ its imaginary part is positive semidefinite. A vector in the kernel must have $u=e=0$. Pairing the remaining form with $(m,0,0)$ and using the constraint gives $\langle m,(L+2I)m\rangle=0$. The full row rank then gives $\lambda=0$. The inverse $R(g)$ therefore has negative semidefinite imaginary part. This follows from $\operatorname{Im}R=-R^*(\operatorname{Im}R^{-1})R$.

To return to the tree saddle, let $d$ be the coarse gradient column in cell coordinates, $J$ the tree correction, $V$ the face injection, and $\sigma$ the mean internal path row of row 1880. Write $W=J+Vd\sigma$ on fine axial fields. Its curl equals the fine curl. Its coarse row has axial component zero and remaining components $Ch$. Every tree field has a unique expression $Wh+Vd\xi$. A zero expression gives a curl-free axial field, which vanishes since its axial difference is invertible. Then $\xi=0$, and the dimensions agree. For a coarse datum $b_c$, put
$$
 P b_c=(b_c)_\perp-d_\perp (b_c)_j/d_j,\qquad V_0b_c=Vd\,(b_c)_j/d_j .
$$
The axial field has datum $P b_c$, and its tree representative is $Wh+V_0b_c$. For an arbitrary tree source $a$, the axial source is $W^\sharp a$. The source paired with $V_0b_c$ also adds $V_0^\sharp a$ to the multipliers. Thus the tree inverse is obtained from $R$ by undoing the odd-layer scaling, multiplying the fine rows by $W$ and the coarse rows by $P^\sharp$, and using their sharp adjoints on the columns. Add $V_0,V_0^\sharp$ to the two mixed blocks. The sharp adjoint is $B^\sharp(k)=B(\bar k)^*$. The identity continues from real $k_j$.

This change is nonsingular on the underlying fine and coarse coordinates for $g\ne0,4$, using the extra scalar $\xi$ as above. The axial bordered equations and the tree equations are then equivalent for arbitrary sources. For example, an arbitrary axial source lifts to a tree source since $[W,Vd]$ is square and invertible. Thus the real poles of $R$ lie outside $[-11/4,27/4)$ or at $g=0$. At $g=4$ the unscaled axial saddle is regular. Multiplication by $1/\tan(k_j/2)$ on the inverse's odd rows and columns stays bounded, so this possible pole is removable. The preceding strip proof excludes the other interior poles. The lower endpoint can be included among the exterior poles in the estimates below.

On the real fibres $g=1,2,3$, the unconstrained axial form is at least $gI/9$, since $g=x_j(3-x_j)^2\le9x_j$. Also $M(g)^{-1}\preceq113I$. To see this last bound use $M\succeq\operatorname{diag}D_i$. On the real axes $\sum_m s_{mi}^2=(1-4g_i/27)/9\ge11/243$. In its normalized squared weights the mean of $a_m$ is at most $3(4/3)+12/11=56/11$. For each other axis use $\sum_j x_j w_j^2=g_j/3$, and for axis $i$ use $\sum_j x_jw_j^4=g_i/9$ and $\sum_j w_j^4\ge11/27$. The reciprocal mean inequality gives $D_i\ge121/13608>1/113$.

Split $R$ into the fine block $F$ and multiplier block $B$. Before scaling the odd field, the constrained covariance lies between zero and $9I/g$. The multiplier block is $-M^{-1}$. The minimizing lift has squared energy $b_c^* M^{-1} b_c$, so its norm is at most $\sqrt{(9/g)113}$. The inverse odd scaling costs at most $\sqrt3$ at $g=1$ and at most one at $g=2,3$. In particular $\|R_{FF}(2)\|\le9/2$, $\|R_{FB}(2)\|<23$, and $\|R_{BB}(2)\|\le113$.

The first real anchor can be priced directly. At $g=1$ discard the nonnegative spatial form $L$ before imposing the rows. The matrix on each $(m,e,u)$ triple is
$$
 \begin{pmatrix}2&-\sqrt2&0\\-\sqrt2&3/2&-1/2\\0&-1/2&5/6\end{pmatrix}.
$$
Its determinant is $1/3$ and its three diagonal cofactors are $1,5/3,1$. Its inverse is positive and has trace $11$. Hence the inverse on all triples has norm at most $11$. Adding $L$ and restricting to the fixed row kernel only reduce the constrained covariance. Thus $\|R_{FF}(1)\|\le11$.

A rational matrix with this imaginary-part sign and Hermitian real values has the expansion
$$
 R(g)=K-gD+\sum_\lambda {N_\lambda\over g-\lambda},\qquad D,N_\lambda\succeq0 .
$$
For each quadratic form, a higher-order real pole violates the sign on an upper semicircle about the pole. A polynomial part above degree one violates it on a large upper semicircle. Simple residues are nonnegative and the linear slope is nonpositive by the same test. Polarize to obtain the matrix statement. Hence $\Delta=R(1)-R(3)\succeq0$, with $\|\Delta_{FF}\|\le11$ and $\|\Delta_{BB}\|\le113$ by the real block bounds. On $|\operatorname{Im} k_j|=t_o$, $|g-2|\le305/68<9/2$, and $|g|\ge305/68-2>2$. For every exterior pole,
$$
 \left|\frac{(\lambda-1)(\lambda-3)}{(\lambda-2)(\lambda-g)}\right|
 \le\frac{|\lambda-2|}{|\lambda-2|-305/68}\le\frac{323}{18}<18 .
$$
For $\lambda=0$ the ratio is $3/(2|g|)<1$. In $R(g)-R(2)$, divide each residue weight by its weight in $\Delta/2$, and apply Cauchy's inequality to the positive matrices. This bounds its $i,j$ block by $41\sqrt{\|\Delta_{ii}\|\|\Delta_{jj}\|}$, also for the linear term. Thus the $FF,FB,BF,BB$ norms on the contour are at most $456,1500,1500,4800$. Undoing the odd scaling costs at most $21/13$ on each fine index. The unscaled bounds are $1200,2450,2450,4800$.

Use ordinary cell coordinates to return to the tree. The Fourier changes in the transverse axes are unitary. Each rooted path has at most four edges. Each edge belongs to at most $27$ paths, since each branch from the root has at most $3^3$ sites. The map from links to tree potentials thus has norm at most $\sqrt{108}<10.4$. The mean internal path length is $8/3$. Each given edge has probability at most $1/3$, since its signed step fixes one offset. Hence $\|\sigma\|\le\sqrt{8/9}$ and $\|V\|\,\|\sigma\|\le\sqrt{24}<4.9$. Here $\|V\|=\sqrt{27}$.

On the positive contour the fine gradient and coarse column $d$ have norm at most $4$. On the negative contour both have norm at most $\sqrt{12+(1+17/4)^2}<13/2$. These bounds use one shift in each direction. It follows from $W=J+Vd\sigma$ that $\|W\|<63$ and $101$ on the two contours. Also $\|P\|^2=1+\|d_\perp\|^2/|d_j|^2<25$ and $\|V_0\|<27$. Bound $\|X\|$ by the norm of the two-by-two matrix of its block norms. This follows by applying Cauchy's inequality to the two component norms. Its fine-fine entry is at most $63\cdot101\cdot1200$. Its mixed entries are at most $63\cdot5\cdot2450+27$ and $101\cdot5\cdot2450+27$, up to transposition. Its last entry is at most $25\cdot4800$. In units of $10^6$, these four bounds are at most $7.64,0.78,1.24,0.12$. The sum of their squares is less than $7.8^2$. The Frobenius bound therefore gives $\|X\|<M_X$. The maximum principle for each pair of unit vectors gives the same bound throughout the strip.

### Truncation at 48 points per axis

**PROVED by hand.** Let $f_{\rm n}$ be the neutral integrand. The charged pair and the full decrement satisfy
$$
 |Q_{48}f-b_{\rm ch}|<1/625,\qquad
 |Q_{48}(f+f_{\rm n})-b^0|<1/625,\qquad
 |Q_{48}f_{\rm n}-b_{\rm n}|<2^{-44}.
$$

First extend $\|X\|\le M_X$ to $\sum_i|\operatorname{Im}k_i|<t_o$. Each Fourier coefficient has norm at most $M_X\exp(-t_o\max_i|m_i|)$ by the one-axis bounds. Hence the Fourier series extends to this open tube. For two imaginary vectors strictly inside the tube, apply the three-lines inequality along the segment between them, to each scalar matrix element and its real translates. This gives logarithmic convexity of the sup norm. Take the convex hull of the shorter coordinate strips, then increase their widths to $t_o$.

In the strip of width $\log 4$, Cauchy's inequality in the external momentum bounds the first three inverse Taylor coefficients by $M_X,17M_X,17^2M_X$. This holds when the internal and external axes differ, since $\log(17/16)>1/17$. For the charged vertices of row 1880, $\|A\|<1650$, $\|D\|<3840$, $\|E\|<4480$ and $\|C\|<66000$, including their sharp adjoints. Use the unsigned stencil sum $112$, the moments $11,77,539$ and the divisors $3,9,54,81$ of that row. Each displacement costs at most $4$ on the strip. For $C$ use $448(77^2+11\cdot539)/81$.

The opposite-wave trace has two inverse factors before differentiation. Write $X(k+pe_1)=X_0+pX_1+p^2X_2+O(p^3)$ and $(B_0,B_1,B_2)=(A,D,E)$. Its quadratic coefficient is $\sum_{r+s+t=2}\operatorname{tr}(X_r B_s X_0 B_t^\sharp)$. Thus the bound for the squared term is $248 M_X^2[(17\cdot1650+3840)^2+2\cdot1650\cdot4480]$. The real part extends by reflection and obeys the same bound. Add $248 M_X\cdot66000+8/27$ for the even charged vertex and lengths.

The neutral density is $f_{\rm n}=-\frac12\Re\operatorname{tr}(XN)-4/27$. Its plaquette term uses $m_1^2-m_0m_2$. Its raw row uses the square of the first path moment. Both have the same bound $77^2+11\cdot539$ and divisor $81$ as for $C$. Hence $\|N\|<66000$ and $|f_{\rm n}|<124M_X\cdot66000+4/27$.

In one coordinate the midpoint rule retains only Fourier modes at multiples of 48. Sum the two geometric tails, then telescope the four real averages and integrals, each of norm one. This gives eight times the strip norm divided by $4^{48}-1$. The bracket in the charged square is below $1040000000$. Thus an upper bound for either the charged error or the full error is
$$
 \frac{8[248(1040000000 M_X^2+99000 M_X)+4/9]}{2^{96}-1}<\frac1{625}.
$$
Indeed $5000[248(1040000000\cdot7800000^2+99000\cdot7800000)+1]<79\cdot10^{27}<2^{96}-1$. For the neutral error alone, use $M_X<2^{25}$ and $66000<2^{17}$. This gives $8(124\cdot2^{42}+4/27)/(2^{96}-1)<2^{-44}$. All decimal constants in the proof are terminating rationals.

## Finite certificate

**ARGUED, completed external integer check.** The rule has $48^4=5308416$ nodes. Reflection reduces them to $24^4=331776$ equally weighted nodes. In the table each pair of numerators has common denominator $d_{48}=33177600000000$. The decimal endpoints are rounded outwards.

| Grid average | Lower numerator | Upper numerator | Outward decimal interval |
|---|---:|---:|---:|
| Charged pair $Q_{48}f$ | 17153852442666 | 18514391278139 | $[0.517031,0.558039]$ |
| Neutral $Q_{48}f_{\rm n}$ | 7858582381347 | 7863869217186 | $[0.236864,0.237024]$ |
| Full $Q_{48}(f+f_{\rm n})$ | 25012434824013 | 26378260495325 | $[0.753895,0.795063]$ |

Twice the first lower numerator exceeds $d_{48}$. With the hand tail, the charged bulk interval is contained in $[0.515431,0.559639]$. The neutral bulk interval is contained in $[0.236864,0.237024]$ after its own tail of $2^{-44}$. For the full decrement, subtract and add $1/625$ to the exact third-row endpoints. The resulting interval is
$$
 [L,H]=\left[\frac{8319783554671}{11059200000000},
             \frac{1057253786213}{1327104000000}\right]\subset[0.752295,0.796663].
$$
These numerical enclosures inherit the status of the external check. [Complete group sums](../ym4d-weak-charged/row1883-midpoint48.tsv) · [Re-sum, replays and guard output](../ym4d-weak-charged/row1883-midpoint48.txt)

At each node the driver tests three proposed dyadic inverse coefficients. Row 1880's integer stencils and phase intervals bound the residuals and the trace errors. The table file stores four signed endpoint sums in units of $10^{-8}$ for each consecutive group of 128 folded nodes. The driver regenerates the witnesses. A separate read checked all 2592 ranges, re-added the four columns and matched the production totals. The first, middle and last groups reproduced exactly. A fresh eight-point run of the final driver matched all four sums from the original limb checker. The two paths share the stencils and the trace formula. [Driver](../ym4d-weak-charged/row1883_grid.py) · [Integer products](../ym4d-weak-charged/row1883_fixed.c) · [Eight-point reference](../ym4d-weak-charged/row1883-midpoint8.txt)

The first 48-point attempt stopped on load before it saved a slab. A request to interrupt the first checkpointed run was denied. That run saved 108288 nodes. Its guard later exited without reporting a peak RSS after the host denied a cleanup signal. I checked that the writer had exited before the next run. The one-minute load exceeded 12 at that check. The resumed driver also checked the same limits before every node and stopped if its guard exited. The eleven successful production slices with receipts all ran at nice $+15$. Their largest reported peak was 95,928,320 bytes. The shared numeric lock was released after the replays and the separate sum.

**Trusted base.** The external check uses Python 3.13.5 integers and fractions, NumPy 2.4.4 and SciPy 1.17.1 integer operations, and signed 128-bit arithmetic compiled by Apple Clang 21.0.0 on arm64. BLAS proposes witnesses. The exact residual bounds must accept each proposal. The product cap is $256\cdot2\cdot2^{48}\cdot2^{59}=2^{116}$ per accumulator. For a scalar dot product the cap is $256^2\cdot2^{108}=2^{124}$. Both fit in signed 128 bits. Division rounds toward minus infinity. No Lean executable was available on the command path. The compiler command from the earlier receipt also returned “No such file or directory”. A kernel proof must verify the phase and matrix inequalities against the stencils, as well as the sum. Checking only the printed rational endpoints would leave the node bounds open. [Owner computation rule](../GOAL.md) · [Earlier compiler receipt](../lean/ring/RECEIPT.md)

**PROVED by hand, product rule.** The native loop uses the same rounding as the old three-limb product. For $R=2^{18}$ and signed integers $a,b$, $\lfloor(\lfloor a/R\rfloor+b)/R\rfloor=\lfloor(a+Rb)/R^2\rfloor$. Apply this identity to the low and middle limb products, then add the integral high limb product. It holds separately for the real and imaginary parts. Storing explicit zeros in the common sparse pattern preserves the matrix.

## What an upper failure would require from the regular return

**PROVED, conditional on $Q_{48}f>1/2$.** Adding the checked neutral interval gives $b^0>1/2-1/625+239/1296$. This exceeds $c+1/4$, hence also $c+7/32$. Indeed $c<5/12$ follows from $\log3<11/10$ and $\pi>25/8$. For the latter use $\pi=16\arctan(1/5)-4\arctan(1/239)>16(1/5-1/375)-4/239$. The former follows by summing the exponential through degree five. The rational comparison is $1/2-1/625+239/1296>5/12+1/4$.

For the bare $1/16$ decision alone the finite target is weaker. Already $Q_{48}f\ge3/10$ suffices, since $3/10-1/625+239/1296>5/12+1/16$.

Row 1860 requires $y_0-y_1=b^0+r_0+l_0$. If this first decrement must tend to $c$, division into leading terms requires $r_0+l_0=c-b^0+o(1)$. At bare entry $z_0=0$. Under the proposed marked bound, $|l_0|\le B(y_0 r^2/16)\to0$. The regular part would then have to *subtract* $b^0-c$ at order one. If only (W) is required, every limiting value of $r_0$ must lie in $[c-5/32-b^0,c+5/32-b^0]$. The wider design uses $7/32$ in both endpoints. The premise forces $\limsup r_0<-3/32$ in the first case and $\limsup r_0<-1/32$ in the second. Exact centring would require a subtraction greater than $1/4$. These are necessary signed amounts. Existence of that interacting contribution is open.

**ARGUED from the completed grid.** With the finite bounds in this note, $L>3/4$ and $b^0-c>1/3$. Exact one-step centring requires the limiting regular term to lie in $[c-H,c-L]$, contained in $[-0.388563,-0.344095]$. Even the upper edge of (W) requires a subtraction greater than $0.187845$. The wider upper edge requires more than $0.125345$. For these outward decimals use $0.4081<c<0.4082$. The first eight terms of $\log3=\sum_{j\ge0}4^{-j}/(2j+1)$ leave a positive tail below $4/(51\cdot4^8)$. Five alternating terms and the first omitted term for each arctangent in the displayed Machin formula bound $\pi$.

The bare coefficient is independent of $y_0>0$. Increasing the floor above either $313600$ or $102400$ cannot repair the bare $1/16$ inequality. With the marked budget retained, the regular bound $32/\sqrt{y_0}$ also tends to zero. Moving a finite term between columns would change the bare quantity fixed by (8). A replacement could bound a *combined*, signed, order-one marginal and then price the remaining regular error. A different replacement could pay the first step as a finite offset and prove cumulative drift on later steps. Both need new estimates. A first-step mismatch alone assigns no failure to the cumulative one-loop law. [Row 1860, target (W) and link table](gap-weak-tool-astra62.md) · [Row 1868, coupling independence](gap-weak-gauss-astra62.md)

## Readings in the other models

- **CITED, four-dimensional compact U(1).** The full bare decrement is the neutral term $b_{\rm n}\in[239/1296,20/81]$. It lies below the SU(2) lower margin by more than $1/12$. There is no charged pair. This compact Wilson result includes the background dependence of the block. **ARGUED from the new grid.** Its outward bulk interval is $[0.236864,0.237024]$. [Row 1879, F10–11](gap-weak-gauss-astra62-check-opus.md)
- **CITED, five-dimensional SU(2).** In coarse units the tree stiffness is $3y$. The bare child has stiffness $3y-b^0_5$. Its neutral part lies in $[242/405-13/180,242/405]$. The charged trace uses $243$ sites per cell. Its value remains open. [Row 1868, (2), (8), (13)](gap-weak-gauss-astra62.md)
- **CITED, K7 at matched stiffness.** On the identity branch put $Y=\beta_F+8\beta_A/3>0$ and $\alpha=4\beta_A/(3Y)$. The full decrement is $b^0+200\alpha/81$. The shifts in the neutral colour and the charged pair are $40\alpha/27$ and $80\alpha/81$. At $(3/2,9/10)$, $\alpha=4/13$, so the full shift is $800/1053$. **PROVED, conditional.** An upper Wilson failure persists for every $\alpha\ge0$, including this K7 point. A pass on this branch would require $81(c-1/16-b^0)/200\le\alpha\le81(c+1/16-b^0)/200$. This comparison applies to the identity branch. [Row 1868, (6)](gap-weak-gauss-astra62.md) · [Row 1879, F5](gap-weak-gauss-astra62-check-opus.md)

## Exact field replay

**PROVED, exact alternative for replay.** The grid mean itself is rational. Set $T=\exp(i\pi/48)$ and $K=\mathbb Q(T)$. Its cyclotomic polynomial is $T^{32}-T^{16}+1$. All stencil entries, inverse jets and real traces at a node lie in $K$. Conjugation sends $T$ to $T^{-1}$ and commutes with every field automorphism. Multiplication of the four odd indices by a unit modulo $96$ gives the corresponding field automorphism. The explicit factors of $i$ from first derivatives occur in pairs. Hence the action permutes the real trace values. Their mean is rational. After the independent reflections there are $(24^4-8^4)/16=20480$ orbits with a unit index. Its stabilizer fixes that unit up to sign and is trivial modulo $\{\pm1\}$. The all-multiple-of-three nodes factor through units modulo $32$ and give $8^4/8=512$ more orbits. Thus one can sum rational traces on $20992$ representatives, counting each group element on the orbit, including equal values. Round each orbit sum outwards before adding if a single exact denominator becomes too large.

In fact the orbit mean costs only two coefficients. Write the value at a representative as $\sum_{h=0}^{31}a_hT^h$. Newton's identities for $T^{32}-T^{16}+1$ give zero power sums for $1\le h\le31$, except at $h=16$, where the sum is $16$. Hence the orbit mean is $a_0+a_{16}/2$. Its weight is $16/24^4$ for a unit orbit and $8/24^4$ for an all-multiple-of-three orbit. In the latter case one can use the smaller basis for $T^3$, with polynomial $x^{16}+1$. There the mean is just the constant coefficient.

In particular the stronger finite target is the single rational comparison $16\sum_{\rm unit}(a_0+a_{16}/2)+8\sum_{\rm triple}d_0>165888$, where $d_0$ uses the smaller basis. No trigonometric inequality is needed in this version.

The axial formula gives a small exact inverse for this route. Use ordinary site coordinates and the commuting fine shifts $s_i^3=z_i=e^{ik_i}$. Let $d_i=s_i-1$, $\Delta_i=d_i^\sharp d_i$, $\Delta=\sum_i\Delta_i$, and let $d_\perp$ be the column of the three spatial differences. The $243$-component axial form has inverse
$$
 G=\Delta^{-1}(I+d_\perp\Delta_j^{-1}d_\perp^\sharp).
$$
Multiplication by $\Delta I-d_\perp d_\perp^\sharp$ verifies this formula. All midpoint $z_j$ differ from one, so the scalar inverses exist. To invert $p=a+bs+ds^2$ in any one of the cubic shift algebras $s^3=z$, multiply by
$$
 (a^2-zbd)+(zd^2-ab)s+(b^2-ad)s^2 .
$$
The product is the scalar $a^3+zb^3+z^2d^3-3zabd$ in the other axes. Repeat on those axes. The three-row covariance is $CGC^\sharp$. Its inverse is just a three-by-three adjugate divided by its determinant. The constrained fine block is $G-GC^\sharp(CGC^\sharp)^{-1}CG$, and the mixed lift is $GC^\sharp(CGC^\sharp)^{-1}$. The preceding tree maps recover $X$. These identities apply also over $K[p]/(p^3)$ with $z_1$ replaced by $z_1(1+ip-p^2/2)$ and its sharp inverse, since each divided element has invertible constant term. They give the three inverse jets without a general $248$-by-$248$ solve. This field-trace check has not been run.

### Reproduce the external check

On macOS, run these commands from a full checkout with the shared lock script. The new checkpoint forces a node-by-node run. A checkpoint from a stopped run can be passed again. The driver resumes at the first missing group. A complete checkpoint alone only reproduces its sum.

```sh
root=$PWD
run_dir=$(mktemp -d)
holder=gap-weak-charged2-replay-$$
python3 -B scripts/lab_ops.py numeric-lock acquire --holder "$holder" --purpose 'row 1883 replay' --ttl-hours 4 || exit 1
trap 'cd "$root" && python3 -B scripts/lab_ops.py numeric-lock release --holder "$holder"' EXIT
cd .claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-weak-charged || exit 1
cc -O3 -std=c11 -Wall -Wextra -Werror -dynamiclib row1883_fixed.c -o "$run_dir/fixed.dylib" || exit 1
python3 -B guard.py python3 -B row1883_grid.py "$run_dir/fixed.dylib" 48 --checkpoint "$run_dir/midpoint48.tsv"
```

## Ladder update

**PROVED by hand.** The quadrature error at 48 points per axis is below $1/625$ for the charged pair and the full decrement. **ARGUED.** The complete external grid places the full decrement above the bare upper limit by more than $0.281595$. The remaining formal obligation is to check the finite arithmetic in Lean. **GUESSED.** The old floating guide $b^0\simeq0.77446$ would require a regular term near $-0.36631$ to centre this first step.

**CITED.** Neither band endpoint moved. The strong endpoint is $b_*=0.50212460335\ldots$ on the stated untwisted tori with two planar periods at least $2^{72}+2$. The wider strong result is $219/500$ on tori with all periods at least ten, for either centre twist. The weak floor $y_F>2^{2800}$ remains finite and existential. [Band ledger, final updates](gap-band-ledger-opus.md)

RESULT: The external integer run puts $b^0$ in $[0.752295,0.796663]$, above $c+1/16$. The hand truncation bound is proved. The finite comparison awaits Lean. Neither band endpoint moved.
