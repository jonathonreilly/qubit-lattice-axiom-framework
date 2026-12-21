# TC136. A common boundary subspace for the Wilson cylinder

21 December 2026 UTC. Same-family working argument on [CT132i](corner132i.md), [PW132i](power132i.md), [UP132i](uniform132i.md), [RK132](rank132.md) and [RP132](pinned132.md). No independent check. The estimate below improves the input for [DL133](delay133.md) and the Wilson forecast upper in [CT135](tensor135.md). It leaves the total at a fixed physical interval open.

## 1. Two periodic replacements

Use pure isotropic four-dimensional Wilson SU(2) with probability Haar, cost $\beta(1-\operatorname{ReTr}U_f/2)$, both spatial half weights, all temporal links and the full gauge projection. Keep the two spectator periods at least four with product $B$. As in CT132i §1, $T_j$ is the unnormalized transfer with transverse circumference $j$ in the remaining plane,
$$
 F_j=\log\|T_j\|,\qquad f=\lim_{j\to\infty}F_j/(Bj),\qquad A(j)=F_j/B-jf .
$$
Use UP132i's rectangle $K_{x,y;\omega}$ with all four corner spectator arrays pinned, quarter weights there and side half weights. Put $P(x,y)=B^{-1}\log\sup_\omega\|K_{x,y;\omega}\|_2^2-2xyf$ with all four side lists in the norm, $b_\beta=\log(1+\beta)$. For $n=L+r$, $L\ge r\ge8$, $r$ even, write $P_y=P(L,y)$. Then
$$
 \boxed{\quad L A(n)\le
 \min\left\{\frac{P_r}{4}+\frac{L A(r)}2,\quad
              \frac{L A(2r)}4+\frac{P_{r/2}}2\right\}+C b_\beta.\quad}                 \tag{1}
$$
This allows **either** of the two rectangle costs in UP132i (3) to be replaced in full by the corresponding periodic bound. The argument spends the gain only once. For an absolute constant,
$$
 A(n)\le C b_\beta n^{-2/15} \qquad(n\ge4,\ \beta>0).             \tag{2}
$$
The transfer running along $L$ is used at its own top throughout. The replicas below are genuine tensor powers at the same $n,L,B,\beta$. They neither enlarge the spatial lattice nor give a count of independent samples from one field.

## 2. The uncut ends, before conditioning

Each of the $n$ positions in a row carries its forward circumferential links and both spectator link lists based there. Divide the cyclic row into three blocks $b,i_1,i_2$ of lengths $L,r/2,r/2$. In each block the spectator list at the first position is the initial pin, assigned to this block only. Removing these three pins leaves exactly the three end lists of RP132. Choose the ordering of the short halves so that $i_1$ touches the first long cut $a$ and $i_2$ the second long cut $c$ in RK132. We may orient the row accordingly.

First compress $T_n^L$ on both sides to the product of the spaces of real spherical harmonics through degree $J$ on each link $S^3$. Denote the projection by $E_J$, the compressed top by $\lambda_J$. At fixed sizes $\lambda_J\to e^{LF_n}$ by compactness and strong convergence. For sufficiently large $J$ it is simple by the simple positive top of the original kernel and norm convergence. Take its real unit eigenvector $w$, with positive inner product against the true Perron vector. Cyclic shifts commute with the compression and fix the true Perron vector, so they fix $w$. This finite-dimensional step avoids a continuity assumption on the entropy of an infinite-dimensional state.

Use von Neumann entropy in nats of the marginal Gram matrices of the pure vector $w$. For an interval of length $j$ call it $s_j$. Then
$$
   s_j=s_{n-j},\qquad 2s_j\ge s_{j-1}+s_{j+1},\qquad
   H:=s_L=s_r\ge h:=s_{r/2}.                                        \tag{3}
$$
The first equality is Schmidt decomposition. The inequality is strong subadditivity on two intervals offset by one site, with subadditivity at one, and uses the actual cyclic symmetry. Thus $s_j$ increases weakly up to the midpoint. For the finite-dimensional theorem of Elliott Lieb and Mary Beth Ruskai see [Ruskai, §3.3, (27)–(28) and purification](https://arxiv.org/pdf/quant-ph/0604206#page=7). Equivalently weak monotonicity there applied to the purified state gives strong subadditivity by taking complements. An arbitrary tripartite tensor would not give the last inequality in (3).

The entropy $p$ of each initial spectator array is at most $C B b_\beta$, uniformly at large $J$. In fact the one-link gradient of the positive uncompressed kernel is bounded in norm by $3\beta$ times that kernel, from four tangential half plaquettes and one normal plaquette at the end. This persists under integrations. As $E_J$ commutes with the link Laplacian,
$$
 \|\nabla_e w\|_2\le \lambda_J^{-1}\|\nabla_e T_n^L w\|_2
       \le 3\beta\, e^{LF_n}/\lambda_J\le 6\beta .
$$
The integral majorant in the second inequality acts on $|w|$. For one link dephase in the harmonic basis. Entropy does not decrease by concavity on the diagonal in an eigenbasis expansion. The relative entropy bound against the weights proportional to $e^{-t j(j+2)}$ gives an upper
$$
 36 t\beta^2+\log\sum_{j\ge0}(j+1)^2 e^{-t j(j+2)} .
$$
Here degree $j$ has multiplicity $(j+1)^2$ and Laplacian eigenvalue $j(j+2)$ on the unit three-sphere, also obtained from homogeneous harmonic polynomials and the polar Laplacian. For $\beta\ge1$ take $t=\beta^{-2}$ and compare with a Gaussian integral. For $\beta<1$ take $t=1/\beta$, when the sum past zero is $O(e^{-3/\beta})$. Sum over the $2B$ links by subadditivity.

Now use $d$ independent tensor factors of the unconditioned compressed system. Fix $\epsilon>0$. On each of the three block legs project onto the eigenvectors of the $d$-fold marginal with nonzero eigenvalues between $e^{-d(s+\epsilon)}$ and $e^{-d(s-\epsilon)}$, $s=H,h,h$ respectively. Then project on each of the three pin legs in the same way using the **original** pin marginal, $s=p$. Each of the six projections separately changes $w^{\otimes d}$ by $o(1)$ in norm, by the weak law for minus the log of its independently drawn positive eigenvalues. Telescoping a product of contractions against the identity gives the same conclusion for the vector $v$ after all six, without commuting a pin projection through a block projection. The order matters in the rank estimates. Since $v$ stays inside the original product compression,
$$
 \langle v,(T_n^L)^{\otimes d}v\rangle
           \ge (1-o(1))\lambda_J^d .                                \tag{4}
$$
The norm on that compression is exactly $\lambda_J^d$. Using the larger uncompressed norm in the error here would not suffice.

Evaluate all pin lists at $z=(z_b,z_1,z_2)$ after the projections. Let $c_j(z_j)$ be the sum of squared basis values of an orthonormal basis of that pin's retained space and $c(z)=\prod c_j(z_j)$. The evaluated vector $v_z$ on the remaining slots has
$$
 \begin{gathered}
 \|v_z\|^2\le c(z),\qquad
 \|\rho_b(v_z)\|\le c(z)e^{-d(H-\epsilon)},\quad
 \|\rho_i(v_z)\|\le c(z)e^{-d(h-\epsilon)}\quad(i=1,2),\\
 \operatorname{rank}\rho_i(v_z)\le R:=e^{d(h+\epsilon)},\qquad
 \int c(z)\,dz\le e^{3d(p+\epsilon)} .
 \end{gathered}                                                    \tag{5}
$$
Here $\rho_j$ is the unnormalized reduced Gram on one leg and its norm is the operator norm. After the three block projections each squared largest Schmidt coefficient obeys its typical upper, since projections on the other legs are contractions. Pin projection followed by evaluation on one block is a linear map of norm at most $\sqrt{c_j(z_j)}$. This gives (5) by matrix multiplication on the two sides of each flattening, and integration counts dimensions. The factors $c_j$ are paid even when the fixed pin is very unlikely.

## 3. The common projections in the two comparisons

By positive type in both pins and end tests (RP132), the left of (4) is at most $\int I_z\,dz$, with $I_z$ the cylinder pairing at identical pins $z$ at its two ends and identical test $v_z$. Indeed the kernel factors through the interior rows with the positive power $T_n^{L-2}$ between, and one uses Cauchy then Jensen over the pins. Normalize $v_z$ by $\sqrt{c(z)}$ temporarily, taking zero where needed. Below $I_z$ includes the original factor $c(z)$.

Use the square and two short rectangles of PW132i §2, at these pins. Project each short side list onto the support of the corresponding reduced Gram of $v_z$, rank at most $R$. The four projections are separate, one on each half at each end. They do not change the pairing. The estimates of RK132 (5)–(6) and RP132 apply to tensor powers with arbitrary joint tests across copies. Indeed diagonal reflection uses the product Gram form, the four tiles pair the same auxiliary indices, and the final periodic integral with the matches restored factors over copies. Each fixed-array release costs $C d B b_\beta$ in the log, by the ball argument in UP132i §1 on every copy. In particular there is no assumption that a Schmidt basis of the test factors over copies.

For clarity, at the right end discard by slicing on a basis of leg 2, giving $W_\alpha(b,i_1)$, and at the left slice leg 1, giving $V_\gamma(d',j_2)$ with $d'$ the opposite long side. The square contracted with these two slices has Schatten four-norm at most
$$
  e^{d B f L^2+C d B b_\beta}\|W_\alpha\|_4\|V_\gamma\|_4
$$
by RK132 (5), where the slice norms are also Schatten norms. The orthogonal fourth moment in RK132 §3 allows bases for which
$$
 \left(\sum_\alpha\|W_\alpha\|_4^2
                  \sum_\gamma\|V_\gamma\|_4^2\right)^{1/2}
        \le \sqrt3\, e^{-d(h-\epsilon)/2}.                         \tag{6}
$$
Indeed for slices on a discarded support of dimension $k$, the expected sum of fourth powers is at most $(2\operatorname{Tr}\rho_b^2+\operatorname{Tr}\rho_i^2)/(k+2)$ by the three real pairings including the crossing. Use (3), (5) after rescaling, and Cauchy on the sum of squared norms. The choices at the two ends can be made separately. The subspaces are unchanged.

Let $Y_{\alpha\gamma}$ denote the projected strip slices with row $(a,i_1)$ and column $(c,j_2)$. Write $U_j=\sum_{\alpha,\gamma}\|Y_{\alpha\gamma}\|_{S_j}^2$ for $j=1,2$. Hölder, $\|Y\|_{4/3}^2\le\|Y\|_1\|Y\|_2$ and two applications of Cauchy give
$$
 I_z\le c(z)\sqrt3\ e^{d B f L^2+C d B b_\beta-d(h-\epsilon)/2}
                                      (U_1 U_2)^{1/4}.               \tag{7}
$$
The unaltered bounds of PW132i (5) at fixed pins give
$$
 \log U_1\le 2d BLrf+2d B P_{r/2},\qquad
 \log U_2\le 2d BLrf+d B P_r+C d B b_\beta .
$$
The first uses the product of the two squared Hilbert–Schmidt norms of the projected half rectangles. Indeed each $Y_{\alpha\gamma}$ factors through the common middle list, one half depending only on $\gamma$ and one only on $\alpha$. Summing the product of these two squared norms factors exactly. The second uses Bessel on the full strip followed by releasing the midpoint pins once in the two-copy norm.

Here are two further bounds at the **same** projected spaces,
$$
 \log U_1\le 2d L F_r+2\log R+C dB b_\beta,\qquad
 \log U_2\le d L F_{2r}+2\log R+C dB b_\beta .                      \tag{8}
$$
For the first, square the Hilbert–Schmidt norm of each projected half rectangle, meaning the integral of the square of its kernel. On each short end the two copies are now joined by the kernel of an orthogonal projector of rank at most $R$, hence of $L^2$ norm at most $\sqrt R$. There is one such factor per end. The cuts on the long sides are still identified. Take absolute values of the projector kernels before bounding the nonnegative remaining weight. Reflect the second copy and join along the long cuts, forming the $r$-periodic cylinder. As in RP132, the quarter weights at the two joins make half weights, and the spectator arrays at those joins are released at cost $C dB b_\beta$. The absolute end tests are independent of those arrays. Each may have arbitrary dependence between the two arcs and across replicas. The norm bound on the ordinary transfer thus gives $R e^{dLF_r+C dB b_\beta}$ per half. Multiply the two bounds. For the second inequality sum squared Hilbert–Schmidt norms over the sliced bases first. This is precisely the squared norm with both short projections applied at both ends of the full strip. The paired end kernel has norm at most $R$ as a product of two projector kernels. Reflect and join into the $2r$-periodic cylinder, releasing the midpoint arrays on the two arcs **independently** as well as the two junction arrays. This costs $R^2 e^{dLF_{2r}+C dB b_\beta}$ in total. These comparisons need only support dimensions and therefore survive the basis choices in (6).

In (7) use one inequality of (8) and the unaltered bound on the other term. The extra $\tfrac12\log R$ cancels $dh/2$. Integrating by (5), taking logs and dividing by $d$ costs at most $3p+4\epsilon+o(1)$ besides the stated pin prices. All bulk terms sum to $BfLn$. Send $d\to\infty$, $\epsilon\downarrow0$, then $J\to\infty$ at fixed box and coupling. By the pin entropy bound this proves (1). Taking **both** bounds of (8) would leave $h/2$ per copy. No claim that this last cost is small is needed.

## 4. Iteration and the physical interval

Choose $r$ the largest even integer at most $2n/9$. Use the first comparison in (1), followed by UP132i (3),
$$
 P_r\le (L-r)A(2r)+2\sum_{j=4}^r A(2j)+C b_\beta .
$$
For an inductive upper $D b_\beta n^{-s}$ this costs at most $D b_\beta(2r)^{-s}[L+r(1+s)/(1-s)]+C b_\beta$. At $s=2/15$ the coefficient in the induction after division by $L$ tends to
$$
 \frac{(9/2)^s}4\left[2+2^{-s}\left(1+\frac{2(1+s)}{7(1-s)}\right)\right]
    <0.995 .
$$
Use $(9/2)^s<1.223$ and $2^{-s}<0.912$ by fifteenth powers. All arguments on the right are earlier. The divided price $C b_\beta/L$ fits the slack for sufficiently large $n$. The bounded start uses UP132i §1. This proves (2).

For arbitrary even $N,n\ge4$ write $G_{n,N}=\log\operatorname{Tr}(T/\|T\|)^n$ on the periodic cube of side $N$, with its own top. UP132i §3's four-tile bound at $(N/2,n/2)$, then (2) and UP132i (3), give $G_{n,N}/N^3\le C b_\beta\min(n,N)^{-2/15}$, decreasing the period to $N$ first if needed. Small sizes use UP132i §1.

On the short-period input [UC129i (3)](uniform129i.md) and the inputs of [JH132i](joint132i.md), we also get
$$
 \sup_{\beta>0}a_\beta(n)\le C n^{-2/15},\qquad
 \frac{G_{n,N}}{N^3}\le
 \frac{\tfrac32 b_\beta+\log(1+b_\beta)}{N^3}
                  + C\min(n,N)^{-2/15}.                            \tag{9}
$$
For the spatial-limit claim pass to the limit in (1) combined with the rectangle recursion at each fixed $n$. Use the same induction when $b_\beta\le\sqrt n$, and UC129i directly otherwise as in RP132. For $\beta\le N^{12}$, JH132i (3) now starts the induction for finite spectators through $C_0\log^2(2N)$ with the new spatial-limit power. Beyond that range $b_\beta/n=O(n^{-1/2})$ and the same coefficient closes the induction. Apply the four-tile bound again. For $\beta\ge N^{12}$ use JH132i §2 with the period shortened to at most $\sqrt N$ as there. Its errors $O(k^{-3}+k\log(2N)/N)$ at $k\asymp\min(n,\sqrt N)$ suffice for (9).

In particular take $M\sim A_0 m$ divisible by four, $N=2M$, $b_{\beta_m}=O(\log m)$ as in DL133. For CT135 (7)'s sum $U_M$ at the **unchanged** forecasts given the antipode and the strict prefix under the marginal-root bridge, with its randomizers, for any law $D$ at relative entropy at most $u$ from the original history law,
$$
 \frac{E_D U_M}{3N^3}\le \frac{12G_{M/2,N}-6G_{M,N}+20u}{3N^3}
           \le C M^{-2/15}+\frac{20u}{3N^3}.                      \tag{10}
$$
The first inequality uses CT135 §5 with [GE131 (1)](geometry131.md). The last uses (9), absorbing $O(b_{\beta_m}/N^3)$ on this sequence. Without the uniform short-period input one can keep a factor $b_{\beta_m}$ on the power term by the direct four-tile bound. A selection of probability $e^{-u}$ pays $u$. A change of the conditional forecasts themselves is outside (10).

**Shorter test.** In DL133 §1 start at $n_0$ and after **five** steps set $M=32n_0+31D$, $N=2M$, keeping its $D\sim A_0m\log m$ and the same cube throughout. The entry exponent in (9) is $2/15$. Thus the same proposed price $m^{1/32}$ in DL133 (2) gives
$$
 \gamma=32(2/15)-31/32-3=143/480.
$$
Even the extra logarithm in the direct estimate leaves $G_{M,N}\le m^{-\gamma+o(1)}$ **if** the five comparisons hold, by the same induction, whose last exponent is below four. On the large-box and phase premises of DL133 (3)–(4), every positive physical rate below $143/(14880 A_0)$ would then apply to the centered transfer after arbitrary prior waits, including after volume first at each cutoff followed by common fixed-window refinement. The comparisons themselves are open. By the product calculation DL133 (5), if there is no common positive rate on those inputs, some step along a subsequence has $x_{j+1}/x_j^2\ge m^{19/465-o(1)}$, $x_j=G_{n_j,N}/N^3$. Indeed $(32\cdot2/15-3)/31=19/465$.

**Cost still missing.** At $N=2M$, (10) permits a total of order $M^{43/15}$ even at $u=0$. For a single extra binary factor of energy $\epsilon_m\to0$ in physical units, $w=e^{-M\epsilon_m/m}$ adds only $\log(1+w)$ to heat in logarithmic units. At fixed physical $M/m$ its individual purity loss $2w/(1+w)^2$ tends to $1/2$, independent of how small the stationary weight of its second state is in a reversible redraw realization. The zero-deleted massless gas in DL133 §4 has bounded total log heat at fixed $M/m$ on this aspect, by summing its momentum shells. Its first oscillator alone has $ME\to\pi$ and purity loss tending to $2/(1+e^\pi)>88/2025$. A massive gas passes at large enough fixed $A_0$ as in CT135 §4. At the longer five-step scale the massless first mode still has $ME\to\pi$, and the binary contribution there is at least $m^{-o(1)}/2$. Both violate the required terminal power. These controls test the scalar heat upper, without asserting that either is a Wilson boundary vector.

At successively larger spatial sides one can also apply [DB130 (1)](doubling130.md) to (9). Testing the infimum at an even period of order $x^{-15/17}$ gives $s_+(x)\le C x^{2/17}$ for small energy density $x$, still much larger than its $x\log(1/x)$ target at fixed cutoff. In [GA30 (5)](activation30.md), a heat density power in the logarithmic period likewise falls short of the required sublinear total. The spatial differences there remain blind to a constant binary factor.

**Decision.** Test the last delayed comparison first on the same cube, or bound the ordinary full-row purity loss at one fixed physical interval. For (1) itself the still payable rank price using both lines of (8) is half the short-interval entropy per copy. To attack it compare the actual normalized cylinder with the paired projection kernels before replacing it by its norm. Neither a small total for (10) nor vacuum uniqueness or interacting matching has been established.

## 5. What is proved about the end itself

There is also an upper on the entanglement of the **true** Perron row. Write $S_j$ for the entropy of any $j$ consecutive complete positions in that row with the site convention of §2. At every finite coupling and spectator size,
$$
 \max_{0\le j\le n} S_j\le C B b_\beta n^{13/15}.                  \tag{11}
$$
Indeed take $r=2\lfloor n/4\rfloor$, initially $n\ge16$, and use neither periodic replacement in (7). Keep $-dh/2$ in the estimate. For the compressed vector this gives
$$
 h/2\le B f Ln - \log\lambda_J+B(P_r/4+P_{r/2}/2)+C B b_\beta .
$$
The first difference tends to $-B L A(n)\le0$. The two rectangle terms are bounded above by $C B b_\beta n^{13/15}$ by (2) and UP132i (3). By (3) and subadditivity the maximum compressed entropy is at most three times $h$ since a half-circle is covered by at most three consecutive pieces of lengths at most $r/2$. The compressed eigenvectors converge to the original one by simplicity and compactness. Their reduced density operators converge in trace norm by contraction of partial trace, so the ordered eigenvalues converge individually. Fatou on $-x\log x$ proves (11), with the one-link argument for bounded sizes. This proves sublinear growth for the interval entropy per spectator base. It does not give an area law.

## 6. Source contacts and checks

Continued [the saved source record](reading-openai.md) and [CT135 §6](tensor135.md). These are selected original OpenAI LaTeX arguments at d8a83e95f2784780115951f4e26343f0de305676. The role of the readings is to choose a simultaneous estimate. No arithmetic conclusion or verification of a whole manuscript is assumed. The Wilson inputs are the working arguments named above.

* [Euclidean geometry, intro.tex 39–53, 99–124][e1] and [prices.tex 87–107][e2]. The spectral point uses local restrictions and direct sums. In normalizing on a subset the tensor-power blocks retain their binomial multiplicities. Only the number of types disappears after taking roots. Here the numbers of **vectors** in the retained typical spaces are exponential and survive as the projector costs in (8). The Euclidean price alone is unchanged under invertible reweighting of the finite legs, as seen in the weighted code in the saved record.
* [Arithmetic tensor geometry, main.tex 234–301][a1] and [2074–2108][a2]. The shared-index stability bound separates Frobenius error from a divisible error with denominator cost. The auxiliary binary wires test several bounds on the same placement by charging all pairwise contractions. Here (4) justifies Frobenius approximation of the replicated end because the pairing is at the top **in the same compression**. This gives no arithmetic smallness and would fail for an arbitrary exponentially small matrix element.
* [Adelic comparison, main.tex 386–437][d1] and [14350–14403][d2]. The height inequality bounds the sum of expected local gaps. In the entropy argument, conditional typicality precedes random binning and squared masses bound histogram errors. Pairwise corrections suffice for the distances there. Equations (5)–(8) require one actual vector for all three cuts. Separate high-probability replacements only enter by the contraction telescoping in §2. No dyadic balancing or height is available for the continuous Wilson weights.
* [Simultaneous comparison, main.tex 215–239][s1] and [746–817][s2]. Compactness and closed compatibility on nested fields give common limiting laws. Dilation of placements transports one sample between scales. We use no algebraic-integer approximation. At each fixed box one product of projections must support both the basis change and the short-end dimension count. The projections on pins occur last, without a new typicality claim conditional on the pins.
* [Dedekind zeta application, main.tex 5813–5850][z1] and [6041–6159][z2]. In the activation inequality, a near-optimal sector in characteristic zero stays fixed while the local comparisons use different auxiliary programs. At points of strict envelope drop the minimizing clause is taken after lowering and the maximizing facet before lowering. The product formula then uses the common sector and the limiting derivative requires its stated differentiability and certificate hypotheses. Here the same $v$ is used in all estimates, but the two comparisons can each consume the same saving. Taking the smaller of their bounds in (1) avoids counting that saving twice.

The iterated theta lifts and common Bessel period in [the separate Levent Alpöge reading](reading-alpoge.md) are distinct from both the OpenAI argument and the independent tensor powers in (4). No divisibility or multiplicity by iteration is credited here. Targeted main-code and open-PR searches for Wilson thermal entropy, Perron entropy and corner transfer, together with literature searches on Wilson pressure, corner transfer and quantum strong subadditivity, supplied no additional dynamical bound used here. See the corner-matrix reference in CT132i and the source for (3).

[Finite diagnostic](tensor136.py) checks the induction by rational powers. In a binary positive face model it compares a three-piece contraction to a separately constructed periodic transfer, folds the two projected kernels including the sign-changing bases, and checks the entropy order, the trace inequality and a failure if the rank price is dropped. A noncyclic end reverses the needed entropy ordering. Replicating a single observed letter fails the typical-mass test. These finite controls are neither Wilson simulations nor checks of the imported analytic inputs.

[e1]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L39-L124
[e2]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L87-L107
[a1]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L234-L301
[a2]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2074-L2108
[d1]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L386-L437
[d2]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14350-L14403
[s1]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L215-L239
[s2]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L746-L817
[z1]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L5813-L5850
[z2]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6041-L6159
