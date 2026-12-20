# MF114i. Charge only the minimum action in an exchange band

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof using [SG114i (1), §2](surface114i.md) 0b5064793, [LR114i (2)–(7)](likelihood114i.md) 86a5664b4 and the cell chessboard in [TL114i (3)](tilt114i.md) f86188426. Independent check open. This is a full-link estimate. It does not require the record to be a list of action averages.

## 1. Result

Use the stationary infinite-volume Wilson SU(2) laws, geometry, $P,Q$ of LR114i (1). Take $\beta\to\infty$ and $m\ge\beta^{1/10}$. For each fixed $1<p<\infty$, uniformly for $D\ge D_p$,
$$
           \log\|dP/dQ\|_{L^p(Q)}
                   \le C_p\,m^4\,\beta^{-1/20}\log\beta .           \tag{1}
$$
For $m\le\beta^{1/10}$ the bounded cost in [RR114i (1)](rare114i.md) with [HW114i (1)](window114i.md) applies instead, using LR114i for bounded $m$. Together the estimates give $o(m^4)$ in log at **every** joint divergence. On the long side one should also take the earlier pointwise bound [SW58](swap58.md) when cheaper. In particular the saving over LR114i is useful where the old surface estimate still pays volume or more.

For a gauge-invariant event of mass $a>0$ in a box of widths $\le A m$ reflected over $j\ge b_0 m$ empty steps, $A,b_0>0$ fixed, write $u_j$ for the joint probability. Uniformly,
$$
           \frac{u_j}{a}\le C\exp(C m^4\beta^{-1/20}\log\beta)a^\sigma
                      \quad\text{for some }\sigma>0 .               \tag{2}
$$
Indeed use $p=4$ on a containing cube at sufficiently large fixed separation, then interpolate by the positive transfer as in LR114i §2. The same estimate with a change of constants holds for the reflected squared norm of **any** unit reading supported on that event, by the $4/3$ norm bound $a^{1/4}$ at each end before interpolation. Thus at every running any event of mass at most $e^{-\delta m^4}$, fixed $\delta>0$, loses even its normalized signal. On the large side already $a\le \exp(-K m^4\beta^{-1/20}\log\beta)$ suffices for large fixed $K$. This leaves a substantial interval for the small-set test in [CR60 §2](critic60.md).

## 2. A tile partition estimate uniform in the pins

Write $b=\lfloor\beta^{1/20}\rfloor$, $J=\log\beta$, $B=b^4 J^2$. Use a tile of $b^4$ unit cells. Its energy $H$ is the sum of the cell energies $H_x$ in TL114i, with no coupling included. This counts each nonboundary face once and gives every face in the tile weight between $1/4$ and 1. Pin all tangential boundary links $\omega$. Write $m_\omega$ for the minimum of $H$ over the free links and $Z_s(\omega)$ for the integral of $\exp(-sH)$ over those links with probability Haar. In particular the fixed face energies stay in $Z_s$ and $m_\omega$. At both $s=\beta,\beta/2$ there is a pin-independent factor $G_s$ with
$$
 \begin{split}
 -\tfrac54 s m_\omega-C b^3
    &\le \log(Z_s(\omega)/G_s)\le -\tfrac34 s m_\omega+C b^3,\\
 \frac{G_{\beta/2}}{G_\beta}&=2^{d/2},\qquad
              d=3[4b(b-1)^3-(b-1)^4].
 \end{split}                                                       \tag{3}
$$
The relative precision matters more than the size of $G_s$.

Use the boundary tree of TL114i §3. Extend it by vertical paths down from all interior vertices, giving total tree depth $O(b)$. Fix tree gauge as there with the fixed boundary first. The remaining $d/3$ links have product Haar reference. Each fundamental chord loop contracts in the full box with at most $C b^2$ square uses by moving the coordinates to zero in turn. A boundary loop has such a contraction on the boundary by the top rim and side strip construction in TL114i. Therefore if $sH\le L B$ for any fixed $L$, the scaled log of every link has length at most $C_L b^2\sqrt B$. A bound on the scaled boundary contribution alone suffices for boundary links. These follow by the triangle inequality on conjugated square words and the chord to principal log estimate.

Use coordinates $U_e=\exp(z_e/\sqrt s)$ and the same scaled principal logs on the boundary. For remaining real coordinates $z$ put
$$
         Q_s(z)=\tfrac12\sum_p w_p |(Dz)_p+v_p|^2,\quad
 G_s=(2\pi^2 s^{3/2})^{-d/3}
                  \int_{\mathbb R^d}\exp(-\|W^{1/2}Dz\|^2/2)\,dz .
$$
Here $w_p$ are the cell weights, $W$ their diagonal multiplication on three colors, $D$ is curl with boundary and tree coordinates set to zero, $v$ the fixed contribution. The quadratic integral is finite since every chord is bounded by $C b^2$ times the maximum curl by linear contraction. This also gives $\|z\|_2\le C b^4\|Dz\|_2$. Bounded incidence gives a constant upper singular bound. In particular $|\log G_s|\le C b^4 J$. All $s$ dependence of $G_s$ is explicit.

On either set $sH\le LB$ or $Q_s\le LB$ all scaled logs are bounded by $C_L b^4 J$, by the chord argument and its linear version respectively, including the prescribed boundary. On the quadratic set this lies inside the chart for large $\beta$. The scaled quaternion chord list (vector from identity for each plaquette) differs from the purely imaginary linear curl list in weighted Euclidean norm by at most
$$
                 C_L b^2(b^4J)^2/\sqrt\beta .
$$
Indeed expand each four-letter product to first order. One of the two lists has norm $O_L(\sqrt B)$, so
$$
              |sH-Q_s|\le C_L b^2J^3+C_L J^4\le C'_L b^3
$$
using $b^{10}\le\sqrt\beta$. The log of the chart Jacobian after the displayed constant in $G_s$ is bounded in absolute value by $C_L b^4(b^4J)^2/\beta$ by the sine formula. These estimates require neither typical pins nor replacement of the group integral outside the indicated energy sets.

When $s m_\omega\le B$, the quadratic minimum $q$ satisfies $|q-s m_\omega|\le C b^3$. Compare first at the group minimizer, which gives $q\le 2B$, then at the quadratic minimizer. For the upper integral restrict first to $sH\le4B$, use the full shifted Gaussian integral $G_s e^{-q}$ with the error just proved, then add at most $e^{-4B}$ by probability Haar. For the lower integrate where $Q_s\le4B$. At least half the shifted Gaussian probability lies there since the expected excess is $d/2$. This proves (3) in this case. When $s m_\omega>B$, probability Haar gives the upper by $e^{-s m_\omega}$. For the lower restrict **all** free links to chord caps of radius $s^{-1/2}$ around a minimizer. For each face use the squared triangle inequality with factor $1+1/8$ on the old squared chord. The total scaled cost is at most $(9/8)s m_\omega+C b^4$ and log volume is at least $-C b^4 J$. The slack absorbs this and $|\log G_s|$. This proves (3) for every pin.

## 3. Exponential price of the minimum with random pins

The thermodynamic log partition per site at each of the two temperatures obeys
$$
                        p(s)= b^{-4}\log G_s+O(J/b).                \tag{4}
$$
Tile an arbitrarily large periodic cube exactly by these cell tiles. Condition on the tangential wall links. The partition is the integral of the product of the tile partitions, because the marks divide the shared boundary faces in precisely the cell proportions and all other faces belong to one interior. Apply (3) for the upper. For the lower restrict the wall links to chord caps of radius $s^{-1/2}$ about identity. There are $O(b^3)$ per tile and filling with identity gives $s m_\omega\le C b^3$ since only faces incident to a wall link can cost. Take the volume limit along multiples at each coupling. In particular the pressure difference in (4) is $(d/(2b^4))\log 2+O(J/b)$. No estimate on a derivative of the error is needed.

Take any $N$ distinct tiles of one grid in the stationary law, with boundary minima $m_i$. By the Gibbs rule, conditioning off their interiors,
$$
 E\left(\exp\left[\tfrac\beta2\sum_i H_i\right]\ \middle|\ \text{walls and outside}\right)
       =\prod_i Z_{\beta/2}(\omega_i)/Z_\beta(\omega_i)
       \ge 2^{Nd/2}\exp\left(\tfrac{\beta}{8}\sum_i m_i-CNb^3\right).
$$
Here $3/4-(5/4)/2=1/8$. The same faces are fixed on both sides, with their fractional contributions retained in the ratio. By the uncentered chessboard upper TL114i (3), the log expectation on the left is at most $Nb^4[p(\beta/2)-p(\beta)]$. Therefore
$$
                       \log E e^{(\beta/8)\sum_i m_i}
                                     \le C N b^3 J .               \tag{5}
$$
This is the cancellation missing if one charges the full sampled action.

Use a cubical annulus between maximum radii $r$ and $2r$, $r\ge b^2$, omitting exactly the pure faces of the two prescribed surfaces. Write $M_r$ for its minimum action given those surfaces, $K_r$ for the corresponding Haar integral at $\beta$. Take all complete tiles of one grid lying in the annulus at least one step from either pinned surface. The unchosen cells form layers of total size at most $C b r^3$. The sum of all cell energies in the annulus counts every nonpure face once. Indeed its four adjacent cells stay in the annulus unless the face lies entirely on a pinned surface. Thus the energy is the chosen tile sum plus a nonnegative remainder supported off their free links. The remainder is bounded above by the unchosen cell sum, which may include some pure surface cost.

Minimize each chosen tile with its **sampled** boundary and keep the rest as sampled. This gives an upper bound for $M_r$ by the tile minima plus the unchosen cell sum. For any finite family of these annuli with disjoint cell interiors, on the same grid, Cauchy, (5) and the cell chessboard on the unchosen cells give
$$
                 \log E\exp\left(c_0\beta\sum_r M_r\right)
                            \le C(J/b)\sum_r r^4                    \tag{6}
$$
for an absolute $c_0>0$. For the unchosen cells use a tilt no larger than $1/2$ and (4), paying $O(b r^3)$ per annulus. There is no independence assumption on the minima.

For **arbitrary** fixed pins and $N_r$ chosen tiles,
$$
 -C\beta M_r-C r^4 J/b\ \le\
          \log(K_r/G_\beta^{N_r})\ \le\ C r^4 J/b .                 \tag{7}
$$
For the upper drop the remainder and use (3). For the lower restrict all residual free links outside the tile interiors to caps of radius $\beta^{-1/2}$ about an annular minimizer. Their number is $O(r^4/b+b r^3)=O(r^4/b)$, including the tile walls. Keep the minimizing interiors temporarily as trial fills for the new tile boundaries. The sum of their tile minima plus the new remainder is at most $2M_r+C r^4/(b\beta)$ by bounded face incidence and the squared chord triangle inequality. Now integrate the interiors by (3) and pay the log cap volume on the residual links only. This proves (7). It compares two partition integrals with the same tiles and allows a boundary loss proportional to $\log\beta$, justified here by $r\ge b^2$.

## 4. Exchange over disjoint annuli

Take two pairs of fixed pins on such an annulus. The sum of the two **crossed** minimum actions is bounded by a constant times the sum of the two original minima. To see this, start from the two minimizing fills. Choose a common integer $a\in[5r/4,3r/2]$ and $a'=a+4\lfloor a/100\rfloor$ so that the sum of the four surface actions there is at most $C(M_r^{(1)}+M_r^{(2)})/r$. Average over $a$, using strict increase of $a'$ and the inclusion of all these faces in the two original costs. Keep the inner and outer portions in crossed order. Between these two intermediate surfaces use the deterministic extension of SG114i §2 on each new pairing, with cost at most $C a$ times their surface energies. The boundary gauge changes there can be undone to restore the exact pins. The intermediate pure surface faces count only once. This proves the comparison, including the case of flat fillings.

For a pair event of probability $u=P(A)>0$, use the swap identity LR114i (3), with these larger annuli, under the product of the event-conditioned field and an ordinary independent field. Denote expectation there by $E_A$. The identity uses only conditional integration, so the change of annulus width is immaterial. By (7) all tile factors cancel and Jensen gives
$$
             \log(u/Q(A))\le C r^4 J/b+
                         C\beta E_A(M_r^{(1)}+M_r^{(2)}).
$$
Take $r=2m\, 3^i$, $0\le i<k$, with $D$ large enough for the last outer surface to precede the exterior. Average the bounds. Equation (6) applied to both fields and Jensen under the event charge its surprise only once, giving
$$
          \log(u/Q(A))\le C_k m^4 J/b + (C/k)\log(1/u).
$$
The constant in the second term is independent of $k$. Take $k/C>p-1$, apply this to likelihood level sets and integrate as in LR114i (5). Explicitly $P\ll Q$ and $P(Z>t)\le \exp(C'_k m^4 J/b)t^{-k/C}$ for $Z=dP/dQ$. Integrate $Z^{p-1}$ under $P$ to get (1). Neither the event nor the outside record has a dimension restriction.

This proof bounds likelihood at large fixed separation. In (2) the remaining log price can grow much faster than $\log m$. It gives neither a bound independent of refinement at the proposed crossing nor the signed thermal pressure upper.
