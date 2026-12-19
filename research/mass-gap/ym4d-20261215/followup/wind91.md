# WI91. Exact signs and large covariance blocks on two observed Wilson windings

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof after [SG91](signed91.md) 43bcbd7dd. Independent check open.

Keep the OP86 torus, $A$ empty and $L=Y$ or $(Y,W)$. Take the deterministic visible set $R$ consisting of the $s$ sites $(a,0,0)$ on each of $X,Z$. All three outgoing links at each such site are displayed. The only cycles in this graph are the two straight direction-one windings. Write $U,V$ for their ordered products starting at $a=0$. In this note $K$ keeps just the off-diagonal pairs on the **same** line. The following statements distinguish a fixed display, a fixed mask, and averaging masks.

## 1. A failure at every fixed coupling

For each $i$ on the first line put $a_i=I(J_i;L\mid J_{R\setminus\{i\}})$. For $i,j$ distinct on it use the signed pair change in SG91 with visible set $R\setminus\{i,j\}$. Then
$$
 \boxed{\quad a_i=I(U;L\mid V)>0,\qquad D_{ij}=-a_i,\qquad
              \sum_{j\sim i}|D_{ij}|=(s-1)a_i .\quad}                 \tag{1}
$$
Exchange the lines for the other sites. Hence the degree loss cannot be removed in a bound of **absolute** changes by returned gains for every mask, even with $d$ fixed. The entire sum here has favorable sign in SG91 (6).

Indeed the marginal density on these two lines conditional on any given $L$ is a function of the two holonomies only, central in each separately. Change vertex frames independently at times $0,2d$. Trees can be set to identity, including the two dangling links at each site, leaving one conjugacy class in each unicyclic component. This is the forest observation of [round 78](loops78.md) applied to the paired pins. The product Haar reference pushes to independent Haar for the holonomies. Integrating out **one** triple from the first line leaves all its remaining readings independent Haar, also independent of the second line and $L$. Adding back the triple is equivalent for information to adjoining $U$. With two omitted, adding just one conveys nothing about $L$. The chain rule gives the sign in (1).

If $I(U;L\mid V)=0$, reflection interchanging $X,Z$ and fixing $Y,W$ gives $I(V;L\mid U)=0$. The conditional law of $L$ would be a function of $U$ alone and also of $V$ alone. The joint density is strictly positive, so it would be constant. This contradicts strict correlation of the winding half traces at $X,Y$. To see this, their means vanish by multiplying by $-1$ on all direction-one links crossing a fixed spatial seam at **every** time. For multiplication $M$ by the winding half trace on gauge-invariant slice functions, the unnormalized correlation is
$$
      \operatorname{Tr}(M T^d M T^{3d})=\|T^{d/2} M T^{3d/2}\|_{\rm HS}^2>0
$$
with unnormalized Wilson transfer $T$. On that subspace $T$ is positive and injective. Temporal links implement gauge averaging, and between the two positive spatial half weights the kernel is the product convolution by $e^{\beta\operatorname{Re} x}$, $\operatorname{Re}$ denoting quaternion scalar part. This convolution preserves invariance. Its multipliers are strictly positive since each SU(2) character occurs in some power of the defining character and all exponential coefficients are positive. Thus both powers have dense range and $M$ is nonzero. All trace products here are finite by the bounded finite-volume kernels and $d\ge2$.

Even averaging independent reveals restricted to **one** line, leaving all other sites hidden, gives exactly $p^s I(U;L)$ at reveal probability $p$. Its logarithmic derivative times $p$ is $s$. The same trace test proves the coefficient is positive. This does not compute the derivative for homogeneous reveals over the whole plane.

The price in (1) can be very small in absolute units. In fact uniformly in $d$,
$$
         a_i,\ r_{ij}^2 \ \le\ C(1+\beta)^{3/2}
                                   e^{-c(s-1)/(1+\beta)}.           \tag{2}
$$
For $r_{ij}$ this holds for every off-pair display. Conditional on the second line, the density of the two missing triples is $f_V(x S y H)$, where $x,y$ are their direction-one links, $S,H$ complete the ordered winding from $x$ and $f_V$ is the density of $U$ given $V$. The two marginals are Haar, so $r_{ij}^2=\|f_V-1\|_2^2$. The same description of the winding holds also given $L$. Relative entropy to Haar bounds the gain after averaging, and is at most the squared distance of the density from one.

To bound each such distance condition on every link **off** the direction-one winding at $X$. No face contains two of its links. Its product therefore has a convolution density of $s$ translated central factors proportional to $\exp(b\cos\theta)$, $0\le b\le6\beta$, angle $\theta\in[0,\pi]$. Each density has supremum at most $C(1+b)^{3/2}$, and the angular band $[1,2]/\sqrt{1+b}$ has probability at least $c$. Both follow by integrating $\sin^2\theta$ with $1-\cos\theta\asymp\theta^2$. Every nonconstant multiplier has modulus at most $1-c/(1+b)$. Indeed on the band
$$
       |\sin(k\theta)/(k\sin\theta)|\le 1-c\theta^2
                                   \qquad (k=2,3,\ldots).
$$
If $k\sin\theta\ge2$ use $1/2$. Otherwise $k\theta\le 2\theta/\sin\theta$ is bounded there. For small $\theta$ this gives $k\theta<\pi$, and the ratio is the mean of cosines of the weights $(k-1-2j)\theta$ for $0\le j<k$. Use $1-\cos t\ge 2t^2/\pi^2$ and the mean square of the integer weights $(k^2-1)/3$. Away from zero only finitely many $k$ remain and the absolute ratios are strictly less than one. Translations are unitary. Apply the multiplier bound after the first factor in Haar $L^2$ and average by convexity. This proves (2).

## 2. The cost of squared blocks in the actual likelihood direction

Let $\beta\ge2$, $\delta=s^2d\sqrt{\log(2\beta)/\beta}$, and suppose $\delta$ is smaller than a universal constant. At every display of the specified mask,
$$
 \boxed{\quad
    r_{ij}^2\ge c/\delta\quad(i\sim j),\qquad
    \sum_i\|w_i\|_2^2\sum_{j\sim i}r_{ij}^2
                  \ge c(s-1)\delta^{-1}\|w\|^2 .\quad}             \tag{3}
$$
In particular this holds after averaging the fields and labels with that mask. The expected squared norm is positive by (1) and the one-site comparison in SG91. Moreover
$$
          \Pr\{\lambda_{\max}(K)\ge c(s-1)\mid R\}
                              \ge 1-C\delta^2 .                     \tag{4}
$$
There is no assumption of a prescribed flat pin in (3) or (4). For instance one may send $s,d$ to infinity together with $\beta=(s^2d)^3$. These estimates concern joint scaling, distinct from the fixed-$\beta$ statement (1).

To prove them, condition first on all readings of the second line. There is a flat configuration extending **any** such data. Take constant commuting spatial links with the required winding (a common $s$th root in direction one and identities elsewhere) and identity time links. Gauge transformations place the specified links on the unicyclic graph since its holonomy is correct. Put $D=\sum_\square(1-\operatorname{Re}U_\square)$. The conditional normalizer using $e^{-\beta D}$ and probability Haar on the free links is at least $\exp[-Cs^3d\log(2\beta)]$ by radius $1/\beta$ balls about this extension. The bound uses $O(s^3d)$ variables, mass at least $c\beta^{-3}$ per ball, and face chords at most $4/\beta$. Nonnegative divergence from free Haar gives $E[D\mid\text{second line}]\le Cs^3d\log(2\beta)/\beta$.

In temporal gauge along the intervening strip, the distance between the two winding half traces is at most the sum of the $2ds$ chords of the temporal faces over the winding. Telescope products of unit quaternions and use that a change of base frame preserves the trace. Thus
$$
   E[(\operatorname{Re} U-\operatorname{Re} V)^2\mid V]\le C\delta^2 . \tag{5}
$$
The bound is uniform. Conditioning also on the broken first line leaves this law of the scalar unchanged. A band of width $C'\delta$ about $\operatorname{Re} V$ therefore carries at least half the $f_V$ mass. Its Haar mass is at most $C''\delta$ since the scalar Haar density is bounded. Cauchy–Schwarz gives (3).

For (4) use the first line. At the realized display write $U_0$ for its product. At site $i$ use the function $\chi_k$ of the product with just that site's link varied, for an SU(2) character of dimension $k=2$ or $3$. This is a unit centered vector on the triple. For any two sites the corresponding bilinear block is
$$
             \frac{\chi_k(U_0)}{k^2}\int \chi_k(U)f_V(U)\,dU .
$$
Indeed put $a=x S y_0 H$, $b=x_0 S y H$, $g=x_0 S y_0 H$ in the two Haar integrals. The product becomes $a g^{-1} b$. Integrate the two characters by convolution, using centrality and $\chi_k*\chi_k=\chi_k/k$. The result is unchanged by cyclic shifts. For $z=\operatorname{Re} V$, one of $|2z|,|4z^2-1|$ is at least $1/2$. Choose that character on the whole first line. Its integral differs from its value at $V$ by at most $C\delta$ by (5). With probability at least $1-C\delta^2$ its value at $U_0$ differs by less than $1/4$ as well. All the selected blocks then contribute at least a common positive constant. Divide the sum by $s$ for the Rayleigh quotient. This proves (4).

The large positive spectrum need not point along $w$. The squared price in (3) **does** use $w$, but the exact signed change (1) is negative. Under homogeneous independent visibility $p$, this specified mask has probability $p^{2s}(1-p)^{2s^3-2s}$. No lower bound for the positive part in SG91 (6), failure of a bound averaged over those masks, or violation of a fixed-coupling physical gap follows.
