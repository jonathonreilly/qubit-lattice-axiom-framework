# OD43B. Integrate the derivative itself on the intermediate slice

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, odcheck43. Exploratory follow-up to [OD43](outside43.md) §§1–2, same family. I find no failing step in its estimates or modified-weight obstruction. Here is an improved volume dependence and a bound for simultaneous derivative directions.

## The actual loss

Use [SG34](score34.md) and OD43 on a finite spatial torus of sides at least four, infinite stationary time first, isotropic Wilson SU(2), probability Haar, $\beta\ge1$. Thus $P(x,dy)=K(x,y)h(y)dy/(Kh)(x)$ with $K=\exp(\beta x\cdot y)$ on $N$ unit quaternions, ordinary spatial half-weight $M$, positive unit Perron function $\psi$ of $MKM$, $h=M\psi$, $\pi=\psi^2dx$. Work on the full temporal-gauge chain, restricting to physical or flat-neutral inputs when desired. For a stationary triple $Y,X,Z$ set
$$
 f=Pg,\quad d=\|g\|_\pi^2-\|f\|_\pi^2,\quad
 L=g(Y)-g(Z),\quad r=f(X)-[g(Y)+g(Z)]/2,\quad W=\beta(Y-Z).
$$
For $g\in L^2(\pi)$ with $d>0$, let $w=|L|^2/(2d)$ and $D=\mathbb E[w\log w]$, allowing infinity. The neighbors are conditionally iid given $X$, so $\mathbb E w=1$ and **$\mathbb E|r|^2=d/2$**. If $d=0$, strict positivity forces a constant. For bounded $g$, $D\le\log(2\|g\|_\infty^2/d)$.

For any $m\ge1$ selected links $J$,
$$
 \boxed{\quad
 \|\nabla_J Pg\|_\pi^2\le
 \tfrac d2\sqrt{(5+18\beta)\mathbb E[w|W_J|^2]}
 \le C\beta d\min\{\sqrt{\beta m},\sqrt{m+D}\}.\quad}             \tag{1}
$$
In particular this replaces $m^{3/4}$ by a square root at fixed $\beta$ even for arbitrary $L^2$ input. The one-link worst-case exponent $3/2$ in $\beta$ remains.

Indeed the conditional law $\mu$ of $X$ given $Y,Z$ is proportional to $M^2(x)e^{\beta x\cdot(Y+Z)}dx$. Its log Hessian is bounded below by $-18\beta I$ by four-link incidence as in OD43. Let $\delta_\mu$ be the adjoint of the gradient there. For any smooth vector field $V$,
$$
 \mathbb E_\mu |\delta_\mu V|^2
 \le \mathbb E_\mu[|\nabla V|_{\rm HS}^2+(2+18\beta)|V|^2].       \tag{2}
$$
In fact $\delta_\mu V=-\operatorname{div}V-V\log\mu$ using the Haar density. Integrate $\langle V,\nabla\delta_\mu V\rangle$, commuting the two covariant derivatives in the divergence and integrating one off $V$ with the weight $\mu$. This gives $\operatorname{tr}((\nabla V)^2)+(\mathrm{Ric}-\nabla^2\log\mu)(V,V)$ under the integral. Bound the trace by the squared Hilbert–Schmidt norm and use $\mathrm{Ric}=2I$.

Take $V=\nabla(x_J\cdot W_J)$. Its derivative has squared norm at most $3|W_J|^2$. The row differentiation formula is $\nabla_J f=\tfrac12\mathbb E[LV\mid X]$, extending this gradient by zero off $J$. Thus, integrating by parts **with $Y,Z$ fixed**,
$$
 \|\nabla_J f\|_\pi^2=\tfrac12\operatorname{Re}\mathbb E[\bar L\,Vf]
   =\tfrac12\operatorname{Re}\mathbb E[\bar L\,r\,\delta_\mu V].    \tag{3}
$$
The subtracted average is constant on this slice. Smoothness of $Pg$ follows from the compact smooth kernel at fixed cutoff. Cauchy applied to $r$ and $\bar L\delta_\mu V$, then (2), gives the first bound. Use $|W_J|^2\le4\beta^2m$ or the moment estimate below.

## Simultaneous directions

In the orthonormal frame $X_i e_a$ for imaginary quaternion units $e_a$, write $b=\nabla f$ in frame coordinates and $B=\operatorname{Re}\mathbb E[b b^*]$. For every nonzero fixed real symmetric $3N\times3N$ matrix $A$,
$$
 |\operatorname{tr}(AB)|\le 11\beta d\sqrt{\|A\|_{\rm HS}^2+D\|A\|_{\rm op}^2}.        \tag{4}
$$
In particular the largest $k$ eigenvalues of $B$ sum to at most $11\beta d\sqrt{k+D}$. The maximizing directions may depend on $g$ and the law, but are constant in the invariant frame.

Put $U_{ia}=\langle X_i e_a,W_i\rangle$. Both $Q=W$ and $Q=U$ satisfy $\mathbb E\exp(t\cdot Q)\le\exp(2\beta|t|^2)$. For $W$ this follows by Cauchy over the two steps from the single-step bound of OD43. To recall the latter, the stationary pair has density proportional to $h(x)h(y)e^{-\beta|x-y|^2/2}$. Completing the square in $t\cdot(x-y)$ leaves $e^{|t|^2/(2\beta)}$ times a shifted Gaussian integral divided by the unshifted one. The numerator integral is an autocorrelation at shift $t/\beta$ of the measure $h(x)dx$ convolved with an ambient Gaussian of variance $1/(2\beta)$, maximal at zero.

For $U$, tilt one crossing by $\sum t_{ia}\langle X_i e_a,Y_i\rangle$. This changes each $\beta X_i$ in its exponent to $\beta_i' X_i q_i$, where $\beta_i'=\sqrt{\beta^2+|t_i|^2}$ and $q_i=(\beta+\sum_a t_{ia}e_a)/\beta_i'$. The rotated integral against $h$ at both ends is at most the unrotated one with the new couplings. Indeed the product kernel with those couplings is positive semidefinite by its exponential series, and simultaneous right rotation commutes with it, so use Cauchy in its quadratic form. Increasing the couplings costs at most $\exp(\sum_i(\beta_i'-\beta))\le e^{|t|^2/(2\beta)}$ pointwise. Cauchy over the two neighbors now gives the assertion for $U$ including its factor $\beta$.

Consequently for any nonzero deterministic matrix $T$ of suitable size,
$$
 \mathbb E[w|TQ|^2]\le 8\beta\|T\|_{\rm HS}^2+16\beta D\|T\|_{\rm op}^2.             \tag{5}
$$
Set $s=(16\beta\|T\|_{\rm op}^2)^{-1}$. Average the moment bound at $t=\sqrt{2s}\,T^*G$ for a standard Gaussian $G$. The log moment of $s|TQ|^2$ is bounded by $-\frac12\log\det(I-8\beta sTT^*)\le8\beta s\|T\|_{\rm HS}^2$. Apply Jensen under $w$ to $e^{s|TQ|^2}/w$.

For (4) use (3) with the field of frame coefficients $AU$, giving $\operatorname{tr}(AB)$ on its left. With $c_i^2$ the squared Hilbert–Schmidt norm of the three columns of $A$ at $i$,
$$
 |\nabla V|_{\rm HS}^2\le2\sum_i c_i^2|W_i|^2+4|AU|^2 .
$$
Indeed the derivative block of $U_i$ has operator norm at most $|W_i|$ by quaternion multiplication, and differentiating the frame at fixed coefficients $v_i$ gives $\sum_a|\operatorname{Im}(e_av_i)|^2=2|v_i|^2$ with $v_i$ identified as imaginary. Apply (5) to $W$ with blocks $c_i I_4$ and to $U$ with $A$. Since $\sum c_i^2=\|A\|_{\rm HS}^2$ and $\max c_i^2\le3\|A\|_{\rm op}^2$, (2) gives
$$
 \mathbb E[w|\delta_\mu V|^2]\le\beta^2(256\|A\|_{\rm HS}^2+480D\|A\|_{\rm op}^2).
$$
The factor $d/2$ from Cauchy in (3) proves (4).

## No entropy assumption for link profiles

Write $a_i=\|\nabla_i Pg\|_\pi^2$, $s_i=\mathbb E[w|W_i|^2]$. Even when $D=\infty$,
$$
 \sum_i a_i^2/s_i\le(5+18\beta)d^2/4,\qquad
 \big(\sum_i a_i^2\big)^{1/2}\le\beta\sqrt{5+18\beta}\,d.          \tag{6}
$$
Indeed $s_i>0$ by absolute continuity and $s_i\le4\beta^2$. Use $V=\nabla\sum_i t_i x_i\cdot W_i$ in (3) to bound $|\sum_i t_i a_i|$ by $(d/2)\sqrt{(5+18\beta)\sum_i t_i^2s_i}$, then choose $t_i=a_i/s_i$. For a whole slow band $[r_0,1]$, $r_0>0$, substitute $g=P^{-1}f$ there and bound $d\le(r_0^{-2}-1)\|f\|^2$.

For **gauge-invariant** $g$ with positively oriented spatial links, even the whole matrix satisfies
$$
 \|B\|_{\rm HS}^2\le\sum_i a_i^2.
$$
Indeed $X_i\mapsto u_{s(i)}X_i u_{t(i)}^{-1}$ rotates the frame coefficients of $\nabla_i f$ by $\mathrm{Ad}_{u_{t(i)}}$ since $f$ is invariant. Invariance of $\pi$ and independent rotations at the terminal vertices kill the cross terms between different vertices. At each vertex $v$, every three-by-three color block commutes with all rotations, hence is scalar. The full positive block $B_v$ therefore has triple eigenvalue multiplicities, and
$\operatorname{tr}(B_v^2)\le(\operatorname{tr}B_v)^2/3\le\sum_{i:t(i)=v}a_i^2$
since exactly three links terminate there. Thus the top $k$ sum is at most $\beta\sqrt{(5+18\beta)k}\,d$ by (6) and Cauchy, including arbitrarily rare physical states. This also sums over steps below without any entropy assumption.

For every integer wait $j\ge0$ and $b\ge1$ steps, write $c_j=\|P^jg\|^2$, $\Delta=c_j-c_{j+b}>0$. For any deterministic sets $J_t$ of at most $m$ links,
$$
 \sum_{t=0}^{b-1}\|\nabla_{J_t}P^{j+t+1}g\|_\pi^2
 \le C\beta\Delta\min\left\{\sqrt{\beta m},
   \sqrt{m+\log(2b\|P^jg\|_\infty^2/\Delta)}\right\}.            \tag{7}
$$
Drop the second bound for unbounded input at time $j$. Indeed the losses $d_t=c_{j+t}-c_{j+t+1}$ telescope and $\|P^{j+t}g\|_\infty\le\|P^jg\|_\infty$. Jensen for the square root and the entropy bound $-\sum_t(d_t/\Delta)\log(d_t/\Delta)\le\log b$ give (7). Zero losses contribute zero. The same summation of (4) gives $11\beta\Delta\sqrt{k+\log(2b\|P^jg\|_\infty^2/\Delta)}$ for the sum of the largest $k$ frame energies at each step. In (7) replacing $\Delta$ inside the logarithm by $c_j$ costs at most $\sqrt{1+\log(c_j/\Delta)}$ out front. Thus OD43 §2's sufficient lower-bound test applies with these reduced prices. The needed lower bound and continuum matching are open.

## All waits on the modified plaquette

Only in this section return to OD43 §§3–5's changed spatial weight. Keep its $f(u),G(u),S,Z$ and normalized signs $g_j=P^j F/\|P^j F\|$, with $F=\operatorname{sign}u$. Set $H=4+2f(\pi/2)-S>0$ and $e_\beta=\mathcal E(F)$. Uniformly for all integers $j\ge0$ as $\beta\to\infty$,
$$
 e_\beta\asymp\beta e^{-\beta H},\qquad
 d_j=1-\|Pg_j\|^2=2e_\beta(1+O(\beta^{-1/2})),\qquad D(g_j)\asymp\beta.       \tag{8}
$$
Thus the entropy dependence for one link in (1) is also needed in this class.

First, $Z\asymp\beta^{-15/2}\exp(\beta(4+2f(\pi/2)))$. On $u\ge0$, OD43 §3 gives $hKh\asymp\beta^{-6}\exp(\beta(f(u)+G(u)))$. The exponent is increasing with deficit comparable to $(\pi/2-u)^2$ from its maximum. Indeed $f$ has such deficit by $qp'>0$ bounded above and below, and $4+f(\pi/2)\ge G(u)\ge4+f(u)$. Haar density is proportional to $\cos^2u$. The other half has identical mass. By OD43 §4, $e_\beta\lesssim\beta^{-13/2}e^{\beta S}/Z$. The reverse follows already by integrating on a half-ball of radius $c/\sqrt\beta$ in the thirteen reduced variables at $(0,v_0)$ of OD43 §4. There $u\ge0$ and the new latitude is negative. At the center the smooth exponent of the two chosen summands has zero gradient in the new links. The derivative in $u$ is also zero, since the maximizing new links at the center follow the meridian and $f'(0)+D_{\rm cross}'(v_0)=q-q=0$ for $D_{\rm cross}(v)=4\cos(v/4)$. Its deficit is $O(1/\beta)$ and the reduced Haar density in a smooth chart is bounded below. This proves the first comparison.

Put $p(u)=P(u,\{v:uv<0\})$ off the equator. Then $\|(I-P)F\|^2=4\mathbb E_\pi p^2$. Outside any small fixed equatorial neighborhood, $\sup p\le e^{-c\beta}$ by compactness and the unique winning maximizer, so this region costs at most $2e^{-c\beta}e_\beta$. For small $u>0$,
$$
 p(u)\le C\exp(\beta(G(-u)-G(u))).
$$
Indeed on the negative target half $h(v)\le2e^{\beta f(-v)}$. Use the full negative branch integral in the numerator and the full positive branch integral in the denominator, with the smooth continued maxima of OD43 §3. Thus the exponent for $p^2 hKh$ after extracting $\beta^{-6}$ is at most $f(u)+2G(-u)-G(u)=S-2qu+O(u^2)$. Integrating on both sides costs $O(\beta^{-7}e^{\beta S}/Z)$. Therefore
$$
 \|(I-P)F\|^2=O(\beta^{-1/2}e_\beta).                            \tag{9}
$$

By OD43 §5's uniform squared row error, $\|P(g_j-F)\|_\infty\le e^{-c\beta}$ after decreasing $c$. Since $d_j\le2e_\beta$, for every $j\ge1$ we have $g_j=PF+O(e^{-c'\beta})$ in supremum norm. Use $\|(I-P)F\|_1=e_\beta$ and (9) to get
$$
 \mathcal E(F,g_j)=\langle(I-P)F,g_j\rangle
 =e_\beta-\|(I-P)F\|^2+O(e^{-c'\beta}e_\beta)\quad(j\ge1).
$$
Since $\mathcal E(g_j)\le e_\beta$, polarization now gives $\mathcal E(g_j-F)=O(\beta^{-1/2}e_\beta)$, also true at $j=0$. Cauchy in the form gives $\mathcal E(g_j)\ge\mathcal E(F,g_j)^2/e_\beta$. Positivity gives $\|(I-P)(g_j-F)\|^2\le\mathcal E(g_j-F)$, so (9) and $d_j=2\mathcal E(g_j)-\|(I-P)g_j\|^2$ prove the uniform loss. Finally $\|g_j\|_\infty\le2$ for large $\beta$, yielding $D(g_j)=O(\beta)$. OD43 (5) and (1) force $D(g_j)\gtrsim\beta$, since the only change needed in (1) for this model is replacing 18 by a fixed Hessian constant.

For $k e_\beta\to t\in[0,\infty)$, multiplying $1-d_j$ gives $\|P^kF\|^2\to e^{-2t}$ and OD43 §5 gives $\|P^kF-e^{-t}F\|_2\to0$. In particular the stationary signs on this time scale have the finite-dimensional limit of a symmetric two-state chain of flip rate $1/2$. For joint moments, start at the last time with $F$ and alternate powers of $P$ over the intervening waits with multiplication by $F$. Both operations are contractions in second norm, $F^2=1$ almost surely, the constant is fixed and the sign acquires the factor $e^{-t}$ over a limiting interval of length $t$. These are exactly the transition rules for the two-state moments, which determine each finite joint law. This concerns only the modified sign process.

## Adversarial checks and sources

I used the [round 43 input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/f89ff5208fa59e9c1c2b69f177b1ba5aa1aa710d), [OM42](outside42.md), SG34, [HT42](chartcheck42.md) and OD43 draft SHA-256 `c733a8987448f74ca04a124d44940bdefbf473bbc84a5dd08e2c242bd2e47c5c`. In OD43 §§3–5 the two boundary maxima have thirteen Gaussian widths, one cut by the sign boundary. At the second maximum the cut is in the new links. The sign derivative lives on width $1/\beta$, so squaring it gives order $\beta^{-5}e^{\beta S}/Z$ from that strip versus the upper loss $O(\beta^{-13/2}e^{\beta S}/Z)$. The error after any normalized wait costs at most $C\beta^{11/2}\exp(C\log^2\beta-\beta(S-4))$ in squared row norm by multiplying the restricted-gap, loss, and row bounds. It stays exponentially small since $S>4$. This obstruction changes the spatial action and leaves the ordinary Wilson one-link optimum open. No independent standing, physical edge or priority claim.

Default-branch and open-PR searches on 17 December 2026 used “Wilson transfer gradient bridge”, “two-step Wilson derivative” and “conditional Bochner score”, returning no direct default-branch hit and broad PR hits including #10172 and #10114. The literature search included Markov bridge gradient formulas, reverse Poincaré inequalities and Wilson derivatives. For the Gaussian averaging in (5) compare Daniel Hsu, Sham M. Kakade and Tong Zhang, [A tail inequality for quadratic forms of subgaussian random vectors](https://arxiv.org/pdf/1110.2842), Theorem 1, Remark 2 and proof (4)–(6). Their argument introduces an independent normal to estimate the exponential moment of a linear image squared. Here (5) uses a fixed moment parameter and an entropy tilt. All estimates are derived above.

The [finite test](odcheck43.py) and [output](ODCHECK43.txt) check (3) symbolically on an unweighted single quaternion with the actual exponential crossing, then test the matrix field with exact two-link Haar cubature at a nonconstant bridge density. The single-link test uses $\rho=\mathbb E[X\cdot Y]$ and $g(x)=x_0$. Rotational averaging gives $\mathbb E[Lr\mid X\cdot Y=a,X\cdot Z=b]=\rho(a-b)/4$. Removing either divergence term breaks the polynomial identity. The cubature test is an integration-by-parts control, without any claim that its density is the isotropic Wilson bridge. A finite rotation average checks the color-block inequality and the loss of that inequality without averaging. The last control takes a slow sign with one-step correlation $1-p$ and multiplies it by the sign of an independent refreshed bit of negative probability $b$. After one step the normalized mark is exactly the slow sign. Exact arithmetic compares the initial and every later loss at $p=2^{-n}$ for four finite values of $n$. Setting $b=p$ instead of $p/n$ makes the squared initial defect comparable to the initial form and spoils the uniform relative approximation. These tests do not verify the Laplace asymptotics.
