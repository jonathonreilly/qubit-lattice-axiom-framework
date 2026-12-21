# CT125i. Sharpness at order three halves with a moving exterior

21 December 2026 UTC. Working comparison for [OH125i](overlap125i.md) and [RP125i](project125i.md). The skew stationary marginal in [SQ81 §3](square81.md) already distinguishes a conditional pair from its square. Here one common transfer and a strictly positive joint dynamics implement all the exterior labels at once. Both unconditional marginals are uniform, and the operator sandwich costs $o(1)$ even before dividing by volume. There is **no** spatial Wilson specification in this example.

## 1. A finite positive transfer

Take integers $V\to\infty$, $N=2^V$, $d=N^a$ for fixed $a\ge1$. The cube variable $x$ and exterior $b$ each run from 1 to $N$, with counting measure for $x$ and uniform probability for $b$. Set
$$
 f_b(x)=\frac{1+(d-1)1_{x=b}}{\sqrt{d^2+N-1}},\qquad p_b=f_b^2,\qquad
 P=(1-\epsilon)I+\epsilon{\bf1}{\bf1}^*/N,\qquad \epsilon=1/(8d).
$$
Use ordinary matrices, so $P$ acts by summing matrix entries times function values on either slot. Write $f(x,b)=f_b(x)$, $U=P\otimes P$. Define
$$
       T=U+\operatorname{diag}(1-(Uf)/f),\qquad
       Q(i,k)=T(i,k)f(k)/f(i)
$$
for full states $i,k$. Then $Tf=f$. In fact $Uf=(1-\epsilon)^2 f+(1-(1-\epsilon)^2)\bar f$ with $\bar f$ the constant mean. Since
$\bar f/\min f=(d+N-1)/N\le2d/N$, the diagonal correction is $O(1/N)$. Its negative part is at most $1/(2N)$ and $U\ge(1-\epsilon)^2 I$ as quadratic forms. Thus $T$ is positive definite and strictly positive entrywise. $Q$ is stochastic and reversible for $p_b(x)/N$, with a simple Perron level. The other levels of $T$ are at least $1-O(1/N)$. In particular the joint edge collapses. On nonnegative tests
$$
          e^{-Cj/N}P^j\otimes P^j\le T^j
                          \le e^{Cj/N}P^j\otimes P^j               \tag{1}
$$
by the diagonal estimate, the positive diagonal lower of $U$ and multiplication.

Let $j=o(N)$, allowing a fixed lag. Write $A=P^j$, $D=(P^{2j})_{\rm diag}$, $G=\log\operatorname{Tr}P^{2j}$. Then $D=1+O(j/N)$ pointwise and $G=\log N+O(j/N)$. The matrix of the amplitude map on orthonormal bases is $[f_b(x)]/\sqrt N$. Its largest singular value is $(d+N-1)/\sqrt{N(d^2+N-1)}$, the others $(d-1)/\sqrt{N(d^2+N-1)}$. Thus its mixture has largest eigenvalue at most $4/N$ and all Rényi entropies equal $\log N+O(1)$. Also $\nu=e^{-G}D$ is uniform, and $\int f_b\sqrt D$ is bounded above and away from zero for **every** exterior. All these rates coexist with a positive volume-first heat residual $\log 2$.

## 2. How far the zero log moment extends

Let $q_b$ be the true pair given the initial $b$ and $\tau_b$ the terminal marginal, using $Q^j$. For $i_b=\log(q_b/(p_b\tau_b))$ and every fixed $t\ge0$,
$$
 \boxed{\displaystyle
 \lim_{V\to\infty} V^{-1}\log E_{q_b}e^{t i_b}
          =[1-2a(1-t)]_+\,\log 2 .}                               \tag{2}
$$
This holds also if the exterior at the terminal time is read. Indeed given $b$ the joint mass at $x,y,c$ is $f_b(x)T^j((x,b),(y,c))f_c(y)$. Under the comparison (1) the terminal mass at $y,c$ becomes
$(A f_b)(y)A(b,c)f_c(y)$. The two terminal laws therefore agree within $e^{\pm Cj/N}$ and $(A f_b)(y)/f_b(y)=1+O(j/N)$ uniformly by the same mean calculation. Thus the full likelihood is within $e^{\pm C'j/N}$ of
$$
                 A(x,y)/(f_b(x)f_b(y)).
$$
The factor is independent of $c$, so the same holds after summing out $c$. The projected joint is within the same factors of $f_b(x)A(x,y)f_b(y)$.

The diagonal contribution alone is at least $e^{-C_t j/N}\sum_x p_b(x)^{1-t}$. Conversely for either terminal record the likelihood is bounded by $1/p_b(x)$ since a conditional point mass is at most one. This proves (2) by summing the one large and $N-1$ small atoms. At $t=1$ the normalized square concentrates on $x=y\ne b$, with $i_b/V\to 2a\log 2$ there. Indeed each diagonal contributes at least $e^{-Cj/N}$ out of at most $N$ in total.

At $a=1$ the factor two in [OH125i (5)](overlap125i.md) is attained and **every** $t>1/2$ has positive rate. Taking $a>1$ changes the transition point without changing the residual. Taking the lag to infinity at fixed $N$ would instead erase the signal by strict positivity. This rules out extrapolation of the volume-first estimate by the two-ended comparison, positivity and the spectral entropy bounds alone. It does not address a fixed local interaction across increasing sizes, a translation-compatible family of exterior laws or the Wilson value of $s_*$.
