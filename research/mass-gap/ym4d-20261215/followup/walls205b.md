# Sparse binary readings on a doubled Wilson circle at the physical coupling

26 December 2026 UTC. Working proof and adverse test on ordinary four-dimensional pure isotropic Wilson SU(2), probability Haar, plaquette cost $\beta(1-\operatorname{Tr} U_p/2)$. Use all sectors, both spatial halves, integrated temporal links and the actual Perron normalization. No empirical input or framework premise. The signs below refer to complete doubly constrained laws.

## 1. Estimate

Take $V=s^3$, $\beta\ge1$, $s,B$ even, $b\ge8$ an integer and $s,B\ge 8b$. Let $Z_t$ denote the ordinary period-$t$ partition with action constants included, $R$ the transfer divided by its own top, $G_t=\log\operatorname{Tr}R^t$ and
$$
         G_B\le D_B=2G_B-G_{2B}=2\log Z_B-\log Z_{2B}\le 2G_B .
$$
Use the walls of [WT74 §1](weight74.md). Partition the four axes into intervals of integer lengths in $[b,2b]$ and repeat the time pattern twice. A wall link has its base on the first or last layer of one of its four intervals. In one period there are at most $32 VB/b$ wall links.

For $r\ge0$ fix the cell diameter
$$
                  h=\frac{c_0 e^{-r}}{\sqrt\beta\, b^{3/2}}
$$
in unit-quaternion chord distance, with $c_0>0$ a sufficiently small absolute constant. Record one cell of this diameter on each wall link by a binary tree. For example intersect $S^3$ with dyadic half-open cubes in four coordinates, keeping positive measure sets, to get at most $C(1+\log(1/h))$ bits per link. Require **the same value** on the two lifts of a recorded bit in the $2B$ circle. Allow any fixed schedule, padding a finished branch with trivial bits. Write $J$ for the total number of scheduled bits in one period.

There are bounded signed increments $a_j$ and correlations $\rho_j$, specified in §2, such that
$$
 \begin{split}
  \left| D_B-2\sum_{j=1}^J\log(1+a_j)\right|
           &\le C \frac{VB}{b^4}e^{-c(1+r)B/b},\\
  D_B&\le \sum_{j=1}^J E_{q_j}\rho_j+C\frac{VB}{b^4}e^{-c(1+r)B/b}.
                                                                    \tag{1}
 \end{split}
$$
This controls all further refinements with an absolute cost per block regardless of the number of further bits. Compared with WT74, the size of the alphabet is set by the sum of mixed variations over a block boundary. The earlier rule approximates a finite-range label pressure at every multiple of the period. Here the two lift comparison is direct and no label pressure at an infinite period is used.

## 2. The exact reading

At step $j$ let $z$ be a prefix of length $j-1$, $W(z)$ the unnormalized $2B$ integral with its repeated constraints, $Y_{j-1}=\sum_z\sqrt{W(z)}$ and $q_j(z)=\sqrt{W(z)}/Y_{j-1}$. Under the conditional law at $z$ let $L,L'$ be indicators for the next bit on the two lifts. They have common probability $p$ by time translation through $B$. Write $v=\operatorname{Cov}(L,L')$, $\rho_j=v/[p(1-p)]$, taking zero for a trivial bit. Define
$$
 d=\sqrt{p^2+v}+\sqrt{(1-p)^2+v}-1,\qquad a_j=E_{q_j} d.
$$
The two radicands are the probabilities of the two equal-bit outcomes. Thus
$$
 Y_0=\sqrt{Z_{2B}},\qquad Y_j/Y_{j-1}=1+a_j,\qquad
      -1\le d\le\sqrt2-1,\quad |d|\le|\rho_j|,\quad 2d\le\rho_j .      \tag{2}
$$
For the absolute bound rationalize each difference from $p$ or $1-p$. For the one-sided bound use the two tangents to the square root. At every finite step the ratio is positive. All sums use **one** ordinary posterior given the repeated constraints. The choices of branches occur inside the square roots. Since $2\log(1+a_j)\le2a_j$, the upper in (1) follows from its first line. Even when $a_j<0$ there is no clipping. If all the links read so far, including the next link, form a forest in the base torus, the cost is zero. Their lifts form a forest too. Vertex Haar gauge transformations make the link list product Haar by elimination from the leaves.

A stronger upper replaces $\rho_j$ by $\rho_j-\rho_j^2/(1+\sqrt 2)^2$ in (1). Indeed Cauchy applied to the two products of $\sqrt p,\sqrt{1-p}$ with the corresponding square roots of the conditional probabilities of agreement gives $1+d\le\sqrt{1+\rho_j}$. Now $2(\sqrt{1+u}-1)=u-u^2/(1+\sqrt{1+u})^2$. The squared term requires two independent copies of the conditional difference at the same prefix.

## 3. Closing every finer scale

An estimate for a **whole block** at once is useful. It avoids a cost per bit in the precision tail. Here is a version of [WT74 §§2–3](weight74.md) and [RL74 §1](relative74.md) for these much larger cells, applied at the full antipodal distance. Regard blocks, with all their internal variables, as sites. Every face touching more than one block has all four link bases on walls. Indeed crossing an interval boundary requires one of the two coordinate steps, leaving the other two bases on the same boundary layers.

For each crossing plaquette expand its log weight about cell representatives into its constant, the four individual changes and a residual. The residual has absolute value at most $6\beta h^2$. To see this add the four deviations one at a time, subtracting the change with the other three links at their representatives. The $i$th difference costs at most $(i-1)\beta h^2$ by multilinearity, norm preservation and the chord bounds. Keep *all* the individual terms, internal actions, and any subsequent restrictions on individual blocks in the product reference. There are $O(b^3)$ crossing plaquettes incident on a block and a bounded number of neighboring blocks. For the total variation influence of block $j$ on the conditional law at $i$ use
$$
 C_{ij}=C_1 b^3\beta h^2\,1_{\{i,j\text{ distinct neighbors}\}},
 \qquad \max_i\sum_j C_{ij}\le q=\tfrac14 e^{-2r}.
$$
Indeed the oscillation of the change of log density is at most this order, so the normalized ratio lies between the exponentials of either sign of that oscillation. Choose $c_0$ small enough. This symmetric bound is unaffected by arbitrary finer restrictions within each block.

Fix a block $A$ and its other lift $A'$. With both copies of all wall cells still imposed, and any earlier refinements, for any positive-probability event $F$ at $A$,
$$
  \left|\log\frac{P(F\mid X_{A'}=x)}{P(F\mid X_{A'}=y)}\right|
            \le C q^d,\qquad d=\operatorname{dist}(A,A')\ge B/(2b).  \tag{3}
$$
The distance is in the graph of distinct neighboring blocks, which can change the time interval by at most one. The two pins $x,y$ are allowed point configurations. Interpolate linearly the crossing residuals involving $A'$ between the two pins, discarding constants. The derivative of $\log P(F)$ is the difference of means of the sum of the changed residuals under the conditioned and unconditioned laws. Condition both laws first on $X_A$. Given two values at $A$, the remaining one-block specifications have influence matrix bounded by $C$ at every interpolation parameter.

For completeness, redraw one uniformly chosen free block at a time by maximal coupling, starting with the two conditional Gibbs laws. Marginals are preserved. When block $i$ is chosen its new disagreement probability is at most $\sum_j C_{ij}d_j$, with $d_j$ the previous disagreements and $d_A=1$, by changing the other blocks one at a time. Iteration bounds the limiting upper disagreements by $\sum_{l\ge0} C^l 1_A$. Indeed on $N$ free blocks the iteration matrix $(1-1/N)I+C_{\rm free}/N$ has row sums below one. This is the finite comparison principle of the type in Rebeschini and van Handel [Corollary 2.6 and §3.1](https://arxiv.org/pdf/1308.4117#page=8). The changed residuals touch only neighbors of $A'$, at distance at least $d-1$ from $A$. Their change of means costs at most $C b^3\beta h^2$ times the sum of disagreements on those neighbors, bounded using the column sums by $Cq\sum_{l\ge d-1}q^l$. Average over the two pins at $A$ and integrate. This proves (3) without a loss depending on $P(F)$.

Now refine, one block at a time, to any finer finite alphabet for its entire wall list. In a fixed parent record, let $p_a$ be the probability of child $a$ at $A$. By (3), the joint probability of $a$ at both lifts lies between $e^{\pm Cq^d}p_a^2$, by mixing point conditionals. Therefore the sum of square roots of these probabilities lies between $e^{\pm Cq^d/2}$, regardless of alphabet size. This bound survives averaging with the parent law. The log cost of refining all $O(VB/b^4)$ blocks is bounded **absolutely per block**, including when other blocks have already been refined. This does not assert absolute summability of the individual binary splits inside a block.

In the point limit the $2B$ density of wall links evaluated at repeated values is the square of the $B$ density. Indeed the interiors integrate block by block, with all crossing weights fixed and repeated. Both lifts of each Haar cell mass enter the unnormalized $2B$ weights. At fixed finite size the two wall densities are continuous and positive on compact products. Uniform continuity gives $Y_{\infty}=Z_B$ by refinement. The preceding bound holds uniformly before taking this point limit and proves (1).

## 4. Opposite signs on equally weighted Wilson parents

A positive transfer does not give $\rho_j\ge0$ at every partial display. Here we allow readings on the entire spacetime link set. Let $D$ be a small geodesic ball about identity in the unit quaternions. Require every link to lie in $D$. In a second record require every time link on both closing seams ($B-1,2B-1$) to lie in $iD$ instead, with $i$ a unit imaginary quaternion. These are repeated constraints of positive measure on the actual Wilson law. They can be cells in a single tree. Split the spatial link at one position on slices zero and $B$ by the sign of its $j$ coordinate, where $j$ is orthogonal to $i$.

Use a gauge transformation equal to $i$ on the second half of the time slices and one on the first. The first twisted seam becomes $D$ and the second becomes $-D$. Flip all time links on the second seam by the center $-1$, which preserves each plaquette. This takes the second record to the first, preserving action and Haar while reversing the sign at the second reading. The parent weights are equal and both split probabilities are $1/2$ by conjugation. Thus the two covariances are opposites.

For all radii outside a countable set the first covariance is strictly positive. On the restricted row space let $K$ be the symmetric step with spatial halves and temporal integration restricted to $D$. Inversion preserves $D$, so this step is self-adjoint. It is injective for the stated radii. Before multiplication by spatial halves and restriction to $D$ on the spatial links it is product convolution with the kernel $e^{\beta x\cdot y}$ composed with averaging the vertex gauge actions independently over $D$. The factors commute by simultaneous gauge invariance. The convolution is injective by the exponential series, positivity of the quadratic form and polynomial density. The vertex average is injective by the compact group irreducible decomposition. On each spin representation the central probability density of the ball gives a scalar, its normalized character integral. This is real analytic in the radius on $(0,\pi)$ by polar integration and tends to one at zero. Exclude the countably many possible zeros over all spins. Finally extend an input on the restricted rows by zero. Output before spatial restriction is real analytic by the exponential kernel on a compact product. Vanishing on the open product of balls would force vanishing everywhere by connectedness, proving injectivity there too. The spatial halves are strictly positive and invertible at finite size.

For $f$ multiplication by the split sign, $\operatorname{Tr}(f K^B f K^B)=\|K^{B/2}fK^{B/2}\|_{HS}^2>0$ by dense range and even $B$. Thus $v$ is strictly positive in the first parent and negative in the second. The two growth factors have average $(\sqrt{1+4v}+\sqrt{1-4v})/2<1$. This tests general spacetime prefixes, with no assertion of a negative mean over **all** parents or of the same example on the sparse schedule alone.

## 5. Price, scale and decisive question

With $m$ the inverse spacing take $\beta\asymp\log m$, $s=mL$ and $B\sim C_*m\log L$ even. For instance take $b=\lceil m\log(2m)\rceil$ and $r=R\log(2m)$ for a sufficiently large fixed $R$. Then $J\le C_R VB/m$ and the error per spatial site is at most $C B b^{-4} e^{-c' R B/m}$. The finite alphabets can be fixed at each cutoff, independently of $L$. First send $L$ to infinity at each fixed sufficiently large cutoff. A sufficient estimate on unbounded sizes at every such cutoff, for some common $\gamma>0$, is
$$
               \frac1V\sum_{j=1}^J E_{q_j}\rho_j
                 \le e^{-\gamma B/m+o(B/m)} .                       \tag{4}
$$
Choose $R$ with $c'R>\gamma$. Alternatively bound the signed sum of $2a_j$ in (2) by the same right side after division by $V$. These tests have no growing derivative order, no continuation in coupling and no positive-part requirement on the individual increments. They preserve the common period on every comparison. Using the elementary spatial seam bound of [CR203](critic203.md) and [FR62 (5)–(6)](force62.md) would give a physical edge of at least $\min(\gamma,1/C_*)$ on the admitted jointly ergodic phases with the stated reflection and exterior premises. This controls all fixed local overlaps and would pass by density and fixed-delay matching to the total centered completion, hence apply after every wait. Raw static extensions and an unproved total match remain distinct issues.

On the massless Wilson power diagonal with $\log L\sim(\log m)^2$ and $\beta\le m^5$ of [TA200 (5)](thermal200.md) under its chart and pressure inputs, the same choices give $D_B/V\gtrsim B^{-3}$ from $G_B-G_{2B}$. The tail error above is $o(B^{-3})$ and $J\le C_R VB/m$ still holds. Thus (4) and the $2a_j$ upper both fail there for every fixed physical exponent. This is a different limit from logarithmic running. For a comparison with independent sign chains of step ratio $e^{-E/m}$, reveal one sign per spatial site at a single time. Then $\rho=2x/(1+x^2)$ with $x=e^{-EB/m}$, and the remaining antipodal signs become independent given that row. The signed test passes at every fixed $E>0$. On a grid of physical energies in $(0,1)$ the same test is at least order $m/B$ per site if $1\ll B/m\ll V$. Neither comparison identifies a Wilson phase.

**Independent repetitions.** Randomize the bit index uniformly. Sample its prefix with law $q_j$ and, conditional on this same prefix, make two independent completions with $L'=1$ and $L'=0$ respectively. Their difference of $L$ values is bounded by one and has mean $\rho_j$. Return zero on trivial branches. For absolute tolerance $\epsilon$ on (4)'s left side and failure probability $\zeta$, $\lceil (J/V)^2/(\epsilon^2\zeta)\rceil$ independent batches suffice by Chebyshev. The cost per batch can be prohibitive. Propose the prefix by product Haar on one copy, with probability equal to the product of its cell masses. The remaining factor in $\sqrt W$ is $\sqrt{z_*}$ with $z_*$ the conditional Haar mean of the Wilson weight on both constrained lifts. Since $e^{-24\beta VB}\le z_*\le1$, the square-root coin of [FR62 §4](force62.md) uses at most $e^{12\beta VB}$ weight tests in expectation per proposal, with at least $e^{-12\beta VB}$ acceptance. Each conditional completion by constrained Haar rejection costs at most $e^{24\beta VB}$ weight tests in expectation. This counts exact restricted Haar draws as primitives. Independence across the two completions does not permit resampling the prefix.

**Decision.** Attack the signed conditional correlations in (4) while adding walls, particularly the first bits that close cycles of a gauge forest. The proved tail permits stopping at coarse precision. It gives no upper on the earlier increments. The adverse sign in §4 forbids assuming pointwise positivity. [Finite diagnostics](walls205b.py) test the repeated weights, telescope, covariance normalization, tail and twisted sign. Independent verification is open.
