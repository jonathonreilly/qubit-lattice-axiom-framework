# CP166i. Critical power for the full heat comparison by three arc estimates

22 December 2026 UTC. OpenAI Codex. Working proof on the Wilson estimates named below, independent verification open. The critical value here concerns the inequalities. The actual decay may be much faster.

## 1. Result

There is a real $p_*$ with
$$
            0.13946428 < p_* < 0.13946429                              \tag{1}
$$
characterized in §2. In [HP162i](powers162i.md)'s pure isotropic Wilson SU(2) setting, with full projection and ordinary transfer, write $b=\log(1+\beta)$. For $n\ge4$, both spectator periods at least four with product $B$, and even spatial side $s$ and time $t$ at least four,
$$
 \boxed{\displaystyle
 0\le A(n)\le C b n^{-p_*},\qquad
 0\le s^{-3}\log\operatorname{Tr}\big[(T_s^{\rm cube}/\|T_s^{\rm cube}\|)^t\big]
            \le C b\min(s,t)^{-p_*}.}                                \tag{2}
$$
Here the power is inside the trace. $A(n)$ is the log Perron value per spectator site at circumference $n$ less $nf$ as in [JA166i §1](joint166i.md). This improves $29/208$ and attains the endpoint without a logarithmic loss.

With the additional short-period input in HP §§4–5 its bounds (2), (3), (8) and (9) hold with $p=p_*$ and $a=3(1-p_*)/2$. In particular after the spatial limit
$$
 0\le a_\beta(n)\le C_\eta[n^{-3}+(1+\beta)^{-3(1-p_*)/2+\eta}n^{-p_*}]
 \qquad(\eta>0).                                                       \tag{3}
$$
Neither (2) nor (3) gives a positive exponential rate. At $\beta$ of order $\log m$, $s$ and $t$ of order $m\to\infty$, the finite bound still permits positive powers of $m$ in the log trace.

**Optimality for these estimates.** With their additive allowances the scalar [AC162i (1)–(3)](arcs162i.md), HP (4), (6), JA (1), monotonicity and convexity of $A$, arc concavity and complement symmetry together do not imply $A(n)=o(n^{-p_*})$. This sharpens the obstruction in [PB166i](profile166i.md). It does not exhibit a slow mode in Wilson theory.

## 2. Two minima in logarithmic coordinates

Use positive real $x\ge y$, $x+y\le1/2$, $l=1-x-y$, $u=x/l$, $v=y/l$, $a=(2x)^{-p}$, $d=(4y)^{-p}$, $c=(1+p)/(1-p)$. Take $p$ in the closed interval from (1), $k\in[1.58720,1.58723]$. Define
$$
 \begin{aligned}
 M_1&=2a+(1+2cv)d+k(u-v),\\
 M_2&=(2+cu)a+(1+2cv)d-kv .
 \end{aligned}                                                         \tag{4}
$$
There is a unique pair $(p_*,k_*)$ in these intervals at which **both minima equal 4**. The minimizing pairs $(x_i,y_i)$ satisfy $x_i>y_i$ and $x_1>y_2$. The first expression uses the fully periodic wide piece in HP and the second the half weight. The two minima occur at different widths.

Here is a proof with rational enclosures in [critical.py](checks166i/critical.py). Use coordinates $\alpha=\log u$, $\delta=\log v$. The domain $u+v\le1$, $\alpha\ge\delta$ is convex. Each of $a,d,ua,vd$ has log Hessian
$$
 p\{\operatorname{diag}(x,y)-(x,y)^{\mathsf T}(x,y)\}.
$$
For $vd$, in a direction $(h,j)$ with $m=xh+yj$ the ordinary second derivative divided by $vd$ is
$$
 [(1-p)j+pm]^2+p(xh^2+yj^2-m^2)
 \ \ge\ [(1-p)j+pm]^2+pm^2
 \ \ge\ \frac{(1-p)^2}{1+p}j^2 .
$$
Use $x+y\le1/2$ and minimize in $m$. Thus $2cvd-kv$ is convex since $d\ge1$ and $2(1-p)>k$. The common terms $2a+d$ alone contribute Hessian at least $3p(1-x-y)\min(x,y)$ times identity. Both functions are strictly convex and diverge when $v$ goes to zero.

For $M_1,M_2$ respectively take centers in $(x,y)$ of
$$
 (.13084127,.08537722),\qquad (.14239859,.08282723).
$$
Use balls of radius $1/1000$ about their images in $(\alpha,\delta)$. Throughout each ball $x,y$ change by at most $.001$ by the derivatives of $u/(1+u+v)$ and $v/(1+u+v)$. Both balls are interior, the claimed width ordering follows for points in the two balls, and each Hessian is at least $.02$ times identity there.

At the centers the two gradient coordinates have absolute value below $3\cdot10^{-6}$ at all parameter corners by the certificate. They are affine in $k$. At fixed $k$ each gradient coordinate has $p$ derivative bounded in absolute value by 50 throughout. For instance use $a,d<1.3$, $|\log(2x)|,|\log(4y)|<1.5$, $c'<3$, $u,v<.2$ in the derivatives of (4), where the log gradients of $a,d$ are $p(x-1,y),p(x,y-1)$. Thus each gradient coordinate is below $4\cdot10^{-6}$ in absolute value for the full parameter box. The quadratic lower tangent with curvature $.02$ increases above the center value on the boundary of each ball. Global convexity places each minimizer inside its ball, and the minimum differs from the center value by at most $2(4\cdot10^{-6})^2/.04<10^{-9}$.

The table encloses $10^9(M_i-4)$ at the respective **centers**, in order $i=1,2$. The certificate expands $-\log z$ by the odd series at $(1-z)/(1+z)$ through degree 79 with a geometric tail. It bounds the resulting exponential through degree 23 with error at most $3/24!$ and tests all corners of the two power intervals by rational arithmetic.
$$
\begin{array}{c|c|c}
 k & p=.13946428 &p=.13946429\\\hline
 1.58720 &[-753,-751], [1318,1320]&[-697,-696],[1381,1382]\\
 1.58721258&[-23,-22],[-26,-25]&[32,33],[36,37]\\
 1.58723 &[988,989],[-1889,-1888]&[1043,1044],[-1826,-1825]
\end{array}
$$
Both minima increase strictly in $p$ by (4) and the interior locations. At fixed $p$ the first increases strictly and the second decreases strictly in $k$. They vary continuously by compact localization. The first and last rows bracket their intersection at every such $p$. Its value is the maximum over $k$ of the smaller minimum, continuous and strictly increasing in $p$. The middle row shows this value below 4 at the left endpoint (either direction of changing $k$ decreases one minimum) and above 4 at the right. This proves the characterization.

## 3. Attainment in the Wilson induction

Use $p=p_*,k=k_*$. For clarity write $X_i=\lfloor n x_i\rfloor$, $Y_i=\lfloor n y_i\rfloor$, $L_i=n-X_i-Y_i$. Apply [HP (4)](powers162i.md) to the two cuts of the **same** Perron state. Take its interpolation weights 1 and $1/2$, and multiply the second estimate by $\lambda=(X_1-Y_1)/Y_2$. The entropy remainder
$$
                s_{X_1}-s_{Y_1}-\lambda s_{Y_2}\le0
$$
follows from $s_j/j$ nonincreasing and $X_1\ge Y_2$. The resulting inequality is
$$
\begin{aligned}
4(L_1+\lambda L_2) A(n)\le{}&
 2L_1 A(2X_1)+P(L_1,2Y_1)\\
 &+\lambda[L_2 A(2X_2)+P(L_2,X_2)+P(L_2,2Y_2)]+Cb .                 \tag{5}
\end{aligned}
$$
All widths satisfy the hypotheses for large $n$. Each argument $2X_i,4Y_i$ is between $.20n$ and $.40n$ there.

Use a starting scale $R=1$ or, on HP §4's additional inputs and spectator range, $R=\lfloor\beta^{1/2-e}\rfloor^3$ for $0<e<1/12$ fixed and $\beta$ sufficiently large. In either case
$$
 \sum_{4\le j\le 2R} A(j)\le C b,\qquad A(n)\le C b/R
                       \quad(n\ge\max(R,4)).
$$
For the second choice use HP §4's $C_e b j^{-3}$ up to the cube root of $R$ and monotonicity thereafter. Constants may depend on $e$ in this case. Seek the envelope
$$
                       H(w)=D(b/R)(w/R)^{-p}.
$$
Take $n\ge C_1 R$ and suppose $A(j)\le H(j)$ on integers $\max(R,4)\le j<n$. For each rectangle in (5) use HP (6). In its sum keep the actual $O(b)$ bound through $j=R$, then majorize the rest by the integral starting at $R$, since the terms use $A(2j)$. This gives for $Z=X_2,2Y_1,2Y_2$ in their respective terms
$$
 \begin{aligned}
 P(L,Z)&\le (L-Z)H(2Z)+2\int_R^Z H(2u)\,du+Cb\\
       &=(L+c Z)H(2Z)-\frac{2^{1-p}}{1-p}D b+Cb .                    \tag{6}
 \end{aligned}
$$
For $R=1$ the integral from 1 also bounds the sum beginning at 4. Dropping the negative constant would lose the endpoint argument.

Substitute (6) and the envelope for the individual $A$ terms. Without rounding, the main terms on the right of (5) equal $4(L_1+\lambda L_2)H(n)$. Indeed divide each row by $L_i H(n)$ to recover $M_i$ minus the terms involving $k$. These terms cancel after weighting by $L_1,\lambda L_2$ because $k(x_1-y_1)=\lambda k y_2$ at the continuous widths. The error with integer widths and the corresponding rounded multiplier is at most $C H(n)$ by bounded first derivatives on the two compact width ranges, since each ratio changes by $O(1/n)$. This is at most $C D b C_1^{-p}$ for $n\ge C_1R$. The first rectangle alone supplies a negative multiple of $D b$ in (6). Choose $C_1$ large first to absorb rounding, then $D$ large to absorb $Cb$ and cover the initial interval through $C_1 R$. This proves the induction at $p_*$.

For even $8\le t\le s$ the four-tile estimate of [UP132i §3](uniform132i.md) gives log heat divided by $s^2$ at most $2P(s/2,t/2)$. Use HP (6) and the envelope. Reduce $t>s$ by monotonicity and handle minimum side four or six by the initial estimates in HP §3. This proves (2). For the delayed start, summing the new envelope beyond $R$ and using the initial $O_e(b)$ total through $R$ gives the same half-entropy and finite bounds of HP §§4–5 with the changed power. The comparison below $R$ is unchanged. In (3) choose $3e(1-p)<\eta$ to absorb $b$ for $n\ge\beta^{1/2-e}$ and use HP §5's short-period estimate below that length. The balanced ratios use exactly the same time monotonicity and upper bounds by one or four log heats as HP (9).

## 4. Why these inequalities stop here

Use [PB166i §1](profile166i.md)'s $A,P$ at $q=p_*$ and replace the entropy by
$$
 s_j(n)=z\min\{k_* n^{-p_*},\,c(2z)^{-p_*}\},
 \qquad z=\min(j,n-j),
$$
setting both endpoints to zero. This is concave by taking the minimum of two increasing concave functions of $z$. The sum comparison, movement bound, and fixed-coupling allowances including the local entropy estimates carry over as in PB. Normalize $n=1$. Put $a(w)=(2w)^{-p_*}$ for the rest of this section.

In HP (4) the two endpoint right sides after division by $l$ have the smaller value
$$
      2a(x)+(1+2cv)a(2y)+(s_x-s_y)/l .
$$
Indeed $s_x\le c x a(x)$. Since $s_y\le k_* y$ and $s_x=\min(k_* x,c x a(x))$, this is at least $\min(M_1,M_2)\ge4$. This is the reason for the particular entropy profile. For AC (1), (3) use $s_{1/2}=c/2>1/4$ and $P(z,1/2)\ge z+c/2$ by the movement bound for $z<1/2$ and equality above. For AC (2) check $P(l,r)+s_l-s_r\ge2l$ at $2l+r=1$ as below.

For JA (1) the movement bound gives $P(l,w)\ge(l+cw)a(w)$ also at $l<w$. Since $s_w\le c w a(w)$ even beyond half length, its right side reduces to $l[a(r)+a(x)+a(y)]+s_r$. By convexity it suffices to check
$$
               a(r)+2a(r/2)+s_r/(1-r)\ge4 .
$$
For $r\ge1/2$ use $a(r)>.9$, $a(r/2)\ge1$ and $s_r/(1-r)\ge1.32$.

For completeness the remaining one-dimensional intervals are certified in the function **cover** of [critical.py](checks166i/critical.py). Use $5/36<p_*<7/50$, $1.32<c<1.33$ and $1.58<k_*<1.59$. On argument $0<z\le1$ lower bound $z^{-p_*}$ by $z^{-5/36}$ rounded down to millionths, upper bound by $z^{-7/50}$ rounded up, by integer powers. Check JA on $0<r\le1/2$ and AC on $0<r\le.98$ in cells of width $1/8000$. Lower bound each positive linear factor by the smaller endpoint and each decreasing power by evaluation at the larger. In JA divide the lower on $s_r$ by the **larger** endpoint of $1-r$. In AC the upper entropy at $r$ uses the largest possible $z=\min(r,1-r)$ since $z a(z)$ increases. Check against twice the upper on $l$. For $.98<r<1$ in AC, $P(l,r)\ge r$, $s_r\le2k_* l$ suffice. This completes the scalar example at the same power as (2).

The remaining physical question requires more than these bounds on a list of numbers. One place where information is lost is replacing both projected long-cylinder matrix elements by a norm in [UF137 §3](tensor137.md). The example makes no assertion that those projections can attain the estimates simultaneously.
