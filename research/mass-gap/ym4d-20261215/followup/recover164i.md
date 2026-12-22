# NR164i. Simultaneous surface recovery and the squared law at a last crossing

22 December 2026 UTC. OpenAI Codex. Working proof on [MA57 §§1–2](match57.md), [MA60 §1](match60.md) and [EF164i](faces164i.md) with its axial, scale and whole-row inputs. Checks open. The last crossing is assumed to exist and grow. This note addresses the actual near-maximizers of [CR60 (2)](critic60.md), including signed ones. The tilt here has only one endpoint squared.

## 1. Every thin outer surface at once

Let $X_0$ denote the full right record of width $Am$ in MA60, and $S_j$ the tangential links of the concentric cube enlarged by $j$ on each side, now using its tangential surface also at $j=0$. For a centered invariant real raw unit $f=f(X_0)$ put
$$
        \Delta=|\langle f,K_m f\rangle-q|,\qquad
        f_j=E_\mu[f\mid S_j],\qquad
        e_J=\Delta+(J+1)/m .
$$
Here $K_m$ is the full artificial transition across the gap $m$, and $q>0$ is fixed. Uniformly for $0\le J\le m/4$,
$$
       \boxed{\quad E_\mu\max_{0\le j\le J}|f-f_j|^2
                                  \le C_q e_J .\quad}              \tag{1}
$$
In particular one can erase the **entire** record by ordinary conditional resampling inside $S_J$, leaving its boundary fixed, with mean squared change in a near-maximizer of order at most $e_J$. This prices the discarded part. The replacement depends on a surrounding surface that can carry the original label.

To prove it work on the enlarged record and its reflection with gap $m-2J$. Let $\mathcal K$ be its uncentered reflected transition. On the centered invariant space it is positive, of norm at most
$$
        u_J=q^{(m-2J)/t_J},\qquad
        t_J=m+\max(1,\lceil 2J/A\rceil).
$$
Indeed the record fits width $At_J$ and $t_J$ is strictly after the last crossing. Interpolate spectrally from the raw upper one as in MA60 (7). Hence $0\le u_J-q\le C_q(J+1)/m$. Embedding the original reading on the enlarged record does not change its pairing. The range of $\mathcal K$ consists of functions of $S_J$ by the finite Gibbs filling, so
$$
        q-\Delta\le\langle f,\mathcal K f\rangle
                         \le u_J\|f_J\|_2^2,\qquad
        \|\mathcal K f-q f\|_2\le C_q\sqrt{e_J}.                      \tag{2}
$$
For the last inequality use $(u_J-z)^2\le u_J(u_J-z)$ on its centered spectrum and then add $u_J-q$. For the first use self-adjointness and projection onto surface readings. Thus $E|f-f_J|^2\le C_q e_J$. For the maximum, condition $f$ on the decreasing full exteriors from $S_j$ outward including the tangential links. These predictions are exactly $f_j$. Take the martingale with terminal variable $f-f_J$ in reverse order, appending the full field at the end. Its earlier values are $f_j-f_J$. Doob's second-norm inequality and the triangle inequality prove (1). The resampling cost is $2E|f-f_J|^2$ by taking two independent fillings given the exterior.

For a centered normalized indicator of an event $A_0$ of probability $p\in(0,1)$ this has a relative-error interpretation. Classify by whether $\mu(A_0\mid S_j)>1/2$. The probability of **any** error over the entire list is at most $4 C_q p(1-p)e_J$ by (1). This implication is only for near-maximizing indicators. A general rare near-maximizer need not be an indicator.

## 2. Joint tests of the squared law at the endpoint

Write $P=f^2\mu$, a probability law on the whole field. Take $J=o(m)$, $\Delta=o(1)$. Use the family of disjoint enlarged cubes of [HD164i §1](holes164i.md), now **inside the record enlarged by $J$**, with complete inner arrays $X=(X_i)_i$ and outer pins $Y_i$. Every enlarged cube must lie in a strip of width at most $a$ from some face of that enlarged record as in EF. Let $L=\sum_i(r_i/R_i)^{8-\epsilon}$, $\nu=\bigotimes_i\mu_{X_i}$ and let $V$ be any observation of the entire exterior of these cubes including the $Y_i$. Then for some fixed $\kappa>0$,
$$
 \boxed{\quad
       \|P_{X,V}-\nu\otimes P_V\|_{\rm TV}
          \le C\left(\sqrt{e_J}+
                      (L+(a+1)/m)^\kappa\right).
 \quad}                                                           \tag{3}
$$
One may use the true ordinary joint $\mu_X$ instead of $\nu$ by HD (1) for the ordinary law and Pinsker. This includes a **joint** test with all the distant data, even a classifier of a proposed rare signal on the outer surface. Here $f$ is unrestricted on the original record. Small projection of $f$ onto $X$ alone as in EF (1) would not establish (3) for $f^2$.

First the total variation distance from $P$ to $P'=f_J^2\mu/\|f_J\|_2^2$ on the full field is $\le C_q\sqrt{e_J}$ by (1), Cauchy and normalization. This already proves closeness to the true Wilson conditional in the **entire** enlarged cube given its full exterior, in mean total variation under the $P$ exterior, since $P'$ has that conditional. More explicitly replace $P'$'s exterior marginal by $P$'s, costing at most the same distance again.

The conditional on $X$ given the full exterior of the disjoint enlargements under $P'$ is the product $P_Y$ of ordinary fillings restricted to the $X_i$, since $S_J$ belongs to that exterior. What remains is to control the pins under this squared law. Write $B$ for the union of the eight failure events $E_s$ of EF §2, on which some sum of squared Hellinger distances exceeds $\sqrt L$. This is measurable on the enlarged record. By (2) and EF (3),
$$
 \begin{split}
 q P(B)&\le E_\mu[|f(X_0) f(X_0^{\rm refl})|1_B]+C_q\sqrt{e_J}\\
       &\le C\left((L+(a+1)/m)^{\kappa_1}+\sqrt{e_J}\right).
 \end{split}                                                       \tag{4}
$$
In the first line use $\mathcal K f$ on the enlarged record and Cauchy on its error. In the second, EF (3)'s proof uses only the raw norm and the strip support of $|f|1_{E_s}$. It applies to the whole reading unchanged. The time gap to the opposite enlarged record is at least $m/2$. This is why the spectral estimate was needed on the enlarged space. On the complement one has $H^2(P_Y,\nu)\le8\sqrt L$ by multiplication of affinities. Integrate total variation under $P'$, using $P'(B)\le P(B)+C_q\sqrt{e_J}$ and $\mathrm{TV}\le H$ off $B$. Replace both the joint and the exterior marginal by those under $P$ and restrict to $V$. This proves (3) with $\kappa\le\min(\kappa_1,1/4)$.

For disks centered on the original record surface choose $J$ at least their largest enlarged radius and $a=2J+2$, so (3) can be used on every side simultaneously. In particular every small collection of the type in EF §4 has its ordinary marginal asymptotically under the **squared** near-maximizer, even jointly with the exterior in the precise product comparison (3).

## 3. A limitation with exact predictions

Here is a finite control outside Wilson. Take a uniform label in $\mathbb Z/M\mathbb Z$. On each of arbitrarily many successive surfaces independently given the label, choose $n$ entries uniformly subject to their sum being the label. At the central transition keep the label with probability $q$, else redraw uniformly, then generate the reflected chain outward by the same rule. Each surface alone consists of ordinary independent uniform entries, and determines the label exactly. On the endpoints the centered norm is $q$, attained by the centered normalized indicator of label zero, of probability $1/M$. Every prediction on the same side is exact. Under its squared tilt, any collection of selected entries is still uniform independent of all revealed distant data provided at least one additional unrevealed entry per affected surface remains in the buffer. Indeed for any fixed label and values of the other entries that last coordinate has exactly one completion. More hidden entries only multiply this count by the same power of $M$. Yet the shrinking-event returns tend to $q^j$ at each fixed lag as $M\to\infty$.

This example uses hard constraints and no four-dimensional Wilson filling, axial spectrum or smoothness. It tests an inference from recovery and separated product estimates alone. In the Wilson problem, the missing comparison must see information in the intervening layers or limit the precision of the dense recovery in (1). The physical CR60 test and the existence of a last crossing remain open.
