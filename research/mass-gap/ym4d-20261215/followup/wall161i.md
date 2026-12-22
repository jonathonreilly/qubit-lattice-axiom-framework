# HW161i. The Wilson integral as a quadratic form on the walls

22 December 2026 UTC. OpenAI Codex. Working proof on [PA160i](pinned160i.md), [MT160i §1](minima160i.md), [MG160i (2)](band160i.md) and [RC118 §§2–3](rare118.md). No independent verification. The point is to control an abrupt change of pins while retaining the energy common to both assignments.

## 1. The boundary matrix

Use PA's four-dimensional cell rectangle of step lengths in $[l,2l]$, $l\ge 2$, face weights $W$ between $1/4$ and one, with weight one off the boundary. Use the actual cell fractions for the Wilson statements. Write $D$ for the full curl, $D_0$ for its restriction to relative links (zero tangential boundary entries), $d_0$ for the gradient from zero-boundary vertices. Extend a tangential wall array $b$ by zero on free links. Minimize
$$
 q(b)=\min_{x\ {\rm relative}}\tfrac12\|D(b+x)\|_W^2
      =\tfrac12 b^t K b .
$$
Take the solution $H b=b+x$ with $d_0^*x=0$. The same operators act on the three real colors. With $\Delta_1=D_0^* D_0+d_0d_0^*$,
$$
 x=-\Delta_1^{-1}D_0^*Db,\qquad
 K=\left.D^*(W-D_0\Delta_1^{-1}D_0^*)D\right|_{\partial,\partial}.
$$
Indeed $D_0$ is zero on pure boundary faces, its adjoint kills the change of weights, and the source is perpendicular to gradients. RC (3) gives invertibility. For positive oriented boundary links $e,f$ with base positions $z_e,z_f$,
$$
 \boxed{\quad |K_{ef}|\le C(1+|z_e-z_f|)^{-4},\qquad
       \|H b\|_4^4\le C\,L(b),\quad
       L(b)=l(1+\log l)^3\sum_\partial |b_e|^4 .\quad}                \tag{1}
$$
In particular a zero mode of the boundary form need never be inverted.

Here is the kernel argument, including the corners. Reflect the relative complex to periods twice the side lengths. Use odd vertex factors about the endpoints in directions absent from a component, and even edge factors reflected at their midpoints' positions in directions present. Explicitly an edge based at $j$ maps under reflection at zero to the edge based at $-1-j$ with the same coefficient in that direction. Thus forward incidence from the odd factor has the even parity, and adjoint incidence from the even factor vanishes at the two endpoints. Products with the usual incidence signs intertwine $D_0,D_0^*$ on relative faces and $\Delta_1$ with the periodic operators, using zero entries on tangential boundary cells. Every extended one-form component has zero mean. For $D_0^*Db$ first drop the pure boundary faces of $Db$, then extend.

On the doubled torus the two operators $\Delta_1^{-1}D^*$ and $D\Delta_1^{-1}D^*$ have symbols of orders $-1,0$. The scalar denominator is the sum of the four squared difference symbols. As in [BG158i §2](gauge158i.md), a frequency shell of size $u$ gives kernel bound $Cu^{4-j}(1+u|z|)^{-6}$ in order $-j$ by counting modes and six summations by parts. The last bounded list at $u\asymp1/l$ satisfies the same estimate. Sum over dyadic $u$. Each source face has boundedly many images, none closer to an output position than the original up to a bounded shift, by folding each coordinate. The entries of $D$ and $D^*$ outside these operators add only bounded shifts and multiplicities. This gives the first estimate and bounds the kernel of $H$ by $C(1+|z|)^{-3}$. The latter has absolute row sums at most $C(1+\log l)$ over the wall and column sums at most $Cl$ over the whole rectangle. Apply weighted Hölder in each row and sum to obtain (1).

## 2. A log error that charges the boundary fourth power

Take $\beta$ large and $2l\le c_*\beta^{1/3}$, decreasing the absolute $c_*$ of PA as necessary. In **any given frame** take shortest logs $b$ for the pinned links, using a fixed Borel tie convention. Retain PA's minimum $M$, pinned integral $Z_\beta$ and pinned Gaussian normalization $G_\beta$. All three include PA's prescribed conventions, in particular the pure faces in the action. Write $P_l=C(1+\log l)^C$ for a factor that can increase. For some absolute $c>0$,
$$
 \begin{split}
 M&\le C(q+L),\qquad q\le P_l(M+L),\\
 \left|\log(Z_\beta/G_\beta)+\beta q\right|
 &\le C l^2+C\beta\big(\sqrt{q L}+ L + q\,1_{\{q>c\}}\big).
                                                               \tag{2}
 \end{split}
$$
In using the last line we will keep the coefficient of the quadratic form exactly one. The estimate $|q-M|\lesssim M^{3/2}$ in a minimizer's own gauge would not suffice.

For the first inequality use $\exp(Hb)$ as a trial. The chord differs from the linear curl by an array of second norm at most $C\|Hb\|_4^2$ by Taylor and bounded incidence, globally by the exponential remainder bound. For small $M+L$ the minimizing field admits logs of fourth norm $\le C(\sqrt M+L^{1/4})$ in the prescribed frame. Indeed its free Coulomb boundary has third norm $O(\sqrt M)$ by RC (3) and its trace estimate. The difference of the boundary frames has gradient of third norm $\le C(\sqrt M+L^{1/4})$ by the edge equation and Hölder on the pins. Extend by [EP155i §2](endpoint155i.md) as in PA §2. Testing the linear minimum now gives $q\le C(M+L)$. For $M+L$ bounded below, MG (2) gives a representative of the minimizer, fixed on the boundary, with log fourth power sum at most
$P_l(1+M+\sum_\partial |b_e|^3)\le P_l(M+L)$
since the cubed sum is $O(L^{3/4})$. The same Taylor test proves the second bound. The tie convention does not affect this bound since log lengths are comparable to chord lengths.

We prove the second line first for $q+L$ sufficiently small. Work in the actual pinned gauge about $A_*=Hb$, with $A=A_*+x$ on the affine interior co-closed slice. Restrict to $\|A\|_4\le\rho$ for a fixed small $\rho$. This slice accounts for the integral except at cost $\le e^{-c_1\beta}G_\beta$. Here are details of the change of boundary frame in that assertion. In the minimizing frame used by PA (7), its outside integral has that bound for small $M$. Its inside integral above any fixed sufficiently small fourth norm $\gamma$ has the same type of bound by PA (2), after decreasing the threshold on $M$ and $c_*$. For a field in the remaining part, undo the minimizing boundary frame by the extension just used, adding at most $C(\sqrt M+L^{1/4})$ to the chord fourth norm. Apply PA §2's relative co-closure with the boundary fixed. Take $\gamma$ and then $q+L$ small enough for the result to lie in the prescribed slice. This uses only inclusion of images. The pinned uniqueness and volume formula RC (6) apply in the latter frame.

Use PA §3's change to $y$ by projecting the imaginary face discrepancy onto the range of $D_0$ in face norm. The derivative in curl norm differs from identity by at most $C\rho$. The image contains $\|y\|_4\le c_2\rho$ for an absolute $c_2>0$ when $L$ is sufficiently small. Indeed the correction has fourth norm $\le C\|A\|_4^2$ and fourth-norm Lipschitz bound $C\rho$ by RC (3) and the quadratic Taylor estimate. On the image
$$
       \|A\|_4\le C(L^{1/4}+\|y\|_4),\qquad
       \|y\|_4\le C\rho .
$$
Both log volume errors relative to the Gaussian prefactor are at most $Cl^2$. In [MT §1](minima160i.md) the first traces vanish identically by color, the remainders cost $C\|A\|_2^2\le C l^2\rho^2$. This proof uses the small fourth norm alone, including for the projection determinant on the affine slice.

The projected imaginary part has squared weighted norm $\|D_0 y\|_2^2$. Its perpendicular complement is $D A_*$ plus an error of second norm at most $C\|A\|_4^2$, since $DA_*$ is perpendicular to the relative curls. The real part of $U_p-1$ has the same error bound. Thus the cell action differs from $q+\|D_0y\|_2^2/2$ by at most
$$
                  C\big(\sqrt{qL}+L+\sqrt q\,\|y\|_4^2+\|y\|_4^4\big).
$$
Under the reference Gaussian, $E\exp(c_3\beta\|y\|_4^2)\le e^{Cl^2}$ for small $c_3>0$ by PA §3. Choose $\rho$ and the small threshold on $q+L$ so the last two errors fit in this exponent throughout the image. The omitted mass is harmless after also taking $q<c_1/2$. For the lower, $\|y\|_4\le C'l/\sqrt\beta$ carries at least half the Gaussian and fits inside the image, with scaled last two errors $O(l^2)$. This proves (2) at small $q+L$. Else PA (1) and the upper on $M$ cost $C[\beta(q+L)+l^3]$, absorbed by the last two terms of (2) with a smaller $c$.

## 3. Abrupt exchanges

For two wall arrays use the sum of their two $q$'s. At an integer cut $j$ permute their entries where the maximum coordinate radius of the base vertex is below $j$. Leave the other entries in place. On links straddling the vertex partition instead allow **arbitrary** replacements of both entries of size at most $\beta^{-1}$. Let $j$ be uniform on any interval of at least $c_4 l$ consecutive integers, $c_4>0$ fixed. There is a nonnegative upper bound $D_j$ on the absolute change of the sum, uniform in those replacements, with
$$
       E_j D_j\le \frac{C_{c_4}(1+\log l)}{l}
                   \left(\sum_{i=1,2}\|b_i\|_2^2+
                                    \beta^{-2}\#\{\text{wall links}\}\right).
                                                                    \tag{3}
$$
Indeed outside the straddlers a term cancels unless the two endpoints of the matrix entry have different permutation labels. The probability of a straddler at either link or a difference of labels is at most $C(1+|z_e-z_f|)/l$. Bound affected products by sums of the four squares and $C\beta^{-2}$, multiplied by $C|K_{ef}|$. Take this sum over affected entries as $D_j$. By (1) the weighted absolute row sums cost $C(1+\log l)/l$ on the three-dimensional boundary, including intersections. This averaging does not sample a new field at each cut. The logarithm is the cost of summing separations up to the side length.

The cut in (3) is in prescribed frames. Transforming a random Haar wall by a gauge selected from its own values is not justified by (3). The use of caps on just the straddlers, followed by integration in the old variables, is separate.
