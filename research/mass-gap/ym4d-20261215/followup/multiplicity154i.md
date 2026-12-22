# MC154i. Multiplicity of the incoming space in the neutral band count

22 December 2026 UTC. OpenAI Codex. Working proof on [AM154i](amplitude154i.md) and the one-box estimates of [TB153i](bands153i.md). This uses the ordinary Wilson transfer, with no assumed gap or field identification.

## 1. Result

Keep TB (1) and the notation of AM, with $H=\lfloor w/8\rfloor$. Thus $w$ is dyadic, $s\ge4(J+4w)$, $w,\beta\to\infty$, $w^4\log^2\beta=o(\beta)$, $r=J/(\beta w^2)\to0$, $rw/\log\beta\to\infty$, $N\le\beta^M$ separated boxes for fixed $M$. On the neutral space (gauge and flat center invariant) set
$$
        d(x)=\operatorname{rank}\mathbf1_{[0,x]}(E),\qquad
        x\ge0,\qquad (H+1)x=o(r).
$$
Allow **all** these incoming levels including the vacuum. For each nonzero label $\alpha\in\{0,\ldots,l_*\}^N$ with fixed $l_*\ge1$, put $f_\alpha=\prod_j\chi_{\alpha_j}(W_j)$, $\Lambda_\alpha=\sum_j\alpha_j(\alpha_j+2)$ and $k=\#\{j:\alpha_j\ne0\}$. There are $\eta\downarrow0$ and $a\downarrow0$ along the sequence, independent of the label and incoming vector, such that with $I_\alpha=[1-\eta,1+\eta]r\Lambda_\alpha$,
$$
 \|\mathbf1_{I_\alpha}(E)f_\alpha v\|_2^2\ge1-a
             \qquad(v\in L_x,\ \|v\|_2=1).                            \tag{1}
$$
For each single label the map is consequently injective even after projection. For **any** collection $\mathcal A$ of distinct nonzero labels,
$$
 \operatorname{rank}\mathbf1_{\cup_{\alpha\in\mathcal A} I_\alpha}(E)
              \ge(1-o(1))\,d(x)\,|\mathcal A|.                       \tag{2}
$$
In particular the count in a shrinking relative band at $3kr$ is at least $(1-o(1))d(x)\binom Nk$ simultaneously through $k=N$. On the neutral space at all $B\ge1$,
$$
 \frac{\operatorname{Tr}(\mathbf1_{(x,\infty)}(E)P^B)}{d(x)}
 \ge(1-o(1))\left[\left(\sum_{l=0}^{l_*}e^{-B(1+\eta)r l(l+2)}
                                         \right)^N-1\right].          \tag{3}
$$
No tail estimate on $d(x)$ is assumed. At inverse spacing $J$ one may take $x=D/J$ for **any fixed** $D>0$, since $Jr/H=(rH)^2\beta w^2/H^3\to\infty$. The bands counted here go to infinite energy in those units.

## 2. Transport the inverse feature

Use the real polynomial $g=\prod_j g_j$ of TB §3 with the truncation order fixed sufficiently high. Work with real inputs first. On a temporal-gauge crossing let $\mathcal K_g$ denote the derivative sum in TB (6), **including order zero**. For $v\in L_x$ of norm one, put $u=P^{-1}v$. Then
$$
       \int e^E\,d\sigma_{gv}
          \le \mathbb E\left[u(X_0)u(X_1)
                                  \mathcal K_g(X_0,X_1)\right].         \tag{4}
$$
Indeed insert $u$ at the differentiated end of the exponential feature in TB (6). In detail let $\psi(X)$ have components $e^{-\beta n_s/2}\sqrt{\beta^j/j!}\,X^{\otimes j}$ for the array of quaternions on $n_s$ links. Let $d\tau(X)$ be probability Haar times the Perron vector times the spatial half weight divided by the square root of the Perron value. Pair
$\int u(X) g(\partial_X/\beta)\psi(X)\,d\tau(X)$
with $\int b(Y)\psi(Y)\,d\tau(Y)$.
The inner product is $\langle Pu,g b\rangle_\mu=\langle gv,b\rangle_\mu$ for real invariant $b$ since the derivatives insert $g(Y)$ in the crossing. The second squared norm is $\langle b,P b\rangle_\mu$. The first squared norm is the right side of (4), by differentiating at both ends. All derivatives act on features only and converge in feature norm at these finite cutoffs. Taking the dual supremum proves (4). Using $v$ in place of $u$ here would insert $gPv$.

The joint differentiations in $\mathcal K_g$ are invariant under a common vertex gauge change on both rows, by orthogonality of left and right multiplication in the ambient real coordinates and polynomial gauge invariance. Thus use temporal gauge on this one crossing, or the full interval with identity transformation at zero. Restoring the other time links, the exact right side of (4) equals
$$
 \mathbb E\left[V(X_{-H}) V(X_{H+1})\,\mathcal K_g(X_0,X_1)\right],
                \qquad V=P^{-(H+1)}v .                              \tag{5}
$$
Indeed conditional on the crossing the two additional paths are independent and both endpoint predictions are $u$. They are invariant functions of the rows. The price in the product of endpoint norms is $\|V\|^2\le e^{2(H+1)x}=e^{o(r)}$.

## 3. Exceptional boxes in the two-row calculation

Use exactly the basic conditioning $\mathcal E$ of TB §2, without the additional relative records. Denote its face maximum per box by $Q_j$ and $Z_j=\mathbb E[\exp(a_0 Q_j)\mid\mathcal E]$ for sufficiently small fixed $a_0$. For arbitrary unit endpoint functions $b,c$ on $-H,H+1$ and any set $I$,
$$
 \mathbb E\left[|b c|\prod_{j\in I}Z_j^2\right]\le \beta^{C |I|}.     \tag{6}
$$
Conditional Jensen and conditional independence turn the product into an upper by the conditional exponential of $2a_0\sum_{j\in I} Q_j$. Sum over one maximizing face per box (at most $\beta^C$ choices each). The lists are disjoint by TB geometry. Apply AM (1) with $4a_0\le1/8$ to each term. Thus the exceptional-subset estimate TB (5) holds under $|bc|$ with any fixed power saving $\beta^{-D|I|}$, by taking threshold $\beta^L$ sufficiently high. Here $L$ only denotes this exponent. This step is needed even for a single input of norm one. The stationary probability bound does not control unbounded endpoint factors.

On each good box TB (9)–(10) give
$$
 \left|\mathbb E[\mathcal K_{g_j}(X_0,X_1)\mid\mathcal E]\right|
          \le 1+\lambda_j r+o(r),\qquad
                       \lambda_j=\alpha_j(\alpha_j+2).
$$
The zero order has absolute expectation at most $1-\lambda_j r+o(r)$ **after** averaging, and the positive orders cost $2\lambda_j r+o(r)$. On an exceptional box the bound is $C Z_j$. These are the conditional one-box estimates, before multiplying in TB §6. Endpoint amplitudes are fixed by this conditioning. The derivative sum factors by disjoint row supports and cancellation of the multinomial coefficients. Apply (6) after expanding by the exceptional subset in the product. It follows from (4)–(5) that
$$
             \int e^E\,d\sigma_{gv}
                 \le e^{2(H+1)x}\prod_{j:\alpha_j>0}
                            (1+\lambda_j r+o(r)+\beta^{-D})
                 \le e^{(1+o(1))r\Lambda_\alpha}.                   \tag{7}
$$
Every error here is uniform through full occupancy.

We also need to replace $g$ by $f_\alpha$ on this input. Apply AM (2) with $p=H,q=H+1$ to $B=g^2$ and the same exterior. On a good box its conditional square mean differs from one by $O(\beta^{-D})$ by TB §3. On a bad box both the square and the comparison constant are bounded in terms of $l_*$. By a telescoping product or subset expansion using (6), the weighted integral of the absolute conditional difference from one costs $O(e^{(2H+1)x}N\beta^{-D})$. The term one pairs the two signed endpoint factors exactly to $\|v\|^2$, not to the product of their norms. By AM (6) the $f_\alpha$ square mean under $v^2$ is $1+O(e^{-crH})$. Since $g/f_\alpha$ can be chosen in $[0,1]$ everywhere by the radial construction,
$$
       \|(f_\alpha-g)v\|^2\le\|f_\alpha v\|^2-\|gv\|^2=o(r) .          \tag{8}
$$
Choose $D>4M+20$ throughout, as $r\gg1/w$ and $w<\beta$.

## 4. Low tail and count

For fixed $0<\epsilon<1$, pair $f_\alpha v$ with a unit vector $z$ of energies at most $y=(1-\epsilon)r\Lambda_\alpha$. Use AM (2) with $p=H$, $q=\lfloor\rho H\rfloor$ for small fixed $\rho$. Use the weighted face lists of TA (4), as in TB (13), with the conditioning at these lengths. On each good box the conditional mean of the character has modulus at most
$(\alpha_j+1)\exp(-(1-C\sqrt\rho)\lambda_j r q)$.
On the others use $\alpha_j+1$. Applying AM (3) to the subset expansion with the absolute endpoint functions gives
$$
 |\langle z,f_\alpha v\rangle|
 \le e^{Hx+qy}\prod_{j:\alpha_j>0}
  (\alpha_j+1)\big(e^{-(1-C\sqrt\rho)\lambda_j r q}+e^{-cJ}\big).
                                                                         \tag{9}
$$
Here the incoming vector is on the longer side. Choose $C\sqrt\rho<\epsilon/4$. Since $rq\to\infty$, $J/(rq)\to\infty$ and $Hx=o(r)$, the result is at most $\exp(-c_\epsilon r H\Lambda_\alpha)$ eventually. Taking the supremum bounds the entire low projection. This use of (3) concerns the weighted lists, with exponentially small error even in $J$. The polynomial exceptional cost in (6) would not suffice.

By (8) the low mass for $gv$ is $o(1)$. Jensen in (7) with the actual mass $\|gv\|^2=1+o(r)$ bounds its mean energy by $(1+o(1))r\Lambda_\alpha$. The expected negative part of $E/(r\Lambda_\alpha)-1$ is $o(1)$ by (9) for every fixed $\epsilon$. Hence the positive part also has expectation $o(1)$. Transfer the concentration back by (8) and choose a decreasing relative width by diagonalization. Real and imaginary parts add in squared norms as all multipliers and projections preserve reality. This proves (1).

Finally take a neutral orthonormal basis of the incoming band and all selected labels at once. The synthesis operator of their products has norm squared at most $1+e^{-crH}$ by AM (6). Trace its frame operator against the projection on the union in (2), using (1) for each column. This proves (2) without summing possibly overlapping ranks. Tracing against the positive heat above $x$, with each band above $x$ eventually, proves (3). No stability of multiplicities under small perturbations of the action is presumed.

Neither (2) nor (3) supplies a bound on the states **below** the first new band. For example an independent slow two-level tensor factor with energy in $(0,x]$ doubles the incoming vacuum count when no other level is below $x$ and repeats the bands with shifts of at most $x$. It can have arbitrarily small positive energy. This comparison is outside pure Wilson theory. The physical pressure upper, matching and uniqueness are still required.
