# Tensor orbits and an exterior-power test on Wilson slices

The Euclidean tensor proposal leads to two distinct results. Even an exact match of several normalized tensor orbits can conceal a large change in the heat defect. A positive determinant estimate retains the physical averaging measure and gives a test for both the rank and the momentum requirement of (P1). The determinant estimate remains open under Wilson continuum tuning.

## What the tensor prices can see

In [OpenAI, Euclidean geometry in the asymptotic spectrum of tensors, introduction](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex), prices on a fixed site set come from spectral points monotone under local linear maps. Two tensors connected by invertible local maps therefore have equal prices at every placement. This argument uses only monotonicity in both directions. It also applies to the spectral points of [Christandl, Vrana and Zuiddam](https://arxiv.org/abs/1709.07851). For [tensor scaling and moment polytopes](https://arxiv.org/abs/1804.04739), tensors in the same special-linear orbit have the same orbit closure, null-cone membership, attainable normalized marginal spectra and infimum of norm over that orbit. Their actual unscaled marginals can differ. [Arithmetic tensor geometry](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex) additionally uses heights, local errors and divisibility. The obstruction below concerns the orbit data alone. It does not test a separate arithmetic certificate.

Let $K$ be a real symmetric positive definite matrix with strictly positive entries. For the finite controls take counting measure. Write $Z_j=\operatorname{Tr}K^j$,
$$
 H=Z_2^2/Z_4,\qquad D=H(1-Z_3^2/(Z_2Z_4)).
$$
Consider three tensors
$$
 K_{ij}/\sqrt{Z_2},\quad K_{ij}^2/Z_2,\quad
 C_{ijkl}=K_{ij}K_{jk}K_{kl}K_{li}/Z_4.
$$
The last two are ordinary two- and four-slice probability densities. If $K'=S K S$ with $S$ diagonal positive of determinant one, raw cycle tensors of every length change by $S^2$ on each leg. If also $Z'_2=Z_2$ and $Z'_4=Z_4$, the displayed **normalized** tensors change by determinant-one maps on each leg, $S$ on the first tensor and $S^2$ on the others. This also preserves entry support. In particular any exact spectral point applied after taking products of the displayed tensors has identical values on the two examples.

### An exact separation

Write $J$ for the all-ones matrix, let $t>0$, and use
$$
 K_z=\operatorname{diag}(\sqrt z)(I+tJ)\operatorname{diag}(\sqrt z),
 \qquad x=(1,1,t,t),\qquad y=(a,b,b,t^2/(ab^2)).
$$
The products of the coordinates agree, giving the required $S$ with entries $\sqrt{y_i/x_i}$. Solve the two trace equalities for $a,b$. Each trace of $K_z$ to a positive integer power can be computed with $\operatorname{diag}(z)(I+tJ)$ instead, so the equations are analytic at $t=0$ for $a,b>0$. At zero they are
$$
 a^2+2b^2=2,\qquad a^4+2b^4=2.
$$
At $(a,b)=(2/\sqrt3,1/\sqrt3)$ the Jacobian determinant is $16ab(b^2-a^2)\ne0$. The implicit function theorem gives exact positive solutions for all sufficiently small $t>0$. Both $H$ tend to 2. The two $Z_3$ tend to $2$ and $10/(3\sqrt3)$ respectively, so
$$
                     D_x\longrightarrow 0,\qquad D_y\longrightarrow 4/27.
$$
The normalized rank-two tails of $K^2/Z_2$ tend to $0$ and $1/6$. Thus the failure also concerns the heat-tail target when $r=2$. The example permits arbitrary small positive thresholds in (P4) with sufficiently large fixed constant.

Tensor powers amplify this separation. For $N$ independent copies the new $H$ is $H^N$ and the new $D/H$ is $1-(1-D/H)^N$, using the one-copy values on the right. At each $N$ choose $t$ sufficiently small to have $D_{x,\mathrm{new}}<\exp(-N H_{\mathrm{new}})$ and $D_{y,\mathrm{new}}/H_{\mathrm{new}}>1-(26/27)^N$. The orbits still agree, and $H_{\mathrm{new}}$ can be chosen arbitrarily close to $2^N$. A uniform estimate from these orbit data alone therefore cannot certify even the good member of every such pair. This argument makes no assertion of Wilson realizability of the two matrices.

**Exact finite control.** The script atg-cube.py takes $t=10^{-4}$, encloses $a$ in $[1.15469,1.15471]$ and $b$ in $[0.57734,0.57736]$, and writes $f=Z_{2,y}-Z_{2,x}$, $g=Z_{4,y}-Z_{4,x}$. On the left and right edges $3g-2f$ has strictly negative and positive signs respectively. On the bottom and top $8f-3g$ has strictly negative and positive signs. To see why a common zero follows, subtract this pair of functions from the argument and clip to the rectangle. Brouwer gives a fixed point. The signs exclude the boundary, so both functions vanish and hence $f=g=0$. The script checks the signs by rational interval bounds on 16 pieces per edge and encloses the two defects below $10^{-6}$ and in $(0.14,0.15)$ respectively.

### An actual Wilson limitation

One can see the action of diagonal maps directly in four dimensions. Keep **all** elementary time slices of a finite spatial torus and write the homogeneous Wilson one-step kernel as $T(X,Y)$ with temporal links integrated out and half spatial weights at either end. Multiplying the weight on every slice by any strictly positive continuous function $d(X)$ changes $T$ to $\sqrt d\,T\sqrt d$. The full density before normalization changes by multiplication by $d$ on each slice. For finite tensor discretizations the map is an invertible diagonal map per slice, even after any overall normalization. Varying just the spatial Wilson coupling is an example. For continuous configurations this is an identity of kernels with bounded invertible multiplication operators at each fixed cutoff. There is no assumption of an infinite-dimensional Strassen theorem.

Here is a gauge-invariant deformation demonstrating that the weakness is material. Set $d_\kappa=\exp(-\kappa V)$, where $V$ sums $1-\frac12\operatorname{tr}U$ over all spatial plaquettes and three generating winding loops based at one site. Its zero set is exactly the trivial gauge orbit. Flatness removes contractible holonomies, the three winding conditions remove the remaining generators, and transport from a base point then gauges every link to identity. The normalized measure $d_\kappa(X)dX/\int d_\kappa$ concentrates on this orbit by compactness and positive Haar measure of every nonempty open set. The kernel $T$ is separately gauge invariant in its two arguments. Consequently for each fixed integer $j\ge2$,
$$
 \frac{\operatorname{Tr}(\sqrt{d_\kappa}\,T\sqrt{d_\kappa})^j}
 {(\int d_\kappa)^j}\longrightarrow T(\mathbf1,\mathbf1)^j .
$$
This follows by integrating the continuous cyclic product against the independent normalized measures. Thus $H\to1$ and $D\to0$ at lengths $2m,3m,4m$. At $\kappa=0$ and positive temporal coupling both $H>1$ and $D>0$. Indeed the temporal product convolution has strictly positive Fourier multipliers on each finite spin, as in cube.md. On the gauge-invariant subspace it has rank at least two, witnessed by the constant and a nonconstant plaquette character. Invertible spatial half-weights preserve rank. The strictly positive kernel has a simple top eigenvalue by the absolute-value Rayleigh argument, so at least two distinct positive eigenvalues contribute and both trace inequalities are strict.

This deformation includes winding-loop terms. It tests the inference from time-slice tensor orbits, leaving the isotropic Wilson action as a separate problem. Contracting interior slices with their **fixed** Haar functionals can change the orbit on the remaining boundary legs. Keeping those functionals is a way around the obstruction.

## A positive projected determinant test

The useful quantity is a squared volume averaged with the physical weights. This adapts the [volume sampling estimate of Deshpande, Rademacher, Vempala and Wang](https://www.theoryofcomputing.org/articles/v002a012/) to the joint rank and momentum problem. The following proof includes the projection and continuous measures.

Return to the notation of cube.md. Use the ordinary $2m$ circle and $K=T^m$, so $P(X,Y)=K(X,Y)^2/Z_2$ is the density of opposite slices. Let $\mu=P_X$ and define unit vectors in the Hilbert space of one slice by
$$
 v_x(y)=\sqrt{P(y\mid x)},\qquad
 W=\mathbb E_\mu |v_X\rangle\langle v_X|=K^2/Z_2.
$$
Fix an orthogonal projection $\Pi$, for instance the average over translations by multiples of $n/p$ in each spatial coordinate with $p\mid n$. This selects momentum zero modulo $p$. Write $u_x=\Pi v_x$, $B=\Pi W\Pi$, $b=\operatorname{Tr}B$ and $\lambda_i$ for the decreasing eigenvalues of $B$. The loss of the best rank-at-most-$r$ subspace inside the selected sector is
$$
 L_r=1-\sum_{i=1}^r\lambda_i.
$$
This bounds both $1-b$ and the ordinary rank-$r$ trace tail of $W$ by the variational principle.

For a list of vectors let $G$ denote their Gram matrix, and use independent $X_i\sim\mu$. The following scalar is a ratio of integrals of nonnegative functions.
$$
 V_r=
 \frac{\mathbb E\det G(u_{X_1},\ldots,u_{X_r},v_{X_{r+1}})}
      {\mathbb E\det G(u_{X_1},\ldots,u_{X_r})}.
$$
If the denominator vanishes use $V_r=1-b$, since $B$ then has rank less than $r$. Otherwise
$$
 \boxed{\quad V_r=1-b+(r+1)\frac{e_{r+1}(B)}{e_r(B)},\qquad
             L_r\le V_r\le(r+1)L_r .\quad}                         \tag{1}
$$
Here $e_k(B)$ is the elementary symmetric sum of the eigenvalues. The last vector in the numerator is **unprojected**. Its orthogonal component is what measures the moving weight.

**Proof.** The mean Gram determinant on $k$ projected vectors equals $k!e_k(B)$. In a finite eigenbasis this follows by Cauchy–Binet. Expand each squared minor and integrate its rows independently. The diagonal second moments leave precisely $k!$ copies of the product of the chosen eigenvalues. Increasing finite-dimensional basis projections give the same formula by convergence and the bound one from Hadamard's inequality. Decomposing the last vector into its projected and orthogonal parts splits the squared exterior norm into the fully projected determinant and the previous determinant times $\|(1-\Pi)v_{X_{r+1}}\|^2$. Its independent mean multiplier is $1-b$. Finally
$$
 (r+1)e_{r+1}(B)=\sum_{|I|=r}\lambda_I\sum_{j\notin I}\lambda_j,
 \qquad\lambda_I=\prod_{i\in I}\lambda_i .
$$
Every inner sum is at least the tail after $r$. Conversely every monomial in $e_{r+1}$ contains an index after $r$, giving $e_{r+1}\le e_r\sum_{j>r}\lambda_j$. This proves (1).

**Application.** All entries can be computed by gluing two slabs. For instance
$$
 \langle v_x,v_z\rangle=
 \frac{K^{(2)}(x,z)}{\sqrt{K^{(2)}(x,x)K^{(2)}(z,z)}} ,
$$
where $K^{(2)}$ denotes composition. For projected entries average the numerator over the finite translations on one side, since $K$ commutes with them. No choice of a label partition is required.

**A finite list of trace readings is enough.** For the average $\Pi$ over the finite translation group $\mathcal G$ used above, the needed moments are
$$
 \tau_j=\operatorname{Tr} B^j
 =\frac1{|\mathcal G|}\sum_{g\in\mathcal G}
    \frac{\operatorname{Tr}(U_g K^{2j})}{Z_2^j},\qquad 1\le j\le r+1.
$$
This uses commutation, $U_g$ denoting the translation operator. By expanding $\prod_i(1+t\lambda_i)$ and differentiating its logarithm at zero one obtains
$$
 e_0=1,\qquad k e_k=\sum_{j=1}^k(-1)^{j-1}\tau_j e_{k-j}.
$$
Thus (1) requires only these $r+1$ averaged moments, with $b=\tau_1$. Assume they have their claimed matched continuum readings for the same projection and representative as (P1). When limiting $e_r>0$, (1) passes to the limit by continuity. When $e_r=0$, the continuum projected rank is less than $r$, so continuum $L_r=1-b$ is still bounded by the limsup of the finite $V_r$ even if the ratio itself fails to converge.

If the ordered limsup of $V_r$ is at most $\epsilon\in(0,1)$ then the normalized tail and the normalized weight outside zero residue are each at most $\epsilon$. The largest weight is at least $(1-\epsilon)/r$. The two errors in ground units are at most $r\epsilon/(1-\epsilon)$. The same retained-position argument as in cube.md applies to (P1), with sufficient $\epsilon\le e^{-Cr}$ for a fixed large prime and sufficiently large absolute $C$. Taking $\Pi=I$ gives the rank-only version at cost $e^{-Cr^4}$ via (P2). These statements are conditional on the same construction and transfer assumptions as (P1).

### The cost of returning from a scaled kernel

Suppose $K'=S K S$ for a positive invertible diagonal map, or a bounded multiplication operator with bounded inverse, commuting with $\Pi$. Write $\kappa=\|S\|\|S^{-1}\|$. The physical rank and sector loss obeys
$$
 \kappa^{-4} L_r(K)\le L_r(K')\le\kappa^4 L_r(K).
$$
Indeed $L_r(K)$ equals the minimum of $\|K-A\|_{\rm HS}^2/\|K\|_{\rm HS}^2$ over rank-at-most-$r$ operators with range inside $\Pi$. For a fixed candidate range the best approximation is orthogonal projection of $K$ onto that range, which gives the stated minimum by the variational principle. The trial $SAS$ is admissible for $K'$. Its squared error increases by at most $\|S\|^4$ while the squared denominator decreases by at most the factor $\|S^{-1}\|^4$. Reverse the transformation for the other direction. The fourth power is sharp already for $K=\operatorname{diag}(1,h)$ and $S=\operatorname{diag}(1,\kappa)$ at $r=1$, $\Pi=I$, as $h\downarrow0$. Arbitrarily small positive off-diagonals recover strictly positive examples by continuity.

Hence solving the scaled problem would suffice with $V_r(K')\kappa^4\le e^{-Cr}$. A scaling theorem giving only existence of a balanced representative omits precisely the possible amplification measured here. For a spatial slice potential $S=\exp(-V/2)$ this factor is $\exp(2\,\operatorname{osc} V)$, which can be exponential in the number of links.

### Uniformity under boundary reweighting

Keep the conditional vectors fixed and allow any probability measure on the first boundary. This is the freedom of reweighting one leg. Define
$$
 \ell=\sup_x\|(1-\Pi)v_x\|^2,\qquad
 \gamma=\sup_{x_1,\ldots,x_{r+1}}
    \lambda_{\min}G(u_{x_1},\ldots,u_{x_{r+1}}).
$$
Then
$$
 \max\{\ell,\gamma/(r+1)\}\le\sup_\mu L_r(\mu)
                  \le \ell+(r+1)\gamma .                          \tag{2}
$$
Single atoms prove the first lower bound. Equal mass on a tuple gives the nonzero eigenvalues of its projected Gram matrix divided by $r+1$, proving the other lower bound. At each tuple, $\det G\le\gamma\sum_i\det G_{\widehat i}$, where the principal minors omit one index. This follows by multiplying the smallest eigenvalue by the product of the others and bounding the latter by the elementary symmetric sum of degree $r$. Taking expectations and using (1) proves the upper bound. On compact Wilson slices with continuous $v_x$, strictly positive continuous reweightings of a full-support reference law approximate the atomic tests by concentration.

The supremum can be much worse than the physical value. For $K_x$ in the separation example, the unit row vectors tend to orthogonal basis vectors as $t\downarrow0$ because $K_{ij}=t\sqrt{x_ix_j}$ off the diagonal and $x_i\ge t$. Thus $\gamma\to1$ at $r=2$ with $\Pi=I$, while the actual normalized tail tends to zero. Recovering an estimate from pointwise control alone would require genuine restrictions on which boundary patterns can occur.

**Failure control.** In atg-cube.py a four-state circulant with first row $(5,1,2,1)$ has eigenvalues $9,3,5,3$. Projection onto the fixed space of translation by two retains $9,5$. At $r=2$, $V_r=18/124$. Projecting the last vector too gives zero. The script evaluates the Gram sums directly with rational arithmetic. These controls and (1)–(2) leave open the central estimate of the physically weighted determinant ratio on matched four-dimensional Wilson boxes.
