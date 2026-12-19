# VP69. A bound proportional to the square root of the remaining information

19 December 2026 UTC. Input 39c704605. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof. Independent verification open.

Use the ordinary Wilson experiment, notation and logarithmic convention of [FP69](force69.md). Set
$$
 m=\min(s,d,\beta^{1/3}),\qquad
 \delta=I(A;Y\mid X,Z)/N,\qquad
 \Sigma=\operatorname{Cov}(u_A\mid X,Z).
$$
Here $A$ includes the original temporal links of the first step. For sufficiently large $\beta,s,d$,
$$
 \boxed{\displaystyle
   \frac{E[p^t\Sigma p]}{\beta^2 N}\lesssim m^{-4},
       \qquad
   \frac{j(0)}{\beta}\lesssim m^{-2}\sqrt\delta .}                  \tag{1}
$$
In the second inequality there is **no additive term**. This retains the gain in FP69 for arbitrarily small signals. By [PA66 (3)](pair66.md), writing $G_l$ for log heat at period $l$ with the same spatial side and the ordinary Perron normalization, for $1\le k<d$ we have
$$
       j(0)/\beta\lesssim
       m^{-2}\left(\frac{G_{2k}-G_{4d}}{(d-k)N}\right)^{1/2}.        \tag{2}
$$
At fixed coupling the heat difference remains to be bounded at the required exponential rate.

For $\min(s,d)\le C_1\sqrt\lambda$ take [EP68 (1)](endpoint68.md) with its logarithmic losses. Otherwise fix $R\asymp m$ as in FP69. Put $[V]=\|V\|_2+\|\partial V\|_2$, using **all** raw links and all derivative directions in the Euclidean sum, with the scaling of [IM69](image69.md). We will construct a starting vector $v$ on the forward arc satisfying
$$
       \Pi v=p/\lambda,\qquad [v_e]\lesssim R^{-2}.                 \tag{3}
$$
This does not estimate a derivative of a projected quantity.

## 1. Derivative rules

In a term $A_z F_z$ take $F_z$ in the raw frame and include any rotation in $A_z$. Differentiating $F_z$ costs a constant on four links. Thus the norm of that part of a sum of derivatives is bounded by a constant times the counting second norm of the per-face sums of $|w_z|\|A_z\|_2$, by bounded incidence. For the other part apply IM69 (3) to $(\partial A_z) F_z$ componentwise. The residual costs
$$
     C J^C\lambda^{-1}\sum |w_z|\|\partial A_z\|_{C_0 J}.
$$
All estimates with one or more free indices use the Euclidean norm over those indices before probability norms. In particular (5) there applies to a tensor coefficient by the same adjunction and Minkowski, and the argument for the transported curl in (4) applies to its columns with the sum of squares over those columns. These are bounds on a freshly formed divergence, with no derivative commuted through that divergence.

Here are explicit bounds on the paths. A rotation on $O(l)$ steps of bounded multiplicity has scaled derivatives of orders one and two bounded by $C\sqrt l/\lambda$ and $Cl/\lambda^2$. Differentiate each occurrence, using the Euclidean sum over distinct input indices. Contracting one derivative with the field $b_z$ of IM69 (2) replaces its length factor by a constant since $K$ sums on the path. In particular the contraction of a second derivative costs $C\sqrt l/\lambda^2$. The same estimates apply to bounded smooth products of the rotations and link words, with bounded first two differentials on their compact ranges.

For a local coefficient $A_z=C_z\operatorname{Ad}_{G_z}$ on a shell of outer radius at most $R$, with $u=s_z$, one has, at each required order through fixed multiples of $J$,
$$
 \|A_z\|_q+\|\partial A_z\|_q\lesssim\sqrt u,\qquad
 \|\partial^2 A_z\|_q\lesssim\sqrt{uR}/\lambda,\qquad
 \|(\partial\partial A_z):b_z\|_q\lesssim\sqrt u/\lambda .           \tag{4}
$$
The last contraction sums the **outer derivative** against the color column corresponding to the input of $A_z$, leaving the first differentiation index free. To see the first two bounds write each local word as a short word conjugated by its common prefix. Derivatives on the short part before the scaling of $C_z$ cost $\sqrt u/\lambda,u/\lambda^2$. Derivatives only on the common conjugation keep a deviation of size $\lesssim\sqrt u/\lambda$. A derivative on the final rotation costs $C\sqrt R/\lambda$. The product rule gives the stated powers.

For the last bound, first put the contracted derivative next to $A_z$ by commuting the two derivatives. The bracket costs $\lesssim\sqrt u/\lambda$ since it is supported on a single link per free index, with bounded kernel and structure constants divided by $\lambda$. Consider a contracted occurrence on a short suffix. Before the free differentiation the leading insertion at identity with colors aligned vanishes, exactly as in IM69 §3. Keep the contracting generator from $b_z$ **fixed** in this differentiation. To make the estimate precise, work in the common prefix frame for all local links (take the common ancestor of the entire local word, including the base of the face). The relative suffix transport of the inserted color and the color at $z$ uses only $O(u)$ outer steps after removing the common prefix and $O(u)$ inner steps by centering. The prefix cancels algebraically in this relative transport even with a fixed inner generator. Its scaled free derivative thus costs $C\sqrt u/\lambda$. The differentiated short links cost the same. A derivative of the common output rotation multiplies the undifferentiated discrepancy $\lesssim\sqrt u/\lambda$, and costs an additional $C\sqrt R/\lambda$. Equivalently the leading skew matrix can be written as the cross product in the prefix frame followed by a common rotation. For the smooth higher terms use that their derivative after subtracting the identity differential is bounded by the local deviations before the free differentiation, with bounded second differential. On a common-prefix occurrence the commutator retains a deviation or its free derivative. On the final rotation the contracted derivative has a factor $1/\lambda$ multiplying either $C_z$ or its derivative. Sum the absolute kernel along these paths. This proves the last bound. Estimating each differentiated long rotation separately before aligning the colors would lose a factor up to $\sqrt{R/u}$.

## 2. From singletons to the forward mark

First $[W_y]\lesssim1/\lambda$ and $\|B_y\|_q+\|\partial B_y\|_q\lesssim1$ at logarithmic order for $B_y$ in IM69 (1). The bottom estimate follows by its absolute weight sum. For the singleton shell the direct derivatives of the faces cost $O(T^{-2})$. Differentiated rotations have size $O(\sqrt T/\lambda)$ and second derivatives $O(T/\lambda^2)$. In IM69 (5) the convolution costs $O(T^{-1})$ by the first norm of $K_T$ and the second norm of the shell weights. The residual and contraction are bounded by the first paragraph and the path estimates above. On each local shell use (4) with $R$ replaced by $T$. The direct terms cost $\lesssim r^{-1}$ before the outside $1/\lambda$. For the other terms IM69 (5),(7) give a divergence of second norm $\lesssim1$ with $\partial A_z$ in place of $A_z$. The residual and contraction cost $\lesssim r/\lambda$. The real errors still cost $\lesssim T/\lambda^2$ since each chord and its scaled derivative have logarithmic moments $\lesssim1/\lambda$. This proves the singleton assertion. Its bracket estimate admits the same interpolation to $2+c/J$ as in IM69 since the derivatives have polynomial deterministic bounds.

For the large cutoff shell of FP69 §3 the undifferentiated bound is already proved. Differentiate the **original** paths. The direct face terms cost $O(R^{-2})$. For the others the convolution costs $O(T R^{-2})$, multiplied by $O(\sqrt R/\lambda)$ in IM69 (5), and residual and contraction cost $\lesssim\sqrt R/\lambda^2$. These all fit $R^{-2}$.

For the exterior shells in FP69 (5), before the outside $1/\lambda$ the direct terms cost $\lesssim r^{-1}$ and the residual and contraction for $\partial A_z$ cost $\lesssim r/\lambda$ by (4). For their divergence the counting second norm of entrywise fourth norms of the field is $\lesssim1$ by IM69 (7) with $\partial A_z$. Its scaled gradient has Hilbert–Schmidt second norm $\lesssim\sqrt R/\lambda$ by the second derivative bound of (4) and the derivative on the inner path. The argument in IM69 (4) for the exact square therefore bounds the norm of the divergence by
$$
           C J^C(r^{-1}+\sqrt T/\lambda+\lambda^{-1/2}+
                                      \sqrt R/\lambda).
$$
Indeed the ordinary curl uses $\||w|\sqrt{s}\|_{\ell^2}\lesssim r^{-1}$, the final face discrepancy costs $\lesssim1/\lambda$ in the square, and even the full squared gradient fits here. Summing these terms with the outside factor gives $\lesssim R^{-2}$.

In the core retain a specific representative of $C_z$ from FP69 (3):
$$
      V_z=C_z-\sum_i c_i(L_i-W_i)
$$
where $c_i$ includes the constant linear maps and signs in the sorted Taylor list of that proof. It has $\Pi V_z=\Pi C_z$ and
$$
                    [V_z]\lesssim(u^2+u^{3/2}\sqrt r)/\lambda .
$$
For the derivative estimate the Taylor remainder costs $\lesssim u/\lambda$ by the short-word bounds, and the real increments cost $\lesssim1/\lambda$ per swap. For the difference matrices at swaps, the direct terms cost $\lesssim u\sqrt r/\lambda$ by $\|\nu\|_{\ell^2}\lesssim u$. The matrix gradients are $O(\sqrt r/\lambda)$ and the second derivatives $O(r/\lambda^2)$ up to logs. Apply IM69 (5) with those gradients and the same multiplicities as FP69. The differentiated contraction costs $\lesssim\sqrt r/\lambda^2$ per entry by the path sums. Finally sum the $[W_i]$ estimates. This proves the bound for $V_z$.

Now use as representative of $C_z F_z^G$ the actual expression
$$
     C_z(F_z^G-L_z+W_z)+(\partial C_z):a_z+ V_z B_z .             \tag{5}
$$
Its projection agrees by the product rule in FP69 and bottom measurability. The two paths to $z$ have length $O(r)$, so their difference and its gradient cost $\lesssim\sqrt r/\lambda$. For the contraction the value estimate of FP69 suffices and direct differentiation of the insertion, **including** the path in $a_z$, costs $\lesssim\sqrt r/\lambda$ by length in the core and kernel summability. The bounds on $V_z,W_z$ interpolate to order $2+c/J$ by polynomial suprema. Thus (5) has bracket bounded as in FP69 (2). Sum with the same weights, include the unchanged real errors and use the original exterior and cutoff sums just estimated. This gives (3), with $v$ supported in the forward patch including $X$.

Apply [WA67 §1](ward67.md) to (3). In the starting adjoint of $v$, projection onto the backward step after fixing $X,Y,Z$ keeps only its centered score paired with the conditional forward mark. Centering further in $Y$ gives the product of $p/\lambda$ and that centered score divided by $\lambda$ up to sign. Its squared norm is the variance in (1) before division by $N$. The adjoint bound PR68 (4) gives the first claim of (1).

## 3. Translations at intermediate and very small information

We give the operator bounds needed for the entropy step. In all formulas use translated copies of the constructions, with the same relative paths for every output of a given orientation. For some fixed $P$ the raw mark satisfies $\|\partial_X v\|_{\rm op}\le\lambda^P$ deterministically, by the polynomial numbers of terms, lengths and pointwise bounds, and the finite spatial support per row and per column. For any fixed $M$ there is a smooth modified mark with
$$
       \|\partial_X\widetilde v\|_{\rm op}\lesssim1,\qquad
                        [v_e-\widetilde v_e]\le\lambda^{-M}.        \tag{6}
$$
Here are details to control the possible accumulation of path derivatives.

Clip a Euclidean variable radially by a smooth map equal to identity up to radius $J^b$ times its indicated size, bounded by twice that radius, with bounded first differential. Take fixed $b$ sufficiently large. Clip elementary scaled chords $\lambda(U-I)$ at size one before transport. Clip an outer framed link **deviation** $V-I$ at size $\sqrt u/\lambda$ for its local side $u$ before forming each $C_z$, using the natural smooth polynomial extensions of the local products, inverse on unit words expressed by quaternion conjugation. Leave the contraction in (5) unchanged. Use the following implementation for the inner singletons:
* Use $W_i=L_i-B_i-\mathcal D a_i$ with its literal sum of incident faces in the action derivative, clipping scaled face chords in all three terms. The pure frame divergence vanishes by IM69. Clip the resulting $W_i$ itself at size one. In fact the **unmodified** $W_i$ has norm $\lesssim1$ at order $C_0 J$. In IM69 §2 the shell has bounded absolute weight sum. For the local errors apply SR40 directly, using $\sum |w_z|\sqrt{s_z}\lesssim T$ and the outside factor $1/\lambda$. The real errors use H17.3.
* Use this $W_i$ and the clipped $L_i$ in the literal formula for $V_z$ preceding (5). Use clipped faces in $B_z$, $L_z$, $F_z^G$, and in the real errors and outer shell. The separate occurrences need only agree with the originals when no clip is active.

By the stated moments and SR40 the unmodified variables exceed their thresholds with probability smaller than any prescribed inverse power of $\lambda$ per output, by Markov at order $C_0 J$ and a union bound over a polynomial list. All expressions and first derivatives have polynomial suprema. This proves the error bound of (6), choosing the powers first. The clipping leaves values and derivatives unchanged on the good event.

For the deterministic operator estimate, count absolute scaled starting derivatives by input link, with fixed path multiplicities independent of the row values. In these counts we again allow fixed powers of $J$.

* Each clipped scaled face has size $\lesssim1$ and derivative sum $\lesssim1$ for its four direct links, with additional path cost $\lesssim R/\lambda$ on the outer patch. For the clipped $C_z$ its size is $\lesssim\sqrt u$ and the derivative sum is $\lesssim u+R\sqrt u/\lambda$. Indeed short suffixes contribute $O(u)$ after scaling, while a common conjugation differentiates a **clipped** deviation since radial clipping commutes with rotations. A bounded number of word factors preserves the count. Thus the exterior weights after division by $\lambda$ give $\lesssim R/\lambda+R^2/\lambda^2$ by the seam counts. The cutoff shell gives $\lesssim1$ by its absolute weight sum. Real products with at least three chords, counting a real defect as two, give $\lesssim R/\lambda^2$.
* A clipped $B_i$ has derivative sum and size $\lesssim1$ by its logarithmic absolute sum. In the inner $W_i$ calculation the transport derivatives cost $\lesssim T^2/\lambda$ since the kernel has absolute sum $O(T)$. Direct derivatives with respect to $X$ occur only in a bounded number of layers at the bottom, where that sum is $O(J)$. The last clip therefore gives size and derivative sum $\lesssim1$. Consequently $V_z$ has size and derivative sum $\lesssim u^2$ using the same clipped $C_z$ as above. The untouched contraction in (5) costs $\lesssim1$ in value by the kernel sum on paths and $\lesssim r/\lambda$ in derivative sum by paths of length $O(r)$ at its insertions. These estimates give a cost $\lesssim D^2/\lambda$ for the core by the count after FP69 (3).

These are deterministic per-input majorants summed over a row. Translation gives the same column bound up to the fixed number of orientations and colors. The row and column sum test proves (6).

Under the duplicate-step laws of [EP68 §5](endpoint68.md), translate $X_e$ by left multiplication with $\exp(t w_e/\lambda)$ for $w=v$ or $\widetilde v$ holding the forward arc other than $X$ fixed. Recall that under the reference law the backward step is drawn from its law given $X,Z$, and under the changed law it is an independent copy of the forward step given $X,Y,Z$. The divergence between the laws equals $N\delta$. The same Haar substitution and log Jacobian bound apply when $t\|\partial_X w\|_{\rm op}\le1/2$. The first variation differs in expectation only at the backward score and the quadratic error uses (3),(6). With $x=j(0)/\beta$ this gives
$$
   \delta\ge t(x/2-C\epsilon\sqrt x)-C J^C t^2 R^{-4},
       \qquad \epsilon=0 \text{ or }\lambda^{-M}
$$
respectively. For $0<\delta\le R^{-4}$ take $t=cJ^{-b'}R^2\sqrt\delta$ with $b'$ large enough for (6). Use the raw mark if $t\le\lambda^{-P}/2$. Otherwise $R^{-2}\sqrt\delta\ge c'\lambda^{-P}R^{-4}$, so taking $M>P+4$ absorbs the squared clipping error after $C\epsilon\sqrt x\le x/4+C'\epsilon^2$. At zero information use conditional independence and above $R^{-4}$ use FP69. This proves (1).

The estimate uses the same two-pin covariance even where it is large. Neither the calculation of a small bracket nor the two translations give a positive decay exponent at fixed $\beta$. In particular the numerical power profile of [SP68 §4](spectrum68.md) still passes (2).
