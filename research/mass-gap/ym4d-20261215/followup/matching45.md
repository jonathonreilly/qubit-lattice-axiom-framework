# MW45. Summing the Wilson score in a common family of averaged transports

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, matching45. Working implication from [MW44 §§1–6](matching44.md), [SHL44](shell44.md), [DC44 §3](driftcheck44.md), [BC43 §2](cross43.md), [WB43 §§1–5](bccheck43.md), [AT43 (1)](thin43.md) in [CS43 §3](seed43.md), [TB41 (1)](tree41.md) with [HT42 §1](chartcheck42.md), and their stated inputs at [4af35afc](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/4af35afce372449fa52060b378418772b84f62a6). Same family, no independent or formal verification. No empirical input. The delicate steps are the averaged derivative in §2 and the order of substitutions in §§4–5.

## 1. Claim and plan

Take ordinary isotropic pure four-dimensional Wilson SU(2) with product probability Haar and action $\lambda^2\sum_f(1-\operatorname{Re}U_f)$, half trace, $\lambda=\sqrt\beta\to\infty$. Use even tori with shortest period $n$, or the stationary law taking time infinite first on the even spatial side $n$. Work in embedded lifts with $n/r\to\infty$. For every fixed $0<\delta<1/100$, the claim on the above inputs is [SHL44 (1)](shell44.md) on the enlarged range
$$
       \lambda^{9/10}\le r\le\lambda^{13/12-\delta},\qquad r\text{ dyadic}.        \tag{1}
$$
Thus on a fixed multiple of $r$, let $F_x^T=\lambda\operatorname{Ad}_{T_x}\operatorname{Im}U_x$ on positive faces of a corner tree with an allowed incoming path, and $Z=\langle w,F^T\rangle$ with deterministic $|w|\le C r^{-2}$. Orientations and colors may be combined. Write $v=\langle w,dd^*\Delta^{-1} w\rangle$ using infinite lattice differences. For $t$ in a compact set and large dyadic $D$ fixed first,
$$
 \mathbb E|Z|\le C',\qquad
 \sup_{|B|\le1}\left|\mathbb E B(e^{it Z}-e^{-t^2v/2})\right|
              \le C'D^{-2}+o_D(1).                                    \tag{2}
$$
The supremum uses raw links outside a concentric box of side $C_*Dr$. A fixed list of allowed signed corner trees in a common lift from a common root can be replaced by one tree in first norm, including the actual incoming paths of $O(\log r)$ straight runs. The exterior estimate is averaged in the true law and gives no pointwise control on rare boundary conditions.

It suffices to treat $r\ge\lambda$, using SHL44 below. Set
$$
 M\asymp\lambda^b,\quad b=5/6-\delta/4,\qquad
 L\asymp\lambda^{11/12},\quad N=r/M,\quad J=L/M,
$$
with dyadic sides. Allow fixed multipliers throughout. Write $\lesssim$ for fixed logarithmic losses and constants possibly depending on $D$. Charts of sufficiently large fixed multiples of $M$ are used only in their central regions, with the local inputs of MW44 justified at this exponent as in DC44 §3. All projections, restrictions, logarithmic moments and negligible exceptions below use those conventions. We use $L^p$ in probability, counting norms otherwise.

In MW44 (13) the conversion back to a thin tree costs $\sqrt M/\lambda$ or more per unit patch. The hats cost $N^3$ units. Here each signed score is tested in an auxiliary frame built entirely out of raw links. Its matrix is allowed to be a contraction. We use the **same auxiliary face field** at every occurrence of a face in the overlapping hats. The conversion back to the actual tree takes place only on their sum. The original mark stays in the multiplier throughout, except for the local differentiation in MW44. No simultaneous coupling of charts to reference fields enters.

## 2. A translated tree in one chart

At a grid point $p$ of spacing $M$ and for $x\in p+[0,M]^4$, take $d_0$ uniformly distributed on the integer box $[0,M)^4$. On the side-$2M$ positive corner tree rooted at $p-d_0$, go from $p$ backwards to this corner, then forward to $x$. Denote the **average of the adjoint matrices** of these paths by $K_{px}$, with raw links, and by $K_{px}(A)$ with chart links. Thus with $g_z=\operatorname{Ad}_{G_z}$,
$$
                  K_{px}(A)=g_p K_{px} g_x^{-1}.
$$
Averages are finite deterministic functions of the links. We do not average marked probability laws. The path to a neighboring grid point in a positive direction is included. A negative coarse edge uses the transpose of the positive one.

Use $Y_x(A)=\lambda\operatorname{Im}U_x(A)$, $E(u)^2=\|du\|^2+\|d^*u\|^2$ in the open chart, and $k_a(z)=(1+|z|)^{-a}$. When all involved paths and faces lie in the central comparison region, the two bounds needed are
$$
 \begin{split}
 \|K_{px}(A)-I\|_{L^2}&\lesssim 1/\lambda,\\
 \mathbb E\left|\sum_x w_x\big[K_{px}(A)Y_x(A)-(dA)_x\big]\right|
       &\lesssim 1/\lambda+M^{3/2}/\lambda^2,\qquad |w_x|\le C M^{-2}.     \tag{3}
 \end{split}
$$
The second bound allows deterministic subsets of the cell and is written for scalar weights and one orientation. Both estimates are for the actual chart marginal. The inverse energy kernel is bounded by $C k_2$.

**Inclusion of a link.** For a fixed endpoint $z=p$ or $x$ the expected number of visits to a link at $y$ by its tree leg is at most $C k_3(y-z)$. Indeed at dyadic parent side $s\le 2M$ the parent corner relative to $z$ has point masses at most $16s^{-4}$ by reducing $z-p+d_0$ modulo $s$. For each child choice and run direction at most $C s$ such corners can use the link, and it must be within $Cs$ of $z$. Sum $C s^{-3}$ at these scales. Consequently
$$
  \sup_{p,x}\mathbb E_{d_0}\sum_{y\ {\rm on\ path}}|u_y|
       \lesssim E(u),\qquad \|(DK_{px})_{ij}\|_{E^*}\lesssim1/\lambda.       \tag{4}
$$
Use $k_3*k_3\le Ck_2$ and the logarithmic sum of $k_2^2$ in four dimensions for a single pole, then the triangle inequality. The first estimate applies to arbitrary signs on the occurrences. The derivative bound follows by the product rule with orthogonal factors, also on the smooth extension of BC43 §2. For an individual path the corresponding factor is $\sqrt M$ by line summability.

In the symmetric reference $V$ of MW44 §1, energy Poincaré and (4) give the first bound in (3) about its mean. The mean differs from $I$ by $O_{\log}(M/\lambda^2)$. Indeed each unaveraged path matrix $R$ has scalar mean by color rotations and $\mathbb E\|R-I\|_{\rm HS}^2\lesssim M/\lambda^2$ by WB43 §4, so use $\|R-I\|_{\rm HS}^2=2\operatorname{Tr}(I-R)$. Transfer by (4) using $W=A-V$ cut off as in WB43 (6), $\|E(W)\|_{L^2}\lesssim1$. This proves the first assertion, with $\|K_{px}(A)-K_{px}(V)\|\lesssim E(W)/\lambda$ simultaneously for these $x$ on this coupling.

**The weighted reference estimate.** Write $P(V)=\sum w_x(K_{px}(V)Y_x(V)-(dV)_x)$ and $a=\|w\|_{\ell^2}$. Then
$$
       \|P(V)\|_{L^2}+\big\|\|DP(V)\|_{E^*}\big\|_{L^2}
                    \lesssim a(1/\lambda+M^{3/2}/\lambda^2).            \tag{5}
$$
Here are details to distinguish cancellations of averaged rows from bounds valid for single paths.

* With the shift fixed, use BC43 (4)–(5) on the forward tree. The extra reverse leg is a common trunk of $O(\log M)$ runs. Its occurrence weights $b_y$ are all $a$ and their $k_2$ quadratic form costs $O_{\log}(M a^2)$ by line summability. Thus the full occurrence form costs $O_{\log}(M^2 a^2)$ as in BC43 (4), including cross terms by a comparable positive kernel. A subtree sum $S_y$ has second norm $\lesssim b_y$, and $|S_y|\lesssim b_y$ simultaneously off negligible sets using BC43's logarithmic moments. The common trunk drops from the vector norm, and its own descendants are the whole packet. These estimates hold for repeated geometric links by indexing occurrences, and $S_y$ including the prefix has zero mean by common color symmetry.
* For the **mean gradient**, each path insertion in $\sum w_x DR_x\,Y_x$ has mean coefficient $O_{\log}(\sqrt M b_y/\lambda^2)$. Subtract the skew insertion at identity applied to $S_y$, of mean zero. The prefix fluctuates about identity by $O_{\log}(\sqrt M/\lambda)$ and the local logarithmic derivative differs from its signed value at zero by $O(|V_y|/\lambda^2)$, as in BC43 (6). This costs $O_{\log}(M^{3/2}a/\lambda^2)$ in the dual. In $\sum w_x(R_x DY_x-d)$ the mean of $R_x-I$ costs $O_{\log}(M/\lambda^2)$ against $d$. The mean coefficient of $R_x(DY_x-d)$ costs $O_{\log}((1+\sqrt M)/\lambda^2)$ before weighting by Taylor expansion, $\mathbb E V=0$ and Cauchy. Charge $CM$ in the dual for this last local term. These estimates survive averaging.
* In the **Hessian**, two differentiations on the path cost $O_{\log}(M^{3/2}a/\lambda^2)$ in second norm of the energy Hilbert–Schmidt norm even before averaging. Group by the later occurrence $y$ with coefficient bounded by $C|S_y|/\lambda^2$. Earlier positions in the two copies have kernel sum $O_{\log}(M)$ along their prefixes. The sum for the two later positions costs $O_{\log}(M^2 a^2)$ by the preceding occurrence bound. Repeated insertions are included. The $K_{px}D^2Y_x$ term costs $\lesssim a/\lambda$ since its squared norm is bounded by $C\lambda^{-2}\sum |w_x w_z|k_2(x-z)^2$ up to bounded shifts.
* For the mixed term differentiate **after averaging**. In an orthonormal energy basis $u_j$, the squared Hilbert–Schmidt norm of $\sum w_x DK_{px}\, DY_x$ is bounded by
$$
   C\|DY\|_{E\to\ell^2}^2 \sum_{x,j}|w_x|^2 |DK_{px}[u_j]|^2
                   \lesssim \|DY\|_{E\to\ell^2}^2\,a^2/\lambda^2 .
$$
Here the other slot is estimated by duality and (4) handles the displayed sum. The operator norm costs $O_{\log}(1)$ in second norm by $DY=d+O(|V|_{\rm local}/\lambda)$ and $M/\lambda=o(1)$. Averaging squared norms of unaveraged rows would lose $M$ here.

Apply Poincaré first to $DP$ and then to $P$, centered by color symmetry. This proves (5).

**Transfer of (5).** The linear term $DP(V)[W]$ costs the right side of (5) up to logs by Cauchy. The local Taylor remainder of $Y$ costs $C M^{-2}\|W\|^2/\lambda\lesssim E(W)^2/\lambda$. The product of the change of $K$ and $DY(V)W$ costs $\lesssim E(W)^2/\lambda$ by (4) and the amplitude bound outside negligible sets. For the remaining path remainder times $Y(V)$ use the ordered telescoping of WB43 (10) separately for each shift. With preceding factors at $A$ and subsequent factors at $V$, subtract the linear term at $V$. The preceding prefix change and local second derivative give a total at most
$$
 C_{\log}\frac{\sqrt M E(W)}{\lambda^2}
                 \sum_y |W_y|\,|S_y(V)|
           \lesssim M^{3/2} a E(W)^2/\lambda^2
$$
up to logs by the occurrence bound and duality. The suffix through the differentiated occurrence still uses $V$. This proves (3) with only second moments of $E(W)$. Smooth extensions, polynomial moments on negligible sets and restrictions are as in WB43. Separately, the **raw** averaged packet $\sum w_x K_{px}\lambda\operatorname{Im} U_x$ has bounded second norm by TB41 on each shifted side-$2M$ tree, removing the common reverse trunk and using Jensen. We will need this bound before using the second line of (3).

## 3. Common raw transport and its local defect

Fix an $M$ grid covering the enlarged lift and choose a lower grid corner $o$ below all points used, at distance $O_D(r)$. Use a fixed short incoming path of boundedly many straight runs from the original common root to $o$. Write $X_p$ for its adjoint followed by the product of coarse $K$'s from $o$ to $p$ in a fixed coordinate order, one edge at a time. All these matrices have norm at most one. In a grid square, the two products from the lower to the upper diagonal corner differ in $L^2$ by $\lesssim1/\lambda$. Indeed one chart covers all paths for that square. Apply the first line of (3) four times and remove the same gauges at both ends. This is now an estimate for **raw links**. Also $\|I-K_{pq}K_{pq}^{\,t}\|_{L^2}\lesssim1/\lambda$ on one edge by the same argument.

For a positive oriented neighbor $q$ of $p$ it follows that
$$
 \|X_p K_{pq}-X_q\|_{L^2}\lesssim N/\lambda.                        \tag{6}
$$
Move the last edge through at most $C_D N$ later-axis edges using those squares. The transpose gives the reverse bound by charging the single-edge orthogonality defect. For any bounded list of nearby grid points in a common patch chart, (3) and (6) therefore give
$$
          \|X_p g_p^{-1}-X_i g_i^{-1}\|_{L^2}\lesssim N/\lambda          \tag{7}
$$
for $|p-i|\le C M$, following a bounded number of grid edges in the central region. Only the last conversion uses that patch chart. All intervening square comparisons are inequalities on the raw law, so no coupling or identification of gauges from separate charts is required.

For $x$ in the half-open $M$-cell at $p$ set
$$
                \widehat F_x=X_p K_{px}\lambda\operatorname{Im}U_x .
$$
This single raw field is defined independently of the hats. If $u$ is a deterministic face array of size $C M^{-2}$ in the patch centered at $i$, put $O_i=X_i g_i^{-1}$. By (7), Cauchy on the raw averaged cell sums in §2, then the weighted part of (3),
$$
 \mathbb E|\langle u,\widehat F-O_i dA\rangle|
         \lesssim N/\lambda + M^{3/2}/\lambda^2.                    \tag{8}
$$
All $dA$ in (8) belong to this one patch. In particular $O_i$ is common to the whole differentiated support there.

## 4. Returning to an actual tree at size $r$

For any allowed signed tree $T$ in the lift with the same initial root, and deterministic $|w|\le C_D r^{-2}$ on a fixed multiple of $r$, we claim
$$
 \mathbb E|\langle w,F^T-\widehat F\rangle|
 \lesssim \lambda^\zeta
      \left[(r/L)^2 N\sqrt M/\lambda + N^2 J\sqrt M/\lambda\right],
           \qquad \zeta=\delta/4.                                  \tag{9}
$$
The grid can be unrelated to the tree. The small fixed power uses AT43 via CS43 §3. Explicitly, off a set of arbitrarily small prescribed inverse polynomial probability, two paths with common endpoints and $O_D(\log r)$ signed runs in a box of side $s=M,L$ or $O_D(r)$ differ in adjoint norm by $\lesssim\lambda^\zeta\sqrt s/\lambda$ when the runs stay in that box. Sort the concatenated word by adjacent swaps, using fixed sufficiently large order in AT43 and union over the polynomial number of rectangles in the enlarged lift. Axis-wise stable sorting stays in the coordinate ranges of the original word. All lengths are $o(\beta)$, with diverging period margins. Exceptional costs against the raw bounded readings are negligible by increasing the failure exponent. This comparison with a straight coarse edge applies to every individual path in its average. For a coarse product of many edges first replace each edge separately at that price at scale $M$, then combine consecutive straight edges.

Partition the original tree into its actual $L$-cells. For each such corner $c$ let $p_0$ be a grid point at distance $O(M)$, and $H$ a short rectilinear adjoint from $p_0$ to $c$. Replace the tree prefix to $c$ by $X_{p_0}H$, leaving the original suffix and faces. There are $O_D(N)$ coarse edges. After their separate replacements the remaining path comparison costs $\lesssim\lambda^\zeta\sqrt r/\lambda$ and is absorbed by $\lambda^\zeta N\sqrt M/\lambda$. The original unrotated $L$-cell sum has **first** norm $O_D((L/r)^2)$ by SHL44 at $L$, including signed trees by the change in WB43 §5 there. Here $\lambda^{9/10}\le L\le\lambda^{37/36-\delta}$ eventually and $n/L\to\infty$. Multiply on the high probability event and sum over $O_D((r/L)^4)$ cells. This gives the first cost in (9). Using only a second moment of the prefix against this first moment would be invalid.

In each such cell use its actual $M$-subcells of corners $a$ and intersect them with the auxiliary $M$-grid cells of corners $p$. There are $O_D(N^4)$ intersections in all. Choose a short rectilinear adjoint $H_{pa}$ from $p$ to $a$. The prefix $X_{p_0}H$ followed by the actual suffix from $c$ to $a$ differs from $X_p H_{pa}$ in second norm by at most
$$
 \lesssim JN/\lambda+\lambda^\zeta(J\sqrt M+\sqrt L)/\lambda .
$$
Indeed travel from $p_0$ to $p$ in coordinate order in $O(J)$ coarse steps. Replace $X_p$ by this continuation of $X_{p_0}$ using (6) also in reverse. Straighten these steps individually at scale $M$, then compare the remaining two short paths in the $O(L)$ box. The first term is absorbed since $N\le\sqrt M$. Apply Cauchy to the actual $M$-cell sums of second norm $O_D(N^{-2})$ by TB41, with arbitrary omissions and signed axes as in HT42 §1.

To finish the substitution on one intersection use one chart around both corners. After factoring out $X_p$, the short connector $H_{pa}$ in this chart differs from identity by $\lesssim\sqrt M/\lambda$ in second norm by WB43 §4. Charge it against the original cell sum before the linear change. Replace the remaining true suffix packet by the chart differential using WB43 (10) and §5 and the auxiliary one by the same differential by (3), with weights scaled by $N^{-2}$. The error is $\lesssim N^{-2}\sqrt M/\lambda$ since $M\ll\lambda$. Summing gives (9). This also proves the two-tree change by subtraction in the same raw auxiliary field. Positive faces keep their actual bases even for reversed axes.

## 5. The signed compact score

Take $S=\langle a,F^T\rangle$ with the actual positive tree, $|a|\le C_D r^{-2}$. In the interior of the enlarged lift take deterministic compact one- and three-forms $h,l$ with
$$
 |h|+|l|\le C_D/r,\qquad |\nabla h|+|\nabla l|\le C_D/(rM),\qquad
 u=dh+d^*l,\quad |u|\le C_D r^{-2}.                                  \tag{10}
$$
The last condition is imposed on the **sum**. The compact tests used to prove SHL44 (1) all satisfy it by their shell product rules. With $B$ as in (2), and $\varphi,\varphi',\varphi''$ bounded smooth with fixed bounds, we claim
$$
 \mathbb E B\left[\varphi(S)\langle u,F^T\rangle
             -\varphi'(S)\langle a,dh\rangle\right]=o_D(1).              \tag{11}
$$
Enlarge the original tree as in SHL44 §2, retaining its raw incoming path and appending the reverse of the added prefix so that its old readings agree exactly. All calculations use the enlarged tree. Choose the exterior box constant large enough for all local charts and paths.

Use product hats $\chi_i$ at the $M$-grid points, sum one on a neighborhood of the support, bounded overlap. Write $h_i=N\chi_i h,\ l_i=N\chi_i l$ and $u_i=dh_i+d^*l_i$. These are unit patches with $|u_i|\le C_D M^{-2}$ and the size and derivative bounds of MW44 §1. Crucially, with no absolute values inside the sums,
$$
 \sum_i N^{-1}\langle u_i,\widehat F\rangle=\langle u,\widehat F\rangle,\qquad
 \sum_i N^{-1}\langle a,dh_i\rangle=\langle a,dh\rangle .               \tag{12}
$$
All bases, including those on which $u$ vanishes, are kept through this addition. Use (9) once on $u$, and (8) separately on the $O_D(N^4)$ unit patches with factor $N^{-1}$. Since $\langle d^*l_i,O_i dA\rangle=0$ exactly, the field term left per unit patch is $\langle dh_i,O_i dA\rangle$. The cost so far is (9) plus
$$
                      \lesssim N^4/\lambda+N^3 M^{3/2}/\lambda^2 .     \tag{13}
$$
In particular the difference from the original thin tree was charged on $u$, with no $N$ from differentiating a hat. The signed equality (12) is in raw variables. No equality of neighboring chart differentials was asserted.

**Moving the multiplier.** Apply [MW44 (2)](matching44.md) with matrix entries of $O_i=X_i g_i^{-1}$, using the original $S$ for the Gaussian divergence subtraction and its listed-cell substitution $S'$ for the chart derivatives. Here the subscript $i$ on $g$ is the patch center. All listed cells are the original tree's side-$M$ cells meeting the varied links, potential correction and incident faces, contained centrally in this one chart. Keep their actual prefixes $O_c=\operatorname{Ad}_{T_c}g_c^{-1}$ in $S'$, replacing their suffix packets by $dA$. The following details specify each price relative to one unit patch.

1. In the projected-normal integration $B,S,X_i$ are fixed, since they use raw links only. The derivative of $g_i$ costs $\lesssim1/\lambda$ by SH40 (8) as in MW44 §6. For the full polarized energy the change from $\varphi(S)$ to $\varphi(S')$ costs
$$
           \lesssim N^{-2}(\sqrt M+M^{9/10})/\lambda .
$$
Use MW44 (11)–(12) and SHL44 §2. The second-norm change costs $\lesssim N^{-2}M/\lambda$, multiplied by $M^{-1/10}$ for the remainder of WB43 (7). The harmonic discrepancy vanishes against the whole polarized energy. Each entry of $O_i$ has modulus at most one. The local corrected score error of MW44 (2) is $\lesssim1/\lambda$ since $M/\lambda=o(1)$.
2. For a listed $c$ we have
$$
                 \|O_i-O_c\|_{L^2}\lesssim
                            \lambda^\zeta N\sqrt M/\lambda .            \tag{14}
$$
Compare $X_i$ followed by a short connector to $c$ with the actual prefix, by the straightening argument in §4, and use WB43 §4 on the connector in this chart. In the term differentiating a listed $dA$ along $h_i$, the color matrix is $O_i O_c^t$ up to transposition. Since $O_c$ is orthogonal, (14) costs only its right side times $C_D N^{-2}$ by $\sum_{\rm listed}|a||dh_i|\le C_D N^{-2}$. One does not use orthogonality of $X_i$. The return from $\varphi'(S')$ to $\varphi'(S)$ uses the same coefficient bound times $\lesssim N^{-2}\sqrt M/\lambda$. For $y=Y_{h_i} A$ of MW44 the corresponding differentiated linear term costs $\lesssim N^{-2}/\lambda$ including its prefactor, by MW44 (3) and the linear dual estimate there.
3. At fixed gauge parameters the raw derivatives of $X_i$ along either $h_i$ or $y$ cost $\lesssim1/\lambda$ in second norm. Only boundedly many coarse edges of the axial route can have paths hitting the varied region of diameter $O(M)$, since each edge's paths stay within $O(M)$ of that edge. A path uses $O(M\log r)$ occurrences there, and each costs $C|h_{i,e}|/\lambda$ or $C|y_e|/\lambda$ with $\|y_e\|_{L^2}\lesssim1/M$. The same count applies to the incoming path. Products of the other matrices have norm at most one. All derivatives in this use of MW44 are polynomially bounded on the chart.
4. The actual prefixes in $S'$ still move. Sum these prices by occurrence as in MW44 after (14). For each of $O_D(N^4)$ actual cells the unrotated sum has second norm $\lesssim N^{-2}$, using TB41 or the listed linear substitution. A prefix meets only $O_D(N\log r)$ enlarged patches along its straight runs, by bounded transverse multiplicity. Its derivative in each has second norm $\lesssim1/\lambda$ as above. Cauchy, the factor $1/N$ for the patch and the full cell sum thus cost $\lesssim N^2/\lambda$ **globally**. An unlisted cell has no suffix or face derivative. The additional $O_i$ derivative in step 3 has global cost $\lesssim N^3/\lambda$.

The exterior factor is unchanged under these differentiations. Use bounded exterior approximation as in SHL44 §2. All assertions before summation are marginal inequalities on the actual law. In addition to (9) and (13) the resulting error is bounded up to logs by
$$
       N M^{9/10}/\lambda+\lambda^\zeta N^2\sqrt M/\lambda+N^3/\lambda .    \tag{15}
$$
At the top exponent of (1) the two terms in (9) have powers $-21\delta/8,-9\delta/8$, the two in (13) have powers $-3\delta,-21\delta/8$, and (15) gives $-39\delta/40,-1/12-11\delta/8,-1/4-9\delta/4$. All decrease with decreasing $r$. This proves (11). The estimate is on signed expectations even when the original multiplier depends on the full family of tree prefixes.

## 6. Shell, crossing and scope

Here are the points required to reuse SHL44. For zero-total arrays $w$ of size $O(r^{-2})$ take the two infinite Hodge potentials and their common cutoff at $Dr$ as in SHL44 §§3–4. They satisfy the first two bounds in (10) since $M\log r=o(r)$ and the first kernel difference has absolute sum $O(r)$ on the support. By the common-cutoff product rule $u=w$ on the interior and $|u-w|\le C D^{-5} r^{-2}$ on the outer shell. Thus (10) holds even for rough $w$. Use $a=u$, $\varphi(s)=s/\sqrt{1+s^2}$ in (11) to obtain $\mathbb E|\langle u,F^T\rangle|\le 1+\|u\|^2+o_D(1)$ by orthogonality. If $A_r$ denotes the one-cell vector first-moment supremum and $H_r$ the fixed-enlargement zero-total one of SHL44, summing the shell on $O(D^4)$ true subcells gives $H_r\le C+(C/D)A_r+o_D(1)$. The even-sublattice test in SHL44 §3 has exactly the reflected base and sign there. The two-tree change in (9) now gives $A_r\le(5/2)H_r+o(1)$ by the same conditional triple-copy inequality. Choose $D$ fixed large and absorb. This proves the uniform first moment at the scale in question. The use of the smaller $L$-cell bound in §4 reads only the old SHL44 window.

For a general array the same shell costs $C D^{-4}r^{-2}$ pointwise, again satisfying (10). Use the just-obtained bound at side $Dr$ with slack $\delta/2$, for fixed $D$ first. The shell now costs $C D^{-2}$ in first norm in upper limit. In (11) use $a=w$ and $\varphi(s)=e^{its}$, with $\langle w,dh\rangle=v$ on the unchanged interior. Integration of the characteristic equation with initial value $\mathbb E B$ proves (2). Stationary passage is by finite windows at each cutoff and bounded approximation as in SHL44. The conversion (9) depends on the actual paths for every tree. It includes the bridge and time-reflected spatial packets in [MC35 §4](matching35.md).

**Exterior selectors and reflected lists.** For [SW44 (2)](shellcritic44.md), use (11) with the multiplier $\varphi_I(S_1,\ldots,S_k)$ for a fixed list on one true tree and a finite selector $I$ in the exterior. The selector is fixed in both differentiations. The changes of the multiplier and its first derivatives are bounded by the common derivative bounds times $\sum_j|S_j-S'_j|$. The chain rule sums the path prices over this fixed list and gives $\sum_j\partial_j\varphi_I(S)\langle a_j,dh\rangle$ in place of the derivative term. All bounds precede integration over the selector, so no factor depending on its number of choices appears. Use the potentials of one list member at a time with the common cutoff. This gives exactly the input to SW44, including its uniform shell estimate. In [DF44](distribution44.md) use (9) for the sixteen residue-class tree changes before reflection and the signed changes afterwards. These are first-norm changes on full weights. The frequency tails require only the amplitude bound in (2).

Consequently at dyadic spacing $1/m$, $n/m^2\to\infty$, $b_m\to\infty$, $b_m=o(m)$ and every stationary crossing $q_m=q$ with $0<q<q_*$ there,
$$
 \liminf\beta_m/m>0,\qquad
           \boxed{\ \beta_m=o(m^{24/13+\epsilon})\quad
                         \text{for each }\epsilon>0.\ }              \tag{16}
$$
The lower side is [RH41](rh41.md). For the upper side take $r=m$ in (2), remove the exterior test and send $D$ to infinity. The lattice covariance and finite lists of translated packets converge by DC44 §3 and the common-root comparison (9). The bounded marks and filters then give $q_m\to q_*$. Below $m=\lambda^{9/10}$ use the two high-coupling comparisons of DC44 §5 in the stationary order. Thus no subsequence with $\lambda\ge m^{1/(13/12-\delta)}$ survives. Choose $\delta$ with $2/(13/12-\delta)<24/13+\epsilon$. No endpoint or monotonicity is used.

In [EH44 §§1–2](exterior44.md) this supplies (4) with $p=13/12-\delta$ in the upper range, with the same exterior uniformity. The shorter-scale arguments are unchanged. In particular, on the remaining EH44 inputs, $\log Z^0_{2u}(n)\ge c_\delta(n/u)^3$ at $1\le u\le\lambda^p$, $n\ge K_\delta u$, with the actual stationary Perron normalization. This concerns neutral excitations and does not assume disappearance of the seven charges. Under the separate [DF44](distribution44.md) and [LE44](localedge44.md) arguments the wider comparison gives the same unique vacuum in the observed limiting singlet system and the low positive energies there. An additional static factor invisible to these readings is still possible at the level of these tests. No survival, uniqueness of the full vacuum or edge conclusion **at** the positive crossing follows.

## 7. Adverse tests, search and next step

Averaging $K$ only after taking the energy norm of each derivative leaves the mixed Hessian at $\sqrt M/\lambda$. For a finite comparison in Euclidean norm, averaging $M$ orthogonal vectors each of length $\sqrt M$ gives length one, while averaging their lengths gives $\sqrt M$. Charging the return to the thin tree on the separate hats gives a further factor $N$. Using only $M$-cells in the first stage of (9) would cost $N^3\sqrt M/\lambda$, of positive power $1/6$ at the proposed endpoint without slack. Replacing $O_i O_c^t$ by identity without (14) would fail even for two constant but different rotations. The [finite control](matching45.py) checks incidence, the contraction and strip algebra, the signs in the hat sum and the powers. It gives no simulation or verification of the Wilson asymptotics.

Reused [round45](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round45.md), [sources44](sources44.md) and the local arguments cited above. A targeted search for Wilson overlap gauge transport and dyadic paths gave no matching main result. An open PR search for Wilson, dyadic and overlap returned an unrelated consolidation. A literature search on covariant block averaging led to Paul Federbush, [A phase cell approach to Yang–Mills theory VI](https://www.numdam.org/article/AIHPA_1987__47_1_17_0.pdf), pp. 18–19, (2)–(5), with sixteen paths and a group-valued minimization for small fields following Tadeusz Bałaban. Here the average is a matrix contraction on a growing translated family. The weighted reference bound requires the derivative of that average. No continuum approximation or block transformation theorem is imported.

**Next mathematical obligation.** To pass $r=\lambda^{13/12}$ by this proof one needs simultaneous savings in (9), (13) and the first term of (15). Specifically, estimate the signed sum of the coarse square defects against the weighted curls over a strip of length $N$, and the twice-differentiated path contribution in (5) after averaging the ordered pairs. Improve the listed-cell multiplier change against the nonharmonic discrepancy in step 1 of §5, and replace the one intermediate $L$ scale of (9) by successive returns on larger subcells. The three costs can saturate together at the present power. No nonzero mass counterterm has been identified. Even a strict further power gain would leave the approach to $m$ of order $\beta$ and the ordinary neutral heat upper bound at the actual crossing open.
