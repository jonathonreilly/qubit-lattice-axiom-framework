# CL193. A covariant heat trace at physical width loses its separated signal

Working Wilson argument. This tests a sum over paths sharing all links and using a whole physical box. It allows deterministic mass subtraction and even division by the actual raw standard deviation. The latter case requires a lower on rare large readings, not just small typical readings.

## 1. A local estimate uniform in the exterior

Use the ordinary isotropic four-dimensional SU(2) Wilson law with probability Haar and exponent $\beta\sum_p\operatorname{Re}U_p$ in quaternion notation, $\beta\ge0$. This covers periodic thermal rectangles with periods at least eight, stationary cylinders obtained by the time limit, and Gibbs laws satisfying the same finite-set conditional equations. For the cylinder, these equations pass to local limits since conditional integrals of continuous cylinder functions are continuous on the incident boundary. Take an embedded coordinate box $D$ of $N$ vertices in $d=3$ spatial or $d=4$ spacetime dimensions. Use only its internal nearest-neighbor links, with open ends. Whole periodic directions may include their closing links. Write $\mathcal O$ for all links outside this link list, including those joining to other slices for a spatial box.

In the fundamental or adjoint representation $\rho$, define $L$ in counting norm by
$$
 \langle f,Lf\rangle=\sum_{\{x,y\}}\|f(x)-\rho(U_{xy})f(y)\|^2.
$$
Count each edge once. Let $\lambda$ be its lowest eigenvalue, $B=1+6\beta$, $\alpha=1/(2\cdot10^d)$. For integer $10\le b\le\min_i |D_i|$ and $0<r\le1/2$ with $512Br^2<1$,
$$
 P\left(\lambda<\frac{\alpha}{20(b^2+r^{-2})}\ \middle|\ \mathcal O\right)
 \le N(512Br^2)^{(b/10)^d/2}.                                \tag{1}
$$
The same event estimate holds simultaneously for both representations. Adding the nonnegative Dirichlet boundary degree term does not weaken it.

**Two fresh plaquettes.** Tile each interval by lengths between $b$ and $2b$ by merging a remainder with the last full interval. Within each tile pack disjoint $5^d$ vertex boxes by a regular grid leaving the remainders unused. At every small box center $z$ use the two plaquettes starting in directions $(+1,+2)$ and $(-1,-2)$, meaning the first two axes with these signs. Leave free the two edges in direction 2 on the far sides $z_1\pm1$. Reveal everything else. No plaquette contains two free links, including at periodic joins. Each chosen loop contains just its own free link. Their based holonomies are conditionally independent on the unit sphere $S^3$, each with density proportional to $e^{\kappa n\cdot q}$ for some unit $n$ and $0\le\kappa\le6\beta$. Indeed the six incident plaquettes are linear in a quaternion edge and fixed left and right translations and inversion preserve Haar and Euclidean norm.

For any fixed two-plane projection $\Pi$,
$$
                 P(|\Pi q|\le r)\le64Br^2.                       \tag{2}
$$
To see this, remove $e^\kappa$ from numerator and denominator. Integrating polar angle through $(1+\kappa)^{-1/2}$ and using $\sin t\ge2t/\pi$ bounds the denominator below by $8e^{-1/2}(1+\kappa)^{-3/2}/(3\pi^3)$. Haar projects to uniform area on the unit disk with the two remaining coordinates uniform on the complementary circle of radius $\sqrt{1-|\Pi q|^2}$, by polar coordinates in the two planes. On $|\Pi q|\le1/2$, if $|(I-\Pi)n|\le1/2$ then $n\cdot q\le\sqrt3/2$. Otherwise the circle average of $e^{\kappa(n\cdot q-1)}$ is bounded by the average of $e^{-(\sqrt3/4)\kappa(1-\cos t)}$, with $|t|\le\pi$. Both bounds are at most $2/\sqrt{1+\kappa}$, using $1-\cos t\ge2t^2/\pi^2$ in the second. This proves (2).

Call the root good if each imaginary vector $x,y$ of its pair has distance at least $r$ from the line of the other, declaring zero bad. Bound each failure separately by conditioning on the other vector and applying (2) in its perpendicular imaginary two-plane. The bad probability is at most $128Br^2$. There is no conditioning on which vector is larger. On success the sum of the two displacement squares $\|(I-\rho(q))v\|^2$ is at least $r^2\|v\|^2$ for every color $v$. In the fundamental one displacement already gives $2(1-\operatorname{Re}q)\ge |x|^2$ times the norm square. In the adjoint the displacement matrix squared is $4(|x|^2 I-xx^\top)$. The bottom for the pair is at least
$$
     4 |x\times y|^2/(|x|^2+|y|^2)\ \ge\ 2r^2
$$
by the determinant and trace on their span, using the larger vector as base only now.

**Propagation of the estimate.** A tile $Q$ has $k\ge |Q|/10^d$ roots. Probability that at least half are bad is at most $2^k(128Br^2)^{k/2}$. Sum over tiles and average over revealed data conditional on $\mathcal O$. On the remaining event the good set $G$ in each tile has size at least $\alpha |Q|$. Telescoping round each loop and squaring costs four times its edge energy. These loops share no edges. With $u=|f|$, tile energy $E_Q$ and tile average $\bar u$,
$$
 \sum_G u^2\le4r^{-2} E_Q,\qquad
 V_Q=\sum_Q(u-\bar u)^2\le 4 b^2 E_Q .
$$
For the latter use $|u(x)-u(y)|\le\|f(x)-\rho(U_{xy})f(y)\|$. On a line of length $n$ the sum of deviations squared equals $(2n)^{-1}\sum_{ij}|u_i-u_j|^2$ and is at most $n^2$ times its edge sum by telescoping. Apply on each coordinate by successive commuting averages, whose squared losses telescope and whose averaging contracts the other edge sums. Finally $\sum_Q u^2\le(1+2/\alpha)V_Q+(2/\alpha)\sum_G u^2$. Summing tiles proves (1) with room. In particular for polynomial $N$ in an inverse spacing $m$ and sufficiently long sides one can take $b\asymp_A(\log m)^{1/d}$ and $r^{-2}=2048 B$, giving $\lambda\ge c_A/(B+(\log m)^{2/d})$ except with probability at most $m^{-A}$ for any fixed $A$.

## 2. The obstruction survives raw normalization

Take side lengths between fixed positive multiples of $m\to\infty$, $\beta=O(\log m)$, $c_0m^2\le t\le C_0m^2$, $c_0>0$. Set
$$
 W=\operatorname{Tr}e^{-tL},\qquad
 R=(m^2/\log m)^{1/(d+2)},\qquad
 S=m^2/R^2=R^d\log m.
$$
This trace is gauge invariant. For open boundaries the kernel is the average transport of a continuous-time walk jumping at rate one along each available edge. This follows by the first-jump equation with generator $-L$ and identity initial kernel. Trace sums the returns over base vertices and colors. For Dirichlet boundaries missing steps kill the walk. Thus these paths need no isolated passage or disjoint offsets.

With positive constants depending only on the displayed size, time and coupling bounds, one has
$$
 e^{-CS}\le\|W\|_2\le e^{-cS},\qquad
 \frac{\|E(W\mid\mathcal O)\|_2}{\|W\|_2}\le e^{-cS}.              \tag{3}
$$
For a lower, impose angular distance at most $1/n$ to identity on all edges within an interior cube of side $n=\lfloor R\rfloor$. Each such condition costs probability at least $c n^{-3} e^{-12\beta}$ given all other links, by the cap volume and six incident plaquettes. Sequential conditioning gives probability at least $e^{-CS}$ even given $\mathcal O$. Use a unit color times the product of first sine functions $\sin(\pi j/(n+1))$, $1\le j\le n$, zero off the cube. The scalar Dirichlet quotient is at most $d\pi^2/(n+1)^2$ by the sine recurrence. In both representations the matrix deviation on the chosen edges is at most $2/n$. Squaring the two contributions gives quotient at most $(2d\pi^2+16d)/n^2$, including edges leaving the cube. Hence $W\ge e^{-CS}$ there, proving the norm lower.

Fix $a>0$, set $b=\lfloor aR\rfloor$, $r=1/b$. Then $\log(b^2/(512B))\ge c_d\log m$ eventually. From (1) there is an event $D_a$ with
$$
 P(D_a\mid\mathcal O)\le e^{-c_a S},\qquad
 0\le W\le 3N\exp[-c_0\alpha S/(40a^2)]\quad\text{off }D_a.       \tag{4}
$$
Always $W\le3N$. This proves the upper in (3). Now choose $a$ sufficiently small that the exponent coefficient in (4) exceeds the lower-bound constant $C$ in (3) by at least one. On the exceptional part use
$$
 \|E(W1_{D_a}\mid\mathcal O)\|_2^2
 \le \|P(D_a\mid\mathcal O)\|_\infty E W^2 .
$$
The typical bound divided by $\|W\|_2$ is exponentially small as well. This proves (3) without a comparison of two tiny unnormalized expectations.

Consequently $E W/\|W\|_2\to0$, $\operatorname{Var}(W)\sim E W^2$, and the centered unit raw norm trace pairs against **every** exterior unit raw norm test with magnitude at most $e^{-c'S}$. This includes disjoint reflected boxes at fixed positive physical separation on the original thermal circles or in stationarity. Any deterministic shift $L\mapsto L-\eta_m I$ multiplies $W$ by $e^{t\eta_m}$ and cancels after normalization. Dividing by the free heat trace or any deterministic positive normalization has the same limitation. Polynomial total absolute coefficients on these standardized marks preserve the separated loss if the opposite test avoids each box. Even an arbitrary possibly signed reading bounded in absolute value by $m^K e^{-t\lambda}$ with raw norm at least $e^{-CS}$ satisfies the same relative projection estimate, by (4). That lower must be proved separately for signed combinations.

## 3. Scope and controls

A random subtraction of the configuration's own $\lambda$ gives heat norm exactly one and trace at least one. Ratios, eigenvectors, normalized color transports and flow of the underlying links need fresh estimates. In particular the argument does not exclude a diverging raw norm with separate renormalization only at positive separation. At fixed $\beta$ the covariant Laplacian on an infinite coordinate lattice has bottom zero almost surely. For each fixed $n$, infinitely many disjoint candidate cubes have the same strictly positive conditional chance of the flat event in §2. Iterated conditioning bounds the probability of no success in the first $k$ by $(1-p_n)^k$. Intersect the almost sure conclusions over $n$ and use the sine tests. Thus (1) is a finite-volume Poincaré estimate on color sections. It does not give coercivity on scalar functions of the Wilson field. A color-valued section multiplied by any scalar function of the field acquires the same factor squared on both sides, with no derivative of the scalar. Appending an independent fair sign with transition $\Pi+e^{-\epsilon_m/m}(I-\Pi)$, $\Pi$ uniform refresh, preserves the Wilson bounds while its centered sign has return tending to one for $\epsilon_m\to0$ or to $e^{-Et}$ at physical lag $t$ for $\epsilon_m=E>0$. This tests the inference only. The physical transfer, simple vacuum and interacting total matching remain open.

**Reading.** J. Greensite, S. Olejník, M. I. Polikarpov, S. N. Syritsyn and V. I. Zakharov [§II (2.1)–(2.2)](https://arxiv.org/pdf/hep-lat/0504008#page=2) use the fundamental negative Laplacian. J. Greensite, A. V. Kovalenko, S. Olejník, M. I. Polikarpov, S. N. Syritsyn and V. I. Zakharov [§II (2.1)–(2.4)](https://arxiv.org/pdf/hep-lat/0606008#page=1) give the adjoint operator and the scalar mass shift. The summation by edges above gives those signs in the periodic case. Neither numerical localization nor a measured running enters. [Finite algebra tests](laplacian193.py). Same lineage, no independent check or formal verification.
