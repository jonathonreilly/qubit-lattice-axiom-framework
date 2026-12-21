# MP122i. Comparing fractional information and a return on a longer path

21 December 2026 UTC. Working proof. This is a probability estimate used for the fixed-coupling Wilson experiment. It does not require a spectral gap. No independent verification.

## 1. The path inequality

Let $p_0,\ldots,p_n$ be probability measures, $n\ge2$. Take consecutive joint laws with those marginals and densities $k_i(x_{i-1},x_i)$ relative to $p_{i-1}\otimes p_i$, bounded above and bounded away from zero. Each density integrates to one in either argument with the other fixed, almost everywhere. Let $K$ be the density of the endpoints of the Markov path, integrating $\prod_i k_i$ against the intermediate $p_i$. Write
$$
 0<t<1,\qquad t\le u\le t/(1-t),\quad
 c=u/(1+u),\quad r=t/c\ge1,\qquad
 H=\log\frac{\|k_n\|_\infty}{\operatorname*{ess\,inf} k_1}.
$$
For any pair density $k$ with marginal references $p,q$ put
$$
 M_t(k)=\iint k^{1+t}\,dp\,dq,\qquad
 T_{t,u}(k)=\int\left(\int k(x,y)^{1+u}dq(y)\right)^{t/u}dp(x).
$$
The order of the coordinates in $T$ matters. Then
$$
 \boxed{\displaystyle
 M_t(K)\le T_{t,u}(K)\le
  e^{t H/(n-1)}
  \left[\frac1{n-1}\sum_{i=1}^{n-1} M_t(k_i)^{1/r}\right]^r .}    \tag{1}
$$
The loss in the log is divided by the number of joints **between** the steps. In particular for $u=1$, $1/2\le t<1$ this bounds a fractional moment of the squared row norms by single-step information of order $1+t$. At $u=t/(1-t)$, $t^{-1}\log T_{t,u}$ is Sibson information of order $1+u$ from the **second** endpoint to the first. Indeed optimizing the first reference density $h$ minimizes $\int h^{-u}(\int k^{1+u}dq)\,dp$ at $h$ proportional to $(\int k^{1+u}dq)^{1/(1+u)}$ by Hölder. Compare [Esposito, Gastpar and Issa, Definition 3.1 and Theorem 3.1](https://arxiv.org/pdf/2405.08352v3#page=7). Keep the first marginal fixed in $M_t$, whose log divided by $t$ is ordinary Rényi divergence from the product.

**Proof.** The lower estimate is monotonicity of power means of $k(x,\cdot)$ under the probability $k(x,y)dq(y)$. For the upper use the following inequality on every path except a null set, with the arguments suppressed,
$$
 1\le e^{c H/(n-1)}
          \frac1{n-1}\sum_{i=1}^{n-1}(k_i/k_{i+1})^c .
$$
Indeed the geometric mean telescopes. Insert this into the path integral. A term now contains two consecutive steps replaced by
$$
      L_i(x,z)=\int k_i(x,y)^{1+c} k_{i+1}(y,z)^{1-c}dp_i(y).
$$
The norm in the second argument in $L^{1+u}$ is at most $\int k_i(x,y)^{1+c}dp_i(y)$ by Minkowski and $(1-c)(1+u)=1$. Raise this to $r$ and use Jensen under $k_i(x,y)dp_i(y)$ to bound it by $\int k_i(x,y)^{1+t}dp_i(y)$. The remaining steps on the right contract the inner norm by conditional Jensen in reverse time. Those on the left contract the outer $L^r$ norm by Minkowski followed by Jensen. The triangle inequality in the mixed norm and the power $r$ now give (1). There is no factor growing with the number of paths.

## 2. Sharpness for reversible positive transfers

For $u>t/(1-t)$ even fixed strictly positive reversible transitions with nonnegative spectrum at each size need not have the same two large-volume rates in the long-time limit. Here is a sequence. There are $N$ ordinary and $N$ rare states $o_i,a_i$. Their respective individual probabilities are $1/[N(1+\delta)]$ and $\delta/[N(1+\delta)]$, with $\delta=N^{-b}$, $0<b<\min(1,t/(1-t))$. Start with
$$
 \begin{array}{ll}
 Q(a_i,a_i)=Q(a_i,o_i)=1/2,& Q(o_i,a_i)=\delta/2,\\
 Q(o_i,o_l)=(1-\delta)/N+(\delta/2){\bf1}_{i=l}
 \end{array}
$$
and zero elsewhere. Detailed balance holds. On the two types constant in the index the eigenvalues are $1,(1-\delta)/2$. On each centered index direction the two-type matrix has determinant zero and trace $(1+\delta)/2$. Mix $Q$ equally with an independent redraw from the stationary law to get $P$. It has all entries positive and nonnegative spectrum.

Let $k_j$ be the time-$j$ density relative to the stationary product. For any fixed $j\ge1$ the density off equal indices is bounded by a constant. Indeed any change of index redraws it uniformly and the type transition into rare from ordinary is at most $\delta$ at every lag by detailed balance. On equal indices the densities in the ordinary, cross and rare cases are bounded by $C(1+N\delta),CN,CN/\delta$, respectively. For the first bound, without an index refresh an ordinary start must first stay by the $\delta/2$ term or enter rare. On a rare diagonal the density is at least $4^{-j}N/\delta$. Thus
$$
   M_t(k_j)\asymp_j N^t\delta^{1-t}.
$$
In fact the contributions are bounded by a constant plus constant multiples of $N^t$ times $\delta^{1+t},\delta,\delta^{1-t}$, and the last grows by the choice of $b$.

From $o_i$ the probability of being at $a_i$ at lag $nj$ is at least $\delta 4^{-nj}$. Keeping just this outcome in the inner integral gives
$$
       T_{t,u}(k_{nj})\ge C_{n,j,t,u} N^t \delta^{t/u}.
$$
The log difference divided by $\log N$ has lower limit at least $b(1-t-t/u)>0$ at every fixed $n,j$. This persists taking the lags to infinity **after** the size limit. Yet $H=O(\log N)$ in (1). In particular the range $t\ge1/2$ for $u=1$ cannot be extended by positivity and reversibility alone with a log cost $o(\log N)$ in that order of limits. This example has no Wilson locality.
