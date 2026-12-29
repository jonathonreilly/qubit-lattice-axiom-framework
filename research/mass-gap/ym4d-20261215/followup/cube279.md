# HC279. A sharp endpoint obstruction from many labels per vertex

29 December 2026 UTC. Same-family working proof with [exact controls](cube279.py). Use the positive half-kernel notation of [RP278](reciprocal278.md) and [CE278 §2](split278.md). No Wilson locality is imposed.

## 1. The threshold

For each fixed $k\ge2$ and every $b>1/k$, the ratio $Z^{b/2}F_b$ is unbounded over strictly positive finite half factors, even on equal arcs at arbitrarily large periods. For $b>1/(k-1/2)$ it can diverge with $Z\to1$, polynomial initial log heat and diverging physical gap. In particular this defeats the proposed endpoint power one at every such depth, despite [EP279](endpoint279.md) for bits.

Let $4k\mid j$, $a=j/(2k)$ and use $k$ arcs between displays. For a symmetric positive half factor $K$ of norm one put $R=K^2$, $H=K^j$, $A=K^{j/k}$, $L=K^{2j-j/k}$, $g_i^2=(K^{2j})_{ii}$ and $Z=\sum g_i^2$. Set $C_{il}=A_{il}L_{il}/(g_i g_l)$, $E=C^k$. As in EP279, the true endpoint law is $H_{il}^2/Z$, the fresh law $g_i E_{il} g_l/Z$. Consequently
$$
 Z^{b/2} F_b=\frac1Z\sum_{i,l} H_{il}^{2+b} E_{il}^{-b}.              \tag{1}
$$

Take the $2^j$ vertices of the $j$-dimensional binary cube with $N=2^{j^2}$ labels per vertex. Use $\epsilon=N^{1-k}$, uniform averaging $J_n$ on $n$ points, and let $P$ be simple random walk on the cube with probability $\epsilon$ of replacing the step by a uniform vertex. Set
$$
 K=\tfrac12(I+P\otimes J_N),\qquad
 K^r=2^{-r}I+\left[\left((I+P)/2\right)^r-2^{-r}I\right]\otimes J_N.
$$
The identity follows by splitting off the zero-mean label subspace. The factor is symmetric, strictly positive entrywise, positive semidefinite and stochastic. Translations and label permutations make $g$ constant, so $C$ is symmetric stochastic by $AL=K^{2j}$. In particular $g^2\ge2^{-2j}$.

Fix antipodal vertices and any pair $i,l$ of their labels. The prescribed walk flipping coordinates in order gives
$$
 H_{il}\ge (4j)^{-j}/N .
$$
All off-diagonal entries of $A,L$ are at most $1/N$, hence those of $C$ are at most $2^{2j}/N^2$. Across vertex distances greater than $j/k$, a uniform replacement is necessary in $A$, so there $C$ is at most $j2^{2j}\epsilon/N^2$. For any path contributing to $E_{il}$ there are two options.

* A jump longer than $j/k$ occurs. At a specified position its total contribution is bounded by the last entry bound, since the kernel before it has unit row sums and the kernel after it has unit column sums.
* Otherwise every one of the $k$ jumps must change vertex to cover distance $j$. Bound all $k$ entries off the diagonal and count at most $(2^jN)^{k-1}$ internal labels.

Thus, writing $D=kj2^{2j}+2^{(3k-1)j}$,
$$
 E_{il}\le D N^{-k-1},\qquad
 Z^{b/2}F_b\ge
 \frac{N^{kb}}{Z (4j)^{j(2+b)}D^b}.                                  \tag{2}
$$
The last inequality uses just $N^2$ endpoint pairs. Since $Z\le2^jN$, this diverges for $kb>1$. The upper exponent range in RP278 (1) is therefore sharp even after conditioning on the endpoints. The same construction allows unequal lengths with $2a_i$ positive integers summing to $j$. Use $2a_i$ as the long-jump threshold on edge $i$ and $C_1\cdots C_k$ in place of $C^k$. The proof works for alternating rows and displays when $K$ is symmetric, as every arc then uses the corresponding power of $K$.

## 2. Vanishing excess at a fixed physical period

Choose $1<p<kb/(1+b/2)$ and $t^j=N^{-p}$. Start with the half factor $1\oplus\sqrt t K$ and keep **only** the same antipodal pairs in (1). On that block the factors of $t$ cancel from every $C_i$, and $H$ acquires the multiplier $t^{j/2}$. Now $Z'=1+N^{-p}Z\to1$, while the indicated contribution is at least
$$
 \frac{N^{kb-p(1+b/2)}}{Z'(4j)^{j(2+b)}D^b}\ \longrightarrow\ \infty. \tag{3}
$$
For $b=1$ use $p=5/4$ at every $k\ge2$. The zero crossing entries of the preliminary direct sum are never divided by in (3). At each finite $j$ add a sufficiently small positive multiple of the all-ones matrix to the half factor and renormalize its norm. All selected denominators are positive at zero perturbation. By continuity one can keep at least half of (3), change the heat by at most $1/j$, and bound the second eigenvalue of the squared normalized factor by $2t$. This gives strictly positive examples. At $j/m\to A_0\in(0,\infty)$ the initial log heat is at most $\log(1+2^j N)=O(j^2)$ by dimension and the physical gap is at least $m(-\log(2t))\to\infty$.

Rectangular factors are possible throughout. Multiply the final half factor on the right by the coisometry duplicating each display column with coefficient $1/\sqrt2$. At a duplicated leg each arc acquires $1/\sqrt2$ and $g$ does too. The two terms in a sum over a duplicated interior mark restore the original product. The endpoint density ratios and (1) are unchanged.

These bounds also hold for mixtures over the indicated $k$-arc schedules before inversion. The same antipodal entries have the same upper for every schedule, and the finite perturbation may meet all those inequalities up to a common constant. For $1/(2k-1)<b\le1/k$ apply (3) at $2b$. Then $F_b\to1$ by RP278, but $F_{2b}\to\infty$, so the variance diverges.

One can even take $k=j/4$ and $b=1$, $p=k/2$ as $j\to\infty$. The proof of (3) used the explicit $D$ with $\log D=O(j^2)$ here. The exponent of $N$ is $k/4$, so the endpoint contribution grows at least as $\exp(c j^3)$ for an absolute $c>0$ eventually. For every fixed $\theta>0$, the perturbed heat satisfies $Z_{\theta j}-1\le 2^jN(2t)^{\theta j}\to0$ by the second eigenvalue bound. Earlier heat tending to one at every fixed fraction therefore does not restore the power-one estimate at this growing depth.

Independent products multiply both sides of the comparison at deterministic schedules. Appending an independent near-static bit of ratio $e^{-1/m^2}$ with arbitrarily small stationary mass multiplies the heat by $2-o(1)$. By RP278 (3) its factor in $Z^{b/2}F_b$ is at least $1/Z_{\rm bit}$, so it cannot repair the divergence. For a fixed $b>1/(2k)$ the first family gives unbounded **normalized** second moment $Z^b F_{2b}$. For $2b>1/(k-1/2)$ the second family even gives unbounded unnormalized second moment. Repetition of independent trials divides the variance by the trial count. No sampling lower bound for other estimators follows.

**Decision.** Retain the guaranteed power $1/(2k)$ for the second moment or change the sampling law. The example does not exclude a stronger estimate using specific Wilson geometry. No heat upper on isotropic four-dimensional Wilson SU(2), interacting match, simple vacuum or physical edge is established. The mechanism uses the many choices of a shared vertex label in each conditional transition. See the source comparison for path multiplication in [CR279](critic279.md) and the endpoint searches in EP279.

