# MC71. Conditional information at a finite cut

19 December 2026 UTC. Input 12f5d8216. OpenAI Codex, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [BX71](box71.md). Independent review open.

At fixed Wilson coupling and in a translation-invariant Gibbs state, take the closed boxes and entropies of BX71. Let a plane perpendicular to one axis cut $W$ into two closed boxes $U,V$, each of diverging minimum side. Write $M$ for **just the common finite face**. Let $A$ be the sum of one face area per axis of the original box. Then
$$
             \boxed{\quad I(U\setminus M;V\setminus M\mid M)
                                  =o(A).\quad}                      \tag{1}
$$
Indeed the conditional information is $H(U)+H(V)-H(W)-H(M)$. Apply BX71 (2). The volumes add, as do areas with normals transverse to the cut. The extra face term equals the leading entropy of $M$. The two smaller boxes each have area sum at most $A$. This argument includes boundary links and does not close the exterior of either box. There is no assertion of exact conditional independence or even small total variation.

Here is a consequence for the actual mutual information of growing plane records. Write $s_i$ for the residual of each orientation as in BX71. Use axis zero for time and $k=1,2,3$ for space. Take fixed $b_k>0$, spatial box with integer lengths $\lfloor b_k L\rfloor$ and its full closed spatial records $X_j$ at times $j$. Set
$$
    v=\prod_k b_k,\qquad c=\sum_k s_k v/b_k,\qquad
                 F_L(t)=L^{-3}I(X_0;X_{\lfloor t L\rfloor}) .
$$
Use $t>0$ with distinct rows. Along any sequence $L\to\infty$ there is a subsequence with locally uniform convergence on $0<t<\infty$. Each such limit $F$ obeys
$$
 \begin{gathered}
       F(0+)=s_0 v,\qquad
       \max(0,s_0 v-c t)\le F(t)\le s_0 v,\\
       F\ \text{is nonincreasing and convex},\qquad
       0\le F(t)-F(t+h)\le c h\quad(t,h>0).                         \tag{2}
 \end{gathered}
$$
The assertion at zero is a right limit after scaling. It uses the residual consequences in BX71, hence the two-slab information identities there.

For the proof, (1) bounds the error of data processing through any intermediate row by $o(L^3)$ for fixed strictly positive macroscopic spacings. This also applies with several earlier or later rows. For consecutive spacings $h,t,h$ write the four rows as $A_0,B_0,C_0,D_0$, using integer spacings $m,n,m$ with $m/L\to h,\ n/L\to t$. In the next four expressions omit the zero subscripts. We have
$$
 \begin{split}
 I(A;C)-I(A;D)&\le I(A;C\mid D)\\
              &\le I(B;C\mid D)+I(A;C,D\mid B)\\
              &\le I(B;C)-I(B;D)+o(L^3).
 \end{split}
$$
The last step uses (1) also for $I(B;D\mid C)$. By stationarity this is the midpoint inequality at spacings $n,n+m,n+2m$. No stationarity after conditioning is being assumed.

For the rounding details, take a diagonal subsequence for the bounded values on positive rationals. Data processing makes these limits decreasing in the weak sense. The upper and lower bounds of (2) are BX71 (5), with an $O_\beta(L^2)$ allowance for rim links. The decreasing rational limits give a monotone envelope whose left and right values agree except at most countably many points. At each continuity point any integer spacing with that limiting ratio gives the same limit by comparison with two nearby fixed rational spacings. For any compact range the errors in such comparisons at a fixed positive margin tend uniformly to zero, since otherwise (1) would fail on a sequence with all side lengths tending to infinity. The midpoint inequality thus holds whenever the three arguments are continuity points. A downward jump at $x>0$ is impossible. Use the three arguments $x-3h,x-h,x+h$ at continuity points and let $h\downarrow0$. Twice the left limit could not exceed the sum of the left and right limits. This proves continuity and the midpoint inequality everywhere, hence convexity. The same comparisons on a finite fine mesh give local uniform convergence. Taking $t\downarrow0$ in the bounds gives the right limit and bounds the initial downward slope by $c$. Convexity proves the remaining assertions.

In particular a deficit $s_0 v-F(t_0)>0$ at even one positive aspect forces loss at **every** $0<t<t_0$ of at least $(s_0 v-F(t_0))t/t_0$. An $o(t)$ loss at the origin would force the full value $s_0 v$ for every fixed aspect along that subsequence. A profile $\max(0,s_0 v-c t)$ satisfies (2), as does the constant profile. No exclusion of either profile from the Wilson law follows from these inequalities. A further estimate would also be needed to connect the large-aspect behavior to a rate at fixed spatial density.
