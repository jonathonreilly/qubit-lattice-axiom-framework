# CX156i. The boundary term for an exchange of disk links

22 December 2026 UTC. OpenAI Codex. Working estimates, pending independent check. We use the linear relative cube estimate of [RC118 (3)](rare118.md) and harmonic estimates of [HC155i §2](harmonic155i.md). All norms count cells once. Use real cochains, also componentwise on imaginary quaternions. All constants can depend on the fixed size of the central support.

## 1. Two projections

Let $Q_n=[-n,n]^4$ have time coordinate first and let $I$ denote its spatial disk at time zero. A boundary condition on edges fixes tangential edges. In face space put
$$
 L=\{du:u_I=0\},\qquad
 L_0=\{du:u_I=u_{\partial Q_n}=0\},\qquad
 \mathcal H=L\ominus L_0 .
$$
Here $d$ is coboundary. Extend a spatial edge array $q$ supported in a fixed central box by zero. Define
$$
 V_n(q)=(1-\Pi_{L_0})dq,\qquad H_n(q)=\Pi_{\mathcal H}dq .           \tag{1}
$$
Use capitals for these two linear maps in this note only. Thus $V_n$ is the least-norm curl with trace of its **primitive** fixed to $q$ on $I$ and zero at the outer boundary. Write it as $du_n$, taking $q$ minus the least second-norm primitive for the subtracted projection in the two halves. Then
$$
 \|V_n\|_2+n^{-1}\|u_n\|_2\le C\|q\|_2,\qquad
 \langle Z,V_n\rangle=\langle Z,H_n\rangle\quad(Z\in L).
 \tag{2}
$$
The primitive bound follows by the relative estimate in each half box, since the least primitive is orthogonal to the gradients of functions zero on its boundary. The tangential zeros on the join agree.

For $n$ sufficiently large, with $b_j(q)$ the sum of $q$ over positive spatial edges in direction $j$,
$$
 \boxed{\displaystyle
 \|H_n(q)\|_2\le C n^{-2}\left(\sum_{j=1}^3|b_j(q)|+
                                      n^{-1}\|q\|_2\right).}          \tag{3}
$$
Indeed any $W\in\mathcal H$ is closed, zero on spatial disk faces, and co-closed on edges off the disk away from the outer boundary. Reflect either half, making mixed components even and tangential ones odd. By HC §2 this is harmonic across the disk. The estimate in that proof bounds mixed components near the center by $Cn^{-2}\|W\|_2$ and their first spatial differences by $Cn^{-3}\|W\|_2$. For the latter apply the point estimate to the difference on a half-size patch and the gradient bound on the larger patch. Thus $(d^*W)_e$ on each central disk edge is a direction-dependent constant of size $O(n^{-2}\|W\|_2)$ up to $O(n^{-3}\|W\|_2)$, since only the two mixed faces contribute. Test against $q$ and take the supremum over unit $W$. No power of $n$ is lost by taking absolute values on the fixed support after subtracting the constant.

This distinguishes an actual missing mode. Take a real field with primitive $u_1(t,x)=|t|$ on direction 1 and zero on the other directions. Its curl $W$ belongs to $\mathcal H$, since its codifferential vanishes at every free interior edge. Its norm is comparable to $n^2$ and $\langle W,dq\rangle=-2b_1(q)$. Thus $n^{-2}$ is sharp for a single edge. An ordinary harmonic field across the **whole** box would not detect this jump.

## 2. Overlapping extensions

In a larger cube containing $Q_n$ inside it, or with both cubes translated, use the same disk plane. Extend $u_n$ by zero. Its curl extends by zero too, because every edge with a nonzero increment has at least one endpoint interior. The difference between $V_n$ and the least curl for the larger box has norm at most $\|H_n(q)\|_2$. Indeed it is the projection of the extended $V_n$ onto the larger $L_0$. Restriction of any of those test curls to $Q_n$ belongs to $L$. Apply (2).

Consequently, if at most $C n^3$ fixed arrays $q_i$ have disjoint supports, centers in a box of radius $3n$, and $\|q_i\|_2\le a$, then for arbitrary constant orthogonal color maps $O_i$,
$$
            \left\|\sum_i O_i V_{n,i}(q_i)\right\|_2
                      \le C(n^{3/2}+n)a .                           \tag{4}
$$
Compare all terms with their extensions on one box of radius $6n$. There their sum is the extension of the sum. The latter costs $C n^{3/2}a$ by disjointness on the disk and the zero-off-disk competitor. The errors cost at most $C n^3 n^{-2}a$. No separation on scale $n$ is required.

## 3. The flux on a single ordinary Wilson path

The following estimate is for the actual unconditioned path or with arbitrary pins clear of the [HP155i (1)](power155i.md) neighborhood. It is **not** a deterministic improvement of (3). Use the isotropic SU(2) Wilson action with probability Haar, $\beta$ times half the sum of squared plaquette chords. Put
$$
 n\asymp\beta^{1/100},\qquad M\asymp n^2,\qquad
 \delta=n^{1/16}/\sqrt\beta .
$$
All boxes are embedded. Fix a deterministic spanning tree in $Q_M$ of depth $O(M)$ rooted at the origin. Let $a$ be the log links in tree gauge and $e_l$ the second norm of all plaquette chords in $Q_l$. Except for probability $C\exp(-c n^{1/8})$,
$$
 e_M\le C M^2\delta,\qquad
 \boxed{\displaystyle |\langle da,H_n(q)-D_n(q)\rangle|\le C n^{-1}\delta\|q\|_2}
 \quad\text{for every central }q.                                  \tag{5}
$$
Here $D_n(q)$ is the spatial disk average correction below. Use HP (1) at power $4-1/256$ and $x=n^{1/8}$ to get the first estimate, since $\beta^{1/1024}\le C n^{1/8}$. A word of length $O(M)$ closing a tree edge path fills by $O(M^2)$ faces by commuting and cancelling coordinate steps, so $\|a\|_\infty\le C M^4\delta$. Four-letter Taylor expansion gives
$$
 \|da\|_{2,Q_M}\le C(M^2\delta+M^{10}\delta^2)\le C M^2\delta.
$$

Test a fixed unit basis array $q$ and extend $H=H_n(q)$ by zero. Its mixed components have zero total separately in each orientation. In fact time reflection as a pullback of forms fixes $dq$ and both projection spaces, and reverses the sign of a mixed face in reflected coordinates. For each spatial orientation take the sum of that component of $H$, bounded by $Cn^2\|H\|_2\le C$. Spread that total uniformly over all corresponding spatial disk faces of $Q_n$, obtaining $D=D_n(q)$. Then $h=H-D$ has zero totals and
$$
               \|h\|_1\le C,\qquad \|h\|_2\le C n^{-3/2}.
$$
On $Q_M$ write $du$ for the projection of $h$ onto curls with zero tangential **outer** primitive, with no disk condition. Take the least primitive. Thus $\|u\|_2\le CM n^{-3/2}$. The pairing of $h-du$ against $da$ is bounded by $C(n/M)\delta$. Indeed move the complementary projection onto $da$. The resulting closed interior co-closed field is harmonic, of norm at most $CM^2\delta$. Subtract its value in each orientation near the center and apply the gradient bound from §1 through radius $n$. This gives the claimed estimate by the zero totals.

Here is the necessary probability estimate for $du$. For fixed edge increments $v$ vanishing tangentially on the outer boundary, left multiply links by $\exp(v)$ in the **old** tree frame. Use edges of the tree oriented from parent to child, negating the cochain value on reversal. Expressed in the original frame, each tree multiplier is conjugated by the transport to its parent. It depends only on preceding tree links. All other multipliers depend only on tree links. Thus the transformation is triangular, invertible and product Haar preserving, including if only the interior edges are integrated. Prescribed boundary links are unchanged. It need not preserve the gauge used to select the increments.

Use the two choices $v=\pm\delta n^{3/2}u$. Then $\|v\|_2\le CM\delta$, $\|dv\|_2\le C\delta$. In the old frame the change of unscaled action is
$$
             \langle da,dv\rangle+\tfrac12\|dv\|_2^2
                             +O(M^{16}\delta^3).
$$
Indeed all old logs and increments are $O(M^4\delta)$ pointwise. On each face the linearized chord is the signed sum, with error quadratic, giving a cubic action error. There are $O(M^4)$ faces and $M^{16}\delta=o(1)$. All changed faces lie inside. Where $|\langle da,du\rangle|> C_1\delta n^{-3/2}$ on the small-action event, one of the two fixed changes decreases the action by at least $\delta^2$ for $C_1$ sufficiently large. Injectivity on each sign gives probability $\le 2e^{-\beta\delta^2}$. This argument uses the Wilson density, with no determinant comparison in a gauge slice.

Combine the two projections and take a union over the fixed basis to obtain (5). The disk correction is essential to the argument. For two paths with the **same rim links in the same frame**, its pairing with the difference of log curls is exactly zero by summing each planar curl over the square in its two coordinate directions at each remaining spatial coordinate. Interior edges cancel. When the rim is fixed but the interior of the disk is pinned in part, this cancellation still holds algebraically, but the probability proof of (5) requires variations on the disk. In particular it cannot simply be applied after conditioning the other path far away.

The powers here are chosen for transparent Taylor errors. The calculation uses HP as a working input. Neither a continuum estimate nor an independent verification is claimed.
