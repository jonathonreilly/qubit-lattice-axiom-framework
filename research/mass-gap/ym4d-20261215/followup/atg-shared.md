# A shared classical index on one ordinary Wilson circle

Working argument by the OpenAI Codex lead, 15 December 2026. The [arithmetic tensor geometry manuscript](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex) treats a shared index as a basic tensor. Here the index must be visible in the original probability law. Free changes of basis could destroy that law. The argument below uses positive kernels, Hilbert space distances and randomized rounding. It needs no arithmetic comparison theorem.

**Result.** The three-sum test with an inverse polynomial tolerance can be replaced, up to a change of exponent, by the existence of a balanced label for two opposite slices of a *single* ordinary circle. Given that common label the slices must be nearly independent. The label is a function of one bare spatial slice and may be arbitrarily complicated. Both directions are quantitative. This gives a test for the missing estimate. It does not prove the existence of appropriate labels at weak coupling.

## One-circle functional

Use [the two-slice conventions](cube.md) at finite cutoff. Let $K=T^m$ be the homogeneous positive semidefinite symmetric transfer with nonnegative kernel, $Z_j=\operatorname{Tr}K^j$, $P(dx,dy)=K(x,y)^2dx\,dy/Z_2$ and $\mu=P_X=P_Y$. The spatial reference measures $dx,dy$ are probability Haar. Define the symmetric kernel $k$ on $L^2(\mu)$ by
$$
 k(x,y)=\sqrt{\frac{dP}{d(\mu\otimes\mu)}(x,y)} .
$$
It is unitarily equivalent to $K/\sqrt{Z_2}$, is positive semidefinite and has $\|k_x\|_2=1$ for almost every row. Zero marginal sets can be discarded. In what follows the Hilbert–Schmidt norm is denoted by $\|\cdot\|_2$, the operator norm by $\|\cdot\|_{\rm op}$. Use independent $\mu$ draws in every expectation denoted $\mathbb E$.

For $R\ge1$ real and a measurable finite label $F$ with probabilities $p_a$, write $\chi(x,y)=1_{\{F(x)=F(y)\}}$. Test
$$
 \mathcal E_R(F)=\|k-\sqrt R\,\chi\|_2^2
  =1+R\sum_a p_a^2-2\sqrt R\int_{\{F(x)=F(y)\}}\sqrt{dP\,d(\mu\otimes\mu)}.       \tag{T1}
$$
The integral is an affinity restricted to an event, defined by any common dominating measure. No other physical time extent is in (T1). One can also compute it by conditional one-link affinities as in cube.md. At zero cost all positive $p_a$ equal $1/R$, so $R$ is an integer. The law then samples one label uniformly and draws the two configurations independently conditional on that label. The normalized kernel in the orthonormal indicator bases is the $R$-dimensional copy tensor divided by $\sqrt R$.

More generally, put $Q(dx,dy)=\chi(x,y)d\mu(x)d\mu(y)/p_{F(x)}$ on positive labels. The cost controls the squared distance to its square root by $4\mathcal E_R(F)$, since reverse triangle on each row gives $\sum p_a(1-\sqrt{Rp_a})^2\le\mathcal E_R(F)$. It also bounds $P(F(X)\ne F(Y))$ directly. Merely predicting a label would leave the within-label dependence unrestricted.

## From the shared index to the gap criterion

As before $H=Z_2^2/Z_4$ and $D=H(1-Z_3^2/(Z_2 Z_4))$. Let $d=D/H$. The exact identities
$$
 H^{-1}=\operatorname{Tr} k^4,\qquad
 d=\min_b\|k-bk^2\|_2^2=1-H(\operatorname{Tr} k^3)^2               \tag{T2}
$$
use operator composition. Assume the label count is at most $2R+1$, $p_a\le3/R$ and $E=\mathcal E_R(F)\le1/2$. Then
$$
                    H\le12R,\qquad D\le C R E(1+R E).              \tag{T3}
$$

Indeed $B=\sqrt R\,\chi$ has rank at most $2R+1$. Projection onto its range captures squared Hilbert–Schmidt mass at least $1-E$ of $k$. Cauchy–Schwarz against $k^2$ gives the first estimate. The nonzero eigenvalues of $B$ are $\sqrt R\,p_a$, so $\|B\|_{\rm op}\le3/\sqrt R$ and
$$
 \|B-\sqrt R\, B^2\|_2^2
  =\sum_a Rp_a^2(1-Rp_a)^2\le3(1+\sqrt3)^2 E.
$$
By the ideal property, $\sqrt R\|k^2-B^2\|_2\le(6+\sqrt{RE})\sqrt E$. Use the trial $b=\sqrt R$ in (T2).

Consequently for a sufficiently large absolute $A'$ it suffices to find a fixed $R$ and labels as above with ordered limsup $\mathcal E_R(F)\le(2R)^{-A'}$ on one physical cube. Take the same matched trace limits as [the polynomial argument](polynomial.md). This proves its (C1) after enlarging the exponent. Labels need not survive the continuum limit. The condition also permits a sequence with bounded $R$ and cost tending to zero.

## The converse by rounding rows

For sufficiently small $D$ the actual finite Wilson pair law admits a label with at most $2H+1$ values, each of mass at most $3/H$, such that
$$
                         \mathcal E_H(F)\le C\sqrt D .             \tag{T4}
$$
The constants do not depend on the dimension or the rank. The nonatomic marginal is used below for splitting small exceptional sets. The proof also applies to any nonnegative, symmetric, positive semidefinite kernel in the conventions above with nonatomic marginal.

Let $u(x,y)=\langle k_x,k_y\rangle\in[0,1]$, the kernel of $k^2$. By (T2)
$$
 \mathbb E\, u^2=1/H,\qquad
 \|k-\sqrt H\,u\|_2^2=2(1-\sqrt{1-d})\le2d.
$$
Write $\lambda=\|k\|_{\rm op}$. Since $1/H\le\lambda^2\operatorname{Tr}k^2=\lambda^2$, the minimizing $b=\sqrt{H(1-d)}$ in (T2) satisfies $|1-b\lambda|\le\sqrt d/\lambda\le\sqrt D$. Hence
$$
 H\,\mathbb E\,u(1-u)=H\|k1\|_2^2-1
    \le H\lambda^2-1\le \frac{(1+\sqrt D)^2}{1-d}-1\le C\sqrt D.    \tag{T5}
$$
This use of the largest singular value turns a spectral statement into near-binary similarities for actual configurations.

Call $x$ good if
$$
  1/2\le H\int u(x,y)^2\,d\mu(y)\le2,\qquad
  H w_x\le1/64,\qquad w_x=\int u(x,y)(1-u(x,y))\,d\mu(y).
$$
The bad set has mass $O(\sqrt D)$ by (T5), the row reverse triangle inequality and Markov's inequality. Distances are $l(x,y)=\|k_x-k_y\|_2=\sqrt{2-2u(x,y)}$. Every good point has a closed ball of radius $1/2$ with mass between $c/H$ and $3/H$. Indeed outside the ball $u<7/8$, so $u^2\le7u(1-u)$. Inside, $u^2\ge(7/8)^2$.

Draw independent pivots with law $\mu$. Give each good point the label of the first pivot within distance $1/2$. This is defined almost everywhere for almost every sequence by the lower mass bound and Fubini. A label has diameter at most one. For a pair of good points at distance at most $1/8$, their labels can differ only if the first pivot hitting the union lies in the symmetric difference. There its distance from $x$ belongs to $[3/8,5/8]$, so $u(x,z)(1-u(x,z))$ is bounded below by a positive absolute constant. The conditional probability of a split is at most $C H w_x$. Integrate over such $y$, whose total mass for each good $x$ is at most $3/H$. For pairs at distance greater than one the labels differ, and $u^2\le u(1-u)$. On the remaining middle interval $[1/8,1]$ the function $u(1-u)$ is bounded below. For unsplit close pairs $(1-u)^2\le u(1-u)$. Together these facts give, for some choice of pivots,
$$
 H\int_{\rm good\times good}(\chi-u)^2\,d\mu\,d\mu\le C\sqrt D .
$$

Assign the bad points separate labels of mass at most $1/H$, possible by nonatomicity. On pairs with at least one bad point the squared mass of $k$ is at most twice the bad probability, by the unit row norms. The squared mass of $\sqrt H\chi$ there is at most the bad probability. Thus $\|k-\sqrt H\chi\|_2^2\le C\sqrt D$ for this countable partition.

For the final finite grouping, reverse triangle on rows gives $\sum p_a(1-\sqrt{Hp_a})^2\le C\sqrt D$. Therefore the labels of mass below $1/(2H)$ have total mass $O(\sqrt D)$. Merge only these, filling groups to $1/(2H)$ and stopping at most at $1/H$ with possibly one smaller remainder. The change in the squared Hilbert–Schmidt distance between the two scaled indicator kernels is at most that small total mass, since new agreements are internal to such groups. For each unchanged good label, fix a good member $x$. Every member $y$ has $u(x,y)\ge1/2$ by diameter one, so $1\le u^2+3u(1-u)$. The mass of that label is therefore at most $(2+3/64)/H$. There are at most $2H+1$ labels after merging. This proves (T4).

In particular, on finite meshes where the cost needs to fall faster than every inverse power, this is a two-way translation up to polynomial losses. For a limiting $H$ one may enlarge $R$ infinitesimally or work with a bounded sequence of label counts and the varying $H$ at each cutoff. Only (T3) is needed for sufficiency.

## A test using one circle with no square roots of densities

For the same finite label set, let $e=I(X:Y\mid F(X))$ under $P$, $a=P(F(X)\ne F(Y))$ and $b=\sum_j p_j(1-\sqrt{Rp_j})^2$. Then
$$
               \mathcal E_R(F)\le3(e+2a+b).                       \tag{T6}
$$
Indeed put $G(dx,dy)=\mu(dx)P(dy\mid F(x))$. The squared distance between the square roots of $P,G$ is at most $e$ by Jensen applied to their affinity. The $L^1$ distance between $G$ and the label-product law $Q$ equals the $L^1$ distance between the laws of $(F(X),Y)$ and $(F(Y),Y)$ under $P$. Both measures use the same conditional distribution of the first slice within a given label. Coupling by the original pair bounds this distance by $2a$, hence also bounds the squared distance of the square roots. The remaining squared distance between the square root of $Q$ and $\sqrt R\chi$ in marginal units is exactly $b$. The triangle inequality proves (T6). The first term can be expanded into a sum of one-link conditional information losses by the chain rule in cube.md. This is only a sufficient direction. Small Hellinger error need not control relative entropy.

## A bounded version with a converse

Keep $G,a,b$ as above. Set $\ell=\int(\sqrt{dP}-\sqrt{dG})^2$. In this normalization each conditional squared Hellinger distance lies in $[0,2]$. Then
$$
           \tfrac13 \mathcal E_R(F)
            \ \le\ \ell+2a+b\ \le\ 19\mathcal E_R(F).                 \tag{T7}
$$
The first inequality repeats (T6) without the entropy bound. For the second, let a channel keep $Y$ and resample $X$ independently from $\mu$ within its label. It sends $P$ to $G$ and fixes $Q$. Hellinger distance contracts under a common channel by Cauchy–Schwarz on each output fiber. Thus the distance between $P$ and $G$ is at most twice that between $P$ and $Q$. The squared latter distance is at most $4\mathcal E_R(F)$ by (T1) and the row bound. Use $a,b\le\mathcal E_R(F)$ to finish. In particular one can work with bounded losses even if an exceptional event leads to unbounded conditional information.

To see the local terms, reveal $Y$ in any order of its links or disjoint blocks. For a fixed $X=x$ let $P_i,G_i$ be densities of the first $i$ reveals given $x$ and let $h_i$ be the squared Hellinger distance between the two laws of the next reveal given this prefix. At zero prefix affinity the choice of conditionals has no effect. For $L$ reveals,
$$
 \ell=\sum_{i=0}^{L-1}\int d\mu(x)\int
       \sqrt{P_i(y_{\le i}\mid x)\,G_i(y_{\le i}\mid x)}
                  \ h_i(x,y_{\le i})\,dy_{\le i}.                 \tag{T8}
$$
Indeed each integrated summand is twice the drop in prefix affinity. The empty prefix has affinity one. Under $G$ the conditional uses just $F(x)$ and the prefix. Under $P$ it uses the full slice $x$ and the prefix. The nonnegative terms in (T8) are losses in the prediction of one block, with potentially nonlocal conditioning. Bounding them separately by the same constant would cost the number of blocks.

A further option avoids computing the label-conditioned mixture. Take $X'$ an independent draw within the label of $X$ and let $J$ be the average squared Hellinger distance between the laws of $Y$ given $X$ and given $X'$. Then
$$
                         \ell\le J\le 2\ell .                         \tag{T9}
$$
The first inequality is convexity in the second argument. For the second, condition on the label. In the Hilbert space of square roots of densities the mean squared pair distance is twice the variance. That variance is bounded by the mean squared distance to any fixed vector, in particular the square root of the conditional mixture. This argument works for each label before averaging. Formula (T8) applies to $J$ as well by taking the two fixed boundary laws before averaging over the pair. This leaves an estimate comparing two actual Wilson boundary conditions drawn in the same class. The relevant pair measure is $Q$ even though the background model has law $P$.

## Why this helps and where it stops

The target is a geometrically constrained approximation by a shared index. It is insensitive to the names of sectors. The decoding uses the original slice probabilities. A basis change that flattens an arbitrary invertible matrix is irrelevant here. The new task is to bound the sum of conditional prediction losses within labels and the errors on their weights. A proof that the labels exist on well-separated physical slices with the required accuracy would still be a substantive dynamical result. The construction by pivots uses the unknown defect and is not that proof.

The [finite checks](atg-shared.py) exercise operator composition, the loss from unbalanced labels, the reverse triangle inequality, and the pivot split bound. They do not verify the continuum inputs.
