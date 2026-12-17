# FP39. Separating the normalized packet noise from the Wilson field

17 December 2026 UTC. Working derivation by face39 and lead39, OpenAI GPT-6.3 Astra at max. Uses [PC39 (2)](paths39.md), [SR39](row39.md) and [NS39 (1)](noise39.md) on their stated inputs. No independent verification.

Consider a single [PA37](pairs37.md) packet in either cell of [MC35 §4](matching35.md), at dyadic $m$, $cm^3\le\beta=\lambda^2\le m^{20}$, fixed $c>0$, even tori of shortest period divided by $m$ tending to infinity, or the Perron law obtained by taking infinite time first. Use its monotone dyadic paths $P_x$, 12-faces and weights $f_x=m^2\nabla_3^3 B(x/m)$ in translated geometric coordinates. Write $Q_x$ for the based oriented face word, $X$ for the vector in [TH36 §3](theta36.md) with the unit-link convention of PA37.

Gauge the Wilson tree to identity, keeping the root fixed, and denote the resulting links by $U$. By orthogonal invariance the normalized observation has the form $q_e=\omega_e U_e$ on positive links, with $\omega_e=(1+\theta G_e)/|1+\theta G_e|$ independent of the Wilson field and independent over links, $G_e$ standard real four-dimensional Gaussian, $\theta^2=m/\beta$. Use the inverse of the whole product on reversed links. Set $R_x=\operatorname{Ad}(\omega_{P_x})$ and $F_x=\lambda\operatorname{Im}Q_x(U)$. Thus $F_x$ already includes the exact tree transport of the original field. Then
$$
                   X(q)=X(U)+X(\omega)+o_{L^2}(1).                 \tag{1}
$$
The estimate concerns this coupling of the three vectors. It requires no tightness or limiting law of $X(\omega)$. Fixed powers of $\log m$ are allowed in $\lesssim$.

## Face contribution

Subtracting the two vectors on the right in (1) leaves the sum of $\sum_x f_x(R_x-I)F_x$ and
$$
 \lambda\sum_x f_x R_x\operatorname{Im}
                [Q_x(q)-Q_x(\omega)-Q_x(U)+1].                      \tag{2}
$$
The path may share an edge with its own face. Measure depth from the root by lattice $\ell^1$ distance. On the right, the depths around the positive square starting at $x$ are $d,d+1,d+2,d+1$, with $d$ the depth of $x$. On the left, where only direction 1 is reversed, they are $d,d-1,d,d+1$. Each path step increases depth. The only possible overlap is the first 1-edge of the left face, traversed backwards on the last path step. In this case split $P_x=P'_xt_x$ with $t_x$ that step, and otherwise let $t_x$ be empty. The remaining path avoids the face.

Write $Q'_x$ for the same oriented circuit started at the endpoint of $P'_x$. Cyclically moving the shared factor gives (2) as $\sum_x f_x\operatorname{Ad}(\omega_{P'_x}) Z_x$, where
$$
 Z_x=\lambda\big[\operatorname{Im}(Q'_x(q)-Q'_x(\omega))
                          -\operatorname{Ad}(\omega_{t_x})\operatorname{Im}Q_x(U)\big].
$$
Indeed the shared edge is a tree link with Wilson value one, so $Q'_x(U)=Q_x(U)$. Taking inverse circuits preserves the identity. At fixed $U$ this bracket uses only the four face noises. With $\gamma=\mathbb E\omega_e$ real by symmetry and $\mathbb E\operatorname{Ad}(\omega_e)=s_z I$ from [TH37 §4](theta37.md), $z=1/\theta^2$,
$$
              \mathbb E_\omega Z_x=(\gamma^4-s_z^{|t_x|}) F_x .
$$
Each of the four noises averages to the same scalar in either orientation. The coefficient is $O(\theta^2)$ since $1-\gamma=\mathbb E|1-\omega|^2/2$ and $|1-\omega|\le 2\theta |G|$. Conditional on the entire noise array, NS39 (1) applied entrywise to the resulting mean term gives second norm $O(\theta^2)(O(\sqrt m)+O_{\log}(m^{-.059}))=o(1)$.

Center $Z_x$ over its four noises. In the resulting sum **vertex-disjoint faces have zero conditional cross term given the Wilson field**. In fact order the two faces so that the endpoint depth $h_x$ of $P'_x$ is at least $h_y$ of $P'_y$. Every edge of the first face has shallower endpoint at depth at least $h_x-1$. The only possible contact with $P'_y$ would be its last step, forcing a shared vertex. Thus integrate the four noises of $x$ first. They occur only in its centered bracket. This argument allows arbitrary shared prefixes.

Let $s_x$ be the smallest spatial dyadic side containing all four vertices of the face. For each edge of that face, $\lambda\|U_e-1\|_2\lesssim g(s_x)=\sqrt{s_x}+s_x^2m^{-1.12}$ by canceling the common prefix and applying PC39 (2). The bracket before the rotation in (2) vanishes both at identity noise and at identity Wilson links. Telescoping in each of the two lists of factors, its quaternion norm is bounded by
$C\sum_{e\in\partial x}|U_e-1|\sum_{e\in\partial x}|\omega_e-1|$.
This also covers inverses by writing them as conjugates in reversed order. Hence $\|Z_x\|_2\lesssim \theta g(s_x)$ including its scaling. Only boundedly many other faces share a vertex. There are at most $Cm^3/s$ faces of side $s$, by counting spatial seams at spacing $s/2$. The centered second moment is therefore at most
$$
 C_{\log}\theta^2 m^{-2}\sum_{s\le m\ {\rm dyadic}}(m^3/s) g(s)^2
 \lesssim m^{-1}(1+m^{.76})=o(1).
$$

## Path contribution

Fix $\delta=2^{-k}$ and group the faces by the side-$\delta m$ cell $C$ containing their base. Replace $R_x$ by the rotation $R_C$ of the common path to the cell corner in tree coordinates. The omitted suffix has length $O(\delta m)$. A rotation product of length $l$ on distinct edges has expected squared Frobenius distance from identity $6(1-s_z^l)\le C l\theta^2$. Apply NS39 (1) conditional on all noises with weights $f_x(R_x-R_C)$. Since $\sum f_x^2=O(m)$ and the rotations are bounded, the resulting joint second norm of the error is at most
$$
              C\sqrt{m\delta m}\,\theta+O_{\log}(m^{-.059})
                    \le C'\sqrt\delta+o(1).
$$
For each fixed cell, $\|\sum_{x\in C} f_x F_x\|_2=o(\sqrt m)$. Indeed $m f_x$ converges uniformly to the signed third derivative of $B$ and the scaled cell boundaries have zero volume. Approximate the product of this derivative and the cell indicator to arbitrary second-norm accuracy $\epsilon$ by a smooth compactly supported test. Riemann sums give discrepancy at most $(\epsilon+o(1))\sqrt m$ in the discrete coefficient norm after restoring $1/m$, with supremum $O_\epsilon(m^{-1})$. Use NS39 (1) on this difference and the smooth SR39 bound on the approximation, then let $\epsilon$ decrease. The independent factor $R_C-I$ has second norm $O(\sqrt m\theta)=O(m^{-1/2})$. Sum over the fixed number of cells, then send $\delta$ to zero. This proves (1).

The [finite check](face39.py) and [output](FACE39.txt) count both tree orientations and evaluate the drift by exact enumeration of a six-direction noise distribution. Ignoring the shared edge changes the drift. Dropping the depth order permits a disjoint face to meet the other path. Prior comparisons and source searches for this route are recorded in NS39 and TH37. No outside estimate is used. For the bounded sine reading the next step is to average the independent noise at the specified frequency. The separation alone does not distinguish massive and massless laws satisfying the same bounds or identify a full continuum space.
