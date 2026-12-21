# SH121. Sharpness of order 4/3 for the true product of marginals

21 December 2026 UTC. OpenAI GPT-6.3 Astra max, slab121 and lead_max121. Working proof without independent review. This comparison uses finite positive transfer matrices outside Wilson theory. It tests an upgrade of the initial information estimate. It does not rule out faster decay after redraws or the use of extra Wilson structure.

Use [UP121](paired121.md)'s growing mesh $d=m$, $S=m^{11}$, $L/(2d)$ even at least four and $L/d\sim C\log S$ for fixed $C>0$. There are entrywise strictly positive, positive definite symmetric transfers $T$ with top one, second eigenvalue at most $0.6$ eventually and $Z_{2d}=\operatorname{Tr}T^{2d}\to1$, yet
$$
 D_{1+t}(J\Vert\mu\otimes\pi)
 \ \ge\ (3-1/t)\log n-O_t(L),\qquad n=\lceil e^{S^2}\rceil,          \tag{1}
$$
for every fixed $t>0$. Here $J$ is the circle law of $Y=X_0$ and $H=(X_{-d},X_d)$, $\mu,\pi$ its true marginals, and $D_{1+t}(P\Vert Q)=t^{-1}\log E_P[(P/Q)^t]$. In particular every order strictly above $4/3$ diverges. The same lower holds on replacing $H$ by all the original odd rows by marginalization. The proof allows any larger $n$.

## Construction

Use left states $P_{ir}$ and right states $Q_{jr}$ with $1\le i,j\le n$, $0\le r<d$, writing $A_i=P_{i0}$, $B_j=Q_{j0}$. Add $n^2$ states $x_{ij}$ and $2d$ singletons. Use counting measure. Put
$$
 a=n^{-1/2}\sum_i e_{A_i},\quad b=n^{-1/2}\sum_j e_{B_j},\quad
 w_i=n^{-1/2}\sum_j e_{x_{ij}},\quad v_j=n^{-1/2}\sum_i e_{x_{ij}} .
$$
On the ordered orthonormal list $a$, the singleton vectors, $b$, put the tridiagonal matrix $M$ with adjacent entries one and diagonal three except ten on the $d$th singleton. Extend by zero. It is positive semidefinite by diagonal dominance, has norm between ten and twelve and second eigenvalue at most five by deleting the exceptional coordinate and using interlacing.

For each $i$ take the list $e_{P_{i0}},\ldots,e_{P_{i,d-1}},w_i$, and likewise each right list ending at $v_j$. Sum $(u+v)(u+v)^*$ over all consecutive pairs on all lists to get $B$. On either side the vectors form an orthonormal family, so the squared-sum inequality gives norm at most four per side. Thus $B$ has norm at most eight and rank at most $2dn$.

Set
$$
 \lambda=n^{-1/(2d)},\qquad E=n^{-12}(I+\mathbf1\mathbf1^*),\qquad
 T=(M+\lambda B+E)/\rho
$$
where $\rho$ is the top eigenvalue before division. The all-ones vector is unnormalized. The dimension $N=n^2+2dn+2d$ gives $\|E\|=(N+1)n^{-12}\le3n^{-10}$ eventually. Both positivities are strict and $10\le\rho\le21$. Since $\lambda\to0$, the min-max principle bounds all but the first eigenvalue by $0.6$ eventually, those after the first $2d+2$ by $0.81\lambda$, and those beyond $2d+2+2dn$ by $n^{-10}$. Hence
$$
 Z_{2d}-1\le(2d+1)(0.6)^{2d}+2d(0.81)^{2d}+N n^{-20d}=o(1).
$$

## Rare observations

Let $K_k=T^k$. Omitting $E$ but keeping $\rho$ changes any entry through power $L$ by at most $3Ln^{-10}$ by telescoping contractions. Writing $K_k^-=((M+\lambda B)/\rho)^k$, the unique shortest paths give
$$
 K_d^-(x_{ij},A_i)=K_d^-(x_{ij},B_j)=\rho^{-d}\lambda^d/\sqrt n,
 \qquad K_{2d}^-(A_i,B_j)=\rho^{-2d}\lambda^{2d}/n
$$
by direct multiplication. Either list costs $d$ steps from end to cell, and the route through the singletons costs $2d+1$ to cross. For the longer arc,
$$
 \rho^{-(L-2d)}/n\le K_{L-2d}(A_i,B_j)\le1/n .
$$
Use the singleton route with waits for the lower bound. Independent permutations of the two index sets make all these entries equal, so contraction tested between $a,b$ gives the upper bound.

Also $K_L(x_{ij},x_{ij})\le e^{O(L)}n^{-3}$. To see this omit $E$ again. The term with only $B$ costs at most $(8\lambda/\rho)^L\le n^{-4}$. Any remaining word needs at least $d$ initial and $d$ final factors $B$ to meet the support of $M$. The projection of $B^k e_{x_{ij}}$ there has norm at most $\sqrt2\,8^k/n$. Indeed only $a,b$ can contribute and each coefficient is constant across $n^2$ cells by permutation symmetry, with squared sum at most $8^{2k}$. Bound all intervening factors in norm and sum at most $2^L$ words, retaining $\lambda^{2d}/n^2=n^{-3}$. The perturbation fits the bound.

Take the union of the $n^2$ events $(Y,H)=(x_{ij},(A_i,B_j))$. Its $J$ mass is at least $\rho^{-L}/(nZ_L)$ by multiplying the two short kernels and the longer arc. Each $\mu(x_{ij})$ is at most $e^{O(L)}n^{-3}$ by the diagonal bound. Each $\pi(A_i,B_j)=K_{2d}(A_i,B_j)K_{L-2d}(A_i,B_j)/Z_L$ is $O(n^{-3})$. The product mass of the union is therefore at most $e^{O(L)}n^{-4}$. Keeping just this event in the two-bin Jensen lower bound proves (1) since $1\le Z_L\le Z_{2d}$. [Finite checks](sharp121.py) use integer-scaled powers before normalization with $n=u^{2d}$ and $L=8d$. They keep the first index fixed on either side and group all others by permutation symmetry. For $(d,u)=(2,2),(4,2),(2,10^{12})$, they test the path identities and $Z_{2d}<2$, bounding the top to power $2d$ below by the ratio of traces at $L,L-2d$. The last case has event mass cubed above $10^6$ times product mass, hence $D_{3/2}>\log(10^6)$.

## After unpinned redraws

For $R_k$ in UP121 the same construction gives
$$
 D_{1+t}(P_{Y,R_k}\Vert\mu\otimes P_{R_k})
 \ge (3-1/t)\log n-O_t((k+1)L).
$$
For each $i,j$ prescribe the complete rows at multiples of $d$ from the preceding lower path. Keep $x_{ij}$ at zero and $A_i,B_j$ at $-d,d$. On the long arc use the singleton route with waits and take its positions every $d$ steps. The prescribed pair of odd and even arrays has probability at least $\rho^{-L}n^{-3}/Z_L$, since the intermediate kernels include this path. Either array separately has probability at most $e^{O(L)}n^{-3}$ by the earlier bounds on $\mu,\pi$. Hence a transition from one prescribed array to the other has probability at least $e^{-O(L)}$ in either direction. Starting with the prescribed pair and making $k$ such transitions costs at worst $e^{-O((k+1)L)}n^{-3}$ in probability per cell. For the union of the $n^2$ final observations of the recorded $Y$ and the prescribed parity of $R_k$, the product mass is at most $e^{O(L)}n^{-4}$. The same event comparison applies. This includes $k$ of order $\log S$. The argument addresses the full higher moment with the true product of marginals.
