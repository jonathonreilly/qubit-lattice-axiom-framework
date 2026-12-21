# SL146i. A lower bound on the joint price of the two balanced comparisons

21 December 2026 UTC. Working proof on the November selection, representation and blocking premises detailed below. No independent or formal verification. No identification of the bounded probes with the constructed field algebra.

## 1. Claim and limits

Take the ordinary isotropic Wilson SU(2) theory with probability Haar and face cost $\beta(1-\operatorname{ReTr}U_p/2)$. Use [the two comparisons (1)](sources145.md) exactly. Namely $m=m_N$, $L=L_p$, $s=mL$ divisible by four, $P(t,x)$ the raw integral at lengths $t,x,s,s$, $P=P(s,s)$, $h=s/2$, $r=\lfloor s/B\rfloor$, $v=(2r-1)B$ and
$$
 A=\frac{P(B,s)P(v,s)}{P(rB,s)^2},\qquad
 G=\frac{P(h,s)P(h,3s)}{P^2}.
$$
Use one and the same actual coupling at all shapes. Both costs are insensitive to common energy offsets per four-volume and common static multiplicity.

**For any prescribed $0<b<1$ and $0<C_*<\infty$ there is one choice of November run and a $c>0$ such that**
$$
       \boxed{\quad 4\log A+\log G\ \ge\ c L^b\log L
           \qquad(8\mid B,\quad 8\le B\le C_*m\log L).\quad}        \tag{1}
$$
This holds on sufficiently late prescribed periods and sufficiently fine meshes, allowing the mesh limit first. In particular, fix $C>0$ and $0\le a<1$ **before the choice of run**. Choose $C_*>C$, $a<b<1$. On this run [the two bounds (2)](sources145.md) cannot both hold at $B/m\sim C\log L$, even on an extraction and even with arbitrary fixed polynomial degree for $A$. The contradiction uses actual positive Wilson integrals. It uses no phase, train, reconstruction or thermal upper hypothesis.

The order matters. A pair $(C,a)$ allowed to depend on the chosen run remains open. The estimate does not decide which cost is large or imply the absence of a mass gap. In contrast with [BI146i](bits146i.md) this result does not charge an arbitrary independent static factor.

## 2. One bounded signal

Choose the first-stage constants as in [PN144 §1](wp144a.md) at the pinned November source, including the same numerical-delay selection and receipts on that witness. With $c_0>4(J_0+7)+4$ integral, use $F$ of [BI146i §2](bits146i.md), the fine conditional mean of the level-zero exponential curvature reading on a spatial face. It has values in $[0,1]$, is gauge invariant and time even, and uses a box of radius at most $c_0m$. Fix a sufficiently large multiple of four $k>8c_0$. For some even positive integer $H$ define a spatial difference along the first axis
$$
             X=(F-\tau_{Hm e_1}F)/2,\qquad
             \mathbb E_s X(0)X(km)\ge\delta=d_* k^{-8}>0.           \tag{2}
$$
Here parentheses give time centers. The constant $d_*>0$ is independent of large $k$, for the fixed first-stage data. We can take $\delta<1$. For the unshifted pair the uniform positive covariance to leading order is [MS143i (1)–(2)](signal143i.md). At offset $(k,\pm H,0,0)$ its Gaussian counterpart tends to zero uniformly as $H\to\infty$ for fixed $k$. Indeed in the Fourier formula there, discard a small ball at zero using the norm bound, then integrate by parts in the spatial momentum off the ball using the uniform derivative bound. The Gaussian product minus the squared mean tends to zero with that entry. The mean square cancels in the difference. Fix $H$ after $k$, then request a sufficiently large reference bar for these three offsets, as in PN144 §§2–3. This uses the actual normalized law, the matched rectangular tiles and disjoint randomizations in the two time slabs, regardless of spatial overlap. It proves (2). The further size condition on $k$ in §5 is imposed **before** requesting the bar.

## 3. Taking a growing product without paying for collisions

Use $N=\lfloor L^b\rfloor$ disjoint bins on the first spatial axis inside its first quarter. For instance use the middle halves of $N$ equal intervals there, retaining centers on the physical unit grid. Each has $\asymp L/N$ centers, and the bins and their half-period translates have mutual gaps $\gtrsim L/N$. All other spatial coordinates are zero. Write $x$ for a placement tuple with independent uniform positions in the chosen bins, converted to lattice units. Put
$$
            q=2\left\lfloor\frac{\delta^2 N}{8192}\right\rfloor .
$$
For sufficiently large $L$ one can select $q$ different bins so that
$$
         \mathbb E_{x}\mathbb E_s
           \prod_{i=1}^q X_{x_i}(0)X_{x_i}(km)
                            \ge (\delta/8)^q .                     \tag{3}
$$
This selection can depend on the cube. No $q$-point convergence as the cutoff is removed is assumed.

To prove it take the within-bin average of the two-mark product on each configuration. Round each of the $N$ averages independently to a sign of that conditional mean. The empirical mean $z$ of those signs has expectation at least $\delta$, hence $z\ge\delta/2$ with probability at least $\delta/2$. For a fixed sign list let $M_j$ be the mean product of $j$ distinct signs sampled without replacement. Summing over the last choice gives
$$
 M_0=1,\quad M_1=z,\qquad (N-j)M_{j+1}=NzM_j-j M_{j-1}.
$$
Put $u=\sqrt{q/N}\le\delta/64$. For $z\ge2u$, induction gives $M_{j+1}\ge(z/2)M_j$ through order $q$, since $2j/(Nz)\le z/2$. Negative $z\le-2u$ gives the same final bound with $|z|$ by evenness. When $|z|<2u$, induction in absolute value gives $|M_j|\le(4u)^j$ since $(2+1/4)/(1-u^2)\le4$. Thus the expected $M_q$ is at least
$(\delta/2)(\delta/4)^q-(\delta/16)^q\ge(\delta/8)^q$
eventually. Undo the independent rounding and average over the subsets. Some subset gives (3). Simply deleting every collision from unrestricted sampling can lose much more than the signal.

## 4. Uniform rectangle estimate

Use the ordinary symmetric transfer $R$ with both spatial half weights, integrated time links, vertex projection and division by its true Perron value. Put $Z(t)=\operatorname{Tr}R^t$. Set $w=km/2$. Write $K_x$ for the width-$w$ transfer with the product of the $q$ marks at its middle row and the same normalization per step. All their supports fit in that slab. Its absolute kernel is bounded pointwise by $R^w$. At independent placements $x,y$ in the same selected bins put
$$
 J=\frac{\mathbb E_{x,y}\operatorname{Tr}
       R^{s/2-2w}K_x^*K_y R^{s/2-2w}K_y^*K_x}{Z(s)} .
$$
Then, with $C_0$ independent of $q,L,m$ and of the bin subset,
$$
                      J\le\sqrt G\,(C_0 N/L)^q.                    \tag{4}
$$

Here are the uniformity details of the diagonal argument. Use [the tilted splitting and closing, §1](rect145.md) for each sign of $t\pm x_1$. Each straddling face splits by the positive tensor expansion of $e^{-\beta}e^{\beta q_+\cdot q_-}$ on the two path quaternions. Interior marks can be arbitrary functions of their local links with modulus at most one. Reflection makes successive layer kernels adjoints. The positive two-layer transfer $D_0$ has length $n=s/2$ around the cube, with a commuting half-translation $V$ at the seam. Keep that unitary in one unused gap. Its **unshifted** raw trace $P_d=\operatorname{Tr}D_0^n$ obeys
$$
                   P_d\le P(h,2s)\le P\sqrt G .                   \tag{5}
$$
Indeed the period vectors $(s/2,s/2),(s,-s)$ give time $h$, spatial size $2s$ and an axial translation, removable in the upper by positivity of the axial transfer. Use log convexity in the spatial length for the second inequality. The other sign uses the reflected geometry. We have not equated $P_d$ to $P$.

For an interior marked kernel $M$ of integer length $l$ in two-layer steps, and a dyadic integer $p\ge2$ with $l\le n/p$, we use
$$
             \|D_0^u M D_0^v\|_p\le P_d^{1/p},
             \qquad u,v\ge0,\quad u+v=n/p-l.                       \tag{6}
$$
Here all constituent marks have modulus at most one. The constant is exactly one even for growing $p$. The two endpoints for $p=2$ are reflected pairs inside the untwisted integral with total length $n$. Their absolute integrals are bounded by the empty integral by pointwise domination **after** contracting all split faces. For higher dyadic $p$ the squared endpoint norms are the $p/2$ norms with the joined slab $M^*M$ or $MM^*$ and the two equal pads $n/p-l$. This joins actual reflected marks in disjoint interiors and the same domination applies inductively. Interpolate between endpoints by moving the pad on a strip, with imaginary powers contractions and Schatten duality. One can first do the strip on finite positive spectral subspaces and take limits. Zero pads can use the full endpoint bound just proved. The dyadic induction needs no inequality on absolute feature coordinates.

In the normalized rectangle at fixed $x,y$ the four marks for one bin project along either tilt into two pairs separated by half the period, each pair having separation $d_i+O(1)$ in physical layer coordinates, $d_i=|x_i-y_i|/m$. All fixed offsets and support widths including $H,k,c_0$ are absorbed in the constants. Other bins and their half-period images are at distance at least a constant times $L/N$. In each elementary difference use
$$
     1-\tau_{Hm e_1}=(1-D_+)+D_+(1-D_-),\qquad
     D_\pm=\tau_{(Hm/2)(e_1\pm e_t)} .
$$
For a summand of this expansion let $r_i^\pm$ count the signs of the four differences, $r_i^++r_i^-=4$. For one sign, expand the other sign into translates. Group each projected pair of a bin with $d_i$ below a sufficiently large fixed threshold into one bounded slab, expanding its differences. In each far bin use separate slabs, continuing each mark carrying the chosen sign in its own complex displacement along that tilt, in physical units. This means changing only the two adjacent free powers by opposite amounts $\pm m z$. At grid displacements the two-layer shift gives the intended translation, reversing the sign of the parameter if needed.

Take disks of radii $c_1 d_i$ for a sufficiently small fixed $c_1>0$. Internal gaps remain positive. External gaps remain at least $c_2 L/N$ in physical units. Each singleton has an external side, as does each grouped pair. Choose a dyadic $p$ between $C_1 N$ and $2C_1 N$ for a sufficiently large fixed $C_1$. Take all padding for (6) from those external gaps, reserving room for both neighboring slabs. This works since $L/N\to\infty$ and the widths are bounded in physical units. The real residual powers are positive. A remaining gap of real length $g$ in two-layer steps uses Schatten exponent $n/g$. All reciprocal exponents including the marked factors add to one. Imaginary powers and $V$ cost at most one. Thus the analytic numerator is bounded on the polydisk by **one** $P_d$, independently of the number of factors. There are no shifted field evaluations at nonintegral sites.

Use Cauchy once per active variable and integrate along the fixed difference strides on the inner half disks. For the opposite tilt use the same summand before expanding the complementary signs. The two bounds on that summand divided by $P$ are
$$
             \sqrt G\,C_2^q \prod_i(1+d_i)^{-r_i^\pm}.
$$
Constants absorb the finitely bounded near-bin distances and at most exponentially many expansions. Geometric averaging gives exponent two in each bin. Summing the original expansions costs only another fixed factor to the power $q$. Each independent bin average of $(1+d_i)^{-2}$ costs at most $C N/L$ by summability. This proves (4) without any off-grid polynomial interpolation or constants from fixed-order continuum returns.

## 5. Pay for the expanding transfer before propagating

Use the scalar shift of [TC145 §2](ten145.md), $T=e^\xi R$ with $\xi=(\log Z(s)-\log Z(v))/(v-s)$ and $Z'(j)=\operatorname{Tr}T^j$. Then $Z'(v)=Z'(s)$ and for $B\le j\le s$,
$$
              Z'(j)/Z'(s)\le A^{(s-B)/(v-s)}\le A^2 .             \tag{7}
$$
This follows by bounding the log at $rB$ by the chord on $[B,s]$, then by convexity. Use $K'_x=e^{\xi w}K_x$. For eigenvalues $t_i$ of $T$ keep the exterior set $I=\{0<t_i\le e^{\alpha q/s}\}$ where $\alpha$ will be fixed. The removed thermal probability is at most $\exp[-\alpha q(v-s)/s]$ by comparison with $v$. Set
$$
 C_I(u)=\frac{1}{Z'(s)}
       \mathbb E_x\sum_{i\in I,j}
           t_i^{s-2w-u}|(K'_x)_{ji}|^2 t_j^u
$$
for integer $0\le u\le s-2w$ with zero powers identities. The full value at $u=w$ is (3), since the two centers are $2w$ apart. The removed part costs at most the square root of the removed probability. Indeed with $M=(K'_x)^*T^wK'_x$ use Cauchy on its diagonal and
$$
     \sum_i t_i^{s-6w}|M_{ii}|^2
           \le\operatorname{Tr}(T^{s-6w}M^2)\le Z'(s).
$$
The last step uses pointwise domination of the kernel of $M$ by $T^{3w}$. Take $\alpha$ large depending only on $\delta$, using $v-s\ge s/2$. Hence $C_I(w)\ge(\delta/16)^q$. Also $C_I(0)\le1$ by the same kernel domination. The positive sum is log convex in $u$ by Hölder, including the endpoint by the identity convention. For $u=\max(w,B/2)$,
$$
             C_I(u)\ge \exp[-q\log(16/\delta)\,u/w].               \tag{8}
$$

Define $Q$ by averaging $K'_x 1_I T^{s-2w-u}(K'_x)^*/Z'(s)$ in $x$. Here $1_I$ denotes the exterior spectral projector. In $\operatorname{Tr}Q^2$ the entry squares of $(K'_x)^*K'_y$ have two powers of length $s-2w-u$ on $I$. Reducing each to $s/2-2w$ costs at most $e^{\alpha q}$ in total, since $s/2-u\ge0$. Restore all indices in this positive sum. The scalar shifts in the resulting full-width rectangle cancel, giving $\operatorname{Tr}Q^2\le e^{\alpha q}J/Z'(s)$. Thus (7) and Hilbert–Schmidt Cauchy give
$$
       C_I(u)^2=(\operatorname{Tr}T^u Q)^2
           \le e^{\alpha q} A^2 \sqrt G\,(C_0 N/L)^q .             \tag{9}
$$
Truncating only after the long wait could have cost the entire exponent. Here the truncation is paid at the original short separation.

Combining (8)–(9) yields
$$
  2\log A+\tfrac12\log G
   \ \ge\ q\big[\log(L/N)-\log C_0-\alpha
      -2\log(16/\delta)\max(1,C_*\log L/k)\big].
$$
In §2 require $2C_*\log(16/\delta)/k<(1-b)/2$, possible because $\delta=d_* k^{-8}$. Since $q\asymp_\delta L^b$ this proves (1).

The [finite checks](slots146i.py) test the sampling bound and the truncated spectral comparison with a growing transfer, including a nontrivial spatial translation. For local diagonal reflection see [Kazakov and Zheng §3.2](https://doi.org/10.1007/JHEP03%282025%29099). The sampling recurrence is the elementary symmetric sign recurrence, compare [Krawtchouk transforms §4](https://link.springer.com/article/10.1007/s13373-018-0132-2). Both arguments used here are given above or in the cited lane derivations. None of the checks certifies the external hypotheses.
