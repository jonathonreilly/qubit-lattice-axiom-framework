# LH219p. The range of spatial covariant heat after subtracting its own bottom

27 December 2026 UTC. Same-lineage exploratory argument. No independent or formal verification. This addresses the random subtraction left open in [CL193 §3](laplacian193.md). It uses [JP176i (1)](paths176i.md) only for straight runs at one crossing with power two, the elementary conditional link estimate of CL193 (2), and [TM138 (1)](tails138.md) for ordinary joint plaquette tails. The argument concerns a spatial color operator inside a mark. Its eigenvalues are unrelated a priori to the physical time transfer.

## 1. Statement

Use the full ordinary isotropic four-dimensional Wilson SU(2) law with probability Haar and action $\beta\sum_p(1-\operatorname{Re}U_p)$ in unit quaternions, $\beta\asymp\log m$. Work on an ordinary periodic rectangle containing a spatial cube $D$ of $m$ vertices per side in one row, spatial periods at least $2m+4$, temporal period at least four, or take its stationary time limit and then any local spatial limit at each cutoff. All finite-set Wilson conditional kernels have continuous positive densities in the incident links, so their conditional identities pass to the stated limits by continuous testing. The moment bounds for continuous local tests pass as well. Apply the event arguments directly in the limiting laws. On $D$ alone use open ends, or add the scalar Dirichlet penalty for missing neighbors. For the fundamental or adjoint representation write

$$
 (f,Lf)=\sum_{\{x,y\}\subset D,\ x\sim y}|f_x-\rho(U_{xy})f_y|^2
       +\sum_x v(x)|f_x|^2,\qquad
 \lambda=\min\operatorname{spec} L,\qquad K_t=e^{-t(L-\lambda)} .
$$

Here $v$ is zero or the indicated penalty. The subtraction is exactly the sample-dependent one, so $\|K_t\|=1$. For fixed $0<c_0<C_0$, $\alpha>0$, $p>0$ and every fixed $A>0$,

$$
 E\!\left[\sup_{\substack{c_0m^2\le t\le C_0m^2\\
                        \operatorname{dist}(B,C)\ge m^\alpha}}
           \|1_B K_t 1_C\|^p\right]\le C_{A,p,\alpha}m^{-A}.           \tag{1}
$$

Use graph distance on $D$. Empty tests are zero. In fact separation $(\log m)^{11}$ suffices. Division by the sample heat trace in place of its norm only decreases the left side. Spatially separated fixed-degree gauge-invariant contractions containing such a block and otherwise bounded factors, with polynomial total coefficient cost, therefore vanish in every fixed finite raw $L^p$ norm, hence also in reflected second norm. Essential suprema would fail by the positive probability of neighborhoods of the identity configuration and the free comparison in §6. One example is $\operatorname{Tr}1_B K_t1_C K_t1_B$. The two times here are smoothing times on one row.

## 2. An upper on the trial energy

There is a fixed $C_1$ with

$$
                    \Pr(\lambda>C_1\beta^{-2/3})=O_A(m^{-A})          \tag{2}
$$

for every $A$. Tile a subcube of $D$ by a full Cartesian array of disjoint $r$-cubes of vertices with $r=\lfloor\beta^{1/3}\rfloor$, using $\lfloor m/r\rfloor$ cubes per side. On each cube take a unit color times the normalized product of first Dirichlet sines, in the coordinate-order tree gauge and zero outside. Its scalar energy is at most $3\pi^2/(r+1)^2$ and its maximum squared amplitude is at most $8/(r+1)^3$. A gauge-fixed link differs from identity by a product of conjugated $1\times a$ rectangles with $1\le a\le r$, at most two. Indeed commute its added unit step through the remaining coordinate runs in the two root paths. Chords add by the triangle inequality, and $\|\rho(q)-I\|\le 2|1-q|$ in either representation. Squaring the two terms in the covariant difference and allowing full Dirichlet boundaries on this trial gives the upper

$$
           C r^{-2}+ C r^{-3}\sum_R |1-U_R|^2
$$

on its Rayleigh quotient, with a common list of at most $6r^3$ relative rectangles, repetitions allowed.

If all trials cost more than a sufficiently large multiple of $\beta^{-2/3}$, some one relative rectangle has mean squared chord $>K r/\beta$ over all cubes, for a prescribed large constant $K$. Therefore the same holds in some layer of cubes normal to its short direction. These $M=\lfloor m/r\rfloor^2$ rectangles have the same one-step crossing, and their straight runs are disjoint. For their squared chords $d_i\le4$, [JP176i (1)](paths176i.md) with power two and step length one gives $E\prod_{i\in I}d_i\le(C r/\beta)^{|I|}$ for every subset. The crossing can be chosen off the temporal seam after reading the short axis as time.

Average the product of $k=\lceil\log^2 m\rceil$ entries over $k$ independently drawn uniform labels, keeping the indicator that all labels are distinct. Its expectation is at most $(Cr/\beta)^k$. On the large-mean event its value is at least $(K r/\beta-4k/M)^k$ by exposing one label at a time, since at most $4k/M$ of the mean is forbidden at any stage. For large $K$ the probability is at most $2^{-k}$. Sum over the polynomially many lists and layers. This proves (2), using no independence of the Wilson cubes.

The only simultaneous-moment input here can also be seen directly from JP176i (2)–(4). With $H=D(x)e^{\beta(x\cdot y-N)}D(y)$ on a single crossing, a straight run $f$, $v=a/\beta$, $z=|f(x)-f(y)|^2/v$, use $q_x(u)=((f(u)-f(x))/\sqrt v)^{\otimes j}$. The kernel $H$ times
$$
 B_j=\sum_{\ell\ge0}\frac{\beta^{-\ell}}{\ell!}
     \sum_I \partial_I q_x(y)\cdot\partial_I q_y(x)
$$
is positive semidefinite by differentiating the two feature vectors of $e^{\beta x\cdot y}$ before multiplication by the half weights, with coefficients frozen. The term with no derivatives is $(-z)^j$. For the rest, $f$ is multilinear in $a$ unit quaternions, so the sum of squared derivatives of order $\ell$ is at most $(4a)^\ell$. In the product rule apply Cauchy with at most $j^\ell$ assignments, then group by the orders on the factors using the multinomial coefficients. Each differentiated factor costs at most $v^{-1}(e^{4ja/\beta}-1)=O_j(1)$, each undifferentiated factor costs $z$. Cauchy on the two lists gives $|B_j-(-z)^j|\le C_j(1+z)^{j-1}$ for $j=2,3$. Products of the $B_j$ on disjoint runs still multiply a **single** $H$ to give a positive semidefinite kernel, by taking the tensor product polynomial. Thus $b=B_2+C'$ satisfies $b\asymp(1+z)^2$ for large fixed $C'$. In the one-crossing expectation, the complement is the nonnegative kernel of the $(n-1)$st power of the positive gauge-projected transfer on the short direction of period $n$. Hence $E[B_{3,i}\prod_{l\ne i}b_l]\ge0$ by the trace of a product of positive operators. Since $B_{3,i}\le-z_i^3/2+C$, we may remove $b_i$ from the expectation at fixed multiplicative cost. Iterate and use $z_i\le Cb_i$. This proves the required moment. Gauge fixing the single temporal step leaves precisely the two-row chord of the straight run, including the rails on restoration.

## 3. A conditional interval estimate at low energy

Put $b=\lceil\beta^8\rceil$, $w=\beta/b^2$ and $U=4C_1\beta^{-2/3}$, increasing $C_1$ if needed. A rectangular box $Q\subset D$ has side lengths between $b$ and $5b$ up to fixed constant rounding. Let $L_Q$ be the principal restriction of $L$ obtained by setting sections to zero outside $Q$, and $\lambda_Q$ its bottom. Only its internal links enter it. Condition on all other links, with the true Wilson conditional law denoted by $P_Q$. For every $0\le a\le U/2$, one has

$$
 P_Q(a\le\lambda_Q\le a+2w)
    \le \delta P_Q(\lambda_Q\le a+2w)+\epsilon_Q,\qquad
 \delta=C_J\beta w\sqrt{b^3\beta\log m}
                  =O_J(\beta^{-1}) .                             \tag{3}
$$

Here $J$ is arbitrary and fixed before $m$ increases. The same nonnegative exterior error works for every such interval and satisfies $E\epsilon_Q=O_J(m^{-J})$ on the ordinary law. A uniform conditional bound on that error is unnecessary. We give the details since the relative factor is essential.

### The variation and the local energy error

At well separated roots inside $Q$, take two edge-disjoint elementary loops in directions $(+1,+2),(-1,-2)$ based at the same root. Write $q$ for the holonomy, $s=\operatorname{Re}q$, $X=\operatorname{Im}q$, $h_q=1-s$. Use the round link metric, and vary the links by a vector field $V$ equal to the sum of the following word fields at the selected roots.
* In the fundamental case use the first single loop and $\nabla h_q/\sqrt{1+\beta |X|^2}$.
* In the adjoint case use both squares, with fields $s\nabla h_q/\sqrt{1+\beta |X|^2}$.

For a square of length $l=4$, transport $f$ to its starting frame by the successive prefixes $P_j$, writing $z_j=\rho(P_j)f(x_j)$, $z_l=\rho(q)z_0$, $y_j=z_{j+1}-z_j$. At each traversal, varying by $\nabla h_q$ inserts $X$ in the starting frame, since the derivative of $-\operatorname{Re}q$ in direction $Bq$ is $B\cdot X$ for imaginary $B$. Inversion of a directed link is an isometry, so this also gives the correct variation for reverse traversals. The derivative of the Rayleigh form on a fixed section along this gradient is

$$
 -2\sum_{j=0}^{l-1}\operatorname{Re}\langle z_j,d\rho(X)z_{j+1}\rangle
   =-2\operatorname{Re}\langle z_0,d\rho(X)(\rho(q)-I)z_0\rangle
       +O\left(|X|\sum_j|y_j|^2\right).                               \tag{4}
$$

Indeed the generator is skew-adjoint, and the omitted terms contain $y_i,y_j$ with $i<j$. The leading term is $2|X|^2 |z_0|^2$ in the fundamental. In the adjoint use $d\rho(X)=2[X]_\times$ and $\rho(q)=I+2s[X]_\times+2[X]_\times^2$. It is $8s|X\times z_0|^2$ before the extra weight $s$. All weighted leading terms are nonnegative, and the total absolute error is at most $C\beta^{-1/2}(f,L_Q f)$ by bounded edge multiplicity.

### Enough roots for every section

Partition $Q$ into tiles of side lengths between $\ell$ and $2\ell$ by merging remainders, where $\ell=\lfloor c_*\beta^{1/3}\rfloor$ for a sufficiently small fixed $c_*>0$. Pack each with disjoint blocks of side seven, and take their centers as roots, so there are $k\ge c\ell^3$ roots per tile. Call a root good if
$$
   |1-q_i|\le C_J/\sqrt\beta\quad(i=1,2),\qquad
   \operatorname{dist}(X_i,\mathbb R X_{3-i})\ge c_J/\sqrt\beta
                         \quad(i=1,2),
$$
declaring zero bad. Constants are chosen after $c_*$. The probability that some tile has fewer than half its roots good is $O_J(m^{-J})$ on the ordinary law.

Indeed leave one link in direction 2 free on the far side of each of the two squares at every root, revealing all other links. No face contains two free links. The $q_i$ are conditionally independent with densities proportional to $e^{\kappa n\cdot q_i}$ on the unit three-sphere with $\kappa\le6\beta$. By [CL193 (2)](laplacian193.md) the chance of failing either distance constraint is at most $C c_J^2$, by conditioning on the other vector and projecting onto the two-plane perpendicular to it in imaginary space. Thus the chance of at least $k/4$ distance failures is bounded by $2^k(C c_J^2)^{k/4}$. For the upper chords, use $|1-q_i|^2=2h_{q_i}$ and [TM138 (1)](tails138.md) with $u=1/4$ on the $2k$ distinct squares. A total of at least $k/4$ upper failures costs at most $2^{2k}\exp(-k C_J^2/32)$. This last estimate is unconditional. Since $\ell^3\asymp\log m$, choose $c_J$ small and $C_J$ large to absorb the tile count and any fixed power of $m$.

At a good root the weighted leading terms in (4) give at least $c'_J|f(x)|^2/\beta$. This is immediate for the fundamental. For the adjoint $s_i\ge1/2$ eventually and the denominators are bounded in terms of $C_J$. The bottom of the sum of the two cross-product squares is at least $|X_1\times X_2|^2/(|X_1|^2+|X_2|^2)$ by the determinant and trace on their span. Use the larger vector as base. This argument works for complex sections by splitting real and imaginary parts.

On the event of sufficient good roots, with $G$ their union, one has
$$
            \|f\|^2\le C_2\sum_{x\in G}|f_x|^2+
                         C_2\ell^2(f,L_Q f).
$$
For $u=|f|$ use the scalar tile variance bound $C\ell^2\sum_{x\sim y}|u(x)-u(y)|^2$ from telescoping each coordinate and averaging the others. Differences of norms are bounded by the covariant differences. On each tile multiply the squared mean by its vertex count and bound by the sum over its good fraction plus the variance, as in CL193 §1. The constant $C_2$ does not depend on the thresholds defining goodness. Choose $c_*$ so $C_2\ell^2U\le1/2$. Every unit section of energy at most $U$ then has derivative in direction $V$ at least
$$
              c''_J/\beta-C\beta^{-1/2}U\ge c'''_J/\beta.            \tag{5}
$$
This applies to the entire bottom eigenspace when $\lambda_Q\le U$. The bottom is Lipschitz in the links by the variational formula. At a differentiability point its derivative equals that of the Rayleigh form on any minimizing unit section, by comparison with that fixed section in both directions. Haar absolute continuity gives differentiability almost everywhere. The absolute derivative is bounded by a constant from (4).

### Charging the score only below the upper threshold

Write the conditional density as proportional to $e^{-S}$ in the internal links, and $Z=\operatorname{div}V-VS$. Each link summand of $Z$ is conditionally centered given all other links by compact Haar integration. It has absolute value $\le C\sqrt\beta$ because the force component has norm $O(\beta^{-1/2})$, its first derivatives are bounded, and the six incident action derivatives cost at most $6\beta$. For the derivative bound use that $X/\sqrt{1+\beta |X|^2}$ has differential norm at most one. Color the internal links by a fixed number of colors with same-color links at distance at least ten. Given the complement of one color its summands are independent centered variables since no plaquette contains two such links and the summands have bounded range. Hoeffding and a union bound yield
$$
      P_Q(|Z|>C_J\sqrt{b^3\beta\log m})\le m^{-J-10}.
$$
Always $|Z|\le C b^3\sqrt\beta$.

Use the ramp $F(x)=\min(2w,(a+2w-x)_+)$ in $E_Q[V F(\lambda_Q)]=-E_Q[F(\lambda_Q) Z]$. The identity for Lipschitz functions follows by smooth approximation or the weak chain rule. At either level-set endpoint the derivative of a Lipschitz function vanishes almost everywhere on that level set, so by (5) an endpoint atom at low energy can occur only in the bad event up to null sets. The left side, with reversed sign, costs at least $c'''_J/\beta$ per unit of interval probability, less $C$ times the conditional probability of the bad tile event. On the right, $0\le F\le2w\,1_{\{\lambda_Q\le a+2w\}}$. Use the score threshold and its tail. This proves (3) with $\epsilon_Q=C_J\beta P_Q(\text{bad tiles in }Q)+O_J(m^{-J-5})$, choosing the original tile failure power with room for the factor $\beta$.

## 4. Few competing boxes at the true bottom

Use an overlapping cover by boxes $Q_i$ as above with a scalar partition $\sum_i\chi_i^2=1$, support in $Q_i$, bounded overlap, and $\sum_i|\chi_i(x)-\chi_i(y)|^2\le C/b^2$ on neighbors. For instance divide each axis into intervals of $b$ to $2b$ vertices, enlarge each by $b$ vertices each way within $D$, take a tent equal to one on the original interval and decreasing linearly to zero in the extension, then normalize the list in Euclidean norm at every point. Take products in the three coordinates. Use a fixed number of colors by the interval indices modulo eight in each coordinate so that same-color boxes are disjoint and no Wilson face contains internal links of two. Put $\lambda_i=\lambda_{Q_i}$. The edge expansion gives
$$
      \left|\sum_i(\chi_i f,L\chi_i f)-(f,Lf)\right|
                         \le C b^{-2}\|f\|^2 .                       \tag{6}
$$
Indeed the discrepancy per edge is $\operatorname{Re}\langle f_x,\rho(U_{xy})f_y\rangle\sum_i|\chi_i(x)-\chi_i(y)|^2$.

Call $Q_i$ low when $\lambda_i\le\lambda+w$. The following event has failure probability $O_A(m^{-A})$ for every fixed $A$.
* $\lambda\le U/4$.
* In each color there are fewer than $k=\lceil\log m\rceil$ low boxes.

For the second assertion consider all deterministic mesh points $a=jw$ in $[0,U/2]$, only a polynomial in $\beta$ in number. At fixed $a$ and color, condition on all links outside that color's internal lists. Their conditional law is a product of the individual $P_{Q_i}$ by the original plaquette interactions. In particular the exterior error in (3) can be taken measurable in this conditioning, as the tile event and the score estimate use only the individual conditional law and the internal links. Put
$$
         p_i=P_{Q_i}(\lambda_i\le a+2w),\qquad
         q_i=P_{Q_i}(a\le\lambda_i\le a+2w).
$$
The conditional probability that no $\lambda_i<a$ and at least $k$ land in $[a,a+2w]$ equals
$$
          \sum_{|I|\ge k}\prod_{i\in I}q_i\prod_{i\notin I}(1-p_i)
                 \le \delta^k+\sum_i\epsilon_{Q_i}.                  \tag{7}
$$
Indeed replace each $q_i$ by $\min(q_i,\delta p_i)$, losing at most $\epsilon_{Q_i}$ since the remaining factors sum to at most one over all subsets. Bound the new expression by $\delta^k$ times a sum of Bernoulli probabilities. Average **after** this calculation and choose $J>A+10$ in (3). The term $\delta^k$ beats every fixed power of $m$ since $\beta\to\infty$. On the first event, pick $a=w\lfloor\lambda/w\rfloor$ after the union bound. All $\lambda_i\ge\lambda$ by zero extension. The low boxes are counted in (7). This proves the assertion using (2).

## 5. Spatial range without a simplicity or spacing assumption

Let $S_*$ be the union of low boxes on this event. It is nonempty by (6) on a minimizing vector since $w\gg b^{-2}$. Every section vanishing on $S_*$ has energy at least $(\lambda+w-Cb^{-2})\|f\|^2$ by (6). For a normalized eigenvector $\psi$ at energy $\zeta\le\lambda+w/4$, set $g_x=\exp(\eta\,\operatorname{dist}(x,S_*))-1$, $\eta=c\sqrt w$. Direct expansion using the eigenvector equation gives
$$
 \frac{w}{2}\|g\psi\|^2
 \le (g\psi,(L-\zeta)g\psi)
 =\sum_{x\sim y}(g_x-g_y)^2\operatorname{Re}\langle\psi_x,\rho(U_{xy})\psi_y\rangle
 \le C\eta^2(1+\|g\psi\|^2),
$$
with the sum over undirected edges. Diagonal boundary terms cancel. Choose $c$ small. For the projection $P$ onto this full low spectral interval, summing over an orthonormal basis gives
$$
        \|1_{\{\operatorname{dist}(\cdot,S_*)\ge R\}}P\|
                           \le C m^{3/2} e^{-c\sqrt w R}             \tag{8}
$$
for $\sqrt w R\ge1$.

Take any sets $B,C$ at distance $d\ge(\log m)^{11}$. The distance-to-$B$ function on each low box ranges over an interval of length at most $C'b$. With only $O(\log m)$ such boxes, some $u$ in $[d/3,2d/3]$ is at distance at least $R+2$ from all these intervals, with $R=c'd/\log m$ for small fixed $c'$. This follows by summing lengths after enlarging each interval by $R+2$. Write $\chi=1_{\{\operatorname{dist}(\cdot,B)\le u\}}$. The commutator $[\chi,L]$ has bounded norm and is supported at both ends in the set of (8), since a crossing edge changes the distance by at most one. Duhamel gives

$$
 \|1_BK_t1_C\|\le \|[\chi,K_t]\|
       \le Ct\left(m^{3/2}e^{-c\sqrt w R}+e^{-tw/8}\right).          \tag{9}
$$

Indeed inside the integral of $K_s[\chi,L]K_{t-s}$, at least one heat segment has time at least $t/2$. On that side use (8) on $P$ and the spectral bound on its complement. The other heat has norm one. At the stated times both terms beat every inverse power since $\sqrt w\asymp\beta^{-15/2}$ and $\beta\asymp\log m$. On the exceptional event the block norm is at most one. This proves (1) uniformly over times and sets. Multiple nearly degenerate wells were allowed throughout.

For a further consequence let $f$ be any possibly link-dependent unit section with $\max_x|f_x|\le C m^{-3/2}$. The $(\log m)^{10}$ neighborhood of $S_*$ has $O((\log m)^{31})$ vertices. Use (8) and the high spectral bound off this neighborhood, and contraction on it. Thus $E\|K_t f\|^2\le C m^{-3}(\log m)^{31}$ uniformly. In particular this operation has vanishing overlap with every such spatially extended input.

## 6. A Wilson comparison and sources

Take open ends and the same geometry, now $\beta_m\ge m^{128}$ as in [MC218](match218.md). In a single coordinate tree gauge on $D$, the same rectangle estimate of §2, now on rectangles of length at most $m$, gives $E\max_e|1-U_e^{\rm tree}|^2\le Cm^4/\beta$ by summation. Thus $\|L-L_{\rm free}\|\le C\max_e|1-U_e^{\rm tree}|$ by the row sums, and $0\le\lambda\le\|L-L_{\rm free}\|$. Duhamel between the two contractions gives $E\|K_{m^2}-e^{-m^2 L_{\rm free}}\|\le Cm^4/\sqrt\beta$ in this gauge. Both free operators act trivially in color. For $B,C$ the first and last quarters in one coordinate the constant spatial projection has block norm $1/4+o(1)$ and the complementary heat norm is at most $e^{-4}$ by the open path spectrum $4\sin^2(\pi/(2m))\ge4/m^2$. Block norms are gauge invariant. This actual fast Wilson control, massless on the MC218 scalar inputs, therefore fails (1). Conversely adding a constant scalar mass to any of these spatial operators leaves $K_t$ unchanged. No implication for the physical energy gap is justified.

[László Erdős and David Hasler](https://arxiv.org/pdf/1101.2139), Eqs. (3.1)–(3.4), Lemma 4.2 and the proof following Proposition 5.2, use an eigenvalue current and a square carrying nonzero current for magnetic fluxes separated from $0$ and $\pi$. Here the four-edge telescoping (4), the force with bounded speed and the density of good roots replace a deterministic flux separation. [Laura Shou, Wei Wang and Shiwen Zhang](https://arxiv.org/pdf/2604.01584), pp. 10 and 14–15, Eqs. (2.10)–(2.11) and (3.2)–(3.3), separate a ball from its exterior by the remaining interaction and sum local quadratic forms with overlap charged. Here the heat commutator places the cut after all candidate boxes have been counted, and the partition in (6) preserves the coefficient of $\lambda$ to additive accuracy $O(b^{-2})$. Neither an independent potential nor a result on infinite-volume localization is imported. Targeted main and open-PR searches for Wilson Wegner, magnetic Laplacian spectral averaging, covariant Laplacian localization and Lifshitz tails returned no matching proof. Compared CL193, [WF193](flow193.md), [DG98](dyadic98.md), JP176i, TM138 and MC218. No priority claim.

**Decision.** On logarithmic running, subtracting the actual spatial bottom still cannot give transport across a positive physical distance by these normalized heat kernels. A weighted diagonal trace can record the locations or multiplicities of the surviving wells. Section 7 treats the unweighted trace separately. A ratio dividing by an individual tiny entry, or a physical-time nonlinear evolution of links before constructing $L$, would require another argument. Test the latter by asking whether (5) and (3) still hold for the evolved links at the original conditional score cost. The three-dimensional volume factor in (3) is essential here. With four-dimensional boxes the estimate at width $w\gg b^{-2}$ loses its small factor. The interacting match remains open.

## 7. Further result on the diagonal trace by level separation

The off-diagonal argument above used no level separation. Here is an additional argument for the diagonal trace. Write $r=2$ in the fundamental and $r=1$ in the adjoint. This denotes the surviving multiplicity. List eigenvalues with complex multiplicity. At the same logarithmic tuning, put $\epsilon=m^{-2}(\log m)^2$. Then
$$
            \Pr(\lambda_{r+1}(L)-\lambda_1(L)\le\epsilon)
                              \le m^{-2+o(1)} .                      \tag{10}
$$
Consequently $E|\operatorname{Tr}K_t-r|^p\le m^{-2+o(1)}$ for every fixed $p>0$. Thus the unrescaled trace after **exact sample-bottom subtraction** has vanishing centered reflected second norm for both representations. Section 8 addresses division by the vanishing centered deviation for open even cubes.

### Cutting far from all low boxes

On the event of §4, partition $D$ into disjoint rectangular boxes of side lengths between $B=\lceil\beta^{14}\rceil$ and $2B$, by a grid of period $B$ with offset in $\{0,\ldots,B-1\}^3$, merging short end intervals with their neighbors. Choose the offset so every internal cut is at distance at least $(\log m)^{10}+2$ from $S_*$. This is possible since each of the $O(\log m)$ low boxes excludes at most $O(b+(\log m)^{10})$ offsets per coordinate, and merging only removes cuts. There are only $B^3$ candidate partitions.

All first $r+1$ orthonormal eigenvectors on the event in (10) have norm $O_A(m^{-A})$ on all endpoints of cut edges by (8) for every fixed $A$. Replace $L$ by the direct sum of its principal restrictions to the partition. This deletes just the off-diagonal entries across cut edges, costing $O_A(m^{-A})$ on the span of those eigenvectors by bounded degree. By the variational principle the first $r+1$ levels of the direct sum are between $\lambda$ and $\lambda+2\epsilon$, since every individual restriction has bottom at least $\lambda$. Either two distinct boxes have bottoms in this interval or one box supplies all $r+1$ levels.

For a fixed candidate partition set $w'=\beta/B^2$ and
$$
   \mu_i=\min(U/2,\ \min_{j\ne i}\lambda_1(L_{Q_j})).
$$
This is exterior to $Q_i$ since the boxes are disjoint. Write $\lambda_i=\lambda_1(L_{Q_i})$. For $d=2\epsilon$ or $2w'$, the same ramp proof as (3) on $[\mu_i-d,\mu_i+d]$ gives
$$
 P(|\lambda_i-\mu_i|\le d)
        \le C_J\beta d\sqrt{B^3\beta\log m}\ P(\lambda_i\le\mu_i+d)
            +O_J(m^{-J}).                                           \tag{11}
$$
The ramp may start below zero, and its upper threshold is below $U$. At most one box has $\lambda_i<\mu_i-d$. Split the right side into such strict winners and near ties, sum and absorb as the coefficient tends to zero in both cases. Thus $\sum_i P(\lambda_i\le\mu_i+d)=O(1)$ and the probability of any near tie at $d=2\epsilon$ is at most $m^{-2+o(1)}$ for $J$ large. Two boxes in the above interval give a near tie since $\lambda\le U/4$. In the other case at least one box satisfies
$$
             \lambda_1(L_Q)\le\mu_Q+w',\qquad
             \lambda_{r+1}(L_Q)-\lambda_1(L_Q)\le 2\epsilon.         \tag{12}
$$

### Restricting a link derivative to more than $r$ states

Fix a partition box $Q$ of $N=O(B^3)$ sites and condition on its exterior. Put $H=L_Q$, $\mu=\mu_Q$. We claim that the conditional probability of (12) is at most
$$
 C_J\epsilon\beta N^2(1+\beta+(w')^{-1})P_Q(\lambda_1(H)\le\mu+2w')
                    +P_Q(\text{bad tiles}).                         \tag{13}
$$
For this box use the bad tiles of §3, with thresholds chosen for a prescribed fixed large power $J$ as in (3). Their unconditional probability is $O_J(m^{-J})$.

For clarity perturb $H$ by a constant Hermitian matrix (real symmetric in the adjoint, using real eigenvectors) of norm at most $\epsilon/10$ to have simple spectrum almost everywhere in the internal links. Such a choice follows by Fubini from Lebesgue absolute continuity of a full-dimensional matrix perturbation and the nonzero discriminant polynomial. This only avoids multiplicity in the calculation. Denote its eigenvalues by $\theta_j$ in increasing order and its unit eigenvectors by $e_j$. The derivatives of the perturbed matrix are those of $H$. Use a cutoff $h=h(\theta_1)$ valued in $[0,1]$, one through $\mu+5w'/4$, zero above $\mu+7w'/4$ and Lipschitz with constant $C/w'$. The original event (12) lies in $\{h=1,\ \theta_{r+1}-\theta_1\le3\epsilon\}$ for large $m$.

Take a single left-invariant unit basis derivative $X$ on a link. Write $H'=XH$ and $H''=X^2H$, of uniformly bounded norm. For $1\le j\le r+1$ put $s_j=\sum_{i\le j}\theta_i$. Along the link flow, $s_j$ is uniformly Lipschitz and $X^2 s_j\le C$ distributionally. Indeed it is the minimum over rank-$j$ orthogonal projections of the trace against the perturbed matrix, with uniformly bounded first and second derivatives before taking the minimum. Subtract a common quadratic in the flow coordinate to obtain a minimum of concave functions. At simple spectrum the second derivative is
$$
 X^2s_j=\sum_{i\le j}\langle e_i,H''e_i\rangle
       -2\sum_{i\le j<l}
                 \frac{|\langle e_l,H'e_i\rangle|^2}{\theta_l-\theta_i}.
$$
Differentiate the eigenvector equation and project on the other eigenvectors. Internal terms cancel in pairs. The singular second-derivative measure is nonpositive by concavity after the quadratic correction.

Write $\langle h,|X^2s_j|\rangle_Q$ for integration of its variation against $h$ times the conditional density. By the upper bound $C$, this is at most $2C E_Q h-\langle h,X^2s_j\rangle_Q$. Integrate once by parts. The absolute log-density derivative is $\le6\beta$, and $|Xh|\le C/w'$ supported where $\lambda_1(H)\le\mu+2w'$. Thus
$$
         \langle h,|X^2s_j|\rangle_Q\le C T,\qquad
 T=(1+\beta+(w')^{-1})P_Q(\lambda_1(H)\le\mu+2w').
$$
These identities can be taken on the one-parameter circles of the link flow, averaged using left invariance, with the continuous Lipschitz tests in the measure pairings. Smooth approximation on the circle proves the integrations by parts. The simple-spectrum formula then bounds the conditional mean of
$h |\langle e_l,H'e_i\rangle|^2/(\theta_l-\theta_i)$ by $C T$ for every $i<l\le r+1$, using $j=i$.

For $d_i=\theta_i-\theta_1=s_i-s_{i-1}-s_1$, $2\le i\le r+1$, integrate the derivative of $\min(d_i,3\epsilon)$ against $h Xd_i$ with the conditional density. The nonnegative left side is $E_Q[h\,1_{d_i\le3\epsilon}|Xd_i|^2]$ since the derivative vanishes almost everywhere on a level set. The other side is bounded by $C\epsilon T$ by the just-proved variation bounds on $X^2d_i$, the cutoff and density derivatives, and boundedness of $Xd_i$. This is the one-dimensional integration by parts of a Lipschitz function against a function of bounded variation.

Let $P$ project onto the first $r+1$ perturbed vectors. On $h=1,\ \theta_{r+1}-\theta_1\le3\epsilon$, the expected squared Hilbert–Schmidt norm of
$$
                 PH'P-(X\theta_1)P
$$
with the event indicator is thus at most $C\epsilon T$, using the off-diagonal and diagonal estimates.

### Compression lower bound in the fundamental

For every single-link derivative the compression $PH'P$ has a unit vector of **zero quadratic form** in this span. Evaluation at one endpoint maps the span to just $r$ color coordinates, so some unit section there vanishes at that endpoint. The differentiated link energy then has zero expectation on it. It follows pointwise that $|X\theta_1|$ is at most the displayed difference norm.

On (12) off the bad tile event the perturbed bottom section has original energy at most $U$ since $\mu\le U/2$. By (5), $V\theta_1\ge c_J/\beta$. Since $\|V\|^2\le CN/\beta$, summing over the $O(N)$ link derivatives gives
$$
         \sum_X|X\theta_1|^2\ge c_J/(\beta N).
$$
Compare with the just-proved upper $C\epsilon NT$ on the event. This proves (13) without requiring any lower bound on a gap inside the first $r+1$ states.

### The lower in the adjoint

In the adjoint $P$ has rank two over the reals. On (12) off the bad tile event, both of its orthonormal perturbed vectors $f,g$ have original Rayleigh quotient at most $U$. This follows from $\mu_Q\le U/2$, the threshold in (12) and the norm of the perturbation. Put $z=f+ig$ and use the **bilinear** dot and cross products on $\mathbb C^3$, retaining the Hermitian norm for absolute values. For each single-link unit basis derivative $Y$, in the basis $f,g$ put $M_Y=P(YH)P-(Y\theta_1)P$. The scalar part cancels exactly in
$$
      z^{\mathsf T}(YH)z=(M_Y)_{11}-(M_Y)_{22}+2i(M_Y)_{12}.
$$
We show
$$
           \sum_Y\|M_Y\|_{\rm HS}^2\ge c_J/(\beta N).               \tag{14}
$$

For either selected square at a good root $x$, write $q=s+X$ and use the prefixes and transported $z_j$ of (4). Insert an arbitrary unit imaginary generator $B$ in the starting frame on all four traversals. This means varying each directed edge by the left generator $P_j^{-1}BP_j$, converted back by the isometry of inversion on a reversed edge. Denote this tangent by $W_B$. It is a sum of four unit link directions, so $|z^{\mathsf T}(W_B H)z|$ is bounded by a constant times the sum of $\|M_Y\|_{\rm HS}$ over the basis derivatives on these links. No derivative of $W_B$ is used. The same telescoping as in (4), now bilinear and with $B$ independent of $X$, gives
$$
\begin{split}
 z^{\mathsf T}(W_B H)z
 &= -4 z_x^{\mathsf T}[B]_\times(\rho(q)-I)z_x
                  +O\left(\sum_{j=0}^3 |z_{j+1}-z_j|^2\right)\\
 &= 8s\,B\cdot\big((z_x\cdot z_x)X-(z_x\cdot X)z_x\big)
     +O\left(|X|^2|z_x|^2+\sum_{j=0}^3 |z_{j+1}-z_j|^2\right).
\end{split}
$$
Indeed $[B]_\times[X]_\times=XB^{\mathsf T}-(B\cdot X)I$, and the remaining rotation term is quadratic in $X$. Use the three real basis generators for $B$.

At a good root the two vectors $u_i=\sqrt\beta X_i$ lie in a fixed compact set of pairs of real, linearly independent vectors by the distance and chord tests. For such a pair, uniformly for $z\in\mathbb C^3$,
$$
       \sum_{i=1}^2 |(z\cdot z)u_i-(z\cdot u_i)z|\ge c_J |z|^2 .
$$
For a unit $z$ simultaneous vanishing would force $z\cdot z=0$, since otherwise both $u_i$ are complex multiples of $z$. It would then force $z$ to be orthogonal to both $u_i$, so a nonzero complex multiple of their real cross product, whose bilinear square cannot vanish. Compactness gives the bound, including the isotropic complex vectors $z\cdot z=0$.

Use $s_i\ge1/2$ and $|X_i|\le C_J/\sqrt\beta$ there. Sum the preceding estimates over good roots and the two squares. Their edges have bounded multiplicity. The tile inequality in §3 gives $\sum_{x\in G}|z_x|^2\ge c>0$, since $\|z\|^2=2$ and the summed energy is at most $2U$. Consequently
$$
 \sum_Y\|M_Y\|_{\rm HS}
      \ge c_J\beta^{-1/2}-C_J\beta^{-1}-CU
      \ge c'_J\beta^{-1/2}.
$$
Cauchy over $O(N)$ basis derivatives proves (14). The compression upper summed over these same derivatives is $C\epsilon NT$ with its event indicator. This proves (13) also in the adjoint with $r=1$. There is always at least one bottom state, so $E|\operatorname{Tr}K_t-1|^p\le m^{-2+o(1)}$ there. In the fundamental the same assertion holds with two by the antiunitary pairing.

### Check of the proposed line test

There is also a projective proof. At a good root use the sum of the two square energies of $z$ as local error. Discard roots where this exceeds $c_0|z_x|^2$ for a sufficiently small fixed $c_0$. The discarded mass is at most $CU/c_0=o(1)$, so some remaining good root has $|z_x|^2\ge c/N$. All values on both squares have norm at least $|z_x|/2$ by path telescoping. For one oriented edge and unit $B$, the exact link form is $-4 z_x^{\mathsf T}[B]_\times\rho(U_{xy})z_y$. Therefore its three basis entries control the complex cross product of the endpoint sections. The Hermitian norm satisfies $|a\times b|^2=|a|^2 |b|^2-|a^* b|^2$ also for complex vectors. The distance between the rank-one Hermitian line projectors in operator norm is $|a\times b|/(|a||b|)$. Sum the distances around either square using the unitary transports. At the good root, for the normalized $v=z_x/|z_x|$, the sum over the two loops of $|v\times\rho(q_i)v|$ is at least $c_J/\sqrt\beta$ by the preceding compactness bound and $v\times(X_i\times v)=(v\cdot v)X_i-(v\cdot X_i)v$. Hence the link compression norms on the two loops sum to at least $c_J |z_x|^2/\sqrt\beta$.

A **single** root here only gives squared cost $c_J/(\beta N^2)$, sufficient if the polynomial $N^2$ in (13) is replaced by $N^3$. To retain (13) literally, sum over **all** retained good roots before the final Cauchy inequality. They have total mass bounded below. The first proof makes this aggregation explicit without a good-amplitude cutoff. Neither proof requires a lower on the unperturbed spacing.

### Integrating the estimates

Average (13) and sum over the partition. Equation (11) with $d=2w'$ bounds the first cost by a fixed polynomial in $\log m$ times $\epsilon$. The bad tiles use the same union bound as before. Sum over the $B^3$ possible partitions and include the §4 failure probability. This proves (10).

Finally the original cover with $b=\lceil\beta^8\rceil$ gives a bound $C(\log m)^{25}$ on the dimension of the low space of (8) except with probability $O_A(m^{-A})$. Restriction to $S_*$ is injective there by (6), and $|S_*|=O(b^3\log m)$. The remaining heat has trace $O(m^3 e^{-tw/4})$. Combine with (10), the bound $3m^3 e^{-t\epsilon}$ for the tail after the first $r$ levels off its event, and the trivial trace bound $3m^3$ on the exceptional event of the original cover. In the fundamental the antiunitary $(z_1,z_2)\mapsto(-\overline{z_2},\overline{z_1})$ at each site commutes with every SU(2) link and squares to $-I$, so the bottom has complex multiplicity at least two. This gives the asserted trace convergence. The adjoint has at least one bottom vector. [Exact finite controls](spatial219p.py) exercise the current, partition, weighted energy and counting identities, the endpoint rank threshold and the curvature sign. An initial partition test used half the correct coefficient. The corrected test retains that value as a failing control. None of these checks certifies the asymptotic arguments.

### Source comparison and verification

[Adrian Dietlein and Alexander Elgart](https://arxiv.org/pdf/1712.03925), 2024 version, pp. 11–12, Lemma 3.1 (3.5)–(3.6), (3.9)–(3.12), differentiate the spectral cluster centered at its mean and use a second derivative bound to control the compression of the perturbation about a scalar when the cluster stays narrow along an interval. In §7 here the compression bound is integrated on a short-gap event using the variation of the ordered eigenvalue sums. There is no persistence hypothesis on the gap through an interval. Targeted main and open-PR searches on Wilson level spacing, low eigenvalue Minami and Wegner cluster produced no matching proof in the returned materials. This is a source comparison after deriving the argument. No theorem from it is assumed. An exact finite check of the bilinear identity is included in the accompanying script. The physical-time gap and a nontrivial total interacting match are open.

### A relative estimate for polynomially bounded readings

One can keep the full exterior $\mathcal O$ of the internal links of $D$ throughout the last argument. Let $E$ be the event of (10) with the stated $r$. For each fixed $A>0$ there is an $\mathcal O$-measurable event $\mathcal B$ of probability $O_A(m^{-A})$ such that
$$
       \Pr(E\mid\mathcal O)\le m^{-2+o(1)}
                              \quad\text{outside }\mathcal B.          \tag{15}
$$
In detail, in (11) condition first on all links outside $Q_i$, then average given $\mathcal O$. The conditional error is the corresponding conditional mean of the original $\epsilon_{Q_i}$, with unconditional first moment $O_J(m^{-J})$. The deterministic bound of one strict winner in the partition is unchanged after conditioning. Absorption thus bounds the sum of the conditional contender probabilities by a constant plus a constant times the sum of these errors, and bounds the narrow near-tie probabilities by $m^{-2+o(1)}$ plus such a sum. The same tower property in (13) adds the conditional probabilities of the bad tiles. The exceptional event from §4 contributes its conditional probability as well. After summing over partitions the total nonnegative remainder has first moment $O_A(m^{-A-4})$ by choosing $J$ and the §4 failure power sufficiently large. Discard where this remainder exceeds $m^{-3}$. This proves (15). It does not assert a uniform estimate for arbitrary frozen exteriors.

For example let $D_t=\operatorname{Tr}K_t-r$, and let $X$ be a reading with $\|X\|_2\le C$ and $|X|\le m^C |D_t|^\gamma$ for fixed $C,\gamma>0$. This includes linear scalings by any fixed power of $m$ with bounded second moment. On $E^c$ the upper $3m^3e^{-t\epsilon}$ for $D_t$ beats every inverse power. On $\mathcal B$ the polynomial cap suffices by choosing $A$ large. Elsewhere conditional Cauchy with (15) gives
$$
                  \|E[X\mid\mathcal O]\|_2\le m^{-1+o(1)}.
$$
The same bound holds after centering. Thus even these scalings pair weakly with every exterior unit test, including a reflected separated copy of bounded second norm. The polynomial cap still matters if the deviation is not known from below.

## 8. Standardizing the actual trace on open even cubes

For **open ends and even $m$**, the missing lower on the deviation follows by a reflection and a deterministic cut. At the same logarithmic couplings and smoothing times as (1),
$$
 \operatorname{Var}(\operatorname{Tr}K_t)=m^{-2+o(1)},\qquad
 \left\| E\left[
   \frac{\operatorname{Tr} K_t-E\operatorname{Tr} K_t}
        {\sqrt{\operatorname{Var}(\operatorname{Tr}K_t)}}
                  \ \middle|\ \mathcal O\right]\right\|_2
                  \le m^{-1+o(1)} .                                \tag{16}
$$
Uniformity in $t$ refers to each deterministic $t$ in the indicated interval. The second assertion includes every exterior unit test, even one chosen to depend on $m$. A positive time separation places the reflected reading on exterior links. The normalized separated return vanishes.

Bisect $D$ across a bond plane into two congruent boxes of axial length $n=m/2$. Ignore the cut edges temporarily and write $L_-,L_+$ for the two open operators. In either half write $\ell$ for its ground eigenvalue. For at least one of the two end faces normal to this axis the principal restriction obtained by setting the section to zero on that face has bottom at most $\ell+C/m^2$. Indeed use $\chi_1(j)=\cos(\pi j/[2(n-1)])$, $\chi_2(j)=\sin(\pi j/[2(n-1)])$ for $0\le j<n$. On a unit minimizing section, (6) gives a sum of the two localized energies at most $\ell+C/m^2$, and the squared norms sum to one. At least one nonzero localized section has that Rayleigh bound, and each vanishes at one end. This argument needs no low-box estimate.

By reflection symmetry each end has probability at least $1/2$ to admit such a section. Use the event for the end facing the cut. Subdivide this event further by the half bottom lying in one of $O(m^2)$ disjoint intervals of length $m^{-2}$ covering $[0,12]$. The spectral range follows by bounded degree. Write $p_j$ for these joint probabilities on the first half. For each bin the event on the other half is its reflection and the probability that **both** occur is at least $p_j^2$.

To see this on the ordinary four-torus, take the bisecting coordinate as time of period $s$. Let $T$ be the unnormalized positive physical transfer and $A$ the marked kernel on the $n-1$ bonds internal to the first half for the bin event. Write $Z=\operatorname{Tr}T^s$ and $X=T^{(s-2n+1)/2} A T^{1/2}$. Then $Z$ times the joint probability is $\|X\|_{\rm HS}^2$ by reflection of the second mark into $A^*$. There is one joining bond. Also $Zp_j=\operatorname{Tr}(X T^{s/2})$ by cyclicity. Hilbert–Schmidt Cauchy proves the inequality at either parity of $s$. On local limits it passes first for continuous functions, then by bounded $L^2$ approximation for these indicators. Independence of the two halves is unnecessary.

Summing the disjoint events and using Cauchy gives probability at least $c/m^2$. Put $\ell_*=\min(\lambda_1(L_-),\lambda_1(L_+))$. Reinserting the crossing edges adds a nonnegative form, so $\lambda\ge\ell_*$. In each of the two restricted spaces there are at least $r$ orthonormal eigenvectors at its bottom, by fundamental pairing or $r=1$ in the adjoint. Their direct sum vanishes on both sides of the cut, so the added form is identically zero there. The variational principle gives
$$
            \lambda_{2r}(L)\le\ell_*+(C+1)m^{-2}.
$$
Consequently $D_t\ge r e^{-C_0(C+1)}$ on this event, where $D_t=\operatorname{Tr}K_t-r$. Thus $E D_t^2\ge c'/m^2$. By §7 the mean is at most $m^{-2+o(1)}$, and the matching second-moment upper follows there too. This proves the variance claim. The uncentered $D_t$ divided by the true standard deviation now has bounded second norm and a polynomial multiplier, so (15) and its consequence prove (16). The argument does not give the variance lower on odd or externally Dirichlet cubes. A forced external penalty breaks the half-box exchange of the two ends.

**Reassessment.** This removes the unknown normalization for the unweighted trace on the stated open cubes. Retire its use as a separated continuum generator with this smoothing and subtraction. A weighted diagonal reading can still encode the random position of a low region. Test a spatially varying smooth weight against the conditional law of its minimizing position, or test link evolution before smoothing. No statement here bounds the physical time generator by the spatial covariant Laplacian.
