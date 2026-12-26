# FINISH 2217 · Exact blocking of the periodic Wilson mass

**PROVED (partial Wilson bound).** The combined contribution of all straight extrusions of simple transverse loops is at most $2(qb_0)^4e^{-b_0}$ at all sufficiently late release cutoffs, (5)–(8). Local terms cancel exactly through two steps. The first unresolved quantity is the signed difference per terminal cell in (18). A whole time column already contains exponentially many bent surfaces, (9)–(10). Summing that column before estimating gives (15), whose price is too large on the witnesses.

**CHECKED (author).** The source revision for this probe is `7afeb8cc7e6559dcedd8f96c6ed6fc49fcba7669`. The assigned row is `.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md:2300`.

**ARGUED (choice of test).** I use ordered straight-link products. The estimates compare two periods at one bare coupling and one mesh.

## The mass being compared

**CITED (consumer).** Write $Z_D$ for the mass on $D^4$ and $\Phi_q(N)=q^4\log Z_N-\log Z_{qN}$. The required inequality is $\Phi_q(N)\le\tau=(q-1)/81$ for infinitely many indices of the *given* witnesses. Both terms use the same $\beta_K$. With fixed admissible $L$, $a=L^{-K}$, $N=n_0L^K$, the release witnesses include $\beta_K/(K\log L)\longrightarrow 11/(3\pi^2)$. Here and below $K$ ranges along those witnesses when a limit is taken. Sources are `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-term/GapChain/CubicSeed.lean:143–156,169–172,213–226` and `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage0.lean:150–151,298–310,331–333`. The distinction between a normalization in a truncated representation and the full physical mass is discussed in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-term-repair-fable-check-astra62.md:45–59`.

**PROVED (straight products).** Give every positively oriented fine link its own Haar probability $dH$, and use its inverse on the opposite orientation. Put $w(g)=\exp[-\beta(1-\operatorname{Re}\operatorname{tr}(g)/2)]$. At each step with divisor $b\ge2$, set each coarse link equal to the ordered product $V_e=U_1\cdots U_b$ on its path, i.e. use the probability kernel $\delta_{B_bU}(dV)$. The straight paths are edge-disjoint. On each path use $V_e$ as the integration variable for its last link and keep the first $b-1$. Haar invariance gives Jacobian one in the sense of product measures. The off-path links and those first $b-1$ links have independent Haar laws in the **reference** fibre measure $\nu_b(dU\mid V)$, with the last link determined by the constraint. Thus for any set $A$ of fine plaquettes the full blocked density and its mass are

$$
 D^{[b]}_A(V)=\int \prod_{p\in A} w(U_p)\,\nu_b(dU\mid V),\qquad
 Z(A)=\int D^{[b]}_A(V)dH(V).
 \tag{1}
$$

Here $dH(V)$ denotes a product. At the second step $D^{[b^2]}_A(W)=\int D^{[b]}_A(V)\nu_b(dV\mid W)$, with mass $Z(A)$. This follows by the two changes of variables, or by associativity of the path products tested against any function of $W$. Positive continuous densities give continuous versions of these identities. In the interacting law the conditional density on a first-step fibre is $\prod_{p\in A}w(U_p)/D^{[b]}_A(V)$ relative to $\nu_b$. Wilson fluctuation probabilities use this density on the joint fibre. Take $A$ to be *all* plaquettes for the physical mass.

**PROVED (admissible scales).** Use the same $b$, origin of the coarse grid and orientations on the two tori. At depth $j$ put $h=b^j$, $M=N/h$ on the smaller torus. All four periods must be divisible by $h$. In the continuum take $b=L$, perform $K$ steps, and choose even $n_0\ge8$. Every step exists on both tori, $R=ha=1$ at the terminal step, $b_0=M=n_0$, and the other terminal side is $qb_0$. This fixes the physical cell before taking the cutoff limit. In the finite arguments below take $M\ge8$. Keeping a fixed $b$ for the first two steps alone would give $R=b^2a$.

## Local cancellation after integration

**PROVED (finite expansion of the log mass).** Assign each fine plaquette to the $h$-cell containing its base vertex, using half-open cells and the positive-coordinate orientation for each pair of axes. For a set $S$ of coarse cells let $A_h(S)$ be the assigned faces. Define

$$
 F_h(S)=\log Z(A_h(S)),\qquad
 C_h(S)=\sum_{T\subseteq S}(-1)^{|S|-|T|}F_h(T).
 \tag{2}
$$

Here $F_h(\varnothing)=0$ on either torus. Equation (1) integrates the exterior **and the retained fields** before taking each logarithm. Finite inclusion-exclusion restores all exterior interactions and gives $\log Z_D=\sum_S C_h(S)$, since the coefficient of $F_h(T)$ in the sum is $(1-1)^{|\Lambda_h\setminus T|}$. All integrals are positive and all sums finite, at every real $\beta\ge0$. The same construction on individual fine faces gives coefficients $c(A)$. Applying the inversion twice gives

$$
 C_h(S)=\sum_{A:\ {\rm cells}_h(A)=S}c(A).
 \tag{3}
$$

Indeed $F_h(T)=\sum_{A\subseteq A_h(T)}c(A)$, and the alternating sum selects exactly the displayed carriers. Likewise $C_{b^2}(S)$ is the sum of the $C_b(T)$ whose parent carrier is $S$. Thus the second step integrates the *entire* first-step action. Mixed terms involving a local cell and its interacting exterior occur on their combined carriers. Those mixed carriers account for the response of a cell to its interacting exterior. A predecessor of (2) for a local gas is `.claude/science/physics-loops/ym4d-hard-route-20261030/library/ultralocal_cluster_expansion.md:60`.

**PROVED (which cells lift).** Give a nonempty $S$ weight $C_h(S)/|S|$ at each root $x\in S$. Use the periodic sup distance on cell indices. Call a rooted term local if every cell of $S$ is at distance strictly less than $M/4$ from $x$, using the **smaller** $M$ on both tori. Lift each coordinate relative to the root. The resulting box of base cells, with one extra layer for the faces' links, has coordinate span less than $M$ since $M\ge8$. Every subset $T\subseteq S$ then reads the identical finite incidence complex on either torus. Exterior links absent from its masked integral have Haar integral one. The change of variables in (1) gives the same number even if a coarse path touches its boundary. Each rooted small-torus term has exactly $q^4$ copies, one per lift of its root. Conversely every local rooted term upstairs projects and is recovered in this way. This proves equality of their integrated logarithmic coefficients. A link-disconnected face set has $c(A)=0$. On any subset, the two disjoint-link parts have factorized integrals. Taking the alternating difference of the sum of their logarithms gives zero. Both identities hold for all finite $\beta\ge0$.

**PROVED (a local marginal with its full exterior).** For a forest of coarse links, integrate the entire interacting exterior at fixed period. Independent fine gauge transformations at the coarse vertices act on its coarse links as vertex gauges and preserve the full Wilson measure. On a forest the action is transitive, since one can prescribe each edge successively from a root. Applying independent Haar gauges at its vertices makes the forest links independent Haar by the same recursion. The unnormalized forest marginal is therefore $Z_D$ times product Haar.

**PROVED (price that suffices).** Write $H_{D,h}(x;M)$ for the sum of $C_h(S)/|S|$ over $S\ni x$ with at least one cell at distance $\ge M/4$. The exact remaining vacuum number is

$$
 \Phi_q(N)=q^4\sum_{x\in\Lambda_{N,h}}H_{N,h}(x;M)
                 -\sum_{x\in\Lambda_{qN,h}}H_{qN,h}(x;M).
 \tag{4}
$$

It includes large contractible supports, all windings and interactions between them. A two-torus bound $|H_{D,h}(x;M)|\le A_0 e^{-\mu M/4}$ for every root gives $2(qM)^4A_0 e^{-\mu M/4}$. The same price follows from a bound on the corresponding sum of absolute values. Use common $A_0,\mu>0$ independent of the physical volume and cutoff at terminal depth. Then a single sufficiently large even $n_0$ makes this at most $\tau$ for fixed $q\ge256$, by exponential domination of the fourth power. Equation (4) holds separately for $h=b,b^2$ and at $h=L^K$. Each instance computes the same vacuum mass.

## An integrated Wilson term with a price on both periods

**PROVED (one closed sheet).** Let $\Sigma$ be an embedded, connected, orientable cubical torus made of $F$ distinct fine faces, with the incidence relations of a closed surface. Put

$$
 z=\int w\,dH,\qquad w/z=\sum_{j\ge0} d_j r_j\chi_j,\qquad d_j=j+1,\quad r_0=1.
$$

Here $j$ is twice the spin. The exponential series in the fundamental character is a positive sum of tensor powers, so all character coefficients are nonnegative. At the identity $\sum_jd_j^2r_j=1/z$. Since $|\chi_j|\le d_j$, we may integrate termwise. Haar integration of two oppositely oriented matrix elements on a common edge sets their representations equal and contracts their indices with factor $1/d_j$. This follows by averaging the intertwiner between the two unitary representations, applying Schur's lemma and taking its trace. On the closed surface the dual graph is connected. The remaining free index per vertex and the factors per edge and face give $d_j^{V-E+F}=1$. If a face is absent it has only the trivial coefficient, forcing that representation throughout. Hence

$$
 Z(\Sigma)=z^F\left(1+\sum_{j\ge1}r_j^F\right),\quad
 Z(B)=z^{|B|}\ (B\subsetneq\Sigma),\quad
 c(\Sigma)=W_\beta(F):=\log\left(1+\sum_{j\ge1}r_j^F\right).
 \tag{5}
$$

All exterior links have been integrated in (5). This is a coefficient of the *full* log mass by (2)–(3). The mass with other faces restored includes every mixed carrier as well. The fundamental winding tube and the equal-character contraction on these sheets occur in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-inner-astra62.md:29–38`. Integrating along disks provides a second check. After merging faces to one polygon, its two surviving cycle holonomies have commutator boundary. Haar averaging a conjugated matrix makes it scalar, and character orthogonality then gives $\int\chi_j(uvu^{-1}v^{-1})\,du\,dv=1/d_j$. This cancels the disk factor $d_j$ and recovers (5). For the surface gluing calculation see [Witten, §2.3, Eqs. (2.44)–(2.51)](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-141/issue-1/On-quantum-gauge-theories-in-two-dimensions/cmp/1104248198.pdf#page=12).

**PROVED (Wilson price).** Write $\delta=e^{-2\beta}$. Haar probability and $\delta\le w\le1$ give $w/z\ge\delta$. In each nontrivial representation the Haar part of this probability kernel vanishes, while the remaining probability average of unitaries has norm at most one. Thus $0\le r_j\le1-\delta$ for $j\ge1$. Also $\sum_{j\ge1}r_j\le1/z\le e^{2\beta}$. Consequently, for $F\ge1$,

$$
 0\le W_\beta(F)\le e^{2\beta}\exp[-(F-1)\delta].
 \tag{6}
$$

At $\beta=0$ it vanishes exactly.

**PROVED (one step and a second step).** A tube around an $s\times s$ transverse square extending all the way round one other axis has $F_D=4sD$ faces on $D^4$. For $s\mid D,\ D/s\ge8$, restrict its three transverse base coordinates to the $s$-grid. There are $12(D/s)^3$ such tubes, by choosing its longitudinal axis, its transverse coordinate pair and its transverse position. A given tube downstairs has $q^3$ connected lifts, each of degree $q$, on $(qN)^4$. A flat coordinate two-torus has $F_D=D^2$, with $6D^2$ planes and $q^2$ lifts each of degree $q^2$. These multiplicities follow by translating in exactly the transverse directions. Thus single-site scalars lift $q^4$ times, while the following are the contributions of distinct whole tubes at the indicated depths.

| Depth and transverse square | Small-torus log contribution | Large-torus log contribution |
|---|---:|---:|
| One step, $s=b$ | $12(N/b)^3 W_\beta(4bN)$ | $12(qN/b)^3 W_\beta(4bqN)$ |
| Two steps, $s=b^2$ | $12(N/b^2)^3 W_\beta(4b^2N)$ | $12(qN/b^2)^3 W_\beta(4b^2qN)$ |

For either row its defect is nonnegative and at most $12q^4(N/s)^3 e^{2\beta-(4sN-1)\delta}$, by monotonicity of (5). One can follow **the same** $s=b^2$ tube through both steps. On an aligned sheet, integrating the links inside one coarse square of side $b$ gives the central convolution $(w/z)^{*b^2}$ of its boundary holonomy, besides $z^{b^2}$. To see this, each interior edge forces the same representation and contracts one pair of indices. The disk Euler count leaves $d_j\chi_j$ on the boundary, times $r_j^{b^2}$, with the ordered boundary products fixed. Equivalently one can merge neighboring face disks by the character convolution identity and gauge-fix any remaining interior tree. Other coarse paths have independent Haar outputs when only this sheet is switched on. At step one the $F_D/b^2$ coarse faces carry $r_j^{b^2}$. At step two the $F_D/b^4$ faces carry $r_j^{b^4}$. Closing the surface gives the identical $z^{F_D}\sum_j r_j^{F_D}$ at both steps, for $D=N,qN$. The first row's narrower tubes remain present at step two through (3), whether or not their fine boundaries align. The rows are examples within the following single payment.

**PROVED (all straight extrusions, arbitrary transverse perimeter).** Collect once each distinct support of the form $C_D^{(\mu)}\times\gamma$, where $C_D^{(\mu)}$ is a full coordinate circle and $\gamma$ is any simple edge cycle in its transverse three-torus. This includes noncontractible transverse cycles and the flat planes. Write $S_D$ for their sum of $c(\Sigma)$. Each support spans a full coarse period at every admitted depth, so none was canceled in the local part of (4). A cycle of length $m$ admits a description by its transverse starting vertex and $m$ of six possible steps. Counting all such descriptions overcounts the supports. Since $m\ge4$ on the periods in use, (6) gives

$$
 0\le S_D\le P_D:=
 4D^3 e^{2\beta+\delta}\frac{(6e^{-D\delta})^4}{1-6e^{-D\delta}}
 \qquad (6e^{-D\delta}<1).
 \tag{7}
$$

At other parameters the finite sum (5) still prices each sheet, or one can truncate the geometric sum at $m=D^3$. More generally if $\gamma$ winds by $w_\gamma\in\mathbb Z^3$, let $o$ be the order of $w_\gamma\bmod q$ in $(\mathbb Z/q)^3$. In the deck group the sheet generators map to $e_\mu$ and $(0,w_\gamma)$, generating a subgroup of order $qo$. Its sheet has $q^3/o$ lifts each of degree $qo$. The large torus also has cycles whose projections cease to be simple. Equation (7) charges both lists in full, so

$$
 \Delta_{\rm st}=q^4 S_N-S_{qN},\qquad
 |\Delta_{\rm st}|\le q^4P_N+P_{qN}.
 \tag{8}
$$

**PROVED (actual calibrated cutoffs).** The cited witness limit gives $2\beta_K/\log(L^K)\to 22/(3\pi^2)<1$, since $\pi>3$. Fix $\sigma$ strictly between that limit and one. Eventually $e^{2\beta_K}\le L^{\sigma K}$ and $N\delta\ge n_0L^{(1-\sigma)K}$. This makes the denominator in (7) tend to one and the exponential beat every power of $N$ for $D=N,qN$. For every fixed admissible $n_0,q$, (8) tends to zero on the release witnesses, in particular below any fixed positive fraction of $\tau$. In fact this payment has common decay constants in terminal cells. Set $s=L^K$, $t=s\delta\ge s^{1-\sigma}$. Eventually $t\ge1$, $6e^{-t}\le1/2$ and $8e\,6^4s^3 e^{2\beta_K}\le e^t$. These conditions are independent of the physical side. For every integer $x\ge8$, (7) gives $P_{xs}\le x^3 e^{-(4x-1)t}\le x^4 e^{-x}$. Taking $x=b_0,qb_0$ proves $|\Delta_{\rm st}|\le2(qb_0)^4 e^{-b_0}$. Thus $A_0=1,\ \mu=4$ work for this part of the ordinary four-dimensional Wilson **log** mass. Both periods use the coupling of that cutoff.

## What an absolute price on fine supports misses

**PROVED (an explicit family inside the unpaid sum).** Use coordinates $t,x,y,z$, a fixed unit square rim in $y,z$, and even $N$. In the $t,x$-plane start at $x=0,t=0$. For each pair of time slices $2i,2i+1$ allow either of the paths

$$
 (+t,+t)\quad\text{or}\quad(+x,+t,-x,+t).
$$

Interior vertices of each two-slice segment lie at its own two time levels. Only its endpoint meets the following segment, including at the temporal seam. Hence the path closes once in time. The $N/2$ choices form a simple base cycle. Its product with the rim is an embedded torus. For $j$ detours its area is $F_j=4N+8j$. Exclude $j=0$, already paid in (8). Distinct time words have distinct supports. Each has $q^3$ lifts of area $qF_j$. At either blocking depth, with the square based at zero and $h\ge2$, the carrier in (3) of **every** small-torus word is the single coarse time column at transverse index zero. The large-torus lifts lie in the $q^3$ corresponding columns. Thus an arbitrarily long time range survives even at transverse width one.

**PROVED (size before combining terms with the same carrier).** For these particular small-torus supports and their repeated lifts the signed part of the defect is exactly

$$
 J=\sum_{j=1}^{N/2}\binom{N/2}{j}
   [q^4 W_\beta(F_j)-q^3 W_\beta(qF_j)].
 \tag{9}
$$

Put $r=r_1=\int (\operatorname{Re}\operatorname{tr}g/2)\, w(g)dH(g)/z$. It tends to one as $\beta\to\infty$. For deficit $d=1-\operatorname{Re}\operatorname{tr}g/2$, the probability of $d\ge\eta$ under $w/z$ is at most $e^{-\beta\eta/2}/H(d<\eta/2)$, and $0\le d\le2$. For $0\le v\le1$, $\log(1+v)\ge v/2$, by integration. Keeping the fundamental representation in (5) and using $W_\beta(qF)\le W_\beta(F)$ gives

$$
 J\ \ge\ \frac{q^4-q^3}{2}
 \left[(r^8+r^{16})^{N/2}-r^{4N}\right].
 \tag{10}
$$

The repeated-edge Haar contractions force the same representation through every straight interval and return. A straight pair has weight $r^8$, a detour has weight $r^{16}$, and summing the two possibilities in each pair gives the displayed power. These words enumerate the specified **masked surfaces**. The marked Wilson probabilities are computed in (12)–(13). On the release sequence $\beta_K\to\infty$, so the base in (10) eventually exceeds a fixed number greater than one. The absolute fine-support estimate therefore fails even when each of these small-torus terms is matched with its genuine lifts. This conclusion applies to taking absolute values *before* (3). The signed cell coefficient also contains all other face sets in that column. The two-torus defect also includes large-torus words that do not repeat. Their signed sum is needed for the Wilson defect.

## The actual weight of a wait and a return

**PROVED (a Wilson transfer estimate).** The following computation applies both to the full fine spatial slice and to the column in (9). In the latter case use free transverse sides and switch on just the plaquettes assigned to its transverse block. Let $v(X)$ be the product of the spatial plaquette weights in one slice, with spatial link configuration $X$ and Haar reference $dX$. Let $m_s$ be the number of spatial base vertices in the active block ($n^3$ on a full spatial cube of side $n$, $h^3$ in a column). Integration of the temporal links between successive slices gives

$$
 B(X,Y)=\int\prod_{e}w\big(X_e(H\cdot Y)_e^{-1}\big)\,dH,\qquad
 A(X,Y)=v(X)B(X,Y),\qquad \eta=e^{-6\beta m_s}.
 \tag{11}
$$

Here $e$ runs through the three positive spatial edges based at each active vertex and $H$ comprises independent vertex Haar gauges on their endpoints. Include every spatial link touched by a spatial or temporal plaquette in the slice state. There are $3m_s$ factors in $B$, giving $\eta\le B\le1$. The spatial factors give $\eta\le v\le1$. The cyclic product of $A$'s is the original Wilson integrand after the time links are integrated. The operator $A$ is similar to the symmetric transfer $\sqrt v B\sqrt v$. Products of positive-character kernels are positive semidefinite, since their character features tensor together. The simultaneous vertex gauge symmetry makes the gauge average in $B$ an orthogonal projection on those features. Multiplication on both sides by $\sqrt v$ preserves positivity. The continuous kernel on the compact product is Hilbert–Schmidt. The symmetric transfer has a simple positive top eigenvalue $\lambda$. Taking the absolute value of a sign-changing real maximizer strictly raises its Rayleigh quotient, and a nonnegative maximizer is everywhere positive by the integral equation. A second orthogonal top eigenvector would have to change sign. Similarity gives $A r=\lambda r$ with $r>0$ continuous. Normalize $\int r\,dX=1$. This proof works with the missing lateral plaquettes of the column, since gauge covariance holds for the selected edges separately. The full-volume transfer conventions are also given in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-middle-fable-check-astra62.md:135–144`.

**PROVED (exact joint law, including the closing condition).** The Markov kernel $P(X,dY)=A(X,Y)r(Y)dY/(\lambda r(X))$ has density $B(X,Y)/\int B(X,Z)r(Z)dZ$ relative to $\nu(dY)=r(Y)dY$. This lies in $[\eta,\eta^{-1}]$. For $\beta>0$ split it pointwise as

$$
 P=\eta\Pi+(1-\eta)Q,\qquad \Pi(X,dY)=\nu(dY).
 \tag{12}
$$

Both summands after removal of their scalar weights are Markov kernels. The density of $Q$ is bounded by $(\eta^{-1}-\eta)/(1-\eta)=1+\eta^{-1}$. This bounds every positive power of $Q$ as well by integrating against probability. On a full slice let $g$ be any of the eight electric centre cuts, and on a column use $g=1$. Simultaneous application of $g$ leaves $A$ invariant, so uniqueness and normalization give $r(gX)=r(X)$. The cyclic integral with $X_t=gX_0$ cancels the factors of $r$ and equals $Z^g(t)/\lambda^t$. For $t\ge2$ these diagonal integrals agree with the corresponding twisted traces by composing the bounded kernels. Use

$$
 R_g(t)=\int Q^t(X,gX)\,d\nu(X),\qquad 0\le R_g(t)\le 1+\eta^{-1},
$$

where $Q^t(X,Y)$ is its density relative to $\nu$.

Expanding the cyclic product in (12) defines a marked law with exactly the Wilson marginal. A specified word with $j\ge1$ refreshes $\Pi$ has joint mass in units of $\lambda^t$ equal to $\eta^j(1-\eta)^{t-j}$. Indeed every product containing $\Pi$ has identical probability rows, since all factors are Markov. Its twisted return integral is one by invariance of $\nu$ under $g$. The word with no refresh has joint mass $(1-\eta)^tR_g(t)$. Divide each of these weights by $Z^g(t)/\lambda^t$ for its probability on the *closed* fine history. In particular a specified run of $k<t$ waits followed by a refresh, leaving the other steps free, costs exactly $(1-\eta)^k\eta$ in these mass units, even across a coarse time boundary. A wait all the way round has the extra return factor. This factorization follows from (11)–(12) under the interacting measure. Scalar Bernoulli probabilities alone would give the wrong law on the torus.

**PROVED (through a second merger).** One group of $b$ fine steps with no refresh contributes $(1-\eta)^b Q^b$. The rest of $P^b$ has identical rows of total mass $1-(1-\eta)^b$, by the word proof. Combining $b$ such groups gives an all-wait term $(1-\eta)^{b^2}Q^{b^2}$. Each other product has identical rows. At any admissible depth $h$, for time period $hs$, the exact answer is

$$
 Z^g(hs)/\lambda^{hs}
   =1+(1-\eta)^{hs}\,[R_g(hs)-1].
 \tag{13}
$$

It applies at both periods with the appropriate spatial volume in (11). The powers used here act on the **original spatial slice** and compute its cyclic masses. The spatially blocked link process need not be Markov. At $\beta=0$ the Wilson kernel is already a refresh and the excess vanishes.

## A full time column after all its fine supports are summed

**PROVED (cyclic coefficient).** Fix one coarse transverse position and a longitudinal axis. Put $m=D/h$, let $p_h(m)$ be the log mass when exactly the full column of $m$ cells is active, and let $f_h(k)$ be the log mass of $k$ consecutive active cells with the time interval open, $f_h(0)=0$. On the time circle a gap of at least one empty layer separates the fine links of two runs. Their masses therefore factor for every subset of the active cells. Every proper connected subinterval has its open-interval coefficient $d_k$. On $k$ consecutive cells, (2) gives $f_h(k)=\sum_{\ell=1}^k(k-\ell+1)d_\ell$, by counting positions. The circle has $m$ subintervals of each length $1,\dots,m-1$. Its full coefficient in (2) is therefore

$$
 C_h^\circ(m)=p_h(m)-m[f_h(m-1)-f_h(m-2)].
 \tag{14}
$$

Both terms integrate their complete exterior. This is the signed sum over *all* fine carriers in the column, including (9).

**PROVED (both periods at both depths).** In (11) take $m_s=h^3$ and write $\eta_h=e^{-6\beta h^3}$. Then $p_h(m)=\log\operatorname{Tr}A^{hm}$, and the open ends give $e^{f_h(k)}=\langle 1,A^{hk}1\rangle$ in Haar measure. By positivity and (13), $0\le p_h(m)-hm\log\lambda\le\log(1+\eta_h^{-1}(1-\eta_h)^{hm})$. For the open ends define $a_t=\int P^t(1/r)d\nu$. Then $f_h(k)=hk\log\lambda+\log a_{hk}$. The oscillation of $P^t f$ is at most $(1-\eta_h)^t\operatorname{osc}(f)$ from (12). Both $a_{t+h}$ and $a_t$ are probability averages of $P^t(1/r)$. Also $\max r/\min r\le\eta_h^{-2}$ by (11) and $Ar=\lambda r$. Dividing the oscillation bound by $\min(1/r)$ gives

$$
 |C_h^\circ(m)|\le \mathcal B_h(m):=
 \log[1+\eta_h^{-1}(1-\eta_h)^{hm}]
       +m(\eta_h^{-2}-1)(1-\eta_h)^{h(m-2)}.
 \tag{15}
$$

For $h=b$ use $m=N/b,qN/b$. For $h=b^2$ use $m=N/b^2,qN/b^2$. For all four choices of time axis, the exact column part of (4) is $4M^3[q^4 C_h^\circ(M)-q^3 C_h^\circ(qM)]$, priced by $4M^3[q^4 \mathcal B_h(M)+q^3 \mathcal B_h(qM)]$. At fixed $h,\beta$ the price decays exponentially in $M$ up to a polynomial. The column and sheet prices overlap and are accounted for separately. On the release $\log N\sim K\log L$ and $6\beta_K/\log N\to 22/\pi^2>1$ since $\pi<4$. Thus $N\eta_h\to0$ even at either fixed blocking depth. The right side of (15) misses the continuum budget. The minorization in (12) is too weak to determine the signed column coefficient at the needed precision.

## Neutral trace on all eight cuts

**PROVED (same kernel and same excess).** At fixed spatial side $n$ put the sign $g_i$ on spatial links crossing the chosen seam normal to $i$ in the closing slice. A length-$b$ path on the aligned grid crosses that seam exactly once if its coarse edge crosses, and otherwise zero times. The signs are central, so straight products intertwine the closing cut, including its products in the three spatial directions. Equivalently one may use the corresponding signs on the closing temporal plaquettes in (1). Integrate the full pushed mass on *each* cut before averaging. With $P_0=2^{-3}\sum_g g$ and positive fine transfer $T$, this proves

$$
 Z^{[h]}_0(s)=2^{-3}\sum_g Z^g(hs)=Z_0(hs)=\operatorname{Tr}(P_0T^{hs})
$$

whenever $h\mid n$ and the time period is $hs$. Take $h=b,b^2$, or any admitted product. The vacuum is neutral by positivity and uniqueness. At fixed fine spatial side the spectral theorem gives $1\le Z_0(t)/\lambda_0^t\le Z_0(t_*)/\lambda_0^{t_*}$ for $t\ge t_*$ with finite trace. Thus the coarse per-time log growth is $h\log\lambda_0$, and subtraction retains exactly $X(u)=\log Z_0(u)-u\log\lambda_0$ at $s=u/h$. This justifies every period representation used in (13) without assigning a transfer operator to the coarse-link field. See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-cont-ct4-fable-check-astra62.md:12–26` and `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Purity.lean:25–34,50–55`.

**PROVED (which return is unpaid).** Since $Z_0(2u)\ge\lambda_0^{2u}$, the purity $Z_0(2u)/Z_0(u)^2$ is at least $e^{-2X(u)}$. At $n=\ell L^K,\ 1024\mid\ell,\ u=n/512$, the terminal coarse time is the integer $\ell/512$, with $h=L^K$. Let $\bar R(u)=2^{-3}\sum_g R_g(u)$ for the full slice $m_s=n^3$. Equation (13) gives the exact required size for the excess test,

$$
 (1-\eta)^u[\bar R(u)-1]\le\sqrt{625/457}-1,\qquad
 \eta=e^{-6\beta_K n^3}.
 \tag{16}
$$

Then $X(u)\le\tfrac12\log(625/457)$. The proved Wilson upper bound on the left is $\eta^{-1}(1-\eta)^u$. Along the witnesses $u\eta\to0$ while $\eta^{-1}\to\infty$. Thus the exact price of every word with a refresh leaves the no-refresh return in (16) unpriced at the required scale.

## Two controls on the inference

**PROVED (the Haar-output kernel).** Set $k(U,V)=1$ with coarse reference Haar probability. For each period and cut the full density is the constant $D^g(V)=Z^g$. A second application gives the same constant. Its normalized output is product Haar on every torus. Equations (4) and (16) can carry the entire original defect or excess through this field-independent scalar. For additive log scalars $c_D$, the contribution $q^4c_N-c_{qN}$ vanishes precisely when $c_{qN}=q^4c_N$. A common scalar density per site has this property. At fixed spatial side the corresponding cancellation in $X$ is for a common per-time scalar.

For example take two consecutive collinear coarse links $e,f$ on a side of length at least eight, fix all others to the identity, and assign either $+I$ or $-I$ on each. They share no plaquette. For $k=1$ the four-value logarithmic cross ratio is exactly

$$
 \log D_{++}+\log D_{--}-\log D_{+-}-\log D_{-+}=0.
$$

In a one-plaquette head plus charged remainders each head term cancels from these four values. A necessary allowance is $4\sum_{X:\ e,f\in D_X}\epsilon e^{-\kappa|X|}$, since only such remainders can survive. Zero meets this allowance even at zero remainder. The cited class charges the full-group supremum on each connected carrier, with examples $\epsilon=1/2,\kappa=368,2632,24108$. The same cross ratio holds for every positive value of the vacuum scalar. Sources are `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-effkp-astra62.md:25–32,44–55` and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-effkp-check-opus.md:109–124`. The straight-product estimates above concern integrated masses. Equation (4) allows the full straight-product field density.

**CITED (coexistence input).** The fixed plaquette weight $w_*(d)=e^{-b_*d}+e^{t_*}e^{-H b_*d}$, $H\ge2^{512}$, has an isotropic positive transfer, a specified head slope, two infinite-volume Gibbs states, and a lower bound $S(a;(2a)^3)\ge1/5041$ for every integer $a\ge3$. Here $S(t;B)=Z(t;B)/\lambda_B^t-1$ is the full excited thermal sum. This is the fixed coexistence parameter, distinct from the volume-dependent parameters used in its construction. Primary source and Opus's check are `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-wpar-astra62.md:21–39,157–171` and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-wpar-astra62-check-opus.md:62–75`.

**PROVED (this example actually misses the requested cubic budget).** Write $B=(qN)^3$, $a_*=qN/2$, with $N\ge8$ even and $q\ge256$. The normalized excited eigenvalues lie in $[0,1]$, so

$$
 1/5041\le S(a_*;B)\le S(2N;B)\le S(N;B)^2.
$$

The last inequality is the diagonal part of the square of a positive sum. Hence $S(N;B)\ge1/71$. Enlarging a single period $N$ to $qN$ costs at most $q$ times its original log partition function, since $\sum_i\lambda_i^{qN}\le(\sum_i\lambda_i^N)^q$. Rotate the time direction and apply this successively to the three spatial periods. It gives $q^3\log Z_N\ge\log Z(N;B)$. Multiplying by $q$, subtracting $\log Z(qN;B)$ and using the decrease of $S(t;B)$ gives

$$
 \Phi_q^{*}(N)\ \ge\ (q-1)\log(1+S(N;B))
 \ \ge\ (q-1)\log(72/71)\ >\ (q-1)/81.
 \tag{17}
$$

Indeed $\log(1+x)\ge x/(1+x)$ gives $1/72>1/81$. The basic cubic comparison also appears in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-term-repair-fable.md:34–51`. Local lift cancellation (2) holds for this model. Its normalized plaquette weight has positive character coefficients and a positive Haar lower bound at fixed parameters, so the straight-sheet estimate (7) again tends to zero as $D\to\infty$. Nevertheless (17) persists under *both* blocking steps and under $k=1$. Thus the proposed terminal condition in (4), with a price small enough for $\tau$, excludes this fixed action. This exclusion concerns the fixed mixture $w_*$.

## The remaining Wilson term

**PROVED (exact subtraction and required size).** From $C_h(S)$ subtract the sum of (5) for just the distinct straight extrusions with that carrier, calling the result $\widehat C_h(S)$. Form $\widehat H_{D,h}(x;M)$ from these coefficients by the far-root sum defined in (4). Every straight extrusion has a cell in every longitudinal layer. Every one of its roots therefore sees a cell beyond the common threshold. Translations by coarse sites preserve the coefficients. Success requires the following bound on the first unpaid **difference per terminal cell**

$$
 \boxed{\quad
 \widehat H_{N,h}(0;b_0)-\widehat H_{qN,h}(0;b_0)
 \ \le\ \frac{\tau-\Delta_{\rm st}}{(qb_0)^4},
 \qquad h=L^K,\quad b_0=n_0 .
 \quad}
 \tag{18}
$$

The proved identity behind this **open inequality** is $\Phi_q(N)=\Delta_{\rm st}+(qb_0)^4(\widehat H_{N,h}-\widehat H_{qN,h})$. The multiplicity in front of the small-torus volume is $q^4$, including the time lifts. One sufficient payment would bound each remaining rooted sum in absolute value by $A_0 e^{-\mu b_0/4}$ with common positive constants. For fixed $q$, choose even $n_0$ making $2(qb_0)^4 A_0 e^{-\mu b_0/4}\le\tau/2$. Equation (8) pays the other half at all sufficiently late witness indices.

The remainder includes the full columns (14) with their paid sheet pieces subtracted, far-root contributions spanning several transverse columns, large contractible supports, multiple windings, and their exterior interactions. The sum admits every temporal extent, including a single slice with large spatial span and carriers that close around the full time period on either torus. In a general connected incidence complex the number of connected lifts is $q^4/|G|$, where $G$ is the subgroup generated by all loop windings modulo $q$. Lifting paths from a chosen vertex connects exactly the deck translates in its coset of $G$, and each lift has degree $|G|$. This accounts for repeated lifts. Additional large-torus supports whose projections identify faces or vertices are charged upstairs as well. For example, assign an absolute error allowance $\varepsilon_{\rm col}$ to the four orientations of full columns after sheet subtraction. Their exact joint charge would fit if $|q\,\widehat C_h^\circ(b_0)-\widehat C_h^\circ(qb_0)|\le\varepsilon_{\rm col}/[4(qb_0)^3]$, where the hats remove sheets with precisely that column as carrier. This sufficient allocation leaves all other carriers in (18). Even the single time column contains the exponentially large partial sum (10) before signed regrouping. The positive-transfer return bound (15) is too large after regrouping. These calculations give no uniform estimate of (18), or of the alternative return (16), on infinitely many of the actual cutoffs.

## Verification

**CHECKED (author, Lean kernel).** I ran Lean 4.36.0 locally on the exact copy of `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmte-exactblock/ExactBlock.lean:5–71`, with one job and a 4000 MB Lean limit. Immediately before the final run, `memory_pressure` reported 66 percent free. The source SHA-256 was `34fdab23390da656552495b27aeefedba3cb7322d95d1331c4dbbc7ef4ed6c02`. The kernel checked inversion on every finite Boolean mask, the weighted binary-word recursion, and the integer comparisons for the surface counts, the calibration margins and the coexistence threshold. The Haar integrals, transfer inequalities and witness limits have the written proofs or cited premises above. The sparse checkout omitted an import for the repository preflight utility. Loading that helper from the pinned Git object allowed preflight to finish. No numerical simulation was used. The final run exited zero. Verbatim standard output is also in `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmte-exactblock/kernel-output.txt:1–5`.

```text
'ExactBlock.recoverMaskedValue' does not depend on any axioms
'ExactBlock.sumWords' does not depend on any axioms
'ExactBlock.census' does not depend on any axioms
'ExactBlock.calibrationMargin' does not depend on any axioms
'ExactBlock.coexistenceMargin' does not depend on any axioms
```

RESULT: PROVED exact lifts of the integrated local coefficients and the uniform $2(qb_0)^4e^{-b_0}$ partial price for straight winding sheets on the release witnesses. The absolute fine-support estimate fails on bent tubes, and the summed-column and neutral-return upper bounds miss the budget. The first unproved cubic step is the signed terminal-cell inequality (18), including arbitrary-time, multi-column and winding interactions. In the neutral formulation it is the no-refresh return bound (16).
