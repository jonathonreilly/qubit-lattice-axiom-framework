# RT76. A finite-volume comparison with the entire excited trace

19 December 2026 UTC. OpenAI Codex, owner-assigned lane ID GPT-6.3-Astra/max gap-20261215-mini63. [Search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round76.md). Working proof. Independent verification open.

On the ordinary Wilson tori of [FL64](flow64.md) let $R=T/\|T\|$, $N=3s^3$, $B=2d\ge4$ and use the long circle of period $2B$. Write $\psi$ for the positive unit Perron vector in probability Haar, $P=\psi\otimes\psi$ and $r$ for the largest eigenvalue off the top, zero for rank one. Set
$$
 D_b=\operatorname{Tr}R^b-1,\qquad
 I_l=I((X_1,\ldots,X_l);X_d\mid X_0,X_{2d})\quad(1\le l<d).
$$
The $I_l$ here are **prefix** informations. In particular $I_1=\mathcal I$ of FL64, since the intervening temporal links provide no extra information once their incident rows are known. Write $\Lambda_B=N\mathcal A_{s,B}$ for the alternating loss of [AP75](alternate75.md). At every finite coupling $0<\beta<\infty$,
$$
 \boxed{\begin{aligned}
 C^{-1}D_B&\le N j(0)\le C D_{B-2},\\
 C^{-1}D_B&\le \Lambda_B\le 2D_B,\\
 C^{-1}D_{B-2l}&\le I_l\le C D_{B-2l},
 \qquad C=\exp(c_\beta N).
 \end{aligned}}                                                   \tag{1}
$$
Here $c_\beta$ is independent of both lengths and of the side. Thus on **any** sequence at fixed coupling with $B\to\infty$ and $N=o(B)$,
$$
 \boxed{\displaystyle
 \max_{a\in\{j(0),\,\mathcal A_{s,B},\,I_1/N,\,D_B\}}
                         |a^{1/B}-r|\longrightarrow0.}             \tag{2}
$$
The same comparison holds for $(I_l/N)^{1/(B-2l)}$ when $N=o(B-2l)$. This allows a macroscopic fraction of a bridge. The moving $r$ need not converge. In particular, on such thin spatial sequences a uniform upper strictly below one on the roots would have to exclude even one soft nonconstant mode of the whole torus. There is no proviso on its multiplicity, local matrix elements or survival in the limit. Compare [DE64 §5](detect64.md) and [DB75 §2](doubling75.md) at fixed side.

## 1. Uniformity in the power

In the proof $C$ can change at every occurrence while retaining the form above. The one-step kernel of $T$ and its norm lie between $\exp(-c_\beta N)$ and $\exp(c_\beta N)$ by the count of bounded plaquette exponents and testing the constant. Thus $C^{-1}\le R(x,y)\le C$ and $|\nabla_x R(x,y)|\le C$ by the same local count. Use the usual Wilson positivity, or expand the exponential dot kernel in tensor powers, sandwich between positive spatial multipliers and average gauge rotations. The product dot kernel commutes with the gauge projection and so do the spatial multipliers. The full symmetric transfer is positive semidefinite. The strictly positive kernel gives a simple top eigenvalue by taking absolute values in the maximum Rayleigh quotient, since a sign change would strictly improve it.

The equation $R\psi=\psi$ bounds the maximum to minimum ratio by $C$, hence $C^{-1}\le\psi\le C$ by normalization and $|\nabla\psi|\le C$. The one-step kernel is between $C^{-1}P$ and $CP$ **pointwise**. Composing the right side of each comparison with any power leaves $P$ fixed. Therefore for every $n\ge1$
$$
 C^{-1}\le R^n(x,y)\le C,\qquad |\nabla_x R^n(x,y)|\le C .
$$
The gradient bound follows by differentiating the first step. All powers here denote operator products. Also $1\le\operatorname{Tr}R^{2n}\le \operatorname{Tr}R^2\le C$.

For $K=R^n$ the squared second norm of $K-P$ on two rows is $D_{2n}$. No kernel of rank at most one can do better. Indeed project the output of $K$ off its proposed one-dimensional range, losing at most $\|K\|_{\rm op}^2=1$ from the squared Hilbert–Schmidt norm.

## 2. Lower bounds by three rank-one comparisons

For $n=d$ the joint density of $X=X_0,Y=X_d,W=X_{3d}$ is
$$
 K(x,y)K(x,w)R^{2d}(y,w)/\operatorname{Tr}R^{4d}.
$$
It is uniformly between $C^{-1}$ and $C$. The force square in [FL64 (3)](flow64.md) is the mean squared $x$ gradient of $\log(K(x,y)/K(x,w))$, giving $N j(0)$. For fixed $y,w$ use product sphere Poincaré in $x$ on the ratio itself, whose gradient is bounded by $C$ times this log gradient. Thus with $b(y,w)$ the Haar mean of the ratio in $x$,
$$
 \int |K(x,y)-K(x,w)b(y,w)|^2\,dx\,dy\,dw\le C N j(0).
$$
For every fixed $w$ the subtracted kernel has rank one in $x,y$. This gives the first lower bound.

Write $a(x)=\|K(x,\cdot)\|_2$, $f_x=K(x,\cdot)/a(x)$ and $h(x,z)=\langle f_x,f_z\rangle$. For each $z$ use the rank-one kernel $a(x)f_z(y)$. The squared row distance is $2a(x)^2(1-h)\le C(-2\log h)$. Average over $x,z$ and compare probability Haar with $R^B(x,z)^2/\operatorname{Tr}R^{2B}$ as in §1. This proves the second lower bound by AP75 (1).

For $I_l$ the earlier prefix drops out given $X_l,X_0,X_{2d}$ by the bridge rule. At fixed $X=x,X_{2d}=z$ the joint density of $X_l=v,Y=y$ is
$$
   p(v,y)=R^l(x,v) R^{d-l}(v,y) R^d(y,z)/R^{2d}(x,z).
$$
Let $q$ be the product of its marginals. Both are between $C^{-1}$ and $C$. The divergence from $q$ is at least $C^{-1}\|p-q\|_2^2$ by the second derivative of $a\log a$. Divide out the two outer factors and restore the scalar denominator. This turns $p$ into $R^{d-l}$ and $q$ into a rank-one kernel at bounded cost. The last lower bound follows even at the specified ends.

## 3. Upper bounds and the joint limit

In the last calculation replace $R^{d-l}$ by $P$ and renormalize the resulting density to obtain a product. Its distance from $p$ in second norm costs at most $C\sqrt{D_{2d-2l}}$, since the outer factors and the new normalizer are bounded above and below and the change of mass costs at most the second norm of the change. Use chi-squared and minimization of divergence over products. This proves the $I_l$ upper. For $\Lambda_B$ use AP75 (1) and $\log(1+D_B)\le D_B$.

For $K=R^d$ subtract $\nabla\log\psi(x)$ from both scores. The squared integral in Haar of either new score is bounded by
$$
 C(\|\nabla_x(K-P)\|_2^2+\|K-P\|_2^2)
             \le C D_{B-2}.
$$
Indeed $\nabla_x(K-P)=(\nabla_x R)(R^{d-1}-P)$ as a kernel product, and $\nabla_x R$ has squared Hilbert–Schmidt norm at most $C$. Use the actual joint density comparison once more for $j(0)$. This proves (1).

For every even $b>2$, $r^b\le D_b\le r^{b-2}\operatorname{Tr}R^2$. Thus the roots in (2) are bounded below by $e^{-O_\beta(N/B)}r$ and above by $e^{O_\beta(N/B)}r^{1-4/B}$ for $B>4$. The power converges uniformly to the identity on $[0,1]$, including at zero. The same argument with the remaining distance proves the prefix claim. These are comparisons of the actual costs on finite tori, with no limit law input. They provide neither a strict uniform upper on $r$ nor control of sectors of a matched continuum construction. The exponential volume expense prevents using (2) in the spatial-first limit.
