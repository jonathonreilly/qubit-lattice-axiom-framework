# BG158i. A small-curvature chart on the whole periodic lattice

22 December 2026 UTC. OpenAI Codex. Working argument for reducing the power eight in [CT158i](torus158i.md). This step is deterministic. The size that has to be small here is the **total** $\ell^2$ norm of the unscaled face chords. No hypothesis of a small individual holonomy around a period is imposed.

## 1. Target and conventions

Use CT notation, including $F,g,q,Y,S$, the box $|a_i|<b$ and $D_q$. Write $P_0$ in estimates for a positive polynomial bound in $R$ and $1+\log N$ with fixed powers, allowed to increase from line to line. Take $E_0$ sufficiently small compared with the inverse of such a polynomial. This means that a finite set of inequalities $P_0 E_0<c$ has to hold. All hold eventually when $R\le(\log\beta)^d$, $\beta\ge N^{4+\epsilon}$ and $E_0=K N^2\sqrt{\log\beta/\beta}$ with fixed $K,d,\epsilon>0$.

If $\|F\|_2\le E_0$, after one of the 16 sign changes of CT §2 the field is in (2) there with
$$
        \|F(q)\|_2+\|dY\|_2\le P_0 E_0,\qquad \|Y\|_4\le P_0 E_0 .      \tag{1}
$$
Within one signed chart the parametrization is injective on the region $|a_i|<b$ with the first bound in (1), even with any fixed polynomial enlargement if the smallness condition is correspondingly strengthened. The 16 images with all $|a_i|\le1$ there are mutually disjoint. Thus the upper and lower integrations of CT (11) may still use the factor 16. The sign changes here are chosen using a lifted gauge, so the upper images need not be disjoint at large angles.

## 2. Linear estimates

On the periodic lattice use counting norms. For scalar functions, ordinary one-forms and mean-zero $\phi$ we need
$$
 \operatorname{osc} f\le P_0\|df\|_4,\qquad
 \|A\|_4\le P_0\|dA\|_2\quad (A\in S),\qquad
 \|d(d^*D_q)^{-1}d^*B\|_4\le P_0\|B\|_4.                             \tag{2}
$$
Inverses omit the constant modes. Also $\|\phi\|_4\le C N\|d\phi\|_4$ by averaging translation differences along coordinate runs. For a free rectangular grid use only existing edges and squares and the incidence adjoint including the boundary. There the first two estimates hold with no mean condition on the co-closed one-form, and the last holds for $D_q=d$.

Here are details on the norms. On the torus recover $f-\bar f$ and $A$ from their derivatives using the adjoint divided by $|u|^2$ at nonzero frequency, by the wedge identity of CT §2. These are multipliers of order $-1$. The last multiplier has order zero by the accretive estimate in that section. To verify the needed kernel bounds split the frequencies smoothly into dyadic shells of scale $l$ from order one down to $C/\min n_i$. On such a shell the derivatives of order $k\le6$ of a cut-off symbol of order $-j$ above are bounded by $C_k l^{-j-k}$. Indeed at sufficiently large $C$ the perturbation of $d^*d$ is at most half $|u|^2$ on these continuous shells since the rotations differ from identity by $O(1/\min n_i)$. Differentiate the inverse identity and the sine factors, using a smooth periodic outer cutoff away from zero. Shells can be obtained by differences of rescaled smooth ball cutoffs. The convolution kernel is bounded by
$$
              C l^{4-j}(1+l|x|)^{-6}
$$
in least absolute spatial representatives. Count at most $C V l^4$ terms and, for the tail, sum by parts six times in a largest coordinate. Each frequency difference costs $C/(l n_i)$ and the divisor is $|1-e^{2\pi i x_i/n_i}|\ge c |x_i|/n_i$. Consequently the $\ell^{4/3}$ norm for $j=1$ and $\ell^1$ norm for $j=0$ are bounded per shell. The remaining $O((1+R)^4)$ individual nonzero frequencies use the discrete inverse bound in CT §2. Each kernel has sup norm $\le C_R N^j/V$, hence the same norm bounds up to polynomials in $R$. Young's inequality proves (2).

For a free box with $l_i$ vertices on an axis extend to $2l_i$ sites by reflection across the two half-integer end planes. Scalars are even. Pull back oriented one-forms with the reversal sign on reflected normal edges and zero on edges across the planes. Curl reflects with orientation and is zero on squares crossing a plane. Divergence is the even extension of the free divergence by cancellation, and each extended component has zero mean by the normal reflection. Thus the first two estimates restrict. The mean-zero solution of the scalar Laplace equation with reflected even source is even by uniqueness, so its gradient restricts to the free solution in the last estimate. The factors in norms are bounded by the number of copies.

## 3. A free-box gauge and a growing-box argument

On a free box suppose first that in some frame $U=e^A$ with $\|A\|_4$ sufficiently small. Conjugating at vertices gives a frame with $d^*A'=0$ and $\|A'\|_4\le P_0\|A\|_4$. Indeed write
$$
 A'_i(x)=\log(e^{-\phi_x}e^{A_i(x)}e^{\phi_{x+i}})
          = A_i(x)+(d\phi)_i(x)+\mathcal R_i .
$$
Solve for mean-zero $\phi$ by applying $-(d^*d)^{-1}d^*$ to $A+\mathcal R$. On $\|d\phi\|_4\le\eta$ the remainder is Lipschitz in that norm with output $\ell^4$ and constant $P_0(\eta+\|A\|_4)$. As in CT §2 use the three slots $\phi_x,A_i,d_i\phi$. At $A_i=d_i\phi=0$ the function vanishes, so a derivative in the first slot is bounded by $C(|A_i|+|d_i\phi|)$, and the other derivative errors are bounded by the sum of all slot lengths. Use (2) for the sup norm of the first slot. The remainder vanishes at $\phi=0$. Thus (2) gives a contraction with $\eta$ a sufficiently large polynomial times $\|A\|_4$, provided this is sufficiently small. The same calculation shows uniqueness up to constant conjugation of any two sufficiently small co-closed representatives. Indeed the gauge between them satisfies $\|dh\|_4\le C(\|A\|_4+\|A'\|_4)$ in quaternion coordinates, hence is close to constant by (2). Remove a constant factor as in CT §2, take the mean-zero log and use contraction uniqueness in a fixed inverse-polynomial ball.

In such a co-closed frame the bound improves to
$$
       \|A'\|_4\le 2 P_0 \|F\|_2 .                                    \tag{3}
$$
Use $\|dA'\|_2\le\|F\|_2+C\|A'\|_4^2$ by the two-path expansion, then (2) and absorb the quadratic term. Crucially the coefficient in (3) is determined anew by (2).

Now take the lifted field on a free box with coordinates $0\le y_i\le4n_i$. Its curvature norm is $\le C E_0$ by bounded repetitions. Begin with two vertices in each direction. A tree gauge there has all links within $C E_0$ of identity by interchanging coordinate steps, so (3) applies. Grow the box one layer at a time, increasing a shortest unfinished side. The aspect of each intermediate box is bounded by $C R$. Extend the old gauge along all new normal edges to make them identity. Each added tangential link differs from the one just below by precisely the chord norm on the intervening square. Thus in this frame the new $\ell^4$ norm of the logs is at most $C$ times the previous bound plus $C\|F\|_2$, since the chart is Lipschitz near identity and $\ell^4\le\ell^2$. Apply the small-input gauge change and (3) again. All intermediate versions of (2) have common polynomial bounds in the final $R,1+\log N$, so the size condition is uniform in the number of layers. There is no multiplication of a loss at each layer.

## 4. Returning to the torus

On this lifted box write $U_i(y)=g(y)e^{A_i(y)}g(y+i)^{-1}$ with $\|A\|_4\le P_0 E_0$. Set $H_i(y)=g(y)^{-1}g(y+n_i e_i)$ on the overlap. Periodicity gives $\|dH_i\|_4\le2\|A\|_4$ there by the edge equation. Hence $H_i$ is within $P_0 E_0$ uniformly of $h_i=H_i(y_*)$ for $y_*=(n_1,\ldots,n_4)$ by (2). The equality of the two orders of translation gives
$|h_i h_j-h_j h_i|\le P_0 E_0$.
Choose center signs so that all $\operatorname{Re} h_i\ge0$. This is legitimate since multiplying $g(y)$ by $\prod_i\sigma_i^{\lfloor y_i/n_i\rfloor}$ for $\sigma_i=\pm1$ implements exactly the corresponding wrap flips on the original links and leaves $A$ unchanged.

Put $a_i=\log(h_i^{-1})$, $q_i=e^{a_i/n_i}$, and
$$
           Q_a(y)=\prod_{i=1}^4 e^{(y_i-n_i)a_i/n_i},\qquad
           G(y)=g(y) Q_a(y)
$$
in increasing order. Then
$$
 |G(y+n_i e_i)-G(y)|\le P_0 E_0,\qquad
 |G(y)^{-1} U_i(y)G(y+i)-q_i|\le C|A_i(y)|+P_0 E_0/N .
$$
Indeed $|a_i\times a_j|\le P_0 E_0$ by the sine identity in CT. Moving a period factor to the left in $Q_a$ costs at most $C P_0 E_0$ and moving a single step to the right costs at most $C P_0 E_0/n_i$, by the same identity for powers with bounded exponents in $a_i$.

Average $G$ in quaternion coordinates over lifts with a partition of unity. For instance take products of smooth nonnegative bumps of $y_i/n_i$ supported in $(1/2,7/2)$ and equal to one on $[1,3]$, divided by their sum over all lifts. The weights change by $O(R/N)$ on one edge. At each site all participating values differ by $P_0 E_0$, by a bounded number of period moves inside the box. The average has length bounded below by $1/2$. For neighbors compare the two averages after applying left $U_i$ and right $q_i^{-1}$ to the forward one. The weights' differences sum to zero so their cost is only $P_0 E_0/N$. For the terms of common weights use the last edge bound. All compared endpoints exist in the lifted box. Radial projection to unit length commutes with both multiplications and is Lipschitz on these averages. We have obtained a periodic frame in which $\|\log(U q^{-1})\|_4\le P_0 E_0$.

Use CT (2) near this background, now with norms $\|d\phi\|_4,\|B\|_4,\|Y\|_4$. The inverse of the linear map in CT §2 uses the mean for the constant part and the last operator in (2) for the gradient. Also $\|D_q\phi\|_4\le C_R\|d\phi\|_4$ by the translation estimate, and $n_i|B_i|\le R\|B\|_4$. The identical log expansion in the four slots of CT §2, with (2) bounding $\|\phi\|_\infty$, gives derivative error $P_0\eta$ on a ball of radius $\eta$. Linear inversion and contraction therefore give $\|Y\|_4\le P_0 E_0$ and a change of angles of at most $P_0 E_0$. Pin at zero by constant conjugation. In the face expansion the error is now $\le C\|Y\|_4^2$. The constant and linear parts are orthogonal. Hence $\|F(q)\|_2\le E_0+C\|Y\|_4^2$ immediately. The commuting approximation and the lower bound for $L_q$ in CT §2 then imply (1).

## 5. Counting representatives

On the enlarged region (2) gives $\|Y\|_4\le P_0 E_0$. Let two representations of the same signed field have constants $q(a),q(a')$ and connecting pinned gauge $h$ with $U^{a}=h U^{a'} h_+^{-1}$ in their respective frames. Lift to the free box. Then
$$
          H(y)=Q_a(y)h(y)Q_{a'}(y)^{-1}
$$
has $\|dH\|_4\le P_0 E_0$. To see this use $|q_i h(y+i)-h(y)q'_i|\le C(|Y_i|+|Y'_i|)$ and the single-step error for $Q$ above, valid by CT (4). At $y_*$ the value is one. By (2) the value at $y_*+n_i e_i$ is within $P_0 E_0$ of one, so $|e^{a_i}-e^{a'_i}|\le P_0 E_0$. Invert log on the ball of radius $b$. It follows that $h$ is close to identity uniformly, and $\|dh\|_4\le P_0 E_0$ by the same edge equation (the commutator with $h-1$ costs $C|h-1|/\min n_i$). Remove a constant rotation and take a mean-zero log. The two inputs are now in the inverse ball of §4. Uniqueness there and pinning give equality.

Finally, for each direction the average along the parallel axis lines of the sum of $|Y|$ on a line is at most $n_i V^{-1/4}\|Y\|_4\le P_0 E_0$. Thus the average real part of those holonomies is within $P_0 E_0$ of $\cos |a_i|$. It is strictly positive on the smaller box. Different signs on any one wrap give opposite signs of this average, proving disjointness as required.
