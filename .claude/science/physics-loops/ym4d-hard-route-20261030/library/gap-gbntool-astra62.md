# Repo search

Row 2015. Research text at `9b6045518`. The target-specific prior file is absent. The November 8 digest covers main and PRs 10114, 10133, 10134 and 10141. I checked its closest hit on PR 10114. `MASS_GAP_LOCAL_BLOCK_ASTRA.md` 106–166 bounds one loop correlation from below. `MASS_GAP_CONSTRUCTION_ASTRA.md` 170–215 gives a cylinder rate that decreases with volume. On main at `8b11ae2bb`, `research/mass-gap/library/gap-skeleton-max.md` 190–196 asks for a ground-state log-Sobolev bound at fixed physical size. Row 2008 records the later five-ref search for the bridge. The open registry has no G-BN owner. FINISH assigns this build to row 2015. [Lead's search](prior/repo-search-2026-11-08.md)

**CITED.** Row 2005 §4 defines the response. Row 2009 proves in §§1–2 that (a) suffices. Checks 2007 and 2013 supply the induction bound and the four-period quantifiers. Row 2014 excludes common pointwise curvature and a Kotecký–Preiss test on separate six-cycles. The numerical readings in rows 2008, 2010 and 2012 supply no premise here. [Row 2005](gap-crux-after-bn-fable.md) · [Check 2007](gap-crux-after-bn-check-astra62.md) · [Row 2009](gap-gbn-astra62.md) · [Check 2013](gap-gbn-astra62-check-opus.md) · [Row 2014](gap-gbn12-astra62.md)

**CITED.** Row 750, GC4, tests angles between conditional projections. Row 1474 §2.2 describes the exterior-uniform patch gap. Row 1849 §6 uses finite square-block influence matrices at smaller coupling. Row 1999 (15) is a heat-bath gap test on a framed box. Row 2001 probes its corner numerically. Here (7)–(8) use local polynomial matrices and the score in the law with both vertex-spin fields. The nearest files in `lean/` concern Haar measure and transfer operators. [Row 750](gap-crux-exercise-astra.md) · [Row 1474](gap-k2-t2-representation-fable.md) · [Row 1849](gap-crux-carbon2.md) · [Row 1999](gap-bnfull-astra62.md) · [Row 2001](gap-boxgap-guide-astra62.md)

**CITED.** Row 1985 (11) sums nonbacktracking two-slice correlations, allowing repeated edges. Row 1889 §7 uses first repeats in a square. Rows 862 §5 and 876 G2 discuss a weighted Bochner estimate in a convex chart and the one-form Laplacian. PR 10114 uses mixed-boundary Bochner in `MANUSCRIPT_RG.md` 4296–4300. The results below concern simple bond supports in the exact orbit-bridge logarithm and an integrated square completion on its full compact lift. [Row 1985](gap-m1r-astra62.md) · [Row 1889](gap-strong-planar-astra62.md) · [Row 862](gap-pe-max.md) · [Row 876](gap-brainstorm2-max.md)

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, give the one-bond multipliers, temporal Haar projection and stack law in GL3, GL8 and GL13–14 (outline 2197–2231, 2315–2335 and 2456–2498 at `31a47c543775`). Their polymer theorem begins with a separate activity estimate (1150–1174). The plateau discussion says “No spectral gap above the invariant subspace has been proved” (3717–3720). CA-I 47616–47634 cites Tadeusz Balaban's CMP 96 positivity bound at the trivial background for a constrained quadratic form. [Outline index](sa-index/README.md) · [CA-I index](sa-index/ca-4.12-4.19/README.md)

At $\beta=51/50$ the uniform Wilson response remains open. Equation (1) bounds a full signed winding family in the required mixed-derivative norm. Equation (6) shows why an absolute sum at the same coupling fails. Equations (7)–(8) give a finite sufficient condition for the full response. Equation (10) rules out its first pointwise version. This row grants no scientific status.

## The signed winding sum

**PROVED by hand.** Fix $\beta=51/50$. On a rectangular spatial torus let the third period be $k$. Take all three periods even and at least 66. Orient each bond once. A cycle in $\mathcal W_3$ makes one positive step in direction 3 in each plane, in cyclic order. Before that step it can make **any** simple horizontal path in that plane, including an empty path. It must close. The horizontal paths may wind. Each support is counted once.

1. For the exact signed sum $L_3$ of the log contributions on these supports, there is a constant $C$ independent of the periods and both pins such that
   $$
   \sup_{x,y,\ |v|=1}
   \left(\bar\nu_{xy}\left|\nabla_w\partial_{x,v} L_3(x,w)\right|^2\right)^{1/2}
      \le C k(143/144)^{k/2}.                                      \tag{1}
   $$
   The result holds on changing axes. It is an estimate in the norm of the remainder in row 2009 (12).
2. There is a flat pin $x$, a single link $e$, and a unit variation on $e$ for which the corresponding sum of absolute terms grows exponentially in $k$ on square transverse sections of fixed side. This holds after differentiation, after integration in the **actual** bridge, and even after summation in packets of any fixed number of distinct simple supports. The precise lower bound is (6) below.

**The supports.** Use row 2005's notation $M=(S^3)^E$, normalized Haar $\sigma$, vertex Haar $dg$, and the unit-round link metric. Write $S(w)=\sum_P\operatorname{Re}w_P$, counting each spatial plaquette once, and $x^g_e=g_zx_eg_{z'}^{-1}$ for $e=(z,z')$. For a bond set $A$ define
$$
 Z_A(x,w)=\int\prod_{e\in A}\frac{\exp(\beta\langle x^g_e,w_e\rangle)}{c_\beta}\,dg,
 \qquad c_\beta=\int e^{\beta\operatorname{Re}u}\,du,\qquad
 U_A=\sum_{B\subseteq A}(-1)^{|A|-|B|}\log Z_B .
$$
All logarithms are real. Subset summation gives $\log Z_E=\sum_{A\subseteq E}U_A$, since the coefficient of $\log Z_B$ in the sum is $(1-1)^{|E\setminus B|}$. Multiplying $Z_E$ by $c_\beta^{|E|}$ recovers $k(x,w)$ of row 2009. No assumption on convergence enters. If $A$ is a forest, integration at a leaf deletes its edge with factor one. For a simple cycle $C$, this gives $U_C=\log Z_C$. Thus all contributions on the very same bond support have already been summed. In (1), $L_3=\sum_{C\in\mathcal W_3} U_C$.

Write $X_C,W_C$ for the two holonomies in the forward orientation. Let $\chi_d$ be the real character of the $d$-dimensional irreducible of $SU(2)$, and put $p_d=I_d(\beta)/I_1(\beta)$, $r=p_2$. For a cycle of length $\ell$,
$$
 Z_C=1+\sum_{d\ge2}p_d^\ell\chi_d(X_C)\chi_d(W_C).                 \tag{2}
$$
Let $C_\beta$ be normalized central convolution. The oriented edge operator sends $F(g)$ to $(C_\beta F)(w_e^{-1}g x_e)$. This follows by cycling the real part to $\operatorname{Re}(g_{z'}^{-1} w_e^{-1} g_z x_e)$ in its kernel. Reversing an edge inverts both translations. The convolution commutes with each translation. Closing the cycle takes the trace of the product. On the $d^2$ matrix entries the convolution is $p_d$ by GL3. The trace of left and right multiplication on the matrix entries is the product of the two characters, one conjugated. Characters here are real and invariant under inversion. The factorial bound in GL3 permits the trace and the derivatives below term by term.

**Remove the higher representations and the logarithm error.** From the positive Bessel series, $I_{d+1}/I_d\le\beta/[2(d+1)]$. In particular $p_d\le r c^{d-2}$ with $c=17/100$ for $d\ge2$. The estimates $|\chi_d|\le d$ and $|\nabla\chi_d|\le d(d-1)$ follow from $\chi_d(e^{it})=\sum_{j=0}^{d-1} e^{i(d-1-2j)t}$ and the unit speed of the class angle along a radial geodesic. The angle is distance to the identity and has Lipschitz constant one. Limits give the bound at the two poles. In any single link the holonomy map is an isometry with the other links held fixed.

Put $q=49/200$. The bounds $8/33<r<q$ are justified below. If $z=Z_C-1$, each of $z$, either marked first derivative, and its mixed derivative in one unit direction at the marked end link and one at the marked middle link has absolute value at most $128r^\ell$. Indeed $\sum_{m\ge0}(m+2)^4 c^m\le16/(1-81c/16)<128$. With $d=2$ omitted, the bound is $800(cr)^\ell$, since the sum starting at $m=1$ with $c^{m-1}$ is below $128/c<800$. For $\ell\ge6$, $128q^\ell<1/2$. The mixed derivative of $\log(1+z)-z$ is $-z\,\partial_x\partial_w z/(1+z)-(\partial_xz)(\partial_wz)/(1+z)^2$. Both $r^2$ and $cr$ are below $1/12$. Consequently, in each marked pair of unit directions,
$$
 \left|\partial_w\partial_x
   [U_C-r^\ell\chi_2(X_C)\chi_2(W_C)]\right|
      \le 100000(1/12)^\ell .                                      \tag{3}
$$
This is also a bound on the length of the gradient on one marked middle link when the end direction is fixed. A missing marked link gives zero.

**Conditional integration at a private link.** The full bridge is
$\bar\nu_{xy}(dw)\propto e^{\beta S(w)}Z_E(x,w)Z_E(y,w)d\sigma(w)$.
Expose the two vertex-spin fields in the Haar integrals defining the bridge. Given them and all other middle links, the density on one middle link is proportional to $\exp(H\cdot w_e)$ with $|H|\le6\beta$. Four unit spatial staples and the two unit hopping fields give this bound. Its quaternion mean has norm $r(|H|)$ by rotational invariance, with $r(t)=I_2(t)/I_1(t)$ for $t>0$ and $r(0)=0$. This mean is increasing in strength because the derivative of the mean parallel coordinate is its variance. Distinct forward links in **different horizontal planes** never belong to a common spatial plaquette. Selecting at most one such link in each plane therefore gives conditionally independent links. The selection in this proof depends only on the paths.

For a pair of cycles, call its two forward-link locations in a layer the exits. At different exits, select the forward link of the first cycle. It occurs just once in the product of the two fundamental traces. Taking its conditional mean costs at most $u=r(6\beta)$ as a factor in the quaternion norm. This holds simultaneously in all differently exiting layers. A common marked middle link is never selected. In left-invariant unit frames differentiation inserts a unit imaginary quaternion, with a sign and reversed order on an inverse link. Every other quaternion in the differentiated traces has norm one. Thus, for any marked end link and middle link in both cycles, the absolute value of the bridge expectation of the product of their two fundamental mixed entries is at most
$$
 16\,r^{\ell_1+\ell_2} u^{\#\{\text{layers with different exits}\}} .
$$
Each product before averaging has two end-trace derivatives and two middle-trace derivatives, each bounded by 2. The signs are retained until after the pair expectation.

**A finite test for all planar lengths.** For starting and exit sites $a,b$ in a transverse plane, let $T_{ab}$ sum $q^{1+j}$ over simple $j$-step horizontal paths from $a$ to $b$. The extra power pays for the forward link. Row sums are bounded by $S_*=13/12$, and every entry by $h_*=1/3$. To prove the first estimate, a walk of positive length has four first directions. Subsequent turns are straight, left or right. Three consecutive left turns, or three right turns, close a square and are forbidden. Let $A,B,C$ be the generating functions for further turns from the empty turn run, a run of one left (or right), and a run of two, respectively. They satisfy $A=1+q(A+2B)$, $B=1+q(A+B+C)$, $C=1+q(A+B)$. They converge by $3q<1$. Hence
$$
 S\le q+4q^2 A,\qquad
 A=\frac{1+q+q^2}{1-2q-2q^2-q^3},\qquad
 q+4q^2 A=\frac{648434003}{600390200}<\frac{13}{12}.
$$
For lengths below 16 each path lifts without wrap ambiguity. Four quarter turns of a nonzero displacement are distinct, also on the rectangular torus at these lengths. Their short path weights agree by rotation of their lifts. The empty path is the only short simple return. The short contribution to one entry is at most $\max(q,(S_*-q)/4)\le1/4$. Above this cutoff the nonbacktracking bound is $4q^2(3q)^{15}/(1-3q)<1/64$, using $(3/4)^5<1/4$. This proves the entry bound even for paths that wind horizontally.

Subtracting successive Bessel series gives $I_j-I_{j+2}=2(j+1)I_{j+1}/t$. Thus the successive ratios have the recursion $I_{j+1}/I_j=t/(2(j+1)+t I_{j+2}/I_{j+1})$. Its positive tail, set to zero after three or five levels starting at $j=1$, gives upper bounds. At $t=51/50$ the three-level bound is $2084217/8520200<49/200$. At $t=6(51/50)$ the five-level bound is $107258631777/139562085400<7/9$. The lower bound $r>8/33$ throughout $\beta\ge1011/1000$ is row 2014 (14)–(15), from the same series and monotonicity. At the chosen coupling the two-level lower bound already gives $r>\beta/(4+\beta^2/6)>8/33$.

From any pair of starting sites $a,b$, the identical-exit weight is $\sum_d T_{ad}T_{bd}\le h_*S_*$. The total pair weight is at most $S_*^2$. Multiplying the different-exit weights by $u$ bounds the resulting row sum by
$$
 u S_*^2+(1-u)h_*S_* \le (7/9)(13/12)^2+(2/9)(13/12)(1/3)=143/144.       \tag{4}
$$
Iteration bounds the open pair sum through $k$ layers by $(143/144)^k$. Restricting to the two closing conditions only discards nonnegative terms. This finite turn calculation and the local spin inequality handle arbitrarily long horizontal paths.

**Pass from marked entries to the operator in (1).** Fix ordered links $e,e'$ and unit basis directions on them. Use the plane of the base of $e$ as the starting plane. A cycle containing $e$ has a unique starting site $a$ there, namely the end of its preceding forward link. Write $\bar e,\bar e'$ for the transverse projections of the bases and $d$ for their transverse graph distance. The full length $\ell$ is at least $d$ and at least the transverse distance $d(a,\bar e)$, since the path visits both marked bases. With $\eta=\sqrt{r/q}<1$, we may replace $r^\ell$ by $q^\ell\eta^{d+d(a,\bar e)}$ in an upper bound. On every transverse torus, $\sum_a\eta^{d(a,\bar e)}\le C_\eta=((1+\eta)/(1-\eta))^2$ by summing over shortest lifts. Squaring the signed fundamental entry, summing over both starts and applying (4), gives its $L^2(\bar\nu_{xy})$ norm at most $4 C_\eta\eta^d(143/144)^{k/2}$.

For (3) the single-walk row sum at weight $q_0=1/8$ is at most $q_0+4q_0^2/(1-3q_0)=9/40$. The same start and distance allocation with $\eta_0=\sqrt{(1/12)/q_0}$ bounds the sum of those errors pointwise in this entry by $100000 C_{\eta_0}\eta_0^d(9/40)^k$. These two bounds form a nonnegative matrix of entry norms. For each row or column, summing either distance factor costs at most $9k C_\eta$ or $9k C_{\eta_0}$, from three link orientations, three frame components, and $k$ heights. The triangle inequality in $L^2$ followed by the matrix row-and-column-sum bound proves (1). For the latter bound, apply weighted Cauchy–Schwarz in each row and sum its squared estimate down the columns. For example $C=9(4C_\eta^2+100000 C_{\eta_0}^2)$ suffices. Thus (1) counts all end directions in the required operator norm. The constant is large but fixed before the periods are chosen.

**An explicit allowance in row 2009 (12). PROVED.** The same proof bounds every fixed subfamily of $\mathcal W_3$, since the pair majorant discards both closing and membership conditions. To treat the union of the three axes, assign a support that qualifies along more than one axis to its first such axis. Sum the three bounds. The three-level rational above gives $r/q<999/1000$, so $\eta<1-1/2000$ and $C_\eta<2^{24}$. Also $\eta_0<5/6$ gives $C_{\eta_0}<2^7$. Our displayed $C$ is below $2^{54}$. For even $k\ge286$, $k(143/144)^{k/2}$ decreases at each even step because $(1+2/k)143/144\le1$. Since $(144/143)^{144}\ge1+144/143>2$ and $288\cdot113\le32768$, the union on slices with all three periods at least **32,768** costs at most $3\cdot 2^{54+15-113}<2^{-42}$. Subtract this union from $B=\log Z_E-4r^4\sum_P(\operatorname{Re}x_P)(\operatorname{Re}w_P)$ in row 2009 (12). A common invariant bridge gap of one and a bound $1/4-2^{-42}$ on the remaining mixed-derivative norm would now suffice. The remaining sum includes other windings and contractible supports.

## Obstruction after grouping on each bond support

**PROVED by hand.** Fix $\beta=51/50$. Take a transverse square of even side $R\ge66$ and an even third period $k\ge66$. The square size may depend on $k$. Put $x=1$ except for $x_e=i$ on **all** forward links of the seam from plane $k-1$ to plane zero, for one fixed imaginary quaternion $i$. The pin is flat and has winding holonomy $i$. Choose a seam link $e$ ending at transverse site $a$. Use the unit end direction $v$ on that link given by differentiation of $e^{it}$ at $t=\pi/2$. Every forward cycle through $e$ meets this seam exactly once, so $\partial_{x,v}\chi_2(X_C)=-2$. Each $U_C$ is invariant in both arguments. Hence any vertical part of $v$ under a vertex gauge drops out of this derivative.

The conditional bridge density on any $b$ middle links is at least $e^{-12\beta b}$ relative to their product Haar, at every exterior. Changing them changes the spatial action by at most $8\beta b$ and each of the two hopping exponents by at most $2\beta b$. The pointwise ratio survives the spin integrations and normalization, as in row 2014 (11). Conditional Haar at $w_e$ makes $W_C$ Haar. Since $\chi_2=2\operatorname{Re}$, its squared Haar norm is one, $-\Delta\chi_2=3\chi_2$ on this link, and $|\nabla\chi_2|\le2$. Thus $\int|\nabla\chi_2|\ge3/2$. By (3), on any remaining links,
$$
 \int |\nabla_{w_e}\partial_{x,v}U_C|\,d\sigma_e
 \ge 3r^\ell-100000(1/12)^\ell \ge 2r^\ell.                     \tag{5}
$$
Here $\ell\ge k$ and $(1/12)/r<1/2$.

Allow any partition of the simple-cycle terms into packets of at most $K$ distinct supports. The partition can depend on the pins and the torus. Fix it before taking the norm in the middle field. In a packet select a forward cycle $C$ passing through $e$. Each other distinct simple cycle that uses $e$ has an edge outside $C$, since a simple cycle contains no proper cycle. Choose one such edge per other cycle. Haar average over their union, apart from $e$ which is never chosen. This preserves $U_C$. For each of the other cycles the average over its chosen edge makes its holonomy Haar. Formula (2) shows that the resulting mean of its logarithm is independent of all remaining middle links. Its mixed derivative in $w_e$ therefore averages to zero. This argument works for the full logarithm, including every representation. Different marks can select the same private edge. Apply the conditional density comparison on the selected edges together with $e$, then Jensen and (5), in a frame at $e$ held fixed during the other integrations. The expected norm of the signed packet derivative is at least $2e^{-12\beta K}r^{|C|}$. Choose $C$ of maximal weight among the selected family in the packet. This gives at least $2e^{-12\beta K}/K$ times the total of their weights in that packet.

**A hand lower bound on the number of terms.** Put $t=8/33$. Count simple horizontal paths of length at most 32 and weight $t^j$. First include paths that omit at least one of the four signed directions. Paths omitting west, for example, have one monotone vertical run in each visited column and any number of east steps. The series for a run is $D=(1+t)/(1-t)$ and for such paths it is $D/(1-tD)$. Two omitted opposite directions leave a line, and two adjacent omissions leave two directed steps. Three omissions leave one ray. Inclusion and exclusion therefore give the unrestricted series
$$
 F=4D/(1-tD)-2D-4/(1-2t)+4/(1-t)-1,\qquad tF=1-25/278817.
$$
There are also eight rotations and reflections of the path east, north, north, west, south. They are simple, use all four directions and are distinct. Removing lengths above 32 costs at most $4t(3t)^{32}/(1-3t)$ in the horizontal series. After the forward step, the layer weight is greater than $1001/1000$. Indeed $8t^6>8(6/25)^6>3/2000$, $25/278817<1/10000$, and $4t^2(3t)^{32}/(1-3t)<1/4096$ since $(3/4)^8<1/8$. Periods at least 66 allow every path in this finite count.

Let $T^-$ be the layer matrix on the transverse torus using **all** simple paths of length at most 32, with weight $t^{j+1}$. Reversal makes it symmetric and translations give it a constant row sum $s>1001/1000$. Its constant unit vector has squared coordinate $1/R^2$ at $a$. For even $k$, $[(T^-)^k]_{aa}$ is at least $s^k/R^2$ by the spectral theorem. Equivalently it is the squared norm of $(T^-)^{k/2}\delta_a$ and one can keep just its constant component. Each path counted here closes at $a$ on its last forward link, precisely $e$. Paths in different layers use disjoint vertex planes, and within one plane the path is simple. The edge support determines the forward cycle, including its start at the chosen seam. There is no multiplicity from rooting. Since $r>t$, for **every far pin $y$** this proves
$$
 \sum_{\text{packets }B}\bar\nu_{xy}
 \left|\sum_{C\in B}\nabla_{w_e}\partial_{x,v}U_C\right|
 \ \ge\ \frac{2 e^{-12\beta K}}{K R^2}
                 \left(\frac{1001}{1000}\right)^k .               \tag{6}
$$
Here the simple supports being partitioned may be just $\mathcal W_3$, or any collection of simple cycles containing the counted subfamily. Removing every support below a fixed size makes no difference when $k$ exceeds that size. The bound diverges also on cubes $R=k$. More generally it diverges there for $K=o(k)$. At fixed $K$ it excludes both a sum of individual $L^2$ bounds and an $L^2$ bound on the sum of the packet lengths, by Jensen. It uses one matrix entry, so changing a Schatten estimate to an operator estimate cannot remove it.

This rules out an absolute tail certificate for row 2009 (12) formed by this procedure, even if the plaquette contribution is supplied exactly. Grouping simple cycles with general multicycle supports, or forming a signed sum over an unbounded family before integration as in (1), is outside the obstruction. Equations (1) and (6) concern the same law at the same coupling. The lower bound in (6) is on the cost of the specified estimate of the response.

**Even if all winding supports are supplied. PROVED.** The failure of bounded packets extends to contractible simple cycles. Use two disjoint square tubes of horizontal side $D=2^{20}$, the second translated by $D+1$ along the first coordinate. In one square restrict $T^-$ to paths lying entirely in that square. Call this real symmetric matrix $J$. Sites at least 32 steps inside retain the full cap-32 count. The Rayleigh quotient of its constant vector is at least
$$
 (1-64/D)^2(1001/1000)>2001/2000 .
$$
Indeed the lost fraction is at most $128/D=1/8192$. Choose a site $a$ where a unit top eigenvector has squared coordinate at least $1/D^2$. For every even $k$, $(J^k)_{aa}\ge(2001/2000)^k/D^2$. In the second tube use the translated site $b$.

Start at $(a,-1)$, step up, use a counted path from $(a,0)$ to $(a,k)$, then cross by a straight cap to $(b,k)$. Return down the second tube along the reverse of an independently chosen upward path, step down to $(b,-1)$ and close by a straight bottom cap. Each cap meets the two legs only at its ends. The two tubes are disjoint. These simple cycles fit in one nonwrapping rectangular box if the periods exceed $2D+2,D+1,k+2$ respectively. They are contractible in the torus. Mark a fixed edge $e$ of the bottom cap and set $x_e=i$, with every other end link one. Variation on $e$ gives the same absolute fundamental derivative 2. The fixed two caps and the two extra links cost $t^{2D+4}$. Thus the right side of (6) for this family can be replaced by
$$
 \frac{2e^{-12\beta K}}{K}\,\frac{t^{2D+4}}{D^4}
                (2001/2000)^{2k}.
$$
The prefactor is strictly positive at the fixed tube width, however large $k$ becomes. This also diverges on growing cubes containing the construction. The obstruction therefore applies if a proposed absolute estimate first removes **every** winding support. It still applies after any fixed finite list of support sizes is removed.

## A finite condition for the full response

**PROVED, conditional theorem.** The following test uses only polynomial identities and inequalities on one finite cube. It controls the full bridge, including supports with branches. At $\beta=51/50$ choose integers $R\ge1,m\ge0$, rational polynomials and rational constants as specified below. Put $Q_j=[-j,j]^3\cap\mathbb Z^3$ and $L=\max(m+R,2R)$. If (7) and (8) hold and $A=c_0+b_0/\gamma<1/2$, then on **every** rectangular three-torus with even periods at least $2L+2$, every $x,y$, and every smooth vertex-gauge-invariant $f$,
$$
 |\nabla_x\bar\nu_{xy} f|\le A(\bar\nu_{xy}|\nabla f|^2)^{1/2}.
$$
In particular this gives (a) with a common strict margin. Rows 2005 and 2009, with checks 2007 and 2013, then give (M-1r) in every periodic Gibbs limit with all four periods even and at least $2L+2$ and time period tending to infinity. The time decay factor is $2A/(1+\sqrt{1-4A^2})$ for $A>0$. A zero bound may be enlarged to a positive $A<1/2$.

**Variables and certificate.** Use five unit quaternions per site, the three middle links and the two vertex spins $g,h$. Write $\pi F$ for expectation of $F$ under the joint law. The six pin links per site are parameters. Let $\pi$ be the full joint law with log weight
$$
 U=\beta S(w)+\beta\sum_{e}\langle x^g_e+y^h_e,w_e\rangle=\sum_z U_z .
$$
Assign the three spatial plaquettes with base $z$ and the hopping terms with tail $z$ to $U_z$. Integration in $g,h$ gives $\bar\nu_{xy}$. For $v$ at the near pin define $s_v=\beta\sum_e\langle g_z v_e g_{z'}^{-1},w_e\rangle$. Differentiation gives $\partial_{x,v}\bar\nu_{xy} f=\operatorname{Cov}_\pi(f,s_v)$.

Use the orthonormal left-invariant quaternion frames on all five spheres. Each of the 15 joint frame derivatives at a site has an index $i$ and is denoted $X_i$. Pin variations have nine real frame coordinates $v_z$ per site. For a vector field $D$ write
$\operatorname{div}_\pi D=\sum_i(X_iD_i+(X_i U)D_i)$.
The frame derivatives have zero Haar divergence. All data below are translates of templates with rational polynomial entries. The parameters $\gamma>0$, $b_0,c_0\ge0$ are rational.

* At each $i$ based at $z$, choose a symmetric matrix $M_i$ on joint tangent vectors, supported in rows and columns at $z+Q_R$, reading only that cube. Choose a component $D_i(v)$ of a joint vector field, reading fields, pins and $v$ on the same cube, linear in $v$. Set $R_v=s_v+\operatorname{div}_\pi D(v)$. Here $R_v$ is the residual score. The integer $R$ specifies a read radius.
* Write $P_D$ for identity on the joint tangent coordinates in a site set $D$, extended by zero. In the next formula $\nabla_i M_i$ is the covariant derivative of the endomorphism. In these frames its entries are polynomials. The metric derivative formula for left-invariant fields gives half the Lie bracket on each sphere and zero connection between factors. Define
  $$
  B_z=-\operatorname{Hess}U_z+
      \sum_{i\text{ at }z}\big(\nabla_i M_i+(X_i U)M_i-M_i^2\big).
  $$
  Test, for all unit quaternion assignments in $Q_{m+R}$,
  $$
  \frac{1}{|Q_m|}\sum_{z\in Q_m}B_z+
       \frac{2-\gamma}{|Q_{m+R}|}P_{Q_{m+R}}\succeq0 .             \tag{7}
  $$
* Choose nonnegative rational weights $j_a,k_a$ on $Q_{2R}$ with $\sum j_a\le c_0^2,\ \sum k_a\le b_0^2$. Choose two optional lists $J_i(v),K_i(v)$ at site zero, polynomial on $Q_{2R}$ and homogeneous quadratic in $v$. They can be zero. Write $\delta_i J=X_iJ+(X_i U)J$. Test for all fields and pins on $Q_{2R}$ and all their pin variations
  $$
  \begin{split}
  |D^w_0(v)|^2+\sum_{i\text{ at }0}\delta_i J_i(v)
      &\le\sum_a j_a|v_a|^2,\\
  |\nabla_0 R_v|^2+\sum_{i\text{ at }0}\delta_i K_i(v)
      &\le\sum_a k_a|v_a|^2 .                                     \tag{8}
  \end{split}
  $$
  The first norm has nine middle-link components. The second uses all 15 joint variables at zero. To form it, retain only terms of the divergence whose reads contain site zero. Each such term is based in $Q_R$ and reads at most $Q_{2R}$. The hopping score also has range one.

One fully arithmetic version asks for each matrix difference on the favorable side of (7) and (8) in the form $\sum_j A_j^\mathsf{T}A_j+\sum_\ell (1-|q_\ell|^2)E_\ell$, with polynomial matrices over the rationals and symmetric $E_\ell$. Here $q_\ell$ runs over the unit quaternions in the test, and (8) is written as a quadratic form in $v$. A list of polynomial coefficients is a certificate. Multiplication and coefficient comparison suffice to check it. The theorem also holds with hand proofs of the displayed inequalities.

**Proof.** Translation and summation of (7) give the integrated curvature bound as follows. Each $B_z$ occurs $|Q_m|$ times and each joint coordinate occurs $|Q_{m+R}|$ times in the second sum. The period floor makes all template occurrences faithful, including across a seam. For a smooth covector field $\alpha$, metric compatibility and integration by parts give
$$
 \pi|\nabla_i\alpha|^2=\pi|\nabla_i\alpha+M_i\alpha|^2+
 \pi\langle\alpha,(\nabla_iM_i+(X_i U)M_i-M_i^2)\alpha\rangle .
$$
Indeed the cross term is $X_i\langle\alpha,M_i\alpha\rangle-
\langle\alpha,(\nabla_iM_i)\alpha\rangle$. For $\mathcal L=\Delta+\nabla U\cdot\nabla$, the integrated Bochner identity used in row 2014 gives $\pi[(\mathcal L p)^2]=\pi[|\nabla dp|^2+\langle dp,(2I-\operatorname{Hess}U)dp\rangle]$. Each unit three-sphere contributes Ricci curvature 2. Apply the preceding identity with $\alpha=dp$, sum, and use (7). The result is $\pi[(\mathcal L p)^2]\ge\gamma\,\pi|\nabla p|^2$. The derivative term added in (7) comes from integration. Row 2014's negative mean for a common pointwise bound on invariant tests leaves this test open.

For the spectral implication at fixed volume, conjugating $-\mathcal L$ by $e^{U/2}$ gives the nonnegative self-adjoint operator $-\Delta+(\Delta U)/2+|\nabla U|^2/4$ in Haar space. The added smooth potential is bounded there. The product spherical harmonics diagonalize $-\Delta$, with finite multiplicities and eigenvalues tending to infinity. For a sufficiently large positive shift the resolvent of the perturbed operator is the compact free resolvent times a bounded inverse given by a Neumann series. Finite harmonic sums are a core for the free operator and for its bounded perturbation. The inequality thus extends to its conjugated eigenfunctions by graph norm approximation. Its kernel before conjugation consists of the constants by the gradient form and connectedness. Each positive eigenvalue obeys $\lambda^2\ge\gamma\lambda$. This proves the joint Poincaré inequality with gap $\gamma$.

Each $\pi(\delta_i J)$ is zero by integration by parts. Integrate all translates of (8) and sum to obtain $\pi|D^w(v)|^2\le c_0^2 |v|^2$ and $\pi|\nabla R_v|^2\le b_0^2 |v|^2$. Since $f$ reads only $w$,
$$
 \operatorname{Cov}_\pi(f,s_v)=
 \operatorname{Cov}_\pi(f,R_v)+\pi\langle\nabla_w f,D^w(v)\rangle .
$$
Cauchy–Schwarz and the joint Poincaré inequality on both entries of the covariance give the stated $A$. All fields, both pins and the direction are still arbitrary. All constants and templates are fixed before choosing the torus.

This is a sufficient test with local polynomial inputs. The zero-coupling instance follows with zero templates and $\gamma=1$. A converse for Wilson is unknown. In a general lifted law the response can vanish while every common positive joint gap fails. For example, let the pin be absent and adjoin an independent sphere of density proportional to $\exp(n u_0^2)$ in volume $n$. An odd smooth test equal to the sign on $|u_0|\ge1/2$ has variance tending to one. Its energy tends to zero because its derivative is bounded and supported on $|u_0|<1/2$, whose probability is bounded by $e^{-5n/16}$ divided by the Haar probability of $|u_0|>3/4$. Yet the marginal is independent of the pin at every volume. Conditions (7) and (8) use structure beyond a restatement of (a).

## First local correction and its test

**PROVED.** There is an exact radius-one correction on the two-spin law. Let $D_i(v)=\lambda X_i s_v/6$ on the near spin $g$, and set it to zero on all other factors. Here $\lambda$ is any real number. Every summand of $s_v$ is a linear coordinate on each of its two distinct endpoint spheres. Each sphere Laplacian costs 3. Thus
$$
 R_v=(1-\lambda)s_v+\lambda R_v^{(1)},\qquad
 R_v^{(1)}=\tfrac16\langle\nabla_g U,\nabla_g s_v\rangle .          \tag{9}
$$
At $\lambda=1$ this removes the entire linear source at the actual coupling. The first line of (8) holds exactly with $c_0=0$. The products in (9) have degree at most eight in the quaternion coordinates.

**PROVED obstruction for the first template.** Take $K_i=0$ in the second line of (8), so the residual energy is bounded pointwise. For **every** $\lambda$ in (9), every choice of the matrices in (7), and every even torus with periods at least six, this version cannot certify (a) at $51/50$. The obstruction survives restriction of the tested variations to horizontal ones.

First, $\gamma\le3$ for any joint gap proved by (7). Each single $w_e$ is Haar in the lifted law. Indeed a middle gauge multiplies $g_z,h_z$ on the left and acts on $w$ at both ends, preserving $\pi$. Independent gauges at the two distinct ends enforce the Haar marginal. A real coordinate of $w_e$ has variance $1/4$ and energy $3/4$. This test is allowed in the *joint* Poincaré estimate.

For a witness put $g=h=x=y=1$. Set $w_{z,j}=\tau_j$ with $\tau=(1,-1,1)$. Put $v_{z,j}=(-1)^{z_1+z_2+z_3}c_j i$, with $c=(1,-1,0)$. If $D_{\rm lat}p$ sends a site vector to $p_z-p_{z'}$ on an edge, then $D_{\rm lat}^*v=0$, so $v$ is horizontal at $x$. Use left frames also for link variations at the central middle field. In the two slots $(w,g)$,
$$
 ds_v=\beta(\tau v,-D_{\rm lat}^*(\tau v)),\qquad
 dR_v^{(1)}
 =\tfrac{\beta^2}{6}
 \big(-\tau D_{\rm lat}D_{\rm lat}^*\tau v,\
  D_{\rm lat}^*\tau D_{\rm lat}D_{\rm lat}^*\tau v\big).           \tag{10}
$$
Here $d$ denotes the differential in the joint variables with both pins fixed. The $h$ slots vanish. For the first identity differentiate the near hopping score. The real part of a product of two imaginary quaternions is minus their dot product. For the second identity $\nabla_g U=0$ at the stated field. The mixed change of $\nabla_g U$ along a middle-link variation $t$ is $\beta D_{\rm lat}^*(\tau t)$. Its change along a near-spin variation $b$ is $-\beta D_{\rm lat}^*\tau D_{\rm lat} b$, from $\operatorname{Re}(\exp(b_z)\exp(-b_{z'}))=1-|b_z-b_{z'}|^2/2+O(|b|^3)$. Substitution in (9) proves (10).

Write $\epsilon_z=(-1)^{z_1+z_2+z_3}$ and $N$ for the number of sites. Then $|v|^2=2N$, $D_{\rm lat}^*\tau v=4\epsilon i$, $D_{\rm lat}D_{\rm lat}^*\tau v=8\epsilon i$ on each positive direction, and $D_{\rm lat}^*\tau D_{\rm lat}\epsilon=4\epsilon$. Hence $|ds_v|^2/|v|^2=9\beta^2$. The two slots of $|dR_v^{(1)}|^2/|v|^2$ give $(8/3)\beta^4$ and $(32/9)\beta^4$, respectively. Replacing every middle link by its negative reverses $ds_v$ in the moving frames and preserves $dR_v^{(1)}$. Averaging the two squared lengths eliminates the cross term. Since $\beta>1$, summing the second line of (8) with $K_i=0$ would require
$$
 b_0^2 \ge 9(1-\lambda)^2+6\lambda^2
          =15(\lambda-3/5)^2+18/5>9/4.
$$
The required margin and $\gamma\le3$ instead give $b_0<3/2$. This contradiction rules out tuning the scalar multiplier, even with a successful curvature certificate. At this pure-gauge pin the exact invariant response vanishes by check 2007 §4. The contradiction measures the cost of the pointwise residual bound. An integrated residual certificate in (8) can use $K_i\ne0$.

## Remaining computation and verification

For a specified search take $R=1,m=0$. Equation (7) has a $405$ by $405$ symmetric matrix (15 components on 27 sites). The second line of (8) is a $15$ by $1125$ derivative matrix before squaring (nine pin components on 125 sites). Both tests together access at most **1,375 unit quaternions**, or 5,500 real coordinates subject to 1,375 sphere equations. With (9) the nine middle-output rows of $D$ vanish. Nonzero $K_i$, another $D$, or a proof with another metric is needed to go past (10). The open calculation for (7) also needs the actual lift and both hopping fields.

For an explicit finite bound on a coefficient check, fix a total field degree $d\ge4$ for all templates, independently of their linear or quadratic degree in $v$. The polynomials on the favorable sides have field degree at most $2d+8$. Left frame differentiation preserves polynomial degree, and each differentiated action has degree at most four. For an offered polynomial identity of degree at most $2h$ including every product, check at most
$\binom{5500+2h}{2h}\,1125\cdot1126/2$ rational coefficients per matrix, with $2h\ge2d+8$. This is a dense upper bound. The arithmetic cost also depends on the numbers of squares, their sparsity and the coefficient bit lengths. A successful radius, degree or square count is unknown. The displayed dimensions describe the first instance. The cost of finding a passing certificate remains open. For the signed winding component the only finite transition calculation in (4) uses three turn states and one exit collision estimate. Its uncapped path lengths cost no further enumeration.

**Verification.** The two Python checks ran under one machine numeric lock with BLAS threads set to one. The local checkout's lock launcher lacks its adjacent import. The archived launcher in row 1889's `ym4d-strong-planar/lock-source/` has the identical launcher blob and its dependency matches main. It acquired and released the shared lock. Each exact check ran in under one second. The scripts check initial and final free memory and peak process memory. The depth-nine walk enumeration gave the cap-eight layer weight $15402177544280/15470494800651<1$ and the cap-nine weight $1542283208876552/1531578985264449>1$ at $8/33$. The same enumeration grouped the cap-nine walks by their 181 exits. At $q=49/200$ its paired row bound was below $7/8$. These sharper finite comparisons are script observations. The proof of (6) uses the cap-32 hand count. The quaternion calculation on sides four and six reproduced all three ratios $9,8/3,56/9$ of (10). [Exact path and fraction check](../ym4d-gbntool/check_winding.py) · [Exact local correction check](../ym4d-gbntool/check_corrector.py)

The optional Lean 4.36.0 file submits the closed rational comparisons to ordinary kernel reduction with `decide +kernel`. Its intended trusted base is `Init` and the Lean kernel. It invokes no compiled evaluator or `native_decide`. Kernel replay belongs to the lead and is pending. The file checks arithmetic only. The geometric, operator and counting proofs above are written arguments, with the rational inequalities displayed for hand verification. No computed result is needed as a premise. Independent proof review is pending. [Lean arithmetic](../ym4d-gbntool/WindingBounds.lean)

## Summary

- **PROVED.** Finite conditions (7)–(8) would give the uniform G-BN hypothesis at $51/50$. The first radius-one correction removes the linear source exactly. Its pointwise residual fails for every scalar multiplier.
- **PROVED.** For all pins, (1) controls the signed log contribution of all cycles advancing once through each horizontal plane. On even periods at least 32,768 the union along the three axes costs less than $2^{-42}$ in the mixed-derivative norm, uniformly in the aspect ratios and end directions. An absolute estimate after exact resummation on each simple support still fails by (6), even in bridge mean and in bounded packets. The two-tube construction gives the failure on contractible supports alone.
- **ARGUED.** The private-link estimate works through an entire signed family. A general branched support can use each proposed private link more than once. Its integral then contains higher tensor moments, including a constant component. The one-link factor in (4) does not control those terms. Neither a uniform invariant gap as in row 2009 (12) nor a full finite certificate (7)–(8) has been established here.
- **GUESSED.** The uniform Wilson bound at $51/50$ may hold. The GUIDE readings and the signed subfamily bound give no estimate of its full supremum.

RESULT: PROVED a finite sufficient test for uniform (a), exponential suppression of a signed winding contribution at $51/50$, and obstructions to bounded packets of simple supports and to the first pointwise score correction. Uniform (a) remains OPEN. This row leaves the stated lower band endpoint at $0.4838$.
