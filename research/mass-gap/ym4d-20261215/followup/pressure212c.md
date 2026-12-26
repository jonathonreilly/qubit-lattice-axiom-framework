# PR212c. Exact pressure rate on ordinary Wilson circles at fixed spatial cutoff

26 December 2026 UTC. Working mathematical argument. This supplies an **upper** to accompany [TP212c (1)](tensor212c.md). We remain on the isotropic four-dimensional SU(2) Wilson model there, on a spatial torus of side $s\ge4$, $\beta>0$, full time links, invariant gradients in the unit round metric. The constants in this note may depend on $s,\beta$. The proof does not interchange this fixed-side result with the spatial limit.

## 1. Result and physical scope

Use $Q_b^{\rm st},Q_N^{\rm per}$ of TP212c, with **unscaled** gradient. Let $\gamma_b,\lambda_N$ be their first nonconstant invariant gradient levels. Then
$$
 \begin{split}
  &0<\gamma=\inf_{b\ge1}\gamma_b,\qquad
  0\le\gamma_b-\gamma\le C/b,\qquad
                  |\lambda_N-\gamma|\le C/N,\\
  &p(t)=\lim_{N\to\infty}\frac{\log Q_N^{\rm per}(t)}N
       =\lim_{b\to\infty}\frac{\log Q_b^{\rm st}(t)}b,\qquad t>0,\\
  &\lim_{t\to\infty}-t^{-1}\log p(t)=\gamma,\qquad
   \lim_{N\to\infty}\frac{\log\log Q_N^{\rm per}(\tau\log N)}{\log N}
                    =1-\tau\gamma\qquad(\tau>0).
                                                                    \tag{1}
 \end{split}
$$
The finite-size bounds concern sufficiently large lengths. In fact for each $\epsilon>0$ there are positive $c_\epsilon,C_\epsilon$ and $N_\epsilon$ so that **simultaneously** for $N\ge N_\epsilon,\ t\ge1$,
$$
 c_\epsilon e^{-(\gamma+\epsilon)t}
 \le N^{-1}\log Q_N^{\rm per}(t)
 \le C_\epsilon e^{-(\gamma-\epsilon)t}.                             \tag{2}
$$

Thus [TP212c (4)](tensor212c.md) at $\tau=C_*m^2/(14\beta)$ is exactly the stationary cylinder gradient requirement $\gamma\ge14\beta(1-\delta)/(C_*m^2)$, where $m$ is inverse spacing. By TP212c (2), $\gamma\le14\beta\sinh^2(E_1/2)$ with $E_1$ the first excited negative log ratio of the physical normalized transfer. A single isolated slow state forces the pressure exponent up, even with negligible overlap with every chosen mark. The rate is strictly positive here only at each fixed side and coupling. The dependence of its lower bound on them is the missing physical estimate.

## 2. Upper comparison by cutting a sparse sequence of rows

Write $\pi$ for the true stationary row law, $p_n$ for the normalized physical transition density at lag $n$ relative to $\pi$. All kernels here include the spatial half weights, temporal integration, ground-state factors and actual Perron divisor. The law is strictly positive and smooth at fixed parameters. In every fixed finite derivative norm
$$
                       p_n=1+O_r(\kappa^n),\qquad 0<\kappa<1.      \tag{3}
$$
For example use the strict one-step minorization for the middle $n-2$ steps, differentiating only the first and last smooth kernels. This is a fixed-parameter input. Its rate and prefactors are **not** assumed to satisfy any physical bound.

Fix a sufficiently large integer $d$ depending on (3). Arrange $M\ge2$ disjoint core intervals of lengths $L_i\ge2d$ bonds on the circle, each followed by exactly $d$ joining bonds. Thus $N=\sum_i(L_i+d)$. A core contains both end rows. A gap contains the $d$ sets of temporal links and the $d-1$ interior spatial rows. Use the product source law of independent stationary cores and independent Haar for all gap links. On it use the product gradient with weight one in cores and fixed weight $K\ge1$ in gaps, projected onto simultaneous gauge invariants. If $H_d(Kt)$ is the **unrestricted** heat trace of the unweighted Haar gradient on one gap at time $Kt$, we claim
$$
 Q_N^{\rm per}((1+C M/N)t)
       \le H_d(Kt)^M\prod_{i=1}^M Q_{L_i}^{\rm st}(t).              \tag{4}
$$
Here and below constants may also use $d,K$. They do not depend on the core lengths, $N,M,t$. The mechanism is a change of variables whose derivative differs appreciably from the identity near the cuts. We charge the sum of these errors, not a determinant over all cuts.

### A finite-dimensional transport used at each step

For two smooth positive probability densities $r_0,r_1$ against Haar on a fixed product of link spheres, take the mean-zero solution of $\Delta u=r_0-r_1$ and flow for $0\le v\le1$ by $\nabla u/[(1-v)r_0+v r_1]$, with $\Delta=\operatorname{div}\nabla$. The continuity equation gives the required pushforward. This is the volume-form argument of [Jürgen Moser](https://web.ma.utexas.edu/users/dafr/M392C-2018-MorseTheory/Readings/Moser.pdf), pp. 286–287, 292–293, (10)–(12). The mean-zero choice makes the map equivariant under every isometry carrying the input and output densities and their parameters along. We need only compact, connected products with the product metric.

We spell out the uniformity used below. On a fixed product with positive lower bounds and uniformly bounded derivatives to sufficiently high order, the map and its inverse have bounded derivatives through order two, including smooth parameters with these bounds. A change of size $\delta$ in the densities in these high norms gives $O(\delta)$ change of the map in $C^1$. A parameter occurring with derivatives $O(\delta)$ gives corresponding $O(\delta)$ derivatives of the map. Indeed the inverse Laplacian on mean-zero functions is bounded from any integer Sobolev space of order $k$ to order $k+2$ by its eigenfunction expansion. Take $k$ above the finite-dimensional embedding threshold for four derivatives and also apply the estimate to parameter derivatives. Use the positive denominator and integrate the flow and its differentiated equations on $[0,1]$, applying Gronwall also to differences. In particular equal densities give identity. These constants will only be used on **fixed-size** products.

### The retained rows

Subdivide each core at rows with successive distances in $[d,2d]$, possible by dividing by $d$ and distributing the remainder. Include both endpoints. Number these retained rows in cyclic order starting with the first row of a core. Represent both their source and their target by sequential transports from the same independent $\pi$ rows.

* In the source, start each core with the identity, and inside use the density multiplier $p_h(a,y)$ against $\pi(dy)$ given the preceding row $a$ at distance $h$.
* In the target start with multiplier $p_N(y,y)/\operatorname{Tr}P^N$. Subsequently with first row $z$ and distance $l$ left back to it, use
$$
                         p_h(a,y)p_l(y,z)/p_{h+l}(a,z).            \tag{5}
$$
This includes the steps across gaps. The last retained row is $d$ bonds from the first. Multiplication and the Markov property prove the formulas, including normalization.

Use orthonormal left-translation frames to compare derivatives at different points. Group the coordinates at each retained row as one block. For large fixed $d$, (3) and the finite transport bounds make the derivative with respect to the **preceding** row have norm at most $q<1/2$ in both lists. The target's extra derivative with respect to $z$ is at most $C\kappa^l$. The step maps, as functions of seed and parameters, differ by $O(\kappa^l)$ in $C^1$ except at the starts of cores where $O(1)$ suffices. The first-row comparison is bounded too. Statements in frames follow also for differences evaluated at different inputs by the uniform second derivative bound. The closing column cannot be discarded.

Let $R$ be a nonnegative matrix of deterministic bounds on block derivative norms. Call its maximum row and column sums its two bounds, and the sum of all entries its total. The following estimates use matrix products of such bounds. The derivative of each list has both bounds $O(1)$, and the difference of the derivatives has both bounds $O(1)$ and total $O(M)$. To see this:

1. The displacement from the two lists on common seeds has a vector of uniform bounds with sum $O(M)$. Iterate the preceding-row inequality with coefficient $q$, adding $O(1)$ at the starts and $O(\kappa^l)$ elsewhere. The $l$ decrease by at least $d$ per step.
2. Write the differentiated recurrence as $(I-S)D=U+B$, where $S$ is a one-step subdiagonal of norm bounds $q$, $U$ a bounded diagonal of seed derivatives and $B$ the first-column derivative through the first row, of total $O(1)$ by (5). The first row itself is in $U$. The inverse is bounded entrywise in block norms by a geometric lower triangle. Both bounds of $D$ follow. The inverse **source** differential also has both bounds since there $B=0$ and the diagonal inverses are bounded.
3. Subtract the recurrences. The differences in $S,U$ have total $O(M)$ by step 1 and the $C^1$ bounds. The first-column term has bounded total. Multiplication to the left by a matrix of bounded column sums and to the right by one of bounded row sums preserves the total estimate. This proves the assertion. In particular composing target with inverse source gives identity plus a derivative error of total $O(M)$ and both bounds $O(1)$.

### The other links and the trace

Conditional on these rows, each core subinterval has the same fixed finite Wilson bridge prescription in the two laws. For each allowed length use the finite transport above from Haar on its remaining links to this prescription, with the two rows as parameters. All these densities are smooth, positive and uniformly bounded away from zero on compact sets at these fixed parameters. Use the same seeds, first undoing the source bridges and then creating the target ones. The joint lift which keeps the endpoints has bounded derivative and inverse derivative in both matrix bounds, because each bridge uses only its endpoints and its own variables and each row meets at most two bridges. Its derivative changes by a matrix of total $O(M)$ when the retained rows move as in step 1 with the same interior seeds, by bounded second derivatives. Equivalently, if $F$ is this lift and $T$ the retained-row map extended by identity on seeds, differentiate $FTF^{-1}$ and use $DF(Tx)-DF(x)$ and $DT-I$ separately. Finally fill each gap by the length-$d$ bridge from its Haar seed. This last step changes only $O(M)$ blocks, with bounded row and column sums. All transports are equivariant for the full product of vertex gauge groups since the prescribed laws transform under the endpoint and interior actions by isometries. The resulting map pushes the product source onto the actual periodic law.

Let $D$ now denote its differential, $W$ the diagonal source weight matrix on links. The matrix $DW^{1/2}-I$ has block bounds with total $O(M)$ and both bounds $O(1)$, since the factor $\sqrt K$ changes only gap columns. One may split blocks back into individual links at a cost bounded in terms of $s,d$. For a target covector $v$ this implies
$$
          |W^{1/2}D^*v|^2\le |v|^2+\sum_e c_e |v_e|^2,\qquad
             c_e\ge0,\quad \sum_e c_e\le C M                      \tag{6}
$$
with deterministic coefficients. Indeed bound the linear term by row plus column sums using $2xy\le x^2+y^2$, and the squared error by the maximal column sum times the weighted sum with row sums, by Cauchy. Average all time translates of the construction. For any given link the average coefficient is at most $C M/N$. Translation of a test function itself is unnecessary. Each map preserves norms on pullback and the invariant spaces.

For the first $n$ periodic invariant eigenfunctions, the source sum of the first $n$ levels is bounded above by their summed source energies after any one pullback. Average and use (6). Thus it is at most $1+C M/N$ times the periodic initial sum. Equivalently one may average the energy of each eigenfunction and use scalar Jensen twice with $x\mapsto e^{-tx}$. The initial sums imply the heat comparison by positive-part integration as in TP212c §1. Finally average the source heat over the gauge group. The twisted traces on cores are nonnegative by the positive scalar kernel. Bound each gap twisted trace above in absolute value by $H_d(Kt)$, then the remaining integrals factor over disjoint core vertex sets. This proves (4). Projecting the cores separately *before* the joint projection could miss charged contributions.

## 3. Rates and existence of pressure

Choose $3K>\gamma_1$, since a nonconstant Haar gap seed costs at least $3K$. In the source, the subspace constant on gaps has invariant first level $\min_i\gamma_{L_i}$ and the orthogonal complement costs at least $3K$. The sequence $\gamma_b$ is nonincreasing by extending a test unchanged to a longer stationary path. Take $M=\lfloor N/(L+d)\rfloor$ and distribute the remainder by adding one step to that many cores. At fixed $L$ this is possible for all sufficiently large $N$. From (4), taking $t\to\infty$ gives
$$
                \liminf_N\lambda_N\ge\gamma_{L+1}/(1+C/(L+d)).
$$
Conversely any fixed stationary block test, placed on a long circle, converges in both norm and form by the one missing kernel in (3). Hence $\limsup_N\lambda_N\le\gamma$. The first lower for just one fixed $L$ gives $\gamma>0$, and then $\gamma_{L+1}\le(1+C/(L+d))\gamma$. For the periodic lower at rate $O(1/N)$ take just two cores of lengths differing by at most one, with two fixed gaps. For the upper place a stationary minimizer of length $\lfloor N/2\rfloor$ on the circle. Its density ratio differs from one by $O(\kappa^{N/2})$ by (3), uniformly even for that growing test. Use the variance infimum over constants and the same gradient squares. This proves the first line of (1).

Write $P^\pm(t)$ for the upper and lower limiting specific log heats on circles and $S^\pm(t)$ for the corresponding stationary limits. For any fixed $a>1$, first choose the gap in TP212c (1) large enough for $\sigma\le a$, independently of the core length. For (4) keep its own $d$ fixed, taking $L$ large enough for $1+C/(L+d)<a$. First take $N\to\infty$ at fixed $L$ with the placements above. The excess cores of length $L+1$ have asymptotically zero fraction. Then let $L\to\infty$. We get
$$
           P^+(at)\le S^-(t)\le S^+(t)\le P^-(t/a).
$$
The gap heat cost in (4) is divided by $L+d$. One fixed sufficiently large $L$ makes $P^+$ finite at every positive time by (4) at reduced time. It is convex by passing the convexity inequality to limsups and thus continuous there. Let $a\downarrow1$ to get existence and equality.

For (2) fix $L$ large, use (4) at time reduced by a factor $1+C/(L+d)$ and bound each fixed heat log by a constant times the exponential from its first level. Choose $L$ to make the resulting rate at least $\gamma-\epsilon$. On the other side take a fixed block with $\gamma_b$ sufficiently close to $\gamma$, then choose the joining distance for $\sigma\gamma_b<\gamma+\epsilon$. Apply TP212c (1) retaining the constant and one excitation per block. This gives (2) and proves (1) even when the exponent of the log heat is negative.

For example at a threshold $k\gamma<u<(k+1)\gamma$, integer $k\ge0$, the periodic invariant count through $u$ is $\Theta(N^k)$. For the upper choose $L$ so that $(1+C/(L+d))u<u'<(k+1)\gamma$ and $3K>u'$ (choose $K$ before $L$). A positive fraction of as many source levels as counted periodic levels must lie below $u'$ by the initial sum comparison. At most $k$ cores can be excited and the gaps must be constant. For the lower, if $k>0$ fix $b,g$ with $k\sigma\gamma_b<u$ and apply the Gram comparison of TP212c to the $\binom{M}{k}$ exact $k$-subset products. A positive fraction of this many periodic levels lie below $u$ by the mean bound. At equality there need not be a universal prescription. In the independent Haar extension $\beta=0$ the first level is 12, since each active link costs at least 3 and invariant support has no leaf, with spatial plaquettes attaining 12. Disjoint plaquette products give order $N^k$ through $12k$. In the single massive periodic Gaussian of TP212c, only the zero frequency attains the minimum and the count through $k\gamma$ for $k\ge1$ is of order $N^{k-1}$.

**Decision.** Retire the idea that a fixed-side artificial pressure test avoids the worst stationary gradient gap. It measures it exactly. The cutoff-dependent constants in (3) and in the finite bridge maps can deteriorate severely. The massless frequencies in TP212c pass fixed-side positivity and fail the uniform lower. Pursue either the signed local bound of [LK212c](link212c.md) or the physical pair heat of [HT212c](heat212c.md), with the same calibration and match. [Checks](pressure212c.py) test a smooth circle recurrence with its closing density, removing that density, the derivative cost and Gaussian levels. These are finite diagnostics only. Same-family work, no independent or formal verification.
