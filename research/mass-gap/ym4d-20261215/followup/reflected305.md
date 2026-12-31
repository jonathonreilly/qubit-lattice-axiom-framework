# RW305. Reflected arcs at every fraction of one Wilson period

31 December 2026 UTC. Working argument supplied by the parallel heat investigation. Uses [PS167i](projection167i.md), [US169i](unequal169i.md), [MT169i §3](moment169i.md) and [RE180i §2](row180i.md). [Controls](reflected305.py). Same-family reading, no independent verification.

## 1. The same two end vectors at every duration

Take isotropic pure four-dimensional Wilson SU(2), probability Haar, action $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face, $\beta>0$. Use the axial frame of PS167i, two spectator periods at least four of product $B$, integers $w,r\ge4$, $n=w+r$. Write $R_l=T_l/\|T_l\|$ for the full transfer at circumference $l$, with integrated time links and both spatial halves. Use PS167i's log top per spectator site less bulk $A(l)$, and MT169i's log squared open rectangle cost $P=P_1(w,r)$ and adjacent trace cost $Q=Q_1(w)$ with bulk subtracted. Put
$$
 H=w A(n),\quad U=w A(2r),\quad V=w A(2w),\quad D=V+U-2H,\quad
 E=(2Q+P+5U-12H)/5+C\log(1+\beta)
$$
for a sufficiently large absolute constant. For any real unit $f$ in $R_n\ge e^{-Be/w}$ with $e\ge0$, put $D'=D+2e$, $E'=E+12e/5$.

Fix the two junction spectator arrays $\xi$ at one row and write the section as a Hilbert–Schmidt matrix $F_\xi$ between its remaining $w,r$ lists. On the doubled circumferences form
$$
           C_w(\xi)=\sqrt{F_\xi F_\xi^*},\qquad
           C_r(\xi)=\sqrt{F_\xi^* F_\xi}.
$$
Reflect the second arc with reversal and inversion. Each resulting row keeps the two junction arrays once, with their original Haar measures. The vectors are units after integrating the pins, since each squared section norm is $\|F_\xi\|_2^2$. Define $X_j=\langle C_w,R_{2w}^j C_w\rangle$ and $Y_j=\langle C_r,R_{2r}^j C_r\rangle$. For every integer $1\le j\le w$,
$$
 \boxed{\quad e^{-BjD'/w}\le X_jY_j,\qquad
        X_j\le e^{-Bj(D'-E')/w},\qquad Y_j\ge e^{-BjE'/w}.\quad}      \tag{1}
$$
For even $w$ take the spectral probability $\mu$ of $-w\log R_{2w}/B$ in $C_w$, allowing infinity for the kernel. For every $h>0$,
$$
 \boxed{\quad \mu([D'-h,D'+h])\ge e^{-BE'}
           [1-(1+e^{BE'})e^{-Bh/2}]_+^2,\qquad
          \mu(\{0\})\le e^{-B(D'-E')}.\quad}                         \tag{2}
$$
In particular the left assertion forces a nonzero excited level when the lower is positive and $h<D'$. It gives no exclusion below the displayed window.

## 2. Folding and paying for the singular bands

At each pair of end pins split the end matrices by square roots of their singular values as in US169i §1. For any duration $j$, Cauchy on the common long joins and column indices bounds the cylinder pairing by the product of the two second norms. Each squared norm folds into a circumference $2w$ or $2r$ cylinder: the paired column maps yield precisely the square roots above, including signs in the original factorization. The junction weights recombine into the two half actions. Integrate the two pin tuples by Cauchy, without releasing or discretizing them. With bulk removed this gives
$$
              e^{2Bj(H-e)/w}\le e^{Bj(V+U)/w} X_jY_j .
$$
One may truncate singular expansions in second norm and pass by continuity of the paired columns in fourth norm. This is the first comparison in (1).

For $X_w$ use $t$ copies, $L=tB$, $b=\log(1+\beta)$. On each section of $f^{\otimes t}$ divide by the original second norm, split singular values by size, then restore that section norm. Zero sections stay zero. For the full vector $g$ on one band set $\gamma=\|g\|^2=\langle g,f^{\otimes t}\rangle$. If the section ranks are at most $e^{Ls}$, the bulk-subtracted squared wide norm integrated over pins is at most
$$
                   \gamma\exp[L(Q/3+s/6+Cb)] .
$$
Indeed MT169i §3 with PS167i (4) applies to these joint column factors at fixed pins. The squared norm scales by the product of the two **band** section norms, whose integral is at most $\gamma$ by Cauchy. For a band of normalized singular values in $(e^{-L(z+1/L)/2},e^{-Lz/2}]$ use $s=z+1/L$. The narrow squared norm is at most $\exp[L(P-z)]$ by the open estimate in US169i (2), using the two **original** section norms. The cylinder pairing has lower $e^{L(H-e)}\gamma^2$ by the product band projection in RE180i (2). Thus by Cauchy
$$
        \gamma\le \exp[L(5/18)(s_0-z)+O(Lb+1)],\qquad
                   s_0=(2Q+6P-12H+12e)/5 .
$$
Keep an initial part above $e^{-Ls_0/2}$, of rank at most $e^{Ls_0}$ or empty. Sum the remaining bands at $z=s_0+k/L$, $k\ge0$. The wide square root is the sum of its band square roots by sectionwise singular orthogonality. Its transfer seminorm costs at most the sum of their seminorms. Relative to $\exp[L(Q/6+s_0/12)]$, the $k$th term costs at most $e^{O(Lb+1)}e^{-k/18}$ since $1/12-5/36=-1/18$. The unsplit square root on $t$ copies is exactly the product of the original ones. Take logs per $L$ and send $t\to\infty$:
$$
                V+B^{-1}\log X_w\le Q/3+s_0/6+Cb .
$$
This is the required upper at $w$ after adjusting $C$. Spectral Jensen gives $X_j\le X_w^{j/w}$. Now (1) follows, in particular $E'\ge0$.

For (2) put $Z=\exp[-B(z-D')/2]$ on the spectral variable $z$. By (1) and $Y_{w/2}\le1$ we have $\mathbb E Z\ge1$, $\mathbb E Z^2\le e^{BE'}$. Above the window the first moment costs at most $e^{-Bh/2}$, below it at most $e^{-Bh/2}\mathbb E Z^2$. Use Cauchy inside. The atom bound follows directly from $X_w$.

## 3. A test of saturation on the same circumference

Use $a=1-p$, $u$ and the function $D_a$ of [SH170i (1),(5)](heat170i.md). At fixed $\beta$ suppose the coefficient $\Gamma_1$ there is positive. Use either fixed spectators or the spectator-first limits for the costs in [SC170i (1)](signed170i.md). Put $W=\Gamma_1 w^a$. At $r=\lfloor vw\rfloor$, $0<v<1$, with $e=0$,
$$
        D/W\to d(v)=1+v^{-p}-2[2/(1+v)]^p,\qquad
        E/W\to D_a(v)/5.
$$
Indeed the three terms in $D$ follow from SH170i, while $P/W\to(1/v-1+2/a)v^a$ and $2Q/W\to(1+2/a)/(2^a-1)$ by SC170i. Strict convexity of $x^{-p}$ gives $d(u)>0$. Differentiating gives $d'(u)<0$ for $u<1$. But $D_a(u)=D'_a(u)=0$.

For small fixed $\eta>0$ choose finitely many aspects in $u+[\eta,2\eta]$. For sufficiently large $K$ independent of $\eta$, then sufficiently large even $w$, (2) forces the spectrum in $z/W$ to meet every radius-$K\eta^2$ window about their respective $d(v)$. In fact the error $E/W$ is $O(\eta^2)$ for the finite list, so take $h/W$ more than twice that upper with a fixed positive multiple of $\eta^2$ to spare. In the spectator-first order take the list first, then at each sufficiently large width approximate all its costs by the same sufficiently large spectators. These tests all use **one** $R_{2w}$. With pitch $C_1\eta^2$ and sufficiently large $C_1$, the windows are disjoint by the nonzero slope. Thus saturation cannot be explained by a single isolated level in this window.

There is also an upper without assuming saturation. At $r=\lfloor uw\rfloor$ the proof of [SV180i §4 (6)](variation180i.md) bounds the entire numerator $2Q+P+5U-12H+O(\log(2+\beta))$ there, before using the Rényi difference. Hence $E/w^a$ obeys both sums of SV180i (4) in place of $Z_w$: its sum with weights $1/w$ is at most $C\log(2+\beta)$ and the sum of the $3/2$ powers of its dyadic maxima is at most $C\log^{3/2}(2+\beta)$. This uses fixed coupling and common spectators across widths. At $e=0$, (1) bounds both $-w\log Y_j/(Bj)$ and $D+w\log X_j/(Bj)$ between zero and $E$ at all these durations.

**Controls and decision.** With $BD=\log 4$ the point mass at $D$ has $X_w=1/4$ and $X_{w/2}=1/2$. The mixture of mass $1/5$ at zero and $4/5$ at $2D$ has the same terminal value and $X_{w/2}=2/5$, violating the midpoint requirement for $e=0$. An arbitrarily weak additional slow sign can still reverse a waited ratio at negligible absolute cost in one selected reading. A sign of energy $2\pi m/s$ fails the uniform physical margin as $s/m\to\infty$, while a fixed positive energy passes it. Neither comparison is a Wilson construction. Pursue a lower on the deficit $E$ consuming a fixed fraction of the SH170i scale, or a missing window using the actual doubled transfer. The conditional spectrum restriction is not a gain in the heat exponent and does not imply GA30.5. Keep the full physical comparison separate.

**Attribution.** Souvik Dutta and Thomas Faulkner, [A canonical purification for the entanglement wedge cross-section (1.1)–(1.2)](https://arxiv.org/pdf/1905.00577#page=3), use the positive square root as a vector with its original marginal. Only the real Hilbert–Schmidt calculation above is needed. Cosma Shalizi, [Advanced Probability II, Theorem 470, (31.27)–(31.31)](https://www.stat.cmu.edu/~cshalizi/754/notes/all.pdf#page=285), uses an independent-sample tilt and a strong law. Here two moments suffice at finite size. Main and open-PR searches for Wilson Schmidt reflected cap, Wilson tilted transfer Gram and Wilson purification found no matching result in the returned material.
