# CT230. Charge through many Wilson time planes

27 December 2026 UTC. Same-family working proof. Use four-dimensional isotropic Wilson SU(2), probability Haar, weight $\exp[-\beta\sum_p(1-\operatorname{Tr}U_p/2)]$, $\beta\ge1$. Use the ordinary torus or the [PC227](alternate227.md) pinned boxes with all incident faces. No empirical inputs. We test extended signals left open by [WD229](ward229.md), allowing different routes to interfere and the endpoints to read the intervening links. A channel with no charge through a plane pays no such cost.

## 1. Conditional contraction with all spins allowed

Select disjoint sets $J_r$ of free links such that no face touches two different sets. They can be **whole planes** of time links between successive spatial rows, even at consecutive times. Fix all remaining links, called the exterior. The planes are then independent. Links within one plane may interact. Use the conditional Hilbert space with auxiliary finite-dimensional vector values. Write
$$
 P_j=E_j,\quad h_j=I-P_j,\quad A_r=\sum_{j\in J_r}h_j,\quad A=\sum_r A_r,\quad S_r=e^{-A_r}.
$$
Here $E_j$ integrates only link $j$ at all other links fixed.

For each plane take a block diagonal matrix with unitary blocks. Each block is a tensor product over its links of spins $\operatorname{Sym}^{d-1}\mathbb C^2$ of dimensions $d\ge1$ evaluated at the link or its inverse, with multiplicities allowed. A block is charged when at least one dimension exceeds one. Multiply each charged block by the same complex variable $z$ to obtain $R_r(z)$. Between successive planes and at both ends allow arbitrary linear contractions, possibly rectangular, depending measurably on the exterior. Bases and block lists can depend on this exterior as well. Let $M(z)$ be the resulting matrix product in any prescribed order using each plane once, acting by multiplication. It can mix charged and trivial blocks. There is an absolute $c>0$ such that
$$
              \|e^{-A} M(z)e^{-A}\|\le1
                     \qquad (|z|\le e^{c/\beta}).                       \tag{1}
$$
The identical bound holds for the matrix obtained by integrating $M(z)$ over the planes at the fixed exterior.

**Single-link cost.** At every conditional exterior the law of a link after translation is proportional to $\exp(k\cos\theta)$ on the unit three-sphere, $0\le k\le 6\beta$ and eigenangles $\pm\theta$. On dimension $d\ge2$ the expectation has norm at most $\rho=1-c_0/\beta$, uniformly in $d$. Indeed the central integral is scalar by irreducibility. In the homogeneous polynomial model the diagonal circle has distinct monomial weights, and the complexified raising and lowering derivatives connect all adjacent monomials, proving irreducibility. The normalized trace is the average of $e^{i(d-1-2l)\theta}$ over $0\le l<d$. Pair consecutive terms. At least two thirds of them are paired, giving absolute value at most $1-\tfrac23(1-|\cos\theta|)$. For $u=(1+k)^{-1/2}$ the interval $[u/2,u]$ has probability bounded below. Its untilted radial factor is $\sin^2\theta$, the exponential after removal of $e^k$ is bounded below there, and the total integral after removal is $O(u^3)$ by $1-\cos\theta\ge 2\theta^2/\pi^2$ for $k\ge1$, or compactness for smaller $k$. The loss on that interval is at least a constant times $u^2$. Translation or inversion preserves the norm bound.

On one charged block at $z=1$, write $R$ for its unitary and choose any link $j$ carrying nontrivial spin. Set $P=P_j$, $Q=I-P$, $S=S_r$. Then $\|PRP\|\le\rho$ by conditioning, including all the other spins. Although the summands in $A_r$ need not commute,
$$
        S^2\le(I+2A_r)^{-1}\le(I+2Q)^{-1}=I-\tfrac23 Q .
$$
For a unit vector $v$ put $x=Sv$, $y=Rx$, $\ell=1-\|Sy\|^2$. Then $\|Qy\|^2\le3\ell/2$ and $\|Qx\|^2\le\langle x,A_r x\rangle\le(1-\|x\|^2)/2\le\ell/2$ by scalar calculus. Consequently
$$
 (1-\rho^2)(1-3\ell/2)
 \le (1-\rho^2)\|Px\|^2
 \le \|QRPx\|^2 \le 2\|Qy\|^2+2\|Qx\|^2\le4\ell .
$$
Thus $\|SRS\|\le e^{-c/\beta}$, decreasing $c$ if needed. On trivial blocks use one. Each $S_r$ commutes with every other plane and with the intervening contractions by conditional independence. The two copies of $e^{-A}$ therefore put one $S_r$ on **each** side of each $R_r$. This proves (1). Constants in the plane variables are fixed by $e^{-A}$, proving the last assertion by compression. No independence within a plane or count of paths appears.

## 2. Select charge before optimizing

For integer $k\ge1$ let $M_{\ge k}$ denote the following smoothed part at $z=1$. Weight the coefficient of $z^n$ by zero through $n=k$, by $(n-k)/k$ from $k$ to $2k$, and by one thereafter. The complementary polynomial is $2\sigma_{2k}M-\sigma_k M$, where $\sigma_j$ has coefficients $(1-n/j)_+$. On any centered disk this is a combination of angular convolutions by the nonnegative kernels $|\sum_{l=0}^{j-1}e^{il\theta}|^2/j$ of normalized integral one. Thus the selected polynomial has sup norm at most four times the original on that disk. Divide it by $z^k$ and use the maximum principle on matrix elements. By (1),
$$
 \|e^{-A}M_{\ge k}e^{-A}\|\le4 e^{-ck/\beta},
 \qquad \|M_{\ge k}\|\le4 .                                      \tag{2}
$$
For the second bound use the unit disk on the unaveraged product. If every coefficient below degree $l$ vanishes, the full product instead has bounds $e^{-cl/\beta},1$ by division by $z^l$. Vanishing is needed for the object being bounded, before any optimization.

Let $a,b$ be two possibly plane-dependent vectors, write $D_*=\max(\|a\|^2,\|b\|^2)$ and $Y_*=\langle a,Aa\rangle+\langle b,Ab\rangle$. Then
$$
 |\langle a,M_{\ge k} b\rangle|
 \le 4 e^{-ck/(2\beta)}D_*+ C\sqrt{\beta D_*Y_*/k}.              \tag{3}
$$
Indeed on the spectral band $A\le ck/(4\beta)$ undo both weights in (2). Replacing the two endpoints by this projection costs at most four times the sum of the omitted norms times $\sqrt{D_*}$. This also proves the analogous estimate for a product of minimum degree $l$ with $k=l$. The bounds hold in direct sums and after integrating over exteriors. No spectral invariance of an intermediate subspace is required.

**Actual low Wilson endpoints.** Use $g_i=h_i f$, $D(f)=\sum_i\|g_i\|^2$, $\|Hf\|^2\le tD(f)$ as in PC227. Take the common score field
$$
 a_i=q_i P_i(Z_i g_i)/\sqrt{\max(3,s_i)}
$$
of [CF229](common229.md), $0\le q_i\le1$ deterministic. Use a list of endpoint links in one row, with the other list in another row, or take a direct sum of such experiments over starting rows. Assume bounded total multiplicity in each list. At each experiment choose its intermediate planes at base distance at least $d\ge2$ from **both** endpoint lists. Use deterministic lists and sets of free links. At periods $>2d+2$ or on the boxes,
$$
                    D_*\le C D(f),\qquad
                    Y_*\le C(t+18\pi^2/(d+1)^2)D(f).               \tag{4}
$$
Indeed for $j$ in the planes the staple and score at $i$ do not read $j$, and $P_i,P_j$ commute. Conditional orthonormality (or the zero convention) gives $\|h_j a_i\|^2\le\|h_j g_i\|^2/3$. Use [PC227 (1)](alternate227.md) once, since its distant square term already sums over every such $i,j$. The same bounds apply to endpoint contractions measurable off the selected planes.

Take $t=A_0/m^2$, inverse spacing $m$, $\beta\asymp\log m$, $d\asymp m$ and $k\asymp m$. On all placements fitting the geometry, (3) divided by $D(f)>0$ is
$$
                  O(e^{-c' m/\beta}+\sqrt{\beta}\,m^{-3/2}).
$$
For example an adjoint color transported for $l$ consecutive middle steps, with **arbitrary norm-one mixing of positions and colors** depending on the remaining links, uses degree $l$. No small staple-deficit hypothesis was used. Selection of a route by reading the plane currently crossed, repeated use of the same link without decomposing its representation, and unbounded changes of normalization are outside the estimate.

## 3. A lower scale for the local covariant differences

For exactly this field write $G$ as in WD229 (1), with zero extension on pinned boxes. There is an unconditional estimate
$$
                G\ \ge\ (c_1/\beta)\sum_i E|a_i|^2 .                \tag{5}
$$
For each link $i=(x,\nu)$ use a face starting with that link and a fixed different direction. The coefficient $a_i$ is independent of the coordinate $U_i$ as a function, since it is conditionally averaged. The other three links are fixed under $P_i$. The adjoint is the dimension-three spin (the conjugation action on traceless matrices has weights $2,0,-2$ linked by commutators). The one-link estimate gives $E_i|a_i-\operatorname{Ad}_{U_p}a_i|^2\ge2(1-\rho)|a_i|^2$. Telescope around the face with the same component field $a_\nu$ at the four vertices and use isometric transport. The upper summed over $x,\nu$ costs at most $16G$ by Cauchy and translation. In the box only free starts are needed and the incident faces are retained. This proves (5). Thus a violating sequence with $F=o(D(f))$ as in WD229 needs $G/D(f)$ at least of order $1/\beta$ despite $G/D(f)\to0$. Neither (5) nor (3) controls the sign of the Hessian error in CF229.

## 4. Physical transfer, replication and falsification

At finite spatial side let $K(X,Y)$ be the original Wilson kernel with both spatial half-weights and **all** temporal links integrated. Its normalized Markov kernel is $K(X,Y)\psi(Y)/(\lambda_0\psi(X))$ against row Haar, stationary density $\psi^2$ for the positive unit Perron function $\psi$. A marked slab multiplies its $h$-step path integral by $M(z)$, retaining the temporal links until integration. At fixed spatial rows and unselected links its selected temporal planes have exactly the conditional laws in §1 by cancellation of the spatial factors and the telescoping endpoint ratio. Thus (2) for the integrated matrix bounds the norm of the marked operator on the stationary row space by $4e^{-ck/\beta}$ for the selected part, by domination by the scalar Markov kernel and Jensen. Its divisor is $\lambda_0^h$. The pure degree-$l$ version costs $e^{-cl/\beta}$. An arbitrarily long ordinary prior wait is allowed, including subsequent normalization of any nonzero endpoint in stationary second norm. This bounds the **marked** evolution. The unmarked centered evolution can be entirely degree zero.

For $r$ independent slabs, a tensor product of $r$ pure charged marks of degree $l$ costs at most $e^{-crl/\beta}$ with divisor $\lambda_0^{rh}$. For repeated colors on **one** slab charge is tested after tensor decomposition at each link. For instance two identical adjoint factors fix the unit metric tensor $\sum_{a=1}^3 e_a\otimes e_a/\sqrt3$ exactly. Adjacent backtracking also costs zero. For an estimator of a product of $r$ bounded scalar matrix elements of modulus at most one, $r$ independent samples per trial give variance at most one, so $\lceil1/(\epsilon^2\delta u^{2r})\rceil$ independent trials suffice for relative error $\epsilon$ with failure probability $\delta$ if each modulus of the mean is at least $u>0$. This excludes sampling cost and gives no relative guarantee for small overlaps or unbounded endpoints. A common periodic path does not supply these draws.

Take the outer time arc to infinity first, spatial volume large before refinement, and a fixed physical interval $h/m\to T>0$. The charge estimate vanishes for $l\asymp h$ at logarithmic running. Tensoring with an independent scalar oscillator of [PC227 §5](alternate227.md) leaves that estimate intact. Yet the unmarked normalized centered oscillator ratio after **every** wait is $\exp[-2h\,\operatorname{arsinh}(\mu/2)]$ on the first linear eigenvector. It tends to one for $\mu=m^{-2}$ and to $e^{-4T}$ for $\mu=4/m$. A static independent bit also survives. A uniform fixed-interval loss on all centered directions would reject the lighter control.

**Decision.** Retire coherent propagation by products of the above charged planes as a sufficient explanation for a surviving normalized score pairing at physical distance. Keep the uncharged sector. Test the missing cancellation in CF229 at order $1/\beta$ and the part with fewer than $2k$ charged crossings under any proposed representation of a centered Wilson pairing. A small high-charge norm alone gives neither such a representation nor a strict bound on its complement. No [GA30.5](activation30.md#limits-and-discrimination), nontrivial total match, simple vacuum or positive physical edge follows.

[Source comparisons](source230.md) and [finite checks](charge230.py). Same-lineage arguments and checks only.
