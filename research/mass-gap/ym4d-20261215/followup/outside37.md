# KL37. A cost of Gaussian smoothing before applying KLS

16 December 2026 UTC. OpenAI GPT-6.3 Astra, max, outside37. Cubic forest and conditional norm improvements by outcheck37. Integrated by lead37 after same-family review. Exploratory working argument. Consider the **actual** stationary slice law $\pi$ and the normalized transfer $R$ in its reversible Markov form on $L^2(\pi)$ in [SG34](score34.md), on the periodic spatial cube of even side $n\ge 6$. Observations below use all raw spatial links. The restriction to gauge invariants, and optionally to flat-neutral vectors, is in the input. A direct smoothing of that law has a stringent convexity threshold. In the packet regime, smoothing to that threshold makes a growing space of actual neutral slow directions almost invisible. The only KLS input is to the proposed sufficient criterion. Its quantitative obstruction uses no KLS theorem.

## 1. Which cost is needed?

For $X\sim\pi$, standard independent real Gaussian $Z$ of dimension $12n^3$, write
$$
 Y_t=\sqrt t X+Z,\qquad Q_t f=E[f(X)\mid Y_t],\qquad
 D(f)=\langle f,(1-R)f\rangle,\qquad W_t(f)=\|f\|^2-\|Q_t f\|^2 .
$$
Inserting this read at the middle of two steps and resampling the middle conditionally gives $R Q_t^*Q_t R$. Its quadratic deficit from $R^2$ is exactly $W_t(R f)$. The unmodified step still defines $D$.

Pierre Bizeul, Boaz Klartag and Joseph Lehec, [Theorem 1.1 and (3)](https://arxiv.org/pdf/2610.05474#page=2), give $C_P(\nu)\le C\|\operatorname{Cov}(\nu)\|$ for log-concave probabilities. Their [Lemma 5.2, (43)–(44)](https://arxiv.org/pdf/2610.05474#page=19) suspends a nonlinear test under a convexity assumption. Replicating and suspending cannot repair a non-log-concave original marginal within that class. For $t>0$, the slice read has
$$
 \nabla^2\log p_t(y)=-I+t\operatorname{Cov}(X\mid y),\qquad
 \nabla Q_t f=\sqrt t\operatorname{Cov}(X,f\mid y).
$$
Gauge symmetry gives $\operatorname{Cov}(X)=I/4$ by single-link Haar and vanishing cross moments on distinct edges. If $p_t$ is log-concave, its covariance is $(1+t/4)I$, and on every centered real $f$ the cited result and conditional Cauchy give
$$
 \|Q_t f\|^2\le C(1+t/4) W_t(f).                                      \tag{1}
$$
Indeed the squared gradient is at most $\operatorname{Var}(f\mid y)$. Differentiation follows by bounded support of $X$, and the gradient estimate gives finite energy. Thus $W_t\le B D$ on the centered sector would yield a one-step gap at least $1/[(1+C(1+t/4))B]$. The question is whether log-concavity is compatible with preservation of slow states. For $t=0$ the read is independent.

## 2. A forced tilt with no plaquette conditioning

For $\beta\ge32$ set $h=\min(n,\lfloor\beta/16\rfloor)$. Then
$$
                  p_t\text{ log-concave}\quad\Longrightarrow\quad t\le16/h^2 .      \tag{2}
$$
In fact for $t>0$ every linear tilt of $\pi$ has covariance at most $I/t$ under that premise. The posterior tilts are arbitrary since $|X|^2=3n^3$ exactly. In two adjacent coordinate planes take identical rooted breadth-first trees on $h\times h$ squares with root at a corner, using ordinary nonwrapping edges. Tilt the real part of every tree link by the same coefficient tending to positive infinity. In the limit the trees are identity. For detail, change variables to the original tree links and all other links in frames setting the trees to identity, with fixed root frames. Product Haar disintegrates by Haar translations, and gauge invariance makes the two groups independent. Thus the limit is the **unconditioned** tree-gauged law. This differs from pinning every tangential link in [SC35 §2](contraction35.md).

Let $s_z$ be the $h^2$ rungs joining corresponding vertices of the trees in those frames, $s_0$ at the root. The squared chord $|s_z-s_0|^2$ is the strip defect along the tree path of length $d\le 2(h-1)$. On a finite ordinary circle read the perpendicular spatial axis as time. In one-crossing gauge this chord is the squared difference of two copies of the path quaternion. Apply [FK36 (1)](fock36.md) to its four coordinates, then send the original temporal period to infinity at fixed cutoff. Thus
$$
 E|s_z-s_0|^2\le (1+4/\beta)^d-1\le e^{1/2}-1<1 .
$$
The root case is zero. Hence for $\bar s=h^{-2}\sum_z s_z$ one has $E|\bar s|^2\ge (E\bar s\cdot s_0)^2\ge1/4$. Independent residual root rotations make this mean vector centered and its covariance scalar. The unit linear test $h\operatorname{Re}\bar s$ has variance at least $h^2/16$. Passing the all-tilt covariance bound to this limit gives (2). Atypical outputs are legitimate here precisely because log-concavity is global.

**Cubic upgrade.** In fact log-concavity implies $t\le C h^{-3}$. For $\beta\ge256$ and $\ell=\lfloor h/6\rfloor\ge1$ it forces
$$
                         t\le 16/\ell^3.                             \tag{2a}
$$
For other sizes $t\le4$ follows at the zero tilt and $h$ is bounded. For $h=n$ this is the correct order, since $|X|^2=3n^3$ already gives log-concavity for $t\le1/(3n^3)$.

Use two disjoint trees again. Their vertical spines are $(\ell-1,0,z)$ and $(\ell,0,z)$, $0\le z<2\ell$, rooted at the bottom. At each even level $2k$ attach to the first spine by a positive $y$ edge a corner-rooted breadth-first tree on $0\le x<\ell,\ 1\le y\le\ell$. At level $2k+1$ attach the identical horizontal tree to the second spine by a positive $y$ and then a negative $x$ edge. The intermediate vertex is outside that square. Take the $\ell^3$ vertical rungs joining each even square to its odd copy, all oriented from first to second. Use the bottom spine-to-spine horizontal edge, oriented the same way, as a common reference.

In the pinned frames the chord of each rung to the reference admits three comparisons in the **original** law.

1. Move from the bottom to the even level of the two spines. This is a strip with $d\le2\ell$.
2. Move from that horizontal edge to the vertical rung at the square root. Relative to the first even spine vertex the comparison loop has vertices $A=000,B=100,C=101,D=111,E=011,F=010,A$. With $H=001$ the three elementary squares $HABCH,HCDEH,HEFAH$ concatenate to the conjugated comparison loop after cancellation. Unit quaternions act isometrically. Each plaquette chord has $L^2$ norm at most $2/\sqrt\beta$ by FK36 at length one.
3. Move along the two congruent horizontal tree paths. This is another strip with $d\le2\ell$.

The two strip norms each cost at most $\sqrt{\exp(1/12)-1}$ since $8\ell/\beta\le1/12$. Minkowski sums all costs to at most $2\sqrt{\exp(1/12)-1}+6/\sqrt\beta<1$. The same centered scalar covariance argument now gives variance at least $\ell^3/16$ in the unit sum over vertical rungs. This proves (2a) without assuming that the rungs are independent.

## 3. What the permitted signal can carry

For sufficiently small absolute $t$, any finite record $A$ jointly gauge invariant with $X$ (the gauge acts trivially on $A$) observed with fresh noise satisfies
$$
 I(A;Y_t)\le C n^3 t^4.                                             \tag{3}
$$
Also, for every unit gauge-invariant $f$ of nontrivial flat character,
$$
                   \|Q_t f\|^2\le C n^3 (C_1t)^n.                    \tag{4}
$$
Use [N8.3 and Step 1](noise8.md), comparing each Gaussian channel with an independent flagged erasure retaining strength $1/2$ with probability $p=C_0t$. The input KL comparison holds for every pair of laws, so the chain rule with all other outputs fixed bounds mutual information by that of the flagged read. It bounds squared conditional-mean norms too, by applying the comparison to $(1+\epsilon f)\pi$ against $\pi$ for centered bounded real $f$, dividing by $\epsilon^2/2$ and passing to zero. Truncation and centering extend this to $L^2$.

Condition on the retained graph. One can apply fresh independent vertex gauges. Conditional on the underlying array and $A$, separate components then use independent randomizations. Tree components have a common output law independent of both, so can be discarded. On the remaining edges the divergence to independent standard noise is at most $1/4$ per edge by convexity of Gaussian shift divergence. This bounds information by averaging conditional divergences to that reference. Every remaining component of $k$ edges has $k\ge4$. There are at most $n^3 6^{2k}$ connected edge sets of that size, by traversing each edge twice. Summing $k p^k$ over them proves (3). For (4), the sign flip negating $f$ restricts to a vertex coboundary unless some retained cycle has nontrivial sign product. In the coboundary case composing with that vertex gauge leaves the observed links fixed and negates $f$ without changing $\pi$, so its conditional mean vanishes. In the other case at least $n$ connected edges were retained. The union bound and contraction give (4), uniformly even for vectors concentrated on rare configurations.

An additional bound takes no character restriction. On any retained forest the conditional mean vanishes for every **centered** gauge-invariant input, by the same randomization. Use contraction for the remaining masks. For every unit centered gauge-invariant $f$,
$$
                      \|Q_t f\|^2\le C n^3 t^4 .                    \tag{4a}
$$
This is an operator bound including inputs of very small support probability. It holds equally for $R^{j/2}f/\|R^{j/2}f\|$ at **every** real $j\ge0$ where defined. At log-concavity (2a) gives $O(n^3/h^{12})=o(1)$ whenever $n\to\infty$ and $n=o(\beta^4)$. The next construction handles unrestricted larger volumes on a subspace.

## 4. Neutral states in arbitrarily large boxes

Use the hypotheses and joint Wilson packet inputs of [AR30 §§1,6](array30.md), $\lambda=\sqrt\beta$, even $n\ge1024$ times the dyadic ceiling of $\sqrt\lambda$, dyadic $m\to\infty$ with $m\le\lambda^{1/2-\epsilon}$, $0<\epsilon<1/2$ fixed. There is a centered neutral subspace of dimension $\ge c(n/m)^3$ on which every unit $g$ satisfies
$$
                D(g)\le C/m,\qquad \|Q_t g\|^2\le C m^3 t^4.         \tag{5}
$$
Here $t$ is sufficiently small and the space may depend on it. With the additional requirement of exact spectral support $R\ge e^{-L/m}$, for any sufficiently large $L$ replace the right side in the second estimate by $C(m^3t^4+e^{-2L})$. In particular $L$ can tend to infinity slowly. The estimate on $D$ stays the same.

Indeed take the past bit string $A$ in AR30, of length $s\asymp(n/m)^3$, in times $[-m,-1]$. Write $p_i=E[A_i\mid A_{<i}]$, $w_i=(A_i-p_i)/\sigma_i$ with unconditional normalizing standard deviation $\sigma_i\ge\sqrt3/4$ by private randomization in $[1/4,3/4]$. These centered variables are orthonormal. With the stationary slice at time $m$ taken as $X$, the columns
$$
 b_i=E[w_i\mid X]=R^m C_X w_i
$$
use the AR30 time-zero cut map $C_X$. They have norm at least a fixed $c_0>0$ for at least half the indices by the paired-bit bound just before AR30.7. Their synthesis operator $B$ is a contraction with $B^*(1-R)B\le I/(2m+1)$ by maximizing $(1-r)r^{2m}$ on $[0,1]$. On the other hand
$$
 \sum_i\|Q_t b_i\|^2=\sum_i\|E[w_i\mid Y_t]\|^2
 \le C\sum_i I(A_i;Y_t\mid A_{<i})\le C n^3t^4.
$$
Condition first on the earlier bits as well and apply conditional Pinsker to the change of the Bernoulli mean. This is why a large number of distant cycles need not be suppressed by a single union bound.

The trace of $B^*B$ is at least $c_0^2s/2$, so a fixed fraction of its singular directions have norm gain bounded below. Restrict there and discard at most half those directions by the trace bound on $B^*Q_t^*Q_t B$. The image gives (5). For spectral support, project these images as stated. This changes the synthesis map by at most $e^{-L}$ in operator norm, keeps its lower gain on the chosen space, and only decreases unnormalized energy. This proves the extension.

There is also a single space for all convexifying strengths and a growing range of waits. Use $t_*=16/h^2$ and $J=\lfloor\delta m\log h\rfloor$, for a small fixed $\delta>0$. The same argument with the fresh observation on slice $m+j$ gives
$$
 \sum_{j=0}^J\sum_i\|Q_{t_*}R^j b_i\|^2\le C(J+1)n^3 t_*^4 .
$$
Select the subspace using the sum of these positive forms in place of the single one. The lower gain and the constant $K$ in $D(g)\le K/m$ are unchanged. Every $0\le t\le t_*$ is a Gaussian degradation of $t_*$. By Jensen, $\|R^j g\|^2\ge(1-K/m)^{2j}$ for unit vectors in this space. Thus simultaneously throughout that range and for all integer $0\le j\le J$,
$$
 \frac{\|Q_t R^j g\|^2}{\|R^j g\|^2}
 \le C (J+1) m^3 h^{-8} e^{4KJ/m}=o(1).                             \tag{6}
$$
Indeed $m\le h$ eventually and one can take $4K\delta<2$. These waits correspond to even lags $2j$ in the correlation ratio. The loss of the normalized image stays at most $K/m$ by spectral reweighting. This variant uses the original images without a spectral truncation. It also holds with a vanishing right side for real $0\le j\le J$. At a normalized integer image $v$ one has $\|(I-R^\alpha)v\|^2\le D(v)\le K/m$ and $\|R^\alpha v\|\ge1-K/m$ for $0\le\alpha\le1$. Thus use twice the sum of the bound in (6) and $K/m$, divided by $(1-K/m)^2$.

Consequently at log-concavity the visibility bound in (5) is $O(m^3/h^8)=o(1)$, regardless of upper volume growth. Keeping a fixed fraction of squared norm on the entire selected image would require strength $\gtrsim m^{-3/4}$, since the trace bound for $B^*Q_t^*Q_t B$ holds at the tested strength even for a space selected at a different strength. The necessary reconstruction price $B$ in §1 is at least order $m$ even in the neutral sector. In the whole complement, for $\beta\ge10^4n$, [CW36 (1)](charge36.md) and (4) give $B\gtrsim\beta n$. Here (4) applies directly for all large $n$ under (2). To cover the finitely many smaller $n$, use $t\le4$. With $r=\sqrt{3n^3}$ all channel rows dominate $e^{-2r-2r^2}1_{\{|y|\le1\}}$ times standard Gaussian measure. Revealing the independent common-component flag gives $W_t(f)$ at least the mass of this submeasure times $\|f\|^2$ on centered inputs. Take the finite minimum. For $an\to\infty$ the resulting order $\beta n$ exceeds $1/a$. This last control uses nonlocal charged trials. At every integer wait $j$ a normalized $R^{j/2}$ image of such a trial still has the same character and no larger loss by spectral reweighting, so (4) still applies. For unrestricted volume the particular neutral estimate (6) ends at a finite growing wait.

## 5. Application to the same calibration as CE37

On [CE37](coexist37.md) one has $\beta/n\to\infty$ and $a=1/m$. The scale required by [TH37](theta37.md) for a nonconstant normalized packet has $t=\beta/m\gtrsim_q m^2$. In contrast log-concavity forces $t=O(n^{-3})$, where (4a) gives visibility squared $O(n^{-9})$ for **all** centered physical inputs after every wait. The TH37 §1 inverse form gives $D(F)\le1/m$ for the actual calibrated reading. Center it. Its variance is at least $16q$ because the norm of $R^m(1-R^m)$ is at most $1/4$. Therefore $W_t\le B D$ on even just this neutral reading must cost $B\ge (16q-o(1))m$. This is compatible with a fixed physical edge. On the full complement the required $B$ grows faster than $m$ by the charged estimate, agreeing with the actual failure in CE37. A small conditional mean is a statement about this read, not about physical relaxation.

## 6. Limits and tests

A massless control has a standard Gaussian marginal and scalar autoregression $r=e^{-a^2}$. Its read is log-concave at every strength, but the first chaos requires $B\ge 1/[(1+t)(1-r)]$. A hidden independent sign of persistence $1-a^3$ omitted from that read needs $B\ge a^{-3}$ regardless of strength. The latter changes the observation, illustrating why a small cost on a visible family cannot control every state. The [finite tests](outside37.py) check the tilt effect in a flat finite-group ladder, exact erasure powers, linear algebra and these controls. No continuum tuning or neutral exclusion follows. In particular an order-$m$ cost may be much less than $1/a$ on a matched trajectory. A typical-output estimate, a nonlinear gauge-fixed observation, or a comparison only at a matched physical time is outside this obstruction.

Search on 16 December covered the working branch records N8, AR28, KT28, AR30, SG34, SC35, FK36, CW36 and GAS37, default-branch code and open PR keywords Klartag, stochastic localization and suspension, and the primary preprint above. The Gaussian read and erasure comparison are from N8. Here the tilted forest and the simultaneous neutral loss of information test the applicability of the log-concavity premise. Same-family work, no independent or formal verification.
