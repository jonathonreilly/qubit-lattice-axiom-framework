# Row 2298 · A dyadic Wilson crossover probe

Source revision `f2855b0afb3499636dfeca5767872f2b6e9c3639`. The proposed direction of blocking is from the calibrated fine lattice toward larger physical distances. The first test concerns the width of the blocked distribution seen by a constant boundary holonomy, including the first curvature correction to Gaussian addition of widths.

## GUIDE criteria recorded before the calculation

Start a factor-two potential-moving step with the exact normalized Wilson plaquette density. In four dimensions the trial step raises the density to the fourth power, normalizes, and convolves four copies. Measure its width by the fundamental character coefficient. Compare the input and output on the same inverse-width coordinate. Also test a heat-kernel input with the same fundamental coefficient, since the output of a Wilson step need not have Wilson shape. A discrepancy between these shapes calls for following the shape across successive steps.

* A necessary GUIDE for interpreting the trial trajectory as the calibrated trajectory is a sustained loss of inverse width per doubling consistent with the family's one-loop slope times `log 2`. A persistently smaller positive loss leaves the trial theory weak at fixed physical side. A larger loss rules out interpreting the trajectory as a matching of scales and would require a proved one-sided comparison for use as a bound.
* Repeat the width check for a circle Gaussian and change the potential-moving power from four to eight for the five-dimensional control. An apparent four-dimensional non-Abelian loss in the circle case, or motion into strong coupling in the weak five-dimensional case, kills that interpretation.
* The proposed Wilson use is a comparison of the response to a **global** source under blocking. A width test alone gives no such comparison. If the trajectory fails, test a different scale step which keeps the joint boundary law. Its cheap falsifier is a hidden, volume-independent sector multiplicity. A proposed response bound which mistakes that multiplicity for a decaying local error fails.

These are GUIDE criteria. Finite examples and numerical fits will carry no proof obligation.

## GUIDE results

**CHECKED by the author, numerical GUIDE.** The inverse width used below is $B=-3/(2\log c)$, where $c$ is the expectation of half the fundamental trace. A convolution multiplies the corresponding coefficients. The computation retained 144 or 216 characters for all eight steps, with a radial quadrature on 256 or 384 angles respectively. The entries are losses $B_j-B_{j+1}$ on the finer of two quadratures.

| Initial Wilson parameter | Input of equal width | First doubling | Second | Eighth | Five-dimensional first $B_1/B_0$ |
|---:|---|---:|---:|---:|---:|
| 32 | Wilson | −0.3709504 | 0.2120830 | 0.2505565 | 2.0275050 |
| 32 | heat kernel | 0.2506675 | 0.2505495 | 0.2505691 | 1.9814593 |
| 512 | Wilson | −0.3747697 | 0.2110082 | 0.2500327 | 2.0017097 |
| 512 | heat kernel | 0.2500408 | 0.2500331 | 0.2500327 | 1.9988595 |

The calibrated loss per doubling is approximately 0.257511807. At circle inverse width 128 the computed loss was within $2\cdot10^{-11}$ of zero. For two identical disconnected copies of a theory the script evaluated the defect increment $15\log 2$ as 10.397207708. This is a direct evaluation of the model formula. The factor of two in its partition function counts the two possible copy labels on a connected torus. The joint *normalized* distribution of any readings which ignore the copy index is identical in the two models. This fails the registered multiplicity test (K3 for inferring a crossing from those readings).

The two quadratures, the intermediate input 128 and resource use are in `guide.log` in the artifact directory under Verification. The standard-library script `guide.py` used one process at lowered priority with one BLAS/OpenMP thread. The peak resident set was below 19 MB. Both tables are GUIDEs.

## Two different scale steps

**Target.** Fix one physical side $r>0$ and put $D=rL^k$. The full seed is $16\log Z_{\beta_k}(D^4)-\log Z_{\beta_k}((2D)^4)\le1/100$ at infinitely many admitted SA depths. The neutral seed requires $4\mid D,\ D\ge2^{70}$ and a centre-even excited thermal sum at time $\lfloor D/512\rfloor$ of at most $1/2$, in units of the full vacuum. Here $Z$ uses probability Haar on every link and the shifted Wilson plaquette $e^{-\beta(1-\operatorname{tr}U_p/2)}$.

The surrogate below can be followed through **all** $k$ blockings of a side $mL^k$ on the Sussman–Alpoge (SA) family. The second calculation integrates the exact periodic Wilson action down to its four winding holonomies, keeping its scalar normalization. It gives a uniform estimate for the signed time-doubling difference of the translation-invariant, centre-even trace on a growing ultraviolet box. In particular, the large thermal weight there survives projection onto zero spatial momentum. No ultraviolet anchor is assumed.

**Additional GUIDE criteria, registered before running the twist computation.** For each nonzero temporal twist, test its projectively commuting four-holonomy solution on a periodic rectangular lattice with the twist on the wrapping plaquettes. Require zero signed action. At the level of the four holonomies require nine nonzero singular values of the linearized six commutator constraints and three orbit directions of zero cost. An incorrect seam sign or an additional null direction would invalidate the proposed normal-power count. At the central untwisted tuple the linearization must instead vanish. These small tests can disqualify the calculation. The proof below needs a global bound at every holonomy.

**CHECKED by the author, numerical GUIDE.** On the $2\times3\times2\times3$ test torus all seven nontrivial twists had zero signed action at the specified background. All had normal rank nine at a singular-value cutoff of $10^{-7}$. The central untwisted tuple had rank zero. The code and stdout are in the row's repository-relative artifact directory listed under Verification.

## 1. What one-character potential moving predicts at a physical side

**CITED input.** Use $a_k=L^{-k}$ and the SA coupling $\beta_k=\mathrm{betaAt}(L,M,k,g_0)$, with $\beta_k/(k\log L)\to g_1=11/(3\pi^2)$ on the admitted depths. All arguments below apply on any such sequence. The sign convention is loss of inverse coupling toward larger distances. In this convention the earlier cubic one-loop calculation also has a negative interaction step, with the coupling limit taken first at each fixed box. That cubic coefficient and the inverse-coupling coefficient are different observables. [Coupling definition, line 151][stage0] · [Calibrated subsequence, lines 389–405][purio] · [Cubic coefficient and order of limits, lines 57–81][cubic]. For the target theory see [Jaffe and Witten, §4][clay]. The potential-moving recursion and weak-coupling approximations have a long history, including the study by [Nauenberg and Toussaint][mk]. The following statements use the specific projection defined here.

**Definition.** For a central probability density $f$ on $SU(2)$, let $c(f)=\int f(U)\operatorname{tr}(U)/2\,dU$ and $B(f)=-3/(2\log c(f))$ when $0<c(f)<1$. At each step of factor $b\ge2$, put $m=b^2$, raise the density to the power $m$, normalize in Haar probability, and convolve $m$ copies. *After* this operation replace its density by either the Wilson or the group heat-kernel density with the same $c$. The choice can depend on the history. The start is the **exact** Wilson weight. At the terminal scale this model uses its chosen one-plaquette weight on the coarse torus. It allows common local bulk factors per site or plaquette, which cancel in the cubic defect. A separate size-dependent scalar carrying winding information would be additional data. The eight-step numerical GUIDE used the unprojected density. The all-depth theorem concerns the stated projection.

**PROVED, one step for either permitted input.** Write $d_m=(1-m^{-1})/3$. As $B\to\infty$, with $m$ fixed, the loss $B_{\rm in}-B_{\rm out}$ is
$$
 \begin{array}{c|c}
  \text{Wilson} &-\tfrac12(1-m^{-1})+O_m(B^{-1})\\
  \text{heat kernel} &d_m+O_m(B^{-1}).
 \end{array}                                                     \tag{1}
$$
For a central density the fundamental matrix average is scalar, equal to $cI$ by conjugation invariance and the trace. Independence multiplies these scalar averages under convolution, hence $m$ convolutions divide the inverse width by $m$.

For Wilson parameter $y$, the Haar density in $u=1-\cos\theta$ is proportional to $u^{1/2}(1-u/2)^{1/2}$ on $[0,2]$. Multiply by $e^{-yu}$. Expand the last square root as $1-u/4+O(u^2)$ on $[0,1]$. The other half of the integral is exponentially small. Integration of $u^{s-1}e^{-yu}$ and the recurrence $\Gamma(s+1)=s\Gamma(s)$ give
$$
 1-c=\mathbb E_y u=\tfrac{3}{2y}-\tfrac{3}{8y^2}+O(y^{-3}),
 \qquad B(W_y)=y-\tfrac12+O(y^{-1}).
$$
Powering changes $y$ exactly to $my$. This proves the first line. The derivative of $c(W_y)$ is a positive variance, with endpoints 0 and 1, so the width uniquely specifies the reset Wilson parameter.

Normalize the heat kernel $K_B$ by Fourier multipliers $e^{-(j^2-1)/(2B)}$ in dimension $j=1,2,\ldots$. Its fundamental inverse width equals $B$. The radial character expansion uses $j\sin(j\theta)/\sin\theta$. Differentiating the Fourier series of the periodized real Gaussian gives the radial kernel, up to a positive $\theta$-independent factor,
$$
 \frac{1}{\sin\theta}\sum_{v\in\mathbb Z}(\theta+2\pi v)e^{-B(\theta+2\pi v)^2/2}.
                                                                    \tag{2}
$$
On a fixed sufficiently small interval $0\le\theta\le\delta$, divide by its value at zero. The result is $(\theta/\sin\theta)e^{-B\theta^2/2}(1+O(e^{-c_\delta B}))$. Pair the images $v,-v$ at zero and use the mean value theorem to divide by $\theta$. Off this interval the normalized kernel is $O(e^{-c'_\delta B})$, after shrinking the constant in the exponent. Near $\pi$, pair images around $\pi$ and bound their derivatives before dividing by $\sin\theta$. These bounds follow by summing a polynomial times a Gaussian over the remaining images.

Put $B'=mB-(m-1)/3$. Since $\log(\theta/\sin\theta)=\theta^2/6+O(\theta^4)$, the powered density has the same shape near zero as $K_{B'}$, times $1+O_m(\theta^4)+O_m(e^{-cB})$, up to normalization. Under either normalized shape $\mathbb E\theta^p=O_{p,m}(B^{-p/2})$ for fixed $p\ge0$, by (2) and the radial Haar factor $\sin^2\theta$. In computing $\mathbb E(1-\cos\theta)$, the numerator error is $O_m(B^{-3})$ and the relative normalization error $O_m(B^{-2})$ multiplies a quantity of order $B^{-1}$. Thus the two fundamental coefficients differ by $O_m(B^{-3})$. On this interval of coefficients the derivative of $B(c)$ is $O_m(B^2)$. The powered inverse width is $B'+O_m(B^{-1})$. Division by $m$ proves (1).

**PROVED, scale mismatch on the SA family.** For fixed blocking factor $b=L$, every permitted sequence of shapes has
$$
 \min_{0\le j\le k} B_j\ \ge c_L k
 \quad\text{for all sufficiently late admitted }k,\qquad c_L>0.      \tag{3}
$$
Indeed $d_{b^2}/\log b\le\kappa=1/(4\log2)<g_1$. For the first inequality, $(1-e^{-2s})/s=\int_0^2e^{-st}\,dt$ decreases with $s>0$. For strictness in the second, $\log2>2(1/3+1/81)=56/81$ by integrating the geometric series of $2/(1-x^2)$ to $1/3$, and $\pi<22/7$ by integrating the positive function $x^4(1-x)^4/(1+x^2)$ on $(0,1)$. Polynomial division gives that integral as $22/7-\pi$. The cleared comparison is in the kernel log.

Let $\Delta=g_1\log L-d_{L^2}>0$. By (1), above a fixed width the loss at either step is at most $d_{L^2}+\Delta/3$. The starting width eventually exceeds $k(g_1\log L-\Delta/3)$. Induction gives $B_j\ge k\Delta/3$ for $j\le k$, and this lower bound itself exceeds the fixed width used in (1). In particular the sum of the actual $O_L(1/B_j)$ error allowances is bounded independently of $k$. For every fixed integer side $r\ge3$, the two coarse tori obtained from $rL^k$ and $2rL^k$ have sides $r,2r$ and divergent inverse width under the same trajectory. Using $L$ as the scale factor respects SA divisibility, including odd $L$.

Sections 2–3 prove that the model's terminal cubic defect actually diverges and that its neutral thermal population diverges at every fixed admissible coarse side divisible by 512. Thus failure in (3) has a consequence for the proposed ledger, beyond mismatch of a coupling convention. This is K3 for the specified projected recursion as a route through a strong terminal plaquette weight. No partition-function comparison between this recursion and the interacting Wilson family has been assumed.

## 2. An exact Wilson step in the zero-spatial-momentum trace

**Prior scope and GUIDE for the translation boundary.** The ordinary rectangular four-holonomy calculation and an all-shape error of order volume already occur in row 1143. Row 1145 treats all electric sectors on fixed rectangles. The extra issue here is imposing zero spatial momentum *and* an electric character, which requires every spatial translation in the temporal trace. For the new boundary formula, the GUIDE on a small box will check every translation and every temporal twist. The calculated plaquette sign must equal the sign on the **translated arrival link** at the time seam. One discrepancy invalidates this choice of background. [Rectangular bounds, lines 17–44 and 82–108][winds] · [Fixed-rectangle sector projection, lines 176–180][windp].

**CHECKED by the author, GUIDE.** On $3^3\times3$, all 27 shifts and eight twist masks gave zero discrepancies in 104,976 face tests. Using the departing position instead produced 3,888 discrepancies. The general carry identity below supplies the proof.

**PROVED, joint momentum and flux estimate.** Let $T$ be the Wilson transfer on the gauge-invariant spatial cube of side $n$. Let $P_{\mathbf0}$ project onto zero spatial momentum and $P_e$ onto electric character $e\in(\mathbb Z/2)^3$. Define
$$
 Z_{\mathbf0,e}(t)=\operatorname{Tr}(P_{\mathbf0}P_eT^t),\qquad
 Z_{\mathbf0,*}(t)=\operatorname{Tr}(P_{\mathbf0}T^t).
$$
Use the same actual calibrated $\beta=\beta_k$ on every box in the step. Put
$$
 n_\beta=512\left\lceil [\log(2+\beta)]^{1/8}\right\rceil,\qquad
 A_\beta=\tfrac32\log\beta+\log\log(2+\beta).
$$
At $n=n_\beta,2n_\beta$, for $t=n/512,n,2n/512,2n$, uniformly in all eight $e$,
$$
 \left|8\,Z_{\mathbf0,e}(t)/Z_{\mathbf0,*}(t)-1\right|
      \le \beta^{-3/2+o(1)} .                                        \tag{4}
$$
Here an exponent $o(1)$ denotes a bound tending to zero uniformly as $\beta\to\infty$. In particular the change of any of these eight fractions on simultaneously doubling $n,t$ is $O(\beta^{-3/2+o(1)})$. The signed time-doubling step in each character obeys, for $t=n/512,n$,
$$
 2\log Z_{\mathbf0,e}(t)-\log Z_{\mathbf0,e}(2t)
       = A_\beta+O\bigl(n^4\log(2n)\bigr).                            \tag{5}
$$
This error is $o(\log\beta)$ on the named boxes and can exceed the displayed subleading double logarithm. The effect is present in the *centre-even, zero-spatial-momentum* sector itself. A bound on one column or on the error of a conditional expectation cannot explain it. This is a weak-side obstruction to a fixed fractional suppression on these scales. The sides are divisible by four and eventually exceed $2^{70}$, but their physical size $a_k n_{\beta_k}$ tends to zero. The sign of the change of the full defect from $n$ to $2n$ remains undetermined at this precision.

### Fourier projection and the skew torus

Write $C_\eta$ for the three centre flips with mask $\eta$, $\tau_\xi$ for a spatial translation and
$$
 \mathcal Z_{\eta,\xi}(t)=\operatorname{Tr}(\tau_\xi C_\eta T^t), \qquad
 \overline Z_\eta=n^{-3}\sum_{\xi}\mathcal Z_{\eta,\xi}.
$$
A translated plane of centre flips differs from the original plane by a vertex gauge change (multiply all vertices between the two planes by the central sign). Thus the translations commute with the centre on the physical space. Averaging the translations and taking the character transform gives
$$
 Z_{\mathbf0,*}=\overline Z_0,\qquad
 Z_{\mathbf0,e}=\tfrac18\sum_\eta(-1)^{e\cdot\eta}\overline Z_\eta.   \tag{6}
$$
The trace with insertion has a positive signed-plaquette **weight**, since each plaquette factor remains a real positive exponential. To see its lattice boundary, integrate $t$ successive transfer kernels around time and close the last slice by the specified translation and centre flip. Spatial half-weights combine, since their product is translation and centre invariant. The two gauge integrations at adjoining ends reduce to one by Haar invariance. Equivalently one may build $T$ from a spatial half-weight on each side, the positive central temporal convolution and the vertex gauge average. The plane flip at arrival multiplies just the corresponding temporal plaquette by its centre sign. These constructions give the same shifted partition, including its scalar normalization. The rectangular version of the transfer construction is detailed in [row 1948, lines 402–416][twina].

Use sites $(x,u)$ in $[0,n)^3\times[0,t)$. The top time edge lands at $(x+\xi\bmod n,0)$, with $0\le\xi_i<n$. Spatial edges wrap in the usual way. On the universal cubical cover use periods $\lambda_i=n\widehat i$ and $\lambda_0=t\widehat 0-\xi$. Set $V=n^3t,\ s=\max(n,t)$, and take $n,t\ge3$. There are absolute constants in the following estimates, uniformly over all translations $\xi$.
$$
 \begin{split}
 \log \mathcal Z_{0,\xi} &= -\tfrac92 V\log\beta+A_\beta+O(V\log(2s)),\\
 \log \mathcal Z_{\eta,\xi} &= -\tfrac92 V\log\beta+O(V\log(2s))
                                  \qquad(\eta\ne0).
 \end{split}                                                         \tag{7}
$$
It suffices here that $\beta\ge 2K(s)^2$, where $K(s)=C(1+s)^8$ with an absolute $C$. For $\xi=0$ the cited row 1143 already has an $O(V)$ remainder for the untwisted and single-plane cases. The loss in (7) permits a single argument for all the helical time identifications.

**Proof of (7).** Fix a spanning tree of the ordinary nonwrapping edges whose root paths have length at most $3n+t$. Coordinate paths in a fixed axis order give such a tree. Tree gauge leaves independent probability Haar coordinates on the other links, since for each fixed tree the required left and right translates preserve Haar. For each spatial direction keep the wrapping edge on its coordinate axis at time zero. Keep the top time edge at $x=0$ as the fourth generator. Their coordinates are $h_i,h_0$. The remaining $M=3V-3$ links are free conditional on these four.

Set $w_i(x)=\mathbf1_{x_i=n-1}$, $d_i(x)=\lfloor(x_i+\xi_i)/n\rfloor$ and $z_i=(-1)^{\eta_i}$. Define reference link words $G_e(h)$. A spatial link is $h_i^{w_i(x)}$, an interior time link is 1 and a top time link is
$$
                  h_1^{d_1(x)}h_2^{d_2(x)}h_3^{d_3(x)}h_0.
$$
They equal the chosen coordinates on the four kept links. A flat reference tuple $h^\circ$ satisfies $[h_i,h_j]=1$ for spatial pairs and $[h_0,h_i]=z_i$. For $\eta=0$ use the identity. Otherwise use perpendicular unit imaginary quaternions $h_0=A$ and $h_i=B$ on odd components, $h_i=1$ on the others. At this tuple the only possible nonidentity face is a top $0i$ face, whose product is $z_i^{w_i(x+\xi\bmod n)}$. Indeed $h_0$ moves past the arriving $h_i$ with precisely this sign. The spatial exponents cancel by the integer carry identity
$$
 d(x)+w_i(x+\xi\bmod n)\widehat i
       =d(x+\widehat i\bmod n)+w_i(x)\widehat i .
$$
This is the sign in the trace with insertion. Write it as $z_p$ and put $z_{0i}=z_i,\ z_{ij}=1$.

For the remaining ordinary links put $Y_e=U_eG_e(h)^{-1}$. The four generators and the $Y_e$ have product Haar **as coordinates before applying the action**. With the bi-invariant quaternion chord $d(g,h)=|g-h|$, set
$$
 Q_z=\sum_e d(Y_e,1)^2+\sum_{\mu<\nu}d([h_\mu,h_\nu],z_{\mu\nu})^2,\qquad
 S_z=\tfrac12\sum_p d(U_{\partial p},z_p)^2 .
$$
For every configuration,
$$
                         Q_z/K(s)\ \le S_z\le K(s)Q_z.                 \tag{8}
$$
For the upper bound replace each of the four face links by its reference word, at a chord cost bounded by the four corresponding $Y$ errors. The resulting word has at most sixteen letters and total exponent zero in each $h_\mu$. These exponents are the coordinates of the face's lifted displacement in the basis $\lambda_\mu$. Order the letters and cancel opposite pairs. A swap costs at most $d([h_\mu,h_\nu],z_{\mu\nu})$, also for inverse letters, by invariance of the chord under multiplication and inversion. The product of the signs is fixed by evaluation at $h^\circ$ and equals $z_p$. Squaring and summing over $6V$ faces proves the upper inequality.

For the lower bound represent $U_e$ by its based tree loop and each generator in $G_e$ by its own based tree loop. The lifted path for the resulting $Y_e$ word closes in $\mathbb Z^4$ since $U_e$ and $G_e$ have the same period displacement. The four-loop commutator paths close there as well. Each has $O(s)$ letters in the **unit coordinate steps**. Reorder by axis and cancel reverse steps. Each of the $O(s^2)$ interchanges inserts a conjugate of a plaquette or its inverse. Its chord error relative to its sign is at most $\sqrt{2S_z}$, even if that plaquette occurs several times in the filling. The total signs equal 1 for $Y_e$ and $z_{\mu\nu}$ for the commutator, again by evaluation at $h^\circ$. Each squared chord in $Q_z$ is therefore at most $Cs^4S_z$. There are $O(s^4)$ chords. This proves (8). No hypothesis on other pinned fields appears.

### The four-holonomy integration

Let $I(v)=\int e^{-v d(g,1)^2}\,dg$, and let $J_z(v)$ be the four-holonomy integral of the exponential of $-v$ times the commutator sum in $Q_z$. For $v\ge2$,
$$
 I(v)\asymp v^{-3/2},\qquad
 J_+(v)\asymp v^{-3}\log(2+v),\qquad
 J_z(v)\asymp v^{-9/2}\quad(\eta\ne0).                              \tag{9}
$$
All comparisons are by positive absolute constants. The first is radial Gaussian integration with density proportional to $\sin^2\theta$. For the second write $h=(x,\mathbf u)$. The commutator chord to 1 equals $2|\mathbf u\times\mathbf u'|$. Folding each Haar angle to $[0,\pi/2]$ gives a density proportional to $\sin^2 u\,du$ and an independent uniform direction. Select the largest folded angle $u$. Discard pairs off this pivot for an upper bound. A second variable has angular integral bounded by $C/(1+v\sin^2 u\,\sin^2 w)$ since the cosine of its direction to the pivot is uniform on $[-1,1]$ and $1-y^2\ge1-|y|$. Integrating the radial part for $0\le w\le u$ gives at most $C\min(u^3,1/(vu))$. The outer integral is bounded by $C\int u^2\min(u^3,1/(vu))^3\,du$. Splitting at $v^{-1/4}$ gives the upper bound. For large $v$, take $2v^{-1/4}\le u\le1/2$, each other angle in $[u/2,u]$ and each direction within $c/(\sqrt v\,u^2)$ of the pivot. All six exponential penalties are bounded there. Each of the three variables has mass at least $c'/(vu)$, giving the lower integral $c'v^{-3}\int du/u$. Bounded $v$ is covered by positivity and continuity.

For a nonzero mask, choose an odd spatial index, say $j$, and write $A=h_0,\ B=h_j$. Let $\epsilon$ be the square root of the commutator sum. If $\epsilon$ is small, $AB+BA$ has chord norm at most $\epsilon$. Conjugating $B$ close to $-B$, and $A$ close to $-A$, bounds both scalar parts by $\epsilon/2$. The scalar part of $AB+BA$ then bounds the dot product of their vector parts by $O(\epsilon)$. Normalization and orthogonalization produce perpendicular imaginary units $A',B'$ at distance $O(\epsilon)$ from the pair. Each remaining $h_i$ almost commutes with $B'$, so its vector part is within $O(\epsilon)$ of the line of $B'$. If $z_i=+1$ it also almost commutes with $A'$ and hence is within $O(\epsilon)$ of $\pm1$. If $z_i=-1$ its scalar part is $O(\epsilon)$ by almost anticommutation with $A'$, so it is within $O(\epsilon)$ of $\pm B'$. The zero set is therefore a finite disjoint union of manifolds of ordered orthonormal pairs in $\mathbb R^3$. Each has dimension three. Distance to the zero set is therefore $O(\epsilon)$. The Lipschitz property of the six commutator words gives the converse bound. Finite smooth normal coordinate charts with bounded positive Haar Jacobian give tube volume comparable to $\rho^9$ for small radius $\rho$ in the twelve-dimensional ambient space. Integration of a Gaussian in the nine normal variables, with an exponentially small upper tail off a fixed tube, proves the last bound in (9). There are only seven masks.

Integrating (8) sandwiches $\mathcal Z_{\eta,\xi}$ between $I(v)^M J_z(v)$ at $v=\beta K(s)$ and $v=\beta/K(s)$. In $\log I(v)^M$ changing $\log v$ to $\log\beta$ costs $O(V\log(2s))$. The same replacement costs $O(\log(2s))$ in $\log J_z$, with the two $\log\log$ terms differing by $O(1)$ under the stated restriction on $\beta$. The powers combine to $-(9V-3)/2$ for periodic signs and $-9V/2$ for a nonzero twist. This proves (7).

For each $\xi$ the ratio $\mathcal Z_{\eta,\xi}/\mathcal Z_{0,\xi}$, $\eta\ne0$, lies between $\exp[-A_\beta-CV\log(2s)]$ and $\exp[-A_\beta+CV\log(2s)]$. Taking a positive weighted average preserves both bounds for $\overline Z_\eta/\overline Z_0$. At the specified sides $V\log(2s)=o(\log\beta)$. The seven signed terms in (6) prove (4). Taking the logarithm in (6) now costs $-\log 8+o(1)$ relative to $\log\overline Z_0$, in **each** character. Equation (7) for the averaged untwisted trace at $t,2t$ cancels the common volume term and gives (5). This completes the scale step.

## 3. Vacuum units, multiplicity and the end of the model trajectory

**PROVED, vacuum normalization for the true Wilson step.** The ordinary Wilson transfer has a positive kernel and is positive semidefinite. Positive semidefiniteness follows by expanding the temporal kernel $e^{\beta u\cdot v}$ as a positive sum of Gram kernels of tensor powers of unit quaternions. The magnetic half-weights multiply on both sides and vertex averaging restricts to the invariant subspace. The continuous positive kernel on the compact slice is trace class here (the Gram expansion has integrable diagonal), and its strictly positive top eigenfunction is unique by the strict increase of the quadratic form on replacing a sign-changing real function by its absolute value. By uniqueness and positivity it is translation invariant and centre even. Write $\lambda_0$ for this full vacuum eigenvalue.

There is a short way to control its normalization, using the *rectangular* part of the earlier estimate. At fixed $\beta\ge2,n$ it gives for every period $u\ge3$
$$
 \big|\log \mathcal Z_{0,0}(u)+\tfrac92 n^3u\log\beta-A_\beta\big|\le Cn^3u.
$$
For completeness, choose the rectangular comb tree, consisting of nonwrapping direction-$i$ edges with all earlier coordinates zero, and select $M$ distinct pivot faces, one per ordinary link. For a nonwrapping nontree link in direction $i$, take the transverse face one step back in the least earlier positive coordinate. Its two transverse edges belong to the tree. For a wrapping $i$-link, take one step back in the least nonzero *other* coordinate. Both transverse edges are then interior. Order the interior pivots by increasing coordinate sum, followed by the wrapping pivots in increasing transverse coordinate sum. Each pivot face introduces one link by a Haar translation or inversion conditional on preceding links and the four generators. These faces yield $M$ independent Haar coordinates. The fundamental $ij$ rectangle gives $d([h_i,h_j],1)^2\le n_i n_j\sum_{p\text{ in rectangle}}d(U_p,1)^2$ by boundary-word cancellation and Cauchy–Schwarz. The six rectangles use disjoint orientations. Half of the action therefore controls the pivot faces and half controls the winding integral with strength $c\beta/\max n_i n_j$. In the other direction the four link replacements per face bound the action above by $C\sum_e d(Y_e,1)^2+C\max_{i<j}(n_i n_j)\sum d([h_i,h_j],1)^2$. Each ordinary link occurs only six times. Inserting (9), or its continuous bounded extension $v\mapsto1+v$ at small $v$, costs $O(V)$ in the independent-link factors and $O(1+\log V)$ in the windings. This is row 1143's estimate and works at arbitrarily long $u$ for fixed $\beta,n$. [Rectangular proof and uniform error, lines 31–44 and 82–92][winds].

Since $u^{-1}\log\operatorname{Tr}T^u\to\log\lambda_0$ (use $\lambda_0^u\le\operatorname{Tr}T^u\le\lambda_0^{u-1}\operatorname{Tr}T$), taking $u\to\infty$ gives
$$
 \big|\log\lambda_0+\tfrac92n^3\log\beta\big|\le C n^3 .
$$
Consequently, on the boxes of (4), including $t=n/512$,
$$
 \log\!\left[ Z_{\mathbf0,e}(t)/\lambda_0^t\right]
       = A_\beta+O(n^4\log(2n)) \quad\text{for every }e.               \tag{10}
$$
The centre-even excited sum in the zero-spatial-momentum subspace alone is $\beta^{3/2+o(1)}$ after subtracting the vacuum. This is thermal weight counted with multiplicity. It gives no upper bound on the *number of distinct energies*. For the unprojected full pressure the same rectangular estimate gives
$$
 \Phi_2(n;\beta)=15 A_\beta+O(n^4).                                   \tag{11}
$$
The unprojected time-doubling combination in (5) also equals one half of the integrated signed two-seam covariance for the Wilson replicas. This follows from the corner partitions $Z(t)^2$ for equal wiring and $Z(2t)$ for opposite wiring, since the mixed derivative of the log interpolation is the covariance. Hence the unprojected signed sum is large already before taking absolute values. Equations (4)–(5) locate a contribution persisting under both global projections. They do not identify a projected partition function with a term-by-term projection of the local replica scores. [Two-seam identity, lines 18–37][seams] · [Use of the unprojected doubling term in the seed, lines 82–99][thermal].

**PROVED, terminal defect for (3).** At fixed coarse size the same leading powers hold for a terminal heat-kernel plaquette action. Here are the bounds needed to transfer the proof. Normalize the density by its value at the identity. For sufficiently large $B$ and $0\le\theta\le\pi$,
$$
 c\,e^{-C B(1-\cos\theta)}
 \le K_B(\theta)/K_B(0) \le C\,e^{-c B(1-\cos\theta)}.                \tag{12}
$$
The upper estimate follows on the small interval and its complement from (2). For the lower estimate, split a geodesic to $g$ into $l$ equal factors $v$, where $l$ is a fixed integer with $\pi/l<\delta/4$. Fourier multiplication gives $K_B=(K_{lB})^{*l}$. Positivity follows from the heat equation maximum principle on the round group, or from the positive heat semigroup construction. In this convolution integrate the first $l-1$ variables in balls of radius $c/\sqrt B$ around $v$. Their product puts the last factor within $(l-1)c/\sqrt B$ of $v$. Each normalized local kernel before division by its peak is bounded below by $c_l B^{3/2}\exp[-C_l B(\theta/l+l c/\sqrt B)^2]$. This uses (2) and $K_{lB}(0)\asymp B^{3/2}$, obtained at the origin in the Fourier expansion by comparison of the sum of $j^2e^{-j^2/(2lB)}$ with its integral. The Haar ball volumes cancel all but one $B^{3/2}$ factor. Since $\theta^2\asymp1-\cos\theta$ on this interval of angles $[0,\pi]$, division by $K_B(0)$ proves (12).

On each finite box, integration of (12) compares its logarithm with the Wilson logarithms at constant multiples of $B$, at a cost of $O(V)$ over the $6V$ faces. The same comparison applies to the positive twisted and translated integrals. Any local plaquette normalization cancels in $\Phi_2$, in (5), and in the trace divided by $\lambda_0^t$. In particular, at every fixed integer $r\ge3$ the width-projected model satisfies
$$
       \Phi_2^{\rm model}(r;B_k)=15 A_{B_k}+O_r(1)\longrightarrow+\infty .
                                                                    \tag{13}
$$
For a commensurate fixed SA physical side, take a fixed $j_0$ such that $rL^{j_0}$ is an integer at least three and stop after $k-j_0$ steps. The same conclusion follows. At a fixed coarse spatial size $m$ and fixed period $t\ge3$, the centre-even trace in vacuum units diverges as well. One may directly use $Z_{\mathbf0,0}(t)/\lambda_0^t\ge Z_{\mathbf0,0}(t)/\sqrt{Z_{\mathbf0,0}(2t)}$ together with the fixed-size version of (5) as $B_k\to\infty$, which follows from (6)–(9) and (12). In particular the model fails the neutral test on compatible sizes $512\mid m$ even with the time period blocked exactly. Its predicted full defect would already violate a cutoff-independent anchor for the model.

**Ledgers.**

| Ledger | Exact Wilson result in this note | At a fixed physical side |
|---|---|---|
| Neutral | (5), (10) count all centre-even, zero-spatial-momentum states, including the vacuum before subtraction. Their excited sum diverges on the named ultraviolet boxes. | No small upper bound. |
| Electric flux | (4) prices the signed character transform after zero-momentum projection. Each fraction approaches $1/8$, and (10) uses the common full vacuum for all eight. | The turnover that would suppress the seven charged sectors is open. |
| Vacuum | The rectangular estimate controls $\log\lambda_0$ to $O(n^3)$. The signed time difference cancels its contribution exactly. | The error is extensive at physical size. |
| Multiplicity | The projected trace and the time fold include every multiplicity. The lower estimate survives both projections. | No physical bound on slow-state multiplicity. |

## 4. First unproved step for a different blocking argument

**GUESSED, one inequality.** Keep the partition of a Wilson slab as a function of a flat spatial wall field when integrating its interior. On a side-$s$ spatial cube and height $s$, fix the bottom spatial field to the identity. At the top fix each direction-1 link to $\exp(i\alpha\sigma_3/s)$, with the other two directions at the identity. Integrate temporal links and interior spatial links with the *same bare Wilson coupling*. Write
$$
 H_\beta(s)= -\partial_\alpha^2\log Z^{\rm wall}_\beta(s;\alpha)\big|_{\alpha=0}.
$$
A linear interpolation in time has classical quadratic cost $\beta\alpha^2/2$. This agrees with the one-wall convention $H=(s/s^3)(-\partial_\theta^2\log Z)$ at per-link angle $\theta=\alpha/s$. Choose
$$
 p_k=\lfloor\beta_k^{1/30}\rfloor,\qquad q_k=\lceil e^{\sqrt{\beta_k}}\rceil.
$$
The first estimate I cannot prove for continuing the boundary argument is, for all sufficiently late admitted $k$,
$$
 H_{\beta_k}(p_k)-H_{\beta_k}(q_k)\ \ge\
       \frac{g_1+\kappa}{2}\log(q_k/p_k),
       \qquad \kappa=\frac1{4\log2}.                                  \tag{14}
$$
This asks whether the actual response to one constant external field loses inverse stiffness faster than **any** of the projected heads in (1) per unit log length, on a weak interval still short of a fixed physical distance. It uses one zero source curvature of a pinned law. The periodic seam covariance, the eight-sector counting measure and the seed are absent from its definition. The lower endpoint satisfies the earlier comparison condition $p_k^7\log(2+\beta_k)=o(\beta_k^{1/3})$. The upper endpoint exceeds every polynomial in $\beta_k$. The Gaussian background coefficient has the required sign and rate, with a bounded finite-size remainder that is too small to affect the margin over this interval. A uniform *interacting* upper-end error $o(\sqrt{\beta_k})$ would suffice, by subtracting the two endpoints. Equation (8) bounds an entire integral with a volume error and supplies no such derivative estimate. [One-wall normalization and interacting range, lines 29–53][range] · [Gaussian logarithm, lines 107–116][slab].

Even a proof of (14) would still need a comparison of the background response with the periodic scalar normalizations across the crossover. The spectator below explains why that comparison needs additional dynamics. No inference from (14) alone to either physical seed is proposed.

## 5. Fixed tests

- **T1 · Strong coupling — CITED pass for the actual entrance.** At a starting coupling in $0\le\beta\le0.816009490$ use the existing strong expansion directly. Its uniform rooted bound holds on even tori of minimum period 26. Clusters that do not wind have the same lifted contributions per site on the two cubes. The spare exponential cluster weight makes the wrapping tail times the volume tend to zero. This gives the required full entrance on sufficiently large even cubes. The registered yardstick gives the domain of the cluster certificate. [Primary estimate, lines 169–176][strong] · [Transfer to the strong test, lines 144–149][strongcheck].
- **T2 · Weak compact $U(1)$ — PROVED failure of the projected criterion.** In the putative calibrated-rate test the circle heat kernel has zero leading loss. There is a more severe failure if a proof asks only for *eventual* broadening at fixed bare coupling. Write the circle kernel as the sum of periodic images of $e^{-B\theta^2/2}$ with inverse width $B=-1/(2\log c)$. In its $m$-th power, complete the square for each set of $m$ images. Group terms modulo a common image shift. This gives a positive mixture of circle heat kernels of width parameter $mB$, translated by $2\pi j/m$, with positive mass at *every* residue $j$. The fundamental multiplier of the mixture lies strictly below $e^{-1/(2mB)}$ and is positive because the product has positive Fourier coefficients. After $m$ convolutions the multiplier is strictly below the input $e^{-1/(2B)}$. The matched heat widths decrease continuously and have no positive fixed point, hence go to zero under unlimited iteration. This would incorrectly signal a strong head in a Coulomb phase. The nontrivial image weights are $O_m(e^{-c_m B})$ at large $B$ because a nonconstant tuple of integer images has a strictly positive sum of squared deviations and the residual Gaussian sum is bounded at fixed $m$. Thus no four-dimensional non-Abelian one-loop loss occurs on the weak circle. The missing physical ledger is electric flux. The compact Wilson comparison in the lane retains charges $\pm2\widehat1$ even under the three half-turns, with its periodic Villain input explicit. K3 for using the eventual head as an entrance. [Charge comparison and hypotheses, lines 131–150][compact].
- **T3 · Five-dimensional weak $SU(2)$ — PROVED for the head and rotor, ARGUED for the interacting control.** The five-dimensional moving power is $b^3$, with $b^2$ convolutions. Gaussian addition, or the calculation leading to (1), gives output/input inverse width tending to $b$. Weak data sharpen. In the Cartan zero-mode model, summing the square of the electric increment $\Delta\alpha/n$ over $n^4$ sites gives inertia $I=\beta n^2$. The nonconstant centre-even, Weyl-even level $\cos(2\alpha)$ has time-$n$ ratio $e^{-2/(\beta n)}$. The neutral ledger fails if this weak rotor persists. [Five-dimensional rotor and scope, line 200][rotor].
- **T4 · Coexistence twins — CITED models, PROVED distinction at the Wilson initialization.** The identity $W_y^m=W_{my}$ up to its normalization and the moment calculation in (1) use a log weight affine in the fundamental half-trace over its whole interval. Row 1948 adds a nonzero higher-degree polynomial. Row 1953 sums two Wilson exponentials of distinct slopes, whose logarithm has strictly positive second derivative. Neither has the Wilson initialization law. Coarse estimates using only comparability of actions can still hold for such weights and cannot exclude their neutral phase multiplicity. Inferring the seed from those estimates is K3. Equations (4)–(5) quantify the thermal weight that survives. [Higher-character twin, lines 231–272][twina] · [Two-slope twin, lines 19–43][twinb].
- **T5 · Massless Gaussian Maxwell — PROVED failure after momentum projection.** With a linear wall source, shifting by the harmonic interpolation leaves the Gaussian determinant independent of the source. The tree stiffness is independent of the cube side, so the positive decrement in (14) fails. In the physical trace, take two transverse photons of opposite momenta $\pm(2\pi/n,0,0)$. They have total spatial momentum zero and are centre neutral. The lattice energy per photon obeys $\omega=2\operatorname{arsinh}(\sin(\pi/n))\le2\pi/n$, by diagonalizing the time second difference $2(\cosh\omega-1)=4\sin^2(\pi/n)$. At period $\lfloor n/512\rfloor$ this one pair contributes at least $e^{-4\pi/512}>1/2$. The static finite-volume estimates and the projections do not remove it. [Free oscillator transfer, lines 125–130][photon].
- **T6 · Bulk transition — PROVED scope.** The trajectory in (3) starts at $\beta_k$, and its *minimum* inverse width diverges. Equations (4)–(11) and the proposed (14) compare lengths at a single $\beta_k$. No entrance or differentiability at a fixed intermediate Wilson coupling is invoked. Quaternion geometry determines the $SU(2)$ exponents appearing in this counterexample.
- **T7 · Spectator — PROVED failure of replacing the normalizer by a wall response.** For the independent neutral label with $Z_G(V)=1+M e^{-\gamma V}$ all translations and centre flips act trivially. Every $\mathcal Z_{\eta,\xi}$ is multiplied by $Z_G(V)$. Both the fractions (4) and the wall derivative in (14) are exactly unchanged. The full defect gains $16\log Z_G(V)-\log Z_G(16V)$. For example set $M=1,\ \gamma_k=a_k^5>0$. At every fixed physical cube $r$ this gain tends to $15\log2$, and its excited transfer level at period $\lfloor n/512\rfloor$ tends to one in vacuum units. The spectator lacks the exact Wilson fact that every integration variable is a gauge link with plaquette action, used in counting the $M=3V-3$ ordinary links and the four winding generators in (8)–(9). A separate global label contributes its own scalar even when the gauge dynamics are kept exactly. K3 for wall or flux matching as a sufficient crossing proof. The full scalar was retained in the second calculation. [Spectator with positive transfer, lines 176–201][spectator].
- **T8 · Two-loop drift — PROVED scope of the error bounds.** The error sum in (3) is $O_L(k/\min_j B_j)=O_L(1)$ after the strictly positive linear margin has been proved. The drift deficit itself is order $k$. For the exact Wilson measure (7) bounds each whole integral directly and (10) uses a long-time limit at *fixed* spatial size. Neither result propagates an $O(1)$ error from one physical scale to the next. The unproved estimate (14) concerns two endpoints and has no asserted iteration rule across the crossover. The previously identified logarithmic two-loop discrepancy is compatible with all these statements. [Two-loop conditional calculation, lines 165–185][drift].

**PROVED, failed attempt at (14).** A whole-slab comparison to the unwrapped tangent Gaussian already breaks down in one variable at the upper endpoint. In temporal gauge root the far-wall frame at a spatial site $o$. Its Gaussian Lie-algebra coordinate in one colour at the nearest neighbour has variance
$$
 \frac{q_k}{\beta_k n^3}\sum_{p\ne0}
 \frac{|e^{ip_1}-1|^2}{\sum_{i=1}^3|e^{ip_i}-1|^2}
 =\frac{q_k}{3\beta_k}(1-n^{-3}),\qquad n=q_k.
$$
Indeed the minimizing harmonic interpolation of a wall gradient has quadratic action $\beta_k\|\nabla\phi\|^2/(2q_k)$. Rooting takes a nearest-neighbour difference of the mean-zero Gaussian. The three coordinate sums are equal and add to $n^3-1$. The variance diverges. The Gaussian probability of $[-\pi,\pi]$ tends to zero, by its maximum density, whereas that interval contains the compact principal-log component with probability one. Thus direct total-variation control in this chart fails. This computation leaves a comparison of gauge-invariant wall derivatives open. [Rooted component and Gaussian precision, lines 122–129][chart].

## Verification and scope

**CHECKED by the author.** The four declarations ran under Lean 4.36.0 with one worker and a 4,000 MB limit. The SSH alias did not resolve on this runner. The checkout was already on the Mac mini with the designated replay volume mounted, so the identical source was replayed directly in its new row-2298 directory. The final launch followed a memory reading of 61 percent free. The kernel printed the following axiom declarations verbatim.

```text
'Row2298.dyadicSlopeMargin' does not depend on any axioms
'Row2298.windingPowers' depends on axioms: [propext]
'Row2298.photonPairMargin' does not depend on any axioms
'Row2298.shearCarry' depends on axioms: [propext, Quot.sound]
```

The first declaration proves the natural-number inequality $3\cdot22^2\cdot81<4\cdot11\cdot56\cdot7^2$. The second proves for every natural $v$ the two exponent identities $3(3v)+6+3=9(v+1)$ and $3(3v)+9=9(v+1)$, with $v=V-1$. The third proves $2\cdot4\cdot4<512$, used with $\pi<4$ and $\log2>1/2$ for the Maxwell pair. The fourth proves, for every $x,s\in\mathbb N,\ n>0$, that the carry from first adding the spatial shift $s$ modulo $n$ and then stepping by one equals the carry from first stepping by one and then adding $s$. Both sides count their two integer quotients. It covers the scalar carry identity used for the top plaquette at every side and shift. The numerical GUIDEs are diagnostic. The convolution asymptotics, sheared Wilson integral, spectral estimates and induction have written proofs and await another provider's check.

All new scripts, their run logs, the kernel source and its log are in `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtek-crossover-openai/`. The files are `guide.py`, `guide.log`, `twist_guide.py`, `twist_guide.log`, `R2298.lean` and `lean.log`. The pinned checkout omits the physical copy of `scripts/automation_lock.py`. For numerical preflight and locking the runner loaded that same module directly from the pinned Git object. Both GUIDEs acquired the numeric lock, ran at lowered priority with one BLAS/OpenMP thread and released the lock. The largest measured resident set among the final GUIDE runs was below 29 MB.

**Scope of the negative result.** The obstruction quantifies over the two specified projections after each potential-moving step on one common trajectory. Keeping all character coefficients is outside (3). Only the eight-step numerical GUIDE was run for the unprojected recursion. Keeping independent running loop couplings or a size-dependent boundary normalization is outside (13). The lane already uses the shifted-torus representation. The estimates here bound the action on those tori uniformly over shifts and simultaneous electric characters. At physical size the $O(V\log(2s))$ allowance in (7) can absorb the entire desired defect. There is no direction of inequality there. The claimed progress is a K3 for the width projection and a wrong-direction Wilson step on an explicit ultraviolet scale. No general obstruction to a Wilson crossover follows. [Sheared transfer representation, lines 185–195][shift] · [Earlier fixed-box interpretation of the flux ledger, lines 211–219][weakstack].

**Negative-claim checks (N1–N8).** The two analytically developed routes were the projected potential-moving recursion and direct integration on the translated Wilson tori. The numerical unprojected recursion is a GUIDE. This bounded probe supplies no five-route exhaustion packet (N1). The model proof requires the exact initial Wilson density, the calibrated slope and the same character-based projection rule on both boxes. It assumes no physical anchor or comparison for an exact block (N2–N3). The earlier rectangular bounds concern winding powers, and the width obstruction follows directly from (1) (N4). The test in (13) is on whole tori at fixed physical side in the model. Evidence for the true Wilson signed step ends at the shrinking physical sizes specified in (4) (N5). A shell integration that keeps extra loop couplings and the field-independent scalar can escape (3). It would have to account for a rate exceeding the head rate and relate that correction to the periodic traces. Equation (14) tests the first part (N6–N7). The earlier sheared-torus construction supplied a representation, and the earlier rectangular winding calculation supplied a weak asymptotic. Neither comparison claimed the physical crossover (N8).

[stage0]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f2855b0afb3499636dfeca5767872f2b6e9c3639/.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage0.lean#L151
[purio]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f2855b0afb3499636dfeca5767872f2b6e9c3639/.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/PurIo.lean#L389-L405
[cubic]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f2855b0afb3499636dfeca5767872f2b6e9c3639/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-step1-cub-astra62.md#L57-L81
[twina]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f2855b0afb3499636dfeca5767872f2b6e9c3639/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-select-astra62.md#L231-L416
[twinb]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f2855b0afb3499636dfeca5767872f2b6e9c3639/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-wpar-astra62.md#L19-L43
[winds]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f2855b0afb3499636dfeca5767872f2b6e9c3639/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve-astra62.md#L17-L108
[windp]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f2855b0afb3499636dfeca5767872f2b6e9c3639/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve2-astra62.md#L176-L180
[shift]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f2855b0afb3499636dfeca5767872f2b6e9c3639/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-constraints-max.md#L185-L195
[seams]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f2855b0afb3499636dfeca5767872f2b6e9c3639/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-signedseams-astra62.md#L18-L37
[thermal]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f2855b0afb3499636dfeca5767872f2b6e9c3639/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-boxgap-fable.md#L82-L99
[range]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f2855b0afb3499636dfeca5767872f2b6e9c3639/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-scalereach-astra62.md#L29-L53
[slab]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f2855b0afb3499636dfeca5767872f2b6e9c3639/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-slabkernel-astra62.md#L107-L116
[strong]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f2855b0afb3499636dfeca5767872f2b6e9c3639/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-walk85c-repair-astra62.md#L169-L176
[strongcheck]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f2855b0afb3499636dfeca5767872f2b6e9c3639/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-checkcrossing-opus.md#L144-L149
[compact]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f2855b0afb3499636dfeca5767872f2b6e9c3639/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-band-neutral-astra62.md#L131-L150
[rotor]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f2855b0afb3499636dfeca5767872f2b6e9c3639/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-nexito-astra62.md#L200
[photon]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f2855b0afb3499636dfeca5767872f2b6e9c3639/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-band-neutral-astra62.md#L125-L130
[spectator]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f2855b0afb3499636dfeca5767872f2b6e9c3639/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-pressure-opus.md#L176-L201
[drift]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f2855b0afb3499636dfeca5767872f2b6e9c3639/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-scalereach-astra62.md#L165-L185
[chart]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f2855b0afb3499636dfeca5767872f2b6e9c3639/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-scalereach-astra62.md#L122-L129
[weakstack]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f2855b0afb3499636dfeca5767872f2b6e9c3639/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-pressure-opus.md#L211-L219
[clay]: https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf
[mk]: https://www.sciencedirect.com/science/article/pii/0550321381904910

RESULT: PROVED by hand that every Wilson/heat-kernel width projection specified in §1 remains weak through the SA physical scale and predicts a divergent full defect there. PROVED (4)–(5) and (10) for the exact calibrated Wilson measure at the growing ultraviolet side $n_\beta$: all eight electric sectors approach equal weight within zero spatial momentum, and the centre-even excited thermal weight there is $\beta^{3/2+o(1)}$ in vacuum units. Neither physical seed was proved. The first unproved step is the pinned one-wall stiffness decrement (14) from $\lfloor\beta_k^{1/30}\rfloor$ to $\lceil e^{\sqrt{\beta_k}}\rceil$ at the same calibrated coupling.
