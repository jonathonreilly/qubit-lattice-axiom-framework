# Repo search

Row 2014, research at `0a809b853`. This note grants no status. The lead's November 8 search of main and PRs 10114, 10133, 10134 and 10141 covers earlier RG questions. Row 2008 searched those refs for the invariant bridge. I checked PR 10114 at `f76f6c649`. `MASS_GAP_LOCAL_BLOCK_ASTRA.md` 145–166 bounds one correlation from below, and `MASS_GAP_CONSTRUCTION_ASTRA.md` 170–215 gives a cylinder rate that decreases with volume. On main at `8b11ae2bb`, `research/mass-gap/library/gap-skeleton-max.md` 190–196 asks for a ground-state log-Sobolev inequality. The nearest results for this law are in rows 2005 and 2009. The target prior file is absent. Searches in `lean/` and the open registry found no estimate or competing owner. [Lead's search](prior/repo-search-2026-11-08.md) · [Guide 2008](gap-gbn-guide-astra62.md)

**CITED.** Row 2005 §4 defines G-BN. Check 2007 treats the induction and the two end laws. Row 2009 gives the sole remaining hypothesis (a), the invariant Haar gap of 12, and criteria (12) and (15). Check 1206, Step 3, treats the four-edge minimum. The parallel check 2013 has no output file at this pin. The numerical studies in rows 2008, 2010 and 2012 supply no premise here. [Row 2005](gap-crux-after-bn-fable.md) · [Check 2007](gap-crux-after-bn-check-astra62.md) · [Row 2009](gap-gbn-astra62.md) · [Check 1206](gap-agy-argon-check-opus.md)

**CITED.** I use the alternating abelian link variation from row 2009 (11). Row 812 §5.1, checked in 815, uses a related mode at a central field where every invariant gradient vanishes. Row 957 §7a tested the horizontal Hessian numerically in four dimensions. Row 1409 (10) treats a block map and a fixed regular orbit at large coupling. Its check is row **1411** in the pinned FINISH table. [Row 812](gap-gamma2-astra.md) · [Check 815](gap-gamma2-check-opus.md) · [Row 957](gap-ps-disint-max.md) · [Row 1409](gap-c7-submersion-astra62.md) · [Check 1411](gap-c7-submersion-check-opus.md)

## The bridge and the curvature test

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, give the one-link convolution, temporal Haar projection and conditional layer law in the outline at `31a47c543775`, lines 2197–2231, 2315–2335 and 2456–2498. Chunk 02 indexes GL3, GL8 and GL13–14. CA-I 47616–47634 uses Tadeusz Balaban's CMP 96 positivity result for a constrained quadratic form at the trivial background. [Outline index](sa-index/README.md) · [CA-I index](sa-index/ca-4.12-4.19/README.md)

**Setting.** Write $M=(S^3)^E$ with unit-round link metrics, one positive link per edge and product Haar measure $d\sigma$. Put $F_P(w)=\operatorname{Re}w_P$, $S=\sum_P F_P$, and sum each spatial plaquette once. For end fields $x,y$ use row 2009's density

$$
k(x,w)=\int \exp(\beta\langle x^h,w\rangle)\,dh,\qquad
A(w)=\beta S(w)+\log k(x,w)+\log k(y,w),\qquad
d\bar\nu_{xy}=Z^{-1}e^{A(w)}d\sigma(w).
$$

Here $dh$ is product Haar on vertex gauges, $x^h_{zz'}=h_zx_{zz'}h_{z'}^{-1}$ and the scalar product sums Euclidean quaternion scalar products over links. The target is a common $a<1/2$ such that, for every torus in the family, every $x,y$ and every smooth invariant $f$,
\[
       |\nabla_x(\bar\nu_{xy} f)|\le a\,(\bar\nu_{xy}|\nabla f|^2)^{1/2}.
\]
Row 2009 (12) would suffice if $(48r^4+M_{xy})/\gamma_{xy}$ had supremum below $1/2$. Here $\gamma_{xy}$ is the invariant Poincaré gap and $r$ is the one-link mean defined below. The term $M_{xy}$ bounds the bridge root mean square of $\nabla_w\partial_{x,v}[\log k-4r^4\sum_P F_P(x)F_P(w)]$ over unit $v$. I tried pointwise curvature for the gap and an absolute expansion of the hopping integral for the remainder. Both methods meet explicit obstructions at $51/50$.

**PROVED.** For a tangent $X$, follow the product geodesic of initial speed $X$. Then $w_e''(0)=-|X_e|^2 w_e$. Differentiating the log integral twice gives the mean of the second derivative of its exponent plus the variance of the first. The scalar product of two unit quaternions is at most one. Hence, for every pin, every field and every $X$,

$$
\operatorname{Hess}_w\log k(x,w)(X,X)\ge-\beta |X|^2. \tag{1}
$$

Use the symmetric diffusion generator $\mathcal L=\Delta+\nabla A\cdot\nabla$ and its pointwise quadratic form $\Gamma_2(f)=\tfrac12\mathcal L|\nabla f|^2-\langle\nabla f,\nabla\mathcal L f\rangle$. In an orthonormal normal frame the second derivatives of $f$ contribute $|\operatorname{Hess} f|^2$. Commuting the two covariant derivatives on the gradient leaves $\operatorname{Ric}(\nabla f,\nabla f)$. In the drift term the two occurrences of $\operatorname{Hess} f(\nabla A,\nabla f)$ cancel. Each unit three-sphere has sectional curvature one by the Gauss equation and has two planes through each unit direction in an orthonormal frame. The product Ricci form is therefore $2g$. In particular

$$
\Gamma_2(f)=|\operatorname{Hess}f|^2+2|\nabla f|^2-\operatorname{Hess}A(\nabla f,\nabla f). \tag{2}
$$

One way to prove the gap in row 2009 (12) would bound (2) below by $\rho|\nabla f|^2$ with $\rho>0$ for all smooth **gauge-invariant** tests. This uses the actual bridge generator on those functions. The counterexample below includes the full Hessian square.

## An invariant test at fixed flux

**PROVED.** Put $\theta=3\pi/4$. On every three-torus whose periods are multiples of eight, there are a field $w^*$ and a smooth invariant $f$ such that, for **every pair** $x,y$,
\[
 \frac{\Gamma_2(f)(w^*)}{|\nabla f(w^*)|^2}
 \ \le\ 6-(6\sqrt2-2)\beta .                                      \tag{3}
\]
In particular the right side is less than $-1/2$ at $\beta=51/50$. Indeed $\sqrt2>7/5$ by squaring, so it is less than $6-(32/5)(51/50)=-66/125$.

Fix an imaginary unit quaternion $i$. Assign the positive links the angles $\phi_j(z)=\theta\sum_{k<j}z_k$ and set $w^*_{z,j}=\exp(i\phi_j(z))$. The angles give periodic links since $8\theta$ is a multiple of $2\pi$. Each oriented $jk$ plaquette, with $j<k$, has holonomy $\exp(i\theta)$. For an array of link angles $b$, denote its oriented sum around a face by
\[
 (db)_{jk}(z)=b_j(z)+b_k(z+\hat j)-b_j(z+\hat k)-b_k(z).
\]
Use counting inner products and write $d^*$ for the transpose. Set $\epsilon_z=(-1)^{z_1+z_2+z_3}$, $b_j(z)=\epsilon_z c_j$ with $(c_1,c_2,c_3)=(1,-1,0)$, and $a=db$. Thus $a_{jk}(z)=2\epsilon_z(c_j-c_k)$. In $d^*a$ the two faces in the $jk$ plane meeting a $j$ link give $4\epsilon_z(c_j-c_k)$, also when $k<j$ after the orientation sign. Summing over $k\ne j$ gives $d^*a=12b$. In particular
\[
 |d^*a|^2=12|a|^2,\qquad |d(d^*a)|^2=12|d^*a|^2.                 \tag{4}
\]
The *unsigned* sum of $a_P$ over faces at any edge is zero. In each plane their base sites differ by one step and their signs are opposite.

Choose a smooth scalar $\psi$ with the first two derivatives of $\arccos$ at $\cos\theta$. For instance take the quadratic Taylor polynomial of $\arccos$ there. Use the invariant test $f(w)=\sum_P a_P\psi(F_P(w))$. At $w^*$ its first derivative acts on the $i$ component of link motion by the oriented face sum. Motions perpendicular to $i$ give zero first derivative of a real holonomy. Thus $X=\nabla f$ has link angle components $d^*a$ and no perpendicular component. Its length is positive. Along the product geodesic of speed $X$ all links still commute. Each face angle changes linearly at rate $(d(d^*a))_P$. It follows that
\[
 \operatorname{Hess}S(X,X)=-\cos\theta\, |d(d^*a)|^2
                         =6\sqrt2\,|X|^2.                          \tag{5}
\]

Here are all the Hessian terms for $f$. Use a translated orthonormal basis $(i,j,k)$ at each link, and write $i^\perp=\operatorname{span}(j,k)$ in that basis.

- On a single link, $F_P$ is a real linear coordinate on $S^3$, including when the link occurs inverted. Its Hessian is $-F_P g$ by the great-circle equation. Since $(\arccos(\cos t))''=0$ near $\theta$, the $i,i$ entry of $\operatorname{Hess}\psi(F_P)$ is zero. The $i^\perp$ block is $\cot\theta$ times the identity. The mixed entries are zero. The unsigned cancellation following (4) makes the summed single-link block of $f$ zero.
- For two distinct links of one plaquette the double derivative of $F_P$ inserts one imaginary quaternion at each link. Moving the two insertions around the product puts its real part in the form $\operatorname{Re}(uv e^{i\theta})$. This can change signs, rotate the two frames about $i$, or exchange their order. All three operations preserve the squared norm of the block. With $u,v\in i^\perp$, the real part of $uv$ is $-u\cdot v$ and its $i$ component is the oriented area of $(u,v)$. The resulting two-by-two matrix is orthogonal, since its two coefficients are $\cos\theta$ and $\sin\theta$ up to signs. Each transverse first derivative of $F_P$ is zero. The squared norm of this block for $\psi(F_P)$ is therefore $2/\sin^2\theta$. A single transverse insertion with an axial one has zero real part. Two axial derivatives of $\psi(F_P)$ also give zero, since locally its first two angle derivatives are those of the angle itself.
- Two distinct links belong together to at most one elementary square on these tori. There are twelve ordered distinct-link blocks per face. Hence
\[
 |\operatorname{Hess}f|^2=\frac{24}{\sin^2\theta}|a|^2
                          =4|X|^2.                                 \tag{6}
\]
Equations (1), (2), (5) and (6) prove (3). The cost $4|X|^2$ includes the derivatives in the two noncommuting colour directions.

The field used in (3) has a continuous stabilizer. The next argument puts the defect in the bridge measure, including on regular orbits, with no restriction modulo eight on the spatial periods.

## The defect under the bridge law

**PROVED.** Fix $\beta>6/(6\sqrt2-2)$ and choose
\[
                 0<\delta<(6\sqrt2-2)\beta-6.                     \tag{7}
\]
At $51/50$ one can take $\delta=1/2$. There are an integer $s$ and a number $p>0$, depending only on $\beta,\delta$, with the following property. Take spatial periods $n_i\ge 2s$, put $N=n_1n_2n_3$ and $J=\prod_i\lfloor n_i/s\rfloor-1$. For **every** pair of pins there is a fixed list of $J$ local invariant tests. Except on an event of probability at most
\[
                   \exp[-p(1/2-e^{-1})J],                         \tag{8}
\]
at least $pJ/2$ of their gradients are nonzero and orthogonal. At that field, every linear combination $g$ of those tests satisfies
\[
                  \Gamma_2(g)\le-\delta|\nabla g|^2.              \tag{9}
\]
The same list works for every pin pair. In particular $J\ge N/(8s^3)-1$.

**Cut out a finite test.** Define the local upper bound
\[
 T_\beta(f)=|\operatorname{Hess}f|^2+(2+2\beta)|\nabla f|^2
              -\beta\operatorname{Hess}S(\nabla f,\nabla f).
\]
By (1)–(2), $\Gamma_2(f)\le T_\beta(f)$ pointwise at every pair of pins. On the infinite cubic grid take $f_m$ to be the sum defining $f$ restricted to the faces with base in $\{0,\ldots,m-1\}^3$. Use the same periodic link pattern on these faces and their neighbours. The expressions $T_\beta(f_m)$ and $|\nabla f_m|^2$ read only the links of those faces and of faces meeting one of their links. Fixing this finite set fixes both expressions for every exterior.

At the prescribed pattern,
\[
        \lim_{m\to\infty}\frac{T_\beta(f_m)}{|\nabla f_m|^2}
                         =6-(6\sqrt2-2)\beta .                    \tag{10}
\]
Here is the boundary estimate. Assign each gradient square to its link base, each squared Hessian block to the base of its first link, and each Wilson second derivative to the base of its face. Beyond a fixed number of lattice steps from the boundary each term is exactly the periodic term, or zero outside. For the periodic terms the mean per site is given by (4)–(6). One can take $m$ through multiples of eight to count complete periods. The gradient energy per site is $12^2\sum_j c_j^2>0$. The exceptional bases lie in a shell with at most $(m+8)^3-(m-8)^3$ sites for $m\ge 8$. Each site carries a bounded number of terms. Their magnitudes are bounded uniformly in $m$ since each link occurs in four faces, $|a_P|\le 4$, and the first two derivatives of the fixed smooth plaquette test are bounded on four compact link spheres. The Wilson Hessian is a sum of four-link forms. Dividing the boundary contributions by $m^3$ gives zero. This proves (10).

Choose a finite $m$ with $|\nabla f_m|>0$ and $T_\beta(f_m)<-\delta|\nabla f_m|^2$ at this pattern. By continuity there is an open product of link neighbourhoods $U$ on the finite set $D$ just specified on which both strict inequalities persist. This choice uses only the local polynomial and the spatial action. Put copies in cubes of side $s=m+10$, with a buffer so that no elementary face touches the gradient supports of two copies. For example place the first active base at coordinate $(4,4,4)$ from each cube's lower corner. Use the disjoint cubes that fit in the given torus and leave one cube unused. Translation gives the tests and events $U_1,\ldots,U_J$. The buffer also separates the supports at the periodic seam. Since $\lfloor n_i/s\rfloor\ge n_i/(2s)$, the stated count follows.

**Price of an event.** Changing $b$ prescribed links changes $S$ by at most $8b$. Each link is in four faces and each real trace lies in $[-1,1]$. The exponent inside either $k$ changes by at most $2\beta b$ at every vertex gauge. Its integral therefore changes by a factor between $e^{-2\beta b}$ and $e^{2\beta b}$. The conditional bridge density on these links, given all others, lies between $e^{-12\beta b}$ and $e^{12\beta b}$ relative to product Haar. This follows by comparing any two unnormalized densities before dividing by their common integral. In particular, for $b=|D|$,
\[
                    p=e^{-12\beta b}\sigma_D(U)>0                 \tag{11}
\]
is a lower bound for the conditional probability of each $U_j$, given any history of the other events. Haar assigns positive mass to each open link ball. The same proof applies for any exterior and any two ends.

Write $H=\sum_j{\bf1}_{U_j}$. Iterating conditional expectations gives $\Pr(H=0)\le(1-p)^J$ and
$\mathbb E e^{-H}\le[1-p(1-e^{-1})]^J$. Markov's inequality on $H<pJ/2$ gives (8), using $1-u\le e^{-u}$ and $e>2$. Whenever $U_j$ occurs, its test has a nonzero gradient and the strict bound from (10). For a sum of tests from the successful boxes, the gradient squares and squared Hessian norms add with squared coefficients because the supports are disjoint. The Wilson quadratic form also adds in this way because no face meets two gradient supports. Thus $T_\beta$ has this additivity. Its upper bound for $\Gamma_2$ proves (9) without any locality assumption on the two log integrals.

**The mean of a pointwise curvature bound. PROVED.** Suppose a measurable scalar $K_{xy}(w)$ satisfies $\Gamma_2(f)\ge K_{xy}|\nabla f|^2$ almost everywhere for each smooth invariant $f$. Allow arbitrary dependence on the entire field, the torus and both ends. For the same $\beta,\delta,s,p$,
\[
 \begin{split}
 \bar\nu_{xy}\{K_{xy}>-\delta\}&\le(1-p)^J,\\
 \bar\nu_{xy}K_{xy}&\le-\delta+(C_\beta+\delta)(1-p)^J,\qquad
 C_\beta=2+18\beta+60e^{12\beta}.                                 \tag{12}
 \end{split}
\]
The first line follows from one successful box. Only finitely many tests need a common full-measure set. For the second line choose one elementary plaquette $P$ in the unused cube and a link $e$ of $P$. For $F=F_P$, $|\nabla F|^2=4(1-F^2)$ since each of its four single-link maps to the holonomy is a Haar isometry. Also $|\operatorname{Hess}F|^2\le120$. The four single-link blocks cost at most $3$ each and the twelve mixed blocks at most $9$ each since each mixed derivative in two unit basis directions inserts two unit quaternions. Along a product geodesic the product rule gives $|F_Q''|\le(\sum_{e'\in Q}|X_{e'}|)^2\le4\sum_{e'\in Q}|X_{e'}|^2$ on every face $Q$. Summing gives $|\operatorname{Hess}S(X,X)|\le16|X|^2$. Equations (1)–(2) give, wherever $|F|<1$,
\[
       K_{xy}\le 2+18\beta+\frac{30}{1-F^2}.
\]
Condition on all links except $e$. For a Haar link the holonomy is Haar, so $F=\cos t$ with density $(2/\pi)\sin^2t\,dt$ for the angle on $[0,\pi]$. This follows from the area element on the unit three-sphere. Thus the conditional Haar mean of $(1-F^2)^{-1}$ is $2$, and $|F|=1$ is null. The upper density comparison just proved for $b=1$ bounds the conditional mean of the positive part of $K_{xy}$ by $C_\beta$. The event $H=0$ is measurable without the reserved link. Its positive contribution to the mean is at most $C_\beta(1-p)^J$. On $H>0$ use $K_{xy}\le-\delta$. This proves (12), also if the negative part has infinite mean.

## Six-edge cycles in the hopping integral

**PROVED.** Expand the normalized hopping integral $L(x,w)$ in connected sets of occupied bonds, with shared vertices incompatible. Keep each six-edge simple cycle at its original activity, or use any larger absolute majorant for it. At every $\beta\ge1011/1000$ on tori of periods at least eight, **no assignment of nonnegative polymer weights** can verify the Kotecký–Preiss hypothesis at $x=w=\mathbf1$. This holds even if all elementary plaquettes and all polymers except the six-edge cycles are dropped from the hypothesis. This tests a route to the mixed derivative in row 2009 (12) that establishes summability before differentiating $\log L$.

**CITED.** The abstract condition is in the Sussman–Alpoge outline, 1150–1174 and 1271–1308, indexed in chunk 01. It assigns a number $a_X\ge0$ to each polymer and requires
\[
                \sum_{Y\not\sim X}|z_Y|e^{a_Y}\le a_X.            \tag{13}
\]
Their theorem takes (13) as input. The attempted application to this hopping integral is ours. [Outline index](sa-index/chunk-01.md)

**The activity on a cycle.** Let $c_\beta=\int_{S^3} e^{\beta\operatorname{Re}u}\,du$. Divide each hopping factor in $k$ by $c_\beta$ and write it as $1+t_e$. Expand the product. The activity of a connected bond set $C$ is $z_C=\int\prod_{e\in C}t_e\,dh$. Sets on disjoint vertex supports have independent integrals. At $x=w=\mathbf1$, $t_e$ is the symmetric kernel
\[
              T(g,h)=c_\beta^{-1}e^{\beta\operatorname{Re}(g^{-1}h)}-1.
\]
On a six-cycle, integrate the internal spins along its two three-edge arcs. The result is $\int T^3(g,h)^2\,dg\,dh$, where the power composes integral kernels. Put $r=\int u_0 e^{\beta u_0}\,du/c_\beta$. The four functions $2u_j$ for quaternion coordinates $j=0,1,2,3$ are orthonormal in Haar measure by sign and permutation symmetry. They have $T$ eigenvalue $r$ since convolution multiplies a quaternion by the real mean $r$ and the subtracted constant integrates each coordinate to zero. Project $T^3(g,\cdot)$ onto these four functions and integrate in $g$. The squared norm of the projection gives
\[
                             z_C\ge4r^6.                           \tag{14}
\]

Here is a common lower bound for $r$. GL3 gives $r=I_2/I_1$ with $I_n=\sum_{k\ge0}b^{n+2k}/(k!(n+k)!)$, $b=\beta/2$, by taking the fundamental one-link eigenvalue relative to the constant eigenvalue. Subtract the two series for $I_1,I_3$ at the same power of $b$. The coefficient identity $(k+2)-k=2$ gives $I_1-I_3=2I_2/b$. The term ratio for $I_3/I_2$ is $b/(k+3)$. Hence $r>\beta/(4+\beta^2/6)$. Also $r'=\operatorname{Var}_\beta(u_0)>0$. At $\beta=1+t$, $t=11/1000$, the test for this rational lower bound to exceed $8/33$ is $91t>1+4t^2$. It holds since $91t=1+1/1000$ and $4t^2<1/1000$. Thus $r>8/33$ throughout the stated range.

**Count of incompatible cycles.** Include all translates of the six planar $2$ by $1$ rectangles (choose the long and short axes). In each unit cube include sixteen hexagons. To construct them omit one even corner and one odd corner. There are twelve edge pairs and four opposite pairs to omit. For an edge pair take the boundary of the union of the two faces opposite its incident faces. Their common edge is internal and the outer boundary uses all six other corners. For an opposite pair each remaining vertex has degree two. There cannot be two disjoint cycles on six vertices in a simple bipartite cube, so the six edges form one cycle. Distinct omitted pairs give distinct vertex sets, and each of these polygons spans its cube in all three axes.

For every polygon $C$ in this family at least **459** members meet a vertex of $C$, counting $C$ itself. The periods ensure that all placements touching a fixed polygon can be counted in lattice coordinates.

- A planar root has the full vertex box of dimensions $(3,2,1)$. A rectangle of vertex dimensions $(u,v,w)$, a permutation of $(3,2,1)$, has $(2+u)(1+v)w$ translates meeting it by interval intersection. The pair totals at $w=1,2,3$ are $31,44,51$, giving $126$. There are $24$ unit cubes touching the root. Project onto its plane. The numbers of root coordinates covered by a unit interval in the long direction run $1,2,2,1$, and in the short direction $1,2,1$. There are two placements normal to the plane. Thus eight cubes meet it at one vertex, twelve at an edge, and four at four vertices. Of a cube's sixteen hexagons, twelve meet a prescribed vertex, fifteen meet a prescribed edge at one or both ends, and all sixteen meet any four cube vertices. This gives $8\cdot12+12\cdot15+4\cdot16=340$ more polygons.
- A cube root omits two corners. Its own cube gives $16$. Of the eight cubes touching that cube just at a corner, six contribute $12$ each. For the twelve cubes touching it at an edge, adjacent omissions leave seven full edges and four singletons, giving $7\cdot15+4\cdot12=153$. Opposite omissions leave six full edges and six singletons, giving at least as many. Of the six cubes touching at a face, at most two faces contain both omissions. On these faces the remaining two corners are adjacent, so at least fifteen hexagons meet them. Each other face has at least three corners and every hexagon meets it. The cube total is at least $16+72+153+94=335$.
- For each rectangle orientation $4\cdot3\cdot2=24$ translates meet the full unit cube. For each omitted corner exactly one such rectangle meets the full cube at that corner alone. If both omissions are in one rectangle plane, they are adjacent. At most two further translates meet the cube at exactly that pair. The interval along the edge must cover both endpoints (at most two placements), and the other in-plane interval must extend away from the cube (one placement). Thus at least $20$ translates remain per orientation. With adjacent omissions, the two orientations normal to the omitted edge put its endpoints in different layers and retain $22$ each. Opposite omissions are in different layers for every normal. At least $2\cdot22+4\cdot20=124$ rectangles therefore meet the cube root.

This proves the count since $126+340>459$ and $335+124=459$. To compare the constants, $(33/8)^2=17+1/64$. The mean value theorem gives $(17+1/64)^3<17^3+3\cdot18^2/64<4929$. The exponential series gives $e>27/10$ already through degree four. Hence $4\cdot459e>4929>(33/8)^6$, and
\[
                           459\cdot4r^6>1/e.                      \tag{15}
\]
Take the least $a_X$ among these cycles. Equations (13)–(15) would give $a_Xe^{-a_X}>1/e$, whereas the maximum of $t e^{-t}$ on $t\ge0$ is $1/e$. Thus subtracting the explicit four-edge term from the logarithm supplies no certificate (13) for the remaining six-edge activities taken separately.

**A failed local test at nonflat ends. PROVED.** Fix the same $\beta$. There exist $\eta>0$, $s_1<\infty$ and $p_1>0$ such that, if every $x_e$ is within $\eta$ of $1$ in one frame, then for every $y$ and $n_i\ge2s_1$,
\[
 \bar\nu_{xy}\{\text{(13) can hold for the individual six-cycles}\}
       \le(1-p_1)^{\prod_i\lfloor n_i/s_1\rfloor}.                \tag{16}
\]
Feasibility in (16) is measurable. For each integer $m$, restrict the weights to the compact box $[0,m]^h$, where $h$ is the number of cycles on the torus. The activities are continuous, so projection of the closed feasible set with this restriction gives a closed set of fields. Take the countable union over $m$. The pin condition includes nonflat $x$. For example, change one identity link by any sufficiently small nonzero angle. The four adjacent plaquette holonomies change.

To see this, choose $m_0<4r^6$ so that $459 e m_0>1$. The integral of six smooth factors over compact groups is continuous in the twelve link values from $x,w$. At identity it has the bound (14). There are only finitely many oriented six-edge shapes in the stated family. Thus a common neighbourhood of radius $\eta$ makes every such activity exceed $m_0$ when its own links in both arguments are in that neighbourhood.

Take all members of the family wholly inside a cube of side $l$. Denote their number by $h_l$ and let $D_{ij}=1$ when their vertex sets meet, including $D_{ii}=1$. Their mean degree $h_l^{-1}\sum_{ij}D_{ij}$ has lower limit at least $459$. Indeed cycles farther than four steps from the boundary retain all the neighbours counted above. There are at most a fixed multiple of $l^2$ other cycles, by the finite list of shapes and their bounded size. The cube contains at least $(l-4)^3$ translates of one rectangle for $l>4$. Choose one finite $l$ for which the mean degree exceeds $1/(e m_0)$. If (13) held on this subfamily when all the links in the cube were close to $1$, then $a_i>0$ by self-incompatibility and
\[
 1\ge e m_0\sum_j D_{ij}\,a_j/a_i .
\]
This uses $e^{a_j}\ge e a_j$. Summing over $i$ and pairing the two orientations of each off-diagonal pair gives $h_l\ge e m_0\sum_{ij}D_{ij}$ since $t+t^{-1}\ge2$. This contradicts the choice of $l$. All other polymers could have been omitted.

Place copies of this finite cube in disjoint boxes of side $s_1=l+4$. Given any exterior, (11)'s density comparison gives a common $p_1>0$ for all their middle links to fall in the chosen neighbourhood in a given box. One such box suffices for the contradiction. Iterating the conditional failure probability gives (16). This reasoning uses only contractible cycles of length six. It applies to an absolute estimate on individual activities made before one takes the mixed derivative or averages its square.

## Verification

Both proofs are written hand arguments. The count of 459 follows from the three placement counts above. As a separate check, a Python walk enumeration found 22 translation types and a smallest intersection count of 461. The script uses exact integers and ran in under one second. The optional Lean 4.36.0 file states the three exact intersection counts. Its trusted base is `Init` and ordinary kernel reduction by `decide`, without `native_decide`. Its kernel replay is pending on the lead's side. The proofs use neither executable as a premise. Independent proof review is pending. [Walk enumeration](../ym4d-gbn12/check_cycles.py) · [Lean replay](../ym4d-gbn12/SixCycles.lean)

## Scope and summary

**PROVED.** At $51/50$ the exact bridge has the curvature failure (8)–(12) for every end pair. For any common scalar lower bound on $\Gamma_2(f)/|\nabla f|^2$ over invariant tests, the probability of a positive value tends to zero. Its mean is negative on all sufficiently large tori. Even discarding a subspace of gradient directions of dimension $o(N)$ at each field leaves a violating direction with probability tending to one. Indeed a subspace of codimension $o(N)$ meets the span in (9) nontrivially since $pJ/2$ grows at least linearly in $N$ for fixed $\beta,\delta$.

Write $q$ for projection to gauge orbits. The curvature statements apply on the regular quotient with measure $q_*\bar\nu_{xy}$. With respect to product Haar, choose two disjoint plaquettes and join their basepoints to one root by fixed paths avoiding one designated edge of each plaquette. Conditional on all other links, the two holonomies transported to that root are independent Haar, since each contains its own unused Haar edge once. Two Haar quaternions commute with probability zero. For a given noncentral quaternion, the commuting quaternions lie on one circle of the three-sphere. A stabilizing vertex gauge is determined along paths by its value at the root, which must commute with both holonomies. For two noncommuting holonomies the two centralizer circles have distinct imaginary axes and intersect in $\{1,-1\}$. Thus the stabilizer is the common centre almost surely, also for the positive bridge density. The invariant tests and the generator in (2) descend there. Equivalently, both $\Gamma$ and $\Gamma_2$ on a test downstairs can be computed on its lift, since the generator preserves invariant functions and $\Gamma(f)=\tfrac12[\mathcal L(f^2)-2f\mathcal L f]$.

**PROVED.** Equations (13)–(16) exclude the Kotecký–Preiss estimate for the connected occupied-bond expansion with shared vertices incompatible and separate absolute six-cycle activities. The obstruction holds throughout $\beta\ge1011/1000$. Subtracting a four-edge term does not affect the contradiction on that subfamily.

**ARGUED.** Integration gives a different test. For each fixed $f$, $\int\Gamma_2(f)\,d\bar\nu_{xy}=\int(\mathcal L f)^2\,d\bar\nu_{xy}$. Indeed the integral of $\mathcal L|\nabla f|^2$ is zero and integration by parts changes the gradient pairing to $-\int(\mathcal L f)^2\,d\bar\nu_{xy}$. A lower bound on this integral for each $f$ remains possible. On the hopping side, a proof can differentiate or group the activities before taking absolute values. Equation (16) gives no lower bound on the size of the mixed score.

**GUESSED.** The strict response bound at $51/50$ remains plausible from the restricted GUIDE tests. A uniform bound on the response, the proposed invariant gap and remainder estimates, and row 2009's link-resampling inequality all remain open at this coupling.

RESULT: PROVED two obstructions at $51/50$ for the exact G-BN bridge. A common pointwise curvature bound for invariant tests has negative mean on all sufficiently large tori, uniformly in both pins. Individual six-edge activities fail the stated Kotecký–Preiss test even after all four-edge polymers are removed. Hypothesis (a) remains OPEN.
