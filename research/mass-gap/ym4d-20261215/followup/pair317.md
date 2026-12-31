# TP317. Uniform phase loss on the temporal links of a Wilson step

31 December 2026 UTC. Working derivation and [finite controls](pair317.py). Continue [SW316](switch316.md) and [PH316](phase316.md). A single retained layer suffices for an exponential cost for linear comparisons, even after integrating the join. The shared ratio requires a separate test.

## 1. Uniformly over the two spatial rows

Use isotropic four-dimensional Wilson SU(2) with probability Haar and cost $1-\operatorname{Tr}U_p/2$ once per positive face. At spatial period $s\ge5$ write $T_z$ for the raw one-step kernel with both spatial half actions and integrated temporal links. Set $z=x+iy$,
$$
             D(z)=\min\{1,y^2/(1+|x|)^2\}.
$$
There is an absolute $c>0$ such that for **all** real $x,y$, every pair of rows $X,Y$ and integer $j\ge1$,
$$
 \boxed{\quad |T_z^j(X,Y)|\le e^{-cjs^3 D(z)} T_x^j(X,Y).\quad}       \tag{1}
$$
For $x>0$ divide both sides by the same $\lambda_0(x)^j$, with $\lambda_0$ the true Perron eigenvalue. Hence $\|(T_z/\lambda_0(x))^j\|_{2\to 2}\le e^{-cjs^3D(z)}$ by domination on absolute values, also on the full gauge-invariant space. No analytic continuation of the divisor is used.

**One pair.** In a temporal layer fix all but two neighboring temporal links. One face uses both and each of the other ten incident faces uses only one. By unit quaternion rotations preserving Haar the fluctuating part of the negative cost has form
$$
           h(u,v)=u\cdot v+A\cdot u+B\cdot v,\qquad |A|,|B|\le5
$$
on two unit three-spheres. Indeed the shared face has half trace $\Re(u P\bar v Q)$ with spatial links fixed, so rotate the first argument by the fixed left and right factors. For $x<0$ change $v$ to $-v$ and change the sign of $h$, reducing to the same form with real weight $e^{|x|h}$ and reversed frequency.

A zero single-link field would defeat this test. Uniformly in both exterior fields and $t=|x|\ge0$,
$$
                   \Pr_t\{|A+v|\ge1/50\}\ge c_0>0 .
$$
On the bad event $h\le|B|+1/50$. Take $u'$ orthogonal to both $A$ and $B$, then $v'=(B+u')/|B+u'|$. This gives $h=\sqrt{1+|B|^2}\ge |B|+1/(\sqrt{26}+5)$. On the product of chord balls of radius $1/512$ around this pair the score drops by at most $12/512$. This whole product is good and has fixed positive Haar mass. Compare its weight with the bad event.

For fixed good $v$ write $a=|A+v|\in[1/50,6]$ and rotate $u$ to coordinate $w$ along that field. Its density is proportional to $e^{ta w}\sqrt{1-w^2}$ on $[-1,1]$. Thus $r=(1+t)a(1-w)$ has density proportional to
$$
       e^{-tr/(1+t)}\sqrt r\sqrt{2-r/((1+t)a)}
          \quad(0<r<2(1+t)a).
$$
The normalized density is bounded below on $I=[1/200,1/100]$ by an absolute positive constant. For $t\ge1$ bound the normalization integral by that of $\sqrt{2r}e^{-r/2}$, and for $t<1$ use bounded support. Taking two independent draws, with $\xi=y/(1+t)$,
$$
 1-|E e^{i\xi r}|^2 \ge c_1\int_{I^2}(1-\cos(\xi(r-r')))\,dr\,dr'
                      \ge c_2\min(1,\xi^2).
$$
The integral divided by $|I|^2$ is $1-(\sin v_0/v_0)^2$, $v_0=\xi|I|/2$, with its continuous value. Use quadratic behavior at zero, strict positivity elsewhere and the limit one. Integrate first over $u$ and then use the good probability. The modulus of the conditional phase average of the pair is at most $e^{-c_3 D(z)}$.

**Product.** Take an induced matching of nearest neighbors of the spatial torus. Greedily selecting an edge removes at most $84$ edges incident on its endpoints or their neighbors, out of $3s^3$ initially. The corresponding pairs of temporal links are independent conditional on all other links under the real weight. No face meets different pairs. Their conditional fields can be arbitrary. Multiply their bounds before integrating the remaining links. This proves (1) at $j=1$, and kernel composition proves every $j$. A single face inserted in the integral, of absolute value at most two, costs at most one pair in this argument.

## 2. Integrate the whole join, leaving even one layer

At even $b\ge4$ put $A=(\operatorname{Tr}T_z^b)^2$, $C=\operatorname{Tr}T_z^{2b}$ and $p=C/A$ where defined. For real $x>0$, $p=Z_{2b}/Z_b^2$ with $Z_k=\operatorname{Tr}(T_x/\lambda_0(x))^k$. Use **two** identical open bulk segments of length $\ell$, $1\le\ell<b$, with endpoints $(Y_i,X_i)$ and ordinary unintegrated Wilson costs of total $S$. Integrate everything internal to the two remaining segments of length $d=b-\ell$, including the join. With $K=T_z^d$, write
$$
 U=K(X_1,Y_1)K(X_2,Y_2),\qquad U^\tau=K(X_1,Y_2)K(X_2,Y_1),
 \qquad
 g_A=e^{-zS}U,\quad g_C=e^{-zS}U^\tau .
$$
The raw bulk fields and the boundary rows use product Haar. Both half actions are included on each open segment. Integration gives $A,C$ respectively.

For any complex linear combination $f$ of the two densities, even with coefficients depending on $z$, set $M(f)=\int |f|$. Then for absolute $c,C_0>0$ and $P=c\ell s^3D(z)$,
$$
          |\int f|\le e^{-P}M(f),\qquad
          |\int Sf|\le C_0\ell s^3 e^{-P} M(f).                       \tag{2}
$$
Hold **all spatial links** fixed. The coefficient of $e^{-zS}$ is common to all remaining temporal assignments. Apply the pair argument on both bulks. For the second inequality expand $S$ face by face, losing at most one pair per summand and charging its removal by a constant factor. This works for any integrable coefficient depending only on the spatial rows. It permits exact cancellation before taking absolute values.

For $k$ independent draws from any probability density $h$ positive wherever needed, the importance mean of $f/h$ has relative mean square error at least $(e^{2P}-1)/k$ if $\int f\ne0$. Indeed $\int |f|^2/h\ge M(f)^2$. For repeated independent copies of an entire comparison the log cost in (2) adds once per copy. Shared spatial rows still allow multiplication for disjoint conditionally independent temporal layers. Reusing a realized layer supplies no new independent factor. These bounds exclude the work of obtaining exact kernels and drawing from the proposal.

## 3. Cancellation in a ratio

For $AC\ne0$ let $f_*=g_C/C-g_A/A$. The two bounds have **different** exceptions.
$$
 M(f_*) \ \ge\ e^P
 \max\left\{\frac{|p'/p|}{C_0 b s^3},
          \ e^{-C_1 |x|s^3}\frac{|1-p|}{3|p|}\right\}.                \tag{3}
$$
Time translation of each ordinary circle gives $\int S f_*=-(\ell/b)p'/p$. For each orientation the bulk contains fraction $\ell/b$ of the faces with the two boundary halves counted, also in the joined circle. Differentiate the **whole** periodic integrals before taking that fraction. Apply (2).

For the second bound hold all coordinates except $Y_1,Y_2$ fixed. With unweighted Haar, $U=u\otimes v$. For arbitrary complex integrable functions,
$$
 \|U+U^\tau\|_1\ge(2/3)\|U\|_1 .
$$
Normalize both factors to unit norm, ignoring zero factors. Take a norming functional $\phi$ of norm one with $\phi(u)=1$. Contraction on the first leg produces $v+\phi(v)u$ of norm at least $\max(1-|\phi(v)|,2|\phi(v)|)$, using $\phi$ again. Symmetric projection thus bounds $\|U^\tau-pU\|_1$ below by $|1-p|\|U\|_1/3$. Restoring the weight costs at most $e^{C_1 |x|s^3}$ since only $O(s^3)$ bulk faces meet these rows. Now use (2) on $g_A$.

The relative first variation of the shared ratio estimate is the mean of $f_*/h$, with mean zero and second moment at least $M(f_*)^2/k$. Equation (3) also yields a lower in terms of the spherical derivative $|p'|/(1+|p|^2)\le |p'/p|/2$. It gives no unconditional nonlinear ratio variance bound. At a stationary point close enough to $p=1$ both tests can be weak.

At $b/m\to B>0$, $s=2b$, $\beta_m\asymp\log m$, on the boundary arc in [SW316 §4](switch316.md) with its stated running, $P\gtrsim \ell m^3/\log^2 m$. This includes $\ell=1$. If $\ell\gg\log^3 m$ in the sense $\ell/\log^3m\to\infty$ and $|1-p|/|p|$ stays bounded below, (3) is exponential there as well. The latter assertion is conditional on the named separation **at the complex point**.

## 4. Map dependence and discrimination

Take a bounded disk map of SW316, written $F$ here, with $\|F\|_\infty\le C\beta$ for fixed $C$, $\beta\ge1$, $F(0)=0$ and $F(q)=\beta$. On $|w|=r>q$ harmonic probability $\omega_{q,r}$ gives
$$
           \int D(F(w))\,d\omega_{q,r}
                    \ \ge\ c_C(1-q/r).                              \tag{4}
$$
Indeed $D(z)\ge (\Im z)^2/(1+C\beta)^2$ throughout this image. The harmonic density relative to uniform angle is at least $(r-q)/(r+q)$. Also the harmonic mean of $|F-\beta|^2$ equals twice that of $(\Im F)^2$, by the analytic square at $q$. Its uniform mean is at least $\beta^2$ by $F(0)=0$. This proves (4), including the narrowed maps of [NC316](narrow316.md), whose real and imaginary parts satisfy the requisite bounds. Even the harmonic average of the log optimal relative **second moment** of a nonzero linear comparison on good circles costs at least $c_C\ell s^3(1-q/r)$ per independent comparison. This is a cost of sampling pointwise. It gives no lower for a Green sum or joint analytic algorithms.

For a control, append to the two-state transfer of [PH316 §4](phase316.md) an independent extensive scalar phase. Integrate out the two-state system first. The two integrands are proportional and the first variation vanishes. Both a level of physical energy one and a level of physical energy $1/m$ admit that implementation. Their purity at $b/m\to B$ tends to $(1+e^{-2B})/(1+e^{-B})^2$ and $1/2$ respectively. Even if the second stationary probability tends to zero, the second centered norm ratio over $m$ more steps is $e^{-1/m}$ after **any** wait. This control lacks the common Wilson bulk and the separate endpoint products used in (3). Phase loss by itself cannot discriminate these spectra.

**Decision.** Retire direct independent sampling of nonzero linear comparisons retaining entire temporal layers on these arcs. Use exact temporal integration or compare the two sewings projectively. The loss in (1) is on the total kernel including its leading level. It does not imply contraction relative to that level at real coupling. The real $.79$ test of [SD311](drift311.md), a total interacting match and a simple limiting vacuum remain open.

## 5. Source transfers

Continue the [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) records. We revisited the following source steps to decide which operations can share one set of variables.

* OpenAI's [Euclidean prices](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L68-L138) distinguish a common index from independent wires and use direct sums before restriction for a sum of tensors. In the [arithmetic rank argument](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L456-L530) one good identity block survives Frobenius error, then every term in a surviving minor pays for divisible rows. A good unconditioned Wilson block would be insufficient here. The paired-link bound holds for **every** exterior, but supplies neither an integral approximation nor divisibility.
* The [adelic blocked order](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L560-L675) preserves the outer grouping under composition and shares comparisons across count patterns. [Simultaneous comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L926-L1011) uses the same normalized entries for two placements of an exterior contraction before iteratively halving an off-diagonal coefficient. The [Dedekind argument](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6065-L6187) certifies a changed envelope using a clause after lowering and a facet before lowering, keeping the same selected sector across places. Here both sewing coefficients are fixed on one spatial record before the temporal integrations. This gives (2) even for their difference. Swapping the endpoint arguments after taking absolute values separately would lose the symmetric projection in (3). There is no compatible system of arithmetic places or product-formula gain.
* Separately, [Levent Alpöge's original outline](https://alpo.ge/remark.pdf#page=4), pp. 1, 4 items 8–10, 12 and 14–16, considers iterated definite unitary theta lifts for multiplicity at square-root depth and a common Bessel period for averaging over Hecke characters. The actual common-period average here is the action insertion in (3). It keeps a derivative difference exactly, without any division or norm saving. Applying (2) to a product at square-root depth still multiplies its exponent by that depth.
* For the [December Alpöge–Anonymous–Claude source release](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and the [project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) we used the unofficial Deicyde mirror without archive comparison or replay. [M56340](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M56340.lean#L191-L255) checks the common prime and scale restrictions before applying the indexed inequality. [M62381](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L131-L180) absorbs logarithmic powers by positive slack below half. [M98999](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M98999.lean#L1-L131) uses nonnegative shares totaling at most one in the discarded tail and displaced endpoint estimates. Only the conditional real Haar tilt admits such a probability budget here. Its good event suffices for the one-pair modulus before taking products. It does not bound the signed pressure difference. No number-theory assertion is imported.

J. F. Markham and T. D. Kieu, [Simulations with Complex Measure, equations (3)–(5), (9)–(12)](https://arxiv.org/pdf/hep-lat/9610006), derive the optimal absolute proposal before and after exact blocking. The pair argument is a residual lower bound after that improvement. Same-lineage reading and finite controls only.
