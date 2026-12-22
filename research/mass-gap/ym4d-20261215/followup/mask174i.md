# MS174i. The deterministic energy of the taper

22 December 2026 UTC. OpenAI Codex. Working argument on [FH173i §§2–4](four173i.md), [JM173i §§2–5](adapt173i.md), [LM152i §§3–4](motion152i.md) and [ST154i §2](stiffness154i.md). Independent review open. The distinction from an unconditional bound on a score is important for selecting a phase.

## 1. Statement

Use [PH174i](phase174i.md) and one spatial center. Take $J\to\infty$ dyadic with $J\le\beta^{1/2+1/3000}$, $\epsilon=\beta^{-1/2}$, and the law after the volume limit at fixed coupling. Let $h_z=b(z_{\rm spatial})(1-|z_4|/J)_+$ be the mask of JM §2. Set
$$
                A_J=J^{-2}\sum_z\sum_{j=2}^4 |h_{z+e_j}-h_z|^2\le C .         \tag{1}
$$
Use a two-sided variation of height $J$ in one root direction with exactly the initial derivative of PH (3). Freeze its velocities at the input, exponentiate on the left and include the Haar Jacobian. Let $s$ and $T$ denote the **negative first** and **positive-sign second** derivatives of the log density change including log Jacobian. Thus $-T$ is the random integrand on the right of JM (2) with the scale restored. The variations can be chosen so that
$$
                       \|-T-A_J\|_1=o(1).                                    \tag{2}
$$
In particular, uniformly over unchanged tests $0\le M\le1$ depending only on links outside the moved set,
$$
                  E M s^2=A_J E M+o(1).                                      \tag{3}
$$
The only change from JM is to permit the same bulk correction below the square-root threshold. There is no claim of a uniform error **after** conditioning on events of vanishing probability.

## 2. Proof

Use $K=\lfloor\epsilon^{-1/70}\rfloor$. For definiteness choose the frozen uncorrected field when $J<K^{69}$, and otherwise the bulk prescription of JM (5) at $r=J$, with the cap from FH §1. We give the error estimates for this choice. The scalar velocity multiplier throughout is $\theta=\epsilon/J$. All identities may first be taken on arbitrarily large periodic cubes at fixed coupling, with room for all stencils and the requirements of CU173i. All derivatives in (2) are bounded local functions at that cutoff.

For the frozen field the active derivative columns vanish, so both traces in JM (2) vanish. In the notation of ST (2) the scaled parallel difference on a transverse bond is the sum of
$$
       h_z c^0_{z,j},\qquad
       \epsilon^{-1}(h_{z+e_j}-h_z)\operatorname{Ad}_{L_{z,j}}u_{z+e_j}.
$$
The first has bounded second norm, the second is bounded by $C d$ with $d=1/(\epsilon J)$. By the frame comparison of JM (3) or LM §4 each column in the second term differs from a unit column in second norm by $O(\epsilon J^{3/4})$. The signed face term is bounded in first norm by $C(1+d)$ using the face moments. The scalar face factor differs from one in first norm by $O(\epsilon^2)$ and is bounded. On expanding the square, the second term alone with unit length and factor one gives exactly (1) after summation and multiplication by $\theta^2$. All other terms cost at most
$$
          C\theta^2 J^4\{1+d+d^2(\epsilon^2+\epsilon J^{3/4})\}=o(1)
$$
when $J<K^{69}$. Here and below spatial faces at zero count once and each time bond across the taper counts once, including zero values at the ends.

For the corrected field use $K^{69}\le J\le C K^{70+70/1500}$. Now $d\le C K$ and $d\ge c K^{-70/1500}$. In [FH §4](four173i.md) the term bounded there by $O(d^2)$ needs to be **kept**. We detail this separation and the extension of the range. Work before multiplying by $\theta^2$, with errors in first norm divided by $J^4$. On the bulk, the scaled covariant difference in JM §4 is
$$
   h_z c+\epsilon^{-1}(h_{z+e_j}-h_z)u_*+e,\qquad
   c=-2 V a_K,\qquad
   \|e\|_2\le C(K^{-1/8}+d\,\eta),\quad
   \eta=\epsilon J^{3/4}\sqrt{\log(2J)}+\epsilon K^2 .
$$
Indeed use JM (6) before multiplying by the mask, with the remaining error from $u^K-u$ and the comparison to the common transported unit column $u_*$. The proof of (6) uses only the upper bound on $J$, room for the stencil and (3) of JM. At the new smaller $J$ the original LM and FM frame bounds apply. One may enlarge the constants for the cap by FH §1. Here $\eta\le C K^{-16}$.

The middle term is orthogonal to $c$ and to $(T_1-I)W$ in the retained mixed term of JM (7), and is annihilated by $V$. Its square gives the bulk part of (1). For clarity the following are the costs left by this extraction.

* The error $e$ in products with $c,W,F$ and the mask difference costs $C(K^{-1/8}+d\eta)(1+\sqrt{\log(2K)}+d)$ by the second norms in JM §5, plus $C\|e\|_2^2$. Replacing the scalar face multiplier by one costs $C\epsilon^2(K+d)^2$ by the fourth norm of the scaled gradient and the face moments.
* The other replacements in the face and trace formulas in JM §4 cost $O(K^{-1/9})$ even with $d\le C K$. More explicitly the changes of frame, transported evaluations, masks in the correction and incident derivatives there cost at most
$$
 C(1+d)K^4(\eta^{1/2}+\epsilon K^2+K/J)
$$
in first norm by the same coefficient sums. A factor $1+d$ allows a pairing with the parallel difference, whose bulk second norm is $O(1+d)$. The scalar-face error in the first bullet already includes the square of this difference. Nonlocal trace errors have no such factor and use the same bounds $C\epsilon K^3\sqrt{J\log(2J)}$ and $C\epsilon K^2(K+\sqrt{J\log(2J)})$ for the mixed trace and transverse derivative remainder respectively, the latter paired with rows of norm $O_2(K^2)$ or itself. The $O(K)$ exceptional rows including the missing part of (1) cost $C K^5/J$ by the crude $O_4(K+d)$ difference and the $O_4(K^2)$ transverse rows. All these bounds tend to zero faster than $K^{-1/9}$.
* The three quadratic lines in JM (7), without the expectations and multiplied by $h_z^2$, have summed first norm after division by $J^4$ bounded by $C K^{-1/9}$. This uses the **signed sum**, including the local trace. Apply FH §4 after the displayed substitution there, from the block partition through (6) and the free cancellation. Its blocks of side $K^{22}$ fit here, the new lower on $J$ still gives total covering volume $O(J^4)$, and the mask is bounded. There is no $d$ in that block calculation. The single-column estimate is necessary since $M$ need not be color symmetric.

These checks give an error at most $C K^{-1/9}(1+d)^2$ before rescaling. Multiplication by $\theta^2 J^4=d^{-2}$ makes this $o(1)$ since $140/1500<1/9$. The two halves add, by triangularity at the common initial row as in FH §5. This proves (2).

Twice differentiating the integral of the changed density times $M$ gives $E M(s^2+T)=0$ since the finite-cutoff map preserves $M$ and is a diffeomorphism near the identity. One can use the finite conditional specification directly for this identity in infinite volume. Thus (2) proves (3). Only derivatives at zero are used.

## 3. Consequence at a physical lag

At any spatial point and any integer $R\ge1$ in PH put $J=J_R$. In the lower-bound proof use lag $\lfloor mR\rfloor\ge J$, so that the end reading is unchanged, and both scores can use height $J$. Write $b_m=E M$ as in PH §2. Then (3) in each root direction changes the last upper in PH (4) to
$$
                         \sqrt{x_m(C b_m+o(1))}+o(1).
$$
For $b_m\to b>0$ this gives $\liminf x_m\ge c b$ since $x_m\le b_m$. The weighted second moments of the two combined scores in PH (5) are bounded by $C b_m+o(1)$ by the same estimate and the deterministic derivative bounds. Cauchy now gives, after taking the distant tests of PH §2 and then their approximation error to zero,
$$
           E\,\mathbf1_D |f_R(R)-f_R(0)|^2\ge c\,\Pr(D)
                         \qquad(D\in\mathcal I).                            \tag{4}
$$
Zero probability is immediate. The constants are independent of the phase, center and $R$. No invariant event has been differentiated.
