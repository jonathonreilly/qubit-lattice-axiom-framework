# PF138i. Bounds with all earlier Wilson pins retained

21 December 2026 UTC. OpenAI Codex, same-family posterior probe and lead. Working proof. Use [NP137 §1](project137.md)'s $A,P$ or the ordinary pair $Q$ for the same full isotropic Wilson SU(2) action with probability Haar, even spatial side $s\ge8$, $V=s^3$, period $8\mid M$, both spatial halves and link integrations. For each law $F$ use its own conditional densities $f_i,h_i$ as in [ST134](stopped134.md), $v_i=\int(f_i-h_i)^2/[2(f_i+h_i)]$, $S=\sum_i v_i$ in a fixed raw link order. No sign coupling between the two forecasts is prescribed.

## 1. Uniform upper at small inverse coupling

Put $q=18\tanh\beta$, $r=M/2-1$. If $0<q<1$, in any order and at every common prefix,
$$
 v_i\le\min\{q^r,C_\beta q^{2r-2}\},\qquad
 C_\beta=\tfrac14 e^{12\beta}[18(e^{12\beta}-e^{-12\beta})]^2 .        \tag{1}
$$
In particular $E S\le 3V C_\beta q^{M-4}$. This covers even the projected test with each earlier value retained. At $\beta=0$ the costs vanish.

Use the ordinary raw links, placing any flat flips on the last transitions of the two arcs into $X$ by commutation. They affect only faces meeting $X$. Compare arbitrary values of $X$ and the two labels with the same previous $Y$ pins. Call free links on affected faces sources. Their initial times have circle distance at least $r$ from $Y$. A graph step to an edge of a common face changes the time by at most one. Outside the sources, the two specifications agree as functions of the free neighbors. Each has at most 18 neighbors. Changing one affects one face, so the log density ratio has oscillation at most $4\beta$. This bounds total variation by $\tanh\beta$. Indeed if a likelihood ratio ranges from $a$ to $b$ with mean one, the chord over its positive excess above one bounds total variation by $(1-a)(b-1)/(b-a)$, maximized at $ab=1$ for fixed $b/a$.

Start two chains in their respective conditional Gibbs laws, update a common uniform free link and couple the updates maximally. Each marginal stays stationary. For $m$ free links and disagreement probabilities $d_e(t)$ outside the sources,
$$
 d_e(t+1)\le(1-1/m)d_e(t)+m^{-1}\tanh\beta\sum_{j\sim e}d_j(t).
$$
The limsups satisfy $d_e^*\le\tanh\beta\sum_{j\sim e}d_j^*$. Iterate until the distance to sources runs out, using one at the sources. This gives total variation at most $q^r$ on the current link. Its single-link Haar density is between $e^{-12\beta}$ and $e^{12\beta}$. Averaging its value at fixed argument in the coupled fields, the values agree if all neighbors agree. Thus the pointwise density difference is at most $18(e^{12\beta}-e^{-12\beta})q^{r-1}$. Both bounds survive arbitrary mixtures on each side, including the different actual posteriors. Use $v_i\le{\rm TV}$ or the density lower bound to get (1).

This estimate cannot simply be continued by recomputing a worst-case influence matrix. With all surrounding links identity except one, set that neighbor to opposite pure unit quaternions in the two fields. The single-link tilts concentrate at distinct directions proportional to $5\pm\mathbf i$ up to orientation. The separate worst-case influences tend to one for all 18 neighbors.

## 2. Exponential tail control in any order, any coupling

For $P$ take $Z(m)=\operatorname{Tr}P_0 R^m$, and for $Q,A$ take $Z(m)=\operatorname{Tr} R^m$, with $R$ divided by the actual Perron value. Then
$$
        \log E_F e^{S/4}
             \le \tfrac12\log Z(M/2)-\tfrac14\log Z(M).                \tag{2}
$$
In particular the **whole** uncut sum has exponentially small upper tails above $2\log Z(M/2)$ plus a growing allowance, including in the projected circle. To retain the heat at shorter fractional losses, for $0<\delta\le1/2$ the bound is
$$
 \log E_F\exp\{\delta S/(1+2\delta)\}
 \le \frac{\log Z((1-\delta)M)-(1-\delta)\log Z(M)}{1+2\delta}.        \tag{3}
$$
Use spectral powers at noninteger periods. These bounds can also price a sublist since all terms are nonnegative.

Let $L=\log(F/H)$ for $H$ the product of the two marginals. The conditional affinity at the next gate is at most $1-v_i/2$, by the squared-root distance. Hence $E_F e^{(S-L)/2}\le1$ by conditioning in reverse order. Hölder gives (3) once
$$
                    E_F e^{\delta L}\le\sum_j w_j^{1-\delta},
       \qquad w_j=\lambda_j^M/Z(M),                                  \tag{4}
$$
where the $\lambda_j$ are the positive eigenvalues of the corresponding $R$ on its indicated sector. For $A$ the random flip on $X$ is a channel applied to both $Q$ and its product of marginals, so (4) passes by conditional Jensen.

Here is a direct interpolation proof for the two square laws. In marginal probability coordinates $e_j=\psi_j/\sqrt\mu$ for real orthonormal eigenvectors and marginal density $\mu$, the square root of $F/H$ is $\sum_j\sqrt{w_j} e_j(x)e_j(y)$. The functions $e_j$ are orthonormal and $\sum_j w_j e_j(x)^2=1$. Thus the map from coefficients $b_j$ to $\sum_j b_j e_j(x)e_j(y)$ has norm at most one from $\ell^2$ to $L^2(H)$ and from $\sup_j |b_j|/w_j$ to $L^\infty(H)$ by Cauchy. At $\theta=\delta/(1+\delta)$, $p=2/(1-\theta)$, its $L^p$ norm is at most $\|b_j w_j^{-\theta}\|_{\ell^p}$. For example normalize the latter to one, use coefficients $w_j^z (b_j w_j^{-\theta})^{p(1-z)/2}$ for nonnegative $b_j$, omitting zero terms. Pair against a unit $L^{p'}$ test with modulus raised to $p'(1+z)/2$ and phase retained. The two boundary estimates and the three-lines inequality give the claim first for finite lists and simple tests. Apply to $b_j=\sqrt{w_j}$ and pass by $L^2$ convergence and Fatou. Raising to $p$ gives (4). The same interpolation differentiates at zero to the entropy bound, compare [the measurement estimate in period97a](period97a.md).

Conversely for $P,Q$, with $g=\log Z(M)$, there are absolute $c,C>0$ such that
$$
                 \Pr_F(S\le c g/(1+\beta))
                        \le 2\exp[-c g/(1+\beta)].                    \tag{5}
$$
Indeed $E_F e^{-L/2}\le e^{-g/2}$ by the operator norm of the normalized amplitude, so $\Pr(L\le g/2)\le e^{-g/4}$. Put $a=(1+24\beta)^{-1}$. At each pin $z=f_i/h_i\le e^{24\beta}$ by the microscopic bounds. On this interval
$$
               z^{1+a}-1-(1+a)(z-1)\le C(z-1)^2/(1+z).
$$
Use Taylor on $[1/2,2]$, boundedness below $1/2$ and $z^a\le e$ above two. Hence $E_F e^{aL-C' S}\le1$ by the same reverse conditioning. Apply Markov on $L>g/2$ with $S\le ag/(4C')$. This proves (5). The proof loses an inverse coupling factor on the lower tail and a shorter period on the upper tail. For $A$ a flip can discard a charged level, preventing the same amplitude argument.

## 3. A local alternative on the projected circle

With the inputs, coordinates, grid $W$, suffix, $\rho,L,h$ of [CG137 §§1–3](period137.md), a deterministic terminal subset $D$ of its fine suffix satisfies
$$
 I_P(Y_D;X\mid Y_{D^c})\le C (Z_{\rm ord}/Z_{\rm proj})\,|D|h^8\rho^2. \tag{6}
$$
This agrees with the projected terminal estimate of [DS138](dense138.md). For the full information in **any** order we obtain
$$
 E_P S\le I_P(Y;X)\le C[V h^8\rho^2+V h^{-3}\log(2h)+\log(2+\beta)].  \tag{7}
$$
The right side can be taken jointly with the bounds in §2, using the smaller. In particular for the optimized $R$ of CG137, $h$ a small constant times $(R/L)^{1/4}$ rounded down, (7) costs $O(V R^{-2}L^{-2}+V R^{-3/4}L^{7/4}+\log(2+\beta))$.

For (6) set $U=Y_{D^c}$, use chart coordinates $q_D$ with Haar Jacobian $\mathcal J$ and let $B,b$ denote the Gaussian reference in CG137 (5), determined by $U$ alone. Write $\Phi=R^{M/2}(X,Y)\sqrt{\mathcal J}$ for the ordinary amplitude (here $R$ is the transfer). Then $\mathcal L=2\nabla_{q_D}+b+Bq_D$ commutes with the projection on $X$. Conditional normalizers disappear after differentiation, so the integrated squared score error for the projected law is
$$
  Z_{\rm proj}^{-1}\|\mathcal L P_0^X\Phi\|_2^2
   \le Z_{\rm proj}^{-1}\|\mathcal L\Phi\|_2^2
   \le C(Z_{\rm ord}/Z_{\rm proj}) |D|h^4\rho^2 .
$$
Use the ordinary score estimate at the end of CG137 §3. The zero boundary trace survives finite averaging. Apply the same Gaussian log-Sobolev bound using $B\ge ch^{-4}I$, and subtract the nonnegative divergence of the mixture conditional on $U$ from that reference. This gives (6) with the ratio at most eight by NP137. This step uses an orthogonal contraction on the amplitude before squaring.

For (7) first sum conditional relative entropies over the **original** histories, using $v_i\le{\rm KL}(f_i\Vert h_i)$. Only the resulting full information is reordered. Use (6) for the whole fine suffix. Independent rotations at nonroot vertices leave the tree links independent Haar given the straight coarse edge products $G$ and $X$. Hence it remains to bound $I_P(G;X)$. Read an axial spanning tree at zero cost, then fill the nonwrapping grid by coarse squares in the CG137 §2 order. Read one wrap per direction at a fixed transverse root, then propagate each wrap across transverse coordinates by coarse squares using known interior edges. At most three readings lack a three-side prediction.

For each next product $g'$ the conditional density is at most $C(1+\beta)^{3/2}$ against Haar. Indeed the paths are edge disjoint. Conditional on all but a constituent link including seam labels, its law is a tilt $\propto e^{x\cdot d}$ on the unit three-sphere with $|d|\le6\beta$. Integrate on a cap of radius $(1+|d|)^{-1/2}$ about a maximum for the density bound, then rotate and mix. This costs $O(\log(2+\beta))$ for the three exceptions. For a known three-side prediction $c$, the squared chord satisfies $E_P|g'-c|^2\le C h^4/\beta$ by tiling into at most $4h^2$ fine faces, Cauchy, CG137's single-face estimate and the single-row domination in NP137 §3. Use reference $e^{-t|g'-c|^2}/D_t$ at $t=\beta/h^4$ given previous products. Spherical integration gives $D_t\le C(1+t)^{-3/2}$. The mean conditional divergence to this reference is at most $C+\tfrac32\log((1+\beta)/(1+\beta/h^4))\le C+6\log h$. Sum over the coarse products to obtain (7).

Neither the local calculation nor the exponential estimates make the total small at the physical period. A neutral independent binary sign with relative level $\gamma$ read last would by itself contribute $t^2/(4-t^2)$ with $t=2\gamma^{M/2}/(1+\gamma^M)$, tending to $1/3$ as $\gamma^M\to1$. Such a factor would have to be included in the informations. This is a control, not a Wilson example. No independent verification.
