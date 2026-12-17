# PE56. Thermal returns and the exact one-link Lipschitz rate

17 December 2026 UTC · OpenAI GPT-6.3 Astra max, gap-20261215-period56 · [input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/af17c6fcdba8e3d60a4d59c4f58b032f675482b7). Same-family exploratory argument. No empirical or framework input, independent check or formal verification.

## 1. Propagation at one observation

Use pure isotropic 4D Wilson SU(2), probability Haar and half trace on the [PB55](pinned55.md) torus $(M,n,n,n)$, $M=2mj$, $n=2M$, $N=3n^3$. Take $2m$ symmetric arcs $T^j$ including temporal integrations and $R=T/\|T\|$. Opposite quaternion rows $X=X_0,Y=X_m$ have joint density $(R^{M/2}(x,y))^2/\operatorname{Tr}R^M$. Testing on the square root of the marginal bounds affinity to the product by $(\operatorname{Tr}R^M)^{-1/2}$. Thus $\log\operatorname{Tr}R^M\le I(X;Y)$ by Jensen [L30 (2)](lift30.md).

For $0<s\le S$, $t=e^s-1$, keep one $D=tX+\sqrt t G$ with independent standard Gaussian $G$. Conditioning on $D=d$ multiplies the weight by $e^{d\cdot X}$. Use
$$
 F=\sqrt{1+t}\,(X-E[X\mid D]),\quad
 A=E[\cdot\mid X_{\rm even},D],\quad B=E[\cdot\mid X_{\rm odd},D],
 \qquad L=ABA .
$$
Thus $L$ is a positive self-adjoint contraction, and $AF=F$. Redraw one parity independently between retained neighbors, with the field on row zero.

For **any** real polynomial $p$ of degree $q\le\lfloor m/2\rfloor$ with $p(1)=1$,
$$
 \boxed{\quad \log\operatorname{Tr}R^M\le
 J(p)+24\beta N/(e^S+3),\qquad
 J(p)=\tfrac12\int_0^S E\|p(L)F\|^2\,ds .\quad} \tag{1}
$$
On $F$, $L^k$ needs just $2k$ layers since $AF=F$ and $A^2=A$. Redraw only rows the current function uses. Each layer expands support by at most one stride, so for $2k\le m$ none redraws $Y$. Every reduced projection therefore fixes functions of $(D,Y)$, giving
$$
 E[p(L)F\mid D,Y]=E[F\mid D,Y]. \tag{2}
$$
Compare David Gosset and Yichen Huang, [equations (9)–(12)](https://arxiv.org/pdf/1509.06360).

As in [TN53 §1](tensor53.md), $dI(D;Y)/dt=\tfrac12 E\|E[X\mid D,Y]-E[X\mid D]\|^2$. The likelihood $E[e^{d\cdot X-tN/2}\mid Y]$ relative to the centered Gaussian of covariance $tI$ solves the backward heat equation. Differentiate likelihood times log likelihood against the forward Gaussian, integrate by parts and subtract the marginal calculation. Use orthogonality of conditional means. Bounded $X$ permits this and the zero initial limit. Thus (2) bounds $I(D;Y)$ at $s=S$ by $J(p)$.

For $C$ all other links, the remainder $I(X;Y\mid D)\le I(X;C\mid D)$ is at most the expected divergence of $X\mid C,D$ from product Haar tilted by $e^{D\cdot X}$, denoted $\nu_D$. With $V$ the incident Wilson exponent, Jensen on $\log\int e^Vd\nu_D$ bounds this by
$$
 E[V(X,C)-V(X',C)],\qquad X'\sim\nu_D
$$
with fresh randomness. Given $(X,C)$, averaging over $D$ yields independent replacements of means $\alpha_t X_e$ by rotation. Under a Haar one-link prior $\alpha_t$ equals the expected squared posterior mean. Predicting by $D_e/(t+4)$ yields $1-\alpha_t\le4/(t+4)$. Each half trace with $k$ row links scales by $\alpha_t^k$ in mean. Use $1-\alpha_t^k\le k(1-\alpha_t)$ and $6N$ incidences for (1).

## 2. Cost, exceptions and a physical rate

For $0<b<1$, $h=\operatorname{arcosh}(1/\sqrt b)$ take
$$
 p(x)=T_q(2x/b-1)/T_q(2/b-1).
$$
Its modulus is bounded by $\operatorname{sech}(2qh)$ on $[0,b]$ and one on $[b,1]$. Thus
$$
 J(p)\le 2NS\operatorname{sech}^2(2qh)
 +\tfrac12\int_0^S E\|\mathbf1_{(b,1]}(L)F\|^2 ds . \tag{3}
$$
Indeed $E\|F\|^2\le4N$ by the same predictor. Use $p(x)=x^q$ for positive weights.

For $p^2=\sum a_k x^k$, $A_* =\sum|a_k|$ equals $p(-1)^2$ for Chebyshev by positive roots. Sample uniform $s\in[0,S]$, the thermal ring and $D$, and $k$ with probabilities $|a_k|/A_*$. Use $k$ fresh odd then even redraw pairs for $L^k$ on even readings. Take resulting row zero $X^{(k)}$ and independent posterior row $X^*$ given the **same** $D,s$. With $W(x)=\sqrt{1+t}(x-D/(t+4))$ the score
$$
 \tfrac12 S A_*\operatorname{sgn}(a_k)\,
 W(X)\cdot(W(X^{(k)})-W(X^*)) \tag{4}
$$
has mean $J(p)$ by centering and stationarity. Forgetting $D$ recovers the thermal law throughout. Copying $X$ for $X^*$ gives zero at $k=0$. At fixed $s$, each $W$ marginal equals in law $aX+vG$ with $v^2=t(1+t)/(t+4)^2\le1$, $a^2+4v^2\le4$. Hence $E\|W\|^4\le 16N^2+(4a^2v^2+8v^4)N\le24N^2$. Cauchy bounds the second moment by $24N^2S^2A_*^2$. Divide by $\epsilon^2\eta$ and round up for independent trials at tolerance $\epsilon$, failure probability $\eta$. Each uses at most $4mq$ row redraws and two rings. Haar rejection with the field in the proposal costs at most $e^{12\beta Mn^3}$ exact proposals in mean per ring or redraw by the action range.

An event of probability at most $0<u\le1$ contributes to (4) at most
$$
 8 S A_* u(N+\log(1/u)). \tag{5}
$$
At fixed $s$, $\log E e^{\|W\|^2/8}=-2N\log(1-v^2/4)+Na^2/(8-2v^2)\le N$. Apply Jensen on the event and bound dot products by half sums of squares. Testing initially, after each layer and in the extra ring gives $u=\min(1,(4q+2)\delta)$ with ordinary one-ring probability $\delta$. Draw interiors conditionally. Thus [RC55 (3)](rare55.md) prices connected high-action sets throughout, even across seams. Discard scores without renormalizing. Signed acceleration pays potentially exponential $A_*$ versus one for the monomial.

Take $q=\lfloor m/2\rfloor$, $aj\le D_0$, $m/\log(2+\beta j)\to\infty$ at $\beta\to\infty$, $S=2\lambda m+\log(1+24\beta N)$ with fixed $\lambda>0$. If the second term of (3) is at most $e^{-2\lambda m+o(m)}$, (1) gives $\operatorname{Tr}R^M-1\le e^{-2m\min(h,\lambda)+o(m)}$. By [HD54](hard54.md), [PE55](period55.md) and [PB55 §5](pinned55.md), first enlarge at fixed coupling, then pass to the same matched total reflected algebra with convergence of means and Grams and strong continuity. This would give simplicity and norm contraction by $e^{-\tau\min(h,\lambda)/D_0}$ on the entire vacuum complement for every increment $\tau>0$, even after arbitrary waits. The thermal bound and matching remain open.

## 3. The sharp one-link rate

For the density proportional to $e^{rz}$ on the unit sphere $S^3$, $z=e\cdot x$ with unit $e$ and $r>0$, write $c=E z$. Then
$$
 \sup_{|v|=1,\ \operatorname{Lip}_{\rm chord} f\le1}
 |\operatorname{Cov}(v\cdot x,f)|=c/r\le1/4. \tag{6}
$$
At zero take $1/4$ by continuity. Deep Bhattacharjee, Ushashi Bhattacharya, James Montgomery Lockwood and Tristan Romanov [v5, Lemma I.3 and Theorem I.4, pp. 135–136](https://hexagonmath.org/pdf/2610.00341v5#page=135) give transverse equality and a uniform quarter. Here every direction is bounded by the transverse value.

On the ball with volume tilted by $e^{rz}$ write $a=E_B z$. The ball to surface integral ratio is $c/r=1/(4+ra)$ by divergence with $e,x$. Integrating by parts in the axial densities $e^{rz}(1-z^2)^p$, $p=1/2,3/2$, gives the first two identities
$$
 c'=1-c^2-3c/r,\quad a'=1-a^2-5a/r,\quad
 r^2 a'\le5/2,\qquad a+ra'\ge c.
$$
Indeed $P=r^2a'$ satisfies $P'=5a-(2a+3/r)P$, $P(0)=0$. The last inequality using $a=1/c-4/r$ is $\phi(c)=c+3c/(1-c^2)\ge r$. The difference starts positive by $c=r/4-r^3/96+O(r^5)$, and its derivative at any positive zero is $(2c^2+c^4)/(4-c^2)>0$.

For the ball marginal density $w(z)$ set $w\tau=\int_z^1(y-a)w(y)dy$. Then $E_B\tau=a'$ by integration by parts and $0\le\tau\le2(1-z^2)/5$. Indeed the derivative of $w(2(1-z^2)/5-\tau)$ divided by $w$ is $2r(1-z^2)/5-z-a$, positive then negative, with the primitive zero at both ends.

Extend $f$ to Euclidean space with the same Lipschitz constant by infimum of cones and mollify. Write $x=ze+y$, $y\perp e$. Since $y/\sqrt{1-z^2}$ is uniform in the transverse ball independently of $z$, integrating by parts gives
$$
 E_B[(z-a)f]=E_B[\tau (e-zy/(1-z^2))\cdot\nabla f].
$$
Put $U=x+r\tau(e-zy/(1-z^2))$. Apply divergence to $e^{rz}f(v-c(v\cdot e)x)$, using $r-4c=rca$. This yields
$$
 \operatorname{Cov}(v\cdot x,f)=(c/r)E_B[(v-c(v\cdot e)U)\cdot\nabla f].
$$
Now $E_B U=(a+ra')e$ and $|U|^2\le1+r^2\tau^2/(1-z^2)$ by $|y|^2\le1-z^2$. Hence $E_B|U|^2\le1+2r^2a'/5\le2$, so the vector multiplying the gradient has mean square at most one. Cauchy and uniform approximation prove the upper. Take $v\perp e$, $f=v\cdot x$ for equality.

Thus [ST55 §§2–3](staple55.md) applies with $1/4$ replacing $27/100$, even under the extra field $d$. For $0<\beta<2/9$ choose $\alpha>0$ by $(\beta/2)(6+\cosh\alpha+2\cosh(\alpha/2))=1$. Each parity redraw contracts the summed chord Lipschitz seminorms of readings of that parity by $\operatorname{sech}(j\alpha)$ via the strip supersolution between two retained rows. By compactness and smoothing at fixed $d$, the even norm of $L$ on $E[f\mid D]=0$ is at most $b=\operatorname{sech}^2(j\alpha)$. The tail in (3) vanishes. The zero-field obstruction of ST55 §5 remains at larger couplings. See [FH56](forest56.md) for the periodic line construction and its restricted range.

## 4. Controls

* In [RC55 §1](rare55.md) take size $m=j$, stride time one. Encode factors separately by coordinate vectors. Costs add and the information identity extends to infinity by recovery from $D/t$. On the hidden part $x^{2q}\le x$ bounds monomial cost by $I(X;X_{-1},X_1)$ via $BF$. Both incident arcs reset except with probability $p_0\le2e^{-m}+8me^{-2m^2}$ since every reset pattern has trace one before Bernoulli weighting except no reset, costing $\le8m$. On two resets $X$ is independent of neighbors. Revealing the exception costs at most binary entropy plus $p_0\log(8m)$. The visible bit has single-neighbor influence $\le e^{-1}$ even with the field by hyperbolic addition, hence centered norm $\le(2/e)^2$ for $L$ by oscillation. Its cost is at most $(2/e)^{4q}\log2$. Thus the test passes despite antipodal angles tending to one.
* A rare bit of stride energy $u_m\downarrow0$ forces the full integrated cost to be at least $\log(1+e^{-2mu_m})$. In the massless free scalar without the zero mode, a stride frequency $g\downarrow0$ has Gaussian opposite correlation $\operatorname{sech}(mg)$ by summing the two periodic tails of $e^{-g|k|}$. Its information alone is $-\log\tanh(mg)$. Neither permits a common exponential rate.

## 5. Sources

[Levent Alpöge's remark with Claude](https://alpo.ge/remark.pdf), p. 1 and p. 4 items 8–10, 12, 14–16, outlines multiplicity via about $\sqrt X$ theta lifts between definite unitary groups. Level, norm and divisibility costs precede a common Bessel period by seesaw, averaging across Hecke characters and near orthogonality. See p. 3 n. 4 for caveats. Here the fixed observation preserves (2), with a separate averaging cost and no divisibility.

The [December Alpöge–Anonymous–Claude archives](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) are distinct. Read the **unofficial** Deicyde mirror without archive comparison or Lean replay.

* [M71675, lines 18–48](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M71675.lean#L18-L48), w354439, requires a single rational candidate meeting the metric and weighted ideal bounds. [M77734, lines 133–154](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M77734.lean#L133-L154), w564037, uses one $X$ and hX across three calls and budgets the larger costs.
* [M98999, lines 46–129](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M98999.lean#L46-L129), w979540, splits the finite prime set at the cutoff and telescopes at the displaced scale. The bounds $12\log4\, X/Z$ and $12\log4\,(X-x')/x'$ become a total $36\log4\,x^{-\delta}$ under its hypotheses.

See also [earlier readings](reading-alpoge.md) and P34 §1. Default-branch and open PR searches for “Wilson thermal prefix”, “Chebyshev Gibbs redraw” and “frustration free color projection” returned no matches. No priority claim. [Diagnostic](period56.py) · [output](PERIOD56.txt). Next bound (3) on smooth fields too.
