# Repo search

FINISH row 1830, checkout `c44bb4195`. Research text, author only. The row-specific prior note is absent. I searched Markdown and TeX on `origin/main` (`8b11ae2bb`), `pr/10114` (`f76f6c649`), `pr/10133` (`89faef229`), `pr/10134` (`1e70c7211`) and `pr/10141` (`c73ad7b17`). The terms were `gap-step1`, `625/457`, `457/625` and purity with step, doubling, weak coupling, uniform or two sizes. The incidental hits concerned the sea under tick evolution and detector purity in `ASYMMETRY_PERSISTENCE_COLLAPSE_NOTE.md`.

**CITED.** Row 1827, (10) and (14), gives $K_{Ln}-K_n\to11\log L/(8\pi^2)$ for the generalized $g^2$ coefficient. The bare coupling threshold for its fixed-box sign depends on the sides. Row 1826 is the coefficient twin. Row 1818, §§3.3, 5 and 6.4, asks for a sign at one cutoff and an order-one continuation. Rows 1825 and 1828 find a history formula on cubes and a terminal density for the all-small-field label. The common last-scale formula on the purity boxes stays open. TWO-PER varies coupling and time. ANISO-TAIL varies the spatial action at fixed electric coupling. The November 8 search records vacuum cancellation and joint history estimates under separate hypotheses. I found no other owner for this target. [Coefficient](gap-step1-astra62.md) · [Direction](gap-purity-direction-fable2.md) · [Terminal readings](gap-term-read-luna.md) · [Primary-text check](gap-term-read-opus.md) · [Registry](open-registry.md) · [November 8 search](prior/repo-search-2026-11-08.md)

A method search used nonwrapping terms, torus-independent increments, vacuum energy, two-period traces and calibrated trajectory. The closest hit was `origin/main:research/mass-gap/library/gap-phys-seed.md`, lines 409–420. Its BASE-Phi asks for $\Phi_\rho(L_0/a;\beta(a))\le P_0$ on two cubes for all fine $a$. It identifies the common local terms, wrapping terms and unevaluated terminal integrals. On PRs 10114 and 10133, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/HRP_LOG.md`, lines 124–133, uses two periodic partitions in a split-link reflection-positivity argument. It gives no scale dependence of their masses. [Symmetric-torus comparison](gap-phys-seed.md#4-part-4-what-in-the-t0-chain-must-be-extended)

Thermal step-scaling, renormalized finite-volume pressure, toron pressure, and pairing purity with leading log, winding, Casimir or logarithmic derivative gave no hit on the five refs. A search for thermal weights with excitation energies or a purity covariance found row 1682 locally. It gives the one-period energy-slope formula on a cube, used in (4a). The targeted spectral search on the five refs returned no hit. [Row 1682, S1](gap-purity-strategy-mine-fable.md)

The plan for this row was to test the one-step coupling law, cancel the bulk terms in the four traces, estimate the thermal remainder and apply the seed budget.

## The calibrated limit

**The uniform Wilson step remains open.** The later account gives the Gaussian increment of the regular coupling. I obtain a positive step on one fixed reference rectangle. Equation (6a) gives a sufficient estimate on the thermal masses that would transfer this gain to the fine Wilson boxes.

**CITED.** Fix the release witnesses and a positive multiple $\ell$ of 1024 before selecting cutoffs. At cutoff $K$ write $n=\ell L^K$, $u=n/512$ and $\beta_K=\mathrm{betaAt}(L,M,K,g_0)$. The four masses use the same $\beta_K$. The neutral trace $Z_+(s,t)=\frac18\sum_z Z^z(s,t)$ includes the periodic mass and seven electric centre insertions. Set $P_K(s)=Z_+(s,2s/512)/Z_+(s,s/512)^2$ and $J_K(s)=-\log P_K(s)$. The account uses inverse square coupling $x=\beta$ at the bare level. The canonical Wilson coupling in row 1827 is $h_{\rm b}=g_{\rm b}^2=4/\beta_K$. The release's inverse-square convention and the asymptotic along its witness subsequence appear in Stage0, lines 150–151 and 299–309. Extending that subsequence estimate to every integer $K$ would be another input. [Stage0](../lean/gapchain/GapChain/Stage0.lean) · [Purity](../lean/gapchain/GapChain/Purity.lean)

**PROVED on that subsequence.** Put $b=11/(12\pi^2)$. The release slope $\beta_K/(K\log L)\to4b$ gives
$$
 b h_{\rm b}\log n
 =\frac{4b K\log L}{\beta_K}
   \left(1+\frac{\log\ell}{K\log L}\right)\longrightarrow 1 .
$$
The same limit holds with $u$ in place of $n$. Row 1145, (8)–(10), shows that finite polynomials in the size logarithm need not approximate a symmetric-torus excess on this diagonal. For purity, even a term $A(bh_{\rm b}\log n)^2$ in $\log P$ would contribute
$2Ab^2 h_{\rm b}^2\log n\log L+Ab^2 h_{\rm b}^2(\log L)^2$
to the step. Dividing by $h_{\rm b}\log L$ gives a limit $2Ab$. At fixed $n$ this term starts at fourth order in $g_{\rm b}$. Either sign is consistent with row 1827's coefficient alone. Fable's row 1818, §§5 and 6.4, recalls a different term, the thermal bulk contribution $+55\rho^3 g^4\log L/(768\pi^2)$ to $\log P$ at $\rho=512$. The spatial thermodynamic limit used for that coefficient removes the winding integral that produces the finite-box $g^2$ response. Its remainder at aspect 512 needs its own estimate. [Row 1145](gap-solve2-astra62.md) · [Thermal bulk term](gap-step1-astra62.md)

**Twins.** Row 1827 gives zero continuum Maxwell step, a vanishing compact Wilson U(1) size step in the order-two coefficient, and $-9\log L/4$ for 5D SU(2) with sixteen insertions in its iterated leading limit. Neither twin has the release's four-dimensional nonabelian slope. The mixed fundamental–adjoint SU(2) action (K7) has its own bare coupling coordinates. Applying this diagonal calculation there would need its own running law. Its coexistence test concerns order-one bare coupling. [Row 1827](gap-step1-astra62.md) · [Twin definitions](ladders/README.md)

## What the account supplies

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, use Balaban's method. S is `YM4_sketch_500.tex`. CA-I and CA-II are `theorem_0_complete_account_raw_{I,II}.tex` at `31a47c543775`. Y is `YM4_1400.tex` at `2bc0658f91d2`, blob `72610b9f832e00a78097f5abaa5cec418c56ddae`. I used the index entries for B1, B3, E1, OSF14–16, OH and ET8–10, with their neighbouring rows. The index search for purity, electric flux, temporal centre insertion and projected thermal trace returned no matching outline statement. [Index](sa-index/README.md) · [Obligations](sa-index/obligations.md) · [Complete-account index](sa-index/ca-full/index.tsv) · [Balaban source record](lit-balaban.md)

| Input | Statement and scope |
|---|---|
| Geometry and calibration | CA-I 405–421 and Y 1640–1650 use periodic four-cubes of physical side $2L^m$ above a fixed floor. CA-I 56419–56460 and 56513–56523 give $g_k<g\le\gamma_H$ up to first passage and $g_K\in[g_-(g),g)$ under H1–H6, (a)–(h) and the representation at earlier levels. The account marks part (b), on the finite one-loop term and unmarked increment, incomplete in that revision. The first passage counts the same steps on all admitted tori. Our side is divisible by 1024. Since $L$ is odd, $2L^m$ has exactly one factor of two. Both time periods differ from the spatial side. Identifying the release's least-root calibration with a particular first passage, or with a thermal coupling at $u$, needs another comparison. |
| Coupling increment | CA-I 3896–3931 and 3943–4001 quote Balaban, CMP 109, (1.22), Thm. 3, and CMP 116, (2.41). Their Gaussian *action* coefficient obeys $\lvert\sum_{j=1}^k b_j^0-k c_0\rvert\le c_2$ in the account normalization, $c_0=4b\log L$ for SU(2). This allows an interval error $2c_2$. S 19824–19845 and 19917–19922 show that alternating increments of either sign satisfy the interval hypothesis. B3 asks for an individual Gaussian bound or a summable substitute and for nonlinear errors $C x^{-1/2}(\log x)^p+C x^{-(\kappa_0-4)/2}$. See S 3985–4004 and Y 2252–2269. The first-passage asymptotic is conditional at S 19957–19968 and 19991–19996. |
| Polymer logarithm | S 5467–5494 bounds a log difference by $\sum_X e^{a_X}\lvert\Delta z_X\rvert$ on a common incompatibility system with a common majorant. S 19745–19789 bounds an individual external-field gas by $\lvert\log\Xi_y\rvert\le cN$. An exact positive remaining integral and its mass still enter. Y 97939–97988 assumes label measures and proves an extensive upper estimate from bounds on their total variations and weighted sum. Y 98082–98089 specifies a final density for the all-small-field label. S 4128–4135, 23608–23615 and Y 2399–2406 state the additional history requirements. |
| Finite-volume cancellation | CA-I 58187–58220 and 58273–58288, Thm. 4.38, identifies nonwrapping localized terms under its listed hypotheses. CA-I 61045–61060 gives a sum of label-dependent integral operations on its tori. CA-II 141276–141304 and 141359–141386 bound a *vacuum density* difference under local matching and decay. S 26869–26930 and Y 102528–102575 give a stronger size-dependent estimate under the explicit common-companion assumption ET8. The estimate concerns a vacuum number. The remaining integrals contain the windings and the thermal response. |

**CITED. The later revision supplies the Gaussian step.** Y 90976–91035 proves $|b_j^0-c_0|\le C_\alpha L^{-\alpha j}$ for each $0<\alpha<1$ on the homogeneous physical germ. The classical Taylor triples converge, the Gaussian polarization is Lipschitz in their norm and the cumulative coefficient identifies the limit. Y 93359–93421 extends this conclusion to small constant diagonal anisotropy and its first weight derivative. Its scope still excludes the admission of fine cores and histories. [Gaussian increment](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/2bc0658f91d2/YM4_1400.tex#L90976-L91035)

Y 93575–93635 and 93655–93681 give the regular recursion. At a fixed bound on the interaction profile its nonlinear scalar error is at most $C\theta_j^{-1}(\log\theta_j)^{2p}$ for $x_j/\theta_j$ close to one. Finite-period corrections stay in the profile. Y 93439–93448 and 93864–93895 specify the regular trajectory with a prescribed endpoint. Y 94364–94382 and 94454–94512 compare two ultraviolet profiles at the *same* endpoint, horizon and final integration domain. Y 95769–95805 leaves the mass of the regular component in the full law open. A comparison of unnormalized masses at successive horizons would need that additional information. [Regular finite-volume comparison](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/2bc0658f91d2/YM4_1400.tex#L94454-L94512)

Here we specialize the quoted bounds to four-dimensional SU(2). Counting matched domains and bounding positive masses work for the U(1), five-dimensional and mixed-action models if their own hypotheses hold. The 5D count uses five powers of inverse spacing. The quoted coupling and thermal estimates do not supply those inputs for the twins. [Flow index](sa-index/chunk-18.md) · [Vacuum index](sa-index/chunk-24.md) · [Long outline](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/2bc0658f91d2/YM4_1400.tex#L97939-L97988)

## A weak step on one fixed reference rectangle

**PROVED, given the fixed-box saddle of row 1827.** Choose an integer $q\ge1$ before $K$. Stop the smaller box at depth $j=K-q$ and the larger at $j+1$, for $K\ge q$. Their spatial sides in block units are both $m=\ell L^q$. Their short periods are both $v=m/512$. These are integer equalities. They allow a comparison on one fixed rectangle, even when the two integrations that lead to it differ. No field blocking identity is assumed here.

Let $Q_m(x,t)$ be the **periodic** Wilson mass on this reference rectangle with inverse coupling $x$. Set
$$
 H_m(x)=\log Q_m(x,2v)-2\log Q_m(x,v).
$$
The centre insertions enter the fine-box bound below. The fixed-box coupling response in row 1827 tends to $3/2$ in canonical squared-coupling units. We need its error after a bounded change in *inverse* coupling. There are constants $X_m,C_m$ such that, for $x\ge X_m$,
$$
 \left|-x H_m'(x)-\frac32-\frac1{\log x}\right|
 \le A_m(x),\qquad
 A_m(x)=C_m\big[(\log x)^{-2}+x^{-1/8}\big]. \tag{1}
$$
In particular the first inverse logarithm has a favourable sign.

For $t=v,2v$ put $p_t=(9m^3t-3)/2$. The periodic mass has the sharper estimate
$$
 Q_m(x,t)=c_t x^{-p_t}
       [\log x+a_t+O_{m,t}(x^{-1/4})],\qquad c_t>0. \tag{2}
$$
Use the central chart and angular integral of row 1827, (8)–(10). Write $g=2/\sqrt{x}$. Let $y$ be the squared largest singular value of the rescaled winding matrix. Write the other two squared singular values as $v_1/y,v_2/y$, $0<v_2<v_1<y^2$. For $y\ge1$ their density, with $dy/y$ removed, is bounded by a constant times $(v_1-v_2)e^{-(v_1+v_2)/2}$. Its integral is $G(y)=G_\infty+O(y^{-2})$, $G_\infty>0$, by the radial formula below (9) of that row. These bounds hold for all the moments used below. [Row 1827, winding integral](gap-step1-astra62.md#the-finite-lattice-coefficient-with-the-logarithms-retained)

Include a smooth central cutoff in the leading density and normalize its value at zero to one. For some fixed $\sigma>0$, the largest singular radius in the original chart is $r=\sigma\sqrt{gy}$. Let $a(r)$ be the angular average of the density on matrices with singular radii $(r,0,0)$. Replacing the other radii by zero costs at most $C\sqrt{g/y}(\sqrt{v_1}+\sqrt{v_2})$, by a bound on its first derivative. Integrating this error for $y\ge1$ costs $O(\sqrt g)$. For $y\le1$ all radii are $O(\sqrt g)$, so this part gives a constant with the same error. Choose $r_0$ beyond the support in the central chart and put $Y=r_0^2/(\sigma^2g)$. The remaining large-$y$ integral is
$$
 \int_1^Y G(y)a(\sigma\sqrt{gy})\,{dy\over y}
       =G_\infty\log Y+c'+O(\sqrt g).
$$
Indeed the part with $G-G_\infty$ has limiting constant $\int_1^\infty(G-G_\infty)\,dy/y$. Its error is bounded by integrating $C y^{-2}\sqrt{gy}\,dy/y$ and by the tail past $Y$. The other constant is $2G_\infty\int_0^{r_0}(a(r)-1)\,dr/r$. Its omitted part below $\sigma\sqrt g$ costs $O(\sqrt g)$ since $a(0)=1$. The transverse Gaussian remainder on the fixed chart costs $O(g^2\log(1/g))$. On the compact regular flat set away from the central charts there are six based tangent directions. Taylor expansion in the normal coordinates, scaled by $g$, gives a constant with error $O(g)$ after the factor $x^{-p_t}$ is removed. The normal Hessian has a positive lower bound there. The remaining compact region has a positive action minimum. A finite smooth partition adds these estimates. Since $\sqrt g=O(x^{-1/4})$, they give (2).

To pass to the coupling derivative, put $F_t=\log Q_m(\cdot,t)$ and $G_t(x)=\log c_t-p_t\log x+\log(\log x+a_t)$. Choose $X_m$ large enough that $\log y\ge 2|a_t|+2$ and $|F_t(y)-G_t(y)|\le B_t y^{-1/4}$ for $y\ge X_m/2$ and both periods. Such finite $B_t$ exist by (2). Increase $X_m$ to at least $2^8$. Convexity $F_t''=\operatorname{Var}_x(A)\ge0$ for the Wilson action $A$ brackets $xF_t'$ by the backward and forward secants with relative spacing $d=x^{-1/8}$. On $[x/2,3x/2]$, $|G_t''|\le4(p_t+2)/x^2$. Taylor's bound on each secant is $2(p_t+2)d$. The two log-mass errors cost at most $3B_t x^{-1/4}/d$. It follows that
$$
 \left|xF_t'(x)+p_t-\frac1{\log x+a_t}\right|
 \le D_t x^{-1/8},\qquad D_t=2(p_t+2)+3B_t.
$$
Now $p_{2v}-2p_v=3/2$ and $|1/(\log x+a_t)-1/\log x|\le2|a_t|/(\log x)^2$. One may take $C_m=D_{2v}+2D_v+2|a_{2v}|+4|a_v|$ in (1). All choices precede $K$. The constants can grow with $m$.

**PROVED for the reference masses.** Write $c=4b\log L$. Suppose the two stops have inverse couplings $x$ and $x'=x-d_x$, with $0<d_x\le x/2$, $x\ge2X_m$ and $|d_x-c|\le E_{\rm run}$. Put $h=g_{\rm eff}^2=4/x$ at the smaller stop. Integrating (1) and using $d_x/x\le\log(x/x')\le 2d_x/x$ gives
$$
 H_m(x')-H_m(x)\ \ge\
 {11\over8\pi^2}h\log L+\log{\log x\over\log x'}
 - \underbrace{\frac{3E_{\rm run}/2+2A_m(x/2)(c+E_{\rm run})}{x}}_{E_{\rm ref}} . \tag{3}
$$
On the homogeneous regular trajectory Y supplies $E_{\rm run}=C_\alpha L^{-\alpha j}+C_{H_*}\theta_j^{-1}(\log\theta_j)^{2p}$, with an index shift absorbed in $C_\alpha$. For a full run satisfying B3 with the same mesh bound one may use $C_\alpha L^{-\alpha j}+C x^{-1/2}(\log x)^p+C x^{-(\kappa_0-4)/2}$. If $E_{\rm run}\le c/4$ and $A_m(x/2)\le1/2$, the integrand in (1) gives a gain at least $3c/(4x)>0$. All these bounds use the coupling at the smaller stop. The short period has $v$ blocks at that stop. A coupling defined at the full time $u$ would require a matching estimate across those $v$ blocks. The release gives no comparison between $X_m$ and its chosen witnesses.

**Twins.** With the eight half-turns as the U(1) projection, the fixed periodic cosine mass has $3(m^3t-1)$ nonzero real curl modes and flat Haar angles. It has $p_t=3(m^3t-1)/2$ and the same difference $p_{2v}-2p_v=3/2$, with no winding logarithm. The positive size gain in (3) reads the SU(2) decrement $c$ as well as this response. Maxwell has zero running. In 5D the periodic mass of row 1827 has $p_t=6m^4t-9/4$, giving $9/4$ at fixed geometry. Its actual fixed-box-then-large-size step is negative, and the 4D running law is unavailable. For K7 put $w=\tfrac12\operatorname{tr}U_p$ and $y=1-w$. Its log weight differs from its value at one by $-(\beta_F+8\beta_A/3)y+(4\beta_A/3)y^2$. At fixed $\beta_A$ the adjoint factor is a smooth positive amplitude on a fixed Wilson rectangle. It preserves the leading saddle powers and winding logarithm as $\beta_F\to\infty$. This calculation concerns the weak branch only.

## Four fine masses without a terminal formula

**PROVED at one cutoff.** Write $s_i=L^i n$, $t_i=s_i/512$ for $i=0,1$ and $a=1,2$. For four entries set
$$
 \mathcal D f=f_{1,2}-2f_{1,1}-f_{0,2}+2f_{0,1}.
$$
Set $x_0=x,\ x_1=x'$ as in (3). These indices now denote the two stops. At each $y\ge0$ take the following difference of mean plaquette actions:
$$
 B_K(y)=\mathcal D\left[
 \langle A_z\rangle^{+}_{s_i,at_i;\,\beta_K+y}
 -\langle A\rangle^{\rm per}_{m,av;\,x_i+y}\right]. \tag{4}
$$
In the first mean the joint law of $z,U$ has weights $e^{-(\beta_K+y)A_z(U)}\,dU$ for all eight $z$. In $A_z$, plaquettes on the specified seam use the centre sign. In the second mean the links are periodic. These are finite Wilson integrals. The linear shifts by $y$ are integration variables. They need no tuning law away from $\beta_K$.

The bulk action cancels inside (4), even before integrating over $y$. At each $s_i$ write $e_a=\langle A_z\rangle^+_{s_i,at_i}/(6s_i^3 a t_i)$. The fine difference between periods is exactly $12s_i^3t_i(e_2-e_1)$. Thus a bound on local action density that allows an independent error at each period has to pay the site count.

There is also a normalized spectral form. Row 1682, S1, expressed the action deficit on a cube by a thermal mean of excitation-energy slopes. For the present neutral trace let $T=T_s(\beta)$ on the neutral sector, with positive eigenvalues $\lambda_k$ and orthonormal eigenvectors $v_k$. Put $p_k=\lambda_k^t/\sum_l\lambda_l^t$ and $b_k=-\langle v_k,T'v_k\rangle/\lambda_k$, where the prime varies the Wilson coupling $\beta$. Then
$$
 \frac{\langle A_z\rangle^+_{s,2t}}{2t}
 -\frac{\langle A_z\rangle^+_{s,t}}{t}
 =\frac{\operatorname{Cov}_{p}(b_k,p_k)}{\sum_k p_k^2}. \tag{4a}
$$
Indeed, differentiating the trace gives $t\,\operatorname{Tr}(T^{t-1}T')$. The weights at $2t$ are $p_k^2/\sum_l p_l^2$. Zero eigenvalues contribute zero for $t\ge2$. At fixed volume $T'$ is bounded and $T^{t-1}$ is trace class. This proof also covers repeated eigenvalues. A common scalar added to every $b_k$ disappears from the covariance. What remains in (4) is the change with size of this neutral thermal response relative to the reference. The same identity holds on the sector selected in each twin. [Earlier action-deficit argument](gap-purity-strategy-mine-fable.md)

Row 1827 gives $d_{\rm lat}(n)=6(S_{Ln}-S_n)$, the full fixed-box limit of the size step as the common inverse coupling tends to infinity. It is positive for all sufficiently large $n$ and is $O_{\rho,L}(n^{-2})$, with $\rho=512$. The corresponding reference difference tends to zero by (1). Differentiate each log mass, using $(\log Z)'=-\langle A\rangle$, and integrate from zero to infinity. This yields the exact identity
$$
 \log P_K(Ln)-\log P_K(n)
  =H_m(x')-H_m(x)+d_{\rm lat}(n)+\int_0^\infty B_K(y)\,dy . \tag{5}
$$
The sign follows because the derivative of the fine difference less the reference difference is $-B_K$. The integral is absolutely convergent for each fixed $K$. Indeed (2) and the secant proof apply at each finite size. For a neutral mass the seven other saddles add $O_{s,t}(x^{-3/2})$ inside the square brackets of (2), by row 1827. In each period difference the leading slope is $-(3/2+1/\log y)/y$. It cancels between sizes. Fixed shifts in $y$ cost $O_K(y^{-2})$. The remaining tail is bounded by $C_K[y^{-1}(\log y)^{-2}+y^{-1-1/8}]$. This proof supplies no bound on $C_K$ as $K$ grows.

Define the thermal cost
$$
 E_{\rm mass}(K)=\int_0^\infty \max\{0,-B_K(y)\}\,dy . \tag{6}
$$
This is a specified, finite integral for each cutoff. Under the coupling and floor hypotheses of (3), the actual Wilson step satisfies
$$
 \log P_K(Ln)-\log P_K(n)
 \ \ge\ {11\over8\pi^2}h\log L
       +\log{\log x\over\log x'}+d_{\rm lat}(n)
       -E_{\rm ref}-E_{\rm mass}(K). \tag{6a}
$$
For example, a bound $E_{\rm ref}+E_{\rm mass}(K)\le 11h\log L/(16\pi^2)$ at each admitted $K$ would give $\eta=11/(16\pi^2)$ for all sufficiently large $n$. The inverse-log term is positive there. This sufficient estimate is **OPEN**. A direct lower bound on the signed integral in (5) could allow cancellation in $y$ that (6) discards. One can choose $x,x'$ arbitrarily in the identity (5). Its reference gain has physical content only after one matches the couplings and bounds the remaining integral.

**PROVED, an alternative that uses periodic estimates.** Use periodic fine action means in (4) to define $B_K^{\rm per}$. Write $R_{i,a}=\sum_{z\ne0}Z^z(s_i,at_i)/Z^{(0)}(s_i,at_i)$ at $\beta_K$. The exact additional term in (5) is then $\mathcal D\log(1+R_{i,a})$. The projector factors cancel. Each twisted Wilson integral is positive, so the lower bound loses at most
$$
 E_{\rm twist}=2\log(1+R_{1,1})+\log(1+R_{0,2}). \tag{7}
$$
Only these two sums of seven ratios need upper bounds in this version. Positivity handles the other two. The unitary centre shifts give $Z^z\le Z^{(0)}$ by the trace inequality, so (7) is at most $3\log 8$. That exceeds the whole seed budget. The fixed-box $O_{s,t}(g^3/\log(1/g))$ estimate gives the needed power only if its analogue in the effective coupling is uniform on these two fine boxes. That estimate is **OPEN**. Equations (6) and (7) describe alternative proof routes. The first already includes every twist.

**PROVED given the ET8 hypotheses for a scalar vacuum contribution.** Here is the part of a mass comparison for which the polymer error has an explicit price. Write $R=s_i/L^K,\ T=at_i/L^K$. Suppose the actual scalar contributions on the four periodic rectangles have ET8's common local terms, root count $R^3T/a_k^4$, and the same companion below length $T/(C_0a_k)$, where $a_k=L^{k-K}$. The common terms may depend on the stopping depth. They must agree at the two periods of each size. Put $\delta=\kappa_E-\kappa_D>0$. The tail bound per root is $2C_DC_E e^{-\delta T/(C_0a_k)}/(1-e^{-\delta})$, by summing over the integer domain length in the torus and its companion. Every common per-volume term cancels between periods. The most that the remaining scalar terms can cost in the four log masses is
$$
 E_{\rm vac}=\sum_{i,a}|w_{i,a}|\,W(L^i\ell,aL^i\ell/\rho),\qquad
 W(R,T)=\frac{2C_DC_E R^3T}{1-e^{-\delta}}
 \sum_{k=0}^\infty L^{4k}e^{-\delta T L^k/C_0}, \tag{8}
$$
where $w_{i,a}$ are the four coefficients of $\mathcal D$. This extends the sum over a finite prefix to a positive infinite sum independent of $K$. If $d=\delta T/C_0$ and $L^4e^{-d(L-1)}<1$, the series is at most $e^{-d}/[1-L^4e^{-d(L-1)}]$, by the ratio of successive terms.

Y 102645–102672 applies the common-companion rule to the actual scalar vacuum constants on its admitted cubes. Their density difference is bounded by $C\sum_{k\ge0}L^{4k}e^{-c\ell_*L^k/M}$, where $\ell_*$ is the smaller side. S 20984–20989 gives a reason to control winding separately. A permitted wrapping holonomy term can have zero local action coefficient and a nonzero value on a flat torus field. [Vacuum comparison in the sourced construction](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/2bc0658f91d2/YM4_1400.tex#L102645-L102672)

Formula (8) prices the endpoint vacuum term under the rectangular extension. The **finite parts of the periodic thermal masses** after vacuum subtraction still enter. Y's regular comparison removes scalar vacuum factors and changes the initial profile at a common horizon. Its $q_2^N$ bound gives no estimate for these four unnormalized masses. The upper bounds on the history weights and the lower bound from one history leave the relative integral in (5) open. [ET8–10](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/2bc0658f91d2/YM4_1400.tex#L102528-L102575) · [Terminal reading](gap-term-read-opus.md)

**Twins.** The log-derivative identity, positivity of the twist masses and the root count apply to the half-turn U(1) projection, to all sixteen 5D SU(2) insertions and to K7 with $\beta_A$ held fixed when differentiating $\beta_F$. Use the respective fixed-box endpoints in (5). In 5D replace $R^3T,L^{4k}$ by $R^4T,L^{5k}$ in (8). None of these algebraic steps selects the sign. The selective information enters (3) and would still have to survive (5).

## A cutoff-uniform bound that does reach the fine boxes

**PROVED given the account's cubic pressure input.** Suppose an admitted reference cube of physical side $\ell_0\le\ell/\rho$ has row 720's (APR) at the same $\beta_K$. Thus its periodic log mass exceeds bulk pressure times its site count by at most $C\ell_0^4$. Row 720, §1.1.5(iii), obtains this input from UV stability and the comparison of vacuum densities on the admitted cubes. S 23778–23787 states the stability input. CA-I 4210–4233 cites Balaban's CMP 122b Thm. 1. [Cubic comparison](gap-phys-seed.md) · [Rectangular use of the pressure](gap-solve2-astra62.md#3-bulk-subtraction-and-the-size-of-the-physical-remainder)

The periodic log mass per site decreases when any side increases. At zero source this follows by using that direction as time and applying monotonicity of $(\sum_k\lambda_k^t)^{1/t}$ for positive transfer eigenvalues. Y 102627–102643 uses this argument for a period repeated an integer number of times, including intermediate rectangles. Its infimum over all sides is the bulk pressure. Hence the periodic excess on $(s_i^3,t_i)$ lies between zero and $C(L^i\ell)^4/\rho$. The excess on $(s_i^3,2t_i)$ is nonnegative. Using $Z^{(0)}/8\le Z_+\le Z^{(0)}$ at the two periods gives
$$
 0\le J_K(s_i)\le 2C(L^i\ell)^4/\rho+\log 8 . \tag{9}
$$
The lower bound is $\sum p_k^2\le1$ for the normalized neutral eigenvalue weights. This argument transfers a coarse bound to the true rectangular masses without transferring the multiscale representation. It has no sign for their difference. Indeed, where (9) holds, the error made by inserting the fixed-box expression for $J$ into the physical trajectory must contain $-\tfrac32\log\beta_K-\log\log\beta_K+O_{\ell,L}(1)$, since its free shape sum is bounded there. That large common error may still cancel between sizes. The same pressure argument works with eight U(1) half-turns, with sixteen 5D SU(2) insertions and physical five-volume, and with the positive K7 transfer, given each model's own pressure bound.

**PROVED test of the missing precision.** A bounded neutral factor can preserve every fixed-box expansion and change the step by a fixed amount. This refines the neutral-spectator test in row 1527 and the two-level construction in (COSET-STIFF). Take a strictly increasing subsequence $\beta_{K_r}\to\infty$ of the calibrated witnesses. Define $D(\beta_{K_r})=n_r=\ell L^{K_r}$ and interpolate $\log D$ linearly between these couplings. The release slope implies $\log D(\beta)/\beta\to1/(4b)$, by bracketing the ratio at the two endpoints of each linear segment. Extend $D$ positively below the first point. On side $s$ tensor the transfer with a neutral two-state transfer having eigenvalues $1$ and $\exp[-\rho(\log 2)D(\beta)/s^2]$. At every fixed box the extra mass differs from one by less than every inverse power of $\beta$ at large $\beta$. Its log lies in $[0,\log2]$ on every box. It preserves the normalized Wilson-field expectations and all ratios of a twist to the periodic mass. [Prior spectator construction](gap-mech-attack-neon.md)

At time $s/\rho$ its purity factor is $p(w)=(1+w^2)/(1+w)^2$ with $w=2^{-D(\beta)/s}$. At one cutoff the two sizes give $w=1/2$ and $w=2^{-1/L}$. Since $p'(w)=2(w-1)/(1+w)^3<0$, the extra log step is the fixed negative number $\log[p(2^{-1/L})/(5/9)]$. This comparison tests what one can infer from fixed-box coefficients, sector ratios and a bounded uncertainty in the thermal mass. The Wilson action itself has no such added transfer factor. The construction also works for each twin along a chosen calibration with $D(\beta)/\log\beta\to\infty$, which ensures the same fixed-box estimates.

## Budget and the end of the weak range

**PROVED.** Write $B=\log(625/457)$ and suppose a sequence of actual size steps at one cutoff has gains $G_i=\eta h_i\log L$ and losses at most $e_i$. Then
$$
 J_{\rm end}\le J_{\rm in}-\sum_i(G_i-e_i).
$$
From an input bound $J_{\rm in}\le J_*$ one needs total net gain at least $J_*-B$. If each step gains at least $d>0$, at most $\max\{0,\lceil(J_*-B)/d\rceil\}$ such steps suffice, provided the weak interval is that long. A gain improves the margin. If each step instead has a possible net loss $d>0$ and $J_*\le B$, the budget guarantees $\lfloor(B-J_*)/d\rfloor$ steps. Starting at a passing box, a sequence of steps each gaining at least $d$ can itself last at most $\lfloor B/d\rfloor$, since $J\ge0$. For equal nominal amounts $d=11h\log L/(8\pi^2)$, one full budget therefore contains
$$
 \left\lfloor{8\pi^2\log(625/457)\over11h\log L}\right\rfloor
$$
such amounts. This is a count in specified units. It does not assign that cost or gain to a Wilson step.

For successive reference steps on the same $m$ with decreasing $x$, (1) gives the sum more accurately. The two leading gains are $\tfrac32\log(x_{\rm in}/x_{\rm out})+\log(\log x_{\rm in}/\log x_{\rm out})$. The total slope error is at most $C_m[1/\log x_{\rm out}+8x_{\rm out}^{-1/8}]$, by integration of $A_m(x)/x$. This stays bounded as $x_{\rm in}$ grows. If one prices only the first logarithm and sets $x_{\rm out}=x_{\rm in}-r c$, it reaches $B$ at $r=(x_{\rm in}/c)[1-(457/625)^{2/3}]$. The second logarithm increases the gain. On the actual boxes the costs (6), or the periodic comparison and (7), have no uniform estimate. **Zero positive fine-box steps are certified here.** The telescoping and budget arithmetic apply to all three twins with their own gains.

**ARGUED.** A weak entry step could start a chain. The account controls prefixes up to its small-coupling ceiling. In the alignment above the stop reaches $K$ after $q$ dilations. A shorter admitted prefix ends sooner. The physical coupling at the next size is undetermined. To reach the infrared seed by continuation, one must cross from the last controlled weak scale to a scale with order-one effective coupling and control the neutral mass there. The number of dilations between two *fixed physical* sides is independent of $K$. Increasing $K$ adds fine scales within that physical interval. At a single cutoff a fixed positive gain on every further dilation would eventually violate $P\le1$.

**Twins at the budget boundary.** Continuum Maxwell has zero size gain and spends none of $B$. In the 5D order of limits of row 1827, one loss is $9\log L/4>B$ for integer $L\ge2$. Even a full budget pays for zero such losses. K7 tests the mixed fundamental–adjoint line at order-one bare coupling. Its coexistence is numerical guidance in rows 669 and 708. If the two largest neutral thermal weights become equal in ratio, the largest normalized weight is at most $1/2+o(1)$ and so is the purity. Then $J\ge\log2-o(1)>B$ eventually. A band estimate must distinguish the Wilson weight here. [K7 test](gap-purity-direction-fable2.md#32-test-k7-is-missing-from-ladder-su2-and-it-explains-the-pattern-of-rows-1779-1819-argued)

## Ladder update

**STEP-1 remains open.** CITED from row 1827 is the positive generalized coefficient. PROVED here, using its saddle, are the fixed-reference bound (3), the full-trace identity (5), the two adverse twist sums (7) and the conditional vacuum price (8). The GUESSED physical step still needs a size-sensitive estimate of the full thermal mass on the calibrated trajectory. The open task in (6a) is to bound the integrated negative part of four differences of mean plaquette actions, uniformly in $K$. A sufficiently sharp lower bound on their signed integral in (5) would also suffice. A positive size step alone leaves the starting impurity free. For example, a constant, exactly degenerate neutral two-state factor shifts every $J$ by $\log2$ and leaves all size differences unchanged.

All proof steps in this note are by hand, with the cited dependencies. No Lean computation or independent check was run. This research note grants no status. [SU2 ladder](ladders/SU2.md)

RESULT: The fixed-reference lower bound (3) has leading gain $11g_{\rm eff}^2\log L/(8\pi^2)$. The calibrated Wilson STEP-1 inequality remains open at the thermal comparison (5). No positive uniform fine-box step, order-one continuation or purity seed is established.
