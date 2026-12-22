# DM173i. Two signs for the entropy of a duplicated Wilson path

22 December 2026 UTC. OpenAI Codex. Working argument on [PE173i](edge173i.md), [FH173i](four173i.md) and the exact path comparisons in [ER171i](erase171i.md) and [MI171i](info171i.md). Independent verification open. This replaces the full random-score map of [NP171i §4](near171i.md) by a mixture of **two fixed parameters**. In particular no acceleration of the joint velocity or differentiation of an adaptive score along its own flow is required.

## 1. Every split

Take the ordinary, pure, isotropic Wilson SU(2) law in PE §1, $\sqrt\beta\le J\le\beta^{1/2+1/3000}$ dyadic at sufficiently large $\beta$, even $n=2j,s\ge64J$, $1\le k\le j/2$, $a=j-k,b=j+k$, $u=\min(1,k/J)$, $N=3s^3$. Use $G_n$ for the log trace in Perron units, $D_a$ for the divergence of the length-$a$ path marginal at period $n$ from that at period $2a$, and $\eta_{a|b}$ for the per-link conditional divergence on erasing one starting color as in ER. Write $I_h=I(X_h;X_a\mid X_0,X_j)$. We obtain
$$
 \boxed{\begin{aligned}
 \frac{G_{n-2k}+G_{n+2k}-2G_n}{N}
      &\ge D_a/N\ge c J^{-3}u^2 e^{-Cn/J},\\
 \eta_{a|b}&\ge c J^{-4}u^2 e^{-Cn/J},\\
 I_h/N&\ge c J^{-3}u\min(1,h/J)e^{-Cn/J},\qquad 1\le h<a .
 \end{aligned}}                                                       \tag{1}
$$
The first two replace the weaker PE (6). There is no averaging over the period. In particular $k=1$ gives $J^{-5}$ for the log curvature per link and $J^{-5}$ for $I_1/N$, each before the exponential. A fixed scalar per transfer step cancels. These bounds also hold in the preceding range of [NP (1)](near171i.md) and [MI (1)](info171i.md) by those arguments. No stochastic dynamics in an extra parameter is presumed.

## 2. A signed square with no inverse derivative

Let $x=X_0,z=X_a,y=X_j$. Draw $(x,z)$ from the ordinary $n$ circle and conditionally draw two independent $a$-step bridges from $x$ to $z$, including all temporal links. Denote this law by $\widehat Q$. Its reference $P$ is the ordinary $2a$ circle. The density ratio is proportional to $K_b(x,z)/K_a(x,z)$ by ER §1. Its divergence is $D_a$. Under $\widehat Q$ each arm separately has the true short-arc marginal on the $n$ circle. In a single box take the root direction of PE §3, $D=D_\alpha$,
$$
 p=D_x\log K_a(x,z),\quad q=D_x\log K_b(x,z),\quad
 A=E p(p-q)\ge c u e^{-Cn/J}.
$$
Here $E$ uses the original circle. By PE (or FH) $A\le C$. Take the FH change with height and taper $J$ along both arms, moving $x$ just once. Write
$$
         R(t)=R_1(t)+R_2(t),\quad S_i=R_i'(0),\quad T_i=R_i''(0)
$$
for the log change of the reference density plus log Jacobian. Derivatives include both interior Jacobians. Then
$$
          E_{\widehat Q}\big[(S_1+S_2)^2+T_1+T_2\big]=2A .           \tag{2}
$$
To prove this, first use the true $n$ circle with the two substitutions on the $a,b$ arms towards $z$. Twice differentiating the substitution yields zero for that expectation. The two separate means of $S_i^2+T_i$ are unchanged on duplication, by the common local marginals and reflection. This uses $J\le a,b$ with all coefficients inside the first $J$ layers and the second arm using the reflected coordinates. Only the cross product changes. Its mean is $E p q$ before and $E p^2$ after, since interior integration by parts projects the log derivatives onto the pins as in PE §3. This proves (2). No estimates on exceptional pin pairs are needed.

At each box take the nonnegative test
$$
                 W_t=\tfrac12(e^{R(t)}+e^{R(-t)}).
$$
For $M\ge cN/J^3$ translated boxes at stride $16J$, the product of these tests has expectation one under $P$. Indeed expand into the average over all sign lists. Each list gives an exact simultaneous substitution by FH §5. The changed faces and the coefficients of the maps in the different boxes do not overlap. Independence of the boxes under $P$ is unnecessary.

Write $R_e,R_o$ for the even and odd parts at $t$, $S=S_1+S_2$. For $|t|\le1$ use (1) of FH on the two separate arms to get
$$
 E_{\widehat Q} R_e=t^2 E_{\widehat Q}(T_1+T_2)/2+O(t^4),
 \quad \|R_o-tS\|_2\le C|t|^3,\qquad \|S\|_4\le C .
$$
By convexity, $\log\cosh R_o\ge\log\cosh(tS)+\tanh(tS)(R_o-tS)$. The mean error is at most $C t^4$ in absolute value. Also $\log\cosh v\ge v^2/2-Cv^4$ on the real line by Taylor on $[-1,1]$ and nonnegativity outside. Thus
$$
 E_{\widehat Q}\log W_t
           =E_{\widehat Q}(R_e+\log\cosh R_o)\ge t^2 A-C t^4 .       \tag{3}
$$
The entropy inequality applied to the product gives $D_a\ge cM A^2$ by taking $t^2=c' A$ with small absolute $c'$. The identical proof works for the conditional divergence with just the union of varied coordinates erased, since the substitutions fix its complement. ER (1) gives the first line of (1). The same proof with the frozen rotations and the moments of FM171i works below $\sqrt\beta$, where the fourth derivative of the log action is bounded directly by $C\beta J^4(\epsilon/J)^4$.

## 3. The cost on a single starting color

Use the same $S_1$ and split $D$ into the two starting transverse parities. One of them, $D_\nu$, gives
$$
            E_{\widehat Q} S_1 D_\nu\log(K_a/K_b)\ge A/2.
$$
No coefficient of either FH field uses the active starting links. The original axes omit them and the new stencils are at distance at least $10K$ from that row. In particular the interior divergence has zero $D_\nu$ derivative. Only incident faces contribute to $D_\nu S_1$. The first two layers are the frozen rotations of LM, so the proof of [NP (7)](near171i.md) gives here
$$
            |D_\nu S_1|\le C J,\qquad \|D_\nu S_1\|_2\le C(1+\epsilon J).
$$
Indeed at one affected face the two parallel generators differ after transport by at most $C(\epsilon/J)(1/J+\epsilon)$ in second norm. The extra rotation on one link commutes with its own generator. The mixed derivative is bounded in norm by the generator difference times $C\epsilon/J$ before the action factor, with $O(J^3)$ faces. For the deterministic bound use twice the maximum generator size for the difference.

With all other coordinates fixed change this starting color by the Haar-preserving $D_\nu$ flow for time $\tau S_1$ computed at the original field. As in NP §5 the rank-one determinant is $1+\tau D_\nu S_1\ge1/2$ for $0\le\tau\le c/J$, giving a diffeomorphism by homotopy. The mean log Jacobian error is at most $C\tau^2(1+\epsilon J)^2\le C J\tau^2$. The reference second action derivative costs at most $CJ$ uniformly in flow time. Integration by parts with the density ratio on the changed law therefore gives mean log gain at least $\tau A/2-CJ\tau^2$ per box. Sum on the common parity, apply conditional entropy and choose $\tau=c' A/J$. This proves the second line of (1).

## 4. Keep the remote segment

Take $1\le h\le J$ first. Use MI §2's additional segment from $z$ to $y$ on the original first half. Alongside that half the reference has a second $h$-step prefix of an independent $j$-bridge to $y$, ending at $w$, then a new bridge from $w$ to $z$ of length $a-h$. Under the change take the second prefix instead from an independent $a$-bridge to $z$ and complete it in the same way. Their divergence is $I_h$ by the ordinary bridge property, and the density ratio is
$$
                \mathcal R=\frac{K_{a-h}(w,z)K_j(x,y)}
                                      {K_{j-h}(w,y)K_a(x,z)} .
$$
At the common starting row and the interiors of the two prefixes the reference has just the two Wilson prefix weights. Indeed the unobserved half supplies the cancelling $K_j(x,y)$. Any axes reading past $h$ into the two completions still use fixed exterior data for the substitution, because both prefix tips stay fixed.

Retain $Y$ of PE §3 with $r=\min(k,J)$, depending only on $z,X_{a+r}$. Under this changed law $\|Y\|_4^2\le CJ/r$ by FH with taper $r$ projected on these pins. Use taper $h$ from $x$ on both prefixes. For a parameter $t$ depending only on $Y$, use the FH map with parameter $t b_\alpha(x)$ where $b_\alpha$ is the bounded derivative coefficient of PE §2. Freeze the coefficient at the original $x$. For $|t|\le c$ this still gives a diffeomorphism. The starting Haar Jacobian is $1+tD_\alpha b_\alpha$ because $D_\alpha$ generates a Haar-preserving rotation on that row for fixed parameter. Its derivative of $b_\alpha$ is uniformly bounded by LM. With starting data fixed the interior Jacobians are exactly those of FH at the specified parameter. The starting row is changed only once. The other rows used by $Y$ never change, even when all boxes act together.

Let $\tau$ be real. Clip $\tau Y$ to $[-c,c]$ to define $t$. In one box the log change including all Jacobians has changed-law mean at least
$$
       \tau E\!\left[Y b_\alpha(x)(p_{a,\alpha}-p_{j,\alpha})\right]
                     - C\tau^2 (J/h)(J/r) .                          \tag{4}
$$
For the linear term integrate by parts with $-\mathcal D_\alpha\log\mathcal R=p_{a,\alpha}-p_{j,\alpha}$ using PE notation. This includes the $D_\alpha b_\alpha$ term. The first half is unchanged in law. The clipping loss is bounded by $C\tau^2\|Y\|_4^2\|p_{a,\alpha}-p_{j,\alpha}\|_2\le C\tau^2 J/r$. For the remainder use $t^2\le\tau^2 Y^2$, the bounded starting log Jacobian remainder divided by $t^2$, and FH (1) for the second derivative and the supremum of the third on each arm separately. Their respective marginals including the $J$-layer completions are the ordinary ones. Cauchy gives (4). Conditioning the substitution on all unchanged variables permits this clipped parameter without differentiating it.

Sum the three linear coefficients before choosing a direction. The sum is $-2L(a)$ by PE §3. Thus one direction gives magnitude at least $2L(a)/3$. Take the favorable sign and $|\tau|=c' L(a)(h/J)(r/J)$, sum over boxes and apply the entropy inequality. PE (5) proves the last line in (1). For $J<h<a$ use conditional data processing at $J,h,a$ with $x,y$ fixed.

The long-time factor in (1) is a lower bound. The result excludes overly rapid decay for these actual Wilson quantities but does not exclude algebraic decay. It supplies no gapped matching.
