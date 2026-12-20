# WW119. A fixed-length Wilson gradient estimate for log heat at arbitrary slope

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, with same-family review of the arc calculation. Working proof. No independent verification. We use [GD119 §§1–3](singular119.md) and a different reveal from [MP119](openai119.md). This targets the magnitude of the log heat, including when it grows as a power of volume.

## 1. Estimate and open input

Use the actual isotropic four-dimensional Wilson SU(2) path of spatial side $s\ge4$, even time length $L\ge4$, $\beta>0$, half trace and probability Haar. Write $G_L=\log\operatorname{Tr}R^L$ with all time links, both spatial halves and the true Perron normalization. Choose any integer $1\le b\le L/4$. Set
$$
 H=G_{L-2b}-G_L.
$$
At the opposite auxiliary row $Y=z_{L/2}$ of GD119 use a sequence of binary splits generating its Borel sets, each fair conditional on its prefix $F$. For example split coordinate intervals at conditional medians cycling over the finitely many coordinates. Equivalently map the nonatomic law measurably to a uniform variable with a measurable inverse modulo null sets and use its bits. No equiprobability is asserted for spatial cells. No field is resampled between adjacent bonds.

For each split write $\xi=\pm1$ for its outcome. For $0\le i<b$ form the forecasts and their smoothed average
$$
 g_{i,F}(z)=E[\xi\mid z_i=z,F],\qquad
 U_F=\frac1b\sum_{i=0}^{b-1} E_{G_i}g_{i,F}
       \left((X_i+g_i X_{i+1})/2+G_i/(2\sqrt\beta)\right).
$$
Here $g_i$ without a prefix is the actual temporal transport and $G_i$ an independent standard normal (not log heat). Put $\mathcal B$ for the actual path segment $X_0,\ldots,X_b$ including its $b$ temporal layers. Every $U_F$ depends on this segment only, has conditional mean zero given $F$, and is gauge invariant. The gauges on this interval rotate the Gaussian coordinates and do not touch the reveal at $Y$. The forecast is invariant in $z$ by these rotations. Use the conditional path law given $F$ in both sums
$$
 V=\sum_F P(F) E[U_F^2\mid F],\qquad
 D=\sum_F P(F) E[\textstyle\sum_e|\nabla_e U_F|^2\mid F].
$$
All path links have their unit quaternion metric. We claim the unconditional estimates
$$
 \boxed{\quad G_L\le 2V+8H,\qquad D\le 64\beta H/b^2 .\quad}          \tag{1}
$$
Constants are inessential. The full sum over bits is allowed, even for arbitrarily large initial $G_L$. In particular the *single averaged* bound
$$
                         D\ge c\beta V/b^2                            \tag{2}
$$
would imply $G_L\le (8+128/c)H$. There is no assumption of a lower for individual adverse pins. Neither the stationary gradient lower of GD119 nor an ordinary Poincaré inequality on the unconditioned circle has been shown to imply (2).

## 2. Both orientations of a bridge

Use the normalized nonnegative kernels $B= A Q$ and $C=BB^*$ from GD119, $B^* B=R$. Place physical and auxiliary rows alternately on a circle with step $1/2$. The two stationary probabilities are $\psi^2 dx$ and $(B\psi)^2 dz$, with $\psi$ the unit Perron vector of $R$. Divide each half-kernel by its two Perron factors to obtain transition densities relative to these probabilities. Let $k_t$ denote their composition from the type of $Y$ through distance $t$, so $k_1$ on the auxiliary space is the transformed $C$. Write $h=L/2$ and
$$
 a(t)=\frac1{Z_L}\int k_t(y,x)k_{L-t}(y,x)\log k_t(y,x)\,d\pi(x)d\pi(y),
 \qquad Z_L=e^{G_L}.
$$
Each $\pi$ is for the corresponding row type. The alternating law follows by integrating the time links as in GD119. For the pair $D_i=(X_i,g_i X_{i+1})$ incident on $z_i$, keep its transport **before** averaging. Given $Y,z_i$ the two endpoints are independent with densities on their respective arcs obtained by using $A$ instead of $B$ on the first half-step out of $z_i$. The rest of each arc is invariant at the physical endpoint. Indeed change variables at the second endpoint by the time-link gauge and use invariance of the next averaged factor. The stationary reference on the two endpoints given $z_i$ uses two independent factors $A(z_i,x)\psi(x)/(A\psi)(z_i)$. This is exactly the cancellation in GD119 §2, at possibly unequal distances.

The function $a$ decreases at half-integer steps on $[1/2,L-1/2]$. For $t\ge1$, $a(t-1/2)-a(t)$ is the averaged relative entropy of the next half-step toward $Y$, given $Y$ and the starting row at distance $t$, against the stationary half-step given the starting row. The likelihood ratio is $k_{t-1/2}/k_t$ evaluated at the next and starting rows respectively. The same formula holds with the just-described $A$ on leaving an auxiliary row since that factor cancels, and the remaining functions of the physical endpoint are invariant. All logarithms are integrable at finite parameters by compactness in the physical coordinates and Gaussian tails on the auxiliary rows. In particular
$$
 a(h-b+1/2)-a(h+b-1/2)\le G_{L-2b+1}-G_L\le H .                    \tag{3}
$$
Apply Jensen to the ratio of the shorter and longer kernels under their cross product. Integration of the shorter square gives $Z_{L-2b+1}$.

With $J_i=I(Y;D_i\mid z_i)$ the two independent stationary reference steps give
$$
 J_i\le [a(h-i-1/2)-a(h-i)]+[a(h+i-1/2)-a(h+i)].
$$
Each bracket is a half-step decrease. These intervals have multiplicity at most two and lie inside (3). Thus $\sum_{i<b}J_i\le2H$. Charging (3) separately at each site would lose a factor $b$.

Likewise $I(Y;\mathcal B)-I(Y;z_i)=I(Y;\mathcal B\mid z_i)\le2H$. The equality uses the independent noise given the actual path. For the inequality compare both outward branches of the segment given $z_i,Y$ with their stationary conditional versions given $z_i$. The likelihood ratio against that reference is
$$
 \frac{k_{h-1/2}(Y,X_0)\, k_{h-b+1/2}(Y,X_b)}
      {k_{h+i}(Y,z_i)\, k_{h-i}(Y,z_i)} .
$$
Indeed the two remaining arcs to $Y$ have lengths $h-1/2,h-b+1/2$. The marked path factors, including the transported bond and all intervening time-link measures, cancel. The reference before conditioning on $z_i$ uses the same segment with endpoint Perron factors. Mean log ratio is at most $2H$ by monotonicity and (3). In the other direction $I(Y;\mathcal B)\ge I(Y;z_0)\ge G_L$ by the antipodal square-root kernel and Jensen as in MP119 (3), now for $C$. No prefactor for changing from a short to a long law has been discarded.

## 3. Summation over the common prefix

For each split put $v_F=E[\xi\mid\mathcal B,F]$. The uniform binary relative entropy at conditional mean $x$ is at most $x^2$ by chi-square. Thus $I(Y;\mathcal B)\le\sum_F P(F) E[v_F^2\mid F]$. This sum is finite since the reverse bound with factor $1/2$ follows from Pinsker. The same chain rule with Pinsker, now for two conditional predictions, gives
$$
 \sum_F P(F) E[|v_F-g_{i,F}(z_i)|^2\mid F]
        \le 2 I(Y;\mathcal B\mid z_i)\le4H .
$$
In fact the predictor given both observations equals $v_F$. Average over $i$, apply conditional Jensen over the private noises and use $v_F^2\le2U_F^2+2(v_F-U_F)^2$. This proves the first bound in (1).

For the derivative bound put $u_{i,F}=E_{G_i}g_{i,F}(z_i)$ at the actual midpoint $W_i=(X_i+g_i X_{i+1})/2$. By the first Gaussian Hermites as in GD119,
$$
 \|\nabla_{W_i} u_{i,F}\|^2\le
     4\beta\,\operatorname{Var}_{G_i}(g_{i,F}(z_i)).
$$
Bound the variance by comparison with $E[\xi\mid D_i,F]$. The private noise is independent of $Y$ given the transported pair, so the latter prediction is unchanged by adding $z_i$. After integrating given $F$, summing over the bits with their actual weights and applying conditional Pinsker, the resulting bound is $8\beta J_i$. The spatial and time-link incidence calculation of GD119 (4) costs a factor at most four on the sum over $i$, with $1/b^2$ from averaging. Now use $\sum J_i\le2H$. The increasing binary chains used here recover the full information by the relative entropy chain rule and convergence under generating partitions. At finite cutoff all displayed informations are finite by the positive compact kernels and Gaussian tails. The variance sum is bounded by the finite sum of the squared norms of $v_F$ by projection. This proves (1). The weights in (2) include every prefix. No unweighted sum of gradient bounds is being used.

## 4. Scale and controls

Suppose (2) holds at $b=m$ with one $c>0$ on the mesh $L=4m,6m,\ldots$ through $B\sim C m\log S$, $S=s/m=m^{11}$. Put $K=8+128/c$ and $q=K/(1+K)<1$. Then $G_L\le q G_{L-2m}$. Initially $G_{2m}\le G_2\le C_0s^3\log(2+\beta)$ by [RC113 §1](robust113.md), since the unnormalized kernel is at most one and the top has the identity-cap lower there. For polynomially bounded $\beta$ choose $C>72/(11|\log q|)$. This gives $G_B=o(1)$, on the full transfer, allowing adjustment by one mesh step. The mesh is only logarithmic in the physical side.

On the same sequence $r_1^B\le Z_B-1=o(1)$, and in particular $-m\log r_1\gtrsim1/\log S$, enough for [LT118 (1)](late118.md) with small positive exponent. With its matching, clipping and angular inputs on the [original crossing](calibrate111.md) this gives edge at least $3/C$ and simple vacuum on its stated full buffered completion. The stationary volume limits at each cutoff precede common refinement on fixed windows and then arbitrary waits. For the changed crossing of [GM119](matching119.md), the bounded version [NZ119](neutral119.md) needs no upper on $\beta$ beyond the polynomial price just used. It gives the same bound on its bounded completion. No identification with interacting continuum fields follows. The physical result in either case is conditional on (2) or another estimate of comparable strength.

The implication discriminates. The massless zero-deleted free gas has $G_B\gtrsim(S/\log S)^3$ by [GA30](activation30.md#limits-and-discrimination), so it cannot satisfy this recursion with fixed $q<1$ on the indicated mesh once $C$ is sufficiently large. An isolated nearly stationary sign, of energy $S^{-2}$, also fails, with $G_B$ near $\log 2$ and $H=o(1)$. For independent Gaussian oscillators with all physical frequencies at least $M>0$, individual log heats are sums of positive multiples of $e^{-kL\omega/m}$, $k\ge1$, so the recursion holds with $q=e^{-2M}$ irrespective of the number of oscillators. This checks the heat consequence, without claiming an analogous posterior inequality for every coding of the oscillators.

**Decision.** Attack (2) with the actual conditional predictions and a common-prefix choice, first after the redraw in [SC119](singular119star.md). That estimate applies given any fixed prefix supported away from the window, since none of the conditional staple laws there changes. For the averaged loss term sum the conditional estimates with their weights as in (1). A bare Poincaré bound under the original field need not hold with a revealed prefix. An attempt requiring all arbitrary star pins already fails by SC119 §2. Retain the averaged gradient test over the full mesh, and try the separate late estimate below when an ordinary functional inequality is available.

[Python 3 finite control](window119.py) uses integer alternating paths and interval bounds on logarithms on binary circles. The block and summed bond estimates hold at all 28 tested positions. The test rejects the use of one local shortening for a whole block. It gives no evidence for (2). Sources for the derivative and information comparisons are listed in GD119 and MP119. The two-arc estimate uses the same top on every length, as in [TS48](tensor48.md).

## 5. A separate late test without prefix conditioning

Write $W=\mathcal B$ and use $D$ in this section only for a log-heat difference, in place of the derivative sum. We have the preceding window and transported bond estimates,
$$
 I(Y;W)-I(Y;z_i)\le 2D,\qquad \sum_i I(Y;D_i\mid z_i)\le2D,\qquad
 D=G_{L-(2b-1)}-G_L .
$$
Write $\rho$ for the gauge-invariant logarithmic Sobolev constant of the original path, in the convention $\operatorname{Ent}(f^2)\le2\mathcal E_L(f)/\rho$. If $D\le1/4$, then
$$
                         G_L\le C(1+\beta/(b^2\rho))D .
$$
Indeed put $v_i=\sqrt{p(Y=\cdot\mid z_i)}$ in the common Lebesgue space, define $v_W$ by conditioning instead on the block, and average $u_i=E[v_i\mid W]$ to $U=b^{-1}\sum_i u_i$. These $u_i$ are Gaussian convolutions on their own bonds. Squared root-density distance is at most relative entropy. Since $Y,W,z_i$ form a Markov chain in that order,
$E\|v_i-v_W\|^2\le2D$, so $m_0=E\|U\|^2\ge(1-D)^2$ by testing against $v_W$. Likewise, comparing to the root density given $D_i$ and using conditional projection gives $E\|v_i-u_i\|^2\le I(Y;D_i\mid z_i)$. Gaussian Bessel and the link count of GD119 (4) give $\mathcal E_L(U)\le32\beta D/b^2$. The gauge-invariant components admit the ordinary logarithmic Sobolev inequality.

Each $E(v_i\otimes v_i)$ has norm at most $1/Z_L$. Indeed its feature operator has kernel $\sqrt{C^{h-i}(z,y)C^{h+i}(z,y)/Z_L}$ in Lebesgue coordinates, $h=L/2$, with $C$ the auxiliary transfer. The arithmetic mean bound and kernel positivity give norm at most $1/\sqrt{Z_L}$. Hence $\|EU\|^2\le1/Z_L$. Integration of the scalar entropy over $y$ gives at least $m_0(G_L+\log m_0)$. To see this, divide by $m_0$ to obtain the relative entropy of the joint density $U(y)^2/m_0$ against the product of the original path and density $EU(y)^2/m_0$. Their affinity is at most $\|EU\|/\sqrt{m_0}$ by Cauchy, and relative entropy dominates minus twice its logarithm by Jensen. Here $EU(y)^2$ denotes $E[U(y)^2]$. Combining with the energy bound proves the assertion.

Take $\xi=m S^\chi$ and the early premise of LT118. At a fixed finite number of increasing even periods $L_j\asymp L\asymp m S^a$ separated by order $L$, assume $\rho_{L_j}\ge c\beta/\xi^2$. Start at the early period. By convexity $D\le C b G_{\rm prev}/L$ at each new period for $b=o(L)$. Choose $b$ of order $\min(\xi,c' L/\max(1,G_{\rm prev}))$, taking $c'$ small enough. Round down when the minimum is at least two. Then $a>\chi$ gives $b=o(L)$.

If the minimum is less than two, set $b=1$ and use [GD119 §2](singular119.md) at its chosen variance $\tau$. For $\Delta=G_{L-1}-G_L$ the ambient gradient energy of its unit vector $v_\tau$ is at most $4\beta\Delta$, and $\|Ev_\tau\|^2\le1/Z_L$. The preceding affinity argument gives integrated entropy at least $G_L$ on the joint path and Gaussian law. Split this entropy into that of $E_G v_\tau^2$ on the path and expected Gaussian entropy at fixed path, component by component. The square root of $E_G v_\tau^2$ is gauge invariant by Gaussian rotation. Its gradient costs at most the mean square gradient before integration by Cauchy, hence at most four times the ambient cost after summing over links. Apply the path inequality there and the standard Gaussian logarithmic Sobolev inequality to the second term with squared derivative factor $\tau/(4\beta)$. Thus $G_L\le C(1+\beta/\rho)\Delta$. Since $G_{\rm prev}/L$ is bounded below in this case, the resulting upper is at most $C\xi^2(G_{\rm prev}/L)^2$.

In both cases we obtain
$$
 G_{\rm next}\le C\left(\frac{\xi G_{\rm prev}}L+
                  \frac{\xi^2 G_{\rm prev}^2}{L^2}\right).
$$
Thus with $d=a-\chi>0$ an upper exponent $x$ becomes $\max(x-d,2x-2d)$. Starting at $\delta<2d$ this becomes negative in finitely many steps. Choose that many equally spaced periods between $L/2$ and $L$, including $L$, before applying the argument. This gives $Z_L\to1$. The logarithmic Sobolev estimates are additional open hypotheses on the original Wilson path laws.
