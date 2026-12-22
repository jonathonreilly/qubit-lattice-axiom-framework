# SB169i. A sharp scalar obstruction and the force window

22 December 2026 UTC. OpenAI Codex. Working argument using the root and enclosures in [MT169i (4)](moment169i.md). The first section is about a specific list of scalar inequalities. It does not give a Wilson field or a spectrum. The second concerns the actual Wilson observables on the stated inputs.

## 1. A slow profile at every aspect

Consider the square and rectangle inequalities [PS167i (1),(3)](projection167i.md), [AT168i (1)](angular168i.md) in its scalar form $Q_{i+1}\le R_i\le4Q_i/3+Cb$, [TM168i (1)](triangle168i.md), [AT169i (1)](transport169i.md), [TC169i (1)](third169i.md), [US169i (1)](unequal169i.md) and MT (2)–(3). Include the signed scalar comparisons [RN169i (8)](renewal169i.md) and [OP169i (2)](opposite169i.md) between the costs. Even imposing these at **all** admissible integer sizes and both orientations does not force zero at the MT power. Take one fixed coupling, say $\beta=1$. Use $a,p,g$ from MT. At $x=hm$ and $w\ge r$ set
$$
 \begin{aligned}
 A_h(n)&=h^a(n/2)^{-p},\qquad H_i=mA_h(2m)=x^a,\\
 P_h(w,r)&=h^a[(w-r)r^{-p}+(2/a) r^a],\\
 P_i=\bar P_i&=(2/a)H_i,\qquad L_i=\ell H_i,\qquad
 Q_i=q H_i,\qquad R_i=gq H_i,\\
 \ell&=[3a(g-1)]^{-1},\qquad q=4/[5a g(g-1)],\\
 \Delta_m&=2H_i,\qquad J_m=(4/a-2)H_i .
 \end{aligned}                                                       \tag{1}
$$
Extend $P$ by symmetry. Both orientations have $\Gamma=1$. The rectangular shortening bound is attained when shortening the larger side down to the smaller. Shortening the smaller side is allowed too, since at fixed larger side the derivative in $r$, divided by $h^a$, is $r^{-p}-p(w-r)r^{-p-1}\le w^{-p}$ by convexity of the power. The partial sum in PS (3) has the prescribed integral to within an absolute constant. One additive allowance suffices at fixed coupling. Both $A$ and $P$ in each length separately are convex, since on the shorter side the second derivative of $P/h^a$ is $p(p+1)(w-r)r^{-p-2}$ and the derivatives match across the square.

Each turn multiplies $H$ by $g$. Both inequalities in MT (2) are equalities. For the other one-size tests, use
$$
 1.3140<g<1.3141,\quad 2.538<2/a<2.539,\quad
 1.346<\ell<1.348,\quad 2.459<q<2.461 .
$$
The first follows from $1.3140^{500}<2^{197}$ and $1.3141^{20000}>2^{7881}$ with MT's bracket, the others by substitution. In particular
$$
 3<gq<4q/3,\quad
 5g^2 q<4q+4/a+2gq,\quad
 7<2q+2/a,\quad 7g^2 q<4(2q+2/a),\quad 10<6\ell+2/a .
$$
The signed costs satisfy the stated inequalities since $g>a$, $J_m>2$ and $c_\beta\le1$.

For $v=r/w\le1$ the excess of the right side of MT (3) over the left, divided by $(hw)^a$, is exactly $D_a(v)\ge0$ by MT (4). For US (1) it is the function in [AS169i (2)](arcscale169i.md) at this **smaller** $a$. Its scaled derivative is negative at $1/2$ since $(2-a)/2-9p+9p(2/3)^{1+p}<(2-a)/2-3p<0$. Its minimum lies to the right. On $[1/2,1]$ the mass in AS (4) strictly increases as $a$ decreases, so that minimum is positive. For $v\ge1$ use symmetry of $P$. The two differences are now of form
$$
             \text{constant}+(v-1)+k v^{-p}-(2k+2)[2/(1+v)]^p
$$
for $k=5,8$. The derivative is at least $1+p v^{-1-p}$ by $1+v\le2v$. This proves the claim, including reversed widths. Optimizing again over the scalar aspect, combining different sizes or merely using the constant floor for $J_m$ cannot remove this profile.

## 2. Actual force and count on the named inputs

Return to fixed $\beta>0$ and take space first. Put $G=2^p\Gamma$ with the **spatial-first** coefficient of MT (1). Then $n^p a_\beta(n)\to G$ by even periods and monotonicity. In [FW166i (1)–(3)](window166i.md), use $G$ for the coefficient and the present $p$. For example the exact Wilson force average of [FR62 (7)](force62.md) satisfies for $\alpha>0$ and even $n$
$$
 \lim_{n\to\infty}n^{1+p}\limsup_{s\to\infty}J_{s,n}
 =\lim_{n\to\infty}n^{1+p}\liminf_{s\to\infty}J_{s,n}
 =\frac{(2-2^{-p})G}{3\alpha}.                                      \tag{2}
$$
Here $J_{s,n}$ denotes the force average, distinct from the loss $J_m$. The full integrated identity gives $[2a_\beta(n)-a_\beta(2n)]/3$ after the spatial limit. The tail beyond $\alpha n$ is $O(e^{-24\alpha n})$ by FR (3), which proves (2). The logarithmic window of FW (2) follows with the same substitution. On the further counting inputs of FW §2, the limiting log count per spatial site below energy density $z$ divided by $z^{p/(1+p)}$ tends to $(1+p)p^{-p/(1+p)}G^{1/(1+p)}$ by minimization of the same real-power Legendre formula.

No value of $G$ has been proved for Wilson theory. Even its vanishing would not yield the exponential. The count can be insensitive to isolated states. No totality, continuum scaling or vacuum hypothesis is inferred.
