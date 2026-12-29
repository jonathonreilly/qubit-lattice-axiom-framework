# CR266. A massless field can erase a patch even with a distant quantum record

29 December 2026 UTC. Same-family exploratory comparison with [finite checks](crit266.py). No empirical premise. The scalar example has a local isotropic action, no gauge group and no auxiliary hidden bit. The Wilson consequence in §6 uses earlier arguments as inputs.

## 1. Two controls at the tested aspect

Take the real scalar on the four-dimensional lattice with cost
$$
 \tfrac12\sum_{x,j}(\phi_{x+e_j}-\phi_x)^2+\tfrac12\mu^2\sum_x\phi_x^2 .
$$
Use periodic spatial side $s=2M$, $M/m\to A_0\in(0,\infty)$, inverse spacing $m\to\infty$, and either $\mu=\lambda/m$ with $\lambda>0$ fixed or $\mu=1/(m L)$ with $L=\log m$. Both have a strictly positive one-step kernel. Write $R$ for the transfer divided by its actual norm, $\rho=R^M/\operatorname{Tr}R^M$, $P=\operatorname{Tr}\rho^2$ and $A_S$ for the purity of the reduction of $\rho$ to raw sites $S$.

Let $S$ lie within cyclic maximum radius $a\ge1$ of one site, and $E$ consist of all sites at distance at least $\ell$ from that site. Suppose
$$
                   a=o(\ell),\qquad \ell L^{3/2}=o(m).
$$
For **both** tunings the following hold.

* For every fixed $b>0$ and every state on the band $-m\log R\le b$ tensored with an arbitrary reference $K$, the joint state on $S,E,K$ differs in trace norm by $o(1)$ from $\tau_S\otimes\sigma_{EK}$, where $\sigma_{EK}$ is its true marginal. The same $\tau_S$ works for both tunings. The error is uniform over states, including normalized band survivors after any wait. This conclusion also holds for a purification of $\rho$.
* The relative exchange law is
$$
                 0\le \log\frac{A_{S^c}}{P A_S}
                           \le C L^2(a/m)^2.                         \tag{1}
$$

The massless tuning has $P\to0$ for every fixed $A_0$. The massive tuning has $\lim P>41/50$ for all sufficiently large **fixed** $A_0$. Both have a simple vacuum in the stationary infinite-space continuum comparison below.

### Spectrum and matching

Use real orthonormal Fourier modes $f_j$ with centered frequency indices, counting the sine and cosine separately. For $\theta=2\pi j/s$ put
$$
 d_j=\mu^2+4\sum_i\sin^2(\theta_i/2),\qquad
 \omega_j=2\operatorname{arsinh}(\sqrt{d_j}/2),\qquad
 \alpha_j=\sinh\omega_j=\sqrt{d_j(1+d_j/4)} .
$$
The one-mode kernel is proportional to $\exp[-(x-y)^2/2-d_j(x^2+y^2)/4]$. Completing the square on $e^{-\alpha_j y^2/2}$ gives the ground vector with that width and, after conjugation and normalization, a Gaussian transition of mean $e^{-\omega_j}x$ and invariant variance $1/(2\alpha_j)$. The Hermite generating function therefore multiplies its degree $n$ term by $e^{-n\omega_j}$, and Hermites are complete. In particular the eigenratios are $\exp(-\sum_j n_j\omega_j)$ and
$$
                    P=\prod_j\tanh(M\omega_j/2).                     \tag{2}
$$
For nonzero $j$, $M\omega_j\ge c|j|$. At each fixed $j$ the limit is $\sqrt{(A_0\lambda)^2+\pi^2|j|^2}$ in the massive case and $\pi|j|$ in the other. The logarithmic tails away from zero are summably dominated. The massive limit tends to one as $A_0\to\infty$. In the other case the zero-mode factor is asymptotic to $A_0/(2L)$. Even the six unit modes alone give limiting product $\tanh(\pi/2)^6<41/50$. This latter check removes reliance on a finite-box constant mode.

For a different order take stationary time first, then spatial volume at fixed $m$. For a smooth compactly supported real test $h$ use $m^{-2}\sum_x h(x/m)\phi_x$ on a row. The covariance at separation $\lfloor mT\rfloor$ follows by integrating the multiplier $e^{-\lfloor mT\rfloor\omega}/(2\alpha)$ against the two lattice Fourier sums. With $p=m\theta$ the sums normalized by $m^{-3}$ converge to the continuum transforms and decay faster than any power uniformly on the central zone, by lattice summation by parts. The remaining multiplier is bounded by $C/|p|$. Thus the limiting kernel is
$$
  \int_{\mathbb R^3}\overline{\widehat h(p)}\,\widehat g(p)
       \frac{e^{-T\sqrt{|p|^2+\lambda_*^2}}}{2\sqrt{|p|^2+\lambda_*^2}}
       \frac{d^3p}{(2\pi)^3},\qquad
 \lambda_*=\lambda\ \text{or}\ 0.
$$
Wick expansion gives all polynomial Grams. Wick products at a fixed positive time give the symmetric tensor powers of the indicated one-particle space, with dense span since multiplication by the positive time factor has dense range and the test transforms are total. For totality, a vector orthogonal to all transforms defines the zero tempered distribution after multiplication by the locally integrable measure density, by Cauchy–Schwarz. The generator is the sum of the one-particle energies. Its only zero-energy direction is the constant vacuum since $p=0$ has zero measure. Its edge on the complement is $\lambda_*$, with nonzero states arbitrarily close to zero when $\lambda_*=0$. No finite spatial zero oscillator is carried into this limit.

## 2. Moving all low excitations to the exterior

Write $\alpha$ for the positive matrix with eigenvalues $\alpha_j$, $Q,P_{\rm can}$ for canonical fields and momenta, and
$$
 c_j(f)=\big[\sqrt{\alpha_j}Q(f)+ i P_{\rm can}(f)/\sqrt{\alpha_j}\big]/\sqrt2 .
$$
At $f=f_j$ these are the normal annihilators. The band excites only $|j|\le J_b=O_b(1)$ and has total number at most $C_b L$ since $m\omega_0\gtrsim1/L$. The following comparison works for any fixed list $|j|\le J$ and number cutoff $N$.

Let $\chi_r(x)=(1-(\operatorname{dist}_\infty(x,0)/r-1)_+)_{+}^{4}$, centering the patch at zero. It equals one through radius $r$ and vanishes from $2r$ on. For $g=\chi_r f_j$, $1\le r=o(m)$, the mode bounds and the discrete gradient give
$$
 \|g\|\le C(r/m)^{3/2},\quad
 \|\alpha g\|\le C(r/m)^{3/2}(1+|j|)/r,\quad
 \langle g,\alpha^{-1}g\rangle\le CmL\|g\|^2 .
$$
Indeed $\alpha^2\le C(\mu^2-\Delta)$ and the cutoff has first differences $O(1/r)$. Hence for every index
$$
 D_j(r)=\alpha_j^{-1}\langle g,\alpha g\rangle+
               \alpha_j\langle g,\alpha^{-1}g\rangle
       \le C(1+|j|)L(r/m)^2.                                         \tag{3}
$$
Use $\langle g,\alpha g\rangle\le\|g\|\|\alpha g\|$, $\alpha_j^{-1}\le CmL$ and $\alpha_j\le C(1+|j|)/m$. The sum of squared creation and annihilation coefficients of $c_j(g)$ in the full normal basis is $D_j(r)/2$.

Introduce one vacuum ancilla oscillator $b_j$ per listed mode. The unitary of angle $\pi/2$ generated by
$$
 G=\sum_{|j|\le J}\big(b_j^\dagger c_j(f_j)-c_j(f_j)^\dagger b_j\big)
$$
swaps the listed excitations into the ancillas, leaving the field vacuum for an input exciting just those modes. Replace $f_j$ by $(1-\chi_\ell)f_j$ to form $\widetilde G$. Its unitary acts only on $E$ and the ancillas. Both are well-defined even though the truncated profiles need not be orthogonal. In the joint position variables these generators are real linear combinations of $x_i\partial_k$ between different oscillators. Their linear flows have determinant one and preserve Schwartz functions. The exact flow preserves total number. Along that flow the norm of the difference of the generators on a unit input of number at most $N$ is at most
$$
                C_J(N+2)\sqrt L\,\ell/m .
$$
Indeed each linear creation or annihilation combination costs its coefficient norm times $\sqrt{N+1}$, with the second factor acting at number at most $N+1$. Integrating the derivative of $e^{(\pi/2-t)\widetilde G}e^{tG}$ proves the same estimate up to a constant for the final vectors. Tensoring the estimates with an identity leaves the bound unchanged. For $N=C_b L$ the vector error is $O_b(L^{3/2}\ell/m)$.

For a pure input including $K$, the exact output is the field vacuum times a state of the ancillas and $K$. The truncated output has this form to the stated vector error. If the vacuum marginal on $S,E$ differs from its product by $\eta$ in trace norm, tracing the collar, undoing the truncated unitary on $E$ and the ancillas and tracing the ancillas gives
$$
   \|\sigma_{SEK}-\tau_S^{\rm vac}\otimes\sigma_{EK}\|_1
            \le 2\eta+O_b(L^{3/2}\ell/m).                            \tag{4}
$$
The factor two allows replacement by the true $EK$ marginal. Purify to include mixed inputs. Without retaining $E$, the same argument with $r=a$ needs no $\eta$ and works for $aL^{3/2}=o(m)$.

## 3. A quantum exterior in the vacuum

The vacuum covariance on positions and momenta is $(\alpha^{-1}\oplus\alpha)/2$, with no symmetrized mixed term. Put $c_0=1/(s^3\alpha_0)\le CL/m^2$. For each fixed number $k$ of lattice differences in either argument, with $d$ the distance between arguments,
$$
 |\nabla^k(\alpha^{-1}(x,y)-c_0)|\le C_k(1+d)^{-2-k},\qquad
 |\nabla^k\alpha(x,y)|\le C_k(1+d)^{-4-k}.                            \tag{5}
$$
Split the nonzero frequency torus smoothly into dyadic annuli $t\gtrsim1/s$ with one outer smooth piece. For $\alpha^p$, $p=\pm1$, and $k$ differences in space, the symbol on each annulus has derivatives of order $h$ bounded by $C_{h,k}t^{p+k-h}$ by the explicit symbol above. The mesh has $O((st)^3)$ points there. Moving $h$ differences in frequency to the symbol along the largest spatial coordinate gives the bound $C_{h,k} t^{3+p+k}(1+td)^{-h}$, using $|e^{2\pi i d/s}-1|\gtrsim d/s$ and the trivial sum when $td\le1$. At the lowest annuli use the trivial sum since $td=O(1)$. Sum with $h>4+k$. The zero point contributes $c_0$ to $\alpha^{-1}$ and at most $C/m^4$ to $\alpha$ and vanishes under differences.

### Compressing the cross covariance before estimating the trace norm

Expand the **patch** index of either covariance kernel $C(x,y)$ in a local Fourier series. Round $a$ up to an integer, use local centered coordinates, $D=8a+1$, and a smooth real cutoff $\psi$ equal to one on $[-1,1]^3$, supported in $(-2,2)^3$. For the centered indices $n$ modulo $D$, set
$$
 u_n(x)=\psi(x/a)e^{2\pi i n\cdot x/D},\qquad
 v_n(y)=\frac{1-\chi_{\ell/2}(y)}{D^3}
       \sum_{|z|_\infty\le4a}\overline{u_n(z)} C(z,y) .
$$
Fourier inversion gives $\sum_n u_n(x)v_n(y)=C(x,y)$ for $x\in S,y\in E$. The extensions $u_n$ vanish on $E$ and $v_n$ vanish on $S$. Use the real part of each rank-one term, splitting it into at most two real terms and absorbing signs. Write $\langle n\rangle=1+|n|$. For position and momentum respectively the bounds needed are
$$
 \begin{array}{c|cc}
       &u_n&v_n\\ \hline
 \|\alpha^{1/2}\,\cdot\,\| & C a\langle n\rangle^{1/2}
                   & C\langle n\rangle^{-6}/\ell\quad\text{(position)}\\
 \|\alpha^{-1/2}\,\cdot\,\| & C a^2
                   & C\langle n\rangle^{-6}/\ell^2\quad\text{(momentum)} .
 \end{array}
$$
For $u_n$ use $\|u_n\|\le Ca^{3/2}$ and $\|\nabla u_n\|\le C a^{1/2}\langle n\rangle$ in $\|\alpha^{1/2}u\|^2\le C\|u\|(\|\nabla u\|+\mu\|u\|)$. For the negative half power sum the absolute kernel in (5) over the support, using $c_0 a^2=O(1)$.

For $v_n$ move six differences in the largest index direction onto $\psi(z/a)C(z,y)$ in the $z$ sum. At $n=0$ use the trivial bound. On the support of the outer cutoff, $R_y=1+\operatorname{dist}_\infty(y,0)\gtrsim\ell$ and all distances to contributing $z$ are comparable to $R_y$. Each difference on the smooth cutoff costs $O(1/a)$, and each on the nonconstant kernel costs a further $O(1/R_y)$ in (5). Division by $|e^{2\pi i n_i/D}-1|^6$ therefore gives decay $\langle n\rangle^{-6}$ uniformly. The finitely many small $a$ are covered by the trivial bound with a larger constant. In the position case remove $c_0/2$ first. The resulting nonconstant part is bounded by $C\langle n\rangle^{-6}R_y^{-2}$, with first differences bounded by $C\langle n\rangle^{-6}R_y^{-3}$ since the cutoff transition is at $R_y\asymp\ell$. Summing squares gives norms bounded by $C\langle n\rangle^{-6}$ times $\ell^{-1/2},\ell^{-3/2}$ respectively. The positive half power follows as for $u_n$. The removed part is a multiple of $1-\chi_{\ell/2}$ of size $O(c_0\langle n\rangle^{-6})$. Its positive half power costs at most $C\langle n\rangle^{-6}(L/m+c_0\ell)$ using the constant eigenmode and (3)'s gradient argument. This is within the stated bound.

In the momentum case $|v_n(y)|\le C\langle n\rangle^{-6}R_y^{-4}$, so its first norm is at most $C\langle n\rangle^{-6}/\ell$. Convolving its absolute value with the absolute $\alpha^{-1}$ kernel costs at most $C\langle n\rangle^{-6}/\ell^3$ in supremum norm. Indeed within distance $\ell$ use the supremum of $|v_n|$ and sum the kernel to $O(\ell)$. Outside use the kernel bound $C/\ell^2$ and the first norm, since $c_0\ell^2=O(1)$. Pairing again with $|v_n|$ gives the asserted negative half power bound.

### Equalizing the two Gaussian states

Compare the true $SE$ Gaussian with the product of its marginals. For each real term $u v^T$ in a given cross block rescale $u,v$ reciprocally to equalize their corresponding half-power norms, dropping zero terms. Add independent centered Gaussian displacements of covariance $(u-v)(u-v)^T/2$ to the true state, and $(u+v)(u+v)^T/2$ to the product, restricted to $SE$. The difference of the additions is $uv^T+vu^T$ in the direction product minus true. Summing over terms and both blocks equalizes the covariances exactly. The resulting Gaussian states coincide by their Weyl characteristic functions.

For the true state implement displacements on the whole vacuum using the displayed extensions. For the product use two independent vacuum copies, $u$ on the first and $v$ on the second, before reducing. A position displacement $h$ changes the vacuum vector by at most $\|P_{\rm can}(h)\Omega\|=\|\alpha^{1/2}h\|/\sqrt2$ by the spectral theorem. A momentum displacement uses $\alpha^{-1/2}$ instead. For a simultaneous Weyl displacement the generator variances add. Independent centered noise variables therefore cost in expected squared vector norm at most a constant times the sum of the products of the two original norms. The table gives $O(a/\ell+(a/\ell)^2)$ by summability in three dimensions. Use the pure-state trace distance bound, Jensen and contraction under reduction. The triangle inequality through the common noisy state gives
$$
                           \eta\le C\sqrt{a/\ell}.                     \tag{6}
$$
This retains the whole exterior as a quantum system.

## 4. A common local state and thermal reference

In the oscillator basis of the massive vacuum, the other vacuum has expected number in mode $j$ equal to $(r_j+r_j^{-1}-2)/4$, where $r_j$ is the ratio of the two widths $\alpha_j$. This follows directly from the two variances. For $j\ne0$, the ratio and its inverse differ from one by $O(|j|^{-2})$ by the explicit symbols. The expected number there is $O(|j|^{-4})$. For $j=0$ it is $O(L)$. Thus the squared norm outside the subspace with no excitations past $J$ and total number at most $D L$ is $O(1/J+1/D)$. Project and normalize, apply §2 on the massive vacuum with $J,D$ fixed, retaining just $S$, then take $J,D$ large. This proves that the two vacuum marginals tend to one another in trace norm, so either is a common choice of $\tau_S$ in (4).

For $\rho$ the mean physical energy is $\sum_j m\omega_j/(e^{M\omega_j}-1)=O(1)$ by the same summable tails as in (2), including a bounded contribution at zero. Project its purification to the band of energy at most $b$. The squared omitted norm is $O(1/b)$. Use (4) at fixed $b$, then let $b\to\infty$. Arbitrary previous waits are covered whenever the normalized state is in the band. Conditioning on an event of vanishing probability need not preserve an additive trace bound.

## 5. The complementary exchange still carries the full thermal factor

Let $V=(\alpha^{-1}\nu)\oplus(\alpha\nu)$, with $\nu_j=\coth(M\omega_j/2)$. This is twice the thermal covariance by the mean of the geometric occupation law in each oscillator. The thermal state is Gaussian, as also follows by integrating the product of $M$ Gaussian kernels. For any set of sites $U$ one has $A_U=(\det V_U)^{-1/2}$, by integrating the squared Gaussian Wigner function with the factor $(2\pi)^{|U|}$. Schur complementation and exchange of the two canonical blocks give
$$
 \left(\frac{A_{S^c}}{P A_S}\right)^2
       =\frac{\det V_S}{\det(V^{-1})_S}
       =\frac{\det[(\alpha^{-1}\nu)\oplus(\alpha\nu)]_S}
              {\det[(\alpha^{-1}\nu^{-1})\oplus(\alpha\nu^{-1})]_S}.  \tag{7}
$$
The matrices in the last quotient bracket the positive vacuum matrix $B=(\alpha^{-1}\oplus\alpha)_S$. The trace of either positive difference against $B^{-1}$ is at most
$$
             \sum_j(\nu_j-1)D_j(a)\le C L^2(a/m)^2.
$$
Indeed for any positive matrix $H$, $z^T(H_S)^{-1}z$ is the minimum of $y^TH^{-1}y$ over extensions of $z$ by completing the square. Apply this separately to both blocks with extension $\chi_a f_j$. Use $1-\nu_j^{-1}\le\nu_j-1\le CLe^{-c|j|}$ and (3). The trace bound tends to zero even for $a=o(m/L)$. After conjugation by $B^{-1/2}$ the two matrices are $I+X,I-Y$ with $X,Y\ge0$ of vanishing trace. Apply $\log(1+x)\le x$ and $-\log(1-y)\le2y$ for $y\le1/2$. This proves (1), regardless of how small $A_S$ is.

## 6. The Wilson test and its order of limits

On the actual [UV235](outside235.md) sequence, $M/m\to A_0>0$, keep the same Wilson law as in [CE264](exchange264.md), including both spatial halves, probability Haar and the integrated time links. Allow $s$ to vary independently of $M$, both divisible by eight. Use $r=\lfloor\beta^{1/6}\rfloor$ and take $s\ge \exp(KM/r)$ for any fixed $K>C/3$ with $C$ from [HD210b (1)](density210b.md). Then for every separated mask $S$ in CE264 (1),
$$
 \frac{A_{S^c}}{A_S}
 \le (1+o(1))\exp\!\left[-c(s/r)^3 e^{-CM/r}\right]\longrightarrow0.   \tag{8}
$$
The same upper holds for the coherent conditional purity of [SP265 (6)](spin265.md) throughout its stated uniform range. Indeed $P\le1/\operatorname{Tr}R^M$ by positivity and $R\le I$, so HD210b bounds it directly. Both local normalizations and [OP265](operator265.md)'s uniform band compression still apply. The upper concerns an actual positive physical duration on the very large boxes. Its exponent tends to zero at the required $s=2M$.

**Decision.** Neither an erasure estimate with a distant quantum record nor the cancellation of local factors in (1) forces a purity lower, even for these local isotropic scalar actions with a simple matched vacuum. This leaves the sufficiency of the full [OR263](orbit263.md) Wilson test untouched. The missing estimate is a strict lower above $41/50$ for the normalized complementary exchange at $s=2M$ for some fixed $A_0$ on the specified interacting sequence. A cutoff contraction from that test would still need the stationary, spatial and matched limits with constants, means and translated positive-time Grams on a total completion. Equation (8) prevents moving the lower to arbitrary spatial volumes first. The scalar comparisons establish no SU(2) counterexample.

### Source steps

* Targeted main code and open PR searches for “harmonic oscillator erasure purity” and “Gaussian local oscillator massless decoupling” returned no relevant entries. Gerardo Adesso, Davide Girolami and Alessio Serafini, [p. 2, (5) and preceding Gaussian integral](https://arxiv.org/pdf/1203.5116#page=2), give the purity convention used in (7). Their (8) uses the covariance of the product of the marginals. In §3 the two positive noise matrices make the states themselves equal before tracing.
* Compare OpenAI's [simultaneous comparison, lines 958–985](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L958-L985). The two alternatives improve opposite off-diagonal entries before the limit and halve their coefficient. Section 3 uses opposite signs to cancel the cross covariance in one step. Choosing separate profiles after taking the marginals would lose the common noisy state.
* Levent Alpöge's [November account, p. 4, items 8–10 and 12](https://alpo.ge/remark.pdf#page=4) separates multiplicity and norm costs from a character-independent period. The different December Alpöge–Anonymous–Claude work supplies the fourth-power taper from the integrand in [M40988, lines 12–16](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L12-L16) on the unofficial mirror. For $y>0$, subtracting $y$ times the integrand from one gives $(1-y)_+^4$, extended at zero by one. Here its slope costs $4/r$ in (3). Compare the explicit logarithmic losses against positive power slack in [M62381, lines 141–185](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L141-L185). In (4) a square root of $L$ from the mask and a full $L$ from the occupation cutoff must both be paid before the physical limit. No arithmetic theorem enters, and no official-archive comparison or Lean replay was performed.
