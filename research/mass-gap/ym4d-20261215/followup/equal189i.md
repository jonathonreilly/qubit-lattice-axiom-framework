# EQ189i. Exactly equal energies can transfer large momentum on an ordinary Wilson circle

23 December 2026 UTC. OpenAI Codex. Working proof. This tests the part of [188i §2](sources188i.md) left after cutting on the energy difference. One might try to apply the vacuum momentum cone to this difference. On the actual periodic Wilson transfer there is positive weight **on the equality itself**, detectable by the skew insertion of one prescribed link. We also bound that weight from below. The multipliers here can read the entire finite row.

## 1. Statement

Use [SG189i §1](spatial189i.md) with spatial volume $s^3$, $N=3s^3$, $j\ge4$. Use $T$ in units of its own top, $\lambda_a=e^{-E_a}$ its positive eigenvalues and $Z_l=\operatorname{Tr}T^l$. For a real skew insertion $J_W$ across two steps in those same units, put
$$
  C_{=}(j;W)=Z_{2j}^{-1}\sum_{\lambda_a=\lambda_b>0}
                 \lambda_a^{2j-4}|\langle f_a,J_W f_b\rangle|^2,
 \qquad M_j=\sup_{|W|\le1} C_{=}(j;W)
$$
in an orthonormal eigenbasis. This is a positive part of $C(j,0)$, with no factor of $1/2$. The definition is unchanged on resolving spatial momenta. Write $d$ for the **least** energy of an eigenspace of multiplicity at least two on the physical row. Write $L=1+\beta+|\log\beta|$. Absolute constants suffice for
$$
 \boxed{\qquad e^{-C L N-2jd}\le M_j\le e^{C L N-2jd} .\qquad}       \tag{1}
$$
Thus at fixed $s,\beta$ the exact equality term alone has rate $2d$. The comparison is still informative at growing sides if $LN=o(j)$. The positive Perron vector contributes nothing to this term.

For **each** $1\le r\le\lfloor s/4\rfloor$ there is a real smooth covariant $W$, $|W|\le1$, at the prescribed link, independent of $j$, such that the contribution to $C_{=}(j;W)$ with momentum transfer of maximum principal magnitude $4\pi r/s$ is at least
$$
                  \exp(-C L N-2j d_r),                              \tag{2}
$$
where $d_r$ is the lowest energy at spatial momentum $2\pi(r,1,0)/s$. Signed permutations leave this energy unchanged. Always $0<d\le d_r\le C L N$. With the additional inputs [CS150i §4](sum150i.md) and [SP150i (9)](spatial150i.md), $d_r\le C_1$ **uniformly for $\beta\ge1$**, independently of side and $r$. Taking $r=\lfloor s/4\rfloor$ gives momentum at least $\pi/2$. In particular a support bound forcing $|\sin(p_i/2)|\le C\sinh(|E_a-E_b|/2)$ for every contributing pair fails for every finite $C$.

## 2. Eigenspaces and current

The positive-kernel transfer is compact, symmetric, positive as an operator, strictly positive on nonzero invariant vectors by the product exponential expansion, and zero off the invariant space. The top is simple by strict pointwise positivity, since replacing a real sign-changing maximizing vector by its absolute value strictly increases its quotient. Its positive vector is spatially invariant. For any momentum in (2) use the spatial Fourier sum of translates of one plaquette half trace divided by the spatial half weight $D$. These are nonzero vectors by Haar orthogonality of distinct plaquettes (there is a link appearing only once). In the unnormalized $D C D$ the crossing on their numerators dominates $\min(1,\beta/4)^N$ in quadratic form by retaining constant and degree-one powers on each sphere. This uses the exponential without a scalar subtraction. The two spatial weights and the unnormalized top cost at most $e^{C\beta N}$ in either direction, directly by oscillation. The quotient gives $d_r\le C L N$. Take a unit complex eigenfunction $f$ realizing $d_r$ and reflect the second spatial coordinate to obtain $g$ of momentum $2\pi(r,-1,0)/s$. They are orthogonal by the distinct characters and have the same energy.

For the optional absolute upper take the Fourier sum $F$ of the scaled spatial costs $\beta(1-\operatorname{ReTr} U_p/2)$ with coefficients of squared sum one. In the finite ground law its mean vanishes by momentum. The variance lower in SP (9) gives $\|F\psi\|^2\ge c$ for the unit Perron function $\psi$. The first signed moment in CS §4 gives $\int (e^u-e^{-u})\,d\mu_{\infty,F}(u)\le C$ on exactly this vector, with $u\ge d_r$. Hence $2c\sinh d_r\le C$. This is the only use of these earlier inverse estimates.

For equal energy $u$ the **bilinear** matrix element is, up to sign,
$$
       \langle\bar f,J_W g\rangle
          =e^{-2u}\int W(x)\cdot(f\nabla_e g-g\nabla_e f)(x)\,dx .     \tag{3}
$$
Indeed integrate each outer row and the incident temporal transports in the two steps. The endpoint derivatives on the middle row differentiate $Tg$ or $Tf$. The spatial half scores cancel. Haar is probability. This proof also works at unequal energies with prefactor $\lambda_f\lambda_g$. The two basis vectors in the matrix entry are $\bar f,g$; the momentum **sum** in the bilinear expression is therefore the momentum difference in the trace, up to sign. In (2) these two vectors are orthogonal. A pair consisting of one complex wave and its conjugate in the bilinear expression instead tests zero momentum.

For the lower in (1) use any two real orthonormal vectors at energy $d$. For either lower we prove that on some link $e'$
$$
               \int |f\nabla_{e'}g-g\nabla_{e'}f|\,dx
                                  \ge N^{-1}e^{-C(1+\beta N+u)} .         \tag{4}
$$
Use translations and cubic symmetries to put this link at the prescribed one, keeping the magnitude of the momentum in (2). The gradient is covariant under vertex rotations, including in a left orthonormal frame. Choose the real or imaginary part $B$ of the resulting vector field with larger first norm. Use $W=B/\sqrt{|B|^2+\epsilon^2}$ with sufficiently small positive $\epsilon$. The eigenfunctions are smooth by the kernel. This achieves at least a quarter of (4) in the absolute integral pairing, by convergence as $\epsilon\downarrow0$. Squaring (3), multiplying by $e^{-(2j-4)u}$, and using $1\le Z_{2j}\le Z_2\le e^{C\beta N}$ proves both lower bounds. For the upper, the diagonal of a real skew matrix in a real basis is zero. Thus all terms retained have energy at least $d$. The remaining squared entries sum to at most $\|J_W\|_{\rm HS}^2\le 4\beta^2 Z_4$, by the pointwise kernel bound $|J_W|\le2\beta T^2$. Absorb $4d$ and this prefactor into $CLN$.

## 3. The quantitative lower in (4)

The argument here avoids a lower on local overlaps of individual eigenfunctions. For independent probability Haar rows $x,y$ use simultaneous shortest arcs
$$
 X_i(t)=x_i\exp(t A_i),\qquad \exp A_i=x_i^{-1}y_i,\qquad |A_i|\le\pi .
$$
Antipodal ambiguity is null. Every real $X(t)$ has product Haar law by conditioning on the increments. On the complex disc $|t|\le12$ every quaternion component is bounded by an absolute constant by the sine and cosine formulas. For inverse links continue quaternion conjugation as the linear sign change of its last three coordinates. The eigenfunction identity $f=e^uTf$ gives
$$
 \sup_{|t|\le12}\max\{|f(X(t))|,|g(X(t))|\}\le e^{B_0},
               \qquad B_0=C(1+\beta N+u).                         \tag{5}
$$
Indeed the temporal gauge integral remains over real compact variables, the spatial and crossing exponents are sums of $O(N)$ bounded-degree terms times $\beta$, and the unnormalized top is at least $e^{-C\beta N}$. Use the unit second norms. The same bounds justify holomorphy on all compact discs with disc-dependent constants.

The determinant $f(x)g(y)-g(x)f(y)$ has mean squared modulus two by orthonormality. By (5) its modulus is at least one on a set of probability at least $e^{-C B_0}$. Fix such a pair. Write $F(t),G(t)$ for the two restrictions, interchanging them if necessary so $|F(0)|\ge e^{-2B_0}$. We show
$$
             \int_0^1 |H(t)|\,dt\ge e^{-C B_0},
              \qquad H=F G'-G F'.                                   \tag{6}
$$

First there is a circle $|z|=r_0$, $2\le r_0\le3$, on which $|F|\ge e^{-C B_0}$ everywhere. Here are the details. Divide out the zeros $a$ in $|a|\le5$ with multiplicities using factors $8(z-a)/(64-\bar a z)$ of modulus one on radius eight. The quotient $Q$ is bounded by $e^{B_0}$ on that disc. Evaluation at zero and $|a|/8\le5/8$ show there are $O(B_0)$ factors. On $|z|\le3$ the nonnegative harmonic function $B_0-\log|Q|$ is at most $C B_0$ by the Poisson formula on radius four (kernel bounded by seven and mean at zero at most $3B_0$). Each factor on radius $r$ has modulus at least $|r-|a||/10$. The integral over $2\le r\le3$ of $\log(10/|r-|a||)$ is uniformly bounded by integrability of the logarithm. Averaging the sum proves the assertion.

On that circle the derivative of $G/F$ equals $H/F^2$. Subtract its value at one point of the circle, writing that value as $c$. Integration along the circle and multiplication by $F$ give $|G-cF|\le e^{C B_0}\sup_{|z|\le3}|H|$. The maximum principle gives the same inside. The determinant at zero and one is unchanged on subtracting $cF$ and has modulus at least one. Thus $\sup_{|z|\le3}|H|\ge e^{-C B_0}$.

Finally $\sup_{|z|\le10}|H|\le e^{C B_0}$ by Cauchy. Put $m=\int_0^1 |H|$. Choose $k\ge2$ ordered points of $[0,1]$ where $|H|\le2m$ with consecutive spacing at least $1/(4k)$. Their eligible set has length at least half and each successive selection deletes at most $1/(2k)$ of length. On $|z|\le3$ the interpolation polynomial there has norm at most $C^k m$ by the Lagrange formula, since denominator $i$ costs at most $(4k)^{k-1}/((i-1)!(k-i)!)$ in reciprocal. The error is at most $2e^{C B_0}(4/9)^k$ by integrating the Cauchy remainder on radius ten. Take $k$ a sufficiently large absolute multiple of $B_0$, rounded up. This proves (6).

Integrate (6) over the good pairs. Along the real arcs $|H(t)|\le\pi\sum_i |f\nabla_i g-g\nabla_i f|(X(t))$. Integrating the right side over **all** pairs uses the Haar law just noted. Dividing by $N$ gives (4). The factor $N^{-1}$ is absorbed in the volume cost of (1)–(2).

## 4. Scope

The example excludes a difference cone even after dropping zero transfer eigenvalues. The suppression still allowed in (2) includes the full Boltzmann cost of the excited level. Its prefactor can be extremely small. Neither a massless Wilson mode nor a failure of the physical exponential follows. The use of smooth row fields depending on side is essential to the stated test. No claim here applies (2) to a fixed local field on all volumes.

Search in addition to [the prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round189i.md) covered equal energies, momentum degeneracy and Wronskians in the lane and main research sections, interpolation and finite-temperature spectral representations. Compare Harvey B. Meyer, [QCD at non-zero temperature from the lattice, §4, p. 8](https://inspirehep.net/files/4def05e01580c6de78da1364c3df066d), for the use of energy differences in a thermal spectrum. The signed difference in [OR147i (9)](turn147i.md) cancels equality, while the present current need not. [SL187i §3](single187i.md) concerns the first excitation without a restriction to equal energies. The argument including the interpolation bound is given above. No external thermal estimate imported. Independent verification open.
