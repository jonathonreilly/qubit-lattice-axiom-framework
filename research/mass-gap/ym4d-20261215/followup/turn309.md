# AT309. Rotate the three links on the other side of a missing edge

31 December 2026 UTC. Same-family working argument on [LE308](last308.md) and [SC308](seventeen308.md), with their normalization and [UV235 §1](outside235.md) for the stated asymptotic. [Rational checks](turn309.py). No independent review or formal verification.

Use stationary ordinary pure Wilson SU(2) on a periodic spatial side $s\ge4$ in four dimensions, probability Haar, cost $\beta(1-\operatorname{Tr}U_f/2)$ per positive face. Use the reversible row transfer $P$ with both spatial halves, temporal integration and actual Perron division and conjugation. Take any real row unit $v$, including any nonzero normalized survivor after an arbitrary earlier wait. Put $f=P^M v$, $M\ge1$, $L_M=\langle f,(I-P^2)f\rangle$. Let $H$ be a LE308 adaptive history at row $X$ leaving at most $k$ unread raw edges from a deterministic pool of $N$, with no two unread edges on the same spatial face. An end vertex is private if incident to exactly one unread edge. Write $p_e$ for the number of private ends of $e$.

## 1. Bound

Put $(d_0,d_1,d_2)=(15072,14948,14841)/100000$, and take $\eta=10^{-8}$. With the spherical factor $c_\beta$ from LE308 let
$$
 D=2C_\eta^{3k} c_{6\beta}^{-k}
  \exp\left[\beta\sup_H\sum_{e\text{ unread}}(d_{p_e}+10^{-5})\right],
 \qquad J=E\operatorname{Var}(f(X)\mid H).
$$
One can use the size $C_\eta$ of any geodesic $\eta$-net of SU(2). Then
$$
 \sqrt J\ \le\ \sqrt{2L_M}
  +\left(2D L_M+4\sqrt{L_M}
        +32N c_\beta^{-5}e^{-\beta\eta^2/40}\right)^{1/2}.            \tag{1}
$$
On $\beta/\log m\to 11/(3\pi^2)$, $M/m\to A>0$, $\log(1+N)=o(\beta)$, this gives $J=o(1)$ uniformly in $s$ and the unit for $k\le18$ if each history leaving eighteen either has a private end on **every** edge or has at least twenty private ends in total. In particular it works for a matching with no common face. This uses $L_M\le (1-\|f\|^2)/M$ and a strict exponent below $3\pi^2/11$. With twenty private ends use the affine upper joining $d_0,d_2$ since $2d_1\le d_0+d_2$. The same affine estimate with eighteen private ends fails the numerical test, hence the separate use of $d_1$. For seventeen or fewer no end condition is needed.

## 2. Retain a free layer

Take two conditionally independent arms $Y,Z$ from $X$ as in SC308, now to distance **two**, with their time links. Write $g(Y)=P^{M+2}v$ on its outer spatial row. Then
$$
 E|f(X)-g(Y)|^2\le2L_M,\qquad
 E|g(Y)-g(Z)|^2/2\le2L_M,
$$
by reversibility and $1-x^4\le2(1-x^2)$ on $[0,1]$. Thus $\sqrt J\le\sqrt{2L_M}+\sqrt{E\operatorname{Var}(g(Y)\mid H)}$.

Condition on $H$. Write the joint density on the two arm records with respect to product Haar as $U(y)U(z)K(y,z)/Z_0$. Here $U$ contains the genuine Wilson factors, including the outer half weight and Perron function. LE308 (3) still gives
$$
 K(y,z)=\prod_e\Phi(\beta|S_e+r_e+c_e|),\qquad
 r_e=b_e(y),\quad c_e=b_e(z)
$$
with $S_e$ the sum of four spatial staples and $r_e,c_e$ the adjacent unit temporal staples. The product of the **conditional marginals** has density at most
$$
            U(y)U(z)\sqrt{K(y,y)K(z,z)}/Z_0                          \tag{2}
$$
by SC308 (2). No independence of staples inside a record is used.

Call $y$ good if $|S_e-4r_e|\le\eta$ for every missing edge and all the following other faces have chord to the identity at most $\eta$. Use the first-row spatial copy of $e$ and the time links at its private ends from row zero to row one. Test every face touching these links except the very face containing $e$. All the other faces are observable in $(H,y)$, since private ends exclude another missing edge there. No second unknown lies on a common spatial face.

On pairs with both arms bad, the half squared difference under the product law costs at most $2E[g(Y)^2 1_{\text{bad }Y}]$ after averaging. Replace one $g(Y)$ with $g(Z)$ at cost $2\sqrt{L_M}$ before the factor two. Continue both arms to times $\pm(M+4)$ with absolute endpoint values $|v|$ as in SC308. For each pool edge the original bad-staple event costs $c_\beta^{-5}e^{-\beta\eta^2/40}$ by that argument. Each of at most fifteen additional single face marks costs $c_\beta^{-1}e^{-\beta\eta^2/2}$ by the same rotated deletion. For a single face rotate either incident spatial axis and use the even powers of the marked slab times its adjoint. Reflected and original copies are separated and all deletions cross one rotated step. Union over the deterministic pool now gives the last term in (1). This is a bound under the actual square, without truncation.

## 3. One simultaneous rotation

Suppose $y$ is good. For one omitted edge abbreviate $p=p_e,r=r_e,c=c_e,t=r\cdot c$. Put
$$
 n=(5r+c)/|5r+c|,\quad b=|\operatorname{proj}_{r^\perp} n|,
 \quad b^2=(1-t^2)/(26+10t).
$$
Rotate the first-row copy by speed $a=2b/(12+p)$ and each of its $p$ private time links by speed $h=b/(12+p)$ for unit time, along one-parameter left translations. Choose the velocities to move $r$ at zero towards $n$, with speed $u=a+ph$. This is possible separately on each of the three factors of the staple since multiplication by fixed unit quaternions and inversion are isometries. If $b=0$ use zero velocities. All chosen raw variables are distinct. The second derivative norm of the product staple is at most $u^2$ by the product rule, including inversions. Thus
$$
 |S_e+r'_e+c|\ge n\cdot(S_e+r'_e+c)
 \ge |5r+c|-\eta+bu-u^2/2.                                       \tag{3}
$$
In all other faces, if the speeds present sum to $l$, the increase of action divided by $\beta$ is at most $\eta l+l^2/2$, by squared chords. No other moving spatial copy lies on a spatial face of this one. Each moving spatial copy has five other faces with no further moving factors. Each moving time link has five other faces, which can contain at most two such links. Thus $\sum l^2\le\sum_e(5a_e^2+10p_e h_e^2)$ and $\sum l\le5\sum_e u_e$ over these faces. In particular the guaranteed gain per edge apart from errors is
$$
        bu-\tfrac12(u^2+5a^2+10p h^2)
                  =\frac{(2+p)b^2}{2(12+p)} .                      \tag{4}
$$

Replace each final left multiplier by a nearest point of the fixed net. This costs at most $18\eta$ per edge in the action comparison divided by $\beta$, since there are at most three changed links, each incident to six faces and each normalized trace is 1-Lipschitz in each factor. The same Lipschitz bound applies to the norm used in (3). In the diagonal numerator of (2) use $\Phi(x)\le e^x$ and replace $S_e$ by $4r$ at cost at most $\eta$ per edge in the exponent divided by $\beta$. In the new cross density use $\Phi(x)\ge c_{6\beta}e^x$ for $0\le x\le6\beta$. The total error per edge is at most $(18+2+5)\eta<10^{-5}$. The remaining logarithmic price divided by $\beta$ is bounded by
$$
 3+\tfrac12\sqrt{20+16t}-\sqrt{26+10t}
     -\frac{(2+p)(1-t^2)}{2(12+p)(26+10t)}
 \le d_p .                                                        \tag{5}
$$
The [certificate](turn309.py) splits $[-1,1]$ into 2000 closed intervals. On each take the first three terms at the point nearest $-7/20$ by differentiation, and the subtracted fraction with its numerator minimized and denominator maximized separately. Square roots are enclosed using integer square roots with mesh $10^{-9}$.

Choose the good arm in a fixed order, breaking ties deterministically. Partition by that choice and all net indices. On each piece the new variables are fixed Haar translations. They leave $H$, both outer rows and therefore the squared difference unchanged. Compare (2) to the genuine cross density at the translated point by (3)–(5), then enlarge each translated domain to the whole space. This costs at most $2 C_\eta^{3k}$ pieces at any given history. This argument avoids a Jacobian assumption about a field-dependent rotation. The half-square contribution is at most $2D L_M$. This completes (1).

## 4. What the test excludes

At $t=-7/20$ keeping only the spatial rotation gives subtraction $b^2/12$, insufficient at eighteen. Even the three-link bound (4) at that angle does not pay for nineteen. These are failures of this accounting only. At eighteen, SC308's arbitrary two-record factors with the same good angle would permit $o(1/m)$ loss at fixed variance for an indicator supported on the good record. Such a discrete arm has no free Haar layer with the specified action. A normalized slow parity revealed only on the final matching has $J=e^{-2EM/m}$, violating the estimate for fixed $E>0$, for $E=2\pi m/s\to0$ and for an invariant bit. These are comparison controls outside Wilson theory. A label fully known from $H$ can keep any of those energies without contributing to $J$. A fixed-interval loss on the entire complement rejects the two slow controls and accepts fixed $E>0$.

**Decision.** Keep the freedom to move an internal layer while fixing the tested endpoints. The price in (4) deteriorates at shared vertices because two drives can cancel. Test a rotation of the surrounding spatial links or the conditional angular energy of the opposing arm, with the total cost across **all** unread sets accounted for. The earlier history, the ordinary early heat upper, an interacting total match and vacuum simplicity remain open.

## 5. Shared choices, pressure and replication

Continue the separate readings of [OpenAI](reading-openai.md), [Alpöge](reading-alpoge.md) and [OM308 §4](omit308.md#4-replicating-the-same-conditional-test). With $G(t)$ the first three terms of (5), $B(t)=(1-t^2)/(26+10t)$, the directional cost at price parameter $z$ is
$$
       \Psi(z)=\max_{-1\le t\le1}(G(t)-zB(t)).
$$
It is convex, with right derivative at zero $-B(-7/20)$ by compactness and the unique maximizer of $G$. Use the full $\Psi((2+p)/(2(12+p)))$. Tangent extrapolation is a **lower** bound. Maximizing $G$ and minimizing $B$ on unrelated inputs would retain the old exponent. At a common vertex two opposite transported tangent requests of equal norm on the time link have zero combined derivative. This is why only private ends entered (4).

Splitting each fixed motion into $r$ equal stages keeps the same endpoint. The quadratic price cannot be divided by $r$, since $\sum_{j=1}^r(j^2-(j-1)^2)/r^2=1$. Applying the density bound on $r$ independent pairs with their own moves multiplies the worst comparison factors (up to $D^r$) and costs $2r$ arms. For one-pair failure probability $q(H)$, independent repetitions given one history, copying the outcome and independently redrawing the full histories give all-failure probabilities $E q^r$, $E q$ and $(E q)^r$ respectively. For $q=1$ on a gate of mass $p$ and zero elsewhere the first costs $p$ even as $r\to\infty$. A unit square concentrated on the gate pays one. For a Bernoulli read of mean $a>0$, $\lceil1/(\epsilon^2 a\zeta)\rceil$ independent whole trials suffice for relative error $\epsilon$ at failure probability $\zeta$ by variance. No exact conditional sampler is inferred.

Test the fourth-power primitive of the December project below on this motion. Set $W(t)=(4t)^{-1}\int_0^t(1-(1-u)_+^4)\,du/u$ for $t>0$, $W(0)=1$. Direct integration gives $W(t)=\int_{[0,1]^2}(1-rst)_+^3\,dr\,ds$. At any common $x>0$ the weights $W(2^j x)-W(2^{j+1}x)$ sum to one by telescoping. Randomize a common fraction $\lambda_j\in[0,1]$ of the velocities with those weights. The guaranteed gain in (4) is multiplied by $E(2\lambda_j-\lambda_j^2)=1-E(1-\lambda_j)^2$ by quadratic optimization. This averaging alone does not improve the guarantee.

**Primary reading record.** Links in OM308 §4 pin the passages revisited here. In openai/math at d8a83e95, Euclidean intro.tex 70–124 contrasts shared labels with separate wires and shows the direct-sum defect of averaged log ranks. Arithmetic main.tex 2031–2121 imposes a modular spectral flat for the two-error bound, while repeated binary wires force inverse-copy distance error before taking a flat limit. Adelic main.tex 1302–1445 uses a common unit to round entries with their means preserved, retains small sets of errors before expanding and uses one differing centered entry to kill mixed terms, then an unnormalized trace. Simultaneous main.tex 948–1045 halves off-diagonal weights after each size limit and uses one scale-one law before taking the first-order limit. In the Dedekind application main.tex 6070–6179 the minimizing clause is taken after lowering but the maximizing facet before lowering, with one near-optimal sector across places before differentiation. This motivated preserving the actual common $t$ and charging all choices under one density. No spectral flat, arithmetic height or divisibility bound has been supplied for these kernels.

Separately [Levent Alpöge](https://alpo.ge/remark.pdf) pp. 1, 3 footnote 4 and 4 items 8–10, 12, 14–16 outlines repeated theta lifts on totally definite unitary groups to gain multiplicity on a square-root length, with costs in norm, level and divisibility. A seesaw gives a common Bessel period in the outline, with integral averaging over characters. This is an outline with explicit qualifications. For the distinct [December release](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Sutherland's verification page](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), the module texts used were on the unofficial Deicyde mirror at e4d4ff2f. M40988 lines 1–34 defines the primitive, M62381 lines 70–151 compares displaced square scales and absorbs a log power with exponent strictly below one half, and M71675 lines 42–104 imposes size, independence and local arithmetic conditions for simultaneous approximation. No archive equivalence or Lean replay is claimed. None supplies a physical replication gain.
