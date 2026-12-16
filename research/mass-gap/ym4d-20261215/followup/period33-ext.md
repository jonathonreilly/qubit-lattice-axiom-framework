# P33E. Exterior information for a full four-dimensional Wilson cube

16 December 2026 UTC. Same-lineage extension of [P33](period33.md), conditional on the same elementary, rectangular, Stokes and Ward inputs. The proof uses P33's operator conditioning on **both** indices. No seed or matching. This improves the range of the total information estimate in [I17](info17.md).

## Claim

Take $\lambda=\sqrt\beta$, $R$ the dyadic ceiling of $\sqrt\lambda$ and the ordinary even periods of P33. Let $U$ be every internal raw link of a four-dimensional box of $h$ sites on a side, $2\le h\le R/4$. Use a translated dyadic parent of side at most $2h$, with the $64R$ outer cube and margins of [N17](norm17.md). Let $O$ consist of all links outside the outer cube, with neither endpoint in the cube. There is a fixed comparison law $Q_h$ independent of $O$ such that
$$
 I(U;O)\le D(\mathcal L(U,O)\Vert Q_h\otimes\mathcal L(O))
       \lesssim h^4/\lambda . \tag{P33E.1}
$$
Here $\lesssim$ allows powers of $\log(2\lambda)$. The same estimate holds for the coordinate-tree rooted tuple $V$ of P33 in this box, with its corresponding comparison law. The total tends to zero for $h\le\lambda^{1/4-\epsilon}$ with fixed $0<\epsilon<1/4$. Per-link information tends to zero up to $R/4$. There is no uniform estimate for every value of the exterior. At fixed spatial period these conclusions extend to the infinite-time Perron law by weak convergence on finite records, lower semicontinuity and increasing the exterior records as in I17.

## Conditional Ward estimate

Repeat P33 §§2–3 on this single four-dimensional box with its own coordinate-order tree and the same dyadic prefix to its corner. Each cycle now has at most three width-one strips, still length $O(h)$. Use the common cutoff centered on the parent. P33.3 holds also with arbitrary bounded exterior multipliers since every varied link is in the outer cube. P33.4 holds with $h$ in place of $b$, and the scalar bounds of P33.5 use $h$ for $b$ and keep $R$. In particular the diagonal error is $\lesssim\sqrt{hR}\,h/\lambda\lesssim1$. The same scalar proof of P33.6–7 yields
$$
 \|\lambda(1-V_e)\|_4\lesssim\sqrt h,\qquad
 E\|dL\|^2\lesssim h^4/\lambda .
$$
These are unconditional moments. Passing an exterior multiplier through the Ward identity does not require pointwise moment control given that multiplier.

For the full-dimensional graph the counterpart of P33.8 is
$$
 \|\Sigma^{-1/2} y\|^2\le C\|dy\|^2 . \tag{P33E.2}
$$
Again extend $y$ by zero on tree edges, remove an exact gradient and use the same tensor identity in four dimensions. Extend each component array by reflection in each of its sides through a collar of width $\lfloor h/3\rfloor$, then multiply by a scalar cutoff equal to one on the array, zero outside the collar and of first differences $\le C/h$. Boundary reflection repeats each value and each internal difference at most a bounded number of times. The extended energy is therefore at most $C(\|\nabla_{\rm box}a\|^2+h^{-2}\|a\|^2)\le C\|dy\|^2$ as in P33 §4. For $h=2$ extend by zero. There are no other marked graphs to avoid. Use Green Cauchy as there. This bounds $E\|\Sigma^{-1/2}L\|^2\lesssim h^4/\lambda$.

The direct column estimate in P33.5 loses too much at large $h$. Instead apply P33E.2 to each **row** of $\Sigma^{-1/2}D_1$. For a scalar face component $i$ write $w_i$ for the edge coefficients representing
$$
 k\longmapsto \lambda^{-1}D_k(dX)_i-(dk)_i .
$$
In applying $d$ to a cycle row one sets its tree entries to zero. The curl of the linearized row is $d$ on ambient edge tests since $d(C_0 k)=dk$ on the internal faces. The column at face $i$ after this row-wise curl is precisely $\Sigma^{-1/2}H w_i$. Therefore
$$
 E\|\Sigma^{-1/2}D_1\Sigma^{-1/2}\|_{\rm HS}^2
       \le C\sum_i E\|\Sigma^{-1/2}H w_i\|^2
       \le C\sum_i E\|w_i\|^2 \lesssim h^4/\lambda . \tag{P33E.3}
$$
The second inequality uses P33.2 on a bounded union of monotone paths for the four edges of one face.

For the last inequality compare the signed sum of $\ell(V_e)$ around the face first to the imaginary part of its ordered product. The derivative of this difference in the four link variables vanishes at identity, and its norm is at most $C\sum|1-V_e|$ by smoothness. Each affected raw edge generator changes each $V_e$ with bounded coefficient on $O(R)$ path occurrences, counted with bounded multiplicity. Thus the expected squared coefficient sum of this part is $\lesssim Rh/\lambda^2$. The product itself is the plaquette conjugated by its coordinate path $P_x$. Its path derivative is a commutator of size $O(|1-U_i|)$ per occurrence, for cost $O(R/\lambda^2)$ by H17.3, where $U_i$ is the raw plaquette. The four actual plaquette insertions differ from the linear curl coefficients in second norm by $O(h/\lambda)$. Indeed their prefixes are $P_x$ followed by at most four local steps compared with the dyadic path to the corresponding tail. The two paths share the parent prefix and sorting the remainder, including reverse steps, costs $O(h/\lambda)$ by W10.6. Explicitly sort the signed coordinate segments into axis order, each pair crossing at most once, and cancel opposite segments on each axis. The final plaquette deviation costs $O(1/\lambda)$ more. This proves $E\|w_i\|^2\lesssim (Rh+h^2)/\lambda^2\lesssim1/\lambda$.

## The unsmoothed true tuple and the reference

Use the P33 §5 Gaussian interpolation, now conditioned on $O$. The relative score is the conditional expectation there given $(W_s,O)$ by the exterior-multiplied identity. Integrate its square and the entropy identity over $O$, using the preceding unconditional estimates. With $s_0=\lambda^{-48}$ the average conditional divergence of $X'$ from $\mathcal N(0,\Sigma)$ is $\lesssim h^4/\lambda$.

Define $Q_h$ by applying $\exp(Z/\lambda)$ to a cycle Gaussian $Z$ of covariance $\Sigma$, setting tree links to identity, applying independent vertex Haar rotations, then independent left noises of density proportional to $\exp((\operatorname{Re}g-1)/r^2)$ with $r=\lambda^{-12}$. For rooted $V$ omit the vertex rotations and the deterministic tree entries. For the raw case, independent rotations recover the true joint law with $O$ before adding noise, by gauge invariance at internal vertices. If $P$ is the actual joint law and $P'$ adds only this link noise to the graph coordinates, the conditional kernel comparison of P33 §5 gives
$$
 D(P'\Vert Q_h\otimes\mathcal L(O))
 \lesssim h^4/\lambda+C h^4 r^{-2}
 \left[(h/\lambda)^{80}+\lambda^{-2}(s_0^2 h^2+s_0 h)\right]
 \lesssim h^4/\lambda .
$$
Only the order-80 elementary strip estimate is used for the chart tail.

For clarity the original $P$ can replace $P'$ on the left. A deterministic rotation by angles $\theta_e$ changes the raw action exponent by at most $C\beta\sum_e|\theta_e|$, pointwise. For the rooted tuple, condition on all links except the non-tree internal links. The frames are fixed under these changes since the prefix reaches the lower corner monotonically and uses no internal edge. Raw shifts realizing the desired rooted rotations then have the same angles and preserve Haar. Integration and averaging independent noises show
$$
 e^{-\delta}\le dP'/dP\le e^\delta,\qquad \delta=C h^4\beta r .
$$
Indeed $E e^{C\beta|\theta|}\le1+C'\beta r$ for $\beta r\le1$ by radial integration, using $1-\cos\theta\ge c\theta^2$ on $[0,\pi]$, and Jensen gives the lower bound. For $Q=Q_h\otimes\mathcal L(O)$ split $\log(dP'/dQ)$ into its signs. Its negative part has $P'$ integral at most $1/e$. Hence
$$
 D(P\Vert Q)\le\delta+e^\delta D(P'\Vert Q)+(e^\delta-e^{-\delta})/e.
$$
This proves P33E.1 for the original tuple.

## Multiple boxes and controls

If the earlier raw boxes and a common record $O_*$ lie in each new box's exterior, the chain rule and marginalization give
$$
 D(\mathcal L(O_*,U_1,\ldots,U_m)\Vert
       \mathcal L(O_*)\otimes\bigotimes_j Q_{h_j})
       \lesssim\lambda^{-1}\sum_j h_j^4 .
$$
For rooted boxes impose this also on their frame paths. One compares to a product here. One does not assume the true records are independent. For $k$ fresh independent Wilson fields the cost multiplies by $k$. The same inequality with actual separate marginals on the right follows by the relative entropy chain rule. Pinsker yields decoupling for all bounded joint tests under a vanishing summed cost, including tests on rare labels without conditioning on their success.

As a gapless control the free four-dimensional massless Gaussian one-form has mutual information $O(h^4/R^2)$ with an exterior at distance at least $R$, by enlarging to a surrounding wall and using the exit variance estimate in L30 §5 for each component. Thus it passes the information scale. No continuum matching, positive edge or vacuum conclusion follows. [Finite test](period33-ext.py) checks the curl on the second matrix index, the four-dimensional energy identity, and the unsmoothing inequality. No independent check of the Wilson inputs.

The common-period researcher and the integrating lead used OpenAI GPT-6.3 Astra at max in separate contexts. Same family throughout. The lead read the argument and reran the diagnostic. Reproduce with `OPENBLAS_NUM_THREADS=1 python3 -E period33-ext.py` here using NumPy. See also the [rectangle bound](period33-rect.md) and its [test](period33-rect.py) and [log](PERIOD33-RECT.txt).
