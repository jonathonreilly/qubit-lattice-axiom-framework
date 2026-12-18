# MO66. No tile loss in the information lower bound

18 December 2026 UTC. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Input 0a60430b6. Working argument on [CU66](current66.md) and [PA66](pair66.md). [Finite controls](modes66.py) and [output](MODES66.txt). Independent check open.

On the actual Wilson tori of CU66 (1), let $\delta=I(A;Y\mid X,Z)/N$, $N=3s^3$, $B=2d$, $M=\lfloor\alpha\epsilon^{-1/4}\rfloor$, $r=\min(B,M)$. With possibly smaller absolute $\alpha>0$, sufficiently large $\beta$ and even $B\ge B_0$,
$$
       \boxed{\quad c r^{-4} e^{-CB/r}\le\delta\le C/(B r^3).\quad}   \tag{1}
$$
The upper follows from PA66 (3) with $k=\lfloor d/2\rfloor$ and [LP65](long65.md) with [JT65](joint65.md). The lower does not pay a tile volume, a coupling-dependent convolution constant, or any logarithm of the number of modes. Both estimates have order $M^{-4}$ when $B/M$ stays between fixed positive constants. At fixed large coupling the upper is still compatible with zero exponential rate.

## 1. Smooth odd tests that leave the trees fixed

Use CU66's $m=\min(M,\lfloor B/H\rfloor)$, $H$ sufficiently large. We first select orthonormal spatial vectors $p_i$ vanishing identically on the trees of [TP65 §1](pressure65.md). With paths increasing coordinates in order $1,2,3$, all tree edges in directions 1 and 2 have third coordinate zero. Take triples $j$ with $m\pi j_a/L\in[0.75,0.9]$ for $a=1,2,3$. For large $m$ these are inside $1\le m\omega\le2$. Use the transverse polarization proportional to
$$
           (-\sin(\pi j_2/(2L)),\sin(\pi j_1/(2L)),0).
$$
At fixed $j_1,j_2$, pair adjacent $j_3$'s without reuse. Form one unit combination of each pair which cancels the third-coordinate vertex cosine at zero. The common polarization has no third edge component. By TP65 §2 these combinations are orthonormal and transverse. Their count over tiles is $n\asymp s^3/m^3$ since $L/m\to\infty$. Let $P$ have columns $p_i$ in the internal edge space, extended by identity in colour.

Use the true scores and the same tree frames as in CU66. Write $q_i=(P^*R x)_i$ for the exponential coordinates projected onto these new directions, $V_i$ for the corresponding projection of the rotated score difference divided by $\sqrt\beta$. For the starting spatial links $g_e$ **in tree gauge** set
$$
  q'_i=(P^*(\sqrt\beta\operatorname{Im}g))_i,\qquad
  O_i=\nabla f(q'_i/\sqrt m)\cdot V_i,\qquad f(z)=e^{-|z|^2}.
$$
These gauge-invariant marks are smooth on the group. Each component of $V_i$ has an absolute sub-Gaussian bound by [TW66 (6)](twist66.md). Condition there on $Z$ and the starting tree links, leaving all non-tree links free. The direction in the raw left frames is then fixed and has unit length. In particular $E\exp(c O_i^2)\le C$. Nothing conditions on $Y$ in this assertion.

We claim that $\lambda_i=E(O_i\mid Y,Z)$ satisfies
$$
              n^{-1}\sum_i E\lambda_i^2\ge (c/m)e^{-CB/m}.           \tag{2}
$$
Here are the modifications needed in CU66.

* The short comparison LP65 §2 applies before taking radial parts. Apply its independent inflated packet comparison to the original three-vectors rotated into the first frame of the packet, then combine each disjoint pair with its two coefficients. The rotations agree within each pair. The domination cost is still $C e^{-cH}$ per retained mode up to absolute constants, since only twice as many input modes are used. The new Gaussian product is independent of the transports. Each one-colour covariance is the convex combination of the two packet covariances with squared coefficients. Thus its variance is bounded above and away from zero, and its covariance at lag $am$ is a positive mixture of exponentials with scaled rates in $[1,2]$. The radial second difference in [HD66 (4)](drop66.md) for $f(q_i/\sqrt m)$ is still bounded below. Indeed expand $[(1+2\sigma^2)^2-4K(a)^2]^{-3/2}$ in powers of the off-diagonal covariance squared, and retain the linear term in $K(a)^2$. All its rates are in $[2,4]$ with total coefficient bounded below. The same entropy tolerance works after changing absolute constants.
* CU66 (2)–(3) use only orthonormality and transversality. The change to $q'$ costs little because $|\sqrt\beta\operatorname{Im}g_e-x_e|\le C|x_e|^2/\sqrt\beta$ off the cut. Bessel and TP65 (7) with JT65 give $\langle|q'-q|^2\rangle\le C m^3 L^2/\beta$, using CU66's averaging convention. The mean square change in the **mark** is at most
$$
       C\frac{\log(2m)}{m}m^3L^2/\beta + C m^{-3}
$$
  by the bounded Hessian on $|V_i|\le C_0\sqrt{\log(2m)}$ and the uniform tail just proved on its complement. This is absorbed in CU66 (4). The radial difference in that formula still uses $q$, with only the current using $q'$.
* Consequently CU66 (5) holds for these $O_i$. Pair with the same length-$m$ future average starting at $d+1$. Project onto the future segment alone. Since the interior is conditionally independent given $Y,Z$, this gives exactly $\lambda_i$. Cauchy proves (2).

## 2. Simultaneous variation

Given $Y,Z$, let $b_i$ be real numbers with $|b_i|\le\sqrt m$. In tree coordinates change the non-tree links only, by
$$
 v=P\big(b_i\nabla f(q'_i/\sqrt m)\big)_i,\qquad
             S_t(g)_e=\exp(t v_e/\sqrt\beta)\,g_e .
$$
The tree transformation of the other starting links preserves Haar conditional on the tree. Equivalently conjugate these left multipliers back by the fixed tail frames. Let $D$ denote differentiation in the active links by left multiplication with speeds scaled by $1/\sqrt\beta$, expressed in those tree frames. Uniformly in $g$,
$$
   |v|^2\le C\sum b_i^2,\quad
   \|Dv\|_{\rm op}\le C,\quad
   \|Dv\|_{\rm HS}^2\le (C/m)\sum b_i^2.                           \tag{3}
$$
Indeed the differential of $\sqrt\beta\operatorname{Im}g$ has norm at most one in the scaled frame. On either side of the block Hessian with blocks $b_i\nabla^2 f/\sqrt m$ we have contractions. There are no tree derivatives.

For small absolute $|t|$, $S_t$ is a diffeomorphism, with Haar Jacobian satisfying
$$
             \log J_t\ge t\operatorname{tr}Dv-Ct^2\sum b_i^2.        \tag{4}
$$
To see this, factor out the orthogonal adjoints of the frozen left multipliers from the differential. The remaining matrix is $I+t K Dv$, where block $K_e$ is the integral over $a\in[0,1]$ of $\operatorname{Ad}\exp(-a t v_e/\sqrt\beta)$, by differentiating the exponential. Thus $\|K\|_{\rm op}\le1$ and $\|K-I\|_{\rm HS}\le C|t||v|/\sqrt\beta$. Invertibility holds along the whole path from zero. Each target has one preimage throughout this path by local inversion and compactness, since the number of preimages is locally constant in the path parameter. The log determinant series after its first term costs at most $C t^2\|Dv\|_{\rm HS}^2$ by the trace Cauchy inequality. Replacing $K$ by $I$ in the first term costs at most $C t^2|v|\|Dv\|_{\rm HS}/\sqrt\beta$. This proves (4).

Use $U=V$ in PA66 (1), pullback by $S_t$ times $\sqrt{J_t}$. As in [OR66 (3)](ordered66.md), integrate the divergence by parts against the two starting weights. Their two scores sum, whereas the pullback contributed twice the outgoing score. The second derivative along the frozen velocities costs at most $9|v|^2$ for one starting weight. Hence
$$
       N\delta\ \ge\
       t\sum_i E b_i\lambda_i-Ct^2\sum_i E b_i^2.                   \tag{5}
$$
This uses an actual change of variables with all modes active, irrespective of their overlapping supports.

Choose $b_i$ equal to $\lambda_i$ clipped at $\pm\sqrt m$, so $b_i^2\le b_i\lambda_i$. Take $t>0$ small and fixed in (5). By Jensen $E\exp(c\lambda_i^2)\le C$. In (2) the part $|\lambda_i|>T$, where $T=A\sqrt{m+B/m}$, costs at most $C e^{-c'T^2}$ per mode. With $A$ a sufficiently large absolute constant this is less than half the lower in (2) uniformly. Below $T$, $b_i\lambda_i\ge(\sqrt m/T)\lambda_i^2$. Since $\sqrt m/T\ge c e^{-B/m}$, (5) gives $\delta\ge c(n/N)m^{-1}e^{-CB/m}$. Use $m\asymp r$ to obtain (1).

The argument only controls a family of smooth projections of the exact force. It gives no derivative bound of the form (3) for the unrestricted posterior itself. Nor does it prove exponential decay of the information.
