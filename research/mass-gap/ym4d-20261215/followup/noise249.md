# SN249. An exact spherical channel on every link of a Wilson color

28 December 2026 UTC. Use the model, stationary time limit, parameters and $(L,X,R), B,Z,C,P$ of [DE249 §1](split249.md). This estimate does **not** require the ST227 moments. All identities use the two true Perron ends and divisor $\lambda^2$, for every finite side and $\beta\ge2$ there. No empirical input. Write $\omega$ for probability Haar on the unit three-sphere.

## 1. Remove the mask and all pins from the definition of the form

Fix $T=12\beta$. For a four-vector $h$ and a unit vector $u$ put
$$
 \mu_h(dx)=e^{h\cdot x}\omega(dx)/M(|h|),\qquad
 K_T(u,dx)=\mu_{Tu}(dx).
$$
There exists a **unique** probability $\sigma_C$ on $(B,U)$, one unit quaternion $U_i$ per selected link, for which the actual stationary row law is
$$
       \pi(dB,dx_C)=\int \sigma_C(dB,du)\prod_{i\in C}K_T(u_i,dx_i).
                                                                    \tag{1}
$$
Given the record the noise is independent and the same up to rotation. All positions participate without flags. This is a deconvolution on the true stationary row. Adding independent forward noise to that row would be different.

Write $S_C(f)=E\operatorname{Var}(f(X)\mid B,U)$ in (1) and $H_C(f)=E\operatorname{Var}(f(X)\mid B,Z)$ on the original triple. For all invariant $f\in L^2(\pi)$,
$$
 \boxed{\quad \frac{c}{\beta} H_C(f)\le S_C(f)\le H_C(f)
        \le \left\langle f,\frac{1-P^2}{1+P^2} f\right\rangle .\quad}   \tag{2}
$$
Given $B,Z$ the link fields $h_i=\beta F_i$ of DE249 §2 satisfy $|h_i|\le6\beta$. Let $f_A$ be the orthogonal product component on subset $A$ for the measure $\bigotimes_{i\in C}\mu_{h_i}$, integrating out $C\setminus A$ and subtracting the mean in each coordinate of $A$. For an absolute small $c_0>0$,
$$
 S_C(f)\ge E\sum_{\varnothing\ne A\subseteq C}
    \left(1-\prod_{i\in A}
       \left(1-c_0\frac{1+|h_i|}{T}\right)\right)\|f_A\|^2.            \tag{3}
$$
The norms inside use that conditional product. Any component using even one $|h_i|\ge\beta$ pays a constant. So does any component using $\ge\beta$ links even if all resultant staples cancel. A component supported on just a few weak fields is a real exception to this argument.

## 2. Inside the ball

Let $D$ be the radius-$T$ ball in $\mathbb R^4$. For $\mathcal L=1-\Delta$ denote the Dirichlet Poisson measure from $h\in D$ by $p_h(du)$ on the boundary $Tu$. Use the ordinary smooth-ball Dirichlet problem for $1-\Delta$ and Green's identity. Write
$$
   G(r)=\int_0^\infty (4\pi t)^{-2}\exp(-t-r^2/(4t))\,dt .
$$
From $G(|y-h|)$ subtract the $\mathcal L$-harmonic extension of its boundary values. The free kernel is fundamental by integrating the heat equation. The negative outward normal derivative of the resulting Dirichlet Green function gives $p_h$ against surface area. Positivity follows by the maximum principle. Since $e^{y\cdot x}$ is $\mathcal L$-harmonic for $|x|=1$, evaluation at $h$ followed by integration in $x$ gives
$$
 \mu_h=\int K_T(u,\cdot)\,q_h(du),\qquad
             q_h=\frac{M(T)}{M(|h|)}p_h.                              \tag{4}
$$
In particular $q_h$ is a probability. Apply (4) independently given $B,Z$, then discard $Z$, proving existence in (1) and the upper by conditional variance as in DE249. The last bound of (2) uses the same predictor on the two pins as DE249.

For uniqueness, a signed difference of mixing laws restricted to any measurable $B$ event and projected onto $U$ is annihilated by the product kernel. The resulting density vanishes everywhere by continuity. Integrate that zero function against the difference measure itself. Expanding the exponentials absolutely gives a sum of squared tensor moments, one for each tuple of nonnegative degrees, with strictly positive coefficients. All vanish. Polynomial density on a finite product of spheres proves uniqueness. This identifies the joint law in (1) and its posterior given $X$, without identifying the posterior of $Z$.

## 3. Uniform variance on the mixing directions

Put $a=|h|\le T/2$, $r=|Tu-h|$. The density of $q_h$ against $\omega$ is within absolute factors of the **normalized** density proportional to $e^{-r}$. To see this, sandwich the Poisson kernel against area between
$$
   -G'(r)\frac{T^2-a^2}{Tr}
   \qquad\text{and}\qquad
   -2G'(r)\frac{T-h\cdot u}{r}.                                     \tag{5}
$$
For the upper use the Green function for the tangent half-space, obtained by subtracting the reflection of the pole. This majorizes the ball Green function by the maximum principle, with equality at the touching point. For the lower put $h^*=T^2h/a^2$. Subtract $G((a/T)|y-h^*|)$ from the free kernel instead. This gives zero boundary values by inversion and is a lower bound because $\mathcal L$ on the subtracted term gives $(1-a^2/T^2)$ times that positive term in the ball. For $a=0$ subtract $G(T)$. Differentiate at the touching boundary point for each comparison to get (5). The common singularity cancels before applying the maximum principle.

Here $r\in[T/2,3T/2]$ and $-G'(r)\asymp r^{-3/2}e^{-r}$ for $r\ge1$. Indeed $t=rv/2$ in the differentiated integral gives a constant times $r^{-1}e^{-r}\int_0^\infty v^{-3}e^{-r(v-1)^2/(2v)}\,dv$. On $[1/2,2]$ the integral is comparable to $r^{-1/2}$, and outside, the substitutions $v$ or $1/v$ bound each tail by a constant times $e^{-c r}$. Normalizing gives the density comparison.

For the comparison probability use angle $\theta$ about $h$ (any axis at zero), uniform direction $\xi\in S^2$, radial weight $w=\sin^2\theta\,e^{-r}$ and $b=(1+a)^{-1/2}$. We show
$$
                  \operatorname{Var}_{q_h}g\le C b^2 E_{q_h}|\nabla g|^2. \tag{6}
$$
It suffices to use the comparison probability because variance minimizes error to constants. The derivative of $-r$ in $\cos\theta$ is between $2a/3$ and $2a$. Fix any anchor $d\in[b,2b]$. For $t\le d$ one has $\int_0^t w\le C b w(t)$ using $\sin t\asymp t$ on $[0,2]$ and bounded variation of $r$ there up to $2b$. For $t\ge d$ one has $\int_t^\pi w\le C b w(t)$. Indeed for $0\le v\le\pi-t$,
$$
 \cos t-\cos(t+v)\ge 2\sin^2(v/2)\ge c v^2,\qquad
 \sin(t+v)\le\sin t\,(1+C v/b).
$$
For $t\ge\pi/2$ the second bound is monotonicity. Integrate the resulting Gaussian majorant, using bounded interval length when $a<1$.

At each $\xi$, integrate $(g(t,\xi)-g(d,\xi))^2$ against $w(t)$ by parts on either side of $d$ using the two tails. Cauchy bounds the sum by $C b^2\int |\partial_t g|^2w$. Average $d$ with its radial law restricted to $[b,2b]$, a set of mass bounded below since its integral is comparable to $b^3e^{a-T}$ and the two tails give the same upper order for the total. For the resulting angular average over $d$ at each $\xi$, use Jensen and the ordinary Poincaré inequality on the unit two-sphere. On this annulus $|\nabla_\xi g|^2\le4b^2|\nabla g|^2$. Comparing to the constant full annular mean proves (6).

## 4. The product loss and why one factor can be sharp

For $g(u)=K_T f(u)$ differentiate in a unit tangent direction $v$. The derivative is $T\operatorname{Cov}_{K_T(u)}(f,v\cdot x)$. Rotation in the $u,v$ plane and invariance of Haar give $T E_{K_T(u)}(v\cdot x)^2=E_{K_T(u)}(u\cdot x)\le1$, by differentiating $(v\cdot x)e^{T u\cdot x}$ under that rotation. Taking the supremum over $v$ yields $|\nabla g|^2\le T\operatorname{Var}_{K_T(u)}f$ for real readings. Thus by (6) and total variance
$$
 \operatorname{Var}_{\mu_h} f
   \le (1+CT/(1+a)) E_{q_h}\operatorname{Var}_{K_T(u)}f.
$$
Bounded functions suffice first, then use second-norm approximation. The conditional expectation operator from $x$ to $u$ sends centered inputs to centered outputs, with squared norm at most $1-c_0(1+a)/T$ there. At fixed $B,Z$ these operators tensorize. Images of distinct centered subsets remain orthogonal. Apply the product of squared norm bounds separately to each component, subtract from the total squared norm and average, giving (3) and (2). Split real and imaginary parts for complex readings.

The loss of order $1/T$ at zero field is sharp for this class. For $h=0$, $q_0$ is uniform and on a linear coordinate the fraction lost is $1-A(T)^2$, with $A(T)=M'(T)/M(T)$ and $1-A(T)\asymp1/T$. This order follows by integrating $y=1-u\cdot x$ with density proportional to $e^{-Ty}\sqrt{y(2-y)}$ on $[0,2]$. In fact any rule depending only on the row and required to cost at most a fixed multiple of the pin variance over **arbitrary mixtures** of fields in this range must allow that order. A uniform random axis at strength $T/2$ produces exactly the same uniform row as zero field, but the mean pin variance fraction of this coordinate is $1-A(T/2)^2$. This is an obstruction on the enlarged mixture class. Wilson geometry need not realize those two priors.

## 5. Fixed physical increments and a common hidden sign

Take the six full colors and a normalized slowest centered invariant eigenfunction with eigenvalue $e^{-E}$. By (2), $S_C(f)\le\tanh E$. Thus $\sum_C S_C(f)\ge d/m$ on just this unit would give $mE\ge d/6$ and squared norm retention at most $e^{-d/3}$ over $m$ integer bonds **after every wait** on the entire vacuum complement. The constants in (3) are independent of volume and coupling. What remains is a lower bound on the conditional product components of that actual unit.

Here is an adverse control in which every coordinate has the same spherical kernel and every color is tested. Use $n$ links and a hidden fair sign $J$. Given $J$ draw all links independently from $\mu_{J a e}$ for a fixed axis $e$ and $a=T/2$. Set $v(X)=E[J\mid X]$, $b^2=E v^2$ and $f=v/b$. From $X$ draw the posterior sign, apply a fair binary transition of correlation $r=e^{-g/m}$ and draw an entirely new row conditional on the new sign. The normalized transfer has density $1+r v(x)v(y)$ against the equilibrium law. It is reversible and positive semidefinite. Its only nonconstant nonzero direction $f$ has eigenvalue $r b^2$. This control changes the spatial law and the crossing. Its two-neighbor conditional law need not factor. We test the inference from the row channel, not the Wilson specification.

The Bayes sign error is at most half the single-link affinity to power $n$, namely $M(a)^{-n}/2$ by multiplying the square roots of the two conditional densities. Since $1-v^2\le2(1-|v|)$, we have $1-b^2\le2M(a)^{-n}$. To realize (1) on any subset, first draw $J$, then use (4) on that subset, retaining the rest directly. This is the unique row deconvolution. Even if all links participate, the intermediate record predicts $J$ at least as well in squared loss as the final row, by conditioning. Therefore
$$
 S_C(f)\le b^{-2}E|v-E[J\mid B,U]|^2\le4(1-b^2)/b^2.
$$
All six losses are exponentially small, with no small field and no wholly unobserved extra sign in the row. For $n=m$, $\beta\asymp\log m$, the physical edge is $g+o(1)$ for either $g=1$ or $g=1/m$. Thus the proposed lower fails even for the first choice. For the second the true fixed-interval retention tends to one and stays there after any wait on $f$. A product over the modes of DE249 §4, with a separate copy per mode and $g_j$ as there, gives log heat
$$
           \sum_j\log(1+b^{2l}e^{-lg_j/m}),\qquad
                   l/m\sim C_*\log L_0 .
$$
For $L_0$ polynomial in $m$, $b^{2l}=1-o(1)$. This heat passes GA30.5 for the massive choice with $C_*>3$ and fails at order at least $(L_0/\log L_0)^3$ for the massless choice, by the same small cube of modes. Taking $g=0$ for one mode permits an additional invariant in the limiting finite-state correlation data.

## 6. Keep the common direction in the transfer

Let $A:L^2(\pi)\to L^2(\sigma_C)$ be conditional averaging by the entire product in (1). Work on the spatial invariant spaces. Equivariance follows by uniqueness in (1) and left and right invariance of the dot product under simultaneous link rotations. Put
$
                    Q=A P A^* .
$
This is an actual reversible positive semidefinite Markov operator on the record. Starting at one record, draw independent link values, take one true stationary transition, then draw the next record from its row posterior. Both the prior in (1) and the posterior must use the same stationary law. The true crossing remains between the records.

Write $r_j(P)$ and $r_j(Q)$ for their decreasing eigenvalues including multiplicities and the constant slot, padding with zeros. At every size and every integer $n\ge2$,
$
 \frac{2r_j(P)^3}{1+r_j(P)^2}\le r_j(Q)\le r_j(P),\qquad
 \operatorname{Tr} P^{3n}\le\operatorname{Tr} Q^n\le\operatorname{Tr} P^n .
                                                                    \tag{7}
$
Indeed $Q$ has the positive spectrum of $P^{1/2}A^*A P^{1/2}$. By (2) this last operator is between $2P^3/(1+P^2)$ and $P$ in form order. Apply min-max, then take powers of the scalar bounds. In particular a level at lattice energy $E$ reappears between $E$ and $2E+\log\cosh E$. Every splitting with $mE\to0$ survives, independently of its overlap with any chosen probe. This shows why the weaker lower bound in §5 can fail while the true dynamics of the records still discriminates the edge. A unit eigenvector with $r_j(P)>0$ has squared norm after applying $A$ at least $2r_j(P)^2/(1+r_j(P)^2)$.

For $s/m\to\infty$, the [GA30.5](activation30.md#limits-and-discrimination) log heat upper on $Q$ at period $n/m\sim C_*\log(s/m)$ would imply the Wilson upper with coefficient $3C_*$. The reverse implication costs nothing at the same period. Choose $n$ even if required. Repeating $n$ transitions does not amount to raising an average over one fixed record to power $n$. The trace integrates over the cyclic sequence of records, including their common priors once per position. This transfer estimate uses the full Markov normalization, no dimension factor and no per-period error term. It supplies no absolute heat upper.

## 7. Source, cost and decision

For the boundary construction compare Antti Rasila and Tommi Sottinen, [Yukawa Potential, Panharmonic Measure and Brownian Motion](https://www.mdpi.com/2075-1680/7/2/28), §2, Lemma 1, Theorem 1 (6)–(7) and proof, Corollary 1. They disintegrate at the exit time of Brownian motion and discount by $e^{-\tau/2}$ for parameter one. Here the domain is a bounded smooth regular ball with almost surely finite exit time and the data are bounded and continuous at each fixed $T$. For the exponential data one can also stop $e^{W_t\cdot x-t/2}$ at the first exit, bounded by $e^T$ up to exit. Equation (4) still needs its normalization. The off-center comparison, variance bounds and Wilson application were derived above. Searches at the main revision in DE249 for Wilson panharmonic, Wilson von Mises mixture and Wilson Poisson kernel and an open-PR search for Wilson and Poisson kernel returned no matching hit. Compare [OC245](color245.md) and [MS246](split246.md) on the conditional loss.

The tensor step in (3) retains the common mixing variable and counts separate noise coordinates as in the two distinct reading records of [DE249 §5](split249.md). Sharing the noise would invalidate the orthogonal product computation. To measure $S_C$, duplicate the entire conditional product independently at a single draw of $(B,U)$ and use half the squared reading difference. For $l$ independent trials the cost is $l$ mixing records and $2l|C|$ kernel draws, with the same bounded-variance estimate as DE249 §5. Producing one mixing record by (4) uses a true stationary triple with both end factors and $\lambda^{-2}$ and one normalized exit law per link. Without normalization the exit masses would multiply. No efficiency of sampling or stability of numerical deconvolution follows.

**Decision.** No selection or fixed-density assumption is needed for (2)–(3). Retire a lower based only on local spherical noise strength or multiplicity. The control shows why a *common* random direction must be tested for transport through the actual Wilson crossing. Seek an upper on the cyclic record integral in (7) with the actual intervening crossing, or a fixed-interval contraction on the full centered record space. A bound on the local noise loss alone can miss almost all of that change. Keep the fully integrated sign problem of [EW249](ends249.md), neutral physical loss and [GA30.5](activation30.md#limits-and-discrimination) live. Same-family working result and [finite checks](noise249.py). No total interacting match, unselected vacuum uniqueness or physical gap follows.
