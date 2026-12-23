# OS176i. The odd force after a common noisy observation

23 December 2026 UTC. OpenAI Codex. Working proof on [ER93 (1) and the Gaussian estimate following it](rate93.md), [GS89 (1)](subtract89.md) and their stated inputs. This is a second test of the endpoint response. It uses the pin-dependent forces of both incident steps and keeps the full intermediate label. In particular it gives a vanishing trace-norm estimate for the **change of the entire posterior covariance**, without a spatial cutoff on its two indices.

## 1. Ordinary circle and bounds

Use the ordinary four-dimensional pure isotropic Wilson SU(2) setup of [QP93](quaternion93.md), even spatial side $s\ge8$, period $4d$, $d\ge2$, fixed $0<\beta<\infty$. Let $J=(X,Z)$ be the two opposite rows at $0,2d$, $n=6s^3$ the number of links in those rows, $Y$ the row at $d$. Take $a,c$ the two real half-force vectors on **both** pins, in the same invariant orthonormal frames, without division by $\sqrt\beta$. Each is the gradient of the log weight on its own arc including the two spatial half weights. They are iid given $J$, and $c$ is conditionally independent of $(a,Y)$. Put
$$
 m=E(a\mid J),\quad M=\operatorname{Cov}(a\mid J),\quad
 M_Y=\operatorname{Cov}(a\mid J,Y),\quad D=M_Y-M,\quad
 \delta=I(A_1;Y\mid J)/(n/2)
$$
with $A_1$ the full first step on the forward arc. All vector or matrix squared norms below include expectation and division by $n$, summing all entries. Write $[B]=E\operatorname{tr}B/n$. Let $\rho$ be the fourth root of ER93's function, thus $\exp[-c_*(\log\log(e^e+x))^2]$, $c_*=1/(64\log 2048)$.

In fresh standard Gaussian noise observe
$$
 H_t=\sqrt{t/2}\,(a+c-2m)+\xi,\qquad
 v_t=E[a-c\mid J,Y,H_t],\qquad V(t)=\|v_t\|^2 .
$$
The backward conditional mean given $J,H_t$ equals the forward one by exchange symmetry. Thus $v_t$ measures the entire change in predicting the difference on adding $Y$. For $0<r\le1/4$,
$$
 \boxed{\quad
 \frac{j(0)}2 + \frac r2
  \left[D\left(I+\tfrac r2(M_Y+M)\right)^{-1}D\right]
      \ \le\ V(r)\ \le\ C_\beta\left(\frac{\delta}{r}+r\rho(1/r)\right).
       \quad}                                                        \tag{1}
$$
In particular, uniformly in $s$,
$$
 \boxed{\quad
 [|M_Y-M|]\le C_\beta\sqrt{\rho(d)},\qquad
 [D(I+d^{-1/4}(M_Y+M))^{-1}D]\le C_\beta\rho(d).
 \quad}                                                              \tag{2}
$$
Here $|D|=\sqrt{D^*D}$. One may take a test matrix of operator norm at most one **after seeing the pins and label** in the trace pairing of (2). More exactly,
$$
 V(r)-V(0)=\frac12\int_0^r
   \|\operatorname{Cov}(a-c,a+c\mid J,Y,H_t)\|^2\,dt                 \tag{3}
$$
and this exact nonnegative increment dominates the displayed resolvent term. For $r=\sqrt{\delta/\rho(1/\delta)}$ at small positive $\delta$, even with the common observation the upper stays $C_\beta\sqrt{\delta\rho(1/\delta)}$, with the indicated relaxation of the double-log coefficient. For $r=d^{-1/4}$ the mean square in (3) averaged over the whole interval is $O_\beta(\rho(d))$.

## 2. Retaining the cancellation

The posterior of the difference with the label is a martingale along the Brownian version of this common observation. The likelihood is exponential linear in the record with compensator minus half the time times the squared signal. Differentiating its quotient gives the conditional cross covariance against the innovation, as in [SD76 (3)](signed76.md). This proves (3) and monotonicity. At zero $V(0)=j(0)/2$ by [FL64 (3)](flow64.md) at each end. Conditional linear regression of $a-c$ against $H_r$ at $J,Y$ already gains the second term in (1), since the conditional cross covariance is $\sqrt{r/2}\,D$ and the record covariance is $I+r(M_Y+M)/2$. No Gaussian prior for the fields is used.

At precision $t$ first take two independent noises and observe **separately**
$$
 h_a=\sqrt t(a-m)+\xi_a,\qquad h_c=\sqrt t(c-m)+\xi_c .
$$
Then $H_t=(h_a+h_c)/\sqrt2$. Let $b(h_a)=E(a-m\mid J,h_a)$ and $p_t=E(a\mid J,h_a,Y)-E(a\mid J,h_a)$. Identical functions $b$ apply on the two arms. We have
$$
                        \int_0^\infty\|p_t\|^2\,dt\le 2\delta .       \tag{4}
$$
Indeed the integral to any time is twice the conditional information between $Y$ and the first record divided by $n$, by the Gaussian log likelihood calculation in SD76 §1. It is bounded by twice $I(a;Y\mid J)/n$. The two incident forward steps at opposite pins are independent given $J,Y$ by the bridge decomposition, and their individual information costs agree by reflection. Their joint cost is therefore at most the sum of their two separate costs. This proves (4) even for $d=2$.

For any matrix $L=L(J)$ write $b(h)=\sqrt t Lh+e(h)$. Predict first from both records and then discard their difference. Conditional independence and the independence of $\xi_a-\xi_c$ from the noise sum give
$$
          (I-tL)v_t=E[p_t+e(h_a)-e(h_c)\mid J,Y,H_t].                \tag{5}
$$
In particular the **linear** response to the common noise cancels, including its largest spatially coherent part. Replacing the two $b$ terms by their separate norms would leave an error at order $t$ in (1).

## 3. An approximation on the unlabelled prior only

Take $L=M\,\mathbf1_{[0,t^{-1/2}]}(M)$. Then $\|tL\|_{\rm op}\le\sqrt t$. For $t\le1/2$,
$$
 \|e(h_a)\|^2
   =\|b(h_a)\|^2-t[L^2]+t^2[L^2 M]
   \le C_\beta t\rho(1/t)^2.                                       \tag{6}
$$
The equality follows by projection on $h_a$. For the upper use ER93's Gaussian estimate, namely $|\|b(h_a)\|^2/t-[M^2]|\le C_\beta\rho(1/t)^4$ in GS89 notation, and $[M^2]\le C_\beta$. The last term is at most $t^{3/2}[M^2]$. To bound the omitted square, truncate $M$ in spatial range at $R=t^{-1/12}$. The near matrix has absolute row sums at most $C_\beta R^3$ by the bounded force entries, independent of the side. Its operator norm is below $t^{-1/2}/2$ for sufficiently small $t$. On each omitted eigenvector the norm of the far matrix is therefore at least half the eigenvalue. Sum squares and use the spatial tail of ER93 (1). This costs $C_\beta\rho(t^{-1/12})^4\le C'_\beta\rho(1/t)^2$ since $\log\log(e^e+t^{-1/12})=\log\log(e^e+t^{-1})+O(1)$. The factor two of slack matters here. Enlarge the constant away from zero.

Use (5) and (6) for $r\le t\le2r$ to get $V(r)\le V(t)\le C(\|p_t\|^2+C_\beta t\rho(1/t)^2)$. Average in $t$ and use (4). This proves (1), even with $\rho(1/r)^2$ in its upper bound. By FL64 (1)–(2) and its information proof, $\delta\le C_\beta/d$. For (2) use $r=d^{-1/4}$ for large $d$ and use $\rho(d^{1/4})^2\le C\rho(d)$, also valid for the optimized choice with $1/\delta$ in place of $d$ and $1/r$ in place of $d^{1/4}$. The trace norm follows by factoring $D$ through the square root of the positive matrix in the inverse, since $[I+r(M_Y+M)/2]\le C_\beta$ by bounded entries. Enlarge constants on the remaining finite range of $d$, using $[|D|]\le[M_Y+M]$ and the contraction bound for the weighted square from $-M_Y-M\preceq D\preceq M_Y+M$.

## 4. What failed

The sign in (3) is favorable at every precision. It comes from predicting the difference while observing the sum. Observing and predicting the same forward arm instead leaves the negative covariance term of SD76. The information budget (4) is for the separate display, so moving it to the common display costs the nonlinear remainder (6). A Gaussian prior would have an exact linear prediction with $L=M(I+tM)^{-1}$, but $I-tL$ then has arbitrarily small eigenvalues when $M$ is large. The inverse weight in (1) cannot just be deleted. For example a scalar positive entry $x$ on a fraction $x^{-2}$ of directions has mean square one but weighted square $1/(1+rx)$ and mean absolute size $1/x$. This only tests the inference. These directions have not been exhibited in the Wilson posterior. The unrestricted high singular values and the exponential upper remain unresolved.
