# FC187i. How much of the prediction cancels in a local update?

23 December 2026 UTC. OpenAI Codex. Working proof. Use the law and notation of [OP187i](opposite187i.md). In particular $j=2R$, $n=4R$, $V=P_R-P_j$ and the two positive contractions $B$ act at fixed row zero. Their spectral parameter measures update loss. It is distinct from the energy of the Wilson transfer.

## 1. Two bounds at the actual pins

For an integer $h\ge1$ put
$$
 k_h(t)=\frac{h^2t}{1+h^2t},\qquad
 q_h(t)=1-\left(\frac{\sin((h+1)\arcsin\sqrt t)}{(h+1)\sqrt t}\right)^2 .
$$
Use continuous values at zero. On $[0,1]$, $0\le q_h\le1$ is a polynomial of degree $h$ and $c k_h\le q_h\le C k_h$. Indeed with $m=h+1$ and $\theta=\arcsin\sqrt t$ this is the mean of $1-\cos(2(a-b)\theta)$ for independent uniform integers from $0$ to $m-1$. This gives the upper. If $m\sin\theta\ge2$ the lower is immediate. Otherwise $\theta\le\pi/m$ and a fixed fraction of pairs have $m/4\le|a-b|\le m/2$, giving the lower by the quadratic bound through $\pi$.

For the field at $z$ in OP (3), let $\sigma_c$ be the score including divergence when only the velocity outputs on colour $c$ are retained. Write $A_h=E\sigma^2$, $C_h=64\sum_c E\sigma_c^2$. For $a$ as there and $v=p_a-p_j=\sqrt\beta W(x)\cdot(P_a-P_j)$,
$$
 \boxed{\qquad \langle v,k_h(B)v\rangle
                 \ge\frac{4 L(j)^2}{A_h+C_h/h^2}.\qquad}             \tag{1}
$$
Use a nonzero score. Indeed $Q_c\sigma_c=0$ by conditional integration by parts. Thus $|\langle g,\sigma\rangle|^2\le C_h\langle g,Bg\rangle$ by the projection estimate of OP. In particular $\sigma$ is orthogonal to the kernel of $B$ and $\|B^{-1/2}\sigma\|^2\le C_h$, by testing on spectral intervals bounded away from zero and increasing to the support. Now apply Cauchy to OP (3) with weights $k_h$ and $1/k_h$.

There is an upper needing no differentiability estimate. Write
$T_h=\langle V,q_h(B)V\rangle_*$. For $16h<R-1$,
$$
 \langle U,q_h(B)V\rangle_*=0,\qquad
 \langle U-V,q_h(B)V\rangle_*=-T_h .                                \tag{2}
$$
If $l=16h+1$ and $2l\le R$, then also
$$
 T_h\le\|P_R-P_{R+l}\|_*^2+\|P_{j-l}-P_j\|_*^2 .                    \tag{3}
$$
In fact any polynomial in $B$ of degree at most $h$ vanishing at zero pairs to zero between functions of separated free rows at time distance greater than $16h$. To see this, expand in powers of $I-B$. One projection propagates at most one step. An active colour is conditionally independent across its links since no two share a face. When the two readings touch disjoint active subsets they can be integrated independently, so applying the projection to the first reading leaves their pairing unchanged. Iterate at most $16h$ times, allowing arbitrary dependence on $x$. This also works with the first reading $U$ through time one, giving (2) as in [SW186i (5)](window186i.md). For (3) pair $V$ with $V'=P_{R+l}-P_{j-l}$. The cross term is zero. Hence $T_h\le\langle V-V',q_h(B)(V-V')\rangle_*\le\|V-V'\|_*^2$. The two discarded increments are orthogonal. The signs in (2) persist after deleting the initial gauge tangents by [GP186i (1)](gauge186i.md). There is no assertion of exact cancellation on a hard spectral interval.

## 2. A lower up to the motion scale

Use the working motion estimates of [JM173i (1)](adapt173i.md), [PE173i (4)](edge173i.md) in the enlarged range of [FS181i](score181i.md) and [TR181i](thin181i.md) as in [SW186i §2](window186i.md), including its colour estimate (4). At large $\beta$ take $1/2<\xi<1/2+25/849$, dyadic $\sqrt\beta\le J\le\beta^\xi$ and $\min(s,n)\ge64J$. Uniformly for $1\le h\le J$,
$$
 \boxed{\quad
    \min\{T_h,\ \|P_{j-h}-P_j\|_*^2,\ \|P_{j+h}-P_j\|_*^2\}
         \ge c J^{-4}(h/J)e^{-Cn/J} .\quad}                          \tag{4}
$$
The earlier PE estimate covers the first of the two end increments. Here the **same** moving test at $j$ works on both sides and on the update loss. For $h\le J/2$, (2) gives the opposite signed error of at least the displayed magnitude.

In each PE box choose $W=\sum_{\alpha=1}^3 b_\alpha D_\alpha$ as in PE §2, with the deterministic choice of one radial reading there. Then $\beta|W|^2\le CJ$, $|b|+|\operatorname{div}W|\le C$, and $L(j)\ge c e^{-Cn/J}$ by the secant from $l_0/2$ to $l_0$ in PE (4). Use the two reflected extensions of height $h$ centered at $j$ with the coefficients evaluated at $z$. The total score is the negative of the weighted sum of the JM action scores on both sides plus the central divergence. Thus $A_h\le CJ/h$.

For $C_h$, each of the two interior parts for each direction costs at most $CJh$ in squared norm by SW (4). The coefficients at $z$ are bounded and constant under these differentiations. For the central row first restrict $D_\alpha$ to the outputs of one colour. Its squared score is at most $CJ$ by JM (2) as in SW. More explicitly, $O(J^3)$ outputs have speed $\le C\epsilon/J$ with $\epsilon=\beta^{-1/2}$. Their derivative rows have length at most $C/J$ from the original frame bound $C\sqrt{J\log(2J)}\le C/\epsilon$ before scaling. The frozen action Hessian costs at most $C\beta$ times squared speed, and the two trace terms cost at most a constant times the sum of squared derivative lengths and speeds. Multiplying by $b_\alpha$ adds the restricted derivative of that coefficient. It is bounded even for partial colours. The words of $\epsilon Q$ in [LM173i §§3–4](motion173i.md) have length $O(J)$ and bounded total absolute weights. Differentiation on any subset costs at most $CJ\epsilon/J$ before division by $\epsilon$, and the radial Hessian is bounded. Therefore $C_h\le CJh$. Splitting the total divergence without this extra estimate could miss large partial derivatives.

Apply (1) with $a=R,j-h,j+h$. At least $cN/J^3$ boxes have disjoint initial support. Multipliers at $x$ commute with the square root of $k_h(B)$, so the sum over boxes of the left sides is at most $CJ$ times the unnormalized squared vector norm with this filter. Divide by $3N$, use $q_h\asymp k_h$ for $V$ and $k_h\le1$ for the increments. This proves (4).

In particular
$$
  \langle V,B^\alpha V\rangle_*\ge c_\alpha J^{-4}e^{-C n/J}
  \begin{cases}
    J^{-2\alpha},&0<\alpha<1/2,\\
    J^{-1}\log(2J),&\alpha=1/2,\\
    J^{-1},&1/2<\alpha\le1 .
  \end{cases}                                                        \tag{5}
$$
Use $h=J/2$ in the first case and $h=1$ in the last, where $q_1(t)=t$. For the middle case sum $q_h/h$ for dyadic $1\le h\le J/2$. The sum is bounded by $C\sqrt t$, splitting at $h=t^{-1/2}$. Each term gives at least $c J^{-5}e^{-Cn/J}$, with an exactly cancelling signed error in (2). Thus even with the gauge directions removed the critical moment cannot have a uniform $O(J^{-5})$ upper at fixed $n/J\ge64$ on these inputs. The conclusion concerns absolute weights. It does not contradict SW's preservation of the signed pairing.

## 3. A sharp coefficient on the short circles

There is a separate calculation on the working short-period limit [GP186i (2)](gauge186i.md). Now $B=A/48$ is the random colour loss, $R\to\infty$, $s/R\to\infty$, $R^7=o(\beta)$. First take these limits, then $\delta\downarrow0$. Set $h=\lfloor\delta R\rfloor$. We get
$$
 \boxed{\quad
 \lim_{\delta\downarrow0}\lim_{R\to\infty}
  \frac{R^4}{\delta}\left(\langle V,k_h(B)V\rangle_*,T_h\right)
     =\frac{\pi^2(1+2^{-5})}{180\sqrt{48}}\,(1,2/3) .\quad}         \tag{6}
$$
In particular even in this different range the upper in (3) is sharp in the **power** of the deleted width by [UL186i](unfold186i.md), since the two scaled increments have variances given by differences of the smooth clock $a^{-4}\pi^2/360$ at $1$ and $2$.

Here is the calculation. Let $\nu$ be the limit of the measures $D\mapsto R^4\|\mathbf1_D(R^2 A)V\|_*^2$. By GP after angular averaging it has atoms in the radial integrand at $x=r^2+w_k^2$, $w_k=k\pi/4$, $k\ge1$, with weights
$$
    \frac{r^2\,dr}{6\pi^2}\,
       \frac{(b_1\sin w_k-b_2\sin(2w_k))^2}{x},\qquad
                      b_a=r/\sinh(ar).
$$
The total masses converge too. Its tail satisfies
$$
       \sqrt X\,\nu([X,\infty))\longrightarrow
                      C_0=\pi(1+2^{-5})/90 .                        \tag{7}
$$
For fixed $r$ the periodic square averages to $(b_1^2+b_2^2)/2$ over eight successive indices. The tail of the sum of $1/x$ is asymptotic to $4/(\pi\sqrt X)$. Domination follows by $w_k\ge\sqrt{X/2}$ when $r^2<X/2$, and by $\sum 1/x\le C/r$ otherwise. Finally $\int_0^\infty r^2 b_a^2 dr=3\zeta(4)/a^5$ by expanding the squared reciprocal sinh.

At fixed $\delta$ the filters converge on bounded $x$ uniformly to $g(\delta\sqrt{x/48})$ for $g(t)=t^2/(1+t^2)$ and $1-(\sin t/t)^2$ respectively. Tightness justifies passing to these limits. By (7) their integrals divided by $\delta$ tend to
$$
                 \frac{C_0}{\sqrt{48}}\int_0^\infty g(t)t^{-2}dt .
$$
Indeed the rescaled tails converge away from zero and are bounded by $C/t$. The omitted intervals below $\eta$ and above $1/\eta$ cost $O(\eta)$ since both filters are $O(\min(t^2,1))$. The integrals are $\pi/2$ and $\pi/3$. For the latter use the characteristic function of the difference of two uniform variables on $[-1,1]$, whose mean absolute difference is $2/3$, and integrate $1-\cos(at)$ against $dt/t^2$. This proves (6). Also (7) gives logarithmic growth $C_0\log X/2+o(\log X)$ of the truncated square-root moment of $\nu$. No interchange with a cutoff growing with $R$ is needed. Neither this coefficient nor a hard interval estimate has been transferred to an ordered scan.

**Limit of the test.** Equations (1)–(5) bound the cost of throwing away positive prediction weight. They leave the signed low contribution possible at arbitrarily long periods. In particular (5) has the wrong direction to furnish the required positive physical exponent.
