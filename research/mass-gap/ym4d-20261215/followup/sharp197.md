# SH197. Sharp physical powers for prediction from the entire exterior

26 December 2026 UTC. Working argument assuming [EX197](exterior197.md), [HC197](hidden197.md) and their cited Wilson estimates, including SQ160i and SC160i. Use the ordinary pure isotropic four-dimensional SU(2) Wilson action and Haar normalization there. This result is for an explicit massless control **within the Wilson family**. It gives no upper on the entire vacuum complement at interacting coupling.

## 1. Two rates

In the scaling $m^{2+\epsilon}\le\beta\le m^5$, $0<\epsilon\le3$, use the log-curl radial word $J_m$ of [MW197 §2](maxwell197.md), with its symmetric product profile, and put
$$
 F_m=(J_m-\tau_{-\lceil m\rceil}J_m)/2,\qquad
 U_m=J_m-(1+v)^{-3/2},\qquad v=\tfrac12\int\phi^2 .
$$
Write $X_m$ for either scalar $U_m$ or $F_m$ in this note and $p=4$ or $5$, respectively. Use a common physical box about the two placements and disclose $\mathcal E_a$ as in EX197, outside radius $a$ in physical units. For each sufficiently large **fixed** $a$, on any rectangles $s\ge H$, $H/m\to\infty$,
$$
 c a^{-p}\ \le\ \liminf_m\|E[X_m\mid\mathcal E_a]\|_2
       \ \le\ \limsup_m\|E[X_m\mid\mathcal E_a]\|_2
       \ \le\ C a^{-p}.                                             \tag{1}
$$
The positive constants can depend on the profile and its placement, independently of $a$. Both bounds also hold on every stationary infinite-time cylinder sequence $s/m\to\infty$ with even side, with the norm taken under **any** of the row weights $P_v$ in [SE197 §1](slow197.md), uniformly as the allowed one-unit mean loss tends to zero. The lower holds for the infimum over those states as well. We distinguish the scalar variance $v$ above from a row vector $v$ by context. The weighted row is exterior. For the upper fix $a$ first, with the whole box strictly inside a slab of fixed physical width depending on $a$. In particular no speed of physical volume growth and no speed for the vanishing mean loss are imposed.

## 2. One subspace for both translates

Write $\varphi_i$, $i=1,2$, for the two smooth continuum two-form profiles with the placement shifts, one color at a time. For each take
$$
 \chi_i(x)=\int\frac{\varphi_i(y)}{4\pi^2|x-y|^2}\,dy .
$$
The kernel is the Green function of $-\Delta$ by integration of its outward derivative on spheres. Thus $dd^*\chi_i$ is the Maxwell projection of $\varphi_i$ by its Fourier multiplier. Use one smooth cutoff $\psi(x/a)$, one through radius $a/3$ and zero beyond $a/2$ in Euclidean norm. Its support fits inside the maximum-norm box. In EX197 §4 take the span of the curls $dd^*(\psi(\cdot/a)\chi_i)$ for both profiles in all three colors. At radii $r\ge a/3$ derivatives of order $h=0,1,2$ of $\chi_i$ are $O_f(r^{-2-h})$. The same derivatives of $\chi_1-\chi_2$ are $O_f(r^{-3-h})$ by the mean value theorem for a unit translation. The squared second-norm errors for the two curls are therefore at most
$$
     C_f\int_{a/3}^\infty r^3r^{-8}\,dr=O_f(a^{-4}),
$$
and for their difference $O_f(a^{-6})$ by replacing $r^{-8}$ by $r^{-10}$. Derivatives on the cutoff have the same orders on its annulus. Use the **common** finite span also in the sampled coexact variations and projection $P$ of EX197. This retains the stronger error on subtraction. Each fixed $a$ uses an independent basis of that span, with no claim of uniform conditioning of its Gram matrix in $a$.

After the exact-coordinate comparison EX197 (6)–(7), the new standard Gaussian has independent $Pg$ and $y$. Replace $Z_i(Q_0g)$ by $r_i=Z_i(y)$ in each cell. This costs $o(1)$ per cell uniformly on the good set by the operator bound of EX197 §3 and $|\delta|=o(1)$. The masks remain unchanged. For the Gaussian second norms in one cell, by (5) there and the common subspace,
$$
   \|r_i\|_2\le C_f a^{-2}+o(1),\qquad
   \|r_1-r_2\|_2\le C_f a^{-3}+o(1).                                \tag{2}
$$
For the stationary comparison these errors vanish in the order of [HC197 §5](hidden197.md), cutoff first at fixed auxiliary spatial width then that width to infinity. Indeed each projected coefficient converges in that order by the compactly supported Gram comparison of SE197. Errors due to endpoint rotations or discrete shifts are taken to zero **before** comparing powers of $a$. The aligned color rotations in this calculation use the near-identity patch gauges in EX197, permitted by radial invariance.

Let $C_i$ denote the covariance of $Z_i(Pg)$. The total covariance of each $Z_i$ tends to $vI_3$ by translation of the same profile. Hence
$$
 \|C_i-vI_3\|\le C_f a^{-4}+o(1),\qquad
 \|C_1-C_2\|\le C_f a^{-5}+o(1).
$$
For the second bound subtract the two residual covariances and apply Cauchy with (2). Given $y$ the local radial Gaussian average is
$$
    H_C(r)=\det(I+C)^{-1/2}\exp[-r^t(I+C)^{-1}r/2].
$$
This follows by Gaussian integration in a diagonal basis, including zero eigenvalues. The covariance derivative is uniformly bounded on the bounded positive cone here, and $|\nabla_r H_C(r)|\le |r|$. For the conditional mean $q(y)$ of the **Gaussian replacement** of $X_m$, subtraction gives
$$
 \begin{aligned}
 |q(y)|&\le C_f(a^{-4}+|r_1|^2)+o(1) &&(U_m),\\
 |q(y)|&\le C_f(a^{-5}+(|r_1|+|r_2|)|r_1-r_2|)+o(1) &&(F_m).
 \end{aligned}
$$
By Gaussian fourth moments $E q(y)^2\le C_f a^{-2p}+o(1)$. Each $q$ is also uniformly bounded and globally Lipschitz in its own residual coordinates by the radial formula. These constants depend on the profile only.

## 3. Paying for the conditional observation

Use the actual mask $B=E[X_m\mid\mathcal E_a]$, $|B|\le1$, a boundary function by EX197 §2. The real local insertion
$$
                   A=B X_m-B^2/2
$$
has expectation $\|B\|_2^2/2$ both in the unweighted law and with any exterior row weight, using the norm under that law. Conditional on $y$ in the comparison Gaussian, the $k$ terms from $Pg$ are independent across cells. Their conditional means satisfy $B_i q_i-B_i^2/2\le q_i^2/2$. The penalty is unaltered by (6) of EX197. Thus for any fixed $c_0>0$ and $t>0$ the Gaussian log moment of the total replacement at $c_0t$ is at most
$$
             C_{f,c_0} k(t a^{-2p}+t^2)+kt\,o(1).                 \tag{3}
$$
Indeed the centered bounded terms cost $O(k t^2)$ by the bounded-variable moment bound. The sum of the squared averages has Lipschitz constant at most $C_f\sqrt k$ as a function of $y$ by the collective operator bound, and its Gaussian mean was just estimated. Use Gaussian concentration once. No independence is assumed between the boundary functions. Constants in front of $a^{-2p}$ are independent of $a$ because all cell maps use the same bounded test norms and disjoint cells.

Apply EX197 (7) and Cauchy against the chart density, increasing $c_0$ by fixed factors in (3). For $k>1$ use (2) there on $A$ at $t=J^2/k$, $J=\log\beta$. Divide by $k t$ and take the limit. The $O(J)$ pressure term, the dropped tails and the quadratic term disappear. For $k=1$ the first-norm comparison of EX197 §5 applies directly to this bounded insertion, and $E[B q-B^2/2]\le E q^2/2$. This proves the rectangle upper.

For stationary weights use SE197 §1's compact comparison with $K=2\lceil J^4\rceil$ consecutive time cells, at fixed $0<t\le1$. The same estimate (3) holds with $k=K$ and the compact error order of §2. The additional constant-link error in the insertion costs at most $C_{a,f} Kt Tm^2/\sqrt V$ with $V=K\ell D^3$ and $T$ the scaled background curvature. Absorb this as in HC197 §4 by $T^2/8+C_{a,f}' Kt^2(m/D)^3$, adjusting the first fraction down for Cauchy. The second term per cell tends to zero when $D/m$ tends to infinity after the cutoff. The first term is integrated against the actual angular tail. The time heat cost is $o(K)$ at each fixed compact width. This yields for the log singular norm $x_s$ for this insertion, by HC197 (7),
$$
       \limsup_m x_s(t/8)\le C_f(t a^{-2p}+t^2).
$$
Jensen on the endpoint product as in SE197 gives $\limsup_m\sup_v E_v A\le C_f(a^{-2p}+t)$ since the loss over the enclosing slab vanishes for fixed $a$. Send $t\downarrow0$. This proves the stationary upper as well. In particular SE197 (3) has upper $C_f a^{-p}$ for these two words after the cutoff limit.

## 4. Sharpness at the actual reflection rows

Keep $a$ fixed. In the thermal case take the row at $\lceil2am\rceil$ steps beyond the final face and the opposite row. Both are in $\mathcal E_a$ eventually. By the two equal conditional arms,
$$
 \|E[X_m\mid\mathcal E_a]\|_2^2
       \ge B_{X_m}(2\lceil2am\rceil).
$$
On the stationary cylinder the single future row suffices, by the stationary Markov property and reversibility. The limits of the right sides are the radial return and the second difference in MW197 §2, by EX197 (1) and HC197 (6) at $\eta=0$. As $a\to\infty$ these have positive leading coefficients times $(4a)^{-8}$ and $(4a)^{-10}$. Hence (1). No uniformity in a moving aspect or continuation of a power law to an interacting trajectory is inferred.

## 5. Sharpness for every slow row and a late-wait test

In fact on the stationary cylinders the squared prediction norm from the **single** future row at the cut used in §4 converges uniformly over all the slow weights to that same limiting return at $4a$. Denote its index measured from the weighting row by $d=O_a(m)$. Move the density to $|v(X_d)|^2$. By [SE197 §2](slow197.md) the first-norm cost is at most $2\sqrt{2\lceil d/\lceil m\rceil\rceil\eta_m}=o(1)$ at fixed $a$. This changes the squared norm of the conditional mean given that row by at most three times this cost, using the supremum of the expectations of $2B X_m-B^2$ over real row masks $|B|\le1$. In the moved law the arms given the cut row are unchanged and conditionally independent under reversal, so the squared norm equals the moved expectation of $X_m\theta_d X_m$ for reflection $\theta_d$ through that row. Move the density back at cost $o(1)$. HC197 on this fixed product, enlarging the slab through the reflected patch, gives the asserted uniform convergence and hence the lower for the larger exterior.

There is also a bounded **local** exterior witness for the lower even with the weights $|v(X_0)|^2$. Fix large $a$ and take the radial reading $Y_{m,a}$ for the magnetic profile
$$
 \phi_a(y)=a^{-2}\phi((y-\kappa a e_4)/a)
$$
in its translated dilated box, where $\kappa$ is a sufficiently large fixed positive number and the origin is in the initial placement. Use coordinates increasing forward in time here. The box is wholly exterior and fits eventually, since $a$ is fixed before taking the lattice limits. Its variance parameter equals that of the undilated smear by scaling. For any row weights in §1, [HC197 §§1,5](hidden197.md) gives convergence of $E_v X_m Y_{m,a}$ to the corresponding Maxwell expectation, uniformly over the stated unit vectors. Indeed the longer slab including the witness has width $O_{a,\kappa}(m)$ and the one-unit loss tends to zero. One may anchor the slab at the same row as before. The reading and witness need no coupling between their chosen gauge frames. Their separate radial invariance is essential.

Let $K(z)=-(\partial_1^2+\partial_2^2)(4\pi^2|z|^2)^{-1}$ off zero, homogeneous of degree $-4$. Let $\phi_1$ be the actual undilated forward-coordinate profile and $\phi_2$ its translate one unit into the past, and write $M_\phi=\int\phi$. Both integrals equal $M_\phi>0$. With $h(\kappa)=\int\phi(y)K(\kappa e_4+y)\,dy$ the one-color covariances are
$$
 c_i=a^{-2}\iint\phi_i(x)\phi(y)K(\kappa e_4+y-x/a)\,dx\,dy,\qquad
 c_1=a^{-2}M_\phi h(\kappa)+O(a^{-3}),\quad
 c_2-c_1=a^{-3}M_\phi h'(\kappa)+O(a^{-4}).
$$
The Taylor remainders are uniform on the fixed supports. Since $K(e_4)=1/\pi^2$, expansion at large $\kappa$ gives $h(\kappa)\sim M_\phi/(\pi^2\kappa^4)$ and $h'(\kappa)\sim-4M_\phi/(\pi^2\kappa^5)$. Fix $\kappa$ with both nonzero. For the radial pair the joint mean is $[(1+v)^2-c_i^2]^{-3/2}$. Subtract the product of the means for $U_m$ or take half the difference for $F_m$. The leading terms have orders $a^{-4}$ and $a^{-5}$ with nonzero coefficients by the displayed expansions. As $|Y_{m,a}|\le1$, conditional Cauchy proves the claimed lower uniformly even in the weighted laws. This step tests a normalized observable at the scale of the disclosed region, always **after** taking the lattice limit at each fixed region size.

Finally use the stationary conditional row vector $w_m$ of $F_m$ at its final face, averaging its past given that row. It is exactly orthogonal to constants by translation invariance. Write $b_m(n)=\langle w_m,R_s^n w_m\rangle$. Reversibility identifies it with the reflected return. For any nonnegative integer waits $n_m/m\to\infty$ and any positive increment $h_m/m\to h>0$,
$$
     \frac{\|R_s^{n_m+h_m}w_m\|^2}{\|R_s^{n_m}w_m\|^2}
         =\frac{b_m(2n_m+2h_m)}{b_m(2n_m)}\longrightarrow1 .        \tag{4}
$$
At every sufficiently large fixed physical lag $t$ the return converges by HC197 (6) to the strictly positive power tail in MW197 (3). In particular the spectral measure has positive mass on positive transfer eigenvalues at sufficiently fine cutoff, so the denominator is nonzero even at these waits. Log convexity bounds (4) below by the ratio starting at $\lfloor mt\rfloor$ instead. Its limit is $b(t+2h)/b(t)$, tending to one as $t\to\infty$. The upper is one by contraction. The proof still works with a numerator increment of $\lceil m\rceil$ in the return itself. Thus these normalized survivors belong to the class of §1 for some vanishing loss bound, even when their original norm after waiting is extremely small. Their local prediction has the same sharp orders. No identification of the low subspace with a multiplet of vacua follows.

**Decision.** A vanishing predictor, even with the sharper power obtained under full disclosure, still permits a massless signal on the normalized Wilson law. At the intended scaling a uniform exponential estimate on the entire relevant family would be discriminating. A power improvement limited to time differences of individual readings is insufficient. [Finite tests](sharp197.py) examine the loss from separating the two subspaces and the conditional penalty. The first finite radial check used an incorrect remainder bound $4/a$ for the scaled toy difference. Expansion of $(1+1/(5a))^{-8}$ gives the correction $-27/(5a)$. The revised test subtracts that term and checks the smaller second-order remainder. The leading power and proof are unchanged. Same-lineage work only.
