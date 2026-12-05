# Two collars for the Wilson plaquette response · FINISH 2199

**CHECKED (author, source revision).** This calculation uses `8cb2f025c03c98659c8392d2ddb54bb22f522b58`. The two measures have probability Haar links, untwisted periodic boundary conditions and the same homogeneous coupling before the cuts are introduced. The trial budget for the last unit of coupling is one eighth of τ. Write $p_f=\tfrac12\operatorname{Re}\operatorname{tr}U_f$ and $Z_V(s)=\int\exp[-s\sum_f(1-p_f)]\prod_e dU_e$. The signed target is $\Phi_q(N,b)=q^4\log Z_N(b)-\log Z_{qN}(b)$.

**PROVED below.** At every sufficiently late witness on a fixed positive even physical side, the part of the fully sewn response with six-face sum at most $-23/4$ costs $o(\tau)$. Its two periodic expectations admit an exact signed comparison in (15)–(16). Including two weak-sewing strips and the large-occupation tail gives a certified upper cost of $3\tau/32$ for the specified pieces, with $\tau/32$ reserved for the remaining part of the trial. Equation (18) gives a field sector priced even on unrestricted rounded reference sides. The full last-unit cost at a late physical side is open.

## The observable, sides and two cuts

**CITED (definitions).** The Wilson action counts each geometric face once, and the integral includes the constant in the action. See `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Wilson.lean` lines 57–66, 97–126 and 144–161. The release inverse coupling is `betaAt` in `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage0.lean` line 151. The two-volume defect, its threshold and the order of the continuum and box witnesses appear in `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-term/GapChain/CubicSeed.lean` lines 143–156, 169–178 and 213–225. The homogeneous differentiation also occurs in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-crux-solve-astra62.md` lines 129–150 and its check `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-crux-solve-astra62-check-opus.md` lines 42–47. The distinction between two periodic pin averages and worst-pin oscillation is explicit in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-exit-check-astra62.md` lines 322–351 and 374–395. The non-Abelian lattice action follows [K. G. Wilson, Phys. Rev. D 10, p. 2445 (1974)](https://doi.org/10.1103/PhysRevD.10.2445).

**PROVED (geometry, used throughout).** Fix an even integer $N\ge32$ and integer $q\ge2$. Work in the centered coordinate chart in each cubic torus, orient each link positively, and take $X=p_x$ on the unit 12-square based at zero. Put $w=\lfloor N/8\rfloor$, $Q_i=[-iw,iw]^4\cap\mathbb Z^4$ and let $D_i$ contain the links with **both endpoints** in $Q_i$. Use $i=1,2$, reserving $i=3$ for a further sewing. The radius to the first boundary from the support of $X$ is at least $w-1$. Consecutive boundary radii differ by $w$. A crossing plaquette lies in the radial band from $iw$ to $iw+1$, leaving a gap of at least $w-1$ to the next band. The whole construction through the third band embeds because $3w+2\le N/2$. The smaller torus still has at least $N/2-2w-2$ layers of coordinate clearance beyond the second band in the centered chart. The exterior continues periodically in all four directions.

Write $C_i$ for all faces having links on both sides of $D_i$. A coordinate square meeting the box in an edge, but extending outside, has precisely that one inner link. A square meeting it in just a vertex has no inner link. These and the wholly contained or wholly exterior squares exhaust the possibilities by the product intervals defining the box. Each crossing face therefore specifies an outward normal, a tangential edge and the facet it leaves. With $k_i=2iw+1$, the exact number is

$$
 M_i=|C_i|=2\cdot4\cdot3\,(k_i-1)k_i^2.
 \tag{1}
$$

The two remaining tangential coordinates are arbitrary. An inner edge occurs for at most three outward normals. The boundary graph of distinct inner edges has degree at most eight. The plaquette families $C_1,C_2,C_3$ are disjoint. For $i=1,2$, every link of every face in $C_i$ lies in $D_{i+1}$. All these counts use each unoriented face once.

**PROVED (one cut, then two).** For side $V=N,qN$, let $m_V(u,v)=\langle X\rangle_{V,s,u,v}$ and write $\Delta m=m_N-m_{qN}=\delta_s$. Multiply the couplings on $C_1,C_2$ by $u,v$ respectively. All other faces retain coupling $s$. If $u=0$, product Haar and the split action give the product of the isolated $D_1$ law and the outside law, which can still depend on $v,V$. Denote the common mean of $X$ by $m_\circ$. If $v=0$, the isolated $D_2$ law still has the $u$-coupling. Denote its mean by $m_2(u)$. Only the exterior factor now depends on $V$. In particular $\delta_s(0,v)=\delta_s(u,0)=0$. The two single-volume means on the two axes need not agree with one another.

Put $B_i=\sum_{f\in C_i}p_f$. A differentiated normalized expectation gives a covariance with the derivative of the exponent. For the $u$ derivative the insertion can be written $sB_1$, since the constant $-sM_1$ drops from a covariance. Thus the one-cut formula is

$$
 \delta_s(1,v)=s\int_0^1\Delta\operatorname{Cov}_{s,u,v}(X,B_1)\,du.
 \tag{2}
$$

Differentiating $\langle XB_1\rangle-\langle X\rangle\langle B_1\rangle$ in $v$ inserts $sB_2$ in each expectation. The result divided by $s$ is $\kappa_V=\langle(X-\langle X\rangle)(B_1-\langle B_1\rangle)(B_2-\langle B_2\rangle)\rangle_{V,s,u,v}$. There is no derivative of $B_1$. Compactness, finite volume and a strictly positive partition function justify the derivatives also at the endpoints by extension. The fundamental theorem of calculus on the rectangle gives

$$
 \delta_s(1,1)=s^2\int_0^1\!\int_0^1 (\kappa_N-\kappa_{qN})(s,u,v)\,du\,dv.
 \tag{3}
$$

The identity holds at $s=0$ by continuity. Expanding the sums in $B_i$ gives exactly $M_1 M_2$ face pairs. At homogeneous coupling there are $6V^4$ equivalent faces. Thus $(\log Z_V)'=6V^4(m_V(1,1)-1)$, and $Z_V(0)=1$ by probability Haar. Write $H=6(qN)^4$. Integration proves $\Phi_q(N,b)=H\int_0^b\delta_s(1,1)\,ds$, including its sign. On $J=[b-1,b]$, the trial cost is exactly $\Phi_q(N,b)-\Phi_q(N,b-1)$.

**PROVED (which exterior law).** Cut $C_2$ completely and push the exterior Wilson factor onto the list $\xi$ of its three-link staples on $C_2$, oriented between the endpoints of the corresponding inner edges. Call this probability $\rho_V$. Every exterior plaquette using no $D_2$ link is included, also the corner and wrapping plaquettes. The two staple lists have a common index set. For the isolated inner probability $\pi_{s,u}$ on $D_2$, set

$$
 Z(\xi)=\pi_{s,u}(e^{sv B_2(\cdot,\xi)}),\quad
 Y(\xi)=\pi_{s,u}(X e^{sv B_2(\cdot,\xi)}),\quad F(\xi)=Y(\xi)/Z(\xi),\qquad
 \lambda_V(d\xi)=\frac{Z(\xi)\rho_V(d\xi)}{\rho_V Z}.
 \tag{4}
$$

Constant factors on $C_2$ cancel from these normalized laws. Fubini gives both signed formulas

$$
 \delta_s(u,v)=\int (F-m_2(u))\,d(\lambda_N-\lambda_{qN})
 =\frac{\int (Y-m_{qN}(u,v)Z)\,d(\rho_N-\rho_{qN})}{\rho_N Z}.
 \tag{5}
$$

Indeed $\rho_{qN}(Y-m_{qN}Z)=0$. Thus all period dependence can be kept in a difference of two actual exterior laws. The reweighting in (4) is present even when the marked face is deep inside.

## What can cross a cut

**PROVED (positive expansion and exact forest cancellation).** On a face with sewing strength $t=su$ or $sv$, attach an integer $J_f\ge0$ using

$$
 e^{-t(1-p_f)}=e^{-2t}\sum_{j\ge0}\frac{t^j(1+p_f)^j}{j!}.
 \tag{6}
$$

All terms are nonnegative. Conditional on the links, the marks are independent Poisson variables of means $t(1+p_f)\le2t$. Their marginal on links is exactly Wilson. The same statements hold at a fixed outer staple list $\xi$. Join the endpoints of an inner boundary edge if at least one of its crossing faces has a positive mark. Call $A_i$ the event that the resulting **simple** graph on cut $i$ has a cycle. Multiple marked faces at one inner edge supply only one edge to this test.

To prove the cancellation, fix all exterior links or their required staples and the marks on the chosen cut. A cut factor depends on the inner field only through the tangential links $U_{ab}$ on occupied edges. Average the interior integrand over independent Haar gauge rotations at the boundary vertices. All inside plaquettes and all gauge-invariant inside insertions are invariant. On a forest, choose vertex frames successively from a root in each component so that every occupied $U_{ab}$ becomes identity. Haar invariance under translation by these frames makes the averaged cut factor independent of the entire inside field. This argument includes arbitrary positive multiplicities and multiple exterior staples for one edge. For every forest the normalized inside mean of an invariant observable, when that term has positive weight, is its isolated mean. Equivalently its isolated-centered numerator is zero before normalization. Equation (6) allows the positive sum, and domination then handles every bounded signed insertion.

**PROVED (two-cut estimate under the reached law).** At fixed $s,u,v,\xi$, write $E_\xi$ for the normalized, marked inner law in (4). The outer forest gives $E_\xi[(X-m_2(u)){\bf1}_{A_2^c}]=0$. The inner forest gives $E_\xi[(X-m_\circ){\bf1}_{A_1^c}{\bf1}_{A_2}]=0$, since the outer marks and their event use no $D_1$ link. Consequently

$$
 F(\xi)-m_2(u)=E_\xi G,\qquad
 G=(X-m_\circ){\bf1}_{A_1\cap A_2}-(m_2(u)-m_\circ){\bf1}_{A_2}.
 \tag{7}
$$

The second, signed term accounts for normalization by the sewn measure. The isolated $D_2$ calculation gives $m_2(u)-m_\circ=E_{D_2,u}[(X-m_\circ){\bf1}_{A_1}]$. Together (5) and (7) identify the signed integrand even when an absolute upper bound is subsequently used.

For a cut with multiplier $t'\in[0,1]$, put

$$
 \theta(t')=1-e^{-6st'},\qquad a_i(t')=\min\{1,\,2M_i7^3 \theta(t')^4\}.
 \tag{8}
$$

Conditional on the links, occupation of each distinct inner edge has probability at most $\theta(t')$ by the three-face multiplicity. These edge events are independent because their face lists are disjoint. The graph has girth at least four by the embedded simple cubic grid. A cycle contains a non-backtracking four-edge traversal with distinct edges, including when it closes on the fourth step. There are at most $2M_i$ oriented choices for the first edge and seven continuations per step. Hence $P(A_i\mid U,\xi)\le a_i$, **including cycles of every length**. More generally for any integer $d\ge4$ the probability of a simple cycle of length at least $d$ is at most $\min(1,2M_i7^{d-1}\theta(t')^d)$ by taking its first $d$ edges. In particular $st'\le1/84$ gives a tail at most $(2M_i/7)2^{-d}$, since $1-e^{-6st'}\le6st'$. At stronger sewing this geometric bound can saturate at one.

Conditional independence of the two sets of marks **given the fields**, with the uniform bounds (8), now gives $P_\xi(A_1\cap A_2)\le a_1(u)a_2(v)$. The same bound for $A_1$ holds in the isolated $D_2$ law. Since $|X|\le1$, (7) gives $|F-m_2(u)|\le4a_1(u)a_2(v)$. Using $d_{\rm TV}(\lambda,\lambda')=\sup_E|\lambda(E)-\lambda'(E)|$ in (5) gives

$$
 |\delta_s(u,v)|\le 8a_1(u)a_2(v)\,d_{\rm TV}(\lambda_N,\lambda_{qN}).
 \tag{9}
$$

The product in (9) follows from conditional mark probabilities and the subtraction in (7). Multiplying the two covariances in (2) would supply neither fact.

## A debit on the last unit at the requested sides

**PROVED (two weak strips, with both signs kept).** Fix $b=\beta_K>1$, $q=L^3$, $\tau=(q-1)/81$, $J=[b-1,b]$. With $H=6(qN)^4$, define

$$
 \eta=\frac{\tau}{768H},\qquad e_i=\min\!\left(1,\frac1{6b}
        \left(\frac{\eta}{2M_i7^3}\right)^{1/4}\right).
 \tag{10}
$$

Here $0<\eta<1$. The denominators in (10) convert the area of each cut and the pressure prefactor into an explicit uniform debit. For every $s\in J$, (8) gives $a_i(e_i)\le\eta$. Use the union $S=([0,e_1]\times[0,1])\cup([0,1]\times[0,e_2])$ in (3). Its signed pressure contribution is exactly

$$
 D_S=H\int_J [\delta_s(e_1,1)+\delta_s(1,e_2)-\delta_s(e_1,e_2)]\,ds,
 \qquad |D_S|\le 8H(2\eta+\eta^2)\le\tau/32 .
 \tag{11}
$$

This integrates the actual cumulant difference before taking bounds. It needs no pointwise sign for a single face pair. With fixed $q$ the strip widths are of order $b^{-1}N^{-7/4}$. For any anchored rectangle, (9) also gives its price directly at the upper corner, so one can trade sewing strength on one cut against the other. Equation (11) charges only the indicated union.

**PROVED (occupation tails on the remaining rectangle).** Write ${\cal D}f=f(1,1)-f(e_1,1)-f(1,e_2)+f(e_1,e_2)$. At each corner, always using its own normalized laws in (4) and (7), put

$$
 \epsilon=\frac{\tau}{1024H},\qquad m=\left\lceil
 \frac{2b+\log((M_1+M_2)/\epsilon)}{\log2}\right\rceil,\qquad
 T=\{\max_{f\in C_1\cup C_2}J_f\ge m\}.
 \tag{12}
$$

For fixed links $E[2^{J_f}\mid U]=\exp(t(1+p_f))\le e^{2b}$, by summing its exponential series. The union bound and Markov's inequality give $P_\xi(T)\le(M_1+M_2)e^{2b}2^{-m}\le\epsilon$, for **all** $u,v\in[0,1]$. Define the signed functions

$$
 d_T(u,v)=\int E_\xi[G{\bf1}_{T}]\,d(\lambda_N-\lambda_{qN}),\qquad
 d_{<}(u,v)=\int E_\xi[G{\bf1}_{T^c}]\,d(\lambda_N-\lambda_{qN}).
 \tag{13}
$$

Then $\delta_s=d_T+d_{<}$. Since $|G|\le4$, $|d_T|\le8\epsilon\,d_{\rm TV}(\lambda_N,\lambda_{qN})$. There are four signed corners. The pressure contribution $D_T=H\int_J{\cal D}d_T\,ds$ satisfies $|D_T|\le32H\epsilon=\tau/32$. This tail estimate includes the full-strength corner. Equation (12) bounds multiplicity per face. Cyclic supports with many distinct faces and all marks below $m$ belong to the complement.

**PROVED (budget identity).** In units of $\tau$, the two debits together are in $[-1/16,1/16]$. The exact remaining term and a sufficient budget for it are

$$
 D_{<}=H\int_J {\cal D}d_{<}\,ds,\qquad
 H\int_J\delta_s(1,1)\,ds=D_S+D_T+D_{<},\qquad D_{<}\le\tau/16\quad\text{would suffice}.
 \tag{14}
$$

The exact allowance is $\tau/8-D_S-D_T$. No sign has been assigned to either debit or to $D_{<}$. Both (11) and (12) hold without an upper cutoff on $N$ or $b$ in the stated domain. The bounded multiplicities still use the original Gibbs denominators. Truncating the action and using a new Gibbs law would change (14).

## A signed part of the Wilson observable at full sewing

**PROVED (central negative star).** This part has a fixed threshold in the link field and uses the entire last unit, including $u=v=1$. Take the positive 1-link $\ell_0$ of $x$ based at zero and write $Y_0=\sum_{f\ni\ell_0}p_f$ over its six incident faces. Fix $h=23/4$. On $Y_0\le-h$ one has $X\le5-h<0$. Flipping $U_{\ell_0}\mapsto-U_{\ell_0}$ preserves Haar, changes the signs of those six traces and of $X$, and affects no other face. All six couplings equal $s$ for every $u,v$. Under fixed outer staples the negative-star expectation therefore satisfies the exact identity

$$
 E_\xi[X{\bf1}_{Y_0\le-h}]
 =-E_\xi[X {\bf1}_{Y_0\ge h}\,e^{-2sY_0}]\ \in[-e^{-2hs},0].
 \tag{15}
$$

On the positive-star event $X\ge h-5$. Both events have positive Haar measure in the core. Take all links identity and, for the negative event, flip the selected link, then use open neighborhoods. Integrating against the **signed reached pin law** in (5) costs at most the oscillation $e^{-2hs}$ times $d_{\rm TV}(\lambda_N,\lambda_{qN})$. In particular the short-volume minus long-volume sign in this contribution is retained, even though each individual expectation is negative. At $u=v=1$, define

$$
 I_r(b)=e^{-2hr(b-1)}\frac{1-e^{-2hr}}{2hr}.
 \tag{16}
$$

More explicitly, put $k_s(\xi)=E_\xi[X{\bf1}_{Y_0\ge h}e^{-2sY_0}]$ at full sewing. For $\nu_s=\lambda_{qN}-\lambda_N=\nu_s^+-\nu_s^-$, the signed terminal debit is $H\int_J(\int k_s\,d\nu_s^+-\int k_s\,d\nu_s^-)\,ds$. The first term is nonnegative and costs at most $H I_1(b)$. The second enters with a minus sign and its magnitude satisfies the same bound. Common periodic mass cancels before pricing. The net absolute cost is at most $H I_1(b)$. The largest even side certified by this bound at debit $\tau/32$ is

$$
 N_{-,1}(b)=2\left\lfloor\frac{1}{2q}
        \left(\frac{\tau}{192 I_1(b)}\right)^{1/4}\right\rfloor.
 \tag{17}
$$

The geometry applies from 32 up to that side when the interval is nonempty. For fixed $q$, (17) grows like $e^{23b/8}$.

**PROVED (check by direct one-link integration).** Identify SU(2) with the unit quaternions. Write the six traces as $U\cdot v_f$, where the oriented staples $v_f$ are unit vectors. Let $R=|\sum v_f|$ and $a=(\sum v_f)/R$ when $R>0$. Conditional on the staples and every other link, $t=U\cdot a$ has density proportional to $e^{sRt}\sqrt{1-t^2}$. This follows by slicing the unit three-sphere perpendicular to $a$. Rotations fixing $a$ give conditional mean $(v_x\cdot a)t$ for $X$ at fixed $t$. The conditional negative-star mean vanishes if $R<h$. For $R\ge h$ it equals $(v_x\cdot a)\int_{-1}^{-h/R}t e^{sRt}\sqrt{1-t^2}\,dt$ divided by the full radial integral of the density. Here $v_x\cdot a\ge R-5>0$. The change of variable $t\mapsto-t$ gives the negative sign and the factor $e^{-2sRt}$ in (15) by direct integration. This check is valid with either reached exterior. More generally the difference of $X$ and its one-link conditional mean contributes exactly zero to every moment with insertions from $B_1,B_2$, which only use the other links. The remaining scalar mean can still depend on the exterior.

**CITED (release calibration).** At a release cutoff, $g_K$ is the least positive $g$ for which $\mathrm{referenceResponse}(L,M,K,g^{-2})=\mathrm{fixedPhysicalLevel}(g_0)$, and $\beta_K=(g_K^2)^{-1}$. On writing $b_j=\beta_{K_j}$, the inverse coupling satisfies $b_j/(K_j\log L)\to11/(3\pi^2)$ on the already chosen witnesses. See `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage0.lean` lines 151 and 296–312.

**PROVED (single star reaches the direct sides).** For fixed positive even $n_0$ and $N=n_0L^{K_j}$, $\log(H I_1(b_j))/ (K_j\log L)\to4-2h\,11/(3\pi^2)<0$. Indeed $253>24\pi^2$, using $\pi<22/7$ and $253\cdot49>24\cdot22^2$. For the analytic inequality, polynomial division and integration give $\int_0^1 x^4(1-x)^4/(1+x^2)\,dx=22/7-\pi>0$. Thus the signed cost in (15) is $o(\tau)$ and eventually at most $\tau/32$ in absolute value on **every** one of these late indices. More generally any fixed $\max(5,6\pi^2/11)<h<6$ gives this conclusion for the single star. This uses the release slope only to verify the size range, never to estimate a boundary correlation.

**PROVED (rounded reference sides of unrestricted size).** For a large side outside (17) there is a precisely specified replacement sector. Put $r_{\max}=\lfloor(w+1)/2\rfloor$, and allow $1\le r\le r_{\max}$. Use the parallel links based at $2j e_3$, $0\le j<r$, with six-face sums $Y_j$ and $S_r=\sum_jY_j$. Their face lists are disjoint since their third coordinates differ by at least two. Every such face lies in $D_1$ since $2r-1\le w$. Define

$$
 X_-=X{\bf1}_{\{S_r\le-rh,\ X\le0\}},\qquad X_{\rm rem}=X-X_-.
$$

Simultaneous center flips prove (15) with the integrand on the right replaced by $X{\bf1}_{\{S_r\ge rh,\ X\ge0\}}e^{-2sS_r}$. Each of these events again contains an open set. Hence the signed cost $D_-$ for $X_-$ on $J$ obeys $|D_-|\le H I_r(b)$. Use the single star whenever (17) allows it. Otherwise take the least integer $1\le r\le r_{\max}$ with $H I_r(b)\le\tau/32$, if one exists. For $r>1$ the bound concerns the indicated joint event.

There is a uniform sufficient late threshold. Write $H_{32}=6(32q)^4$, $A=\log(32H_{32}/\tau)>0$. For every even $N\ge32$, $r_{\max}\ge N/32$ because $32r_{\max}\ge16w\ge8w+7\ge N$. With $y=N/32\ge1$, $\log(32H/\tau)=A+4\log y\le y(A+4)$. Thus

$$
 b\ge1+\frac{A+4}{2h}\quad\Longrightarrow\quad
 H I_{r_{\max}}(b)\le H e^{-2h r_{\max}(b-1)}\le\tau/32
 \quad\text{for all even }N\ge32 .
 \tag{18}
$$

In particular the estimate covers the actual rounded side at the same $b$, even without a growth bound on the supplied terminal slab height. For $r>1$ it prices the stated multi-link event only. Below (18) the exact test with $I_r(b)$ is still available.

**PROVED (combined signed budget).** To include (15) without double counting, take $D_-$ from the **whole** sewing square for $X_-$. Apply (7)–(14) to $X_{\rm rem}$, replacing its isolated means as well. This observable is gauge invariant, bounded by one, and supported in $D_1$, as required by those proofs. The pressure contribution is exactly

$$
 D_- + D_S(X_{\rm rem})+D_T(X_{\rm rem})+D_{<}(X_{\rm rem}).
 \tag{19}
$$

On the sides just certified, the signed sum of the first three terms lies in $[-3\tau/32,3\tau/32]$. A signed upper bound of $\tau/32$ on the last term would finish the trial. The exact remaining allowance is $\tau/8-D_--D_S(X_{\rm rem})-D_T(X_{\rm rem})$. When the single-star cost is smaller, (16) gives that slack back. For any $b>1$ and any even $N\ge32$ one may always use (14) alone with its $\tau/16$ guaranteed residual allowance.

## First possible local term with an unknown sign and size

**PROVED (coefficient at the closed cuts).** Here $O$ can be $X$ or the invariant $X_{\rm rem}$. At fixed $s$ it is held fixed during sewing. For $i=1,2$, let ${\cal L}_i$ consist of one unoriented elementary square $\gamma$ in the boundary graph of $Q_i$, together with one choice of crossing face on each of its four edges. For $a\in{\cal L}_i$ let $U_a$ be the holonomy of the inner square and $T_a$ the closed walk of its four chosen, consistently oriented exterior three-link paths. Write $p(U)=\operatorname{Re}\operatorname{tr}(U)/2$ on any such walk. Each exterior path connects the same two vertices as its inner edge. The paths can backtrack or meet. Their ordered product still defines the observable. A simple four-cycle in the embedded grid must be a unit square because its coordinate steps cancel in pairs and cyclic non-backtracking forces two distinct axes in alternating order. The square is in the boundary graph precisely when one of the two fixed coordinates is at an end of its interval. Otherwise some corner with both varying coordinates internal has no boundary edge there ($k_i\ge3$). The number of unoriented squares and a bound on the number of decorated squares are

$$
 P_i=6(k_i-1)^2[k_i^2-(k_i-2)^2]=24(k_i-1)^3,
 \qquad |{\cal L}_i|\le3^4 P_i .
 \tag{20}
$$

In each isolated region keep all its internally supported faces at coupling $s$. Let $I$ be the law on $D_1$, $A$ the law on $D_2\setminus D_1$, and $E_V$ the law on the periodic complement of $D_2$ at side $V$. Define $\delta_s^O$ using $O$ in place of $X$. Then all bivariate Taylor coefficients $[u^jv^k]\delta_s^O$ with $j<4$ or $k<4$ vanish. The first coefficient allowed by the cuts is

$$
 [u^4v^4]\delta_s^O=
 \frac{s^8}{4096}\sum_{a\in{\cal L}_1,\,c\in{\cal L}_2}
 \operatorname{Cov}_{I}(O,p(U_a))\,
 \operatorname{Cov}_{A}(p(T_a),p(U_c))\,
 \big[E_N p(T_c)-E_{qN}p(T_c)\big].
 \tag{21}
$$

Here $E_V p(T_c)$ is the expectation under the isolated **periodic** exterior, including all paths around the hole and all torus identifications. On the right of (21) the two inner factors are common. In (3) the corresponding first possible monomial of $s^2\Delta\operatorname{cum}(O,B_1,B_2)$ is $16u^3v^3$ times this coefficient.

To verify (21), start with one cut. Expand the cut exponential at zero in the numerator centered by the isolated inner mean of $O$. Under the product probability the denominator at zero equals one. Every monomial whose distinct inner edges form a forest has zero centered integral, by the boundary gauge average, also for the monomials in $p_f$ themselves. Up to order three this is every term. At order four only four distinct edges of a single square remain. Each decorated square contributes once because the permutations cancel the factorial. Write its factors as $p(g_i U_i g_{i+1}^{-1}T_i^{-1})$ in cyclic order. This reorientation uses $p(W^{-1})=p(W)$ for SU(2). Averaging $g Dg^{-1}$ gives $\operatorname{tr}(D)\mathbf1/2$ because the average commutes with the diagonal subgroup and the matrix interchanging the two axes, so is scalar and has the given trace. Applying this to matrix units gives $\int g_{ij}\overline{g_{kl}}\,dg=\delta_{ik}\delta_{jl}/2$. Contract once at each of four vertices. The four half traces and four contractions give $2^{-8}\operatorname{tr}(U_a)\operatorname{tr}(T_a^{-1})=2^{-6}p(U_a)p(T_a)$. The surviving inner factor is the covariance with $p(U_a)$. Lower numerator coefficients vanish, so division introduces no other term at this order.

At fixed $v$, this computes $[u^4]$ with the mean of $p(T_a)$ in the remaining annulus sewn to the exterior at $v$. Apply the one-cut calculation to that observable across $C_2$. Its isolated law is $A$, and all its links lie inside this second cut. Subtraction of the two volumes cancels the common constant term. This yields (21), with $2^{-6}$ appearing twice. Applying the single-cut vanishing at fixed $u$ to the outer cut also removes every term with $k<4$ in the volume difference. Real analyticity near the axes follows from bounded integrals and a positive denominator there. This local coefficient calculation uses no series convergence at $(1,1)$.

**CHECKED (author, outstanding estimate).** A connected annular covariance multiplies a signed exterior-loop difference already in (21). Their sign and volume-scaled cost have not been determined here. The first allowed Taylor coefficient could vanish after the signed sum. The finite-sewing obligation is the whole $D_{<}$ in (14) or (19). The weak strips control an integrated total near the axes. At finite sewing, even a price for (21) would leave the higher cycles, their normalizations and the coupling integral.

**PROVED (a flat pair in that sum).** Take the parallel 12-squares based at $we_3$ and $2we_3$. Every edge has the single outward normal $+e_3$. In the product of the four outer paths, consecutive radial links cancel, leaving a conjugate of the translated square. Writing $p_z$ for the 12-square based at $ze_3$, this summand before its common scalar factor is exactly

$$
 \operatorname{Cov}_I(O,p_w)\,
 \operatorname{Cov}_A(p_{w+1},p_{2w})\,
 (E_N p_{2w+1}-E_{qN}p_{2w+1}).
$$

The two exterior expectations use holes of exactly the same size. The two plaquettes in the annular covariance are $w-1$ lattice spacings apart. Summing face pairs can produce additional cancellations.

## Sewing the reached law once more

**PROVED.** Use $D_3$ from the fixed geometry and sew $C_3$ with multiplier $z$. Let $y$ denote the links of $D_3\setminus D_2$ and $\alpha_s(dy)$ their isolated Wilson law. The staples $\xi(y)$ on $C_2$ are functions of these links. With $\zeta$ the outer staple list on $C_3$, form

$$
 Z_3(\zeta)=\int e^{szB_3(y,\zeta)} Z(\xi(y))\,\alpha_s(dy),\qquad
 K(dy\mid\zeta)=\frac{e^{szB_3(y,\zeta)} Z(\xi(y))\alpha_s(dy)}{Z_3(\zeta)}.
 \tag{22}
$$

The exterior of $D_3$ gives a base periodic law $\rho_{3,V}$ on $\zeta$. Its reached law is $\lambda_{3,V}=Z_3\rho_{3,V}/(\rho_{3,V}Z_3)$. Product Haar and Fubini show that the reached law on the old staple list is precisely $\int \xi_\#K(\cdot\mid\zeta)\,\lambda_{3,V}(d\zeta)$. Hence the signed response is the integral of the **same** inner function $\int F(\xi(y))K(dy\mid\zeta)$ against $\lambda_{3,N}-\lambda_{3,qN}$. In particular (22) contains the partition weight from both previous sewings. At $z=1$ it recovers (4)–(5) on the ordinary tori. Replacing $K$ by the isolated annular law changes this computation.

There is also an exact derivative check. The three-cut volume difference vanishes on all three coordinate planes where a multiplier is zero, since the marked region is then an identically embedded isolated factor. Taking the third mixed derivative inserts $s^3\operatorname{cum}(O,B_1,B_2,B_3)$ in each volume. For example introduce a source $tO$ and differentiate the logarithm of the finite partition integral in $t,u,v,z$. The Taylor coefficients of the log moment generating function give the joint cumulants. Integration over the unit cube gives the signed difference of these connected four-point functions with the factor $s^3$.

**PROVED (a bound for the third sewing).** Mark $C_3$ by (6), define its cycle event $A_3$ and $a_3(z)$ by (8) with $M_3$ from (1). Denote the isolated $D_3$ mean at $u,v$ by $m_3$. In this paragraph all isolated means refer to $O$. Conditional on $\zeta$ under (22), successively erasing forests at cuts 3, 2 and 1 gives

$$
 E_\zeta O-m_3=E_\zeta[(O-m_\circ){\bf1}_{A_1A_2A_3}]
 -(m_2-m_\circ)P_\zeta(A_2A_3)-(m_3-m_2)P_\zeta(A_3).
$$

Here juxtaposition of events means intersection. At step $i$ the indicators of cycles at larger radii involve only exterior links and marks, so the isolated-centered numerator on $A_i^c$ vanishes by the forest argument. The isolated bounds are $|m_2-m_\circ|\le2a_1$ and $|m_3-m_2|\le4a_1a_2$, the latter by integrating (7) over the reached $C_2$ staples in the isolated $D_3$ box. Conditional on the links, (8) bounds each joint mark probability by the product of its $a_i$. Thus $|E_\zeta O-m_3|\le8a_1a_2a_3$, and the two-volume difference is bounded by $16a_1a_2a_3\,d_{\rm TV}(\lambda_{3,N},\lambda_{3,qN})$. The two subtractions specify the change of normalization. At full late sewing all three probability bounds can saturate at one.

## Range for the entire terminal integral

**PROVED (a full bound with an explicit side ceiling).** Write $b\ge2$, $c_H=8/(3\pi^3)$, $C=1+\log8+(2/3)\log(1/c_H)$, and

$$
 E(b)=\log\frac{b}{b-1}\left(C+\tfrac12\log(b(b-1))\right).
$$

Then $\left|H\int_J\delta_s(1,1)ds\right|\le H E(b)$. In particular, at this $b$ the largest even side certified by this estimate for the whole $\tau/8$ is

$$
 N_{\rm full}(b)=2\left\lfloor \frac1{2q}
     \left(\frac{\tau}{48E(b)}\right)^{1/4}\right\rfloor .
 \tag{23}
$$

If this number is at least 32, every even side from 32 through (23) passes the terminal test. For proof let $f_V(s)=-\log Z_V(s)$. Differentiation gives $f''_V=-\operatorname{Var}_s(\sum_f(1-p_f))\le0$. Thus $6V^4(1-m_V(1,1))=f'_V(s)\le f_V(s)/s$. Under Haar on the unit quaternions the angle to identity has density $(2/\pi)\sin^2\theta$ by spherical coordinates. For $r\le1$, concavity of sine on $[0,\pi/2]$ gives probability at least $c_H r^3$ for angle at most $r$. Take $r=(8s)^{-1/2}$ for $s\ge1$. When all $4V^4$ links satisfy this bound, bi-invariance and the triangle inequality give face angle at most $4r$, hence $1-p_f\le8r^2$. Restricting the Haar integral to that product event gives $Z_V(s)\ge(c_H r^3)^{4V^4}e^{-6V^4}$. Therefore $0\le1-m_V(1,1)\le(C+\log s)/s$, uniformly in the period.

In signed form, $\delta_s=\int(1-F)d(\lambda_{qN}-\lambda_N)$. Its upper bound can keep only the positive part of this signed measure, which is dominated by $\lambda_{qN}$. Exchanging the volumes gives the lower bound. This yields $|\delta_s|\le\min(2d_{\rm TV}(\lambda_N,\lambda_{qN}), (C+\log s)/s)$. Integration of the second term gives (23). Its side ceiling grows only as $(b/\log b)^{1/4}$ at fixed $q$. In particular it lies below $2L^{K_j}$ eventually on the chosen witnesses. The single-star ceiling (17) can cover physical sides where this complete-observable estimate cannot. No rounded late reference success for the entire terminal observable is verified here.

## The earlier coupling interval and the reference side

**PROVED (distance and an initial homogeneous interval).** One can see exact spatial cancellation inside the collars directly, before estimating a path tail. Couple the two distributions $\lambda_N,\lambda_{qN}$ of outer staples at homogeneous coupling by matching their common mass, of size $1-d_{\rm TV}$. This mass is the pointwise minimum of their two densities relative to their sum. On the residual mass use any coupling of the residual probabilities. For two reached pins $\xi,\xi'$, use the product of the two corresponding normalized inner laws and mark **all faces wholly in $D_2$** by (6), with the exterior factors on $C_2$ still present. Join the four links of each face occupied in at least one of the replicas. On the event that the union of components touching the four links of $x$ avoids every tangential edge of $C_2$, swap the two sets of link values on this union and swap the marks on incident occupied faces. No pin factor is touched. Other faces meeting the union have both marks zero and a field-independent weight. Active faces touching the union have all four links in it. The union graph is unchanged by the swap. On each fixed pair of mark patterns it exchanges product-Haar coordinates and the corresponding face factors bijectively. Thus the antisymmetric numerator $X-X'$ has zero integral on that event. This exact cancellation holds at every $s$, independent of a path count.

Any remaining connection needs a chain of distinct active faces from a link of $x$ to a boundary edge at radius $2w$. A face sharing a link increases the maximum endpoint radius by at most one, so it takes at least $d=2w-1$ faces. There are at most $4\cdot6=24$ choices for the first and $4\cdot5=20$ at each continuation. Conditional on both fields, distinct face activations are independent with probabilities at most $1-e^{-4s}$. Every longer chain has a prefix of length $d$. The observable difference is bounded by two on the connection, and equal pins cost zero. Therefore for $0<c<\tfrac14\log(20/19)$,

$$
 H\left|\int_0^c\delta_s(1,1)ds\right|
 \le \frac{12}{5}H c\,[20(1-e^{-4c})]^{2w-1}=o(\tau)
 \quad(N\longrightarrow\infty,\ q\ \text{fixed}).
 \tag{24}
$$

Pointwise one may retain the additional factor $d_{\rm TV}(\lambda_N,\lambda_{qN})$ at its own $s$. The geometric tail bound loses smallness at the calibrated endpoint. The zero contribution of all configurations in the no-connection swap above remains exact there.

**CITED (larger initial interval from the lane).** The staple comparison in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-crux-solve-astra62.md` lines 162–177 bounds the integrated absolute periodic tail difference after multiplication by $N^4$, uniformly in $q$. Its stated endpoint $b_*$ is the rational in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-strong-bigblock-astra62.md` lines 19–26 and uses sides at least $2^{72}+2$ in the cube comparison. For fixed $q$ this yields $o(\tau)$ for the pressure up to $b_*$ by the staple identity and slope bound. The period-fold argument in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-crux-solve-astra62.md` lines 175–177 records the extension using the $52021/100000$ planar endpoint in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-strong-planar-astra62.md` line 32, on sufficiently large sides. See also `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-crux-solve-astra62-check-opus.md` lines 94–110. Equation (24) provides a separate proof on its stated smaller interval.

**PROVED (budget and rounding).** Let $a_K=L^{-K}$ for fixed admissible sufficiently large odd $L$, so $q=L^3\ge256$. For positive slab exit length $T=C_{\rm exit}B$ in lattice units the proposed comparison has

$$
 n_*=2\left\lceil\frac{T}{2L^K}\right\rceil,\quad N=n_*L^K,
 \qquad T\le N<T+2L^K,\quad a_K T\le n_*<a_K T+2.
 \tag{25}
$$

This follows from $x\le\lceil x\rceil<x+1$, with $N=T$ at an exact multiple. It gives a positive even physical $n_*$ and an even lattice side. For $2L^K\ge32$ the geometry applies for every such $T$. Equations (10)–(14) use **this** $N,b=\beta_K$ together. At the same pair (17) or (18) adds the signed field sector. A slab exit length alone gives no estimate for $D_{<}$ there.

Write $D_J=H\int_J\delta_s(1,1)ds$. The exact allowance for $H\int_0^{b-1}\delta_s(1,1)ds$ is $\tau/2-D_J$ on the reference route and $\tau-D_J$ on the direct route. Reserving the full $\tau/8$ for $D_J$ leaves sufficient earlier budgets of $3\tau/8$ and $7\tau/8$, respectively. If an initial interval $[0,c]\subset[0,b-1]$ is charged separately, subtract its **signed** debit from the respective allowance for $[c,b-1]$, using (24) or the cited bound on its own range. The middle interval and the low-occupation response at the top remain open. A reference success also needs control of the subsequent increase at the same fixed even physical side to achieve frequent cutoffs. The direct route must use one fixed positive even $n_0$ at infinitely many of the already selected $K_j$. The source states this quantifier order in `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-term/GapChain/CubicSeed.lean` lines 169–172 and 213–225. The reference carry requirement is given in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-crux-skeleton-combined.md` lines 129–133.

**CHECKED (author, violation test).** The estimates above yield no lower bound exceeding $\tau/8$ on the terminal integral at the requested late physical sides. For any $t<b-1$, the cost on $[t,b]$ equals $D_J+\Phi_q(N,b-1)-\Phi_q(N,t)$, with the same side and the same homogeneous interpolation throughout. Even if $D_J$ were later shown to exceed the trial debit, the wider interval could meet that same debit precisely when its preceding increment is at most $\tau/8-D_J$. A larger upper bound on a cumulant or on a tail probability cannot certify a violation. Neither compensation nor its impossibility is established for the Wilson trajectory.

## Kernel checks and proof scope

**CHECKED (author, local Lean 4.36.0 kernel).** The input was `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmte-collars/Collars.lean`, SHA-256 `0af6ab369a2c4b8dea70c8bc0cb90043de519526d7693d71c31dbc2617641732`. The replay copy matched byte for byte. The final run began with 68% free memory and exited with status zero, using one Lean thread, `-M 4000` and compiler revision `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. The source imports `Init` and uses ordinary `decide` or an explicit proof term. The statements cover rectangle edge membership, direction and path constants, four-step cycles, trace and budget factors, the strict calibration exponent comparison and positive-integer rounding. The Wilson identities, estimates and real-length rounding in (25) have written proofs above. No sampling or independent reviewer was used.

The complete `#print axioms` output was

```text
'Collars2199.rectangle_edges' does not depend on any axioms
'Collars2199.direction_counts' does not depend on any axioms
'Collars2199.counting_factors' does not depend on any axioms
'Collars2199.four_step_cycles' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collars2199.trace_factors' does not depend on any axioms
'Collars2199.debits' does not depend on any axioms
'Collars2199.star_margin' does not depend on any axioms
'Collars2199.rounding' depends on axioms: [propext]
```

RESULT: PROVED the one-cut covariance and two-cut cumulant identities, the reached-law sewing rule, exact forest erasures, and a signed price on the fully sewn negative-star sector. On fixed physical witness sides that sector costs $o(\tau)$. At sufficiently late coupling the specified field sector, sewing strips and occupation tail together cost at most $3\tau/32$ on every admissible rounded side, leaving $\tau/32$ of the trial allocation. The full terminal estimate is proved only in the side range (23). At the required late physical side it remains open. The first unpriced local coefficient is the square-pair term (21), and the full missing estimate is the signed low-occupation remainder in (19). The earlier coupling interval beyond the initial comparison and the reference carry also remain unpaid.
