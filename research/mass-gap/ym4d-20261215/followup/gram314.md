# GR314. A shorter aspect for the same sixteen midpoint trials

31 December 2026 UTC. Working deduction with [rational controls](gram314.py). Use [AH313 §1](holes313.md), [the conditional assignment](sources313.md) and [RA313 §1](repeat313.md). Same-family exploration. No empirical input or independent verification.

## 1. A sufficient test

Use ordinary isotropic four-dimensional Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face, both spatial half actions and integrated temporal links. At finite $0<\beta<\infty$, periodic spatial side $s\ge4$, use the full invariant row space, $R=T/\|T\|$, $Z_b=\operatorname{Tr}R^b$ and the second eigenratio $\rho_1$. At even $b\ge2$ draw two independent ordinary period-$b$ rows from $\nu(dx)=R^b(x,x)\,dx/Z_b$. With
$$
 c(x,y)=\frac{R^b(x,y)}{\sqrt{R^b(x,x)R^b(y,y)}},\qquad
 P_{16}=E_{\nu^2}(1-c^2)^{16},
$$
the assignment keeps the **same two pins** for all trials and uses fresh conditional midpoints and coins. We obtain
$$
 \boxed{\quad P_{16}\le 7/20\quad\Longrightarrow\quad
  1-\rho_1^b>1/19,\qquad Z_{60b}-1<1/8 .\quad}                     \tag{1}
$$
Thus a sufficient spatial aspect for [SD311 (1)](drift311.md) is $s/b=120$. RA313 (5) used $5120$. The estimate concerns the rate below a fixed threshold and leaves RA313's sharp threshold unchanged. There is no upper on the interacting Wilson rejection probability here.

## 2. Two weights on each sign square

Write $C$ for the operator with kernel $c$ on $L^2(\nu)$, $a=1/Z_b$, $z=a\rho_1^b$ and $d=1-z/a$. The unit vectors
$$
 u_x=R^{b/2}(x,\cdot)/\sqrt{R^b(x,x)}
$$
in Haar second norm have Gram $c$. As in AH313, conjugation by the square root of the row density identifies $C$ with $R^b/Z_b$, including zero on the noninvariant space. Hence $a,z$ are its largest two eigenvalues, $z\le1/2$, and $E c\le a$.

Take $A=261/100$. RA313 §3 or the rational polynomial test here gives $(1-c^2)^{16}\ge(1-Ac)_+$ for every $0\le c\le1$. Therefore
$$
 P_{16}\ge 1-Aa+ E(Ac-1)_+ .                                       \tag{2}
$$
In particular $P_{16}\le7/20$ implies $a\ge(13/20)/A$. If $z=0$ the conclusions are immediate.

Take a real second eigenfunction and its normalized positive and negative parts $f_i$, $i=1,2$, both nonzero since the top has a strictly positive eigenfunction. Use their disjoint sign sets $S_i$, assigning any zeros to one side. Put
$$
 p_i=\nu(S_i),\qquad \ell_i=\nu f_i,\qquad r_i=\langle f_i,C f_i\rangle .
$$
Moving the opposite sign to the right in the eigen-equation gives $Cf_i\ge zf_i$ on its support and positivity gives the inequality elsewhere. Since $c\le1$,
$$
 z\le r_i\le \ell_i^2\le p_i,\qquad
 z f_i(x)\le Cf_i(x)
     =\big\langle u_x,\int u_y f_i(y)\,d\nu(y)\big\rangle\le\sqrt{r_i}.
$$
The final inequality uses the actual Gram. Thus $w_i=zf_i/\sqrt{r_i}$ lies in $[0,1]$. On $S_i^2$, a lower bound for $(Ac-1)_+$ is $Ac-1$ times either $w_i(x)w_i(y)$ or $w_i(x)$. With $t_i=\ell_i/\sqrt{r_i}\ge1$ and $y_i=p_i/z$, these two integrals give respectively
$$
 E[1_{S_i^2}(Ac-1)_+]\ge z^2\max\{ A-t_i^2,\ t_i(A-y_i)\}.           \tag{3}
$$
The first weight gives the identity $z^2(A-\ell_i^2/r_i)$ before comparison to the positive part. For the second weight use $\int_{S_i} Cf_i\,d\nu\ge z\ell_i$. Each side can choose its own weight.

The first option alone gives
$$
 P_{16}\ge 1-Aa+2Az^2-z
         \ge 1-\frac{(A/(1-d)+1)^2}{8A}                            \tag{4}
$$
for $d<1$, since $\sum \ell_i^2/r_i\le1/z$. Under the premise this already excludes $d\le1/37$. We use both options to reach (1).

## 3. A scalar certificate

Suppose $d\le1/19$, hence $a\le19z/18$. For $0<z\le z_0=1/(1+A)$, the quadratic $1-(19A/18+1)z+2Az^2$ decreases through $z_0$ and there equals $93931/260642>7/20$. The first inequality of (4) now contradicts the premise.

For $z_0\le z\le1/2$ one has $1\le y_i\le 1/z-1\le A$. In (3) the decreasing and nondecreasing functions of $t_i$ cross at
$$
 t(y)=\big(y-A+\sqrt{(y-A)^2+4A}\big)/2 .
$$
Thus their maximum is at least $A-t(y_i)^2$. The positive function $t(y)$ is convex by the triangle inequality for a Euclidean norm, so $t^2$ is convex as well. At fixed $y_1+y_2=1/z$ the sum $t(y_1)^2+t(y_2)^2$ is bounded above by its value at the endpoints $1,1/z-1$. Since $t(1)=1$ and $t(A)=\sqrt A$, put
$$
 t=t(1/z-1)\in[1,\sqrt A],\qquad D=t^2+(1+A)t-A,\qquad z=t/D .
$$
The last identity follows from the crossing equation. Now
$$
 P_{16}\ge1-19Az/18+z^2(2A-1-t^2)>7/20 .                            \tag{5}
$$
Indeed multiplying the difference from $7/20$ by $200000D^2$ gives
$$
 885573-1011636t-129537t^2+387600t^3-70000t^4 .
$$
Its degree-four Bernstein coefficients are positive on each of $[1,4/3]$ and $[4/3,5/3]$, covering the range since $\sqrt A<5/3$. Their respective minima are $2402/27$ and $320597/81$. The runner computes them directly. On a unit interval the basis functions $\binom4k x^k(1-x)^{4-k}$ are nonnegative and sum to one. This proves (5).

Both cases contradict $P_{16}\le7/20$. Finally summing the excited powers gives
$$
 Z_{60b}-1\le (Z_b-1)(1-d)^{59}
            \le (196/65)(18/19)^{59}<1/8<10/\sqrt{79}-1 .
$$

## 4. Physical order and controls

Fix $B>0$ and take even $b$ with $b/m\to B$ for inverse spacing $m$, $M=60b$, $s=2M$. Require the rejection upper in (1) **on these boxes** with one coupling per cutoff across side changes. Since $Z_{2M}\ge1$, this gives ordinary purity above $79/100$. Given SD311 and [UD311](unique311.md) with their own inputs, every side $l\ge 2M$, centered vector $v$ and integer waits $w,h\ge0$ satisfy
$$
 \|R_l^{w+h}v\|\le e^{-\kappa h/M}\|R_l^w v\|
$$
for an absolute $\kappa>0$ and sufficiently large $m$. No lower on the surviving norm enters. UD311 §1 gives [GA30.5](activation30.md) with $\delta=0$ for sufficiently large fixed logarithmic coefficient. For the spectral implication take stationary time first, spatial limit at fixed cutoff second, then a matched limit with convergent means and positive-delay translated Grams on a total space with constants and strongly continuous translations. Compare positive delays before letting the first delay decrease to zero. This gives a simple vacuum and a physical lower edge at least $\kappa/(60 B)$ there, conditionally.

* The even massless grid in SD311 §6 has $Z_M-1>.126$ at this aspect. Any positive transfer realizing that list must fail (1)'s premise. An extra static sign forces at least one unit of excess. On a rare reset bit with stationary mass $p\downarrow0$ and period retention $r\uparrow1$, the thermal masses tend to $1/2$ each and the cross overlap tends to zero, so $P_{16}\to1/2$. Redrawing pins would instead give $2^{-16}$. A fixed positive physical rate passes on a balanced bit for sufficiently large fixed $B$.
* For the equal-atom reset with unit diagonal and off-diagonal overlap $1/4$, one has $P_{16}\to(15/16)^{16}>7/20$. At $7/25$ it instead passes with one-trial success tending to $(7/25)^2$. These positive Gram kernels divided by their norm have strictly positive Markov roots by the reset formula. The second example also refutes the line with $A=26/10$ in place of $261/100$.

The runner also checks (3) on an unequal two-block example and shows where the scalar certificate breaks if $1/19$ is replaced by $1/18$. Unit diagonal alone cannot give the pointwise Gram bound for arbitrary nonnegative $f$. For example on three equiprobable atoms take diagonal one, overlap one from the first to both others, and overlap $1/10$ between the others. On the indicator of the last two atoms the squared value of $Cf$ at the first is $4/9$, exceeding $\langle f,Cf\rangle=11/45$. The kernel fails Gram positivity.

**Decision.** Test the actual marginalized midpoint upper at aspect $120$ and keep the direct ordinary purity test at aspect two. The factors in (3) require the same second eigenfunction and the same thermal law. The smaller aspect does not establish either Wilson upper, total interacting identification, vacuum simplicity or a physical edge. Main code and open PR searches for Wilson angular row eigenfunction sign Gram and thermal midpoint rejection transfer purity SU2 returned no matches. The Gram and scalar steps were derived above without a new external theorem.
