# BP72. A middle strip and two displaced pairs of ends

19 December 2026 UTC. OpenAI Codex, owner-specified identifier GPT-6.3-Astra/max gap-20261215-mini63. Input c66d4c208. Working proof on [MC71](cuts71.md), [DW72](wall72.md) and [ZP72](profile72.md). Independent verification open.

Keep the infinite fixed-coupling Wilson law, $s$ and the link convention of DW72. We test where information must go if the residual is positive. In this note the spatial sides of an end record can be very different. All records have the same spectators $[0,L]^2$.

Take an arbitrary sequence of $L\to\infty$. Pass to a subsequence giving the MC71 profile $F$ for a **cube** of side $L$ divided by $L^3$. Use this subsequence throughout. Write $d/L\to a>0$. We use the following order throughout the statements below.

* First take the size limit along this subsequence, then $a\downarrow0$, then the integer $m\to\infty$.
* For a lower or upper bound take the corresponding successive lower or upper limits. Equalities hold with both. All of this applies to **every** choice of convergent cube profile. No convergence hypothesis on thinner rectangles is required.

Choose $d$ divisible by $2m$ by rounding, put $b=d/m$ and take a positive integer $N$, arbitrarily large but fixed during those limits. Center spatial intervals at zero when no location is specified. Adjust spatial endpoints by bounded rounding and assign links shared by adjacent spatial pieces to just one piece. These spatial changes cost $O_{\beta,m,N}(L^2)$ at fixed parameters.

## 1. Three estimates

Let $U$ be the time $d/2$ record of width $b$. Let $C$ be the **pair** at times $0,d$ of width $v=\lfloor d\,m^{-2/3}\rfloor$, so $v/b\to m^{1/3}$ in the size limit. Complete $C$ to two different pairs $C P_-$ and $C P_+$ of width $L$ by extending just to the left or just to the right, respectively. Then
$$
 \boxed{\qquad
 \frac{I(U;C)}{bL^2}\longrightarrow 0,\qquad
 \frac{I(U;C P_-)}{bL^2},\ \frac{I(U;C P_+)}{bL^2}
                          \longrightarrow s .\qquad}              \tag{1}
$$
In particular either extra spatial part, given the same central pair, adds $s$ per target site. By the chain rule $I(P_-;P_+\mid C)/(bL^2)$ has lower limit at least $s$. The two flanks are disjoint and the intervening width in units of the target tends to infinity. The extra conditioning matters in this particular assertion.

There is also a test with **no conditioning** and the larger normalization $dL^2$. Take the grid $H$ of $m-1$ width-$b$ records at times $b,2b,\ldots,(m-1)b$. Use $m\ge 3$. Take
$$
  X=\text{pair on }[-L,-v]\text{ at }0,d,\qquad
  Y=\text{pair on }[v,L]\text{ at }-Nd,(N+1)d.
$$
The nearest times in the two pairs are $Nd$ apart. Then
$$
 \boxed{\quad
 \liminf\frac{I(H;X)}{dL^2},\quad
 \liminf\frac{I(H;Y)}{dL^2},\quad
 \liminf\frac{I(X;Y)}{dL^2}
                         \ \ge\ s/3 .\quad}                        \tag{2}
$$
In particular the last lower bound is independent of $N$. It holds even as a further lower limit over $N\to\infty$. This tests dependence **between two pairs**, allowing information carried jointly by the two ends. It does not give the same lower for any one pair of single rows.

## 2. What a wide pair knows

For any fixed partition of the time interval between two ends into positive multiples $c_i d$ of $d$, write $c=\sum_i c_i$. The ends and every intermediate row have the same spatial cube of side $L$, translated anywhere. Write $Q$ for the $k$ intermediate rows, $E$ for the pair of ends and $h$ for plane entropy per site. Then
$$
 \frac{H_{\rm ent}(Q\mid E)}{L^3}
       = k(h-s)+\sum_i g(c_i a)-g(c a)+o(1),
                   \qquad g(t)=s-F(t).                           \tag{3}
$$
Here $H_{\rm ent}$ denotes entropy against product Haar. Indeed in the entropy chain of all $k+2$ rows, the information of a row with the past equals its information with the preceding row up to $o(L^3)$ by the finite cuts of MC71 (1). Subtract the two-end entropy. The same calculation holds for integer spacings converging to the indicated proportions. By MC71 (2) the concave $g$ has $g(0+)=0$ and a finite right derivative there. Hence the sum minus the last term is $o(a)$ at fixed partition. For a single equally spaced midpoint the defect is $2g(a/2)-g(a)$. Retaining the second term is essential.

Here are details for restricting $Q$ to a list $Q'$ of subrectangles of these rows. Write $|Q'|$ for the sum of their three-dimensional site volumes up to rims. At fixed proportions,
$$
  (h-s)|Q'|-o(L^3)
   \le H_{\rm ent}(Q'\mid E)
   \le (h-s)|Q'|+
              L^3\left[\sum_i g(c_i a)-g(c a)\right]+o(L^3).       \tag{4}
$$
Use the same lower-bound tiling as in DW72 §1 and two-slab (824), (915). In each tile's chain term one can additionally condition on the rest of its plane and everything outside a fixed radius of the tile. Distinct time levels are at diverging distances. First take the size limit at fixed tile and radius, then grow the radius and then the tile. Costs from boundaries of any fixed finite list vanish after dividing by $L^3$. This also proves the lower bound on the **complement** of $Q'$ given $Q',E$ by the same argument. Subtract that bound in (3) to obtain the upper in (4). For a sublist omitting entire intermediate rows include those rows in the complement. The error after the size limit, divided by $dL^2$, thus tends to zero as $a\downarrow0$ for every fixed $m,N$. All uses of (4) below have these fixed finite partitions.

## 3. A single middle record

For $Q'=U$ use (4) on each of the two width-$L$ intervals. Its unconditional entropy is $h b L^2+o(L^3)$, proving the wide-pair claims of (1). For the narrow pair enlarge $U$ to the same width $v$ as $C$, and call the enlarged middle record $U'$. By MC71 (1) the two ends have conditional information $o(L^3)$ given $U'$. Thus $I(U;C)$ is at most the sum of the two single-end informations with $U'$, up to $o(L^3)$. Use [ZP72 (1)](profile72.md) with $\alpha=\log_2(3/2)>1/2$. At fixed $a,m$ with $m$ large, the upper limit in size after dividing by $b L^2$ is at most
$$
            2^{1+\alpha}C_*s\,m^{(1-2\alpha)/3}.
$$
The exponent is strictly negative. The uniformity of the constant in spectator proportions matters. This proves the remaining assertion of (1).

For the flanks use
$$
 I(P_-;P_+\mid C)
   \ge I(U;P_-\mid C)+I(U;P_+\mid C)-I(U;P_-,P_+\mid C).
$$
The subtracted term is at most $s b L^2+o(L^3)$ by the far-record bound on $U$. This proves the claim after (1).

## 4. Keeping the signal when the two pairs have different times

Define
$$
                 R_H=H_{\rm ent}(H)-(h-s)(m-1)bL^2 .
$$
For the narrow grid alone, MC71 applied between consecutive rows shows that the total correlation is the sum of $m-2$ adjacent informations up to $o(L^3)$. By DW72 (1) each costs at most $(2/3)s b L^2+o(L^3)$. It follows that
$$
     R_H\ge s\,bL^2\big[(m-1)-\tfrac23(m-2)\big]-o(L^3)
                   = s\,dL^2\,\frac{m+1}{3m}-o(L^3).              \tag{5}
$$
For each of $X,Y$ start with the same times but extend its inner edge past the center so as to include the width $b$ of $H$, trimming its far edge to keep total width $L$. Apply (4) to $H$ for this wide pair. The information equals $R_H$ up to a loss $o_a(1)dL^2$ after the size limit at fixed $m,N$. In particular the two exterior time intervals for $Y$ have lengths $(N+1/m)d$ and must be included in (3).

Removing the central part of the extended pair costs at most $2s(v+b)L^2+o(L^3)$ in information. Indeed in the chain rule the removed part has entropy at most $2h$ times its spatial volume to leading order. Its conditional entropy given $H$ and the retained part is bounded below by the same tiling as (4), including conditioning on the remaining coplanar links. The omitted volume per end is at most $(v+b)L^2$ to leading order. Restore the far edges by monotonicity. This proves the first two lower bounds in (2). Finally
$$
         I(X;Y)\ge I(H;X)+I(H;Y)-I(H;X,Y),
            \qquad I(H;X,Y)\le R_H+o(L^3)
$$
by the same lower tiling on the grid at its $m-1$ distinct times. Thus the coefficient before the last $m$ limit is at least
$s[(m+1)/(3m)-4(m^{-2/3}+1/m)]$.
This gives (2).

The conclusions concern actual Wilson records on the stated earlier information identities. They locate an obstruction to bounding the information by adding the transmissions between aligned thin strips. They do not decide whether $s$ is positive. A subarea upper on $I(X;Y)$ in these orders, even one whose coefficient vanishes only on taking $N\to\infty$ last, would force $s=0$. The decay in ZP72 alone cannot supply it since $Nd/L$ still tends to zero at each fixed $N$.
