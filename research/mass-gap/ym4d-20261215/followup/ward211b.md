# WG211b. Gauge derivatives in the Gaussian Wilson midpoint

26 December 2026 UTC. Working proof. We test the whole centered transfer, including arbitrarily rare and highly oscillating readings. The all-coupling correction strengthens [GD119 §3](singular119.md) at finite cutoff. It tends to one on logarithmic running. The sharp power below concerns **strong coupling only**.

## 1. Claim and normalization

Use isotropic pure four-dimensional SU(2) Wilson theory with Haar probability, cost $\beta(1-\operatorname{Tr}U_p/2)$, spatial torus side $s\ge4$ and stationary time. Write $P$ for the row transition conjugated by its positive ground state and divided by its actual Perron value. Its nonzero spectrum is physical after the temporal integration. Let $\lambda_1$ be its norm off constants. Then
$$
 \boxed{\displaystyle
  \tfrac14 e^{-84\beta}(\beta/4)^4\ \le\ \lambda_1\
                 \le\frac{8640\beta^4}{1+8640\beta^4},
                    \qquad 0<\beta\le 1/72 .}                     \tag{1}
$$
The lower holds for every $\beta>0$. For every $\beta>0$ one may also multiply the gradient upper bounds of GD119 (6),(7) by
$$
                       (1+1/(16\beta))^{-1}.                      \tag{2}
$$
In the resulting bound on the squared surviving norm in (7) multiply the coefficient of the classical gap in its denominator by the **reciprocal** factor. These assertions use no infinite-volume choice of state.

For clarity identify a link with a unit quaternion. Before the gauge projection the row transfer is proportional to $M K M$ with spatial half weight $M$ and $K(x,y)=\exp(\beta x\cdot y)$, summing the real ambient scalar products on all links. This is temporal gauge. The normalized positive top $\psi$ is invariant by uniqueness, and on the invariant space the gauged and temporal-gauge transfers agree, as in GD119. The full gauged operator kills the orthogonal space. Write $\rho=M\psi$ and $\pi(dx)=\psi(x)^2 dx$. In the stationary temporal-gauge pair law,
$$
 d\mathbb P(X,Y)\propto \rho(X)K(X,Y)\rho(Y)\,dX\,dY,\qquad
 W=(X+Y)/2,\quad z=W+\sigma G,\quad \sigma^2=1/(4\beta),
$$
with independent standard ambient Gaussian $G$. Each end has law $\pi$. Conditional on $z$ the two ends are independent with common weight $e^{2\beta z\cdot x}\rho(x)$ by completing the square. For a real bounded invariant test $f$ put
$$
 F(z)=E[f(X)\mid z],\qquad u(W)=E_G F(W+\sigma G).
$$
Both are invariant under simultaneous row gauge rotations, acting orthogonally on ambient coordinates. At fixed side and coupling all needed derivatives of $F$ are bounded by differentiating the normalized tilt. Eigenfunctions with positive eigenvalue have bounded representatives by compactness and smoothing. The inequalities for general inputs follow by the conditional contractions and approximation where needed.

## 2. Four Gaussian orders

Use ambient symmetric derivative tensors $T_j=D^j u(W)$ with squared norm the sum of squares on ordered indices, $g=T_1$. Gaussian Bessel through order four gives
$$
        V_G=\operatorname{Var}_G F(W+\sigma G)
                    \ge\sum_{j=1}^4 \sigma^{2j}\|T_j\|^2/j!.       \tag{3}
$$
Indeed integration by parts against each product of Hermite polynomials gives its multi-index derivative coefficient, and grouping permutations gives the factorial. The following estimates are pointwise for $|W_e|\le1$ on every link. Write $c_e=\operatorname{tr}(T_{2,ee})/4$, $B=T_2-\operatorname{diag}(c_e I_4)$ and $(cW)_e=c_eW_e$. Then
$$
 \begin{split}
 \|T_2\|^2&\ge |g|^2/2,\qquad \|B\|^2\ge |g-cW|^2/2,\\
 \|T_3\|^2&\ge\|B\|^2/2,\qquad
 \|T_4\|^2\ge\|T_3\|^2/2.                                        \tag{4}
 \end{split}
$$

At vertex $q$ and each of the three imaginary basis units take the skew generator $A_{qa}$ of outgoing left and incoming inverse right multiplication on the incident link coordinates. Equivariance of the derivative tensor, with duals identified by the real metric, gives
$$
 T_{j+1}(A_{qa}W,\,\cdot\,)=A_{qa}^{(j)} T_j ,
$$
where the right side acts by the sum over slots. At each vertex the three $A_{qa}W$ are orthogonal of squared lengths at most six. Sum Bessel on those vectors within the incident link subspace, then over vertices. Each link is counted twice, hence
$$
              \sum_{qa}\|A_{qa}^{(j)}T_j\|^2\le12\|T_{j+1}\|^2 .
$$
For $j=1$ the left side is $6|g|^2$. Subtracting the block scalar term from $T_2$ gives the same calculation with $g-cW$.

For $j=2$ every pair of distinct links has at least two singly incident vertices. Each contributes three times the block squared norm. On a repeated link the scalar term is killed. For a traceless symmetric $4$-matrix $D$, already one endpoint gives $\sum_a\|[A_a,D]\|^2=8\|D\|^2$. Indeed $\sum_a A_a D A_a^t=(\operatorname{tr}D)I-D$ by applying the orthogonal quaternion basis identity to rank-one matrices and extending linearly. For $j=3$ every ordered triple of links, repetitions allowed, has at least two vertices of odd incidence. Otherwise there would be a triangle, a loop or a cycle of odd length at most three. At each such vertex and for each generator the sum on its incident slots has eigenvalues odd multiples of $i$ since the skew actions on different slots commute and diagonalize on the complexification. Its squared norm on a tensor is at least the tensor's squared norm. This gives the remaining factor six before dividing by twelve. Side three would permit a winding triangle.

Equations (3),(4) imply
$$
  V_G\ge \sigma^2(1+\sigma^2/4)|g|^2+
                 (\sigma^6/24+\sigma^8/192)|g-cW|^2 .              \tag{5}
$$
The first term proves (2) by replacing the first-Hermite Bessel step of GD119 for every midpoint. On actual paths with time links use the transported next row in $W$, exactly as in that argument. An ungauged affine reading would saturate first-order Bessel. An arbitrary invariant reading such as $|z_e|^2$ has $g=cW$ and no cubic or fourth derivative. Thus the radial term cannot simply be discarded.

## 3. The conditional expectation equation controls the radial part

Write $a_e(z)=E[X_e\mid z]$ as a four-vector. The numerator and denominator of $F$ have the same eigenvalue $4\beta^2$ under the ambient $\Delta_e$, since $|X_e|=1$. Thus
$$
       \Delta_e F=-4\beta a_e\cdot\nabla_e F,\qquad
       D a=2\beta\operatorname{Cov}(X\mid z).                      \tag{6}
$$
For $0<\beta\le1/72$ we use the following bounds uniform in all tilts,
$$
         |a_e|\le\beta(5+2|z_e|),\qquad
             \|\operatorname{Cov}(X\mid z)\|_{\rm op}\le4.         \tag{7}
$$

To verify (7), approximate $\rho$ by $M(MKM)^j M$ applied in the sense of $M\cdot[(MKM)^j M](x)$, up to a scalar, and send $j\to\infty$ by Perron convergence. The finite open temporal-gauge strip has full spatial weights and dot interactions between corresponding links in adjacent rows. At its tilted end the single-link exponent is linear with field of length at most $\beta(5+2|z_e|)$ from four staples, one neighbor and the tilt. Its mean is bounded by this length, integrating the derivative from zero and using the unit-spin covariance bound. The estimate passes to $a_e$.

Here are details for the operator bound. In a single-site conditional, changing one neighbor in one incident interaction changes its linear field by at most $2\beta$. Vary along the line between the two fields. The derivative of any event probability is a covariance with the field difference dotted with the unit spin, bounded by the length of that difference. Thus the symmetric influence majorant $D$ counting $2\beta$ per co-incidence has row sums at most $36\beta$ (four triples of neighbors and at most two temporal neighbors suffice). No bound on the given external field enters. Add an end perturbation $t\sum b_e\cdot X_e$. Couple random single-site conditional updates by maximal coupling, starting with the two stationary marginals. The vector of mismatch probabilities after a step is bounded by
$$
          (1-1/n)d+n^{-1}(Dd+|t|\,|b|),
$$
where $n$ counts strip links, $d$ is the preceding mismatch vector and $|b|$ denotes linkwise lengths padded with zeros. Iterate from $d\le1$ and pass to the limit in the upper bound. The change of the mean of $\sum b_e\cdot X_e$ is at most $2|t|\|b\|^2/(1-36\beta)$ by Cauchy. Differentiate at zero to bound the variance. Take the strip limit at each fixed tilt, proving (7).

For any real unit array $d=(d_e)$ write $b_e(G)=d_e a_e(W+\sigma G)$ and $\delta b=G\cdot b-\operatorname{div}_G b$. By (6) and integration by parts,
$$
 d\cdot c=-(\beta/\sigma)E_G[(F-u)\delta b],\qquad
 E_G|\delta b|^2=E_G[|b|^2+\operatorname{tr}((D_G b)^2)] .
$$
The last identity follows by applying Gaussian adjointness twice. By (7), $E_G|a_e|^2\le2\beta^2(25+4(1+1/\beta))\le9\beta$ and $\|D_G b\|_{\rm HS}^2\le4(2\beta\sigma\cdot4)^2=64\beta$ since the block weighting has squared Hilbert–Schmidt norm four. Consequently
$$
 |c|^2\le292\beta^4 V_G,\qquad |g-cW|^2\le49152\beta^4 V_G,
 \qquad |g|^2\le57600\beta^4 V_G.                                 \tag{8}
$$
The second follows from the last term of (5), the third by the triangle inequality. No volume factor was used to sum the radial derivatives.

## 4. Return to the actual operator

Take a centered real invariant unit eigenfunction $Pf=p f$, $p>0$. The conditional factorization gives $\|F\|^2=p$, and the two end predictions of $u(W)$ are $pf(X),pf(Y)$. Projection on the sum $f(X)+f(Y)$ gives
$$
 \|u\|^2\ge 2p^2/(1+p),\qquad E V_G\le p(1-p)/(1+p).
$$
The expected sum of squared spherical gradients of $u(W)$ in $X,Y$ is at most $\tfrac12 E|g|^2$ by the chain rule. Its temporal-gauge pair Poincaré constant in the convention “energy at least constant times variance” is at least $2-24\beta$. Indeed in the open axial strips above the product of round spheres has Ricci tensor $2I$. Along product geodesics each plaquette scalar has second derivative bounded by the square of the sum of its four speeds by the quaternion product rule. The analogous bound uses two speeds on a temporal dot. Each link enters at most six interactions. Thus the potential Hessian is bounded below by $-24\beta I$. Integrating the weighted Bochner identity on a first nonconstant eigenfunction gives the asserted bound on the strip, and the Rayleigh inequality passes to a middle pair as both outer lengths tend to infinity. This use of curvature is for unperturbed strips. Arbitrary large tilts in (7) were handled separately.

For the range in (1) the gap is at least $5/3$. By (8) the Rayleigh quotient of $u$ is at most $14400\beta^4(1-p)/p$, proving the upper in (1) on **all** positive excited levels. No cutoff-dependent overlap or bounded-amplitude hypothesis enters the resulting operator norm. Every centered unit, including after any wait and renormalization, has return at lag $b$ at most $\lambda_1^b$.

For the other direction let $p_0$ be the real quaternion trace scalar of one spatial plaquette and $f=p_0-E_\pi p_0$. In Haar on the four links $\|f\|^2\ge1/4$ and $\operatorname{Var}_\pi p_0\le1$. Split $K$ as $K_4\otimes K_{\rm rest}$. In one link the constants and the four linear coordinates are eigenspaces of the convolution with eigenvalues $k_0,k_1$, respectively, where $k_0\ge k_1=\int t e^{\beta t}d\mathrm{Haar}\ge\beta/4$ for quaternion scalar $t$, by symmetry and the second moment. The whole kernel is positive semidefinite by exponential expansion. By multilinearity $p_0$ has eigenvalue $k_1^4$ for $K_4$, so $K_4$ dominates $(\beta/4)^4$ times the Haar orthogonal projection onto $f$. For fixed other links put $h=\int_4\rho$ and $v=\int_4\rho f^2$. From the Perron equation $\rho$ is proportional to $M^2 K\rho$. Varying four links changes the log density by at most $40\beta$ from at most sixteen spatial faces and four kinetic factors. Hence $v\ge e^{-40\beta}h\|f\|_{\rm Haar}^2$. The projection bound and kernel positivity now give
$$
 \frac{\langle \rho f,K\rho f\rangle}{\langle\rho,K\rho\rangle}
 \ge \frac{(\beta/4)^4\langle v,K_{\rm rest}v\rangle}
 {\|f\|_{\rm Haar}^2 e^{4\beta}\langle h,K_{\rm rest}h\rangle}
 \ge \tfrac14 e^{-84\beta}(\beta/4)^4 .
$$
The left side is the actual stationary pairing. Dividing by the variance only increases it, proving (1).

## 5. Controls, prior scope and decision

For the two-time test of [HC211b (2)](clock211b.md), $\|K_{\rm centered}\|\le(1+\lambda_1^R)/2$ in its notation. At every fixed $\beta$ in (1) this gives a uniform loss. The stronger correction (8) depends on uniform control of the tilted covariance. The row-sum proof stops giving any such bound well before logarithmic running. The surviving all-$\beta$ factor (2) tends to one as $\beta\to\infty$. At the intended tuning one still needs an integrated bound of order $\beta/b^2$ on the relevant gradient Rayleigh quotients in GD119 (7), or another physical loss estimate. A pointwise curvature approach has the separate obstruction of [BG193](bochner193.md) in its stated setting.

The fourth power has a prior physical interpretation. Jens Langelage, Gernot Münster and Owe Philipsen [§4, (40)–(42), Fig. 5](https://arxiv.org/pdf/0805.1163#page=16) obtain the leading $u^{4z}$ graph in a plaquette correlation. Hao Shen, Rongchan Zhu and Xiangchan Zhu [Theorem 1.4 and its discussion](https://arxiv.org/pdf/2204.12737#page=6) obtain strong-coupling functional inequalities in their metric and regime. We use neither expansion extrapolation nor their constants. The independent-link influence calculation in [the earlier strong-coupling note](../parts/strong.md) also uses a different bound. No priority, empirical, independent review or formal verification claim. [Small checks](ward211b.py) test the quaternion and combinatorial identities, constants and the independent Haar moment. They do not test infinite size or the conjectural physical edge.
