# SC308. One good arm suffices for seventeen omissions

31 December 2026 UTC. Working argument on [LE308](last308.md), with its actual normalized Wilson transfer, arbitrary normalized waits, adaptive preceding history $H$, at most $k$ missing non-cofacial links from a pool of $N$ and notation $v,f,L_M,J,Y,Z,c_\beta$. [Exact controls](seventeen308.py). Same family only.

For $\eta>0$ put
$$
 \kappa=3-9\sqrt{10}/10,\qquad D=c_{6\beta}^{-k}\exp(k\beta(\kappa+2\eta)).
$$
Then
$$
 \boxed{\sqrt J\le \sqrt{L_M}
 +\sqrt{D L_M+2\sqrt{2L_M}+2N c_\beta^{-5}\exp(-\beta\eta^2/40)} .}   \tag{1}
$$
In particular this tends to zero on [UV235 §1](outside235.md) with $M/m\to A>0$, $N$ polynomial in $\beta$, $k\le17$ and $\eta=1/1000$, since $17(\kappa+2/1000)11/(3\pi^2)<1$.

Let $g(Y)$ be $Pf$ on the spatial part of $Y$, and similarly for $Z$. By reversibility $E|f(X)-g(Y)|^2=L_M$, and $E|g(Y)-g(Z)|^2/2=\langle Pf,(I-P^2)Pf\rangle\le L_M$. Therefore $\sqrt J\le\sqrt{L_M}+\sqrt{E\operatorname{Var}(g(Y)\mid H)}$ by orthogonal projection.

Given $H$, write the copy law as $K(y,z)\nu(dy)\nu(dz)/Z_0$ using LE308 (3), with one common unary measure. Write $\mu$ for its one-record marginal. By the integral over the missing quaternions $K$ is a positive semidefinite kernel. Cauchy-Schwarz between the column at $y$ and the integrated column in that representation gives $(\int K(y,z)\nu(dz))^2\le K(y,y)Z_0$. Hence
$$
 \frac{d(\mu\otimes\mu)}{d\operatorname{Law}(Y,Z\mid H)}(y,z)
 \le \frac{\sqrt{K(y,y)K(z,z)}}{K(y,z)}.                              \tag{2}
$$

Call $y$ good when $|S_e-4b_e(y)|\le\eta$ for every missing edge. Suppose **either** endpoint is good, say $y$. On the right of (2) replacing $S_e$ by $4b_e(y)$ changes its logarithm by at most $2\beta\eta$ per edge by the unit gradient bound on the log moment generating function. With $t=b_e(y)\cdot b_e(z)$, the remaining ratio per edge is at most
$$
 c_{6\beta}^{-1}\exp\{\beta(3+\tfrac12\sqrt{20+16t}-\sqrt{26+10t})\}
 \le c_{6\beta}^{-1}e^{\beta\kappa}.
$$
Indeed $\Phi(u)\le e^u$ and $\Phi(u)\ge c_{6\beta}e^u$ on $[0,6\beta]$. The exponent in parentheses is maximal at $t=-7/20$ by differentiation. Thus (2) is at most $D$ except on bad-bad pairs.

Use the product law for the conditional variance of $g$ as half the expected square of its difference. Apply (2) on pairs with a good endpoint. On the rest bound the half square by $g(y)^2+g(z)^2$. Averaging gives
$$
 E\operatorname{Var}(g(Y)\mid H)\le D L_M +2E[g(Y)^2 1_{Y\text{ bad}}].
$$
This avoids a reciprocal conditional probability. To estimate the last term replace $g(Y)^2$ by $g(Y)g(Z)$ at cost at most $\sqrt{2L_M}$ by Cauchy-Schwarz. Now $g=P^{M+1}v$. Markov continuation from the two outer spatial rows turns this product under the mark into $v(X_{-M-2})v(X_{M+2})$, bounded above by the corresponding absolute product. Only now use a union bound over the pool.

For each fixed edge the four spatial staples of $X$ and the temporal staple toward $Y$ have sum of five plaquette costs, without $\beta$, at least $\eta^2/40$ if $|S_e-4b_e(Y)|>\eta$. Subtract $x_e$ in each term and use Cauchy-Schwarz with squared coefficients summing to $4+16$, and squared chords twice the costs. Apply the rotated deletion proof of LE308 §3 with these five plaquettes. More explicitly, let $B$ be the normalized slab operator between times $-M-2,M+2$ with this local event inserted. Use $\operatorname{Tr}(B^*B)^l$ since the temporal mark need not be symmetric. All $2l$ marks, including reflected ones, have distinct sets of five faces, all at the same step when rotating the axis of the missing edge to time. The bound before taking the $2l$th root is the original normalized unmarked trace times $(c_\beta^{-5}e^{-\beta\eta^2/40})^{2l}$. The resulting operator norm bound applies to the two absolute endpoints. This proves (1).

The comparison uses one endpoint only because the omitted part is tested against the same signal on a bad record. It supplies no uniform bound with this exponent on arbitrary pairs of records, and no whole-row contraction.

## What fails at eighteen

Allow arbitrary unary factors in (2). Take two records with $S_e=4r$ for one fixed unit $r$, $b_e(+)=r$, $b_e(-)\cdot r=-7/20$ on all $k$ links. Choose masses $\nu_\pm=K(\pm,\pm)^{-1/2}$. The joint table is
$$
 (2+2\epsilon)^{-1}\begin{pmatrix}1&\epsilon\\\epsilon&1\end{pmatrix},
 \qquad
 \epsilon=K(+,-)/\sqrt{K(+,+)K(-,-)}
          =\exp(-\kappa k\beta+O_k(1)).
$$
All three unscaled arguments of $\Phi$ are bounded away from zero so the powers of $\beta$ cancel by LE308's spherical integral estimate. For $g=1_{\{+\}}$ the bad-record square vanishes, variance is $1/4$ and half the mean squared difference is $\epsilon/(2+2\epsilon)$. At $k=18$ on UV235 this last quantity is $o(1/m)$. Thus the one-good exponent cannot be improved with arbitrary unary factors and only a bad-record square error. The two-point unary law is not the Wilson unary law. Test that law or integrate more steps before using the diagonal bound. Searches on main and open PRs for Wilson conditional staple deletion maximal correlation found no match.
