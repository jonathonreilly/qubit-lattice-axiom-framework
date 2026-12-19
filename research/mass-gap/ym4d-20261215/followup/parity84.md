# PC84. Two identical arms can put the entire force above linear degree

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. [Selection](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round84.md). Working obstruction. Independent check requested.

## Scope

Fix any $\beta>0$. Use the full spatial Wilson action $V(X)$, $N=3s^3$ links on each of the four rows, probability Haar, and $D=\nabla_X/\sqrt\beta$ in invariant frames. Retain the **actual** first temporal factor on every link in each direction. Allow a changed, smooth positive gauge-invariant mixing density on the transported next row $a$ and the middle row $y$ after deleting the starting factors. Use the same rule for the other arm, with middle row $w$. Use an independent Haar opposite row $z$. Thus the joint density on the four rows is proportional to
$$
 e^{V(x)} f_y(x) f_w(x),\qquad
 f_y(x)=\int \prod_i k(x_i,a_i)\,h(a,y)\,da,\qquad
 k(x,a)=e^{\beta x\cdot a}/Z_\beta ,
$$
where $Z_\beta$ normalizes one link. In particular the density of $X$ is proportional to $e^V(\int f_y\,dy)^2$. Put $r=D\log(f_Y/f_W)$. The spatial halves cancel. Use the actual second norm in **this** law and the polynomial projections of [DG83](degree83.md) on the entire starting row with arbitrary coefficients in $(Y,Z,W)$.

There are constants $b,c>0$ depending only on $\beta$ and examples at arbitrarily large even sides with
$$
 \boxed{\quad E|r|^2/N\ge c,\qquad
   E(r\cdot G)=0\quad\text{for every test of total degree }<bN .\quad}       \tag{1}
$$
Even the one-link conditional density ratios of $h$ are bounded independently of size. In particular **no** uniform tail tending to zero in [DG83 (3)](degree83.md) holds for this class. Indeed weight $\le L$ implies total degree $\le L/12$. This differs from the particular collection in [SQ83](square83.md), where the diagonal suppresses the signal. The obstruction also persists along sequences with both $I(Y;a\mid X,Z)/N$ and $I(Y;X\mid C,Z)/N$ vanishing, in the sense of no prescribed uniform speed of decay of the degree tail. Here $C$ is the backward first step.

**This changes the Wilson arm law.** The example can be obtained with separate random restrictions on the two Wilson arcs, without reading $X$, as in §5. It gives no lower bound on the unrestricted force. The construction uses parity and the elementary relation between dual distance and limited independence (compare [Victor Lecomte](https://victorlecomte.com/notes/k-wise-uniformity.html)). For background on polynomial estimation see [Tselil Schramm and Alexander Wein](https://arxiv.org/abs/2008.02269). The arguments here are direct.

## 1. Local, gauge-invariant letters with an exact sign change

At a central link $i$ let $H_i$ be the sum of the four spatial staples in the orientation of $x_i$, so the part of $V$ involving that link is $\beta x_i\cdot H_i$. Let $K_i$ be the first of the four in a fixed order. With a common constant $B$ sufficiently large set
$$
 v_i=(|H_i|^2 K_i-(H_i\cdot K_i)H_i)/B,\qquad t_i(x)=x_i\cdot v_i,\qquad |t_i|\le1 .
$$
All are real polynomial expressions in quaternion components. $t_i$ is gauge invariant since both endpoint multiplications are orthogonal. Use disjoint translated neighborhoods containing all these links. With all other links fixed, reflecting the $v_i$ component of $x_i$ reverses $t_i$ and preserves both Haar and $V$. Use identity for $v_i=0$. Also $v_i$ is nonzero on an open set. One can set three staples to $1$ and the distinguished one to a pure unit quaternion by changing its parallel edge. Thus both $t_i^2$ and $|D_i t_i|^2=(|v_i|^2-t_i^2)/\beta$ have strictly positive integrals on a free neighborhood.

There exists a bounded real gauge-invariant polynomial $\widetilde t_i$ on the corresponding next-row neighborhood with product convolution $k\widetilde t_i=t_i$. Indeed convolution preserves each finite degree ceiling, by rotation invariance and the sphere harmonic decomposition in each variable. On any real polynomial space with these ceilings it is strictly positive definite. Expand the product exponentials in powers of the dot products. The quadratic form is a positive sum of squares of all monomial moments, so vanishing would imply that the polynomial is orthogonal to itself. Invert on that finite space. Invariance and zero Haar mean pass to the inverse by equivariance and preservation of constants. Fix $0<\lambda<1/2$ so that $\lambda\|\widetilde t_i\|_\infty\le1/2$. This choice depends only on the local letter and $\beta$.

## 2. Two independent arms after squaring

For even $n$ use $n$ blocks of $m$ letters each on $X$, with $m$ a sufficiently large **fixed** integer. Identify binary vectors $u$ with signs $\sigma_j=(-1)^{u_j}$. Use the uniform prior on $u$. Conditional on it take the density on $a$ to be
$$
                 \prod_{j=1}^n\prod_{i\in j}(1+\lambda \sigma_j\widetilde t_i(a)).
$$
Give $Y$ a separate density $L_u(y)$ to be specified below, independent of $a$ at this stage. Their prior mixture is $h$. After the first-step convolution the factors for block $j$ are
$$
 R_{j,\pm}=\prod_{i\in j}(1\pm\lambda t_i),\quad
 g_j=(R_{j,+}+R_{j,-})/2,\quad
 q_j=(R_{j,+}-R_{j,-})/(2g_j).
$$
Write $g=\prod_j g_j$. Under the normalized square $X$ has law $\mu\propto e^V g^2$. Given $X$, the two arms draw independent vectors with **independent** signs of means $q_j$, and sample their own middle rows from $L_u$. In particular $P_y(x)=f_y(x)/g(x)$ is the conditional density of $Y$. The complete-sign score is $S_u=D\sum_j\log R_{j,\sigma_j}$. Then
$$
 r=E(S_u\mid X,Y)-E(S_{u'}\mid X,W),\qquad
 E|r|^2=2\{E|S_u-E(S_u\mid X)|^2-E|S_u-E(S_u\mid X,Y)|^2\}.        \tag{2}
$$
Here $u'$ belongs to the other arm. These formulas follow by differentiating a finite mixture and by conditional independence.

The first variance in (2) is at least $c_{\beta,m}nm$. In fact on a central link of block $j$ its conditional contribution is
$$
          (1-q_j^2)\lambda^2 |D_i t_i|^2/(1-\lambda^2 t_i^2)^2 .
$$
The first factor has a strictly positive lower bound at fixed $m$. On a single letter neighborhood the conditional density under $\mu$ is bounded below relative to Haar by a fixed positive constant. Only boundedly many spatial faces change, and in $g_j$ each of the two products changes by a bounded ratio. Apply §1. Also $|S_u|^2\le C_\beta nm$ everywhere by disjoint supports.

## 3. Reading the signs

Choose a binary linear map $F$ on $n$ bits of rank $n/2$ such that every nonzero vector in each of $\ker F$, $(\ker F)^\perp$ and $\operatorname{im} F$ has Hamming weight at least $\epsilon n$, for an absolute $\epsilon>0$. Indeed take uniform half-dimensional subspaces for kernel and image and any isomorphism from quotient to image. Each of the three subspaces is uniform, so a given nonzero word has membership probability at most $2^{-n/2}$. For small fixed $\epsilon$ the ball has size at most $\exp(n[-\epsilon\log\epsilon-(1-\epsilon)\log(1-\epsilon)])$ by the binomial formula. A union bound proves existence for large even $n$.

For each of the $n$ output bits take $l$ disjoint elementary squares on row $Y$, with all $nl$ squares link-disjoint. With $h_P$ the plaquette half trace use
$$
                 L_u(y)=\prod_{j=1}^n\prod_{P\in j}
                        (1+(-1)^{(Fu)_j} h_P(y)/2).
$$
This is a positive gauge-invariant density of integral one. The number $l$ is a large fixed integer. Both packings fit on even tori with $N\asymp n(m+l)$ using a fixed mesh. Each link of either input affects at most one local factor in each term of the mixture, giving the claimed ratio bound.

Here are estimates for two conditionally independent draws $u,\bar u$ from the posterior given $X,Y$. First, with $e_j=1-q_j^2$, for every subset $J$ of blocks there is $\theta<1$ depending only on $\beta$ and the fixed letter such that
$$
                    E_\mu\prod_{j\in J}e_j\le\theta^{m|J|}.         \tag{3}
$$
In the integral the factors $g_j^2$ on $J$ are replaced by $R_{j,+}R_{j,-}=\prod_{i\in j}(1-\lambda^2 t_i^2)$. In the measure with those $g_j^2$ deleted, each letter neighborhood in $J$ has a fixed positive conditional Haar lower bound. Integrate these factors one by one by conditional expectation to get the upper in (3). The omitted normalizing ratio is at most one, since in that same measure $E\prod_{j\in J}g_j=1$ by the individual staple reflections, and Jensen applies to its square.

The conditional error of the best sign at $X$ alone is $(1-|q_j|)/2\le e_j$. Before seeing $Y$ these errors are independent given $X$. Hence either posterior draw, averaged over $Y$, differs from the vector of best signs in at least $\epsilon n/2$ places with probability at most $2^n\theta^{m\epsilon n/2}$. If $u\ne\bar u$ with equal images, at least one draw has this many errors.

For unequal images put $\alpha=\int\sqrt{1-h_P^2/4}\,dy<1$ on a single square. At fixed $X$ write $\pi_u$ for the sign probabilities. The probability of an ordered posterior pair $u,v$, integrated over $Y$, is bounded by
$$
 \int \frac{\pi_u L_u\,\pi_v L_v}{\sum_b\pi_b L_b}\,dy
       \le\sqrt{\pi_u\pi_v}\int\sqrt{L_u L_v}\,dy
       \le\sqrt{\pi_u\pi_v}\,\alpha^{l\epsilon n}
$$
when $Fu\ne Fv$. The sum of the square-root weights is at most $2^n$. Choose $m,l$ large enough that the two bounds decrease exponentially. Thus $\Pr(u\ne\bar u)\le C e^{-c'n}$. Half the expected squared score difference between these two draws is the second variance in (2), at most $C_\beta nm e^{-c'n}$. This gives the lower bound of (1).

## 4. Why arbitrary readings of the other three rows do not help at low degree

The finite sign Fourier expansion of $L_u(y)$ involves only characters indexed by $A\in(\ker F)^\perp$, since it is constant on cosets of the kernel. Therefore
$$
 P_y(x)=\sum_A c_A(y) q^A,\qquad q^A=\prod_{j\in A}q_j .
$$
At fixed $y,w,z$, the factor multiplying a test under the **joint** law, relative to $\mu\,dy\,dw\,dz$, is
$$
                P_w DP_y-P_y DP_w .                               \tag{4}
$$
This cancellation uses both actual posterior denominators. Equal character indices cancel. Any remaining pair $A,B$ differs on at least $\epsilon n$ blocks. In a fixed derivative component at most one block is differentiated, by disjointness. A monomial of total degree $<\epsilon n-1$ therefore misses a whole undifferentiated block in the symmetric difference. Reflect **all** its central links as in §1. This preserves $\mu$, interchanges its two products, changes the sign of its $q_j$ and fixes the other factors, derivative and monomial. The integral vanishes. Linearity, truncation of coefficients and closure give (1).

For the additional information assertion both costs are at most $n\log 2$ by the hidden sign variable, since given it $Y$ is independent of the other data. Let $m$ increase arbitrarily slowly with $l$ fixed. For each fixed sufficiently large $m$ choose $n$ so large that the positive lower bound in (1) beats any prescribed vanishing degree envelope at threshold $\lfloor\epsilon n/2\rfloor$. The information densities tend to zero as $m$ increases. This last argument makes no positive uniform lower claim on the force as $m\to\infty$.

## 5. What is altered

On the ordinary Wilson torus of period $4d$, $d\ge2$, remove from each length-$2d$ arm its starting spatial half and first temporal factors. At fixed $z$ its remaining unnormalized marginal $H_z(a,y)$ in transported coordinates is smooth, strictly positive and independent of $X$. This follows by Haar change at the first row and integration of the remaining compact variables. Restore the factors and accept that arm with probability $\kappa h(a,y)/H_z(a,y)$ using a fresh uniform draw. Choose one $\kappa>0$ small enough for all $a,y,z$ at these finite sizes by compactness. Do the same independently on the other arm. The conditional law given both acceptances is precisely the law above, since all removed factors are restored and the constants cancel. The possible common spatial halves at $z$ are included in $H_z$. The ratio is gauge invariant. If $C$ includes the first temporal links their orientation variables are Haar by gauge change at the first row. They give no additional information about $Y$.

Neither the acceptance cost nor the spatial range of the rule is controlled. In the unrestricted law the factor $H_z$ is fixed by the intervening Wilson plaquettes. Replacing it by $h$ is exactly the freedom used here. No conclusion about the high degrees of that unmodified law, its physical rate or its continuum limit follows.
