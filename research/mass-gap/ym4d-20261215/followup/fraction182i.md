# SF182i. A sum over splits on the same Wilson torus

23 December 2026 UTC. OpenAI Codex. Working proof. On the pure isotropic four-dimensional Wilson SU(2) law of [ES182i](strip182i.md), fix an even period $n=2j$ and an even spatial side $s\ge8$. Write $V=s^3$, $a=j-k$, $b=j+k$ and use
$$
 \Phi_k=G_{n-2k}+G_{n+2k}-2G_n,\qquad
 L_k(h)=d_a(h)+d_b(h),\qquad F_k(h)=L_k(h)/\Phi_k .
$$
These losses erase the **whole** spatial strip through the starting row, condition on the complete exterior and use the two duplicate experiments separately. Set a fraction with zero denominator to zero. The bound here needs no choice of measurement inside the strip. Later we also test the particular matrix estimate of [EM182i](matrix182i.md) directly against the signed loss.

## 1. Finite sum rule

For integers $h\ge1$, $2h\le K\le j-\max(8,2h)$, and $\Phi_h>0$,
$$
 \boxed{\quad
 \sum_{k=1}^K L_k(h)\le2h\,\Phi_{K+h},\qquad
 \sum_{k=1}^K F_k(h)\le C h\big(1+\log(\Phi_{K+h}/\Phi_h)\big).
 \quad}                                                               \tag{1}
$$
Only the second needs strict positivity at $h$. Either left side allows the maximum over widths through $h$ inside the sum by monotonicity of erasure. There is also a one-sided inequality. Put $D^+_k=D_b$ at this split, $\kappa_m=G_{m-2}+G_{m+2}-2G_m$. Then
$$
             D^+_k\ge D^+_1+\sum_{r=1}^{k-1}(k-r)\kappa_{n+2r}.      \tag{2}
$$
In particular at $k\ge2$ the long duplicate has its own lower from the neighboring curvatures to the right. The corresponding sum is empty at $k=1$.

### Proof

Use the single sequence $B_l$ on the ordinary period $n$ in ES §1. Put
$$
 R_k=B_{j-k}-B_{j+k},\qquad e_h=(G_n-G_{n+2h})/h,\qquad
 U_k=R_k-k e_h.
$$
These sequences in $k$ are odd for $R,U$. The two pin divergences equal $G_{n-2k}-G_n-R_k$ and $G_{n+2k}-G_n+R_k$. The first inequality of ES (1) gives
$$
       d_b(h)\le U_k-U_{k-h},\qquad
       d_a(h)\le U_{k+h}-U_k.                                       \tag{3}
$$
Indeed its two sums of slopes telescope to $B_{i-h}-B_{n-i+h}-B_i+B_{n-i}$. In (3) the width is fixed in $U$ even as the split varies. At width one we get $R_k-R_{k-1}\ge e_1$ by nonnegativity of $d_b(1)$. This is valid up to $K+h$ using the same four-row comparison, which only requires $a\ge2$ at width one. Thus (2) follows on summing and differencing the slopes of $G$. Also $U_k$ increases since $e_h\le e_1$. At $k\ge h$ convexity gives
$$
       0\le U_k\le G_{n-2k}-G_n-k e_h\le\Phi_k.                      \tag{4}
$$
Sum $U_{k+h}-U_{k-h}$ over $1\le k\le K$. The first $2h$ terms subtracted sum to $U_h$ by oddness. The last $2h$ terms are bounded by (4), giving the first result.

For the relative result charge $k<2h$ by one each. For $k\ge2h$ charge $(U_k-U_{k-h})/\Phi_k$. For the other increment charge $2(U_{k+h}-U_k)/\Phi_{k+h}$ if $\Phi_{k+h}\le2\Phi_k$ and $\log(\Phi_{k+h}/\Phi_k)/\log 2$ otherwise, since $F_k\le1$. This uses monotonicity of $\Phi$ by convexity. On each residue class modulo $h$ the log charges telescope or are bounded by that telescope. So are the other charges up to an additive constant per class. Indeed for $q\ge2h$,
$$
 \frac{U_q-U_{q-h}}{\Phi_q}
 \le\frac{U_q}{\Phi_q}-\frac{U_{q-h}}{\Phi_{q-h}}
                         +\log(\Phi_q/\Phi_{q-h})
$$
by (4) and $1-1/x\le\log x$ for $x\ge1$. This proves (1). Simply summing the last, coarser bound of ES (1) would discard the cancellation.

## 2. Actual fractions at arbitrarily late periods

Take large dyadic $J$, $\beta\ge J^2$, $s,n\ge64J$ even. With [NP171i (1)](near171i.md) one has, for $1\le h\le J$,
$$
 \boxed{\quad \frac1n\sum_{1\le k\le\lfloor n/4\rfloor} F_k(h)
         \le C\frac hJ\left(1+\frac{J\log(2+\beta)}{n}\right).\quad}    \tag{5}
$$
Indeed $\Phi_h/V\ge c J^{-5} e^{-Cn/J}$, while $\Phi_{K+h}\le G_{n-2K-2h}\le C\beta V$ by the constant test as in [SP182i §4](stationary182i.md). Also (2) gives $D^+_k/V\ge c J^{-3}\min(1,k/J)^2 e^{-Cn/J}$ at **every** $2\le k\le n/4$, by the adjacent lower of NP at $n+2r$ for $1\le r\le\min(\lfloor k/2\rfloor,J)$. The same conclusions extend on [TR181i](thin181i.md)'s inputs to $\sqrt\beta\le J\le C_*\beta^\xi$, $1/2<\xi<1/2+25/849$, with constants allowed to depend on those exponents and size factor.

Every period in (5) is allowed, with no spatial limit or period average. If $h\log(2+\beta)=o(J)$ the mean fraction on any positive proportion of these splits tends to zero, including after space first with any common subsequential limits. The same bound holds for the fraction of the **signed** loss $\mathcal D_{2a}-\mathcal D_n$ where $\mathcal D_m=2G_m-G_{2m}$. Indeed
$$
 \mathcal D_{2a}-\mathcal D_n-\Phi_k
       =(G_{2a}-G_{4a})-(G_{2b}-G_{2b+2a})\ge0
$$
by convexity. For $h=O(\beta^{9/17})$ choose $\xi$ a little larger on the extended inputs. This precludes a uniform fixed fraction by the entire conditional strips at those tunings. The mean estimate alone allows exceptional splits, including the single adjacent curvature.

## 3. The matrix contribution to the signed loss, including adjacent increments

At curvature $\kappa_m$ take the matrix of EM at $a=m/2-1,b=m/2+1$. Define $W_m$ to be the supremum of $\|L\|_{\rm HS}^2/10$ over its admissible disjoint lists, allowing any finite number of labels and any restriction of its positive spectral sum to unordered pairs. Then
$$
                  0\le W_m\le\min(\kappa_m,C V m^{-6}).             \tag{6}
$$
Indeed each list has at most $3V$ blocks. Each of the two conditional costs dominates one twentieth of the squared norm. With $q$ disjoint classes allow also the full matrix divided by $q$ before taking its norm. For the ceiling, each rectangular block between two classes has squared norm at most the product of the two diagonal block Hilbert–Schmidt norms by positivity and Cauchy on their Gram factors. Sum over $q^2$ ordered pairs. This allowance does not change (6).

For even $n\ge16$ and even $l\ge2$ form $W(n,l)$ by substituting $W_m$ at every occurrence of $\kappa_m$ in
$$
 \mathcal D_n-\mathcal D_{n+l}
   =\sum_{t=n,n+2,\ldots,n+l-2}
             \left(2\sum_{m=t+2,t+4,\ldots,2t}\kappa_m+\kappa_{2t+2}\right)
$$
as in [FL181i (3)](fraction181i.md). It follows by summation that
$$
 \boxed{\quad 0\le W(n,l)\le C V n^{-4}\min(l/n,1).\quad}            \tag{7}
$$
The loss itself is at least $cV J^{-3}\min(l/J,1)e^{-Cn/J}$ in §2 by summing the first $J$ adjacent curvatures for each of the first $\min(l/2,J)$ values of $t$. Thus the ratio is at most $C J^{-1}(J/n)^4 e^{Cn/J}$ there. It vanishes uniformly in $l$ for $64\le n/J=o(\log J)$. In particular for $s\ge n$, $\beta\ge n^2$, take the dyadic floor of $n/64$ to get $O(1/n)$. This conclusion needs no short-pressure equivalent.

So the normalized simultaneous **lower bound** of EM, even at all bands together and optimized separately at every period, can account for only a vanishing fraction there. Its exponential detection at fixed coupling is consistent with this failure. Equation (7) does not bound arbitrary nonlinear use of the measurements. Equation (5) covers the full conditional experiment in a different average. Neither rules out a positive gap at the as yet unidentified interacting scale.
