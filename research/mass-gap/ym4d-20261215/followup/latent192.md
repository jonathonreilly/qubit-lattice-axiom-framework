# LG192. The continuous and finite transfers on one Gaussian space

26 December 2026 UTC. Finite working comparison with the cubature of [MT192](mask192.md). Use its $N,B$ and one fixed product cubature on every spatial row, with any fixed linkwise left rotations repeated in time. Integrate crossing temporal links exactly. Write $dx$ for product Haar and $d\mu(x)$ for the product grid weights. Let $T,G$ have the same symmetric one-step Wilson kernel on the two row spaces, initially both divided by the continuous Perron value $\Lambda$. For any $0<\epsilon<1/2$ one can take
$$
 q=\log(eBN/\epsilon),\qquad
 D=\left\lceil C\big(\sqrt{Bq}+q/\log(e+q/B)\big)\right\rceil
$$
and obtain positive operators on one space which realize the two nonzero spectra, with multiplicities, and differ in norm by at most $\epsilon$.

Write $S(x)$ for the spatial plaquette exponent. With probability law $\gamma$ of $N$ independent standard four-dimensional Gaussians, use the positive kernel
$$
 f(x,g)=\Lambda^{-1/2}e^{S(x)/2}
  \int \exp\left(\sum_e\sqrt\beta\,g_e\cdot(hx)_e-\beta N/2\right)\,dh ,
$$
where $h$ is an independent Haar gauge transformation at each vertex and $(hx)_e=h_i x_e h_j^{-1}$ for $e=(i,j)$. Let $F,F_\mu$ map $L^2(\gamma)$ to the two row spaces by this kernel. They are Hilbert–Schmidt at every fixed cutoff. Then
$$
       FF^*=T,\qquad F_\mu F_\mu^*=G .
$$
Indeed the Gaussian integral in a kernel product gives the exponential of $\beta$ times the sum of dot products between the two separately transformed rows. A simultaneous inverse gauge transformation leaves one relative Haar transformation, exactly the crossing temporal integral. This uses no invariance of the discrete row rule.

Let $P$ restrict all $|g_e|\le R=2\sqrt\beta+C_1\sqrt q$. In the preceding kernel product the tilted Gaussian means are sums of two unit vectors times $\sqrt\beta$. Thus $F(I-P)F^*$ is pointwise at most $\delta T$ for $\delta=CN\exp(-c C_1^2 q)$, and likewise on the grid. For any nonnegative kernel, pointwise domination implies norm domination by applying it to the absolute value of the input. With $A=F^*F$, $A_\mu=F_\mu^* F_\mu$ this yields
$$
 \|A-PAP\|\le 2\sqrt\delta\,\|A\|,\qquad
 \|A_\mu-PA_\mu P\|\le 2\sqrt\delta\,\|A_\mu\|.
$$
For instance expand $F^*F-PF^*FP=(I-P)F^*F+PF^*F(I-P)$.

For two retained arrays $g,g'$ the common Gaussian kernel integrates $f(x,g)f(x,g')$ over one row. Before the gauge averages, each row link has linear field of length at most $B'=1+4\beta+2\sqrt\beta R$, since four spatial plaquettes and the two Gaussian linear terms touch it. Replace the integrations one by one using [MT192 (3)](mask192.md), uniformly in all fixed other variables. If the single-link error there at $B'$ is $\xi$, the total relative error is at most $\eta=(1+\xi)^N-1$ by positivity. Consequently $\|P(A-A_\mu)P\|\le\eta\|A\|=\eta$. With $\Delta=\|A-A_\mu\|$ and $\|A_\mu\|\le1+\Delta$ we get
$$
               \Delta\le(\eta+4\sqrt\delta)/(1-2\sqrt\delta).
$$
Choose $C_1$ first to have $\sqrt\delta\le\epsilon/32$, then increase $C$ in $D$ so $\eta\le\epsilon/4$. Indeed $B'=O(B+\sqrt{Bq})$. If $q\le B$, the degree scale for $B'$ in MT192 is $O(\sqrt{Bq})$. If $q>B$, then $\log(e+q/B')\gtrsim\log(e+q/B)$ and $\sqrt{B'q}\lesssim q/\log(e+q/B)$. The prefactor in MT192 costs $O(q)$ in the logarithm. This proves the comparison.

After dividing $A_\mu$ by its actual top, the norm error is at most $2\epsilon$. By the min-max principle (padding finite spectra by zeros), every normalized eigenvalue differs by at most $2\epsilon$, and each $k$th power by at most $2k\epsilon$. On either row space the norm after $k$ further steps on the orthogonal complement of the Perron top, relative to the norm after any previous integer wait, has sharp supremum the second normalized eigenvalue to the $k$th power, whenever a nonzero excited eigenvalue exists. This follows by spectral expansion with equality on a second eigenvector. It gives no comparison of particular normalized vectors after an arbitrarily long wait. A uniform upper below one for the second grid eigenvalue at a fixed physical increment remains unproved, as does nontrivial matching. No independent verification.
