# PB166i. A power profile survives all the cuts

22 December 2026 UTC. OpenAI Codex. Working obstruction for the scalar estimates. Check requested. Uses [AC162i (1)–(3)](arcs162i.md), [HP162i (4), (6)](powers162i.md) and [JA166i (1)](joint166i.md). The model below is a collection of numbers. It is not a Wilson state.

## 1. What fails

Even with **every** choice of the widths in those estimates and the concavity and purity constraints at every circumference, one cannot deduce $A(n)=O(n^{-7/50})$ from these scalar comparisons with their $O(b)$ allowances. The signed differences in JA are included. This concerns arbitrary combinations of the specified inequalities, beyond testing a grid of parameters for a particular induction. It leaves open improving the exponent $29/208$ in HP by less, or obtaining a stronger bound on the actual cylinder.

Here is the example. Take
$$
 q=27/193,\quad 29/208<q<7/50,\qquad c=(1+q)/(1-q)=110/83,\qquad
 k=79/50,\quad d=19/40.
$$
For positive real lengths put
$$
 A(n)=n^{-q},\qquad P(X,Y)=(\max(X,Y)+c\min(X,Y))A(2\min(X,Y)),
$$
$$
 s_j(n)=n^{1-q}\min\{k j/n,k(1-j/n),d\}\qquad(0\le j\le n).
$$
These arc numbers are pure in the sense of complement symmetry and concave, with zero endpoint values. The pressure is decreasing and convex. For $X\ge Y$ the rectangle equals
$$
 (X-Y)A(2Y)+2\int_0^Y A(2u)\,du.
$$
On integer arguments at least four the difference from the corresponding sum in HP (6) is bounded by a constant by the integral test. Even the individual movement bound $P(X,Y)\le P(Z,Y)+(X-Z)A(2Y)$ for $X\ge Z$ holds. Below $Y$ the derivative of $(Y+cX)(2X)^{-q}$ increases to $A(2Y)$, since its second derivative has the sign of $Y-X$.

All the other comparisons listed in the opening hold with **zero** additive errors for the displayed functions. To include the local entropy estimates at fixed coupling one may rescale $A,P,s$ by any common positive factor, for instance $b e^{-\beta}$, and add $3b+C_0\min(b,1)$ to each proper nonempty arc entropy, with $b=\log(1+\beta)$. This preserves complement symmetry and concavity and changes the comparisons by at most $O(b)$. It obeys [EA166i (1)–(2)](arcupper166i.md) and can cover [SE166i (1)](seam166i.md) too. Indeed the one-link conditional density is a sphere tilt of strength at most $6\beta$, bounded above by $C(1+\beta)^{3/2}$ by integrating a cap about its maximum. Thus $v\ge c_0/(1+\beta)$ by the cap volume and $-\log\kappa(t)\le(3/2)\log(1+t)+C$ by the same volume estimate. Consequently the $k$ of SE is at most $3b/2+C$. At small $\beta$ one has $1-v=O(\beta)$ by the conditional density, giving SE's $k=O(\beta^2)$ by strict convexity of $\log\kappa$ and its positive second derivative at zero. Take $C_0$ sufficiently large. A constant multiple of $b$ may also be added to $P$ for [CF132i](floor132i.md). The slow power at every fixed positive coupling remains. These adjustments use the stated allowances. No tensor realization, scale identification or condition on a growing crossing is asserted.

## 2. Certificate on real widths

For the homogeneous check normalize $n=1$, so $A(1)=1$. Abbreviate $a(u)=(2u)^{-q}$. The four-square AC bound just asks $1/4\le d$. For the half-circle bound one needs $P(z,1/2)\ge z+d$. For $z\ge1/2$ use $c/2>d$, and for $z\le1/2$ use $1/2+cz\ge z+d$. For AC (2), $2L+r=1$, the required inequality is
$$
                   P(L,r)+s_L-s_r\ge 2L.                             \tag{1}
$$
For JA and HP let $L+x+y=1$, $x\ge y>0$, $r=x+y$. Check
$$
 \begin{aligned}
  \min(P(L,r),L a(r)+s_r)
  +\sum_{u=x,y}\min(P(L,u)-s_u,L a(u)) &\ge4L ,                      \quad(2)\\
  \min(2P(L,x)-s_x,2L a(x)+s_x)+P(L,2y)-s_y &\ge4L
                                 \quad(L\ge r).                     \quad(3)
 \end{aligned}
$$
The sum in (2) has two terms also at equality of the widths. Symmetry of (2) handles interchanging them. Checking the two endpoints in (3) covers every interpolation weight in HP.

For $L\le1/100$, (1) follows from $P(L,r)\ge r$ and $s_r\le2kL$. In (2), $s_r=kL$, $a(u)\ge2^{-q}>9/10$ for $u\le1$ and $P(L,r)\ge r$. Thus the first term is at least $(9/10+k)L$. For $u\ge L$, $P(L,u)\ge k(u+cL)$ since $50^q>k$. For $u\le L$ use $P(L,u)\ge k(L+cu)$. After subtracting $s_u\le ku$, either gives at least $kL$. Hence the total is at least $(27/10+k)L>4L$. This range never enters (3).

For the rest see [the integer certificate](checks166i/profile.py). It works with closed intervals, not point samples. Length numerators have denominator $N=2^{20}$, costs denominator $10^6N$. On $[l,h]$ use the power at $h$ rounded down to millionths by comparing integer powers of order 193. Bound each positive linear factor below separately, in particular both the maximum and the minimum in $P$ by those of the left endpoints. Bound $s$ above by the minimum of the three separate uppers and below by the minimum of the three separate lowers. Use the upper endpoint in the target. If the comparison is undecided, split the interval for (1) or quarter the square for (2)–(3). The $L$ interval comes from $1-x-y$, restricting to $L\ge\lfloor N/100\rfloor/N$. Boxes wholly out of range are discarded. Crossing the $L=r$ threshold requires checking (3) on the box. The program fails on any unresolved leaf.

With assertions enabled the run certified 14 intervals for (1) and 257729 non-discarded boxes for (2)–(3), with minimum widths $16056/N$ and $32/N$ respectively. No floating-point arithmetic or optimizer result is used in the certificate. The failure of the exponential inference is stronger for the particular all-periodic right hand side by [SE §1](seam166i.md), which tests its explicit terms on the actual Wilson vector.
