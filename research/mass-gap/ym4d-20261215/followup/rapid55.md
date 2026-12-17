# RP55. A single slack threshold for every exponential rate

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-latecrit55. Same-family working argument extending [LA55](late55.md) on precisely its common normalized volume-first Wilson scaling law. No independent verification or empirical premise.

For a common bound $D$ on initial time extent and first spatial width as in LA55, there is **one** $s_*>0$ such that for every $L>Y$ there is a finite $C(D,L)$ with
$$
 W_w\{\text{fractional slack}\le s_*\}\ge W_w/2
       \quad\Longrightarrow\quad W_w\le C(D,L) B e^{-2Lw}
       \qquad(w\ge0).
$$
The threshold can even be chosen independently of $D$. The prefactor need not be uniform in $L$.

## Crossing at the endpoint

Keep the difference, normalization, forward shift $T$, frames, ordered mixed pairs and common control in [LA55 §§1–2](late55.md). Fix $0<r\le r_*=Y^2/8$ outside the common exceptional set. In each frame put
$$
 E=\sqrt r\cosh\theta,\quad p=\sqrt r\sinh\theta,\quad
 z=r\sinh 2\theta,\quad G(\theta)=2r\cosh(2\theta) f(z).
$$
Here $G$ is the density in rapidity. In diagonal rapidity $t$ write $H_+(t)$ for the cross density and $H_-(t)$ for the conjugated reversed cross density, before pushing to $q$. Each has integral of modulus at most one, by disintegrating the **full** cross variation in the common control. By LA55, $H_+$ is another family member $G$ times
$$
 \exp\{2(T-T/\sqrt2)\sqrt r\cosh t+i\sqrt2 T\sqrt r\sinh t\}.
$$
Indeed the two shifts are $(T/\sqrt2,\mp T/\sqrt2)$, with negative tangent on the left. For $H_-$ reverse the ordered pair and conjugate, extending by $\overline{H(\bar t)}$. These identities hold first on bounded real bands. The density formula of LA55 (3) gives the principal expression
$$
 P(\theta)=\frac1\pi\sum_{s=\pm1}\int_{\mathbb R}
       \frac{\cosh 2\theta}{\cosh 2t-s i\sinh 2\theta}H_s(t)\,dt .
$$
It equals $G$ on the real line, including zero since $r>0$.

For direction $\sigma=\pm1$ and $j=0,1,\ldots$, put $b_j=\sigma(2j+1)\pi/4$, $\xi=\theta-i b_j$. At this cut only $s=-\sigma(-1)^j$ is singular. Its ratio is exactly
$$
 \frac{i\sigma(-1)^j}{2}
       [\coth(t-\xi)-\coth(t+\xi)] .
$$
In particular both principal kernels are uniformly bounded away from their cut lines, independently of real parts, by periodicity and boundedness of $\coth$ away from its poles. Crossing in direction $\sigma$ adds to $P$ and previously continued jumps the term
$$
             (-1)^j[H_s(\xi)+H_s(-\xi)] .                       \tag{1}
$$
For upward movement the first pole passes from below to above, so keeping the contour above it subtracts $2\pi i$ times its residue. The second pole moves oppositely with opposite coefficient. Downward movement reverses both signs. Split the two integrals **before** deformation. At $\Re\xi=0$ the same rule holds because each integral uses its own semicircle. This resolves the endpoint $q=r$ without dividing by a vanishing Jacobian.

Here are the uniformity details. Set $a_r=\log(2Y/\sqrt r)$. For every finite $M,h$ the continued germs for every pair are uniformly bounded on both rectangles
$$
      |\Re\theta\mp a_r|\le M,\qquad |\Im\theta|\le h .
$$
Start with $h=\pi/8$ using $P$. Induct from $h$ on width $M+1$ to $h+\pi/8$ on width $M$. For each crossed cut the two arguments of (1) have imaginary parts of modulus at most $h-\pi/8$ by the first cut distance. Their real parts stay in the two allowed ranges. Throughout the enlarged ranges $\sqrt r\, e^{|\Re t|}\le 2Y e^{M+1}$, bounding every exponential factor, including conjugated ones. Near each cut use separate semicircles of radius $1/16$ about the two real pole positions at a crossing, moving the poles by less than $1/32$. On the arcs the previous step controls the densities, and the remaining real integrals use variation at most one and the bounded kernels away from poles. These bounds do not depend on the positions. This gives holomorphic neighborhoods also on the cut, agreeing with the continued expressions on either side by residues. All earlier jumps continue by the induction hypothesis in both directions. There are finitely many crossings for each $h$. No sheets are identified. Local integral formulas, or continuation by Taylor series, preserve measurability in $r$.

## Applying the fixed window

Use each sign separately and integrate $G(\pm(a_r+x))$ for the original shifted positive measure over $0<r\le r_*$ against the common control. Its total mass is bounded by the fixed family count. Each change of variable covers the whole real rapidity axis, with absolute Jacobian one. Do not truncate by momentum sign before continuation. The resulting densities in $x$ are nonnegative on the real axis and holomorphic with uniform bounds on each fixed disk by the preceding argument. The omitted $r=0$ has no positive-energy weight by [MC55 §5](mass55.md) on this four-dimensional law. The initial difference kills static weight. No lower bound on any cross projection is used.

On $J=[\log(1/4),\log(1/2)]$ and $K=[-1/8,1/8]$ the two signs have the indicated momentum sign, with
$$
   E=Y e^x+\frac{r}{4Y}e^{-x},\qquad |p|=Y e^x-\frac{r}{4Y}e^{-x}.
$$
On $J$ we have $E\le E_-=5Y/8$, while on $K$ we have $E\ge E_+=e^{-1/8}Y$. Fix $s_*$ so small that [AW54 (3)](angular54.md) forces $r\le r_*$ and $x=\log((E+|p|)/(2Y))\in K$. This choice precedes $L$. With $X=W_w/B$, the integral on $J$ is at most $C e^{2wE_-}X$ by LA55. Its interpolation argument applies for every $0<\gamma<1$ to these same densities. Choose the circle radius in advance with $R/C_0>A^{\gamma/(1-\gamma)}$ in that argument. The two suprema on $K$ then cost at most $C_\gamma(e^{2wE_-}X)^\gamma$. Undo the fixed shift and difference on this compact energy band. Under the half-loss condition,
$$
 X\le C_\gamma e^{-2wE_+}(e^{2wE_-}X)^\gamma.
$$
Take $\gamma$ close enough to one that $(E_+-\gamma E_-)/(1-\gamma)>L$. Zero losses are trivial. This proves the claim.

## An explicit cost even for increasing initial widths

The same proof gives a stronger estimate (lead55). Put $D\ge1$ and let the initial support **spans** in time and the first spatial direction be at most $D$. Keep the same $s_*$ as above. For universal $c>0,R_0<\infty$, when $w/(1+D)\ge R_0$ the half-loss hypothesis forces
$$
 \boxed{\quad \frac{W_w}{B}\le
       \exp\!\left[-c w\log\log\!\left(\frac{w}{1+D}\right)\right] .\quad}       \tag{2}
$$
In particular any sublinear growth $D=o(w)$ still entails a cost faster than every fixed exponential in $w$. The bound is relative to the initial price $B$, not to the rest of the surviving spectral weight.

Here are details on constants. Bring the start to at most time one as in LA55. This can only increase the effective wait and decrease $B$, so it suffices to prove (2) for this placement. Take $T=24(D+2)$. On $|x|\le R$ for $R\ge2$ each integrated density has bound
$$
                    \exp(C T e^{C_1 R}).
$$
Indeed at most $n=\lceil8R/\pi\rceil+1$ steps of the rectangle induction suffice. Even at the enlarged horizontal widths, $\sqrt r e^{|\Re t|}\le 2Y e^{R+n+2}$ throughout. Each step bounds one plus the next supremum by one plus the preceding supremum multiplied by at most
$C(1+n)\exp(C T e^{R+n+2})$. This follows from the at most $C(1+n)$ residues with their exponential factors, the fixed-radius arcs and the uniform bounded kernels on the remaining integrals. In this product bound the factor multiplies the entire quantity one plus the preceding supremum. The starting variation and number of frames are absolute. Multiplication gives the claimed disk bound.

Use the node argument of LA55 directly with any integer $k\ge2$, without converting to a power of the small integral. The integral on $J$ is at most $C e^{2wE_-}X$ with $C$ independent of $D$: the forward shift contributes a multiplier at most one. Undoing the forward shift on $K$ costs at most $\exp(C T)$ since energies there are bounded. Thus, for fixed $A>1$, $C_0,C,C_1$ and all sufficiently large $R$,
$$
 X\le e^{C T-2wE_+}
   \left[A^k e^{2wE_-}X+ e^{C T e^{C_1 R}}(C_0/R)^k\right].
$$
Choose $k=\lfloor w(E_+-E_-)/\log A\rfloor$ and $R=\log(w/T)/(2 C_1)$. Increase $R_0$ so that $R$ is admissible and the coefficient of $X$ on the right is at most $1/2$. The positive disk exponent is $C\sqrt{Tw}$, whereas the negative term from interpolation is $-k\log(R/C_0)$. Absorb the bounded and linear terms by increasing $R_0$ again. This proves (2). The massless constructions in LA55 and SL54 show why a word of time span comparable with the wait and a word with an extremely small surviving fraction require separate treatment.

[Scalar diagnostic](rapid55.py) compares the directly continued mixed density of two zero-sum pairs of point marks, with measure $dp/(2E)$, to numerical integration of $P$ plus up to seven jumps in either direction. Positive plane masses include $p=0$ at the coalescing poles. The gapless plane kernel uses $E=|p|$ and both rays with $d\log|p|/2$, the two differences removing its infrared divergence. This is a separate kernel test at zero mass. It does not assume a positive four-dimensional weight at $r=0$. Wrong signs, deleting one pole and reversing the cross fail. The control of [SL54 §3](slice54.md) still allows arbitrarily small fractional slack at very small surviving loss. Neither a uniform gain relative to that loss nor a Wilson gap follows.
