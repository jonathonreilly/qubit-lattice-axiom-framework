# DS260. Paired bounds over a full sweep and a fixed-gap control

29 December 2026 UTC. Use the [three-cut expansion](paired260.md) and its [Wilson power bound](power260.md), with $H_z(h)$ showing the run length. Same-family working derivation. The finite contractions and strict inequalities below use the [paired checks](paired260.py).

## 1. A single bound for all dyadic lengths

Keep $s,b,z$ and the eigenbasis fixed, allowing arbitrary $h$ from [PS259](seam259.md). Put
$$
 K_l(z)=\sum_{ijk}(r_i r_j r_k)^l D_{ijk}.
$$
This is the equal-length version with all three runs of length $l$. The coefficients depend on the split and the transfer, and are independent of $l$. Since they are nonnegative and $0<r_i\le1$, TP260 (2) gives
$$
 \tau_0^3\le K_{2l}(z)
 \le \min(H_z(l),H_{1-z}(l))
 \le \max(H_z(l),H_{1-z}(l))
 \le K_l(z).
$$
Indeed each middle sum has just one extra factor $r_j^l$ or $r_k^l$. Also $K_l$ decreases to $\tau_0^3$ by simplicity of the finite Wilson Perron root and dominated convergence. Consequently
$$
 \sum_{j\ge0}
 \left|\log\frac{H_z(2^j h)}{H_{1-z}(2^j h)}\right|
 \le \log\frac{K_h(z)}{\tau_0^3}
 \le CV+\tfrac{27}{2}\log a+9\log d,                                  \tag{1}
$$
where $a=1+b$, $d=1+b\min(z,1-z)$, $V=s^3$ and $b\ge2$. The last upper follows from exactly the estimate for $H_z$ in the power bound, since the three exponents remaining in $K_h$ after the feature estimate are all $h-2/3\ge1$.

Even replacing each summand by the supremum over even $l\in[2^jh,2^{j+1}h]$ costs at most twice the right side. Indeed use $\log K_{2^jh}-\log K_{2^{j+2}h}$ in each interval. At each length the logarithm is the negative of the integrated paired score from $z$ to $1/2$ for $z\le1/2$. Thus (1) controls all lengths together for each **common** truncation. It permits $O((V+\log a)/\epsilon)$ dyadic violations at tolerance $\epsilon>0$. It does not preclude one violation, as required in [SW259 (3)](sweep259.md). At $z=0$ one can use the sharper elementary bound $\log\operatorname{Tr}R^h$ for the sum on the left of (1). Indeed with $Z_l=\operatorname{Tr}R^l$, the summand at $l$ is $\log(Z_l Z_{3l}/Z_{2l}^2)$ by SW259 (1) and trace log-convexity. Since $Z_{3l}\le Z_{2l}$ this is at most $\log Z_l-\log Z_{2l}$.

## 2. The reversal persists at physical aspect with fixed lattice contraction

Keep the construction in TP260 §2 except now take even $h\to\infty$, $s=6h$, $N=s^3$, and allow any $b\ge50\log 2$, including the eventual [UV235](outside235.md) regime with $h/m\to A\in(0,\infty)$. This $N$ counts bits. To keep exactly the same chord kernels at changing $b$, use unit quaternions with scalar product $1-100\log(2)/b$ between the two bit values and $1-\log(2)/b$ between the two flag values. Both prescribed scalar products lie in $[-1,1]$. One can pad with $N$ fixed coordinates to make $3s^3$ coordinates in all. The support, magnetic weights and trivial gauge projection still differ from the Wilson theory.

Write $q<1$ for the second eigenvalue of the **fixed** one-bit matrix $T_0$. The off-block estimate $\|T-D\|\le2^{-N}$ still applies. By the min-max bound and $\lambda\ge1$, the largest excited ratio obeys
$$
 r_1\le \max(q,p^{N/h})+2^{-N}\le(1+q)/2
$$
eventually. In particular for every previous wait and every nonzero centered survivor the ratio over $l$ more steps is at most $[(1+q)/2]^l$. The full excited heat tends to zero even at $h$ by $(1+q^h)^N-1+p^N+O(h2^{-N})=o(1)$. Thus $p_h\to1$. This deliberately overcontracts on a fixed physical scale.

One must keep the entire bit block through the tensor product. Discarding its excited contribution with absolute error $O(Nq^h)$ before forming (4) of TP260 would lose the comparison with the exponentially small bases there. Let $P_\perp$ be the other normalized lifted one-bit eigenprojector, with the ordinary flag attached. For $l=h,2h$ use the unnormalized lift $\widetilde W$. Replacing $T$ by $D$ only in the interior power gives
$$
 \widetilde W T^{l-1}\widetilde W^*
   =(P_0+q^l P_\perp)^{\otimes N}
       +p^{Nl/h}P_1^{\otimes N}+E_l,\qquad
 \|E_l\|_1\le C h 2^{-N}.
$$
This follows by telescoping as in TP260, since $\|\widetilde W\|^2=\lambda\le1+2^{-N}$. The product block is exact by the single-bit spectral decomposition. The three trace norms stay bounded since $Nq^h\to0$. Hence each of the two unnormalized contractions has additive error $O(h2^{-N})$ from these remainders, by partial trace contraction in trace norm and the tensor trace formula.

In the two sums (4) replace $P_0$ at each ordinary position by $P_0+q^lP_\perp$ at its own run length. Every one-site base changes by $O(q^h)$ by multilinearity. The strict bounds below $.651$ and above $.66$ for the indicated bases persist for large $h$ and $h2^{-N}=o(.651^N)$. The common divisor $\lambda^{4h}$ cancels. Therefore
$$
 \log\!\frac{H_{1/100}(h)}{H_{99/100}(h)}
       \le -N\log(.66/.651)+O(1)
$$
despite the fixed lattice contraction, full heat tending to one and vanishing endpoint log ratio. The scaling and common chord factorization alone allow an order-$s^3$ interior error. This does not bound the signed error from below in the ordinary Wilson measure.

