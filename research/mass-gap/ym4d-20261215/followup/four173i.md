# FH173i. A fourth moment and a uniform change of variables

22 December 2026 UTC. OpenAI Codex. Working argument on [CU173i](curl173i.md), [JM173i](adapt173i.md) and [FM171i](moment171i.md). Independent check open. The frozen Hessian of the action alone need not be small. We estimate the random quadratic term **including** the logarithm of the Haar Jacobian. Use the ordinary tori, $\epsilon,J,K$ and $1\le r\le J$ of JM. Use the full height-$J$ frames throughout.

## 1. A finite displacement

Take the velocity of JM in a single box and one fixed root direction. In $w$ of JM (5) smoothly cap each scaled face $B$ before applying the stencils. Use a radial map equal to identity up to norm $K$, bounded by $2K$ and with uniformly bounded first derivative. The cap commutes with all transports. Only the correction uses it. Multiply both velocities by $\theta=\epsilon/J$. Freeze them at the input links and use their left exponential with parameter $t$. On the reflected side one can take reflected link coordinates throughout, by Haar invariance. The spatial row at zero is changed once, still by the original $D_\alpha$.

For $|t|\le1$ and sufficiently large $\beta$ this is a diffeomorphism on the whole paired support. It also works changing only the interior variables at fixed starting data as parameters. Write $R(t)$ for the log change of the Wilson density plus log Jacobian on **one** side, including half the spatial weight at zero. Include the action of the starting rotation, whose own Jacobian is one. Let $S=R'(0), T=R''(0)$. The sign of $S$ is opposite the score of JM. Then
$$
 \boxed{\quad \|T\|_2+\|S\|_4^2\le C J/r,\qquad
       \left\|\sup_{|t|\le1}|R^{(i)}(t)|\right\|_2\le C\quad(i=3,4).\quad} \tag{1}
$$
These are torus norms. No uniform moment statement is made at specified pins. The face tail in [TM138 (1)](tails138.md) gives $O_q(K^{-A})$ change in a scaled face or its $\epsilon$-scaled derivative from the cap, for any fixed $A,q<\infty$. Indeed the cap is inactive unless $|1-U_p|\ge\epsilon K$, and all fixed moments are bounded. Thus it causes errors smaller than any fixed inverse power of $K$ in the moment estimates below. All lengths and counts used for those errors are polynomial in $K$.

## 2. Four faces in the same frame

Set $H=K^{22}$, $M=K^{20}$. In an embedded box of diameter $O(H)$ take two or four specified scaled elementary face components transported to a common vertex along paths of length $O(H)$. Their product expectation equals the Gaussian pairing rule with covariance $\delta_{ac}P_{pb}$ of CU (1) to **absolute error** $O(K^{-5})$. Faces can coincide.

Here are the details needed beyond CU. Treat the first face as a variable index $p$ with fixed color $a$. The other factors are $F_{b_i}^{c_i}$ in the common frame. Write $C_p$ for the mean product. In a radius $2M$ about the target, including a fixed extra margin, choose coordinate paths for the variable face. Then
$$
 d^* C=d^*\sum_i\mathbf1_{b_i}\delta_{ac_i}
                 E\prod_{j\ne i} F_{b_j}^{c_j}+O(\epsilon H^2),
 \qquad d C=O(\epsilon H^2).                                         \tag{2}
$$
For the first equation take the link velocity $\epsilon$ times the chosen root unit vector transported to the source of that link. Its divergence is bounded by $C\epsilon H$ from the path derivative, including any occurrence of the link itself. Integrate by parts against the other factors. Each transport derivative costs $O(\epsilon H)$ in mean and a face derivative gives the signed incidence in its own color, up to $O(\epsilon H^2)$ in the pairing. Transport mismatches on the action side have the same error. For the second equation use the cube product as in CU §2. All estimates in products follow by Hölder and the face moments, independent of separations or coincidences. Arbitrary prescribed paths are restored at the same cost.

Subtract $\sum_i P_{\cdot b_i}\delta_{ac_i} E\prod_{j\ne i}F_{b_j}^{c_j}$. The remaining Laplacian is $O(\epsilon H^2)$. Telescope $M$ lazy steps and use the $M^{1/4}$-square averaging of CU §3 on the variable face, leaving the other factors fixed in the common frame. The square average pairs by Cauchy against a product of bounded second norm. The cost is
$$
           C(M^{-1/4}+\epsilon H^2 M)\le C K^{-5}.
$$
The lazy convolution of any subtracted column costs $O(M^{-2})$ uniformly. This proves the two-factor assertion and then the four-factor one by applying it to the remaining pairs. No assumption of independent transported colors enters.

Two improvements to the coefficient accounting will be used. A first difference of the walk at step $l$ has first norm at most $C(1+l)^{-1/2}$ by CU §3. Thus the first norms of $a_K,U_K$ as stencils on $B$ are at most $C\sqrt K,CK$ respectively by putting a difference on each Green sum in JM (4). The same bounds hold with an additional fixed first difference. Consequently (2) and the free second moments in JM §5 give
$$
                 \|a_K\|_4\le C,\qquad \|U_K\|_4\le C\sqrt{\log(2K)} . \tag{3}
$$
For example in the last fourth moment the pairing error is at most $C K^4 K^{-5}$. The transports to a common base can be different in the different factors.

## 3. A fourth norm for the discarded gradient

We first improve the rectangle estimate FM (3) to
$$
            \|1-U_{\rm rect}\|_4\le C\epsilon R^{3/4}\sqrt{\log(2R)}
                         \quad(b,l\le R\le16J).                      \tag{4}
$$
For a long run of length $b\le R$ translated through $l'\le C\sqrt R$, FM §2 with two detours of width $\lceil R^{1/3}\rceil$ already gives $C\epsilon R^{3/4}$. Indeed the averaged path costs $C\epsilon(l')^{3/4}R^{1/6}$ by FM (1), and restoring each end costs $C\epsilon\sqrt R(R^{1/3})^{3/4}$. Allow the detours on the embedded side of the rectangle, changing reflections as needed. Fixed size factors only affect constants.

For the full length $l$ displace the $b$-run in the two unused coordinates independently over a dyadic square of side comparable to $\sqrt R$, with coordinates in $[h,2h)$ for dyadic $h\asymp\sqrt R$. Use the dyadic connectors of [LM152i (6)](motion152i.md) at both ends. The sum of squared loads is $O(\log(2R)+b/h^2)$. Thus FM (1) gives the stated bound on the change of the average. At either endpoint of this comparison, replace the two connectors by coordinate runs. Sorting costs $O(\epsilon h^{11/12})$ by the **original** FM (3), with boundedly many switches on each dyadic scale. Restore the long run by the two short-translation estimates just proved. This proves (4). The one-crossing sixth moment and reflected doubling in FM require only $\epsilon^2 R=O(1)$ in this range.

Consequently the frame estimates of JM (3) hold in fourth norm with $m^{3/4}$ replaced by $m^{3/4}\sqrt{\log(2m)}$ and likewise for $J$. In the mesh recurrence sum $a^{-1/4}\sqrt{\log(2a)}$ over dyadic $a$ above the desired mesh. This preserves the unit-step fourth bound. In the local frame of JM §3, for the original scaled gradient $c^0$, a line sum of length $m\le 2K+1$ now has fourth norm at most
$$
                   C(m^{3/4}\sqrt{\log(2m)}+m\epsilon^{1/2} K^2).
$$
Indeed telescope with parallel transports along the line and compare paths on each summand. In these products $|c^0|\le2/\epsilon$ and $\|c^0\|_4\le C$ imply $\|c^0\|_8\le C\epsilon^{-1/2}$, so an eighth-norm transport error $C\epsilon K^2$ costs $C\epsilon^{1/2}K^2$ per summand. This also covers the ordinary-shift replacement in JM §3 at total cost $C\epsilon^{1/2} K^4$. The common column in the curl term can be substituted in fourth norm after multiplication by a face at cost at most $C(\epsilon J^{3/4}\sqrt{\log(2J)}+\epsilon K^2)^{1/2}$ by boundedness of the columns and Hölder. Repeat the interval summation by parts of JM (6) with the displayed prefix bound. This gives in the bulk
$$
        \|d_L u^K/\epsilon+2 V a_K\|_4
                     \le C K^{-1/8}\sqrt{\log(2K)}.                  \tag{5}
$$

## 4. Average the random tensor before using the frame

Consider $-T/\theta^2$ on one side. For $r<1/\epsilon$ the correction is absent. The signed action formula of [ST154i (2)](stiffness154i.md), the unit fourth norm of $c^0$ and the face moments give second norm at most $C J^3r(1+1/(\epsilon r))^2$ as required. For $r\ge1/\epsilon$ put $d_r=1/(\epsilon r)$.

Use the density on the three lines of JM (7) with the expectation symbols **removed**, times $h^2$, and including the deterministic trace. Fix a single root direction. We detail why the errors in that substitution divided by $J^3r$ cost at most
$$
                        C(K^{-1/9}+d_r^2)
$$
in second norm. For the signed parallel term use (5) and for the mixed term pair its error by Hölder with (3), giving $O(K^{-1/8}\log(2K))$. The mask derivative parallel to the unit column pairs to zero as before. For the scalar-face error multiply its fourth norm $O(\epsilon^2)$ by the squared eighth norm of the scaled gradient, at most $C K^2/\epsilon$ by the walk representation and §3. For the other action and local trace replacements, paths times scaled faces admit fourth norms by the eighth moments. A bounded column error on a face product costs at worst the square root of the fourth-norm error on the column times a constant by Hölder. In particular the error bounds of JM §4 with $\epsilon J^{3/4}$ enlarged by $\sqrt{\log(2J)}$ and the column errors taken to power $1/2$ still suffice even multiplied by $K^4$. The nonlocal derivative remainder in the transverse rows has **fourth** norm bounded by
$C\epsilon K^2(K+\sqrt{J\log(2J)})$, or $C\epsilon K^3$ in active parallel columns, by the deterministic path counts there and face moments. Thus the same full-matrix Cauchy estimates apply in second norm to the sum. Boundary rows cost $O(K^5/r)$ as before, using fourth norms for the scaled gradients there. All spatial masks are at most one. These estimates are additive for the whole sum. They do not require relative errors where the mask vanishes.

Partition the bulk into lattice blocks of side $H$ with partial blocks at the edges, and allow a zero weight for omitted bases. The enclosing region can be covered with total block volume $O(J^3 r)$ since $H\ll r\le J$. In each block bring all entries to a common base on paths of length $O(H)$. Replace the different unit columns by the same random unit column there, obtained by coordinate transport of the root color. The fourth-norm discrepancy is at most
$$
            C(\epsilon J^{3/4}\sqrt{\log(2J)}+\epsilon H^2).
$$
Indeed compare two coordinate paths from the root after adjoining the short connector by a bounded number of rectangle switches and use the local path estimate. Apply this within the frame domain of the mask. Changing local transports to fixed paths to this base costs $O_q(\epsilon H^2)$ on each face. Even using the square root of the displayed bound and $C K^4$ absolute weight, these errors are $o(K^{-1/9})$ in second norm.

Each remaining local expression is a quadratic form in the common column with coefficients quadratic in scaled faces, plus the deterministic trace form. For each of the finitely many coefficient entries, center the face products by their **free** means. The second moment of the weighted average over a block, divided in the average by $H^4$ even for partial blocks, is at most
$$
                         C K^4(K^{-5}+H^{-4}).                       \tag{6}
$$
In fact the total absolute coefficient weight of the local quadratic terms is $O(K^2)$ by §2. For a product of two centered pairs, §2 leaves error $O(K^{-5})$ and the two free pairings across bases. For each fixed set of offsets, the sum over base differences of the absolute product of the two cross covariances is bounded by a constant. Use Cauchy and the square sum of a column of the Fourier projection $P$. The prescribed masks cost at most one. This proves (6), with arbitrary dependence of the random column on the same links, since it is put back **after** estimating the tensor entries.

For any fixed unit column the free mean plus the trace is $O(K^{-1/2})$ by JM §5. It has that bound uniformly on the unit sphere by color isotropy. Apply (6), sum blocks in second norm, and restore $\theta^2$. This gives
$$
           \|T\|_2\le C\theta^2 J^3 r(K^{-1/9}+d_r^2)\le C J/r.
$$
Here we used $K^{-1/9}=O(d_r^2)$. The averaging over the spatial and temporal block is needed even for a single root direction.

## 5. Higher derivatives of the finite map

Order the variables by fixed links, starting variables and interiors. The initial map is triangular with determinant one because its axes use no active initial link. Its coefficients involve no interior links. The two interior determinants therefore multiply, even though the starting row is shared. For one side let $D,E,F$ now denote the scaled derivative blocks in the interior, in the order parallel, transverse, so the matrix of velocity derivatives is
$$
                           \begin{pmatrix}0&D\\E&F\end{pmatrix}.
$$
One can restrict to the varied rows and columns since all other outputs are unchanged. Put $R_0=\sqrt{J\log(2J)}$. Using the cap and the path counts in JM §4 gives the deterministic estimates
$$
\begin{split}
 \|D\|_{\rm HS}&\le C\theta J^2 R_0,\qquad
 \|E\|_{\rm HS}\le C\theta J^2\epsilon K^4,\\
 \|F\|_{\rm HS}&\le C\theta J^2(K^2+\epsilon K^3 R_0),\\
 \|F\|_{\rm op}&\le C\theta(K^2+J^2\epsilon K^3 R_0).
\end{split}                                                         \tag{7}
$$
Indeed there are $O(J^4)$ link rows. Derivatives on the capped face itself have absolute row **and column** sums at most $CK^2$ before scaling by $\theta$, since each translated stencil has the same absolute weights and bounded incidence. Derivatives on paths and columns are bounded by $C\epsilon K^3(R_0+K)$ in row norm. In active parallel columns only local transports contribute, giving $C\epsilon K^4$. The factor $\theta$ is restored in (7).

After removing the output rotations as in JM (2), write $B_v(t),B_w(t)$ for the block diagonal differentials multiplying the two sets of derivative rows, excluding the factor $t$. Each is the integral from 0 to 1 of $\exp(-u t\operatorname{ad}_{\theta v})$ or its transverse counterpart. On $|t|\le2$ in the complex plane these have bounded norm, and $B_w-I=O(\theta\epsilon K^3)$ since $|w|\le C\epsilon K^3$. By the Schur determinant identity the interior determinant is $\det(I+M_t)$ with
$$
                   M_t=t B_w F-t^2 B_w E B_v D.
$$
For clarity, $\epsilon\asymp K^{-70}$, $J\le C K^{70+70/1500}$. Thus $\|D\|_{\rm HS}\|E\|_{\rm HS}\le C K^{-28}$, $\|F\|_{\rm op}\le C K^{-28}$, $\|F\|_{\rm HS}\le C K^3$ for large $K$. The first estimate bounds the trace norm of the second term, so $\|M_t\|_{\rm op}=O(K^{-28})$. In particular for real times the differential is invertible. Applying the degree-one homotopy from zero on the compact product of groups gives a global diffeomorphism, also on interior fibers with the starting data fixed.

The analytic log determinant differs from
$t\operatorname{tr} F-t^2\operatorname{tr}(F^2)/2$
by a bounded function on that complex disk. Indeed the cubic and higher terms cost $C\|M_t\|_{\rm op}\|M_t\|_{\rm HS}^2$, the trace-norm perturbation costs $O(K^{-28})$, and the first trace change from $B_w-I$ costs at most $C J^2\theta\epsilon K^3\|F\|_{\rm HS}=O(1)$. For the second trace use $C\theta\epsilon K^3\|F\|_{\rm HS}^2$. Cauchy's formula gives bounded third and fourth derivatives on $[-1,1]$. The actual quadratic term in §4 always uses the full log determinant.

In the action the fourth derivative costs at most $C\beta J^4\theta^4$. For the third derivative at zero, a term with a transverse velocity has the extra factor $C\epsilon K^3$. With only parallel velocities the real part of a product of two quaternion exponentials at identity holonomy is even. Thus the odd derivative costs an extra $C|1-U_p|$ on that face. Summing second norms costs at most $C\beta J^4\theta^3\epsilon(1+K^3)\le C$. The fourth derivative controls the variation to any $|t|\le1$. This proves the two higher derivative bounds.

## 6. From the log derivatives to the fourth moment

Write $S_0,T_0,U_0,W_0$ for the first four derivatives at zero of the **sum** of the two log changes. By substitution on the full circle the exponential has expectation one at every small real parameter. Differentiate four times at this finite cutoff to get
$$
     E(S_0^4+6 S_0^2T_0+3T_0^2+4S_0 U_0+W_0)=0 .
$$
Cauchy and the other bounds of (1) give $\|S_0\|_4^2\le C J/r$. To recover one side condition on the starting and opposite rows. The two summands of $S_0$ are conditionally iid, so its expectation given those rows and the first arm minus half its expectation given just the rows equals the first summand. Conditional contraction proves (1). In particular all these single-side estimates hold separately on either duplicated arm of [ER171i](erase171i.md) whenever its single marginal is the ordinary one. No conditional independence on the duplicate law without the pins is assumed.
