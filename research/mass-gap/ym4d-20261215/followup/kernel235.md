# FK235. A transverse small-field example with an exact face kernel

28 December 2026 UTC. Use the [SB235](bianchi235.md) face operator $\mathcal A$ and $h,J,Z$. All pairings and norms here are pointwise, summed over positions. Use four-dimensional tori with even periods at least four, of arbitrary size, including sides of order $m$ at $\beta\asymp\log m$. Write $N$ for the number of vertices. Set $\delta=\beta^{-1/2}$, $c=\cos\delta$, $s=\sin\delta$,
$$
 a=b=s(-1)^{x_3+x_4},\qquad
 U_1=c+a\mathbf k,\qquad U_2=c+b\mathbf i,\qquad U_3=U_4=1.
$$
Here $\mathbf i,\mathbf j,\mathbf k$ are the usual imaginary quaternion units. For the two-path differences one obtains
$$
 F_{12}=2ab\mathbf j,\quad F_{13}=F_{14}=2a\mathbf k,\quad
 F_{23}=F_{24}=2b\mathbf i,\quad F_{34}=0.
$$
All face chords are $O(\delta)$ and every six-staple length is at least $6-O(\delta^2)$ by taking its projection onto the current link. At every base the 13 and 24 holonomies have perpendicular imaginary parts of length $\sin(2\delta)$. Thus [CF234 (5)](field234.md) holds on every indicated box using these pairs for large $\beta$. Nevertheless $\mathcal A$ has a zero mode which pairs with $h$.

In fact for either sign $\tau=\pm1$ take the constant left velocities
$$
 v_1=\mathbf k,\qquad v_2=\tau\mathbf i,\qquad v_3=v_4=0.
$$
For **every** real spectral multiplier $\chi$ with $\chi(0)=1$, $|\chi|\le1$ and support in $[0,1]$, including the full kernel projector and the smooth cutoffs of the preceding calculation,
$$
 \boxed{\qquad \beta\langle h,\chi(\mathcal A)Z\rangle/|v|^2
                  =-4\tau+O(\beta^{-1/2}).\qquad}                   \tag{1}
$$
The constants are uniform in the sizes and the multiplier. These velocities are horizontal since each commutes with its own link, and their squared one-step covariant variation is $O(|v|^2/\beta)$. Each is realizable as the gradient at the indicated field of a smooth gauge-invariant function. Indeed a stabilizing gauge commutes at one vertex with the two perpendicular holonomies and hence equals a common central sign by propagation. It acts trivially on tangents. Transport the normal vector $v$ equivariantly over the compact orbit and pair it linearly with the normal exponential coordinate in a tube there, cutting off smoothly inside the tube.

## Kernel calculation

Take an antisymmetric quaternion two-form
$$
 Y_{12}=\mathbf j,\quad Y_{13}=Y_{14}=-b\mathbf k/2,\quad
 Y_{23}=Y_{24}=-a\mathbf i/2,\quad Y_{34}=0.
$$
One has $S Y=0$ since $Y$ is parallel to $F$ on each face. In $D_{123}Y$ the direction 1 contribution is proportional to $\mathbf k\mathbf i+\mathbf i\mathbf k$, using the sign change of $a$ in direction 3. Direction 2 works the same way and direction 3 sees constant $Y_{12}$. This also proves $D_{124}Y=0$. In 134 and 234 the terms from 3 and 4 cancel since their shifts make the same sign change. Hence $DY=0$.

Differentiating $h=\mathcal I F$ in arbitrary left velocity $y$ gives
$$
 \langle Jy,\mathcal I Y\rangle=\langle dF[y],Y\rangle.
$$
The extra derivative of the isometry is skew after compression on each face, and $Y$ there is proportional to $F$ or both vanish. Sum the 12 terms by translating along directions 1 and 2. They give
$$
 \sum_x \left\langle [y_1U_1,U_2]+[U_1,y_2U_2],\mathbf j\right\rangle
 =2c\sum_x(b\,y_1\cdot\mathbf k+a\,y_2\cdot\mathbf i).
$$
Each of 13 and 14 contributes $-c\sum_x b\,y_1\cdot\mathbf k$. Indeed in 13 the two direction 1 terms differ by shifting the variation and its link along 3. Reindex the second and use the sign change of $b$. The direction 3 terms after reindexing along 1 pair $U_1 y_3-y_3\bar U_1$ with $\mathbf k$, giving zero because the anticommutator of imaginary quaternions is real. Likewise each of 23 and 24 contributes $-c\sum_x a\,y_2\cdot\mathbf i$. Thus $J^*\mathcal I Y=0$ and
$$
 \mathcal A\mathcal IY=0,\qquad
 |\mathcal IY|^2=(1+s^2)N,\qquad
 \langle h,\mathcal IY\rangle=-2s^2N.                            \tag{2}
$$

## Signed test

Write $h_1=\partial_\delta h|_{\delta=0}$ for the fixed checkerboard family. The array $h_1$ is embedded imaginary at frequency $(0,0,\pi,\pi)$. Therefore $\mathcal A(0)h_1=8h_1$. By smooth local coefficients and bounded incidence,
$$
 |(\mathcal A-8)h|\le C\delta^2\sqrt N,\qquad
 |\chi(\mathcal A)h|\le C\delta^2\sqrt N .
$$
The latter follows by the spectral theorem on the indicated support. At identity links the second derivative of the 12 word along $v$ is $4\tau\mathbf j$ at every corner by the quaternion commutator. The other second derivatives vanish. Hence $|Z-4\tau\mathcal IY|\le C\delta\sqrt N$ by the same local estimate, including the corner factors. Pair against $\chi(\mathcal A)h$ and use (2), $|v|^2=2N$ and $\beta s^2=1+O(\beta^{-1})$ to prove (1).

For comparison the **whole** pointwise action Hessian satisfies $\beta B[v,v]/|v|^2\to 4+8\tau$. Only the 12 face varies in the action. Its cost is $2\sin^2(\pm\delta+t)\sin^2(\pm\delta+\tau t)$ with equal initial signs. Thus even the sign of the low part alone can differ from that of the full Hessian. No Wilson expectation or spectral selection of the scalar is claimed.

**Decision.** A deterministic positive face lower, or a near-zero lower on (1) from the stated smallness and transverse pairs alone, fails on this family. Seek decorrelation of the coherent alternating amplitudes under the actual low-mode weight. The example supplies no evidence of typicality, physical heat, nonzero matching or vacuum multiplicity. [Finite checks](kernel235.py) use the two parity classes to test the operator, projected response and the effect of reversing the mixed signs. The algebra proves nullity. Same-family calculation only, without independent or formal verification.
