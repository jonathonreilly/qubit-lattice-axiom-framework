# MH80. The remote exterior after removing any finite set of plane links

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof. Use [PL75 (2)](plane75.md), the reflected draws of [QJ78 §§2,4](join78.md), the local replacement of [PR75](predict75.md), [FD79 (2)](fold79.md) and [two-slab][two] (708), (710), (721)–(724). Independent verification outstanding. No framework premise.

## 1. Bounds

At any fixed $\beta>0$ in a stationary infinite pure SU(2) Wilson Gibbs law let $X=X_0$ be the complete time-zero spatial plane, $S$ a set of $N\ge1$ of its links, $W=X_S$ and $B=X_{S^c}$. Let $Y_R$ be all links except those internal to $[-R,R]^4$ in vertex coordinates. For $R\ge64$ suppose both ends of every link in $S$ lie in the central box of radius $R/8$. With absolute constants,
$$
 \boxed{\displaystyle
 I(W;Y_R\mid B)
    \le C(1+\beta N)\min\{1,e^{6\beta N}N\sqrt{\beta/R}\}.}         \tag{1}
$$
For a single whole plane $X_j$, integer $j\ge2$, there is **no diameter restriction**. With
$$
            D_j=\min\{a(2j)-J_\eta(j),\,J_\eta(j-1)-J_\eta(j)\}
$$
we have
$$
 \boxed{\displaystyle I(W;X_j\mid B)
      \le C(1+\beta N)\min\{1,e^{6\beta N}N\sqrt{D_j}\}.}           \tag{2}
$$
This improves the exponent $1/40$ in the missing-plane part of QJ78 (2) to $1/2$. The number of holes rather than the volume of their bounding box enters the exponential. For example at fixed coupling (1) tends to zero for $12\beta N\le(1-\epsilon)\log R$ with any fixed $0<\epsilon<1$. We do not make the same claim for the off-plane record of QJ78.

## 2. Detect a change of posterior by one joint replacement

Write $u=W$ and use probability Haar $dz$ on all $N$ links. Given the remaining field, the log weight incident to $S$ splits into two terms $\ell_+,\ell_-$ on the two closed time halves. Each gets half the central spatial terms and all its own temporal plaquettes. Set
$$
      L_\pm(z)=\exp[\ell_\pm(z)-\ell_\pm(u)],\qquad
      H=\int L_+(z)L_-(z)\,dz .
$$
Replacing all of $S$ changes at most $6N$ plaquettes, each by at most $2\beta$ in the log. Thus $0<H\le M=e^{12\beta N}$ and $H$ is the reciprocal of the normalized conditional Haar density at $u$. In the true Gibbs law its mean is one even given all the other links. This also holds at an interior placement in either reference of FD79 (2) and the open reference of PL75, taking $S$ on the shared middle row.

For $Z=Y_R$ or $X_j$, define
$$
        a(z)=E(L_+(z)\mid X)=E(L_-(z)\mid X),\qquad
        a_\pm(z)=E(L_\pm(z)\mid X,Z),\qquad
        V_\pm=E\int (a_\pm(z)-a(z))^2\,dz .
$$
The past and future are conditionally independent given $X$ by (708). They remain so given $X,Z$ since the additional observations are separate on the two sides. Let $q$ and $p$ denote the conditional densities of $W$ given $B$ and given $(B,Z)$ respectively. Then
$$
             q(z)/q(u)=a(z)^2,\qquad p(z)/p(u)=a_+(z)a_-(z).
$$
Indeed the conditional odds for the full complement are the product of the two ratios. To project such odds, average over the remaining variables with their posterior at the **current** $u$. This cancels the denominator inside the integral. The probes do not contain any link of $W$.

Let $A=\int\sqrt{pq}$ at fixed $(B,Z)$. For each admissible current $u$,
$$
 \begin{split}
 1-A^2
 &\le p(u)\int
          \left(\sqrt{p(z)/p(u)}-\sqrt{q(z)/q(u)}\right)^2 dz\\
 &\le p(u)\int\left((a_+(z)-a(z))^2+(a_-(z)-a(z))^2\right) dz .
 \end{split}                                                       \tag{3}
$$
The first difference after expansion is $(\sqrt{p(u)/q(u)}-A)^2$. The geometric mean of two nonnegative numbers is between them. Integrate (3) against $du$ and then over $(B,Z)$, obtaining $E(1-A^2)\le V_++V_-$. Since $p,q$ lie between $M^{-1}$ and $M$, $D(p\Vert q)\le C(1+\log M)(1-A^2)$. Indeed for $0\le v\le M^2$ divide $v\log v-v+1$ by $(\sqrt v-1)^2$, using the finite continuous limit at one, boundedness up to four and the log bound above four. Integrate against $q$ with $v=p/q$. Thus
$$
          I(W;Z\mid B)\le C(1+\beta N)\min(1,V_++V_-).             \tag{4}
$$
For $Y_R$, $V_-=V_+$ by reflection. For $X_j$ the negative term vanishes by (708).

## 3. Entropy cost of the test

In a joining with two independent forward draws given the same $X,Z$, use the two forward ratios for $L_+,L_-$ after reflecting the second draw. Then
$$
                      E_{\rm join} H-1=V_+                        \tag{5}
$$
by conditional independence, the tower property and $E\int a(z)^2 dz=1$. A larger common conditioning list containing $X,Z$ increases the right side by the squared-norm projection identity, provided both ratios still have their actual joint marginal with that list before reflection.

In a finite reference of §2 choose $m$ translates of $S$ with no common incident plaquette between any two translates. Given all other variables the active lists are independent, and each $H_i$ has mean one, variance at most $M$ and $|H_i-1|\le M$. The same holds after normalizing a reference of mass at most one. Consequently for any trial law with divergence at most $K$ to that reference,
$$
  m^{-1}\sum_i E_{\rm trial}(H_i-1)
          \le C\left(\sqrt{MK/m}+ MK/m\right).                    \tag{6}
$$
Indeed for $0\le\lambda\le 1/M$, Taylor's bound on the exponential gives a conditional log moment at most $C M\lambda^2$ per term. Sum and use the entropy inequality, optimizing up to the cutoff. Constants in (6) are absolute. Each selected translate forbids at most $C N^2$ possible others, by counting ordered pairs of links and the bounded plaquette neighborhoods. From a region of $cL^3$ candidate centers we can therefore select $m\ge c'L^3/N^2$ even for a sparse shape.

For (2) use the closed trial and the one-step prefix trial of FD79 (2). The central conditional density under the reference has precisely the two incident halves in §2. Both draws supply the first step since $j\ge2$. For translates a growing distance inside the cube, (5) holds with the common conditioning on the two **finite** cube endpoints. Its right side converges to $V_+$ for $Z=X_j$ as $L$ increases at fixed $S,j$. More explicitly the baseline subtracted is always one, and the squared projection of the forward ratio onto the two finite endpoints is squeezed between the projection on any fixed surrounding pair of boxes and the projection on the two full planes. Use boundedness for integration in $z$. Take the translates in the central half, then the spatial limit in (6) using each divergence rate of FD79 (2). With (4), clip at one when $M N^2D_j\ge1$. This proves (2).

## 4. Averaging all layers before choosing the shared row

For (1) a single finite conditioning experiment suffices. Take a centered spatial cube $D$ of odd side $L$ comparable with $R/2$, say the largest odd integer at most $R/2$. Let $U_t$ consist of the time links at $t$ and the spatial links at $t+1$ based in $D$, for $0\le t<L$. Let $Z_*$ contain **all remaining links** in four dimensions. In particular $Z_*$ contains the entire entering plane $X_0$. Then
$$
 \begin{split}
 \sum_{t=0}^{L-1} H(U_t\mid X_t,Z_*)
     &\ge H(U_0,\ldots,U_{L-1}\mid Z_*)\\
     &\ge L V h_4-C\beta L^3,\qquad V=L^3 .                        \tag{7}
 \end{split}
$$
Here $h_4$ is the bulk entropy density. For the first line the earlier layers together with $Z_*$ include $X_t$. For the second, conditioning on the full complement costs at most $C\beta L^3$ from the unconditional block entropy. Any two exterior configurations change only $O(L^3)$ incident plaquettes, so the normalized conditional densities differ by at most this much in log. Compare with their mixture. The unconditional entropy is at least $L V h_4$ by tiling with the shifted cells of PL75 (2).

Choose a layer with conditional entropy at least $Vh_4-C\beta L^2$. Given $X_t,Z_*$ draw two conditionally independent copies of $U_t$ and reflect the second, keeping $X_{t,D}$ as their common row. Discard the other conditioning variables. This trial on the two-step strip has entropy at least $H(X_{t,D})+2Vh_4-C\beta L^2$ by conditioning down. Each half has the true marginal. Therefore the expectation of the log of the PL75 two-step open reference is the same as for the true strip, since its log splits between the two halves. By PL75 (2) we have $K\le C\beta L^2$ in (6), using the cut cost linear in $\beta$ there.

Take candidate centers within spatial distance $L/8$ of the middle in max norm, on this layer. The supported links and incident plaquettes fit strictly inside the spatial cube for sufficiently large $R$, and the entire list of all $U_t$ lies inside the four-cube of radius $R$ about **every** such center. Hence $Z_*$ includes the translated $Y_R$ in (1). Both draws have all the links needed for their forward ratios, with central neighbors read on $X_{t,D}$. By (5) and projection each expected excess is at least $V_+$ for the translated target, equal to the same number by stationarity. Equations (6) and (4) now give (1), increasing the absolute constant for bounded radii (there use $I\le 24\beta N$ and $I\le C(1+\beta N)$).

The estimate is for the conditional law given every undamaged link of $X$. An extensively damaged plane still has a different cost. Neither the growth of $N$ allowed here nor the pointwise-in-lag bound (2) yields a positive physical exponent.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
