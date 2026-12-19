# FC80. The order-two signal in two finite cubes

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof under [UP80](posterior80.md), [RI79](collision79.md) and [two-slab][two] (721)–(723). Independent checks outstanding.

## 1. What remains after the remote exterior is discarded

Use the fixed coupling, stationary Wilson law, cube, plane marginal and notation of UP80. Let $q_j(x,y)$ be the Haar density of the two readings on that **same cube** at times zero and $j$. Set
$$
       R_j(x,y)=q_j(x,y)/\sqrt{\pi(x)\pi(y)},\qquad
       F_L(j)=\log\iint R_j(x,y)^2\,dx\,dy .
$$
Thus $F_L$ is order-two Rényi divergence of the two-cube law from the product of its marginals. RI79 proves the corresponding rate $a(2j)$ when the second reading is the **entire** plane. For every fixed $j\ge1$ we obtain
$$
 \boxed{\displaystyle
 \max\{J_\eta(j),\,a(2j)-s_*\}
 \le\liminf_L F_L(j)/V\le\limsup_L F_L(j)/V\le a(2j) .}           \tag{1}
$$
For a maximizing law the lower is at least $a(2j)/2$ since $J_\eta(j)\ge s_*$. Thus at least half survives for **every lag**, without a zero-residual assumption. If $s_*=0$ the two rates agree for every state. Loss of a strictly positive rate at even one fixed lag would imply a strictly positive residual.

In fact for any common probability weight $\sigma$ on the cube, possibly singular and depending on $L,j$, set
$$
   H_\sigma(j)=
   \frac{\int R_j(x,y)^2\,d\sigma(x)d\sigma(y)}
        {\int P^j(x,y)^2\,d\sigma(x)d\sigma(y)} .
$$
Then for **any** $1\le j=o(L)$ at the fixed coupling,
$$
           -s_*\le \liminf_L V^{-1}\log H_\sigma(j)
                 \le \limsup_L V^{-1}\log H_\sigma(j)\le0 .         \tag{2}
$$
Here the original marginal in $R_j$ stays fixed. This includes restricting the two integrations to the same rare event. There is no analogous claim here for arbitrary *different* restrictions. No existence of an intermediate fixed-lag limit is assumed in (1).

## 2. A reflected pair

Use the compressed $M$ of UP80 (2). For each $x$ let $v_x=M^{j/2}u_x$ by spectral calculus. The norm and seam bounds are
$$
 \begin{split}
 e^{-D_j}\le\|v_x\|^2\le1,\qquad &D_j=C\beta jL^2[1+\log(L/j)],\\
 e^{-jB} P^j(x,y)\langle v_x,v_y\rangle\le R_j(x,y)
          &\le e^{jB}P^j(x,y)\langle v_x,v_y\rangle .
 \end{split}                                                       \tag{3}
$$
These hold for $1\le j\le L$. For the first lower, $0\le M\le I$ as operators gives $\|v_x\|^2\ge\|M^j u_x\|^2$. To recall the doubling estimate of RI79 (5)–(7), put $h_l=[(P^l\otimes I)f](x,\cdot)$ and $H_l=\|h_l\|/\|f_x\|$. The fixed-vector equation gives $e^{-jB} M^j h_{l+j}\le h_l\le e^{jB} M^j h_{l+j}$. Cauchy at $l=j$ gives $H_j^2\le e^{4jB}H_{2j}$. Iterate to length at least $L$ and use $H_l\le e^{C\beta V}$ there. Pair at $l=0$ with $f_x$ to obtain $1\le e^{jB}\|M^j u_x\| H_j$. This proves the claimed cost. The second line follows directly by iteration of UP80 (2) and reinserting the amplitudes, with continuity as in RI79 (4). Although the fractional power need not preserve nonnegativity, the inner product uses the integer power $M^j$. This also treats odd $j$.

Let $\omega$ be the probability proportional to $P^j(x,y)^2 d\sigma(x)d\sigma(y)$ and let $\nu$ be either marginal. For any continuous real Hilbert-space function $W$ on the cube,
$$
          \int\langle W_x,W_y\rangle\,d\omega
                         \ge\left\|\int W_x\,d\nu\right\|^2 .        \tag{4}
$$
Subtract the mean. For finite supports the kernel is positive semidefinite by taking tensor squares of Gram vectors for the continuous positive kernel $P^j$. Positivity at points follows by approximating point masses by Haar densities using positivity of the transfer as a quadratic form. Approximate general $\sigma$ by finite supports using continuity. No lower comparison for off-diagonal exterior inner products was made.

## 3. Retain the normalizer

Apply (4) with $W_x=v_x\otimes v_x$, working on real spaces. Put $S=\int |v_x\rangle\langle v_x|\,d\nu(x)$. Let $\Pi$ project on the image under $M^{j/2}$ of the space from UP80 (1) at any $\kappa>0$. Its rank is at most $N_L(\kappa)$, and every $v_x$ is within $e^{-\kappa V}$ by contraction. Consequently
$$
 \begin{split}
 H_\sigma(j)&\ge e^{-2jB}\int\langle v_x,v_y\rangle^2\,d\omega
          \ge e^{-2jB}\|S\|_{\rm HS}^2\\
       &\ge e^{-2jB}
              \frac{(e^{-D_j}-e^{-2\kappa V})_+^2}{N_L(\kappa)} .
 \end{split}                                                       \tag{5}
$$
The last inequality pairs $S$ with $\Pi$ in Hilbert–Schmidt norm and uses $\operatorname{Tr}(\Pi S)=\int\|\Pi v_x\|^2\,d\nu$. This is why approximation only in mean under $\pi$ would not suffice. The upper is $e^{2jB}$ by (3). Since $D_j=o(V)$, these bounds give (2).

For $\sigma=dx$ the denominator is precisely $\exp G_{2j}$. Use the spatial pressure limit and Jensen under the actual joint law, $F_L(j)\ge I(X_{0,D};X_{j,D})$, to get (1). This supplies no positive fraction of **the excess over Shannon** at late times. Both readings could already carry the same constant rate as the full experiment.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
