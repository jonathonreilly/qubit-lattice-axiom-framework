# SS57. What the integrated assignment can cost in information

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-crittt57 and lead57. Same-family proof and diagnostic. No independent or formal verification. [TT57](tensor57.md) · [PE57](period57.md) · [EN57](enter57.md). No empirical or framework premise.

Apply the following to exactly the two records of the ordinary isotropic pure 4D Wilson SU(2) thermal law with probability Haar and plaquette half trace in TT57, or to PE57's two independently prepared cut sets. No density ratio bound or stationary comparison enters. Use $G(p,q)=\tfrac12\int(p-q)^2/(p+q)$ on probability densities. If $P$ is the one-pair law, $Q$ the product of its marginals, $I=D(P\Vert Q)$ and $V$ as in TT57, then
$$
 \mathcal D\le 1-(1-2G(P,Q))_+^2
 \le 1-\left(1-\min\{cI,18V\}\right)_+^2,\quad
 c=\sup_{r>0,\ r\ne1}\frac{(r-1)^2}{(r+1)(r\log r-r+1)}\le9/8 .    \tag{1}
$$
Thus $36V$ replaces $64V$. The direct heat comparison of EN57 (2) still allows more information when its wall hypotheses are available. An assignment test on two hidden independent completions cannot be justified by treating the displayed records as four independent observations.

## Two conditional laws

Condition on the two first displays, giving second densities $p,q$ before the fair swap. Put $m=(p+q)/2$, $x=(p-q)/(p+q)$. With $x,y$ iid evaluations under $m$, the conditional assignment cost satisfies
$$
 1-\mathcal D_{p,q}
   =E\frac{(1-x^2)(1-y^2)}{1-xy}
   =\sum_{k\ge0}(E[(1-x^2)x^k])^2
   \ge(1-G(p,q))^2.
$$
The formula follows by multiplying the two assignments and dividing by their mean. Absolute summation is allowed since $(1-x^2)(1-y^2)\le (1-|xy|)^2$. Work with strictly positive densities. Expanding squares gives
$$
 G(p,q)=\iint_0^\infty(p e^{-tp}-q e^{-tq})^2\,dt\,dz
$$
where $z$ indexes the second observation. Since the first two displays are iid, the variance identity in this Hilbert space gives $E G(p,q)\le 2 E G(p,\bar p)=2G(P,Q)$ with $\bar p$ the marginal. Use Jensen and the positive part for the first inequality of (1).

Write $\phi(r)=(r-1)^2/(1+r)$. Integration gives $2G(P,Q)\le c I$. To bound $c$, let $h=9(r\log r-r+1)-8\phi(r)$. The sign of $h''$ is that of $9-64r/(1+r)^3$, positive, negative and positive successively, changing first in $(1/4,1/2)$ and then in $(1/2,1)$. On the first convex interval the tangent at $1/4$ equals $3/100+(312/25-9\log4)r>0$, using $\log4=4\operatorname{atanh}(1/3)<104/75$ by three terms and a geometric tail. On the last convex interval use the zero tangent at one. Concavity handles the middle.

For the general class of positive pairs the best universal coefficient in $\mathcal D\le C I$ is $2c$. Indeed take binary margins $e,e$ with cell $P_{11}=re^2$ and send $e$ to zero for fixed $r>0$ different from one. Then $I=(r\log r-r+1)e^2+O_r(e^3)$ and $\mathcal D=2\phi(r)e^2+O_r(e^3)$ by the determinant formula of BS56. At $r=1/4$ this rules out $C=2$. This control need not come from a positive transfer.

## Paying for one prefix at a time

For strictly positive word laws $A,B$ update $x=dB/dA$ on a prefix to $xy$ using the next conditional ratio. Set $F(x)=\phi(x)$ for $x\le1$ and $F(x)=(x-1)^2/x$ otherwise. Then $F\ge\phi$, $F$ is continuously differentiable and
$$
 F(xy)-F(x)-F'(x)x(y-1)\le3\phi(y).
$$
When $x,xy\le1$ the ratio to $\phi(y)$ is $4x^2(1+y)/[(1+x)^2(1+xy)]\le1$. For $x\le1\le xy$ the same remainder for $\phi$ gets the additional $\phi(xy)/(xy)\le\phi(y)$. For $x,xy\ge1$ the remainder is $(y-1)^2/(xy)\le2\phi(y)$. For $xy\le1\le x$ set $u=1/x$ and $w=\sqrt{y(2-y)}\ge y$. The remainder equals
$$
 3-4y/(u+y)-(2-y)u\le (1-w)(3-w)\le 3\phi(y),
$$
using arithmetic-geometric means and $1-w=(1-y)^2/(1+w)$. Equality at $y=1$ uses the undivided expressions.

Since the linear part integrates to zero, telescope to get $G(A,B)\le3\sum E_A G(\text{next conditional laws})$. Apply this to $P,Q$ in the order $W$ then $Z$. At fixed $Z_{<j}$, the term averaged over $W$ is $G$ of the joint $(W,Z_j)$ and its product of marginals at this prefix. Apply the inequality again, putting $Z_j$ first. The following terms averaged over $Z_j$ at each joint prefix are TT57's $G(f,g)$. Thus $G(P,Q)\le 9 V$. This requires the same joint prefix distribution in both passes.

[Finite controls](sharp57.py) · [output](SHARP57.txt). No large-coupling bound on $V$ was obtained.
