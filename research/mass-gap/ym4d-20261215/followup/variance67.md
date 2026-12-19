# VA67. A spatial volume bound for the variance in the actual Wilson direction

19 December 2026 UTC. Input 81cd167b0. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof, independent verification open.

Use [FL64](flow64.md) and [DR66](direction66.md)'s ordinary isotropic SU(2) Wilson torus, exponent $\beta\ge1$ times the sum of plaquette half traces, probability Haar. Write $N=3s^3$ for the number of spatial links at each time, even $s\ge8$, period $2B=4d$, $d\ge2$. Read $X,Y,Z$ at $0,d,2d$. Read the first steps $A,C$ from $X$ along the two arcs to $Z$, each including the incident temporal links. Write $u_A,u_C$ for the starting gradients of the two step log weights in the unit three-sphere metric, in common left rotation frames. The quantities of DR66 are
$$
 p=E(u_A\mid X,Y,Z)-E(u_A\mid X,Z),\qquad
 \Sigma=\operatorname{Cov}(u_A\mid X,Z).
$$
For a nonempty set $S$ of $r$ starting links use subscripts $S$ for restriction or principal submatrix. In the following norms one may **fix $Z$ and every starting link off $S$**, keeping their true conditional law on the rest. The set can be chosen using $Z$ before revealing $X$. For $q\ge1$,
$$
 \boxed{\displaystyle
 \left\|\operatorname{tr}\Sigma_S^2\right\|_q
      +\left\|p_S^t\Sigma_S p_S\right\|_q
       \le C\beta^2(rq+q^2).}                                      \tag{1}
$$
All constants are absolute. One may replace $Y$ by any reading of the first arc, with independent randomization if desired. The second bound uses its **own** posterior prediction and the original two-pin covariance. All starting links can be available in every prediction.

In particular the full integrated price in DR66 is $O(\beta^2N)$. For any event $E$ of conditional probability $\epsilon>0$, including events selected using all three pins, its contribution to either mean is bounded by
$$
          C\beta^2\epsilon\{r\log(e/\epsilon)+\log^2(e/\epsilon)\}.  \tag{2}
$$
This follows by Hölder at $q=\log(e/\epsilon)$. The estimate still lacks a factor going to zero with $E|p|^2/(\beta N)=j(0)/(2\beta)$. In particular it does not settle the desired bound proportional to $\beta E|p|^2$ or the exponential endpoint rate.

## 1. A local divergence with a uniform exponential moment

Keep the indicated exterior fixed throughout. Let $\ell_A$ be half the spatial log action on $X$ plus $\beta\sum_i x_i\cdot a_i$ for the transported next links. Use $\ell_C$ similarly. Put
$$
 a=u_{A,S}/\sqrt\beta,\quad c=u_{C,S}/\sqrt\beta,\quad
 D=\beta^{-1}\Delta_S\ell_A+|a|^2+a\cdot c .
$$
Here $a,c$ denote scores, distinct from the transported links. Given the two steps and $Z$ the variable part of the starting log density is $\ell_A+\ell_C$. Thus $D$ is a weighted divergence. We claim
$$
        E e^{tD}\le e^{Crt^2}\quad (|t|\le c_0),\qquad
        \|D\|_l\le C(\sqrt{rl}+l)\quad (l\ge1).                      \tag{3}
$$

First both $a+c$ and $a-c$ have exponential moment against any fixed $v\in\mathbb R^{3r}$ at most $\exp(C|v|^2)$. For the sum translate the free links by left rotations with velocities $v/\sqrt\beta$. At fixed steps, Taylor's bound for the two logs and Haar invariance suffice. For the difference translate in opposite directions and then integrate the steps and the remaining paths. The two resulting factors are $T^B(X_+,Z)$ and $T^B(X_-,Z)$ with opposite translations of the free links. Their integral is bounded by the unshifted square integral by Cauchy as in [TW66 (6)](twist66.md). Each log has second derivative bounded by $9|v|^2$ along these paths since each spatial face contributes at most half the square of the sum of its four speeds in scaled units. This proves the same type of moment bound for $a,c$ separately by Cauchy. Testing against an independent Gaussian vector of covariance $2h I$ and integrating shows
$$
      E\exp(h(|a|^2+|c|^2))\le\exp(Crh),\qquad 0\le h\le h_0 ,
$$
by another Cauchy inequality and the Gaussian square moment.

Now flow only $S$ with velocity $\nabla_S\ell_A/\beta$ at fixed steps. Denote the resulting point by $\phi_t X$. Let $H_t$ be the change of $\ell_A+\ell_C$ plus the log Haar Jacobian. Substitution gives $E e^{H_t}=1$, and $H'_t=D(\phi_t X)$. The covariant Hessian norms of either log restricted to $S$ are at most $9\beta$ by the geodesic bound. Also
$\|\nabla_S\Delta_S\ell_A\|\le C\beta\sqrt r$ since the restricted Laplacian multiplies each face term by $-3$ times its number of active links, and each link has bounded incidence. The speed is $|a|/\sqrt\beta$ at the moving point. In parallel frames the derivatives of both scaled gradients have length at most $9|a|$ there. Integration on $|t|\le1$ therefore gives
$$
        |H_t-tD|\le C t^2(r+|a|^2+|c|^2)
$$
with the right side evaluated at the initial point. Apply Cauchy to $e^{tD}=e^{H_{2t}/2}e^{tD-H_{2t}/2}$ and use the square moment. This proves the first part of (3). Optimizing the two signs of $t$ gives a tail $2\exp[-c\min(b^2/r,b)]$ at threshold $b$, yielding the second part by integration.

## 2. Center twice before squaring

At fixed $X,Z$ the steps are independent with the same law. Write $m=E(a\mid X,Z)$ and $M=\Sigma_S/\beta$. Remove the two one-step projections from $D$ and add its common mean back. Exactly
$$
 D-E(D\mid X,Z,A)-E(D\mid X,Z,C)+E(D\mid X,Z)
       =(a-m)\cdot(c-m)=K.                                        \tag{4}
$$
In particular the potentially extensive Laplacian never has to be bounded on its own. By contraction of conditional expectation, $\|K\|_l\le4\|D\|_l$. Two different projections now yield
$$
 E(K^2\mid X,Z)=\operatorname{tr}M^2,\qquad
 E\big[E(K\mid X,Y,Z,C)^2\mid X,Y,Z\big]=p_S^t\Sigma_S p_S/\beta^2.
$$
For the second, the inner projection is $p_S\cdot(c-m)/\sqrt\beta$ since the second arc is conditionally independent of the entire first. Apply Jensen with (3) at $l=2q$. This proves (1).

One consequence for the **full** normalized matrix $M$ is
$$
 E\operatorname{tr}\mathbf1_{[h,\infty)}(M)\le CN/h^2,\qquad
 E|\mathbf1_{[h,\infty)}(M)p|^2/(\beta N)\le C/h
 \qquad(h>0).                                                       \tag{5}
$$
The second also follows from $\operatorname{Cov}(p\mid X,Z)\preceq\Sigma$. These are bounds on the number and total force weight of large directions. For example, an eigenvalue of size $\sqrt N$ carrying order $\sqrt N$ of the squared scaled prediction would use order $N$ of (1), while the prediction per link vanishes. This arithmetic possibility is not a Wilson construction. It explains why the volume estimate and rare-event removal alone leave the long-time problem open.
