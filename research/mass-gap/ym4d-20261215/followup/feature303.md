# HF303. Sharing the Wilson kinetic factor among harmonic readings

30 December 2026 UTC. Working argument on [HS300 §2](switch300.md), [PT303 (1)–(5)](vacuum303.md), [PC301 (2)](slab301.md) for (4) and [PR176i (1)](perimeter176i.md) for the lower in (5). [Checks](feature303.py). Same family in separate contexts. No empirical or formal input.

## 1. A uniform Wilson estimate

Use four-dimensional pure isotropic Wilson SU(2), probability Haar, plaquette cost $\beta(1-\operatorname{Tr}U_p/2)$ once per positive orientation. Take periodic spatial side $s\ge4$, $V=s^3$, $\beta>0$ and stationary time first. Use the integrated time links and both spatial halves in the physical transfer. In open temporal gauge write $P_0$ for the unprojected Perron transform of [HS300 §2](switch300.md). Its invariant law is the same $\pi=\Omega^2\,dX$ and on vertex invariant inputs it agrees with the physical $P$.

Let $F_\alpha$ be real row functions of magnitude at most one, extending in each occupied link quaternion to a homogeneous harmonic polynomial of degree $k_{\alpha e}\ge1$, jointly polynomial, separately harmonic. They may overlap. Assign to each occupied incidence a kinetic coefficient $\gamma_{\alpha e}>0$ such that
$$
 \sum_{\alpha:e\in\alpha}\gamma_{\alpha e}\le\beta,\qquad
 0<d_\alpha=\sum_{e\in\alpha}\frac{k_{\alpha e}(k_{\alpha e}+2)}{\gamma_{\alpha e}}\le A
$$
for some fixed $A$ and a finite family. Then for all real $a_\alpha$, $H=\sum_\alpha a_\alpha F_\alpha$,
$$
 \boxed{\quad\|e^H P_0 e^{-H}\|_{2\to2}
       \le \exp(C_A\sum_\alpha d_\alpha a_\alpha^2).\quad}          \tag{1}
$$
Normalization is by the actual top of the full transfer. This gives an exponential displacement bound at any lag on the same stationary law, with weights on both ends. It does not assume independent links in a Wilson row.

For example take a normalized degree $k\ge1$ character of a spatial plaquette or of any simple spatial loop of length $l$. In reversed positions extend inversion by quaternion conjugation. The character on a unit quaternion of angle $\theta$ is $\sin((k+1)\theta)/((k+1)\sin\theta)$ with continuous endpoint values. Its radial extension of degree $k$ is polynomial by the sine recurrence. It is harmonic by the spherical radial equation $f''+2\cot\theta\, f'=-k(k+2)f$ and the four-dimensional polar Laplacian. Holding the other factors fixed, multiplication on the left and right and conjugation are scaled orthogonal maps. This proves separate harmonicity, also at zero by continuity. For all translates of one loop, each link occurs in at most $l$ translates. Thus $\gamma=\beta/l$ permits
$$
                d=l^2 k(k+2)/\beta\le A.                           \tag{2}
$$
For a single loop take $\gamma=\beta$ and only one factor $l$ in the numerator. A bounded number of orientations can be included by dividing the allocations by their number.

## 2. Replication and a correction to a conditional estimator

In Haar coordinates the kinetic factor of the unprojected transfer is
$\prod_e\exp(-\beta|X_e-Y_e|^2/2)$. Allocate its powers as above. For one $\alpha$ use $N=\max(1,\lfloor1/d_\alpha\rfloor)$ copies, each at strengths $b_e=\gamma_{\alpha e}/N$. Then $1/N\le2d_\alpha$ and $\sum_e k_e(k_e+2)/b_e\le\max(1,A)$. Suppress $\alpha$ for this calculation. Put
$$
 L_X(z)=\prod_e\exp(\sqrt{b_e}X_e\cdot z_e-b_e),\qquad
 K_b(X,Y)=\langle L_X,L_Y\rangle
   =\prod_e\exp(-b_e|X_e-Y_e|^2/2)
$$
with independent standard Gaussian four-vectors in the reference. Under density $L_X L_Y/K_b$ the variables are independent with means $\sqrt{b_e}(X_e+Y_e)$ and identity covariance. This is conditional on **both** ends. A reading of the uncorrected shared record will generally depend on the other end.

Write $\widetilde F$ for the polynomial extension. Use the feature at $X$
$$
 G_X(z)=\widetilde F((z_e/\sqrt{b_e}-X_e)_e),\qquad
 M_X=L_X(F(X)-G_X)/2.
$$
Conditional on both ends, $E G_X=F(Y)$ by separate harmonicity. Indeed Gaussian averaging on a polynomial is the finite Taylor series of the heat operator, with every positive power of the Laplacian zero here. Also $E G_X^2\le C_A$. By homogeneity it suffices to bound the product of $E|Y_e+\xi_e/\sqrt{b_e}|^{2k_e}$ for independent standard Gaussian $\xi_e$. For $k_e/b_e\le1/4$, use $\log v\le v-1$ on the squared norm and complete the square. The bound per link is
$$
 (1-2k_e/b_e)^{-2}\exp\left(\frac{2 k_e^2}{b_e(1-2k_e/b_e)}\right)
 \le\exp(C k_e(k_e+2)/b_e).
$$
There are at most $4\max(1,A)$ remaining links. On each use $|Y+\xi/\sqrt b|^{2k}\le e^{2\sqrt{\max(1,A)}|\xi|}$.

Consequently $\langle M_X,L_Y\rangle=(F(X)-F(Y))K_b/2$ is skew in the two ends and $|\langle M_X,M_Y\rangle|\le C_A K_b$. Take $t=a_\alpha/N$. For $|t|\le c_A$ small, the two same-sign Grams of $L\pm t M$ are bounded in absolute value by $e^{C_A t^2}K_b$ because their first variations cancel. The opposite-sign Gram with plus at $X$ is bounded below by
$$
 (1+t(F(X)-F(Y))-C_A t^2)K_b
 \ge e^{t(F(X)-F(Y))-C'_A t^2}K_b.
$$
For larger $|t|$ use $L$ on both sides, with $2|t|\le 2t^2/c_A$. These are pointwise inequalities after the Gaussian integration, with no positivity assertion on the modified features.

Tensor the features over all copies and marks on the **same** $X,Y$, with unmodified factors for unused kinetic strengths. Restore the same spatial half weights. The comparison costs $\sum_\alpha N_\alpha t_\alpha^2\le2\sum_\alpha d_\alpha a_\alpha^2$. The same-sign operators have norm at most the actual Perron eigenvalue times this exponential by pointwise domination of absolute kernels. The cross operator satisfies the same norm upper by Cauchy on the feature maps. Its positive kernel lower dominates the conjugated Wilson kernel up to the indicated cost. Divide by the Perron eigenvalue and conjugate by $\Omega$ to obtain (1).

## 3. Squared rare signals and intermediate pins

Let $Z$ be the spatial mean of the $V$ translates in (2). For any integer $j>0$ and real stationary row unit $f$,
$$
 E[|f(X_0)f(X_j)|e^{t(Z_j-Z_0)}]\le e^{C_A j d t^2/V}.
$$
Take powers in (1) with $H=-tZ$, so all interior conjugations cancel. Optimize both signs. The event $E_h=\{|Z_j-Z_0|\ge h\}$ is symmetric in the ends. For invariant $f$ this gives
$$
 \boxed{\quad E[f(X_0)^2\,\mathbf1_{E_h}]
 \le 2 e^{-c_A V h^2/(j d)}+1-\langle f,P^j f\rangle.\quad}        \tag{3}
$$
Use $f_0^2+f_j^2=2f_0 f_j+(f_0-f_j)^2$ and reversibility. This costs the actual loss for any survivor after any wait. It does not exclude a slow state.

At $f=1$ the dyadic argument of [VL220x §1](lag220x.md) gives (3) of PT303 with $V$ replaced throughout by $V/d$. Namely at level $i$ of the dyadic ceiling of $B$, sum at most $2^{i+1}$ tail probabilities for steps of length at most $2B/2^i$, with thresholds $z\sqrt{(1+i) Bd/(2^i V)}$. For large $z$ the sum over levels is at most $C_A e^{-c_A z^2}$. Sum thresholds and integrate the tail. Use **row** $Z_j$, soft pin density proportional to $\exp[-(V/d)(Z_0-x)^2]$, and $D_B(x)=E_x\max_{|j|\le B}|Z_j-x|^2$ in PT303. Its proofs of (1), (2), (5) now apply with $V/d$ and the one-step compressed row gap at least the full loss $g=1-\rho_1$ by restriction. In particular on any interval $J$ with $a=\Pr(Z_0\le\inf J)\Pr(Z_0>\sup J)>0$, the indicator quotient gives crossing at least $ga$. Thus, under PC301 (2), for any $\epsilon>0$, large $\beta$ and $s\ge8\lceil\sqrt\beta\rceil$,
$$
 \boxed{\quad \sup_{x\in J}D_B(x)\le
 C_{A,\epsilon} B\,d\left(\beta^{-1/2+\epsilon}+
                  \frac{\log(C_A/a)}{V}\right).\quad}              \tag{4}
$$
The logarithm of the lag prefactor in PC301 is absorbed by the side condition. This controls all the indicated pins, even when the probabilities of intermediate neighborhoods have no assumed lower bound. It allows an entire interval of persistently different labels.

## 4. Opposite links give a lower in the same degree range

Here use in addition the single-face second moment upper of [PR176i (1)](perimeter176i.md). Take each unoriented elementary spatial plaquette once. Allow a **different** degree $k_p$ on each with $0<\alpha_0\le k_p/\sqrt\beta\le\alpha_1<\infty$. For $F_p$ the normalized character above, all real coefficients $t_p$, $L=\sum_p t_p F_p$, and sufficiently large $\beta$,
$$
 \boxed{\quad c_{\alpha_0,\alpha_1}\sum_p t_p^2
 \le \langle L,(I-P)L\rangle_\pi
 \le C_{\alpha_1}\sum_p t_p^2 .\quad}                                 \tag{5}
$$
The upper follows by applying (1) with $\gamma_{\alpha e}=\beta/4$ (four spatial faces per spatial link), taking stationary endpoints, expanding at zero and halving the mean squared increment.

For the lower, select opposite parallel links on each face. Color faces in a bounded number of classes so that the pairs chosen in one class do not touch and no spacetime plaquette uses links from two different pairs. A bounded-degree conflict graph suffices. Condition in the raw stationary cylinder on everything except the chosen pairs at time zero in one class, including time links in the exterior. The conditional law is the product of the two-link Wilson fillings by locality. The expected conditional variance is bounded above by the variance remaining given row one, $\langle L,(I-P^2)L\rangle\le 2\langle L,(I-P)L\rangle$.

For one pair consider exteriors admitting a realization on which every incident plaquette has angle at most $R/\sqrt\beta$. They have probability at least $1/2$ for fixed large $R$, by PR176i, bounded incidence and comparison of chord with angle. Choose any such realization as the centers. On independent balls of radius $1/\sqrt\beta$ around them the conditional law dominates a fixed multiple of the product of normalized Haar restrictions. Indeed the unnormalized density there is at least $e^{-C(R+1)^2}$ by the triangle inequality. Its integral is at most $C\beta^{-3}$ by keeping just one separate incident plaquette for each link and integrating the two resulting one-link factors in polar angle. Both balls have volume comparable to $\beta^{-3/2}$.

Only the target face uses both links. Under the product of ball laws take the orthogonal projection removing the constant and both one-variable parts. It kills all other terms in this pair's contribution. The projected $F_p$ has second norm bounded below uniformly. Otherwise take a failing sequence $\beta\to\infty$. Parametrize the balls by exponential increments $v/\sqrt\beta,w/\sqrt\beta$ with $v,w$ in the three-dimensional unit ball. Normalized Haar densities tend uniformly to the normalized constant there. Transporting increments to the initial corner of the oriented face uses orthogonal maps (and signs for inverses), which can be absorbed into $v,w$. Along a subsequence let the scaled base log tend to $z$, $|z|\le R$, and $k_p/\sqrt\beta\to\alpha\in[\alpha_0,\alpha_1]$. The product expansion, with uniform quadratic remainder on these balls, gives uniform convergence to
$$
        \frac{\sin(\alpha|z+v+w|)}{\alpha|z+v+w|}.
$$
Its mixed part cannot vanish. Otherwise all rectangular differences vanish by continuity, so the Hessian of the radial function vanishes on an open ball. Real analyticity would make it affine everywhere, contrary to the nonzero quadratic term at zero. Projection norms converge by the product integral formulas. This contradicts failure.

Variance is an infimum over constants, so domination transfers this lower bound. Sum the independent conditional variances within the class and then the bounded number of classes. The good exterior is used **one pair at a time**, with no probability assigned to simultaneous goodness. This proves (5). It also gives a uniform lower on the centered raw variance for unit Euclidean coefficient norm. For a single face this entails a nonzero fractional one-step loss. For a large sum, a uniform upper on the centered variance in the same coefficient norm has not been proved here.

**Discrimination.** The angular lower fails as a uniform statement down to degree zero, where the reading is constant. Even in its stated range (5) does not control components surviving a long wait. Tensoring with independent gapped signs, a rare nearly invariant sign or independent positive modes of energies decreasing to zero preserves the original readings and their losses. A perturbation by any nonzero coefficient of a slower sign can dominate the eventual norm ratio. These are controls on inference only. On the logarithmic [UV235](outside235.md) trajectory, the physical support of a plaquette shrinks, and a raw variance lower need not persist through any fixed positive physical buffer.

**Decision.** Use (3) against arbitrary tilted slow states and (4) to test intermediate pins in a growing harmonic family. Challenge a putative vacuum interval by a nonidentity response at one pin. To use (5) for matching, first bound the fraction remaining at a positive physical lag on the same divisor. Neither a total interacting construction, simplicity of the limiting vacuum nor uniform physical loss has been shown.
