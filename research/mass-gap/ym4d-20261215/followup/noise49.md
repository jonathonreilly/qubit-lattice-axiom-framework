# NE49. How much of a Wilson observation can disappear?

17 December 2026 UTC. Lead49 with noisecritic49, OpenAI GPT-6.3 Astra max. Working argument. No physical measurement or phase assumption. We bound the last part of the [DR49](drift49.md) integral by a constant on a larger interval for the heat comparison. We also show that a second **visible** invariant would have to survive the complete loss of many link observations simultaneously. The remaining interior integral is open.

## 1. Actual heat and a loss with a small exponential moment

Use the isotropic four-dimensional pure Wilson SU(2) model with half trace, Haar probability, stationary time first, periodic even spatial side $n\ge4$, $N=3n^3$ spatial links, $\beta\ge2$. Write $q(dX,dX')$ for the [TS48 §1](tensor48.md) consecutive raw pair, $P_0$ for its Perron-normalized Markov operator, $\pi$ for the one-slice marginal. Use either the flat-neutral gauge-invariant quotient or its **exact zero spatial momentum** part of [ZM49](zero49.md). Write $R$ for the restriction extended by zero, $H_j$ for its trace at power $j$ including the vacuum, $h_j=\log H_j$. Thus in the second experiment $H_j$ here equals ZM49's $B_j$. Both choices average positive kernels over symmetries, commute with $P_0$, and satisfy $R^s P_0 R^s=R^{2s+1}$ for $s\ge1$. The pair used for observation is unchanged in the second experiment.

Fix $j=2s+1\ge3$, $\Delta=h_{j-1}-h_j$, and let $f_y$ be the kernel column of $R^s$ against $\pi$. Write $a=f_y(X), b=f_y(X')$, $V=(X,X')$, $S=X+X'$. Under
$$
          dQ=ab\,dq\,d\pi(y)/H_j
$$
observe $O_t=tS+W_t$ through $0\le t\le\beta$ in independent standard Brownian noise. At a positive time this is equivalent to $w_t=\sqrt\beta O_t/t=\sqrt\beta S+\sqrt{\beta/t}\,G$ with independent standard normal $G$ of dimension $4N$. Use the conditional information $B(t)=I_Q(V;Y\mid O_t)$, with $Y=y$. We only use the centered choice $B$ of DR49. In particular $h_j\le B(0)$ and $B(\beta)\le2\Delta$ by TS48. Its proof works on the second quotient verbatim. The Gaussian likelihood cancels the crossing at $\beta$ in the raw $q$ law. Projection enters through the long arc columns.

Let $g_y(w)=E_q[a\mid w_\beta=w]$, $\mathcal L(V)=\int ab\,d\pi(y)$ and $\mathcal D(w)=\int g_y(w)^2d\pi(y)$. At terminal precision the $q$ endpoints are iid conditionally on $w$. Thus
$$
 u_V(y)=ab/\mathcal L(V),\qquad v_w(y)=g_y(w)^2/\mathcal D(w)
$$
are the two conditional $Q$ densities of $Y$ given $V$ and given $w_\beta=w$, respectively. Evaluate the **nonnegative** prediction loss
$$
 \ell(V,w)=D_{\rm KL}(u_V\Vert v_w).
$$
Under the true terminal experiment,
$$
 \boxed{\quad E_Q e^{\ell(V,w_\beta)/3}\le e^{2\Delta/3},\qquad
 E_Q\ell(V,w_\beta)^2\le C(\Delta+\Delta^2).\quad}                 \tag{1}
$$
In fact $E_Q[\mathcal D/\mathcal L]=1$ by cancellation, followed by integration over the reference $w$ law. Likewise
$$
 E_Q[a/g_y]=E_Q[b/g_y]=H_{2s}/H_j=e^\Delta
$$
because at fixed $w,y$ the opposite factor integrates to $g_y$ before averaging $a^2$. Jensen in $y$ at fixed $V,w$, then three-factor Hölder, give
$$
 E_Q e^{\ell/3}
 \le E_Q\left[(ab/g_y^2)^{1/3}(\mathcal D/\mathcal L)^{1/3}\right]
 \le [(E_Q a/g_y)(E_Q b/g_y)(E_Q\mathcal D/\mathcal L)]^{1/3}.
$$
For $\Delta\le1$ use $x^2\le18(e^{x/3}-1)$ on $x\ge0$. For $\Delta>1$ integrate the tail $\Pr(\ell>2\Delta+x)\le e^{-x/3}$. This avoids any dependence on a uniform bound on the likelihood ratios or on the rarity of a phase.

## 2. One determinant controls simultaneous changes of precision

Keep $V$ distributed as under $Q$, increase the independent noise covariance of $w_\beta$ from $I$ to $I+D$ for any deterministic $D\succeq0$, and denote the resulting observation by $w_D$. The information $B_D=I_Q(V;Y\mid w_D)$ satisfies
$$
 B_D\le E_Q\ell(V,w_D).
$$
Indeed conditional on $V$ the noise is independent of $Y$. The right side is $B_D$ plus the mean divergence from the actual new $Y$ posterior to $v_{w_D}$. This is the reason for predicting $Y$, where the input law is fixed. Replacing the $Q$ pair by $q$ would change the experiment.

Write $r_D$ for the noise likelihood ratio against the standard normal at fixed $V$. For real $p\ge2$, $(p-1)\|D\|_{\rm op}\le1/2$,
$$
  E r_D^p=\det(I+D)^{-(p-1)/2}\det(I-(p-1)D)^{-1/2},
  \qquad \log\|r_D\|_p\le C p\operatorname{Tr}D^2 .                 \tag{2}
$$
Diagonalize orthogonally and integrate a Gaussian in each component. The linear terms cancel in the logarithm and the remaining terms are bounded by the quadratic using the displayed spectral restriction. Exact finiteness requires $(p-1)\|D\|_{\rm op}<1$ for nonnegative $D$. A bound on the average log determinant alone can miss a single very noisy direction.

Apply Hölder with (2), then interpolate the $L^{p/(p-1)}$ norm of $\ell$ between its first and second norms with weight $2/p$ on the latter. Since $E_Q\ell=B(\beta)$, (1) gives
$$
 \boxed{\quad B_D\le C e^{Cp\operatorname{Tr}D^2}
                    \Delta^{1-1/p}(1+\Delta)^{1/p}.\quad}          \tag{3}
$$
Take zero by continuity for $\Delta=0$. The two separate controls in (2) matter. For $k$ independent whole experiments the determinants multiply and the log price is additive. A replicated field with shared noise has a different covariance. These are population bounds, requiring neither repeated observations of a given field nor sampling an artificial posterior independently of its tilted input.

For a scalar start of the omitted interval choose
$$
 p=2+\log(1/\epsilon),\quad
 u=c_0\min\{p^{-1},(Np)^{-1/2}\},\quad
 t_*=\beta/(1+u),\qquad 0<\epsilon\le1 .
$$
Here $D=u I$ and $c_0$ is an absolute sufficiently small constant. Equation (3) gives
$$
                       B(t_*)\le C(\Delta+\epsilon) .               \tag{4}
$$
For $0<\Delta<1$ split at $\epsilon$ and use $\epsilon^{-1/p}\le e$. Alternatively take $\epsilon=\min(1,\Delta)$ for $\Delta>0$, giving a relative $O(\Delta)$ bound. For fixed polynomial accuracy $\epsilon=m^{-b}$ and $m\le n$ the interval has length comparable to $\beta/\sqrt{N\log m}$. It can be used with either heat choice. This strengthens the terminal deletion in [TC48 §1](tscritic48.md) for this test, without asserting a uniform relative estimate for every variance.

### The remaining estimate

Write $\rho=\Delta+\epsilon$ and let $C(t)$ be the centered half-square of the **opposite-end** covariance in [DR49 (4)](drift49.md) for the chosen heat. Put
$$
                          K=\int_0^{t_*}\frac{C(t)}{B(t)+\rho}\,dt .
$$
DR49 (4b) bounds the integrated squared error on this subinterval by its full-interval bound $\Delta$. More explicitly, with $-B'$ the original half-square, the absolute error in replacing $C$ by $-B'$ in $K$ is at most $2\sqrt{\Delta/\rho}+\Delta/\rho\le3$, by Cauchy and $\int(-B')/(B+\rho)^2\le1/\rho$. Thus by (4)
$$
                           h_j\le C e^K(\Delta+\epsilon).           \tag{5}
$$
On the [MC35 §4](matching35.md) crossing keep all its inputs, $\beta_m$ unchanged across comparisons, dyadic $m=1/a\to\infty$, $n/m^2\to\infty$, $L=n/m$, even $j_*$ with $j_*/m\sim C_*\log L$. Use the polynomial $\beta_m$ input of TS48 and $\epsilon=m^{-2}$. Suppose $K\le\log m+C_1$ on a fixed positive fraction of the odd steps $3\le j<j_*$. Then on these steps $(1+c/m)h_j\le h_{j-1}+\epsilon$ for fixed $c>0$. Other steps cannot increase $h_j$. Iterating and summing the geometric errors from $h_2\lesssim N\log(2+\beta)$ gives
$$
                  h_{j_*}\le L^{6-c' C_*+o(1)}+O(m^{-1}),          \tag{6}
$$
where $c'>0$ depends on the fraction and the uniform constant. For a sufficiently large **feasible** $C_*$ this would give vacuum dominance at the original cutoff sizes on that quotient. In particular the exact sector suffices by ZM49 (5). No such interior upper or feasible constant has been established.

## 3. An extra invariant would survive missing links

Now use the stationary **untilted** pair $q$, the same Gaussian observation, and any real gauge-invariant flat-neutral $v$ of norm bounded pointwise by one. Write $F=(v(X)+v(X'))/2$ and let
$$
 A_{\rm end}=E_q\operatorname{Var}(F\mid w_\beta)
           =\tfrac14 E_q(v(X)-v(X'))^2.
$$
This is conditional iid at full precision. There is no conditional iid assumption for the degraded or partially observed field.

Let $\mathcal E$ contain the direction-one links based at vertices with even first and second coordinates. There are $n^3/4$ of these. For each, take the positive $12$ plaquette based there. These plaquettes have disjoint link sets, and each of the other three links is outside $\mathcal E$. A translate or rotated version works too. Fix **any** $D_0\subset\mathcal E$, $k=|D_0|$. Observe only the retained links of $w_t$ with $\beta/t=1+u$, $0\le u\le1/8$. Write $A_{D_0}(t)$ for the expected conditional variance of $F$ on this observation. There are absolute constants $C<\infty,\theta>0$ such that
$$
 \boxed{\quad A_{D_0}(t)\le
       C\exp[C(k+N u^2)]\, A_{\rm end}^{\theta}.\quad}             \tag{7}
$$
The cost per erased link is bounded independently of $\beta$. It is the face estimate below that uses Wilson dynamics.

**Reconstruction and its cost.** For each erased link $e$, use the three-link path around its plaquette, with the same endpoints as $e$. Form $\widehat X_e$ by multiplying the normalized quaternion readings of the three other links along this path, taking inverses on reversed edges and any unit value at a zero. Insert a fresh independent normal of identity covariance and mean $2\sqrt\beta\,\widehat X_e$ at each erased location. Apply the **full terminal** predictor of $F$ to this completed field. It only uses the retained observation and the fresh noise. Its expected square loss bounds $A_{D_0}(t)$ from above.

Compare the completed law jointly with $V$ to the original terminal law. For retained readings write $G_f=w_f-\sqrt\beta S_f$ in the latter law and for erased links set $b_e=2\sqrt\beta\,\widehat X_e-\sqrt\beta S_e$. With $P_e$ the indicated spatial face in $X$ and $h_f=1-X_f\cdot X'_f$ the temporal defect, we have
$$
 \sum_{e\in D_0}|b_e|^2\le C\left(
 \beta\sum_{e\in D_0}(1-\operatorname{Re} U_{P_e})
       +\beta\sum_{f\ {\rm on\ these\ faces}} h_f
       +\sum_{f\ {\rm helpers}} |G_f|^2\right).                   \tag{8}
$$
Here $\operatorname{Re}$ is the scalar quaternion coordinate. The path in $X$ differs from $X_e$ in chord length by $|1-U_{P_e}|$. For a helper $f$, the normalized reading differs from $X_f$ by at most twice the distance of $w_f/(2\sqrt\beta)$ to $X_f$. This costs at most $|X'_f-X_f|+|G_f|/\sqrt\beta$. Telescoping the three unit products and squaring proves (8).

By the face exponential bound of [GC47 §1](tgcritic47.md) in the true stationary law, the exponential moment of (8) at some absolute positive coefficient is at most $e^{Ck}$. In detail, for each orientation use the bound with coefficient $\beta/2$ on the specified set of defects. Combine the at most six orientations by Hölder and use the Gaussian moment on at most $12k$ real helper coordinates. This has no factor from the unobserved volume. It would fail for an arbitrary symmetric pair prior.

At fixed $V$ and retained readings the density ratio for the filled links against the true independent terminal noises is a Gaussian shift. Its moment at $p=1+a$ equals $\exp(p(p-1)\sum |b_e|^2/2)$. The full ratio also has the variance change (2) on the retained links. Apply Cauchy to these two factors after integrating the missing noises. Choose $a>0$ sufficiently small for (8) and $2p\le3$. Then the full $p$-moment is bounded by $\exp[C(k+Nu^2)]$, since $u\le1/8$. Hölder against the terminal square loss, bounded by four and of mean $A_{\rm end}$, proves (7) with $\theta=a/(1+a)$. The same argument works for a positive semidefinite noise inflation matrix on the retained links of norm at most $1/8$, replacing $4Nu^2$ in the determinant estimate by its squared Frobenius norm.

The displayed estimate applies also to the loss of the deterministic predictor obtained by averaging out the auxiliary noises. Thus even if the erased set of at most $k$ links is chosen using the field and all the noisy readings, a predictor given the erased set and the remaining readings has expected loss at most the right side of (7) times
$\sum_{i\le k}\binom{|\mathcal E|}i\le(e|\mathcal E|/k)^k$ for $1\le k\le|\mathcal E|$. Use the corresponding deterministic predictor for each set and bound the maximum by the sum under the common original experiment with noise level $t$. This last selection assertion is for scalar $u$ fixed before selection. Adaptive deletion is not the same experiment as a fixed missing set in the drift calculation below.

### A related heat bound at large decrements

For $B$ of §1 the same imputation yields a second comparison. For every $u\ge0$, deterministic missing set and odd $j\ge5$,
$$
 B_{D_0}(t):=I_Q(V;Y\mid w_t\text{ retained})
 \ \le\ 2\Delta+6N[u-\log(1+u)]+Ck(1+u).                           \tag{9}
$$
Thus for $\Delta\ge1$ one may even delete $k$ links and degrade the others with $k(1+u)+N\min(u^2,u)\lesssim\Delta$ at bounded **relative** terminal cost. The case $k=0$ holds for all the odd steps.

To see this, let $\nu$ denote the full terminal joint law of $V,w$ under $Q$, and $\nu'$ the joint law with the changed retained readings and the imputation. A predictor of $Y$ using these readings and fresh independent noise is priced by its mean loss, so by (1) and the entropy inequality
$$
 B_{D_0}(t)\le E_{\nu'}\ell\le2\Delta+3D_{\rm KL}(\nu'\Vert\nu).
$$
The latter inequality follows by tilting $\nu$ with $e^{\ell/3}$ and using nonnegativity of divergence. By the chain rule the retained part of this divergence is at most $2N[u-\log(1+u)]$, and the other part is $E_{\nu'}\sum |b_e|^2/2$. Equation (8) costs $O(k(1+u))$ here once $E_Q h_p\lesssim1/\beta$ for the relevant temporal and spatial faces. For $k=0$ the determinant version of the same calculation bounds the price added to $2\Delta$ by $\tfrac32\operatorname{Tr}(D-\log(I+D))$ for arbitrary $D\succeq0$.

For clarity the face input also holds for the zero-momentum law **without** a $\log n$ loss per link. Work with the unnormalized transfer $T$ including the additive action constants. Let $Z_j^{\rm pr}(\beta)$ be the projected trace of $T^j$. It is a positive mixture of integrals of $\exp(-\beta\text{ action})$ with twisted closing conditions. It lies between the ordinary gauge-invariant partition divided by $8n^3$ and that partition by positivity of every twist and the spectral trace bound. By [H17.1](heat17.md) the ratio $Z_j^{\rm pr}(\beta/2)/Z_j^{\rm pr}(\beta)$ is at most $8n^3 e^{Cjn^3}$ for $\beta\ge4$. Convexity therefore gives
$$
       -\frac{d}{d\beta}\log Z_j^{\rm pr}(\beta)\le C jn^3/\beta .
$$
For $2\le\beta<4$ the bounded defect suffices. The derivative with negative sign is $j$ times the expected seam action in $Q$. Indeed differentiate one raw factor in the trace by cyclicity and commutation with the projector. The other $j-1$ factors give precisely the projected long kernel from integrating out $y$. The spatial boundary actions on the seam have weights $1/2$, and the temporal face actions have weight one. They are all nonnegative. By simultaneous spatial translation invariance every face in a given orientation has the same expectation. This proves the face input. Formula (9) does not give an estimate of $B(0)$ when $\Delta$ is small.

## 4. Consequence for the slowest surviving signal

Use bounded **projected** heat at $j_*$, the same matched strong continuity, local generation, convergence and stationary-first regime as [ZM49 §2](zero49.md), and $\mathcal W=L^{4/3}/\log L$. The following consequence of its interpolation was supplied by noisecritic49. If the invariant space has dimension at least $a+1$ for fixed $a\ge1$, then eventually there is an $a$-dimensional centered linear subspace of actual translation-invariant, gauge-invariant, flat-neutral vectors such that **every** real unit vector in it satisfies, with fixed $M,c>0$,
$$
                  \|v\|_\infty\le M,\qquad
                  1-\langle v,R^{j_*}v\rangle\le e^{-c\mathcal W}.  \tag{10}
$$
Here and below these are conditional implications on the cited preliminary results.

Indeed choose $a+1$ matched real bounded local predictions $g_i$ including the constant, with limiting invariant Gram matrix at least $\sigma I$, $\sigma>0$. This is possible by density, allowing fixed finite linear combinations and rescaling to bounded marks. Denote by $P$ the full projection to the indicated sector. Locally in this paragraph $q$ is an integer delay count. Set $u_i=R^{qj_*}P g_i$, $q=\lceil e^{b\mathcal W}\rceil$. For all sufficiently small **fixed** $b>0$ their Gram is eventually at least $\sigma I/2$. Otherwise take $b_i\downarrow0$ and violating cutoffs growing so fast that $q\ge L^2$. On that sequence ZM49 (5) holds through $3q$ since $J_P=O(1)$ and $A_P(3q)\lesssim1+\log q=o(\mathcal W)$ by bounded projected heat. Its return comparison through those delays and negligible nonzero momentum at $L^2$ give convergence of the Gram at $2qj_*/m$ to the limiting invariant Gram by polarization. This is a contradiction. Each $u_i$ has modulus at most one by the Markov and orbit averages. Each unit combination costs squared coefficient norm at most $2/\sigma$. Its $j_*$-step loss is at most
$$
              \frac{2(a+1)}{\sigma}\sup_{0\le z\le1} z^{2q}(1-z)
                \le\frac{2(a+1)}{\sigma(2q+1)} .
$$
Take the complement of the constant within the span. This proves (10) with $0<c<b$. It avoids a spectral projection followed by an unbounded normalization. In particular $\|v\|_1\ge1/M$.

For such a unit vector $A_{\rm end}\le e^{-c\mathcal W}/2$ because $0\le R\le1$. Rescale by $M$ in (7). Thus at $u=c_1\sqrt{\mathcal W/N}$, with any fixed set of up to $c_1\mathcal W$ missing links as in §3, we have
$$
                        A_{D_0}(t)\le e^{-c_2\mathcal W},           \tag{11}
$$
with fixed $c_1,c_2>0$ sufficiently small, uniformly over the entire subspace and all such deterministic sets. For adaptive deletion replace the size restriction by $k\log(e|\mathcal E|/k)\le c_1\mathcal W$. The risk statement is then for each unit combination under the unconditional experiment, with the mask known to the predictor.

**A shorter covariance test.** Fix a deterministic mask and observe only the retained components up to $t$ in (11). At intermediate $s$ write $A(s)=A_{D_0}(s)$ and use the posterior of $q$ given these reads. With $J$ restriction to retained components let
$$
 d_s=\operatorname{Cov}(F,JS),\qquad
 r_s=2\operatorname{Cov}(JX,v(X')),\qquad
 \lambda_s=\|\operatorname{Cov}(JX,JX')\|_{\rm op}.
$$
There is a fixed $c_3>0$ such that, with $b_N=\log(1+\beta N)$,
$$
 \boxed{\quad
 \int_0^t\frac{E_q[|r_s|^2\,{\bf1}_{\{(s+1/N)\lambda_s>
                         c_3\mathcal W/(8b_N)\}}]}{A(s)}\,ds
                  \ \ge\ c_3\mathcal W/2-3.\quad}                  \tag{12}
$$
To check the necessary bounds, $-A'=E_q|d_s|^2$ by the observation likelihood. Equation (11) and $A(0)\ge1/2$ give $\log(A(0)/A(t))\ge c_3\mathcal W$. By [DR49 (1)](drift49.md) and projection to fewer reads,
$$
 \int_0^t E_q|d_s-r_s|^2 ds
     =\int_0^t E_q\left|E\left[\tfrac12(v(X)-v(X'))J(X-X')
                                     \mid O_s\text{ retained}\right]\right|^2ds
     \le A_{\rm end}.
$$
The projection is a conditional expectation of the full predictor followed by coordinate restriction. Since $A(t)\ge A_{\rm end}$, the normalized squared cost changes by at most three by the same integration and Cauchy argument as DR49 (5). One must keep the **full terminal** error on this line. In the retained posterior the residual crossing has coefficients $\beta-s$ on the observed links and $\beta$ on all others. The kernel remains positive semidefinite by the exponential series. Thus conditional cross covariance is a positive semidefinite form on slice functions, giving
$$
 |r_s|^2\le4\lambda_s\operatorname{Cov}(v(X),v(X')),\qquad
 E_q\operatorname{Cov}(v(X),v(X'))=A(s)-A_{\rm end}.
$$
The identity follows from exchange and the unconditional mean squared difference. The omitted part of the normalized integral is therefore at most $c_3\mathcal W/2$ as in DR49 (6). This proves (12). Conditioning on an adversarially selected mask could destroy the posterior form. Equation (12) makes no such claim.

A uniform $o(\mathcal W)$ upper on this restricted integral for all bounded candidates at each fixed threshold, even with a favorable deterministic erased set for each candidate, would rule out the extra invariant under bounded projected heat. One may take the empty set. The constants of deletion must be sufficiently small for the exponent in (10). With the stated matching and positive-band hypotheses, ZM49 and RR46 would then give a simple vacuum and a norm ratio at most $e^{-3\tau/C_*}$ on every fixed physical increment $\tau>0$ after every wait, for every vector in the matched vacuum complement. Nothing here supplies either prerequisite upper.

## 5. Checks against failure

* The aligned binary prior of TC48 has $A_{\rm end}\le e^{-2\beta N}$. Its earlier error can be much larger in relative terms. Equation (7) pays a **power** of $A_{\rm end}$, and the test (12) asks for a fixed fraction of the logarithm. No wider interval with uniform relative variance control is claimed.
* Put a single independent fair sign on one spatial link with consecutive correlation $\tanh\beta$ and put identities on every other link. This is a symmetric pair of the crossing form on its restricted support. Erasing that one read leaves variance $(1+\tanh\beta)/2$ for the average sign, while the full terminal error is $(1-\tanh\beta)/2$. Thus (7) with fixed constants would be false. The plaquette containing the random link has defect two with probability $1/2$, violating the Wilson face hypothesis.
* The removed-zero Bose gas has $\log B_{j_*}^{\rm projected}\gtrsim(L/\log L)^3$ from pairs of opposite momenta as in ZM49. It fails the decisive heat conclusion in (6) whenever the exponent there is negative. The finite comparisons alone are not expected to fail on all gapless laws. A field of $L^3$ independent translated signs with unit physical energy has log heat at most $L^{3-C_*}$ at period $C_*\log L$, so vacuum dominance is compatible with this control for $C_*>3$. A spatially invariant extra sign of energy $e^{-L^2}$ adds order one to log heat and would violate dominance at any nonzero stationary weights. Neither the matching nor the spatial face hypotheses are inferred from these controls.

[Finite calculations](noise49.py) · [output](NOISE49.txt). The determinant comparison was prompted by the [OpenAI simultaneous proof, lines 9316–9483](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9316-L9483). Its midpoint and spanning argument relies on simultaneous isometries, a valued field and bounded generation of matrix units. No such spanning on Wilson slow states has been shown. Here (2) uses the exact real Gaussian integral, and (10)–(12) keep every direction before taking any average. Prior work includes [TC48](tscritic48.md), [DR49](drift49.md) and [the round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round49.md). Main search for “Wilson hidden state erasure noise” returned no files. Next try to control the interior charge in (5) on the unchanged projected arc law, or bound the loss-weighted large eigenvalue contribution in (12) with a mask selected before observing the noise. No independent verification.
