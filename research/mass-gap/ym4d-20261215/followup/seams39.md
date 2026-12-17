# DS39. The logarithmic variance of the dyadic packet noise

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, seams39 with lead39 and seamaudit39. Working derivation for the auxiliary noise of [PA37](pairs37.md). The calculation is deterministic apart from elementary Gaussian integrations. An application to the Wilson reading requires a separate error estimate.

## Normalization

Use the side-$m=2^K$ spatial cells of [MC35 §4](matching35.md) with the [W11](signed11.md) monotone tree. Set bits from high to low, in axis order $1,2,3$ within each bit, using either sign in axis 1. Both 12-faces and bump coordinates retain their geometric orientations. Let $P_x$ be the signed incidence column of the path to a face base $x$ and $d_x$ the signed boundary column of that face, both on positive geometric edges. With [TH36 §3](theta36.md) weights $f_x=m^2\nabla_3^3 B(x/m)$ set
$$
 A=\sum_x f_x P_x d_x^{\mathsf T},\qquad
 M=2(A-A^{\mathsf T})+N,\qquad
 I_B=\int_{(0,1)^3}|\partial_3^3B|^2 .
$$
Here $N$ can be zero or a real skew matrix with boundedly many entries per row, each $O(m^{-1})$, covering local face brackets. For independent standard normal edge columns $G_1,G_2,G_3$ the path part of $G_1^{\mathsf T}M G_2$ is exactly
$$
 2\sum_x f_x\left[\left(\sum_a P_x(a)G(a)\right)
            \times\left(\sum_e d_x(e)G(e)\right)\right]_3 .
$$
For either cell, with natural logarithm,
$$
 \|M\|_{\rm HS}^2=C_B m\log m+O(m),\qquad
 C_B=\frac{292}{7\log 2} I_B,\qquad \|M\|_{\rm op}=O(\sqrt m).          \tag{1}
$$
The derivative cannot vanish identically for a nonzero compactly supported bump.

## Counting the path differences

Use root coordinates $y\in\{0,\ldots,m-1\}^3$ increasing away from the root. Each nonzero column of $A$ is, up to a sign, $f_xP_x-f_{x'}P_{x'}$ for faces incident on the edge. The support has a fixed positive scaled margin. The two bases are adjacent in axis $j=1$ or $2$. Conversely all such adjacent pairs with a nonzero weight correspond to one column. We may sum over all pairs using zero weights elsewhere.

Write the adjacent root coordinates in axis $j$ as $t-1,t$ and put $h=2^{\nu_2(t)}$. Let $r_i=y_i\bmod h$ for $i<j$ and $r_i=y_i\bmod(2h)$ for $i>j$. Let $b(u)$ be the largest power of two at most $u$, with $b(0)=0$. Put
$$
 H=\max\big(\{1\}\cup\{2b(r_i):i<j\}\cup\{b(r_i):i>j\}\big).
$$
After the matching higher bits and the current bit on the earlier axes, one path has $h-1$ steps left on axis $j$, the other $h$. Both have $r_i$ steps left on each transverse axis. The latter path takes all $h$ steps on $j$ immediately. The former follows for $h-H$ steps. Indeed before a transverse bit of size $u$ in an earlier axis it has taken $h-2u$ such steps, and before that bit in a later axis it has taken $h-u$. With no transverse bit it takes all $h-1$. After divergence the tree paths cannot rejoin by the prefix property in W11. Thus
$$
 L=\|P_x-P_{x'}\|_2^2=2\big(H+\sum_{i\ne j} r_i\big)-1 .             \tag{2}
$$

For a full transverse square of side $2h$, the two residues are independent uniform on their respective ranges. For $0\le k\le\log_2 h$, $\Pr(H\le h2^{-k})=4^{-k}$, since each residue must have its top $k$ bits zero. Hence $\mathbb E H=6h/7+1/(7h^2)$ by summing the finite geometric series including the atom at one. The transverse mean is
$$
 \overline L_j(h)=\big(40/7-(j-1)\big)h-3+2/(7h^2).                 \tag{3}
$$
Immediate divergence at the carry would replace $H$ by $h$ and alter the leading constant.

The squared column norm is the common length times $(f_x-f_{x'})^2$ plus the two disjoint suffix lengths times their respective squared weights. With $\psi=\partial_3^3B$, it equals $m^{-2}|\psi(x/m)|^2 L+O(m^{-2})$ uniformly, since both squared weights differ from this common weight by $O(m^{-3})$, first differences are $O(m^{-2})$ and path lengths are $O(m)$. This costs $O(m)$ in total.

At scale $h$ tile the root cube with aligned side-$2h$ cubes. Each contains one central seam and $(2h)^2$ pairs crossing it in axis $j$. Replacing $|\psi|^2$ within each cube by its continuum mean costs $O(h/m)$ pointwise, including the possible reflection and one mesh offset. Since $L=O(h)$ and there are $m^3/(2h)$ pairs, the weighted error is $O(h)$ at this scale. The reflected continuum means integrate to the same $I_B$. Summing (3) gives
$$
 \|A\|_{\rm HS}^2=m I_B\sum_{h=1,2,4,\ldots,m/2}
             \frac{\overline L_1(h)+\overline L_2(h)}{2h}+O(m)
       =\frac{73}{14}m I_B\log_2 m+O(m).
$$

Give each edge its lesser endpoint depth, using the sum of root coordinates. If $A_{ae}\ne0$, edge $a$ is on a path to an incident base of $e$, so its depth is at most the depth of $e$ plus one. A nonzero reversed product $A_{ae}A_{ea}$ therefore requires depths differing by at most one. Each column uses two monotone paths with one edge per depth, leaving at most six such entries. Each is $O(m^{-1})$, hence $\operatorname{tr}(A^2)=O(m)$. Expanding the square gives $8(\|A\|_{\rm HS}^2-\operatorname{tr}(A^2))$ before $N$. All terms involving $N$ cost $O(m)$ by bounded incidence. This proves the first part of (1).

Every column has absolute sum $O(1)$. In a fixed row, common prefixes cost at most $O(m^3m^{-2})$. A suffix using that row at scale $h$ must lie in the same side-$2h$ cube as its central seam, giving $O(h^2)$ candidate pairs. Thus the absolute row sum is $O(m+\sum_h h^2/m)=O(m)$. Cauchy with absolute entries bounds the squared operator norm by the product of those two maximal sums. This proves (1), including $N$.

## Gaussian attenuation

Let $\theta^2=m/\beta$, $\lambda=\sqrt\beta$, $\beta\ge c m^3$ for fixed $c>0$, and $\gamma=m^3\log m/\beta$. The linear color-3 term $\sqrt m\sum_x f_x d_x^{\mathsf T}G_3$ has variance $D_m\to D_*$ from [TH37 §4](theta37.md) and is independent of the quadratic term. At fixed $\eta>0$, put $s=\eta m/\lambda$. The latter characteristic factor is
$$
 \mathbb E e^{isG_1^{\mathsf T}M G_2}
 =\det(I+s^2M^{\mathsf T}M)^{-1/2}
 =e^{-\eta^2 C_B\gamma/2}+o(1).                                  \tag{4}
$$
Integrate $G_1$ first, then diagonalize the remaining positive form. Its eigenvalues before adding identity have maximum $O(m^3/\beta)$ and sum $\eta^2(C_B\gamma+O(m^3/\beta))$. For bounded $\gamma$, the sum of their squares tends to zero. For $\gamma\to\infty$, use $\log(1+x)\ge x/(1+x)$ and the bounded maximum to force the determinant factor to zero. Subsequences cover all cases. The error in (4) is absolute.

The corresponding logarithmic approximation by minus half the trace need not have vanishing error at fixed $\beta/m^3$. Choose a dyadic parent of side $2h$ a sufficiently small fixed fraction of $m$ entirely inside a region where $|mf_x|$ is bounded away from zero. Use columns crossing its central first-coordinate seam with the other two base coordinates in $[h,2h-2]$ relative to the parent. Use rows on the first $h/2$ outgoing 1-links at the parent corner. Only the upper branch takes these steps, so all selected rows of $A$ there agree, with entry magnitudes at least $c/m$. The transposed entries vanish by depth, and local face terms vanish by separation. Thus the actual $M$ with local $N$ has a block of norm at least $c h^{3/2}/m\gtrsim\sqrt m$. At cubic coupling at least one argument $x$ in the log determinant stays away from zero, so $x-\log(1+x)$ is bounded below. This explains the use of an absolute error in (4).

One can replace $G$ in these two terms by independent principal imaginary logarithms of $(1+\theta(g_0+G))/|1+\theta(g_0+G)|$ divided by $\theta$, with independent standard scalar $g_0$ per edge. The coupling difference is centered and $O(\theta)$ in fourth norm by Taylor on $\theta|(g_0,G)|<1/2$ and a Gaussian tail elsewhere. Distinct unordered edge pairs in the quadratic difference are orthogonal by centering each singly occurring edge. The diagonal vanishes by skew symmetry. Thus the total change in second norm is $O(\theta(1+\sqrt\gamma))=o(1)$ after scaling.

The [finite test](seams39.py) and [output](SEAMS39.txt) check (2), (3), the depth restriction, the signed bilinear form and an incorrect immediate split. For prior work see the search records of W11 and [NS39](noise39.md). The supplied records on seam bounds and PA37 give different estimates. No external estimate is used. To apply (4) at a crossing one must bound all remaining transport and face terms for the same reused link noises on the actual Wilson field. This auxiliary calculation alone is unchanged by replacing massless dynamics with massive dynamics and gives no spectral edge.
