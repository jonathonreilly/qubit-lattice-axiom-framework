# BR71. The spatial row term in the projected Wilson force

19 December 2026 UTC. Input 0e4836a5d. OpenAI Codex, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [IM69](image69.md) and [FP69](force69.md). Independent check open.

Use ordinary four-dimensional periodic isotropic Wilson SU(2), probability Haar, action $\lambda^2\sum_p(1-\operatorname{Re}U_p)$ with $\operatorname{Re}$ the half trace, $\lambda=\sqrt\beta$. Put $J=\log(2\lambda)$ and allow fixed powers of $J$ in $\lesssim$. Use large $\lambda$, dyadic $T\asymp\sqrt\lambda$, $T\le R\le\lambda^{3/4}$ and even periods at least a sufficiently large fixed multiple of $R$. All patch enlargements, including those in the input estimates, are fixed before choosing the margin. In the small-box variant below take $R=T\le\sqrt\lambda$ and $\lambda\le C T^3$.

Let $X$ be the complete row at time zero, $o$ a vertex on it. Write $\Pi$ for the difference of two nested predictions, each observing $X$ and otherwise only links off the forward patch of radius $C_1 R$ about $o$, with $C_1$ sufficiently large. Below, $F_z=\lambda\operatorname{Im} U_z$ is a positive face with orientation in its label. Scaled left derivatives and weighted adjoint are $\partial=X_{\rm left}/\lambda$ and $\mathcal D$ in the full law. Use the clamped outer grid $G$ centered at $o$ as in FP69 §1. The claim is for the local terms of IM69 §2 at outer radius $R$ on dyadic shells $1+|z-o|\asymp r\le C_2 T$ for any fixed $C_2$. With exactly its local words, $C_z=\lambda f(V)$, $F_z^G=\operatorname{Ad}_{G_z}F_z$, bounded multiplicities and deterministic $|w_z|\le C r^{-3}$,
$$
  \boxed{\displaystyle
   \left\|\Pi\sum_{z\ {\rm in\ shell}}w_z C_z F_z^G\right\|_2
                      \lesssim r/T^2 .}                            \tag{1}
$$
At $T\asymp\sqrt\lambda$ the sum through $T$ thus costs $\lesssim\lambda^{-3/2}$ **after** restoring the outside $1/\lambda$. The bound from the individual projected terms of FP69 (2) alone would cost $\lesssim T^2/\lambda^2$ there.

## 1. An estimate with height

Use the decomposition IM69 (1) at every marked $y$ of height $a\ge0$ and distance $O(T)$ from $o$ needed in the argument, with a tree centered at $y$. We use
$$
 \begin{split}
 L_y=\operatorname{Ad}_{P_y} F_y&= B_y(X)+\mathcal D a_y+W_y,\\
 \|W_y\|_2&\lesssim T^{-2},\\
 \|B_y\|_q&\lesssim (1+a)^{-3/2}+\sqrt T/\lambda
                      \quad (2\le q\le C_0 J).
 \end{split}                                                       \tag{2}
$$
Here $C_0$ can be any fixed constant. Choose the side of the centered hierarchy a sufficiently large fixed power of two times $T$, retaining the offset $\lfloor{\rm side}/3\rfloor$ in each coordinate, so it contains $o$ and the whole support. Its bottom corner after clamping lies at time zero. Use the inverse descent to $o$ then the descent to each base. In particular the path to $y$ has reduced length $O(1+|y-o|)$ and $P_y^{-1}P_b$ reduces to length $O(1+|y-b|)$ for every insertion tail $b$. The latter path uses the very same hierarchy as $P_y$. Both facts follow from the centered offset at every scale. The inverse descent is confined to $X$.

Here are the scale checks for the first two lines of (2). The image coefficients in IM69 (6) still vanish on spatial links at zero in the one-form, with bounds $C K(\cdot-y)$ for both potentials, $K(v)=(1+|v|)^{-3}$. The varied links still avoid the pins. Its §3 counts seams about $y$, uses a common conjugation of length $O(T)$ and compares insertion paths locally after cancellation. None of these steps uses $|y-o|\ll T$. The unrestricted singleton in its (2) at radius comparable to $T$ now has second-norm residual $\lesssim T^{-2}$ by [CT34 §6 (8)](collar34.md), including the rotation correction $O(1/\lambda)$. Hence its (3)–(5) hold on $O(T)$ boxes with $T^{-2}$ in place of the residual cost $1/\lambda$ per unit coefficient. Indeed $T^2/\lambda=O(1)$ in the square, and the $K_T$ convolution in (5) is unchanged. The annular cost is $\lesssim T^{-2}$ and each local shell of radius $l\le CT$ costs $\lesssim (1+l/T^2)/\lambda$ after the outside division, by IM69 (7) and the aligned derivative there. The remaining real errors cost $\lesssim T/\lambda^2$. Throughout, the scaled chord of loops with $O(J)$ runs in a box of side $l\le CT$ has logarithmic-order norms $\lesssim\sqrt l$ by [SR40 (1)](surface40.md), or by CT34 §6 with reduced scale $T$ and bounded subdivisions in the small-box variant. There $J=O(\log(2T))$. A bottom spatial face uses only $B_y=L_y$ as before.

To prove the last line of (2), use the exact bottom coefficient $-b_{\rm bot}$ of IM69 §2. Each scalar weight is a sum of first differences of the two cut Green kernels at time distance $a+O(1)$ from the plane. On $1+a+|x-y_{\rm sp}|\asymp l$ its spatial differences of orders $k=0,1,2$ are bounded by $C l^{-3-k}$. For example in the Fourier formula of [SH67 §2](shell67.md), a derivative of lattice order $1+k$ supplies $1+k$ difference factors. A smooth frequency annulus at radius $\rho\le1$ contributes at most $C_M\rho^{3+k}(1+\rho|v|)^{-M}$ at displacement $v$, by rescaling and integration by parts on the annulus. The complementary smooth frequencies decay to every order. Sum dyadically and use the product rule on the spatial cutoff. The same bounds hold after a smooth dyadic partition in spatial distance, using one inner piece of radius comparable with $1+a$ and then doubling. Each piece fits in a box of side $C l$, $l\le CT$.

Fix a tangential orientation $ij$ and one layer of the remaining spatial coordinate. On every subrectangle of this box parallel to $ij$,
$$
       \Big\|\sum_{\rm rectangle}F_z^P\Big\|_q
                  \lesssim \sqrt l + l^2\sqrt T/\lambda.            \tag{3}
$$
Indeed exchange the two runs around the rectangle by adjacent unit swaps, crossing each face once. Keep the prefix from $o$ to the initial corner. The scaled imaginary increments of the resulting loops are the signed elementary colors in the actual swap prefixes up to cost $\lesssim\sqrt l/\lambda$ per swap. This follows by multiplying by the previous loop as in FP69 §1, with the elementary moments of [H17.3](heat17.md) and the same loop bound for every intermediate word (boundedly many runs after the common prefix). The signs are all the same. The final loop costs $\lesssim\sqrt l$. Changing each new path to its actual bottom path costs $\lesssim\sqrt T/\lambda$ per face by the comparison loop through $o$ and Hölder. These are moment estimates in the original law, even though the result is $X$-measurable.

Sum by parts in both directions of the rectangle. The total absolute mixed-difference weight is $O(l^{-3})$ on each layer, including the two edge differences and the corner if the sum is stopped at the box edge. Multiply (3) by this bound and sum over $O(l)$ transverse layers. The cost per dyadic piece is $\lesssim l^{-3/2}+\sqrt T/\lambda$. Summation proves (2).

## 2. Rotate the coefficient before differentiating it

For the outer common side $u=s_z\le C r$ of a fixed neighborhood of the whole word, put
$$
                A_z=C_z\operatorname{Ad}_{G_z P_z^{-1}} .
$$
Use $P_z$ from (2), with a new centered tree for each $z$. Then
$$
 \|A_z\|_{C_0J}\lesssim\sqrt u,\qquad
 \|\Pi A_z\|_2\lesssim (u^2+u^{3/2}\sqrt r)/T^2 .                  \tag{4}
$$
For the first estimate cancel the common prefix. For the second, use the signed expansion of FP69 (3) on the local $V$'s. Taylor errors cost $\lesssim u/\lambda$. In each swap compare to the **individual** $L_i$ of (2) with constant tensor coefficients, now including the extra rotation in the comparison error. This rotation is a loop of length $O(r)$ and can be replaced by identity in the leading term at the same coefficient error $\lesssim\sqrt r/\lambda$ in logarithmic moments and scaled gradient. The previous loop and the change from the swap prefix to $P_i$ obey this bound as well. The real swap term costs $O_{\log}(1/\lambda)$ per face. The multiplicities of the elementary list have first norm $\lesssim u^2$, maximum $\lesssim1$ and $4/3$ norm $\lesssim u^{3/2}$ by the rectangle construction. IM69 (3),(5) on the **unrestricted** list of errors give divergence cost $\lesssim u^{3/2}\sqrt r/\lambda$ by Young with $K_T$ in $\ell^{4/3}$, residual $\lesssim u^2/T^2$ and contraction $\lesssim u^2/\lambda$ by path summability. For each retained $L_i$, (2) gives $\|\Pi L_i\|_2\lesssim T^{-2}$. All swept faces are in the forward half-space, by monotonicity of the two clamped descents after the common prefix. This proves (4).

In $A_z L_z$ use (2) again. The $W_z$ part costs $\lesssim\sqrt u/T^2$. For the divergence the product rule leaves only $(\partial A_z):a_z$ after projection. Its second norm is $\lesssim\sqrt u/\lambda$. To see the improvement over the $O_{\log}(\sqrt r/\lambda)$ comparison in FP69 (2), keep the exact last rotation in $A_z$. An insertion at tail $b$ into a short suffix of $C_z$ compares the color transported by the outer prefix $Q_b$ to that transported at $z$ by $G_z$. In outer coordinates the two colors for the same input $\xi$ are
$$
 \operatorname{Ad}_{Q_b P_b^{-1}}\xi,\qquad
 \operatorname{Ad}_{G_z P_z^{-1}}\xi .
$$
The positive tail is reached through the reversed step on a negative traversal. Their relative rotation uses $G_z^{-1}Q_b$ and $P_b^{-1}P_z$, each of length $O(u)$ after cancellation. The first uses the common outer cell and the second the centered inner offset. Thus their discrepancy costs $\lesssim\sqrt u/\lambda$. Resetting the bounded local $V$'s to identity costs the same. At alignment the derivative of $f$ is a sum of cross products, zero on its own inserted color. Common-prefix insertions retain a deviation by conjugation. Derivatives on the final rotation have a factor $1/\lambda$ times $C_z$. The scalar kernel sums on all these paths, proving the contraction bound. In these products one may interpolate any second-norm estimate used with another logarithmic-order factor to $2+c/J$ for fixed $c$, since all the local sums, their derivatives and their predictions have polynomial sup bounds in $\lambda$. In particular the bottom term contributes $(\Pi A_z) B_z$, and hence
$$
 \|\Pi(C_z F_z^G)\|_2\lesssim
 \frac{\sqrt u+(u^2+u^{3/2}\sqrt r)
                     ((1+a)^{-3/2}+\sqrt T/\lambda)}{T^2}.          \tag{5}
$$

## 3. Count the heights on each seam

At fixed $u$ the ordinary count in the shell is $O(r^4/u)$. In addition
$$
 \sum_{z:\,s_z=u}|w_z|(1+\mathrm{height}(z))^{-3/2}\le C/u,                      \tag{6}
$$
A spatial child seam has at most $C r^3/u$ sites per layer, and the height weight is summable. Time child seams have spacing comparable to $u$ and lie at distance at least $c u-O(1)$ from zero by the **outer** offset at $o$. Their height weights therefore sum to $O(u^{-3/2})$ for large $u$. Clamping adds no extra time seam since the common side uses only the actual nonnegative vertices. Bounded $u$ uses the whole layer count.

Sum (5) with (6). The three numerator costs are $\lesssim r$, $\lesssim r$ and $\lesssim r^2\sqrt T/\lambda$ respectively. Since $r\le C T$ and $T^2\le C\lambda$, they give (1). No bound uniform over exceptional bottom configurations was used.
