# VM263. A rate for the invariant part of a whole local Wilson record

29 December 2026 UTC. Working argument with [checks](median263.py). Use the normalized ordinary isotropic Wilson SU(2) law, pressure conventions and volume-first hypotheses of [VI263](vac263extra.md). In particular use the grid and cone estimates of [MT200 §§1–4](match200.md), also on the conditional laws of VI263 §2. On the finite comparison cube use the angular proof in [AV255 §§1–2](angular255.md). No independent verification.

## 1. Bound

Fix either pair $(a,K)$ with $a=9/32,\ 1<K<2$ or $a=1/2,\ 1<K<8/7^{7/8}$. On **one** spatial cube of dyadic side $n$ assume $Z_{an}(n)\le K$, using both spatial half actions, integrated time links and the actual Perron root as in [VP263 (1)](vac263.md). Use this coupling on all volumes. For dyadic even $\ell\le n$ let $J=n/\ell$. On the unselected stationary time then spatial limit $\mu$, write $\Pi$ for conditional expectation on joint translation invariants. For gauge-invariant real readings in any one $\ell$-cube,
$$
 \boxed{\quad
 \sup_{|F|\le1}\|\Pi F-E_\mu F\|_\infty\le C_K/J,\qquad
 \sup_{E_\mu |f|^2\le1}\|\Pi f-E_\mu f\|_2^2\le 2 C_K/J .
 \quad}                                                               \tag{1}
$$
Constants may use the uniform geometric constants of the stated inputs. The second assertion follows from the finite-partition sign argument of VI263 (1). The rate matters when the reading cube grows almost as fast as the comparison side. Even if a violating component has arbitrarily small probability, there is no inverse of that probability in (1).

It suffices to argue along any putative violations with $J\to\infty$ and $J$ times the first norm unbounded. Bounded $J$ costs a constant. We use only the ratio $J$ in the angular argument, which takes dyadic scales up to $\eta J$, and length unit $\ell$ in MT200 (6a). These finite geometric estimates use no relation of $\ell$ to a prescribed physical scale.

## 2. A simultaneous average

Set $w=n/64$ and $P=w/\ell$. As in VP263 §2 take all signed cube images $\sigma F$ in one grid cell. Inside a $w$-cube average translates of each image with the same tensor product weights in all four axes. In an axis use the law of
$$
                  P/2-R+A+B,\qquad R=P/4,
$$
where $A,B$ are independent uniform integers in $[0,R-1]$ and $[0,R]$ respectively. The cell labels run from $0$ to $P-1$. These weights leave strict margins and are symmetric about $(P-1)/2$. Thus the resulting $Y_\sigma$ are exactly permuted by signed coordinate permutations of the $w$-cube. This defines deterministic averages. It imposes no independence on the field.

Write $Y=Y_\sigma$ and $Y'$ for its time translate by $n/4$. On the ordinary $n^4$ torus,
$$
                           E|Y-Y'|^2\le C_K/J^2 .                      \tag{2}
$$
Indeed the raw stride-$\ell$ spectral measure $\rho$ of $\sigma F$ has
$\rho(0<|q|_\infty\le\eta)\le C_K\eta^2$ for sufficiently small $\eta$, by the **joint punctured cube** estimate of AV255 §2 before its last strip argument. In detail, for $\eta\ge2\pi/J$ take all dyadic $L\le\eta J$ there. Then $D=J/L\ge1/\eta$, and even filter order at most $1/(100\eta)$ gives the summed upper $C(\eta^3+K^2e^{-c/\eta})$ in the fixed angular band. Transferring it back costs $C/\eta$. The dyadic shells cover the target down to below the first nonzero frequency. For smaller $\eta$ the punctured set is empty, for larger ones use total mass at most one. The shift difference kills the origin, and the product of the two geometric sums in a maximizing axis bounds the amplitude by $C\min(1,(J|q|_\infty)^{-2})$. On $2^k/J\le|q|_\infty<2^{k+1}/J$, $k\ge0$, the cost in squared norm is at most $C_K2^{-2k}/J^2$. This proves (2). A single untapered sum gives a logarithm by this argument.

## 3. Threshold before transfer

On the stationary cylinder of spatial side $n$, take a median $c_\sigma$ of $Y$. Let $t>0$ and $f(y)$ be $(y-c_\sigma)/t$ clipped to $[-1,1]$. Put $G=(f(Y)-f(Y'))^2$. The whole mark fits in the strict interior of a half circle after translation. Let $K_G$ be its half-circle kernel in stationary coordinates and ordinary Perron units. Write $\theta$ for the reflection to the other half. Then
$$
 (E_{\rm st}G)^2\le\|K_G\|_{\rm HS}^2
      = Z_n(n)E_{\rm ord}[G\,\theta G]
      \le K E_{\rm ord}G^2\le 4K t^{-2}E_{\rm ord}|Y-Y'|^2 .
$$
The first inequality tests the constant unit vector at both ends. On the stationary path, the absolute covariance of $f(Y),f(Y')$ is at most $(K-1)^{1/4}\operatorname{Var}_{\rm st}f(Y)$ by contracting the two centered endpoint predictions across the empty gap of at least $n/8$. Thus $\operatorname{Var}_{\rm st}f(Y)\le C_K/(Jt)$. Since zero is a median of $f(Y)$, using an independent copy in the variance identity yields
$$
            \Pr_{\rm st}(|Y-c_\sigma|\ge t)\le 4 C_K/(Jt).              \tag{3}
$$
Instead of bounding the full variance of $Y$ through the half-circle square root, we need only concentration in probability on this scale.

Suppose $Jt\to\infty$. As in VP263 §2, the alternating slab repetition on the ordinary $n^4$ torus gives each interval $[c_\sigma-t,c_\sigma+t]$ probability at least $(1-o(1))^{64}/K>1/2$ under the common law of all $Y_\sigma$. All medians are within $2t$ of $c=c_{\rm id}$. The symmetric event
$$
                  U=\{\max_\sigma |Y_\sigma-c|>3t\}
$$
therefore has stationary probability $o(1)$, since the list of orientations is fixed.

## 4. The competing law

If (1) fails, choose violating readings with $J\|\Pi F-E_\mu F\|_\infty\to\infty$. Then $J\|\Pi F-c\|_\infty\to\infty$ by expectation. We may choose $Jt\to\infty$ with $D=\{|\Pi F-c|>5t\}$ of positive probability at every cutoff. Condition $\mu$ on $D$ to obtain $\nu$. This preserves the Gibbs and reflection inputs by VI263 §2. On this law
$$
                  E_\nu|Y_{\rm id}-\Pi F|^2\le C/J^2.                 \tag{4}
$$
For two grid locations at maximum distance $k\ge3$ in cell units, choose a maximizing axis as time. The covariance after removing the invariant parts has absolute value at most $C(1+k)^{-2}$ by the MT200 (6a) spectral bound on the two orientations and reflected Cauchy across the gap $(k-1)\ell$. A transverse displacement only translates one argument isometrically. The zero-energy term is the common invariant pairing by MT200 §3. The first three lags cost a constant. At fixed first position the grid has $O((1+k)^3)$ sites at distance $k$, each of weight $O(J^{-4})$, which gives (4).

Thus $\nu(U^c)=o(1)$ while $U$ is stationary-rare. Apply the opposite penalty of VI263 (2)–(3), taking large volume first at fixed cutoff, then the cutoff sequence before sending the penalty to infinity. Along any subsequence with pressure correction $C_m\to C$ it gives $\liminf\|K_U\|\ge e^{-C/64}$. Deletion in VP263 §§3–4 contradicts either heat hypothesis. Those arguments require only a symmetric interior event, stationary rarity, the column lower and the indicated pressure tests. The threshold can depend on cutoff. This proves (1).

**Decision.** Test the Wilson compact heat on the chosen running. Given that upper, (1) bounds the entire conditional invariant component at every smaller scale. It gives no decay rate on the strictly positive spectrum. The faster massless grid of VP263 still passes the late comparison, while a rare frozen bit violates (1) and the compact hypothesis. Use the [one-period test](orbit263.md) separately for a physical loss. The interacting match and both Wilson upper bounds remain open.
