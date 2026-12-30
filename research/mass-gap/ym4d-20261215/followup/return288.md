# NR288. One pair of futures per row, with uniform comparison in both directions

30 December 2026 UTC. Working proof using [PQ288](critic288.md), [PS287 §1](critic287.md), [W10.3–5](ward10.md) and [CE287 (1)](critic287cube.md). Same-family discussion of the harmonic remainder and of the clipping. [Exact controls](return288.py). No physical input or independent verification.

## 1. Result

Take ordinary pure isotropic four-dimensional Wilson SU(2), probability Haar, face cost $\beta(1-\operatorname{Tr}U_p/2)$ on every positive face, time links integrated and both spatial half actions. Take stationary time first on a periodic spatial cube of any integer side $s$. Divide by the actual Perron eigenvalue. Write $P$ for the reversible stationary transform on $\pi$, $\rho$ for its first nonconstant ratio, $M\ge2$ and $r=\rho^M$. Use the whole exterior weight $H$, its readings $F$, $a(x)=\|F(x)\|$, $\nu=a^2\pi/2$, $Z=\operatorname{Tr}P^M$, even $p$ and $\eta=2\log Z/(p-1)$ of [PQ288 §1](critic288.md).

Start a free $P$ path at $\nu$. At each $X_i$, take just one pair $Y_i,Y_i'$ of independent next rows from $P(X_i,\cdot)$, all pairs independent given the path. Put
$$
 J_* = E_\nu\left[1\wedge\sum_{i=0}^M
              \frac{\|F(Y_i)-F(Y_i')\|^2}{a(X_0)^2}\right].
$$
For $\beta,s,p$ each sufficiently large, with **no relative growth condition** and absolute $C$,
$$
 \boxed{\qquad 1-r\le C(J_*+\eta),\qquad J_*\le C(1-r+\eta).\qquad}       \tag{1}
$$
This removes the $\lceil\beta^{25}\rceil$ extra initial pairs of PQ288 and upgrades its vanishing comparison to a linear estimate with explicit entropy error. It does not make the $P$ sampler or the computation of $F$ cheap. The inputs use the one-sided stationary law, with its Perron factor.

## 2. A local estimate allowing every side parity

Here is the only Wilson-specific ingredient needed below. As both $\beta,s\to\infty$ one has $\rho\to1$ uniformly. We give a point proof to keep the order of limits explicit. With $e$ a positive spatial $12$-face, $e_j$ its time translate by $j$, use the row observable
$$
 B_e=\beta(1-(\operatorname{Tr}U_e/2)^2).
$$
For integers $1\le j\le R/8$, $R\ge16$, $s\ge16R$, the following estimate suffices:
$$
 \operatorname{Cov}(B_e,B_{e_j})
 \ \ge\ 6c_j^2-C\left(\frac{j^2}{R^2}+R^{-4}+\frac{R^2}{\sqrt\beta}\right),
 \qquad c_j=\langle e,dd^*\Delta^{-1}e_j\rangle\ge c(j+1)^{-4}.       \tag{2}
$$
Use unit coordinate forms at the two faces in the free infinite lattice inner product. No choice of a phase or of the harmonic background is made.

Use the coordinate-ordered paths of W10 from an origin at the first face. For this section only, write $U$ for link and face holonomies, $G_x$ for the path product and $W_f=\sqrt\beta\,\operatorname{Ad}_{G_x}\operatorname{Im}U_f$ for the three-component rooted face. Then $B_f=|W_f|^2$. In the box of radius $3R$, all fixed moments of $\sqrt\beta\,|1-U_f|$ are bounded by CE287 (1), first on long time tori and then on the stationary cylinder. Thus the rooted links differ from one in each fixed moment norm by $O(R/\sqrt\beta)$, moving a step to its sorted position with $O(R)$ elementary swaps. All statements below with color tests use the same paths, even for the second face.

For clarity the local equations used in the proof are as follows. Let $X_i=W_{e_i}$ for $i=0,j$. Allow also linear readings $Y_i$ of the rooted field with bounded coefficient first norm supported in this box. For any fixed polynomial $f$ of degree at most three in these readings with bounded coefficients, and unit link-color slot $v$ in the interior,
$$
 \|dW\|_{L^q\ {\rm per\ slot}}\le C_q R/\sqrt\beta,\qquad
 E[\langle dv,W\rangle f]= E[\partial_{dv} f]+O(R/\sqrt\beta).          \tag{3}
$$
Here the derivative on the right adds $dv$ to the field, and $1\le q<\infty$ is fixed. For the cube equation compare the two orderings of three adjacent swaps reversing a path across the cube. The six boundary factors are conjugated by bounded-length rooted prefixes. Products of two face deviations cost $O_q(1/\beta)$ and errors from those prefixes cost $O_q(R/\beta)$ by Hölder before scaling. For the second equation vary a link starting at $x$ by left generator $G_x^{-1}vG_x/\sqrt\beta$ in Lie algebra notation. Its Haar divergence is $O(1/\sqrt\beta)$ since the path uses that link at most once. The differentiated action gives the signed sum of incident imaginary plaquettes paired with the generator transported through at most four rooted links, costing $O_q(R/\sqrt\beta)$ beyond $\langle dv,W\rangle$. The differentiated field gives $dv$ with the same per-slot error, including $O_q(1/\sqrt\beta)$ from differentiating the root paths. Apply the product rule and Hölder using the first-norm bounds. This is the polynomial version of W10.4 or [PS221 §3](matching221.md). Neither equation requires changing the periods by rotation.

For scalar slot $u=e_i$ on $\mathbb Z^4$ take potentials
$$
 h_i=\chi_R d^*\Delta^{-1}u,\qquad l_i=\chi_R d\Delta^{-1}u,\qquad
 b_i=u-dh_i-d^*l_i,\qquad Y_i=\langle b_i,W\rangle .
$$
The smooth cutoff centered at the slot is one inside radius $R$, zero outside $2R$, with successive differences through order two bounded by $C_k R^{-k}$. Use translates of the same cutoff. The Green difference bounds of W10 give
$$
 \|h_i\|_1+\|l_i\|_1\le CR,\quad
 \|b_i\|_\infty\le CR^{-4},\quad
 \|b_i\|_1\le C,\quad \|b_0-b_j\|_1\le C j/R .
$$
Indeed the two uncut derivatives sum to $u$. Only cutoff commutators remain in the annulus, with first difference $O(R^{-5})$ by the Green bounds of orders one and two. On either point, $dh_i$ equals the free projection of $e_i$ there. On the support of either $b_k$ it is $O(R^{-4})$.

Use (3) with $h_i$ and bound the $l_i$ term by the first estimate of (3). In each color $\alpha$ this yields
$$
 E[(X_i^\alpha-Y_i^\alpha)f]
   =\sum_{k=0,j} c_{|i-k|} E[\partial_{X_k^\alpha} f]
                  +O(R^{-4}+R^2/\sqrt\beta).                         \tag{4}
$$
The possible derivatives of $Y$ cost $O(R^{-4})$ by the support observation. Recursing on the number of $X$ factors therefore gives all moments through degree four to this error by replacing $X_i$ with $Y_i+N_i$, where $N$ is independent centered Gaussian of covariance $c_{|i-k|}$ per independent color. This follows by the identical exact Gaussian integration by parts recursion with the same pure $Y$ moments. No independence of the actual fields from the annulus was assumed.

The comparison covariance of the squared lengths is
$$
 6c_j^2+4c_j E(Y_0\cdot Y_j)+\operatorname{Cov}(|Y_0|^2,|Y_j|^2).
$$
Both correction terms are bounded below by $-Cj^2/R^2$ once $0\le c_j\le1$. Use the second and fourth norm bounds on $Y_0-Y_j$, polarization and $\operatorname{Cov}(A,B)\ge-E(A-B)^2/2$. In particular this step does not set either annulus variance to zero. Finally integrate the time frequency of the multiplier $(d_1+d_2)/(\sum_{\ell=0}^3d_\ell)$ with $d_i=2-2\cos k_i$. For $u=d_1+d_2+d_3$ the resulting spatial integrand is
$$
      \frac{d_1+d_2}{\sqrt{u(u+4)}}\exp[-j\operatorname{arcosh}(1+u/2)] .
$$
This follows from the geometric series at the smaller root of $z+z^{-1}=2+u$. Restrict all three positive frequencies to $[1/(j+1),2/(j+1)]$ to prove the lower in (2).

Set $R=\lfloor\min(s/16,\beta^{5/36})\rfloor$ and $j=\lfloor c_0 R^{1/5}\rfloor$ with small fixed $c_0>0$. The two principal errors in (2) are at most $C(1+c_0^2)R^{-8/5}$ while the free term eventually exceeds $c c_0^{-8}R^{-8/5}$. Since the variance at zero is bounded, the spectral upper on the covariance gives
$$
             -\log\rho\le C\log R/R^{1/5}.                            \tag{5}
$$
This is an **upper** on a lattice energy. It applies uniformly even for odd sides and for $s$ growing arbitrarily slowly with $\beta$. The argument does not require the point observable to see the actual second eigenfunction.

## 3. Linear comparison without the initial retries

Return to the exterior readings of §1. Let $J$ denote PQ288 (6) with $l=0$. Then
$$
 (1-e^{-1})J\le J_*\le J
$$
by conditional independence, the product inequality of PQ288 (5) and clipping. For the easy direction, $\int v_\infty d\pi\le4d$ where $d=\operatorname{Tr}[(I-P)H]$ in stationary coordinates. Undoing the initial tilt gives $J\le2(M+1)d$. For $r\ge1/2$ use $Md\le-p\log r/(p-1)+\eta$ from PS287 and $-\log r\le2(1-r)$. Otherwise use $J\le1$.

Put $\delta=-\log\rho$, $n=\min(M,\lceil1/\delta\rceil)$, $D=\operatorname{Tr}[(I-P^n)H]$. Use the **shortened** quantities $B_n,C_n$ of PQ288, including the extra step at $n+1$. From its (2)–(4) and the integration immediately below (4),
$$
 (1-r)/2\le D,\quad nd\le8D+\eta,\quad
 D\le2^{24} B_n+\eta/8\le2^{25} C_n+\eta/8 .
$$
In the middle estimate for $D$ before substitution the bound is $2D\le2^{24}B_n+nd/8$. The same proof only uses length $n$ up to the final extension by a step. By (5) take $\delta\le1$ so $n\delta\le2$ and $D\ge1-e^{-n\delta}\ge n\delta/4$. By PQ288 (7), with the vacuum coordinate removed there,
$$
 L=(n+1)\|(I-P)F\|_2^2
 \le (32\delta+16/(p-1))D+4\eta .                                    \tag{6}
$$
Indeed $\|F-E_\pi F\|_2^2\le2$, $1-\rho\le\delta$, and $(n+1)\delta\le8D$.

Under $\nu$ put $U=\sum_{i=0}^n v_{a_0}(X_i)/a_0^2$, $V=\sum_{i=0}^n v_\infty(X_i)/a_0^2$. Then $E(1\wedge U)\le J$, $EV\le2(n+1)d\le32D+4\eta$. Sum PQ288 (8) and clip. The term with products is bounded by $1\wedge(54UV)\le\sqrt{54(1\wedge U)V}$ since $U\le V$. The drift term cancels the tilt. Thus
$$
 C_n\le27J+\sqrt{54J(32D+4\eta)}+\tfrac32 L .                        \tag{7}
$$
Take $\delta\le2^{-36}$ by (5) and $p\ge2^{36}$. In the upper for $D$ the coefficient from the $D$ part of (6) is then below $1/4$. Young's inequality bounds $2^{25}\sqrt{54J(32D+4\eta)}$ by $(D+\eta)/4+2^{50}\cdot54\cdot32J$. Absorb to obtain (1), for example with $C=2^{65}$. The large constants carry no claim of useful numerical sharpness.

## 4. Limits, controls and prior scope

Choose $M/m\to A_0>0$, $m$ inverse mesh, $\beta\to\infty$, every $s\ge2M$, with $\eta=o(1)$ uniformly by taking the even powers of AH286 sufficiently large for each box. A uniform positive $J_*$ would imply $\|P^{w+M}f\|\le(1-c)\|P^w f\|$ for every centered unit and every wait $w\ge0$. Conversely a strict interval margin forces a positive $J_*$. The comparison is uniform in stationary overlaps. Take stationary time, spatial limits at each mesh, then convergence of means and translated Grams on a total family including constants into the intended interacting completion. Only on such a match would the positive lower give a simple vacuum and physical lower edge there. No bound on $J_*$ of that strength has been obtained.

* At $\beta\asymp\log m$ the interval of (2) shrinks in physical units. A collapsing reset bit tensored with Wilson leaves the local estimate unchanged and can make $J_*$ vanish. A fixed positive physical edge in a reset and the zero-deleted massless shell with a collapsing first ratio fall on opposite sides by the proof of (1) whenever $\rho\to1$, $\eta\to0$ and the spectral setup holds. An extra invariant gives $r=1$ in the analogous compact setup. The fast rare reset in PQ288 violates (5) and defeats a version without that restriction.
* [DA33.1](divergence33.md) already gives stronger local accuracy on its even-period inputs. [PS221b](matching221_power.md) and [PS221c](matching221_gibbs.md) go farther for point signals on their limiting laws. W10.8 reaches larger scales for specified smooth packets. Here the purpose of the annulus comparison is to keep **all** integer sides on the stationary cylinder and pay no initial replication in (1).
* For a related external argument see [Hexagon 2612.05597v1](https://hexagonmath.org/pdf/2612.05597v1#page=5), December 2026, listing Toru Tanaka as sponsor and submitter, with the authorship caveat on p. 1. Theorem 1.5(a) treats the real-trace defect in SU($N$) on tori of minimum side $8\lfloor\beta^{1/24}\rfloor+8$, with $4j\le\lfloor\beta^{1/24}\rfloor$. Its §5.2 pp. 15–16 bounds a sum of coupling errors on a selected tile, then compares the translation-invariant pair covariance from below to a Gaussian Wick term with error controlled by the two endpoint costs. We used no theorem or formal artifact from that paper. The observable in (2) is a different polynomial. Main code and open PR searches for Wilson Maxwell weak curl, Yang Mills Liouville plaquette correlation and SU2 weak coupling Maxwell local supplied no additional input.

**Decision.** Retire the fast-rare obstruction for this Wilson comparison in the indicated joint limit. Keep it for general chains. Seek a fixed probability that the sum of actual alternative differences in §1 reaches a fixed level at a fixed physical time, uniformly over all larger sides. The unknown Perron sampling and long exterior weights remain, as do the interacting total construction and the general-group problem.
