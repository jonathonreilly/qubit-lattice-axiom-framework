# DA219. Arbitrary temporal frequencies and a two-column failure of Gaussianity

27 December 2026 UTC. OpenAI Codex. Working argument in [AF219](frequency219.md)'s setting, including $\beta\asymp\log r$, spatial limit first, one common time-last tree and the two incoming states.

## 1. Result

Use any fixed number of deterministic real arrays $v_i$ on the central quarter with bounded second norms, allowing all six orientations in each. Write $v_{i,x}$ for the time and orientation array at a single spatial site. Let $U_i=\sum v_i F$ be the corresponding three-color readings. Set
$$
     C_{ih}=\langle v_i,\mathcal K v_h\rangle,\qquad
     \eta=\max_{i,x}\|v_{i,x}\|_2 .
$$
Assume $\eta\to0$ and $C\succeq cI$ with fixed $c>0$. With the exterior $\mathcal D$ of [CN219](noise219.md),
$$
     \left\| W\,dP_{U,\mathcal D}
               - W\,dP_{\mathcal D}\,N_C(dU)\right\|_{\rm TV}=o(1).
                                                                     \tag{1}
$$
The covariance of $N_C$ is $C\otimes I_3$. This includes spatially spread single-time profiles. There is no required speed for $\eta\to0$. By AF219 §1 one can equivalently require a uniform lower bound on the ordinary coefficient Gram. With no spread condition, even in vacuum a pair of unit profiles can violate the Gaussian conclusion after forgetting the exterior.

## 2. Approximating the fields on one column

For a single $v_x$ use $v$ below for the four-dimensional array equal to it on this column and zero elsewhere. Given an integer $D\ge1$, set
$$
  A=d^*\frac1{16}\sum_{i=0}^{D-1}(I-\Delta/16)^i v,\qquad
  d A=\mathcal P\,[I-(I-\Delta/16)^D]v .                            \tag{2}
$$
All differences are four-dimensional and $\mathcal P$ is the free curl projection. The resulting edge speeds are supported within fixed distance $O(D)$ of the time support on the column, and $\|A\|_2\le C_D\|v\|_2$. Work at fixed $D$ before allowing $D$ to grow. Each speed at a link is deterministic. Use a single color $b$ at the root. Transport it to the column at the time of the starting vertex of each link and then by a fixed spatial path to that vertex. Avoid the link itself and use the empty path at zero displacement. The spatial paths have length and radius $O(D+1)$. Let $D_b$ be the sum of the resulting left derivatives weighted by $A$, and $Q^b=D_b S/\sqrt\beta$ with $S$ the action. The three $Q^b$ form a vector $Q$ transformed by the same early rotation as the column. Denote this column's actual field sum by $U_x$.

For this one color the following differentiations are local, despite the time prefixes. In a later axis or later face component the derivative of the prefix caused by varying the time link on this column is a rotation about $b$ in the root frame. It leaves that axis or tested component unchanged. More explicitly the varied prefix is left multiplied by $\exp(\epsilon A_e b)$, and its inverse adjoint sends $b$ to exactly the previous local generator. A spatial derivative cannot hit the transverse path on the initial plane. Derivatives of local paths in the same row are retained. Each individual speed field is divergence free by avoidance, and $W$ reads no varied edge. Thus integration by parts gives
$$
 \begin{split}
 E W Q^b U_x^b &= (E W)\langle d A,v\rangle+o_D(1)\|v\|_2^2,\\
 E W (Q^b)^2 &= (E W)\|d A\|_2^2+o_D(1)\|v\|_2^2,\\
 |D_b Q^b|/\sqrt\beta &\le C_D\|v\|_2^2
                           \qquad\text{pointwise}.                \tag{3}
 \end{split}
$$
Indeed after the prefix cancellation only bounded neighborhoods can contribute to either derivative. At local identity the field variation is the signed incidence, and the action Hessian is the squared curl of the edge speeds, including both temporal and spatial variations. These local evaluations can use any common unit axis, since frames for adjacent rows differ only by the joining time step after canceling the shared path. Terms differentiating a local generator multiply a first action derivative divided by $\beta$ and vanish at identity. All errors have weighted first norm $O_D(\beta^{-1/2})$ per unit pair by local chords as in [MC219 §3](magnetic219.md). The entries are pointwise bounded for fixed $D$ and have bounded row and column counts. Cauchy gives (3). Here $o_D(1)$ always means a vanishing error with $D$ held fixed. The same argument integrating $Q^b$ against its cube gives
$$
          E W |Q|^4\le C_D\|v\|_2^4 ,                              \tag{4}
$$
since the derivative of $(Q^b)^3$ is $3(Q^b)^2D_bQ^b$. Sum components using Cauchy. No simultaneous variation with different colors is required.

By AF219 (2) the actual per-color second moment on this column is $(E W)\langle v,\mathcal P v\rangle+o(1)\|v\|_2^2$. Thus
$$
       E W |U_x-Q|^2
               \le (C D^{-3/2}+o_D(1))\|v\|_2^2 .                 \tag{5}
$$
Indeed the leading coefficient per color is the squared norm of $\mathcal P(I-\Delta/16)^D v$. In Fourier variables $0\le\Delta\le16$, and $v$ has spatially constant Fourier modulus at each time frequency. The integral over the spatial frequencies of $(1-\Delta/16)^{2D}$ is at most $C D^{-3/2}$ uniformly in the time frequency, by the elementary Gaussian bound at zero.

## 3. The conditional Gram

Return to the full arrays. It suffices to handle the Gram diagonal for each array and sums of two by polarization. Write $\alpha_x=\|v_x\|_2$ and $Q_x$ for the column scores with this common choice of $D$. For fixed $D$,
$$
    \sum_x |Q_x|^2/3-\sum_x\|d A_x\|_2^2
                                 \longrightarrow 0
                      \quad\text{in }L^2(W\,dP).                   \tag{6}
$$
To prove it, expand the square. Columns at separation $>C(D+1)$ have disjoint local supports, including the first action derivatives, and neither variation sees the other time prefix. In their product integrate one score in each squared component. This leaves the product of two Hessian evaluations, each bounded by $C_D\alpha_x^2$ and within $o_D(1)\alpha_x^2$ of its deterministic value in weighted first norm by (3)'s proof. Thus the corresponding centered pair costs $o_D(1)\alpha_x^2\alpha_y^2$. For closer columns (4) and Cauchy give $C_D\alpha_x^2\alpha_y^2$. Their total is $O_D(\eta^2)$ because $\sum_x\alpha_x^2$ is bounded. This proves (6) even if $E W$ is small.

Equation (5) sums to at most $C D^{-3/2}+o_D(1)$ times a bounded constant. By Cauchy, (6), and the same Fourier estimate on $\|d A_x-\mathcal P v_x\|_2$, this proves
$$
              E W\|M-C\|\to0,\qquad
              \max_{i,x}|U_{i,x}|\to0
                       \quad\text{in weighted measure}.            \tag{7}
$$
In the Fourier estimate $v_x$ is extended by zero off its single column as in §2. For the maximum first use (4) and $\sum_x\alpha_x^4=O(\eta^2)$ on the scores, then use (5) and finally take $D\to\infty$. All column lengths and the Gram $M$ in [GM219 (1)](gram219.md) are exterior measurable, since the common rotation cancels.

By KE219 (5) the early rotations may be replaced by independent Haar with negligible total variation cost. Off an exterior set of vanishing weighted mass, (7) gives the Gram lower and vanishing maximal column needed in CN219 §2 after dividing by $M^{1/2}$. Use thresholds tending to zero sufficiently slowly. Undo the division and replace the Gaussian Gram by $C$ by continuity as in CN219 §3. This proves (1). The total variation bound permits arbitrary varying bounded tests of the whole fixed list. It gives an $o(1)$ padded operator norm for their own centered insertions, by including the end phases in the test.

## 4. Why spatial concentration matters

In vacuum take two unit point arrays at the same time on the $j0$ faces based at $0$ and $e_j$. Their rooted vectors have vanishing cross covariance by AF219. But their lengths are insensitive to the paths. Use a single local frame in a cube of radius $\lfloor\beta^{1/120}\rfloor$. By MC218 (3)–(6), all second and fourth colon errors on these two local faces tend to zero, by averaging one slot as in [RB219 §2](ribbon219.md). Thus the covariance of their squared lengths tends to
$$
          6\gamma^2,\qquad
          \gamma=\int_{[-\pi,\pi]^4}\cos k_j\,
            \frac{q_j^2+q_0^2}{\sum_i q_i^2}\,\frac{d^4k}{(2\pi)^4},
              \qquad q_i=2\sin(k_i/2).
$$
The factor six counts two cross pairings in each of three colors. Almost surely in the remaining coordinates the fraction is strictly increasing in $q_j^2$ while $\cos k_j=1-q_j^2/2$ is decreasing with zero average. Subtracting independent copies proves strict negative covariance, hence $\gamma<0$. By the fixed-face moment bounds the product is uniformly integrable. Independent centered Gaussians would give zero covariance of the squares, so even weak convergence to the predicted joint Gaussian fails. Rotation of adjacent faces separately removes directional correlation while preserving information in their lengths.

**Boundary.** Neither a growing number of readings nor a small normalizing divisor is controlled. The positive conclusion is for the fixed list under the spread and lower bounds. The negative example retains microscopic lengths. It supplies no physical lower rate. [Finite controls](spread219.py) and [output](SPREAD219.txt) test (2)–(5) in the free comparison and the sign of the neighboring coefficient on a small torus. A same-family reader checked the prefix derivative, column concentration and counterexample, given AF219 and CN219. Independent verification is open.
