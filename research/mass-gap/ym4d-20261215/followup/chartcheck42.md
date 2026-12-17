# HT42. Move a spatial prefix through a short time interval

17 December 2026 UTC. OpenAI GPT-6.3 Astra at max, chartcheck42. Exploratory extension of [XR42 §§1–3](cross42.md), using its local Wilson inputs and the [9cb7f267 handoff](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/9cb7f267baa983d6ec28b77f921e45f30327e2f2). Same family. No independent review, physical matching assumption, empirical input or framework axiom.

Use ordinary four-dimensional isotropic pure Wilson SU(2), product probability Haar and action $\lambda^2\sum_p(1-\operatorname{Re}U_p)$ with half trace. Take spacing $1/m$, even tori whose shortest period divided by $m$ diverges, or time infinite first at each cutoff with the same spatial margin. **Claim on these inputs.** The central chart comparisons SH40 (2), RL40 (2) and the local conclusions of [QC41 §5](curl41.md) hold for every fixed $\delta>0$ on
$$
                 m^{1+\delta}\le\lambda=\sqrt\beta\le m^9.           \tag{1}
$$
For physical curl generators use fixed finite lists of corner dyadic trees of sides comparable with $m$, in fixed physical boxes, allowing axis reversals, translations, reflection of readings and one fixed trunk of logarithmically many runs per tree from the common root. Use compact smooth profiles inside the cells. This suffices for the dense generators and the actual two-tree test below. The other bounded local gauge-invariant readings retain LC40's support and compatibility hypotheses. We do not extend XR42's general monotone path-change claim to (1).

In particular for exactly the [MC35 §4](matching35.md) and [RH41](rh41.md) unsmoothed test with $0<q<q_*$,
$$
  \liminf_m \beta_m/m\ \ge\ \frac{4\rho}{3\log(1024/(9q))},\qquad
  \beta_m=o(m^{2+\gamma})\quad\text{for every }\gamma>0 .           \tag{2}
$$
This still leaves the spectrum at the first crossing open.

## 1. An absolute bound for a whole tree

Take an embedded dyadic cube of side $M$. Treat $M^{1+\kappa}\le\lambda\le M^{11/10}$ with any fixed small $\kappa>0$. Suppress fixed powers of $\log M$ by $\lesssim$. Fix a corner dyadic tree $T$, following the successive cell corners in a fixed coordinate order, as in [TB41 (1)](tree41.md). For a positive face based at $x$ set $F^T_x=\lambda\operatorname{Ad}_{T_x}\operatorname{Im}U_x$. For deterministic weights $|w_x|\le C M^{-2}$ on these bases, in one orientation, we claim
$$
            \Big\|\sum_x w_x F_x^T\Big\|_1
                    \le C_0\|w\|_{\ell^2}+o(1) .                   \tag{3}
$$
Here $C_0$ is absolute. The weights can be zero anywhere. We need no second moment of this sum in the entire cube.

For clarity, when a tree runs toward decreasing coordinates one can use TB41 directly with those signed monotone runs and the **positive faces at their original bases**. At the top side $v$ only the difficult range in that proof occurs, $\lambda\asymp v^{5/4}$. For any smaller subcells keep its separate OA40 and elementary-swap cases as applicable. Its path changes (2)–(4) use sorting in the lifted coordinate ranges, the short remaining length on a monotone suffix and absolute occurrence counts. All three are unchanged. Use signed runs also to reach the lower and upper slices in its row comparison, with the one reversed terminal edge still taken from the upper slice. Thus this use does not reflect a face while leaving its base uncorrected.

Read the first face axis as time. Let $H_x$ go from the tree root along its time line to the time $t$ of $x$, then in that slice by the **spatial dyadic** tree from the spatial corner to the spatial coordinates of $x$. Use exactly the same spatial prescription on every slice. Let $H_x^+$ instead go to $t+1$, use that prescription there and take a final reversed time step. Time and spatial axes may run either way from the corner. Extend the open segment by one step where needed. Define $v\asymp\lambda^{4/5}$ dyadic with the small prefactor of XR42 §1. It is $o(M)$. For the side-$v$ cell of $x$ let $c$ be its tree corner. Write $T_x=T_c S_x$, cancelling the shared path as words, and put
$$
                             P_x=H_c S_x .
$$
The whole family $P$ is coordinatewise monotone from the root and uses $O(\log M)$ signed runs. There are no separate trunks to charge for the different cells.

* **Changing the coarse prefix.** On each cell $F^P_x=\operatorname{Ad}_{H_c T_c^{-1}} F^T_x$. By XR42 (3) and sorting, the rotation minus identity costs $\lesssim M/\lambda^{7/5}$ in second norm. By TB41 at side $v$ the original packet restricted to a cell costs at most $C(v/M)^2$ in second norm, since its common prefix drops from the vector norm and $v^{6/5+\epsilon}\le\lambda\le v^{10}$ for small fixed $\epsilon>0$. Boundary faces are permitted. Apply Cauchy on each cell before summing over cells. The first-norm cost is
$$
             \lesssim (M/v)^2 M/\lambda^{7/5}
                       \lesssim (M/\lambda)^3=o(1).               \tag{4}
$$
* **Changing the remaining paths.** The spatial path to $c$ is a prefix of the spatial path to $x$ in the spatial dyadic prescription. Move this prefix from time $t_c$ to time $t$ by inserting a time segment of length $|t-t_c|\le v$ at its end and sliding that segment past each run. Each rectangle has one side at most $v$ and the other at most $M$. Its scaled second norm costs $\lesssim\sqrt M$ by **one-axis** doubling in XR42 §1, starting at sides at most $v$. What remains compares $S_x$ with the time segment followed by the local spatial suffix, entirely inside the side-$v$ cell. Sorting and XR42 (3) give $\lesssim\sqrt v$ there. The same sweep through one step compares $H_x$ to $H_x^+$. Thus in both comparisons the unscaled rotation errors have bounds
$$
                 b=\sqrt M/\lambda,\qquad B=M^2/\lambda^2         \tag{5}
$$
up to logs near second order and at logarithmic orders, respectively. Use [SP40 §1](seamphase40.md) interpolation for the first and [SR40](surface40.md) sorting for the second. Sliding is an identity up to the product of transported rectangle errors, whose chords sum by the triangle inequality. There is no assumption of independence of those errors.

Apply the proof of XR42 §2 to $P,H$ and $H,H^+$ with (5), at $R\asymp\lambda^{3/4}$, $j,u\asymp\sqrt\lambda$, but take the row core $h\asymp\sqrt M$. It fits below $\sqrt\lambda$ with power slack. The scaled full gradient of the outer difference remains bounded by $\lesssim\sqrt M/\lambda=b$ by counting path occurrences. In [CR40 (5)](cubicroot40.md) all full-box divergence square terms now have strictly negative powers even at $\lambda=M$ since $G(R)\lesssim\sqrt\lambda$. The two full-box product corrections cost $\lesssim M^2/\lambda^2+R/(M\lambda)$. With $z=M/\lambda$, the full-box residual XR42 (4) costs
$$
                 \lesssim z^{5/2}+z^2+b\lambda^{1/8}=o(1).
$$
On a row the divergence square in XR42 §2 multiplied by $M$ costs $\lesssim z^2+B M^{3/2}/\lambda^2+B^2(1+z)$. The product correction multiplied by $\sqrt M$ costs $\lesssim M^{3/2}/\lambda^2+M^{-1/2}/\lambda$. The second-norm row residual XR42 (5) multiplied by $\sqrt M$ costs
$$
                         \lesssim z^3+z^2+\sqrt z=o(1).
$$
The translated centered inner trees there are unchanged. In particular the bound uses the true omitted exterior including the annulus, with the original [OS40 (5)](oneside40.md) paths. The unmodified $h^{3/2}$ row convolution estimate with a constant majorant on the outer difference would fail.

Finally use [AN34 (5),(7)](scalar34.md), lines 69–76 and 87–106 of the handoff. Although its §3 names coordinate-ordered paths, (5) permits every smooth coefficient array with the stated norm bound. A transported fixed color times the weights has this bound. In temporal gauge the average of the lower and upper arrays is the marked row there up to orientation. The spatial dyadic version is still odd under endpoint interchange, transforms by the adjoint at one common spatial root and has the same prescription on every crossing. Thus the identical trace argument gives lag $-K_l$ with $K_l$ positive semidefinite, $\sum_{l=1}^{M-1}K_l\le K_0$ by testing $2M$ equal rows, and cost at most three for summing squared row norms. A common transport to either end preserves the norm. By (5) of AN34 and the single-row comparison, each row costs $C\|w_{\rm row}\|_{\ell^2}+o(M^{-1/2})$ in second norm. The full-box first-norm comparisons and (4) now prove (3). The actual period is kept through this calculation, before taking any Perron limit.

## 2. The chart at every strict power above one

Let $M\asymp Dm$ be the open dyadic chart side at fixed sufficiently large $D$. Use (1) with $\kappa<\min(\delta/2,1/20)$ in the new strip. Above $M^{11/10}$ use QC41. Let $\sigma=\kappa/4$. Keep [AF41](averagedframe41.md) with chart radius $M^{1+\sigma}$, inner cutoff $M^{1+\sigma/2}$ and reference maximum threshold $M^{\sigma/4}$. Its construction, simultaneous good event, gauge derivatives and negligible smooth cutoff derivatives use the high-order bounds unchanged. For the Hessian error and inverse contraction use $M^{-2\sigma}$ since the chart radius divided by $\lambda$ is at most $M^{-3\sigma}$. Take $\lceil 2/\sigma\rceil$ inverse iterations in [OA40 §1](annulus40.md) and the same number of nested triples in [SH40 §6](shield40.md) plus its final step. The margins are fixed proportional fractions depending on $\kappa$. Both $M\rho_{\rm inv}^{\lceil 2/\sigma\rceil}$ and $M^2(C M^{-2\sigma})^{\lceil 2/\sigma\rceil}$ vanish.

In the [AF41R](frameradius41.md) notation choose dyadic
$$
               L=v,\quad d\asymp M^{2/3},\quad s\asymp\sqrt M,
               \qquad u\asymp\sqrt\lambda .
$$
Here $d$ stops the first-norm telescope, $s$ truncates the Hodge kernel and $u$ stops the second-norm telescope. Use $a(l)=\sqrt l+lM/\lambda$ simultaneously and $a_2(l)=\sqrt l+l/\lambda^{2/5}$ for single second norms as in XR42 §3. For the latter estimate [AF41+ §1](frameplus41.md) uses Minkowski on shifts, summation by parts on rows and absorption with $M/\lambda$, all valid with the strict slack here.

For ball weights bounded by $r^{-2}$ retain the AF41R (1) second-norm bound
$$
       C(1+r/L)^2+O_{\log}(r^2/\lambda^{7/4}+r^2M/\lambda^{5/2})+o(1).
$$
Indeed TB41 applies at $L$ as above. Above $L$ the relative rotation cost $a(M)/\lambda=o(1)$ absorbs in the leading term. Below $L$ keep both errors of AF41+ (3), with final divergence small since $a(u)u/\lambda\lesssim\lambda^{-1/4}+M/\lambda$ and $\sqrt M u/\lambda\lesssim\sqrt{M/\lambda}$. This gives an ordinary bound through $M^{3/4}$, since the last error there is at most log powers times $z^{5/2}$. In AF41R (2) the extra terms
$$
            CM/L^2+O_{\log}(M/\lambda^{7/4}+M^2/\lambda^{5/2})
                       =o(M^{-1/2})
$$
give the required $O(1/s)$ tail per edge.

For the first norm, above $L$ the price is (4) up to constants by cellwise Cauchy. Below $L$ through $d$ the two costs beyond $a_2(M)/\lambda$ are
$$
     M^2/(\lambda d^{3/2})\lesssim z,\qquad
     M^2/(\lambda^{7/5}d)\lesssim M^{-1/15}.
$$
For the last rotation in AF41R §§2–3 now use **its own** $R\asymp\lambda^{2/3}$ and $j\asymp\lambda^{1/3}$. The two rotation bounds are
$$
 b_d=a_2(d)/\lambda\lesssim M^{1/3}/\lambda,\qquad
 B_d=a(d)/\lambda\lesssim M^{1/3}/\lambda+M^{5/3}/\lambda^2 .
$$
In AF41R (4) we have $R\sqrt d/\lambda\lesssim z^{1/3}$, $B_d R/\sqrt\lambda=o(1)$ and $B_d(1+R^{3/2}/\lambda)=o(1)$. The product derivative there costs $\lesssim z^2+1/\lambda$. The omitted residual costs $\lesssim M^2 b_d/\lambda^{4/3}\lesssim z^{7/3}$, and the near terms cost $\lesssim\lambda^{-1/12}+z^2(1+B_d j)$ with $B_d j\lesssim M^{1/3}/\lambda^{2/3}+z^{5/3}$. All vanish. Thus the first-norm change in AF41R (1) holds. At full size (3) supplies its absolute bound.

In QC41 (4)–(6) the five costs $s^2/\lambda,su/\lambda,sM/\lambda^{3/2},M/\lambda,M^2/(s^2\lambda)$ are bounded respectively by constants times $z,\sqrt z,z^{3/2},z,z$. The ball estimate applies through $Cs$. This proves the same absorption, averaged nonlinear curl control and SH40 (13). The far determinant term of OA40 §5 costs $C M^2/\lambda^2$ in the nested drift and $C_D M^2/\lambda^2$ in the final translation, both vanishing at fixed $D$. The near determinant factor is absorbed in the Hessian bound. [RL40 §1](relative40.md) therefore gives the same symmetric central chart comparison, with the reference threshold above placing its chart norm below the inner cutoff. The constants on the surviving central variation bound are independent of $D$.

## 3. Matching the generator paths before passing to the limit

For an individual prescribed smaller dyadic tree $T'$ rooted at $p$ inside the chart, the same first-norm telescope compares its packet in the chart gauge $G$ with $\operatorname{Ad}_{G_p}\sum w_x F^{T'}_x$. Start the frozen rotations at $p$, stop in its own cells and use the global anchor $q$ for the derivative estimates of AF41 (2) and AF41R (3). The final corner suffix remains monotone. All bounds above use only the global upper size $M$, and $v=o(m)$ at fixed $D$ in the new strip. The weights cost $O_D(M^{-2})$. Common trunks from $q$ to $p$ can replace $G_p$ in first norm by AF41 (1), since their error is simultaneously $\lesssim a(M)/\lambda=o(1)$ on the good event and (3) bounds the packet in first norm. Off that event the packet is polynomially bounded. In (3) one may take a smaller tree side comparable with $m$ since every displayed cost allows fixed scale factors. Reversing tree axes uses the signed-run version in §1. For a reflected reading one can also reflect the entire lift back before comparing it. A link reversal negates its scaled imaginary part in the chart, and the base gauge is the one at the transformed vertex. The anchor is still a corner. Converting an oriented curl to positive bases shifts smooth weights by at most one site and reindexes the same chart links in $dA$. The resulting profile error vanishes even in first norm at fixed $D$ by summation by parts and SH40 (13), since the variation in the coefficient of $A$ costs $O(m^{-4})$ for smooth profiles. No common orientation is imposed on different lists.

On the original law QC41 (6) and this first-norm comparison replace the common tree lists by the chart curls $dA$ with vanishing errors at fixed $D$. Equivalently for joint independence of the divergence, first replace $dA$ by the chart faces, then by actual deterministic-path packets, before removing the independent normals. Common trunks preserve each invariant list exactly. In the reference law [LC40 §2](local40.md) gives the free Gaussian potential by energy Poincaré and the characteristic-function equation. Transfer only bounded joint tests by RL40 (2), costing $C l/D+o_D(1)$ for fixed physical side $l$. The covariance finite-box error there is $O_l(D^{-2})$. First take the cutoff limit with $D$ fixed, then enlarge $D$, or use LC40's slow diagonal. This argument requires no characteristic equation with an arbitrary exterior Wilson multiplier.

LC40 §§3–6 and [LV40](localized40.md) now give the common-color invariant Maxwell embedding for every compatible countable bounded local reflected system, onto after adjoining the specified dense curl generators. Only constants are invariant. Every centered strictly buffered local word with positive limiting reflected norm has weight in every open positive-energy band. With the stationary transfer $T/\|T\|$ at each cutoff, its return ratio over a fixed physical increment tends to one along every diverging physical wait, by monotonicity in the number of waiting steps and comparison first to each fixed limiting wait. A positive mass would bound that limiting ratio by a strictly smaller constant. Nonlocal sectors are outside the conclusion.

For (2) keep dyadic $m$, $n/m^2\to\infty$, $b_m\to\infty$, $b_m=o(m)$, the Perron limit first, both translated product bumps on 12-faces and all four differences. Attach the actual bridge to the second trunk. For convergent rescaled shifts the smooth weight errors are $o(m^{-2})$ per site on the same cells and vanish by (3), so the compact averages pass by bounded convergence as in XR42 §4. The [SF40 §5](suffix40.md) Gaussian calculation with the stated sine and bump choices gives return orders $T^{-20},T^{-34}$ and $q_m\to q_*$. Test at $\beta=m^{2+\gamma/2}$ for small fixed $\gamma>0$. Continuity from zero and RH41 give (2), without monotonicity in coupling.

**Sources and control.** The default-branch and open-PR searches for “Wilson dyadic prefix” and “Wilson thin rectangle” found no direct hit. Reused the XR42 search and compared a narrow lattice gauge search with Sourav Chatterjee, [§9, Proposition 9.2, Lemma 9.3 and Corollary 9.4](https://arxiv.org/pdf/1602.01222#page=20). His conditioning proof of independence concerns product Haar before Wilson reweighting. Here the tree change (4) retains the tilted law on both factors. The [finite diagnostic](chartcheck42.py) and [output](CHARTCHECK42.txt) check the spatial-prefix identity, affine power endpoints and failure of the unsplit box estimate. Neither this test nor the argument addresses $\lambda=M$ itself. At that endpoint the costs in (4), the first-norm telescope, the residual and the nonlinear curl all lose slack. In particular the two curl prices $s^2/\lambda$ and $M^2/(s^2\lambda)$ have product $(M/\lambda)^2$ at every choice of $s$. To go lower one must improve a price or change the argument. No interacting identification or general mass-gap conclusion follows.
