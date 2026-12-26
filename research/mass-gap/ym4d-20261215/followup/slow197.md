# SE197. Arbitrary exterior records against a slow Wilson state

26 December 2026 UTC. Working consequence of [EX197 §§2–5](exterior197.md) and [HC197 §§1–5](hidden197.md), including their Wilson chart, transport and pressure inputs. It concerns the same local probes at power running. It applies to states of arbitrarily small support in the stationary row law.

## 1. Conditional comparison

Use the isotropic pure four-dimensional Wilson SU(2) law of EX197, probability Haar and action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$, $m^{2+\epsilon}\le\beta\le m^5$, $0<\epsilon\le3$. Let $f_m$ be a fixed real product of the local bounded Lipschitz log-curl readings of EX197, $|f_m|\le1$, with Maxwell expectation $b_f$. Let $\mathcal E_a$ reveal all links except those strictly inside the box of physical radius $a$ about the placement.

Use the stationary infinite-time cylinder of HC197 on any even spatial side $s/m\to\infty$. Denote its path law by $P$, with row transfer $R_s$ divided by its own Perron value and conjugated to that row law. For each $a$ place the box strictly inside a slab $[0,\ell]$ of width $\ell=\lceil C_a m\rceil$, with margins. With $A=\lceil m\rceil$, choose **any** $\eta_m\downarrow0$ and write
$$
 \mathcal V_m=\{v:\|v\|_2=1,\ \langle v,(1-R_s^A)v\rangle\le\eta_m\},\qquad
                     dP_v=|v(X_0)|^2 dP .
$$
Then
$$
 \lim_{a\to\infty}\limsup_m\sup_{v\in\mathcal V_m}
      E_v\left|E_v[f_m\mid\mathcal E_a]-b_f\right|^2=0 .               \tag{1}
$$
The result also holds on compact sides $D/m\to d_j$ with $d_j\to\infty$, inserting $\limsup_j$ outside $\limsup_m$ and allowing the losses to tend to zero in those successive limits. No lower bound on an overlap or probability of a label occurs.

Indeed $|v(X_0)|^2$ is exterior measurable, so the conditional law inside the box is unchanged on $P_v$-almost every exterior. The two Perron endpoint factors lie outside the interior and cancel in conditioning. Thus $r=E[f_m-b_f\mid\mathcal E_a]$ is itself a local boundary reading by EX197 §2. For any real boundary mask $|B|\le1$ put
$$
                       F=B(f_m-b_f)-B^2/2 .
$$
With $B=r/2$, one has $E_v F=3E_v|r|^2/8$. The squared penalty keeps the error of the interior approximation quadratic.

Here are the estimates to apply the spatial comparison [HC197 (7)](hidden197.md) to this discontinuous mark. For fixed $\zeta>0$ choose $a$ as in EX197 §4 and keep the finite list of approximants. On a compact comparison side $D/m\to d_j$ use **only time repetitions**, $K=2\lceil J^4\rceil$, $J=\log\beta$, $U=K\ell$, $V=UD^3$ as in HC197. Write $x_s(t)$ and $x_D(t)$ for the log singular norms of the respective $e^{tF}$ insertions. Use the same function of one local box on both sides. Uniformly over these masks, for fixed $0<t\le t_f$ with $t_f>0$ sufficiently small depending only on the fixed readings,
$$
              \limsup_j\limsup_m x_D(t)\le C_f t\zeta^2.         \tag{2}
$$
Use HC197 (2) with the entire masked product. In the chart upper take $T\le J^3$ with Gaussian exceptions of cost $e^{-cJ^6}$. In EX197 §4 increase the two fixed log powers in $\mathcal B$ so its exception also has that cost. The rank of the projection onto the interior variations is $O_{a,\zeta}(K)$, so EX197 (6)–(7) are unchanged. In EX197 (5) the right side has an additional error vanishing as $j\to\infty$ after the cutoff limit. Indeed the full covariance has the uniform bound of HC197 §4, and the finite Gram comparison has rotation and symbol errors $O_{a,\zeta}(m/D)$ for the compactly supported variations. This uses the shortest side $D$ without a log multiplier. No limit of the angular distribution at fixed $d_j$ is needed.

In EX197 §5 replace $k,\tau$ by $K,t$. Write $Z_i$ for the linear readings and $P_{\rm int},Q_0$ for the orthogonal interior projection and its complement. For masks $B_i$ the boundary-only term $-B_i^2/2$ goes through with its full coefficient because it is unchanged by EX197 (6). In the independent Gaussian coordinates it is fixed conditional on the exterior coordinates $y$. Before the change of variables, pay for the Lipschitz residual and deterministic background by
$$
 C_f |B_i|\,|Z_i(Q_0g)|\le B_i^2/8+C_f'|Z_i(Q_0g)|^2,\qquad
 C_{a,f}|B_i|Tm^2/\sqrt V
       \le B_i^2/8+C_{a,f}'T^2m^4/V .
$$
The second remainder in the exponent after summation is at most $C_{a,f}'' tT^2(m/D)^3$. For sufficiently large fixed $j$ it fits in the angular decay, including all fixed Cauchy factors. The first remainder is treated **before** the boundary change by splitting off its exponential with Cauchy. The collective Gaussian vector $(Z_i(Q_0g))_i$ has covariance operator bounded by $C_f$ and trace at most $K(C_f\zeta^2+o(1))$, where $o(1)$ vanishes in the successive limits. For covariance eigenvalues $a_l$, the log moment of its squared norm at $u$ equals $-\tfrac12\sum_l\log(1-2u a_l)\le2u\sum_l a_l$ when $0\le u\le1/(4\max a_l)$, with the zero case immediate. This works at every needed fixed multiple of $t$ by decreasing $t_f$.

For the remaining marked factor apply EX197 (7) with Cauchy. In the new Gaussian, condition on $y$. The preserved $P_{\rm int} g$ readings are independent across cells. The absolute conditional mean of each centered-at-Maxwell reading times its mask is at most $|B_i|(C_f\zeta+o(1))\le B_i^2/8+C_f'\zeta^2+o(1)$. The moment cost of centering the bounded terms at their conditional means is at most $C_f u^2\sum_i B_i^2$ at argument $u$, by the bounded-variable exponential bound. At every needed multiple $u$ of $t$ this fits in the remaining $u\sum_i B_i^2/8$. Thus the first-order exponential error per cell is $O_f(t\zeta^2)+o(1)$. The discarded probability survives the tilt since $|F|\le5/2$ and $K=O(J^4)$. The normalized log heat $G_U=O_j(J)$ costs $o(1)$ per slab. This proves (2). All constants surviving the successive limits depend only on the fixed readings. The collective operator bound uses disjoint time slabs and the individual test norms.

Use HC197 (7) and its pressure estimate to conclude $\limsup_m x_s(t/8)\le C_f t\zeta^2$, first letting $j\to\infty$ after $m$. On compact sides use (2) directly. Jensen on $|v(X_0)v(X_\ell)|$ as in HC197 §2 now gives $\limsup_m\sup_{v\in\mathcal V_m} E_v F\le C_f\zeta^2$ in the respective limits. Indeed $1-r_0^\ell\le\lceil\ell/A\rceil(1-r_0^A)$ on $0\le r_0\le1$. Thus replacing the endpoint product by $|v(X_0)|^2$ costs $o(1)$ at each fixed $a$ since $|F|\le5/2$. Thus at fixed $a$ the upper limit on the left of (1) before the outer limit is at most $C_f\zeta^2$ for any attainable curl error $\zeta$. Let $\zeta\downarrow0$. For every sufficiently large $a$ the same interior approximants fit, giving (1).

## 2. One slow factor suffices against any exterior unit vector

In the same limits,
$$
 \sup_{v\in\mathcal V_m}\ \sup_{Y\in L^2(\mathcal E_a,P),\ \|Y\|_2\le1}
  \left| E\,\overline{v(X_0)}(f_m-b_f)Y\right|\longrightarrow0 .   \tag{3}
$$
This includes unbounded, cutoff-dependent exterior functions. The inner supremum is the norm of $v(X_0)r$, whose square is exactly $E_v|r|^2$. Thus the upper limit before $a\to\infty$ in (3) is at most $C_f\zeta$. The same assertion holds at the other exterior endpoint by time reversal. Either slow factor can even be moved to a row **inside** the box at distance $k=O_a(m)$ from its original row. By stationarity the squared cost of moving the row vector is
$$
    E|v(X_k)-v(X_0)|^2=2\langle v,(1-R_s^k)v\rangle
                \le2\lceil k/A\rceil\eta_m .
$$
Use Cauchy and $|f_m-b_f|\le2$ in (3). For (1) a move of the weighted row changes the path density in first norm by at most twice the displayed square root. The expected squared conditional mean of $f_m-b_f$ under any path law is the supremum over real exterior $|H|\le2$ of the expectation of $2H(f_m-b_f)-H^2$, by completing the square. Hence its change is at most twelve times that first norm. No assertion that the conditional Gibbs kernel itself stays the same after moving the weighted row inside is required.

For example, let $\Pi_m=1_{[0,\eta_m]}(1-R_s^A)$. For any exterior mask $|W|\le1$ define
$$
 M_W(x)=E[W(f_m-b_f)\mid X_0=x],\qquad
 B_W u(x)=E[W(f_m-b_f)u(X_\ell)\mid X_0=x].
$$
Then uniformly over these masks,
$$
    \|M_W\Pi_m\|+\|\Pi_m B_W\|+\|B_W\Pi_m\|\longrightarrow0 .       \tag{4}
$$
Use (3) with $Y$ equal to the bounded mask times an arbitrary unit vector at the same or opposite exterior endpoint, taking conjugates as needed. This bounds the operator norms by $C_f\zeta$ in upper limit without a rank factor and allows any linear combination in the slow space. The other endpoint vector can be completely unrestricted. The conclusion concerns these specified local tests. It does not bound the full transfer spectrum from below or identify a total interacting construction.

Verification uses the transport, trace and folding controls in [EX197](exterior197.md) and [HC197](hidden197.md), with [a finite check of the last step](slow197.py). No independent or formal verification.
