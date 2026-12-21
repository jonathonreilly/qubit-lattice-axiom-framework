# CN132i. Counting from local trials and the winding series

21 December 2026 UTC. OpenAI Codex, count probe and lead. Working proof based on f5936d8, independent and formal checks open. Use the definitions in [DB130](doubling130.md), the [TP65 §1](pressure65.md) transfer and pressure limit, and the one-link notation of [BP130](profile130.md). The full small-density formula of BP130 and decay of UC129i are unnecessary here. Results apply to pure isotropic Wilson SU(2), probability Haar, even spatial sides $N\ge4$, at **fixed** $0<\beta<\infty$. Here $d_j=j+1$ and $c_j$ denotes eigenvalue $j$ of the normalized one-link convolution.

## Outcome

A direct lower bound works on the original torus at every positive coupling. The second mechanism gives an upper for sufficiently small $\beta$. Together they give, for small $\beta$,
$$
 \frac1{4\log(4/\beta)+O(\beta)}
 \ \le\ \liminf_{x\downarrow0}\frac{s_-(x)}{x\log(1/x)}
 \ \le\ \limsup_{x\downarrow0}\frac{s_+(x)}{x\log(1/x)}
 \ \le\ \frac1{4\log(4/\beta)-O(\beta^{1/10})}.                    \tag{A}
$$
The errors in denominators can be taken nonnegative on the indicated sides. The specific unresummed absolute upper fails on an explicit family of winding clusters at large finite $\beta$. DB130 (4) along a matched refinement is unresolved.

## 1. Direct lower at arbitrary coupling

Let $h(U)=1-\operatorname{ReTr}U/2$, $\kappa=\int e^{-\beta h}$, $k=e^{-\beta h}/\kappa$ and $K$ the product over spatial edges of convolution by $k$. Write $M=\exp[-\beta\sum_{p\ {\rm spatial}} h(U_p)/2]$. The unprojected transfer $T=MKM$ is positive, has strictly positive kernel and commutes with vertex gauges. The physical transfer is its restriction to invariants, by integration over temporal links, with a scalar $\kappa^{3V}$ that cancels on normalization. Its top is the unrestricted top $\lambda$ because the unique positive unit top vector $\psi$ is invariant. Write $\phi=M\psi$. Then $K\phi=\lambda M^{-1}\psi$ and $\langle\phi,K\phi\rangle=\lambda$.

Take a family of $J=V/4$ disjoint plaquettes, the squares parallel to axes 1 and 2 based at even first and second coordinates in every third-coordinate plane. Write $F_i=\operatorname{Tr}U_{p_i}$, real with Haar second moment one on any one of its edges. Use the monomials $F_S=\prod_{i\in S}F_i$ on subsets $|S|=k_0$. All trial functions $F_S\psi$ are invariant. There is no projection to a flat-flip character of the ambient Hilbert space in the upper below. Every trial is an ordinary gauge-invariant function.

**Lower Gram bound.** On each square in the family mark the direction-1 edge whose second coordinate has the parity of its third coordinate. A face in directions 1 and 2 would require adjacent second coordinates for two marks. A face in directions 1 and 3 would require adjacent third coordinates at a common second coordinate. Both are excluded, including across the wrap since $N$ is even. Marking the base edge at every height would fail this test. Sample a row $U$ with density $\psi^2$ by expanding
$$
 \psi(U)^2=\lambda^{-2}M(U)^2\int K(U,Y)K(U,Z)\phi(Y)\phi(Z)\,dY\,dZ.
$$
Given $Y,Z$ and all unmarked edges in $U$, the marked edges are independent. Each has a density at least $v=e^{-12\beta}$ relative to Haar from four spatial faces and two temporal factors. Each $F_i$ therefore has conditional variance at least $v$, by minimizing over constants. In a combination $F=\sum_{|S|=k_0}a_S F_S$ replace each $F_i$ by its conditional mean plus its centered part. Products of exactly $k_0$ centered factors are pairwise orthogonal and orthogonal to all lower degrees. Consequently
$$
                    \|F\psi\|^2\ge v^{k_0}\sum_S |a_S|^2 .           \tag{1}
$$

**Upper trace of a dual Gram matrix.** On four oriented plaquette edges use $K_4=k^{\otimes4}$ as convolution, $f=\operatorname{Tr}U_p$ as multiplier and $k_Y=K_4(\cdot,Y)$. Define
$$
 B=\max\left\{1,\frac{\sup_Y\|K_4^{-1/2} f k_Y\|^2}
                           {\min_{Y,Z}K_4(Y,Z)}\right\}.
$$
Then $B<\infty$ and $B=(4/\beta)^4(1+O(\beta))$ as $\beta\downarrow0$. Here is the domain check. The degree-$j$ component of a translated one-link kernel has norm $d_jc_j$ by character orthogonality. The exponential series in the fundamental trace gives
$$
 \frac{e^{-\beta}(\beta/2)^j}{j!d_j}\le c_j\le e^{2\beta}\beta^j/j!,
 \qquad c_0=1,\qquad c_1=\beta/4+O(\beta^2).
$$
Indeed label $j$ first appears once at power $j$ and the sum of dimensions with multiplicities at power $l$ is $2^l$. Multiplication by $f$ shifts each edge degree by $1$ or $-1$, omitting negative degrees. For the contribution from a degree tuple $\mathbf j$, the inverse square root thus gives a bound of
$$
 2\prod_{a=1}^4
    \frac{d_{j_a}c_{j_a}}{\sqrt{\min_{r=j_a\pm1,\ r\ge0} c_r}} .
$$
The one-index majorant is summable for every fixed $\beta$ by the factorial bounds. For $0<\beta\le1$, after multiplying a one-index factor by $\sqrt{c_1}$ it is at most $C(j+2)^2(2\beta)^{j/2}/\sqrt{j!}$. The all-zero tuple gives exactly $c_1^{-2}f$ after the inverse square root. The tuples with sum one have norm in total $O(\sqrt\beta)c_1^{-2}$ and are orthogonal to this leading term. Higher tuples cost $O(\beta)c_1^{-2}$ in norm. The minimum kernel is $1+O(\beta)$ at small $\beta$. This proves the assertions on $B$.

For each $S$ the vector $K^{-1/2}F_S K\phi$ exists. Indeed, apply the preceding convergent expansion to columns on the disjoint four-edge groups and integrate them against $\phi$. On remaining edges the corresponding operator is $K^{1/2}$. This gives
$$
 \|K^{-1/2}F_S K\phi\|^2\le B^{k_0}\lambda .
$$
To see the normalization, the kernel of $K F_S K^{-1} F_S K$ as a quadratic form factors. Each selected plaquette contributes the inner product of the two inverse-square-root columns, bounded in modulus by $B K_4(Y,Z)$. Every other edge gives its original kernel. Integrate against the nonnegative $\phi$ on both sides.

The dual Gram matrix has trace at most $\binom{J}{k_0}\lambda B^{k_0}$. On a coefficient subspace of dimension at least $\tfrac12\binom{J}{k_0}$ its quadratic form is bounded above by $2\lambda B^{k_0}\sum_S|a_S|^2$. On this subspace apply Cauchy to
$$
 \lambda\|F\psi\|^2
 =\langle K^{1/2}F\phi,K^{-1/2}F K\phi\rangle .
$$
By (1) the physical, Perron-normalized Rayleigh quotient is at least $\tfrac12(v/B)^{k_0}$. Hence by min–max
$$
 \#\{i:E_i\le k_0D_\beta+\log 2\}\ \ge\ \tfrac12\binom{V/4}{k_0},
 \qquad D_\beta=\log(B/v).                                          \tag{2}
$$
For fixed $0<x<D_\beta/4$ take $k_0=\lfloor(Vx-\log 2)/D_\beta\rfloor$ on all sufficiently large sides. After the spatial limit this gives $s_-(x)\ge \tfrac14 H(4x/D_\beta)$, where $H$ is binary entropy with natural logs. This proves the left side of (A). Also, summing the heat over the count in (2) and optimizing $k_0/(V/4)$ after the spatial limit gives $a(t)\ge\tfrac14\log(1+e^{-tD_\beta})$ at every fixed real power $t>0$ whenever the pressure exists, or for its spatial liminf. This proves strict positivity also at intermediate coupling. The bound has no useful large-$\beta$ rate on a matched family.

**Positive levels separately.** For $k_0\ge1$ replace each monomial by $F_S-\mu_S$, with $\mu_S=\int F_S\psi^2$. This makes all trials orthogonal to $\psi$ and leaves (1) valid because the top conditional degree is unchanged. In the dual Gram matrix this operation is orthogonal projection off $K^{1/2}\phi$. That vector has squared norm $\lambda$ and inner product $\lambda\mu_S$ with $K^{-1/2}F_S K\phi$. The trace bound therefore survives. With $L=\binom{V/4}{k_0}$ the $r$th eigenvalue in increasing order of this centered dual Gram matrix is at most $L\lambda B^{k_0}/(L-r+1)$, since the last $L-r+1$ eigenvalues are at least that $r$th one. The first $r$ eigenvectors give the same Rayleigh argument. Thus, writing $E_{(r)}$ for the $r$th **strictly positive** energy, counted with multiplicity, one has at all couplings
$$
 E_{(r)}\le k_0 D_\beta+\log\frac{L}{L-r+1},
 \qquad 1\le r\le L.                                                 \tag{2a}
$$
In particular $E_{(1)}\le D_\beta$ on each torus by $k_0=r=1$.

## 2. Winding expansion and its failure at large coupling

Compare [Langelage, Münster and Philipsen §2.1](https://arxiv.org/pdf/0805.1163#page=5) on the finite-temperature subtraction and the leading tube. We need a convergent bound uniform in the spatial side and in arbitrarily late periods. For a distinct obstruction by squarefree coefficients of individual degrees see [OA60 §5](outside60.md).

At every integer $n\ge4$, the physical trace before Perron normalization is the ordinary Wilson partition on the spacetime torus. This uses temporal integrations, with both spatial halves combining into one full weight. Divide each face by $\kappa$ and write $1+q=k$. The scalar cancels between the log pressure per spacetime vertex and its infinite-period limit. A polymer $X$ is a nonempty connected set of plaquettes, adjacent when sharing a link. Its activity $z(X)=\int\prod_{p\in X}q(U_p)$ uses all incident links with product Haar. Multiplying out gives a gas of mutually compatible polymers, where compatibility forbids sharing a link. We use the connected log series.

**Test for failure before estimating.** Let $C$ be the six spatial faces of one cube in a single time slice and $W$ the tube consisting of the four mixed plaquettes per time step along a spatial square, around the whole time circle. Position them to share a link. Character expansion and Haar orthogonality give
$$
 z(C)=\sum_{j\ge1} d_j^2 c_j^6,\qquad z(W)=\sum_{j\ge1} c_j^{4n}>0 .
$$
In fact orient each closed surface consistently. Each edge integration pairs the same label with the opposite orientation and contributes $1/d_j$, each face $d_j c_j$, and each vertex a single free index. The Euler characteristics are two and zero. The log term with one $W$ and $r$ copies of $C$ is exactly $(-1)^r z(W) z(C)^r$, from the coefficient of $w c^r$ in $\log(1+w+c)$ because all pairs are incompatible. Each term contains the winding tube. Thus even after removing clusters confined to a time interval, the resulting absolute winding sum diverges for every $n$ if $4 c_1^6\ge1$. This includes all sufficiently large finite $\beta$, since the normalized link density concentrates near identity and $c_1\to1$. This is a failure of an unresummed absolute estimate. Contractible cube decorations could cancel in another method.

**Small-$\beta$ estimate.** For arbitrary $\beta>0$ put $\rho=\sup_{j\ge1}c_j<1$ and
$$
 A=\max(1,\|q\|_\infty/\rho,\|q\|_2^2/\rho^2).
$$
The strict inequality for $\rho$ follows from the positive density on every open set and the tail bound in §1. For all $l\ge1$, $\|q^{*l}\|_\infty\le A\rho^l$, by the $L^2$ convolution norm between the two endpoint kernels for $l\ge2$. At small $\beta$, $\rho=c_1$ and $A=O(1)$.

Write $h$ for the number of spatial and $M'$ for the number of mixed faces of $X$. A link occupied just once makes the integral zero. Thus every nonempty time step of mixed plaquettes has at least four mixed faces. Indeed their spatial edges form a graph of minimum nonisolated degree two by the temporal-link constraint. The spatial graph is simple and bipartite for the indicated sides. In a column corresponding to a fixed spatial edge, each run endpoint needs an incident horizontal face, except for a full time circle without endpoints. Hence the number of maximal occupied mixed runs is at most $2h+M'/n$. Condition on temporal links and integrate through every spatial edge occurrence inside a run with no incident spatial face. This gives translated convolution powers of $q$, since left and right translations commute with the central convolution. A full uncut column gives a twisted diagonal integral bounded by the same supremum. Cutting at spatial face incidences gives at most $4h+M'/n$ pieces, since each piece starts at a cut except for uncut full columns. Therefore
$$
              |z(X)|\le (\|q\|_\infty A^4)^h \rho^{M'} A^{M'/n}.     \tag{3}
$$

For a fixed plaquette, the number of potentially nonzero polymers containing it with these face counts is at most
$$
              e^{C_0 u(h+M')}u^{-7h-3M'/n},\qquad 0<u<1.            \tag{4}
$$
To verify this, explore deterministically from the given plaquette, maintaining a queue of candidates adjacent to revealed faces. A positive horizontal discovery includes that face. A positive mixed discovery includes its entire maximal run and records the length and offset of the discovered cell, with a fixed convention for full runs. Skip known entries. The inclusion transcript padded with zeros has length $L=1+D(h+M')$ for an absolute upper bound $D$ on adjacency degree. With $r$ runs it has $h+r$ successes. Lengths and offsets each have sum at most $M'$, giving an upper $\binom L{h+r}\binom{M'+r}r^2$ for each $r$. Multiply by $u^{h+3r}$, sum over $r$ and bound by $(1+u)^{L+4M'}$ using $r\le M'$. Then use $r\le2h+M'/n$. This proves (4).

Set $u=\beta^{1/10}$ for small $\beta$ and $t=e^{-(C_0+4)u}/\rho>1$. At fixed $\beta$ take all integers $n$ with $nu\ge\log(Au^{-3})$, increasing the threshold to four as necessary. For $w(X)=|z(X)|t^{M'}$, (3) and (4) give
$$
 \sup_p\sum_{X\ni p} w(X)e^{u|X|}
 \le \frac{R}{(1-R)(1-S)}+\frac{S^n}{1-S}
 \le \frac{u}{D+1},                                                   \tag{5}
$$
where $R=\|q\|_\infty A^4 e^{(C_0+1)u}u^{-7}=O(u^3)$ and $S=e^{-3u}(Au^{-3})^{1/n}\le e^{-2u}$. The second summand uses that $h=0$ requires at least one full column. Both summands total $O(u^2)$ or less. The estimates are uniform in the spatial side.

Here are the details connecting (5) to the pressure. In the formal log expansion the coefficient on an ordered tuple of $l$ polymers is $1/l!$ times the sum of $(-1)^{|E|}$ over connected spanning subgraphs of its incompatibility graph. Expand all pair factors $1-1_{\rm incompatible}$ and factor disconnected graphs over their components to see the exponential formula. The absolute signed coefficient before division is at most the number of spanning trees. Order the graph edges and partition connected subgraphs by their increasing greedy tree. For a given tree the permitted extra edges are independently optional, those greater than all edges along their tree path. Their alternating sum has modulus at most one. With a distinguished root $X$ the nonnegative tree majorant is bounded by iterating
$$
            H_{\rm next}(X)=w(X)\exp\!\sum_{Y\ {\rm incompatible\ with}\ X}H(Y)
$$
from zero, by splitting off unordered children with the exponential factorial. By (5), every iterate is at most $w(X)e^{u|X|}$, since incompatibility involves at most $(D+1)|X|$ possible incident plaquettes. This proves absolute convergence at the stated fugacity. The formal exponential identity holds there by scaling all activities radially from zero and taking the absolutely convergent limit. The sum of absolute weighted log terms per spacetime site is bounded by an absolute constant by marking any root occurrence and summing (5) over the six plaquette types.

Compare period $n$ to any integer $L'>n$ at the same spatial side. All log clusters with **total** mixed face count $M_{\rm tot}<4n$, counting repeats, agree per spacetime site. To see this, root each ordered tuple at a specified face of its first polymer, summing over choices with weight reciprocal to the number of faces there. The union is link-connected. At each occupied temporal step it uses at least four mixed faces, hence some step is empty. It lifts uniquely relative to its root to a connected time interval of span at most $M_{\rm tot}/4<n$. Conversely every such lift projects injectively to either circle with all link incidences preserved. Even at span $n-1$ there is no mixed face across the missing step. The remaining absolute cost per spacetime site is at most $C t^{-4n}$ on either circle. Take $L'\to\infty$ at fixed spatial side to subtract the log Perron top exactly. Consequently
$$
 0\le V^{-1}\log\operatorname{Tr} P_N^n\le C n t^{-4n}.              \tag{6}
$$
The estimate extends to all later real powers by monotonicity and rounding down. To cover earlier powers at every $\beta>0$, the constant test on $MKM$ gives $\lambda\ge e^{-6\beta V}$. Its singular values after restriction to invariants are bounded termwise by those of $K$ by compression and $\|M\|\le1$. Thus for all $p>0$,
$$
 V^{-1}\log\operatorname{Tr}P_N^p
 \le 6\beta p+3\log\sum_{j\ge0} d_j^2 c_j^p<\infty .
$$
The factorial bound gives finiteness for each such $p$. In particular at small fixed $\beta$, a $\beta$-dependent prefactor in (6) covers **all** real powers $p\ge1$. In the count inequality $s_N(x)\le nx+V^{-1}\log\operatorname{Tr}P_N^n$ choose $n$ just above $(\log(1/x)+2\log\log(1/x))/(4\log t)$. Take the spatial limit first, then $x\downarrow0$. This gives the right side of (A), since $4\log t=4\log(4/\beta)-O(\beta^{1/10})$.

**Separate finite-volume consequence.** At sufficiently small $\beta$, (6) at fixed $N$ gives
$$
 e^{-n E_{(1)}}\le \operatorname{Tr}P_N^n-1\le e^{C V n t^{-4n}}-1.
$$
The top is simple. Taking $n$th roots and using (2a) gives $4\log t\le E_{(1)}\le D_\beta$ uniformly for every even $N\ge4$. This uses a different order of limits from the count and makes no identification of a finite-torus vector with an infinite-volume phase vector.

## Scope of the tests

Both arguments kept the full periodic geometry, so they spend no surface shift and expose no new gauge sectors. The upper counts every multiplicity including every arbitrarily small positive energy. Any extra independent factor of subexponential dimension changes these log densities by at most the log of that dimension divided by $V$, assuming its top is normalized to one. The finite-volume gap estimate is a consequence of the bounds. The finite analytic tests were the single-edge conditional law, the four-edge inverse columns, the closed cube and the winding tube. No simulation or mismatched model entered. The missing estimate is a signed or resummed winding upper at arbitrary finite coupling with a rate surviving the physical calibration.
