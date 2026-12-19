# PE90. A shared plaquette cannot be canceled by marginalization

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof following [SC90](stars90.md) e5243560e. Independent check open.

Consider the ordinary four-dimensional SU(2) Wilson law at $0<\beta<\infty$ on the tori of [EH90](erase90.md), or **any** infinite Gibbs law for the same specification. There are absolute $c,C>0$ for which the following hold, with no assumption on the phase.

* Take two distinct links sharing a plaquette, and condition on its other two links and on **any** list of other links excluding the chosen two. Almost surely their mutual information under this conditional law is at least $c\beta^2 e^{-C\beta}$.
* On one spatial plane use triples and the notation of SC90. Count the unordered nearest-neighbor edges $i,j$ with one end in $K$ and the other in $D\setminus K$. Then
$$
         \boxed{ I(X_K;X_{D\setminus K}\mid\mathcal O_D)
                    \ \ge\ c\beta^2 e^{-C\beta}\,
                     \#\{\text{such edges}\}. }                   \tag{1}
$$
One may add other time planes to the conditioning. This strengthens the geometry of SC90 (1) and requires no lower bound on the mean plaquette. In particular **each** nearest-neighbor term $c_{ij}$ in EH90 is at least $c\beta^2 e^{-C\beta}$. The constants below are deliberately loose.

## 1. The mixture that needs testing

There is exactly one common plaquette in these sizes. With the other two sides fixed, make separate orthogonal changes of unit quaternion coordinates taking the common real half trace to $x\cdot y$. This uses left and right multiplication and conjugation, each preserving Haar probability. The five other plaquettes at each link give linear forms in that link. Consequently the conditional density relative to product sphere probability has the form $F/Z$ where
$$
       F(x,y)=e^{\beta x\cdot y}M(x,y),\qquad
       M(x,y)=\int e^{\beta(a\cdot x+b\cdot y)}\,d\nu(a,b),
       \quad |a|,|b|\le5,\qquad Z=\int F.                         \tag{2}
$$
Indeed first condition on the entire exterior by the Gibbs rule. On mixing its conditional laws incorporate the reciprocal normalizers into the positive mixing measure and normalize that measure to probability. The shared bilinear form stays fixed. This explanation also covers conditioning on an infinite sublist. No independence between $a$ and $b$ is available.

On the real spheres put $F_1(x)=\int F(x,y)\,dy$ and $F_2(y)=\int F(x,y)\,dx$. Define $G=F_1 F_2/Z$, $H=F-G$. The product of the marginals has density $G/Z$. The mixed variation on a fixed exterior, as in [the earlier boundary test](boundary24.md), by itself would not control cancellation after mixing. Here we show uniformly in the positive probability $\nu$ that
$$
                        \sup |H|\ge c\beta e^{-C\beta}             \tag{3}
$$
on the real product.

## 2. Two growth rates on a complex circle

Extend the integrals by bilinear dot products. For $z\ne0$ set
$$
       u=(z+z^{-1})/2,\qquad v=(z-z^{-1})/(2\mathrm i),
       \quad x=(u,v,0,0),\quad y=(u,-v,0,0).
$$
Use the same letters for the restricted holomorphic functions of $z$. Holomorphy follows by boundedness on compact annuli. For $|z|=r\ge1$ both complex Euclidean norms are at most $r$, and $x\cdot y=(z^2+z^{-2})/2$. Thus
$$
        \log|M|\le 10\beta r,\qquad
        \log|G|\le (12r+21)\beta .                                \tag{4}
$$
For the second estimate each marginal integrates the other entry on its **real** sphere and costs at most $(6r+5)\beta$ in the logarithm, and $Z\ge e^{-11\beta}$.

Let $m(r)$ be the circle average of $\log|M|$. It is convex in $\log r$. For example on a compact annulus remove all zeros with multiplicities by dividing by the corresponding factors $z-z_0$. The average log modulus of the nonvanishing remainder is affine in $\log r$ by the harmonic equation. Each removed factor adds $\max(\log r,\log|z_0|)$ by the logarithmic series and continuity of the integral at equality. There are finitely many zeros there since $M>0$ on the unit circle. Since $m(1)\ge-10\beta$ and $m(1/\mathrm e)\le10\mathrm e\beta$ by the same norm bound,
$$
                     m(r)\ge-\beta(10+40\log r),\qquad r\ge1.
$$
In particular at $R=1024$ some point of the arc set $\cos(2\arg z)\ge1/2$, of normalized length $1/3$, has
$$
        \log|M|\ge-\beta(30+120\log R+20R).
$$
Otherwise the average, using (4) off that set, would be too small. At that point $\log|F|\ge \beta(R^2/4-30-120\log R-20R)>(12R+22)\beta$. By (4) this gives $|H|\ge\beta$.

On the circle of radius $R^2$ we have $|H|\le C\beta e^{C\beta}$ for an absolute constant. Indeed in the integrals the exponents divided by $\beta$ are bounded by a constant depending only on the fixed $R$. Differentiate in $\beta$ holding $\nu$ fixed, using $Z\ge e^{-11\beta}$, and integrate from zero where $H=0$. This estimate uses the same $\nu$ only for the analytic comparison, regardless of how it arose in (2). The maximum principle on the annulus $1\le |z|\le R^2$ applied to $\log|H|$ minus an affine function of $\log|z|$ gives
$$
         \beta^2\le \max_{|z|=R}|H|^2
             \le \max_{|z|=1}|H|\,\max_{|z|=R^2}|H| .
$$
Points on the unit circle have real $x,y$. This proves (3). Quadratic growth of the common exponent in two simultaneously changed links is essential here.

On the real product the Lipschitz constant of $H$ is at most $C\beta e^{C\beta}$ by direct differentiation of (2). Thus at least half the lower bound in (3) holds throughout a ball of radius $c e^{-C\beta}$, decreasing $c$ if necessary. Its Haar volume is at least a constant times the sixth power of the radius by local spherical coordinates. Use $Z\le e^{11\beta}$ to obtain $\int |F-G|/Z\ge c\beta e^{-C\beta}$ with changed absolute constants. The divergence is at least half the square of this last integral by the binary entropy bound. This proves the first assertion.

## 3. Add across a cut

For each crossing edge $i,i+e_\mu$ take the link from $i$ to $i+e_\mu$ and the outgoing link in a different direction $\nu$ at $i+e_\mu$. The other two edges of this plaquette will be given. On any finite list of crossing edges greedily retain an absolute fraction so the starting bases have pairwise maximum distance greater than two. Each choice deletes at most $3\cdot5^3$ candidates. This separates the chosen plaquettes. Order the retained pairs as $(a_l,b_l)$ with $a_l$ in $K$. Put all the missing entries except these individual links into a list $U$ and use $\mathcal V=\mathcal O_D\vee U$. By the information chain rule
$$
 \begin{split}
  I(X_K;X_{D\setminus K}\mid\mathcal O_D)
   &\ge I((a_l)_l;(b_l)_l\mid\mathcal V)\\
   &\ge\sum_l I(a_l;b_l\mid\mathcal V,(a_h)_{h<l}).
 \end{split}
$$
In the first step move sublists of both arguments into the conditioning, discarding nonnegative terms. This also holds for infinite lists by the chain rule for the associated random elements. In the second expand the first list and restrict the second argument of each term. Both other edges of every required plaquette are known. Other missing links, including the later chosen pairs, can be integrated out by §1. This is why a proof just on the fully conditioned two-link density would not suffice. Apply the first assertion and exhaust finite lists. This proves (1).

In particular for any partition into **finite** groups, if the nearest-neighbor graph of the missing set has an infinite component, the sum in PT90 §2 diverges. Otherwise (1) would force only finitely many crossing edges, and deleting those edges cannot break an infinite connected component into exclusively finite components. There is also a direct test at any fixed missing probability $p>0$ for partitions with size bound $M$. Take disjoint rows of $M+1$ consecutive sites. Each wholly missing row forces a crossing, now with probability $p^{M+1}$. These costs can come entirely from nearby sites. They cannot be charged to the relative exterior tail. No lower bound for that tail, zero residual or physical gap follows.
