# HP162i. Two cuts of the same state and a longer pressure window

22 December 2026 UTC. OpenAI Codex. Working estimates for the pure isotropic four-dimensional Wilson SU(2) integral. Independent checks open. Use [AC162i §1](arcs162i.md) conventions throughout. The two spectator periods have product $B$ and are each at least four. The transfer includes all normal integrations, the gauge projection and both spatial half weights. Write $b=\log(1+\beta)$, $\beta>0$, and
$$
 p=\frac{29}{208},\qquad c=\frac{1+p}{1-p}=\frac{237}{179},
 \qquad a=\tfrac32(1-p)=\frac{537}{416}.
$$
Here $p$ is a decay exponent. For the spatial cube of even side $s$ let $g_s(t)$ be the log of the full trace of the $t$th power of its ordinary transfer divided first by its actual Perron value.

## 1. Bounds

Using the rectangle and entropy inputs of [UF137 §§1–3](tensor137.md), uniformly in the spectators,
$$
 0\le A(n)\le C b n^{-p},\qquad
 0\le g_s(t)/s^3\le C b\min(s,t)^{-p}.                               \tag{1}
$$
Here $n\ge4$ is integral and $s,t\ge4$ are even. The exponent exceeds $5/36$ by $1/1872$. With the additional short-period input [SQ160i (1)](pressure160i.md), take $0<e<1/12$ fixed, $\beta$ sufficiently large depending on $e$, and put
$$
             M=\lfloor\beta^{1/2-e}\rfloor,\qquad K=M^3.
$$
For **each** spectator period at least $M$,
$$
 \begin{aligned}
  A(n)&\le C_e b
   \begin{cases}
     n^{-3},&4\le n\le M,\\
     K^{-1},&M\le n\le K,\\
     K^{p-1}n^{-p},& n\ge K ,
   \end{cases}\\
  s_{n/2}&\le C_e b\left[1+(n/K)^{1-p}\right]\quad(n\text{ even},\ n\ge8).
 \end{aligned}                                                       \tag{2}
$$
Thus through $K$ the half-circle entropy of the true top state costs at most $C_e B\log(1+\beta)$ in nats, independent of the length of the circle. Also, for $q=\min(s,t)\ge M$,
$$
              g_s(t)/s^3\le C_e b K^{-1}\min(1,(K/q)^p).              \tag{3}
$$
These are upper bounds. The extension to $K$ does not extend the relative partition asymptotic in SQ.

## 2. Keep the signed entropy until after adding the cuts

For integers $x\ge y\ge4$, $L\ge x+y$, $n=L+x+y$ and any $0\le u\le1$, one has
$$
 4L A(n)\le 2[u L A(2x)+(1-u)P(L,x)]+P(L,2y)
                 +(2u-1)s_x-s_y+Cb .                                \tag{4}
$$
Here $s_j$ is entropy **divided by** $B$ on $j$ complete positions of the Perron vector at $n$. This is the estimate before fixing the interpolation weight in UF137. For precision, on $d$ copies use AC §3's typical projections for these three arcs and their initial arrays. This can be done directly on the true state with finite entropies there. One can equally use the same finite compression for both cuts as in UF137 §3, combine before removing it, and dispense with convergence of compressed entropies.

Here is the accounting on the true state. The pairing of the approximating ends is at least $(1-o(1))\exp(d L F_n)$. At fixed pins after normalized evaluation use UF137 (6), with one square and two rectangles. The square costs $dB(fL^2+Cb)$ in log apart from its sliced end norms. The four sums under the square root there have the following upper log costs per $dB$, up to $Cb$ and errors tending to zero with the typical band width:
$$
 \begin{array}{c|c}
 W& -s_x/2\\
 V& -s_y/2\\
 C&2fLx+\min(P(L,x),L A(2x)+s_x)\\
 D&2fLy+P(L,2y)/2 .
 \end{array}
$$
Indeed $s_L=s_{x+y}\ge s_x\ge s_y$ by purity and cyclic concavity. This gives the first two rotation bounds. The $C$ sum is the full squared integral bound by Bessel or the folded $2x$ cylinder with two end projectors of second norm at most $\exp[d(Bs_x+\epsilon)/2]$ each. The $D$ sum uses both end matchings in UF137 (3) and the common rotation for $D,W$ there. No rank of the $y$ support survives. Restoring pins costs $O(b)$ per $dB$ by the one-array bound. Take weight $u$ on the folded term, divide the four log costs by two, subtract $fLn$, let $d$ increase then $\epsilon$ decrease to zero and multiply by four. This proves (4).

Take $h=\lfloor n/120\rfloor\ge1$ and use the following two rows, with the displayed multipliers applied to (4).
$$
 \begin{array}{c|c|c|c|c}
 x&y&L&u&\text{multiplier}\\\hline
 16h&10h&L_1=n-26h&1&1\\
 17h&10h&L_2=n-27h&1/2&3/5
 \end{array}
$$
The first row keeps the full periodic estimate. The second discards the coefficient of $s_{17h}$ exactly. The remaining $s_{16h}-\tfrac85 s_{10h}$ is nonpositive by strong subadditivity on successive translates, which makes $s_j/j$ nonincreasing from $s_0=0$ [as in TC136 §2](tensor136.md). The two arguments use one state at the same $n$ but do not require projections for different cuts to commute. Consequently
$$
 \begin{split}
 4(L_1+\tfrac35L_2)A(n)\le{}&2L_1 A(32h)+P(L_1,20h)\\
      &+\tfrac35[L_2 A(34h)+P(L_2,17h)+P(L_2,20h)]+Cb .              \tag{5}
 \end{split}
$$

## 3. Closure of the power estimate

For $X\ge Y\ge4$ use [UP132i (3)](uniform132i.md),
$$
     P(X,Y)\le(X-Y)A(2Y)+2\sum_{j=4}^{Y} A(2j)+Cb .                   \tag{6}
$$
If earlier terms have envelope $D j^{-p}$, then
$P(X,Y)\le D(2Y)^{-p}(X+cY)+Cb$ for $2Y<n$ by integration of $j^{-p}$ from zero. The same conclusion with a changed additive constant holds if an initial segment, ending strictly before $2Y$, is covered instead by a total $O(b)$. All arguments on the right of (5) after (6) are at most $40h$.

Put $U=(15/4)^p$, $V=3^p$, $W=(60/17)^p$. After division by $4(L_1+3L_2/5)$ the limiting coefficient of $D n^{-p}$ is
$$
 R(p)=
 \frac{188U+(94+20c)V+\tfrac35[(186+17c)W+(93+20c)V]}
      {4(94+\tfrac35\,93)}
 <\frac{536262155739}{536284000000}<1 .                             \tag{7}
$$
For the first strict inequality, upper millionths for $U,V,W$ are $1202357,1165526,1192237$ by taking integer powers. For comparison the single UF137 cut at these first widths, with its own cancelling weight, has coefficient
$U(1+3c/94)/2+V(1+20c/94)/4>1$ using lower millionths one unit less. Also (7) fails at $7/50$ with $c$ and all three powers changed accordingly, using lower millionths $1203273,1166264,1193104$. These failures concern these constants and this induction only.

Thus at all sufficiently large $n$ the actual coefficient, including the floors, is at most $1-\rho$ for some fixed $\rho>0$ by continuity. The additive cost is $O(b/n)$. Take $D=C_0 b$ large enough for the initial sizes and this additive cost. For the initial bound, $A(j)$ is nonnegative and nonincreasing in $j$. In fact, exchange the two axes of the periodic partition at lengths $j,l$, divide its log by $Bl$ and subtract $j F_l/(Bl)$. This is the log normalized heat of the row of length $l$ at time $j$ divided by $Bl$. At $l\to\infty$ it tends to $A(j)$, so both properties follow by positive transfer. Also $A(4)\le Cb$ by UP132i §1. This proves (1) for $A$ by induction.

At $s\ge t\ge8$ even, [UP132i §3](uniform132i.md) gives $g_s(t)/s^2\le2P(s/2,t/2)$ with spectator lengths $s,s$. Apply (6) and the envelope. For $t>s$ decrease $t$ to $s$ by monotonicity. At minimum length four or six use the action and small-ball bounds of UP132i §1 on the torus and top value. This proves the second part of (1).

## 4. Starting the induction much later

Write $\pi(l_1,l_2,l_3,l_4)$ for the raw log partition per site. The same notation permits lengths at infinity by positive transfer and monotone limits. For $4\le j\le M$ use all sixteen boxes with every length $j$ or $2j$. By SQ (1) and [AX158i (5)](extend158i.md), at each corner
$$
                \pi=b_\beta^{\rm AX}+\kappa/\beta+O_e(b/j^4).
$$
Choose a smaller fixed margin $\epsilon>0$ so $2M\le\beta^{1/(2+\epsilon)}$. The aspect is at most two. The primed determinant error after its bulk is $O(1+\log j)$ in log, and the remaining explicit prefactors cost $O(b)$. By AX (4) the same estimate, with at most $3^4$ times the error bound, holds at **all** lengths at least $j$. For spectator dimensions $l_3,l_4\ge M$,
$$
 A(j)=j[\pi(j,\infty,l_3,l_4)-\pi(\infty,\infty,l_3,l_4)].
$$
This yields the first line of the envelope in (2). The second follows by monotonicity. In particular the total of $A(j)$ through $K$ is $O_e(b)$, even though only corners up to $2M$ were used.

Now take $D=C_0(e)bK^{p-1}$. The envelope $D j^{-p}$ holds on $[M,K]$ by the second line. For $n>K$, all the individual arguments $32h,34h,40h$ exceed $M$ once $\beta$ is sufficiently large. In (6) the entire part with $2j<M$ costs $O_e(b)$. Therefore the same coefficient (7) applies, and $C_e b/n$ fits the slack since
$$
                 \frac{b/n}{D n^{-p}}
                    =C_0(e)^{-1}(K/n)^{1-p}\le C_0(e)^{-1}.
$$
Choose $C_0(e)$ once, proving the third line. The half-entropy assertion follows by [AC (3)](arcs162i.md) at $z=n/2$ and (6) there. Sum to $K$ using the bounded total, then above $K$ by integration. For (3) use the same four-tile argument at $q\ge K$, observing $b/s\le b K^{p-1}q^{-p}$. At $M\le q\le K$ the sixteen corners at $M$ already give $g_s(M)/s^3\le C_e b/M^3$ by subtracting the pressure with the time period infinite. Use monotonicity in time, also when $M$ is odd.

## 5. Spatial limit and the two balanced ratios

Let $a_\beta(n)$ be $A(n)$ with both spectator lengths sent to infinity. Equivalently it is the spatial-first limit of the log normalized heat per spatial site at period $n$, by the pressure identity in §4. For any $\eta>0$ and integers $n\ge4$,
$$
  0\le a_\beta(n)\le C_\eta
       [n^{-3}+(1+\beta)^{-a+\eta}n^{-p}].                            \tag{8}
$$
Indeed for $n\ge M$ use (2) with $3e(1-p)<\eta$ to absorb $b$. At $n<M$ use the eight spatial corners at $\lceil n b\rceil$ and twice that length, holding time $n$ fixed. The longest length still fits SQ with a smaller fixed margin and the aspect is $O(b)$. The proof of AX (6), with the same $\kappa/\beta$ added to both pressures by SQ, gives $a_\beta(n)=6I(n)+O_e(b/\lceil nb\rceil^3)$, $I(n)\le C n^{-3}$. Bounded $\beta$ uses (1). In particular $\sup_{\beta>0}a_\beta(n)\le C n^{-p}$.

Use [145 (1)](sources145.md) with time period written $T$ to distinguish it from the spectator area. Take $8\mid s,T$, $8\le T\le s/3$, $r=\lfloor s/T\rfloor$, $v=(2r-1)T$, $h=s/2$. For the **raw** partition $\mathcal Z(t,x)$ at lengths $t,x,s,s$ put
$$
 \mathcal A=\frac{\mathcal Z(T,s)\mathcal Z(v,s)}{\mathcal Z(rT,s)^2},
 \qquad \mathcal G=\frac{\mathcal Z(h,s)\mathcal Z(h,3s)}{\mathcal Z(s,s)^2}.
$$
For $u>0$ set $E(u)=(1+\beta)^{-3/2+\eta}
                      \min\{1,((1+\beta)^{3/2}/u)^p\}$. Then
$$
 \begin{aligned}
 0\le\log\mathcal A&\le C_\eta[1+(s/T)^3+s^3 E(T)],\\
 0\le\log\mathcal G&\le C_\eta[1+s^3 E(s)] .                         \tag{9}
 \end{aligned}
$$
Use [FT147i §7](flat147i.md) for positivity and the upper bounds $g_s(T),4g_s(h)$ respectively. For $T\ge K$ or $h\ge K$, respectively, (3) gives the decaying term in the minimum, choosing $e$ as in (8). For sufficiently large $\beta$, SQ (8) gives the other term everywhere. This latter bound suffices alone at $T<K$ or $h<K$ respectively, since $s<2K$ in the second case. At bounded $\beta$ use (1), enlarging constants.

At fixed large physical $L$, $s=mL$, $T/(m\log L)\to C>0$, $\beta$ of order $\log m$, the new last terms still grow like a power $m^{3-p}$ up to logs. They do not establish the required comparison [145 (2)](sources145.md). No gap, simplicity, nontriviality or construction follows here. The estimates use the cited Wilson arguments at their present working standing. See [checks and handoff](sources162i.md).
