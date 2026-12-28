# ME246. Erase a random set of order $\sqrt{N/\log m}$ on one Wilson row

28 December 2026 UTC. Use [OC245 §1](color245.md) and the marked transfer argument of [AC245](aggregate245.md) on [ST227 (2)](tilt227.md). Supplied pure four-dimensional isotropic Wilson SU(2), probability Haar, $\beta(1-\operatorname{Tr}U_p/2)$ per face. Take stationary time first at finite spatial side $s$ divisible by eight. For $m\to\infty$ take $s/m\to\infty$ and $2\le\beta\le K\log m$ for any fixed $K$. These are scaling hypotheses. No empirical input.

## 1. Statement

Let $C$ be **any prescribed** $N$ spatial links sharing no spatial face, $N\ge m^d$ for fixed $d>0$. One of the six full colors has $N=s^3/2$. At stationary row $X$ let $B=X_{C^c}$, and for each $i\in C$ choose one prescribed incident unit spatial staple $v_i(B)$. Use independent mask coins, erasing $X_i$ with probability
$$
 p\,1_{A_i}(X_i),\qquad p=c/\sqrt{N\log m},\qquad
 A_i=\{x: |x-v_i|\le R/\sqrt\beta\}.
$$
Here $R$ is a sufficiently large absolute constant and $c>0$ sufficiently small. Keep $Y$ consisting of the actual erasure locations and the row outside them. There exists a **single** flag $G=G(X,Y)$, independent of the test function, such that on $G$ at least $Np/4$ coordinates have been erased. Put $Qf=1_G E[f(X)\mid Y,G]$, with the mean taken on the accepted fiber, zero on empty fibers. This is an orthogonal projection on the space including the mask, applied to a row reading.

For every real unit gauge-invariant row $f\in L^2(\pi)$, with no assumption on its overlaps, set $W=\langle f,(I-P)f\rangle$ for the true Perron-normalized transfer. For all sufficiently large parameters,
$$
 \boxed{\qquad E|f(X)-Qf|^2\ \le\ C_0(W+m^{-4}).\qquad}                 \tag{1}
$$
In particular $E[f^2 1_{G^c}]$ obeys this upper. On the whole physical band $P\ge e^{-b/m}$ the squared operator error is $O_b(1/m)$, including on normalized survivors after arbitrary prior waits. The flag can read the omitted links. The guarantee averages the random mask **inside** the norm. AC245 instead allows a prescribed small set. Unlike [XS56 (6)](swap56.md) no other time row appears in the retained values.

## 2. Average the mask before comparing densities

Use temporal gauge on $L,X,R'$ with both spatial half weights, the two Perron ends and actual divisor $\lambda^2$. Write $Z=(L,R')$, $D=(B,Z)$. By OC245, conditionally on $D$ the links in $C$ have product law $\mu=\bigotimes_i\mu_i$ with
$$
   d\mu_i(x)\propto e^{\beta F_i\cdot x}dx,\qquad
   F_i=\sum_{\rm spatial\ staples}v_{ij}+L_i+R'_i .
$$
With $g=E[f\mid D]$ one has $H=E(f-g)^2\le E(f(X)-f(L))^2=2W$.

Fill every erased slot independently with normalized Haar $\nu_i$ on its cap. The imputation uses only $Y$. The resulting row $X'$ has conditional color density relative to $\mu$, after averaging erasure locations,
$$
 r=\prod_i(1+p a_i),\qquad a_i=\mu_i(A_i)\,d\nu_i/d\mu_i-1_{A_i}.
$$
Let $L_i^*=\exp(\beta\,\operatorname{osc}_{A_i}(F_i\cdot x))$. Then
$$
 E_{\mu_i}a_i=0,\qquad |a_i|\le L_i^*,\qquad E_{\mu_i}a_i^2\le L_i^* .
$$
The last inequality uses the second moment of $\mu_i(A_i)d\nu_i/d\mu_i$, bounded by its supremum times its mean. Deterministically $\max L_i^*\le e^{12R\sqrt\beta}$. We show below that for an absolute $M$ depending on $R$,
$$
         E[f^2 1_{\{\sum L_i^*>MN\}}]\lesssim W+m^{-5}.               \tag{2}
$$

Call $D$ regular when $\sum L_i^*\le MN$. For $q=\lceil 10\log m\rceil$, $(q+1)p\max L_i^*=o(1)$. On regular $D$, using $1+x\le e^x$ and $e^t\le1+t+2t^2$ for $|t|\le1$,
$$
 E[r(X')^q\mid D]=E_\mu r^{q+1}
 \le \exp(2(q+1)^2 p^2 MN)\le e^{q/2}.
$$
Choose $c$ accordingly. Hence $\Pr(r(X')>e\mid D)\le m^{-5}$. This uses the first-order cancellation of the **mixed** density before taking a power. Comparing each specified mask separately could pay first order in the number erased.

## 3. One flag protects arbitrarily small overlaps

Call $(D,Y)$ good if $D$ is regular and at least $3/4$ of the imputation probability gives $r(X')\le e$. On regular $D$ the conditional failure probability is at most $4m^{-5}$. Thus
$$
 E[f^2 1_{\rm bad}]\lesssim W+m^{-5}
$$
by (2), $f^2\le2g^2+2(f-g)^2$ and $E g^2\le1$. Define provisional acceptance by $\Pr({\rm good}\mid X,Y)\ge1/2$. It uses the true posterior of the pins. On rejection, $E[f^2 1_{\rm reject}]\le2E[f^2 1_{\rm bad}]$.

Let $a(Y)$ be a median of $f(X')$ under imputation. On good $(D,Y)$ at least $1/4$ of the imputation lies on the side of the median away from $g(D)$ and satisfies the density bound. Consequently
$$
 (a(Y)-g(D))^2\le4E[1_{\{r(X')\le e\}}(f(X')-g(D))^2\mid D,Y].
$$
Integrating on good pairs gives at most $4e H$ by the **averaged** density formula at each $D$. Thus on provisional acceptance the integrated squared error of $a(Y)$ against $f(X)$ is at most $2E[1_{\rm good}(a(Y)-f(X))^2]\le (16e+4)H$. A small probability of an outlier under imputation alone would give no uniform squared-error bound for rare readings. A lower median is measurable by rational thresholds. At finite cutoff the imputed law is absolutely continuous against the row law after averaging over input rows, so null-set versions are harmless.

Require also at least $Np/4$ erasures for the final flag. The extra rejected mass under $f^2$ is $O(W+m^{-5})$ by §4. The conditional mean on acceptance only improves on the median and is linear in $f$, proving (1). The construction respects simultaneous spatial gauge changes since caps, density ratios and posterior probabilities do.

## 4. The actual weighted exceptional set

For each $i$ list the six actions $\beta|X_i-u|^2/2$ for the four spatial staples and two temporal neighbors $u$. Let $T_i$ be their maximum. No face occurs twice. Write $C_*$ for the ST227 constant at exponent $1/2$. For one of the six lists separately and any prescribed $\ell$ entries the event that all exceed $t$ has marked norm at most $\exp((C_*-t/2)\ell)$ by AC245. For a spatial list use $P^{1/2}1_E P^{1/2}$ and for a crossing list the symmetric marked kernel. Restrict to invariants. In particular this norm bound works for the **union** of such events with their bounds summed. For spatial marks use form order. For crossing marks bound absolute pairings using the nonnegative kernels and absolute values of the two invariant inputs.

For $\ell=1,\ldots,N$ put
$$
 t_\ell=2(C_*+2+2\log(eN/\ell)+6\log(m)/\ell).
$$
In each list the union where the $\ell$th largest exceeds $t_\ell$ for some $\ell$ has marked norm $O(m^{-6})$ by $\binom N\ell\le(eN/\ell)^\ell$. Charge **one** energy error for each list. For spatial events use $\|1_E f\|^2\le2\|1_E P^{1/2}f\|^2+2W$. For crossing events use the marked pairing with $f$ plus half the marked mean squared difference, at most the norm plus $W$. Thus the total exceptional weight under $f^2$ is $O(W+m^{-6})$.

Off this exception, $\sqrt\beta |F_i-6v_i|\le12\sqrt{2T_i}$. On the cap the range of $6\beta v_i\cdot x$ is at most $3R^2$. Therefore
$$
 L_i^*\le \exp(3R^2+24R\sqrt{2T_i}).
$$
Sum by bounding each exponential of a maximum by the sum over the six lists. For $\ell\ge\log m$, the corresponding ordered bound is at most $C_R(eN/\ell)^{1/2}$ by absorbing a square root in a linear function. The earlier entries cost at most $O(\log m)\exp(O_R(1+\sqrt{\log N+\log m}))=o(N)$, since $N\ge m^d$. This proves (2).

If fewer than $N/2$ slots are eligible, the sum of the $N$ anchor actions exceeds $R^2 N/4$. The spatial marked norm is at most $\exp((C_*-R^2/8)N)$, exponentially small with $R$ chosen large. Otherwise the chance of fewer than $Np/4$ erasures is at most $e^{-Np/16}$ by the binomial lower tail. These give the claimed extra rejection bound.

## 5. Cost of repetition, controls and decision

The power in §2 uses the same background $D$. At integer $q$ it costs $q+1$ independent mask averages at the **same** integration variable under $\mu$. In a binary comparison $\mu=(1/4,3/4)$ with full cap and fair imputation, $E_\mu a^2=1/3$. One mixed second moment is $(1+p^2/3)^N$. Using the same mask twice gives $(1+p/3)^N$. Even for the mixed density, $E_\mu r^{q+1}\ge (1+\binom{q+1}2p^2/3)^N$ since all higher moments of $a$ are nonnegative. Thus the order $\sqrt{N/\log m}$ for $q\asymp\log m$ cannot be increased by a diverging factor with this $e^{O(q)}$ budget on the product class. This does not show optimality on Wilson.

To measure the accepted variance, given the record $(Y,G)$ on success, use half the squared difference of **two independent original conditional rows**. On failure use the original square. This yields the left side of (1) in expectation. Filling by Haar estimated a different comparison law. At $|f|\le b$, the resulting variable lies in $[0,2b^2]$, so at mean $u>0$ Chebyshev costs at most $\lceil 2b^2/(u\epsilon^2\eta)\rceil$ independent outer trials at relative error $\epsilon$ and failure probability $\eta$. No uniform bound on normalized rare states or efficient conditional sampler is assumed. Each fresh stationary triple pays its own $\lambda^{-2}$ and end factors. Reusing the outer record does not average its conditional expectation.

A lower $c_1/m$ on this masked loss for one slowest centered invariant eigenunit would force $\liminf m E_{\min}>0$ by (1) and $1-e^{-E}\le E$. This would give a fixed loss on the **entire** centered space after any wait, by spectral calculus. That lower could be much too strong. In the parity Gaussian model of [OC245 §4](color245.md), erase independently with probability $p$ and use no caps or rejection. For a standardized Fourier reading $w^tX$ at lattice energy $E$, $|w|^2=2\beta\sinh E$. Given the retained sites, the missing covariance is at most $I/(\beta(d_0-2))$ by the compressed precision there, $d_0=8+\mu^2$. Thus the expected squared loss is at most $2p\sinh E/(d_0-2)$. At $\mu=1/m$ it is $o(1/m)$ on the slowest unit even though physical retention over $m$ steps tends to $e^{-2}$. At $\mu=1/m^2$ it is still smaller, and retention tends to one. Omitting the constant mode and retaining momenta tending in physical units to $1/j$ gives OC245's simple-vacuum gapless comparison. The squared retention of its reading with coefficients $2^{-j}$ tends to one on every fixed further interval as the prior wait diverges. Allowing an independent static sign defeats any rate test that ignores that sign.

**Decision.** Use (1) to constrain hidden readings on one row. It replaces a logarithmic prescribed erasure by a much larger random one with a better error at logarithmic running. It does not remove the common exterior, and the gapped control rules against demanding the unscaled masked lower as a general proxy. Instead test whether one can divide the accepted variance by $p$ at cost $O(W)$ on the slowest Wilson input. For product conditionals and independent thinning the exact multiplier on interaction degree $j$ is $1-(1-p)^j$, so this strengthening needs a first-moment bound on degrees or a different argument. In particular replacing that multiplier by $p$ fails on a parity of $j>1$ fair bits. Keep the full physical test [GA30.5](activation30.md#limits-and-discrimination) and the zero-sector test. The matched interacting continuum limit, vacuum uniqueness, full edge and general group problem are open.

## 6. Source record

Used the saved [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) records. In the [OpenAI originals](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints) read Euclidean build/intro.tex 60–89 on the different costs of shared and separate bits, and the following build/main.tex passages. Arithmetic 451–488 takes a low-error identity block before its minor argument. Adelic 414–454 subtracts the product comparison to price local losses by height. Simultaneous 951–987 uses two different off-diagonal choices with the same midpoint value. Dedekind 5840–5906 subtracts dummy pressures and counts surviving powers by the coefficient of a private masking row. The concrete adaptation here is to keep the same conditioned background, introduce private slots and count the true power cost before discarding them. The constant and first-order terms of the mixed likelihood are forced by conditional normalization. We have no divisibility estimate for minors, compatible arithmetic places, height or arithmetic activation theorem for Wilson rows.

Separately [Levent Alpöge's original outline](https://alpo.ge/remark.pdf) pp. 1, 3–4, items 8–10, 12 and 14–16, uses iterated theta lifts for multiplicity, a common Bessel period, per-lift costs and averaging across characters. The power calculation in §2 specifically tests what averaging can save while retaining a common variable. There is no theta lift or divisibility gain here. For the December Alpöge–Anonymous–Claude release consulted the [distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). Read [unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P) M29208 20–65 on shares and displaced sums, M71675 43–85 on auxiliary independence, congruences and metric control, M56340 20–55 on the square-scale input, M62381 75–103 on rounding, M98999 73–108 on the positive subset bound and displacement cost, M13249 15–46 on the conditional assembly. In §4 we discard only positive event contributions after summing the marks. None of the number-field hypotheses is supplied by a Wilson tilt. No archive comparison, Lean replay or zeta conclusion assumed.

[Finite controls](mask246.py) test the density after mixing, the flag and conditional projection on a rare input, the copy cost and high degrees. Same-family research only.
