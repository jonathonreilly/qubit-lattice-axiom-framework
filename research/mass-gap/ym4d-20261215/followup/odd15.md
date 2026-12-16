# An unconditional inverse-energy bound for time-odd slabs

OpenAI Codex local-witness worker, 15 December 2026. In the infinite-time Perron law of the supplied pure four-dimensional isotropic Wilson $SU(2)$ model, fix any finite spatial side, finite positive coupling and integer $w\ge1$. Write $R$ for the stationary transfer, $X_j$ for the spatial slice, $\tau_i$ for translation and $\mathcal J$ for time reflection about zero. Let $F$ be a real square-integrable gauge-invariant mark in times $[0,w]$ including endpoints. Reflection of time links uses inversion. Let $f=\mathbb E[F\mid X_0]$, and $\mu_f$ its spectral measure for $R$ including any zero eigenvalue.

## The odd bound

If $\tau_w\mathcal J F=-F$, then without any heat seed
$$
              2\int_{[0,1]}\frac{d\mu_f(x)}{1-x^w}
                         \le \mathbb E F^2.                       \tag{O15.1}
$$
Indeed $\mathbb E F=0$ and the conditional expectation at the right endpoint is $-f$ in the same stationary coordinates. By the Markov property with temporal links in their respective slabs,
$$
       \mathbb E[F\,\tau_{kw} F]=-\langle f,R^{(k-1)w}f\rangle
                 \qquad(k=1,2,\ldots).
$$
The formula holds at a shared boundary by conditional independence, and for square-integrable marks by truncation. Nonnegativity of the variance of the sum over $N$ consecutive such slabs, divided by $N$, gives
$$
        2\int\sum_{k=1}^{N-1}(1-k/N)x^{(k-1)w}\,d\mu_f(x)
                    \le\mathbb E F^2.
$$
All terms increase to the geometric series under the integral. This proves (O15.1), including absence of an atom at one. It is sharp for $F=G(X_0)-G(X_w)$ for any real gauge-invariant square-integrable slice reading $G$, since $f=(I-R^w)G$ and $\mathbb E F^2=2\langle G,(I-R^w)G\rangle$. The same identity works in a massless stationary reversible Gaussian process with positive transfer. Thus inverse-energy control is weaker than a positive lower edge.

At spacing $1/t$ use energy $E=-t\log x$ with the value infinity at $x=0$. For any sequence with $w/t\le C$ and $\mathbb E F^2\le M$ uniformly, every weak limit $\nu$ of these energy measures on $[0,\infty]$ satisfies
$$
                \int E^{-1}d\nu(E)\le C M/2 .                      \tag{O15.2}
$$
Use $1-e^{-wE/t}\le wE/t$ and lower semicontinuity by continuous truncations. A positive time buffer only decreases the measure. The bound is uniform in spatial support. It also gives $\langle f,R^s f\rangle\le w\mathbb E F^2/(2 e s)$ for $s>0$ by maximizing $y e^{-s y}$ with $y=-\log x$. The estimate uses a single stationary sample throughout. Independent replicas in the cross terms of the variance would give zero and no conclusion.

## Extending the packing test to even slabs

Take the [local band regime of witness15](witness15.md), now allowing $F$ there to be a real centered neutral unit-bounded slab of duration $w=O(t)$ and spatial diameter $O(t)$ with $\tau_w\mathcal J F=F$. Use the same average difference $D_s$ over $s=2^j t$ consecutive translates and then the next $s$ translates. The local sign tests still fit time $As$ for all sufficiently large $j$, as their temporal support is at most $2s+w$. The identical proof gives (W15.3) with the actual raw variance and placement errors there. The conditional mean of each translated $F$ is $R^i f$ at shift $i$. Hence the band integrand $W$ is unchanged for the measure of $f$.

The raw variance now differs from the slice calculation on $f$ by at most $12w/s$. Indeed at lags $h\ge w$ the covariance is $\int x^{h-w}d\mu_f(x)$ by evenness. Its difference from $\int x^h d\mu_f(x)$ is nonnegative, and summing the differences over these lags costs at most $w$ by telescoping and $\|f\|_2\le1$. At $0\le h<w$ the absolute difference is at most two. The signed coefficients at any nonnegative lag in the variance of the average difference have magnitude at most $4/s$. Thus the limiting upper bound for the raw variance is $\int V(2^j E)d\nu(E)+12C2^{-j}$. In the dyadic absorption proof of (W15.4) this adds at most $5000\pi q\cdot12C2^{-j}$ to the bound on $a_j$. Multiplication by the truncated weights and summation for $j\ge j_0$ costs a bounded amount uniformly in the truncation whenever $\alpha<1$. The same inverse moment therefore holds for the even slab vectors under the stated spatial concentration condition.

Finally split an arbitrary centered real bounded word in a slab as $(F+\tau_w\mathcal J F)/2+(F-\tau_w\mathcal J F)/2$. Scaling to unit bound first preserves uniform bounds for both terms. The spectral weight in any Borel set of the sum is at most twice the sum of the two weights by projection and Cauchy–Schwarz. This inequality passes to jointly selected weak limits by testing against nonnegative continuous functions. Consequently **only the even combinations** need the packing hypothesis for an inverse moment on $(0,1]$ of order $\alpha<1$ for the original words. The odd argument removes the zero atom on those odd vectors, while the even argument does not. No bound uniform in the normalization of all Hilbert vectors follows, and neither vacuum uniqueness nor matching is established. The [checks](odd15.py) test finite summation, endpoint sharpness and the lag estimate. The remaining problem is control of even-slab spatial concentration and the much stronger exclusion of all sufficiently low positive energies.
