# SA228. Two conditional prices for the same Wilson residual

27 December 2026 UTC. Working addition to [SL228](slow228.md). Keep the precise stationary Wilson assumptions and prefixes there. On every nonwrap index after the tree, the local comparison can use **both** of
$$
 \langle u,A_i^{-1}u\rangle
 \le C\beta^3e^{2.60\beta}E[M_i|u|^2],
 \qquad
 \langle u,A_i^{-1}u\rangle
 \le C E[e^{3.20\beta F_i}|u|^2].                                 \tag{1}
$$
One may choose the smaller conditional right side separately at each preceding prefix. Here $F_i$ is the actual unscaled union action of SL228 §3. [The sharper coefficients below](#sharpening-the-full-field-price-and-its-moment) allow 2.18 in place of 3.20 throughout. The first weight has bounded mean before multiplying by its deterministic prefactor. The second has bounded moment of order $3/10$, since $0.3\cdot3.20=0.96<1$ by [MC225 (3)](mixed225.md). It remains on the **full field** sharing the innovation. Taking its conditional expectation need not preserve the fractional moment.

For the first bound note $F_i(x)=F_i(y)+l(1-y\cdot x)$ exactly, since only the six incident faces depend on $x$. In SL228 §2 this saves the $\beta^3$ cap price in the estimate on $E_v e^{.99\beta K(c)}$.

For the second we show $F_i\ge1.9(1-c)$. Indeed in the notation of SL228 §3, the opposite cubes and the $W$ face together pay at least
$\frac18\sum_k(1-y\cdot U_k)$, by $1-y\cdot U_k\le2[(1-y\cdot W)+(1-W\cdot U_k)]$. Hence at $x=y$ each of the four detours from $y$ to $U$ through $U_k$ has all five costs paid at factor $9/8$. Chord Cauchy gives $1/5$ of $1-c$ per detour. Count the common face once as well.

Given the preceding links, let $a$ be the Haar mean of any test $b$ on the cap of radius $\beta^{-1/2}$ at $U$, independent of the remaining field. On that cap the normalized tilt density satisfies
$$
 p_v(z)\ge c_0 (1+\beta l)^{3/2} e^{-1.01\beta l(1-c)-C}
$$
by the radial integral and the squared triangle inequality with slack $0.01$. Thus for every component,
$$
 E_{p_v}|b-a|^2\le C\left(1+\frac{\beta^{3/2}}{(1+\beta l)^{3/2}}
                      e^{1.01\beta l(1-c)}\right)
                    \operatorname{Var}_{p_v} b
 \le C e^{3.20\beta F_i(y)}\operatorname{Var}_{p_v} b .
$$
The first inequality compares the two means by Jensen, using cap volume. In the second use $l\le6$ and $F_i(y)\ge 1.9(1-c)$. If $l<1$ absorb $\beta^{3/2}$ by $C e^{.01\beta F_i(y)}$ since $F_i(y)\ge6-l$. Now $E[ub]=E[u(b-a)]$ for real innovations. Apply Cauchy first within each component and then over components, putting the exponential entirely on $E_{p_v}|u|^2$. As $F_i(y)\le F_i(x)$ this proves
$$
 |E[ub]|^2\le C E[e^{3.20\beta F_i(X_i)}|u|^2]\,\langle b,A_i b\rangle
$$
and hence (1). This argument for the second bound does not need the numerical cap intersection certificate. In (1) and (2) below the large exponential can always be replaced by the smaller-scale weight
$$
 1+\left(\frac{\beta}{1+\beta l}\right)^{3/2}
                       e^{1.01\beta l(1-c)} .
$$
It measures only the tilt and its alignment with the known staple. This avoids charging remote faces that happen to have large action even though the conditional link field is aligned.

The wraps cost $C\beta^{39/2}\|f\|^2$ **in total** even by the rough bound in SL228 §4. In fact $\|S_i\|^2\le C\beta^{13/2}\|u_i\|^2$ and $\|u_i\|\le\|f\|+\sum_{j<i}\|S_j\|$ for three successive solves. Thus at logarithmic running they cost $o(m)\|f\|^2$. A sufficient propagation budget on the indicated full low band is now
$$
 \sum_{i\ \mathrm{after\ wraps}}
 E\min\!\left\{
 \beta^3e^{2.60\beta} M_i E[|u_i|^2\mid\mathcal F_{i-1}],
 E[e^{3.20\beta F_i}|u_i|^2\mid\mathcal F_{i-1}]\right\}
 \le C m\|f\|^2 .                                                 \tag{2}
$$
It allows order $m$ total squared innovations where the weighted mean in the second term costs only a constant relative to the unweighted one. The lower loss follows by SL228 (2) and its spectral split, with the same waits, matching obligations and unresolved physical conclusion. Neither the required spread nor (2) is proved.

## A local control distinguishing the two propagation budgets

The difference matters in an isotropic four-dimensional nearest-neighbor Gaussian control, spatial torus side $n$, stationary time. Its precision is the lattice Laplacian plus $\mu^2 I$, $0<\mu\le1$. In a spatial Fourier mode of momentum $k$ let
$$
 j(k)=2+\mu^2+4\sum_{\nu=1}^3\sin^2(k_\nu/2),\qquad
 r+r^{-1}=j(k),\quad 0<r<1,\qquad q(k)=1/(r^{-1}-r).
$$
A stationary Gaussian transition of ratio $r$ and variance $q(k)$ has crossing coefficient one and conditional precision $j(k)$ given both neighbors by completing squares. Denote the row covariance by $\Sigma$ and the two-neighbor conditional precision by $J$. The centered transfer norm is $r(0)$, by taking products of the one-dimensional Hermites (the generating function sends degree $d$ to $r^d$ times itself).

Use site prefixes in any order, omitting no indices. Set $e$ equal to the constant unit spatial vector, $q=q(0)$ and $f=e^\top X/\sqrt q$. For $\xi_i=X_i-E[X_i\mid\mathcal F_{i-1}]$ let $s_i=E\xi_i^2$. Then
$$
 (8+\mu^2)^{-1}\le s_i\le\Sigma_{ii}\le C
 \quad(n^3\mu\ge1).
$$
The lower bound conditions on everything else including the neighboring rows. The upper sums $q(k)\le C/|k|$ off zero in the principal momentum cube. The shell of integer radius $h$ in maximum norm has $O(h^2)$ sites and each costs $O(n/h)$ before dividing by $n^3$. The zero term costs $O(1/(\mu n^3))$.

With $B=JX-Y-Z$, the actual triangular solve is
$$
 S_i=\sqrt q\,e_i B_i,\qquad u_i=\sqrt q\,e_i\,\xi_i/s_i.
$$
Indeed $h_i X_i=B_i/J_{ii}$ by conditioning and $E[B\mid X]=\Sigma^{-1}X$ by the mode formulas. Thus $E[\sum S_i\mid X]=f$. The centered Gaussian $B_i$ has covariance one with $X_i$ and zero with every other $X$ coordinate, so $d_i S_i=u_i$. This proves the equations of the solve directly since $A_i$ acts on $\xi_i$ by $(J_{ii}s_i)^{-1}$. Its inverse is bounded on this linear part uniformly. Nevertheless
$$
 \sum_i E|u_i|^2\asymp q,\qquad
 \sum_i E|S_i|^2=q(8+\mu^2).
$$
At $\mu=1/m$ these costs have order $m$ even in the gapped control, whose lowest physical energy is $2m\operatorname{arsinh}(\mu/2)\to1$. At $\mu=m^{-2}$ both have order $m^2$ and the physical edge tends to zero. In either case the squared return ratio of $f$ over $b$ steps is $r(0)^{2b}$ at every wait, with the spatial volume first. The unweighted $m^{1-2.60\cdot11/(3\pi^2)+o(1)}$ budget from charging every position the same Wilson activation would miss this gapped example. Equation (2) instead permits the natural order $m$ if the local weights stay controlled. No Wilson face or weight estimate is being applied to Gaussian variables.

## Sharpening the full-field price and its moment

The **second** weight in (1) and (2) can be replaced by $e^{\gamma\beta F_i}$ for any fixed $\gamma>41/19$, for instance $\gamma=2.18$. Consequently every fixed power $q<19/41$ with $q>0$ is available by choosing $\gamma$ sufficiently close to $41/19$, subject to $q\gamma<1$. At $2.18$ take $q=0.45$. This strengthens the fractional moment on the full stationary field. It gives no such bound after taking the prefix conditional expectation.

Use the exact extended face list of [SL228 §3](slow228.md) on the stationary path through times $-2,\ldots,2$. At the component maximum $x=y$, write
$$
 R=1-y\cdot U,\quad S=1-y\cdot W,\quad A=R+S,\quad p=\sqrt{RS},
 \quad D=1-U\cdot W,\quad d=6-l .
$$
Then $2p\le A\le d$. Projecting perpendicular to $y$ gives
$$
 D\le A-p^2+p\sqrt{(2-R)(2-S)}\le(A+2p)(1-p/2).
$$
Also $|ly-U-W|^2\le16$ gives $4d\ge lA-D+d^2/2$. Use just the chord lower on the four additional faces at each cube. It is multiplied by $9/8$ only on the $U$ side. Thus
$$
 \begin{split}
 F_i(y)&\ge d+\tfrac9{32}\sum_k(1-U\cdot U_k)
                    +\tfrac14\sum_k(1-W\cdot U_k),\\
 256 F_i(y)&\ge392d+l(72R+64S)-136D\\
            &\ge l(170R+162S)-234D+49d^2\\
            &\ge l(131R+123S-78p).
 \end{split}
$$
The second line substitutes $\sum U_k=ly-U-W$. In the last line the available remainder is at least
$$
 49d^2-39d(A+2p)+117p(A+2p)
 \ \ge\ 10d^2-78dp+468p^2\ge0 .
$$
Minimizing the quadratic in $\sqrt S$ gives
$$
             F_i(y)\ge\tfrac1{256}(131-39^2/123)lR
                         =\tfrac{19}{41}l(1-c).
$$
Replace $1.01$ in the cap proof by any $1+\epsilon$ with $(1+\epsilon)41/19<\gamma$, allowing the cap constant to depend on $\epsilon$. For $l<1$ absorb the polynomial factor using $F_i(y)\ge5$ and the remaining strict slack. This proves the replacement including $l=0$. The moment is the fixed-cluster estimate at $q\gamma<1$. The [exact coefficient checks](price228.py) cover the two quadratic payments and a failed endpoint choice of slack.

**Decision.** Use this smaller price in (2), keeping the innovation and its actual weight on one field. Bound the accumulation on the centered low subspace or exhibit a slow input where even these prices exceed the budget. The Gaussian control continues to require order $m$ total cost at positive physical mass. Same-family criticism supplied the stronger quadratic comparison. No independent verification.
