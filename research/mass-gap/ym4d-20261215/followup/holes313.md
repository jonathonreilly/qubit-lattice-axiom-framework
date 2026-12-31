# AH313. A sharp threshold for nearly orthogonal Wilson rows

31 December 2026 UTC. Working argument with [exact controls](holes313.py). Compare [AF303 (1), (4)](flow303.md), [CR59 (4)](critic59.md), [L29 §2](lift29.md) and [DT300 §1](det300.md). No empirical premise, independent check or assumption of vacuum uniqueness in a limit.

## 1. One bounded average

Use ordinary four-dimensional isotropic pure Wilson SU(2), probability Haar, $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face, $0<\beta<\infty$, periodic spatial side $s\ge4$, both spatial half actions, integrated temporal links. Let $R=T/\|T\|$ on the full invariant row space, $1,\rho_1,\ldots$ its eigenratios, $Z_b=\operatorname{Tr}R^b$. At any even $b\ge2$ let $D(x,y)$ be the Haar kernel of $T^b$. Draw $x,y$ from **independent ordinary circles of period $b$** at the same coupling and side. Their common row law is $\nu(dx)=D(x,x)\,dx/\operatorname{Tr}T^b$. Set
$$
 c(x,y)=\frac{D(x,y)}{\sqrt{D(x,x)D(y,y)}},\qquad
 H_\tau=E_{\nu^2}(1-c/\tau)_+,\qquad t=\frac{\tau}{1+\tau},\quad 0<\tau\le1 .
$$
The ratio uses marginalized kernels. All vacuum and common scalar factors cancel. Positivity and the Gram representation give $0<c\le1$.

For $0<\epsilon\le 2t(1-t)$,
$$
\boxed{\quad H_\tau\le 2t(1-t)-\epsilon
 \ \Longrightarrow\
 1-\rho_1^b\ge g=\frac{\epsilon^2\tau^2}{16t},\qquad
 Z_{qb}-1\le \left[\frac{1}{\tau(1-H_\tau)}-1\right](1-g)^{q-1}
 \quad(q\ge1\text{ integer}).\quad}                                  \tag{1}
$$
No minimum over pins, inverse angle or separate earlier heat bound enters. The threshold $2t(1-t)=2\tau/(1+\tau)^2$ cannot be raised for general positive semidefinite strictly positive transfers, even with positive roots of every integer order. The rate $g$ is only a lower bound. The **Wilson upper on $H_\tau$** at the required physical aspect is open.

## 2. Charge weak pairs across the entire cut

On $L^2(\nu)$ use the integral operator $C$ with kernel $c$. Multiplication by $\sqrt{d\nu/dx}$ conjugates it to $R^b/Z_b$ on Haar space, extending the transfer by zero off invariants. Thus $C\ge0$ in operator order, with eigenvalues $a=1/Z_b$, $z=a\rho_1^b$, and so on, summing to one. In particular $a\ge E c\ge\tau(1-H_\tau)$. Write $\Delta=a-z$. When $z=0$ (1) is immediate.

Take a real second eigenfunction. Its positive and negative parts normalized separately give nonnegative unit functions $f_+,f_-$, supported respectively on $U$ and $V=U^c$, assigning zeros to $V$. Both parts exist by strict positivity of the top. For either one $f$ write $\ell=\nu f$ and $L=\ell^2$. Then
$$
 Cf\ge zf,\quad z\le L,\quad \|f\|_\infty\le\ell/z,\quad
 \|(a-C) f\|_2^2\le a\Delta .                                        \tag{2}
$$
Indeed, on its support move the opposite sign in the eigen-equation to the right and off that support use positivity. Now $Cf\le\ell$, and $\langle f,Cf\rangle\ge z$. The squared estimate follows from $0\le a-C\le aI$.

First suppose **one sign has $L\le t$**. Since $c\le \tau+(c-\tau)_+$, pairing with $f\otimes f$ and using (2) gives
$$
 E(c-\tau)_+\ge (z-\tau L)_+z^2/L\ge (z-\tau t)_+ z^2/t.
$$
Consequently
$$
 H_\tau\ge 1-\frac z\tau+\frac{(z-\tau t)_+z^2}{t\tau}
                       -\frac{\Delta}{\tau}
             \ge 2t(1-t)-\frac{\Delta}{\tau}.                          \tag{3}
$$
For the last inequality minimize over $0\le z\le t$. The function decreases up to $t$, since beyond $\tau t$ its derivative times $\tau$ is $-1+3z^2/t-2\tau z$, increasing there to $-1+(3-2\tau)t<0$. At $z=t$ the value before subtracting the error is $2t(1-t)$. Thus $\Delta/a\ge\epsilon\tau$ in this case.

Otherwise **both signs have $L>t$**. For each sign clip $2\sqrt{t} f$ at one. This has integral at least $t$ since
$$
 \min(1,2\sqrt t\, f)\ \ge\ 2\sqrt t\,f-t f^2,\qquad
                  2\sqrt t\,\ell-t\ge t.
$$
Scale the clips down to weights $w_\pm$ of integral exactly $t$. On $U\times V$ put
$$
 h(x,y)=w_+(x)+w_-(y)-w_+(x)w_-(y).
$$
Then $0\le h\le1$ and $\int_{U\times V}h\,d\nu^2=t(1-t)$. This uses **all** of the opposite side for each weight and subtracts the intersection once. Only testing the two weighted parts against one another would give $t^2$.

For the joint residual, one unit combination of $f_+,f_-$ is the eigenfunction. For the other orthogonal unit combination $e$, the Rayleigh quotient $r$ is at least $z$ by (2) and invariance of the two-dimensional trace under a change of basis. Thus
$$
 \sum_\pm\|(C-z) f_\pm\|_2^2
 =\|(C-z)e\|_2^2\le(a-2z)r+z^2\le\Delta\max\{z,\Delta\}\le a\Delta .
$$
Here $C^2\le aC$ and the two endpoints $r=z,a$ give the bound. Since $w_\pm\le 2\sqrt t f_\pm$, Cauchy on the two opposite sides gives
$$
 \int_{U\times V}hc\,d\nu^2
 \le 2\sqrt t\left(\int_V Cf_+\,d\nu+\int_U Cf_-\,d\nu\right)
 \le 2\sqrt{t a\Delta}.
$$
Count both orientations and use $(1-c/\tau)_+\ge h(1-c/\tau)$ there. This yields
$$
 H_\tau\ge 2t(1-t)-4\sqrt{t a\Delta}/\tau.                            \tag{4}
$$
Thus $\Delta/a\ge\epsilon^2\tau^2/(16t a^2)\ge g$. The bound $\epsilon\tau$ from (3) also suffices. Finally $\sum_{i>0}\rho_i^{qb}\le (1-g)^{q-1}(Z_b-1)$ gives (1).

## 3. Attainment, a passing comparison and a failed shortcut

For each $\tau$ take a block of one atom of $\nu$-mass $t$, and $N$ more atoms of equal masses $(1-t)/N$. Start with unit diagonal, zero cross-block overlap and constant off-diagonal overlap $(N\tau-1)/(N-1)$ within the large block, for $N>1/\tau$. Mix this kernel with a fraction $0<\eta<1$ of the all-ones kernel. The result is strictly positive with unit diagonal and constant row mean $a=(1-\eta)t+\eta$. On the centered block sign and on the remaining block fluctuations its eigenvalues are
$$
 (1-\eta)t,\qquad (1-\eta)(1-t)(1-\tau)/(N-1),
$$
respectively. Thus $K=C/a$ is Markov on $\nu$, and its positive $b$-th root in operator order is also a strictly positive Markov kernel. Indeed if $r\ge v$ are those eigenvalues divided by $a$, the root is
$$
 (1-r^{1/b})\Pi+(r^{1/b}-v^{1/b})E+v^{1/b}I
$$
with $E$ conditional expectation on the two blocks and $\Pi$ averaging over both. At period $b$ the normalized diagonal law is precisely $\nu$. As $N\to\infty,\eta\downarrow0$, $r\to1$ and $H_\tau\to2t(1-t)$. For a strict inequality on the *wrong* side of the proposed cutoff one could accept an arbitrarily slow sign. This is a transfer comparison, without Wilson geometry.

Conversely a reset kernel on $N$ equal atoms with diagonal overlap one and every off-diagonal overlap $\tau<1/2$ has $H_\tau=0$ while $Z_b\to1/\tau>2$ and the ordinary purity at $b$ tends to $\tau^2$. Thus (1) can start where neither the small heat nor the high purity test at this earlier period works.

Even a divergent inverse angle and a worst angle tending to zero can be harmless. For three unit vectors take the first two orthogonal, the third their normalized sum, and masses $1/10,1/10,4/5$. Mix the Gram with $\eta$ of all ones. At $\tau=1/2$ only the ordered first-two cross pairs can contribute, giving $H_\tau\le1/50$ as $\eta\downarrow0$. Realize this Gram as a single-period transfer on $L^2(\nu)$ by dividing by its norm. The [AF303](flow303.md) law $Q$ has density proportional to the positive top function against $\nu$ (substitute the unit diagonal into its definition). As $\eta\downarrow0$ this function remains bounded below since the limiting Gram has strictly positive square and simple positive top. Thus $E_{Q^2}(1/c-1)$ diverges. This rules out the necessity of that earlier inverse integrability hypothesis.

The sampling law matters even for the full zero sector. For a reversible reset on a rare bit with stationary masses $1-p,p$ and centered ratio $r$ at this period, the true diagonal masses are
$$
 \frac{1-p+rp}{1+r},\qquad \frac{p+r(1-p)}{1+r}.
$$
The cross angle is $(1-r)\sqrt{p(1-p)}/\sqrt{(1-p+rp)(p+r(1-p))}$. If $p\to0$ and $r\to1$, $H_\tau\to1/2$ for every fixed $\tau$. Stationary sampling gives an apparent deficit at most $2p$, missing the sign. A gapped sign at fixed positive stationary masses has $r=e^{-\mu b/m}$ for $\mu>0$ and passes at sufficiently long fixed $b/m$. With $r=e^{-b/m^2}$ it fails at every such duration.

## 4. Physical order and the next estimate

Choose $\tau,\epsilon$ and then an integer $q$ large enough that
$$
 \left[\frac{1}{\tau(1-2t(1-t)+\epsilon)}-1\right](1-g)^{q-1}
                        < 10/\sqrt{79}-1 .                          \tag{5}
$$
Use even $b$, $M=qb$, $s=2M$ and $b/m\to B\in(0,\infty)$ in fixed physical units at inverse spacing $m$. Fix the same Wilson coupling for every side at that cutoff. **Prove the upper in (1) on this geometry**, with uniform slack or with the stated non-strict inequality for the chosen $\epsilon$. The large ratio $s/b=2q$ is a real cost. A test verified at $s=2b$ does not pay it. On this input (1) gives $Z_M<10/\sqrt{79}$, thus [SD311 (1)](drift311.md) and [UD311](unique311.md) on their working hypotheses. In particular, for all $l\ge 2M$, any centered initial vector $v$, waiting time $w\ge0$ and further integer duration $h\ge0$,
$$
 \|R_l^{w+h}v\|\le e^{-\kappa h/M}\|R_l^w v\|
$$
with absolute $\kappa>0$. The same normalized loss applies however small the surviving norm. Take stationary time first, then the spatial limit at each cutoff, then the matched limit with convergent means and positive-delay Grams on a total space containing constants and with strongly continuous translations. Comparing two positive delays then sending the first to zero gives a simple vacuum and physical edge at least $\kappa/(qB)$ there. Neither total interacting matching nor the hypotheses at the specified coupling have been proved.

The even massless Bose oscillator grid of SD311 §6, with the zero oscillator removed, has $Z_M-1>.126>10/\sqrt{79}-1$ on this very geometry. Thus **any** strictly positive transfer realizing this list fails (1)'s hypothesis with (5), without invoking any spectator inequality for the comparison. The full massless grid also violates [GA30.5](activation30.md#limits-and-discrimination). A single static extra bit could pass GA30.5 alone but violates the interval bound.

**Decision.** Use the bounded soft count on the earlier circle, retaining the entire opposite side as in (4). Keep the direct SD311 test in parallel because of the large aspect price in (5). The sharp comparison excludes improving the threshold from positivity alone. [Source and replication tests](sources313.md) give a positive two-circle estimator, conditional costs and a remaining Wilson obstruction.
