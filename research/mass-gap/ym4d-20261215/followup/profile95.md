# CP95. The full four-display pressure on the cubic window

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof, independent verification open.

Use [AM95](modes95.md), [FT95](fiber95.md) and the ordinary Wilson and heat laws of [CI62](circle62.md). Let $d,\beta\to\infty$, $d^4\beta^{-1/3}\log^{2/3}(2\beta)\to0$, $s\ge C\beta^{4/3}\log^5(2\beta)$ even, $S=s^3/d^3$. This includes the spatial-first regime. With $A_4,J_2$ of AM95 let
$$
\begin{split}
 G_U(x)&=2x\coth x\,I-(x/\sinh x) A_4,\quad
 G_P(x)=2x\coth x\,I-(2x/\sinh x) J_2,\\
 S_R(t,x)&=G_R(x)^{-1}+2tI,\quad
 f(t,x)=D({\cal N}(0,S_U(t,x))\Vert{\cal N}(0,S_P(t,x))),\\
 \Phi(t)&=\frac{6}{2\pi^2}\int_0^\infty x^2 f(t,x)\,dx.
\end{split}
$$
For the **actual** Wilson laws, with the unscaled argument of $L$ as in CI62,
$$
              \boxed{\quad L(td/\beta)/S\longrightarrow\Phi(t)
                        \quad\text{uniformly on }[0,\infty).\quad}  \tag{1}
$$
Thus for the two-row marginal $m_\tau$ at separation $d$ on period $4d$ and the opposite pair $p_\tau$ on period $2d$, both heated on both rows, [FP94 (1),(3)](profiles94.md) gives
$$
  D(m_{td/\beta}\Vert p_{td/\beta})/S
                    \longrightarrow (\Phi(t)-M(t))/2               \tag{2}
$$
uniformly, where $M$ is the explicit one-circle information profile of FP94. The right side starts at $(17/81)\pi^2/64$ and ends at zero. This locates the remaining $34/81$ of the CI62 integral on this window. [GW85](growing85.md) proved the four-row profile for $d\le\beta^{1/1024}$ with a weaker lower bound on spatial size. Here every fixed power $d\asymp\beta^\gamma$, $0<\gamma<1/12$, is allowed with the stated spatial condition. No assertion about a matched physical scale.

## 1. Two extensions of the measured law

Fix $0<t<\infty$ and write $\tau=td/\beta$. Recall that the paired experiment has two independent short Wilson circles on rows 01 and 23 with all four displays present. Use its full law $P_*$ including independent uniform small roots as in FT95. Construct two extensions with long-law **display** marginal.

* $Q_1$ begins by sampling the displays from the actual long circle, then uses the actual paired posterior for everything else. Initial divergence to $P_*$ is $L(\tau)$.
* $Q_2$ begins by sampling the four clean pins and displays from the actual long circle, then uses the paired conditional law for everything else. Initial divergence to $P_*$ is $L(0)$, including exactly $L(0)-L(\tau)$ after conditioning on the displays.

In both, conditional on the pins, displays and the root choices, the two arcs of each short pair, oriented alike, initially have identical independent laws. This follows by time reflection of the Wilson weight, splitting the endpoint spatial factors equally. Keep these conditioning variables. Code the temporal products at all the small roots on an arc by a single label vector using cells of diameter at most $d^{-30}$ on the unit quaternions. For each short pair draw **one** label vector with the conditional law on a single arc. Draw both arcs independently given that label, each from its original conditional law within the cell. From here on $Q_1,Q_2$ refer to these modified extensions. Every single arc retains its joint marginal with all pins, displays and root choices. In particular it is independent of the choices jointly with pins and displays. The divergence added is the mean entropy of the labels given those conditioning variables. Indeed on the matching cell of probability $p$ for one arc the density factor against the original independent draws is $1/p$. The cost for both pairs is at most $Cb\log d=o(S)$ by a polynomial net on the sphere per root, even for correlated roots' products. Thus FT95 applies since [CB66 §4](cubic66.md) and CI62 give
$$
               L(\tau)\le L(0),\qquad L(0)/S\to p_*=\pi^2/64 .
$$
The cell constraint is solely on the extensions. No conditioning of the reference on a rare event is needed.

## 2. Lower bound on the display cost

In the following use finite-mode matrices (1) of AM95, including all three colours. Denote by $F_E$ the divergence of the two centered Gaussian display laws on $E$, with covariances $E^* S_U E,E^*S_P E$ in that order. Under $Q_1$ use the display test of FT95. Take $n_i$ to be an equally weighted mixture of the long Gaussian density with independent colour rotations of its four rows on nets of mesh $1/d$ in $SO(3)$. The log number of components is $O(\log d)$. Evaluate the numerator from below by the component putting all rows in their true long alignment to within the mesh. To use this comparison one may sample a long configuration conditional on the displays. Only the mixture must be specified without that configuration.

By AM95 and FT95 the projected norms divided by $\sqrt m$ are tight and the quadratic log densities divided by $m$ differ in probability by $o(1)$ from their aligned Gaussian expectations with the indicated rotations, uniformly even for data-dependent rotation choices. The paired rotations in the denominator come from $Q_1$ and need not be the long ones. They can only **decrease** the expected log density compared to alignment. Indeed on one pair the covariance before colour has blocks $A$ on the diagonal and $B$ off it, with $B>0$. The negative of the off-diagonal precision block is
$$
                 T=\tfrac12[(A-B)^{-1}-(A+B)^{-1}]>0 .
$$
The long cross covariance block $C$ for that pair is also positive. The loss is $\operatorname{tr}(TC)(3-\operatorname{tr}R)$ for the relative rotation error $R$. This remains true for the compressions, by order of positive matrices and row symmetry. On $1\le d\omega\le2$ the eigenvalues of $B,C$ are bounded below and those of $A\pm B$ bounded above and away from zero. Thus $\operatorname{tr}(TC)\ge c_t m$ for $K$ large, using the direct sum in AM95. The constant is independent of the outer annulus. This argument does not require simultaneous diagonalization of the compressed blocks.

Write $\rho_i$ for the sum of $3-\operatorname{tr}R$ over the two pairs, using the measured long rotations fitted from the displays on $[1,2]$ as in AM95. This changes the preceding loss divided by $m$ by $o_{\mathbb P}(1)$. The display test yields, with expectation over a random cube,
$$
                L(\tau)/S\ge F_E/m+c_t E_{Q_1}\rho_i-o(1).         \tag{3}
$$
For clarity, the extra nonnegative term follows by applying the last paragraph of FT95 to finitely many disjoint bins of $\rho_i$ and using the lower endpoint of each bin in its log threshold. The entropy loss is bounded by the log of the number of bins plus one extra outcome for failures, per cube. The measured rotations use intrinsic display frames, hence the bins are measurable in the fixed data and the single moving coordinate of that cube. Equivalently partition by the achieved log ratio divided by $m$ above $F_E/m$, clipped at a constant exceeding $12c_t$, and allow a vanishing lower slack. Let the bin width decrease last. Boundedness of $\rho_i$ removes exceptional cubes.

## 3. Lower bound on the missing conditional cost

Use $Q_2$ and the posterior test. One may sample the original long paths given the pins. Each simulated short arc has **exactly** the long arc marginal with its two endpoints and their displays. Indeed conditional on the endpoints the ordinary long arc has the same Wilson bridge as the single short arc, by nearest-row factorization. The agreement construction kept this marginal. In particular the relative root rotations within 01 and 23 from the short first arcs agree up to $o_{\mathbb P}(1)$ with the corresponding long rotations on a random cube. Both are recovered to that accuracy from the same display cross products by AM95. This argument gives no such identity of arc marginals for $Q_1$.

Given the full annular display vector $y$ in the frozen coordinates, put
$$
             \nu_R(\cdot\mid y)
            ={\cal N}\big(E^*D_R y/(2t),E^*D_R E\big).
$$
Use for $n_i$ the mixture of $\nu_U$ over a net as before, rotating both argument and conditioning rows together into the chosen frames. These are normalized densities since rotations are isometric and $y$ is fixed. The denominator of FT95 is $\nu_P$. The pair alignments above suffice for its evaluation because simultaneous colour rotations within one pair preserve its density. The numerator has a near-long component at logarithmic price. The displayed vector enters these quadratic tests only via $W$ by its definition, also after rotations. Thus the norm requirements and the log comparisons under $Q_2$ follow from AM95 and FT95, now using the **joint** clean and displayed observation. In particular
$$
 \frac{L(0)-L(\tau)}{S}\ \ge\ H_E/m-o(1),\qquad
 H_E=E_{y\sim{\cal N}(0,S_U)}
                D(\nu_U(\cdot\mid y)\Vert\nu_P(\cdot\mid y)).         \tag{4}
$$
Here the left side includes the subtraction of the exact display divergence before allowing for the $o(S)$ label cost. The upper bound for $L(\tau)$ comes from (4), without a bound on a conditional normalizer from below at exceptional displays.

## 4. Exhaustion

Use $F_B,H_B$ for the same Gaussian quantities on the entire annulus. Then
$$
 0\le F_B-F_E,\ H_B-H_E\le C_{a,A,t}m/K .
$$
Indeed discard the omitted coordinates by the Gaussian chain rule. The conditional covariance and its inverse have bounded norms by the same bounds on the full covariance and precision. Mean differences are bounded linear maps of the conditioning data into a space of dimension $O_A(m/K)$, by (3) of AM95. The data have bounded covariance norm, including the joint law of the full display and retained clean coordinates for the second test. Hence the mean squared differences and all trace and log determinant charges are bounded by a constant times the omitted dimension. This proof covers arbitrary spatial compressions.

On the whole annulus $F_B+H_B$ is the clean Gaussian divergence by the chain rule since the two channels coincide. With $x=d\omega$, the matrices in AM95 converge uniformly there to those above. The open-cube Riemann sums give
$$
 \frac{F_B}{m}\to\Phi_{a,A}(t),\qquad
 \frac{H_B}{m}\to\Phi_{a,A}(0)-\Phi_{a,A}(t),
$$
where the subscript restricts the integral. Indeed the positive-octant mesh is $\pi d/l$, its radial angular factor is $4\pi/8$, the colour-polarization count is six off the coordinate planes, and $d\omega$ differs from $\pi d|j|/l$ by $o(1)$ there. Now $0\le f(t,x)\le f(0,x)=\log\coth x$ by Gaussian data processing and the trace cancellation in [QL85](lower85.md). Its full initial integral is $p_*$ by expanding $\log\coth x=2\sum_{j\ {\rm odd}>0}e^{-2jx}/j$. At infinity $\Phi$ vanishes by domination. Equations (3),(4) with $K\to\infty$ then $a\downarrow0,A\uparrow\infty$ squeeze the display divergence to (1). Continuity and monotonicity, including the initial value and vanishing tail, give uniformity by a finite partition. This proves (1) and (2).

One useful further consequence, with $t>0$ fixed, is
$$
 \limsup E_{Q_1}\rho_i
       \le c_t^{-1}\{\Phi(t)-\Phi_{a,A}(t)+C_{a,A,t}/K\}.           \tag{5}
$$
The upper limit is on the stated lattice sequence first. One can make any fixed further finite subdivision of the annulus in AM95 and impose its boundary restrictions separately, retaining this estimate with adjusted constants. This is a statement about the wrong-period posterior evaluated on the true displays. It will allow a direct force test.
