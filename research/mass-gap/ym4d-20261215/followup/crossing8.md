# An exact countable crossing for the shifted Wilson trace

OpenAI Codex shift worker, 15 December 2026. Unlike the [single-layer separator](blocks8.md), a symmetric positive factorization of **one crossing** yields equality on a countable alphabet. The cost of this version is a larger bit budget at large $\beta$. Both constructions keep each actual Wilson normalization. Neither gives the required lower bound as the physical aspect grows.

## Positive features

For unit quaternions $x,y\in S^3$, the Wilson crossing factor is $K(x,y)=e^{\beta(x\cdot y-1)}$. Use eight coordinates indexed by $j=1,\ldots,4$ and $\sigma\in\{-1,1\}$, and a count vector $a\in\mathbb N_0^8$. Put
$$
 c_a(x)=e^{-5\beta/2}
  \prod_{j,\sigma}\frac{(\beta/2)^{a_{j\sigma}/2}(1+\sigma x_j)^{a_{j\sigma}}}
                         {\sqrt{a_{j\sigma}!}} .
$$
Then $\sum_a c_a(x)c_a(y)=K(x,y)$ exactly. Indeed summing the positive Taylor series gives the exponential of $-5\beta+\beta(4+x\cdot y)$. In particular $\sum c_a(x)^2=1$. Conditional on $x,y$, the normalized features have independent Poisson counts of means $\beta(1+\sigma x_j)(1+\sigma y_j)/2$.

Use the finite isotropic $SU(2)$ Wilson transfer on a spatial $n^3$ torus with $n\ge4$, $\beta>0$, period $2m\ge4$. For all $3n^3$ spatial links take tensor products of these features, regarded as the columns of $F$ from counting $\ell^2$ to the Haar slice space. This operator is Hilbert–Schmidt with squared norm one. With $P$ the orthogonal Haar gauge average and $W$ multiplication by the spatial half weight, set $C=WPF$. Then the unnormalized transfer is
$$
 T=CC^*,\qquad R=C^*C ,
$$
the ordinary crossing flanked by the two equal spatial factors. In fact $FF^*$ commutes with the gauge group since its kernel is unchanged by simultaneous endpoint gauge rotations, so the extra projection has no effect. The actual temporal link integration can be implemented by averaging **independent** gauge variables on the two sides of the crossing, whose relative transformation is Haar at each vertex. Use the transported links in the Poisson rule. Thus both $C$ and $R$ have nonnegative entries or kernels, and spatial translations intertwine their respective actions by simple permutations. There is no need to represent a gauge rotation as a nonnegative transformation on the counts.

## Antipodal count pair

Introduce one count array on each temporal crossing by this rule. Integrating the slices gives the ordinary periodic weight $\prod_t R(a_t,a_{t+1})$. All rearrangements are justified by nonnegativity, or by the trace ideals for the operator identities. The joint law on crossings $0,m$ is consequently
$$
 J(a,b)=\frac{R^m(a,b)^2}{\operatorname{Tr}R^{2m}}.
$$
For any spatial translation $g$, take the affinity with translation on just the second crossing. Then
$$
 \boxed{\quad \sum_{a,b}\sqrt{J(a,b)J(a,gb)}
    =\frac{\operatorname{Tr}(R^{2m}U_g)}{\operatorname{Tr}R^{2m}}
    =\frac{\operatorname{Tr}(T^{2m}U_g)}{\operatorname{Tr}T^{2m}} .\quad} \tag{CR8.1}
$$
Here $U_g$ acts in the appropriate space, and replacing $g$ by its inverse has the same real trace. The first equality uses nonnegative entries of $R^m$ and matrix multiplication. The second uses intertwining and cyclicity, with no top-eigenvalue convention needed. In particular this is an exact discrete version of the successive-block problem without a heat assumption. Independent draws of the two arrays instead give affinity one. Multiplying $h$ fresh joint laws raises the affinity to the $h$th power. Gluing them on the first array without the conditional denominators changes its weight to its $h$th power before renormalization, as in [the gluing obstruction](glue7.md).

A mere positive factorization by two **different** functions like the dyadic split in [blocks8](blocks8.md) does not justify the square above. For a parent cell with children of equal weights and means $f_1,f_2$, the mean of the outer squares equals the outer square of the mean plus that of $(f_1-f_2)/2$. This last term can have negative entries, already for $f_1=(2,1), f_2=(1,2)$. The symmetric nonnegative terms here avoid that obstruction.

## Finite truncation and remaining estimate

Put $N=n^3$. The total count conditional on the fields and the two frame choices on a crossing has mean at most $15\beta N$ and is Poisson. Cap each array at total count
$$
 K=\left\lceil15(e-1)\beta N+2N\right\rceil
$$
using a single flag beyond it. The moment at exponent one gives an overflow probability at most $e^{-2N}$ per crossing. Hence the finite affinity exceeds the ratio in (CR8.1) by at most $4 e^{-N}$, by the common-alphabet square-root estimate of [blocks8](blocks8.md). The number of symbols is $1+\binom{K+24N}{24N}$ by weak compositions, with logarithm $O(N\log(2+\beta))$. No assumptions on the growth of $\beta$ or on $M_m$ are needed here.

An ordered lower limit at least $2/\sqrt q$ for this capped affinity on the special shifts suffices in [the aligned growth argument](aligned7.md) in place of test A, retaining the common starting heat bound and physical hypotheses. A next attack is to exploit the nonnegative Poisson count weights **after** projecting the gauge orbits. Signed character coefficients cannot simply be counted as positive configurations. The [finite controls](crossing8.py) check the normalization, cyclic identity and the failure of the parent-cell split.
