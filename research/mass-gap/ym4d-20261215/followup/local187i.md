# LB187i. A local lower with the volume of the refreshed box

23 December 2026 UTC. OpenAI Codex. Working estimate on the ordinary isotropic four-dimensional pure SU(2) Wilson tori of [OP187i](opposite187i.md). Use the working short-motion and derivative inputs in [FC187i §2](fast187i.md), including [TR181i §§1,4–5](thin181i.md). No heat or spectral spacing hypothesis. This is a lower on a response in the ordinary law at arbitrarily late periods, distinct from the comparison to a given positive energy in [SL187i](single187i.md).

## 1. Estimate

Take $1/2<\xi<1/2+25/849$, sufficiently large $\beta$, dyadic $\sqrt\beta\le J\le\beta^\xi$, $n=4R=2j$, $s$ even and $\min(s,n)\ge64J$. Use $m_j(x,z)=\nabla_x\log K_j(x,z)$ at $x=X_0,z=X_j$. At a single predetermined spatial link $e$ define
$$
 D_{a,h}=E|(I-Q_{e,a,h})m_{j,e}|^2,\qquad 1\le h\le a\le J .
$$
Here the integers $a,h$ are spatial radius parameter and temporal height. $Q_{e,a,h}$ conditions on the exterior of the following set. Take link bases within spatial maximum distance $4a$ of the base of $e$. Use spatial links on $|t-j|<h$ and temporal links between the bounding rows, excluding the bounding spatial rows. For $h=1$ use just the spatial links parallel to $e$ on row $j$, and for $a=h=1$ use just the copy of $e$. These choices give
$$
 \boxed{\qquad D_{a,h}/\beta
       =E|(I-Q_{e,a,h})V_e|^2
       \ \ge\ c\,\frac{a^3 h}{J^8}\exp(-Cn/J).\qquad}              \tag{1}
$$
The equality uses the untouched prediction at $R$. By permutation and translation the answer is independent of $e$. Increasing the refreshed set only increases the left side by orthogonal projection. For comparison, predicting from row $j-h$ instead of refreshing gives the upper
$$
          D_{a,h}/\beta\le 3\|P_{j-h}-P_j\|_*^2 .
$$
Indeed that row and $x$ are exterior, and the same prediction is an admissible approximant in each link. The lower grows to order $J^{-4}e^{-Cn/J}$ at full size, and starts at $J^{-8}e^{-Cn/J}$ on one link.

In particular at each fixed large $\beta$ an exponential upper on the single-link $D_{1,1}$ with exponent $\gamma_\beta$ per $j$ along **any** growing sizes must have $\gamma_\beta\le C/J$. This includes spatial limits first. No multiplicity of the full transfer enters. No lower on $\gamma_\beta$ follows.

## 2. Positive trace before summing positions

Take one box and the chosen field $W=\sum_\alpha b_\alpha D_\alpha$ of [PE173i §2](edge173i.md). Choose direction 1 parallel to $e$. Its starting velocities are supported on $O(J^3)$ parallel links and bounded by $C\epsilon/J$, $\epsilon=\beta^{-1/2}$. For its skew differential $H=W\cdot\nabla+\operatorname{div}W/2$, the trace $L(j)$ of OP §2 is at least $c\exp(-Cn/J)$ by the same secant as in FC.

Multiply the velocity **outputs** by spatial weights $\lambda_i$ summing to one. Use supports of diameter at most $4a$ in maximum distance, with at most $C(J/a)^3$ indices meeting the motion. For $a=1$ use separate sites. Otherwise use the product over three coordinates of translates by $a\mathbb Z$ of
$$
       \lambda(t)=\tfrac14(1+\cos(\pi t/(2a)))\,\mathbf1_{|t|\le2a}.
$$
Use a lifted spatial box containing the support and a collar in the torus. The four shifted phases at any point give sum one and squared sum $3/8$ in each coordinate. Thus $\sum_i\lambda_i(p)^2=c_*$ is constant and
$$
   \left|\sum_i\lambda_i(p)\lambda_i(q)-c_*\right|
      =\tfrac12\sum_i|\lambda_i(p)-\lambda_i(q)|^2
      \le C\min(1,|p-q|^2/a^2).                                      \tag{2}
$$
Use $c_*=1$ for separate sites. Write $W_i$ for the starting pieces and $H_i$ for their skew differentials, so $H=\sum H_i$. Use the same output weights on both reflected extensions at height $h$ around $j$. Let $\sigma_i$ be their full log density derivative plus divergence. We prove below
$$
                      \sum_i E\sigma_i^2\le C J/h .                   \tag{3}
$$

For $L_i(j)$ formed with $H_i$, spectral positivity and Cauchy give
$$
   \sum_i L_i(j)\ge c(a/J)^3 L(j).
$$
Indeed $Z L(j)$ is the squared Hilbert–Schmidt norm of $T^{j/2}H T^{j/2}$. The pieces need no gauge invariance for this identity. By OP (3),
$$
        2 L_i(j)=-E[(W_i(x)\cdot m_j(x,z))\,\sigma_i].
$$
The starting divergence pairs to zero. For every starting link $f$ in this piece the corresponding box defining $Q_{f,a,h}$ contains **all moving links** in its extension at the antipode. Thus $Q_{f,a,h}\sigma_i=0$ by integration by parts even if the coefficients read further away. Subtract $Q_{f,a,h}m_{j,f}$ on that link before pairing. There are $O(a^3)$ starting links in one piece and $\sup|W_i|^2\le C a^3\epsilon^2/J^2$ with the sum over links included. By Cauchy on each piece and then over pieces,
$$
 c (a/J)^3 e^{-Cn/J}
    \le 2\sum_i L_i(j)
    \le C\left[(J/a)^3(a^3\epsilon^2/J^2)a^3D_{a,h}\right]^{1/2}
                           (J/h)^{1/2}.
$$
Squaring proves (1). Bounding the whole trace by separate absolute correlations before taking its positive square could lose the same-position conclusion.

## 3. Localizing the score without losing the cancellation

For one unweighted root direction let $v$ be the two-sided velocity, including the final factor $\theta=\epsilon/J$. Use [JM173i (2)](adapt173i.md) for the full score of $v$ and of each $\lambda_i v$. The squared score is in expectation the sum of the frozen action Hessian, $\operatorname{tr}((\partial v)^2)$ and the on-site commutator term. The sign convention of the score disappears on squaring. Subtract $c_*$ times this identity for $v$ from the sum for the pieces. The full score already costs $CJ/h$ by JM (1) in the extended range. The commutator term cancels exactly because it uses just one output site. In the action term every pair is on the same face and the frozen Hessian entries cost $C\beta$. By (2) the added absolute cost is at most
$$
             C J^3 h\,\beta\theta^2/a^2\le C J/h .
$$
Here there are $O(J^3 h)$ active links of bounded speed before $\theta$. The transverse speed bound uses the cap of TR. For $h<1/\epsilon$ only the unsmoothed parallel field moves. It reads no active parallel link, so the derivative trace is zero, also on each piece. This already proves the needed root bound for the single-link case.

At $h\ge1/\epsilon$ the following details matter because the frame is nonlocal. Work before $\theta$, per active volume $J^3h$. Write
$$
 K=\lfloor\epsilon^{-1/8.49}\rfloor,\qquad
 R_0=\sqrt{J\log(2J)}\le C K^{4.51},\qquad d_h=(\epsilon h)^{-1}.
$$
Then $d_h^2\ge c K^{-1}$ in the stated range. In the trace each product of a derivative entry and its reverse acquires the multiplier on the left of (2), with its sign before taking absolute values. Use the following row bounds from TR §5 and [FS181i §3](score181i.md). Lengths are Euclidean in input columns, taken in second mean when random.

* Parallel rows have length $C R_0$ at most, with no active parallel columns. In a transverse row the derivative in active parallel columns has length at most $C\epsilon K^2$. It comes only from local transports.
* In transverse columns separate the derivative of the capped faces, of row length at most $CK$ and range $O(K)$, from the remaining row of length at most $C\epsilon K(K+R_0)$. The first uses the absolute stencil sum, bounded incidence and bounded cap differential after the scaling of the face cancels the transverse velocity factor. The second uses the transport path and original column derivatives. The reflected prescription has the same bounds. In the uncorrected strips the transverse rows are zero.

For the mixed trace and every term with a transverse remainder, discard the multiplier at bounded cost. Hilbert–Schmidt Cauchy over the full active matrix bounds their absolute sum per active volume in expectation by
$$
 C\{\epsilon K^2 R_0+\epsilon K^2(K+R_0)
                         +\epsilon^2 K^2(K+R_0)^2\}\le C K^{-1.98}.
$$
Only products of two local face derivatives remain. Their multiplier is at most $CK^2/a^2$ by (2), so the absolute cost is at most $CK^4/a^2$. Both bounds are $O(d_h^2)$ since $a\ge h$. Restore $\theta^2 J^3 h$ to get $CJ/h$. The argument uses no translation invariance of a derivative entry at a mask edge.

Finally multiply the three motions by $b_\alpha$ evaluated at the central row. In each piece the score acquires the additional divergence $\sum_\alpha D_{\alpha,i} b_\alpha$. The sum of **absolute** values of these terms over pieces is bounded by a constant. Indeed the weights are nonnegative with sum one, the words of $\epsilon Q$ have length $O(J)$ and bounded total absolute weight, each velocity costs $C\epsilon/J$, and the radial Hessian is bounded as in FC §2. Thus their squared sum is bounded. The three bounded coefficients on the original scores cost a constant by Cauchy. Since $J/h\ge1$, this proves (3).

**Scope.** The extension is localized in its outputs. Truncating the input paths at the spatial boundary of a refreshed box would change the derivative estimates. The present argument neither proves decay of the full prediction from above nor identifies the physical tuning.
