# MX213x. One Wilson walk for products, and a time-ordered vacuum test

26 December 2026 UTC. Working arguments. Use the pure isotropic Wilson SU(2) action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$, probability Haar, both spatial half weights, integration over temporal links and the actual Perron division. Section 1 uses the ordinary Gibbs specification, including stationary cylinders of spatial side at least four. For the vacuum conclusions take spatial volume first at each cutoff and use **one** jointly translation-ergodic choice with the symmetries, reflected transfers and cones of [AX211b §§1–2](axes211b.md). All are inputs. Write $\operatorname{tr}=\operatorname{Tr}/2$, $\beta\ge1$.

## 1. Joining trace readings without an orientation sum

In successive future time slabs let $A_i$ be gauge covariant two-by-two matrices based at vertices of the slabs, transforming by conjugation there. Examples include $Z_i(U_{\gamma_i}-c_i I)$ for based loops, or sums of these insertions. Use a connector $C_i$ from base $i$ to base $i+1$ which contains a straight segment of $d$ temporal links strictly in the intervening gap. The selected segments have disjoint time ranges. None of the remaining factors or connector portions use those links. Keep the connectors in the future. For $k$ slabs put
$$
 P=\prod_{i=1}^k\operatorname{tr} A_i,\quad
 L=\operatorname{tr}(A_1 C_1 A_2 C_2\cdots C_{k-1} A_k
                  C_{k-1}^{-1}\cdots C_1^{-1}),\qquad
 B=\prod_i\|A_i\|_{\rm op}.
$$
Then in the time-reflected norm, **without a further buffer**,
$$
             \|[L-P]\|\le (k-1)e^{-d/(6e\beta)}\|B\|_2 .          \tag{1}
$$
Centering is an orthogonal projection and preserves the bound. One fixed walk suffices. The return on the same unreflected sample can differ by order one.

Work **before** imposing temporal gauge. In the stationary law the exterior Perron factors lie outside a window enclosing all selected links and their incident faces. The conditional law inside is the ordinary Wilson specification. This also holds on the stated infinite-volume Gibbs choices. A connector can be evaluated in any gauge after forming the invariant expression, but a fixed time link cannot be integrated as a fresh variable. Condition on all other links. No plaquette contains two selected temporal links. Their conditional laws are independent, each a rotated unit quaternion with Haar density proportional to $e^{b u_0}$, $0\le b\le6\beta$, by the six staples. Conjugation averaged over the unrotated law fixes scalar matrices and multiplies traceless matrices by
$$
 \lambda=(4E_b u_0^2-1)/3,\qquad 0\le\lambda\le 1-1/(6e\beta).
$$
Indeed the adjoint trace is $4u_0^2-1$, and the distribution is central. The lower bound follows by tilting $|u_0|$ with increasing $\cosh(b|u_0|)$ and $E_0 u_0^2=1/4$. For $b\le1$ the expectation of $1-u_0^2$ is at least $3/(4e)$ by the same even tilt. For $b\ge1$, integration by parts against the Haar marginal proportional to $\sqrt{1-u_0^2}$ gives $1-\lambda=4E_bu_0/b$ and $E_bu_0\ge E_1u_0\ge 1/(4e)$ by monotonicity and $u_0\sinh u_0\ge u_0^2$.

In normalized Hilbert–Schmidt norm each connector's averaged conjugation thus differs from $X\mapsto(\operatorname{tr}X)I$ by at most $e^{-d/(6e\beta)}$ in operator norm. Rotations and reversal of an oriented link cost one, since inversion turns the adjoint into its transpose. The bound per chosen link can be sharpened to $\lambda(6\beta)$ since $\cosh(b' x)/\cosh(bx)$ is increasing on $x\ge0$ for $b'\ge b\ge0$. Multiplication by $A_i$ costs $\|A_i\|_{\rm op}$ and the final normalized trace has norm one. Integrate from the inside out. Replacing the contractions one at a time costs at most $(k-1)e^{-d/(6e\beta)}B$ for the conditional mean of $L-P$. Apply this simultaneously to the two copies in the reflected square. The chosen links and their time reflections are still conditionally independent together. Cauchy on the two exterior factors $B$ gives (1). The same estimate holds on either side of a spatial reflection if the reading and its image are separated by at least two links in the normal direction, so no face joins the two sets of selected links.

**Shared and curved paths.** The same proof works for arbitrary future insertions, even overlapping, if the following test holds. Erase the connectors in any order. At step $i$ require $d_i$ geometric links used exactly once on that **outward** path, unused by any insertion or as yet unerased other connector. Earlier erased paths may have used them. The return retracing is implicit in conjugation. Choose at least $d_i/19$ of those links with no common plaquette in pairs, by greedily deleting at most $1+6\cdot3$ links per choice. Require the union of chosen links to be disjoint from the entire reflected reading and to share no face with the reflected union. A positive buffer of two lattice links suffices. Then replace the prefactor of (1) by
$$
                        \sum_i e^{-d_i/(114e\beta)}.               \tag{1a}
$$
Indeed condition away from both unions. The two unions are conditionally independent. Within one union telescope in the erasure order, replacing conjugation maps by the trace projection. At step $i$ additionally condition on everything except this step's chosen subset. Earlier connector maps are gone, and later maps are fixed under this average. The one-link estimate applies to every chosen occurrence, interspersed with fixed rotations. Take conditional expectations back up before bounding the next difference. No independence between successive subsets is needed. This refines the ordered replacement of [SP203 §4](sparse203.md) for this specific repeated use of a path. Unlike [SP203 §§1–3](sparse203.md), the gaps here suppress only the traceless transport and need not suppress the product.

**Smearing.** One may first sum based matrices within each slab, transporting each to its common base without touching the selected links. Bound $\|B\|_2$ on these sums directly, for instance by $\prod_i\|\|A_i\|_{\rm op}\|_{2k}$. Alternatively for a sum over different geometries take the sum of the individual right sides times absolute coefficients, also for an absolutely convergent integral with the corresponding norm bound. This incurs no independence assumption on the insertions.

At $\beta\asymp\log m$, a fixed number of positive physical gaps and polynomial $\|B\|_2$, (1) beats every inverse power of the inverse spacing $m$. It transfers absolute Gram limits and bounds to ordered products from the corresponding joined walks. A walk with insertions may include subtractions. The connector is used **twice**, so dropping the walk as an unshared long path would lose the scalar contribution. Compare [PH203 (1)](paths203.md) for more general path densities. For a raw control take two fixed traceless unit quaternions and one independent Haar connector. The product of their traces is zero, while the squared trace of the joined word has mean $1/3$ by uniform rotation.

## 2. A short list of strictly time-ordered tests

Let $h$ be a centered local word supported in $[-w,w]^4$, $w=O(m)$, with $E|h|^2\le m^D$, $D\ge0$. For a spatial axis $i$ and $a=h$ or $\theta_i h$ write
$$
 f_n(t)=\operatorname{Re}E[\overline{\theta_i a}\,\tau_{ne_i+te_0}a],
 \qquad V(n)=f_n(0),\quad n>2w .
$$
For integers $N\ge1$, $\ell\ge2N$, $n-2048\ell>2w$, set
$t_r=\ell+r\lfloor\ell/N\rfloor$, $0\le r<N$. Then
$$
 V(n)\le 32^N\max_r|f_n(t_r)|+256^{-N}V(n-2048\ell).              \tag{2}
$$
In fact the reflected representation of $f_n$ integrates $e^{-(n-2w)E}\cos(tp_0)$ against a positive measure. It gives a real-variable extension using principal angles. The cone implies $|p_0|\le4E$ (split at $E=1$). Thus
$$
 \sup_t|f_n^{(N)}(t)|\le N!(4/(2048\ell))^N V(n-2048\ell)
$$
by $x^Ne^{-x}\le N!$. Interpolation at the $t_r$ gives the stated remainder at zero since each node is at most $2\ell$. The sum of absolute Lagrange coefficients there is at most $(8N)^{N-1}/(N-1)!\le32^N$, using the spacing $\ge\ell/(2N)$. This proves (2).

Choose a small fixed $u>0$, an even $n_0=2w+2\lceil 2048um\rceil$, and
$$
 N_j=2^j,\quad \ell_j=\lfloor um/(j+1)^2\rfloor,\quad
 n_{j+1}=n_j-2048\ell_j,\qquad
 J=\min\{j:2^j\ge(D+1)\log m\}.
$$
The sum of inverse squares is below two. All constraints hold for $0\le j<J$ at sufficiently large $m$. Put $M_j=\max_r|f_{n_j}(t_r)|$ with that level's nodes. Iteration gives
$$
 V(n_0)\le256\sum_{j<J}8^{-2^j} M_j+
                   256^{1-2^J}m^D .                              \tag{3}
$$
Here $V(n_J)\le E|h|^2$ by raw Cauchy. Even $M_j\le\exp(C(m/\ell_j)^b)$ for **any fixed** $C,b>0$ suffices for uniform boundedness. There are $O_D(\log m)$ readings per orientation. For a product of a fixed number of factors in time slabs of width $o(m/(1+\log\log m)^2)$ separated by fixed positive physical gaps, take $2u$ below half the smallest such gap. The two copies interleave with every slab strictly separated in time. In particular no equal-time spatial correlation bound is needed in this test. Centering adds lower-order terms.

Use (3) in all three spatial directions and both orientations, plus the ordinary time-reflected bounds at $n_0$ for $h,\theta_0h$. This bounds [AX211b (1)](axes211b.md). By [AZ212c (1)](shell212c.md) the centered late returns are $O_h(T^{-2})$ at physical time $T\ge1$ sufficiently large. Hence the vacuum is simple on a strongly continuous total match of such words and the constant. For a countable family the extra positive buffers and Gram extraction of AX211b §4 give a subsequential Hilbert match. One must test every needed product. Formula (1) also permits testing the separated reflected norms of the joined walks directly. Its connectors need not themselves have thin time support.

The interpolation is a discrete use of a strategy in [Ming Wang and Can Zhang, Proposition 2.2, (2.2)–(2.7)](https://arxiv.org/pdf/2611.16811). They use a nonincreasing continuous size, a positive-measure time set and a log-ratio cost with exponent strictly between one and two, introducing a small earlier remainder and summing with decreasing weights. Here the cone supplies a different remainder directly at integer samples. No heat-equation observability theorem is imported.

## 3. What would give a nonzero vector

Assume also coordinate permutations on the selected laws. Take a bounded centered hypercubic scalar of fixed radius $w$, for example the centered average of incident plaquette half traces divided by two, and write $C_M(n)$ for its ordinary axial correlation at lag $n>2w$ on the law at $\beta_M\asymp\log M$. Use $\|h\|_\infty\le1$. Suppose on an unbounded sequence
$$
                           C_M(M)\ge M^{-D}.                        \tag{4}
$$
For $A>D$, $A>0$, choose $m$ maximizing $k^A C_M(k)$ among integers $2w<k\le M$. Then $m\ge M^{1-D/A}$, $\beta_M\asymp\log m$, and $C_M(m)\ge M^{-D}$. Normalize by $C_M(m)^{-1/2}$. The normalized return at $k\le m$ is at most $(m/k)^A$. At $k\ge m$ it is at least
$$
                  3^{-2A(k-m)/m}
$$
for large $m$, by log convexity between $\lfloor m/2\rfloor,m,k$ from the positive transfer. This gives bounded and nonzero returns at every fixed positive physical lag, in all four orientations, with polynomial raw size. Conversely a nonzero buffered return of a polynomially normalized bounded scalar requires a polynomial floor at the corresponding lag. This scale selection can change the leading log coefficient and cannot be used after fixing an unrelated heat trajectory. For an already prescribed spacing the ratio test is needed on that same sequence. No Wilson floor (4) at logarithmic running is proved here. A fixed positive lattice energy with correlation $e^{-cn}$ fails it. The free massless point field has normalized return $T^{-2}$ and the massive field has a positive edge, so neither a polynomial floor nor simplicity implies a gap.

## 4. Failure first at any prescribed product length

For each fixed $q\ge3$ there is a **Gaussian control** where every centered word of length below $q$ in one real generator, at mutually distinct fixed physical times and fixed spatial displacements, passes [AZ212c (3)](shell212c.md) after a positive buffer, with limiting centered edge at least $2\mu>0$. A word of length $q$ has a second vacuum component. Correlations of **every fixed order** at mutually distinct fixed physical times and fixed spatial displacements converge and the raw moments grow at most polynomially in $m$. Thus qualitative convergence at each fixed list of distinct times cannot replace (3) above. We do not assert that the lower words satisfy the stronger transverse tests, nor that passing every fixed product length is insufficient on their closed span.

**A slow common phase with a controlled spatial square.** Use independent copies of the infinite nearest-neighbor Gaussian fields of [AX211b §5](axes211b.md), with lattice covariance multiplier $[\delta^2+2\sum_{\ell=0}^3(1-\cos p_\ell)]^{-1}$. They are mixing at each cutoff by covariance decay and Gaussian polynomial density. They have the axial symmetries, reflection positivity and cones there. In products and higher Gaussian chaoses the cones follow by addition of energies, $|\sin(a+b)|\le|\sin a|+|\sin b|$ and superadditivity of $\sinh$ on nonnegative arguments. The underlying laws are hypercubic. The generator below distinguishes time.

For $\delta=0$ smear $m\phi_0$ in a fixed physical spatial cube centered at zero on one row, with weights $m^{-3}b(z/m)$, $b$ real smooth, compactly supported and even in the three coordinates separately. Write $S_m$ for the resulting translated field. There is a diagonal choice of $b,m$ on which $d_m=E S_m^2\le\log m$ and at every fixed positive time difference the covariance converges to one, uniformly for bounded physical displacements. Moreover, for any fixed finite list $t_j>0,x_j\in\mathbb R^3$ and signs $\epsilon_j$ summing to zero, set
$$
 Q_m(T,x)=\sum_{j,k}\epsilon_j\epsilon_k
 E[S_m(-t_j,x_j)S_m(T+t_k,x+x_k)],\quad T\ge0 .
$$
Here physical positions of the list and $T$ are rounded once on the mesh and combined by lattice addition. The additional $x$ runs over lattice translations. For each fixed $T\ge0$,
$$
                       m^{-3}\sum_x |Q_m(T,x)|^2\longrightarrow0.   \tag{5}
$$

To see this, in physical momenta $p$ with measure $dp/(2\pi)^3$ put $r=|p|$, $w_t=e^{-tr}/(2r)$. At stage $j$ take $\eta=1/j$, $\varepsilon=1/j$, and a constant times $\mathbf1_{r<\varepsilon}$, denoted $F$, normalized by $\int |F|^2w_0=1$. Choose $b$ as above with $\widehat b$ within $1/j$ of $F$ in both $L^2(w_\eta)$ and $L^4(w_\eta^2)$. First allow arbitrary complex smooth tests supported in the cube. The joint annihilator would give a sum of two weighted dual densities with an exponential moment by Hölder. Its Fourier transform vanishes on the open cube, hence everywhere by analyticity. This annihilator therefore vanishes on $(F,F)$ as well. Average over coordinate reflections and conjugation. For a time $\ge\eta$ the covariance error is $O(1/j)$ by Cauchy. In the square test the multiplier is
$$
 |\widehat b|^2 w_{T+2a}\left|\sum_l\epsilon_l
           e^{-(t_l-a)r+ip\cdot x_l}\right|^2,\qquad a=\min_l t_l .
$$
The sum is $O(\min(r,1))$. For $F$ in place of $\widehat b$ the squared integral of the multiplier is $O(\varepsilon)$, since $|F|=O(\varepsilon^{-1})$ on its ball. The $L^4$ approximation error contributes $O(j^{-4})$ using $|u+v|^4\le8(|u|^4+|v|^4)$.

For fixed $b$ the lattice multiplier on $[-\pi m,\pi m]^3$ uses
$$
 \widehat b_m=m^{-3}\sum_z b(z/m)e^{ip\cdot z/m},\quad
 r_m=m\operatorname{arcosh}\!\left(1+\sum_i(1-\cos(p_i/m))\right),
 \quad w_{t,m}=\frac{e^{-t r_m}}{2m\sinh(r_m/m)}.
$$
Here $cr\le r_m\le Cr$. The smearing sum is bounded by $C_{b,N}(1+r)^{-N}$ for any $N$ by summation by parts in the largest coordinate. Thus the variance tends to a finite value at fixed $b$. The positive-time multipliers converge in first norm, and their products with $\min(r^2,1)$ in second norm, by dominated convergence. At each stage take $m$ large enough for $d_m\le\log m$, and for these two norm errors at $t=\eta$ to be below $1/j$. This suffices for (5) by Parseval, since for $T+2a\ge\eta$ the remaining exponential is bounded by one and the lattice neutral sum has the same small-$r$ bound. For covariance convergence at any fixed positive time, the multiplier at $\eta$ has mass tending to one concentrated at $r\to0$, and all later fixed shifts tend to one there. This proves the diagonal assertions.

**The cycle.** Use $q$ independent proper complex fields $Y_l$ (independent real and imaginary copies of $m\phi_{\mu/m}$ divided by $\sqrt2$), independent of $S_m$. With indices modulo $q$ set
$$
 W_m=e^{i S_m+(d_m-1)/2},\qquad
 H_m= W_m\sum_l Y_l\overline{Y_{l+1}}+
                             \overline{W_m\sum_l Y_l\overline{Y_{l+1}}}.
$$
All fixed raw moments have polynomial growth by $d_m\le\log m$. At distinct fixed physical times the joint moments have the limit obtained by replacing $W_m$ by a **single** $e^{iZ}$, $Z$ standard real normal. Indeed expectations of signed phase products are
$\exp(-n/2-\sum_{j<k}\epsilon_j\epsilon_k\,\operatorname{Cov}(S_j,S_k))\to\exp(-(\sum_j\epsilon_j)^2/2)$,
where a negative sign uses the conjugate. Massive covariances tend to their free limits by the same dispersion formula. Opposite species within one insertion never contract.

In an internal Wick pairing of a word, let $b_l$ count forward uses of edge $l\to l+1$ minus backward uses. Balance of $Y_l$ with $\bar Y_l$ forces $b_l=b_{l-1}$. Below length $q$ all $b_l=0$, so the conditional mean given $Z$ is constant. In any centered reflected return the remaining terms in the limit have at least two massive cross contractions, hence decay as $O(e^{-2\mu T})$ after a fixed positive buffer by the massive dispersion. This yields the asserted edge by positivity of the limiting spectral measure, and the single-generator return is nonzero by pairing opposite orientations.

To check the square test before the limit, take words placed strictly in the future. Every crossing massive covariance has uniformly bounded supremum and bounded $m^{-3}\sum_x|\cdot|^2$ by the dispersion formula at positive time, as in [AZ212c §3](shell212c.md). The other factors are bounded since times are separated and the number of terms is fixed. For purely internal pairings the subtraction of the mean leaves a bounded prefactor times $e^{Q_m(T,x)}-1$ with the two possibly **different** neutral sign lists, reversing signs on the reflected side as needed. Formula (5) holds also with these lists since each sum is $O(\min(r,1))$. The cross exponent is bounded and its scaled square sum tends to zero. This proves the square bound at each lag, hence for their difference. The actual cutoff atom vanishes by mixing and the cone.

At length $q$ take all spatial positions zero and distinct positive times. Forward and reversed circuits have positive Wick coefficients because the massive covariances there are positive. The conditional mean is $A+B\cos(qZ)$ with $B>0$. As the return time tends to infinity the centered limit therefore tends to
$$
                  B^2\operatorname{Var}(\cos(qZ))
                        =B^2(1-e^{-q^2})^2/2>0 .
$$
A slightly smaller positive buffer bounds the norms and gives tightness, so this is a genuine additional zero-energy component on the matched span. By (3) and AZ212c no uniform sampled bound as in §2 is possible for all those orientations, even though fixed strictly ordered moments converge.

The cycle idea is suggested by [Alastair Craw and Ryo Yamagishi, December revision, Theorem 2.2 and its proof](https://arxiv.org/pdf/2312.08527v5), following Le Bruyn, Procesi and Lusztig. For a finite connected quiver over an algebraically closed field of characteristic zero, changing bases at a vertex subset leaves generators given by cycle traces inside the subset and matrix entries of paths between fixed vertices. The proof uses an extra one-dimensional vertex for fixed indices. The scalar balance and the two-by-two conjugation estimates here were derived directly.

**Scope.** [Finite controls](matching213x.py) test the conjugation bound, orientation, iteration, scale choice and cycle obstruction. On one intended Wilson tuning the nonzero signal, product estimates for a total interacting completion and positive physical edge remain open. Same-family working arguments only.
