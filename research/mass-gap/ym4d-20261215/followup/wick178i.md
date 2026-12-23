# WK178i. Two low-frequency remainders in the finite Wilson pairing rule

23 December 2026 UTC. OpenAI Codex. Working proof. We need a signed correlation of an odd mark carried by very few links, with quantitative error before using reflection. Compare [FH173i §2](four173i.md). The first remainder below is paired against a second expansion before estimating its norm.

## 1. Estimate

On the ordinary periodic pure isotropic Wilson SU(2) integral put $\epsilon=\beta^{-1/2}$, $R$ the dyadic floor of $\epsilon^{-1/3}$ and take all periods even and at least $256R$, $\beta$ sufficiently large. Cochains have one copy per positive coordinate orientation, $d$ forward coboundary, $d^*$ its counting adjoint. On $\mathbb Z^4$ write $\Delta=d^*d+dd^*$, the positive scalar lattice Laplacian on each component, $P=dd^*/\Delta$ with the Fourier multiplier defined a.e.

On a four-box of radius $R$ in maximum norm take the scaled imaginary plaquettes $F_p=\epsilon^{-1}\operatorname{Im}U_p$ at their bases. Use the common frame below, writing its components as $B_p^a$. For any list of two or four, allowing repeats,
$$
 \boxed{\displaystyle\quad
 \left|E\prod B_{p_i}^{a_i}
   -\sum_{\text{pairings}}\prod_{\{i,j\}}\delta_{a_i a_j}P_{p_i p_j}\right|
                  \le C R^{-2} .\quad}                             \tag{1}
$$
In particular a product of two local color dot products can use **only the original short transports inside each pair**, with the pairs anywhere in the box. Short means bounded length. No total variation comparison on this box is implied. We use [TM138 (1)](tails138.md) and the single-rectangle fourth moment of [FM171i (3)](moment171i.md), at its scale $J=4R$, so $\epsilon J\le1$. No continuum or growing packet comparison enters.

## 2. A frame and an approximate curl

Work on the larger box of radius $8R$. Let $M_x$ be a convex average of unit quaternion transports from a common root to $x$ with path weights fixed in advance. It transforms as $g_{\rm root}M_x g_x^{-1}$. Use the interpolation of [LM152i §4](motion152i.md) in all four directions on fundamental quaternions. Start with coordinate paths from the lower corner to all vertices at spacing $R$. At each halving average the transports to the coarser corners with multilinear weights, continuing from each corner to the new vertex in coordinate order. Retain old points. Use only points in the minimal common face on boundaries. Set
$$
 B_p=M_x F_p\overline M_x,\qquad
 D_{xy}=M_x U_{xy}-M_y,\qquad A_{xy}=\epsilon^{-1}\operatorname{Im}(M_x U_{xy}\overline M_y).
$$
There is no division by $|M_x|$. We claim
$$
 \begin{split}
 |M_x|&\le1,\qquad \|1-|M_x|^2\|_2\le C\epsilon,\qquad
 \|D_{xy}\|_4\le C\epsilon,\qquad \|D_{xy}\|_8\le C\epsilon R^{3/4},\\
 \|A_{xy}\|_4&\le C,\qquad
 \|B_p-(dA)_p\|_4\le C\epsilon R^{3/2}.                            \tag{2}
 \end{split}
$$
All fixed moments of $F$ are bounded by TM. A rectangle of larger side at most $r\le C R$ has chord of fourth norm at most $C\epsilon r^{11/12}$ by FM and of 32nd norm at most $C\epsilon r^2$ by tiling and TM. Interpolation with weight $4/7$ on the 32nd norm gives eighth norm at most $C\epsilon r^{43/28}\le C\epsilon r^{7/4}$. Any path contributing to $M$ differs from a fixed coordinate path by a bounded number of rectangles per dyadic scale, sorting the shortest runs first. At each merger the sorted suffix has at most four runs at most a constant times the current scale. The fourth norm of the discrepancy is at most $C\epsilon R^{11/12}$. The deficit $1-|M|^2$ equals half the average squared discrepancy of two paths. Its second norm is at most $C\epsilon^2 R^{11/6}\le C\epsilon$.

For adjacent points at spacing $r/2$ in a common parent cell couple the coarser corner choices by common uniforms in each axis. Only the changing coordinate can disagree, with probability $1/2$. For agreement the paths differ, after inserting the connecting edge, by boundedly many rectangles of size at most $r$. For disagreement insert the straight parent edge and also pay the coarser difference. By the triangle inequality on the convex averages the maximum discrepancy norm $m_q$ at each spacing using the straight connector satisfies
$$
          m_q(r/2)\le m_q(r)/2+C\epsilon r^{\alpha_q},
               \qquad \alpha_4=11/12,\quad\alpha_8=7/4 .
$$
The initial bound is $C\epsilon R^{\alpha_q}$. Iteration proves both claims on $D$. The imaginary part of $D_{xy}\overline M_y$ gives the bound on $A$. Around a face with edges $e_i$, vertices $x_i$ and final vertex $x_4=x_0$, telescope
$$
 M_{x_0}(U_p-1)\overline M_{x_0}
    =\sum_{i=0}^3 D_{e_i} U_{e_{i+1}}\cdots U_{e_3}\overline M_{x_0}.
$$
Replacing the suffix including the last frame by $\overline M_{x_{i+1}}$ costs at most $\sum_{j>i}|D_{e_j}|$ before multiplying by $D_{e_i}$. Take imaginary parts and divide by $\epsilon$ to get (2). Reversed $A$ has the correct minus sign.

Transport along a bounded path inside a dot product now differs from using the two $M$'s by $O(\epsilon)$ in expected products of fixed degree in the scaled faces. Sum the second norms of $D$ along the path, use the norm deficit on the common end and apply Cauchy to the remaining factors. This gives the convention for local pairs once (1) is shown.

## 3. Integration by parts against a point or an average

Take a real test $H$ which is a product of at most three components of $B$, possibly with one component replaced by a deterministic linear average of bounded first norm. For one color $a$ and a deterministic two-cochain $g$ supported inside the larger box with a two-step margin,
$$
 E[\langle B^a,\Delta g\rangle H]
     =\sum_j E[H_{\hat j}]\langle dd^*g, f_j\rangle
               +O\!\left(\epsilon\|dg\|_1+\epsilon\|d^*g\|_1
                 +\epsilon\,\mathcal P(d^*g)\right).                \tag{3}
$$
Here $H_{\hat j}$ deletes factor $j$, $f_j$ is its cochain of weights (point mass or average) if its color is $a$, zero otherwise. $\mathcal P(v)$ is the maximum of $\sum_{e\ {\rm along\ path}}|v_e|$ counting occurrences on any frame path in use.

For the curl part, the oriented product of the six based faces around a cube, conjugated to a corner in surface order, is one by cancellation. Expand to first order in imaginary parts. Products of two or more chords cost $O(\epsilon^2)$ in every fixed norm. After scaling, changing the adjacent frames costs $O(\epsilon)$ in the pairing with $H$ by (2), Cauchy and TM. This proves the $dg$ error.

For the divergence part set $v=d^*g$. Vary each positive link $xy$ by left velocity $\epsilon v_{xy} C_x$, where $C_x$ is the **average** of $\overline L {\bf e}_a L$ over the paths $L$ to $x$ defining $M_x$. This differs from $\overline M_x{\bf e}_a M_x$ by at most $1-|M_x|^2$ by centering both copies of $L$. The derivative of the cost pairs $v_{xy} C_x$ against the signed incident scaled faces brought to $x$. Changing their frames to those at their bases costs $O(\epsilon)$ per unit coefficient in the expectation by (2). Integrate by parts in product Haar. Differentiating a test plaquette on an occurrence gives the signed incidence in color $a$ up to $O(\epsilon)$ in the pairing. Carry the insertion along the bounded face prefix to its base using (2), replace the plaquette by identity by TM, and use $|1-|M|^4|\le2(1-|M|^2)$. Derivatives on the test frames cost at most $C\epsilon\mathcal P(v)$ by the product rule.

The divergence of the velocity itself also enters. For a path $L$ to $x$ and a single occurrence of $xy$ in it, a left derivative in direction $\mathbf e_i$ inserts $\pm{\bf e}_i$ at the visit to $x$, just before the forward step or just after the reverse step. The suffix from there to $x$ is a loop $S$. Thus the corresponding derivative of $\overline L {\bf e}_a L$ is, up to sign, its commutator with $\overline S{\bf e}_i S$. Its inner product with $\mathbf e_i$ vanishes with $S$ replaced by identity. The loop has length $O(R)$ so $\|1-S\|_2\le C\epsilon R^2$ by sorting individual steps, filling by unit squares and using TM. Each edge occurs at most $C\log(2R)$ times since there are boundedly many straight runs per level. The second norm of the divergence on this edge is therefore at most $C\epsilon |v_{xy}|\,\epsilon R^2\log(2R)\le C'\epsilon |v_{xy}|$. This justifies the divergence estimate even for paths revisiting $x$ and proves (3).

## 4. Two remainders

For a target face $p$ take $g_p$ to be its infinite-volume scalar Green column times a smooth cutoff equal to one up to radius $R$ and zero after $2R$, scaled from a fixed function. Write $r_p=\mathbf1_p-\Delta g_p$. Then
$$
 \|dg_p\|_1+\|d^*g_p\|_1\le C R,\quad
 |r_p|\le C R^{-4},\quad |\nabla r_p|\le C R^{-5},\quad
 \|dd^*g_p-P\mathbf1_p\|_\infty\le C R^{-4}.                        \tag{4}
$$
Indeed the scalar column and each fixed $k$th difference are bounded by $C_k(1+|x-p|)^{-2-k}$. To see this partition the reciprocal Laplacian symbol smoothly at dyadic frequencies $\rho\le1$ around zero and on the smooth remainder. After rescaling a shell by $\rho$, the difference multipliers times the reciprocal have all fixed derivatives bounded by $C_k\rho^{k-2}$ in rescaled coordinates. Integrating by parts gives $C_{k,m}\rho^{2+k}(1+\rho|x-p|)^{-m}$ for the column term. Sum with $m>k+2$. The product differences give (4) and the support of $r_p$ is confined to the cutoff annulus with a fixed margin. The first difference bound gives $\mathcal P(d^*g_p)\le C\log(2R)$ by summing $(1+\mathrm{distance})^{-3}$ on each straight run.

Put $S_p^a=\langle r_p,B^a\rangle$. From (2),
$$
 \|S_p^a\|_4\le C\|d^*r_p\|_1+C\epsilon R^{3/2}\|r_p\|_1
                             \le C/R .                              \tag{5}
$$
Stopping here would leave an error of order $R^{-1}$ in (1). Instead apply (3) with $g_p$ to a point $B_p^a$ paired against an average $S_q^b$ and zero or two further points. The contact against the average costs at most $C R^{-2}$ since $\|r_q\|_2\le C R^{-2}$ in counting norm and $\|dd^*g_p\|_2\le\|\Delta g_p\|_2\le C$ by the Fourier projection. The residual containing **two** averages costs at most $C/R^2$ by (5), Hölder and TM. The errors in (3) cost $C\epsilon R\le C/R^2$. Thus $|E[B_p^a S_q^b]|\le C/R^2$. With the two further points the extra point contacts leave just such a two-factor expectation, so the same bound holds for the four factors with one average.

Finally expand one point against one or three other points. The last estimate handles the remainder. Equations (3) and (4) give the covariance and then the three fourth-moment pairings with the claimed error. This proves (1) for the explicit average frame. It does not permit replacing arbitrary long transports at that precision without a separate comparison.
