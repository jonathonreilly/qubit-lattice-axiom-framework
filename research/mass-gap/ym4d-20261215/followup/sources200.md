# 200. One thermal comparison after conditioning on energy intervals

26 December 2026 UTC. [Prior evidence and recovery](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round200.md). Working mathematics on supplied isotropic pure four-dimensional Wilson SU(2), action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$ and probability Haar. Both spatial halves, time links integrated and each transfer divided by its actual Perron value. No framework or empirical inputs. The mass gap remains open.

## 1. Signed transitions without exact degeneracy

Use [GT200](outside200.md) and [TA200](thermal200.md) at their actual thermal calibration, including $t=\alpha T$, $r=e^{-t}$, $0<e<E<\alpha$, and $n$ translates. Use one partition of the energy spectrum into intervals $I$ of width at most $\Delta$. Ignore empty intervals. For an operator $X$ write $X_I$ for its mean on the interval **weighted with the hotter Gibbs state** $\rho_T$. With $P_d$ the energy projection define
$$
 a_{IJ}=\frac{\sum_i\sum_{d\in I,f\in J}e^{-Td}
                    \|P_fB_iP_d\|_{HS}^2}
                  {\sum_{d\in I} e^{-Td}\operatorname{rank}P_d},
 \quad (Qv)_I=\sum_J a_{IJ}(v_J-v_I),
 \quad y_I=W_I .
$$
Use $W$ of GT200 with the original exact energy differences. These are bounded quantities at fixed cutoff and volume. In particular $\sum_J a_{IJ}\le\sum_i\|B_i\|^2$. Let $\mu$ be the **colder** interval distribution from $\rho_\tau$. For every $\lambda>0$,
$$
 \boxed{\quad J_{\rm heat}=D(\rho_\tau\Vert\rho_T)
       \ \ge\ \lambda\,\mu (1-\lambda r Q)^{-1}y .\quad}             \tag{1}
$$
The letter $J$ as an interval index is unrelated to $J_{\rm heat}$. Put $v=(1-\lambda r Q)^{-1}y$, $V=\sum_I v_I P_I$ with $P_I=\sum_{d\in I}P_d$. The inverse is positive and fixes constants. Indeed choose $c>0$ above the total rate bound and expand it in powers of $1+Q/c$, a stochastic matrix, with probabilities $(1-z)z^k$, $z=\lambda r c/(1+\lambda r c)$. This also describes exactly which repetitions are being charged. There are $\lambda r c$ proposed steps in mean, with the row updated each time. They are not independent thermal systems.

Tilt by $TH-\lambda V$ at this same $\lambda$. Conditional weights within every interval remain those of $\rho_T$. Thus GT200's tangent gives
$$
 E_{\gamma_\lambda} y\le-\lambda r E_{\gamma_\lambda}Qv,
 \qquad E_{\gamma_\lambda}v\le0 .
$$
The second inequality follows from $y=v-\lambda r Qv$. Holding this $v$ fixed, the derivative of the convex log partition at $\lambda$ is nonpositive. Its increase from zero is therefore nonpositive. Relative entropy as in GT200 (1) proves (1). This avoids a supremum over unused levels. The new burden is to keep the **signed** mean positive along this particular random number of transitions.

A more explicit bound follows with $M=\sup_I(-Qy)_I^+$, $h=(\tau-T)\Delta$. The inverse gives $v\ge y-\lambda r M$. In each interval the cold conditional density relative to the hot one lies between $e^{-h}$ and $e^h$. Apply the two bounds separately to the nonnegative upward and downward diagonal contributions of $W$. The first is nonnegative since $\alpha>E$. Exchanging the two energy indices in the second as in GT200 gives
$$
 \mu y\ge n r w\{e^{-h}[1+(\alpha-E)T]-e^{h+t-\tau e}\},
 \qquad J_{\rm heat}\ge \lambda\mu y-\lambda^2rM .                  \tag{2}
$$
A uniform bin average in (1) need not preserve the tilt identity. Equally, using $\rho_\tau$ for the conditional averaging would preserve the cold expectation but lose that identity.

Use $T/\log L\to C>0$, $\tau/T\to b>1$, $m,L\to\infty$, $n=L^{3+o(1)}$ and $J_{\rm heat}\le L^{\delta+o(1)}$, $0\le\delta<3$. Even **fixed** $\Delta>0$ is allowed if
$$
 M\le n L^{\kappa+o(1)},\qquad
 \alpha+2(b-1)\Delta<be,\qquad
 C[\alpha+2(b-1)\Delta]+\kappa<3-\delta,\qquad \kappa\ge0.         \tag{3}
$$
Take $\lambda=e^{-h}/(1+M/n)$. A fixed positive lower on $w$ along any subsequence would give $J_{\rm heat}\gtrsim nrT e^{-2h}/(1+M/n)$ there, impossible. In particular when $\kappa=0$ the width can be chosen after fixing a sufficiently narrow filter about any point of $(0,(3-\delta)/C)$. With the same total thermal spectral match as TA200 this excludes that open band. Vacuum simplicity remains separate. Once simple, the resulting factor at increment $u>0$ is $\exp(-(3-\delta)u/C)$ on the entire vacuum complement after every wait. Tiny fixed overlaps are included. No convergence of a probe at a moving time is required. On the power calibration the actual one-sided heat already fails by TA200 (5) on its chart inputs.

### A sensitivity check on the averaging

Perturb the $N=n+1$ independent bits of GT200 §3 to energies $\mu_0+\eta_j$ per occupied site, $0\le\eta_j\le\Delta/N$, $\Delta<\mu_0/3$, with all subset sums distinct within each occupancy count. For example take $\eta_j=(\Delta/N)2^{-j}$ for $1\le j\le N$. Use a filter equal to one near $2\mu_0$, excluding zero and negative differences, so eventually just a shared site and a fresh site are raised together. Choose $\alpha>2\mu_0$ above the filter. In the **exact** spectrum a state with the shared site empty and half the other sites occupied has nonnegative $W$ there, order $n$ possible upward moves and $W\le-c n$ at every destination, because of the reverse moves through all the already occupied sites. Thus the exact-level supremum costs order $n^2$ even though the perturbations vanish.

Group instead by occupancy $k$ in intervals $[k\mu_0,k\mu_0+\Delta]$. Write $p_k$ for the conditional probability the shared site is occupied in the hot law. At $T=O(\log n)$,
$$
 y_k=(1-p_k)(N-k-1)r(1+t-2\mu_0 T)-p_k(k-1)+O(r T\Delta).
$$
The error uses the exact transition costs $T(\eta_i+\eta_j)$. The inclusion probabilities of the $N$ sites have successive increments between zero and $e^{T\Delta/N}/N$. Indeed, with weights $w_j=e^{-T\eta_j}$ and elementary symmetric sums $s_k$, the increment for $i$ is
$$
 w_i\,[s_k(-i)^2-s_{k-1}(-i)s_{k+1}(-i)]/(s_k s_{k+1}).
$$
Use zero outside the range. The bracket is a quadratic in $w_j$ for $j\ne i$ with nonnegative coefficients. With $a_l$ the sums omitting both sites these are $a_k^2-a_{k-1}a_{k+1}$, $a_ka_{k-1}-a_{k-2}a_{k+1}$ and $a_{k-1}^2-a_{k-2}a_k$. Their signs follow from log concavity, itself proved inductively by this same expansion when adjoining each positive weight, starting from the empty list. Interchanging $i,j$ thus compares increments within the ratio of the two weights or its inverse. Their sum is one. It follows that $|y_k-y_{k+2}|=O(1)$ and $M=O(n)$ for the intervals. This separates (3) from the exact-level supremum under arbitrarily small splitting. It does not give the required heat saving on that example. Repeated readings of a **single** shared raising transition with gap larger than $\Delta$ still have quadratic cost. [Finite controls](sources200.py) check the weighted identity, wrong averaging, repetition and these two orders of cost.

## 2. Evidence, decisions and outstanding tests

* [TA200](thermal200.md) 749b187987 and [GT200](outside200.md) 8063760e1c remove the affine part of log heat, then the sequential disturbance hypothesis. The argument above removes any need for exact multiplicities. First test the signed expectation in (1) at an interacting tuning using intervals chosen before the tilt. Its lower bound requires that the activated weight survives order $\lambda rn$ proposed transitions. A large positive rate of loss in the reached levels, even on one shared bit, defeats the simple estimate (2). The other necessary estimate for this route is the upper on the actual one-sided energy variance integral in TA200. An interacting upper is open. A cold spectral signal in a pure Perron state alone need not occur in this thermal mixture.
* [CR200](critic200.md) 597d15cf33 and [CB200](compact200.md) 5d084e3d53 avoid the separate exterior biases of [round 199](sources199.md) under either a vanishing two-size pressure cost or a strict compact margin in the two upper limits of CB200. The latter proof shortens time first and uses concentration inside each block. Continue the ordinary conditional test with the extra bridge rows and a single selected law. The strict compact test fails for two static labels at equality. Do not relax it on grounds of ordinary centered difference data.
* [MT200](match200.md) d0389a2663 treats the volume-first reflection laws. Even fully axis-even probes with zero average under signed coordinate permutations lose the fixed physical band at shrinking widths. Retain the scalar. At fixed microscopic support the estimate for arbitrary bounded selectors in (7) is still short of deciding the squared $M^{-3}$ threshold. Positive-mass and massless Gaussian controls allow a surviving scalar even with local convergence to white noise. Check the invariant term before transporting any conclusion from a phase to a mixture. The simple vacuum on the indicated ergodic completion was already in MA63. No identification of this law with the thermal sequence has been obtained.

## 3. Primary steps and transfer costs

Reused the [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) records. The two sources address distinct projects.

* In the [OpenAI preprints](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints), Euclidean build/intro.tex 12–118 adds costs for independent products but exhibits the failure of averaging log cut ranks on direct sums. Arithmetic build/main.tex 432–520 finds a surviving minor after a Frobenius error, then needs divisibility to convert its size to a rank bound. Lines 2013–2064 price the locations of corrections. Adelic build/main.tex 368–459 distinguishes scalar-sensitive local prices from the geometric value, with a weighted height comparison. Simultaneous build/main.tex 683–780 takes compatible laws over a common exhaustion before restriction. Dedekind build/main.tex 124–159, 444–512, 2170–2220 and 5813–5876 motivate multiplicity, count which digit is still free after disclosure, group legs at one position and charge the choice of a rare subset before extracting the signal from the dummy pressure. In (1) we average the signed cost with the unique conditional weights of the chosen reference tilt, then retain the transitions of that same conditional law. The control fails the identity with cold weights. No number-field height, divisible error or modular spectral flat is given by the normalized real Wilson kernels.
* Separately, [Levent Alpöge's original outline](https://alpo.ge/remark.pdf), pp. 1 and 4, items 8–10, 12 and 14–16, links multiplicity to iterated theta lifts at square-root depth, with individual norms, level, divisibility and a Bessel period common to the Hecke characters before averaging. In the [November mirror](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SeeSawPeriodsLinearRelationsDoubleStep.lean#L41-L148) the linear combination of quotient integrals retains both measures. The cancellation in invsupp uses reciprocal nonzero scalars on the linked factors, with an additional support hypothesis. No arithmetic multiplicity transfers to the thermal sequence. Here all transitions use a common partition, period and tilt. The missing quantity is the remaining signed weight after repetition, which the shared-site examples test directly.
* For the December Alpöge–Anonymous–Claude work consulted the [distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [verification report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). Used the [unofficial December mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P) for the Lean files, up to line 145 in each. M40988 and M29208 define the integrated quartic and normalized shares. M71675 w354439 imposes approximation and prime constraints. M56340 w621260 uses it with four further inputs at a square scale. M62381 w525077 uses a strict margin below one half to absorb powers of the log after rounding. M98999 w979540 bounds each share by one before treating the displacement and omitted tail. Our bin comparison charges the displacement twice in (3) before testing the strict exponent. No archive comparison, Lean replay or number-theoretic theorem as a physical input.
* [Ashwin Nayak, Claim 4.3, p. 5](https://arxiv.org/pdf/quant-ph/9904093#page=5) uses equiprobable symbols, one measurement and invariance under unitary conjugation. TA200 works with rare symbols, a mixed initial state and the actual energy increment. GT200 uses the scalar tangent behind the energy–entropy balance, with source and hypotheses there. The separate concentration and reflection comparisons are documented in CR200 and MT200. For independent thermal systems the normalization multiplies and the relative entropies add. An interval observation of their combined energy does not make the conditional systems independent. No efficient sampler of the resolved Wilson transitions is claimed.

**Verification.** Ran the six same-stem Python 3 diagnostics with warnings treated as errors. In the initial GT200 shared-site test an arbitrary lower threshold of 0.08 failed. The exact finite recurrence gives about 0.070094 and agrees with the separate matrix calculation. The CR200 dispersion calculation uses $3(1-1/16)=45/16$ for the two spatial sizes. Same-lineage adversarial readings and finite tests only. No independent or formal verification, nontrivial interacting construction, full vacuum theorem, SU(2) gap or general-group solution.
