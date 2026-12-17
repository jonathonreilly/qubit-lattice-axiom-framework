# PS53. The factor two survives common transfer powers

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lead53. Fresh same-family reader powercrit53 supplied the four-coordinate simplification and fixed-width extension. Exploratory argument with an exact finite test. No empirical input or independent verification.

[AS53 §4](angular53.md) left open whether the loss of a factor two could be repaired by using powers of **one** transfer. For the statistics of [AS53 (1)–(5)](angular53.md),
$$
             -\log(1-D)\le E_P[-\log d_z]\le2\Delta
$$
by Jensen and (5). **No constant below two works in general**, even with common integer powers of one strictly positive, positive definite, reversible transfer with a nonnegative crossing factorization. The radial costs $R,B_0$ can tend to zero. This is an obstruction to sharpening the upper bound on the Wilson cost by those properties alone. It does not decide [AS53 (6)](angular53.md).

## 1. A transfer with exact powers

Take $b$ coordinates each with $M$ symbols, uniform probability, $1\le d<b$, $r=d/b$. Each step $T$ retains a uniformly chosen $d$-subset and redraws the other coordinates independently. Each fixed-subset transition is an orthogonal projection, with kernel $M^d$ times the indicator of matching on that subset. Splitting by the common assignment gives a sum of outer products of nonnegative vectors. We first allow zero entries, then perturb.

Put $K_i=T^i$, $j=2s$, $k=1$. A tensor with centered factors on exactly $h$ sites and constants elsewhere has eigenvalue
$$
 t_h=\binom{d}{h}/\binom{b}{h},
 \quad t_0=1,\quad t_1=r,\quad
 t_h\le r\left((d-1)/(b-1)\right)^{h-1}\quad (h\ge2).
$$
Thus the attenuation of higher degrees is stronger than for independent retention. For fixed $b,d$ take $M=\lceil s r^{-2s}\rceil$ and send $s\to\infty$. With $F(x,y)$ the number of matching coordinates,
$$
 \begin{split}
 K_i(x,y)&=1+t_1^i(M F(x,y)-b)+E_i(x,y),\\
 |E_i(x,y)|&\le U_i=\sum_{h=2}^d\binom bh (M-1)^h t_h^i,\\
 Z_i&=K_i(x,x)=1+b(M-1)r^i+U_i .
 \end{split}
$$
Indeed the centered coordinate kernel is $M{\bf1}_{x_\ell=y_\ell}-1$. For $i=2s-a$ at every fixed nonnegative integer $a$, $U_i\to0$ since $t_h<r^h$ for $h\ge2$ with $t_h>0$. Hence $Z_i\sim bs r^{-a}$ and
$$
 \left|K_i/Z_i-F/b\right|\le\epsilon_i
   :=\frac{|1-b r^i|+2U_i}{Z_i}\longrightarrow0.                     \tag{1}
$$
All normalized kernels here take values in $[0,1]$. Write $z_0=e^{-\Delta}=Z_j/Z_{j-2}\to r^2$. The stationary and thermal row marginals coincide. Under the stationary one-step law $F(x,l)=d$ except with probability at most $b/M$. The radial likelihood $u=K_{j-1}(x,l)/Z_j$ therefore converges to one in squared mean by (1) and boundedness for fixed $r$. This gives $R\to0$ and $B_0\le R\to0$.

## 2. Independent posterior centers

Under the reference law $\nu$ draw $x$ uniformly, then its two neighbors $l,r'$ using independent retained sets $I,J$ and redraws. Draw a second center $x'$ independently conditional on $l,r'$ with fresh posterior assignments. Since the tilt depends only on the neighbors, AS53 (1) gives
$$
 z_0(1-D)=E_\nu\left[\frac{K_{j-2}(l,r')}{Z_{j-2}}
                        \left(\frac{K_j(x,x')}{Z_j}\right)^2\right].          \tag{2}
$$
Use of the same center twice would make the square identically one. Let $C=|I\cap J|$. Except for an event of probability at most $b/M$, the matching positions of the two neighbors are exactly $I\cap J$. The same bound applies to the posterior assignments for $x'$ because their marginal with the two neighbors is identical.

Given the neighbors and no accidental neighbor matches in a draw, both incoming sets contain all matching positions. Off them they choose uniformly disjoint sets of size $u_0=d-C$ each on $N=b-C$ positions. Indeed any two assignments with intersection equal to the matching positions have the same likelihood, by the uniform redraws. All unassigned letters in the center are fresh uniform letters. Conditional on $I,J$, use an ideal second assignment of this description on the complement of $I\cap J$. Couple to the actual posterior by using it whenever the first assignment has no accidental matches and the second succeeds as well. On a failure use a fresh ideal assignment. Its conditional distribution remains uniform because the successful second draw is uniform for each good pair of neighbors. Extra center matches outside shared assignments cost at most another $b/M$ by uniform redraw, while opposite assignments on a mismatched position cannot agree.

Thus for $X$ the number of extra positions retaining the same side in both assignments,
$$
 \left|z_0(1-D)-E\left[\frac Cb\left(\frac{C+X}b\right)^2\right]\right|
       \le\epsilon_{j-2}+2\epsilon_j+3b/M.                            \tag{3}
$$
The expectation uses
$$
 \Pr(C=c)=\frac{\binom dc\binom{b-d}{d-c}}{\binom bd},\qquad
 E[X\mid C]=\frac{2u_0^2}{N},\qquad
 E[X(X-1)\mid C]=\frac{2u_0^2((u_0-1)^2+u_0^2)}{N(N-1)}.
$$
The last formula counts ordered same-side and opposite-side pairs and means zero for $N=1$.

**Finite witness.** For $b=4,d=2$, the surviving weights after multiplying probabilities by $C/(br^2)$ are $2/3,1/3$ for $C=1,2$. The corresponding conditional mean squares of $(C+X)/b$ are $5/24,1/4$. This gives $1-D\to2/9<1/4$. Already at $s=128$, $M=128\cdot4^{128}$, the [exact rational check](powers53.py) gives
$$
 z_0(1-D)\le 1/18+\epsilon_{254}+2\epsilon_{256}+12/M
           <3/50<1/16<z_0^2 .
$$
In particular $-\log(1-D)>\Delta$ with an allowed width $k\le j/64$. At each fixed finite witness replace $T$ by $(1-2\eta)T+\eta\Pi+\eta\,{\rm Id}$ for sufficiently small $\eta>0$, where $\Pi$ is the uniform redraw. This gives strict positivity of entries and spectrum with the same factorization property. All limits used to obtain strict comparisons persist by continuity. For any neighbor pair of zero probability the contribution to (2) is bounded by the reference probability of that pair, tending to zero. No lower bound on the perturbation uniform in dimension is needed.

## 3. Sharpness and replication

After $s\to\infty$ take $b\to\infty$ with fixed rational $r=d/b$. The hypergeometric fraction $C/b$ concentrates at $r^2$ by variance $O(1/b)$. The conditional formulas give variance $O(b)$ for $X$ and
$$
 (C+X)/b\ \longrightarrow\
 r^2+\frac{2(r-r^2)^2}{1-r^2}=r^2\frac{3-r}{1+r}
$$
in probability. All fractions are bounded. Equations (2)–(3) show that $1-D$ tends to the square of this number. Since $z_0\to r^2$, sending $r\downarrow0$ last gives $-\log(1-D)/\Delta\to2$. Strict perturbations can be chosen separately at each finite stage. Independent entire experiments multiply $1-D$ and add $\Delta$, so replication leaves the ratio unchanged.

The same conclusion holds with **any fixed** $k\ge1$, using $i=j-2k$ in (1)–(2). Each incoming retained set is now an intersection of $k$ independent $d$-subsets. Its fraction tends to $v=r^k$ and the common fraction to $v^2$ by nonpositive pair covariances since $t_2\le r^2$. The two posterior retained sizes have the same marginal concentration by resampling. For fixed $b$ the accidental matches still cost at most $3b/M$. Conditional on the four sizes and both intersections equaling the neighbor match set, the two ordered pairs of remaining assignments are independently uniform given the neighbors. In each side the match count is hypergeometric given the first assignment, with variance at most $b$ and mean the product of its two remaining sizes divided by the remaining length. This proves the same limit with $r$ replaced by $v$, including $z_0\to v^2$. One can keep $r=1/2$ and send $k\to\infty$ last.

[Output](POWERS53.txt) · [prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round53.md). This sequence varies the alphabet with the period. It has no four-dimensional locality or Wilson group assumption, and no claim of embeddability in a continuous Markov semigroup or uniform initial heat. The proof uses the same time powers as the finite Wilson test. Next use a Wilson-specific constraint on the common columns or bound their actual variation from below in (6). Even a sharp upper estimate alone does not give that lower bound.
