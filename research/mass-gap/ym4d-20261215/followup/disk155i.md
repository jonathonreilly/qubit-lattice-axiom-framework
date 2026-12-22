# DP155i. Endpoint control at the holes of the second completion

22 December 2026 UTC. OpenAI Codex. Working proof using [MS155i](moving155i.md), [EP155i](endpoint155i.md), [HP155i](power155i.md) and [RC155i](replica155i.md). The important gain is a **summable** influence in the three spatial directions. Fixed holes may occur at a fixed small density in the probability bound. The low-state deletion consequence will have a separate count restriction.

## 1. Claim and local conditions

Use the two Wilson paths and distant conditioning of HP (2). In particular $B$ is sampled given only the retained row $S$ of $A$, and the pin is $A_D$, $D=100\lceil\beta^{1/3}\rceil$. Fix the side $h$ of the missing spatial cubes. Use the grid and sizes of HP (2), restricting the chosen lower corners $z_i$ to mutual torus maximum distance at least a sufficiently large constant $d_h$ depending only on $h$. No divisibility beyond HP is needed. Write $L_i(C)$ for the unscaled action of path $C$ on spatial squares in the one-step enlarged hole at time zero and the mixed squares incident to its missing links on both sides. Then
$$
 \boxed{\displaystyle
 \Pr\{\beta L_i(B)>C_h x\mid A_D\}\le C_h e^{-c_h x},\qquad x\ge1 .}    \tag{1}
$$
We give a version allowing summation across holes. Fix $0<\nu<1/12$, take $T=\lceil\beta^{1/4+\nu}\rceil$ and use constants which may also depend on $\nu$. Put $R=\lceil8\beta^{1/4}\rceil$. There are random $X_i\ge1$ such that for any subset with mutual distances at least $100T$,
$$
  \Pr\{X_i>x_i\ \text{for every selected }i\mid A_D\}
              \le\prod_i C_h e^{-c_h x_i},\qquad x_i\ge1.           \tag{2}
$$
There are nonnegative deterministic matrices $J$ with row and column sums bounded by $C_h$ such that
$$
     \sqrt{\beta L_i(A)}+\sqrt{\beta L_i(B)}
                         \le\sum_j J_{ij}\sqrt{X_j}.                \tag{3}
$$
Thus (1) follows by Cauchy and Jensen applied to individual exponential moments. The joint estimate uses the **same** distant pin, with no independence claim for overlapping neighborhoods.

Here are the local conditions at one center with parameter $x\ge1$. Take a dyadic $N$ between $\gamma R/2$ and $\gamma R$ for a sufficiently small fixed $\gamma$. Suppress the center in the notation. Require always $\beta H_{2h+2}^A\le C_h x$. At $x>\sqrt\beta$ require just this and $\beta H_{2h+2}^B\le C_h x$. At $1\le x\le\sqrt\beta$ require also

1. (6) of MS on each path, with the smallness threshold decreased as needed for $h$, and its score bounds for (7) for all the indicated incident mixed faces. Require also the scores on every missing edge of the central hole individually in each color, bounded by $C_h\sqrt{x/\beta}$. Use the free frames of MS on $Q_N$ rooted at the origin here.
2. For $j=1,2,4,\ldots,N$ the bound on the spatial disk of $A$
$$
   \bigg(\sum_{p\subset Q_j\cap\{t=0\}}|1-A_p|^2\bigg)^{1/2}
       \le C j^{3/2}\sqrt{(x+1+\log(N/j))/\beta}.                  \tag{4}
$$

## 2. Localizing all the probabilities

For each $x$ failure is covered by one event on $A$ inside $Q_{3T}$ and one event on $A,B$ there. The first has probability at most $C_h e^{-c_h x}$ given the first exterior beyond $Q_{40T}$. The second has that bound for **every** $A$ given the exterior of $B$ beyond $Q_{3T}$ and $A$. The following details ensure these statements before any conditioning on retained data of the first path.

On $A$ require, through radius $2T$,
$$
         H_j^A\le C\big((j/R)^4+(x+\log(2\beta))/\beta\big).
$$
Use EP (1) through $R$ and [BG107a (8)](bulk107extra.md) with buffer $j$ above it, taking a union over the radii. EP at the fixed radius gives the separate bound without the logarithm. It also gives a uniform exponential moment of $\beta$ times each face cost of the disk through $N$. Apply Jensen to the mean of these costs on each disk and pay an extra $1+\log(N/j)$ in its tail parameter. This proves (4) simultaneously. The score exceptions on $A$ are bounded by MS (4) with $t$ a fixed multiple of $\sqrt{x/\beta}$ in its range, conditioning on the immediate exterior and charging them only on the small-curvature set. These are all first events. The required buffers fit within $40T$ for sufficiently large coupling.

For $B$ use the pointwise recursions RC (3)–(4) to start HP §3. Specifically, in the sharp taper above $R$ replace $2^{-24}$ by $2^{-b}$ with $b>4+2/\nu$. This is obtained by choosing the taper fraction sufficiently small and then the coupling large. Stop at the first doubling radius at least $T$. The deterministic terminal allowance is bounded because $T^4(R/T)^b=O(1)$. For each radius in the recursions require the averaged nonnegative error $V_n\le C(x+\log(2\beta))/\beta$, and in HP (4) require its defect bound with the same enlarged tail parameter at the radii used below. RC (2), Jensen and HP (3)–(4) give the required second-event probabilities by union, conditional on all of $A$ and the stated second exterior. All admissible replacements are inside $Q_{2T}$, use individual missing links and preserve the disk constraints. The score exceptions on the second path have the same conditional bounds by MS, since they move only unpinned edges. No probability of seeing $S$ is divided out here.

For precision about the iteration, start the HP sequence $8h M_0^k$ at its largest member $n_0\le\gamma_1 R$, where $M_0$ is a fixed large odd number for $p=7/2$ in HP §4. Use RC from this radius outward as just described. The displayed first-path estimate and the geometric sums of RC (6) give
$$
 H_{n_0}^B\le C\gamma_1^a+C(x+\log(2\beta))/\beta
$$
for some $a>0$, with the first constant independent of $\gamma_1$. Indeed the first-path fourth powers are summed against $\theta^i$ below $R$ and $2^{-bi}$ relative to the crossing above it. Each random allowance sums against a bounded geometric series. Choose $\gamma_1$ small, then a fixed $c_*>0$ small. For $x\le c_*\beta$ the smallness needed in HP holds through this radius. Apply HP (6) inward, with its first-path input now bounded by the fourth power plus the common enlarged allowance. Summing the contraction and using monotonicity between successive radii yields
$$
 H_j^B\le C_h\big((j/R)^{7/2}+(x+\log(2\beta))/\beta\big),
               \qquad 1\le j\le n_0 .
$$
Stop the comparisons at the fixed minimum size there, covering smaller sizes by the next radius. Take $\gamma<\gamma_1/(2M_0)$ small enough for the MS smallness through $N$ when $x\le\sqrt\beta$. For $\sqrt\beta<x\le c_*\beta$ the fixed-size cost in units of $\beta$ is $O_h(\beta^{1/8}+x+\log(2\beta))=O_h(x)$. For $x>c_*\beta$ even the deterministic fixed-size face count suffices. This proves the asserted covering of failures.

Define $X_i$ to be the least positive integer level at which the stated local conditions in §1 hold. It is finite by bounded face costs. If $X_i>x_i$ use failure at $\lfloor x_i\rfloor$. Expand the two-event covering over choices of which failures to charge on each path. Given $A$, integrate the specified second events successively off their disjoint cubes using the uniform bounds. Then integrate the first events successively, using the first exteriors, which include $A_D$ but do not specify $S$ inside. Absorb the number of choices into the constants. This proves (2).

## 3. Comparing the two gauges on the disk

In each hole align $A$ to $B$ by matching a fixed forest from the strictly interior vertices to the boundary, as in [HC155i (5)](harmonic155i.md). Use the raw disk fields for this operation and denote the aligned links by $A'$. It changes no retained link. Let $m_i$ be the second norm of the mismatches $|1-B_e(A'_e)^{-1}|$ over the hole. This number is unchanged by any common rotation of vertex frames. In all circumstances
$$
            m_i\le C_h(\sqrt{L_i(A)}+\sqrt{L_i(B)}) .               \tag{5}
$$
Indeed close each remaining edge against the matched forest and retained paths through the collar, and fill inside the enlarged spatial cube as in HC. In particular $m_i+\sqrt{L_i(B)}\le C_h\sqrt{X_i/\beta}$ if $X_i>\sqrt\beta$.

At a center with $x=X_i\le\sqrt\beta$, work in its two free frames in $Q_N$. Rotate the aligned $A'$ links into the free $B$ frame by the same vertex maps used for $B$ on the raw fields. Write $g$ for the vertex change from the free $A$ frame to this aligned frame on the disk, including the forest alignment. Apply a constant conjugation to the free $A$ frame so that $g(0)=1$. For the transformed links put $q_e=\log(B_e(A'_e)^{-1})$ on each missing edge, zero on the rest. It vanishes on the forest. Use all complete holes meeting the disk of radius $N/2$, with a fixed extra collar, through the full support of the kernels in MS (7). They fit inside $Q_N$ for sufficiently large $N$. By (5), smallness and disjointness, for dyadic $j$ through this region, with
$$
             a_j=(j/N)^{3/4}+z,\qquad b_j=(j/N)^{7/4}+z ,
$$
one has
$$
 \|q\|_{2,Q_j}\le C_h b_j,\quad
 \|b^A_{\rm tan}\|_{3,Q_j}+\|b^B_{\rm tan}\|_{3,Q_j}
                         +\|dg\|_{3,Q_j}\le C_h a_j .              \tag{6}
$$
Here $b^A,b^B$ denote the two free logs, and tangential and $g$ norms use just the disk. For the first inequality enlarge radii by a fixed amount to cover collars and use MS (6). For the two trace bounds multiply the free logs by a cutoff through $j$ supported inside $2j$ with differences $O(1/j)$. Their curl norms cost $C(e_{2j}+\|b\|_{4,Q_{2j}}^2)$ before cutoff errors. The errors in curl and divergence are at most $Cj^{-1}\|b\|_{2,Q_{2j}}\le C\|b\|_{4,Q_{2j}}$. Use RC118 (3), the trace proof in HC §1 and the local fourth norm of MS §3. Near the top radius use the whole free estimate. Finally the link relation across $g$ bounds its differences by the two free chords and the mismatches. This proves (6).

By spatial Poincaré and telescoping the means from radius one to $j$,
$$
    \|g-1\|_{2,Q_j\cap\{t=0\}}
        \le C_h j^{3/2}\big((j/N)^{3/4}+z\log(2j)\big).             \tag{7}
$$
Indeed the root mean square oscillation at each radius is bounded by the third norm of the differences there, by Hölder and the ordinary cube inequality. The difference of successive means costs at most a constant times this oscillation. Use $g(0)=1$ at the bottom.

Write $Z=F_B-F_A$ in these frames as in MS. For tangential faces on the disk,
$$
 Z_{\rm tan}=d_{\rm sp} q+E,\qquad
 |E|\le C\left[(\textstyle\sum |q|)(\sum |b^B|+\sum |q|)
                              +|g-1|\,|1-A_p|\right] .              \tag{8}
$$
The sums use the four edges and $g$ the face base. Expand the aligned word with $A'_e=\exp(-q_e)B_e$, retaining its linear difference at identity, using reversed words on reversed edges. Replacing the aligned face by the free $A$ face costs only the displayed conjugation error. Thus for every kernel of MS (7)
$$
               \sum |K_p(a) E(a)|\le C_h\sqrt{x/\beta}.            \tag{9}
$$
To check this, the quadratic and mixed terms on a radius-$j$ shell cost at most $C_h j^{-3} b_j(j^{1/2}a_j+b_j)$ by (6). Sum on dyadic scales as in MS. For the conjugation term use (4) and (7) with $|K_p|\le C_h j^{-3}$. The sum of
$((j/N)^{3/4}+z\log(2j))\sqrt{x+1+\log(N/j)}$
is at most $C\sqrt x$ by the geometric series and $z\le C\beta^{-1/4}$. This explains the direction of the logarithm in (4). On each fixed central face the same bound for $E$ holds without weighting, using $\beta H_{2h+2}^A\le C_h x$ in that region.

## 4. The response of one hole

Keep only the central hole's $q_i$ in a cochain $q_0$ extended by zero on the full four-dimensional lattice. In square-summable face space project $d q_0$ off the closed span of curls of finite variations vanishing on all spatial disk links. Call the resulting field $Y$. It is closed by continuity, $d^*Y=0$ off the disk, and $Y_{\rm tan}=d_{\rm sp}q_i$ since every projected-out curl vanishes there. Moreover
$$
 \|Y\|_2\le C\|q_i\|_2,\qquad
 \langle Y,dq_0\rangle=\|Y\|_2^2\ge c_h\|q_i\|_2^2 .                \tag{10}
$$
Indeed the disk curl is injective on this fixed finite space of arrays with the forest entries zero. A closed spatial cochain on the full lattice integrates to a potential by elementary squares. This potential is constant on the connected exterior, on the boundary by the retained collar paths and at every interior vertex by the zero forest. Finite dimensionality then gives the positive constant.

For $W=Z-Y$, (8) leaves on the disk only $E$ and the curls of the **other** hole arrays. Their pairing with the kernel in MS (7) is at most
$$
       C_h \sum_{k\ne i} (1+\operatorname{dist}(z_i,z_k))^{-4}m_k .
$$
Indeed sum by parts on each array and use the tangential first difference of the kernel. The log and chord norms are comparable in the small box. No nonlocal identification of color frames is needed in this absolute bound. Apply MS (7) and (9) to each incident mixed face. On spatial faces incident to the central hole $W=E$. Thus on the support of $dq_0$ the second norm of $W$ is at most $C_h$ times
$$
                u_i=\sqrt{X_i/\beta}
                      +\sum_{k\ne i}(1+\operatorname{dist}(z_i,z_k))^{-4}m_k .
$$

On the other hand $|\langle Z,dq_0\rangle|\le C_h\sqrt{x/\beta}\|q_i\|_2$. Indeed each unit variation at a central missing link is allowed on **both** paths. Use the individual scores and MS (5), with the fixed-radius product $O_h(a_{2h+2}b_{2h+2})=O_h(\sqrt{x/\beta})$ from (6) and the local curvature estimates. This argument uses deterministic basis tests before multiplying by the random $q_i$. Combining with (10) gives $m_i\le C_h u_i$. The same bound holds for $\sqrt{L_i(B)}$ by (10), the estimate of $W$ on the incident faces, the fixed-radius bound on $A$ and the disk word comparison (8) on the collar. Use small curvature to recover chords from imaginary parts. For large $X_i$ use (5) directly.

Finally the kernel of the off-diagonal sum with its fixed coefficient has row and column sums at most $C_h d_h^{-4}$ by spatial packing on dyadic shells. For this coefficient one needs only the fixed-size inequalities in (10), the derivative bound on $K_p$, the chord comparison and the number of local faces. They are independent of $\nu$ and of the choice of the small fraction $\gamma$. Choose $d_h$ to make both sums below $1/2$. Iterate the nonnegative inequality for $m_i$ on this finite array and sum the geometric series, then substitute into the estimate of $L_i(B)$. This proves (3) and hence (1).

The fourth power in the summable kernel uses cancellation of a **spatial curl**, while the single mixed response in MS has only third-power decay. Absolute values before the spatial summation by parts would lose this argument. The proof is for complete fixed holes with the indicated spacing and asks for independent verification.
