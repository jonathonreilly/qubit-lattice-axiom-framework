# VI71. An information comparison with an absolute constant

19 December 2026 UTC. Input 7a3eaefbe. OpenAI Codex, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument on [UF71](upper71.md), [BR71](bottom71.md), [VP69](price69.md) and their local Wilson inputs. Independent checks open.

Use the full four-dimensional Wilson SU(2) experiment of UF71, with the same logarithmic convention. Put
$$
 \delta=I(A;Y\mid X,Z)/N,\qquad \Sigma=\operatorname{Cov}(u_A\mid X,Z),
 \qquad m=\min(s,d,\beta^{3/8}/J^{A_1}).
$$
For sufficiently large fixed $A_1$ and sufficiently large $\beta,s,d$,
$$
 \boxed{\displaystyle
  \frac{E[p^t\Sigma p]}{\beta^2 N}\le C m^{-4},\qquad
  \frac{j(0)}{\beta}\le C m^{-2}\sqrt\delta .}                      \tag{1}
$$
In particular [PA66 (3)](pair66.md) permits replacing $\delta$ in the second bound by $(G_{2k}-G_{4d})/((d-k)N)$ with $1\le k<d$ and $G$ log heat in the same spatial volume, normalized by the true Perron top. The coefficient in (1) is independent of volume, time, coupling and information level. The length $m$ still stops growing at fixed coupling.

## 1. What has to be differentiated

Choose the same dyadic $R\asymp c_1 m$ as in UF71, small enough for every patch. If $\lambda>R^3$ use [EP68 (1)](endpoint68.md) directly since $R\ll \sqrt\lambda J^{-3/4}$. Otherwise put $T\asymp\min(\sqrt\lambda,R)$ as there, $T=R$ when $R<\sqrt\lambda$. Choose a smaller core radius
$$
                     D\asymp T/J^k
$$
for fixed sufficiently large $k$, rounded dyadically. The choice of $k$ is for a deterministic operator estimate in §4. Choose $A_1$ last.

For a raw forward observable let $[v]=\|v\|_2+\|\partial_X v\|_2$ where only the starting spatial links are differentiated in scaled left frames and all indices use square sums. We construct a vector $v$ on the forward arc with
$$
               \Pi v=p/\lambda,\qquad [v_e]\le C R^{-2}.           \tag{2}
$$
In the outer image identity of UF71 discard the known bottom and the divergence avoiding the pins. Keep the cutoff, real errors and exterior terms literally as given by the forward identity. Only at $r\le D$ replace the local terms by the representatives in §2. The unrestricted integrations used to bound norms will never be used as representatives.

## 2. Representatives at $r\le D$

In BR71 (2) we have
$$
 [W_y]\lesssim T^{-2},\qquad
 \|\partial_X B_y\|_{C_0 J}\lesssim (1+a)^{-3/2}+\sqrt T/\lambda .  \tag{3}
$$
For $B_y$, the counting second norm of its weights on the plane costs $O((1+a)^{-3/2})$ by the square sum of $K$. Each direct derivative hits only a bounded number of faces. Path derivatives contribute $\lesssim\sqrt T/\lambda$ by the absolute weight sum. A bottom spatial face satisfies the same estimate. For $W_y$ use the derivative calculation of VP69 §§1–2 on the radius-$T$ tree of BR71. For detail, the direct derivatives in the shell cost $O(T^{-2})$. The rotation gradients and second derivatives cost $C\sqrt T/\lambda$ and $CT/\lambda^2$, with the convolution of the shell bounded by $C/T$ in counting second norm. In the local sum before $1/\lambda$ the direct terms cost $\lesssim1$ and the terms with differentiated coefficients use [IM69 (3),(5),(7)](image69.md) with the free derivative index retained. At inner shell radius $l$, local side $u$, the coefficient gradient costs $\lesssim\sqrt u$, its derivative $\lesssim\sqrt{uT}/\lambda$, the residual $\lesssim l/T^2$ after summation. The contracted second derivative costs $\lesssim \sqrt u/\lambda$ per term by VP69 (4), using the common prefix cancellation in that tree. This gives divergence cost $\lesssim1$ by (7) there in IM69 and contraction cost $\lesssim l/\lambda$. Real terms cost $\lesssim T/\lambda^2$ after scaling. The radius reduction uses only $T^2\le C\lambda$ and the estimates in BR71 §1.

With $A_z$ from BR71 §2 let $c_i$ be the deterministic signed linear maps in the retained list of BR71 (4). Put
$$
          V_z=A_z-\sum_i c_i(L_i-W_i).
$$
Then $\Pi V_z=\Pi A_z$ and $[V_z]\lesssim (u^2+u^{3/2}\sqrt r)/T^2$. Indeed the proof there bounds the unprojected errors and the sum of $W_i$ in value. For the derivative of the difference at the swaps the direct cost is $\lesssim u\sqrt r/\lambda$ by bounded incidence and the counting second norm of multiplicities. The difference matrix gradients are $O_{\log}(\sqrt r/\lambda)$ and their derivatives $O_{\log}(r/\lambda^2)$ by length. The unrestricted product rule IM69 (3),(5) with the gradient as coefficient therefore costs $\lesssim u^{3/2}\sqrt r/\lambda$ for the divergence. Per swap the residual costs $\lesssim\sqrt r/(\lambda T^2)$ and the contraction $\lesssim\sqrt r/\lambda^2$ by the path sum. The real increment derivatives cost $\lesssim1/\lambda$ per swap by the elementary chord identity, and the Taylor error derivative costs $\lesssim u/\lambda$. Now use (3) on the retained residuals.

Use for $C_z F_z^G$ the representative
$$
              A_z W_z+(\partial A_z):a_z+V_z B_z .                 \tag{4}
$$
It has the required projection by BR71 §2. Its bracket satisfies the right side of BR71 (5). For the contraction include the differentiation of $a_z$. At a short occurrence the aligned discrepancy in BR71 is a product of local words and a relative rotation using only $O(u)$ steps after exact cancellation. Its derivative costs $O(\sqrt u/\lambda)$. The common rotation of the two colors costs $O(\sqrt r/\lambda)$ in derivative and multiplies a discrepancy of size $\lesssim\sqrt u/\lambda$ since the aligned expression vanishes identically for every common color. Here the path to the insertion in the inner tree has reduced length $O(r)$ by centering. Common-prefix terms likewise keep a deviation or its derivative. Contracting a derivative on the last rotation gives $1/\lambda$ times a bounded product times $C_z$, whose value and gradient cost $\lesssim\sqrt u$. The absolute kernel sums on the paths. This proves the bound on the contraction and its derivative. All products with second-norm factors use the polynomial interpolation of BR71. Sum (4) using the height count BR71 (6) and divide by $\lambda$. The cost is $\lesssim D/(\lambda T^2)$.

## 3. Exterior and cutoff

At $D<r\le CT$ the value before $1/\lambda$ costs $\lesssim 1/T$. To see this directly, repeat [FP69 §2](force69.md) using unrestricted centered singletons at $T$ and the common ancestor of the whole shell and $o$ within side $O(T)$. The residual and contraction cost $\lesssim r/T^2$. The reversed short product costs $\lesssim r^{-2}$ in the square and the mixed product costs $\lesssim 1/(\lambda r)$ by UF71 §1. The long square costs $\lesssim T/\lambda^2$, the bracket and face discrepancy $\lesssim1/\lambda$, the curl $\lesssim r^{-1}+\sqrt T/\lambda$ in norm. Use $r^{-1}\lesssim T^{-1}$, allowing powers of $J$ depending on $k$. Beyond $T$ use UF71 (3) when $R\ge\sqrt\lambda$. For $R=T$ the first argument covers the entire exterior.

Here is the starting derivative estimate for the literal exterior terms, again before $1/\lambda$. Put $A=C_z\operatorname{Ad}_{G_z}$, $u=s_z$ and $g(u)=\sqrt u+u^2/\lambda$. Absorb the entire common path into a left rotation, writing $A=\operatorname{Ad}_H A'$ by joint covariance of the two types in [W11.4](signed11.md). The suffix expression $A'$ uses only $O(u)$ steps within $O(u)$ of $z$. Write $I_z=1_{\{\mathrm{height}(z)\le C u\}}$. At logarithmic moment orders,
$$
 \begin{split}
 \|A\|_q&\lesssim g(u),\qquad
 \|\partial_X A\|_q\lesssim f_z=\sqrt u I_z+g(u)\sqrt R/\lambda,\\
 \|\partial\partial_X A\|_q&\lesssim g(u)\sqrt R/\lambda,\\
 \|(\partial\partial_X A):b_z\|_2&\lesssim f_z/\lambda ,
 \end{split}                                                       \tag{5}
$$
where $b_z$ is the unrestricted IM69 (2) field at $T$, and the contraction is on the outer derivative. The first three inequalities follow from the product rule and path length. For the last, two derivatives on the suffix leave a $1/\lambda$ after scaling $C_z$. Summing the contracted occurrences against $K$ and the free occurrences in square gives $C\sqrt u I_z/\lambda$. Two derivatives on $H$ cost $\lesssim g(u)\sqrt R/\lambda^2$ and contracting on $H$ with a free suffix derivative costs $\lesssim\sqrt u I_z/\lambda$. If the free derivative hits $H$ and the contracted one the suffix, first use
$$
               \|(\partial A'):b_z\|_4\lesssim g(u)/\lambda.
$$
As in IM69 §3 the inserted color and endpoint color agree up to a comparison loop in side $O(u)$ by centering at $z$, even if $u>T$. The aligned derivative at identity vanishes. Thus the free long derivative gives the remaining factor $\sqrt R/\lambda$. This is why the common path is kept as one rotation.

The count at side $u$ with $I_z=1$ is $O(r^3)$, by intersecting the seam bound with the strip for spatial seams and counting $O(1)$ time seams. Hence
$$
        \sum |w_z| f_z\lesssim \sqrt r+r\sqrt R/\lambda .
$$
For the part with $\partial_X A$ apply IM69 (3) with the free starting index. By (5) the residual and contraction cost $\lesssim(\sqrt r+r\sqrt R/\lambda)/T^2\lesssim1/T$. In the exact square of its divergence the counting second norm of entrywise fourth norms of the field costs $\lesssim1$, by the convolution for $|w|g(u)$ in UF71. Its full scaled gradient costs $\lesssim\sqrt R/\lambda$ in Hilbert–Schmidt second norm by (5) and the inner path derivatives. Pay this full squared norm in the reversed product. As in UF71 the bracket and final face cost $\lesssim1/\lambda$ in the square and the curl costs $\lesssim r^{-1}+\sqrt r/\lambda+\sqrt T/\lambda$ in norm. The direct face derivative costs $\lesssim r^{-1}+\sqrt r/\lambda$ by bounded incidence. Thus the whole starting derivative costs $\lesssim1/T$ before division.

For the real errors at all radii use the original products with at least three chords, counting a real defect as two. Each differentiated scaled elementary chord costs $O(1)$ on its direct links, an option only for a bounded number of bottom layers. A transport derivative costs $\lesssim\sqrt R/\lambda$ times the chord in fixed moments. The total derivative cost is $\lesssim(1+R^{3/2}/\lambda)/\lambda^2$ after scaling. Use UF71 for their values. For the original cutoff the direct derivative costs $O(R^{-5/2})$ on the bottom. Rotation gradients have size $O(\sqrt R/\lambda)$ and second derivatives $O(R/\lambda^2)$. By IM69 (3),(5) their contribution costs $\lesssim(\sqrt R/\lambda)(T R^{-2}+T^{-2})$, using path summability for the contraction. Combine with UF71 (7). All these bounds imply (2) after choosing $A_1$ large enough. In fact except for the value of the paired part of the cutoff the costs carry power slack or can absorb the logs using $R\le\lambda^{3/4}/J^{A_1}$. For $R=T<\sqrt\lambda$ use $\lambda\ge R^2$ and $J=O(\log(2R))$ instead.

By [WA67 §1](ward67.md), (2) gives the first claim of (1). In brief, the starting weighted divergence of $v$ in scaled frames has second moment at most $C N R^{-4}$ by (2) and the bounded scaled Hessian at fixed adjacent steps. Keep its part centered in the backward step at fixed $X,Y,Z$, then center in $Y$ at fixed $X,Z$ and backward step. By conditional independence the result up to sign is the centered backward score paired with $p/\beta$, whose squared norm has mean $E[p^t\Sigma p]/\beta^2$.

## 4. Remove the operator logarithms

Use translated path choices for each output orientation. With $\partial_X v$ acting from the full starting tangent space to all outputs there is a fixed $P$ with $\|\partial_X v\|_{\rm op}\le\lambda^P$ pointwise. For each fixed $M_0$ we have a smooth mark on the same arc with
$$
 \|\partial_X\widetilde v\|_{\rm op}\le C,\qquad
                   [v_e-\widetilde v_e]\le\lambda^{-M_0}.           \tag{6}
$$
Here the first constant is absolute at the fixed choices of exponents. To check, use the radial truncations of VP69 §3 with threshold a fixed power $J^b$ times each indicated scale. Clip scaled elementary chords at scale one and outer framed link deviations at $g(u)/\lambda$ before forming $C_z$, using quaternion conjugates for inverses and polynomial extensions. For real terms express the defect by squared chord, expanding a running product deviation in elementary deviations with unit transports. In (4) use the same elementary clips in $B_i,L_i$ and in the literal expression $W_i=L_i-B_i-\mathcal D a_i$ with its incident face terms. Clip that result itself at scale one. Its unmodified logarithmic moments are $\lesssim1$ as in VP69 by the absolute weight on the annulus and $O_{\log}(T/\lambda)$ for the local terms. Use these quantities in the literal formula for $V_z$. Leave the contraction of (4) unchanged. These modifications agree through first derivatives away from the clipping event, which by logarithmic moments and the polynomial number of tests per output has probability below any fixed inverse power of $\lambda$ for sufficiently large $\lambda$. A single $b$ larger than the moment loss exponents works for all fixed $M_0$, since $J^{-J}$ beats every such power. The local values and derivatives have polynomial sup bounds, including before clipping. This gives the approximation and the polynomial raw operator bound by finite spatial support per row and column.

For the clipped operator keep deterministic input-by-input majorants of scaled derivatives and sum absolute values per output.

* For the cutoff the direct cost is $O(1)$ by the bounded differential of the elementary clip and absolute weight sum, and the paths cost $\lesssim R/\lambda$. The real terms cost $\lesssim R(1+R/\lambda)/\lambda^2$.
* An outer coefficient costs $\lesssim g(u)$ in size and $\lesssim u+R g(u)/\lambda$ in absolute derivative sum by the common conjugation and radial clipping. The exterior costs $\lesssim R/\lambda+R^2/\lambda^2$ after summing by seams and including the final face and its rotation.
* In the core $B_i,L_i,W_i$ have size and derivative sum $\lesssim1$. For the inner score the path cost is $\lesssim T^2/\lambda$ and direct incidence with $X$ sums only over boundedly many bottom layers, costing $\lesssim1$. For $V_z$ the size and derivative sum therefore cost $\lesssim u^2$ by the rectangle count and the additional rotation of length $O(r)$. In the untouched contraction of (4) the pointwise value costs $O_{\log}(1)$ by path summability and the derivative sum $\lesssim r/\lambda$ by the reduced paths through its insertion tails. Hence the entire core costs at most $C J^{C_2}D^2/\lambda$.

The exponent $C_2$ comes only from the clips, path and dyadic counts, independently of $k$ in $D$. Choose $2k>C_2+2$. The last display is then bounded by an absolute constant. The other losses are absorbed by power slack. Translation gives the same column bound up to fixed color and orientation counts. The row and column sum test proves (6).

Finally use the two laws of EP68 §5. Under the reference keep the forward arc and draw the backward step conditionally on $X,Z$. Under the change draw it independently given $X,Y,Z$ from the forward posterior. Their divergence is $N\delta$. Translate $X_e$ by left multiplication with $\exp(t w_e/\lambda)$ holding the other links fixed for either $w=v,\widetilde v$. As in EP68 the Haar change of variables works when $t\|\partial_X w\|_{\rm op}\le1/2$ uniformly. The log Jacobian costs at most $C t^2(|w|^2+|\partial_X w|^2)$ beyond its first variation in the required lower bound, and the log weight costs $C t^2|w|^2$. Only the backward score changes the mean first variation. Thus by entropy duality, (2) and (6), with $x=j(0)/\beta$,
$$
       \delta\ge t(x/2-C\epsilon\sqrt x)-C t^2 R^{-4},
       \qquad \epsilon=0\ \text{or}\ \lambda^{-M_0}.
$$
For $0<\delta\le R^{-4}$ take $t=c R^2\sqrt\delta$ with fixed sufficiently small $c$. Use the raw mark if $t\le\lambda^{-P}/2$, and otherwise the clipped one. In the latter case $R^{-2}\sqrt\delta\ge c'\lambda^{-P}R^{-4}$ so $M_0>P+4$ suffices to absorb the squared approximation error after Young's inequality. At zero information use conditional independence, and above $R^{-4}$ use UF71 (1). This proves (1) with no additive error. It still permits a fourth-power tail and provides no exponential upper on the pressure difference.
