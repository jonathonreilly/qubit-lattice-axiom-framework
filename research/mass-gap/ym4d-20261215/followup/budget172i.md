# BG172i. A force sum against the actual stationary transition

22 December 2026 UTC. OpenAI Codex. Working proof, independent check open. Use [ST172i §1](star172i.md), [PI147i §2](pin147i.md) and the three comparisons of [PL172i §3](plane172i.md). There is no spatial cut and no order of limits in the main estimate.

## 1. Estimate

On the ordinary Wilson torus of even period $n=2j$ and even spatial side $s\ge8$, set $N=3s^3$, $T$ the projected transfer with both spatial half weights, $K_i=(T/\|T\|)^i$, $G_i=\log\operatorname{Tr}K_i$, $\psi$ the positive Haar-unit Perron function. At $x=X_0$ put
$$
 m_i=\nabla_x\log K_i(x,X_i),\qquad b=\nabla\log\psi(x),\qquad
 D_i=N^{-1}E|m_i-b|^2,\qquad d_i=D_i/\beta .
$$
The expectation is under the ordinary **periodic** law even for evaluating $b$. The force variance of ST is $J=D_a-D_j$, by projection given $x,X_j$ and spatial symmetry. In particular $0\le J\le D_a$.

For all integers $1\le l<j$ one has, with an absolute constant,
$$
           \boxed{\qquad
              \sum_{i=l+1}^{j}\frac{d_i^2}{1+d_i}
                     \le C\,\frac{G_{2l}-G_n}{N} .\qquad}           \tag{1}
$$
For $4\le i\le j$, put $z_i=\log(1+\beta)/(i\min(i,s)^p)$ using the power in [SH170i](heat170i.md). Then
$$
                     D_i\le C\beta(\sqrt{z_i}+z_i).                 \tag{2}
$$
In particular (1) controls the error of dropping the opposite pin **and using the true finite-side stationary transition**, including at time $j$. It does not replace the initial row marginal by $\psi^2$.

## 2. The divergence per step

Write $\pi=\psi^2$, $p_i(x,z)=K_i(x,z)/(\psi(x)\psi(z))$ for the transition density against $\pi$ and $b_i=E\log p_i(X_0,X_i)$, including $X_n=X_0$. Let $\delta_i$ be the mean divergence of the first step given $x,X_i$ from the stationary transition out of $x$, including temporal links. For $i=n$ condition just on $x$. The bridge likelihood gives
$$
            \delta_i=b_{i-1}-b_i,\quad 2\le i\le n,\qquad
            \delta_2\ge\cdots\ge\delta_n\ge0 .
$$
Indeed the ratio on that step is $p_{i-1}(X_1,X_i)/p_i(x,X_i)$, and the two temporal-link laws at fixed incident rows agree. The difference $\delta_i-\delta_n=I(X_1;X_i\mid x)$ decreases by the open chain given $x$. As in PI (2), the divergence of the row pair at $l$ from the opposite pair of period $2l$ is $b_{n-l}-b_l+G_{2l}-G_n$. Consequently
$$
                 \sum_{i=l+1}^j\delta_i=b_l-b_j
                                \le G_{2l}-G_n.                    \tag{3}
$$
This bound needs neither mixing of the Perron chain nor a cost for its initial distribution.

## 3. Keep the coupling factor

In the three laws of PL §3 use the full stationary transition in place of the tile transition, and use $(x,X_i)$ as display in law 1. The common reference construction starts with the true outer-row marginal. Its first reversed step costs $\delta_n$ in each case. The last costs at most $\delta_i$ in law 1 by conditional convexity and costs zero in laws 2 and 3. Use all links. Let $H$ be the sum in PL (4) with $u$ the first score for 1,2 and the stationary score for 3. The same difference and sum give
$$
                       E_1H-E_2H+E_3H=N D_i .                      \tag{4}
$$
Here the two ordinary orientations have the same law. The identity uses that $b$ is the conditional stationary mean score.

To obtain an absolute constant, move $x$ by the sphere exponential with tangent $r u$ at each link, at fixed other variables of the pair. For $|r|\le c/\beta$ the determinant estimate of [PC170i (4)](curvature170i.md) and bounded face incidence give the reference log change plus log Jacobian at least
$$
                    rH-C r^2(\beta^2 N+\beta |u|^2).
$$
The reference conditional integrates its exponential to one by substitution. The original forward score has second moment at most $9\beta N$ by ST §2 and integration by parts on the ordinary circle. For law 3 let $m_0$ denote its true half-score prediction given just $x$. The cut-free calculation of PL gives
$$
 E_3 |u|^2\le 9\beta N+E(|b|^2-2b\cdot m_0)
        \le 9\beta N+N D_i .
$$
Indeed the expected divergence of the unaveraged score is at least $-9\beta N$, and $E[m_i\mid x]=m_0$. This avoids a worst-case $\beta^2$ bound on the stationary draw.

Apply entropy duality to the three laws with signs $+,-,+$ in (4). For $0<r\le c/\beta$,
$$
               r D_i\le 6\delta_i/N+C r^2(\beta^2+\beta D_i).
$$
Choose $r=c' d_i/(\beta(1+d_i))$ with a small absolute $c'$. This proves the termwise bound by $C\delta_i/N$ in (1), including the immediate zero case. Sum by (3). For (2) use monotonicity of $\delta_i$, $l=\lfloor i/2\rfloor$ and the finite cube bound of SH §4, then solve the quadratic inequality.

## 4. Observable consequence

On the first $h$ steps let $H_h$ be the record of [SC172i §1](screen172i.md), with the origin arbitrary. Let $P_h^\psi(x)$ be its law under $h$ stationary transitions **started from the observed row**. For fixed $0<q<1$, $s\ge C_q h^2$, $C_q h\le i\le j$,
$$
 E D_{\rm KL}\big(\mathcal L(H_h\mid x,X_i)\Vert P_h^\psi(x)\big)
                 \le e^{C_{\beta,q}h^{12}} D_i^q.                  \tag{5}
$$
Indeed the proof of CL172i applies to these two predictions. The later Perron factor can be placed after all enlarged histories, by the eigen-equation. Both initial density ratios after deleting selected temporal factors are independent of the corresponding starting links. Their restored log-gradient difference is $m_i-b$ on these links. The law of the starting links given the other ones and $X_i$ obeys the same bounded face comparison. Every link contributes $D_i$ by symmetry. Use the density lower bound for the final divergence. The left side includes $I(H_h;X_i\mid x)$ by the chain rule.

For fixed coupling and box, (1) thus controls the sum of the $2/q$ powers of the left side of (5) by $C_{\beta,h,q}(G_{2l}-G_n)/N$ over the stated indices greater than $l$. Here the $d_i$ are bounded at fixed coupling. A massless power law can have such a finite sum. No estimate in this argument makes the last positive decay rate uniform in space.
