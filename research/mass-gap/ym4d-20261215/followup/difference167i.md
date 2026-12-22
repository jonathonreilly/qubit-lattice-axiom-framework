# SD167i. The signed corner difference between two sizes

22 December 2026 UTC. OpenAI Codex. Working estimate in [TF167i](floor167i.md) notation. Keep the spectator periods fixed, both at least four, product $B$. Let $m\ge4$ and $d=2m$. The estimates are uniform in both periods and at every $\beta>0$.

## 1. Two positive terms and the difference

With the unaltered Wilson partition $Z_h(x,y)$ in frame $h=1,\sqrt2$ of [DC167i](corner167i.md) write
$$
 p_h(x,y)=\frac{\log Z_h(x,y)}{Bxy},\qquad
 C_h(x)=x^2[p_h(x,x)-p_h(2x,2x)] .
$$
Use frame area in this definition. Write $D$ for $\sqrt2$ and $A$ for $1$. Let
$$
 L_m=\frac1B\log\|G_m\|_2-\frac1{4B}\log Z_D(d,d),\qquad
 E_m=R_{\rm av}(m)-L_m,\qquad V_m=E_m-\tfrac14 E_{2m}.
$$
Then $L_m\ge c_\beta$ by the last calculation of TF. Both terms in $E_m$ are bounded away from zero at fixed coupling. Nevertheless
$$
 E_m=m^2[p_D(d,d)-f_D],\qquad V_m=\tfrac14 C_D(d).
$$
$$
 \frac m8 A_1(4m)\le \frac14 E_m\le V_m\le E_m\le C b m^{1-p}.        \tag{1}
$$
$$
              \frac1{32} C_A(2d)\le V_m\le 2 C_A(d).                 \tag{2}
$$
Here $A_1$ is the axial excess of [PS167i §1](projection167i.md) and $p$ is the exponent of [DP167i (1)](power167i.md). In particular there is no additive corner allowance in (2).

## 2. Proof

The identities use $f_D=2f_A$. The upper on $E_m$ follows from TF, $R_{\rm av}\le R_A(m)$ and DC (2) with the bound on $Q$ in DP §2. For the comparison to $V_m$, in either frame
$$
 \frac14 x^2[p_h(x,x)-f_h]\le C_h(x)\le x^2[p_h(x,x)-f_h].           \tag{3}
$$
Indeed use positive transfer from PS in both directions, as in [AX158i (4)](extend158i.md). With the other length fixed, pressure decreases to its one-axis limit. For eigenvalues $\lambda_i\ge0$, $\sum_i\lambda_i^{2x}\le\|T\|^x\sum_i\lambda_i^x$. Thus $p_h(\infty,y)\ge2p_h(2x,y)-p_h(x,y)$. Take the other length to infinity and apply this inequality in the other direction. Suppressing the frame index,
$$
 f_h\ge 4p(2x,2x)-2p(2x,x)-p(x,\infty)
                 \ge 4p(2x,2x)-3p(x,x).
$$
The opposite side of (3) uses $p_h(2x,2x)\ge f_h$. No mixed derivative is used.

The two finite-volume shifts give
$$
       2p_A(2d,2d)\le p_D(d,2d)\le p_D(d,d)
                         \le 2p_A(d,2d)\le 2p_A(d,d).                 \tag{4}
$$
For the first inequality the periods $(2d,0),(0,2d)$ generate the same lattice as $(2d,0),(2d,2d)$. In the D basis the new periods have coordinates $(d,-d),(2d,0)$. The trace across $d$ steps thus carries a tangential shift by $d$ in a circle of length $2d$. A unitary insertion in a positive trace cannot increase it. This gives $Z_A(2d,2d)\le Z_D(d,2d)$. For the third inequality start with $(d,d),(-d,d)$ and replace the second by $(0,2d)$. Dropping the shift in A gives $Z_D(d,d)\le Z_A(d,2d)$ as in [HS167i §1](uniform167i.md). All the changes are unimodular on the period generators. The factors of two in (4) come from the frame areas.

Now $p_A(2d,2d)\ge p_A(2d,\infty)=f_A+A_1(2d)/(2d)$. By (4), $E_m\ge m A_1(4m)/2$, proving (1). For (2) use (3) on each end of (4) after subtracting bulk. In detail,
$$
  V_m\ge (m^2/2)[p_A(2d,2d)-f_A]\ge C_A(2d)/32,\qquad
  V_m\le 2m^2[p_A(d,d)-f_A]\le 2C_A(d).
$$

## 3. A test without a subtraction of bulk pressures

Write $D_h(x;y)=2\log Z_h(x,y)-\log Z_h(2x,y)$, with transfer across the first length. By exchanging the two directions,
$$
        B C_h(x)=\tfrac12 D_h(x;x)+\tfrac14 D_h(x;2x).              \tag{5}
$$
Each $D_h$ is minus the log purity of $T_y^x/\operatorname{Tr} T_y^x$. Indeed the denominator is squared and the numerator traces the double power, with the same operator at both lengths. This gives a check on the signs and coefficients in the signed difference and two aspect ratios on which to test it. If $A_1(4m)$ has a massless lower of order $m^{-3}$, then (1) gives a lower of order $m^{-2}$ on $V_m$. Conversely a small $A_1$ alone provides no upper here on a contribution which is lost in the long-cylinder limit. The geometry does not supply a decay rate for $V_m$.
