# CT315. Recover the full Wilson two-cycle with a table of half-period kernels

31 December 2026 UTC. Working proof with [rational and combinatorial checks](cycle315.py). Follow [TT315 §§1–4](tensor315.md), [DT300](det300.md) and [CY302](cycle302.md). Clipping the TT315 triangle loses weight even on a two-label transfer of purity above .999. Here conditional replication recovers the whole value with fewer than one new draw per ordered pair of pins. The physical lower bound on that value is open. Same family, no independent verification or empirical premise.

## 1. What is sampled

Use ordinary isotropic four-dimensional Wilson SU(2), probability Haar, $\beta(1-\operatorname{Tr} U_f/2)$ once per positive face, $0<\beta<\infty$, periodic spatial side $s\ge4$, both half actions and integrated temporal links. Use the full physical row space, $R=T/\|T\|$, $Z_j=\operatorname{Tr}R^j$. At even $b\ge2$ put
$$
 K=T^{b/2},\quad d(x)=T^b(x,x),\quad \nu(dx)=d(x)\,dx/\operatorname{Tr}T^b,\quad
 B_x(z)=K(x,z)^2/d(x),\quad v_x=\sqrt{B_x},\quad c(x,y)=\langle v_x,v_y\rangle .
$$
A pin $x$ comes from a separate ordinary period-$b$ circle. An opposite row given $x$ has density $B_x$ by the two arcs. Denote by $C$ the operator of kernel $c$ on $L^2(\nu)$. Multiplication by the square root of the density conjugates it to $R^b/Z_b$, extending by zero outside the physical space. Thus
$$
 p=\operatorname{Tr} C^2=Z_{2b}/Z_b^2,\qquad
 a=\operatorname{Tr} C^4=Z_{4b}/Z_b^4,\qquad
 \boxed{\quad a/p^2=Z_{4b}/Z_{2b}^2 .\quad}                           \tag{1}
$$
Here $0<a\le p^2$. The test uses only raw $K$ entries between sampled rows. Access to conditional sampling is an additional input compared with TT315. No evaluation of $d$ or the Perron vector is used.

At fixed accuracy and confidence one can estimate the two means to errors $\epsilon p$ and $\epsilon p^2$ respectively with these expected counts, with constants depending on accuracy and confidence.
$$
 \begin{array}{c|c}
 \text{independent circles} & O(p^{-1/2})\\
 \text{additional conditionally independent opposite rows} & O(p^{-3/4})\\
 \text{distinct raw half-period kernel entries} & O(p^{-5/4}).
 \end{array}                                                       \tag{2}
$$
One opposite row could come with each circle. This excludes the cost of obtaining each exact sample or integral. Enumerating all quadruples at size $n$ per group takes $O(n^4)$ scalar work.

## 2. Two assignments at the same pins

Take four groups with one pin $x_i$ and one opposite row $z_i$ per group for the moment, numbered cyclically. For either neighbor shift $\sigma:i\mapsto i\pm1$ put
$$
 W_\sigma=\prod_i \frac{K(x_{\sigma i},z_i)}{K(x_i,z_i)},\qquad
 U_\sigma=\frac{2 W_\sigma}{1+W_\sigma^2},\qquad
 H=(U_++U_-)/2 .
$$
Given the four pins use independent draws $z_i\sim B_{x_i}$. With $P=\prod_i B_{x_i}(z_i)$ and $Q_\sigma=\prod_i B_{x_{\sigma i}}(z_i)$, we have $W_\sigma^2=Q_\sigma/P$ by cancellation of **all four** diagonal factors. These densities are strictly positive. In the integral of $U_{\sigma^{-1}}$ relabel $z'_{\sigma i}=z_i$. This exchanges the roles of $P,Q_\sigma$ while keeping the same initial pins. Hence
$$
 E(H\mid x)=\int \sqrt{P Q_+}\,dz
       =\prod_i c(x_i,x_{i+1}),\qquad E H=a .                          \tag{3}
$$
Indeed $(P+Q_+)U_+/2=\sqrt{P Q_+}$. One orientation alone need not give the conditional identity. The two orientations may reuse every draw. The read lies in $[0,1]$.

## 3. Reusing the opposite rows

In each of four independent groups draw $n=q^2$ independent pins, indexed by $I=(\mathbb Z/q)^2$, $q\ge2$. At each pin take $q$ independent opposite rows conditional on that pin, labelled by $\mathbb Z/q$, independently across pins. For a tuple $\mathbf i=(i_0,i_1,i_2,i_3)\in I^4$ compute
$$
             (h_0,h_1)=i_0+i_1+i_2+i_3\quad\text{in }I.
$$
Use draw $h_0$ in groups 0 and 2 and draw $h_1$ in groups 1 and 3. Average $H$ over all $n^4$ tuples to get $\widehat a$. Every requested $K$ entry uses a pin and an opposite row of its own or a neighboring group, at most $12n^2 q$ entries. Reusing a draw in many tuples preserves (3). Alternating the two coordinates gives
$$
 \boxed{\qquad
 \frac{\operatorname{Var}\widehat a}{p^4}
       \le C_0\sum_{j=1}^{4}(n\sqrt p)^{-j}
 \qquad}                                                          \tag{4}
$$
for an absolute $C_0$.

**What survives a repeated draw.** Choose two tuples independently and uniformly for counting purposes. Let $j$ be the number of common groups, meaning equality of the two indices in that group. With $j=0$ the reads are independent. With $j=4$ the mean square is at most $a\le p^2$. Otherwise fix either orientation in each tuple. The product of the corresponding $U$'s is at most four times the product of the $W$'s. Write every directed edge factor from pin $x$ to pin $y$ as $\sqrt{B_y(z)/B_x(z)}$ since the row factors telescope separately. If its draw is used once, integrating it gives $c(x,y)$. If a common source uses the **same draw** twice, with successors $y,y'$, its two factors integrate to $c(y,y')$. For identical target indices this equals one.

Thus we have a graph on $8-j$ independent pin variables. Begin with the two directed cycles. At a repeated draw remove the two outgoing edges of its source and insert one edge between the two targets. Delete any resulting loop. Forget directions and keep parallel edges. Distinct indices remain distinct vertices even if the observed rows happen to be equal.

**Cost of a graph.** Every nonshared vertex has degree two. Every shared one starts with degree four and loses two for its own repeated draw and two if both incoming edges cancel in a loop. Consequently all nonisolated vertices have degree at least two. With $r$ isolated vertices, the integral of the product of the remaining $c$'s is at most
$$
                         p^{(8-j-r)/2}.                               \tag{5}
$$
Indeed at a vertex of positive degree $d$ use the moment tensor $E_\nu v_x^{\otimes d}$. Its squared Hilbert norm is $E_{\nu^2}c(x,y)^d\le p$ by $0\le c\le1$. The scalar is obtained by contracting along every edge. Join two adjacent tensors by contracting **all** their mutual edges in one operation. The resulting Hilbert norm is bounded by the product of the two norms, by matrix Cauchy on the grouped indices. No self-loop is created, so repeat on each component. For infinite dimensional row space, project the $v_x$ to increasing finite dimensional subspaces with dense union. The resulting contractions converge by dominated convergence on each finite graph, since projected norms stay at most one. This proves (5) without a rank estimate.

**The lost vertices.** An isolated vertex requires a repeated draw at the vertex and at its shared predecessor. The two cycles must therefore have the same orientation, and the two sources are adjacent. This forces both coordinates of the two sums in $I$ to agree. For $j=1$ there is no such pair. For $j=3$ equality of sums is impossible because just one index differs. For $j=2$ there is at most one isolated vertex and the chance of equal sums conditional on the shared positions is $1/(n-1)$. The two remaining differences are independent uniform nonzero elements of $I$ and must be opposite.

Sharing $j$ groups costs at most $\binom4j n^{-j}$. Use (5) in the nonnegative joint means to bound the covariances. Without isolates this gives at most $4\binom4j(n\sqrt p)^{-j}$ after division by $p^4$. At $j=2$ the exceptional term costs at most $24n^{-2}p^{-3/2}/(n-1)$, absorbed by the $j=3$ rate. This proves (4), including the two orientation averages. If every group uses the first coordinate instead, two isolated vertices can occur already at $j=3$ by changing only the second coordinate of the remaining index. This defeats the counting argument. It does not prove a general lower bound on sampling.

## 4. Calibration and physical test

Use the independent pilot of [TT315 §2](tensor315.md), at sizes $4,16,64,\ldots$, and take the validation group size equal to the stopping size. Its variance and stopping proof works with this ratio by taking the probability of continuing below $1/64$ beyond a large enough fixed multiple of $1/\sqrt p$. Use fresh samples after stopping for both (4) and the TT315 pair read of $p$. At $n\sqrt p$ above a sufficiently large fixed constant both errors meet the targets by Chebyshev. Choose the pilot threshold large enough that stopping earlier has arbitrarily small specified probability, by the same geometric sum as in TT315. For every fixed $0<r\le 5/2$ the expected sum of the $r$-th powers of the sizes is $O(p^{-r/2})$ since $4^{5/2}/64=1/2$. This proves (2). For example, simultaneous errors as above give the lower
$$
 \frac{a}{p^2}\ge (1-\epsilon)^2\frac{\widehat a}{\widehat p^{\,2}}-\epsilon
$$
for $0<\epsilon<1$ on the success event. Raw entry log errors at most $\xi$ multiply each orientation read by factors within $e^{\pm8\xi}$ since $|\partial_{\log W}\log U|\le1$. The pair has the corresponding factor $e^{\pm4\xi}$. This stability assumes the original sampling law. A finite statistical test does not establish an asymptotic inequality.

At inverse spacing $m$ take even $b$ with $b/m\to B>0$, $M=2b$, $s=4b$. Proving
$$
                     E H\ge (79/100)p^2                               \tag{6}
$$
for all sufficiently late cutoffs on one interacting trajectory would give [SD311 (1)](drift311.md) **without** loss in the passage to its hypothesis. Keep the coupling fixed for side changes. On those inputs [UD311](unique311.md) gives [GA30.5](activation30.md#limits-and-discrimination) at sufficiently large logarithmic coefficient, and
$\|R_l^{w+h} f\|\le e^{-\kappa h/M}\|R_l^w f\|$
on all cubes $l\ge 2M$, centered vectors and integers $w,h\ge0$. Take stationary time, then the spatial limit at fixed cutoff, then convergence of means and translated positive-delay Grams on a total matched space with constants and strongly continuous translations. After comparison at two positive delays let the earlier delay decrease to zero. This would give vacuum simplicity and edge at least $\kappa/(2B)$ on that space. None of (6), an interacting total match or a general-group theorem has been proved.

The even massless grid of TT315 §4 violates **(6)** by (1), as does an arbitrarily rare independent sign whose retention over $b$ tends to one. The $11,9$ example of TT315 passes (6) since its ratio is $(1+10^{-8})/(1+10^{-4})^2$. An upper on the number of independent circles alone conceals the extra conditional and kernel costs in (2). The lower example of TT315 §3 uses a different oracle.

## 5. Source transfer and decision

[TT315 §5](tensor315.md) gives the separate primary reading record. In particular the Euclidean shared-index triangle (intro.tex 68–99) charges shared and independent labels differently. Adelic blocked comparison (main.tex 560–628) preserves prescribed seed groups, while simultaneous comparison (928–994) balances two compatible wirings with nonnegative weights. Here fixing an actual draw and changing its target in both products is what creates the new edge in (5). The two orientations in (3) share the pin law. The normalization identity does not follow from tensor price, rank or the arithmetic minor argument. The clause and facet choices in the Dedekind application (6065–6140) also have different roles before and after a change. For (4) the choice that matters is which indices coincide before integrating their values. Crediting a new independent coordinate after that integration gives a false variance bound.

Separately, the common Bessel period of the iterated lifts in [Alpöge's outline, p. 4 items 8–16](https://alpo.ge/remark.pdf#page=4) does not identify the two Wilson periods in (1). Each conditional replication here has its own draw cost. In the December project-zeros modules read through the unofficial mirror of [CP314 §3](sources314.md), M98999 uses nonnegative shares and charges the cutoff and scale displacement separately. The two costs here are the pilot and the reused observations. The proof of (4) uses neither that arithmetic input nor a divisibility or local-height hypothesis.

[OT315](one315.md) shows that one reused opposite row can have unbounded normalized variance even when the desired purity tends to one. Its lower bound also constrains deterministic assignments. Keep the two-coordinate rule when using conditional replication. Without such draws use the one-sided TT315 comparison or a direct full-period read. For the physical problem stop improving the sampling order alone. Attack the lower on the true mean in (6) or control the loss incurred by a lower estimate for it. The counterexample concerns variance and does not falsify (6).
