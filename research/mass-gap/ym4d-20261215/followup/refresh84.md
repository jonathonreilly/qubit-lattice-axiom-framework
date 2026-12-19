# RF84. Linear mean square stability at a noisy Wilson row

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof. Independent review open. Use [TL84](tiles84.md) and the two-step divergence of [VA67](variance67.md) on the **unrestricted** Wilson circle, at any fixed $\beta>0$. All constants below can be absolute for $\beta\ge1$ in the scaled time and frames.

## 1. A direct substitution bound

Fix $Z$ and any starting links outside a nonempty set $S$ of $n$ links. Take the true conditional law on the rest. Write $U$ for $X$ with just $S$ displayed by independent heat of generator $\Delta/\beta$ at time $0\le t\le1$. Denote the two **whole** arcs between $X$ and $Z$, excluding the two end rows and reflecting the second arc, by $A,C$. Write $\ell_A$ for the part of its log weight depending on $X$ as in [AR83](area83.md), and $a=D_S\ell_A,\ c=D_S\ell_C$. In particular the clean opposite-pin function is $m_S(x,Z)=D_S\log T^B(x,Z)$.

With all expectations and information conditional on the fixed data,
$$
 \boxed{\quad E|m_S(X,Z)-m_S(U,Z)|^2\le C_\beta n t,\qquad
                    I(A;C\mid U,Z)\le C_\beta n t^2 .\quad}         \tag{1}
$$
The second evaluation in the square simply inserts the perturbed links in the **clean** function. All other pins, including $Y$ and $W$ in the two arcs, are integrated in these estimates. There is no radius, period or complexity cost. This also bounds the mean square error of predicting $m_S(X,Z)$ from this display with any additional data, on averaging over those data.

## 2. The price for moving the common row

Write $Q$ for the original law on the free starting variables and the two arcs, $Q_t$ for its image after heating the free variables alone. At fixed arcs the initial density on the free variables is $q\propto\exp(\ell_A+\ell_C)$. Put $\mathcal L=\sum_{i\in S}\Delta_i/\beta$, $v=D_S\log q=a+c$, $q_h=H_h^S q$. We claim
$$
        D_{\rm KL}(Q_t\Vert Q)\le C(1+1/\beta)nt^2 .               \tag{2}
$$
The fine conditioning on both arcs is useful here. By bounded incidence,
$$
 \|\mathcal L^2\log q\|_\infty\le C n/\beta,\qquad
  E_q |v(X)-v(X(h))|^2\le C n h .
$$
For the first estimate each incident face is multiplied by $-3$ times its number of free links at each unscaled Laplacian application. For the second, each component in invariant frames is a sum of boundedly many products with coefficients of size $O(\sqrt\beta)$. A changed factor has mean squared chordal displacement $2(1-e^{-3h/\beta})\le6h/\beta$. Telescope in each product and sum.

Let $\mathcal J(h)=\int q_h|D_S\log q_h|^2$. Invariant derivatives commute with heat, so the displayed score is the posterior mean of $v(X)$. Consequently $0\le\mathcal J(0)-\mathcal J(h)\le Cnh$ by testing with $v(X(h))$. Integrating the entropy derivative and using $-\int q\mathcal L\log q=\mathcal J(0)$ gives
$$
 \begin{split}
 D_{\rm KL}(q_t\Vert q)
   &=-\int_0^t \mathcal J(h)\,dh-\int q(H_t^S-I)\log q\\
   &\le \int_0^t [\mathcal J(0)-\mathcal J(h)]\,dh+C n t^2/\beta .
 \end{split}
$$
The remainder uses the twice-integrated heat equation and sup norm contraction. Average over the unchanged arc marginal. This proves (2). Since $Q$ has conditionally independent arcs given its starting row, the conditional mutual information in (1) is one nonnegative term of (2) by the chain rule.

## 3. Refresh both sides separately

Under $Q_t$, optionally replace each arc by an independent fresh draw from its **original** conditional law at the displayed row and $Z$. Write $Q_{ij}$ for the four laws, with $1$ meaning refreshed and $Q_{00}=Q_t$. Either replacement preserves $Q$, so by data processing every divergence to $Q$ is bounded by (2).

At the current starting row put
$$
       H=\operatorname{div}_{D_S}a+|a|^2+a\cdot c .
$$
Under $Q$ we have $\log E_Q e^{u H}\le C_\beta n u^2$ for both signs and $|u|\le c_\beta$. For $\beta\ge1$ this is exactly [VA67 (3)](variance67.md), where holding whole arcs off the row gives the same two incident steps. For fixed smaller coupling, flow along $a/\sqrt\beta$ at fixed arcs. The log density change plus log Haar Jacobian has derivative $H$ along the flow and second derivative bounded by $C_\beta n$ by bounded incidence as in TL84 §3. Its exponential has mean one. This proves the stated bound also in that case. Entropy duality with $|u|=c_\beta t$ gives $|E_{Q_{ij}}H|\le C_\beta n t$.

Take the alternating sum. All terms using only one arc cancel, and fresh draws have mean score $m_S(U,Z)$. Thus
$$
 \begin{split}
 \sum_{i,j=0}^1(-1)^{i+j} E_{Q_{ij}}H
 &=E_{Q_t}\big[(a(U,A)-m_S(U,Z))\cdot(c(U,C)-m_S(U,Z))\big]\\
 &=E\left|E[a(U,A)\mid X,U,Z]-m_S(U,Z)\right|^2 .
 \end{split}
$$
The last equality uses independence and identical distributions **at the original row** even given its independent heat realization. Replace $a(U,A)$ there by $a(X,A)$ with squared error at most $C n t$ by the local chord argument in §2 and conditional contraction. Its conditional mean is $m_S(X,Z)$. The squared triangle bound proves (1). This would fail as a proof for $m_Y$ since at fixed $X,Y,Z$ the opposite arc still has mean $m$.

## 4. A density consequence

For the entire starting row and fixed $Z$, let $\nu$ be its original density, proportional to $T^B(\cdot,Z)^2$. The score of $H_t\nu$ evaluated at $U$ is $2E[m(X,Z)\mid U,Z]$. Therefore (1) bounds both the loss of Fisher information under heat and the relative Fisher information to $\nu$ by $C_\beta Nt$. Indeed their sum equals $4E|m(X,Z)-m(U,Z)|^2$ by orthogonality. This control is uniform down to $t=0$ and uses no comparison of the whole density with Haar.
