# SC102. A one-link improvement of the full strong-coupling test

20 December 2026 UTC. Same-lineage working proof pending independent verification. Use [OF55 §§1,3](outside55.md) for the ordinary isotropic four-dimensional Wilson SU(2) slab with probability Haar, half trace, fixed end rows, and all temporal links integrated in the original variables. Keep its normalized transfer $R$ at the **original** $\beta$. Put
$$
 c^2=\frac14-\frac49\left(\frac14-\frac{1600}{8649}\right).
$$
For $0<\beta\le 2/17$, one has $18c\beta<1$. Let $\alpha>0$ solve
$$
                 2c\beta(6+\cosh\alpha+2\cosh(\alpha/2))=1 .
$$
Then on the full finite-side vacuum complement in OF55, $\|R^j\|\le e^{-j\alpha}$ for every integer $j\ge1$, uniformly in side. This modestly extends the $1/9$ range of OF55 (4). It gives the same loss for any nonzero state normalized again after any earlier wait. It gives no estimate at a diverging coupling.

Only the local variation comparison in that proof changes. For every intermediate conditional field $h$ on a one-link interpolation, $|h|\le6\beta\le12/17$. The conditional Haar tilt has density proportional to $e^{h\cdot x}$. As shown by the spherical differential equation in OF55 §3, the covariance is bounded by $I/4$ in every field. Integrating this Hessian bound from zero, the log normalizer is at most $|h|^2/8$ and the mean has length at most $|h|/4$. Thus the tilted density is at least $e^{-222/289}>4/9$, using $\log(9/4)\ge10/13$ by the hyperbolic arctangent series.

For a unit vector $v$, let $Y=v\cdot x$ and $m=E_hY$. At Haar the density is $(2/\pi)\sqrt{1-y^2}$ on $[-1,1]$. For $|a|\le1/4$ the Haar variance of $|Y-a|$ is minimized at zero. Indeed for $a\ge0$ its derivative is
$$
 2a-2 E_0|Y-a|\ E_0\operatorname{sign}(a-Y)\ge
 2a\big(1-\sqrt{1/4+a^2}\,4/\pi\big)\ge0,
$$
and the function is even. The variance at zero is $1/4-16/(9\pi^2)$. By the density lower bound and the variational characterization of variance, using $|m|\le1/4$ and $\pi>31/10$,
$$
 (E_h|Y-m|)^2=\operatorname{Var}_h Y-\operatorname{Var}_h |Y-m|
             \le c^2 .
$$
The elementary bound on $\pi$ follows already from the inscribed regular dodecagon. A unit field derivative of any event probability is at most $E_h|Y-m|/2$ in absolute value by centering. Thus a changed link costs at most $c\beta$ per shared plaquette since the field moves at most $2\beta$ per face. This retains a strictly positive variance discarded by Cauchy alone.

In OF55 §3 the positive comparison matrix therefore has all row sums at most $18c\beta$. Applied to the exponential time weight with pitch $\alpha$, the interior spatial multiplier is the left side of the defining equation and the temporal multiplier is $2c\beta(3+6\cosh(\alpha/2))\le1$. The same two boundary supersolutions give midpoint refresh contraction $1/(2\cosh^2(j\alpha))$. The OF55 bridge implication gives the displayed operator estimate. No action or time rescaling occurs. In particular the one-link lower density used here is unavailable uniformly along a weak-coupling running. A two-state centered ratio approaching one violates the conclusion at fixed $\alpha$ irrespective of its overlap with any chosen mark.

Exact factor check in Python 3, using rational upper bounds throughout.

```python
from fractions import Fraction as Q
s = Q(1,4)-Q(4,9)*(Q(1,4)-Q(1600,8649))
assert Q(222,289) < Q(10,13)
assert 0 < s * Q(36,17)**2 < 1 < Q(1,4)*Q(36,17)**2
print(s * Q(36,17)**2)
```
