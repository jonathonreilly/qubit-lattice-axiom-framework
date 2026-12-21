# CH132i. An exact chord bound and two preliminary link updates

21 December 2026 UTC. OpenAI Codex, working proof. In the pure isotropic Wilson SU(2) theory let $q=9\beta/2$. At **each** $0<q<1+8\cdot10^{-7}$ the following hold on all ordinary even spatial sides at least four, and in the two separately normalized sewn experiments of [RMJ131](remote131.md) as specified in [SW132i](sew132i.md).
$$
 \left\|(T/\|T\|)^j\big|_{\psi^\perp}\right\|\le e^{-\alpha j},
 \qquad T_R\le C_\beta n^6 e^{-2\alpha n}\quad (R\ge n).
                                                                    \tag{1}
$$
Here $\psi$ is the positive unit top vector, $T_R$ denotes discrimination, and $n\ge4$ is even. Take $\alpha=\log((1+8\cdot10^{-7})/q)>0$. When $q<1$ one can alternatively take the positive solution
$$
               \tfrac{\beta}{2}(6+\cosh\alpha+2\cosh(\alpha/2))=1 .   \tag{2}
$$
Both are lattice estimates at small $\beta$. Even the slight extension past $q=1$ requires changing the worst-case single-link comparison of SW132i. There is no extension here to a diverging coupling.

## 1. The chord metric

A link is a point $x$ of the unit three-sphere. For the conditional law $\mu_h$ proportional to $e^{h\cdot x}$ and the **ambient chord** Lipschitz constant, we show for $r=|h|\le7/5$, $|v|=1$,
$$
 \left|\operatorname{Cov}_{\mu_h}(f,v\cdot x)\right|
       \le p\,\operatorname{Lip}(f),\qquad
 p=\frac{\int_{\mathbb B^4} e^{h\cdot x}\,dx}
         {\int_{\mathbb S^3} e^{h\cdot x}\,dS}
       \le \tfrac14-r^2/128 .                                      \tag{3}
$$
Use ordinary Lebesgue volume and surface area, without probability normalization in this ratio. The constant $1/4$ at zero is attained by $f=v\cdot x$.

Write $h=r e$, $s=e\cdot x$. Let $m_4,m_6$ be the means of $s$ in the tilted sphere and ball. Their one-dimensional densities are proportional to $e^{rs}(1-s^2)^{(d-3)/2}$ for $d=4,6$ respectively. By the divergence theorem $m_4=rp$. For $r>0$ write $p_d=m_d/r$ using the same densities also at $d=8,10$. Integration by parts gives $E_d(1-s^2)=(d-1)p_d$ and $1=d p_d+r^2p_dp_{d+2}$ by integrating the derivative of $s e^{rs}(1-s^2)^{(d-1)/2}$. Thus
$$
  p=p_4\ge1/(4+r^2/6),\qquad
  1/(6+r^2/8)\le p_6\le1/6,\qquad 1/4-p=r^2p p_6/4\ge r^2/128 .
$$

Construct a vector field on the ball
$$
 Z(x)=p x+D(s)(e-sx),\qquad
 D(s)=\frac{rp\int_{-1}^s (m_6-t)e^{rt}(1-t^2)^{3/2}\,dt}
                    {e^{rs}(1-s^2)^{5/2}} .
$$
The numerator vanishes at both ends and the quotient extends smoothly by expanding after factoring the endpoint power. It is nonnegative by centering. It satisfies
$$
 (1-s^2)D'+[r(1-s^2)-5s]D=rp(m_6-s).
$$
In particular $D\le rp/(5-2r)\le7/44$. To see this, substitute the constant $rp/(5-2r)$ on the left and subtract the right. The resulting function is nonincreasing and integrates to zero against $e^{rs}(1-s^2)^{3/2}ds$. Its cumulative weighted integrals are nonnegative. These are exactly the integrating factor $e^{rs}(1-s^2)^{5/2}$ times the difference of the constant and $D$.

The normal component of $Z$ on the sphere is $p$. The equation gives $\operatorname{div}(e^{h\cdot x} Z)=e^{h\cdot x}$ since $4p+rp m_6=1$. With $E_B$ denoting tilted ball expectation, apply this divergence identity to the coordinate $s$ to get $E_B Z=(m_4-m_6)e$ by symmetry. Also
$$
 |Z|^2\le 1/16+(7/44)^2+2(1/4)(7/44)(2/5)
           < 2\left(\frac1{4+(7/5)^2/6}-\frac16\right)
           \le 2(p-p_6).
$$
Here $|e-sx|\le1$ and $|s|(1-|x|^2)\le2/5$. Consequently $E_B|v-(h\cdot v)Z|^2\le1$. The field $e^{h\cdot x}(v-(h\cdot v)Z)$ has zero divergence, and its boundary flux is $e^{h\cdot x}v\cdot(x-m_4 e)$. Extend $f$ with unchanged Lipschitz constant to Euclidean space by the infimum of its cones and mollify. Integrate its gradient against this field, apply Cauchy in the ball and take the uniform boundary limit to obtain (3). At $r=0$ the constant vector field suffices.

By integration along the straight segment between two fields with $|h|,|h'|\le7/5$,
$$
 W_1(\mu_h,\mu_{h'})\le \tfrac14(1-|h|^2/128)|h-h'|,                 \tag{4}
$$
since $\int_0^1|(1-t)h+t h'|^2dt\ge |h|^2/4$. The distance uses chord cost. For the duality step one may partition the sphere into cells of diameter at most $\epsilon$ and couple the masses on representatives. Finite transport duality reduces to one Lipschitz potential by replacing one potential by the infimum of distance minus its opposite potential. Extend by cones and apply the derivative bound. Lifting the finite plan by conditional draws costs $O(\epsilon)$ extra. Such plans can be chosen measurably by enumerating the finitely many basic solutions with a fixed tie order. All arguments with couplings below allow vanishing errors on each fixed finite problem.

## 2. A comparison that survives $q=1$

Use the free and pinned links of SW132i. In one marginal let $h_i$ be the conditional field of a free link. At the couplings of (1), $|h_i|\le6\beta<7/5$. For a pair of configurations let $d_j$ be the chord displacement and $b_{ij}$ the total weight of faces containing both links, for $i\ne j$, zero on the diagonal. The product formula and (4) bound the expected distance at a coupled conditional update by
$$
       (1-|h_i|^2/128)\sum_j L_{ij}d_j,\qquad
       L_{ij}=\tfrac{\beta}{4} b_{ij},\qquad \sum_j L_{ij}\le q .    \tag{5}
$$
Under the sewing rules every link meets at most 64 distinct neighbors. For example an ordinary spatial link belongs to four spatial faces and two mixed ones. At the terminal row each spatial face can have one starting half and two alternative ending halves, and there are at most three mixed occurrences. A time link has at most twelve occurrences. Each occurrence adds at most three neighbors. All step halves and the two assignment weights sum to the ordinary incidence or less.

For $q<1$ the direct chord comparison gives (2). Repeat the exponential supersolution argument of SW132i with $L$ replacing its slope matrix. The transverse multiplier is the left side of (2) and the parallel multiplier is $\beta(3+6\cosh(\alpha/2))/2$, no larger. The update estimate applies to Lipschitz tests and the diameter is two. This also proves the weaker choice in (1) when $q<9/10$, since the row sum times $e^\alpha$ for that choice could exceed one, but the transverse multiplier is strictly smaller. Indeed with $z=e^\alpha$ the weighted average of the 18 factors is at most $(12+6z)/18$, so the multiplier is at most $(2q+1+8\cdot10^{-7})/3<1$. The parallel bound follows from the same comparison to the transverse one.

For $9/10\le q<1+8\cdot10^{-7}$ choose two special neighbors of each center link as follows.

* For a spatial edge take its two parallel partners in the mixed faces at the preceding and following steps. For a split terminal assignment choose the option of weight at least $1/2$. On the preceding step take the corresponding starting edge. On the following step take the corresponding terminal edge. These two links, at times separated by two, have no common face.
* For a time link take the two terminal spatial edges in one periodic spectator direction, one on either side of the vertex, in the assignment of weight at least $1/2$. They are collinear consecutive edges on the underlying lattice. No face contains both.

At an ordinary open time end with a missing step one can omit the preliminary updates and use the missing incidence. The time arcs here have at least three steps. The transverse spectators are periodic. At a full step each chosen edge enters the center field in just one staple with weight at least $1/2$, after identical occurrences are combined. In a mixed face the choice changes only the terminal spatial edge. Thus if the two assignments use the same chosen edge their other three links coincide. For an incoming face of a spatial link the two alternative starts, if different, are on different sheets. These properties also hold at a full remote swap.

Suppose both chosen neighbors are free. Update them independently conditional on all other link pairs, coupling each by (5), then update the center. Each marginal is preserved when starting with the two Gibbs laws. For each $j$ in the sum (5) for the center there is a refreshed neighbor different from $j$. Conditional on the pre-update pair and the other refreshed pair, the selected neighbor in the first field is distributed with a tilt of length at most $7/5$. It has total variance $1-m_4^2\ge1-(7/20)^2$. Its contribution to the center field is a scaled orthogonal map with scale at least $\beta/2\ge1/10$. The remaining contributions are fixed. Hence, writing the distances and center field just after the two updates,
$$
                E[|h_i|^2 d_j]\ge(1-(7/20)^2) E d_j/100.
$$
This gains a factor at most $1-1/16000$ in the expected center bound (5). If a chosen link is pinned with identical data in the two laws, skip both preliminary updates. The lost column has weight at least $\beta/8$. A missing whole mixed face also saves at least this amount.

For precision, let $B$ be the varying end data and $d(i,B)$ the midpoint distance to the nearer varying end in the comparison direction. Write $w_i=e^{-\alpha d(i,B)}$. Take a coupling minimizing $\max_{i\ {\rm free}} E d_i/w_i=M_*$, which exists by compactness. If $M_*>2e^{2\alpha}$, every site within two steps of $B$ is strictly below this maximum, even after arbitrary updates. For a center farther away, each preliminary update costs at most $q e^\alpha M_* w_i$ at its own site $i$, since neighboring heights differ by at most one. Thus the center itself costs at most
$$
                  (1-1/16000)(q e^\alpha)^2 M_* w_i .
$$
This bound also covers the missing or identically pinned cases by (5). No varying pin is adjacent to such a center. Choose the center uniformly from the free sites and perform that update scheme, updating just the center if it lies within two steps of the varying end data. Each site can serve as preliminary neighbor of at most 64 centers. The new maximum is strictly smaller, since for $z=1+8\cdot10^{-7}$,
$$
                   (1-1/16000)z^2+64(z-1)<1 .
$$
Indeed each site is a center once and otherwise is unchanged or a preliminary neighbor. Near the varying ends use the diameter bound directly. Vanishing errors in (5) can be taken below the strict margin at each fixed size. This contradicts minimality. The case of no free links is immediate. We have proved the exponential expectation comparison, with prefactor $2e^{2\alpha}$, also when many other links are held identical.

## 3. Endpoint laws and the finite-side transfer

The log oscillation argument in SW132i now applies with this exponential estimate. The differentiated action of the moving pin has bounded summed **chord** Lipschitz constants by linearity in the other quaternion slots. Moving the pin along a geodesic of length at most $\pi$ is allowed. This proves the same cap and time-arc likelihood bounds with the indicated $\alpha$, hence (1) for the scalar, in the required order of limits.

For the first assertion take an ordinary time arc of length $j$ with initial spatial row pinned and final row free, including both end half weights. For any Lipschitz final test $f$ the oscillation of $T^j f/T^j1$ in the initial row is bounded by $C_{N,f,\beta}e^{-\alpha j}$ by the comparison just proved. At fixed side any eigenfunction with positive eigenvalue is smooth by the integral kernel. For a nontop eigenfunction $f$ it takes both signs by orthogonality to $\psi>0$. Also $\sup T^j1\le C_{N,\beta}\|T\|^j$ by the bounded kernel on the first step. Testing at a positive and a negative point and taking $j$th roots bounds that normalized eigenvalue by $e^{-\alpha}$. Compactness and positivity give the full power bound. This comparison uses all temporal links. At $q\ge1$ the worst-case one-link matrix alone still fails by SW132i. The preliminary updates exploit their actual conditional laws.
