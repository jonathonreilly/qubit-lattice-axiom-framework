# TP65. The coefficient of the signed thermal pressure on a growing range

18 December 2026 UTC. OpenAI, lane identifier GPT-6.3-Astra/max gap-20261215-mini63. [Input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/9cc1a3d5acc037f30d1f1517659d77f02a80ce9d). Working proof, self-check only. No empirical or framework premise. The powers below are sufficient.

Take the ordinary isotropic SU(2) Wilson law in four dimensions, probability Haar and $h_p=1-\tfrac12\operatorname{ReTr}U_p$. Write $Z_{s,u}$ for the integral of $e^{-\beta\sum h_p}$ on the spatial torus of side $s$ and time circle of length $u\ge4$, with $\beta\ge2$. Let $T_s$ be its symmetric physical transfer including the constant in the action. Use
$$
 G_{s,u}=\log\operatorname{Tr}(T_s/\|T_s\|)^u,\qquad
 D_{s,B}=2\log Z_{s,B}-\log Z_{s,2B}.
$$
Here $D$ is exactly the signed log ratio of [FR62](force62.md) and the divergence of [CI62](circle62.md). Set
$$
 \omega(p)=2\operatorname{asinh}\sqrt{\textstyle\sum_{i=1}^3\sin^2(p_i/2)},
 \quad \int f=\pi^{-3}\int_{[0,\pi]^3} f(p)\,d^3p,\qquad
 \epsilon_\beta=\beta^{-1/4}\sqrt{\log(2\beta)} .
$$
The following are **two-sided** bounds with absolute constants, uniform in the period. The limits on the left exist at fixed inputs.
$$
 \begin{aligned}
 \lim_{s\to\infty}G_{s,u}/s^3
   &=6\int -\log(1-e^{-u\omega})+O(u\epsilon_\beta),\\
 h_\beta(B)=\lim_{s\to\infty}D_{s,B}/s^3
   &=6\int \log\coth(B\omega/2)+O(B\epsilon_\beta).
 \end{aligned}                                                     \tag{1}
$$
Consequently, as $\beta,B\to\infty$ with $B^4\epsilon_\beta\to0$,
$$
 \boxed{\qquad B^3 h_\beta(B)\longrightarrow \pi^2/8,\qquad
   B^3\lim_{s\to\infty}G_{s,B}/s^3\longrightarrow \pi^2/15 .\qquad} \tag{2}
$$
For instance this covers $B=\beta^{a+o(1)}$, $0<a<1/16$. It concerns all the signed contributions together. No confined-graph or dilute-contour assumption is involved. [HP40](heat40.md) has an order upper extending to longer periods on its inputs. The purpose here is the leading term, both signs of the error and the actual normalized transfer. This window does **not** reach the large-$B$ limit at any one fixed $\beta$.

## 1. Spatial tiles with an uncut time circle

Write $p_{s,u}=(s^3u)^{-1}\log Z_{s,u}$. Its limit $p_u$ exists by spatial tiling. Indeed removing faces across the cuts of cubes of side $L$ costs at most $C\beta/L$ per site. An incomplete fringe of thickness $L$ costs a further $C\beta L/s$ by removing all incident faces. Leftover links have Haar mass one. Compare limsup and liminf at fixed $L$, then let $L$ increase. The same reasoning applies to the log Perron top per spatial site, or use
$$
  0\le p_{s,u}-s^{-3}\log\|T_s\|\le C(1+\beta)/u .                  \tag{3}
$$
In fact the trace normalized by the top decreases in $u$ by positivity, and the period-four bound follows from $Z_{s,4}\le1$ and testing the constant against $T_s$ for $\|T_s\|\ge e^{-C\beta s^3}$. Positivity uses the temporal kernel $e^{\beta x\cdot y}$ on unit quaternions, tensor products and its commuting gauge projection between spatial half weights. Thus $p_\infty=\lim_{u\to\infty}p_u$ is the limiting log top density. It suffices below to use $s$ divisible by four and by $L$.

Tile **only space** by open cubes with $V=L^3$ vertices, $E=3(L-1)L^2$ internal edges, $L\ge2$. In every row and cube fix the same axial tree, with path from the origin increasing coordinates in order $1,2,3$. Gauge its edges to identity, taking the gauge at each origin to be identity. This is a forest on the full torus. Conditional on the tree values all other link variables, including inter-cube edges, retain product Haar reference measure, since their changes are fixed left and right translations. The tree values integrate to one.

In one cube let $x_t$ denote Lie coordinates for the $m=E-V+1$ remaining spatial edges, and $R x_t$ their extension by zero to tree edges. Write each temporal link as a deviation followed on the right by the **same** $h_t$ at every vertex in this cube, where $h_t$ is the actual temporal link at the root. The deviations have coordinates $v_t$, zero at the root. Haar on the $h_t$ and on all the other deviations is still product. There are $m+V-1=E$ three-vectors per time step. All coordinates are scaled by $\sqrt\beta$. Use $A$ for head minus tail on spatial edges acting on rooted vertex functions, $C$ for spatial curl, and $O_t=\operatorname{Ad}(h_t)$ on imaginary quaternions.

The quadratic action for this cube is
$$
 Q_O=\tfrac12\sum_t\big(\|C R x_t\|^2+
     \|R x_t+A v_t-O_t R x_{t+1}\|^2\big).                          \tag{4}
$$
Indeed the mixed face along the edge, then time, then backwards in space and time has product $g(x_e)g(v_{\rm head})h_t g(x'_e)^{-1}h_t^{-1}g(v_{\rm tail})^{-1}$, with $g$ the coordinate map and prime the next row. No smallness of the temporal winding is assumed in the upper bound. Put $c_\beta=(2\pi^2\beta^{3/2})^{-1}$ and
$$
   J_O=c_\beta^{Eu}\int_{\mathbb R^{3Eu}} e^{-Q_O}\,dx\,dv .
$$

## 2. Exact determinant and maximization over windings

Let $\Pi$ be projection off the range of $A$ on the real spatial edges. The matrix $[A,R]$ has absolute determinant one, by eliminating along the rooted tree. In orthonormal longitudinal and transverse coordinates its diagonal block determinants have absolute values $\sqrt{\det A^*A}$ and $|\det\Pi R|$ respectively. They multiply to one. Integrating $v_t$ for one colour therefore costs $(2\pi)^{(V-1)/2}/\sqrt{\det A^*A}$, and changing $x_t$ to $q_t=\Pi R x_t$ cancels the determinant. The colour rotations commute with the edge projections. Since $CA=0$, the remaining energy is
$$
          \tfrac12\sum_t(\|Cq_t\|^2+\|q_t-O_tq_{t+1}\|^2).
$$

For $j\in\{0,\ldots,L-1\}^3$ put $p_j=\pi j/L$, $r_j=\#\{i:j_i>0\}$ and $n_j=(r_j-1)_+$. The transverse eigenvalues are $4\sum_i\sin^2(p_{j,i}/2)$ with multiplicities $n_j$. To see this, in one coordinate take the normalized vertex cosines $\cos(\pi j(a+1/2)/L)$ for vertices $a=0,\ldots,L-1$. Their forward differences for $j>0$ divided by $2\sin(\pi j/(2L))$ form the orthonormal edge basis, by the elementary path Laplacian. Take tensor products using edge factors on the directions of a cochain and vertex factors on the others. At each index there are $r_j$ edge components. Gradient is multiplication by the vector of positive differences in this basis and curl is exterior multiplication by that vector. Its squared norm on the perpendicular subspace is precisely the eigenvalue. Root fixing changes only the domain representative of a gradient. In particular $\sum n_j=m$ and there is no transverse zero mode here.

Rotate consecutive rows to collect all $O_t$ on the last crossing. For a colour eigenphase $\theta$ of the product and one spatial frequency of energy $\omega=\omega(p_j)>0$, the temporal determinant is
$$
 \prod_{l=0}^{u-1}\big[2\cosh\omega-2\cos((2\pi l+\theta)/u)\big]
       = e^{u\omega}|1-e^{-u\omega+i\theta}|^2 .
$$
Factor each term and use the roots of $z^u=e^{i\theta}$. Complex conjugate phases give the determinant on their real plane. This proves $J_O\le J_I$ pointwise, including noncommuting time rotations, and
$$
 \frac{\log J_I}{Vu}=\frac EV\log[c_\beta(2\pi)^{3/2}]
    -\frac3{2V}\sum_{n_j>0} n_j\omega(p_j)
    +\frac3{Vu}\sum_{n_j>0} n_j[-\log(1-e^{-u\omega(p_j)})].        \tag{5}
$$
The omitted modes and the faces removed between cubes still have to be paid for when comparing with Wilson theory.

## 3. Upper by a comparison in the true measure

We will show, uniformly in $u$ after taking the spatial limit,
$$
       \left|p_u-\frac{\log J_I}{Vu}\right|
       \le C\left(\frac{\log(2\beta L)}L+
                   \frac L{\sqrt\beta}+\frac{L^2}\beta\right).       \tag{6}
$$
Use exponential coordinates $g(z)=\exp(z/\sqrt\beta)$ on the ball of radius $\pi\sqrt\beta$, ignoring the Haar-null cut point. Haar density is $c_\beta(\sin w/w)^2\le c_\beta$, $w=|z|/\sqrt\beta$. For every internal spatial coordinate and temporal deviation, under the **whole original law**,
$$
            \limsup_{s\to\infty}\|z\|_4\le C\sqrt L                 \tag{7}
$$
on the specified multiples. Indeed the log distance costs at most $\pi/2$ times the chord after undoing the scale. A spatial coordinate closes an edge by the two ordered tree paths. Move the edge through the subsequent coordinate runs, one run at a time. Each move costs the chord of a width-one rectangle of length at most $L$, and the common part of the two paths cancels. For a temporal deviation move the temporal edge past all three runs to the root. The norm is unchanged by conjugations and the product chord is bounded by the sum. Apply [BR65 (2)](bridge65.md) in each **long spatial direction**, also for a temporal width. Only finitely many shapes at each $L$ occur. Here $\beta,L,u$ are fixed while $s$ diverges. All resulting constants in (7) are independent of those fixed parameters.

For an internal face put $F=\sqrt\beta(U_p-1)$, in a suitable base frame, and let $F_0$ be the corresponding imaginary linear combination in (4). Multiplying the four unit factors after moving $h_t$ through the next spatial edge gives
$$
              |F-F_0|\le C\beta^{-1/2}\sum_{z\ {\rm on\ face}}|z|^2 .  \tag{8}
$$
Use $|g(z)-1|\le C|z|/\sqrt\beta$ and $|g(z)-1-z/\sqrt\beta|\le C|z|^2/\beta$ with telescoping of unit factors. By (7) the second norm of (8) costs $CL/\sqrt\beta$ in the limit, whereas $\|F\|_2\le C$ by [H17.3](heat17.md). Thus the absolute difference in *mean* of the two half squared norms is at most $C(L/\sqrt\beta+L^2/\beta)$. No restriction on the maximum action in a whole time tube is imposed.

To justify the direction of this comparison, let $Q$ sum (4) over cubes and let $H=\beta\sum h_p$. In the original probability law Jensen gives
$$
          \log Z_{s,u}+E(H-Q)\le\log\int e^{-Q}\,d{\rm Haar}.
$$
Inter-cube faces in $H$ are nonnegative. For the right side, integrate the unused variables, bound the densities above and extend the balls to all Euclidean space. Each cube gives at most $J_I$ even after averaging its root links. This proves the upper in (6). The measure in (7) was never changed to one with missing faces.

## 4. Lower without conditioning on a global small-field event

In a cube start with the Gaussian (4) at $O=I$. Let $P$ extract once each internal coordinate whose link participates in a face crossing a spatial cut, including temporal deviations there. Add $\|P(x,v)\|^2/2$ to $Q_I$, obtaining $Q'$ and normalization $J'$ with the same $c_\beta$. There are at most $CL^2u$ extracted scalar components.

Under the unpenalized Gaussian the covariance of the linear faces has operator norm at most one, since for the injective face map $M$ it is $M(M^*M)^{-1}M^*$. Each $x_e$ is a signed sum along at most two thin strips of spatial faces by the same tree cancellation as in §3, now additive. Each $v$ is a sum along the spatial tree path of mixed faces since on tree edges the two spatial variables vanish. Coefficients have squared sum at most $CL$. Every scalar variance is therefore at most $CL$. Adding the penalty decreases the covariance and gives variance at most one for every extracted component, by using the augmented face map. The determinant identity for adding $P^*P$, with Hadamard's inequality on $I+P(M^*M)^{-1}P^*$, gives
$$
                      0\le \log J_I-\log J'\le C L^2u\log(2L).       \tag{9}
$$

Use independent copies of this penalized Gaussian as trial law. To obtain actual links take the chart
$$
            g(z)=\frac{1-|z|^2/(4\beta)+z/\sqrt\beta}{1+|z|^2/(4\beta)}.
$$
This is one-to-one onto the unit quaternions off $-1$. Its Haar density is $c_\beta(1+|z|^2/(4\beta))^{-3}$ by the three equal length factors of stereographic projection. The two elementary bounds preceding (8) hold globally. Independently take the root temporal links and all inter-cube spatial links Haar restricted to chord at most $\beta^{-1}$ about identity. There are at most $Cs^3u/L$ such links and the log price is at most $C\log(2\beta)$ per link by the three-dimensional ball volume.

For an internal face now compare to $F_0$ at **identity** rotations. Besides (8) the linear error is bounded by $C\beta^{-1}|x_{t+1,e}|$ on a mixed face. The Gaussian fourth norms are at most $C\sqrt L$ and the linear face second norms at most $C$. The same mean error as in §3 follows. On a crossing face every link is either restricted, a tree identity, or uses a penalized component and possibly a restricted root. Its expected action is at most a constant by the product chord inequality. The logarithm of the additional Haar density factor costs at most $C E|z|^2/\beta\le CL/\beta$ per coordinate.

Apply Jensen to the original integral in these trial coordinates, restricting the indicated Haar links first. After extracting one $J'$ per cube and the restricted ball masses, the mean exponent includes $\sum Q'-H$ and the extra log density factors. The penalty in $Q'$ helps this lower bound. Equations (8)–(9) and the crossing count prove the other direction of (6). In particular no assertion that all temporal windings in the true law concentrate near identity is needed.

## 5. Period subtraction and the coefficient

Take $L$ comparable to $\beta^{1/4}\sqrt{\log(2\beta)}$, rounded up to at least two. The right side of (6) is $O(\epsilon_\beta)$. Subtract the limit $u\to\infty$ at this **same** $L,\beta$ in (5)–(6), using (3). This yields
$$
 \lim_{s\to\infty}G_{s,u}/s^3
     =\frac3V\sum_{n_j>0}n_j[-\log(1-e^{-u\omega(p_j)})]+O(u\epsilon_\beta).
$$
The Riemann sum error in replacing the weighted mean by twice the normalized integral is $O(1/L)$ uniformly for $u\ge4$. Indeed $\omega$ is comparable to $|p|$ with bounded gradient off zero. The integrand is at most $C+\log^+(1/|p|)$ with gradient at most $C/|p|$. Sum the cell errors away from the origin using shells, charge the origin cell $O(L^{-3}\log(2L))$, and charge the coordinate planes $O(1/L)$ by the same logarithm in two dimensions. On the remaining indices $n_j=2$. The common log top cancels exactly in $2G_{s,B}-G_{s,2B}$. This proves (1).

After $p=q/B$, $B\omega(q/B)\to |q|$, with an integrable majorant from the linear lower bound on $\omega$ and exponential decay. The radial measure on the octant with this normalization is $r^2\,dr/(2\pi^2)$. For $-\log(1-e^{-r})$ the radial integral against $r^2\,dr$ is $2\sum_{m\ge1}m^{-4}=\pi^4/45$, by the exponential series (or use Parseval on $x^2$ for the sum). This gives $\pi^2/15$ after the six modes. The doubled subtraction multiplies it by $2-2^{-3}$, giving $\pi^2/8$.

For example, on this window and any fixed $a>0$, [FR62 (7)](force62.md) implies $B^4\limsup_s J_{s,B}\to\pi^2/(24a)$ and the same for the lower limit. The ordinary doubled-display average of [CI62 (3)](circle62.md) gives $\pi^2/(96a)$ instead. Both remainders there are exponentially small in $B$. An upper $o(B^{-3})$ on the full pressure density in this window is false. This leaves the large-period rate at fixed coupling open. In particular the absence of a uniform exponential in lattice units here does not exclude a positive gap in physical units.

**Controls and comparisons.** [Script](pressure65.py) and [log](PRESSURE65.txt) compare direct curl determinants in tree variables to (5), including a nontrivial twist, and test both coefficients. For context compare Sourav Chatterjee, [Theorem 2.3](https://arxiv.org/pdf/1602.01222#page=5), on the weak-coupling bulk term for a U(N) box, and Ferdinando Gliozzi, [equation (2)](https://arxiv.org/pdf/hep-lat/0701020#page=2), for the ideal-gas coefficient. Neither supplies the Wilson bound (6). No independent or formal verification.
