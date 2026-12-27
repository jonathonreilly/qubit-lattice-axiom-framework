# VT226b. One row multiplier for all incoming states

27 December 2026 UTC. Same-family working proof on the stationary Wilson cylinders of [VT226](tower226.md), using the exact bond formulas and disjoint insertions of [SA219p (5)–(6)](skew219p.md). This sharpens the use of the killed cells in VT226. It concerns actual multiplication in stationary row coordinates. The selfadjoint operator in [BT226](bond226.md) uses a different realization of the bond average.

## 1. Statement

Keep VT226 §§1–2 in full. In particular $P$ is the positive physical transfer in stationary coordinates with the true Perron divisor, $\mathcal S$ is the chosen invariant sector, $H$ is a fixed real even exact time-bond mark bounded by one and respecting the chosen spatial symmetries, $Z_j$ its spatial mean on the bond starting at $j$, and $X_j=f_s(Y_j)=\mathbb E[Z_j\mid Y_j]$. All unweighted expectations are in the original stationary law, including the definition of $f_s$. Write
$$
  \mathcal E(v)=\langle v,(I-P)v\rangle,\qquad
  r=\operatorname{rank}_{\mathcal S}\mathbf1_{[0,E]}(-\log P),
  \qquad L=\sqrt{VE}/r,\quad 0<E\le1,\quad V=s^3 .
$$
Choose $0<d\le2$. Use **exactly the same** real $1$-Lipschitz $g$ from VT226 §2, with $g(0)=0$ and $|g(x)-x|\le d/4$. For the multiplication operator $M v=g(f_s)v$ on $\mathcal S$, simultaneously for every vector,
$$
  \boxed{\quad \mathcal E(Mv)
  \le C_H\big(\mathcal E(v)+V^{-1}e^{-c_H dL}\|v\|^2\big).\quad}      \tag{1}
$$
Thus a single choice independent of $v$ works on all spectral subspaces, including directions of arbitrarily small stationary support. The constants can depend on the mark and fixed cutoff. The functions of the row use the stationary prediction, even when the initial row density is changed.

For $\|v\|=1$ let $\mathbb P_v$ weight the stationary path by $|v(Y_0)|^2$. Write $q=\mathcal E(v)$, with no upper bound on the density. For every integer $B\ge1$,
$$
 \mathbb P_v\!\left(\max_{|j|\le B}|X_j-X_0|>d\right)
      \le {C_H B\over d^2}\left(q+V^{-1}e^{-c_H dL}\right).          \tag{2}
$$
In particular for $L\to\infty$, $B\ge V$, $\log(B/V)=o(L)$ and $Bq\to0$, every such coordinate remains stable in probability. The estimates are uniform over the incoming states at their indicated form cost. One may shift the time origin and its density together. For a normalized incoming vector obtained after any earlier wait the form cost does not increase, since weighting its spectral measure by $z^{2t}$ for $P$ at $t\ge0$ can only lower the mean of $1-z$.

## 2. Moving the endpoint weights

Write $a_j=|v(Y_j)|$ and $\mathcal E(|v|)\le q$ by contraction of absolute value in the pair difference formula. Then
$$
 \mathbb E (a_j-a_i)^2\le 2|j-i|q,\qquad
 \mathbb E\max_{0\le j\le T}|a_j-a_0|^2\le C Tq.                   \tag{3}
$$
The second estimate is the forward and backward martingale argument at the end of VT226 §2 applied to $|v|$ without any cell approximation. It holds by second norms alone.

For $b\le i<k$ and $e\ge k+1$, there is a uniform estimate
$$
 \mathbb E\, a_b a_e \exp[t(Z_i-Z_k)]
       \le \exp\{C_H t^2(k-i)/V\}\quad(t\in\mathbb R).              \tag{4}
$$
Here the weights are **exterior** to every two-step insertion. To verify it, telescope over the $k-i$ differences of consecutive bonds. Each is the mean of the translates of the skew difference of SA219p (6), since the mark is even. Color the time positions by parity and spatial positions by a bounded coloring of enlarged support conflicts. In one color each occupied two-step interval is disjoint in bond interiors from the others, and at equal times the active operators have disjoint enlarged supports. At small coefficients $u$ the bounded raw differences $J$ satisfy $e^{uJ}\le (1+uJ)e^{C_H u^2}$ with positive linear factors. On one interval their product inserts the product of $I+u(R-R^*)$ between the two full normalized transfers, with the local $R$ of SA219p (5). Each factor costs at most $e^{C_Hu^2}$ in operator norm. Empty transfers have norm one. The exterior vectors are $|v|$ in stationary coordinates, hence unit vectors after Perron conjugation as well. Larger coefficients are bounded directly by $e^{C_Hu^2}$ using the bounded differences. This bounds the weighted integral of one color. Apply Hölder over colors in the finite positive measure $a_ba_e\,d\mathbb P$, with coefficients multiplied by the number of colors. The sum of squared original coefficients is $t^2(k-i)/V$. The measure has mass at most one by Cauchy. These steps prove (4) without an inverse probability factor.

Chernoff in (4) gives Gaussian tails. In particular for fixed endpoints $-1,T+1$,
$$
 \mathbb E\!\left[a_{-1}a_{T+1}\,
       \mathbf1_{\{\max_{0\le j\le T}|Z_j-Z_0|\ge h\}}\right]
         \le C_H e^{-c_H Vh^2/T}.                                  \tag{5}
$$
For example, take the least dyadic length $N\ge T$, clamp every dyadic endpoint to $T$, and use the bound on increments of length at most $N2^{-k}$ at level $k$. The budgets $c h\sqrt{k+1}\,2^{-k/2}$ sum to at most $h/2$ with $c>0$ small. The union cost is bounded by $\sum_{k\ge0}2^{k+1}e^{-c_H(k+1)Vh^2/T}$, sufficient at large $Vh^2/T$. Otherwise use the mass bound. Every integer time has a chain of increments with at most one at each level. Clamping keeps the exterior weights fixed.

Use $a^2\le C(bc+(a-b)^2+(a-c)^2)$ for $a,b,c\ge0$ (either both are at least $a/2$ or a squared error suffices). Applying it to $a_0,a_{-1},a_{T+1}$ and using (3) changes (5) to the same estimate under $\mathbb P_v$ with extra cost $C Tq$.

## 3. Passing to the single row

Using the supremum of the exponential when moving an interior weight would introduce a coefficient growing with the tilt in the $O(q)$ error. Use truncated squares. For $h>0$ put $\psi_h(z)=(|z|-h/2)_+^2$. Then
$$
 \mathbb E\!\left[a_j^2 |X_j-Z_j|^2
                 \mathbf1_{\{|X_j-Z_j|\ge h\}}\right]
      \le C_H\left(V^{-1}e^{-c_H Vh^2}+q\right).                   \tag{6}
$$
Indeed, given $Y_j$ and the outgoing bond, the previous bond has conditional mean mark $X_j$ by conditional independence, stationarity and reflection of the even mark. Thus the left side is at most $4\mathbb E a_j^2\psi_h(Z_{j-1}-Z_j)$ by convexity. Replace $a_j^2$ by the product and squared errors above with exterior indices $j-1,j+1$. The errors cost $Cq$ by (3) since the truncated square is bounded by four. For the product use the integral of the Gaussian tail from (4), giving $C_H V^{-1}e^{-c_H Vh^2}$. The reversed estimate holds with $Z_{j-1}$ in place of $Z_j$.

For $\Delta=X_1-X_0$ this gives
$$
  \mathbb E_v|\Delta|^2\mathbf1_{\{|\Delta|\ge h\}}
      \le C_H\left(V^{-1}e^{-c_H Vh^2}+q\right).                   \tag{7}
$$
Split through $Z_0$ and keep the larger difference with magnitude at least $h/2$. For $X_1-Z_0$ change $a_0^2$ to at most $2a_1^2+2(a_0-a_1)^2$ and apply the reversed estimate. The bound on the entire second moment follows by $h\downarrow0$.

For $T\ge1$ and $0<h\le1$, the maximal row estimate is
$$
 \mathbb P_v\!\left(\max_{0\le j\le T}|X_j-X_0|\ge h\right)
 \le C_H\left(e^{-c_H Vh^2/T}+{Tq\over h^2}\right).                \tag{8}
$$
Use (5) with its endpoint adjustment and threshold $h/3$. For the event that any $|X_j-Z_j|\ge h/3$, take the first such index $j$ and bound $a_0^2$ on it by $2a_j^2+2\max_{k\le T}|a_k-a_0|^2$ with $k\ge0$. Pay the maximum **once** by (3), and sum (6) divided by $(h/3)^2$ over $0\le j\le T$. The resulting $C_H T(Vh^2)^{-1}e^{-c_H Vh^2}$ is absorbed for $Vh^2/T\ge1$, and the probability bound is trivial otherwise. This accounts for the loss $h^{-2}$ on the $Tq$ term.

## 4. Using the same killed cells for every vector

Put $h=d/(72r)$ and use $G,I_i,J_i,D_i$ of VT226 §2. In particular $G$ depends on the killed operator norms on $\mathcal S$, independently of $v$. Let $\pi_v$ be the law of $X_0$ under $\mathbb P_v$. For a bad initial cell bound the survival probability with initial weight $a_0^2$ by the product weight $2a_0a_T$ and the error $(a_0-a_T)^2$. The sum of errors over all bad cells is at most $2Tq$ because the starting cells are disjoint. The contribution with $a_0a_T$ on cell $i$ is
$$
 \langle \mathbf1_{I_i}(f_s)|v|,(D_i P D_i)^T\mathbf1_{J_i}(f_s)|v|\rangle
       \le e^{-ET/4}\sqrt{\pi_v(I_i)\pi_v(J_i)}.
$$
All vectors here belong to $\mathcal S$, which is essential for the killed norm. Summing and using (8) for paths leaving the three cells gives
$$
  \pi_v(G^c)\le C_H\left(e^{-ET/4}+e^{-c_H Vh^2/T}+Tq/h^2\right).
                                                                    \tag{9}
$$
Write $D=h\sqrt{VE}=dL/72$. For $D\ge1$ use $T=\lceil h\sqrt{V/E}\rceil$ so $ET\ge D$, $Vh^2/T\ge D/2$, and
$$
            \pi_v(G^c)\le C_H(e^{-c_HD}+Tq/h^2),
       \qquad {DT\over Vh^2}\le2.                                  \tag{10}
$$

The function $g$ from VT226 §2 is constant across the middle cell and both neighbors of every good cell. It is $1$-Lipschitz elsewhere. In particular
$$
 \mathbb E_v |g(X_1)-g(X_0)|^2
 \le {D\over V}\pi_v(G^c)
       +\mathbb E_v |\Delta|^2\mathbf1_{\{|\Delta|\ge\sqrt{D/V}\}}
       \qquad(D\ge1).
$$
Indeed $D\le Vh^2$ since $Vh^2=D^2/E$. By (7) and (10) the right hand side is at most $C_H(q+V^{-1}e^{-c_H D})$, decreasing the exponent constant to absorb a factor $D$. In particular the factor $h^{-2}$ in (9) has canceled. When $D<1$, the entire second moment in (7) suffices. Finally $|g(X_j)|\le1$ and
$$
 |g(X_1)v(Y_1)-g(X_0)v(Y_0)|^2
 \le 2|v(Y_1)-v(Y_0)|^2+2 a_0^2|g(X_1)-g(X_0)|^2.
$$
Take the unweighted expectation and apply the pair formula. This proves (1) by homogeneity. The same reasoning works for a bounded Lipschitz function of $g(f_s)$ with its own sup and Lipschitz constants.

For (2), pointwise
$$
 a_0|g(X_j)-g(X_0)|
 \le |(Mv)(Y_j)-(Mv)(Y_0)|+|v(Y_j)-v(Y_0)|.
$$
Use the unweighted reversible maximal estimate of (3) for $Mv$ and $v$, applying it to both time halves and both real components when needed. Then (1) bounds the expected squared maximum on the left by $C_H B(q+V^{-1}e^{-c_H dL})$. A change of $X$ beyond $d$ gives a change of $g(X)$ beyond $3d/4$. This proves the weighted assertion.

## 5. Spectral consequences and limits

For $0\le q\le1$, $0<\delta\le1$ let $Q_q=\mathbf1_{[0,q]}(I-P)$ on $\mathcal S$, and let $M_0$ denote multiplication by $f_s$. Then
$$
 \|(I-Q_\delta)M_0 Q_q\|
 \le d/4+C_H\left({q+V^{-1}e^{-c_H dL}\over\delta}\right)^{1/2}.    \tag{11}
$$
This follows from (1) and $\|M_0-M\|\le d/4$. The same bound with added $C_H\sqrt q$ holds for the operator $A$ in BT226 §1 after Perron conjugation. Indeed $(APv)(Y_0)=\mathbb E[Z_0v(Y_1)\mid Y_0]$ by the bond insertion with unchanged divisor. Therefore $\|(AP-M_0)v\|\le\sqrt{2\mathcal E(v)}$ by conditional Jensen. On $\operatorname{ran}Q_q$ we have $\|A(I-P)v\|\le \|A\|q\|v\|$ and $\|A\|$ is bounded for a fixed exact mark by SA219p (5).

There is a direct simultaneous consequence for several readings, which commute as row multipliers. Fix a finite list $H_i$ at one cutoff. Suppose $L_s\to\infty$ and $\delta_s\in(0,1)$ with $\log^+(1/(V\delta_s))=o(L_s)$. For any $q_s=o(\delta_s)$ and any continuous function $F$ on the cube of their values,
$$
 \lim_s\|(I-Q_{\delta_s})F(M_{0,1},\ldots,M_{0,k})Q_{q_s}\|=0.       \tag{12}
$$
For each monomial first take the product of the separate approximants $M_i$ at fixed $d$. They are contractions. Successive use of (1) bounds the energy of that product on every incoming unit vector by $C(q_s+V^{-1}e^{-c dL_s})$ for each fixed word. Its operator error against the original product is at most the degree times $d/4$ by telescoping. Use spectral projection, send $s$ to infinity, then $d$ to zero. Linear combination and uniform polynomial approximation finish (12). This argument makes no assumption of a uniform bound on the number of incoming directions or a minimum observable overlap.

For controls, a fixed input with large form cost makes (2) uninformative at late times. The $q$ term cannot in general be dropped even for a constant multiplier. For the coordinate $f_s\equiv1$ from the constant exact mark, $\|M-I\|\le d/4$. A unit vector in the sector with transfer ratio $\le1/2$ gives $\mathcal E(Mv)\ge(1-d/4)^2/2$ by projection on that vector. Such vectors exist by compactness on the infinite-dimensional sector (for example, powers of a nonconstant spatially averaged plaquette after scalar averaging are linearly independent). At $q=0$ the moving and static controls of VT226 §5 distinguish the rank and splitting tests under the chain assumptions. Small fixed overlaps present no exception to (11)–(12). A finite [comparison](tower226b.py) tests weight changes, the killed survival identity, and the necessity of a form term. The estimates do not produce either scalar rank control or a nontrivial continuum match. They imply no unconditional gap or new vacuum simplicity assertion. Primary comparisons are recorded in VT226 §6.

## 6. A common spectral projection for the row algebra

Two further consequences follow with no choice of probe-dependent event. At any width $0<h\le1$ with $h\sqrt{VE}\ge1$, (9)–(10) put all but
$$
 C_H\left(e^{-c_H h\sqrt{VE}}+q\sqrt{V/E}/h\right)
$$
of every incoming squared density on the same at most $6r$ cells of width $h$. The proof of (9) did not use the relation between $h$ and $d$.

If $r=o((VE)^{1/4})$ then $L/r\to\infty$. There are at most $r$ spectral values of $I-P$ from $V^{-1}\exp(-\sqrt{rL})$ to $V^{-1}$, since $VE\to\infty$. Thus there is an empty interval of logarithmic length at least $\sqrt{rL}/(r+1)$. Take $q_s<\delta_s$ strictly inside it separated by half that length in log. Then $Q_{q_s}=Q_{\delta_s}$, $q_s=o(\delta_s)$ and $\log^+(1/(V\delta_s))=o(L)$. Apply (12) to $F$ and its conjugate. The same spectral projection asymptotically commutes in operator norm with every fixed continuous function of any fixed finite list of the actual row multipliers. It need not have rank one. The two-well example of VT226 shows why a test on the surviving projection is still needed.
