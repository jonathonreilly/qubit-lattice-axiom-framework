# Row 2277 · A flat time slice and periodic electric flux

**Scope.** Homogeneous Wilson theory at revision `9e3c89942`. The spatial center cut is in direction 1 unless indicated. Haar measures have mass one. The comparison concerns a single conditioned time slice before any two-slice pinning.

**PROVED.** The SU(2) torus average strictly exceeds the flat-slab ratio in the size-dependent weak-coupling window (3)–(4). In some of the same boxes a positive-measure set of pins gives the reverse pointwise inequality. The first unresolved physical average at $\beta=1$ is (13).

## One physical slice

**PROVED.** Write $K_d=T^d$, $V=n_1n_2n_3$, and $N$ for the time period. The question uses $n_1=n_2=n_3=N=P$ and $d=N$. With omitted-wall kernels $k^o$, use $K_d(u,v)=W_s(u)^{1/2}k^o_d(u,v)W_s(v)^{1/2}$, where $W_s$ is the full Wilson spatial slice weight. Two adjacent factors supply $W_s$ exactly once. The center cut $c_i$ preserves $W_s$ and commutes with $T$ by a simultaneous change of the cut links on adjacent slices. Write $R_i=Z^{c_i}/Z$ and $S_i(d)=K_d(c_i1,1)/K_d(1,1)$. The trace identity and its comparison determinant are
\[
 R_i=\int \rho_i(w)\,\mu(dw),\qquad
 R_i-S_i(N)=\frac{\int [K_N(c_iw,w)K_N(1,1)-K_N(w,w)K_N(c_i1,1)]\,dw}
 {ZK_N(1,1)} .                                                     \tag{1}
\]
Here $\mu(dw)=K_N(w,w)\,dw/Z$. The kernels are continuous and strictly positive on the compact slice space. With $C_i$ the unitary pullback of $c_i$ and $\Pi_-=(1-C_i)/2$, $(\Pi_-K_N)(w,w)=[K_N(w,w)-K_N(c_iw,w)]/2\ge0$. This follows from positivity of $T^N$ and commutation, by testing with approximate point masses at $w$. Thus $0<\rho_i(w)\le1$. Equivalently, (1) asks whether the fraction of the diagonal in the odd sector at $1$ exceeds its physical average. Both sector diagonals are nonnegative. Their *relative* fractions at different boundaries still require comparison. **CITED** for the sewing convention and original reduction, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-checkwallcharge-astra62.md` L38–44 and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-fluxbridge-opus.md` L39–82.

## A strict four-dimensional comparison at large $\beta$

**PROVED.** On a rectangular spatial torus, at any fixed positive integer lengths and fixed $1\le d\le N$, define
\[
 B=VN,\qquad m=n_i d,\qquad
 \Delta_i(d)=Vd[1-\cos(\pi/m)] .
\]
For the positive isotropic SU(2) Wilson law,
\[
 \lim_{\beta\to\infty}\frac{1}{\beta}\log\frac{R_i}{S_i(d)}
 =\Delta_i(d)>0.                                                     \tag{2}
\]
In particular, for a cube and a single conditioned slice the exponent is $P^4[1-\cos(\pi/P^2)]$. The trace in (2) integrates the physical wall. A sufficient finite-volume range for the **unit** comparison, valid for each of the three axes, is
\[
 r_i=\min\{1,\sqrt{\Delta_i(d)/(192B)}\},\qquad
 h(r)=\frac{2}{\pi}\int_0^r\sin^2s\,ds,\qquad
 \beta>\frac{16B}{\Delta_i(d)}\log\frac1{h(r_i)} .                   \tag{3}
\]
One simpler common range on $P^4$, $P\ge2$, is
\[
 \boxed{\quad \beta>\tfrac{12}{5}P^4\log(648\pi^3P^6)
             \quad\Longrightarrow\quad R_i>S_i(d)
                  \quad(1\le d\le P).\quad}                          \tag{4}
\]
The bounds are in bare lattice units. Their growth with $P$ matters for the pressure application.

**Proof of (2).** Subtract the constant per plaquette and use the nonnegative action $I=\sum_p(1-\tfrac12\operatorname{tr}(\tau_p U_p))$, with $\tau=-1$ on the twisted torus sheet and $+1$ elsewhere. Within a slab ratio omit the fixed spatial boundary plaquettes. These conventions divide numerator and denominator by the same factor. All measures on free links are product probability Haar before weighting. The untwisted minima are zero. On the periodic torus put unit quaternion $\mathbf i$ on the spatial $i$-cut, $\mathbf j$ on the temporal cut and $1$ elsewhere. Their commutator is $-1$ on the intersection sheet, and all other plaquettes are $1$. Thus the *twisted* torus has minimum zero as well.

On a slab whose endpoint $i$-holonomies are $1,-1$, consider each of the $V/n_i$ cylinders in the $(0,i)$ plane. If $\theta_p\in[0,\pi]$ is the principal angle of $U_p$, then $\sum_{\rm cylinder}\theta_p\ge\pi$. To see this, cut the cylinder along a temporal line. Its boundary word consists of the two endpoint holonomies and that line traversed in both directions. The boundary holonomy is $-1$ because the endpoints are central. Tiling the rectangle expresses that word as a product of conjugated face holonomies or their inverses, by cancelling successive shared edges. The SU(2) bi-invariant distance to the identity is $\theta$, and gives the bound by the triangle inequality. For $m$ angles of sum at least $\pi$,
\[
 \sum(1-\cos\theta_p)\ge m[1-\cos(\pi/m)] .
\]
Decrease angles to sum $\pi$. If $m\ge2$ and one exceeds $\pi/2$, average it with any other angle. Their cosine sum can only increase, since their sum is at most $\pi$ and $\cos a+\cos b=2\cos((a+b)/2)\cos((a-b)/2)$. All angles are now in $[0,\pi/2]$, where $1-\cos$ is convex. The $m=1$ assertion is immediate. The transverse cylinders use distinct faces. Equality is attained with every positive $i$-link at time $t$ equal to $\exp(X\pi t/(n_i d))$, $X^2=-1$, and all other links $1$. The top spatial wall is gauge equivalent to the prescribed central seam by successively gauging its links to the identity up to the wrap. This is an allowed change of variables on the incident temporal links. The twisted slab minimum is exactly $\Delta_i(d)$, including for noncommuting interior fields. For a continuous action on compact full-support probability space, $\int e^{-\beta I}\le e^{-\beta\min I}$ and every fixed open sublevel above the minimum gives the reverse exponential rate. Applying these bounds to the four integrals proves (2).

**Proof of (3)–(4).** Each link ball of angle $r$ has probability $h(r)$. Within the product of such balls about a zero-action field, a signed plaquette has angle at most $4r$, hence cost at most $8r^2$. Use these balls for the twisted torus numerator and the untwisted slab denominator of $S_i$. Bound the untwisted torus integral by $1$ and the twisted slab integral by $e^{-\beta\Delta_i}$. There are $4VN$ free links and $6VN$ faces on the torus. On the slab there are $(4d-3)V$ free links and $(6d-3)V$ nonboundary faces. These counts give, for $0<r\le1$,
\[
 \log(R_i/S_i(d))\ge
 \beta[\Delta_i(d)-96Br^2]-8B\log(1/h(r)).                            \tag{5}
\]
This proves (3). On $P^4$, $m=Pd\ge2$. The chord inequality for $\sin$ on $[0,\pi/4]$ gives $1-\cos(\pi/m)\ge4/m^2$, hence $\Delta_i\ge4P/d\ge4$. At $r=1/(12P^2)$ the loss in (5) is at most $2/3$. The chord on $[0,\pi/2]$ gives $h(r)\ge8r^3/(3\pi^3)=(648\pi^3P^6)^{-1}$. This yields (4). For the oriented one-site torus, $S_i(1)=e^{-2\beta}$ and $R_i$ is the mean of the one affected plaquette's factor $e^{-\beta\operatorname{tr}U_p}\ge e^{-2\beta}$, with strict inequality for $\beta>0$ by full support. At $\beta=0$ both ratios equal one on every shape.


## Two Abelian pins and a repaired comparison

**PROVED (failure of the proposed maximum-set argument).** Write $c=c_i$, $A=K_d(1,1)$, $B_1=K_d(c1,1)$ and $s=B_1/A$. With two slices $d=N/2$ apart the untwisted density is $K_d(u,v)K_d(v,u)$ and the twisted density is $K_d(cu,v)K_d(v,u)$, choosing the first slab for the twist. Symmetry and simultaneous center translation give
\[
 g(1,1)=s,\qquad g(1,c1)=1/s .                                       \tag{6}
\]
For $\mathbb Z_2$ and $U(1)$, $0<s<1$ at every finite $\beta>0$. Indeed, expand each plaquette weight in characters. All coefficients are positive ($\cosh\beta,\sinh\beta$ or $I_k(\beta)>0$). With flat unit walls, summing or integrating free links enforces zero boundary there. The central sign changes the sign of exactly the odd terms. A single fundamental $(0,i)$ cylinder joining the walls is an admissible odd term with strictly positive weight. Strict positivity of the original integral gives the other inequality. Thus (6) refutes constancy on the center-blind maximizing set even for the ferromagnetic Abelian Wilson law. A global center change shifts both pins by the same holonomy.

More precisely, impose unit spatial plaquettes on both slices, and, for $U(1)$, use positive couplings to $\cos(2\theta_L)$ in all three fundamental directions. The relative central holonomy ranges over $a\in(\mathbb Z_2)^3$. Write $A_a=K_d(c^a1,1)$. The two-slice center-blind limit is
\[
       \frac{\sum_a A_{a+e_i}A_a}{\sum_a A_a^2}.                      \tag{7}
\]
Before the physical kernel is inserted, the pins on the slices have independent product Haar measures times their pin weights. Center shifts independently on each slice preserve these measures and transitively permute the eight holonomy classes. Each class consists of a single slice gauge orbit in the maximizing set. Concentration there and gauge invariance thus assign equal *unweighted* limiting masses to the classes. The physical denominator weights the relative classes by $A_a^2$. For a single pin the same global shift removes its central holonomy and the center-blind argument already works. **CITED** for the assertion tested, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-fluxbridge-opus.md` L156–175.

**PROVED (Abelian comparison cone).** On all links take the real characters $f_a(x)=\prod_\ell x_\ell^{a_\ell}$ for $\mathbb Z_2$ and $f_a(x)=\cos(a\cdot x)$, $a\in\mathbb Z^{\#\mathrm{links}}$, for $U(1)$. Products of the latter are nonnegative linear combinations of such cosines. For finite real coefficient lists $J,J'$ with $J_a\ge |J'_a|$, the expectations with densities proportional to $\exp(\sum J_af_a)$ and $\exp(\sum J'_af_a)$ satisfy $\langle f\rangle_J\ge|\langle f\rangle_{J'}|$ for every nonnegative linear combination $f$ of the listed real characters or cosines.

To prove it, the duplicated Haar integral of any product of $f_a(x)\pm f_a(y)$ is nonnegative. For $\mathbb Z_2$ write $y=xz$. The $x$-factor integrates to zero or one and each factor remaining in $z$ is $1\pm f_a(z)\ge0$. For $U(1)$ use the pushforward of independent Haar $u,v$ by $(x,y)=(u+v,u-v)$. This homomorphism is onto, so its image is product Haar. Each plus gives $2\cos(a\cdot u)\cos(a\cdot v)$ and each minus gives $-2\sin(a\cdot u)\sin(a\cdot v)$. The result is a square times $(-1)^{\#\mathrm{minus}}$, and the one-copy integral vanishes for an odd number of sine factors by inversion. In the doubled Gibbs weight the coefficients of $f_a(x)\pm f_a(y)$ are $(J_a\pm J'_a)/2\ge0$. Expand both exponentials absolutely and insert $f(x)\pm f(y)$ to get the assertion. This proof allows a $\pi$ twist of the Wilson term, which flips a real coefficient. A general complex Wilson line or a general phase-shifted cosine would require another cone. The duplication method is due to Ginibre. [Ginibre, *General formulation of Griffiths' inequalities*](https://doi.org/10.1007/BF01646537)

**PROVED (fundamental holonomy pinning).** Select $m_0\mid N$ equally spaced slices, $d=N/m_0$. On *each* selected slice take $O$ to include every spatial plaquette and one straight winding loop for each fundamental spatial cycle, all with positive coefficients. Use the real Wilson sign for $\mathbb Z_2$ and $\cos\theta_p,\cos\theta_L$ for $U(1)$. Use the same insertion $e^{K O}$ in both ensembles. The bare sheet changes only temporal plaquette signs. Hence the cone comparison gives
\[
 \partial_K\log(Z_K^{c_i}/Z_K)=\langle O\rangle_K^{c_i}-\langle O\rangle_K\le0 .
\]
Multiple contributions to the same character can also be kept as separate terms in the doubled expansion. The identity configuration attains the sum of the individual maxima. Every maximizer has unit plaquettes and unit fundamental holonomies independently on every selected slice. Flatness permits elementary plaquette moves, and the three winding generators all have unit holonomy. Parallel transport from a base vertex therefore trivializes the slice. Each slice is therefore pure gauge. Independent slice gauge changes extend to changes of the integrated temporal links and preserve the twisted density. The conditional ratio on the entire maximizing set equals $S_i(d)$, since only one flat-to-flat transfer factor contains the twist. The two slice densities before inserting $e^{KO}$ are continuous and the untwisted one is strictly positive. Outside any neighborhood of the compact maximum set, $O$ is below its maximum by some $\eta>0$. An open set within $\eta/2$ of the maximum has positive Haar mass, so its weight dominates the complement by an exponential factor. Taking $K\to\infty$ proves
\[
                   R_i\ge S_i(d)\qquad(\mathbb Z_2,\ U(1),\ \beta\ge0). \tag{8}
\]
This has constant one on every axis and at every finite spatial shape with the stated periodic cycles. At $\beta=0$ both are one. Winding pins require the accompanying flatness terms to select pure-gauge slices.

**CHECKED (center parity, this row).** Multiplication by a fundamental winding line in direction $i$ anticommutes with $C_i$ and commutes with the other spatial center flips. Exponentiating a nonzero coupling to its real part gives $C_i M_{e^{KO}}C_i^{-1}=M_{e^{K O\circ c_i}}$, which generally differs from $M_{e^{KO}}$. Thus the derivative above is a comparison of two positive configuration-space integrals. A formula using separately invariant odd and even transfer sectors along this path would need a different proof. At $K=0$ the homogeneous transfer commutes with all three flips. The original plaquette and double-winding pins commute at every $K$, but retain the relative classes in (7).


**PROVED (an Abelian insertion that preserves global center symmetry).** One can instead retain the flatness terms and add positive couplings to the real parts of $W_j(t)\overline{W_j(0)}$ for each selected $t\ne0$ and cycle $j$, where $W_j(t)$ is its winding line. For $U(1)$ also use $\cos(2\theta_{L_j(0)})$ on the first slice. These are again real characters or cosines of integer link combinations. The maximizing slices are flat and share a single central holonomy tuple, removable by a global center flip. The same comparison and concentration proof gives (8). Simultaneously translating all pins by a cut flip preserves each relative product. The full-period operator obtained by integrating the intermediate slices consequently commutes with that flip, as seen by translating both endpoints and all integration variables. This argument uses the positive configuration integrals even though the insertion couples different times.

## Noncommuting pins that reverse the pointwise inequality

**PROVED.** For every $P\ge2$ there are an explicit spatial pin $w_\epsilon$ and a neighborhood of positive physical slice probability on which $\rho_1(w)<S_1(P)$ for all sufficiently large $\beta$. This holds also where (4) gives the strict *opposite* ordering for the average. Take constant positive-direction links
\[
 w_1=1,\qquad w_2=\exp(\epsilon X),\qquad w_3=\exp(\epsilon Y),
 \qquad X,Y\ \text{perpendicular unit imaginary quaternions}.
\]
Put $s_P=\sin(\pi/P^2)$, $\epsilon=s_P/(2\pi^2P^3)$ and $\kappa=s_P^4/(8\pi^8P^8)$. Write $I^0(w),I^c(w)$ for the minimum untwisted and twisted slab actions with wall pair $(w,w)$ and $(w,c_1w)$, omitting fixed wall plaquettes. Then
\[
 I^c(w_\epsilon)-I^0(w_\epsilon)\ \ge\ \Delta_1(P)+\kappa .          \tag{9}
\]

**Proof.** A time-independent trial field with temporal links $1$ has cost at most $2P^4\sin^4\epsilon$. Only the $23$ commutators contribute. For unit quaternions $H=\cos\theta+\mathbf n\sin\theta$, $h=\cos b+\mathbf m\sin b$, the Euclidean quaternion norm satisfies
\[
 |Hh-hH|=2|\sin\theta\sin b|\,|\mathbf n\times\mathbf m|.
\]
Also $1-\operatorname{Re}([H,h])=|Hh-hH|^2/2$, since the latter norm equals $|[H,h]-1|$. This gives the trial cost and the commutator estimate below.

In any twisted field the $01$ cylinders still have endpoint holonomies $1,-1$. Put $e=I-\Delta_1(P)\ge0$. All non-$01$ plaquettes together cost at most $e$. On a chosen $01$ cylinder at least one face has angle $\theta\ge\pi/P^2$. If $e<1/4$, *the whole chosen cylinder* costs at most $P^2[1-\cos(\pi/P^2)]+1/4$, because every other cylinder pays its own minimum. This is at most $\pi^2/8+1/4<3/2$, so $\theta<2\pi/3$ and $\sin\theta\ge s_P$.

Transport this face holonomy to a basepoint on the lower wall along the cylinder. One can start at the lower corner of the face, reached with at most $(P-1)+(P-1)$ longitudinal and temporal steps. With the return path and face boundary the resulting based loop $\gamma$ has length at most $4P$. Sweep the entire loop once around transverse period $j=2$ or $3$. The resulting tiled rectangle has at most $4P^2$ faces of types $0j,1j$. By periodicity its boundary holonomy is the commutator of $H=U_\gamma$ with the lower-wall $h_j=\exp(P\epsilon X)$ or $\exp(P\epsilon Y)$, up to inversion and conjugation. Cancelling interior edges in the parameter rectangle before mapping it to the lattice allows repeated edges in the sweep. The omitted $1j$ wall faces all equal $1$, including on the central seam. Each other mixed face has angle at most $\pi\sqrt{e/2}$ by $1-\cos a\ge2a^2/\pi^2$. Hence the angle of the commutator is at most $4P^2\pi\sqrt{e/2}$. For at least one of the perpendicular axes, $|\mathbf n\times\mathbf m|\ge1/\sqrt2$. The angle dominates the chord $|[H,h_j]-1|$, so
\[
 e\ \ge\ \frac{s_P^2\sin^2(P\epsilon)}{4\pi^2P^4}.
\]
The same bound is immediate for $e\ge1/4$. Since $\sin(P\epsilon)\ge2P\epsilon/\pi$ and $\sin\epsilon\le\epsilon$, subtracting the untwisted trial cost gives an excess at least $s_P^2\epsilon^2/(\pi^4P^2)-2P^4\epsilon^4=\kappa$. This proves (9).

**CHECKED (Codex, transverse holonomy transport).** Transporting a straight $j$-winding holonomy past a single $0$- or $1$-edge uses a strip of $P$ distinct mixed faces. Cauchy–Schwarz bounds the sum of their angles by $\pi\sqrt{Pe/2}$ because their total cost is at most $e$. Iterating this transport along $\gamma$ bounds the distance between $h_j$ and $Hh_jH^{-1}$ by $4\pi P\sqrt{Pe/2}$. Comparing with the same commutator chord above gives the stronger denominator $4\pi^2 P^3$ in the lower bound for $e$. This checks the mixed-face estimate with a different summation of the curvature. Both arguments use the cylinder minimum.

**PROVED (finite threshold and physical price).** For $L=(4P-3)P^3$, $Q=(6P-3)P^3$, set $a=\kappa/(32Q)$. In a product of radius-$a$ balls about any slab minimizer the action can increase by at most $4Qa$, since the trace cosine is 1-Lipschitz in angle and each face has four edges. Upper-bound the two numerator integrals of $\rho_1(w_\epsilon)/S_1(P)$ by their maximum integrands and lower-bound its denominators on those balls. Thus
\[
 \log\frac{\rho_1(w_\epsilon)}{S_1(P)}
 \le-\beta(\kappa-8Qa)+2L\log(1/h(a)) .
\]
For $\beta>8L\log(1/h(a))/\kappa$ this is at most $-\beta\kappa/2$. Let $\mathcal B$ be the gauge saturation of the product of open link balls about $w_\epsilon$ of radius
\[
       t=\min\{\kappa/(48P^3),\ \sin^4\epsilon/4\}.
\]
Changing a wall within those balls changes each log kernel in the omitted-wall convention by at most $6\beta P^3t$, counting the two endpoint layers. Consequently $\rho_1(w)/S_1(P)\le e^{-\beta\kappa/4}$ throughout $\mathcal B$ at that threshold. The physical probability is positive by full support. On the same event every $23$ plaquette of this slice costs at least $\sin^4\epsilon$, since its original cost was $2\sin^4\epsilon$ and its change is at most $4t$. For every $\beta$, with $b=\sin^2\epsilon/\sqrt{96P}$, the actual torus measure gives
\[
 \begin{split}
 \mu(\mathcal B)&\le\min\{1,h(b)^{-4P^4}\exp[-\beta P^3\sin^4\epsilon/2]\},\\
 \mathbb E_\mu[(S_1(P)-\rho_1(w))_+\,{\bf1}_{\mathcal B}]
 &\le S_1(P)\,\mu(\mathcal B).                                       \tag{10}
 \end{split}
\]
Indeed, integrate the numerator with its forced slice cost and bound the untwisted torus denominator on balls about the identity, where the total cost is at most $48P^4b^2$. At fixed $P$, the sharper upper exponential rate for $\mu(\mathcal B)$ is $-P^3\sin^4\epsilon$ or lower, since the denominator has rate zero. This prices this particular open set. It gives no bound of comparable size for the union of all violating pins at physical cutoffs.


**PROVED (one named box and coupling).** Take $P=4$, $\beta=2^{68}$ and the $\epsilon$ above. This is an explicit pointwise counterexample and an explicit strict success of the averaged inequality in the same isotropic law. The chord bound gives $s_4=\sin(\pi/16)\ge1/8$. Since $\pi<4$, $\kappa>2^{-47}$. Using $32Q<2^{16}$ gives $a>2^{-63}$, and $h(a)>a^3/32>2^{-194}$. Hence $8L\log(1/h(a))/\kappa<8L\cdot194\cdot2^{47}<2^{68}$. Also $648\pi^3 4^6<2^{28}$ and $(12/5)4^4\cdot28<2^{68}$, so (4) applies. These estimates use $\log2<1$. The kernel check below verifies the integer margins.

## What positivity gives in SU(2)

**PROVED (one noncentral holonomy, including at $\beta=1$).** Let $w_g$ be a flat spatial pin with holonomy $g=e^{\theta X}$ in the tested direction and the identity in the other two. Write $D(g)=1-K_d(c_iw_g,w_g)/K_d(w_g,w_g)$ and $q_i$ for the single-wall variance in the holonomy angle. For every $\beta\ge0$ and $q_i\le1$,
\[
                         D(g)\le D(1)\quad\hbox{for all }g .          \tag{11}
\]
For arbitrary $q_i$, $D(g)\le2q_i$. On $P^4$ at $\beta=1$, $d=P$, $P\ge3$, the exact comparison $D(g)\le D(1)$ also holds throughout $|\operatorname{tr}(g)/2|\le \exp(-\pi^2P/8)$, without a bound on $q_i$.

In detail, transferring along the spatial $i$ cycle gives a normalized joint sum $K_d(w_g,w_h)/K_d(1,1)=\sum p_{jk}u_j(g)u_k(h)$, $u_j=\chi_j/(2j+1)$. The two endpoint rotations commute with this transfer. It is positive because the free-link Wilson convolutions have nonnegative eigenvalues, the intermediate site-frame integration projects onto gauge invariants, and the section weight enters as positive multiplication on both sides. Taking the trace on the joint spin multiplicities gives $p_{jk}\ge0$ with sum one. The simultaneous central endpoint rotation is an interior gauge transformation, so $2j,2k$ have equal parity. Time reflection exchanges the endpoints. This proof goes around $n_i$ sections and permits unequal transverse periods. Inside each pair the magnetic weights $k_b,k_t$ are independent and centered, each uniform on the corresponding list $-2j,-2j+2,\ldots,2j$ or $-2k,\ldots,2k$. Thus $\mathbb E k_b^2=\mathbb E k_t^2=q_i$. **CITED** for the crossed trace and joint characters, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-wallfloor-astra62.md` L23–47.

For half-integer spin of even dimension $2l$, $|u_j(g)|=|\cos\theta\,\sin(2l\theta)/(l\sin(2\theta))|\le|\cos\theta|$, with continuous values at the endpoints. The odd part of the diagonal at $w_g$, divided by the full flat diagonal, is at most $\cos^2\theta$ times its odd fraction at $1$. Meanwhile $k_b+k_t$ is even, so
\[
 1-\frac{K_d(w_g,w_g)}{K_d(1,1)}
 =2\mathbb E\sin^2((k_b+k_t)\theta/2)\le q_i\sin^2\theta .
\]
Here $|\sin(l\theta)|\le |l\sin\theta|$ for integer $l$ and the mixed second moment is zero. If $q_i\le1$ the denominator is at least $\cos^2\theta$ times the flat diagonal. At $\cos\theta=0$ the odd numerator vanishes. This proves (11). The flat odd fraction is at most $q_i$ since an odd magnetic weight has square at least one. For $q_i>1$, $D(g)\le1$ suffices for the stated stiffness bound.

For the unconditional interval reduce to $0\le\theta\le\pi/2$ by center translation and conjugation. Spread $g$ over the $i$-links of each wall, with angle $\theta/P$ per link. Only the $2P^3$ adjacent $(0,i)$ plaquettes change for $d=P\ge2$. Under the identity-wall measure each plaquette word, cyclically based at the insertion, has vanishing mean vector part by simultaneous conjugation. Its scalar part is at most one. Jensen's inequality for the exponential of the action change gives $K_P(w_g,w_g)/K_P(1,1)\ge\exp[-2\beta P^3(1-\cos(\theta/P))]\ge\exp(-\beta P\theta^2)$. At $\beta=1$ this dominates $\cos^2\theta$ throughout the asserted interval. These bounds cover a family of exact flat pins of zero slice measure.

At $\theta=\pi/2$ the same example gives some physical pins at $\beta=1$ with strict favorable ordering. Here $w_g$ and $c_iw_g$ are gauge equivalent, so $\rho_i(w_g)=1$. For $\beta>0$ the crossed transfer is injective on gauge invariants: every one-link Wilson convolution eigenvalue is positive, and multiplication by the square root of the section weight is invertible. A matrix element of a straight temporal transporter between walls is a nonzero interior-gauge-invariant function in the half-integer wall sector. Its sector therefore has positive trace weight, giving $S_i(P)<1$. In a product of link balls about $w_g$ of radius $t=\min\{1,-\log S_i(P)/(24\beta P^3)\}$, the endpoint Lipschitz estimate used for (10) gives $\rho_i\ge\sqrt{S_i(P)}>S_i(P)$. This open set has $\mu$ mass at least $e^{-18\beta P^3}h(t)^{3P^3}$. Indeed, at most $9P^3$ plaquettes meet the slice, so its conditional density given the other links is at least $e^{-18\beta P^3}$ relative to product Haar. This lower bound alone need not offset the adverse pins.

**PROVED (the sign at a physical SO(3) background).** In either geometry $X=T$ (torus) or $X=S$ (slab with identity walls), place the sign sheet $\tau$ on the temporal layer adjacent to the seam. Lifting the quotient links $h$ to SU(2) representatives leaves independent uniform link signs $\sigma$, with the boundary signs fixed. Set $a_p=|\operatorname{tr}\widetilde U_p/2|$ and $\eta_p=\operatorname{sign}(\operatorname{tr}\widetilde U_p)$, choosing either sign when $a_p=0$. For $\xi=1,\tau$ write
\[
 \begin{split}
 Q_X(\xi,h)&=\mathbb E_\sigma
  \exp\!\left(\beta\sum_p a_p\eta_p\xi_p(\delta\sigma)_p\right)\\
 &=\prod_p\cosh(\beta a_p)
 \sum_{\partial_{\rm free}S=0}\prod_{p\in S}\eta_p\xi_p\tanh(\beta a_p).
 \end{split}                                                         \tag{12}
\]
Here $(\delta\sigma)_p$ is the product of the four link signs, and $\partial_{\rm free}S=0$ means even incidence at every integrated link. This follows by expanding each center factor and summing the signs. Changing lifts multiplies $\eta$ by a free-link coboundary and preserves (12). The plaquette character coefficients of the SU(2) Wilson factor are positive. The background signs in (12) survive on closed or boundary-relative sheets. A negative cube product is one obstruction, while global sheet signs can persist with **every** cube product positive.

With $r_X(h)=Q_X(\tau,h)/Q_X(1,h)$ and the physical quotient law $\nu_X(dh)=Q_X(1,h)\,dh/\int Q_X(1,h)\,dh$ one obtains
\[
 R_i-S_i(d)=\int [r_T(h)-r_S(h')]\ \nu_T(dh)\nu_S(dh').             \tag{13}
\]
At $\eta=1$ and every $a_p>0$, the straight odd torus or relative cylinder in (12) proves $r_X<1$ for $\beta>0$. At $\eta=\tau$ the two center partitions exchange places and $r_X>1$. The identity fields realize the first case. The torus commutator construction in (2) realizes the second. On the slab gauge the minimizing ramp to the central seam, then reset that boundary's seam links to $+1$ while holding the free links fixed. All the original plaquette traces were positive for $n_i d>2$ and exactly the adjacent sheet's signs flip. Thus the second case also occurs with the prescribed unit walls. These patterns are closed, and local continuous lifts give open neighborhoods with the same patterns up to coboundary. The quotient laws give each such neighborhood positive mass. Consequently the integrand in (13) has **both signs** at $\beta=1$ and, more generally, at every $\beta>0$ for $n_i d>2$. This is a counterexample to pointwise domination in this background disintegration. Here a background contains the quotient links of an entire geometry. Its conditional ratio can exceed one even though the one-slice ratio in (1) is at most one. The two geometries have different physical densities. Comparing with an all-positive center model at each background would also change those densities.

**PROVED (a reflected comparison that keeps its sectors).** On *one* slice take a center-invariant $O$ equal to the sum of the normalized spatial plaquette traces and squared normalized traces of three fundamental winding lines (all coefficients positive). Its maximizers are flat slices with central holonomies. They form a single orbit under slice gauge and the three global flips, so the $K\to\infty$ ratio is $S_i(N)$. For $\mu_K\propto e^{KO}\mu$ the exact signed quantity at $\beta=1$ is
\[
 R_i-S_i(N)=-\int_0^\infty {\rm Cov}_{\mu_K}(\rho_i,O)\,dK.          \tag{14}
\]
The integral is the limit of finite increments. The derivative is an ordinary bounded-observable covariance. With $z_\pm=\operatorname{Tr}(\Pi_\pm M_{e^{KO}}T^N)$, it is $2z_+z_- (\langle O\rangle_+-\langle O\rangle_-)/(z_++z_-)^2$ when both sectors occur. This time the multiplication commutes with $C_i$ and the sector diagonals are nonnegative. The reflection/Gram inequality leading to (1) bounds each odd diagonal by its full diagonal. It supplies no ordering of the two sector averages of $O$. The pointwise reversals and (13)–(14) leave the sign of (1) at $\beta=1$ unresolved.


## A physical bound on all adverse pins at small $\beta$

**PROVED.** There is a positive representation giving a price in the original torus law. For $N,n_i\ge3$ (and the other spatial periods at least three), set $A_\perp=V/n_i$, $M=n_iN$. At every $\beta\ge0$,
\[
 \mathbb E_\mu[(S_i(N)-\rho_i(w))_+]\le\delta_i:=1-R_i
 \le \min\{1,\ A_\perp[400(1-e^{-2\beta})]^M\}.                    \tag{15}
\]
This proves a volume-uniform charged budget on a small bare-coupling interval below. At $\beta=1$ the right-hand side gives only $1$.

**Proof.** In (12) use the positive expansion
\[
 e^{\beta a v}=e^{-\beta a}[1+(e^{2\beta a}-1){\bf1}_{v=1}],
 \qquad v=\eta_p\xi_p(\delta\sigma)_p .
\]
Call the set of chosen indicator terms $A$. Let $G$ be the event that $\tau$ restricted to $A$ is a link coboundary. For every such $A,h$, translating the center-link variables by the corresponding signs makes the untwisted and twisted unnormalized weights of $A$ equal. Thus $Z\,\Pr_1(G)=Z^{c_i}\Pr_\tau(G)$ for the two augmented Wilson laws. The empty set has positive weight. Since $\Pr_\tau(G)\le1$, $\delta_i\le\Pr_1(G^c)$.

Over $\mathbb F_2$, a vector outside the image of the link-to-face map on $A$ has a linear functional annihilating that image and taking value one on the vector (extend a basis). The functional is a set of faces in $A$ with zero link boundary and odd intersection with the sheet. It has an edge-connected component that is itself a cycle with odd intersection. Project the component to the $(0,i)$ torus modulo two. Only parallel faces survive as two-cells. The projected boundary vanishes, so neighboring face coefficients agree. One is odd by the sheet intersection. Thus the projection covers all $M$ base faces and includes a face over a chosen base face, with $A_\perp$ candidate roots. The component has a connected subset of exactly $M$ faces containing that root.

Conditional on the original untwisted physical field, face activations are independent and each occurs with probability at most $1-e^{-2\beta}$ (zero for a negative trace). The face adjacency graph has degree at most $4(6-1)=20$. A depth-first traversal of a spanning tree visits a rooted connected $M$-set in $2(M-1)$ steps. Thus at most $20^{2(M-1)}$ such sets occur per root. The union bound and the conditional activation estimate give (15). The first inequality of (15) follows from $S_i(N)\le1$ and $0<\rho_i\le1$.

The same expansion on the unit-wall slab takes coboundaries of free links and allows the obstructing surface to end on the walls. Let $b_X^\xi=\Pr_{X,\xi}(G^c)$ for either geometry. The equality on $G$ gives the exact physical deficit $(b_X^1-b_X^\tau)/(1-b_X^\tau)$. The comparison at order-one coupling therefore requires control of twisted and untwisted weights of winding surfaces, where the denominator is the actual twisted probability of $G$.

**PROVED (four spatial shapes).** For time period $N=D\ge3$ and any of the spatial shapes $(2D)^jD^{3-j}$, insert $A_\perp\le4D^2$, $M\ge D^2$ and $400(1-e^{-2\beta})\le800\beta$ in (15). At the common bare couplings $0\le\beta\le1/6400$,
\[
             \sum_{i=1}^3\delta_i\le 12D^2\,8^{-D^2}<2/6001 .        \tag{16}
\]
Indeed $m/8^m$ decreases for positive integers and the last comparison at $m=9$ is checked below. Equation (16) pays the *periodic* charged budget directly. It also bounds any one-sided error of the slab comparison there. It gives neither a unit-constant comparison on that entire interval nor evidence that a calibrated cutoff lies in it.

## Two controls

**CHECKED (analytic derivation by this row).** In two dimensions let $A=n_iN$, $d=N$, $l_j=2j+1$ and $v_j=I_{2j+1}(\beta)/I_1(\beta)$ with the limiting values at $\beta=0$. The exact cylinder kernel on boundary holonomies $g,h$, after dividing out the trivial plaquette coefficient, is $\sum_j v_j^A\chi_j(g)\overline{\chi_j(h)}$. To derive this, expand a normalized plaquette as $\sum_j l_j v_j\chi_j$. Integrating a ring of temporal links contracts the two matrix coefficients at each link by Schur orthogonality, giving $v_j^{n_i}\chi_j(g)\overline{\chi_j(h)}$. Sewing rings integrates out a Haar spatial holonomy, and $\int\overline{\chi_j}\chi_k=\delta_{jk}$. Closing the last ring gives weight $v_j^A$. In particular
\[
 R_{\rm 2D}=\frac{\sum_j(-1)^{2j}v_j^A}{\sum_jv_j^A},
 \qquad S_{\rm 2D}=\frac{\sum_j(-1)^{2j}l_j^2v_j^A}{\sum_j l_j^2v_j^A}.
\]
The factor $l_j^2$ comes from the two flat boundaries. **CITED** for the coefficient computation and the earlier numerical control, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-checkwallcharge-astra62.md` L50–69 and `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmteh-fluxbridge/g4_2d.py` L5–21.

**PROVED (leading four-dimensional term at fixed size).** On $P^4$, $P\ge3$, $d=P$, let $u=I_2(\beta)/I_1(\beta)=\beta/4+O(\beta^3)$ and $M=P^2$. Then
\[
 \delta_i=2P^2u^M+O_P(\beta^{M+1}),\qquad
 1-S_i(P)=8P^2u^M+O_P(\beta^{M+1}).                                \tag{17}
\]
Consequently $R_i>S_i(P)$ for all sufficiently small positive $\beta$ at each fixed $P$, and the ratio of deficits tends to $1/4$. In the fixed-volume Taylor expansion the faces with odd multiplicity must have even incidence at every free link by Haar invariance under $U_\ell\mapsto-U_\ell$. Only odd intersection with $\tau$ contributes to the difference. The projection argument for (15) works also for the slab, now allowing boundary in the two fixed walls. In the projected *relative* cylinder the interior edges still equate the coefficients of all neighboring base faces. Thus at least $M$ odd faces are necessary. At order $M$ each base face has one parallel lift, with no other insertions. Even incidence at shared free edges forces identical transverse location across neighboring base faces, both around the $i$ cycle and across interior times. There are $P^2$ straight supports. On each, the leading fundamental term contracts to $u^M$ for a torus and $4u^M$ for a cylinder by the two-dimensional ring computation. The odd sign difference doubles either result. The untwisted denominators start at one and the finite-box Wilson integrals are analytic with bounded Taylor remainders on a neighborhood of zero. This proves (17) without taking a volume-uniform strong-coupling limit. **CITED** for the earlier leading control, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-fluxbridge-opus.md` L87–116.


## Directional stiffness and the pressure budget

**PROVED (rectangular normalization).** Put $e^{\theta X}$ on all positive $i$-links at one wall and $1$ at the far wall. Define $H_i=(d/V)\partial_\theta^2[-\log K_d]_{\theta=0}$ for this uniform boundary field. The periodic site frame $e^{x_i\theta X}$ on representatives $0,\ldots,n_i-1$ removes the twist from internal wall links and puts $e^{n_i\theta X}$ on the wrap. Thus, with the same magnetic-weight variance as in (11),
\[
 H_i=\frac{d n_i^2}{V}q_i,\qquad
 1-S_i(d)=2\Pr(k_b\ {\rm odd})=2p_{\rm half}
 \le 2q_i=\frac{2V}{d n_i^2}H_i .                                   \tag{18}
\]
Indeed the flat-wall function divided by its value at the identity is the characteristic function of $k_b$. It is even, its negative log curvature at zero is the variance, and evaluation at $\pi$ is the parity sign. Odd $k_b$ corresponds exactly to half-integer spin. This gives $2(n/d)H$ on a cube. For $U(1)$ the same chain rule holds with integer Fourier weights, whose nonnegativity follows directly from the flat-wall plaquette expansion. **CITED** for the checked cubic convention, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-checkwallcharge-astra62.md` L46–69 and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-fluxbridge-opus.md` L39–54.

**PROVED (budget).** At $K=0$ let $e\in\mathbb F_2^3$ index the joint spatial center characters with spectral probabilities $\operatorname{Tr}(P_eT^N)/Z$. Positivity of $T^N$ gives a probability law. Thus $\delta_i=2\Pr(e_i=1)$, and $1-Z^{c^z}/Z=2\Pr(e\cdot z=1)\le\sum_{i:z_i=1}\delta_i$. In particular the factor for a combined Abelian twist on a cube in (8) is at most three. Put $p=\Pr(e\ne0)$. Then
\[
 p\le\tfrac12\sum_i\delta_i,\qquad
 \sum_i\delta_i\le2/6001\ \Longrightarrow\
 Z_{\rm charged}/Z_{\rm neutral}=p/(1-p)\le1/6000 .                  \tag{19}
\]
More generally, if $\delta_i\le C_i(1-S_i(d))+\varepsilon_i$ with nonnegative constants and errors on a common cutoff, (18) pays the charged budget whenever $\sum_i[C_iV H_i/(d n_i^2)+\varepsilon_i/2]\le1/6001$. For $d=n=N=P$, $C_i=1$ and zero errors, isotropy gives $H\le1/18003$ as a sufficient test. At $N=d=D$ and spatial shape $(2D)^jD^{3-j}$ the multipliers $V/(d n_i^2)$ are $2^{j-2}$ on the $j$ long axes and $2^j$ on the other axes, with absent axis types omitted.

The large-$\beta$ comparison has $C_i=1$, $\varepsilon_i=0$. At fixed shape $S_i(d)$ actually tends to zero there. More explicitly, the same balls as in (3) give $\log S_i(d)\le-\beta[\Delta_i-48B r_i^2]+4B\log(1/h(r_i))<-\beta\Delta_i/2$ throughout (3). The total adverse contribution is then at most $S_i(d)$ for $d=N$, while the flat deficit itself is large. The separate bound (16) pays (19) on all four shapes in its stated small-$\beta$ interval. The split pressure application also requires $\Theta_{\rm neutral}\le1/7688$ on each shape at the **same** $D,\beta$. The calibrated problem uses $D=rL^K$ with one fixed $r$ and a common infinite set of cutoffs. Then $(1+\Theta_{\rm all})=(1+\Theta_{\rm neutral})(1+Z_{\rm charged}/Z_{\rm neutral})$ gives $\Theta_{\rm all}<3/10000$. The cited row has a separate strong-coupling control. This probe establishes neither small slab stiffness nor the neutral bound on a calibrated family. **CITED** for the split and calibration requirement, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-nexitc-astra62.md` L313–355, especially (10), and L409–420 for its small-coupling control.

**CITED (direction of the literature implication).** For a planar fundamental rectangular loop $C$ in the $(0,i)$ plane, the Tomboulis–Yaffe inequality as stated by Kanazawa gives $\langle W(C)\rangle\le2(\delta_i/2)^{A_C/(N n_i)}$ in its periodic reflection-positive setting. A small periodic twist deficit supplies an upper bound on the charged loop. Using this inequality to bound the deficit from above, or to control the neutral spectrum, would reverse or change its conclusion. `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-litneutral-luna.md` L39–53. [Kanazawa, §2.1, Theorem 1, Eq. (4)](https://arxiv.org/html/0808.3442v3#S2.SS1)

## Verification and the remaining integral

**CHECKED (this row).** The analytic checks use the pinned sources. The separate team-lead clone named in the brief was unavailable on this machine. The requested notes are present in this checkout at the stated revision. No Monte Carlo or truncated character sum enters a proof. The replay used the designated Mac mini and its row-specific replay folder. The SSH alias failed name resolution and authenticated loopback SSH was unavailable, so the kernel was invoked directly on the Mini. The mounted prior-row replay source matched its pinned repository copy. Free memory was 67 percent before launch. Lean 4.36.0 ran with `-j1 -M 4000` and exit status zero. The kernel reported the following five `#print axioms` lines. The analytic comparison and the pointwise counterexample have written proofs above. They have not undergone independent line-by-line review. Source and transcript are `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtei-periodicflux/R2277Checks.lean` and `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtei-periodicflux/lean.out`.

~~~text
'R2277.twistCommutator' does not depend on any axioms
'R2277.namedPinWitness' does not depend on any axioms
'R2277.chargeUnion' does not depend on any axioms
'R2277.splitBudget' does not depend on any axioms
'R2277.activationBudget' does not depend on any axioms
~~~

**ARGUED (remaining scope).** At $\beta=1$ and $d=N=P$ the unresolved estimate is whether $\int(r_S-r_T)_+\,d\nu_Td\nu_S\le\int(r_T-r_S)_+\,d\nu_Td\nu_S$ in (13), uniformly in $P$. An upper bound on the excess of the left integral would also suffice if it fits (19). Equation (10) prices one family of adverse physical pins. Equation (15) loses area decay before $\beta=1$. The total excess in (13) and a volume-independent multiplicative bound at that coupling or on the calibrated sequence both remain open.

RESULT: PROVED strict averaged SU(2) comparison in the explicit size-dependent large-β window (3)–(4) and at sufficiently small positive β for each fixed cubic P≥3. PROVED failure of pointwise dominance on positive-probability pins even where the average passes, the Abelian fundamental-loop repair for all β, and the periodic charged budget for D≥3 and β≤1/6400 on all four shapes. The all-P averaged estimate at β=1 and the calibrated split pressure entrance remain open. The first unproved step is control of the signed physical mass in (13) at those couplings.
