# PA207. A parity constraint with simultaneous Poisson observations

26 December 2026 UTC. Working control for [PC207 §3](poisson207.md). The complete count lists have small information across every spatial cut in this example. Their **parallel** conditional covariance integral across long spatial distances exceeds the corresponding area bound by a growing factor. The transfer is strictly positive on a constrained alphabet. It has the exact count factorization, but its spatial constraint is nonlocal. This is an obstruction to using the cut information alone, outside the Wilson model.

## 1. Transfer and spatial information

Take $\beta=1$, $B=4$, even $n\to\infty$, $M=\lceil12\log n\rceil$, side $s=nM$, $N=3s^3$, $R=s/4$. Use the $s^2$ parallel first-axis lines independently. On each line a row consists of $n$ signs $x_i$ satisfying $\prod_i x_i=1$, each sign copied onto $M$ consecutive edges. The other two edge directions may carry fixed labels. With counting measure on the allowed rows put
$$
                T(x,z)=\exp\left(M\sum_{i=1}^n(x_i z_i-1)\right).
$$
It has strictly positive entries and is positive definite by restriction from the product of the corresponding two-state kernels. Use the normalized periodic transfer law at period four. At each of two antipodal crossings use exactly the eight Poisson rates of PC207 on each copy with framed values $(x_i e_1,z_i e_1)$ in unit-quaternion notation. No vertex gauge integration is imposed in this example. The product Poisson expectation with means two of the two factors $\prod l_j^{n_j}$ is $e^{x_i z_i}$ per copy. Including $e^{-1/2}$ on both sides gives $T=FF^*$ as in PC207. All single-mark intensities are in $[1/2,9/2]$.

For every spatial split of the first-axis edges, the two groups of full display lists, including **both** time cuts, have mutual information at most
$$
                         2 B\log 2\ \times
      \#\{\text{successive edge pairs split on the lines}\}.             \tag{1}
$$
On a line whose sites are split, let $r$ be the number of sign blocks meeting both sets. Remove the parity constraint at every time. Under that reference the $n$ complete sign histories are independent with the same law. The probability that all $B$ parities are even is at least $2^{-B}$. Indeed expand the product of the $B$ even-parity indicators. Each nonconstant term after extracting $2^{-B}$ is the $n$th power of a real sign moment and $n$ is even. The actual law is the reference conditioned on this event. Its entropy relative to the product reference is at most $B\log2$, hence also its mutual information across any split of whole histories. For the split histories $Z$ shared by both groups and the two remaining disjoint lists $X,Y$, the information is
$$
 I((X,Z);(Y,Z))=H(Z)+I(X;Y\mid Z)\le rB\log2+I(X;Y,Z) .
$$
Each shared sign block costs a spatial boundary, and a split line has at least one boundary. The displays are independent channels on the two sides given those histories. Data processing and independence of lines give (1). A contiguous spatial partition thus has the usual area price.

Write $\mathcal D_{uv}$ for the two full arrays of marks observed up to common respective times $u,v$ as in PC207. With $D_i,D'_j$ denoting those same bounded local factors, now indexed by **copy and type**, the claim is
$$
 \int_0^1\!\int_0^1 \sum_{\operatorname{dist}(i,j)\ge R}
 E\big[\operatorname{Cov}(D_i,D'_j\mid\mathcal D_{uv})^2\big]\,du\,dv
                  \ \ge\ c s^2\log n .                              \tag{2}
$$
Use torus distance between first-axis edge midpoints. Here $\log(1+\beta)BN/R=O(s^2)$, even with any fixed additional power of $\beta$. The issue is which conditional quantities are summed. A display order that finishes one spatial box before moving on need not incur (2).

## 2. Static calculation

First use a uniform even sign vector constant around the temporal circle. The two variable types on one copy now have factors $5/4\pm x_i$ and intensities $9/2,1/2$ or their reversal. The other six types are independent of the sign. Conditional on the signs all observations are independent. It suffices to keep the plus type in both factors being tested, with **all** marks still used in the conditioning. A single line suffices since the other lines are independent.

Under the prior of independent fair signs before enforcing parity, write $m_i$ for the posterior mean of sign $i$. These means are independent across $i$. Combining the observations on its copies and both cuts gives two total counts $N_+,N_-$ with means $9t,t$ or their reversal, $t=M(u+v)/2$. Counts by copy and arrival times add no sign information once these totals are known. Thus
$$
 m_i=\tanh((N_+-N_-)\log3),\qquad
 g(t)=E_{\rm ind}(1-m_i^2),\qquad w(t)=E_{\rm ind}(1-m_i^2)^2 .
$$
Relative to the law with two independent counts of equal means $3t,3t$, the mixture density is $e^{-4t}\cosh((N_+-N_-)\log3)$. For $K=N_+-N_-$ under this equal-means law,
$$
 g(t)=e^{-4t}E\,\operatorname{sech}(K\log3),\qquad
 w(t)=e^{-4t}E\,\operatorname{sech}^3(K\log3)\ge g(t)/3 .              \tag{3}
$$
Indeed by Cauchy, $\Pr(K=j)\le\Pr(K=0)$ for any $j$ since the count laws agree. The sum of $\operatorname{sech}(j\log3)$ over all integers is at most $1+4\sum_{j\ge1}3^{-j}=3$. The term at zero alone in $w$ proves the bound.

Since $e^{-10t}\le g(t)\le e^{-4t}$ by the no-mark event and (3), continuity gives $g(t_n)=1/n$ at $\log(n)/10\le t_n\le\log(n)/4$. The function is nonincreasing by conditioning the sign on a growing Poisson history. No new mark over a time $h$ has probability $e^{-10h}$ independent of the hidden sign. Thus
$$
                    e^{-1}/n\le g(t)\le1/n
              \quad(t_n\le t\le t_n+1/10).
$$

The display density under even parity relative to the independent-sign law is $a=1+\prod_i m_i$. The conditional sign law is the independent posterior conditioned on parity. For different signs $i,j$, put $b=\prod_{k\ne i,j}m_k$. The posterior means are $(m_i+b m_j)/a,(m_j+b m_i)/a$ and the product mean is $(m_i m_j+b)/a$. Subtraction gives
$$
 \operatorname{Cov}(x_i,x_j\mid\mathcal D_{uv})
             =\frac{b(1-m_i^2)(1-m_j^2)}{a^2}.
$$
All finite histories have $a>0$. Weighting its square by $a$, using $a\le2$ and independence before parity, gives
$$
 E_{\rm even}\big[\operatorname{Cov}(x_i,x_j\mid\mathcal D_{uv})^2\big]
               \ge\frac{w(t)^2(1-g(t))^{n-2}}8
               \ge c/n^2                                             \tag{4}
$$
throughout the displayed interval. This is also the covariance cost for any two plus factors on the corresponding copies.

There are at least $c n^2$ ordered pairs of blocks whose circular index separation lies between $n/3$ and $n/2$. For large $n$ every pair of copies from these blocks has spatial separation at least $R$. The interval of (4) lies inside $0\le t\le M/2$. Its area in the $u,v$ square equals $4M^{-2}\int_{t_n}^{t_n+1/10} t\,dt\gtrsim M^{-2}\log n$. Multiplying by $M^2$ copy pairs per block pair proves a lower bound $c\log n$ on one line. The same computation without parity gives zero for every distinct-block covariance.

## 3. Positive transfer and scope

Under the actual line transfer, the static paths have total unnormalized weight $2^{n-1}$ and are equiprobable. Given the first row, summing over the other rows with the last return weight bounded by one costs at most $(1+e^{-2M})^{3n}$, by dropping parity along the three transitions. Thus the line law differs from the static law in total variation by $O(n e^{-2M})$. This holds also after adjoining the full conditional displays.

For bounded $X,Y$ the functional $E[\operatorname{Cov}(X,Y\mid Z)^2]$ changes by at most $C\|P-Q\|_{\rm TV}$ under changes of their joint law with $Z$, for a constant depending only on the bounds. Indeed the integral under $P_Z$ of the total variation distances between posteriors is at most twice the joint distance by inserting the law with marginal $P_Z$ and conditional kernel from $Q$. Covariance and its square are Lipschitz in each posterior on these bounded variables. Changing the outside marginal costs at most the same order. Applying this per tested pair costs $O((nM)^2 n e^{-2M})=o(1)$ in the integrated lower on one line. Independence across lines now proves (2).

In OpenAI's [Arithmetic tensor geometry, lines 7104–7141](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7104-L7141) differences of successive abelian words retain the common endpoint relation. For binary signs the changes $x_i=b_i b_{i+1}$ along a closed line of independent signs $b_i$ are uniform subject to precisely one parity. Formula (4) computes the remaining effect under bounded positive partial observations. A spatial information estimate of the form (1) alone cannot bound the parallel distant sum by the proposed area cost. It does not rule out a different order, a logarithmic loss or use of further Wilson input. [Finite checks](parity207.py) test the normalized transfer, posterior weights, equality-count estimate and loss of the signal on erasing parity.

## 4. Logarithmic periods

The extra logarithm in (2) can persist when $B\sim C\log s$ for **any fixed** $C>0$. Put $B=2\lceil C\log n/2\rceil$, $s=BnM$, $N=3s^3$, $R=s/4$. On each line use $B$ independent groups with the same even-parity transfer as before, now at period $B$. Order the sign blocks along the line by bit number first, group second and copy last. Each group extends around the whole line. The static comparison on each group loses at most $(1+e^{-2M})^{(B-1)n}-1=O(Bn e^{-2M})$ in total variation. Its cost after summing over the $O((nM)^2)$ pairs in that group still vanishes. Groups are independent even after conditioning on their respective lists. Within each group, all the block pairs counted in §2 have physical separation at least $s/3-M\ge R$ eventually. Thus the parallel sum is at least $c s^2 B\log n$.

For the cut bound, each unconstrained product reference has probability at least $\tfrac12(1+e^{-2M})^{-(B-1)n}\ge1/4$ of being static with even parity, by the same count of return paths. Consequently the entropy price on whole histories is at most $\log4$ per group. If $q$ adjacent pairs are split on one line with $q>0$, at most $q$ sign blocks are shared, each costing at most $B\log2$. The cut information there is at most $B\log4+qB\log2\le3qB\log2$. At $q=0$ it vanishes. The transfers vary with the side, and this extension also uses the nonlocal constraint.
