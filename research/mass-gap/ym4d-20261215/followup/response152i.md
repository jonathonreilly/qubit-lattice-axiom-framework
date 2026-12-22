# LR152i. Loss of the loop response and a normalized spectral test

22 December 2026 UTC. OpenAI Codex. Working proof, independent check open. Keep the Wilson tori, periods and dyadic geometry of [LM152i](motion152i.md) and write $Q$ for the vector in LM (8). Drop $\beta\ge J^2$ throughout. Use $\beta\ge1$. The same estimates hold on the stationary cylinder by the fixed-volume limit of [NC152i §2](count152i.md). Use the long-segment mechanism of [BL27](independent27.md) and [SC35 §3](contraction35.md), with common segments for the overlapping array.

## 1. Even an adaptive field loses the response

At the observed time take **all three** spatial link directions with bases in $[J,6J]^3$. Allow arbitrary velocities of length at most $1/(J\sqrt\beta)$ per link there, zero elsewhere. Choose them even after seeing the configuration. Let $D_v$ denote the corresponding directional derivative at that point. Then
$$
 \begin{aligned}
 E |Q|^2 &\le C\beta(J^{-3}+e^{-cJ/\beta}),\\
 \left\|\sup_v |D_v Q|\right\|_2
          &\le C(J^{-1/2}+e^{-cJ/\beta}).                           \tag{1}
 \end{aligned}
$$
Thus changing only the velocity, even allowing gauge cancellations and full adaptivity beyond [FC152i](floor152i.md), cannot retain LM (2) as $J/\beta\to\infty$. The second conclusion also applies to compositions with uniformly Lipschitz smooth functions.

Expand $Q/\sqrt\beta$ in its individual samples, keeping the imaginary part of the square and transporting it by its connectors. Count absolute weights. The total is two. The mass of samples at any given square start $w$ is at most $CJ^{-3}$ by the uniform spatial displacement. The far direction-1 side is at $x_3=w_3+J$, the far direction-3 side at $x_1=w_1+J$. For two different starts, either their $(w_2,w_3)$ differ, making the first square's far direction-1 side private, or their $(w_2,w_1)$ differ, making its far direction-3 side private. In both cases this side misses the connectors in both samples since their first and third coordinates stay below $13J/4$ and the far coordinate is at least $4J$. The opposite near sides cannot coincide with a far side.

Condition on everything except a straight segment of $m$ links on that private side. The links have independent tilted sphere densities with pole strengths $R\le6\beta$ since no face sees two of them. Each has mean of norm at most $q=4\beta/(4\beta+1)$. Indeed for the coordinate $t$ along the pole with weight $e^{Rt}\sqrt{1-t^2}$, integration by parts gives $3E t=R E(1-t^2)\le 2R(1-E t)$. The product has mean of norm at most $q^m$. The sample depends real-linearly on that product. This proves the first line by squaring and using $m=J$ off equal starts.

Now differentiate at one link $e$ by a **fixed unit** Lie algebra generator, before choosing the velocities. Let $p_e$ be the average number of occurrences under absolute weights. The word multiplicities are bounded. By LM §§2–3, $p_e\le C J^{-2}$ on the indicated support and $\sum p_e\le CJ$. In the square of the differentiated sum, pairs with the same start cost at most $CJ^{-3}p_e$, including connector insertions. For different starts keep a private straight subsegment avoiding $e$, of length at least $J/3$. Each insertion retains the real-linear dependence there. The cost is at most $C q^{J/3}p_e^2$. Sum the resulting second norms over links and three generators, multiplying by $1/J$ after the $\sqrt\beta$ cancels. Cauchy gives $\sum\sqrt{p_e}\le CJ^2$ on this support. This proves the second line of (1) with the supremum inside the norm.

## 2. What a normalized slow projection can see

In every far side retain the middle segment with running coordinate in $[7J/2,15J/4)$, indexed by direction and the two constant coordinates. Use each segment only once. Every square uses exactly one segment of each direction. The two indices together determine the start. The segments do not hit any other part of a word except as the identical complete segment of a far side. This follows from $3J\le w_1,w_3<13J/4$. Perpendicular retained segments are separated by at least $J/4$.

Select alternate links in each retained segment, taking even sum of the three base coordinates. No face sees two selected links. For parallel neighboring segments the parities at equal running coordinate differ. Conditional on all unselected links in spacetime, the products of the complete retained segments are independent with densities close to Haar. More precisely set
$$
        x=q^{J/8},\qquad
        \delta=\left((1+x)/(1-x)^3\right)^r-1 ,
$$
where $r\le C J^2$ is the number of segments. The joint density differs from one by at most $\delta$ against product Haar. For completeness the normalized Fourier multiplier on the representation of dimension $l+1$ of a pole of strength $R$ has norm $I_{l+1}(R)/I_1(R)$ by the character $\sin((l+1)\theta)/\sin\theta$. Here $I_j$ is the cosine coefficient of $e^{R\cos\theta}$ on $[0,\pi]$ with measure $d\theta/\pi$. This follows by multiplying by $\sin^2\theta$ and integrating by parts. For $R>0$ each successive ratio $I_{j+1}/I_j$, $j\ge1$, is the mean of $t$ with weight $e^{Rt}(1-t^2)^{j-1/2}$, as follows by expanding the exponential in the beta integral as in BL27 §1. The same integration by parts as in §1 here gives a bound $2R/(2R+2j+1)\le q$. At zero strength the nonconstant multipliers vanish. The intervening fixed links act unitarily, hence degree $l$ has norm at most $x^l$ for a segment. The sum $\sum_{l\ge1}(l+1)^2x^l=(1+x)/(1-x)^3-1$ bounds its density error by the absolutely convergent character inversion with matrix coefficients. Multiply the bounds. In particular $\delta\to0$ when $J/\beta\ge C_0\log J$ for a sufficiently large absolute $C_0$.

Write $H F$ for the average of a row reading $F$ over these product variables with independent Haar laws, keeping all remaining data fixed. Here $F$ can use any unselected row links, but the selected links only via these segment products. $HF$ is a row function, potentially nonconstant. For $\delta<1$, stationary Markov transfer $P$ and $\Pi_\rho=1_{[\rho,1]}(P)$, $0<\rho\le1$,
$$
              \|\Pi_\rho(F-HF)\|_2
                   \le\frac{\delta}{\rho\sqrt{1-\delta}}\|F-HF\|_2 . \tag{2}
$$
Indeed condition on the full exterior as above. The conditional mean of $F-HF$ is at most $\delta$ times its Haar second norm in absolute value, and the true conditional squared norm dominates $1-\delta$ times its Haar value. Pair with an arbitrary unit reading one step away and use Cauchy, then self-adjointness. This applies to a whole nonlinear function of the array with its actual overlaps. Replacing the squares themselves by independent Haar variables would be unjustified.

## 3. Normalization of the two observations used in ED

For $J\to\infty$, $J/\beta\ge C_0\log J$ and any fixed $\rho>0$, let $f$ be either $\cos\sqrt{1+|Q|^2}$ or $\sin\sqrt{1+|Q|^2}$ and $f_c=f-E f$. Then
$$
                   \|\Pi_\rho f_c\|_2^2
                       \le(9/10+o(1))\|f_c\|_2^2 .                 \tag{3}
$$
Thus a fixed fraction of even the **normalized** centered reading misses every bounded lattice-energy interval. The variance is positive at each finite cutoff. Start at identity and move one far direction-1 link in the first $w_2$ strip. All affected samples contribute in the same direction, with no connector involved, and both functions have nonzero derivative in $|Q|^2$ at zero. The stationary row has full support. A possible slow part lies in the remaining exterior averages. This does not say that the entire normalized reading is lost.

Here are the moment details. At fixed exterior under $H$, write $A_i,B_j$ for the two families of independent uniform unit quaternions, and $Z=|Q|^2$. Then $Q=\sum_{ij}T_{ij}(A_i,B_j)$ for real bilinear maps into three dimensions. Distinct pairs are orthogonal in mean, since averaging either unpaired variable gives zero. Each coefficient has norm at most $C\sqrt\beta$ times the absolute sample mass of the corresponding start. Hence
$$
                         h=H Z\le C\beta/J^3 .                       \tag{4}
$$
Condition first on the $B_j$. Then $Q=\sum_i M_i A_i$. Write $C_i=M_i M_i^t/4$. For a single summand the variance of its squared length is $(4\operatorname{tr} C_i^2-(\operatorname{tr} C_i)^2)/3$. This follows from the spherical fourth moment with the three pairings divided by $4\cdot6$, by rotation invariance and contraction. For the sum add $4\sum_{i<j}\operatorname{tr}(C_i C_j)$ to the sum of those variances. Since each output is three-dimensional, the result is at least
$$
          \tfrac13\operatorname{tr}\left(\sum_i C_i\right)^2
                    \ge\tfrac19\left(\sum_i\operatorname{tr} C_i\right)^2 .
$$
Consequently $\operatorname{Var}_H Z\ge h^2/9$ and $H Z^2\ge(10/9)h^2$. The actual conditional variance dominates $(1-\delta)\operatorname{Var}_H Z$ by minimizing over constants. Thus $\|Z-E Z\|_2^2\ge(1-\delta)E h^2/9$. By (2), centering $Z-h$ also at its actual mean only decreases the projected norm. Moreover $\|Z-h\|_2^2\le(1+\delta) E\operatorname{Var}_H Z\le(1+\delta)\|Z-E Z\|_2^2/(1-\delta)$. Therefore
$$
 \|\Pi_\rho(Z-E Z)\|_2
      \le \sqrt{\operatorname{Var} h}+O_\rho(\delta)\|Z-E Z\|_2 .
$$
To obtain the asserted constant, use $\|Z-E Z\|_2^2\ge (1-\delta) E\operatorname{Var}_H Z+\operatorname{Var}(E[Z\mid\text{exterior}])$. The conditional mean differs from $h$ in second norm by at most $\delta\sqrt{E\operatorname{Var}_H Z}$. Hence $\|Z-E Z\|_2^2\ge \operatorname{Var} h+E h^2/9-O(\delta)\|Z-E Z\|_2^2$, giving (3) for the centered quadratic.

Finally $H Z^4\le C h^4$. For a linear sum of independent uniform sphere vectors, expand the eighth power componentwise. Only even occurrences survive and each coefficient is bounded by its Euclidean length, giving an eighth moment bounded by a constant times the fourth power of the sum of squared coefficient norms. Apply first in the $A_i$, take the fourth norm of the sum of squared entries of the $M_i$ by Minkowski and apply the linear estimate to each entry in the $B_j$. The sum of squared bilinear coefficients is $16h$ by the two spherical second moments. This proves the bound with an absolute constant. By (4), $E Z^4\le C(1+\delta)(\beta/J^3)^2 E h^2$. Both scalar functions of $Z$ have bounded second derivative on $[0,\infty)$ and nonzero first derivative at zero. Their centered Taylor remainders have second norm $o(\|Z-E Z\|_2)$, giving (3). In particular even when the absolute size in (1) vanishes, a scalar rescaling of these functions cannot make the fraction of slow mass tend to one. Neither (1) nor (3) is a gap result for other physical observables.
