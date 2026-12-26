# TP212c. A tensor estimate for ordinary long periods, including a single slow ratio

26 December 2026 UTC. Use the stationary and periodic isotropic four-dimensional Wilson SU(2) laws of [HT212c](heat212c.md), spatial side $s\ge4$, fixed $\beta>0$. Here use the **unscaled** gradient operator $\mathcal L$ on all links, with the same unit round metric. Write
$$
 Q_b^{\rm st}(t)=\operatorname{Tr}_{\rm inv}\exp[-t\mathcal L_b^{\rm st}],
 \qquad Q_N^{\rm per}(t)=\operatorname{Tr}_{\rm inv}\exp[-t\mathcal L_N^{\rm per}].
$$
The first uses $b$ bonds and both stationary endpoint factors. The second uses the ordinary Wilson circle of $N$ bonds. The time $t$ is artificial and is **not** a physical lag. Let $r_j=e^{-E_j}$ be all positive ratios of the actual normalized row transfer, decreasing from $r_0=1$, with multiplicities. Put $a_j=\sinh^2(E_j/2)$. There is no empirical input.

## 1. Exact charge for a shared list of labels

Write $p_g$ for the transition density at lag $g$ against the stationary row law $\pi$. Suppose
$$
         |p_u(x,y)-1|\le\eta<1,\qquad u\ge g,\quad\text{all rows}.
$$
At fixed side and coupling this holds for some $g$ at every positive tolerance, by continuity, strict positivity, compactness and iteration of the resulting minorization, using the bounded last kernel. No estimate uniform in side is assumed. On a circle put $M\ge2$ disjoint blocks of $b$ bonds with at least $g$ bonds in each intervening arc. Then for all $t>0$,
$$
 \boxed{\quad Q_N^{\rm per}(t)\ge
     [Q_b^{\rm st}(\sigma t)]^M,\qquad
          \sigma=\left(\frac{1+\eta}{1-\eta}\right)^2.\quad}         \tag{1}
$$
The loss is paid in heat time **once**, even for $M$ much larger than $1/\eta$.

After integrating the intervening arcs the density against independent stationary blocks is the product of the $M$ joining kernels $p_{u_i}(Y_i,X_{i+1})$, divided by $\operatorname{Tr}P^N$. Here $X,Y$ are the first and last spatial rows. This follows by the Markov transform, the Perron factors cancelling on closure. The internal temporal links have their true conditional laws. Do not replace the joins by one simultaneously.

Take any finite list of distinct words on a finite alphabet of orthonormal invariant stationary block eigenfunctions, with levels $q_a$ (including the constant). Use their product functions on the same circle. Their Gram $G$ is invertible by positive density, and their gradient Gram is $\sum_i K_i$ by disjoint supports. For a particular $i$ delete just the two adjacent joins in both integrals, keeping the scalar normalization. The reference law is the product of the ordinary stationary block at $i$ and one finite rest measure. Group the **same** list by its letter there. The reference matrices are
$$
                 G^{(i)}=\bigoplus_a G_a,\qquad
                 K_i^{(i)}=\bigoplus_a q_a G_a
$$
with positive definite rest Grams on the words of each group. In particular
$$
 \operatorname{Tr}(G^{-1}K_i)\le
     \sigma\operatorname{Tr}((G^{(i)})^{-1}K_i^{(i)})
     =\sigma\sum_{\text{words }w} q_{w_i}.
$$
Use $G\ge(1-\eta)^2G^{(i)}$, $K_i\le(1+\eta)^2K_i^{(i)}$ and positivity inside the trace. No simultaneous diagonalization is required. The sum on the left is the trace after orthonormalizing the product functions. Take the first $d$ words in order of additive energy, for **every** $d$ through the whole alphabet power. Ky Fan bounds each initial sum of actual invariant levels above by the corresponding sum of $\sigma\sum_i q_{w_i}$. Taking the supremum of $d x$ minus the sums gives a lower on the actual trace of $(x-\mathcal L)_+$. Integrate with $t^2 e^{-tx}$ and enlarge the alphabet. This proves (1).

The price is real. For two uniform circle variables with joint density $1+c h_1h_2$, $h_i=\sqrt2\cos x_i$, $0<c<1/2$, take $1,h_1,h_2,h_1h_2$. The Gram has unit diagonal, off-diagonal $c$ at $(1,4),(2,3)$ and their transposes, zero otherwise. The gradient Gram is diagonal $0,1,1,2$. Its trace after orthonormalization is $4/(1-c^2)>4$. Even the unchanged marginal laws do not protect the uncharged prefix argument. This tests that argument, not reversal of a full heat inequality.

## 2. True transfer inputs on one block

Write $N_b(x)$ for the number of invariant stationary gradient levels through $x$, including zero. For $\theta_k=\pi k/(b+1)$, $1\le k\le b$, we obtain
$$
 N_b(14\beta u)-1\ \ge\
    \sum_{j\ge1}\#\left\{k:
    \frac{a_j+\sin^2(\theta_k/2)}{\cos^2(\theta_k/2)}\le u\right\}.  \tag{2}
$$
On the separate **open temporal-gauge** law, with spatial derivatives alone and one simultaneous row gauge, replace $14$ by $4$, delete the denominator in the test and keep $k\le(b+1)/2$. Do not use the latter cost on the full circle.

Here are the norm and energy arguments. For a finite combination $f=\sum_{j\ge1}f_j v_j$ of real invariant row eigenfunctions use the bond prediction $h_f=u_f(W)$ of [GD119 §3](singular119.md) and [WG211b §1](ward211b.md), $W=(X+Y)/2$ in the transported frame. On this open chain we may change to temporal gauge for the expectations. In the original variables each term uses only its two rows and their joining time links. Put
$$
 d(f)=\sum_j \frac{r_j(1-r_j)}{1+r_j}|f_j|^2,\quad
 \phi_f=(I+P)^{-1}Pf,\quad R_f=h_f-\phi_f(X)-\phi_f(Y),\quad
 H(f)=\|R_f\|^2.
$$
The projection of $h_f$ on all additive row readings equals the two displayed $\phi_f$ terms. Each endpoint prediction is $Pf$, so the residual is orthogonal at both ends and therefore at every other row by Markov conditioning. This also holds in temporal gauge on noninvariant row tests, since the endpoint predictions are themselves invariant. For a sum over bonds with variable coefficients, this projection has Gram on each eigenmode
$$
             r T_b(r)-d I,\qquad (T_b)_{ij}=r^{|i-j|},\quad
                  d=r(1-r)/(1+r).
$$
Its diagonal is $2r^2/(1+r)$, and at lag $k>0$ its entry is $r^{k+1}$. Distinct eigenmodes are orthogonal in this projected Gram. The Laurent symbol is $d[(1+\cosh E)/(\cosh E-\cos\theta)-1]$. Compression of the inverse of a strictly positive operator dominates the inverse of the compression by the variational formula for the inverse form. Apply this to $\cosh E$ minus the nearest-neighbor half adjacency on the infinite line. Its compressed matrix is diagonalized by the normalized Dirichlet sines. Thus the squared norm is bounded below by the diagonal sine form with weights
$$
                   d\,\frac{\cos^2(\theta_k/2)}
                            {a_j+\sin^2(\theta_k/2)}.              \tag{3}
$$

Write $q_f$ for the ambient derivative of $u_f$ in $W$, with $\Pi_X$ tangent projection on the row. Let $D(f)=E|\Pi_Xq_f|^2$, $J(f)=E|E[\Pi_X q_f\mid X]|^2$. Then
$$
               0\le J\le D\le 4\beta(d-H).
$$
Indeed the noisy posterior has squared norm $\langle f,Pf\rangle$ and its conditional mean over noise has squared norm $\|\phi_f(X)+\phi_f(Y)\|^2+H$. The difference is $d-H$. Gaussian Bessel on the first chaos gives the derivative bound.

The spatial derivative energy of a sum of consecutive bond terms in the sine transform of the input list is the sum of $(D+\cos\theta_k J)/2$ evaluated on the transformed inputs. Each end contributes $D/4$. Only adjacent bonds share a row, giving cross term $J/2$ by conditional independence, reversal and symmetry of $h$. This proves the temporal-gauge variant by $J\le D$ at nonnegative cosine.

For the full law differentiate **before** the gauge change. Variation of the joining temporal links acts by the spatial vertex generators on $Y$. By simultaneous invariance it is minus the action on $X$. Given $X$ the latter uses a fixed linear map applied to $\Pi_X q_f/2$, of squared operator norm at most $12$ before the factor $1/2$ (six edges per site and two ends per edge). The variance costs at most $3(D-J)$. The conditional mean can instead be evaluated on $Y$. Both projected row terms have zero generator derivative. Integrate the residual by parts against the conditional law proportional to $K(X,Y)\rho(Y)$, where $K$ is the temporal-gauge crossing and $\rho$ invariant. For any fixed Lie array $v$, the score in that direction obeys
$$
 E[(A_v^Y\log K)^2\mid X]=-E[(A_v^Y)^2\log K\mid X]
       \le \beta\sum_{e}(|v_{e^-}|+|v_{e^+}|)^2\le 12\beta |v|^2 .
$$
Differentiate the left and inverse right quaternion actions twice to get the first bound. Conditional Cauchy in the direction of the mean pays $12\beta H$ without a dimension factor. Time links belong to just one bond. Their contributions therefore add as diagonal forms, unchanged by the sine transform. In total each transformed input costs at most
$$
          \tfrac72D+(\tfrac12\cos\theta_k-3)J+12\beta H
             \le 14\beta d .
$$
Use (3) and min-max on the entire selected span to prove (2). These are **one-path** modes. No independence in physical time was used.

## 3. Pressure, absolute loss and the order of limits

Write $\gamma=\inf_{b\ge1}\lambda_1(\mathcal L_b^{\rm st}|_{\rm inv})$ and
$$
               p(t)=\limsup_{N\to\infty} N^{-1}\log Q_N^{\rm per}(t).
$$
By filling the circle with $\lfloor N/(b+g)\rfloor$ blocks, (1) gives even for the liminf
$$
          p(t)\ge\frac{\log Q_b^{\rm st}(\sigma t)}{b+g}.
$$
Hence $\limsup_{t\to\infty}-\log p(t)/t\le\gamma\le14\beta a_1$ by sending $g$ large at each fixed $b$, then using $k=1$ in (2) and taking $b$ large. The same replication gives a different sufficient test. If for every sufficiently large fixed inverse spacing $m$ and every sufficiently large spatial side at that $m$,
$$
 \limsup_{N\to\infty}
 \frac{\log\log Q_N^{\rm per}((C m^2/(14\beta))\log N)}{\log N}
                   \le\delta<1,                                  \tag{4}
$$
with common $C>0,\delta$, then
$$
             m E_1\ge 2m\,\operatorname{arsinh}
                            \left(\frac{\sqrt{(1-\delta)/C}}{m}\right).
$$
Indeed a block excitation of cost $q$ gives a lower exponent $1-\sigma C m^2 q/(14\beta)$ by (1), also when negative. Send $\sigma\downarrow1$ for each fixed block and then use (2). No change of spatial size or cutoff inside the long-period limit. The threshold excludes a single arbitrarily slow level, without a minimum overlap, and thus gives loss over every fixed physical increment after any prior wait. A common total strongly continuous match with constants identified would inherit that bound. A static centered level directly repeated would violate the test. The finite Wilson transfer itself has simple top by strict positivity.

For the scalar Gaussian comparison with covariance $e^{-E|j|}/(2\beta\sinh E)$, the periodic gradient levels are Hermite sums of the linear frequencies $4\beta(\sinh^2(E/2)+\sin^2(\pi k/N))$ by diagonalizing the precision. With time $(C m^2/(4\beta))\log N$, the log heat exponent is $1-Cm^2\sinh^2(E/2)$ at fixed $m,E>0$. Use the minimum for the upper and a band of order $N/\sqrt{\log N}$ modes for the lower. Thus a positive physical mass passes for suitable constants, and a single extra coordinate of physical energy tending to zero defeats every uniform strict margin. The same failure holds for a finite set of nonzero massless momenta as spatial size grows, from its smallest energy. This is a different comparison from exchanging all limits at once.

**Decision.** The uniform loss would follow from a logarithmic-time bound on ordinary full gradient heat even with arbitrary fixed-side prefactors. But (1) already forces all the stationary finite-block gradient gaps in that case. Test whether the pressure and the worst stationary block rate actually coincide before using (4) as a simplification. The physical estimate and an interacting construction are open. [Finite diagnostics](tensor212c.py) cover the sine form and a failed free product price. Same-family arguments without independent or formal verification.
