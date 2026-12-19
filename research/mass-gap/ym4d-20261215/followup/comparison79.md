# NC79. A vanishing fraction for a spatially nonlocal transfer

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working negative control, independent verification pending. The product of loop densities and separated label sets follow [FL64 §4](flow64.md), [SM35 §5](smoothing35.md) and [RS75](restart75.md). Here we average each density over the spatial group, choose the stationary marginal exactly and compare the **ordinary circle endpoints to the stationary chain endpoints**.

This addresses one possible inference from [EL79](likelihood79.md). Even positive transfer with a strictly positive smooth gauge-invariant kernel, uniformly bounded single-link log derivatives, spatial symmetries, time reflection and the momentum bound of (710) does not force a positive fraction in the limit of spatial tori. This example violates the Wilson finite-range Gibbs rule. Its entropy rates in growing boxes differ from those in its local weak limit. In particular it does **not** refute the proposed fraction for a single infinite Wilson state.

## 1. Translation-invariant densities

On a spatial torus of side $L$ a multiple of four use probability Haar on the spatial SU(2) links. Let $V=L^3$, $n=V/64$. At each base with coordinates multiples of four use the elementary $12$ square. Write $h_i$ for its real half trace. These $n$ variables are independent with symmetric, nonconstant law. Fix $0<b<1$. For a sign string $c$ use the probability density
$$
 p_{c,0}=\prod_i(1+b c_i h_i),\qquad
 p_c=|\mathcal G|^{-1}\sum_{g\in\mathcal G}p_{c,g}
$$
where $p_{c,g}$ is the transform by $g$ in the finite spatial group of translations and signed permutations of axes. Reversed links use the inverse, which does not change a reversed loop half trace. The group size is $48V$.

Take $M=\lfloor e^{\rho n}\rfloor$ independent uniform sign strings. For every pair of different labels and every two transforms with the same set of unoriented squares require at least $n/4$ differing signs after matching. For a fixed comparison the two sign strings are independent after the deterministic permutation. The probability of failure is at most $e^{-n/8}$ by the exponential moment bound of FL64. A union bound works for sufficiently small fixed $\rho>0$.

For any pair of different labels the Hellinger affinity between specified transforms is at most $\theta^n$ with $\theta<1$. With matching squares use $(E\sqrt{1-b^2h_1^2})^{n/4}$. Otherwise there is no matching square, since the bases in any given orientation form a full coset of the four-spaced sublattice. Each square in either list has an edge unused by the other list. Indeed it can share edges with at most one square of the other list by spacing, and distinct elementary squares share at most one edge. Integrating these private Haar variables gives $(E\sqrt{1+b h_1})^{2n}$, strictly below one to an exponential power by strict concavity. Use the larger of the two bases. The inequality $\sqrt{\sum a_i}\le\sum\sqrt{a_i}$ for nonnegative terms gives
$$
                    \int\sqrt{p_c p_d}\le 48V\,\theta^n
                    \quad(c\ne d).                                 \tag{1}
$$
Choose $\rho$ small enough that $\epsilon=M\,48V\,\theta^n$ decreases exponentially. Each $p_c$ is strictly positive, smooth and separately gauge and spatially invariant. Each fixed-order derivative of one factor in one link is bounded relative to that factor by a constant depending only on $b$ and the order. A link occurs at most once per product. The same relative bounds pass through the positive sum, and hence give bounded derivatives of the log in that link.

## 2. Exact stationary chain

Write $\pi=M^{-1}\sum p_c$. Given the current row $x$, choose label $c$ with probability $p_c(x)/(M\pi(x))$, then draw the next row independently from $p_c$. On Haar space the conjugated transfer and its label Gram matrix are
$$
 R(x,y)=\sum_c v_c(x)v_c(y),\qquad v_c=p_c/\sqrt{M\pi},
 \qquad D_{cd}=\int v_c v_d .
$$
Thus $R$ has positive kernel, bounded single-link log derivatives as above, positive semidefinite operator and Perron vector $\sqrt\pi$ with eigenvalue one. $D$ is a symmetric stochastic matrix. The off-diagonal sum in every row is at most $\epsilon$ by (1), since $p_c p_d/\sum p_i\le\sqrt{p_c p_d}$. In particular its eigenvalues, the nonzero eigenvalues of $R$, lie in $[1-2\epsilon,1]$ for large $L$. The stationary two-sided path is reversible with identical independent halves given its central row, and bond positivity follows by pairing through $R$. Any nonzero spatial momentum is killed in one step because the range consists of translation-invariant functions. Thus the cone inequality $R\le\exp(-2\operatorname{arsinh}(|1-U|/2))$ holds for each unit spatial shift $U$. This verifies no higher-dimensional reflection or spatial conditional-law property.

At separation $j\ge1$ write $q$ for the stationary endpoint density, $G=\log\operatorname{Tr}R^{2j}$, and $I$ for the stationary mutual information of the two rows. Their joint density is
$$
                     q(x,y)=M^{-1}\sum_{c,d}
                          p_c(x)(D^{j-1})_{cd}p_d(y).
$$
In particular $q\le M\pi(x)\pi(y)$. The two endpoint labels are uniform with transition $D^{j-1}$, so disagreement probability is at most $(j-1)\epsilon$. Given either label, maximum likelihood from a single row errs with probability at most $\epsilon$ by (1), integrating the wrong-choice region against the geometric mean. The same initial label can therefore be recovered from the two rows separately with errors at most $\epsilon,j\epsilon$. For a uniform label with error probability $u$, conditional entropy is at most $h_2(u)+u\log M$ by first revealing the error bit, with $h_2$ binary entropy. For $j\epsilon<1/2$ this gives
$$
 I\ge \log M-2[h_2(j\epsilon)+j\epsilon\log M].
$$
Indeed the information of the first row with the label loses at most the conditional entropy of the label given the second row when the second row alone is used instead.

For the stationary chain $q=\sqrt{\pi(x)\pi(y)}R^j(x,y)$ exactly. The endpoint divergence from the ordinary circle of period $2j$ is consequently $G-I$, as in EL79 (2) with zero error. Since $G\le\log M$ we have
$$
 0\le G-I\le 2[h_2(j\epsilon)+j\epsilon\log M].
$$
At each fixed $j$, and even for $j$ up to a sufficiently small exponential in $n$, both $G/V$ and $I/V$ tend to $\rho/64$ and the divergence divided by $G$ tends to zero. The information log ratio has upper bound $\log M$ pointwise, so its shortfall from that value tends to zero in mean even **before** division by volume. This is no artifact of exceptional endpoint pairs dominating the mean.

## 3. The order of limits can be checked locally

One may choose the strings so the local weak limit of the stationary chain is independent Haar on all spatial links at all times. For each bounded continuous local row function $F$, the average of $\int F p_c$ over a random string is its Haar integral. Its variance over the string is $O_F(1/n)$. In the group average, only the signs of the squares meeting the fixed support can matter. For each transform there are $O_F(1)$ other transforms using a common sign, by the finite rotation group and spatial translations. All other covariances vanish. The mean squared error averaged over the $M$ strings therefore tends to zero in expectation. Impose this convergence for a countable dense family of local tests by increasing finite lists sufficiently slowly, using Markov and the preceding high-probability distance condition.

For any fixed finite stretch the labels change with probability tending to zero. Conditional on a constant stretch of labels, intermediate rows are independent with densities $p_c^2/(D_{cc}\sum_i p_i)$, and the end rows have density $p_c$. The intermediate densities differ from $p_c$ in total variation by at most $1-D_{cc}$ since the unnormalized densities are bounded above by $p_c$. The initial label is uniform before discarding the changing paths. Products of finitely many local tests now converge to the product of Haar means by telescoping with the averaged error estimate. This establishes the asserted local limit. Independent Haar time links may be included throughout.

The local limit has zero information between distinct rows, whereas the volume-first stationary calculation above retains an extensive label. The comparison therefore cannot be substituted for (721)–(724) and the uniform Wilson seam estimates. It rules out deriving the requested fraction from the finite transfer spectrum, symmetry and smoothness alone.
