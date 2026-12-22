# ES168i. Opposite costs for small and large end singular values

22 December 2026 UTC. OpenAI Codex. Working proof on [PS167i](projection167i.md), [AT168i](angular168i.md) and [TM168i](triangle168i.md) with the same Wilson model and both frames. The [heat induction](heat168i.md) uses $3m A_h(2m)\le Q_{\bar h}(jm)+Cb$. The estimate below eliminates that later cost. It exposes a conflict between the size of the end space needed to reach the angular trace and the cost of spreading a unit vector over that space.

## 1. A bound before summing over scales

For every integer $m\ge4$, write $P=P_h(m,m)$, $Q=Q_h(m)$ and $F=B m^2 f_h$. Then
$$
             \boxed{7m A_h(2m)\le 2Q+P+Cb.}                           \tag{1}
$$
At the two open ends of the duration $m$ cylinder, condition on the two pins separating the two arcs. At fixed pins a real test is a matrix $W$ between the arcs with Hilbert–Schmidt norm $w$. Use real tests since the transfer is real and positive. Here are two bounds on the cylinder pairing per product of the two end norms, after dividing by $e^{2F}$.

* If the operator norm is at most $w e^{-B s/2}$ at both ends, the cost is at most $\exp[B(P-s)]$. Apply both matrices to the two short legs on the first square. The two operator norms multiply on the tensor product. Pair with the other square by Cauchy on the four lists.
* If the rank is at most $e^{B s}$ at both ends, the cost is at most
$\exp[B(Q/3+s/6+cb)]$. To see this take $w=1$ at each nonzero end and split its singular values by square roots as in PS §3. Each column map $U$ has $\|U\|_4=1$, and $UU^*$ has second norm one and rank at most $e^{Bs}$. In the first bound of PS (4) the squared norm of the row factor is $\operatorname{Tr}(C UU^*)$ at the duplicated pins of that triangle. By AT (1) it costs at most
$$
      \|C\|_4\|UU^*\|_{4/3}\le
       \exp[F+B(Q/2+s/4+cb)] .                                        \tag{2}
$$
The other end uses its turned pins and the same estimate. Thus the matrix $X$ of PS §2 has trace norm bounded by the right hand side of (2). Its fourth norm is at most $e^{F+cBb}$ by the four-quadrant bound of PS (4). Interpolate as there to bound $\|X\|_2^2$ by $e^{2F+B(Q/3+s/6+cb)}$. Cauchy between the two squares proves the second assertion.

To use both assertions simultaneously choose a full real unit vector on the row. On each section $W$ separate singular values **above** $w e^{-Bs/2}$ from all the rest, using zero on zero sections. These are measurable sections, for instance by Borel spectral calculus on $W^*W$ and multiplication by $W$. Denote the resulting full vectors by $u,v$. Their squared norms sum to one. For $u$ the rank condition holds by summing squares at each pin tuple, and for $v$ the operator bound holds relative to the **original** section norm. In both diagonal pairings one can use the original norms for the outside factors. Integrating each over probability Haar costs at most one by Cauchy. Apply the positive quadratic form inequality
$$
 \langle u+v,T^{m}(u+v)\rangle
 \le2\langle u,T^{m}u\rangle+2\langle v,T^{m}v\rangle
$$
on the full row, before conditioning. Hence
$$
 mA_h(2m)\le\max(P-s,Q/3+s/6)+cb+B^{-1}\log4 .
$$
This holds also for negative $s$, when the large part is empty. Set $s=(6P-2Q)/7$ to equalize the two estimates. If $\beta\ge1$ the last constant is absorbed by $Cb$. For smaller $\beta$ take any number $n$ of independent copies before the split. The two estimates hold unchanged with $B$ replaced by $nB$, since the square norms and the fourth-moment control of $C$ multiply and PS (4) permits joint column maps. The full transfer norm also multiplies. Send $n$ to infinity, proving (1) for all $\beta>0$.

## 2. Consequence for heat, force and the angular spectrum

Use $a$ in $(0.816678,0.816679)$ solving
$$
             (7a-2)(5\,2^a-4-2\,2^{a/2})=8,\qquad p=1-a .             \tag{3}
$$
The left side increases on the stated interval and crosses eight there. Then **all** estimates [IH168i (2),(7),(8) and §5](heat168i.md) hold with
$$
                              0.183321<p<0.183322 .                   \tag{4}
$$
This also forces $z_i^{-\log_{\sqrt2}(4/3)}Q_i\to0$ at each fixed coupling in the angular limit of AT (4). No assumption of a nonzero limiting coefficient is made.

Here are the changes to IH §§2–4. Retain $H_h=3m A_h(2m)$, $z=\sqrt2 h m/K$, $d=3/4$, and the induction (4) of IH with the new $a$. Round to the same $m'$ but stop after $N=2r$ turns at that side **in the original frame**, so $y_N=z m'/(\sqrt2 m)$. The last comparison in place of IH (5)'s first line is
$$
        H_h(m)\le\frac{3m}{7m'}[2Q_N+P_N+Cb].                          \tag{5}
$$
One issue is that the sum for $P_N$ can now reach the very argument under proof. When $m'=m$ use the linear initial bound $A_h(2m)\le C b'$ for this **one summand**, costing $O(b')$ and preserving IH (6) since the deleted powers divided by $m$ are bounded. Every other argument is strictly smaller.

The forcing coefficients $c(x)=2\,2^{x/2}/(3x)$ and $b_x=2c(x)/(5\,2^x-4-2\,2^{x/2})$ of IH remain unchanged. In the recursion for $Q_i$ subtract
$D b'[b_a y_i^a-b_d y_i^d/2]$.
The affine error and the two initial values obey exactly the bounds of IH §4. Consequently (5) gives
$$
 \frac{H_h(m)}{Db'}\le
     k_a z^a-\tfrac12 k_d z^d + O(z^{5/8}+z^{a-1/4}),\qquad
 k_x=\frac{3(2b_x+c(x))}{7\,2^{x/2}}
      =\frac{2}{7x}\left(1+\frac4{5\,2^x-4-2\,2^{x/2}}\right).
$$
Now $k_a=1$ by (3) and $k_d>1$. This closes the induction with the same two lower error powers. The change in $p$ carries through the finite cube and spatial-first estimates since the summation there requires just $0<p<1$ and the starting assumptions are independent of $p$.

Finally on the geometric sequence of AT §3, PS (3) and the new power yield $P_i\le Cb z_i^a$. Thus $Q_i\le C'b z_i^a$ by TM (1) and induction, since $5\,2^a>4+2\,2^{a/2}$. AT's lower $Q_i\ge-Cb$ proves the asserted zero limit. This rules out the simultaneous leading growth that the single angular distribution allowed. The power still permits the massless heat law. It leaves the late exponential and the choice of a total, nontrivial continuum system open.
