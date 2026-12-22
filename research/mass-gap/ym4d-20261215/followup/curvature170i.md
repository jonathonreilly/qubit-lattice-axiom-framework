# PC170i. Force at two neighboring physical periods

22 December 2026 UTC. OpenAI Codex. Working argument. Use the ordinary isotropic pure Wilson SU(2) transfer $T$ with both spatial half weights and temporal integration in [FR62](force62.md), Haar probability, $\beta>0$, even spatial side $s\ge8$, $V=s^3$, $N=3V$. Write $K_i=(T/\|T\|)^i$ for the full power kernel, $Z_i=\operatorname{Tr} K_i$, $G_i=\log Z_i$. All estimates here use one spatial volume at a time. There is no expansion in coupling.

## 1. A change by two steps

At even $n=2j\ge8$ put $a=j-1$, $b=j+1$, $A=K_a$, $B=K_b$. On two complete rows $x,z$ use the ordinary densities
$$
  Q=AB/Z_n,\qquad P_-=A^2/Z_{n-2},\qquad P_+=B^2/Z_{n+2}.
$$
The products are **pointwise**. $Q$ observes the two rows with arc lengths $a,b$ on one circle. $P_\pm$ observe opposite rows on one shorter or one longer circle. The two rows are in the same order under all three laws. Directly,
$$
 D_-+D_+=\kappa_n:=G_{n-2}-2G_n+G_{n+2},
 \qquad D_\pm=D_{\rm KL}(Q\Vert P_\pm).                               \tag{1}
$$
Thus the two changes have positive costs with a common sum, including all sectors. The normalized geometric mean of $P_-,P_+$ is exactly $Q$. The affinity is $\exp(-\kappa_n/2)$.

Let $m_A=\nabla_x\log A(x,z)$ and $m_B=\nabla_x\log B(x,z)$ in the product unit-sphere metric. The new force is
$$
          w_n=N^{-1} E_Q|m_A-m_B|^2 .
$$
It uses identical starting and terminal rows in both predictions. It is different from [FL64 (3)](flow64.md), which compares two **different** terminal rows. We obtain
$$
 \boxed{\qquad w_n\le C\beta\sqrt{\kappa_n/N} .\qquad}                \tag{2}
$$

Apply independent sphere heat of duration $t$ to both rows of each law, indicated by subscript $t$. Let
$$
 v_n(t)=\frac1{4N}\sum_{\pm}\int Q_t\,
             |\nabla_{x,z}\log(Q_t/P_{\pm,t})|^2 .
$$
Then
$$
              v_n(0)=w_n,\qquad 4N\int_0^\infty v_n(t)\,dt=\kappa_n.   \tag{3}
$$
Indeed the two row scores agree in squared mean by reversal and the two ratios at zero have opposite scores. Integrate the relative entropy derivative as in [CI62 (1)](circle62.md) to the common Haar limit. Only at zero do we use the geometric-mean identity. In particular (3) concerns the whole noise axis with the two actual period comparisons.

## 2. An entropy bound on the exact pins

For the minus sign attach to $Q$ and $P_-$ the same first step $H$ sampled from the $a$-arc bridge at the given $x,z$, including its temporal links. This leaves $D_-$ unchanged. Given that step and $z$, the respective $x$ densities are proportional to $e^{f_H(x)}B(x,z)$ and $e^{f_H(x)}A(x,z)$, with $f_H$ the starting log weight in FL64 §2. Factors independent of $x$ drop out. Set $u_H=\nabla f_H$. Under either augmented law the conditional mean of $u_H$ given $x,z$ is $m_A$.

At fixed step use the **geodesic** displacement $\phi_r(x)=\exp_x(r u_H(x))$, with Haar Jacobian $J_r$. For $0\le r\le c/\beta$ this is a diffeomorphism and
$$
                  \log J_r\ge r\Delta f_H-Cr^2\beta^2 N.              \tag{4}
$$
Indeed the speed on each factor is at most $C\beta$ and $\|\nabla u_H\|_{\rm op}\le C\beta$ by bounded face incidence. In parallel frames the derivative matrix along the geodesic has initial data $I,\nabla u_H$ and second derivative equal to minus the curvature endomorphism times the matrix. That endomorphism is block diagonal with norm at most $C\beta^2$. Integrating twice first bounds the matrix by two for small absolute $c$, then bounds the error from $I+r\nabla u_H$ by $C r^2\beta^2$ in operator norm. The local diffeomorphism on the compact connected product is a covering with positive determinant and degree one by homotopy. The log determinant series in dimension $3N$ proves (4).

Under the augmented reference the exponential of
$$
 Y_r=f_H(\phi_r x)-f_H(x)+\log A(\phi_r x,z)-\log A(x,z)+\log J_r(x)
$$
has mean one by substitution. Hence $D_-\ge E_Q Y_r$. The mean first derivative is
$$
 E_Q[\Delta f_H+|u_H|^2+u_H\cdot m_A]
        =E_Q[m_A\cdot(m_A-m_B)]
$$
by integration by parts under the augmented $Q$, whose conditional log gradient is $u_H+m_B$.

Both log weights have Hessian bounded **below** by $-C\beta I$. For $\log A$ the covariance in the Hessian of the log integral is positive. Along this geodesic the total Taylor loss from those weights is at most $Cr^2\beta|u_H|^2$. Crucially $E_Q|u_H|^2\le C\beta N$. The unconditional step is an ordinary step of the entire $2j$ circle. Condition instead on opposite rows at distance $j$. The outgoing and reversed incoming steps are then independent with the same law. Their starting scores have nonnegative mean inner product. Integration by parts on the full circle now gives $E|u_H|^2\le-E\Delta f_H\le9\beta N$ as in FL64 (6). This sign was not assumed at the unequal pins.

Thus $D_-\ge r E_Q[m_A\cdot(m_A-m_B)]-Cr^2\beta^2N$. Repeat with the $b$-arc and $P_+$. Addition gives $\kappa_n\ge r N w_n-Cr^2\beta^2N$. By conditional Jensen $w_n\le36\beta$. A sufficiently small constant times $w_n/\beta^2$ is admissible for $r$, proving (2). No operator upper on a marginal Hessian was required.

## 3. Decay on the whole late interval

Let $a_\beta(k)=\lim_{s\to\infty}G_k/V$, $C_\beta=2^p\Gamma_1$ in [SH170i (1)–(2)](heat170i.md), and $\bar\kappa_n=\lim_{s\to\infty}\kappa_n/V$. Write $d_n=a_\beta(n-2)-a_\beta(n)$. For even $n\to\infty$,
$$
 n^{1+p}d_n\to 2p C_\beta,\qquad
 n^{1+p}\sum_{i=n,n+2,\ldots,2n-2}\bar\kappa_i
                         \to 2p(1-2^{-1-p}) C_\beta .                \tag{5}
$$
Indeed $a_\beta$ is decreasing and convex by positivity of transfer powers. Bound $d_n/2$ by the secants on either side at relative distance $\epsilon$, rounding out to even periods. Apply SH and let $\epsilon$ decrease to zero. This works also if $C_\beta=0$. The sum is exactly $d_n-d_{2n}$. The same secants at fixed aspect give $d_n\le C\log(1+\beta)n^{-1-p}$.

Consequently the exact two-pin force, at **zero noise**, satisfies
$$
 \boxed{\quad
 \sum_{i=n,n+2,\ldots,2n-2}\limsup_{s\to\infty} w_i
            \le C\beta\sqrt{\log(1+\beta)}\, n^{-p/2} .
 \quad}                                                              \tag{6}
$$
This follows by Cauchy from (2) and the telescoping upper. In particular the spatial upper limits themselves are summable over all even periods. By (3) the mean over this block of the spatial limits of the integrated forces is $O(\log(1+\beta)n^{-2-p})$. The limit here is **after** integration. Neither (5) nor (6) asserts a pointwise second-derivative asymptotic. Massless decay is still allowed.

There is also a **finite** estimate with one common $s$ over a block. For even $n\ge 12$, use the left secant down to the even period at or just below $n/2$ and the finite cube bound of SH §4. This gives
$$
 \sum_{i=n,n+2,\ldots,2n-2}\frac{\kappa_i}{V}
    \le\frac{G_{n-2}-G_n}{V}
    \le\frac{C\log(1+\beta)}{n\,\min(s,n)^p},\qquad
 \sum_{i=n,n+2,\ldots,2n-2}w_i
    \le\frac{C\beta\sqrt{\log(1+\beta)}}{\min(s,n)^{p/2}}.             \tag{7}
$$
Here the first difference bounds the curvature sum by convexity and the last inequality uses (2) and Cauchy. No sum using a different side for each summand is implied.

The curvature is small in a different sense from the absolute log heat. There is an exact reconstruction
$$
      a_\beta(n)=\sum_{l\ge1}l\,\bar\kappa_{n+2l}.                    \tag{8}
$$
Indeed telescope twice using $a_\beta(k)\to0$ and $k d_k\to0$. An upper at one isolated curvature cannot be inserted for that entire tail. The [local spectral test](skew170i.md) instead uses individual two-row costs. No assumption of an exponential upper or of continuum matching enters (1)–(8).

Independent checks requested on the two bridge extensions, the determinant bound and the order of spatial and late limits.
