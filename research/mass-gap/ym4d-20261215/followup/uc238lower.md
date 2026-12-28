# CF238b. Exact limits of heat and scalar trace tests

28 December 2026 UTC. Working argument complementary to [CF238](uc238.md). Here (2), (4) and §3 refer to that note. Take an abstract finite symmetric Markov transfer $T$ with eigenvalues $1=\mu_1>\mu_2\ge\cdots>0$ in decreasing order. Use $a=\mu_2^{2m}$ and $\operatorname{Tr}T^{2h}\le B$. The two promises are $a\le e^{-4g}$ and $a\ge e^{-g}$.

## How far can traces alone shorten the test?

Here is a limit for the larger class of strictly positive, symmetric, positive-definite stochastic matrices. Inputs are $m,h,B$ and all exact traces through a prescribed lattice length, including odd powers. Even the Perron root one and the matrix size may be supplied. Within this class the $h$ term of (4) is necessary already for $B=3$. For $B-1\ge64\lfloor\sqrt{m/(12g)}\rfloor^2$ the sum of the two length scales in (4) is necessary up to constants. These statements concern distinguishing the two promises of (2) for $m\ge12g$, $0<g\le1$, $h\ge4$. They do not concern Wilson structure, matrix elements, or the binary scores in TP237.

Take integers $H,k\ge1$ and $v=e^{-g/(2m^2)}$. Lagrange interpolation at one from $x_i=-1+i/H$, $0\le i\le H$, gives
$$
 p(1)=\sum_i w_i p(x_i),\qquad
 w_i=(-1)^{H-i}{2H\choose i}{2H-i-1\choose H-i},\qquad \deg p\le H.
$$
Indeed the product of $(2H-j)/(i-j)$ over $j\ne i$ gives this coefficient. Also $|w_i|={2H\choose H}{H\choose i}H/(2H-i)$, so $\sum_i|w_i|\le8^H$. The multiset of positive weights on these nodes agrees through degree $H$ with the multiset using negative weights in absolute value plus a single one. Both have the same size by the constant polynomial. Use these **integer** multiplicities.

Replace each node $x$, including the extra one, by the $k$ slots
$$
 \frac v3\left(2+\cos\frac{\arccos x+2\pi j}{k}\right),\qquad 0\le j<k.
$$
The sum over a fibre of the $r$th powers is a polynomial of degree at most $\lfloor r/k\rfloor$ in $x$. Expand in cosines through frequency $r$. Only multiples $lk$ survive, giving $k T_l(x)$. Thus all powers through $k(H+1)-1$ still agree. Every slot originating at $x_i\le0$ is at most $1-1/(6k^2)$ because the angular distance to zero modulo $2\pi$ is at least $\pi/(2k)$ and $1-\cos y\ge 2y^2/\pi^2$ for $0\le y\le\pi$. The second list has maximum $v$.

Adjoin one common Perron slot one. To realize either list $\mu_1=1>\mu_2\ge\dots\ge\mu_n>0$, let $P_j$ average uniformly within the partition into the first $j-1$ singletons and one remaining block. Then $T=\sum_{j=1}^n(\mu_j-\mu_{j+1})P_j$, $\mu_{n+1}=0$, is symmetric stochastic with all entries at least $(1-\mu_2)/n$. The nested ranges gain one dimension at each step, giving exactly these eigenvalues. Consequently
$$
 n\le 1+k8^H,\qquad a_{\rm first}\le e^{-m/(3k^2)},\qquad
 a_{\rm second}= e^{-g/m}\longrightarrow 1.
$$

* Take $k=1$ and $H=\lfloor h/4\rfloor$. Every bulk slot is at most $2/3$, so both $\operatorname{Tr}T^{2h}\le2+8^H(2/3)^{2h}\le3$. All traces through $H$ agree.
* Take $k=\lfloor\sqrt{m/(12g)}\rfloor$ and $H=\lfloor\log_8((B-1)/k)\rfloor$. Under the displayed size condition $H\ge\tfrac12\log_8(B-1)$. Both heats are at most $n\le B$ at every positive integer index, yet all traces through $k(H+1)-1$ agree.

In both cases $a_{\rm first}\le e^{-4g}$ and $a_{\rm second}\ge e^{-g}$. The longer indistinguishability length is at least half their sum. This proves the claims.

The second example also prices **consistent** relative errors. Fix $g$ and $K>1$, let $m\to\infty$ with $B-1\ge64k^2$, and set $D_0=k(H+1)-1$. For $x=(1+\cos\theta)/2\in[0,1]$,
$$
 x^r=E\cos((Y-r)\theta),\qquad Y\sim\operatorname{Binomial}(2r,1/2).
$$
This follows by expanding $\cos^{2r}(\theta/2)$. Keeping $|Y-r|\le D_0$ gives a polynomial of degree at most $D_0$ in $x$, with uniform error at most $2\exp(-D_0^2/r)$ by Hoeffding. The spectra agree on this polynomial. Thus the traces through $K D_0$ differ by at most $4n\exp(-D_0/K)$, also a relative bound since each trace is at least one. As $\log n\le\log B=o(D_0)$ this is exponentially small in $D_0$. When $h=O(D_0)$ this holds through any fixed multiple of the order of (4) in lattice units. These are two actual, internally consistent moment sequences on the matrix class.

The different scales in §3 can also be tested. Use its $\beta=m^3$, $J=\log\beta$ and $s/m\sim J^A$ simply as parameters of a comparison class. Even a common ceiling $\log B_l=C_g[J+(s/l)^3]$ for every positive integer $l$ permits ambiguity through order $s^{3/4}+\sqrt m J$ in lattice length. Take $k=1$, $H=\lfloor s^{3/4}\rfloor$. The heat is at most $2+8^H(2/3)^{2l}$, at most three for $l\ge4H$. Otherwise its logarithm is $O(H)=O((s/l)^3)$. For the second scale take $k=\lfloor\sqrt{m/(12g)}\rfloor$, $H=\lfloor J\rfloor$, so $\log n=O_g(J)$ at every index. Choose the longer of the two matching ranges. These controls share the shape of the heat bound only, without a Wilson realization.

[Finite checks](uc238lower.py) recover the fibre power sums by Newton identities, detect the next unmatched moment and test nested averaging with rational vectors.

For prior work on finite spectra see Nima Anari, Shayan Oveis Gharan, Amin Saberi and Nikhil Srivastava, [Approximating the Largest Root and Applications to Interlacing Families](https://arxiv.org/pdf/1704.03892), Corollary 2.8, Theorems 3.1–3.2, §3.2 pp. 13–15. They pass between power sums and elementary symmetric functions and amplify equal leading coefficients by composition with Chebyshev polynomials. We use the fibre mechanism directly on power sums with integer interpolation replacing the starting graph construction. We need the common Perron slot, positivity, and the heat at the assigned age. No root estimate is imported. Additional default branch and open PR searches for Wilson moment matching, Chebyshev equal weight, Gauss Chebyshev nodes moment spectral and nested projections eigenvalue Markov returned no matching hits.

**Decision.** The test length and sensitivity in CF238 require additional structure to improve broadly. Seek direct signed control using Wilson dynamics. These examples establish no obstruction specific to Wilson theory. Same-family analysis pending independent verification.
