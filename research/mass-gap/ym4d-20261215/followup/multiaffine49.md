# MA49. A one-step lower bound on link polynomials and the projected heat tail

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, critic49, following Lead49's projected plaquette test. Exploratory same-family derivation from [TS48 §1](tensor48.md) and [the source handoff](sources48.md). No empirical input or independent verification. The upper on the projected heat is open.

## 1. Uniform lower bound

On the ordinary isotropic four-dimensional pure Wilson SU(2) model use probability Haar, half trace, $\beta\ge2$, even spatial side $n\ge4$ and stationary time first. Keep the true Perron normalization. Write a spatial slice $x$ as unit quaternions $x_e\in S^3\subset\mathbb R^4$ on the $3n^3$ positively oriented links. Let $f$ be any real polynomial of total degree at most $d$ that is affine separately in each **whole link**. Thus each monomial uses at most one coordinate on each distinct link. I get for the raw stationary transition $P_{\rm raw}$
$$
       \boxed{\quad \langle f,P_{\rm raw} f\rangle_\pi
                     \ge 5000^{-d}\,\|f\|_\pi^2 .\quad}              \tag{1}
$$
The same holds for the physical transfer $R$ on gauge-invariant polynomials and for its flat-neutral and zero-momentum restriction on polynomials with those symmetries. The constant is deliberately loose. Formula (1) is a lower Rayleigh bound for the original transfer on a test space. It does not say that this space is preserved by the transition.

### One conditional link

Work first on an ordinary time torus of length at least four. Given every other link, one spatial link has density proportional to $e^{s x_0}$ after rotating coordinates, $0\le s\le6\beta$. Indeed each of its six incident plaquettes is a unit linear form in the link after fixing the others. Write $U=u\cdot x$ and $V=\operatorname{Var}(U)$ for this conditional law. Then
$$
        \mathbb E|\nabla_{S^3} U|^2\le (27/2)\beta V,\qquad
                            |u|^2\le36\beta^2 V.                     \tag{2}
$$
Use the weighted negative Laplacian $\mathcal L=-\Delta-s\nabla x_0\cdot\nabla$ on the sphere, so $\mathbb E[g\mathcal L h]=\mathbb E[\nabla g\cdot\nabla h]$. With $\Delta x_i=-3x_i$ and $\nabla x_i\cdot\nabla x_l={\bf1}_{i=l}-x_i x_l$,
$$
 1=\mathbb E[(4+s x_0)x_i^2]\quad (i=1,2,3),\qquad
 W=\mathbb E[1-x_0^2]\ge 3/(4+s).
$$
Indeed pair $\mathcal L x_i=(3+s x_0)x_i$ with $x_i$. For $B=\mathcal L x_0=3x_0-s(1-x_0^2)$ we have $\mathbb EB=0$, $\mathbb E[x_0B]=W$ and
$$
 \mathbb E B^2=\mathbb E[(3+2s x_0)(1-x_0^2)]\le(3+2s)W .
$$
Cauchy gives $\operatorname{Var}(x_0)\ge W/(3+2s)$. Perpendicular means and cross terms vanish by symmetry. Now use $4+s\le8\beta$, $3+2s\le(27/2)\beta$ to obtain (2), first separately for the longitudinal and transverse parts, then by addition.

For each link let $D_{e0}f$ be $f$ minus its **Haar** average over that link, and let $D_{ea}f$, $1\le a\le3$, differentiate along $J_a x_e$, with $J_a$ left multiplication by one of the three imaginary quaternion units. At fixed other links $f=b+u\cdot x_e$, so $D_{e0}f=u\cdot x_e$ and $\sum_{a=1}^3|D_{ea}f|^2=|\nabla_{S^3} U|^2$. All four operators preserve the class and do not increase $d$.

### Summing the one-link costs

Put $t=1/\beta$, $\omega_0=6t^2+3t^3$, $\omega_a=t+t^2+3t^3$ for $1\le a\le3$. By (2), $\omega_0\le(15/2)t^2$ and $\omega_a\le(9/4)t$,
$$
 \sum_{a=0}^3 \omega_a\mathbb E[|D_{ea}f|^2\mid\text{other links}]
                     \le301\,\operatorname{Var}_e(f).
$$
Here $\operatorname{Var}_e$ uses the actual conditional distribution. Color links of the slice by the three orientations and parity of the base vertex coordinate sum. No plaquette meets two links of one color, including at wraps by evenness. Given all other spacetime links, links of one color have a product conditional law.

For this product, decompose in subsets $A$ of the color using the product of centering projections on $A$ and conditional one-link mean projections on its complement. The terms $f_A$ are orthogonal. A monomial of degree at most $d$ has zero component on $|A|>d$, since one of those centered variables does not occur. Summing the expected conditional variances over the color therefore gives $\sum_A |A|\|f_A\|^2\le d\|f\|^2$ conditionally. Integrate and sum the six colors, then take time length to infinity at fixed $n,\beta$. Every norm left is a single-slice expectation and passes to $\pi$ by the ordinary Perron limit. Thus
$$
             \sum_{e,a}\omega_a\|D_{ea}f\|_\pi^2
                          \le 1806\,d\,\|f\|_\pi^2.                  \tag{3}
$$
No conditional product assumption on the stationary slice itself is used.

## 2. Correcting the Gaussian observation

Use the true raw seam of TS48 with $(X,X')$ of law proportional to $h(x)h(x')\exp(\beta x\cdot x')$ against two Haar slices, $h$ the spatial half weight times the Perron vector. Let $G$ be an independent standard Gaussian in $4(3n^3)$ coordinates and $Z=X+X'+\sqrt t\,G$. Conditional on $Z$, the two endpoints are independent and identically distributed, since the likelihood cancels the mixed term and both squared norms are fixed. Write $g(Z)=\mathbb E[f(X')\mid Z]$. Thus $\mathbb E g^2=\langle f,P_{\rm raw} f\rangle_\pi$.

For one link define
$$
         C_t(z)=\tfrac12(3+6t-|z|^2)z,\qquad
         Y=C_t(x+\sqrt t\,G_e).
$$
For fixed $|x|=1$ decompose $Y=x+\eta_0 x+\sum_{a=1}^3\eta_a J_a x$. These coefficients have mean zero and diagonal covariance $\operatorname{diag}(\omega_0,\ldots,\omega_3)$. Indeed in this orthonormal frame, writing $G_e=(g_0,g_1,g_2,g_3)$ and $Q=\sum g_i^2$,
$$
 \begin{aligned}
 \eta_0&=-t[g_0^2-1+(Q-4)/2]-t^{3/2}g_0(Q-6)/2,\\
 \eta_a&=\sqrt t\,g_a-tg_0g_a-t^{3/2}g_a(Q-6)/2.
 \end{aligned}
$$
Use coordinate reflections, $\mathbb E g_i^2(Q-6)=0$ and $\mathbb E g_i^2(Q-6)^2=12$ by the Gaussian moments. In particular the radial variance costs order $t^2$. Using the uncorrected noisy link would give $t$.

Apply $C_t$ independently per link to $x+\sqrt t\,G$, denoting the vector by $Y(x,G)$. Its ambient polynomial evaluation obeys
$$
 \mathbb E_G f(Y(x,G))=f(x),\qquad
 \mathbb E_{\pi,G} f(Y(X',G))^2
 =\sum_{A,\ a:A\to\{0,1,2,3\}}\left(\prod_{e\in A}\omega_{a(e)}\right)
       \left\|\prod_{e\in A} D_{e,a(e)} f\right\|_\pi^2 .             \tag{4}
$$
Expand on each distinct link using its affine dependence and the displayed decomposition. The empty set contributes $\|f\|^2$. Independence across links and zero cross covariances kill all different assignments. Terms with $|A|>d$ vanish. Terms at size $k$ are bounded by the sum over all ordered words of length $k$, including repeated links, divided by $k!$. This uses commutation only across distinct links and positivity of the squared norms. Iterating (3) on every resulting polynomial bounds (4) by
$$
       \sum_{k=0}^d\frac{(1806d)^k}{k!}\,\|f\|^2
         \le(1806 e)^d\|f\|^2\le 5000^d\|f\|^2.
$$

Finally $C_t(Z-X)=Y(X',G)$ link by link. The two ways to condition give
$$
 \|f\|^2=\mathbb E[f(X')f(C_t(Z-X))]
        =\mathbb E[g(Z) f(C_t(Z-X))] .
$$
The first equality uses unbiasedness given $X'$, the second conditional independence of $X,X'$ given $Z$. Cauchy and (4) prove (1).

## 3. Projected tail and a threshold without calibration slack

Use [ZM49](zero49.md)'s zero-spatial-momentum flat-neutral transfer and its heat $B_j$, including the vacuum. Let $r_P$ be the top excited eigenvalue of this restricted one-step transfer. There are three independent centered spatially averaged half-trace plaquettes, one for each spatial orientation. They are gauge invariant, flat neutral, translation invariant and of degree four. For independence first use product Haar. Distinct elementary squares are orthogonal by a link appearing once, and each is nonzero. The stationary law has strictly positive density relative to Haar at fixed cutoff, so their linear independence modulo constants persists. By min–max applied off the constant,
$$
                 B_j\ge 1+r_P^j+2\cdot 5000^{-4j}.                  \tag{5}
$$
For $p_P=B_{2j}/B_j^2$ we have $p_P\le1/B_j$. Thus **either** $B_j\le2$ **or** $p_P\ge1/2$ gives $1-r_P^j\ge2\cdot5000^{-4j}$. Even additive upper slack $o(5000^{-4j})$ on $B_j$ or lower slack of that order on $p_P$ suffices. For $m\to\infty$, $n/m^2\to\infty$, $L=n/m$, $j/m\sim C_*\log L$, $j$ even, this yields
$$
           -\log(1-r_P^j)=O(j)=o(L^{4/3}/\log L).
$$
Consequently on ZM49's matched strongly continuous local completion, either threshold implies simplicity and the bound $e^{-3\tau/C_*}$ on the relative norm after any wait followed by physical increment $\tau>0$. This uses ZM49's full Wilson geometry and matching hypotheses. The lower bound (5) needs no crossing or heat hypothesis. Neither projected threshold is established here.

A larger count tests the scale of the estimate. Put $M=n^3/8$. Take the $M$ elementary $12$ plaquettes based at all-even sites, with pairwise disjoint vertices. For each nonempty $k$-subset form the product of half traces, averaged under all spatial translations. Two such subsets lie in the same orbit only under an even shift, since a basepoint of one is mapped to a basepoint of the other. The union of links determines the squares by its connected components, so products in different orbits are orthogonal under Haar, again by integrating a link appearing once. Orbit averages are nonzero and independent modulo constants, including across different $k$. Up to degree $4k$ this gives a nested test space with at least $\binom{M}{i}/M$ new independent directions at each size $1\le i\le k$. Use min–max successively on the nested spaces, charging only the new dimensions at each step, to obtain
$$
                 B_j\ge1+\frac{(1+5000^{-4j})^M-1}{M}.             \tag{6}
$$
This lower bound is extensive in log heat at fixed $j$ and weak at the target logarithmic physical period. It gives no upper on a physical mass.


## 4. Scope and tests

[Exact controls](multiaffine49.py) · [output](MULTIAFFINE49.txt). Run `python3 multiaffine49.py` using the standard library. For seven finite tilts the check expands the tilted Haar moments as positive rational series. For uniform $x$ on $S^3$, $\mathbb E x_0^{2k}$ is the Catalan number divided by $4^k$ by integrating the density proportional to $\sqrt{1-x_0^2}$. The partition terms are $a_k=s^{2k}/(4^k k!(k+1)!)$. The first two moment numerators have weights $s/(2k+4)$ and $(2k+1)/(2k+4)$ on these same terms. At truncation $K=2s+32$ both omitted weights are at most one and a geometric bound from $a_K$ covers each tail. The output rounds a lower variance bound down. Gaussian checks use the raw noncentral moment recursion, including a two-link polynomial with mixed terms. Replacing $6t$ by $4t$, removing the mixed term or dropping the coloring parity is detected. The four-torus support counts are compared with the direct group average of fixed subsets. These tests do not evaluate the interacting Wilson spectrum.

The source search used [the prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round48.md), TS48 §1, [TC48 §1](tscritic48.md) and [H17.3](heat17.md). Main code search for “Wilson cubic multiaffine” and open PR search for “Wilson” and “multiaffine” returned no matches. The targeted literature screen on polynomial transfer lower bounds and Gaussian noise included Martin Lüscher's [1977 positivity paper, DESY abstract](https://bib-pubdb1.desy.de/record/396349) and the different three-dimensional bounded-coupling problem listed in the round prior. The quantitative argument uses the displayed Gaussian seam, conditional one-link estimates and the elementary product decomposition above. The diagnostic is separate from the derivation.

The next task is a projected Wilson upper at the very same parameters or an obstruction there. For instance a uniform estimate $B_j\le 2+o(5000^{-4j})$ would suffice under the stated matching inputs. At slack of a fixed power of $L^{-1}$, (5) alone does not pay for the error. Neither an estimate on the full continuum construction nor a solution of the mass-gap problem follows from these one-step lower bounds alone.

