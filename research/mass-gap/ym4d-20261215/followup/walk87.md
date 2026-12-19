# RW87. A half-space estimate on the fully noisy plane

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument from a837c4aff0. Independent verification open.

Use ordinary stationary four-dimensional SU(2) Wilson Gibbs laws with $\beta\ge1$ and the normalizations of [RV87](reverse87.md). With $T$ the spatial-first squared posterior covariance in [EX86 (6)](excess86.md) and $M,s,r$ from [two-slab (895)][two], we get
$$
 \boxed{\displaystyle
 \limsup_{t\downarrow0}\left\{
       \frac{T(t)}{\beta^2}+\frac{M(t)}{\beta^2 t}
                        +\frac{s-r(t)}{(\beta t)^2}\right\}
                          \le C\beta^{-4/7}.}                      \tag{1}
$$
The constant is absolute. This controls all the eigenvalues in EX86 (7) together. The spatial limit comes first, then the small-noise limit at the given law and coupling. The estimate does not allow choosing a positive scaled noise and taking $\beta$ to infinity first. The right side is positive at every fixed coupling.

## 1. Target for the local construction

Write $\lambda=\sqrt\beta$. Use $D$ for all plane derivatives in fixed invariant frames, and put
$$
       \|f\|_*=\|f\|_{L^2}+\lambda^{-1}\|Df\|_{L^2({\rm HS})}.
$$
For a spatial link $i$ out of the origin on the plane $X$, write $a_i$ for its forward half score, $m_i=E[a_i\mid X]$. For every integer $1\le n\le\lambda^{4/7}$ we construct smooth local $v_i(X)$ and $u_i(X,A)$ from the plane and the forward half $A$ with
$$
 E[u_i\mid X]=m_i-v_i,\qquad
 \|u_i/\lambda\|_*\le C(n^{-1}+n^{3/4}/\lambda).                    \tag{2}
$$
Translate and use all three directions. By [VL87 (2)](lift87.md) with $n=\lfloor\lambda^{4/7}\rfloor$, the variance density $d_u$ is at most $C\beta^2\lambda^{-8/7}$. Thus $\limsup e(t)/t\le16d_u$. Apply EX86 (6), with $e(t)=2tT(t)+o(t)$, and integrate the upper on $M$ using (895). This proves (1) once (2) holds.

We give the construction in raw links. The only moment and cancellation inputs are [XC70 (2)–(4)](cross70.md). In particular no unknown estimate of the decay of equilibrium correlations is used.

## 2. The transported cochain

Coordinates are $(z,r)$ in $\mathbb Z^3\times\{0,1,\ldots\}$, with index $0$ for the increasing depth direction. At any vertex use the path from the origin along spatial axes in order $1,2,3$ on the plane, then straight to depth $r$. Use signed straight segments and write $P$ for the product along the path. For $\mu<\nu$ take the face loop $W_{\mu\nu}$ with steps $+\mu,+\nu,-\mu,-\nu$ from the vertex. Put
$$
        \phi_{\mu\nu}(z,r)=\operatorname{Ad}_{P}
                                  \lambda\operatorname{Im} W_{\mu\nu}.
$$
These are three real components in the common frame. Extend antisymmetrically. With $a_i^{\rm sp}$ denoting the half spatial score,
$$
             a_i/\lambda=a_i^{\rm sp}/\lambda+\phi_{0i}(0,0).
$$
Indeed varying the last inverse link inserts $\exp(-h)$ on the right of the face loop, giving the positive imaginary part for the real half trace derivative.

Use ordinary forward cubical differences $d$ on edges and $d_2$ on faces, with counting adjoints. Thus $(d f)_{\mu\nu}=\partial_\mu^+ f_\nu-\partial_\nu^+ f_\mu$. Write $I$ for the projection deleting the spatial edges of $X$. On every retained edge $e$ put $L_e$ equal to **minus** the full Wilson score at that edge transported by the path to its tail and divided by $\lambda$. Put $L_e=0$ on the deleted edges. Every retained edge has all its incident faces in the closed half. Its path never uses that edge. Integrating that single link with its conditional density gives
$$
                              E[L_e\mid X]=0.                      \tag{3}
$$
Write $R=1+|z|_1+r$ at an edge or cube base. Throughout the region $R\le n+10$,
$$
   \|(I d^*\phi-L)_e\|_*+\|(d_2\phi)_{\rm cube}\|_*
                                          \le C\sqrt R/\lambda .   \tag{4}
$$
The two bounds are componentwise, at any such edge and cube.

### Transport errors

For each elementary face $\|\lambda(1-W)\|_p\le C_p$ at fixed finite order by XC70 (2), using any coordinate as time. A strip of width one and length $b\le C_0\lambda^{2/3}$ satisfies
$$
                          \|1-W(b,1)\|_4\le C\sqrt b/\lambda .     \tag{5}
$$
Here are details as in [UT34+ §1](tensor34-plus.md). Gauge away the unit transverse links. The loop product factors into $x_e y_e^{-1}$ transported by prefixes on the lower straight line, in reverse order. Replacing this product minus one by the sum of its transported imaginary parts costs at most a constant times the square of the sum of the chords, by telescoping unit products. Its fourth norm is $O(b^2/\lambda^2)$. For each component of the sum multiply by $\lambda$ and use XC70 (3) with $p=6$ and directions given by these lower prefixes, of array norm $\sqrt b$. Replacing prefixes by upper ones costs $C b^2/\lambda$ in sixth norm by telescoping the prefix and using twelfth moments on both factors. Divide by $\lambda$ and use the length restriction. Reversal or translating the strip leaves the same chord bound.

For two neighboring vertices the first canonical path followed by the connecting edge differs from the second path by a bounded number of strips of width one and length at most $R+2$. Commute a spatial step through the vertical segment and the later ordered axes, then combine or cancel in its own axis. Vertical steps combine directly. Thus the difference of the two transports in fourth norm is $O(\sqrt R/\lambda)$ by (5). The derivative of either transport in the scaled plane variables $\lambda^{-1}D$ has Hilbert–Schmidt norm at most $C\sqrt R/\lambda$ pointwise. Indeed there are $O(R)$ distinct edges with bounded multiplicities, each differentiated product uniformly bounded before scaling. This also applies with a bounded number of extra steps. The scaled derivative of an untransported $\lambda\operatorname{Im} W$ is bounded pointwise. Hence replacing a frame by another one of the above costs $C\sqrt R/\lambda$ in the star norm of a face reading, by Hölder. All strip lengths fit (5) with a fixed $C_0$.

In the score at a retained edge the contribution of each face to the negative scaled score is its signed incidence times the scaled imaginary part, transported to the edge tail along the face. This follows by cyclic permutation in the real trace, inserting $\exp(h)$ before a forward link or $\exp(-h)$ after an inverse link. Comparison with the canonical paths around that face proves the first bound of (4).

On a unit cube first use common transports on a spanning tree from its lower corner, after the path to that corner. This change has just the error estimated above. In this gauge each cube edge differs from one by $O(1/\lambda)$ in fourth norm. A tree edge is one and each remaining fundamental loop reduces by a bounded number of unit face moves in the cube. Each such local edge has scaled derivative $O(1/\lambda)$ before transport from the corner. Expand the face products in the edge deviations, using conjugation for reversal. The linear imaginary part is the ordinary curl of the imaginary edge deviations and cancels under $d_2$. After multiplication by $\lambda$ the remaining polynomial has fourth norm $O(1/\lambda)$ by the same face moments at bounded higher orders, and scaled derivative of second norm $O(1/\lambda)$ by the product rule. The common outer transport costs at most another $C\sqrt R/\lambda$ in the asserted bound. This proves (4).

## 3. Boundary sign and walk

Write $\mathcal L$ for the scalar graph Laplacian on the half-space, degree seven at depth zero and eight elsewhere. With $d_s$ the spatial curl and $\phi_{\rm sp}$ the spatial plane faces, put $B_i(z,r)=\mathbf 1_{r=0}(d_s^*\phi_{\rm sp})_i(z)$. Then
$$
      (d I d^*\phi+d_2^*d_2\phi)_{0i}
                               =\mathcal L\phi_{0i}+B_i.          \tag{6}
$$
Extend by zero to negative depths. The full-space sum with no deletion is the componentwise Laplacian by commuting forward and backward differences. On mixed faces no incident cube is lost. At depth zero deleting the bottom spatial edge adds $(d^*\phi)_i(z,0)=-\phi_{0i}(z,0)+B_i(z,0)$ to the full expression. The first term reduces the degree by one. In particular $B_i$ only reads $X$.

Let $p_j$ be the probabilities at step $j$ from the origin for $1-\mathcal L/16$. They are the fold under $r\leftrightarrow-r-1$ of the same lazy walk on $\mathbb Z^4$. We use
$$
 \sum p_j R\le C\sqrt{1+j},\qquad
 \|p_j\|_{\ell^2}\le C/(1+j),\qquad
 \sum_{\{x,y\}} |p_j(x)-p_j(y)|\sqrt{R(x)+R(y)}
                                  \le C(1+j)^{-1/4}.              \tag{7}
$$
In the last sum take nearest neighbors in the half-space. The first follows by second moments. For the second, the unfolded Fourier multiplier is $1-\sum_\mu(2-2\cos k_\mu)/16$ in $[0,1]$, bounded by $\exp(-c|k|^2)$ on the frequency cube. Integrate its $2j$-th power and use bounded multiplicity of folding.

For the last bound one can sum on the unfolded space. At each step choose an axis uniformly, then move by $-1,0,1$ with probabilities $1/4,1/2,1/4$. Conditional on the counts $b_\mu$ the law factors into centered binomials with $2b_\mu$ trials. In one coordinate the sum of absolute first differences is twice the central mass, at most $C/\sqrt{1+b_\mu}$. Weighted by one plus the absolute coordinate the sum is bounded by a constant by telescoping each monotone side. Other coordinates have first moments $O(\sqrt j)$. The mean of $(1+b_\mu)^{-1/2}$ is $O((1+j)^{-1/2})$ by Cauchy and the integral of $(3/4+x/4)^j$ over $[0,1]$. Thus the differences have total mass $O((1+j)^{-1/2})$ and first weighted moment $O(1)$. Cauchy gives (7).

Use angle brackets for the walk average against the indicated weights. Define
$$
 \begin{split}
 v_i/\lambda&=a_i^{\rm sp}/\lambda
                         -\tfrac1{16}\sum_{j<n}\langle p_j,B_i\rangle,\\
 u_i/\lambda&=a_i/\lambda-v_i/\lambda
                  -\tfrac1{16}\sum_{j<n}\langle p_j,(dL)_{0i}\rangle .
 \end{split}                                                       \tag{8}
$$
Equation (3) proves the conditional identity. Telescope $\phi_{0i}(0,0)$ into $\langle p_n,\phi_{0i}\rangle$ plus the sum of the walk averages of $\mathcal L\phi_{0i}/16$. By (6) the remaining errors in (8) are the averages of $d(I d^*\phi-L)$ and $d_2^*d_2\phi$ in the mixed component. Move one difference to $p_j$ in each. The first error vanishes on deleted edges before applying $d$, so the depth differences use only pairs of nonnegative depths. For the second, testing a mixed component in $d_2$ uses only spatial differences. Thus (4), (7) bound the total star norm of the errors by $Cn^{3/4}/\lambda$.

## 4. Final walk average

The scaled derivative from the paths in $\langle p_n,\phi_{0i}\rangle$ costs $Cn^{1/4}/\lambda$ by (7) and the face second moment. A direct plane derivative of a mixed face occurs only at depth zero and at its own distinct bottom spatial edge. Its cost is at most $C\|p_n\|_{\ell^2}$.

For the values, change paths to go up at the origin and then across the row at depth $r$. Sweeping the spatial path through $r$ layers costs at most $Cr\sqrt{1+|z|_1}/\lambda$ in second norm on the scaled face, by (5) for the three segments per layer and fourth moments. The average is at most $Cn^{3/4}/\lambda$ by walk second moments. Use temporal gauge and symmetrize the spatial transports between rows $r,r+1$ at an additional averaged cost $Cn^{1/4}/\lambda$. The face reading before spatial transport is $-Z_e$ in XC70.

At each layer take $q_z=p_n(z,r)$ on direction $i$. For each component of the lower transported sum, XC70 (3) at $p=2$ bounds the second norm by
$$
      C\left(\|q\|_{\ell^2}
                    +\lambda^{-1}\sum_z q_z\sqrt{1+|z|_1}\right).
$$
Indeed the prefix change in that test has precisely the one-layer strip bound just used. The upper sum has the same bound. Apply XC70 (4) with the common root line to the symmetrized sums and take the square root. The result is bounded by $C(\|p_n\|_{\ell^2}+n^{1/4}/\lambda)$, bounding the error in the sum of norms if needed. This proves (2) by (7) and (8).

The gain here comes from using differences of the walk weights on both errors and retaining open-color cancellation for its final average. Summing absolute face readings at the end would give only a constant. At fixed $\beta$ the strip and curvature errors do not go to zero as the walk length grows. In particular (1) gives no control of the integral through arbitrary positive heat times.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
