# CW195. A conditional Wilson gradient carried by one unstable direction

26 December 2026 UTC. Working argument for the supplied pure isotropic four-dimensional SU(2) Wilson action. The test is the [single line left in (6)](sources194.md) when one tries to bound it **uniformly after freezing exterior links**. All derivatives here are in the free links, in unit round metrics. The distinction from the full periodic eigenfunction is essential.

## 1. The adverse test

For each $A>0$ there are a finite set $J$ of parallel links, an open cylinder of exteriors, and $C,t>0$, all independent of $\beta$ and of all sufficiently large periods, with the following properties. Under each corresponding conditional Wilson law $d\mu\propto e^{-\beta V}dU_J$, $V$ the unscaled action with any additive constant removed, the first nonconstant eigenvalue of $-\mathscr L=-\Delta+\beta\nabla V\cdot\nabla$ satisfies
$$
                         0<\rho_1\le C e^{-A\beta}.                 \tag{1}
$$
Write $D=\operatorname{Hess}_J V$, with increasing eigenvalues $\lambda_i$. Let $P$ be the orthogonal projector onto its lowest line where $\lambda_1<-t$ and $\lambda_2>t$, zero elsewhere. Every first scalar eigenfunction $F$, with $v=\nabla F/\|\nabla F\|_{L^2(\mu)}$, satisfies
$$
                     E_\mu |Pv|^2\ \ge\ 1-C/\beta                 \tag{2}
$$
for $\beta\ge1$. A seven-link example already works for some $A>0$. The exteriors can be chosen so every such $F$ is the restriction of a smooth gauge invariant function. None of these statements claims a corresponding slow mode of the full law.

Use temporal links at one time with tails in a subset of the three-dimensional spatial grid. Set the spatial transporters at the two incident times to identity in all incident squares. On free unit quaternions $q_x$ the resulting conditional potential is
$$
             -\sum_{x\sim y\ {\rm free}} q_x\cdot q_y
                         -\sum_{x\ {\rm free}} h_x\cdot q_x.       \tag{3}
$$
Each edge is counted once. Indeed the real plaquette part is $\operatorname{Re}(q_x q_y^{-1})$. Each exterior neighbor contributes its fixed unit quaternion to $h_x$. If a neighbor is shared, one can freely rotate **each** such contribution by altering one spatial transporter on that particular boundary edge, leaving every free-free square intact. Other affected plaquettes give only constants in $q$. With $k\ge2$ exterior neighbors any vector of length at most $k$ is attainable, by the triangle rule for two unit vectors and induction. These are genuine isotropic Wilson conditionals.

## 2. Seven links

Take the center $q$ and its six spatial neighbors $r_{j,\sigma}$, with $j=1,2,3$ and $\sigma=\pm1$. Periods at least six avoid extra adjacencies. Give each neighbor the field $\sigma a_j e_j$ using its five exterior neighbors, with $e_j$ the imaginary quaternion axes and
$a=(1/20,1/5,1/2)$. The potential is
$$
                 -\sum_{j,\sigma}r_{j,\sigma}\cdot(q+\sigma a_j e_j).
$$
At a stationary point each leaf is aligned or anti-aligned with its indicated nonzero vector. One anti-alignment gives three negative directions by varying that leaf alone. With all leaves aligned, the leaf Hessian is positive definite. Solving the leaf stationarity equations for the leaves and differentiating gives the Schur complement as Hessian of the reduced potential
$$
 -\sum_j g_{a_j}(q_j),\qquad
 g_a(x)=\sqrt{1+a^2+2ax}+\sqrt{1+a^2-2ax}.
$$
The index is therefore the index of this reduced Hessian. The even function $b_a(x)=-g'_a(x)/x$, extended at zero, increases with $|x|$ from $2a^2/(1+a^2)^{3/2}$ to $2a^2/(1-a^2)$. Indeed it is the average of $-g''_a$ from zero to $|x|$, and the sum of the two inverse powers of exponent $3/2$ in $-g''_a$ increases there. The three ranges are strictly ordered and disjoint. The ambient gradient has components $0,b_{a_j}(q_j)q_j$. Parallelism with $q$ forces one coordinate axis. The two real poles are strict nondegenerate minima. At $q=\pm e_j$ the three constrained entries are $-b_{a_j}(1)$ and $b_{a_k}(0)-b_{a_j}(1)$ for $k\ne j$. Thus precisely $j=1$ gives index one, with the other two directions strictly positive in the reduced form.

The two real poles with aligned leaves are the only global minima, of equal value. Subtract that value. A closed belt $|\operatorname{Re}q|\le1/4$ has strictly positive minimum by compactness. A smooth sign change through this belt proves (1) for small enough $A$, as detailed below. No Morse hypothesis on the anti-aligned set is needed.

## 3. Arbitrary fixed barrier

Use a $2n$ by $2n$ square of temporal links in a spatial plane with all periods at least $2n+6$. Use only internal planar edges in the graph Laplacian $L_G$, with positive diagonal. Repeat a two by two tile of the four imaginary vectors
$$
        a_x=(\pm1,\pm1,\pm1)/16
           \quad\text{with an even number of minus signs}.
$$
These affinely span imaginary space and have common length $r=\sqrt3/16$. Set $h=L_G a$. Since $|h_x|\le8r<2$, the two or more available exterior neighbors at every site suffice, including along the open perimeter. Completing squares in (3) gives, up to a constant,
$$
           E(q)=\frac12\sum_{x\sim y}
                    |(q_x-a_x)-(q_y-a_y)|^2 .                     \tag{4}
$$
Its two zeros are $q_x=a_x\pm\sqrt{1-r^2}\,e_0$, where $e_0$ is the real unit. In fact a common difference $q_x-a_x$ must be orthogonal to all differences $a_x-a_y$ since $|q_x|=1$. This same argument works on one tile.

Let $M$ be the mean real coordinate. On $|M|\le1/8$ one has $E\ge c n$ with $c>0$ independent of $n\ge3$. Call a tile positive if all four real coordinates exceed $1/2$, negative if all are below $-1/2$, and bad otherwise. Each bad tile costs at least $c_0>0$ on internal edges by compactness and the two zeros just found. Adjacent opposite tiles cost at least $1/2$ on a joining edge. If fewer than $n^2/8$ tiles are bad then each sign occurs at least $n^2/8$ times, since more than three quarters of one sign forces $|M|>1/8$.

For the smaller sign class $S$ on the tile grid, the boundary has at least $(e/n)|S|\log(n^2/|S|)$ edges. Here is the specialization of Sahar Diskin and Wojciech Samotij's [product graph entropy argument, Theorem 1, §§2 and 3.2](https://arxiv.org/pdf/2407.02058v2#page=3). The graph is the Cartesian product of two finite paths on $n$ vertices. A nonempty fiber of size $k<n$ has at least one boundary edge, and $1/k\ge(e/n)\log(n/k)$ by maximizing $x\log(1/x)$ on $[0,1]$. For $k=n$ the right side vanishes. Average per vertex over each coordinate of a uniform $(X,Y)\in S$. The mean log fiber sizes are $H(X\mid Y)$ and $H(Y\mid X)$, whose sum is at most $H(X,Y)=\log|S|$. This proves the bound. Each counted edge either meets a bad tile, charged at most four times, or joins opposite tiles. This gives $E\ge cn$ in both cases, including when at least $n^2/8$ tiles are bad.

Choose $n$ large enough that $cn>A+3$. Make an arbitrarily small perturbation of the fields $h$ to render the potential Morse. Indeed the equations $d_q V_h=0$ are a submersion in local cotangent coordinates since the independent field variations restrict onto every tangent dual. The solution manifold has the dimension of the parameter space. The kernel of the differential of its projection to $h$ is the Hessian kernel. Sard's theorem gives regular values in every open ball. This uses the interior freedom $|h_x|<2$, and compactness preserves the Morse property for sufficiently small subsequent perturbations, including of the free-free transports.

For all exteriors in a small open cylinder we can keep $|V-E|\le1$ after choosing the constant. Use a smooth test equal to $\pm1$ at $\pm M\ge1/8$, varying only across the belt. Its unnormalized Dirichlet integral is at most $C_n e^{-\beta(cn-1)}$. Two fixed open neighborhoods of the zeros with $E<1$ have opposite constant test values. Thus the unnormalized squared distance to **any** constant is at least $c_n e^{-2\beta}$ by summing the two integrals. The normalizer cancels in the quotient, proving (1). In §2 replace $cn$ by the positive belt minimum and each allowance of one by less than one quarter of that minimum. The compact connected product and strictly positive density give a simple scalar zero eigenvalue at each finite $\beta$.

## 4. Why the gradient really uses the line

Here is a useful form bound even on an arbitrarily large Wilson product. In invariant frames let $P_1$ project onto a simple lowest line of any principal link block $D$ of the unscaled Hessian. On $\lambda_2-\lambda_1>t$, for a smooth scalar $g$ supported inside that set,
$$
 \|\nabla g\|^2 \ge -\beta E\lambda_1 |g|^2
                         -C(1+t^{-2})\|g\|^2 .                    \tag{5}
$$
The constant is absolute. Work throughout in the actual differentiable variables of the chosen law. For an orthonormal frame indexed by $a$ in the block, apply nonnegativity of [HW194 (1)](force194.md) to the columns $g P_1 e_a$ extended by zero. This weighted Hodge identity holds on any free product with the given smooth conditional potential. The summed squared column lengths before multiplication by $g$ equal one, so their derivative cross term vanishes. The potential sum is exactly $\lambda_1|g|^2$. To bound the derivative cost, take a unit eigenvector $u$ locally. Differentiation of the matrix eigenvalue equation gives
$\|\partial_i P_1\|_F^2\le2t^{-2}|(\partial_i D)u|^2$ in the chosen frames. The sum of the latter vector squares over coordinate directions $i$ is at most $C|u|^2$ because each plaquette uses four links, each link meets six plaquettes and all differentiated entries are bounded. More explicitly, in each row a bounded number of entries can contribute to each derivative, and each column participates in a bounded number of row and derivative pairs. The product connection adds at most an absolute constant to the squared bound up to a constant factor, since each output component couples only to its own three frame directions. Ricci is $2I$. This proves (5) without a global choice of sign.

For (2) take $D$ to be the entire conditional Hessian. By the critical point analysis or by the Morse perturbation, every point has a neighborhood of one of four types, for some common small $t>0$:

* $|\nabla V|>t$.
* $\lambda_1>t$.
* $\lambda_2<-t$.
* $\lambda_1<-t$ and $\lambda_2>t$.

Take a finite smooth squared partition of unity subordinate to this cover. All strict margins persist on the chosen supports after shrinking the exterior cylinder. Write $\mathcal Q$ for the conditional weighted Hodge form. On the first type its lower on a localized one-form $y$ is $(\beta^2 t^2/4-C_J\beta)\|y\|^2$ by the scalar force square of [HW194 (4)](force194.md), applied to $|y|$. On the second type it is at least $\beta t\|y\|^2$. On the third type refine the fixed cover enough to choose two constant orthonormal directions in invariant frames with summed Hessian at most $\lambda_1-t/2$ throughout each support. This follows by freezing the first two directions at the center and using continuity. Apply [NP194 (4)](patch194.md) to $|y|$ along these directions. The kinetic lower cancels the first negative eigenvalue and leaves $\beta t\|y\|^2/2$. On the last type apply (5) to $|y|$. The resulting lower is $\beta t\|(I-P)y\|^2-C_t\|y\|^2$. Norms at zeros are allowed by Sobolev approximation.

Summing costs only the bounded squared partition derivatives. Thus for large $\beta$,
$$
          \mathcal Q(v)\ge c_t\beta E|(I-P)v|^2-C_{J,t}\|v\|^2 .
$$
By gradient intertwining $\mathcal Q(v)=\rho_1$ for the unit gradient in (2). This proves (2), with constants enlarged on a bounded $\beta$ interval. In fact the same bound with error $C_{J,t}(1+\rho)/\beta$ holds for any unit one-form of form energy at most $\rho$. On the marked set each single-link diagonal is strictly positive, since a nonpositive scalar diagonal block would give a three-dimensional nonpositive plane.

## 5. What conditioning costs

The exterior graph is connected since an omitted temporal bond can be bypassed around its temporal circle. Require two exterior holonomies based at one vertex to be noncommuting, possible on remote unused squares by a further open restriction. Parallel transport then forces the gauge stabilizer of the exterior to be just the common center. It acts trivially on the free links. At any such fixed exterior the orbit of its entire fiber is a smooth copy of the product of the effective gauge group and the free space. Indeed the orbit map from this compact product is injective, with injective differential by the zero exterior stabilizer Lie algebra. Extend $F$ constantly in the group coordinate, then smoothly off that compact embedded submanifold by a tubular neighborhood and cutoff, and average over the gauge group. This preserves $F$ and its free derivatives on the fiber. It gives no control of exterior derivatives or of the full eigenvalue equation.

A cylinder on $k$ exterior links of product Haar volume $p>0$ costs at worst $p e^{-12k\beta}$ in probability as a lower bound, since at most $6k$ incident plaquettes vary by at most two each. Here $k$ and $p$ depend on the chosen barrier. This bound does not imply typicality. For independent replicas the probability of $l$ prescribed successes is the $l$th power of the actual probability, while choosing any among $l$ costs a union bound. The first scalar gap of identical independent conditional copies is unchanged by spectral addition. A gradient carried in one factor still satisfies the one-factor concentration estimate. Copying one observed exterior supplies no independent samples. For $\beta\ge b\log m$ with $b>0$ fixed one can take $A>2/b$ to have $\rho_1=o(\beta/m^2)$ **conditionally**. The threshold $t$ can depend on $A$.

The result rules out uniform suppression via conditional exactness and gauge extendibility alone. Other bonds, exterior derivatives, and correlations with the actual transfer predictions remain available on the full torus. A convex Gaussian with a frequency tending to zero has no negative line, and a decoupled static sign is invisible to gradients in the continuous factor. Thus even a successful full-law exclusion would leave the nearly flat modes, vacuum and nontrivial matching to be addressed.

[Finite diagnostics](critic195.py) test the seven-link Hessians, sheet completion, two wells, entropy bound and perturbations. The arbitrary barrier and concentration are analytical arguments. No formal verification or independent review. Main and open PR searches for Wilson Hessian saddle, Wilson conditional double well and Wilson Witten Laplacian found no matching construction. Compare also Marouane Assal, Jean-François Bony and Laurent Michel, [§1.2, Assumptions 1–2](https://arxiv.org/pdf/2202.02208#page=3), on a confining Morse–Bott function on Euclidean space. No such Euclidean spectral asymptotic is used on these compact products.
