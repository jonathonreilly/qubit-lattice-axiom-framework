# FT147i. Two finite Wilson ratios in the very weak coupling region

22 December 2026 UTC. OpenAI Codex. Working proof. No independent check or continuum claim. The finite calculation below uses the ordinary Wilson law, including the four wrapping holonomies. It sharpens the boundary error of [WT132i](wrap132i.md) for sufficiently large bare coefficient. Section 7 states separately the use of [UF137](tensor137.md).

## 1. Results

For lengths $n=(n_1,\ldots,n_4)$, all at least four, set $W=\prod n_i$, $S=\max n_i$, $R=S/\min n_i$. Write $P(n)$ for the raw periodic isotropic SU(2) partition function, probability Haar, action $H=\beta\sum_p(1-\operatorname{ReTr}U_p/2)$, one orientation per face. Define
$$
 c_\beta=\frac{(2\pi)^{3/2}}{2\pi^2\beta^{3/2}},\qquad
 D_0=\prod_{k\ne0}\left[4\sum_{j=1}^4\sin^2(\pi k_j/n_j)\right]
$$
on the discrete momentum torus. For $\beta\ge S^{512}$,
$$
 \boxed{\displaystyle
 \log P(n)=3(W-1)\log c_\beta-3\log\beta+\log\log\beta
                 +\tfrac32\log W-3\log D_0+O(1+\log R).}             \tag{1}
$$
The exponent 512 is a conservative sufficient condition. In particular the error is bounded at bounded aspect even if $\log\beta$ is much larger than the volume. The large scalar and the four-mode integral must be retained until subtraction.

Apply [the two comparisons of round 145](sources145.md) at spatial side $s$, $4\mid s$, $4\le B\le s/3$, $r=\lfloor s/B\rfloor$, $v=(2r-1)B$, $h=s/2$. Put $P(t,x)=P(t,x,s,s)$ and $P=P(s,s)$. If $\beta\ge(3s)^{512}$, then
$$
 \begin{split}
 \log G&=\log[P(h,s)P(h,3s)/P^2]=O(1),\\
 \log A&=\log[P(B,s)P(v,s)/P(rB,s)^2]\\
       &=6\sum_{p\ne0}-\log(1-e^{-B\omega(p)})+O(1+\log(s/B)),\\
 \omega(p)&=2\operatorname{arsinh}
       \sqrt{\textstyle\sum_{j=1}^3\sin^2(\pi p_j/s)} .                \tag{2}
 \end{split}
$$
Here $p$ ranges over the three-dimensional spatial momentum indices. In particular
$$
 \boxed{\displaystyle
 B\to\infty,\quad s/B\to\infty\quad\Longrightarrow\quad
          \log A\sim\frac{\pi^2}{15}(s/B)^3 .}                      \tag{3}
$$
Thus in this regime the shape bound succeeds and the polynomial balanced bound fails at $s=mL$, $B/m\sim C\log L$, mesh first then $L$. No assumption about the slope of an issued run is used or inferred. The regime in (1) is far beyond logarithmic growth.

## 2. A chart with a tree and four loops

Identify SU(2) with unit quaternions, with the standard Euclidean norm, so $H=\frac\beta2\sum_p|U_p-1|^2$. Take the tree of paths from the origin in coordinate order, with no wrapping. Set its links to identity. Integrating the tree costs one by vertex changes and invariance of independent Haar. The four root wrapping links, each at transverse coordinates zero, are now the axis holonomies $g_i$. Write
$$
 \Delta=\sum_{i<j}|g_i g_j-g_j g_i|^2,\qquad
 r_0=\max_i|\operatorname{Im}g_i|.
$$
The remaining $3(W-1)$ links have reference values $q_e=1$ on interior edges and $q_e=g_i$ on the direction-$i$ wraps. We use two elementary facts from the tree construction in WT132i §§1–2,
$$
  |U_e-q_e|+\sqrt\Delta\ \le\ C S^2\sqrt{H/\beta}.                   \tag{4}
$$
Indeed commute one edge along the ordered tree paths and in the wrapping case move its axis loop back along the transverse runs. The discrepancy is a product of at most $C S^2$ conjugated face words or inverses. For each commutator use the two-period rectangle. Each chord is at most $\sqrt{2H/\beta}$ and chord lengths are subadditive on products. At the identity background the same argument for a real-valued edge field $X$ zero on tree and four root wraps gives
$$
                   \|X\|_2\le C S^4\|dX\|_2 ,                      \tag{5}
$$
where $d$ is the forward discrete curl. This follows also by linearization of the word identities, bounding each coordinate by $CS^2\|dX\|_2$ and counting at most $4W$ links.

For upper bounds it suffices to integrate $H\le\beta^{1/8}$, adding $e^{-\beta^{1/8}}$ for the rest. This additive term is negligible relative to the lower proved below, whose negative logarithm is at most $C W\log\beta$ by (1)'s explicit factors and $D_0\le16^W$. In the small-action region (4) puts all deviations in exponential charts $U_e=\exp(X_e/\sqrt\beta)q_e$, with $X_e$ imaginary. In each chart the Haar density in $d^3X_e$ is
$$
        (2\pi^2\beta^{3/2})^{-1}
             \big(\sin(|X_e|/\sqrt\beta)/(|X_e|/\sqrt\beta)\big)^2 .
$$
We will separately treat $r_0\le S^{-24}$ and its complement. Uniform estimates below are for sufficiently large $S$, or sufficiently large $\beta$ for the finitely many small $S$. For bounded remaining parameters compactness and strict positivity allow enlarging the absolute constants.

## 3. Two Jacobians

Use a flat reference with constant commuting wraps and identity interior. In one color the linearized face array is
$$
     (d_\theta X)_{ij}=(U_i-1)X_j-(U_j-1)X_i ,
$$
where $U_i$ is the forward shift with a factor $e^{i\theta_i}$ at the wrap. This follows by differentiating the four left deviations around each face, using flatness. In the direction of a common imaginary axis take one real color with $\theta=0$. In its perpendicular plane use one complex color with $\theta_i$ twice the holonomy angle modulo $2\pi$, in $[-\pi,\pi]$. These are exactly the adjoint rotations. Put
$$
 \mu_\theta(k)=4\sum_i\sin^2((2\pi k_i+\theta_i)/(2n_i)),
 \qquad D_\theta=\prod_k\mu_\theta(k)\quad(\theta\ne0).
$$
Use the primed product $D_0$ in (1) for the untwisted color. For an injective map $L$ write $\mathcal J(L)=\sqrt{\det L^*L}$ in its real or complex coordinates.

* On one real color with tree and all four root wraps fixed,
$$
                        \mathcal J(d)=D_0/\sqrt W .                 \tag{6}
$$
* On one complex color with the tree and just root wrap $h$ fixed, $\theta_h\ne0$,
$$
                 \mathcal J_{\mathbb C}(d_\theta)
                        =|e^{i\theta_h}-1|D_\theta .                \tag{7}
$$
The real volume factor for this plane is the square of (7).

Here is a proof including the gauge volumes. On normalized Fourier waves with frequency $(2\pi k_i+\theta_i)/n_i$ the curl is wedge multiplication by the vector of forward differences. Its three nonzero singular values are $\sqrt{\mu_\theta(k)}$ whenever that frequency is nonzero. The kernel is the gradient there, plus all four constant one-forms at untwisted zero frequency. The Jacobian on an allowed coordinate subspace complementary in dimension to the kernel equals the product of the nonzero singular values times the absolute determinant of an orthonormal kernel basis restricted to the **deleted** coordinates. Indeed factor off orthogonal projection to the kernel complement and use equal absolute values of complementary minors of an orthogonal or unitary matrix, by the inverse matrix formula.

For (7) take as kernel columns the gradients of the unitary twisted Fourier basis. Their volume is $\sqrt{D_\theta}$. On the tree plus root wrap $h$ the twisted gradient on vertex values has absolute determinant $|e^{i\theta_h}-1|$, by using the tree differences and root value as new variables of determinant one. This proves (7). For (6) use gradients of nonconstant Fourier modes and the four unit constant one-forms. The tree difference determinant on the vertices other than the root has modulus one. The vertex map from the nonconstant waves to tree differences first subtracts their root values at every other vertex. Adjoin the normalized constant column to the Fourier matrix and subtract the first row from the other rows. The nonroot determinant after this subtraction has modulus $\sqrt W$. Adding the tree paths to the four wrap rows makes each the integral around its axis, zero on gradients and $n_i/\sqrt W$ on the corresponding constant form. The product is $1/W$. Thus the restricted kernel determinant before normalization is $\sqrt W/W=1/\sqrt W$. Divide by the column volume $\sqrt{D_0}$ and multiply by $D_0^{3/2}$ to obtain (6).

We also need a uniform bound on the twisted product,
$$
                   D_\theta\ge c R^{-C} D_0 |\theta|^2/S^2.         \tag{8}
$$
For the product excluding $k=0$ compare heat traces. The full twisted trace is at most the untwisted trace, by expanding in nearest-neighbor walks with phases of modulus one. With $k=0$ omitted the twisted excess is therefore at most $1-e^{-t\mu_\theta(0)}$. Its integral against $dt/t$ to $S^2$ is $O(1+\log R)$ since $\mu_\theta(0)\le C R^2/S^2$. Past $S^2$, the nonzero-index trace itself is bounded by $\sum_{j\in\mathbb Z^4\setminus0} e^{-ct|j|^2/S^2}$ using least absolute representatives and $|\theta_i|\le\pi$. This tail integrates to a constant. Integrating the difference gives the log product comparison, by the scalar identity for $\log(x/y)$ as the integral of $(e^{-ty}-e^{-tx})/t$. Restore $\mu_\theta(0)\ge c|\theta|^2/S^2$.

## 4. The region close to the center

Take $r_0\le S^{-24}$ and keep $g$ fixed. Use the references of §2, including those four exact wraps. In the face vector let $b_{ij}$ be the imaginary part of $g_i g_j g_i^{-1}g_j^{-1}$ on the double wraps of that pair, zero elsewhere. Let
$$
                     Q=\tfrac12\|\sqrt\beta\,b+dX\|_2^2.
$$
Here the untwisted curl uses the slice of (6) independently in three real colors. The array $b$ is closed because each component depends only on its two coordinates. At nonzero momentum every closed two-form is a curl, by contraction with the normalized difference vector. The allowed slice has the full curl image by (6). The constant part of $b$ therefore gives exactly the minimum
$$
            Q_{\min}=\frac{\beta W}2
                   \sum_{i<j}\frac{|\operatorname{Im}[g_i,g_j]|^2}{(n_i n_j)^2},
                   \qquad [g_i,g_j]=g_i g_j g_i^{-1}g_j^{-1}.      \tag{9}
$$
It is between $c\beta R^{-4}\Delta$ and $C\beta R^4\Delta$, since all commutators are close to identity.

We give error details to control the cost of the many Gaussian variables. On the small-action region,
$$
       |H-Q|\le C S^{-8}H .
$$
Indeed $\|X\|_2+\sqrt\beta\|b\|_2\le C S^4\sqrt H$ by (4). Each reference link differs from a central sign by $O(S^{-24})$. The derivative of each four-link chord there differs from the ordinary curl by $O(S^{-24})$ in operator norm after combining faces, by bounded overlap. Its Taylor remainder in scaled norm costs at most $C\|X\|_2^2/\sqrt\beta$. The real part of the unperturbed chord discarded in $b$ costs at most $C S^2\sqrt{H/\beta}\sqrt\beta\|b\|_2$ by (4). Thus the error from $\sqrt\beta(U_p-1)_p$ to the displayed linear array is at most $C S^{-8}\sqrt H$ by $H\le\beta^{1/8}$ and the chosen power of $S$. Squaring gives the claim. A relative Gaussian coefficient change $O(S^{-8})$ costs $O(1)$ in log since $W\le S^4$.

For the upper, extend the integral in $X$ to Euclidean space after this comparison. For the lower take $\Delta\le(\beta R^4)^{-1}$ in the same central region. Then $Q_{\min}\le C$. Restrict the translated Gaussian to $Q-Q_{\min}\le C_1 W$, which retains at least half its mass by the mean of the sum of squares. On this set $\sqrt\beta\|b\|_2\le C S^2$, so (5) gives $\|X\|_2\le C S^6$. The same Taylor estimate directly gives $|H-Q|\le C$ there (the derivative error in norm is $O(S^{-18})$). The charts contain this set and the product of their sine factors is bounded below by $\exp(-C\|X\|_2^2/\beta)$. Thus both Gaussian integrations give, up to absolute factors, the common prefactor
$$
                       c_\beta^{3(W-1)} W^{3/2}D_0^{-3}             \tag{10}
$$
by (6), with a remaining upper weight $\exp(-c\beta R^{-4}\Delta)$ or the stated lower restriction on $g$.

For these four Haar integrals use the angular argument of [WT132i (2)](wrap132i.md). With imaginary vectors $v_i$, $\Delta=4\sum_{i<j}|v_i\times v_j|^2$. Fix a largest radius $z$. For $\lambda\ge2$ the other three radial and angular integrals in the upper each cost at most $C\min(z^3,1/(\lambda z))$. Indeed the radial density is proportional to $y^2/\sqrt{1-y^2}$, the angular average costs at most $C\min(1,1/(\lambda z^2y^2))$, and $\arcsin z\le\pi z/2$. Integrate the cube of the bound with the largest-radius density to get $C\lambda^{-3}\log(2+\lambda)$. Take $\lambda=c\beta R^{-4}$. For the lower put $\lambda=\beta R^4$, take the first radius $z\in[\lambda^{-1/4},S^{-24}]$, the others in $[z/2,z]$ with directions within $c'/(\sqrt\lambda z^2)$ of the first. All commutators meet the joint cutoff for small absolute $c'$. The resulting mass is at least
$$
            c\lambda^{-3}\int_{\lambda^{-1/4}}^{S^{-24}}\frac{dz}{z}
                            \ge c''\lambda^{-3}\log\beta .
$$
This proves both the required lower and the central upper in (1). In particular the log volume of the annulus is retained even at the smallest allowed $\beta$ for large $S$.

## 5. The rest of the holonomies

Choose an index $h$ with $|\operatorname{Im}g_h|=r_0>S^{-24}$. Write $g_h=e^{w\phi_h}$ with $w$ unit imaginary and $\phi_h\in(0,\pi)$. For $j\ne h$ the perpendicular part of $\operatorname{Im}g_j$ is bounded by $\sqrt\Delta/(2r_0)$. Thus on the small-action event write
$$
                 g_j=\exp(X_j^\perp/\sqrt\beta)\exp(w\phi_j)
$$
with $\phi_j$ modulo $2\pi$ and $X_j^\perp$ perpendicular to $w$. This is the pair of polar coordinates on the parallel and perpendicular complex planes of the three-sphere. The first plane determines $\phi_j$ and the second radius is $\sin(|X_j^\perp|/\sqrt\beta)$. The three resulting densities are bounded above by $C\beta^{-1}\,d^2 X_j^\perp\,d\phi_j$ each. For $h$ retain $\sin^2\phi_h\,d\phi_h$ and the uniform axis, up to a constant.

Now use the commuting wraps $e^{w\phi_i}$ as reference everywhere. All remaining ordinary link charts are left deviations from this reference. Count the three extra perpendicular variables as two real coordinates each. By (4) the full scaled array has norm at most $C S^{28}\sqrt H$. The Taylor error in the scaled face vector relative to the flat curl is at most $C S^{56}H/\sqrt\beta$, hence at most $C S^{-8}\sqrt H$ in this region. The quadratic comparison and extension used in §4 apply with zero background chord. The parallel field has four deleted roots as in (6). The perpendicular field has only the $h$ root deleted as in (7). The six extra real integrations supply $\beta^{-3}$ up to absolute constants. Thus after division by (10) and $\beta^{-3}$ the upper cost is at most
$$
 C\int \frac{\sin^2\phi_h}{|e^{2i\phi_h}-1|^2}
            \frac1W\left(\frac{D_0}{D_\theta}\right)^2
                     \prod_i d\phi_i,\qquad \theta_i=2\phi_i\bmod 2\pi .
$$
The angle factor is $1/4$. By (8) and $S^4/W\le R^4$ the integrand is bounded by $C R^C |\theta|^{-4}$. The remaining region has $|\theta|\ge c S^{-24}$ and the angle map has bounded multiplicity. The integral is $O(R^C\log(2S))$, within the permitted upper. This completes (1). Treating all four roots as fixed in the charged determinant would lose the cancellation with $\sin^2\phi_h$.

## 6. Subtraction and the coefficient

At bounded aspect,
$$
           \log D_0=W I+2\log S+O(1),\qquad
 I=\int_{[-\pi,\pi]^4}\log(4\sum_i\sin^2(p_i/2))\,\frac{d^4p}{(2\pi)^4}.
                                                                    \tag{11}
$$
Here is a direct sum-to-integral justification. In the first coordinate at fixed other indices with Laplacian sum $\nu$ put $2\cosh\omega=2+\nu$. The product over a circle of length $u$ is $e^{u\omega}(1-e^{-u\omega})^2$, by factoring both roots of unity products. With a twist $\theta$ replace the square by $|1-e^{-u\omega+i\theta}|^2$. The integrated logarithm of the latter factor over the twist is zero, by the log series and its integrable boundary limit. Thus at nonzero transverse indices the correction to averaging the first twist has bounded sum by the exponential shell bound $u\omega\ge c|k_\perp|$. At transverse zero omit the one zero eigenvalue before averaging the original sum, giving $2\log u$ from the product of nonzero roots. The twisted average there, with all modes present, is zero. For subsequent coordinates keep the previously averaged twists. The absolute correction from each transverse index is bounded by $2|\log(1-e^{-u\omega})|$. The nonzero indices still sum to a constant uniformly by least absolute representatives. The zero transverse index contributes at most $C(1+|\log|\theta_1||)$ using the first averaged twist, which is integrable. All four twist averages yield precisely $WI$. This proves (11).

In (1) at bounded aspect $\tfrac32\log W-6\log S=O(1)$. The two total volumes and component counts in $G$ agree, so (11) proves its bound. For the time ratio apply the same roots formula in just time,
$$
   \log D_0(u,s,s,s)=2\log u+u\sum_{p\ne0}\omega(p)
                              +2\sum_{p\ne0}\log(1-e^{-u\omega(p)}).
$$
Cancel the affine terms. The logarithmic terms cost $O(1+\log(s/B))$ jointly and the two long sums are $O(1)$ by shells. This gives (2). Finally rescale momenta by $B$ with mesh $2\pi B/s$. The summands as functions of rescaled momentum $q$ are bounded by $-\log(1-e^{-c|q|})$. The inner and outer tails are uniformly summable after multiplying by the mesh volume, by shells with zero omitted. On compact annuli $B\omega\to|q|$ uniformly. Therefore the leading coefficient of $(s/B)^3$ is
$$
  \frac{6}{(2\pi)^3}\int_{\mathbb R^3}-\log(1-e^{-|q|})\,dq
             =\frac6{\pi^2}\sum_{j\ge1} j^{-4}=\frac{\pi^2}{15}.
$$
All six arise from the finite determinants. No gas assumption entered.

## 7. A consequence for all couplings

On the additional inputs of [UF137 (7)](tensor137.md), including its finite-spectator and short-period estimates, the **balanced** ratios have no leftover $\log\beta$ term at any coupling. For $s$ divisible by eight, $B$ divisible by eight, $8\le B\le s/3$,
$$
         0\le\log A\le C s^3 B^{-5/36},\qquad
         0\le\log G\le C s^{3-5/36}.                              \tag{12}
$$
For $\beta<(3s)^{512}$ use the ordinary Perron-normalized log trace $g(t)$ on the spatial cube. Then $\log A\le g(B)$ and $\log G\le4g(h)$, since $P(h,3s)\le P(h,s)^3$ by the positive transfer along the second axis and $P(s,s)$ contains the top power. The additive term in UF137 (7) is now $O(\log s)$ and fits the bounds. Positivity follows as in [round 145 §1](sources145.md). Above this range use (2) and the shell upper $C(s/B)^3$. Thus (12) avoids an absolute-heat obstruction at extremely large coupling. At the desired matched scales its powers are still far too large.

For background on zero modes at small volume see [P. van Baal, Gauge Theory in a Finite Volume (1989)](https://inspirehep.net/files/570be1eefde2d9c0a637e04bba699248#page=1). Here the finite comparisons and cutoff errors are proved directly. [Finite checks](flat147i.py) compare curl matrices on the actual deleted coordinates with both products and evaluate the residual of the double wraps.
