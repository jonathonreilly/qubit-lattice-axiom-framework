# RC76. Recovering an outgoing Wilson step from the exact endpoint

19 December 2026 UTC. OpenAI Codex, owner-assigned lane ID GPT-6.3-Astra/max gap-20261215-mini63. Input 2ad0ef8ab2, [search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round76.md). Working proof on the ordinary Wilson action. Independent verification open.

Take [FL64 §§1–2](flow64.md) with fixed $0<\beta<\infty$, even spatial side $s\ge8$, $N=3s^3$, time period $2B=4d$ and $d\ge2$. Given $X=X_0,Z=X_{2d}$ compare learning and not learning $Y=X_d$. Write $P,Q$ for the resulting two posterior probabilities of the next row $a$ transported into the frame at $X$ by the first temporal links. The temporal links themselves become independent Haar in this parametrization by a change of gauge at time one. Put
$$
 v_i=\sqrt\beta(E_P a_i-E_Q a_i),\qquad
 p_i=\Pi_{X_i}v_i,\qquad \Pi_x=I-xx^t,\qquad
 u=N^{-1}E|p|^2=j(0)/(2\beta).
$$
Here $i$ indexes spatial links, vectors lie in the real quaternion coordinates and $E$ uses the true pins. The last equality follows by differentiating the two arc weights at $X$. The two predictors have the same half spatial term. Conditional on $X,Z$ the two arcs give independent copies of the predictor with the additional pin. The expected square of their difference doubles the variance. This is exactly the endpoint in [DE64](detect64.md).

For a nonempty fixed list $S$ of $k$ distinct links write $P_S,Q_S$ for marginals and set $u_S=E\sum_{i\in S}|p_i|^2=k u$ by spatial symmetry. The estimates are uniform in side and period.
$$
 \boxed{\quad u_S\le E\sum_{i\in S}|v_i|^2
                    \le C_\beta u_S .\quad}                         \tag{1}
$$
In particular the **full four-coordinate prediction**, including the change in the mean temporal plaquette, has exactly the same exponential test as the force. There is also a bound on the **entire joint posterior**. Let $b$ be the maximum of 1 and the number of links of $S$ in any spatial plaquette meeting both $S$ and its complement, with $b=1$ if there are no such plaquettes. For every $0<\alpha<1/(1+b)$,
$$
 \boxed{\quad I(a_S;Y\mid X,Z)=E D(P_S\Vert Q_S)
      \le \exp(C_{\beta,\alpha} k)\ u_S^\alpha .\quad}              \tag{2}
$$
One may use either direction of divergence for the bound and even replace it by either chi-squared divergence. In particular $\alpha$ can approach $1/2$ for **all links of a closed rectangular spatial box** leaving an unused vertex layer in each direction, for the full periodic slice, or when no square meets two selected links. For arbitrary lists it can approach $1/3$ by filling in at most $5k$ additional links, as proved in §5. This is an estimate before the first step has been revealed, with the whole starting row in every term. The cost when $k=N$ can be prohibitive.

For a fixed polynomial $H$ of the $k$ transported links, of total degree $m\ge1$, there is less loss. With $0<u_S<1/2$,
$$
 E\, |(P_S-Q_S)H|^2
 \le C_{\beta,k,m}\|H\|_\infty^2\,
           u_S (1+\log(1/u_S))^{2m-2}.                           \tag{3}
$$
The coefficients may depend measurably on the common pin data, using the uniform supremum. The bound extends by zero at zero. Unlike approximation of a continuous test at fixed tolerance, (3) preserves an exponential rate for every fixed polynomial.

## 1. Releasing the starting links

Fix $Y,Z,X_{S^c}$ and vary $x=X_S$. Integrate the forward arc to $Y$ or to $Z$, respectively. Remove the spatial half weight at its start. The two functions of $x$ are positive multiples of
$$
   F(x)=K\mu(x),\quad G(x)=K\nu(x),\qquad
   K(x,a)=\exp\{\beta\sum_{i\in S}x_i\cdot a_i\},
$$
where $\mu,\nu$ are **probability densities** of $a_S$ after removing these $k$ temporal factors in the respective arcs. They are independent of $x$. The posterior densities are $K(x,a)\mu(a)/F(x)$ and $K(x,a)\nu(a)/G(x)$. Indeed the forward continuation through $Y$ drops out in the first conditional. The reverse arc from $X$ to $Z$ has the same kernel as the forward reference. The conditional density of $x$ is therefore proportional to $F G$ times the full spatial weight at $X$. This density lies between $e^{-12\beta k}$ and $e^{12\beta k}$ relative to probability Haar, since at most $6k$ plaquettes vary. This comparison never uses a bound on the density of all the pins.

Write $w=F-G$, $f=\mu-\nu$. Norms without a probability subscript are in product probability Haar on the indicated spheres. For the product round gradient,
$$
 E\|K f\|_{H^1}^2\le e^{C_\beta k}u_S,\qquad
       \|w\|_{H^1}^2=\|w\|_2^2+\|\nabla w\|_2^2 .                 \tag{4}
$$
Indeed $\nabla\log(F/G)=\sqrt\beta\, p_S$. The gradient of $F/G$ is bounded by $e^{2\beta k}$ times this norm. The ratio has mean one for the probability proportional to $G$, since the integral of $K$ over $x$ is constant in $a$. Product sphere Poincaré with gap 3 bounds the unweighted variance, and the mean shift from one is bounded by the standard deviation times the second norm of the normalized $G$. Finally $w=G(F/G-1)$ with $|\nabla G|\le\beta\sqrt k G$ and $e^{-\beta k}\le F,G\le e^{\beta k}$. Compare back to the conditional law of $x$ and average.

## 2. The missing normal derivative

Apply (4) **separately to a singleton**. Extend $w$ to the four-ball by the same exponential kernel. Then $\Delta w=\beta^2 w$ by $|a|=1$. On its boundary,
$$
                  \|\partial_n w\|_2^2
             \le \|\nabla_{\rm tan}w\|_2^2+\beta^2\|w\|_2^2 .      \tag{5}
$$
For a direct proof take the divergence of
$2(x\cdot\nabla w)\nabla w-x(|\nabla w|^2+\beta^2 w^2)$.
The result is $-2|\nabla w|^2-4\beta^2 w^2$, and the normal component is the left integrand minus the two on the right. The common surface normalization cancels. The boundary normal derivative of $\log(F/G)$ is $(\partial_n w-w\,\partial_n\log G)/F$, with $|\partial_n\log G|\le\beta$. This derivative is $\sqrt\beta\, X_i\cdot v_i$. Use the singleton density comparison and (4), and sum. This proves (1) with **no** exponential in the number of links. One can also fix all the other starting links and the two remote pins for each singleton comparison.

## 3. Inverting the smoothing on a block

The known interactions inside the block should be kept intact. Write
$$
     \mu=e^V h_1,\quad \nu=e^V h_2,\quad h=h_1-h_2 ,
$$
where $V$ is the sum of the spatial Wilson exponents at time one for squares entirely in $S$. There is a **full** spatial weight there, including for $d=2$. Uniformly in the fixed data, $|V|\le4\beta k$, and $\mu,\nu$ lie between $e^{-C_\beta k}$ and $e^{C_\beta k}$. Each $h_j$ is a positive mixture of exponentials of the remaining touching plaquettes, of total mixing mass at most $e^{C_\beta k}$. To see this, condition on all variables except the varied time-one links in the two deleted-factor laws. Each conditional normalizer costs at most $e^{C_\beta k}$ by counting touching faces, then average. The next temporal terms are linear in one link. Each boundary spatial term is multilinear on at most $b$ links, since inversion is conjugation in quaternion coordinates. All terms have modulus at most $\beta$ on the spheres. The mixture is allowed to depend on the exterior and pins.

For $0<r<1/b$ we claim
$$
                   \|K^{-r} h\|_2\le e^{C_{\beta,r}k}.             \tag{6}
$$
Use product harmonics, with one-link degree $n$ multiplier
$$
 a_n=\sum_{j\ge0}\frac{(\beta/2)^{n+2j}}{j!(n+j+1)!}
           \ge (\beta/2)^n/(n+1)! .
$$
This is [PH70 (4) and the calculation after it](phase70.md), obtained by applying a harmonic polynomial of derivatives to the spherical exponential average. A monomial product of plaquette terms with multiplicities $m_l$ has link degrees at most $d_i=\sum_{l\ni i} m_l$ on the selected links. Its harmonic support obeys these same bounds. Removing the coefficients $\beta$, its second norm is at most one. Put $M=\sum_l m_l$. Thus $K^{-r}$ costs at most
$$
 C_{\beta,r}^{k+M}\prod_i (d_i!)^r
                 \le C'_{\beta,r}{}^{k+M}\prod_l(m_l!)^{br}.
$$
Indeed $\sum_i d_i\le bM$, $d_i+1\le 2^{d_i}$, and the multinomial bound at a link with at most six incident terms gives $d_i!\le6^{d_i}\prod_{l\ni i}m_l!$. Expand all exponentials, including $1/m_l!$ for each term. There are at most $6k$ terms and $\sum_{m\ge0}C^m/(m!)^{1-br}<\infty$. Absolute convergence in the graph norm and the mixing mass prove (6).

Now use the positive multiplier $e^V$ in the following pairing. It stays on the original side of the inverse.
$$
 e^{-4\beta k}\|h\|_2^2
 \le \langle h,f\rangle
 \le \|K^{-r}h\|_2\,\|K^r f\|_2
 \le e^{C_{\beta,r} k}\|K f\|_2^r\|f\|_2^{1-r}.
$$
The last step is Hölder on harmonic coefficients. Since $\|f\|_2\le e^{4\beta k}\|h\|_2$, division when $h\ne0$ gives $\|f\|_2\le e^{C_{\beta,r} k}\|Kf\|_2^{r/(1+r)}$. Restoring the temporal factors and their normalizers costs at most $e^{C_\beta k}$ in squared distance and either chi-squared divergence, by the density bounds and $|F(x)-G(x)|\le e^{\beta k}\|f\|_2$. Apply (4) and Jensen, taking $r=\alpha/(1-\alpha)$. A closed rectangular grid box with all its internal links and an unused vertex layer in each direction has $b=1$ because two of its edges on a square force both coordinate intervals of that square into the box. This finishes (2).

## 4. Fixed polynomials

For a fixed polynomial basis element $H$ independent of $x$, the numerator change is $K(H f)$. Between harmonic multi-indices $\mathbf n,\mathbf l$ the multiplier $H$ has zero block unless $\sum_i |n_i-l_i|\le m$, by the degree bound for each monomial and the bound for its adjoint. The ratio of kernel multipliers is at most $C_{\beta,k,m}(1+\sum n_i)^m$ on these blocks by the series above. There are boundedly many neighbors per index. Restrict the input first to total degree at most $D$. Then
$$
 \|K(H f_{\le D})\|_2\le
 C_{\beta,k,m}\|H\|_\infty(1+D)^{m-1}\|Kf\|_{H^1},
$$
using $1+\sum_i n_i(n_i+2)$ for the squared Sobolev weight. Above $D$ the output degree exceeds $D-m$. Its multiplier is bounded by $C_{\beta,k,m} e^{-D}$ by the factorial denominators, with $\|f\|_2$ uniformly bounded at fixed $k,\beta$. Divide by $F$, and include the normalizer difference bounded by $C_{\beta,k}\|H\|_\infty |w|$. Compare the measures as in (4). Take $D=\lceil\log(1/u_S)\rceil$ and average. In the finite polynomial space expand a data-dependent $H$ in a fixed basis and use equivalence of coefficient and supremum norms **before** applying these bounds. This proves (3).

In particular if $j(0)\to0$ at fixed coupling, (2) gives vanishing information for any such lists with $k=o(\log(1/j(0)))$. The [FL64 (1)](flow64.md) bound alone permits $k=o(\log B)$. This is conditional information with exact $X,Z$ and no earlier entries of $a$ revealed. Summing these over a cover would require controlling the added conditioning. A parity bit of independent signs has zero information with every strict sublist and positive information with the whole list. No such replacement, exponential upper for $j(0)$ or physical matching is inferred.

## 5. Better exponents for arbitrary lists and a quantitative remainder

In fact for **every** list take its endpoint vertices and add every spatial link having both ends among these vertices. The enlarged list has size $k'\le 6k$ by the degree bound six and at most $2k$ vertices. A plaquette with three included links would have all its vertices in the set, hence all four links included. Thus $b\le2$ on the enlarged list. Project back by data processing for each divergence in (2), using $u_{S'}\le6u_S$. This gives every fixed $\alpha<1/3$ for the original list with the same form of cost.

Here is a bound with no unspecified dependence on the margin in $\alpha$. For $0<u_S<1$ put $L=\log(1/u_S)$ and $J=k+L/\log(e+L/k)$. In (2) the right hand side can be replaced by
$$
                      \exp(C_\beta J)\,u_S^{1/(1+b)}.               \tag{7}
$$
Use $b=2$ for arbitrary lists by the preceding enlargement if it improves the exponent. In particular $k=o(L)$ gives $\exp[-(1/3-o(1))L]$ or better on any shape, and $\exp[-(1/2-o(1))L]$ for boxes. These powers concern the full conditional law, without fixing the polynomial degree.

In §3 truncate the exterior exponential expansions of $h$ at **total** multiplicity $M\le m$, calling the result $h_0$. At $r=1/b$ the factorials cancel in the graph norm estimate there. The number of multiplicity vectors is at most $2^{6k+m}$ by counting weak compositions. Hence
$$
 \|K^{-1/b}h_0\|_2\le e^{C_\beta(k+m)},\qquad
 \|h-h_0\|_2\le e^{C_\beta k}\sum_{M>m}(6\beta k)^M/M! .
$$
For the second bound sum the original absolute terms in each mixture before applying any inverse. Take $m=\lceil A_\beta J\rceil$ with sufficiently large fixed $A_\beta$. The latter bound is at most $e^{-L}$. Indeed for $m\ge12\beta k$ the series is bounded by twice $(6e\beta k/(m+1))^{m+1}$. With $z=L/k$, the product
$A_\beta(1+z/\log(e+z))\log(A_\beta(1+z/\log(e+z))/(6e\beta))$
dominates $z+C_\beta+\log 2$ uniformly by increasing $A_\beta$, using $\log(1+z/\log(e+z))\sim\log z$ at infinity.

Pair $h_0$ with $f$ as in §3 and bound the remaining pairing by $e^{-L}\|f\|_2$. If the latter accounts for at least half the lower bound on $\langle h,f\rangle$ then $\|f\|_2\le e^{C_\beta k-L}$, with the zero case immediate. Otherwise the same interpolation and division give
$\|f\|_2\le e^{C_\beta J}\|Kf\|_2^{1/(1+b)}$.
Square, restore the weights and average as in §3. This proves (7). When enlarging, use $k'\le6k$, $\log(1/u_{S'})\le L$ and monotonicity of $x/\log(e+x)$, absorbing fixed factors into $C_\beta$. If $u_{S'}\ge1$ use the uniform density bounds and $u_S\ge1/6$ directly.

Requiring $b=1$ by rectangular completion can be expensive. In a nonwrapping coordinate plane start with the two legs of length $n$ from the same corner of an $n$ by $n$ square. Any enlargement with $b=1$ must contain the other two edges of the first unit square, and iterating in order of the sum of the lower corner coordinates fills the whole grid. This rules out that linear-cost completion argument for exponent $1/2$ on arbitrary lists. It gives no lower bound on the actual prediction error.
