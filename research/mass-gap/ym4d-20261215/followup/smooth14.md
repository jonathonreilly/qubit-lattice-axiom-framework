# Smooth residual from the signed product at each merge

OpenAI Codex smooth residual worker, 15 December 2026. Working estimate in the pure four-dimensional isotropic $SU(2)$ Wilson model under (J9.1) of [joint9](joint9.md). We combine a plane perimeter estimate with a local Ward identity at each small merge of dyadic squares. This avoids comparing all elementary quadruples from the filling at once.

## Result

Fix $l>0$ and $r\ge 5l/8$. Take large $m$, $\lambda=\sqrt\beta\ge\Lambda=m^l$, $R\asymp m^r$ dyadic, $T$ dyadic comparable to $\sqrt\Lambda$ and at most $\sqrt\Lambda$. Use the deterministic binary tree frame of [signed11](signed11.md) on a patch of size $O(R)$ with fixed ample margins. For any one face orientation $ij$ let $q$ be a deterministic scalar test supported in a box of radius $R$ there, with
$$
 |q|\le C R^{-4},\qquad |\nabla_i q|+|\nabla_j q|\le C R^{-5},
 \qquad |\nabla_i\nabla_j q|\le C R^{-6}.
$$
Then, allowing fixed powers of $\log(2m)$ and taking the even period sufficiently large at fixed passing parameters and $m$,
$$
    \left\|\sum_x q(x) F_{ij}(x)\right\|_2
          \lesssim \Lambda^{-1/4}(R^{-1}+\lambda^{-1}).            \tag{Q14.1}
$$
This is uniform in the choice of deterministic test. It does not put a maximum over tests or centers inside the expectation. Fixed color components and sums over the six orientations are allowed. The singleton residuals from the signed11 decomposition meet the mixed difference assumption. Indeed, on the cutoff annulus they are sums of one cutoff difference times a shifted first difference of the Green kernel. The next two differences use the cutoff derivatives through order three and the Green estimates of [ward10](ward10.md), giving exactly $O(R^{-6})$.

Use (P13.3) of [mart13](mart13.md) through order 128 with a maximum length allowing the working patch and the auxiliary grids in [perimeter13](perimeter13.md). This is the reason for taking a sufficiently large even period. By the proof of (A13.1) there, one has
$$
         \|1-W(u,v)\|_4\lesssim
                 \lambda^{-1}\sqrt{uv/\min(u,v,T)}.                \tag{Q14.2}
$$
For clarity apply the plane argument only for largest side $s\le T$, using $\lambda\ge s^2$. Then use the two Perron comparisons at sampling step $T$ with the shorter remainders. Thus the logarithms involve $m$ even when $\lambda$ is arbitrarily large compared with $m$. The length bound in (P13.3) can be chosen as a large fixed multiple of $R+T^{3/2}$. All subsequent expectations use the same normalized Wilson law.

## Rectangle summation and the partial nodes

Within each planar section of an aligned side-$R$ four-cell write $q$ as a weighted sum of indicators of rectangles from the section's lower corner. Extend the restriction of $q$ by zero beyond the two upper sides. The coefficients of the rectangles ending at $(a,b)$ are the forward mixed differences of the restriction there, by two telescoping sums. Their absolute sum is $O(R^{-4})$ per section since the interior costs $O(R^2R^{-6})$, the last row and column cost $O(RR^{-5})$ and the corner costs $O(R^{-4})$. There are $O(R^2)$ sections. This step avoids a loss from absolute summation of the oscillation on small squares.

For each rectangle split its basepoint set recursively along the dyadic grid of its section down to single faces. At each node use the four-child identity in [stokes11](stokes11.md) on the intersected rectangle. The same side cancellations apply to unequal side lengths and empty children can be omitted. Write $H$ for the boundary holonomy rooted by the original tree at the lower corner. The signed field sum on the rectangle equals $\lambda\operatorname{Im}H$ plus the sum over merges of
$$
       E=\lambda\Big(\sum_i\operatorname{Im}H_i
                         -\operatorname{Im}H_{\rm parent}\Big),
$$
where $H_i$ are its child boundaries. The leading rectangle term summed with the above coefficients costs $\lesssim 1/(R\sqrt T)$ in second norm by (Q14.2), as $R\ge T$.

For a merge inside an aligned square of side $d$ let $Z_i$ be the loop changing from child frame to parent frame along the connecting sides. In particular $H_{\rm parent}$ is an ordered product of $Z_i H_i Z_i^{-1}$. At full and partial nodes alike, each $W$ among $Z_i,H_i$ satisfies
$$
 \|1-W\|_4\lesssim g(d)/\lambda,\qquad
 g(d)=\sqrt d+d/\sqrt T,\qquad \|1-W\|_p\lesssim d/\lambda
 \quad(2\le p\le 16).
$$
For $Z_i$ cancel the common prefix to the side-$d$ four-cell. The remaining paths to the child basepoint use at most logarithmically many segments of length at most $d$ each, including the connecting sides. Sort them by axis, with each exchanged rectangle estimated by (Q14.2) at order four and (P13.3) at the other orders. The outside conjugation preserves norms. A child boundary alone uses just the rectangle estimates, including when a bounding edge lies on the far side of the cell.

The product and conjugation error estimates of stokes11 give $\|E\|_2\lesssim g(d)^2/\lambda$. At most $O(R/d)$ nodes of size $d$ are partial for each rectangle by counting boundary intersections. Their combined cost after summing sections and rectangle coefficients is
$$
          \lesssim R^{-2}\sum_{d\le R}\frac R d
                    \frac{d+d^2/T}{\lambda}
          \lesssim \frac{1/R+1/T}{\lambda}
$$
where all size sums are dyadic.

For full nodes the merge depends only on the aligned square, independent of the containing rectangle. Sum the coefficients first. Thus at size $d$ there are at most $C R^4/d^2$ full squares each carrying a deterministic coefficient of absolute value at most $C R^{-4}$. At $d\ge\sqrt T$ the cost is $\lesssim (1/d+1/T)/\lambda$ at each size. This leaves the full nodes of smaller size.

## Quadratic part of a small full merge

Take $d\le\sqrt T$. Up to a bounded number of summands with fixed numerical coefficients, the second-order expression for $E$ has terms
$$
                 \lambda^{-1} A\times B ,
$$
where $A=\lambda\operatorname{Im}H_i$ is a child boundary and $B$ is either a different scaled imaginary child boundary or a scaled imaginary discrepancy loop $\lambda\operatorname{Im} Z_j$. The total remainder has second norm $\lesssim d^3/\lambda^2$. Indeed expand the ordered product of conjugated children through order two in the imaginary parts. A conjugation acts on the deviation from one alone, with its leading correction the commutator, twice the cross product. Pairwise products of imaginary parts give the other cross products. Real parts minus one are negative half squared deviations. Terms beyond second order therefore contain at least three deviations, which are bounded in second norm as products using the sixth norm of each and boundedness for any further occurrences. The remainders summed with the deterministic weights cost $\lesssim d/\lambda^2$ per size, sufficiently small for (Q14.1).

For $U$ the corresponding child square, let $A_0=\sum_{x\in U}F_{ij}(x)$. The basic area moment estimate gives
$$
          \|A-A_0\|_4\lesssim d^2/\lambda .
$$
Indeed at order four each internal correction uses two eighth norms from (P13.3) and the areas add at each generation. Using $\|B\|_4\lesssim\sqrt d$, the cost of replacing $A$ by $A_0$ in the entire weighted sum at this size is $\lesssim d^{1/2}/\lambda^2$. In particular $\|A_0\|_4\lesssim\sqrt d$. It is important to leave $B$ as a **single** holonomy insertion.

## Separated merges

For each scalar component $J$ of $A_0\times B$ we have $\|J\|_2\lesssim d$. Let $J'$ be such a component at another size-$d$ square in the same orientation, possibly on a different parallel plane, whose four-cell is at maximum-norm distance greater than $10T$. We claim
$$
                   |\mathbb E[JJ']|\lesssim d^4/T .               \tag{Q14.3}
$$
For each face $x\in U$ in the first factor, expand the cross product into terms with components $F_x^a B^b$ for **different** colors $a,b$. Use the changed frame and singleton test of [wick13](wick13.md), with radius $T$ and variation color $a$. Specifically, take a local grid of side $32T$ with lower coordinates $c_i-16T-d$ where $c$ is the side-$d$ four-cell corner of the first square. With local paths $P_v'$ and original paths $G_v$, use
$$
                    H_v^*=G_c(P_c')^{-1}P_v'.
$$
This agrees with $G_v$ on the first side-$d$ cell. That cell and its upper neighbors are in one side-$4d$ local cell. The local seam sizes $s_y$ in this grid satisfy $\sup_x\sum_y K(y-x)s_y\lesssim T$ by seam counting, as in (P13.6), with $K(z)=(1+|z|)^{-3}$. The divergence is bounded by a constant since only the two extra paths can use the varied edge in its own frame, and their kernel sums are bounded as in [double13](double13.md). This uses only the path calculation there.

Take the multiplier $B^b J'$ in this singleton Ward identity. Its $4/3$ norm is $\lesssim d^{3/2}$. The smooth residual has fourth norm $\lesssim 1/T+1/\lambda$ by the aligned area argument (P13.5) at order four. A common frame rotation preserves the norm of the full vector sum. The action and cube errors per local site have fourth norm $\lesssim s_y/\lambda$ by the bounded words of (W11.4), (P13.3) and Hölder, so their integrated cost before the multiplier is $\lesssim T/\lambda$. The divergence costs $O(1/\lambda)$ before the field factors. Thus all these terms for the chosen face are $\lesssim d^{3/2}/T$ since $T^2\le\lambda$.

Here are the derivatives of the multiplier, including the Ward prefactor $1/\lambda$.

* For $J'$ no direct insertion on the distant cell is possible, since the singleton potentials are supported within $3T$ of $x$. Each rooted loop in that cell is the conjugate by the path to its cell corner of a local loop, and each $F$ has the same common prefix. Thus the derivative of $J'$ comes only from the rotation by this prefix. Its second norm before division by $\lambda$ is $\lesssim d$, since the path sum against $K$ is bounded, the rotation acts on the whole cross product, and $\|A'_0\|_4,\|B'\|_4\lesssim\sqrt d$. This costs $\lesssim d^{3/2}/\lambda$ when paired with $B^b$.
* For $B$ remove its common prefix to $c$. Differentiation of that prefix contributes a commutator costing $\lesssim\sqrt d/\lambda$ in second norm. In the remaining closed path there are $O(d)$ edges, all with endpoints in the first side-$d$ cell or on its upper faces. Each link in the local frame has deviation of second norm $\lesssim d/\lambda$ by the side-$4d$ geometry. Each physical insertion, transported into the root frame along the preceding part of the loop, has generator equal to the prescribed color $a$ times the scalar kernel, up to conjugation by the preceding framed links. Reverse edges include the inverse link in that prefix. The sum of absolute kernel values on the loop is bounded by a constant since there are only a bounded number of monotone subpaths. Replacing all framed links by identity in these insertions costs $\lesssim d^2/\lambda$ in second norm by telescoping. The remaining insertion in $B$ is parallel to $a$, so it vanishes in component $b$. This calculation differentiates the original physical path, using the local frames only to evaluate the inserted generators. The resulting cost against $J'$ is $\lesssim d^3/\lambda$.

All estimates are for the same normalized integral. Summing the $O(d^2)$ face choices gives $\lesssim d^{7/2}/T+d^5/\lambda\lesssim d^4/T$, proving (Q14.3). A same-color product would leave a direct derivative and could have a nonzero disconnected part.

## Final summation

Each full square of size $d$ has at most $C T^4/d^2$ partner squares in four-cells within $10T$. On these pairs use the direct second norm bounds on $J,J'$. For all other pairs use (Q14.3). Squaring the sum with weights $O(R^{-4}/\lambda)$ and taking the square root gives a cost at this size of
$$
       \lesssim \frac1{\lambda}
          \left(\frac{T^2}{dR^2}+\frac1{\sqrt T}\right)
             \lesssim \frac{1}{\lambda\sqrt T},
$$
because $R\gtrsim T^{5/4}$. This proves (Q14.1) by summing the sizes, including the leading and partial rectangle terms. In particular $l=1.35,r=1.28$ give exponent $-1.6175$ for the second norm up to logarithms.

The [finite checks](smooth14.py) test the partial sums, merge counts, color cancellation and powers. The comparison uses a common field and requires no independent sampling. Replacing $J'$ by its counterpart on a new draw could remove the disconnected term but would not estimate the required product. Independent repetitions of a bounded characteristic comparison instead cost up to the number of repetitions times the original error. The linear massless exact Gaussian control also obeys a smooth bound, since its projected variance is at most $\|q\|_2^2=O(R^{-4})$. Thus this estimate by itself neither proves a gap nor proves nontriviality in a matched continuum construction.
