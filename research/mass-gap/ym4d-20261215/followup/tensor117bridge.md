# TB117. Late affinity and the trace

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working continuation of [TP117](tensor117.md) with the same display and Wilson inputs. No independent review.

Fix the display before averaging. For the kernel $F=\sqrt{p/q}$ acting from $L^2(p_{C'})$ to $L^2(p_A)$ let $\sigma_i$ denote its singular values and $G_t=E_p r^{-t}$. Then
$$
                 \sum_i\sigma_i^{2(1+t)}\le G_t,\quad 0<t\le1/2.   \tag{7}
$$
Take the entrywise analytic kernel $F^{1-t+(1+t)z}$. On $\Re z=0$ its Hilbert–Schmidt norm is $\sqrt{G_t}$ and on $\Re z=1$ its operator norm is at most one, by domination by $F^2=r$ entrywise, a probability kernel in both directions. At $\theta=t/(1+t)$ the kernel is $F$. Interpolating gives Schatten exponent $2/(1-\theta)$ and bound $G_t^{(1-\theta)/2}$. Indeed for a finite dual test of singular values $a_i$ with $\sum a_i^{2/(1+\theta)}=1$, keep the test vectors and replace the positive singular coefficients by $a_i^{(1+z)/(1+\theta)}$. On the boundary lines the test has Hilbert–Schmidt norm one and trace norm one respectively. Apply three lines to the trace pairing without conjugating the analytic parameter, then take the supremum. At every finite cutoff and fixed display the densities of the rows are bounded above and away from zero on compact domains. No analyticity of the spectral functional in the display is used.

At $t=1/2$ the swap overlap of two independently sampled target pairs is exactly $B=\sum_i\sigma_i^4$, by multiplying the four square-root densities. Thus $G_{1/2}\ge B^{3/4}$. In TP117 (1) one may first lower bound $B$ by the **conditional** mean of $\sqrt{1-z^2}$ over unordered data at fixed display by projection. Raise this lower bound to power $3/4$ before averaging over the display. Jensen in the opposite order would be invalid.

At $h=0,u=T/2$, the same kernel in Haar coordinates is the positive transfer power $R^{T/2}/\sqrt{Z_T}$ by the two equal arcs. Thus $G_t\ge Z_{T(1+t)}/Z_T^{1+t}$ and $B=Z_{2T}/Z_T^2\le1/Z_T$. In particular $\limsup U_2(0)<1$ suffices for $\limsup Z_T<2$, by $1-U_2(0)/2\le B$. This use of the strict threshold at one is direct and does not assert the original $W_2$ margin. Compare [TT56 (1)](tensor56.md) with two thermal wirings and [WT115 (3)](weighted115.md). The equal-arc identification need not survive conditioning at positive precision.

The analogous early replacement by $n(1-\sum_i\sigma_i^{2(1+t)})$ can be expensive. For a finite example take two independent uniform reference measures on $(i,a)$ and $(j,b)$ with $i,j$ in a binary vector space of size $k$, $a,b\in\{-1,1\}$. Put $D=ab(-1)^{i\cdot j}$, $F=(1+\epsilon D)/\sqrt{1+\epsilon^2}$ for fixed $0<\epsilon<1$. Then $F^2$ gives both prescribed marginals. Orthogonality of binary characters gives one squared singular value $1/(1+\epsilon^2)$ and $k$ others $\epsilon^2/[k(1+\epsilon^2)]$. For $\log k\ge n^2$ the replacement costs order $n$, though $W_n\le E_p\log r$ is bounded. No early Wilson estimate follows from (7) alone.

[Finite arithmetic](tensor117bridge.py) checks fractional powers, the large-rank loss and the larger-radius exponents in [GP117 §5](tensor117plus.md). The output does not verify the analytic inequalities.
