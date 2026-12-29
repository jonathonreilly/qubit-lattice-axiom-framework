# OP265. Prescribed electric sectors on every slow Wilson state

29 December 2026 UTC. Working proof using [SP265 §§1–2](spin265.md), the box estimates of [LL247 §§3–4](local247.md), [ST227 (2)](tilt227.md) and the ordinary pressure comparison of [CE264 §4](exchange264.md). [Finite checks](operator265.py) concern the tensor algebra, not these analytic inputs.

## 1. The operator comparison

Use four-dimensional isotropic pure SU(2) Wilson action $\beta(1-\mathrm{Tr}(U_p)/2)$ per face, probability Haar, integrated time links, both spatial half actions, $R=T/\|T\|$ on the physical space of the periodic side $s$ row. Take
$$
 \beta\to\infty,\quad \beta\asymp\log m,\quad 8\mid s,\quad s\ge\beta^4,\qquad
 H=\mathbf1_{[e^{-b/m},1]}(R)
$$
for fixed $0<b<\infty$. Use stationary time first. In particular the side may be comparable to $m$. Put $B=\lfloor\beta^{1/40}\rfloor$. Select $k=o(\log\beta)$ spatial links with tails pairwise at cyclic maximum distance at least $4B$. Use SP265's product projection $\Pi_{\mathbf d}$ and weights $w_{\mathbf d}=\prod_i w_{d_i}$. Uniformly for all dimension tuples,
$$
 \left\| H\Pi_{\mathbf d}H\prod_i\frac{\beta^{3/2}}{d_i^2}
       - H\prod_i f(d_i/\sqrt\beta)\right\|\le C_b^k\beta^{-10^{-6}}.       \tag{1}
$$
There is no rank factor for $H$. For any nonempty union $C$ with $k+\sup_{\mathbf d\in C}\sum_i d_i^2/\beta=o(\log\beta)$, write $w_C=\sum_C w_{\mathbf d}$. It follows that
$$
       (1-\epsilon)w_C H\le H\Pi_C H\le(1+\epsilon)w_C H,\qquad
       \epsilon\le\beta^{-10^{-6}+o(1)} .                                \tag{2}
$$
This applies even when $w_C$ is smaller than every fixed polynomial in $1/\beta$. For a nonzero survivor in the band after any previous wait, normalize before applying (2). No lower bound on its original overlap is used.

## 2. Proof

For a unit vector $u=\Omega g$ in the band take the real positive normalized Perron function $\Omega$, so the stationary row density is $\Omega^2$ against Haar. Write $E$ for this stationary Wilson path expectation, with intermediate temporal links retained. Then
$$
 E|g(X_t)-g(X_0)|^2=2\langle u,(1-R^{|t|})u\rangle\le 2b|t|/m.
$$
Here and below $g$ may be complex. Use $n=4B$. Replacing $\langle u,\Pi_{\mathbf d}u\rangle$ by $\langle u,R^n\Pi_{\mathbf d}R^n u\rangle$ costs at most $2bn/m$ by spectral calculus. Even after multiplying by $\prod_i(\beta^{3/2}/d_i^2)$ this is smaller than any fixed inverse power of $\beta$. In the scaled expectation SP265's insertion is now
$$
      E\,\overline{g(X_{-n})}\,g(X_n)\prod_i Y_{d_i}                         \tag{3}
$$
up to exchanging which endpoint is conjugated. The central observable rotates only the outgoing links.

For absolute estimates use $d\nu=|g(X_{-n})g(X_n)|\,d\Pr$. This has mass at most one and differs from $d\mu=|g(X_{-n})|^2\,d\Pr$ by $O_b(\sqrt{B/m})$ in first norm. The same bound holds for the complex weight of (3) against $\mu$. One cannot make this substitution directly on an unbounded insertion.

* For $\nu$ we have $\int e^{(1+1/100)\sum h_i}\,d\nu\le C^k$. Use the disjoint cube charge of CE264 §3. For the resulting distinct-face exponential with coefficients uniformly below one, mark the full normalized slab and bound its norm by tracing alternating copies of the slab and its adjoint as in [ST227 §3](tilt227.md). Marks lie strictly inside each slab. Apply (2) of that note before taking roots with the number of copies tending to infinity at fixed cutoff. Endpoint vectors have modulus norm one.
* For $\mu$, every four-cell of the central boxes has mean $E_\mu F_c\le9/2+O_b(\beta^{-1/100})$ and each of its faces satisfies $\Pr_\mu(H_p>C_0\log\beta)\le C_b\beta^{-30}$. To see the finite-side uniformity, use [LL247 §2](local247.md)'s single-cell marked bond and take the trace period to infinity at fixed side. At tilt $\theta=\beta^{-1/100}$ its log norm is at most $-(9/2)\log(1-\theta)+O(B^{-1}\log\beta)$ by the rectangular pressure proof in CE264 §4, uniformly also in the trace period once large. The error after division by $\theta$ is $O(\beta^{-1/100})$. At $\theta=1/2$ the norm is bounded. Inserting $|g|$ at both ends of that bond gives the mean by $1+\theta F_c\le e^{\theta F_c}$ and $E|g(X)||g(Y)|\ge1-b/m$, and the tail by exponential Markov. Moving to the common square tilt costs $O_b(\sqrt{B/m})$ in first norm, times $12\beta$ for the mean.
* The box comparison of CE264 §4 now applies under $\mu$. All boxes are strictly between the two endpoints. Condition on their common exterior, obtaining ordinary independent interiors. The chart estimate and Gaussian translation test are unchanged. Comparing the mean cell cost just proved with the centered Gaussian contribution $9/2-O(B^{-4})$ gives $E_\mu[1_{\rm good}|h_p^{\rm min}|^2]=O_b(\beta^{-1/100})$ for the minimizing curl. Thus the coupling to independent reference normals in SP265 holds with failure $O_b(k\beta^{-1/200})$ under $\mu$, in the indicated local frames. No ordinary purity lower enters.

Discard the angular tail in each factor as specified below. Clip the resulting product in modulus at $\beta^{1/500}$ before changing measures. Its $(1+1/400)$ power is at most $C^k e^{(1+1/100)\sum h_i}$. The loss from clipping under $\nu$, the change of the bounded expectation to $\mu$ and the cost of the coupling failure set are respectively bounded by
$$
 C^k\beta^{-1/200000},\qquad O_b(\beta^{1/500}\sqrt{B/m}),\qquad
 O_b(k\beta^{-3/1000}).
$$
On the coupled event compare to the Gaussian integral of SP265 §1. The true angular tail costs $O(C^k k\beta^{-10})$ before clipping by the $\nu$ moment bound and SP265's tail. Radial clipping is nonexpansive, so the integrated good-event approximation costs at most $C^k k\beta^{-1/600}$. The reference integral has $(1+1/400)$-moment at most $C^k$ and therefore the same clipping loss bound and the same bounded bad-set error. The reference tail costs $O(C^k k\beta^{-10})$. This proves (1) by the self-adjoint quadratic form test. Summing positive reference weights gives (2).

## 3. All reference systems and the full link algebra

For a tuple in the range of (2), put $E_{\mathbf d}=H\Pi_{\mathbf d}H$ restricted to the band. If $\Psi$ is a unit vector in the band tensored with an arbitrary reference $K$, its unnormalized reference state after that projection is
$$
   \sigma_{\mathbf d}=\mathrm{Tr}_{\rm row}[(E_{\mathbf d}\otimes I)|\Psi\rangle\langle\Psi|].
$$
Testing each reference vector gives $(1-\epsilon)w_{\mathbf d}\sigma\le\sigma_{\mathbf d}\le(1+\epsilon)w_{\mathbf d}\sigma$, with $\sigma$ the original reference state. Thus the trace norm error is at most $\epsilon w_{\mathbf d}$ by testing its positive and negative spectral projections. The normalized reference state after any event of (2) changes by at most $2\epsilon/(1-\epsilon)$. Moreover $\Pi_C H/\sqrt{w_C}$ has all its squared singular values on the band between $1\pm\epsilon$. Its polar isometry preserves even entangled inputs to operator error at most $\epsilon$ for $\epsilon<1$.

On tracing out all unselected links, independent endpoint gauges act separately on each selected link, by left and right translations. Each joint Peter–Weyl summand is irreducible for this product group with multiplicity one. Schur's lemma gives the exact selected-link and reference state
$$
       \sum_{\mathbf d}\frac{\Pi_{\mathbf d}^{\rm loc}}{\prod_i d_i^2}
                        \otimes\sigma_{\mathbf d}.
$$
For $k\ge1$ take $C$ given by $\sum_i d_i^2/\beta\le\sqrt{k\log\beta}$. Then $w_C=1-o(1)$ by the product Maxwell sum. In detail, one-coordinate mass is $1+O(\beta^{-1/2})$ by the integrable derivative of $y^2f(y)$ and the second moment in $d/\sqrt\beta$ is bounded by the same argument. Apply Markov to the sum. The complementary trace is $o(1)$ by (2). Therefore
$$
 \sup_{\Psi,K}\left\|\sigma_{{\rm links},K}
      -\left[\sum_{\mathbf d\in C}\frac{w_{\mathbf d}}{w_C}
            \frac{\Pi_{\mathbf d}^{\rm loc}}{\prod_i d_i^2}\right]\otimes\sigma\right\|_1=o(1).       \tag{4}
$$
This bounds arbitrary joint bounded readings on those raw links and the reference, with no finite local-dimension truncation assumed in the dynamics. The trace norm comparison is inspired by the complementary-channel conditions in [the prior record](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round265.md). No recovery theorem is needed.

**Decision.** Resolving a hidden slow state by local angular momentum, even with rare prescribed low-spin outcomes and a purifying reference, fails in this range. The polynomial-code control [SP265 (7)](spin265.md) allows a collapsing or static bit despite exact local decoupling. The massless even oscillator control of [OR263 §5](orbit263.md) appended in the unobserved factor also leaves (2) unchanged for the compressed low band while violating the purity test. Seek an estimate involving a macroscopic complement. The required physical lower, total interacting match and unselected vacuum simplicity remain open.
