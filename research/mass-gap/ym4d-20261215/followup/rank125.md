# RK125. Signed rank of the joint neutral wall density

21 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working argument, independent verification open. Use [IQ125](tensor125.md) and [NW124](neutral124.md)'s isotropic Wilson SU(2) circle with both flat-center averages, probability Haar and the complete transfer divided by its actual Perron value. No empirical input. All ranks here are ordinary two-factor ranks of the **density itself**. Signs, cancellations and arbitrary real coefficients are allowed.

## 1. A sharp lower bound

Let $P$ be the joint law of the two wall records and $Z_L=\operatorname{Tr}P_0 R^L$. Assume separate local draws recover the thermal row pair $U$ to within $\eta$ in total variation (supremum over events), as in IQ125. For a signed density $F$ of rank at most $k$ against any product reference dominating both laws, put $\epsilon=\|P-F\|_1$ with **no factor of one half**. Then
$$
                 \boxed{\quad 1-\epsilon-2\eta\le k/Z_L .\quad}        \tag{1}
$$
This holds also with complex coefficients. It requires no estimate on coefficient heights, condition numbers, individual marginals or the rank of an entrywise square root.

**Proof.** Suppose $M=\|F\|_1>0$ is finite. The space spanned by almost all columns has dimension $d\le k$ in $L^1$. Take a basis $f_i$ of unit first norm maximizing the absolute determinant in any fixed linear coordinates. This exists by compactness in that finite-dimensional space and the maximum is positive. Writing $F(x,y)=\sum_i f_i(x)c_i(y)$ gives $|c_i(y)|\le\int|F(x,y)|\,dx$ by replacing column $i$ of the basis with a normalized column of $F$. Here $dx,dy$ denote the reference measures. The coordinates are measurable by continuous finite-dimensional coordinate extraction. Thus
$$
 |F|\le k M p(x)q(y),\qquad p=\tfrac1d\sum_i|f_i|,\qquad
 q(y)=M^{-1}\int|F(x,y)|\,dx .
$$
In particular this Auerbach basis argument needs only a single product majorant.

The common part of $P$ and $|F|$ has mass at least $(1+M-\epsilon)/2$ by the reverse triangle inequality. Push it through the two draws and intersect it with $U$, losing at most $\eta$ by the same submeasure argument as IQ125 (1). It is dominated by both $U$ and $k M Q'$ with $Q'$ the product obtained from $p\otimes q$. Therefore
$$
 (1+M-\epsilon)/2-\eta
 \le \sqrt{kM}\int\sqrt{dU\,dQ'}
 \le \sqrt{kM/Z_L}.
$$
The last inequality uses the actual nonnegative kernel $P_0 R^{L/2}$ of norm one. Subtract $M$ after doubling and complete the square in $\sqrt M$. This gives (1), trivial also at $M=0$.

For a perfect copy of $N$ equiprobable letters take $R=I$, $Z_L=N$ and $\eta=0$. Keeping any $k\le N$ diagonal entries and zeroing the rest gives $\epsilon=1-k/N$. This proves sharpness for the transfer and recovery hypotheses. The same limiting equality holds in a positive reset approaching the identity at fixed $N,L$. No Wilson saturation claim is made.

## 2. Converse at the same asymptotic period

Take $s=m^{12}$, $S=s/m$, dyadic $m$, $C>0$ fixed and the NW124 coupling and padding assumptions. Along the same subsequence, allowing a change of even period by $o(m\log S)$, $\log Z_L=o(S)$ at $L\sim Cm\log S$ is equivalent to the existence of
$$
       k=e^{o(S)},\qquad \|P-F\|_1\le1-m^{-D}                          \tag{2}
$$
for a fixed $D>0$, using $\eta=o(m^{-D})$. Indeed (1) proves sufficiency. For necessity suppose $g_T=\log Z_T=o(S)$ at the earlier period. Enclose both records in two slabs of width $h=o(T)$ and use
$$
 v=\sqrt{(1+g_T)/S+h/T},\qquad L=T+2h+2\lceil v T\rceil,\qquad
 r=L/2-h.
$$
In stationary coordinates of IQ125 §2, truncate the neutral kernel $K_r$ to $K_r^{\le x}$ on eigenvalues $\lambda$ with $-\log\lambda\le x$, where
$$
                 x=2(g_T+\log^2 m)/(2r-T).
$$
Its rank is at most $\exp(g_T+Tx)$ by counting with $\lambda^T$. The full and truncated kernels have Hilbert–Schmidt norm at most $e^{g_T/2}$ and the omitted norm is at most $\exp((g_T-(2r-T)x)/2)$. The counts use the same inverse spacing and no guessed dispersion relation.

Under two independent stationary slabs with endpoints $(X,X'),(Y',Y)$ replace **both** kernels in the joint density $K_r(X,Y)K_r(X',Y')/Z_L$ by those truncations. Across the two slabs the resulting signed function has rank at most $\exp(2g_T+2Tx)=e^{o(S)}$, since $g_T/v=o(S)$ and $v\ge S^{-1/2}$. The error in first norm is at most
$$
             2e^{g_T-(2r-T)x/2}/Z_L\le2e^{-\log^2 m}.
$$
Expand the difference into two terms and use Cauchy on each. Endpoint pairs across slabs each have reference law $\pi^2$, while the endpoints within either slab may be strongly dependent. Integrating the truncated density through separate record channels preserves the rank upper bound and contracts this error. This gives (2) with considerable slack, even for all translated grids in the two slabs jointly. Keeping only one of the two kernels need not preserve the thermal law.

**Finite records.** One direction projects any approximation onto product cells, summing rows and columns. In the other, lift a signed probability table to constant densities on its product cells with respect to product quotient Haar (divide each entry by its two cell volumes). This preserves rank and first norm. With $n$ recorded links and chord diameter $a$, NW124 §4 bounds the ratio of the true density to the lifted exact table by $e^{\pm C_0\beta n a}$. Hence lifting costs at most $e^{C_0\beta n a}-1$ in additional first norm. On the polynomial sequences choose $a=m^{-J}$ for a fixed sufficiently large $J$ to make this $o(m^{-D})$. The resulting factor of two in the allowed saving in (2) is immaterial to (1). The size of the table and the work of finding a rank certificate can still be enormous.

## 3. What the test excludes

Take $N=\lceil S\rceil$ independent neutral resets with rare mass $p=S^{-10}$ each and nonconstant eigenvalue $e^{-\mu/m}$. At $\mu=S^{-2}$, $\log Z_L\sim S\log2$ independently of $p>0$. For full row observations every rank $e^{o(S)}$ has first error at least $1-e^{-(\log2-o(1))S}$. Hiding all the bits leaves exact rank one and loses the recovery premise. At fixed $\mu>1/C$ the log heat tends to zero and the converse applies. The zero-deleted massless gas violates the heat test as in IQ125 §3. Independent tensor powers also multiply the heat and rank upper bounds. If an approximation has first error $u$, a telescoping bound on the $j$th power is $(1+u)^j-1$, which gives no automatic saving for (2).

This uses the distinction between a Frobenius error and a rank certificate in [OpenAI, Arithmetic tensor geometry, 441–482](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L441-L482). Here there is no divisibility input. The explicit finite-dimensional basis argument and the Wilson product affinity replace a minor estimate. See IQ125 for the other primary readings. [Finite checks](rank125.py) test signed rank, sharpness and the two-gap truncation. The open step is to beat the zero matrix by an inverse power in first norm with $\log k=o(S)$ on the actual adjoint table. A small rank on each of many conditional tables gives no common rank bound without charging the conditioning labels. No mass gap follows unconditionally.
