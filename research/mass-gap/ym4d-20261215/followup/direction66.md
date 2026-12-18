# DR66. Large variance in the actual prediction direction

18 December 2026 UTC. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Input 0f992db05. Working argument on [TW66](twist66.md). [Finite controls](direction66.py) and [output](DIRECTION66.txt). Independent check open.

At the identity initial row the large variance of TW66 has an important limitation. Every remote row still permits a common conjugation at the start, so the predicted tangent vector vanishes. Here we test the variance in the **actual** direction chosen by the true pins, including a quantitative lower on the prediction.

Take $k=B=2d\ge4$ in TW66 on the ordinary period-$2B$ torus. Use $w,z,\theta$ there and put $R=\sqrt s/k$. For the true adjacent step and complete rows write
$$
      p(x,y,z)=E(u_A\mid x,y,z)-E(u_A\mid x,z),\qquad
      \Sigma(x,z)=\operatorname{Cov}(u_A\mid x,z).
$$
As in FL64 (3), $E|p|^2=N j(0)/2$. For large $\beta$ and $s^2 k^3\log(2\beta)\le c\beta$ with sufficiently small absolute $c$, on an open set of positive probability for the actual $(X,Y,Z)$,
$$
       \boxed{\quad |p|\ge c_1\beta R,\qquad
       p^t\Sigma(x,z)p\ge c_1\beta^2 R^2 |p|^2.\quad}              \tag{1}
$$
In the second test the vector is fixed by the three pins and evaluated against the *reference* covariance given the two outside pins. Thus even restricting the direction to $p$ does not restore an essential supremum of order $\beta$ or $\beta^2$ along the family of TW66. Any such integrated inequality required after multiplication by **every** nonnegative function of the three pins fails too. The unconditional integral with its prescribed weights remains a different question.

## 1. Select the starting holonomy

Take $y=1$ and
$$
           x_e=\exp(t w_e),\qquad t=(\beta R)^{-1}.
$$
For comparison use the two bridges from identity, to $z$ in $k$ steps and to identity in $d$ steps. Work in temporal gauge as in TW66, and retain the first spatial row $a_1$ in that frame. On either reference bridge put
$$
      U=s^{-3/2}\sum_v \mathbf i\cdot\operatorname{Im}a_{1,v,1},
              \qquad W=U/R,\quad J=\log(2\beta).
$$
On the first bridge let $D$ be the excess action of TW66 (4) and on the second the full nonnegative action. On each bridge
$$
     \Pr(D\ge b)\le\min(1,\exp(C s^3 k J-\beta b)).
                                                                    \tag{2}
$$
Use the Haar-ball lower on the shifted normalizer in TW66 §2, also valid about identity on the shorter arc. On the long arc $E W=0$, $E W^2\ge c_2>0$ and $|W|\le C+C\sqrt D/R$ by TW66 (5) and conjugation symmetry. On the short arc $E W=0$, $|W|\le\sqrt{2D}/R$ by the first temporal action alone. The size condition gives $s^3 k J/(\beta R^2)\le c$. Integrating (2), on the short arc $E W^2\le Cc$ and on both arcs
$$
                     E (1+|W|^4)e^{4|W|}\le C .                   \tag{3}
$$
Indeed beyond a sufficiently large fixed threshold $v$ the tail of $\sqrt D/R$ is bounded by $\exp(-\beta R^2 v^2/2)$ and $\beta R^2$ is uniformly large.

Changing the first row from identity to $x$ has log likelihood, before normalization and dropping constants,
$$
  \beta s^{3/2}\sin(t/s^{3/2}) U+
        \beta(\cos(t/s^{3/2})-1)\sum_v\operatorname{Re}a_{1,v,1}
                    =\lambda W+H,\quad
    \lambda=\frac{\sin(t/s^{3/2})}{t/s^{3/2}},\quad
      |H|\le1/(2\beta R^2).
$$
There are no spatial changes to the interior law. On the long bridge the pure tilt by $\lambda W$ gives a mean at least
$$
       \frac1\lambda\log E e^{\lambda W}
                   \ge \frac1\lambda\log(1+\lambda^2 c_2/2)>c_3>0
$$
by convexity, symmetry under sign reversal of $W$ and $\lambda\in[1/2,1]$. It retains a variance bounded below. Indeed the original masses of $W$ in two intervals $[a,b]$ and $[-b,-a]$ are bounded below for fixed $0<a<b$ by (3), symmetry and the second moment. The tilted masses there are still bounded below by (3). Including $H$ preserves these bounds and changes the mean by at most $C/(\beta R^2)$, by normalization and (3). On the shorter bridge the absolute tilted mean is at most $C\sqrt c$ by Cauchy, (3) and Jensen on the denominator. Choose $c$ small enough in that order.

## 2. The pin determines the direction

The projected score divided by $\beta R$ at the new row is
$$
     \cos(t/s^{3/2}) W
        -\frac{\sin(t/s^{3/2})}{R s^{3/2}}
                                \sum_v\operatorname{Re}a_{1,v,1}.
$$
This is the derivative along $w$ in the left multiplication frame. The spatial term is zero at the flat row. The second summand has absolute value at most $1/(\beta R^2)$. Thus the long-bridge reference variance in direction $w$ is at least $c_4\beta^2 R^2$ and the two conditional means differ in that direction by at least $c_5\beta R$. These are exactly the two bridges appearing in $p$, by the Markov property. Translation invariance of the specified pins makes each mean constant within an edge direction. Reflection of either transverse axis fixes the pins and negates the corresponding coordinate of the mean, since those starting edges equal identity. Conjugation by the circle fixing $\mathbf i$ leaves only its axis in colour. Hence $p$ is parallel to $w$. The strict bounds persist with smaller constants in an open neighborhood by continuity, and positivity gives positive probability. This proves (1).

For $s\asymp\beta^{3/10}$ and $k\asymp\beta^{1/10}$, $R^2\asymp\beta^{1/10}$. This example is a joint weak-coupling family. Its size restriction does **not** cover arbitrarily large periods at fixed coupling or the large-side range of CB66. It defeats uniform estimates over all these pins and sizes. It does not disprove an average specific to the actual predictor, an inequality for a different size range or the requested exponential upper.
