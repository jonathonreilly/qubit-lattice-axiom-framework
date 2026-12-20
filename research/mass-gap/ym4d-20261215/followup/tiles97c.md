# LC97c. Restrict every local box on every row of the Wilson transfer

20 December 2026 UTC. Working argument using [CP97c (1)–(2)](capture97c.md), including its [TW97b](improved97b.md) inputs, and the padded Schatten estimate [TD30 (1)–(2)](tensor30.md). Same-family reading only. No independent verification or empirical premise.

Use CP97c notation throughout. Ordinary isotropic four-dimensional pure SU(2) Wilson tori, Haar probability, large $\beta$, spatial side $s$, $V=s^3\ge\beta$, $K=\lfloor c_0\beta^{1/3}\rfloor$. Let $R$ be the full positive transfer divided by its Perron value. The result below applies to every normalized low-energy vector regardless of its overlap with a selected packet.

Fix an integer $m\ge2$ with $2(m+1)\le s$. For any spatial cube $D$ of $m$ consecutive vertices per axis, use only its internal spatial links, faces and temporal chords. A row passes on $D$ if a path of these links in temporal gauge, with at most $K$ steps, has scaled action at most $C' m^3$ and ends with spatial action before scaling at most $C' m^3/K^4$. Use half spatial weights at both ends, with a single full weight for length zero. No boundary condition is imposed on the path outside $D$. These are compact finite tests invariant under vertex gauges, spatial translations and coordinate reflections. For $C'$ sufficiently large and fixed, write $Q_D$ for the indicator of failure, $Q=1_{\bigcup_D\{Q_D=1\}}$, $P=1-Q$, and
$$
 u=m^3 K/\beta,\quad \eta=\sqrt V e^{-u},\quad
 F=PRP,\quad \widehat R=F/\|F\|.
$$
The restricted transfer uses this same test at **every** step. Each witness may depend on its own cube. Compatibility of witnesses across neighboring cubes is not asserted.

## 1. A local operator bound, including multiple bad boxes

For every cube, and then for all its translates together,
$$
              \|Q_D R^K\|\le e^{-u},\qquad \|Q R^K\|\le\eta.          \tag{1}
$$
Moreover, with $w=m+1$ and $r$ the largest dyadic integer at most $s/w$, use the grid of cubes with first vertex $(1,1,1)+2w i$, $i\in\{0,\ldots,r/2-1\}^3$. For any nonempty subset $J$ of this grid, the first bound holds for $\prod_{D\in J} Q_D$ with $u$ replaced by $|J|u$.

Here is the replication proof. Let $Q_*$ be the **full-row** bad event from CP97c, and let $Z_n=\operatorname{Tr}R^n$. In the ordinary period $2K l$ circle mark each specified bad cube at times $0,2K,\ldots,2K(l-1)$. For $A$ the product of the row indicators, its joint probability is
$$
       \operatorname{Tr}[(R^K A R^K)^l]/Z_{2Kl}.                       \tag{2}
$$
The same event, including the whole time list, is used in each spatial comparison. No independence across time or boxes is assumed.

Read axis one as transfer time. Group all insertions in each occupied strip $[2wi,2wi+w]$ into a single insertion. Since $w\le s/r<2w$, every such strip can be padded on the right by $s/r-w$, including across the wrap. By TD30 each strip contributes the $1/r$ power of a normalized probability of a word with $r$ repeated, possibly reflected strips, followed by a gap of length $s-rw$. This follows by Schatten Hölder on all padded strips and remaining gaps, followed by the dyadic norm bound for each strip. A maximum over orientations suffices. Interior support prevents seam coincidences. Repeat on axes two and three on each resulting probability, keeping the earlier repetitions. Each terminal word is an array of $r^3$ reflected copies of one original cube column, one bad cube per cell at **every** marked time. The total exponent is $|J|/r^3$, since each of the three groupings contributes $1/r$ and each original occupied grid site labels one terminal term. A single translated cube can always be put in the first grid cell.

At each marked time the replicated cubes are disjoint and $(rm)^3\ge V/64$. If the full row passed CP97c, restrict its single witness, with the same final time, to these cubes. The sums of the two nonnegative costs cannot exceed the corresponding full costs $CV,CV/K^4$. At most $2CV/(C'm^3)$ cubes can fail either bound. Taking $C'>128C$ contradicts simultaneous failure. Hence every terminal probability is at most (2) for $A=Q_*$. This proves
$$
 \frac{\operatorname{Tr}[(R^K A R^K)^l]}{Z_{2Kl}}
 \le \left(\frac{\operatorname{Tr}[(R^K Q_* R^K)^l]}{Z_{2Kl}}
      \right)^{|J|/r^3}.
$$
At **fixed** cutoff and spatial volume take $l$th roots and send $l\to\infty$. The normalized denominator has root limit one. These positive trace-class powers recover $\|A R^K\|^2$ and $\|Q_* R^K\|^2$, respectively. CP97c (1) and $V/r^3\ge m^3$ give the joint bound. The union in (1) follows by adding squared norms. This passage to the norm is what protects a rare slow eigenvector which might have little weight under the vacuum.

## 2. The slowest level and all bounded physical bands

Suppose $\eta<1$. Then $F$ is nonzero, compact, and has a simple top on the retained set by strict kernel positivity there. Write $r_i$ and $f_i$ for the eigenvalues of $R$ and $F$ in decreasing order with multiplicities, starting at $r_0=1$. For $r_i>0$,
$$
       r_i(1-\eta^2 r_i^{-2K})\le f_i\le r_i.                       \tag{3}
$$
Indeed $F$ has the same positive eigenvalues as $R^{1/2} P R^{1/2}$. On the whole spectral subspace $[r_i,1]$ of $R$, inversion of $R^K$ on that subspace bounds the restricted norm of $Q$ by $\eta r_i^{-K}$. Apply min-max using $R^{1/2}$ on this subspace. Thus the cost does not grow with its dimension. Division by $f_0\in[1-\eta^2,1]$ gives the corresponding normalized bounds.

In the joint limit $a\downarrow0$, $L=as\to\infty$, keep $\beta\le V$ and choose $m$ as the smallest integer at least two with
$$
                  m^3 K/\beta\ge 10\log s+\sqrt a K .               \tag{4}
$$
This gives $m=o(s)$ since $\beta/K=O(s^2)$ and $\sqrt a\beta=o(V)$. No relation between a time period and $\beta$ is needed for (3). For every fixed finite physical energy $E$, $\eta^2 e^{2aEK}=o(a)$ as $a>1/s$ eventually. Thus on every band $-\log r_i\le aE$ the two ordered normalized energies differ by $o(1)$ in physical units, uniformly in $i$. Conversely $f_i/f_0\ge e^{-aE}$ implies $r_i\ge(1-\eta^2)e^{-aE}$, so use the bound with $E+1$. In particular
$$
 \liminf\frac{-\log r_1}{a}=\liminf\frac{-\log(f_1/f_0)}{a}
$$
including infinity. This controls the worst normalized correlation after arbitrary waits, since the supremum at increment $j$ is $r_1^j$ on the full vacuum complement and $(f_1/f_0)^j$ on the restricted one. At fixed cutoff the supremum is already attained by a first eigenstate at every finite wait. No claim about closeness of two individually evolved and renormalized signals at diverging waits follows.

There is also a uniform comparison of actual kernels in operator norm at fixed physical time. For $j\ge1$,
$$
 \|R^j-\widehat R^j\|
    \le (j+1)\eta^{\min(j/K,1)}+j\eta^2.                            \tag{5}
$$
Before normalization the pointwise difference is nonnegative and bounded by $\sum_{i=0}^j R^i Q R^{j-i}$ by counting visits. Kernel order gives norm order by testing absolute values of functions on both sides. Log convexity of $\|R^iQv\|$ in integer $i$ by the spectral theorem gives $\|R^iQ\|\le\eta^{\min(i/K,1)}$. Factor each visit through $Q^2=Q$. The last term uses $1-f_0^j\le j\eta^2$. For $aj\to T>0$ the right side vanishes under (4). If $j<K$, the exponent from $\sqrt a K$ alone gives $e^{-j\sqrt a}$, and if $j\ge K$ use $j=O(s)$.

## 3. The heat and the normalized exchange on the restricted paths

Assume $\eta<1$ as in §2. For the additional size conditions $V,B\ge C_1\beta$ of CP97c (2), $B$ even, the one-time version of the spatial replication gives
$$
 \Pr_B(Q_D)\le e^{-u},\qquad
 c_B:=\frac{\operatorname{Tr} F^B}{Z_B}
       =\Pr_B(\text{every row passes every cube})
       \ge 1-BV e^{-u}.                                               \tag{6}
$$
Use just one marked time in the three spatial directions, this time with the original period $B$ and CP97c (2) instead of the norm limit. The last union does not require independence. The swap affinity $p$ for the two ordinary independent $B$ circles and its counterpart $p_m$ for two independently retained full circles obey
$$
             \frac{p_m}{p}=\frac{c_{2B}}{c_B^2},\qquad
 \log c_B\le \log\operatorname{Tr}\widehat R^B-\log Z_B\le-B\log(1-\eta^2).        \tag{7}
$$
The first equality follows from $p=Z_{2B}/Z_B^2$ and the same formula with $F$. It works because the restriction is identical on every row, including after gluing. For the second, the exact difference is $\log c_B-B\log f_0$, so use (3) at the top. Normalizing by $f_0$ can increase the log heat above the original.

At $aB\sim C_*\log L$ one has $B=o(s)$, so under (4) the log heat error is $o(1)$ and $p_m/p=1+o(1)$ even for exponentially small $p$. An exact retained circle costs $1/c_B$ ordinary draws in expectation assuming exact generators and membership tests. The swap still needs independently normalized histories and the true restricted integrated kernels. The estimate for $p$ alone would give an additive error for $1-p$. For an upper $1-p_m=O(e^{-g aB})$ instead use $(f_1/f_0)^B\le(1-p_m)/p_m$ and then (3). This gives the full physical lower edge at least $g-o(1)$ at the regulators with **no** restriction on $g>0$ from the additive error. Only the bound on the restricted defect is hypothetical.

A hidden independent slow bit on which the tests impose no restriction passes the spatial capture perfectly. Its energy $L^{-2}$ still defeats the small-defect estimate, while the nonzero massless Bose cube fails even the log heat test. By contrast a fixed positive-energy bit passes the defect test at the corresponding rate. These are controls of the implication, without the Wilson dynamics. They forbid concluding anything about decay merely from local smoothability. A change of nearly degenerate Perron vectors is also possible without a gap bound. Equation (5) compares bounded insertions between the same row vectors, without constructing matching or a vacuum.

**Decision.** Keep the actual restriction on **all** cubes in the transfer. The next estimate is a bound on the signed change under the seam interpolation [CM97c (2a)](common97c.md) for this restricted law. At zero seam $P T_0 P$ still has rank one, so the integral identity remains exact. Keep all local restrictions on both histories. Test a proposed cancellation at fixed physical aspect on the whole remaining interval. The witnesses in different boxes cannot simply be joined, and resampling unconstrained cubes would change the normalization. [Finite controls](tiles97c.py) and [output](TILES97C.txt) check the grid, the spectral and visit bounds, and the effect of renormalizing the largest eigenvalue.
