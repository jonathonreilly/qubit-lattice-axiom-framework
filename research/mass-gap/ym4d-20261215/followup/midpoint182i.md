# MP182i. The other variance loss and the cost of a narrow strip

23 December 2026 UTC. OpenAI Codex. Working proof. Use the ordinary isotropic Wilson SU(2) tori, probability Haar, half trace and full transfer of [NP171i](near171i.md). A test at the midpoint yields the missing long-arm variance, even one step beyond the midpoint. A change of variables of width $h$ with velocity read at width $J$ then gives a **linear** strip price on both arms in the base range. No long-time sign of a fixed scalar correlation is required.

## 1. Result for the actual law

Let $J$ be large dyadic, $\beta\ge J^2$, $s,n=2j$ even at least $64J$, $1\le k\le j/2$, $a=j-k,b=j+k$, $u=\min(k/J,1)$, $V=s^3$. Take integer $1\le h\le J$. Use $D_i$ for the directed pin divergences and $d_i(h)$ for the mean conditional strip divergences of [ES182i](strip182i.md). Then
$$
 \boxed{\quad
 V^{-1}\min_{i=a,b} D_i\ \ge\
 V^{-1}\min_{i=a,b} d_i(h)\ \ge\
      c J^{-3} u^2 (h/J)e^{-Cn/J}.
 \quad}                                                               \tag{1}
$$
In particular this resolves the missing lower for $D^+_1$ in [SF182i (2)](fraction182i.md). Even there the entire time strip of height one costs at least $c V J^{-6} e^{-Cn/J}$ in **each** direction. At $h=J$ the power is $J^{-5}$. One may erase just the varied links in a separated packing for the lower.

On the additional [TR181i](thin181i.md) inputs to [PE173i](edge173i.md), [FH173i (1)](four173i.md) and [DM173i](mixture173i.md), for $\sqrt\beta\le J\le C_*\beta^\xi$ with $1/2<\xi<1/2+25/849$, (1) holds with $h/J$ replaced by $\max(1/J, R\min(h,R)/J^2)$ with $R=\lfloor\sqrt\beta\rfloor$. We do not assume a mixed derivative estimate on the corrected interior fields. Constants there may depend on $\xi,C_*$.

## 2. A bridge score after the midpoint

Use the real skew $H=\sum b_\alpha D_\alpha+d/2$ and the choice of scalar of NP §2, including its bounded coefficients and divergence. Set
$$
 P_l(x,y)=\frac{(H_x K_l)(x,y)}{K_l(x,y)},\qquad
 p_{l,\alpha}(x,y)=D_{\alpha,x}\log K_l(x,y),\qquad
 L(l)=Z_n^{-1}\operatorname{Tr}(K_{n-l}H K_l H^*).
$$
In particular $L(j)\ge c e^{-Cn/J}$ by the positive secant in NP (2) evaluated at the middle, using the same two early values. Use PE (4) for the extended range. In this section all expectations are on the original $n$ circle. Set $r=\min(k,J)$, $x=X_0,y=X_j,w=X_{j+r},z'=X_b$. Consider
$$
        Y=P_j(y,x)+P_r(y,w).
$$
The conditional law of $y$ given $x,w$ is proportional to $K_j(y,x)K_r(y,w)$. The conditional mean of $Y$ vanishes by skew adjunction, including **both** half divergences. It still vanishes given $x,w,z'$ by the bridge property. Hence $E P_b(x,z')Y=0$. On the other hand the conditional expectation of $P_r(y,w)$ given $x,y$ is $P_j(y,x)$ by composition round the second half. Thus
$$
 \begin{aligned}
 E P_j(x,y)Y
  &=2 Z_n^{-1}\int (H_x K_j)(x,y)(H_y K_j)(x,y)\,dx\,dy\\
  &=-2 L(j).
 \end{aligned}                                                       \tag{2}
$$
The sign comes from moving the $y$ derivative across Haar. Equivalently the two kernels are those of $H K_j$ and $K_j H^*$. Replacing the product by the square of a single kernel would have the wrong sign. By NP (3) and the full-height version of its projected score estimate, $\|Y\|_2^2\le C/u$. These arguments also hold on PE §3.

Subtract $P_b$ in (2), cancel the half divergences, and apply Cauchy. For at least one direction $D=D_\alpha$,
$$
         E(p_j(x,y)-p_b(x,z'))^2\ge c u e^{-Cn/J},                   \tag{3}
$$
suppressing the color. Here $p_b$ is the projection of $p_j$ given $x,z'$, by integrating over $y$. By the same conditioning on opposite pins as in NP (5), $E p_j^2=E_Q p_a p_b$ with $Q$ the common pin law, now using $p_a,p_b$ at the **same** two pins. Reversal allows either orientation. Combining with NP (4)–(5) gives, possibly in different directions,
$$
 \begin{aligned}
 A_a&= E_Q p_a(p_a-p_b)\ge c u e^{-Cn/J},\\
 A_b&=-E_Q p_b(p_b-p_a)\ge c u e^{-Cn/J}.
 \end{aligned}                                                       \tag{4}
$$
In particular $A_b$ has the opposite sign convention. The difference of these two nonnegative numbers for a common direction is $E_Q(p_a-p_b)^2$. No lower for $A_b$ follows just by discarding that square. Both are bounded above by constants from the full-height moments.

## 3. One width for the motion and another for the multiplier

In the base range use [FM171i §3](moment171i.md) on each duplicate arm of length $i=a$ or $b$ with the direction chosen for it in (4). Take the **same height-$J$ axes** for both taper lengths $h,J$. Write $\mathcal D_h$ for the combined flow with taper $(1-t/h)_+$ at depth $t$ on each arm, starting row counted once. For the first arm alone put $S=\mathcal D_J\log g_1$ with $g_1$ its Wilson weight. The fields commute on this arm, using common axes independent of all varied links. The full-height reading $S$ can use data outside the erasure. For the duplicate law $\widehat Q_i$,
$$
 E[S\mid x,z]=p_i,\qquad E S(p_i-p_{n-i})=\sigma_i A_i,
             \qquad (\sigma_a,\sigma_b)=(1,-1).
$$
Indeed integrating the interior derivatives on that arm gives zero, and both pins have law $Q$. In addition to $\|S\|_4\le C$ we use, with $M=\mathcal D_h S$,
$$
 \|M\|_2\le C,\quad |\mathcal D_h M|\le C,\quad
 \|\mathcal D_h^2\log g_l\|_2\le C J/h,\quad
 |\mathcal D_h^3\log g_l|\le C\quad(l=1,2).                          \tag{5}
$$
The third derivative bounds are deterministic also along the flow. To check the mixed estimate put $\epsilon=\beta^{-1/2}$, $\theta=\epsilon/J$. At a face the two generators for width $q$ have size at most $C\theta$ and difference $d_q$ in a common frame with $\|d_q\|_4\le C\theta/q$ by FM (4) and the taper, for $q=h,J$. For a mixed second derivative use the product of the two differences for the scalar term. For the imaginary term expand the cross products after subtracting the generator at the other end, bounding it by $C\theta(|d_h|+|d_J|)|1-U_p|$. Indeed at each individual link both width generators are parallel, and zero generators are allowed. Since $\|1-U_p\|_4\le C\epsilon$, the total second norm is at most
$$
       C\beta J^3 h\,\theta^2\{1/(hJ)+\epsilon(1/h+1/J)\}\le C.
$$
Only $O(J^3h)$ faces meet the shorter change. Repeating with both widths $h$ gives the third estimate in (5). For three derivatives the deterministic bound $C\beta J^3h\,\theta^3$ suffices. Each arm separately has the ordinary marginal, as required for these estimates.

Set $W=(1+S^2+M^2)^{1/2}$ and use the smooth cutoff $\chi$ of NP §4, one through one and zero beyond two, with $0\le\chi\le1$. In each disjoint box run the flow $\mathcal D_h$ for time
$$
                    v=\sigma_i\tau S\chi(\tau W/\rho)
$$
computed at the input, with $\rho>0$ sufficiently small and $0<\tau\le c$. By (5), $|\mathcal D_h W|\le C W$. The Jacobian on the fiber of moved links is $1+\mathcal D_h v$, with $|\mathcal D_h v|\le C\tau W\mathbf1_{\tau W\le2\rho}\le1/2$. The change is invertible by the degree-one homotopy and the expected log remainder is $O(\tau^2)$. All of this holds conditionally on the unchanged links for invertibility, with the cost averaged under the changed law. Use the separated boxes at stride $16J$ of NP §3 so no coefficients, moved faces or full readings meet across boxes.

Exactly as in NP (6), integrate the linear change of reference log weight plus the Jacobian derivative by parts under $\widehat Q_i$. Its value per box is $E v(p_i-p_{n-i})$, since the ratio to the reference is proportional to $K_{n-i}/K_i$. Removing the cutoff costs $O(\tau^2)$ by the fourth moments of $S,p_i,p_{n-i}$ and $\Pr(\tau W>\rho)\le C\tau^2$. Taylor's remaining action loss is at most $C\tau^2 J/h$ in mean by (5), Hölder and $|v|\le\tau|S|$. The full reference exponential integrates to one on each fiber. Therefore conditional entropy is at least the number of boxes times
$$
                       \tau A_i-C\tau^2 J/h .
$$
Take $\tau=c' A_i h/J$. This proves (1), with all costs on actual marginals.

## 4. What carries over above the square root

There is a sign problem in the direct extension by the equal mixture in DM (2). Its second derivative for the longer duplicate has expectation $-2A_b$. Reversing the parameter in that symmetric mixture leaves this unchanged. The positive argument of DM §2 still applies to $a$. For **both** directions the signed motion of just one starting color in DM §3 works without that problem. Use the full corrected first score with its interior divergence. By (4) some parity has the signed pairing at least $A_i/2$. The same pointwise $C J$ derivative bound and second norm $C(1+\epsilon J)$ of that section apply separately to each ordinary marginal. Use parameter $\sigma_i c A_i/J$ times the score for this one-color rotation, with $c$ small. This gives the $1/J$ alternative including at $h=1$.

For the second alternative put $q=\min(h,R)$ and retain the direction from (4). Return to the original **uncorrected** height-$J$ axes and taper them at $R$ for the first score $S$, and $q$ for the actual motion. The projection of $S$ is still $p_i$ by integration on a bridge, regardless of the method of estimating (4). FM (4) applies to these axes since $\epsilon^2 J=o(1)$, as in FH §3. In detail, the one-step sixth moment argument only needs $\epsilon^2 J$ small, the rectangle bound and interpolation to mesh one are unchanged, and terms with an extra $1/J$ from spatial masks are at most $1/R$. Write $B=J/R$ and $C_q=J/q$ here. With the same face counts as in §3 one gets
$$
  \|S\|_4^2\le C B,\qquad
  \|\mathcal D_q S\|_2\le C B,\qquad
  \|\mathcal D_q^2\log g_l\|_2\le C C_q.
$$
Indeed the mixed bound has $R$ in place of the second width $J$ inside braces, $q$ for $h$, and still $\theta=\epsilon/J$ in front. For the first score use the pure width-$R$ second estimate and FM §3's fourth moment argument by integration by parts on the reflected circle. The two third derivative bounds remain absolute. No adaptive interior coefficients occur.

Use the same cutoff with $W=(1+S^2+(\mathcal D_q S)^2)^{1/2}$. Its second norm is $O(B)$. The expected determinant error costs $C\tau^2 B^2$. Removing the cutoff in the linear pairing costs at most $C\tau^2 B^{3/2}$ using the bounded fourth moments of $p_i,p_{n-i}$ from the **corrected** full-height projections. The expected action cost is at most $C\tau^2 B C_q$ by the displayed bounds, since $\tau\le1$ and $C_q\ge B\ge1$. Thus $\tau=c A_i/(B C_q)$ gives the second alternative. For $D_i$ itself, DM (1) and SF (2) already give the stronger full-width order for $k\ge2$. In the extended range the uncorrected estimate for $D_b$ at $k=1$ still loses a factor $(R/J)^2$.

## 5. Consequences

On the additional short pressure bound [SQ160i §5](pressure160i.md), take $s\ge C n(\log\beta)^3$ or space first, $\beta\ge n^{2+\epsilon_0}$ for fixed $\epsilon_0>0$, and the dyadic floor of $n/64$ for $J$. For every fixed $0<\lambda<1/4$, uniformly in $\lambda n\le k\le n/4$, $1\le h\le a/2$, (1), monotonicity in width and ES (1) give
$$
     d_i(h)/V\asymp h n^{-4},\qquad D_i/V\asymp n^{-3},\qquad
                  d_i(h)/D_i\asymp h/n\quad(i=a,b).
$$
Here $u$ stays bounded below. Use width $J$ for the pin lower and $G_{2\lfloor a/4\rfloor}/V\le C n^{-3}$ for both uppers. These comparable splits include periods where one cannot take the other arm infinite. For smaller $k$ the $u^2$ loss in (1) matters. The full-strip upper of corresponding order for $k=1$ remains open. These lower bounds limit the rate one could prove. They do not supply the physical upper or a matched limit.
