# AT168i. A fourth moment of the entire angular kernel

22 December 2026 UTC. OpenAI Codex. Working proof for the ordinary isotropic pure SU(2) Wilson integral, $0<\beta<\infty$, probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$. Use [DC167i §§1–2](corner167i.md) for the square, both frames, orientations and pin costs, and [PS167i](projection167i.md) for the full transfer. The geometric estimate below needs no projection or finite-rank approximation of the identification on a side.

## 1. A rotation that closes on two moments

Fix two spectator periods at least four with product $B$. Write $b=\log(1+\beta)$, $h=1,\sqrt2$ for the axial and diagonal frame lengths, $\bar h$ for the other one, $j=1,2$ respectively. A square of side $m\ge4$ in frame steps has bulk log $F=B m^2 f_h$. The rotated square of side $jm$ has bulk log $2F$.

At fixed pins $s,l,t,l$ in cyclic order from southwest, use all four sides in increasing coordinates. On the right and top side spaces define the **unnormalized** kernel
$$
 C_{slt}(x,y)=\int K_{m,m}(a,x,y,a)\,da,\qquad
 T_k(s,l,t)=\operatorname{Tr} C_{slt}^{\,k}.
$$
Write $q_h(m)=\sup T_1$, $r_h(m)=\sup T_2$, so $Q_h=B^{-1}(\log q_h-F)$, $R_h=B^{-1}(\log r_h-2F)$ in DC. The suprema are over the three pins. Then, for an absolute $c$,
$$
 \begin{aligned}
 q_{\bar h}(jm)&\le r_h(m)\le e^{cBb}q_{\bar h}(jm),\\
 T_4(s,l,t)&\le e^{2F+cBb}\,T_1(s,l,s)^2,\\
 R_h(m)&\le \tfrac43 Q_h(m)+cb .
 \end{aligned}                                                       \tag{1}
$$
The distinction between $t$ and $s$ in the second line matters. No power of the length multiplies the pin cost.

The rising diagonal splits $K$ as a Gram kernel between the bottom-right and left-top pairs, since both off-diagonal pins are $l$. Thus $C$ is positive trace class. More explicitly it is the Gram kernel of the lower triangle, mapping the right list to the bottom list and the diagonal data. The triangle is Hilbert–Schmidt at fixed pins by compactness and Gaussian exponential moments. In particular its squared norm is the integral giving $T_1$ even on the non-atomic side spaces.

For the first line of (1), the second inequality is DC (2). In the reverse direction split the rotated trace along the two old axes as in DC §2. The old center pin $p$ is now integrated. At the two opposite vertices allow different pins $s,t$, keeping both other pins equal to $l$. The two halves pair $C_{spl}$ and $C_{tpl}$ on the same two remaining lists, with the common reversal on the turned copy. Cauchy costs at most $r_h(m)$ at each $p$. Integrate over the probability measure and take the supremum. This also works from the diagonal frame to the axial one, where the new side has $2m$ links per spectator site.

## 2. The fourth power

Cut the original square on the **falling** diagonal, from southeast to northwest. Call that oriented diagonal list $z$. It has $jm$ steps in the other frame, with all interior spectator arrays. On the southwest triangle identify its two legs in their common orientation out of $s$ and integrate the matched list. This gives a positive function $v_{sl}(z)$. The northeast triangle has kernel $H_{tl}(x,y;z)$. With DC's halves on the cut and eighths at its endpoints,
$$
 C_{slt}(x,y)=\int H_{tl}(x,y;z)v_{sl}(z)\,dz,\qquad
                   \|v_{sl}\|_2^2=T_1(s,l,s).                         \tag{2}
$$
For the norm reflect the southwest triangle across the cut. Each of the two legs reverses on the opposite pair, so their identification persists. The second southwest pin becomes the northeast pin. Reflection in the rising diagonal shows $v_{sl}$ is invariant under reversal of $z$, including inversion of axial links or conjugation of quaternion marks. This uses the equality of the two end pins $l$.

In $T_4$ the four northeast triangles meet at their right-angle corner $t$. Place that vertex at the origin. Their other vertices lie consecutively at $(m,0),(0,m),(-m,0),(0,-m)$ in the old frame. Each common ray is integrated exactly once, with the two lists pointing **toward** the origin. Reflect successive copies over the rays. The four outer diagonals form the sides of one square in the other frame, with identical test $v_{sl}$ on every side. Four quarters on $t$ give one, each pair of eighths gives a quarter on $l$, and the two halves along each ray give the uncut weights. For a diagonal ray the two Gaussian features restore the face. For an axial ray the retained links and half mixed plaquettes restore that seam. Thus $T_4/\|v_{sl}\|_2^4$ is exactly the integral on the turned square with unit side tests, center pin $t$ and four vertex pins $l$.

For completeness, tile by an even $k$ by $k$ grid of these squares. With transverse tests fixed the square kernel between the two remaining lists is symmetric by reflection. For a real symmetric Hilbert–Schmidt $D$ and unit test $w$, $|\langle w,Dw\rangle|^k\le\operatorname{Tr}D^k$ by spectral Jensen. First apply this along one direction with $w=v_{sl}/\|v_{sl}\|_2$. The resulting periodic strip has product unit tests on its two long sides and is again symmetric. Apply the same inequality transversally. All lists now pair. At most $2k^2$ vertex arrays are prescribed in the torus, including the old centers. Release them at log cost $O(Bk^2b)$ by DC §1. Divide the log by $k^2$ and send $k$ to infinity. The free bulk per tile is $2F$. This proves the second line of (1).

For the last line use $T_2^3\le T_1^2 T_4$ by Hölder on the nonnegative eigenvalues. The right side is bounded by $q_h^4 e^{2F+cBb}$. Subtract $6F$ from the log, divide by $3B$ and take the supremum.

## 3. What can survive iteration

Define two losses at the *same* pins by
$$
 d=\frac1B\log\frac{T_1(s,l,t)^2 T_4(s,l,t)}{T_2(s,l,t)^3},\qquad
 u=\frac1B\log\frac{e^{2F}q_h^2}{T_4(s,l,t)} .
$$
Then $d\ge0$, $u\ge-cb$ and the following identity keeps the distribution before any bound,
$$
 4Q_h-3R_h
   =\inf_{s,l,t}\left[d+u+\frac2B\log\frac{q_h}{T_1(s,l,t)}\right].     \tag{3}
$$
Indeed the fourth powers cancel, leaving $4\log q_h+2F-3\log T_2$ before division by $B$. In particular using the minimum of each term at unrelated pins could lose information.

Let $z_i=4\,2^{i/2}$ be the Euclidean lengths, starting in the axial frame and rotating once at each step. The frame step counts are $4\,2^{\lfloor i/2\rfloor}$. Write $Q_i,R_i$ for those costs and put
$$
 a=\log_{\sqrt2}(4/3),\qquad p=1-a=2\log_2 3-3 .
$$
Here the defining equality is $2^{(1-p)/2}=4/3$. By (1),
$$
                  Q_{i+1}\le R_i\le \tfrac43 Q_i+cb.                \tag{4}
$$
In particular $Q_i\le C b z_i^a$ by geometric summation. The lower $R_i\ge-cb$ follows from PS (1) and $A_h\ge0$, hence $Q_i\ge-Cb$ as well. Therefore $z_i^{-a}Q_i$ has a finite nonnegative limit. Indeed the positive increments are summable by (4) and the sequence is bounded below. The total negative increments are then summable as well. It follows that
$$
 \sum_{i\ge0}z_i^{-a}\left[(4Q_i-3R_i+cb)+(R_i-Q_{i+1})\right]
                       \le C b                                        \tag{5}
$$
with $c$ enlarged so each parenthesis is nonnegative. Use $4Q_i-3Q_{i+1}$ for the telescoping weighted difference. Thus growth at the allowed power requires near flatness in the sense $d=o(z_i^a)$ and near saturation of the normalized tile estimate $u=o(z_i^a)$ at common pins approaching the supremum of $T_2$ to $o(B z_i^a)$ in log. These are necessary conditions. An actual lower on the loss comparable with $Q_i$ does not follow just from positivity of the spectrum.
