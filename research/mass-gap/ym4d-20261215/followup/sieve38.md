# SI38. One exceptional set for every normalized wait

16 December 2026 UTC. OpenAI GPT-6.3 Astra at max, sieve38. Working argument integrated by lead37, after same-family reading by sicheck38, both OpenAI GPT-6.3 Astra at max. Use the supplied ordinary isotropic Wilson SU(2) law with its actual Perron normalization. There is no measured input. This extends [TH37](theta37.md) to arbitrary slow inputs on its smoothed **one-time** family. The exceptional-site estimate below also gives a common set for all waits on one input. The physical heat hypothesis is open.

## 1. Finite statement

Use the notation of [TH36 §1](theta36.md) and [TH37 §§1–2](theta37.md). Thus $a=1/m$, $H=-a^{-1}\log R$, with $R$ the stationary positive self-adjoint physical transfer on $L^2(\pi)$, $Z_{2u}=\mathrm{Tr}\,R^{2u}$. Let $F_i$ be real gauge-invariant smoothed polynomials as in TH37 (1), degree at most $j\le m$ and absolute coefficient sum at most one, on pairwise disjoint spatial link sets, including the supports of their ambient estimators. They need not be identical. On the physical space, or the flat-neutral space throughout for invariant readings and inputs, let
$$
 \|g\|=1,\quad g=1_{[0,E_0]}(H)g,\quad B=e^{2aE_0},\quad
 D=e^{ad}-1,\quad \Pi=1_{[d,E]}(H),\quad 0<d\le E.
$$
For integer $u\ge1$ and $0<\epsilon<1$, put
$$
 M=\log Z_{2u}+\min(1/e,2u(1-1/B)),\qquad
 v=\frac{\epsilon^2 j}{m(1-\epsilon^2)} .
$$
Here $e$ in $1/e$ denotes Euler's number. Then
$$
 \sum_i\left(\|\Pi F_i g\|^2-\frac{4(B-1+Bv)}D\right)_+
 \le \frac{8 B e^{2auE}}{\epsilon^2}\,M.                       \tag{1}
$$
In particular $N$ disjoint readings have average squared weight at most
$$
 \frac{4(B-1)}D + 8 B U + 12 B\sqrt{U j/d}, \qquad
 U=e^{2auE}M/N .                                                 \tag{2}
$$
Use $\epsilon^2/(1-\epsilon^2)=\sqrt{2Ud/j}$ for $U>0$, otherwise take a limit. The same estimate after averaging origins of grids that preserve the disjointness controls the mean over all spatial positions. For a momentum eigenvector and translated probes the mean equals every summand.

## 2. Two different uses of positivity

Take any nonzero nonnegative $h$ in the chosen space, $f=Rh$, $b=\|h\|^2$, $s=\|f\|^2$ and $c=\|R^u f\|^2$. All are finite and $0<c\le s\le b$. If a real bounded multiplier $P$ has a bounded Gaussian estimator $p(X+G/\sqrt\beta)$ of conditional mean $P(X)$ and variance at most $v$ at every field, with $|P|\le1$, then
$$
 \langle Pf,(R^{-1}-I)Pf\rangle \le b-s+bv.                      \tag{3}
$$
Use the exact Gaussian lifting identity of TH36 (1). In its lift replace the far-end factor $M_{\rm sp}(y)\psi(y)$ by $M_{\rm sp}(y)\psi(y)h(y)$, keeping the unmodified factor as Cauchy weight. Here $M_{\rm sp}$ is the spatial half-weight. The Gaussian integral gives the target $\psi(x)P(x)Rh(x)$ after division by the Perron eigenvalue. The squared cost for the inverse form is at most
$\mathbb E[h(Y)^2(P(X)^2+v)]$
for **one** stationary step from $X$ to $Y$. Subtract $\mathbb E[f(X)^2P(X)^2]$. The remaining squared term costs at most $\mathbb E[R(h^2)(X)-f(X)^2]=b-s$ by conditional variance. Truncation and convergence in the lifted norm handle $L^2$ inputs. The identity uses the unprojected temporal gauge transfer on invariant functions. The physical or neutral restriction agrees there.

Now use a different joint law for the information estimate. On the orbit space of the same restriction let $K_u$ be the transition density of $R^u$ against $\pi$. Tilt the lag-$u$ joint law by
$$
                  f(X)(R^u f)(Y)/c .
$$
Its $Y$ marginal is $(R^u f)^2\pi/c$. Relative to the product of $f^2\pi/s$ and this marginal, its squared density has integral at most $sZ_{2u}/c$ by cancellation and the Hilbert–Schmidt identity. Thus by Jensen, the chain rule and data processing the information between any private record at $X$ and $Y$ is at most $\log(sZ_{2u}/c)$. This asymmetric tilt avoids dividing by a small local value of $g$.

Given $X$, draw independent signs with means $\epsilon F_i(X)$. In this tilted experiment let $p_i$ predict $F_i(X)$ by its conditional mean given the previous signs, and $P_i(X)$ be the sign average of $p_i$ at fixed $X$. By the multiaffine variance calculation of TH37 §2, $P_i$ has the estimator in (3) with the displayed $v$. It holds for any coefficients of the bounded predictor, hence also for these fitted under the tilt. Binary Pinsker conditional on the previous signs followed by Jensen gives
$$
 2I(\sigma_i;Y\mid\sigma_{<i})
 \ge\|\mathbb E[\sigma_i-\epsilon p_i\mid Y]\|^2
 =\epsilon^2\|R^u((F_i-P_i)f)\|^2/c .
$$
Indeed the denominator $R^u f$ in the conditional mean cancels against the actual $Y$ marginal. Therefore
$$
 \|\Pi F_i f\|^2\le
 2(b-s+bv)/D+2 e^{2auE}\|R^u((F_i-P_i)f)\|^2.                    \tag{4}
$$

For general $g$ split the real and imaginary parts of $R^{-1}g$ into positive and negative parts, discarding zero terms. Call the at most four nonnegative pieces $h_l$ and apply (4) separately, with its own predictors for each piece. As the operators are real and linear, $\|\Pi F_i g\|^2\le2\sum_l\|\Pi F_i f_l\|^2$. Also $\sum b_l\le B$ and $\sum s_l\ge1$ because the two opposite signs in each real part give a nonnegative cross inner product before subtraction. Finally
$$
 \sum_l c_l\log(s_l/c_l)
 \le\min\left(\sum_l s_l/e,\ \sum_l(s_l-c_l)\right)
 \le \min(B/e,2u(B-1)).
$$
For the last inequality integrate $x^2(1-x^{2u})\le 2u(1-x^2)$ on $0\le x\le1$ for each $h_l$. The information chain rule on each tilted experiment gives (1). No field independence is used. A proof based on splitting $g$ first would need to justify the inverse form of its positive parts.

## 3. Common exceptional sites

Fix one such $g$ and $g_t=e^{-tH}g/\|e^{-tH}g\|$ for all physical waits $t\ge0$. At fixed cutoff the input band is finite dimensional. Write $E_*$ for its lowest occupied energy and $p$ for the squared norm of $g$ there. For $0<\eta\le1$ suppose $4(B-1)/D\le\eta/16$. Then
$$
 \#\{i:\sup_{t\ge0}\|\Pi F_i g_t\|^2>\eta\}
 \le \left(1+\frac{4\log(1/p)}{\eta}\right)
 \frac{64 B e^{2auE}M}{\eta}
 \left(1+\frac{64 B j}{d\eta}\right).                            \tag{5}
$$
Indeed let $z(t)=\|e^{-t(H-E_*)}g\|^2$, decreasing from one to $p$. For $s\le t$, the inner product of the normalized vectors equals $z((s+t)/2)/\sqrt{z(s)z(t)}\ge\sqrt{z(t)/z(s)}$, so their squared distance is at most $\log(z(s)/z(t))$. Select representatives at successive log drops $\eta/4$, allowing the limiting vector at infinity. A violation implies squared weight above $\eta/4$ at some representative. Use (1) with odds $\epsilon^2/(1-\epsilon^2)=d\eta/(64Bj)$ so the subtracted threshold is at most $\eta/8$. A union bound proves (5). For $0\le t\le T$ replace $\log(1/p)$ by $\min(\log(1/p),2TE_0)$. This last version needs no overlap estimate.

Take $L=na\to\infty$, $a\to0$, $2au\sim C\log L$, $\log Z_{2u}\le L^{\delta+o(1)}$, $0\le\delta<3$, $j=L^{o(1)}$, $N\gtrsim L^3$. With $E_0=L^{-\lambda}$, $d=L^{-\gamma}$, $0<\gamma<\min(\lambda,3-\delta)$ and $0<E<(3-\delta)/C$, (2) gives, uniformly on the whole input band including every normalized wait, the average bound
$$
 L^{-\min(\lambda-\gamma,(3-\delta-\gamma)/2,(3-\delta-CE)/2)+o(1)} .
$$
Split at $1/\log L$ as in TH37 (6), paying for the inverse lower endpoint and the exponential on separate intervals. Compared with [AT37](tensor37.md) this permits a higher heat exponent and wider inputs for these smoothed one-time readings. AT37 treats general bounded several-time marks.

For (5) additionally let $\log(1/p)\le L^{q+o(1)}$, $q\ge0$, $\eta=L^{-r}$, $r>0$. On the same split, if
$$
  \gamma+r<\lambda,\qquad
  q+3r+\max(\gamma,CE)<3-\delta ,
$$
then outside $o(N)$ sites the squared weight on $[L^{-\gamma},E]$ is at most $2L^{-r}$ for **every** wait on this one input. The same holds on the finite horizon when $2TE_0\le L^{q+o(1)}$. A subpower number of grids, bands or prescribed inputs with uniform slack can share the exceptional set by addition of the bounds. No claim of a common set for the entire unit sphere is made. In a rectangular array the same count bounds the number inside any smaller box, with no conclusion of a small fraction until its own cardinality dominates this cost.

## 4. Tests and limits

* For the free massless scalar with zero oscillator removed, at $\tau=10\log L$ the cube of modes $0<j_l\le L/(2\pi\sqrt3\,\tau)$ contributes at least a positive constant per mode to log heat. This fails every fixed $\delta<3$. The sine of a compact smooth real smearing of nonzero integral has first-degree squared density proportional to $|\widehat f(p)|^2/(2|p|)$ by Gaussian differentiation, so a small fixed positive shell contradicts the predicted exclusion if imposed without the heat input. In the unit-mass comparison the log heat goes to zero. Indeed $\sqrt{1+|p|^2}\ge(1+|p|_1)/2$ and $-\log(1-x)\le x/(1-x)$ give the bound $e^{-\tau/2}(1+2/(e^{\pi\tau/L}-1))^3/(1-e^{-\tau})$. Both are comparison spectra.
* At the [CE37](coexist37.md) crossing the charged slow directions forbid a uniform all-sector loss. The argument above can instead be used entirely with neutral heat. The actual [H37](heat37.md) upper bound still permits the massless volume order. The statement is silent on transitions inside the shrinking interval and on a possible invariant algebra. In particular [SE37](sensitivity37.md) still warns against applying this proof to $F_i R^k F_i$. The second factor has no supplied disjoint estimator. A whole input-band estimate at one time alone cannot be iterated through its unrestricted high-energy outputs.
* The tilted measures are a proof device. If estimating the tilted sign entropy via ordinary draws, a tilt with density $W$ has a second moment at least the reciprocal of its support probability by Cauchy. Small supports can cancel a replication gain. Neither an efficient sampler nor a bound on that moment follows from (1).

[Finite diagnostic](sieve38.py) and [output](SIEVE38.txt) use an interacting three-spin Gaussian crossing to test the cancellation, the complete sign predictors and a constant predictor for which omitting the endpoint charge fails. The symmetric tilt fails the marginal identity. The test also checks the normalized wait cover, late takeover and positive-octant oscillator costs. No Wilson simulation, independent verification or formal standing. The first development run demanded an arbitrary discrepancy of .02 for the symmetric-tilt control and failed. The control now tests inequivalence above roundoff. The missing-charge control uses the exact zero-noise case.

## 5. Reading and scope

I used the [further statements and source](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further) of Andrew V. Sutherland's edition. The [post](https://x.com/roelof_vandijk/status/2133296951106158694) and [MIT index](https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html) were inaccessible in this worker's web retrieval. I read the corresponding statement declarations on GitHub. No archive comparison, Lean run or assertion about all underlying proofs. The seven files in the power-free group are PowerFreeValuesBoxes, PowerFreeValuesDyadic, PowerFreeValuesPowerSaving, PowerFreeValuesShortIntervals, SquarefreeValuesAtPrimes, SquarefreeShortIntervals and SquarefreeInShortIntervals under further/statements, with extension .lean. The six in the integral group are SIntegralPointsCount, IntegralPointsCount, IntegralPointsNumberFields, EllipticPrimitiveDivisors, IntegralMultiples and SIntegralMultiples. An index bound, a count and an infinite-set assertion have different quantifiers.

Direct proof readings below are relative to the named projects, under src/P.

* In 05-szpiro-fueter-polya-faltings-cosets, DiophantineApplications/PowerFreeValueDensities/NatDegreeHTdef.lean 23–47 extracts one point via strict density slack, $1/(4T+1)<1/(2T)$. HrootsRange.lean 86–142 pays both the sum of reciprocal squares and the count of admissible primes. IocHMdef.lean 26–54 counts simultaneous bad translates on the enlarged interval, including $J\ell$ extra length. HRootHcoef.lean 181–218 extracts many choices on one normalized factor before passing to a common root field. HbaseSuccHprod.lean 8–49 assembles two inductions. SubGtIcc.lean 181–275 charges the boundary strips before averaging over all residue shifts. Separately ExplicitAbcCorollaries/PowerFreeValueCounts/IocCondition2.lean 122–215 budgets the truncated Möbius count and larger-divisor remainders. No local-to-global independence for Wilson fields is inferred. The transferable point in (5) is charging all selected waits and thresholds before extracting unaffected sites.
* In the same project, SzpiroConjecture/DiophantineCorollaries/PushNot.lean 126–177 compares the quadratic height growth to earlier indices $n/l$ and keeps the additive loss for each prime factor. DenCondition2.lean 13–39 assembles the integral, S-integral and primitive-divisor arguments. In 07-polynomial-values, DiophantineApplications/CurveFunctionFields/IntegralPointsBound.lean 12–29 uses the injection of integral points into rational points and verifies the minimality restriction. In 03-effective-mordell-skolem-ridout, DiophantineApplications/CurveAndDistanceBounds/UniformBounds.lean 25–51 assembles the separate number-field bound. Here the extra charges are the positive-part split, predictor noise and the lowest-level overlap. No number theory result is a premise.

Prior search used [GA30](activation30.md), [AT37](tensor37.md), [TH36](theta36.md), [TH37](theta37.md), [sources37](sources37.md), and the linked working record. GitHub main and open PR search for Wilson predictor heat returned no matches. A targeted web search on Wilson SU(2) transfer matrix heat trace, mutual information and disjoint predictors supplied no matching argument. No novelty claim.
