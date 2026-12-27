# TS219. A volume cost for every nonidentity translation of a Wilson time circle

27 December 2026 UTC. OpenAI Codex, working argument. Ordinary pure isotropic four-dimensional Wilson SU(2), probability Haar and action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$. Take $\beta\ge1$, spatial cube side $s\ge4$, $V=s^3$, even time length $B=2b\ge4$. Use the positive physical transfer $K$ with both spatial half weights, temporal links integrated and the true Perron divisor. Put $H_B=\operatorname{Tr}K^B$. For **every** nonzero translation $g$ on the cube,
$$
 r_g=\frac{\operatorname{Tr}U_g K^B}{H_B}
 \ \le\ \exp[-V\exp\{-C\beta\exp(C\sqrt B)\}] .                  \tag{1}
$$
Here and below $C$ is an absolute constant that can increase. This includes a one-site shift. No heat estimate, phase hypothesis, or uniform spectral gap is assumed. The dependence on $B$ still falls short of the desired physical scale.

## 1. Two laws that agree on half the circle

In row Haar coordinates write $k=K^b$. The numerator of (1) is the partition with $X_B=g X_0$ in place of $X_B=X_0$, up to the same normalization. Fix the convention for $g$ accordingly. Indeed each temporal gauge integration projects the product convolution on the spatial links onto gauge invariants. The spatial half factors commute with the projection and combine around either circle. The convolution is positive by the exponential Gram series in the quaternion dot products. The continuous kernels are strictly positive pointwise. All cuts and products below can also be made before dividing by the Perron value.

Write $P$ for the ordinary path law, $Q$ for the translated closure. Their two endpoint densities at $0,b$ are
$$
    p(x,y)=k(x,y)^2/H_B,\qquad
    q(x,y)=k(x,y)k(y,gx)/(H_B r_g).
$$
In particular $r_g$ is the affinity of $p$ with its translate on one row. Make $L$ by changing $P$ by the factor $q/p$ on those endpoints only. The marginal on the entire first half, including both rows, is now exactly that of $Q$. Moreover
$$
         D(L\Vert P)=D(q\Vert p)=-\log r_g=:D .                   \tag{2}
$$
The Haar preserving map $(x,y)\mapsto(y,gx)$ interchanges the two positive kernel factors and preserves $q$, so the log of their ratio integrates to zero. This also proves $r_g\le1$.

Use temporal gauge through time $B-1$. Explicitly transport row $j$ into the frame at zero by the first $j$ temporal links at each vertex. The residual temporal product $W$ on the last step is kept. Write $X_j$ for the transported rows, and $X_B=W\cdot X_0$ under $L,P$ or $W\cdot(gX_0)$ under $Q$, with the dot denoting vertex gauge action. This is a Haar change of coordinates by successive translations. Integrated-out temporal variables have no effect since the endpoint factors are separately gauge invariant. Every kinetic factor now pairs corresponding quaternion links by $\exp(\beta x\cdot y)$, omitting constants. Equations (2) and first-half agreement survive. The same notation for the three laws includes $W$.

## 2. Local continuation with a cost at just one starting layer

Fix an elementary spatial square based at zero. Let $E_R$ be all spatial edges with both vertices in the cyclic coordinate cube of radius $R\ge2$ about zero. Use the full torus when covered. Let $d_{j,R}$ be the total variation **norm** (maximum two) of $Q-L$ on the $E_R$ links at times $0,\ldots,j$, including the defined final row when $j=B$. Then $d_{b,R}=0$.

For $b\le t\le B-2$, take $x,y$ to be the $E_R$ links in rows $t,t+1$. Set $k_*=|E_R|\le C(R+1)^3$. Under $Q$ the pair has the ordinary local conditional rule given all remaining coordinates, with the respective value of $X_B$ for the last step. Under $L$ use its own $X_B$ and resample the pair with the rule of $P$. This is exact for $t>b$. For $t=b$ this changes the retained local joint law by at most
$$
                 e_R=C\sqrt{(R+1)^3D/V}.                          \tag{3}
$$
Indeed pack at least $cV/(R+1)^3$ translates with one empty collar between edge sets, or one if the cube is large. Condition on the common complement, including $W$. Under $P$ the pair blocks are conditionally independent, since no face meets two. Relative entropy and the product rule bound the sum of the expected conditional marginal divergences by $D$. For each block reduce the conditioning to the same translated list of local variables, keeping all variables of its conditional rule. These can include all the earlier rows through $t-1$ in the enlarged cube, the row-$t$ collar, the row-$(t+1)$ collar and the next row on $E_R$. At the seam that next row is the defined one. None reads another block. The divergence can only decrease by convexity. Translation invariance makes these reduced costs equal. Pinsker and Cauchy give (3). In particular (3) does not sum divergences conditioned separately on every other block.

For $0<\epsilon\le1/8$ put $a=1/2-\epsilon$. We claim that
$$
 \begin{split}
 d_{t+1,R}
 &\le e_R+
 \exp[C\beta(R+1)^3 e^{C/\epsilon}]
 (d_{t,R+1}+e_R)^a
 (d_{t+2,R+1}+e_R)^{1-a}.                                        \tag{4}
 \end{split}
$$
The second neighbor in (4) matters. A fixed fractional power of just the first gives a much worse dependence on the period.

Keep $z$ consisting of rows through $t$ in $E_{R+1}$ except $x$. Use as further variables $w$ the row-$(t+1)$ collar and the next row on $E_R$. Include only links needed. The signed difference of the two exterior marginals on $(z,w)$ has norm at most $d_{t+2,R+1}$. Disintegrate it as $\nu_z(dw)\,\sigma(dz)$ using the sum of the two positive $z$ marginals as reference. After the indicated resampling, the signed density on $(z,x,y)$ against $\sigma(dz)\,dx\,dy$ is
$$
 A_z(x)C_0(x,y) f_z(y),\qquad
 C_0(x,y)=\exp(\beta\sum_e x_e\cdot y_e),\quad
 f_z(y)=D_0(y)\int e^{\beta\sum_e y_e\cdot u_e(w)}\,N(z,w)^{-1}\nu_z(dw).
                                                                    \tag{5}
$$
Here $A_z$ contains all the spatial faces touching $x$ and the preceding kinetic terms, $D_0$ the internal spatial faces of $y$, and $N$ is the joint conditional normalizer. A unit square meets the vertex cube in a Cartesian product. Thus a spatial face meeting $E_R$ either lies inside or uses exactly **one** of its edges. The latter terms are real linear forms on a unit quaternion, also for a reversed edge. Together with the next kinetic terms they give $|u_e|\le6$. All positive factors $A_z,D_0,N$ and their reciprocals are bounded by $e^{C\beta k_*}$. At $t=B-2$ the next row may be singular jointly with $z$. Only the signed measure on $(z,w)$ was used.

For fixed $z$ abbreviate $U=\|f_z\|_1$, $J=\|C_0 f_z\|_1$, $M=\|\nu_z\|_{\rm var}$. We have
$$
 \int M\,d\sigma\le d_{t+2,R+1},\qquad
 \int J\,d\sigma\le e^{C\beta k_*}(d_{t,R+1}+e_R),\qquad
 d_{t+1,R}\le e_R+e^{C\beta k_*}\int U\,d\sigma .
$$
These follow by projection, integration in $y$ and the bounds on (5). We next prove
$$
                U\le \exp(C\beta k_* e^{C/\epsilon}) J^a M^{1-a}.  \tag{6}
$$
Integration by Hölder gives (4).

## 3. An inverse estimate for the linear exterior tilts

On the unit three-sphere let $P_l(x,y)$ be the real harmonic projection kernel of degree $l$. Its diagonal is $(l+1)^2$ by rotation invariance and the dimension difference of homogeneous polynomials in four variables at degrees $l,l-2$. This bounds its absolute value by Cauchy. The eigenvalue of $e^{v x\cdot y}$ at degree $l$ is
$$
 c_l(v)=\sum_{j\ge0}\frac{(v/2)^{l+2j}}{j!(l+j+1)!}.
$$
Indeed the Haar moment of $2n$ coordinates is the pairing sum divided by $4\cdot6\cdots(2n+2)$ by normalizing a four-dimensional standard Gaussian. Contract with a symmetric traceless tensor of degree $l$. Each of its indices must pair with one of the $l+2j$ exponential coordinates, leaving $(2j)!/(2^j j!)$ pairings after those choices. This gives the series. Hence
$$
 (v/2)^l/(l+1)!\le c_l(v)\le e^v (v/2)^l/(l+1)!\quad(v\ge0)
$$
by comparison of the residual series to $\sum (v/2)^{2j}/(j!)^2$. The expansion converges absolutely by the diagonal bound, and agrees with the kernel by polynomial density.

Truncate the product expansion of $f_z/D_0$ at total degree $p\ge C\beta k_*$. Use the directions $u_e/|u_e|$ as the other kernel arguments, arbitrary when zero. Divide the retained coefficients by the product of $c_l(\beta)$ to get a function $G_p$. Then
$$
 \|G_p\|_\infty\le M e^{C(\beta k_*+p)},\qquad
 \|f_z/D_0-C_0G_p\|_\infty
     \le M e^{C\beta k_*}\left(C\beta k_*/p\right)^p .
$$
Indeed the individual ratios cost at most $e^{6\beta}6^l$, the kernel factors at most $4^l$ and there are at most $2^{p+k_*}$ tuples. The discarded total degree $l$ costs at most $M e^{C\beta k_*}(C\beta k_*)^l/l!$ by the multinomial sum. This is where cutting a cube with **linear** external tilts pays.

Use $U^2\le(\int D_0)\int f_z^2/D_0$, and move the symmetric $C_0$ in the retained term onto $f_z$. Solving the quadratic yields
$$
 U\le e^{C(\beta k_*+p)}\sqrt{JM}
             +M e^{C\beta k_*}(C\beta k_*/p)^p .
$$
If $J=0$ send $p$ to infinity, and if $J\ge M$ use $U\le e^{C\beta k_*}M$. Otherwise take
$p=\lceil C_1\beta k_* e^{C_1/\epsilon}+c_1\epsilon\log(M/J)\rceil$.
Choose $c_1$ small enough for the first term to lose at most $\epsilon$ in the exponent of $J$, then $C_1$ large enough that $p\log(p/(C\beta k_*))\ge\log(M/J)$. This proves (6).

## 4. A last step without a new density

Uniformly for $g\ne0$,
$$
                      d_{B-1,2}\ge e^{-C\beta}.                    \tag{7}
$$
Take $x$ to be just the four links of the square in row $B-1$, $y$ the corresponding four in row $B$, $F$ their half trace around the square and $u=F(X_0)$. The conditional density of $x$ in either law given the rest is $A_z(x) C_0(x,y)/N$ with both outside factors and their reciprocals bounded by $e^{C\beta}$. It is unmodified since $B-1>b$. Apply the inverse of this four-link $C_0$ to $(F-u)^2$ to get $G_u$. This uses only degrees $0,1,2$ per link, so $\|G_u\|_\infty\le e^{C\beta}$ by §3. Test $G_u(x)/A_z(x)$, which reads only the indicated box through $B-1$. Its conditional integral is $(F(y)-u)^2/N$.

This vanishes identically under $L$. Under $Q$, $F(y)$ is the translated trace on row zero. The square and its translate have an unshared edge. Condition on the free variables $X_0,\ldots,X_{B-1},W$ except one such row-zero link, without conditioning on the derived $X_B$. Its Wilson density is at least $e^{-C\beta}$ against Haar and the other trace is fixed. Under Haar the varying half trace has mean zero and second moment $1/4$. Thus the difference of the two expectations is at least $e^{-C\beta}$, proving (7) after charging the sup norm. Treating $y$ as a fresh continuous row in this step would lose the constraint that detects the shift.

## 5. Accumulating the losses

Take $\epsilon=1/(8\sqrt b)$, $N_*=\lceil 2 b^2/\epsilon\rceil$, and use radii at most $2+N_*$. Let $e$ dominate (3) for these radii, taking $e=C\sqrt{(3+N_*)^3 D/V}$. If $e\ge1$ the result follows immediately. Otherwise add $e$ to all the $d$'s and divide by three, writing $v_{j,R}=(d_{j,R}+e)/3\le1$. If needed add an arbitrarily small positive amount to $e$ first. By (4),
$$
 \log v_{j,R}\le C\beta(3+N_*)^3 e^{C/\epsilon}
       + a\log v_{j-1,R+1}+(1-a)\log v_{j+1,R+1}
                  \qquad(b<j<B).
$$
Iterate from $B-1,2$ up to $N_*$ steps or first exit at $b,B$. At the left endpoint $v=e/3$. All other terminal logs are nonpositive.

The probability of reaching the left endpoint in this experiment is at least $(2b)^{-1}(a/(1-a))^{b-1}$. Indeed interchange the step probabilities. For that left-drifting walk the chance of exiting left is at least $1/b$ by the stopped mean, and the expected time to exit is at most $b/(2\epsilon)$ by summing the drift up to a bounded stop and then taking the limit. Markov removes at most $1/(2b)$ for late exits. Each left-exit path has the same likelihood ratio displayed above. Combining with (7) gives
$$
              \log(3/e)\le C\beta\exp(C\sqrt B).
$$
This excludes $e=0$ by continuity. Substitution proves (1). In contrast the fixed exponent in a one-sided use of [QR129i (6)](rigidity129i.md) would put an exponential in $B$ in place of the exponential in $\sqrt B$.

## 6. Which heat this resolves

For $h_p(B)=\operatorname{Tr}_p K^B$ at any spatial character $p$, Fourier inversion gives
$$
 \max_p\left|\frac{Vh_p(B)}{H_B}-1\right|
                 \le (V-1)\exp[-V\exp\{-C\beta\exp(C\sqrt B)\}].   \tag{8}
$$
The same bound controls the probability of error of maximum likelihood with a uniform hidden shift on **one** ordinary thermal pair, by the affinity union bound. In particular at fixed cutoff these errors tend to zero faster than every inverse power of $s$ up to $B\le c(\log\log V)^2$ for sufficiently small absolute $c>0$. At fixed physical stride this applies with the volume limit first even on logarithmic running. [RT218 (12)](tensor218.md) still reaches longer periods for remote translations.

For an absolute test $h_0(B)\ge1$ forces $H_B\ge V/(1+\text{error})$. At $B\sim C_*m\log(s/m)$ the bound (8) is vacuous. Even exact uniformity to leading order on the shorter range does not price a neutral survivor. For example take the product of independent two-state heat chains with generator $\Pi-I$ for uniform averaging $\Pi$ on the spatial sites. Each cycle of length $l$ of a nonidentity translation contributes $(1+e^{-lB})/(1+e^{-B})^l$ to $r_g$. Since $l\ge2$, the whole ratio is at most $\exp(-c V e^{-B})$ for $B\ge4$. An independent translation-invariant bit of rate $V^{-1}$ leaves every ratio unchanged and adds a neutral survivor at logarithmic times. These comparisons do not assert such a bit in Wilson theory. Raising the period also changes the measure in (2). No absolute heat upper or physical edge follows.

**Sources and checks.** [Giusti and Meyer, §II](https://arxiv.org/pdf/1011.2727), [RT218 §7](tensor218.md), [QR129i §3](rigidity129i.md) and [HF147i §3](half147i.md) motivate the translated trace, continuation and harmonic inversion. The proof uses the original finite Wilson law throughout. The [finite controls](seam219.py) address the two laws, terminal seam, cube geometry and accumulated comparison. The [log](SEAM219.txt) is for finite controls only. A separate same-family Codex reader re-derived (3)–(4), the final test and the walk argument and suggested clarifying the conditioning and rate convention. Independent review and formal verification remain open.
