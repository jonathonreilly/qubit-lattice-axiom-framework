# PA197. A bound on the full sum of reflected sign pairs

26 December 2026 UTC. Working argument on one ordinary isotropic pure SU(2) Wilson circle. Probability Haar, action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$, $0<\beta<\infty$. Use [TS196 §§1–4](stack196.md) with the actual pins, order and two independent sets of private coins. There is no replication. The bound is finite and applies to every list there, before the spatial pressure or matching hypotheses.

## 1. Statement

Write $H=2j$, $r=\lfloor j/4\rfloor$, $g=\lfloor j/2\rfloor$, $j\ge16$. Let $T$ include both spatial half weights and the time-link average, divided by the Perron value on this same spatial torus. Write $K_l=T^l$ for its kernel against row Haar, $Z_l=\operatorname{Tr}T^l$. Set
$$
 h=2\lfloor g/4\rfloor,\qquad R=\log(Z_h/Z_H),\qquad
 P_2=\sum_{i<k} B_{J_{ik}}(g+2(r-r_k)).
$$
With $C_N$ the count from TS196 and $M_N=E(C_N-N/2)^2/N$, one has
$$
 \boxed{\quad 0\le P_2\le R^2+2R,\qquad
 M_N\le\tfrac14+\frac{R^2+2R}{2N}.\quad}                         \tag{1}
$$
Thus the divergence against the fair binomial costs at most $1+\log(N+1)+2(R^2+2R)/N$. Only the heat **difference** appears. The time $h$ here is shorter than the gap $g$ in TS196 (2). In particular this need not improve that information bound at every spacing. The physical heat estimate at interacting tuning is open.

## 2. A conditional triangular matrix

First take the separation $2t$, allowing either neighboring even gap if $g$ is odd. Put $X=X_0$, $U=X_r$, $Y=X_{r+t}$ and $Y'=X_{r+t-j}$ with cyclic indices. We have $h\le t$, $r+t<j$. The arcs from $Y'$ to $Y$ are conditionally independent and have the same law on reversing the second. This follows by cutting the Wilson integral at those two rows. The spatial half weights are retained and the time links on the two arcs are distinct. Integrate the coins on each arm separately.

Given $X,Y$, write $\mu$ for the posterior of the whole first list $S$, $\mu_0$ for its law given $X$ alone, and $D=D_{\rm KL}(\mu\Vert\mu_0)$. Set
$$
 U_i=S_i-p_i,\quad q_i=E_\mu[S_i\mid S_{<i}],\quad
 V_i=S_i-q_i,\quad d_i=q_i-p_i .
$$
Here $p_i$ still uses the original law given $X,S_{<i}$. The segment from $X$ to $Y$ is screened from $Y'$ by its endpoints. Integrating the last private coins gives
$$
 E[A_i A_k\mid Y,Y']=\tfrac14 E[E_\mu U_i U_k\mid Y,Y'].
$$
Consequently by conditional Jensen,
$$
 P_2(2t)=\sum_{i<k}E|E[A_i A_k\mid Y,Y']|^2
 \le\tfrac1{16} E\sum_{i<k}|E_\mu U_i U_k|^2 .                     \tag{2}
$$
The notation $P_2(2t)$ changes the initial gap only. Each product ends at its own face $r_k$. In (2) the expectation on the right uses the true joint marginal of $X,Y$, since the unobserved opposite cut is integrated out. The common posterior inside each product matters.

Put $b=\sum_i E_\mu d_i^2\le2D$ by the chain rule and binary Pinsker on that prefix. Since $V_k$ is a martingale difference and $i<k$,
$$
 E_\mu U_i U_k=E_\mu V_i d_k+E_\mu d_i d_k .
$$
The $V_i$ are orthogonal in the posterior with norms at most one. Bessel, omitting zero vectors, gives $\sum_{i<k}|E_\mu V_i d_k|^2\le b$ after summing over $k$. The strict upper triangle of the drift Gram matrix has squared norm at most $b^2/2$ by Cauchy. Hence the sum on the right inside (2) is at most $2b+b^2\le4(D+D^2)$. This pays no multiplicity $N$ on the first term. Dropping the term $E_\mu V_i d_k$ would discard the dependence on the earlier sign.

## 3. Two reciprocal kernels

By the row Markov property, given $X,U$ the first list is independent of $Y$. Thus $D$ is at most the relative entropy of $U$ given $X,Y$ against its law given $X$. The corresponding likelihood ratio at the actual triple is
$$
 \Lambda=\frac{K_t(U,Y)K_H(X,X)}
                   {K_{H-r}(U,X)K_{r+t}(X,Y)}.                       \tag{3}
$$
Indeed the two densities are $K_r(X,U)K_t(U,Y)/K_{r+t}(X,Y)$ and $K_r(X,U)K_{H-r}(U,X)/K_H(X,X)$. Given $X,Y$ use the **first** of these when taking $E[\log\Lambda\mid X,Y]$. All kernels in (3) are strictly positive continuous on the finite lattice.

Let $f(v)=\sqrt{K_h(v,v)}$ and $L_l(v,w)=\log[f(v)f(w)/K_l(v,w)]$ for $h\le l<H$. These are nonnegative losses by Cauchy between two kernels of length $h/2$ with contraction in the middle. The same upper for $K_H(X,X)$ yields
$$
 \log\Lambda\le L_1'+L_2',\quad
 L_1'=L_{H-r}(U,X),\qquad L_2'=L_{r+t}(X,Y).
$$
For either actual pair $v=X_a,w=X_{a+l}$ the marginal is $K_l(v,w)K_{H-l}(w,v)/Z_H$ against product row Haar. Cancellation of just the first factor gives
$$
 E e^{L_l(v,w)}=\langle f,T^{H-l} f\rangle/Z_H\le Z_h/Z_H .
$$
This is the unequal-length version of [RC190 (1)](relative190.md). No product of the two reciprocal kernels is integrated. Since $z\mapsto\log^2 z+2\log z$ is increasing and concave for $z\ge1$, each $E[(L_i')^2+2L_i']\le R^2+2R$. Conditional Jensen for the increasing convex $x^2+x$ on $x\ge0$ gives
$$
 E[D^2+D]\le E[(L_1'+L_2')^2+L_1'+L_2']
              \le4(R^2+2R).
$$
Combine with (2). For odd $g$, [IP191 (4)](offset191.md) bounds each middle return by the geometric mean of its two neighbors, hence also by their arithmetic mean. Both even bounds used the same $h$ and the same unreflected list. Now (1) follows by [TS196 (9)](stack196.md).

## 4. Why the square can be necessary

Take fixed $j$ divisible by eight, $g=2t$, and $N$ independent two-state circles with normalized one-step transfer $(1+\rho xy)/2$ on $x,y=\pm1$, $0<\rho<1$. Use the pin at zero and one private sign per component with mean $(\sigma_r-\sigma_{r-1})/2$ for its state process $\sigma$. This is an abstract test of the estimate. On one component the correlation at separation $a$ is $k_a=(\rho^a+\rho^{H-a})/(1+\rho^H)$ by the two eigenvectors. Symmetry gives $p=(k_r-k_{r-1})\sigma_0/2$. With $Y$ the cut at $r+t$,
$$
  E[(S-p)Y]=(k_t-k_{t+1}-(k_r-k_{r-1})k_{r+t})/2>0,
$$
since $k_a$ decreases strictly up to the midpoint. Thus $c=E|E[A\mid Y,Y']|^2>0$ by Cauchy. Independence of these **whole** components with their coins gives $P_2=\binom{N}{2}c^2$ whereas $R=N\log[(1+\rho^h)/(1+\rho^H)]$. No bound $o(R^2)$ for large $R$ holds uniformly from the circle and sign assumptions alone. This example has a fixed positive one-step spectral loss even as $N$ grows. At a fixed period it lacks the growing physical separation of the mass test.

**Limits.** Distinct times of the private draws, positivity in the transfer spectrum and the true top normalization are used separately. A static tensor factor multiplies both traces by the same dimension. It can add vacuum directions without changing (1). For $N=L^{3+o(1)}$ a bound $R\le L^{\alpha+o(1)}$ with $\alpha<3$ gives an exponent at most $\max(0,2\alpha-3)$ for the count divergence. This is conditional. A logarithmic saving alone need not supply the required power. [Finite diagnostics](pairs197.py) check a bridge, a nonzero prefix term and the two neighboring gaps. No independent or formal review.
