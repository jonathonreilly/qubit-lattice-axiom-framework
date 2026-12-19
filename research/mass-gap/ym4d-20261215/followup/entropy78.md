# ME78. The plane information rate at each fixed lag as coupling grows

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [FG78](fixed78.md) and [two-slab][two] (721)–(724). Compare the lower in [AX78](aspect78.md) and [BF74](buffer74.md). Independent verification open.

## 1. Formula

Use any stationary infinite Wilson Gibbs state at each $\beta$. Use the three outgoing links per base, fine lattice units, natural logs, $dp$ probability Haar on the spatial Fourier cube $[-\pi,\pi]^3$. Write $w_i=e^{ip_i}-1$, $s=|w|^2$ in this note only, and $E(p)=2\operatorname{arsinh}(\sqrt s/2)$. For each fixed positive integer $j$,
$$
 \boxed{\begin{split}
 \lim_{\beta\to\infty}J_\beta(j)
   &=-3\int\log(1-e^{-2jE(p)})\,dp ,\\
 \lim_{j\to\infty}j^3\lim_{\beta\to\infty}J_\beta(j)
   &=\pi^2/240 .
 \end{split}}                                                     \tag{1}
$$
Spatial volume is taken first at each coupling. The fixed-lag limit is taken **before** increasing the lag. In particular the limiting residual in (722) goes to zero as $\beta$ grows by monotonicity and (1). No conclusion that the residual is zero at a fixed large coupling follows. The missing interchange matters for a positive physical rate.

We compute the entropy rate $h_{\mathcal T}$ of one plane or of the joint record on two planes, $\mathcal T=\{0\}$ or $\{0,j\}$, $m=|\mathcal T|$. Write $\lambda=\sqrt\beta$ and
$$
 G(p)_{ab}=\frac{e^{-E(p)|a-b|}}{2\sinh E(p)}
       \quad(a,b\in\mathcal T),\qquad u=(w_2,w_3)^{\mathsf T},
 \qquad B=|w_1|^2 I_2+u u^*,\quad D=I_2-u u^*/s .
$$
Ignore null frequencies in symbols. We will prove
$$
 \begin{split}
 h_{\mathcal T}
 &= m\,a_\lambda +\tfrac32\int\log\det(G\otimes B)\,dp+o(1),\\
 a_\lambda&=2\log(1/(2\pi^2\lambda^3))+3\log(2\pi e).
 \end{split}                                                       \tag{2}
$$
Use negative divergence to probability Haar. The two principal terms per base in $a_\lambda$ account for two free link coordinates and their six real Gaussian coordinates. The direction-one links on the selected planes jointly have product Haar law, by independent gauges on every finite subforest.

## 2. Blocking without a boundary divergence

Let $\mathcal A$ be **all** direction-one links on the selected planes. Write $W$ for the direction-two and direction-three links with bases in the spatial cube $[0,L)^3$ on these planes. Let $\mathcal N$ contain the same transverse links with first base coordinate $-1$ and the other two coordinates in $[0,L)$. Write $V=L^3$ and $\mathcal Z$ for all links of the selected planes other than $W$. At each coupling,
$$
       V^{-1}H(W\mid\mathcal Z)\le h_{\mathcal T}
                       \le V^{-1}H(W\mid\mathcal A,\mathcal N).    \tag{3}
$$
Indeed (723) conditions the entropy rate of the transverse links on the entire $\mathcal A$. Tile larger spatial cubes by these blocks. For the lower condition further on the full transverse complement of each tile. For the upper process successive layers of tiles in direction one, so the entering transverse row is known except at the very first layer. The latter loss vanishes at fixed $\beta,L$ by finite energy. No unscaled boundary links have been left in the comparison at the subsequent coupling limit.

For the upper, replace each transverse link by the plaquette variable in direction $12$ or $13$ **ending** at its first coordinate, starting one step earlier. At fixed $\mathcal A,\mathcal N$ this is triangular in that coordinate with product Haar Jacobian one. In each transverse row of the base square, the entire bottom graph at first coordinate $-1$ is connected through $\mathcal N$. Transport the plaquettes along the known direction-one lines and that bottom graph to a common root in each plane. These rotations preserve the reference. Pass to scaled principal logarithms. Their Lebesgue entropy contributes to the original entropy with an added log Jacobian at most $2mV\log(1/(2\pi^2\lambda^3))$, since the remaining factor per link is $\operatorname{sinc}^2(|x|/\lambda)\le1$ with $\operatorname{sinc}(r)=\sin(r)/r$.

At one common spacetime root the limiting law of these scaled plaquette logs has three copies of the compressed covariance
$$
                  T_L(G\otimes B).
$$
Here $T_L$ is compression of the convolution to the spatial cube. This follows by FG78 §1. For the $12,13$ components the numerator of the curvature projection is $B$ and integrating the temporal frequency gives $G$ as in AX78 (8). The one-step backward displacement of every plaquette is common. Changing each root to a common one between the two planes requires at most one extra rotation, which may depend on the field.

To handle this rotation, quantize it to operator distance $\delta$ on a net of size at most $(C/\delta)^9$, by covering its nine entries. Reveal the index at entropy cost at most $9\log(C/\delta)$, rotate the second list by that representative and drop the conditioning. For one plane omit the step. Work at fixed $L$ before taking the coupling limit. The resulting vectors have bounded second moments by FG78. In every subsequential joint weak limit they are within distance $\delta$ times the norm of the aligned Gaussian vector from that vector. Lebesgue entropy is upper semicontinuous along this sequence. Indeed write it as the cross entropy against a positive polynomial-tail probability density minus the divergence. The log grows only logarithmically, so bounded second moments give convergence of its expectations, and divergence is lower semicontinuous by its bounded continuous test formula.

For any $\epsilon>0$, use a centered Gaussian reference with the aligned covariance increased by $\epsilon I$. In a weak limit the extra cross entropy due to the pointwise rotation error is at most $C\delta V/\epsilon$ for $0<\delta<1$, by the bounded trace per site. The aligned expected quadratic term is at most the dimension. Combining these estimates gives
$$
 \limsup_{\beta\to\infty}(h_{\mathcal T}-m a_\lambda)
 \le \frac{3}{2V}\log\det(T_L(G\otimes B)+\epsilon I)
                +C\delta/\epsilon + 9V^{-1}\log(C/\delta).         \tag{4}
$$
No separate rotation was charged at each site. This is important for the constant in (1).

## 3. The opposite inequality with the exact transverse complement fixed

On the infinite lattice choose real linear extensions of arbitrary transverse link increments on the selected planes to one-forms in four dimensions. Direction one stays fixed on each of these planes. Thus the prescribed spatial increments there are $(0,v_2,v_3)$, with both transverse components fixed at every site. Off those planes include the normal links freely. First use finite-range, spatially translation-equivariant extensions, supported at finitely many times, given by convolution from the transverse data. Let $K_{\rm ext}(p)$ be their energy symbol for the quadratic form $\|dh\|^2$ in one color. For a transverse input supported in the tile the Gram matrix is $T_L(K_{\rm ext})$.

At fixed $L$ enclose the extensions of its individual coordinate vectors and the tile in the interior of a larger box. Put the fixed links of $\mathcal Z$ in that box together with the boundary graph. This union is connected since every direction-one line on a selected plane reaches the boundary. Choose a tree spanning it, using the boundary tree first, then extend to the box. The tree uses no link of $W$. Each extension was zero on the fixed union, so the gradient adjustment of FG78 is constant in potential there. It preserves all the prescribed increments, including on $W$ since its endpoints are in this union. The curls are unchanged. In particular their Gram is positive definite. A zero curl would be a gradient in the box, constant on the connected fixed graph, and could have no transverse increment on $W$.

Use FG78 §2 with these finitely many directions at once. Condition further on the exterior, boundary, tree data and the orthogonal remainder of the scaled chart in the curl metric, with the compact-event indicator as there. More explicitly the coefficients are obtained by applying the inverse Gram to the vector of inner products of $du$ with the chosen curls. The affine fiber has energy equal to the remainder energy plus the coefficient quadratic form with Gram $T_L(K_{\rm ext})$ in each color. The scaled tree-gauge logs of $W$ are a **translation** of these coefficients since the prescribed increments form the identity. The tree gauges are fixed under this conditioning. On the bounded event the conditional Lebesgue entropy of these logs tends uniformly to that of the corresponding truncated Gaussian. The log Jacobian differs from $2mV\log(1/(2\pi^2\lambda^3))$ by $o(1)$ there.

On the complement use only $\mathcal Z$ and the event status. The Haar density of $W$ given $\mathcal Z$ is at most $C_L\lambda^{6mV}$ by fixing all other links and using the maximum and ball argument of AX78 §2. Thus if the conditional probability of the bad event is $b$, its conditional entropy after subtracting the common log Jacobian term is at least $\log b-C_L'$ on that event. The weighted loss vanishes when the compact bound increases after the coupling limit, by tightness in the finite chart and $b\log b\to0$. Entropy decreases upon conditioning, so (3) gives
$$
 \liminf_{\beta\to\infty}(h_{\mathcal T}-m a_\lambda)
                  \ge -\frac{3}{2V}\log\det T_L(K_{\rm ext}).     \tag{5}
$$
In particular this argument has no reversed use of upper semicontinuity for a conditional entropy.

## 4. Optimizing the extension and taking determinants

The infimum of the energy at each nonzero spatial frequency gives the matrix
$$
                       K(p)=G(p)^{-1}\otimes D(p).                 \tag{6}
$$
Indeed let $a_t$ be the spatial vector at time $t$ and $b_t$ the forward normal component. The energy sums $|w\wedge a_t|^2+|a_{t+1}-a_t-w b_t|^2$ over $t$. The longitudinal increments can be cancelled exactly by $b_t$. The perpendicular part has energy summing $s|a_t^\perp|^2+|a_{t+1}^\perp-a_t^\perp|^2$. Its scalar inverse on the full time line has entries $e^{-E|a-b|}/(2\sinh E)$ by the second difference equation. For specified values at the chosen times the minimizing function is the corresponding combination of inverse columns, with coefficients obtained by $G^{-1}$. The squared metric on the two prescribed components after perpendicular projection is exactly $D$. Longitudinal components can be chosen zero except at the prescribed times. This proves (6).

For approximation first minimize with all unknowns outside a finite time interval zero and a small positive multiple of the squared norm added. The resulting map from the prescribed values is continuous in $p$ by strict positivity, with the reality symmetry at $-p$. Increase the interval and decrease the added coefficient. The unpenalized energies converge pointwise at $s>0$ to (6) by truncation of the minimizing sequence just described, and are bounded above by a fixed constant for each unit input by using zero free coordinates. Approximate each finite map uniformly by trigonometric polynomials with reality symmetry, leaving prescribed coordinates exact, to get extensions as in §3. Choose the error small enough that the energy matrices differ by at most the reciprocal of the sequence index. This gives bounded symbols converging pointwise almost everywhere to $K$.

For any bounded positive matrix symbol $A$ and $\epsilon>0$,
$$
       V^{-1}\log\det(T_L(A)+\epsilon I)
                       \longrightarrow\int\log\det(A+\epsilon I)\,dp .
$$
For a trigonometric polynomial symbol use normalized traces of powers. Only a fixed-width boundary is missed in each fixed power. For general symbols approximate by bounded Fejér sums in $L^2$, as the squared Hilbert–Schmidt error of the compression divided by volume is at most the integrated squared matrix error. Telescope powers and use Cauchy, then approximate the shifted log uniformly on the bounded spectral interval. This proves the assertion. The symbols in (4) and (6) are bounded. The first has size $O(\sqrt s)$ near zero. For the second use the zero extension energy bound.

Use the determinant limit in (4), sending $L$ to infinity, then $\delta$ to zero, then $\epsilon$ to zero. In (5) enlarge the Gram by $\epsilon I$, weakening the lower, then send $L$ to infinity at fixed extension. Take the approximating extensions and only then decrease $\epsilon$. The unshifted log determinants are integrable. Indeed $\det B=|w_1|^2s$, $\det D=|w_1|^2/s$, and the determinant of $G$ is $(2\sinh E)^{-m}$ times one for a single plane or $1-e^{-2jE}$ for the pair. The two limiting bounds agree since
$$
 \log\det(G\otimes B)+\log\det K=m\log|w_1|^4,\qquad
                    \int\log|e^{ip_1}-1|\,dp=0 .
$$
The last identity follows by integrating the power series with radius below one then taking the integrable log limit. This proves (2).

Subtract the joint rate from twice the single rate. Only the determinant ratio $1-e^{-2jE}$ remains with factor $-3$, proving (1). Finally $E(p)\sim|p|$ at zero and $E(p)\ge c|p|$ on the principal cube. Rescaling and dominated convergence give $3(2\pi^2)^{-1}\int_0^\infty r^2[-\log(1-e^{-2r})]\,dr=3\zeta(4)/(8\pi^2)=\pi^2/240$, by the positive series.

**Limitation.** In (3) the fixed tile comes before the coupling limit. In (5) the finite extension is fixed even before the tile grows. The argument gives no speed uniform as $j$ diverges. At fixed coupling a positive residual or a gapless power is still consistent with (1).

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
