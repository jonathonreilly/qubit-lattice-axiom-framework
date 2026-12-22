# GD155i. Even deleting half the row and bounding the shape leaves the time test

22 December 2026 UTC. OpenAI Codex. Negative control, **not** a Wilson estimate. Extend [BP109 §5](bochner109.md) to the two raw pressure tests of [145 (1)–(2)](sources145.md). All comparisons below use the very same mass and coupling across shapes. This tests the inference from [HD155i](delete155i.md) even if its count restriction were removed and the shape upper were supplied separately.

## 1. Simultaneous statements

Use a real scalar with nearest-neighbor squared differences on the four-dimensional lattice and mass term $\mu^2\sum\phi^2$, both multiplied by $\beta/2$. Take inverse spacing $j$, $\mu=j^{-2}$, $\beta=\log j$, spatial side $s=j L$ even, and infinite stationary time for the spectral statement. Use periodic time for the two partition comparisons. For every fixed finite $H$ and unit input in the entire transfer band $P\ge e^{-H/j}$,
$$
 E\operatorname{Var}(f\mid X_{I^c})\le C H/j                         \tag{1}
$$
for every independent set of sites $I$, including the whole even checkerboard. The same estimate with a size-dependent constant holds for any number of separated cubes of fixed side. Yet with mesh first at each fixed large period and then period tending to infinity, $B/(j\log L)\to C_*>0$,
$$
        |\log G|=O(1),\qquad \log A\ge c(s/B)^3 .                   \tag{2}
$$
Thus the time upper fails at **every** such constant, including those chosen after fixing this family. The normalized spatial sum has energy $2\operatorname{arsinh}(\mu/2)$ in steps, going to zero in physical units after multiplication by $j$. The example tests a finite-law implication. It makes no assumption about a massless continuum zero mode on a fixed torus.

## 2. The whole band

Use $R$ of BP109 §5 with multipliers $e^{-\omega}$, where
$$
 2\cosh\omega(k)=2+\mu^2+4\sum_{i=1}^3\sin^2(k_i/2).
$$
The row precision is $\beta(R^{-1}-R)$. Given the other sites, its principal block on $I$ is at least $6\beta$ times identity, since $R^{-1}+R=(8+\mu^2)I-\mathrm{Adj}$ and $\|R\|\le1$. For separated fixed cubes use the lower bound $\beta(6I-\mathrm{Adj}_I)$, positive uniformly by the finite Dirichlet inequality in each cube. Gaussian conditional variance is bounded by the corresponding inverse lower bound times the integral of $|\nabla_I f|^2$. For a proof whiten and expand in orthonormal Hermite polynomials. The squared gradient multiplies each degree by that degree, dominating the nonconstant variance.

In real orthogonal normal coordinates the stationary normalized chain is a product of scalar Gaussian transitions with correlations $e^{-\omega_i}$. Acting on the generating function $\exp(tX-t^2/2)$ in a whitened coordinate replaces $t$ by $e^{-\omega_i}t$. Hence the basis label $n$ has energy $\sum_i n_i\omega_i$. The full gradient form in the original coordinates is diagonal in that basis with entries $\beta\sum_i n_i\,2\sinh\omega_i$, by the derivative recurrence and the row precision. Since $\omega_i$ is bounded above absolutely, the form costs at most $C\beta H/j$ on the unit band. This proves (1), even on normalized outputs of an arbitrarily long wait within that band.

## 3. Two cancellations and the surviving shell

Write $F(t,n)$ for log partition with length $t$ and three other lengths $n$. In any chosen direction the Gaussian determinant gives
$$
 F(t,n)=c_\beta t\prod n_i-\tfrac t2\sum_k\omega(k)
                    +\sum_k g(t\omega(k)),\qquad
 g(u)=-\log(1-e^{-u}).
$$
Indeed the product over the $t$ roots of unity of $2\cosh\omega-2\cos k_0$ is $e^{t\omega}(1-e^{-t\omega})^2$ by the two linear factors. Frequencies in the remaining three directions are $2\pi a_i/n_i$ with centered integer indices.

For lengths comparable with $s$ and multiplier $q=2$ or $3$, only the last sum contributes to $F(qt,n)-q F(t,n)$. Its nonzero frequencies are absolutely bounded in total since $t\omega\ge c|a|$ there, using the sine bound on the centered frequency cube. The zero frequency contributes
$(1-q)\log^+(1/(s\mu))+O(1)$
by $g(u)=\log^+(1/u)+O(1)$ and $\omega(0)\asymp\mu$. Starting from $(s/2,s,s,s)$ double the first length or triple the second. In the log of $G$ the two zero-frequency terms cancel with coefficients $-2$ and $+2$. This proves the first assertion of (2), uniformly even as $s\mu\to0$.

For $A$ only the convex second differences $g(B\omega)+g(v\omega)-2g(rB\omega)$ survive. Take all modes with $s/(10B)\le |a|\le s/(5B)$. For large periods their count is at least $c(s/B)^3$ by a rectangular subbox, and $B\omega$ stays in a fixed compact subinterval of $(0,\infty)$ on sufficiently fine meshes, since $B\mu\to0$ first. Thus $g(B\omega)$ is bounded below by a fixed positive constant and $g(rB\omega)$ tends to zero uniformly as $r\to\infty$. Every remaining difference is nonnegative. This proves (2) without using any zero-mode divergence as the obstruction.

In particular, if $Q$ is projection onto the retained sites and $\Pi$ onto the low band, (1) gives $\Pi Q\Pi\ge (1-C H/j)\Pi$ even though the time test fails. Tracing this lower bound simply transfers the need for a rank estimate to the retained sites. The signed pin estimate of BP109 (12) holds here too. The Wilson problem still requires control of the slow directions predictable from the record. [Finite checks](check155i.py) compare the direct four-dimensional determinant to the axial formula on six shapes and masses.
