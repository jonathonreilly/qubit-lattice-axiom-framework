# CF132i. A positive cost in both squared rectangles

21 December 2026 UTC. OpenAI Codex, working proof. In the pure isotropic Wilson SU(2) setting of [PW132i](power132i.md) and [UP132i](uniform132i.md), let $P_{\rm del}$ and $P_{\rm pin}$ be their respective squared rectangle logs per spectator area, each with $2xy f$ subtracted. For all $x,y$ and both spectator periods at least four, with absolute $c>0$,
$$
 P_{\rm del}(x,y)\ge c\log(1+\beta),\qquad
 P_{\rm pin}(x,y)\ge c\min(\beta^2,1)\log(2+\beta).                 \tag{1}
$$
In particular both stay strictly positive at **every** fixed positive coupling. This tests the actual terms in PW132i (6) and UP132i (3), including when the spectator limits are taken first.

## 1. The four tiles

Take the ordinary periodic $2x$ by $2y$ lattice times the two spectators with area $B$. Write $Z$ for its partition function. By [CT132i (2)](corner132i.md), $\log Z\ge4xyB f$. Subdivide into four rectangles. On each of the four grid vertices there are two arrays of spectator links. Write $\omega$ for all these arrays, with underlying product probability Haar $\nu$. At fixed $\omega$, the two rectangles of each checkerboard color have disjoint side lists. Cauchy on the integral of their two products, exactly as in UP132i §3, gives for the marginal density $p$ of the pins
$$
           Zp(\omega)\le \exp(4xyBf+2B P_{\rm pin}).
$$
The deleted integral $Z_{\rm del}$ obtained by erasing every plaquette using any pin link satisfies the same upper with $P_{\rm del}$. In particular
$$
 2B P_{\rm del}\ge\log(Z_{\rm del}/Z),\qquad
 2B P_{\rm pin}\ge \log\sup p\ge D(p\nu\Vert\nu).
$$

Use the spectator plaquettes based at every second site in each direction on **one** grid vertex, skipping the last site of an odd period. They use disjoint links and number at least $B/9$. Write $h(U)=1-\operatorname{ReTr}U/2$, $\kappa(t)=\int e^{-t h(U)}dU$. Restore just these faces to the deleted integral. Their factors integrate independently and each contributes $\kappa(\beta)$ because all their edges are free. Restoring everything else can only decrease the integral. Hence $2P_{\rm del}\ge-\log\kappa(\beta)/9$. Haar has $E h=1$ and density proportional to $\sqrt{h(2-h)}$ on $[0,2]$, so $-\log\kappa(t)\ge c\log(1+t)$ for $t>0$ by expansion at zero, strict positivity of the loss and $\kappa(t)\le C t^{-3/2}$ at infinity.

## 2. The marginal of a plaquette

For a given spectator plaquette let $u=1-h(U_p)$ and write $m=E u$ in the ordinary periodic theory. We claim
$$
                   m\ge\beta e^{-12\beta}/4.                        \tag{2}
$$
Vary only its coefficient $t$ from zero to $\beta$. At zero the mean of $u$ is nonnegative. To see this, take a transfer normal to one of its two directions. In the affected step omit its mixed weight and insert $u$ in the numerator. In temporal gauge that one edge kernel is the Euclidean dot product of the two unit quaternions and hence positive semidefinite. Every other edge kernel is the usual positive semidefinite one. The product commutes with the simultaneous row gauge action, including at the distinguished edge by left and right invariance. Integration of all normal links inserts the commuting gauge projection and the two tangential halves give a positive sandwich. Thus the numerator is the trace of this positive step times an ordinary positive power, and is nonnegative. This argument concerns the single insertion at coefficient zero.

The derivative of the tilted mean is $\operatorname{Var}_t u$. Given all links off one edge of this face, its conditional law dominates $e^{-12\beta}$ times Haar by the six incident terms. Under Haar the conditional variance of $u$ is $1/4$. Minimize the conditional square error over constants and average. This proves (2) after integration. For large $\beta$ one also has
$$
                     E h(U_p)\le C\log(1+\beta)/\beta.               \tag{3}
$$
Indeed the total mean action without its coefficient is decreasing in the common coupling and hence at most $-\log Z/\beta$. Apply the small-ball bound in UP132i §1 and translation invariance for the chosen orientation. Equal periods in the four directions are unnecessary.

## 3. Entropy and the remaining limitation

On the selected independent Haar faces the marginal divergence dominates the sum of individual divergences from Haar. Equivalently, test the full entropy inequality $D\ge E_p H-\log E_\nu e^H$ with the sum of identical single-face tests. This inequality follows from Jensen after the exponential change of density. Per face $H=m u$ gives at least $m^2/2$, since the Haar law is symmetric and $\cosh m\le e^{m^2/2}$. This and (2) suffice on every bounded coupling interval. For large $\beta$ take $H=-t h$ with $t=\beta/\log(1+\beta)$. By (3) and the Haar integral bound each face gives at least $(3/2)\log t-C\ge c\log\beta$ eventually. This proves (1).

Consequently the separated expression
$$
                   \frac{P(L,r)/4+P(L,r/2)/2}{L}
$$
is at least $c_\beta/n$ for $L+r=n$ in either convention, **before** any sum over earlier heats and even if all further nonnegative errors were removed. Neither optimization in $r$ nor a sharper upper on those same positive terms alone can yield $o(1/n)$ at fixed coupling. This gives no such lower on $A(n)$ or $a_\beta(n)$. The square norm estimate, the strip interpolation and the corner integrations can have slack of either relevance or no relevance to the bulk signal. To go faster one must retain cancellation or change the comparison. In particular (1) says nothing about a normalized difference of two rectangle logs with the same pins.
