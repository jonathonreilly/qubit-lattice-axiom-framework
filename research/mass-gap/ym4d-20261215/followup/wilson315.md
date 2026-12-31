# WT315. What fails on a single connected Wilson torus

31 December 2026 UTC. Same-family working argument and [exact coefficient checks](wilson315.py). No formal or independent verification. This replaces the independent-sign assumption of [OT315](one315.md) by the actual Wilson law in a specific strong-coupling limit. It also locates the exponential clipping loss in [RT315](refine315.md). The limit deliberately tests a very large spatial volume. It does not give a continuum trajectory.

## 1. Limit and result

Take the isotropic Wilson SU(2) transfer $T$ of [CT315 §1](cycle315.md) on one periodic spatial cube of side $s\ge5$. Use probability Haar, $\beta(1-\operatorname{Tr}U_f/2)$ once per positive face, integrated temporal links, spatial half actions and the full gauge invariant row space. Write $R=T/\|T\|$, $Z_j=\operatorname{Tr}R^j$, $b=2d$, $K=T^d$. Hold $d\ge1$ fixed and let
$$
 \beta\downarrow0,\quad V=3s^3,\quad \delta=(\beta/4)^{4d},\quad
 L=V\delta^2\to\infty,\qquad \beta L\to0.
$$
For example round $s=(\beta^{-1/2}/(3\delta^2))^{1/3}$ to the nearest integer. Then
$$
 p=Z_{2b}/Z_b^2=e^{-2L+o(1)},\qquad
 a=Z_{4b}/Z_b^4=e^{-4L+o(1)},\qquad a/p^2\to1 .                \tag{1}
$$
Hence $1\le Z_{2b}\le p^2/a\to1$, using $Z_{4b}\le Z_{2b}$. In particular every centered row signal after **any** wait $w$ contracts by a factor at most $(Z_{2b}-1)^{1/2}=o(1)$ in norm over the next $b$ steps, by the full spectral trace. Explicitly, $\|R^{w+b} f\|\le (Z_{2b}-1)^{1/2}\|R^w f\|$ for $f$ orthogonal to the Perron vector. Nevertheless

* Both RT315 triangle rules and the four-row rule with subexponential caps have normalized means tending to zero. The first [TT315](tensor315.md) triangle fails too.
* With $n\asymp p^{-1/2}$ independent circles per group and a single reused opposite row per pin, the unbiased CT315 estimate of $a/p^2$ with $p$ supplied has variance $n^{2/11+o(1)}$. Even the order of conditional replication needed on this example agrees with OT315 for the specified experiments.

The interval can formally be kept fixed by setting inverse spacing $m=b$. Section 2 also gives an explicit sequence with $d\to\infty$. No assertion of a nontrivial match follows. In particular $s/b\to\infty$, and neither the aspect ratio nor this coupling choice is the proposed physical seed.

## 2. Joint logarithmic estimate

At each independent pin $x_i$ with density $T^{2d}(x_i,x_i)/\operatorname{Tr} T^{2d}$ draw as many independent conditional opposite rows as needed with density $K(x_i,z)^2/T^{2d}(x_i,x_i)$. For each cycle $C$ on distinct pins, choose one draw $z_{\alpha(i,C)}$ per source $i$, allowing reuse between cycles only at the same pin. Write
$$
 \ell_C=\sum_{i\to j\text{ in }C}
       \log\frac{K(x_j,z_{\alpha(i,C)})}{K(x_i,z_{\alpha(i,C)})}.
$$
To record coincidences let $X_i,Y_\alpha$ be formal independent centered variance-one signs and set
$$
 S_C=\sum_{i\to j\text{ in }C}(X_j-X_i)Y_{\alpha(i,C)},\qquad
 Q_{CD}=E S_C S_D .
$$
For any fixed finite pattern of cycles and draws, uniformly over bounded complex tilts,
$$
 \log E\exp\left(\sum_C t_C\ell_C\right)
 = L\left(-\sum_C t_C Q_{CC}
              +\tfrac12\sum_{C,D}t_Ct_D Q_{CD}\right)+O_d(\beta L).     \tag{2}
$$
The bound also holds after up to two tilt derivatives. Constants may depend on the pattern and tilt bound. The logarithm is continued from zero coupling. The signs here encode a Gram matrix and impose no independence on distinct Wilson plaquettes.

### Fixed-side coefficients

Divide out the trivial kinetic scalar and face constants. With temporal links integrated, the kinetic operator is the product of one-link convolutions by $\exp(\beta\operatorname{Tr}g/2)$ normalized by their Haar integrals, with the vertex gauge projection. This follows by fixing one temporal frame and averaging the gauge change at its other end over independent Haar at the vertices. The central convolutions commute with that projection. The spin $j/2$ eigenratio starts at order at least $j$, since a degree $k$ term is a multiple of the character of the $k$-fold fundamental tensor power. The fundamental coefficient is $\beta/4+O(\beta^2)$ by character orthogonality and division by the dimension two.

In the projected Taylor polynomial a nontrivial edge support has no vertex of degree one, by invariance. Through order four it must therefore be an elementary square, since $s\ge5$. Its four representations are fundamental and each bivalent invariant is unique. The corresponding function is $\chi_P(x)=\operatorname{Tr} U_P(x)$ of that square. These functions are centered and orthonormal under Haar by integrating a link in the symmetric difference of two distinct squares, and by character orthogonality on the same square. With $P_0$ projection on constants, $Q_0$ the projection on these $V$ functions, and $\varepsilon=(\beta/4)^4$, the kinetic kernel is
$$
 P_0+\varepsilon Q_0+O_s(\beta^5)
$$
in uniform kernel norm, by Taylor expansion of the finite integral.

Inserting multiplication by the spatial half weight $M=1+O_s(\beta)$ on each side gives the kernel $A=M P_0 M+\varepsilon Q_0+O_s(\beta^5)$. Its top eigenvalue times its top projection equals $M P_0 M+O_s(\beta^5)$. Indeed this spectral part is analytic near $P_0$ by expanding the resolvent on the radius-$1/2$ circle about one in the unitized algebra of continuous kernels under composition. Its first derivative at $P_0$ kills $Q_0$ since $P_0 Q_0=Q_0 P_0=0$. At $M P_0 M$ the derivative thus costs only $O_s(\beta)$ on $Q_0$. The top eigenvalue is $1+O_s(\beta)$ after the indicated scalar normalization. Removing the spectral part, normalizing and taking powers gives
$$
 R^d=P_\beta+\delta Q_0+O_{s,d}(\beta^{4d+1})
$$
where $P_\beta$ is the true top projection. Its kernel is a product of separate endpoint factors, tends uniformly to one at fixed side and cancels from every cycle ratio. Therefore $\ell_C$ starts with $\delta\sum_P S_C(\chi_P)$, evaluating the $X,Y$ on their respective rows. The remainder is $O_{s,d}(\beta^{4d+1})$.

Through degree $8d$ in $\beta$ the log generating function can have degree at most two in the tilts, since the log ratios start in degree $4d$. Its quadratic coefficient comes only from the Haar covariance at zero. Each plaquette contributes the same $Q_{CD}$ by orthonormality on each independent row. Cross terms from distinct plaquettes vanish. Thus the Hessian through degree $8d$ is $L Q$. For every cycle $E e^{2\ell_C}=1$ **exactly**, conditionally on the pins, since the selected conditional densities change by a permutation and the product of their normalizers cancels. Unselected draws integrate to one. This fixes the linear coefficient through degree $8d$ as $-L Q_{CC}$ for each cycle. No uniformity in $s$ has yet been used.

### Uniform analytic justification for a fixed number of slabs

This argument avoids a uniform analytic perturbation theorem for the Perron vector. Take any fixed number of copies of finite open Wilson slabs of height $d$ or $2d$ with prescribed outer rows. They can share row variables, including identifying both ends of one slab. Raise their positive raw kernels to bounded, possibly complex, powers and integrate all outer rows against independent Haar once per free row. Near $\beta=0$ the log of the resulting integral is holomorphic, bounded by $C d s^3$ on a fixed disk uniformly over $s\ge5$ and the chosen bounded set of powers. For complex $\beta$ use the log branches from zero.

Here is a proof. Use the bounded-degree graph of elementary faces, keeping a separate copy per slab and joining any that share a variable, including an exterior variable. Its maximum degree $D$ is bounded at fixed slab count, independently of the height. The number of connected sets of $k$ faces containing a given face is at most $(D+1)^{2k}$ by walking a doubled spanning tree. For a gas of mutually disjoint, nonadjacent connected sets with activities bounded by $h^k$ on sets of size $k$, small fixed $h$ gives a holomorphic log bounded by a constant times the number of faces. Indeed, inductively on an allowed face set $S$, all ratios $Z(S)/Z(S\setminus\{v\})$ differ from one by at most $1/2$. Classify configurations using $v$ by the connected set containing it. Deleting that set and its neighbors in the remaining ratio costs at most $2^{(D+1)k}$ by induction. Sum $(D+1)^{2k}2^{(D+1)k}h^k$ over $k\ge1$ and then telescope the logarithms.

First apply this to each slab with any subset $S$ of faces activated, holding the exterior fixed. Expand the product of one plus each face weight minus one and group selected faces by connected component. The activities are bounded by $(C|\beta|)^k$ by product Haar on free links. Write the log for $S$ as the sum over $A\subset S$ of its inclusion-exclusion differences $f_A$. Each difference vanishes for disconnected $A$, depends on only its exterior links and vanishes to order at least $|A|$ in $\beta$ since its Taylor terms must involve every face of $A$ (introduce separate parameters before setting them equal). The log bound on the fixed disk costs $O(|A|2^{|A|})$ after differencing. Cauchy or the maximum principle gives $\|f_A\|_\infty\le (C'|\beta|)^{|A|}$ on a smaller disk.

For the outer integration expand each factor $e^{t f_A}=1+g_A$ with $\|g_A\|_\infty\le(C''|\beta|)^{|A|}$ for bounded exponents $t$. Group chosen factors by connected components of the **union of their face sets**, using the same graph across slabs. Components integrate independently. On a specified connected union $U$ the summed absolute activity is bounded, for $0<a<1$, by
$$
 a^{|U|}\prod_{A\subset U\text{ connected}}(1+(C''|\beta|/a)^{|A|})
 \le (ea)^{|U|}.
$$
Indeed the total sizes cover $U$, and the sum of the terms added to one is at most $|U|$ by the connected count for $|\beta|/a$ sufficiently small. Take $ea<h$. The gas proof applies again. This also handles the negative powers of $T^{2d}(x,x)$ required with multiple independent conditioned midpoints at one pin.

Apply this to the numerator with the pin and conditional densities, subtracting the log of the same integral at zero tilt. Scalar normalizations of $K$ cancel. Only the draws used in the chosen finite pattern need to be integrated. At any pin with $j$ draws the marginal and conditional normalizations together use the power $1-j$ of $T^{2d}(x,x)$. Hence the full log has a uniform $O(d s^3)$ bound on a fixed disk of radius $r_0>0$. Taylor subtraction through order $8d$ and Cauchy for $|\beta|<r_0/2$ bound the absolute remainder by
$$
 C d s^3(|\beta|/r_0)^{8d+1}.
$$
The same holds for derivatives on a smaller tilt polydisk. This proves (2) at fixed $d$. The error is also $o(1)$ if $d\to\infty$, $\beta=e^{-d^2}$ and $s$ is nearest to $(d^2(4/\beta)^{8d}/3)^{1/3}$, since $L\sim d^2$ and $dL\beta(4/r_0)^{8d}\to0$. The claims below hold in both limits.

### Purity

For a length-$j$ cycle, $Q_{CC}=2j$ and $E e^{\ell_C}=Z_{jb}/Z_b^j$ by integrating each chosen row to get the CT315 affinities and closing the cycle. Set $t_C=1$ in (2) to obtain $\log (Z_{jb}/Z_b^j)=-jL+o(1)$ for every fixed $j\ge2$. This gives (1) and the all-wait assertion. The absolute remainder matters for the cancellation at $j=4$.

## 3. How much clipping loses

Use one opposite row per pin on $r=3,4$ vertices. Set $W_{ij}=e^{\ell_{(ij)}}$, $w(P)=\prod_{ij\in P}W_{ij}$ for a simple path, $A$ the average over spanning paths and $B_*$ the minimum over paths on all nonempty subsets, with singleton weight one. The RT315 score is $\min(A,M B_*)$. Its first triangle instead uses $B$ the minimum over spanning paths and one. Allow $M\ge1$. Then the normalized expectation (divide by $p^{r/2}$) tends to zero if $\limsup(\log M)/L<c$ and to one if $\liminf(\log M)/L>c$, with
$$
 c=3\text{ for the first triangle},\qquad
 c=4\text{ for }B_*\text{ on three pins},\qquad
 c=8\text{ for }B_*\text{ on four pins}.                             \tag{3}
$$
No boundary assertion or bounded cost at growing caps is intended.

First, $E A=Z_{rb}/Z_b^r$ by RT315 path cancellation, hence $E A/p^{r/2}\to1$. Tilt by $A/E A$, a uniform mixture of tilts by spanning paths. By symmetry take the path $P=1,\ldots,r$. Two transposition logs have leading covariance coefficient $4$ for identical edges, $1$ for distinct adjacent edges and $0$ for disjoint edges. Under the path tilt, (2) and its derivatives therefore give joint convergence in probability
$$
 \ell_{(ij)}/L\ \longrightarrow\
 -4+\deg_P(i)+\deg_P(j)+2\,1_{ij\in P}
 =2\,1_{ij\in P}-1_{i\in\{1,r\}}-1_{j\in\{1,r\}} .
$$
Indeed each variance before division is $O(L)$. Sum along each path and take the finite maxima and minima. The exponent of $A$ is $2r-4$, attained by $P$. At $r=4$ the exponent of $B_*$ is $-4$, attained on $2,4,1,3$. At $r=3$ the minimum for $B_*$ is $-2$ on the endpoint edge and that for $B$ is $-1$ on $2,1,3$. These extrema can also be checked by enumerating the at most $24$ orders per path size. The expectation relative to $E A$ is the tilted expectation of $\min(1,M B_*/A)$ or its first triangle variant. This proves (3). The original TT315 triangle is bounded by $B$.

A direct quantitative upper for fixed caps uses the geometric mean over spanning paths, each edge occurring with frequency $2/r$. Both minima are at most this geometric mean. Summing the edge coefficients gives mean $-2r(r-1)L+o(1)$ and variance $r^2(r-1)L+o(1)$ for the sum of all transposition logs. Applying (2) at tilt $2/r$ bounds the normalized score by $M\exp[-(r-2)L+o(1)]$. The argument for (3) also applies to OT315's sign product, using its per-coordinate expansion and the same covariance matrix.

## 4. Reusing conditional samples

Use the four-group experiment in OT315. With one draw per pin take two forward cycles $C=(1,2,3,4)$ and $D=(1,2,5,6)$ sharing their first two pins only. Then $Q_{CC}=Q_{DD}=8$, $Q_{CD}=3$ from two shared negative terms and one common successor. Tilt both by $\theta=8/11$ in (2). The log normalizer is $-64L/11+o(1)$ and both tilted means are $o(1)$ since $-8+11\theta=0$. Both tilted variances are $O(L)$. Thus $|\ell_C|,|\ell_D|\le L^{3/4}$ with probability tending to one. On that event $U_C=1/\cosh\ell_C\ge e^{-L^{3/4}}$ and similarly for $D$. Undoing the tilt there yields
$$
 E U_C U_D\ge \exp[-64L/11-o(L)] .
$$
All products in the second moment are nonnegative. Retain just this fraction $(1-1/n)^2/(4n^2)$ of terms, divide by $p^4$, and subtract the bounded squared mean. This gives a normalized variance at least $\exp[(8-2-64/11)L-o(L)]=n^{2/11-o(1)}$ in the sense of the lower exponent. The two shared draws are essential. For $q$ preassigned draws available per pin, the OT315 counting proof keeps at least $1/(8n^2q^2)$ of these terms if $q^2\le n/4$, by grouping completions by their two selected draw indices. This still forces divergence for $q\le n^{1/11-\epsilon}$ at any fixed $0<\epsilon<1/11$ for those field-independent plans.

For the converse assign one draw index independently and uniformly per tuple and source from $q$ choices at its pin. Consider $k=1,2,3$ common pins, of which $u$ reuse the same draw and $h$ of these have the same successor. Now $Q_{CD}=u+h$ even if some pins are shared with different draws. Apply $U_C\le 2 e^{\theta\ell_C}$ with $\theta=8/(8+u+h)$ to both cycles. Formula (2) gives at most $4\exp[-64L/(8+u+h)+o(1)]$ for the joint mean. Only finitely many coincidence patterns enter, regardless of $q$. Their fractions are $O(n^{-k}q^{-u})$ with $h\le\min(u,k-1)$. Thus each contributes at most
$$
 O\left(q^{-u}n^{8-k-64/(8+u+h)}\right)
$$
to the normalized second moment. The only positive powers of $n$ before the draw factor are $2/11$ for $(k,u,h)=(2,2,1)$ and $1/13$ for $(3,3,2)$. Disjoint tuples are independent, and identical tuples give $O(n^{-4}a/p^4)=O(1)$ by boundedness. This proves the asserted one-draw exponent and bounded variance for $q\ge n^{1/11}$ on this limit. This is not a universal optimal exponent or a lower bound for other estimators.

## 5. Decision

The independent-sign counterexample survives conditioning on the actual Wilson row and replacing independent factors by the connected four-dimensional lattice. Uniform estimates based only on locality, positivity and the one-draw cost face a genuine obstruction. The argument does not rule out smaller losses at $s=4b$ on the sought tuning. Prefer the unbiased two-orientation mean for that lower bound. The decisive input there is still [CT315 (6)](cycle315.md), tested at fixed physical time, followed by total interacting matching. The massless grid and the tiny-overlap slow sign in CT315 fail that input. The present strong-coupling sequence instead has an edge escaping to infinity in the indicated units. Neither behavior implies a finite nontrivial physical spectrum. Keep [VA315](critic315.md) as a separate attack on the vacuum.
