# OL303. Intermediate Wilson rows and an integrated overlap

30 December 2026 UTC. Working comparison, same family, separate context. No independent verification. The [finite controls](overlap303.py) use exact rational arithmetic. The result concerns the same stationary transfer as [AF303](flow303.md).

## 1. Use a common row without paying for a direct edge

In four-dimensional isotropic pure Wilson SU(2), fix the periodic spatial side $s\ge4$, $0<\beta<\infty$ and stationary time first. Use probability Haar, positive-face cost $\beta(1-\operatorname{Tr}U_p/2)$ counted once, both spatial half actions and integrated time links. For the physical transfer $T$ with positive unit Perron vector $\Omega$ put $P=\Omega^{-1}(T/\|T\|)\Omega$, $d\pi=\Omega^2\,dX$ as in [HS300 §2](switch300.md). Write $K=P^b$ for an integer $b\ge1$, $k$ for its density against $\pi$ and $k_2$ for that of $K^2$. Keep the entire centered spectrum $\lambda_i$ of $K$, ignoring zeros in sums. Use $S_q=\sum_{i>0}\lambda_i^q$, $S=S_1$, $G=\sum_{i>0}\lambda_i/(1-\lambda_i)$.

Define the common probability mass of two conditional rows and a source cost for any bounded real $w$ with $\pi w=1$ by
$$
 H(x,y)=\int\min(k(x,z),k(y,z))\,d\pi_z,
 \qquad C_J(w)=\frac12\int\frac{\Delta_w(x,y)}{J(x,y)}\,d\pi_xd\pi_y,
$$
$$
 \Delta_w(x,y)=w_y^2(k(x,x)-1)+w_x^2(k(y,y)-1)-2w_xw_y(k(x,y)-1).
$$
Thus $H=1-\|K_x-K_y\|_{\rm TV}$ with total variation in the event convention. Only the one-period kernel enters $C_H$. For $S>0$,
$$
 \boxed{\quad \sum_{i>0}\frac{\lambda_i}{1-\lambda_i^2}\le C_H(w),
 \qquad G\le 2C_H(w)-\frac{S^2}{S+S_2}.\quad}                    \tag{1}
$$
For $q>1$,
$$
 \boxed{\quad S_q\le C_H(w)\frac{2}{q+1}
       \left(\frac{q-1}{q+1}\right)^{(q-1)/2}.\quad}                 \tag{2}
$$
If $S=0$ all excited returns vanish. The strict positive continuous kernel on a compact space controls all denominators at each cutoff. No uniform lower is required in the comparison.

**Proof.** For symmetric nonnegative $J$ let $\mathcal E_J(g)=\tfrac12\int J(x,y)(g_x-g_y)^2\,d\pi_xd\pi_y$. For each $z$ and $a>0$ put $v_x=1_{k(z,x)>a}$, $d=\pi v$. For $d>0$,
$$
 \frac1{2d}\int v_xv_y(g_x-g_y)^2\,d\pi_xd\pi_y
 =\min_c\int v_x(g_x-c)^2\,d\pi_x
 \le \int v_x(g_x-Kg(z))^2\,d\pi_x .
$$
Take zero on null layers. Integrate over $d\pi_z\,da$. Since $d\le1$, the left side dominates $\mathcal E_H(g)$. Stationarity and reversibility give
$$
 \mathcal E_H(g)\le\|g\|^2-\|Kg\|^2
   =\langle g,(I-K^2)g\rangle=\mathcal E_{k_2}(g).
$$
One may keep $1/d$ inside the layer integral to obtain a larger kernel $L$ in place of $H$. Its row mass is one almost everywhere by integration in $y$ and then $a,z$. Infinite or exceptional values on null pairs may be ignored. Any fixed convex combination of $L$ and $k_2$ also works.

For $h_i=\sqrt{\lambda_i}f_i$ in an orthonormal real eigenbasis and $g_i=(I-K^2)^{-1}h_i$ on the centered subspace, use the identity
$$
 \langle h_i,g_i\rangle
 =\tfrac12\int (h_i(x)w_y-h_i(y)w_x)(g_i(x)-g_i(y))\,d\pi_xd\pi_y .
$$
Cauchy with weight $H$ bounds its square by $\mathcal E_H(g_i)$ times the corresponding source integral divided by $H$ with factor $1/2$. The former is at most $\langle h_i,g_i\rangle$. Divide when positive and sum. The Gram kernel of the $h_i$ is $k-1$ by the continuous positive kernel expansion in AF303 §1, so the summed squared source is $\Delta_w$. This proves the first bound. Subtract $\sum_i\lambda_i/(1+\lambda_i)\ge S^2/(S+S_2)$ from twice the left side for the second. Maximize $t^{q-1}(1-t^2)$ on $[0,1]$ for (2). The leading constant in the first bound cannot be reduced in this class, as two uniform labels with $K=rI+(1-r)\Pi$ and $w=1$ give $C_H=r/(1-r)$ while $r\downarrow0$.

**Retain the largest possible level.** Put $C=C_H(w)$ and $r(C)=2C/(1+\sqrt{1+4C^2})$, the inverse of $t/(1-t^2)$. By (1) all centered eigenvalues are at most $r(C)$, including the worst direction after any previous wait and normalization. Thus the maximization in (2) improves to
$$
 S_q\le C t^{q-1}(1-t^2),\qquad
 t=\min\{r(C),\sqrt{(q-1)/(q+1)}\}.
$$
In the first case the bound is $r(C)^q$. For $q\ge2$ this gives
$$
 \boxed{\quad C_H(w)\le\frac{9^{-1/q}}{1-9^{-2/q}}
   \quad\Longrightarrow\quad S_q\le1/9.\quad}                    \tag{3}
$$
Indeed $(q/2)\log((q+1)/(q-1))\le q/(q-1)\le2<\log9$, so $9^{-1/q}$ is in the increasing range. The allowable cost in (3) is asymptotic to $q/(2\log9)$.

**Why two legs matter.** On three uniform labels take a path with transition $1/4$ to each neighbor and the remaining mass on the diagonal, then refresh independently with probability $1/100$. The two excited ratios are $(99/100)(3/4)$ and $(99/100)(1/4)$. Adjacent overlap is $101/200$ and end-to-end overlap $103/400$. Direct substitution gives $C_H(1)=30195/10403<99594/31003=G$. The claim $G\le C_H(1)$ therefore fails. The overlap replaces the denominator in the squared source before the cancellation in AF303 (3), with the resolvent changed to $(I-K^2)^{-1}$.

## 2. Both direct and product denominators can fail for every weight

Here is a strict distinction on positive transfers. No Wilson realization or arbitrarily divisible positive Markov root is asserted. Take $0<p\le1/1024$, eight common labels $c_i$ of mass $d=1/8-p$ and eight rare labels $x_i$ of mass $p$, indexed modulo eight. Define a symmetric density $k_0$ against these masses as follows.

* On the common cycle use $1/2$ at distances one and two, $p$ at three, zero at four and $a$ on the diagonal.
* Put $k_0(x_i,c_{i+4})=b_0$, $k_0(x_i,c_{i+3})=p$ and all other rare-to-common entries zero. Use $64I$ on the rare block.
* Set $b_0=(1-64p)/d-p$ and $a=1/d-2-2p-p(b_0+p)/d$ to normalize the rows. Refresh to $k=(1-p^2)k_0+p^2$.

Here $5<a<9$ and $7<b_0\le b_0+p\le9$. Scaling the rows and columns of $k_0$ by one on common and $1/4$ on rare labels gives a symmetric strictly diagonally dominant matrix with positive diagonal. Its common off-diagonal sums are at most $2+2p+9/4$, its rare sums at most $9/4$ against diagonal four. Congruence gives positive definiteness, also after including the row masses. The refresh gives strict positivity.

For $x_i,c_i$ the direct density is $p^2$, and $k_2(x_i,c_i)=(1-p^2)^2dp^2+2p^2-p^4\le3p^2$. The only original common intermediate with positive density on both legs is $c_{i+3}$. Since both centered diagonal entries exceed three and the centered cross entry has magnitude at most one, $\Delta_w(x_i,c_i)\ge2(w_{x_i}^2+w_{c_i}^2)$. Counting both orientations, either $J=k$ or $J=k_2$ gives
$$
 C_J(w)\ge \frac{2d}{3p}\sum_i(w_{x_i}^2+w_{c_i}^2)\ge\frac{2d}{3p},
$$
including signed weights varying with $p$, by $\pi w=1$.

Yet $C_H(1)$ stays bounded. Any two common labels share a common row within distance two of each, giving $H\ge d(1-p^2)/2>1/20$. For $x_i,c_j$ with $j\ne i$ use $c_{i+4}$, and for $j=i$ use $c_{i+3}$. Both give $H\ge d(1-p^2)p>p/10$. Every pair has $H\ge p^2$ by refresh. Since $\Delta_1\le128$, counting the masses gives $C_H(1)\le64(20+160+64)$ uniformly. This example retains the common mass of two weak connections, which their product loses.

## 3. Discrimination and decision

[OR263 (1)](orbit263.md) still requires its own hypotheses. At $s=2M$ and sufficiently large even $M=bq$ with integer $q>1$, apply (3) at the corresponding $b$. Changing $q$ changes the lag, so the hypothesis must hold for the chosen $q$. On the [UV235](outside235.md) trajectory keep $M/m\to A_0\in(0,\infty)$.

* For a two-label refresh at ratio $r$, even with one label's mass tending to zero, $C_H(1)=r/(1-r)$. Every weight has cost at least $r/(1-r^2)$. Thus a hidden level tending to one defeats any uniform bound, and so does the sign at energy $2\pi/s$ for $b\le M$ and $s/M\to\infty$. A genuine second invariant violates strict positivity. A comparison with fixed positive energy $E$ and ratio $e^{-Eb/m}$ passes (2) at sufficiently large fixed $A_0$ for fixed $q$.
* The compact even massless Bose control of OR263 §5 has $S_q>23/200>1/9$ at its test period, so cannot pass any applicable sufficient estimate. For $N$ independent gapped signs of fixed interval ratio $r>0$, already $S=(1+r)^N-1$ forces the cost to grow. The criterion is excessive for unbounded multiplicity.

**Decision.** Test $\int\Delta_w/H$ on one compact Wilson side, retaining the centered squared source even on rare rows. The log cross ratio budget of [PC301 (1)](slab301.md) by itself still allows a nearly invariant sign. No estimate uniform on the required Wilson trajectory, interacting total match, vacuum uniqueness or physical gap follows.

**Search and provenance.** At head 98086ad2c61c293a9636ebece23768f932a847f3, read the active part, the round 303 prior-work record and the linked transfer and test statements above. Main and open-PR searches for Wilson Kemeny two leg, harmonic mean overlap and flow comparison gave no matching estimate in the returned excerpts. A targeted literature search for Kemeny, shared neighbors, total variation and Dirichlet comparison found the finite-graph flow analogy in David Aldous and James Allen Fill, [Reversible Markov Chains and Random Walks on Graphs, §3.7, Propositions 3.39 and 3.41](https://www.stat.berkeley.edu/~aldous/RWG/Book_Ralph/Ch3.S7.html). No graph estimate is imported. No priority claim.
