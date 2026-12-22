# VG149i. The marked Wilson ground state has the same sharp threshold

22 December 2026 UTC. OpenAI Codex. Working proof. Use the ordinary finite Wilson SU(2) transfer and conventions of [HT149i §1](hot149i.md), with **even** spatial side $s\ge6$. The proof uses (3), (4)'s one-link estimate and (7) of HT. It does not require the residue asymptotic, the November construction or any physical mass estimate.

## 1. Result

Let $\Omega$ be the positive unit Perron vector, $E_0$ its energy, $f$ one fundamental spatial plaquette half trace, and $P_I$ the energy projection in the physical row space. At every fixed $s$ as above and $\beta>0$,
$$
 \boxed{\quad f\Omega\in\operatorname{Ran}T^a
                   \quad\Longleftrightarrow\quad a<5/4
                   \qquad(a\ge0).\quad}                            \tag{1}
$$
There are $\delta,c,C>0$ such that for every sufficiently large $Y$,
$$
 c\,Y/\log Y\le
 \log\|T^{-5/4}P_{[\delta Y,Y]} f\Omega\|
 \le\log\|T^{-5/4}P_{[0,Y]} f\Omega\|\le C\,Y/\log Y.                \tag{2}
$$
Constants and onset can depend on $s,\beta$. Subtracting the vacuum mean from $f$ leaves the conclusion unchanged. In HT (1)–(2) the lower thus holds for **just the ground input** and uniformly over every $t\ge t_0>0$ with no upper cutoff on $t$. Indeed the ground probability is at least $e^{-t_0 E_0}/Z_{t_0}$ and its energy shift contributes a fixed factor. The ground state is neutral since the positive kernel is strictly positive and commutes with the flat flips. The same holds for $f\Omega$ by contractibility.

Finiteness in (1) and the upper of (2) follow from HT (3) on the eigenvector as in its §2. For the lower we force a large evaluation on a complex row with seven large links. A spatial reflection will keep the ground-state amplitude positive. The seven-link estimate is needed first **off** the reflected assignment, where the exponent is larger.

## 2. Exposing one link

Write $D,C,T$ as in HT and $H=D^{-1}\Omega$. Then $H=\lambda^{-1}CD\Omega$ with $\lambda=e^{-E_0}$. In particular $H$ extends holomorphically to complex determinant-one links by the convolution integral. On a fixed row its modulus is at most $C_*\exp(C_*\sum_e\|U_e\|)$, with matrix operator norms. The one-step identity for $y=fT\Omega=\lambda f\Omega$ is
$$
            D^{-1}T^{-1} y = D^{-2}(C^{-1} f C)D^2 H .               \tag{3}
$$
As in HT §3 all continuations agree by normal convergence and uniqueness. The inverses apply only on their verified domains.

The square lies in spatial plane 12 at coordinate 3 equal to zero. Orient its first edge $U$ from $a$ to $b$, and let $X$ be the remaining three real edges with path product $W(X)$ from $a$ to $b$. Thus $f=U\cdot W$. Write $B(z)=\operatorname{diag}(z,z^{-1})$. All other links are identity except as follows.

* Above the square set the two connectors **away from the square** at $a,b$ to $B(R),B(R^{-1})$ respectively, and the parallel copy of $U$ to $B(R)$. Here $R$ is large positive.
* Below the square use the same prescription with a free nonzero complex number $v$ in place of $R$. For a reversed edge the stored variable is the inverse.

The exterior staple sum of $U$ is $V=I+B(R^3)+B(v^3)$. Apart from factors independent of $U,X$, the spatial weight $D^2$ is
$$
         \exp\{\beta U\cdot V+\beta U\cdot W(X)+S(X)\}.
$$
Each other active edge has at most one nonidentity link in each exterior path, so $|S|\le C_2(1+R+|v|+|v|^{-1})$ on real $X$. There is no second spatial square containing two active edges. This enumeration uses $s\ge6$.

Let $C_X$ be the three-link convolution, $C_1$ the one-link convolution at $U$, $I_X$ the identity triple and $M_0$ the scalar quaternion coordinate multiplier. Define
$$
 \begin{split}
 g(U)&=\int C_X(I_X,X)e^{\beta U\cdot W(X)+S(X)}
                            H(U,X,{\rm ext})\,dX,\\
 F(U)&=A_0[e^{\beta U\cdot V}g(U)],\qquad A_0=C_1^{-1}M_0 C_1 .
 \end{split}
$$
The dependence on $R,v$ is suppressed. Multiplying (3) by the displayed active weight and applying $C_X$ at $I_X$ gives exactly
$$
 F(U)=e^{\beta U\cdot V}\int C_X(I_X,X)e^{\beta U\cdot W(X)+S(X)}
                    (D^{-1}T^{-1}y)(U,X,{\rm ext})\,dX .            \tag{4}
$$
Indeed $C_X$ cancels its inverse to the left of $f$, so the product in that multiplier becomes $W(I_X)=I$. Every unused link convolution has canceled. This computation can first be made with all external links real, then continued before specializing them. No inverse acts on a point mass.

## 3. The price of changing the two paths separately

We show there is a constant $\epsilon>0$ such that for every sufficiently large $R_0$ some $R\in[R_0,2R_0]$ gives
$$
 \sup_{\substack{|v|=.99R,\ \|U\|\le R+2\\ X\ {\rm real}}}
         |(D^{-1}T^{-1}y)(U,X,{\rm ext})|
                  \ge \exp[(7/8+\epsilon)\beta R^4].               \tag{5}
$$
In the supremum $U$ is complex of determinant one. We prove first that failure of this lower at any one $R$ forces an exponential loss on a reflected row, then rule out that loss throughout the interval.

Take $\epsilon=1/40$. Write $x$ for the scalar coordinate of $U$, so
$$
     U=x I+i\sqrt{1-x^2}\,{\bf n}\cdot{\boldsymbol\sigma},
     \qquad {\bf n}\in S^2
$$
with the Pauli matrices. On $|x|=R/2$ near $-R/2$ use the branch such that at $\mathbf n=e_3$ the two diagonal entries are $w^{-1},w$ with $w=2x+O(1/R)$. For real directions the norm is at most $R+2$. At $x=-R/2$, $\mathbf n=e_3$, $v=.99R$,
$$
      R^{-4}\operatorname{Re}(U\cdot V)
                       \longrightarrow -(1+.99^3)/2 .
$$
Hence on fixed small arcs about these $x,v$ angles and a fixed small cap about $e_3$ it is less than $-.95$ for large $R$. If (5) fails, (4) then gives $\log|F|\le-c_1 R^4$ there. All $c_j$ hereafter are positive constants independent of the radius.

On the same $x$ arc and direction cap, throughout $1/(2R)\le |v|\le .99R$ we have $\operatorname{Re}(U\cdot V)\le0$ after shrinking the arc and cap. In detail
$$
          2U\cdot V=2x+U_{22}(R^3+v^3)+U_{11}(R^{-3}+v^{-3}).
$$
The ratio $U_{22}/R$ is as close to $-1$ and $U_{11}/R$ as close to zero as desired. Use $|v^3|\le .99^3R^3$ and $|v^{-3}|\le8R^3$. This is why the inner radius is only a constant factor below $1/R$.

In this annulus use the integral $H=\lambda^{-1}CD\Omega$ before applying $A_0$. In [HT (7)](hot149i.md) the vector in the exponential is $z=\beta(V+W+U')$, with $U'$ a real integration link. Thus $|z|=O(R^3)$ and $\operatorname{Re}(z\cdot U)\le O(R)$. The other exponential factors cost $e^{O(R)}$. Hence $\log|F|\le C_3R^3$ uniformly. At fixed $U$, $F$ is holomorphic in $v\ne0$. Subharmonic comparison with the two bounds gives at $v=1/R$
$$
                \log|F|\le-c_2 R^4/\log R .                       \tag{6}
$$
Indeed on the outer circle take a smooth nonnegative bump bounded by one, with positive mean, supported inside the good arc. Its harmonic extension with inner data zero at radius $1/R$ has mean equal to the boundary mean times $\log2/\log(1.98R^2)$. Each Fourier mode of order $k\ne0$ has multiplier $\sinh(|k|\log2)/\sinh(|k|\log(1.98R^2))$. Their sum in absolute value is $O(R^{-2})$. Apply this to the deficit from $C_3R^3$.

At $v=1/R$ we have $\beta V=\Lambda I$, $\Lambda=\beta(1+R^3+R^{-3})$. Bound (6) extends with a smaller $c_2$ to every real direction. Indeed take $\mathbf n=e_3\cos u+e\sin u$ for any unit $e\perp e_3$. Even for complex $u$ in a fixed disk of radius 6 the leading dot product is $\Lambda x$ independent of the direction, and $\|U\|=O(R)$. HT (7) still gives $\log|F|\le C_4R^3$. Use the two-constants principle on the disk slit along a closed subinterval of the original direction cap in angle coordinates. The harmonic measure of this slit on $[0,\pi]$ is bounded below by a positive constant. Here and below one may take a strictly interior subinterval and continuous boundary data equal to one there, tapering to zero before the slit endpoints, and zero on the outer boundary. The harmonic extension is positive by the minimum principle, with positive minimum on compact sets away from the slit or up to its interior where the data are one. For the angle comparison take the slit strictly inside the already controlled interval and use compactness on the remaining angles. These constants are independent of $e,R$.

The average $\overline F(x)$ over real directions is entire in $x$. The branch ambiguity drops out by symmetry and the values stay bounded near $x=\pm1$ at each cutoff. In particular (6) holds for $\overline F$ on the same arc at radius $R/2$.

## 4. Carry the loss to the real sphere

Continue at $v=1/R$. We need a sharp upper throughout the left half-disk,
$$
          \log|\overline F(x)|\le\Lambda+C_5 R,\qquad
                 |x|\le R/2,\quad\operatorname{Re}x\le0 .            \tag{7}
$$
The constant multiplying $\Lambda$ matters. Average first over conjugations of the active link, which commute with $A_0$. The input is now $h(x)=e^{\Lambda x}\overline g(x)$ with $|\overline g(x)|\le e^{C R}$ on $|x|\le 2R$ by §2. In $x=(w+w^{-1})/2$ write
$$
 (w-w^{-1})h(x)=\sum_{l\ge0} h_l(w^{l+1}-w^{-l-1}),\qquad
                           H_+(w)=\sum_{l\ge0}h_l w^{l+1}.
$$
These are the character coefficients, with character $\chi_l=\sin((l+1)\theta)/\sin\theta$ at $x=\cos\theta$. The Laurent expansion converges on the punctured plane. On $|w|=1$, derivatives of any fixed order of the left side are bounded by $e^{\Lambda+O(R)}$. This follows from the bound on $\overline g$ by Cauchy on a fixed neighborhood, differentiating the leading exponential explicitly on the circle. Fourier integration by parts therefore gives the same bound for $\sum(l+1)^4 |h_l|$.

For $1\le|w|\le 2R$, $\operatorname{Re}w\le0$, the equation expresses $H_+(w)$ as $H_+(1/w)+(w-w^{-1})h(x)$ with $\operatorname{Re}x\le0$. Hence $H_+$ and its first two derivatives there cost at most $e^{\Lambda+O(R)}$, also on the unit disk by the coefficient bound. To pass to $A_0 h$, replace $\chi_l$ by
$$
             \tfrac12[(2(l+2)/\beta+r_{l+1})\chi_{l+1}
                                       +r_{l-1}\chi_{l-1}],
             \qquad \chi_{-1}=0 .
$$
This follows by multiplying by $x$ before the inverse convolution. The bounded signed measures of HT §4 for $r_{l\pm1}$ act on $\sum h_l w^l$ by replacing $w$ with $tw$, $0\le t\le1$, and integrating. The linear multiplier uses one derivative. Thus the transformed numerator and its first derivative on the indicated left half-annulus have the same bound, allowing polynomial factors in $R$. At $w=-1$ the numerator vanishes. The derivative bound also holds just inside the circle near $-1$, by using $1/w$ in the same half-plane. Division by $w-w^{-1}$ therefore preserves the estimate near $-1$ and elsewhere in this half-annulus. Each $x$ in (7) has a preimage there. This proves (7).

Use the deficit in (6) on the outer arc, and (7) on the rest of the boundary. A nonnegative bump supported inside the arc, vanishing on the diameter, has harmonic extension at real $-1<x<-1/2$ at least $c_3/R$. Indeed extend the outer bump oddly across the imaginary axis and apply the disk Poisson integral. The difference of the two reflected kernels is bounded below by a positive constant times $|x|/R$ on the bump. Consequently failure of (5) gives
$$
              \log|\overline F(x)|\le\Lambda-c_4R^3/\log R
                                  \quad(-1<x<-1/2).                 \tag{8}
$$

## 5. The reflected amplitude cannot be this small

First choose a real smooth function $\phi$ of $x$ supported strictly inside $(-1,-1/2)$ with $(A_0^*\phi)(I)>0$. Here is a proof of availability. For the normalized zonal functions $\chi_l/(l+1)$ the functional $\phi\mapsto (A_0^*\phi)(I)$ has values $l/\beta+r_l$ by the same Bessel derivative as [IV (7)](inverse148i.md), since the adjoint on smooth functions is $C_1 M_0 C_1^{-1}$ interpreted by the adjacent shifts. The functional with values $t^l$ has Haar density
$$
        P_t(x)=\frac{1-t^2}{(1-2tx+t^2)^2},\qquad 0\le t<1 ,
$$
by summing $(l+1)t^l\chi_l(x)$ using the geometric series. Thus away from $x=1$ our functional has density
$$
            \beta^{-1}\partial_t P_t(x)|_{t=1}
                           +\int_{[0,1]}P_t(x)\,d\mu_0(t).
$$
Use the HT §4 representation with shift zero, or multiply its $-1$ measure by $t$. The value at $t=1$ away from the pole is zero. Smooth character expansions justify differentiation and integration, since the multipliers have polynomial growth. This density is real analytic on $(-1,1)$. After multiplication by $(1-x)^2$ the first term tends to $-1/(2\beta)$ at one and the integral tends to zero by bounded convergence, using $1-2tx+t^2=(1-t)^2+2t(1-x)$. It cannot vanish on any open interval. Choose $\phi$ with the appropriate sign on a smaller interval. Thus $A_0^*\phi$ is bounded and strictly positive on a fixed neighborhood of $I$.

**Spatial positivity.** At fixed real $U,X$, replace $R$ above the square by $\zeta\ne0$ and $v$ below by $1/\overline{\xi}$, and write $\mathcal H(\zeta,\xi)$ for $H$ on this row. This is a positive semidefinite kernel of $\zeta,\xi$. In particular $H\ge0$ at $(R,1/R)$ in the original variables.

To verify it use $D^{-1}T^k D^{-1}1$ divided by $\lambda^k$ and let $k$ tend to infinity. The initial vector is invariant, so temporal gauge with the ordinary product convolutions suffices. The endpoint at which $H$ is evaluated has **no spatial weight**. The intermediate rows have full spatial weights and the far end has none. Split the history by the two planes at third coordinates $0,s/2$. Keep tangential links on both planes fixed at every time. The remaining two interiors have separate variables, since each nearest plaquette lies in a closed half. Temporal convolutions do also, with identical real positive weights for the plane variables. Under reflection use link inversion on reversed edges. In outgoing connector conventions the lower data are the reflected complex conjugates in real quaternion coordinates, since conjugating those coordinates sends $B(\xi)$ to $B(1/\overline\xi)$. Thus at fixed plane data the two interior integrals are a function of $\zeta$ and the complex conjugate of the same function of $\xi$. Integrating against the positive plane weight gives a Gram kernel. The normalized limit is $\langle\Omega,D^{-1}1\rangle H$, by the simple Perron line and compactness. The last convolution maps $L^2$ convergence to uniform convergence on compact complex row sets by its explicit kernel. The scalar is positive. This proves the assertion without positivity of a complex weight on one half.

For each large $R_0$ average $\mathcal H$ over all $X$ and over $U$ in the cap $1-x\le R_0^{-2}$, normalizing both Haar measures to probability on their domains. Call the kernel $K$. It remains positive, $K(1,1)$ is bounded above and away from zero by strict positivity and compactness of the real row, and $k(z)=K(z,1)$ is holomorphic on the punctured plane with $|k(z)|\le\exp[C(1+|z|+|z|^{-1})]$. Uniformly in $R_0$ there is $R\in[R_0,2R_0]$ with
$$
                  K(R,R)\ge |k(R)|^2/K(1,1)\ge e^{-C'R_0}.         \tag{9}
$$
Indeed the maximum modulus on $|z|=R_0$ is at least $e^{-C\log R_0}$ by log convexity between radii $1/2,1,R_0$. In the rescaled annulus $1/2<|z|/R_0<3$ slit along a closed subinterval of $(1,2)$ on the positive real radius, the slit has harmonic measure bounded below on the unit circle in rescaled coordinates. The same two-constants comparison as in §3 gives $\log\max_{[R_0,2R_0]}|k|\ge-C'R_0$ from the bound $O(R_0)$ on the other boundaries. This proves (9).

At this $R$, on all real $U,X$, $S(X)$ is real by the conjugate pairing. In the integral for $g$ its exponential is at least $e^{-CR}$ and the two remaining scalar weights have fixed positive lower bounds. Also $g\ge0$ everywhere on the real sphere and $g\le e^{CR}$. By (9) the integral of $g$ over the cap is at least $e^{-C'R}$, absorbing its polynomial volume. Therefore
$$
 \int\phi(x)\overline F(x)\,dU
    =\int (A_0^*\phi)(U)e^{\Lambda x}g(U)\,dU
    \ \ge\ e^{\Lambda-O(R)} .                                     \tag{10}
$$
Indeed the cap loses at most $\Lambda/R_0^2=O(R)$. The negative part is supported outside a fixed neighborhood of $I$ and costs at most $C e^{(1-c_5)\Lambda+O(R)}$. The left side uses the angular average because $\phi$ is zonal. This contradicts (8), proving (5).

## 6. Return to real spectral projections

Put $n=R^4$. The one-link bound in HT §3 on the seven large links of (5), all of norm at most $R+2$, gives for fixed $b$, $\alpha=1/4+b/\log n$ and any $z$ in the stated domain
$$
 \sup |D^{-1}T^{-1}z|
       \le \exp\{[(7\beta/8)e^{-4b}+o(1)]n\}\|T^{-1-\alpha}z\| .   \tag{11}
$$
Every other link is real. As in HT (3), $\|T^{-5/4+d_0/\log n}y\|\le e^{O(\sqrt n)}$ for some fixed $d_0>0$, since the input is the eigenvector. Use (11) at $b=1$ for $E_i<\eta n\log n$ with $\eta>0$ so small that $(7\beta/8)e^{-4}+(1+d_0)\eta<7\beta/8$. Use $b=-2d_0$ for $E_i>D_* n\log n$ with $D_*$ so large that $(7\beta/8)e^{8d_0}-d_0D_*<7\beta/8$. The two contributions to (5) are exponentially smaller than its lower. On the middle interval (11) with $b=0$ thus gives a norm lower $e^{(\epsilon\beta-o(1))n}$. For large $Y$ take $R_0^4=Y/(64D_*\log Y)$ so this middle interval lies in $[\delta Y,Y]$ for a fixed $\delta>0$ and $n\asymp Y/\log Y$. This proves (2), hence (1) by nesting of the ranges.

[Finite checks](ground149i.py) test the mirrored staple assignment, the harmonic propagation costs and the positive kernel calculation. No finite computation establishes (1). This rules out spending a long inverse duration even on the stationary ground input for this mark. A large positive-energy tail is consistent with a zero or a positive lower edge in a continuum construction.
