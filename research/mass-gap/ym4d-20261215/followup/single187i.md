# SL187i. A single fixed pair, including the same spatial position

23 December 2026 UTC. OpenAI Codex. Working proof. We sharpen [OP187i](opposite187i.md) by positivity on antisymmetric pairs. The detector is now **one preassigned link** and the very same link at another time. There is a price depending on the order of limits. We give a separate all-sector estimate and a cheaper estimate for a center seam. Use exactly the ordinary four-dimensional isotropic pure SU(2) Wilson torus in OP, $n=2j=4R$, $N=3s^3$, even $s\ge8$. Normalize $T$ by its Perron root throughout. Write $Z_l=\operatorname{Tr}T^l$ and $K_l=T^l$.

## 1. The local positive edge

Fix $0<\beta<\infty$. Let
$$
 D=E|(I-Q_e)m_{j,e}(X_0,X_j)|^2,\qquad
                    \mathcal H=Z_j^2/Z_{2j}.
$$
The derivative is at time zero and the one-link refresh at $j$ uses the full configuration. $D$ is the same for all spatial links by symmetry. For any of the fixed integrated odd marks of OP §4 we obtain
$$
      0\le c(j)=-E(O_0 O_j)\le C_{\beta,O}\sqrt{\mathcal H D}.        \tag{1}
$$
Consequently, on any local limit sequence of OP (2) for which $\log\mathcal H=o(j)$,
$$
 \boxed{\quad
   \mathbf1_{(0,E]}(-\log\mathcal R)\ne0
       \quad\Longrightarrow\quad \liminf D^{1/j}\ge e^{-2E}.
 \quad}                                                              \tag{2}
$$
Here $\mathcal R$ is the local reflected translation of [DE64](detect64.md). The spectral secant there is the only limiting input for (2) after (1). A sufficient range on the additional finite cube input of [SH170i §3, last paragraph](heat170i.md) is $s^{3-p}=o(j)$, $p=0.21512987\ldots$, since $Z_{2j}\ge1$ and $\log Z_j\le C\log(1+\beta)s^3\min(s,j)^{-p}$. This is wider than $s^3=o(j)$ at fixed coupling. We do not require the limit to be a selected Gibbs phase. The condition on $\mathcal H$ is not supplied after space first.

## 2. A positive square of minors

Use $K=K_j$, $k(x)=K(x,x)$. In this section integrate all rows and new coordinates with **probability Haar** unless a law is indicated. For $x'$ obtained by replacing link $e$ by a fresh Haar draw and $z'$ likewise at $f$, put
$$
   M_{ef}=K(x,z)K(x',z')-K(x',z)K(x,z'),\qquad
   A_{ef}=\int\frac{M_{ef}^2}{k(x)k(z)}\,dx\,dz\,dx'_e\,dz'_f .
$$
Then
$$
       A_{ef}\le\sqrt{A_{ee}A_{ff}},\qquad
       A_{ee}\le C_\beta Z_{2j}D,\qquad
       \int |M_{ef}|\le Z_j\sqrt{A_{ef}} .                            \tag{3}
$$
Indeed use the feature vector $h_x=K_{j/2}(x,\cdot)$ in row $L^2$, so $K(x,z)=\langle h_x,h_z\rangle$. With the convention that inner products on the exterior square are determinants, let $w_e=(h_x\wedge h_{x'})/\sqrt{k(x)}$. Integrate the rank-one operator $w_e w_e^*$ over $x,x'_e$ to get $B_e$. It is positive trace class at every finite size since $k$ is bounded and strictly positive. Thus $A_{ef}=\operatorname{Tr} B_e B_f$ and the first inequality follows. This argument would not apply to an arbitrary weight depending jointly on $x,z$.

For the second bound, $k(x)k(z)\ge K(x,z)^2$. Every one-link replacement changes a kernel by a factor in $[e^{-6\beta},e^{6\beta}]$ by counting incident half weights and crossing plaquettes. Hence
$$
 \frac{|M_{ef}|}{K(x,z)}
        \le C_\beta K(x,z)|\Delta_e^x\Delta_f^z\log K| .
$$
Each $\Delta$ takes the difference between the replaced and the original argument. Under $K^2/Z_{2j}$, compare $x_e$ to Haar given the rest of the two rows, apply the sphere variance bound to the difference in $x_e$, then compare back. This leaves $C_\beta$ times the mean squared change of $m_{j,e}$ on replacing $z_f$. Restore the ordinary circle, change the fresh Haar draw to an independent conditional draw given the other links, and obtain at most $C_\beta d_{ef}$ with the notation of OP. All comparisons use at most six faces per link. In particular use $f=e$ to obtain (3). Its last inequality is Cauchy with $\int k=Z_j$.

In OP (5) a mark can change any two fixed finite sets of coordinates. A minor for such changes is bounded in absolute value by a constant times the sum of absolute one-link minors along the two replacement paths. To verify this divide by $K(x,z)^2$ and take the mixed difference of the logarithm as above. Telescope once in each variable, using the inverse Lipschitz comparison on the compact interval of log ratios for each small rectangle. All intervening kernel values are within fixed factors of $K(x,z)$. At each small rectangle unused coordinates integrate out and the remaining old and new coordinates have precisely product Haar. Thus (3), boundedness of the mark densities and division by $Z_{2j}$ give (1). This is where one can afford to replace a spatial box by a single pair. The heat factor comes from an absolute **first** moment, with no volume cost from repeating single-link comparisons across a whole row.

## 3. All sectors at arbitrary time separations

Let $r_s$ be the largest eigenvalue below one of the full normalized transfer. Use the same link $e$ at zero and $l$, $2\le l\le n-2$, and write $D(l)$ for $D$ with $j$ replaced by $l$ in both the refresh and the prediction. For an absolute $C$ put $\Lambda=\exp(C(1+\beta+|\log\beta|)N)$, allowing $C$ to increase at each use. Then
$$
 \boxed{\qquad \Lambda^{-1} r_s^{2l}\le D(l)\le\Lambda r_s^{2l}.\qquad} \tag{4}
$$
In particular for $l=R$ **or** $j$,
$\beta E|(I-Q_{e,l})V_e|^2=D(l)$, since the other prediction is unchanged. Thus the two responses of the same actual quarter-minus-half prediction have exponents differing by a factor of two. More precisely, when $m(1+\beta+|\log\beta|)s^3=o(l)$,
$$
             -\frac{m}{2l}\log D(l)=-m\log r_s+o(1).
$$
Here $m\ge1$ can be an inverse spacing. Unlike (2) this includes spatially nonlocal sectors. Compare [QT179i (1)](quantitative179i.md) for the full clean force. No spectral separation above the first excitation is needed.

Here are details of the uniformity. The unnormalized one-step kernel, its reciprocal and its first derivatives are bounded by $\Lambda$ by bounded incidence and volume. Its Perron root has the same two-sided bounds, and the positive unit Perron function $\psi$ has these bounds by comparing the Perron equation at two rows. Its first derivatives are also bounded by $\Lambda$. Conjugating by $\psi$ gives a Markov kernel against $\psi^2 dx$ with the same comparisons, which persist for every positive power. Returning to Haar gives $\Lambda^{-1}\le K_t\le\Lambda$. Also $r_s\ge\Lambda^{-1}$ by the two-dimensional test in QT §2. Namely before Perron normalization use $D_{\rm sp}^{-1}$ times the span of one and a spatial plaquette half trace, where $D_{\rm sp}$ is the spatial half weight. The gauge average is the identity there. In the convolution retain just constant and linear powers in each dot product, giving at least $\min(1,\beta/4)^N$ on the multilinear space for the exponential convention of OP. This includes $0<\beta<2$. The norm of $D_{\rm sp}^{-1}$ and the Perron normalization cost at most $\Lambda$.

Put one step on either end of the spectral remainder, differentiating the first. Thus $K_l-\psi\otimes\psi$ and its first derivative are bounded in supremum by $\Lambda r_s^{l-2}$. Subtract $\nabla_e\log\psi(x)$ in the conditional variance to obtain the upper of (4).

For the lower, use the unweighted version of $A_{ef}$ with $K=K_l$, deleting $k(x)k(z)$ from the denominator. The exterior-square proof still applies. At odd lengths take features $T^{(l-2)/2}K_1(x,\cdot)$ by positive spectral calculus. All one-link diagonal squares are at most $\Lambda D(l)$ by the same variance comparison, using the true row density $K_l K_{n-l}/Z_n$, which is comparable to Haar within $\Lambda$. The unweighted mixed squares have that upper as well. Now replace **every** coordinate of each row in a fixed order. The double telescoping of §2 and Cauchy cost at most $\Lambda$ in the square. In detail the change from each minor to its mixed log difference and back uses only the global bounds $\Lambda^{\pm1}$ a fixed number of times per summand, and there are $N^2$ summands. No product of $N$ global comparisons enters. Consequently the integral of the squared full minor over four independent rows is at most $\Lambda D(l)$. Direct expansion gives that integral as
$$
                 2[(\operatorname{Tr}T^{2l})^2-\operatorname{Tr}T^{4l}]
                        \ge4r_s^{2l},
$$
proving (4).

## 4. A seam estimate with area and heat costs

At $l=j$ let $S$ flip all $s^2$ links crossing one fixed spatial seam and $P_-=(I-S)/2$. Put $p_-=\operatorname{Tr}(P_- T^{2j})/Z_{2j}$. For $\beta\ge2$,
$$
          D\ge e^{-C\beta s^2}\mathcal H^{-1}p_-^2 .                 \tag{5}
$$
Here $D$ still uses just one predetermined link. Indeed for $b(x,z)=\log[K(Sx,z)/K(x,z)]$, simultaneous flip invariance gives $\Delta_S^x\Delta_S^z\log K=-2b$. Under the actual two-row density $E(1-e^b)=2p_-$ by the transfer trace. Since $|b|\le C\beta s^2$,
$$
      p_-\le e^{C\beta s^2}E|\Delta_S^x\Delta_S^z\log K| .
$$
In each replacement path first go to fresh Haar seam links, then to the flipped original links. Each elementary difference now uses independent old and new Haar draws in that coordinate under the integration before weighting. In fact a coordinate is changed once in each phase, with its fresh value separating the two occurrences. At every intermediate step the rest is product Haar by invariance under sign. The density factor $K(x,z)^2$ differs from its value at the small rectangle by at most $e^{C\beta s^2}$. Convert each weighted mixed log difference to an absolute minor and apply (3) to the at most $4s^4$ terms. This proves (5). The square on the heat fraction can be costly at low temperature. This estimate does not claim the rate of (4) at area cost.

The hypotheses in (2), (4) and (5) differ. In particular, small $D$ on a much faster growing spatial side need not exclude any local energy by these estimates. We have no bound keeping $-m\log r_s$ away from zero on an interacting matched construction.
