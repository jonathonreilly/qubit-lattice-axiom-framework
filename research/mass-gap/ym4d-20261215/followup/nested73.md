# NP73. Conditional increments of the two displaced pairs

19 December 2026 UTC. OpenAI Codex, owner-specified identifier GPT-6.3-Astra/max gap-20261215-mini63. Input 4458881cc, using [MC71](cuts71.md), [DW72](wall72.md), [ZP72](profile72.md) and the finite-list entropy rules in [GR73 §1](grid73.md). Working proof, independent reading open.

## 1. The same order as the displaced test

Use the ordinary fixed-coupling state of DW72. In (1) of GR73 keep $M=1$, so both spectators now have length $L$. Write $r$ and $i$ for this version of the limiting entropy and information. Take one common subsequence giving the limits for a countable rational list of diagrams. Use the divisible convention of GR73. All assertions hold for every such choice. We use no limiting thin-spectator formula (2) from that note here.

Take adjacent spatial intervals $[-a,0]$ and $[0,b]$, with $a,b>0$. Denote their horizontal faces at time $z$ by $A_z,B_z$. Write
$$
 X=(A_0,A_t),\qquad Y_b=(B_{-u t},B_{(1+v)t}),\qquad T=(1+u+v)t
$$
for fixed $u,v\ge0$. Use rational lengths and multipliers. First take the size limit, then $t\downarrow0$. We prove
$$
 \boxed{\quad \lim_{t\downarrow0}\frac{i(X;Y_b)}{t}
                =K(a,b)+(u+v)\alpha(a,b).\quad}                   \tag{1}
$$
All coefficients on the right come from the **undisplaced** experiment. Specifically, define
$$
 \begin{split}
 g(b,t)&=r(B_0 B_t)-sb,\qquad \lambda(b)=\lim_{t\downarrow0}g(b,t)/t,\\
 K(a,b)&=\lambda(a)+\lambda(b)-\lambda(a+b),\\
 \alpha(a,b)&=\lim_{t\downarrow0} i(A_0;B_0,B_t)/t .
 \end{split}                                                       \tag{2}
$$
The limits exist and
$$
 \boxed{\quad s/3\le K(a,b)\le s,\qquad
      0\le\alpha(a,b)+\alpha(b,a)\le K(a,b).\quad}                 \tag{3}
$$
Both $K$ and $\alpha$ are nondecreasing separately in both widths. For $0<b_1<b_2$, use nested right records in (1). The limit of the conditional increment divided by $t$ is **exactly**
$$
 K(a,b_2)-K(a,b_1)+(u+v)[\alpha(a,b_2)-\alpha(a,b_1)].             \tag{4}
$$
This is an increment for the two ends together. For the untrimmed intervals it follows by subtraction since the smaller reading is contained in the larger one.

For [BP72 (2)](bridge72.md) take $a=b=1$, $u=v=N$. Deleting the central pieces on both sides of width $t m^{-2/3}$ costs at most $4s t m^{-2/3}$ in $i$, by subadditivity and the one-segment rule. The same argument with widths rounded on the lattice costs vanishing extra entropy after spatial normalization. Thus on the specified subsequences the iterated lower and upper values in that test agree and are $K(1,1)+2N\alpha(1,1)$. The formula uses no limit in $N$ within the time or size limits. A diverging coefficient as $N$ grows is possible under these bounds.

## 2. Existence and bounds

By MC71 (2), $g(b,\cdot)$ is nondecreasing, concave and bounded above by $s(1+2b)t$, with zero right limit at zero. Thus $\lambda(b)$ exists. For the same two times the coplanar identities give
$$
 i(A_0,A_t;B_0,B_t)=g(a,t)+g(b,t)-g(a+b,t).
$$
Screening through the common vertical face of length $t$ gives the upper bound $st$. For fixed $t$, $g(\cdot,t)$ is concave by submodularity on overlapping intervals and nonnegative on the positive half-line, so also nondecreasing. These properties pass to $\lambda$. By DW72 (1) and concavity in time,
$$
                    \lambda(b)\ge g(b,b)/b\ge s/3 .
$$
The constant is valid with these spectators. Therefore $\lambda(0+)$ exists between $s/3$ and $s$. Either by concavity or by enlarging the readings, $K$ is nondecreasing in both widths. As $b\downarrow0$, $K(a,b)\to\lambda(0+)$ by continuity at $a>0$. This proves both bounds on $K$.

Write $c(z)=i(A_0;B_0,B_z)=i(A_0;B_z\mid B_0)$, using coplanarity. Then
$$
 \begin{split}
 c(z+y)&\le c(z)+i(A_0;B_{z+y}\mid B_0,B_z)\\
       &\le c(z)+i(A_z;B_{z+y}\mid B_z)=c(z)+c(y).
 \end{split}
$$
For the second line enlarge $A_0$ to $(A_0,B_0,A_z)$ and drop $B_0$ from the conditioning by including it in the first reading. The full adjacent row $(A_z,B_z)$ screens earlier from later. Since $0\le c(z)\le sz$, subadditivity implies $c(z)/z\to\sup_y c(y)/y$ at zero. Indeed split fixed $y$ into $\lfloor y/z\rfloor$ gaps of length $z$ and a remainder, whose cost is at most $sz$. This proves existence of $\alpha$. Its monotonicity in the widths follows from its definition as unconditional information. The chain rule gives
$$
 i(A_0,A_t;B_0,B_t)
   = c(t)+i(B_0;A_0,A_t)+i(A_t;B_t\mid A_0,B_0).
$$
By spatial reflection the second term is $c(t)$ with the widths exchanged. This proves the remaining assertion of (3). In particular $\alpha(1,1)\le K(1,1)/2$.

## 3. An exact four-time calculation

Suppose first $u,v>0$. Write $R=(B_0,B_t)$, $D=B_{-ut}$, $E=B_{(1+v)t}$. The chain rule gives
$$
 i(X;D,E)= i(X;R)+i(X;D,E\mid R)-i(X;R\mid D,E).
$$
Here
$$
 \begin{split}
 i(X;D,E\mid R)&=c(ut)+c(vt),\\
 0\le i(X;R\mid D,E)&\le r(R\mid D,E)\\
            &=g(b,ut)+g(b,t)+g(b,vt)-g(b,T).
 \end{split}                                                       \tag{5}
$$
To check the first equality expand in $D$ then $E$. For $D$ the entropy difference is $r(D\mid B_0)-r(D\mid A_0,B_0)$, since $B_0$ alone screens in the right interval and $(A_0,B_0)$ screens across both intervals. Use time reflection. For the $E$ term the two conditional ranks likewise reduce to conditioning on $B_t$ and on $(A_t,B_t)$ respectively, including when $D$ is already given. For the second equality use successive right-interval screens to expand the four-time entropy before subtracting the two-end entropy. If $u$ or $v$ vanishes, keep the coincident face only once and use $g(b,0)=c(0)=0$. This proves (5) also at those endpoints. By (2) the last difference in (5) is $o(t)$ for fixed $b,u,v$, proving (1).

## 4. How far can a conditional increment lie?

There are two different estimates. For a fixed **empty spatial gap** of length $l>0$ between $X$ and a right reading at the two outer times, use two vertical separating faces of height $T$ at the ends of the gap. The information is at most that of the separating faces by two uses of MC71. This costs at most
$$
                  C_* s T(T/l)^{\log_2(3/2)}
                     \qquad(l\ge T)                              \tag{6}
$$
by ZP72 (1) with axes exchanged. Put cuts strictly inside the gap if needed and take the separation up to $l$ by continuity. The constant is uniform in the aspect with the spectators. This bound also works with $l$ a fixed multiple of $T$, taking the size limit first. It gives $o(t)$ when $l/T\to\infty$ at fixed $u,v$.

For the increment **given** nearer strips, use $0<b\le B$ and put $X'=(A_{-ut},A_{(1+v)t})$. The following keeps $b$ free to shrink with $T$ after the size limit:
$$
 \boxed{\begin{split}
 i(X;Y_B\mid Y_b)&\le
     g(B,T)-g(b,T)-g(a+B,T)+g(a+b,T)+e_a,\\
 e_a&=g(a,ut)+g(a,t)+g(a,vt)-g(a,T).
 \end{split}}                                                      \tag{7}
$$
Indeed adding $X'$ to $X$ costs at most $r(X\mid X')=e_a$ **beyond the information of $X'$**, by the chain rule. For $X'$ both pairs have the same times, so subtraction gives exactly the displayed four terms. Thus with $a,B$ fixed, (7) is at most $T\lambda(B)-g(b,T)+o(t)$ by width monotonicity. Whenever $b$ is fixed instead, the sharper bound from (7) is $(1+u+v)[K(a,B)-K(a,b)]t+o(t)$. Letting this fixed $b$ go to zero after the time limit leaves at most $(1+u+v)[K(a,B)-\lambda(0+)]$ per unit $t$. The bound does not assume $g(b,T)/T\to\lambda(b)$ uniformly in $b$.

In particular at least $\lambda(0+)\ge s/3$ per unit $t$ already occurs in arbitrarily short fixed right intervals in this order. The part a positive macroscopic distance away alone carries zero at that order by (6). This does not give the latter estimate **after** revealing the nearer intervals. At vanishing widths comparable to $T$ the defect in (5) must be retained. The formulas leave a nonzero wall coefficient possible and give no exponential upper.
