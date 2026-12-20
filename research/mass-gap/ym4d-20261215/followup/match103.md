# MC103. A stronger Wilson action normalization and an obstruction at the previous one

20 December 2026 UTC. Working proof, same family, no independent verification. Use pure four-dimensional isotropic Wilson SU(2), probability Haar and weight $\exp(-\beta H)$, with $H=\sum_p h_p$, $h_p=1-\operatorname{Re} U_p$ and real part equal to half trace. No physical calibration or framework premise enters.

## 1. Results

Write $c=9/2$ and $e_*(\beta)=\log(2\beta)/\beta$. On an even four-cube of side $b\ge\beta^{3/2}$ with **any fixed tangential boundary links**, at sufficiently large $\beta$,
$$
            b^{-4}\operatorname{Var}(\beta H)\ge c-C e_*(\beta).          \tag{1}
$$
This improves [MC101 (1)](matching101.md) at these larger sides. Sections 2–5 need no prior expansion of Wilson pressure. The key is to take a difference at **both** endpoints of a Green kernel before estimating the error from the gauge transport. A single path depending jointly on its endpoints need not have the required mixed difference.

For matching, use the infinite-volume phases, Gibbs rule, reflection symmetries, transfers, cone, joint ergodicity and ordered-completion results of [MC101 §§1,4–5](matching101.md), [MC100 §4](matching100.md) and [MA63 §§1–3](match63.md). Let $p$ be the infinite-volume log partition per site. Let $F_x$ be $\beta/4$ times the sum of centered defects on the 24 faces of the unit four-cube at $x$. For $m\ge\beta^2$ define
$$
 D_*(t)=p(\beta(1+t))+p(\beta(1-t))-2p(\beta)
       +(c-C_*e_*)\log(1-t^2)+ e_* t^2,\qquad
 D_*(r_*)=m^{-4},\quad 0<r_*<1/4.                                    \tag{2}
$$
Use a sufficiently large fixed $C_*$ here, unrelated to any thermal constant. All the separated ordered bounds, subsequential analytic matching and simple vacuum on the resulting completion hold for $A_*=m^4 r_* F$. The one-box equivalence of [MC102 (1)](matching102.md) holds with this normalization at block side $2\lceil 2\beta^{3/2}\rceil$.

**Obstruction.** This includes $m\ge\beta^3$ of MC101–102 and extends both definitions to $m\ge\beta^2$. Write $r$ for the old root with $e=\beta^{-2/3}\log(2\beta)$ and its fixed constant from MC101. With the additional ordinary-torus mean input $|\beta p'_V(\beta)+c|\le C/\beta$ at sufficiently large even equal periods (e.g. [AN34 (1)](scalar34.md)), for $X$ large and $0<\eta\le1$,
$$
 \left|\left\{\beta\in[X,2X]:\sup_{m\ge\beta^2}
                (r/r_*)^2>\eta\right\}\right|
              \le C X^{2/3}/\eta .                                 \tag{3}
$$
Consequently **every** running $m\ge\beta^2$, even chosen after seeing the couplings or the phase, has vanishing old centered ordered correlations and vanishing old MC102 contrast as $\beta\to\infty$ outside one set of finite logarithmic measure $\int d\beta/\beta$. In particular, convergence along the full large-coupling continuum with a nonzero old ordered limit is impossible on these premises. A prescribed discrete sequence, even one point per integer interval, could still hit the exceptional set. No nonzero lower bound at (2) or positive edge follows.

## 2. A fourth-moment budget with arbitrary boundary

Put $V=b^4$, $d_p=|1-U_p|=\sqrt{2h_p}$. For the conditional cube law, uniformly in $l\ge1$,
$$
       V^{-1}\sum_p E\min(l^2d_p^4,d_p^2)\le C(l^2\beta^{-2}+b^{-1}).                  \tag{4}
$$
First use the ordinary even torus of side $b$. For $H_x$ the sum of the 24 uncentered unit-cube defects divided by four and any subset $S$ of unit cells, the finite chessboard estimate [MC101 (6) and proof](matching101.md) gives
$$
 E\exp\left(\kappa\beta\sum_{x\in S}H_x\right)
 \le \exp\{|S|[p_V((1-\kappa)\beta)-p_V(\beta)]\}\le C^{|S|}
$$
for $\kappa=1/4$. The last step follows already by the tree and column comparison of [W10.2](ward10.md). Gauge a maximal tree and restrict the remaining $3V+1$ links to a ball of radius $\beta^{-1/2}$ for the lower partition estimate. For the upper, delete the spatial faces and the time wrap and integrate up the columns at parameter $(1-\kappa)\beta$. Each of $3b^3(b-1)$ steps costs at most $C\beta^{-3/2}$ by the Haar ball bound. The difference per site is $O(1+\log(2\beta)/b)$.

For $J_x=\sum_{p\subset x}\min(l^2 h_p^2,h_p)/4$ we have $J_x\le\min(4l^2 H_x^2,H_x)$. At fixed small $a>0$,
$$
                 e^{a\beta J_x}\le1+C l^2\beta^{-1}e^{\kappa\beta H_x}
$$
by $e^u-1\le u e^u$ and $2a<\kappa$. Expand the product over cells and use the subset estimate on each term. Thus $\log E\exp(a\beta\sum_p\min(l^2 h_p^2,h_p))\le C l^2 V/\beta$ on the torus. On both domains first delete the interactions meeting the boundary planes, and delete those marks too. There are $O(b^3)$ faces to change. The remaining integrals agree because the deleted links integrate out or were fixed and the bulk has the same Haar variables. Restoring the interactions and marks in the numerator and denominator costs $O(\beta b^3)$ in log. Jensen proves (4) since $d_p^2=2h_p$. Taking $l=\sqrt\beta$ and bounding $d_p^2\le1/\beta$ below that truncation gives $V^{-1}\sum_p E d_p^2\le C/\beta$. For $l=1$, (4) also bounds the averaged fourth moment by $C(\beta^{-2}+b^{-1})$ since $d_p\le2$. There is no pointwise assertion near the boundary.

Suppose $X$ is a bounded rotation difference controlled by a sum of $O(r)$ elementary chords along a prescribed strip, $r\ge1$. Split the chords at $1/r$. For the small part use the fourth power of the sum, bounded by $C r^3\sum_{d_p\le1/r}d_p^4$. For the large part use the square, at most $C r\sum_{d_p>1/r} d_p^2$, since the difference itself is bounded. More precisely $\min(1,(x+y)^4)\le C(x^4+y^2)$ for $x,y\ge0$. Averaging the translates of the strip, with factor $1/V$ over the allowed starts, gives by (4) at $l=r$
$$
          \|X\|_4^4\le C(r^4/\beta^2+r^2/b).                     \tag{4a}
$$
The untruncated fourth-moment bound would instead cost $O(r^4/b)$ in the boundary error. This distinction permits $b\ge\beta^{3/2}$.

## 3. Two endpoint differences with a common anchor

Use the invariant link derivatives $X_i$, weighted adjoints $Y_i=-X_i+\beta X_iH$ and $M_{ij}=X_i X_j H$ of MC101 §2. The index includes color. Let $R$ be the dyadic floor of $\beta^{1/4}$, $G=\Delta^{-1}(0,\cdot)$ the positive lattice Green kernel in four dimensions and $g(z)=G(z)\chi(z/R)$ with a smooth even cutoff equal to one in the unit box and zero outside the double box. Up to two differences of $G$ are bounded by $C(1+|z|)^{-2-j}$ at order $j$, by cutting the Fourier symbol into annuli and integrating by parts as in [W10, compactly supported tests](ward10.md). The cutoff preserves these bounds. Split $g=\sum_s g_s$ with a smooth even partition at dyadic $s\asymp 1+|z|$, $1\le s\le C R$. For example telescope dilates of a fixed cutoff. Each $g_s$ has the same difference bounds with $s$ in place of $1+|z|$.

At scale $s$ use lattice anchors $a$ below both $x,y$ in every coordinate. With $\phi$ smooth, nonnegative, supported in $[1,D]^4$ and positive on $[2,D-1]^4$, take weights
$$
 w_{sa}(x,y)=\frac{\phi((x-a)/s)\phi((y-a)/s)}
                 {\sum_z\phi((x-z)/s)\phi((y-z)/s)} .
$$
Choose $D$ fixed sufficiently large for the overlap on the support of $g_s$ enlarged by four steps, so the denominator is comparable to $s^4$. The product $f_{sa}=g_s(x-y)w_{sa}(x,y)$ is extended by zero where $g_s$ vanishes. Each difference of order $j\le2$, including mixed ones, costs at most $C s^{-6-j}$ by the product rule and the lower bound on the denominator.

Let $T_a(x)$ be the adjoint rotation transporting from $x$ back to $a$ using the positive coordinate path from $a$ to $x$ in fixed axis order. On links pointing in the same direction set
$$
           A_{xy}=\sum_{s,a} f_{sa}(x,y) T_a(x)^tT_a(y) .             \tag{5}
$$
Use zero for different directions or if either start is within $D'R$ of the boundary for a sufficiently large fixed $D'$. This makes all paths internal. $A$ is real symmetric and at identity links it is the truncated scalar kernel on equal link directions. No positivity of $A$ is needed.

We give the derivative count for
$$
 Z=\beta^{-1}\sum_{ij}Y_iY_j A_{ij},\qquad
 E Z^2=2 E\operatorname{Tr}(AMAM^t)+O(V\log(2R)/\beta).                 \tag{6}
$$
Use the exact commuting expansion in [MC101 §2, after (5)](matching101.md) for $X_l X_kY_iY_j$. After moving the leading free adjoints to the left, its two products of Hessian multipliers give the displayed main term. In fact $\sum A_{kl}A_{ij}M_{li}M_{kj}=\operatorname{Tr}(AMAM^t)$, with the other contraction equal by symmetry of $A$. The transpose matters because two invariant derivatives on one link need not commute. With two matched neighboring endpoint pairs all the other contributions there cost $O(\beta V\log(2R))$ before division by $\beta^2$, since the entries of $A$ and their specified derivatives through order four are bounded by $C(1+|x-y|)^{-2}$. Paths use any fixed edge at most twice. The triple brackets require three nearby indices and a derivative on a short entry of $A$, hence the fourth index is nearby too. The innermost four-index bracket has bounded range. These cost $O(\beta V)$.

The term with two derivatives on each entry costs at most $\sum_{ij,kl}|X_lX_k A_{ij}|^2$ by Cauchy and permutation. For given endpoints at scale $s$, Jensen over anchors costs a constant, each path supports $O(s^2)$ ordered derivative pairs, and each differentiated rotation is bounded. Thus this term costs $O(V\sum_s s^2)=O(VR^2)$ before division.

For the remaining mixed terms take $Y_j[X_l,Y_i]X_k$ as representative. Here $l$ is within bounded distance of $i$, $j$ lies on either arm belonging to $(k,l)$, and $k$ on either arm belonging to $(i,j)$. A possible extra derivative in the bracket does not remove these restrictions. Put $s\asymp1+|i-j|$ and $t\asymp1+|k-l|$ for their scales, using link starts. If $j$ is on the arm ending at $k$ and $k$ on the arm ending at $j$, coordinate monotonicity forces coincident starts or no such pair. The summed weight per $i$ is then $O(\log(2R))$ as for two close pairs. Otherwise at least one occurrence is on an arm ending at a fixed $i$ or $l$. Count this occurrence first. For example, if $j$ is on the arm to $l$, fix the $t$-anchor relative to $l$, with $O(t)$ choices of $j$. Then fix the $s$-anchor relative to the specified endpoint $i$ or $j$, with $O(s)$ choices of $k$. The $O(s^4t^4)$ choices of anchor offsets cancel the factors $s^{-4}t^{-4}$ in the weight bounds. What remains costs $C\sum_{s,t}(st)^{-1}$ per $i$, finite on dyadic scales. The case with $k$ on the arm to $i$ runs in reverse order. This proves (6). The commutator bounds here use precisely that brackets of length at least two in the expansion are first derivatives with bounded coefficients plus multipliers of order $O(\beta)$.

## 4. Comparing the traces

Write $M=\sum_p M_p$ by face. In the frame at the base of $p$, let $S_{pi}$ transport from the start of its edge $i$ to that base along the plaquette prefix at the insertion, taking account of an inverse occurrence. Let $D_p$ sum the transported colors of its four edges with incidence signs $\sigma_{pi}$. In these frames,
$$
     M_p=D_p^tD_p+K_p,\quad
     |(S_{pi}K_{p,ij}S_{pj}^t)|\le C d_p,\quad
     |\operatorname{tr}(S_{pi}K_{p,ij}S_{pj}^t)|\le C d_p^2.        \tag{7}
$$
Indeed the two insertions in the ordered quaternion product give, up to the incidence signs, the scalar $\operatorname{Re}U_p$ times identity and a skew matrix linear in $\operatorname{Im}U_p$ in those frames. Reversing their order changes the skew sign, also on a single edge. All traces over colors below are ordinary three-dimensional traces.

Discard the boundary layer of thickness $O(R)$ in comparing with the infinite flat traces, at cost $O(V R\log(2R)/b)$ by the absolute squared-kernel bound, including missing flat entries. We show that per bulk displacement, for faces $p,q$ at distance $r-1$ in sup norm, changing $\operatorname{Tr}(A M_p A M_q^t)$ from its flat value costs at most $C r^{-4}/\beta$ in **averaged absolute error**. Average over the translation of this pair with factor $1/V$, then in the Wilson law. Only $r\le C R$ contributes.

Use $\alpha=(s,a)$ for active terms of (5) on this pair. For each relevant $s\asymp r$ count anchors with measure $s^{-4}$, of bounded total mass, absorbing the inverse factor in $f_\alpha$ from now on. Include all anchors affecting any of the sixteen edge pairs. With bounded shifts the paths from each such anchor to all four starts on either face exist, since their coordinates differ by at most one and the anchor had margin at least one. Put
$$
 U_{pi,\alpha}=T_a(x_i)S_{pi}^t,\quad U_{p,\alpha}=T_a(x_p),\quad
 X_{p,\alpha}=\max_i |U_{pi,\alpha}-U_{p,\alpha}|,\quad
 B_\alpha=U_{p,\alpha}^t U_{q,\alpha} ,
$$
where $x_p$ is the face base. With these averages, or for any fixed anchor offsets relative to the translated pair,
$$
 \|X_{p,\alpha}\|_2+\|X_{q,\alpha}\|_2\le C r/\sqrt\beta,\qquad
 \|B_\alpha-B_{\alpha'}\|_2\le C r^2/\sqrt\beta .                     \tag{8}
$$
For the first bound move the plaquette prefix of at most four steps (including a full prefix for the last inverse edge) through the ordered path by $O(r)$ elementary swaps. For the second, the loop through the two anchors sorts and cancels by $O(r^2)$ swaps. Each costs a constant times a translated elementary chord by rotation invariance of the norm and the Lipschitz adjoint action. All fillings can be kept internal. Apply the second-moment consequence of (4) to each translated chord and Minkowski. For the first bound the same strips also give $\|X_{p,\alpha}\|_4^4+\|X_{q,\alpha}\|_4^4\le C/\beta$ by (4a), since $r\le C\beta^{1/4}$ and $b\ge\beta^{3/2}$. In particular no translation invariance of the fixed boundary law is assumed. Below, products of sums over two anchors can be estimated with their two offsets fixed before summing the bounded masses.

Consider first the two $D^tD$ terms. Their contraction is $\|D_p A D_q^t\|_{\rm HS}^2$. The contribution of one anchor to the matrix before squaring is
$$
 \sum_{i\in p,j\in q:\,i\parallel j}\!
     \sigma_{pi}\sigma_{qj} f_\alpha(x_i,x_j)
              U_{pi,\alpha}^t U_{qj,\alpha}
       =a_\alpha B_\alpha + L_\alpha + N_\alpha.                     \tag{9}
$$
Expand each $U$ about its base value. In the constant term the two opposite edges of each direction give a mixed difference, so $|a_\alpha|\le C r^{-4}$. In $L_\alpha$ exactly one deviation occurs. Pairing the opposite edges at the other end gives a first difference, so $|L_\alpha|\le C r^{-3}(X_{p,\alpha}+X_{q,\alpha})$. With two deviations, $|N_\alpha|\le C r^{-2}X_{p,\alpha}X_{q,\alpha}$. The scalar sum of the $a_\alpha$ is exactly the flat answer before inserting the identity matrix.

For clarity, write $X_\alpha=X_{p,\alpha}+X_{q,\alpha}$. Orthogonality gives
$$
 \operatorname{tr}(B_\alpha^tB_{\alpha'})-3
 =-\tfrac12\|B_\alpha-B_{\alpha'}\|_{\rm HS}^2,\qquad
 |\operatorname{tr}(B_\alpha^t L_{\alpha'})|
 \le C r^{-3}(X_{\alpha'}^2+|B_\alpha-B_{\alpha'}|X_{\alpha'}).
$$
For the latter inequality first replace $B_\alpha$ by $B_{\alpha'}$. The remaining trace of a rotation difference against its own base is quadratic. Equations (8)–(9) now bound the change of the constant square and the constant-linear cross term by $C r^{-4}/\beta$. The constant-quadratic term and the linear square have the same bound by Cauchy. The quadratic square costs $C r^{-4}/\beta$ by the fourth-moment estimate (4a). Use Cauchy for the remaining cross term.

For one $K_p$ the two kernels contracted into $D_q^t$ now have only the $q$-difference. In the $p$-insertion frame each row at $i$ is a sum of scalar multiples of $B_\alpha$ of size $O(r^{-3})$ and errors of size $O(r^{-2}X_\alpha)$ per anchor. This follows by the same expansion, using boundedness of the rotations for products of two deviations. For the constant pair, use (7) after replacing $B_\alpha B_{\alpha'}^t$ by identity. The error including the remaining pairs is bounded by the average of
$$
 C r^{-6}(d_p^2+d_p|B_\alpha-B_{\alpha'}|)
 + C r^{-5}d_p(X_\alpha+X_{\alpha'})
 + C r^{-4}d_p X_\alpha X_{\alpha'} .
$$
By (4), (4a) and (8) this costs $C r^{-4}/\beta$ (use Hölder with exponents $2,4,4$ for the last product). Two $K$ terms cost $C r^{-4}d_p d_q$ directly. The transpose on the second Hessian preserves the block bounds in (7), interchanging the edge labels. The same estimates on one face with $r=1$ compare $\operatorname{Tr}(AM_p)$ with the flat value at cost $C/\beta$ per site. In that first trace transport around a short loop has quadratic trace loss, and the trace of $K_p$ uses (7). This completes the comparison.

## 5. The conditional variance and the new completion

At flat links, $M=d^*d$ on one-forms per color. In momentum space it has eigenvalue $\widehat\Delta$ with multiplicity nine and three zero eigenvalues away from zero. The full flat traces per site are therefore $9(\Delta g)(0)=9$ and $9\sum_z |(\Delta g)(z)|^2=9+O(R^{-4})$. Indeed $\Delta g-\delta_0$ is supported at $|z|\asymp R$ and is $O(R^{-4})$ by the product rule. The boundary cost from §4 is $O(R\log(2R)/b)$ per site. The displacement sum in §4 is $O(\log(2R)/\beta)$ per site. Since $E Z=0$ and $E[Z\beta H]=E\operatorname{Tr}(AM)$ by twice integrating by parts, (6) yields
$$
 \operatorname{Var}(\beta H)
 \ \ge\ E[Z\beta H]-E Z^2/4
 \ \ge\ V\big(9/2-C[R^{-4}+R\log(2R)/b+\log(2R)/\beta]\big).
$$
This proves (1). The fourth-moment budget, the two-endpoint kernel and the trace estimate all refer to the same conditional law.

Here is the use of uniformity in the boundary. Choose $C_*$ so (1) bounds the variance at $u=\beta(1-t)$ below by $b^4(c-C_*e_*(\beta))$ in units of $uH$ throughout $|t|\le1/4$, for even $b\ge 4\beta^{3/2}$. Pass the resulting convexity of the box pressure plus $(c-C_* e_*)\log u$ to the thermodynamic limit at fixed $\beta$, as in [MC101 §4](matching101.md). Thus $D_*(t)-e_*t^2$ is even convex and vanishes at zero, proving existence and uniqueness in (2). With $b=2\lceil2\beta^{3/2}\rceil$, tile and condition on the boundary skeleton $\mathcal T$ as in MC101. If $Y_B=\sum_{x\in B} F_x$, integrate the conditional log moment curvature twice at the same boundary. This gives
$$
 \log E[e^{tY_B}\mid\mathcal T]\ge t E[Y_B\mid\mathcal T]
              + b^4(c-C_*e_*)[-t-\log(1-t)].
$$
Conditional independence of the interiors and MC101 (6)–(7) give (8) there with $D_*$ on its right. In the passage to smooth modulated smears the error coefficient $b/(m\sqrt{e_*})=O(1/\sqrt{\log(2\beta)})$ is bounded and tends to zero. The one-cell amplitude is polynomial in $m$ since $r_*\le m^{-2}/\sqrt{e_*}$. These are the changes required by MC101 (9)–(11), so its uniform bounds for every fixed strictly ordered list and MC100 §4's simple-vacuum conclusion apply. This permits a one-dimensional completion. For MC102 (3)–(8) the same changes give $b/m=O(\beta^{-1/2})$, $m^4 r_*^2\le1/e_*$, and the remainder $C m^4\beta^2 e_*^{-1}\exp(-c_T m/b)$ vanishes uniformly. Hence the criterion (1) of MC102 applies separately with this new choice. The extension of the old formulas to $m\ge\beta^2$ uses their old $b=2\lceil\beta\rceil$, $b/m=O(\beta^{-1})$ and $b/(m\sqrt e)=O(\beta^{-2/3})$, with the same vanishing remainder and polynomial amplitude. No pressure lower depends on $m$ in this use. We never compare Fourier densities at different strides as if they were equal.

## 6. Charging the ratio to pressure curvature

For $\beta\in[X,2X]$ put $e_0=\max_{[X/2,3X]} e_*(u)$ and use the positive measure
$$
 \nu=\partial_u^2[p(u)+(c-C_*e_0)\log u]
$$
on the open window $(X/2,3X)$. Positivity follows from (1) by taking large even boxes before the pressure limit. The AN34 mean in §1 on large equal tori gives
$$
          \nu((X/2,3X))\le C e_0/X.                              \tag{10}
$$
Indeed the finite corrected pressures have derivative bounded in modulus by $C e_0/X$ throughout this fixed window for sufficiently large periods, so their limit is Lipschitz with this constant. There is no differentiation of an error in a pressure expansion. The weaker $O_{\log}(1/\beta)$ mean from [CT34 §6 (9)](collar34.md), with its reduced-scale local inputs, suffices for (3) with an extra fixed logarithmic power and for the same finite-logarithmic-measure conclusion.

For large $X$, $D_*(t)\le D_\beta(t)$ of MC101 because $C_*e_*< C_0 e$ and $e_*<e$. Thus $r_*\ge r$. For $h=\beta r_*$ we have
$$
 \left(\frac{r}{r_*}\right)^2
  \le \frac{D_*(r_*)}{e r_*^2}
  \le \frac{e_*}{e}+\frac{\beta^2}{e h^2}
            \int(h-|u-\beta|)_+\,d\nu(u).                       \tag{11}
$$
The first inequality uses $e r^2\le m^{-4}$, and the second is the triangular second-difference identity. If $\eta$ exceeds twice the first term, violation of the threshold forces a centered interval with $\nu(I)/|I|\ge c'\eta e/X^2$. The disjoint interval selection of [MC101 §6](matching101.md), or the one-dimensional maximal inequality for measures, bounds the length by $C X^2\nu((X/2,3X))/(\eta e(X))$. The smaller thresholds are trivial. This proves (3). Both root functions are continuous in $m$ at fixed $\beta$ by strict increase, so one can take the supremum over a countable dense set. Corners of $p$ are included.

Take $X=2^j$, $\eta=X^{-\gamma}$, $0<\gamma<1/3$. The exceptional lengths divided by $X$ sum. Outside their union every ordered $n$-point function of the old field, $n\ge1$, is $O(X^{-n\gamma/2})$ on compact ordered sets, by the scalar ratio and §5. This includes the concatenations for centered reflected vectors. For the old contrast use [MC102 (8)](matching102.md), bounding its compact band term by $C\exp(2TK)$ times the old one-point reflected return at buffer $T>0$. First refine at fixed $K$ and then take $K\to\infty$. Equivalently any surviving old contrast would give a nonzero centered old vector. Either argument uses the original MC102 block size for its contrast. With the threshold $\eta=X^{-1/3}\log^2(2X)$ one gets the same exceptional-set conclusion and, off it,
$$
        m^4 r_*\ \ge\ c' m^2\sqrt{\beta}/\log^{3/2}(2\beta)
$$
by the very same maximal bound on $D_*(r_*)/r_*^2$ before dividing by $e$. The universal upper is $m^2/\sqrt{e_*}$.

The obstruction also localizes. If $(r/r_*)^2\ge\eta$ for fixed $\eta>0$ at a proposed running, (11) forces the excess curvature above on an interval of half-width
$$
               h\le \beta m^{-2}/\sqrt{\eta e}.
$$
In particular survival at that normalization on an exponential running requires a narrow excess there. The test gives a necessary condition. With the stronger ordinary equal-torus input of [OS40 §4 (9)](oneside40.md), the exceptional length estimate localizes to **every** interval $J\subset[X,2X]$ of length $W\ge1$ as
$$
 \big|J\cap\{\sup_m(r/r_*)^2>\eta\}\big|
    \le \frac{C}{\eta}\big[ W X^{-1/3}+ X^{1/6}\log^K(2X)\big]      \tag{12}
$$
for some fixed $K$, with the same range of $m$ as (3). Indeed $h\le\beta m^{-2}/\sqrt{e_*}<1$ even before imposing the threshold. Enlarge $J$ by two on both ends. In the volume limit the derivative of $p$ is $-c/u-d/u^2+O_{\log}(X^{-5/2})$ a.e. there by integration of OS40 (9) on fixed subintervals, summing the six orientations and then taking the even periods to infinity. The derivative of the corrected convex pressure thus varies across the enlargement by at most $C W e_0/X^2+C X^{-5/2}\log^K(2X)$, by comparing differentiability points and then passing to one-sided slopes. This bounds the local $\nu$-mass. Insert it in the same covering argument. This refinement depends on the full signed shell comparison of OS40. No such remainder is needed for (3).

## 7. Controls, sources and decision

* At flat links (6) uses nine transverse color directions. Keeping twelve would incorrectly retain the three longitudinal directions. In (9) with just two opposite edges at each end the constant coefficient is $f_{00}-f_{01}-f_{10}+f_{11}$. Any function of the first end alone gives zero, whereas deleting one of the two endpoint differences need not. The transported linear trace bound uses $\operatorname{tr}(Q^t(P-Q))=-\|P-Q\|_{\rm HS}^2/2$ for orthogonal $P,Q$.
* For independent gamma cells of shape $c$ and rate $\beta$ the pressure is $-c\log\beta$ up to a constant. Both normalizations are nonzero and their squared ratio has order $\beta^{-1/3}$, yet every separated centered product vanishes. Conversely $p(u)=-c\log u+\sum_{k\ge1} e^{-k}(k-u)_+$ has the same mean estimate to all algebraic orders at large $u$, allowing one-sided slopes. At $\beta=k$, $m=e^k$ both roots are asymptotic to $e^{-3k}/k$ since the corner contributes $k e^{-k}t$ at those radii. Thus the ratio tends to one along this sequence. Smooth each hinge by a symmetric probability bump of radius $e^{-5k}$ for the same test with smooth pressure, since the difference in the relevant second difference is $O(e^{-6k})$. These are scalar controls for (11), without a Wilson interpretation.
* A free scalar of mass $M\ge0$ has density $1/(M^2+|q|^2)$. The contrast on any nonzero radial box is positive. For a nonnegative spatial bump with nonzero integral, the buffered return has measure $|\widehat f(p)|^2 e^{-2a\omega_p}\,d^3p/((2\pi)^3 2\omega_p)$ at $\omega_p=\sqrt{M^2+|p|^2}$, $a>0$. This is integrable at zero even at $M=0$ and has edge $M$. A common multiplier tending to zero erases the vector in both cases. A hidden independent two-level factor of energy tending to zero could still cost at most $\log 2$ in log heat and be invisible throughout this completion.

[Exact algebra tests](match103.py) evaluate all 16 ordered Hessian blocks on a plaquette of rational unit quaternions, check the same-link commutators against first derivatives and compare the leading contraction of (6) against the direct four-index sum, verify (9) and the rotation cross trace, and build the periodic coboundary on a two-site side in all four axes for the flat traces. The tests reject the missing frame, omitted transpose, dropped quadratic product and longitudinal count. These are finite self-checks only.

**Sources and scope.** Compared W10, MA63, MC100–102, AN34 (1) with its DA33, SC33 and local tree inputs, CT34 §6 (8)–(9) at $v\asymp\beta^{1/4}$ for large even periods, and OS40 §4 (9) with its HP40, H37, CW40 and SR40 assumptions. For the scale construction compare David Brydges, G. Guadagni and P. K. Mitter, [Finite range Decomposition of Gaussian Processes, Theorem 1.1, §3 (3.8)–(3.16), Lemma 3.1 proof](https://arxiv.org/pdf/math-ph/0303013#page=8). They average translates of harmonic extensions and use translation invariance for positivity of the scalar finite-range fluctuation covariance in $d\ge3$, nonnegative resolvent parameter and large dyadic scale ratio. Here the signed annular decomposition only needs two kernel differences. Averaging a common path anchor makes (8) work with fixed arbitrary boundaries and preserves the directed incidence count in (6). No Gaussian decomposition theorem is invoked for Wilson links.

A statistical comparison is Thomas A. Louis, [Finding the Observed Information Matrix when Using the EM Algorithm, §3.1 (3.1)–(3.3) and Appendix](https://markirwin.net/stat221/Refs/louis1982.pdf#page=3). For a regular incomplete-data likelihood the conditional expected score and the conditional covariance enter its first and second derivatives, respectively, by differentiation of the fiber integral. For a bounded block tilt $tY_B$, the observed variable is the skeleton and the conditional variance is the information lost on integrating out the interior. Here the curvature lower bound is uniform under every tilt used, before averaging, by (1). The conditional integral is smooth by compactness and boundedness. No iteration or estimation hypothesis is used. Default-branch searches for Wilson conditional variance pressure susceptibility and Wilson parametrix curvature covariant, and an open-PR search for Wilson susceptibility, gave no hits. No priority inference.

**Decision.** On the stated inputs a nonzero old normalized limit throughout a continuous large-coupling range fails. For discrete calibrations test the excess in (11) before attempting the old lower. For (2), seek a positive MC102 radial difference with the new block and normalization on the proposed running. Even that would only supply a nontrivial ordered sector. The comparison with the physical heat at the same running, totality and simplicity on the intended full space remain open.
