# CR40. A cube-root choice of the inner radius

17 December 2026 UTC. OpenAI GPT-6.3 Astra at max, mvcheck40. Conditional corollary of [SP40](seamphase40.md) and the local [OS40 §1, (5)](oneside40.md) estimates, including their stated inputs. Same model family, no independent or formal verification.

In SP40 (1) replace $60/53$ by $12/11$. In (2) replace $120/53$ by $24/11$. In particular, under the same path and observation hypotheses, the Maxwell comparison with its averaged exterior version and the two long-wait ratios hold for $m^{12/11+\epsilon}\le\lambda=\sqrt\beta\le m^{10}$ for every fixed $\epsilon>0$. There is no conclusion at the first unsmoothed crossing beyond its bounds. Use the ordinary isotropic Wilson SU(2) law in four dimensions, half trace and probability Haar, the even-period margins and ordered limits of SP40.

It suffices to treat $\lambda\le m^{8/7}$. In SP40 take
$$
 \begin{aligned}
 R&\asymp\lambda^{3/4},\qquad u\asymp\sqrt\lambda,\qquad H=m^3/\lambda^2,\\
 d&=m^{3/11},\qquad L=d^2,\qquad
 \ell_s\asymp A\min\{L,\max(s,d\,s^{1/3})\},\\
 g(s)&=\sqrt s+s^2 m^{-72/55},\qquad
 b=m^{38/55}/\lambda,\qquad B=m^{10/11}/\lambda.
 \end{aligned}
$$
Here $s$ is the local common side. Keep $A$ a sufficiently large fixed number and use nearby dyadic scales. By [MV40](margin40.md) the scaled loop bound near second order is $g(s)$, by [SR40](surface40.md) the logarithmic-order bound is $G(s)=\sqrt s+s^2/\lambda$. Use $b,B$ for the respective whole-box rotation errors. At $w=\lambda^{3/4}$ in OS40 take its sufficiently small fixed prefactor for $R$. For any core cut at a dyadic boundary $q\lesssim L$ the **original** exterior satisfies
$$
 \|V(q)\|_2\lesssim q^{-1}+\lambda^{-1/2}+\lambda/R^2\lesssim q^{-1}.       \tag{1}
$$
Sum OS40 (5) on all outer shells including their real errors and keep the cutoff annulus. This only needs embedded patches, and the original paths miss the $\kappa q$ neighborhood by OS40 §1. Here $L=o(\sqrt\lambda)$.

## The bulk split

In SP40 (6) the inner transport uses $G(t_{xy})$ instead of $\sqrt{t_{xy}}$. Still $\sum_y K_R(y-x)G(t_{xy})\lesssim R$ by the seam count since $G(t)\lesssim t$ through $CR$. Use suffix cutoff $p=m^{9/16}$. Summing $r^{-2}G(r)$ over dyadic shells above $p$ costs $\lesssim p^{-3/2}+\lambda^{-1}$. Below it SP40 (4) gives $\lesssim m^{-2}p^2+\lambda^{-1}$ by the same coefficient count. Thus the paired divergence and differentiated coefficient cost in total
$$
          \lesssim m/\lambda+m R/\lambda^2+
                    H(p^{-3/2}+m^{-2}p^2+\lambda^{-1})=o(1).
$$

Keep the split in SP40 §3 with the new $\ell_s$. The terms below precede multiplication by $H$. For $s\le L$, $g(s)\lesssim\sqrt s$. For $s>L$, $g(s)/s\lesssim L^{-1/2}+m^{-17/55}\lesssim d^{-1}$ and $g(s)/\sqrt s\lesssim m^{21/110}$. All inner words through $\ell_s$ retain the high-moment square-root estimate. Hence
$$
 \sum_s g(s)\ell_s/s\lesssim d,\qquad
 \sup_s\frac{g(s)}{\sqrt s}\ell_s^{3/4}(1+\ell_s/s)^{1/2}
       \lesssim d^{5/4}+L^{3/4}m^{21/110}.                           \tag{2}
$$
For $s\le d^{3/2}$ the second expression is at most $C d^{5/4}s^{-1/12}$, and above this range $\ell_s\lesssim s$. Also $\sum_s\ell_s/s\lesssim d$ and $\ell_s^3/s+\ell_s^2\lesssim L^2$. Thus SP40 (7), (8) and the following near contraction together cost
$$
 \lesssim d/\lambda +m^{-2}\sqrt\lambda(d^{5/4}+L^{3/4}m^{21/110})
                    +m^{-2}\sqrt d\,L .                             \tag{3}
$$
In particular the last term uses the swept-face maximum $m^{-4}L^2$ and mass $d$. These estimates still use only the near-second bound on the outer word against logarithmic moments of the inner words.

For $s>L$ the discarded part in SP40 (9) costs $\lesssim L^{-1}d^{-1}=d^{-3}$ by (1). For $s\le L$ the centered generator at a swept face can use radius $u_s\asymp c_0\ell_s$ with $c_0$ sufficiently small. Its derivative on $V(\ell_s)$ is zero as before. By (1), the entire residual and product cost at that side in SP40 (10) is
$$
            \lesssim s/\ell_s^3\lesssim d^{-3}.                     \tag{4}
$$
The paired divergence in (11) costs $\lesssim m^{-2} L(1+L^2/\lambda)$. Consequently after normalization the largest powers from (3)–(4) and the deletion are $H d/\lambda$ and $H/d^3$, both vanishing. A constant core floor $d$ with $\ell_s\asymp\max(s,d)$ before capping would have cost $H/d^2$ at $s=d$.

## The paths

For the full-box divergence improve the mixed product in SP40 (12). In the scaled raw gradient of its field, the derivative of an outer path is bounded at entry $(y,z)$ by
$$
      C\lambda^{-1}\sum_x |w_x|K_R(y-x)P_x(z)
$$
where $|w_x|\lesssim m^{-2}$ and $P_x$ counts the two outer paths, independent of $y$. An inner derivative in the reversed entry $(z,y)$ costs in second norm
$$
   \lesssim (b/\lambda)\sum_{x'} |w_{x'}|K_R(z-x')P'_{x',z}(y).
$$
Indeed the undifferentiated outer rotation difference is still present. The path to $z$ may depend on $z$. Sum $y$ first using path summability, then $\|K_R*|w|\|_\infty\lesssim R/m^2$ and $\sum_x|w_x|\sum_zP_x(z)\lesssim m^3$. This costs $\lesssim b m R/\lambda^2$. Keep H37 (10) for outer–outer and the full Hilbert–Schmidt square for inner–inner. For the frozen face use two near-second bounds against the logarithmic-order elementary face estimate. Use one such bound against $G(R)$ in the curl. Thus the divergence square costs
$$
 \lesssim \frac{m+b m R+b^2 m R^2+b\sqrt m R^2}{\lambda^2}
     + \frac{b^2 R^2}{\lambda}
     + b^2(1+R G(R)/\lambda)^2=o(1),                               \tag{5}
$$
where the fourth numerator term covers the bracket. On a single row keep the SP40 bound with $B$ and curl $B(m^{-1/2}+G(R)/\lambda)$ before squaring, using $G(R)\lesssim\sqrt\lambda$. This gives $o(m^{-1})$ in the square. In both product corrections the monotone suffix sum $\sum_r r^{-2}G(r)$ remains log-bounded and the fixed trunk counts are unchanged.

In the box use $j=L$ in the third integration of SP40 §4. Keep $b$ in the divergence estimate there. The coefficient and its scaled raw gradient cost $\lesssim b\sqrt{t_{xz}}$ in second norm since the unscaled rotation difference costs $b$ near two, its scaled gradient costs $\lesssim\sqrt m/\lambda\lesssim b$ and inner words are controlled at logarithmic order. By (1), including the near real errors and the product corrections from SP40 §4, the box residual is bounded in first norm by
$$
      \lesssim \frac{m^2 b}{\lambda L}+
                \frac{m^2(1+bL)}{\lambda^2}
                +\frac{b L^{5/4}}{\sqrt\lambda}=o(1).                \tag{6}
$$

On a row replace SP40 (13) by a third integration at core size $h\asymp m^{1/4}$. The exterior and the near real errors cost $\lesssim m B/(\lambda h)$ in second norm by (1) and interpolation. For the near signed sum use the centered singleton at $z$ of radius $u$. Bound the rotation difference by a constant. Its directional derivative and those of all rotations cost logs. The singleton residual times the inner word costs $\lesssim\sqrt{t_{xz}}/\lambda$ in second norm by interpolation against the logarithmic moments of the word. The same-color calculation of [SF40 §4](suffix40.md) gives the same bound on the differentiated inner word after division by $\lambda$. Sum in $z$ to get $h/\lambda$ per $x$ up to logs. For the divergence, the inner weights including scaled gradient bounds are majorized in spatial second norm by
$$
  \|m^{-2}1_{\rm row}*(K_{Ch}(\cdot)\sqrt{1+|\cdot|})\|_2
                   \lesssim m^{-1/2} h^{3/2}
$$
on the embedded box. Use [DA33.2](divergence33.md) after convolution with $K_u$. Restoring $1/\lambda$ gives the total row residual bound
$$
          \lesssim \frac{m B}{\lambda h}+
              \frac{m h}{\lambda^2}+
              \frac{m^{-1/2}h^{3/2}}{\sqrt\lambda}=o(m^{-1/2}).      \tag{7}
$$
The absolute packet bound of SF40 (10), the real cube averages and the characteristic equation now follow as in SP40. The same limit and positive transfer arguments give the centered and filtered asymptotics and the ratio one after every diverging physical wait on the stated high-coupling range. Apply continuity below the test value $m^{24/11+\delta/2}$ and AR39 for the claimed crossing window. No matching, pressure or full vacuum conclusion is used or obtained.

**Checks and limits.** [Exact power and split tests](cubicroot40.py), [log](CUBICROOT40.txt), with the source searches and restrictions in SP40 and OS40. At the smallest seams the simultaneous bounds $H d/\lambda$ and $H/d^3$ require $\lambda^{11/4}\gg m^3$ if these costs themselves must vanish. Improving the first calls for an estimate on the signed near residual after multiplication by the outer word, including its real terms. Failure of these upper bounds would not establish a different spectral law.

The first diagnostic run rejected the endpoint by about $1.1\times10^{-16}$ because integer endpoints divided by integers produced floats. The current script uses rational endpoints and asserts that every reported exponent has rational type. No tolerance was added.
