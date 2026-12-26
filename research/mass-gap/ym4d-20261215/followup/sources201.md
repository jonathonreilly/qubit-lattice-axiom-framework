# 201. Which part of a marked Wilson transition must survive a second draw?

26 December 2026 UTC. [Search and recovery](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round201.md). Working argument on the supplied isotropic four-dimensional pure Wilson SU(2) model, probability Haar and action $\beta\sum_p(1-\operatorname{Tr} U_p/2)$. Use the actual transfer with both spatial halves, time links integrated and its own Perron value divided out. No empirical or framework inputs. The interacting construction and gap remain open.

## 1. A robust comparison for a selected part of the signal

Keep [BC201 §§1–3](bridge201.md), its marks $F$, common period $u$, heat $J$, filter $g$ and accepted measure $\mu$ on the input energy. Write $w=\mu(\mathbb R)$ and $\gamma=\max(\delta/2,\delta-a)$ for $J\le L^{\delta+o(1)}$, $m\ge L^{a+o(1)}$. Here is a relaxation of the test at this **same** thermal calibration.

For each tested word one can instead use any nonnegative measures $\nu_z$ of mass at most one, with auxiliary probability law $\lambda(dz)$ and average $\nu$. Require, for every interval $I$,
$$
       \nu(I^{+D})\ \ge\ \theta\big(\mu(I)-\epsilon\big),\qquad
       \epsilon=o(1),\quad 1\ge\theta\ge L^{-\alpha+o(1)},\quad
       D\le L^{\xi+o(1)} ,                                        \tag{1}
$$
where the superscript enlarges both endpoints by $D\ge0$ and $\alpha,\xi\ge0$. For example keep at least a fraction $\theta$ of the accepted mass up to the indicated error, moving each retained label by at most $D$. For this example with just **global** retention, allow a weaker version of (1) at the central interval in the proof below, with the entire tail subtracted after multiplying $w-\epsilon$ by $\theta$. The proof only needs that one comparison.

Use the [December profile](reading-alpoge.md) independently of any arithmetic assertion,
$$
 \Phi(y)=\frac1{4y}\int_0^y\frac{1-(1-v)_+^4}{v}\,dv,\quad \Phi(0)=1,
 \qquad
 P_z=\iint\Phi(|x-x'|/\Delta)^2\,d\nu_z(x)d\nu_z(x').
$$
For fixed $\Delta>0$ it suffices that
$$
       \int \sqrt{P_z}\,d\lambda(z)\le L^{-\omega/2+o(1)},
       \qquad \omega>2\alpha+\max(\gamma,\xi).                     \tag{2}
$$
Then $w\to0$. In particular one may keep a subpower fraction, tolerate subpower displacement and price only the square root of the conditional cost in mean. An average squared cost on independent draws from the marginal $\nu$, without retaining $z$, works at exponent $\omega$ too.

**Proof.** The profile decreases since its integrand is the decreasing function $4\int_0^1(1-tv)_+^3dt$. At one its value is $25/48$. For $y\ge1$ it is $(25/12+\log y)/(4y)$. Thus $P_z$ dominates $(25/48)^2$ times the bin collision of $\nu_z$. It is bounded by a constant times that collision by the summable series in bin separation $k\ge2$ of $(1+\log k)^2/(k-1)^2$, using the shifted Cauchy inequality in BC201 §4. By the triangle inequality for the bin vectors, the square root of the collision of $\nu$ costs at most $(48/25)\int\sqrt{P_z}\,d\lambda$. This argument does not interchange the two kinds of sampling.

Use the interval about $c$ of radius $r=(K/2+(2+\alpha)\log L)/l$ in BC201 (3). Its omitted mass is at most $2L^{-2-\alpha}$. The enlargement meets at most $2+2(r+D)/\Delta$ bins. By Cauchy and (1),
$$
 \theta(w-\epsilon)-2L^{-2-\alpha}\le
       \sqrt{2+2(r+D)/\Delta}\,(48/25)\int\sqrt{P_z}\,d\lambda .
$$
This proves the claim, also for the global retention variant by first discarding every retained point outside the original interval **before** displacement. The strict exponent pays for the retained fraction twice in the two-copy cost.

**An actual Wilson approximation allowance.** A replacement $\widetilde F$ on the same slab with $\|F-\widetilde F\|_{L^2(u)}=o(1)$ in the ordinary circle is enough for (1) with $D=0$, $\theta=1$ and $\nu$ its accepted measure for bounded marks of modulus at most one. Indeed the sum of (1) of BC201 applied to the difference insertion is the reflected product of the two copies of the difference on neighboring slabs. Ordinary Cauchy bounds it by $\|F-\widetilde F\|_{L^2(u)}^2$. Apply Cauchy again to the squared matrix entries defining the two accepted laws. Their total absolute difference is at most $2\|F-\widetilde F\|_{L^2(u)}$. This error need not be small on the scale of the collision probability. Only the original bounded mark needs the displaced-period estimates.

More generally allow raw second moments at $u$ bounded by one and at $u\pm l$ bounded by $A_L\ge1$, for the word and reflected conjugate, without pointwise bounds. At each fixed cutoff local Haar densities are bounded above and below. One may first truncate then pass by the same Cauchy inequality, so the weighted matrix entries converge in squared sum and (5) of BC201 follows by the two orientations or direct reflected Cauchy. The exponential tail estimate acquires a factor $A_L$. Add $\log A_L/l$ to $r$. Polynomial growth of the two displaced moments costs no change of exponent. A bound only on the center second moment does not justify the two displaced estimates by this proof.

## 2. Falsification and decisions

* The comparison (1) cannot be replaced by deleting $o(1)$ of the **pairs**. If one accepted input law has mass one uniform on $N$ bins, deleting all equal-bin pairs costs only $1/N$ and leaves zero collisions. To defeat the smooth test too, space the occupied bins $N^b$ apart for $b>1$. The remaining profile cost is $O(N^{-2b}\log^2 N)$, while the true cost is at least a constant over $N$. The conditional test also really pays for disclosed information. Revealing the occupied bin before drawing both labels makes $P_z=1$. Independent labels without that record cost order $1/N$. The common scalar product is measured on two copies of the **same** resolved law. No efficient procedure for drawing spectral labels is asserted. [Finite controls](sources201.py).
* [EF201](outside201.md) c9a52b4c10 and [BC201](bridge201.md) 2a3cb14628 dispense with the perturbed state and exact shell degeneracy. For bounded spacetime words try $\omega=(3-\kappa-CE)/2$ in (2) with subpower loss. With total matching and separate vacuum simplicity on this construction the permitted positive edge is $(3-\kappa-2\gamma)/C$ if positive. Each fixed increment $v>0$ then multiplies every surviving orthogonal norm by at most the exponential of minus that edge times $v$, uniformly after any wait. The match is at fixed times before the waiting limit. No lower overlap threshold occurs. Under the power chart hypotheses the massless Wilson law already fails the one-sided heat bound by [TA200 (5)](thermal200.md).
* [FB201](blocks201.md) and [RS201](reset201.md) 9a33a12317 give the main decision. The cost of all close pairs on the actual Wilson cylinders is proved at the required order. Target the **signed distant sum** in FB201 (5), first at separations exceeding $L^{\kappa/3}$ with a small fixed $\kappa>0$ and the same minimizing period. Keep $J$ on that sequence. The positive reset transfer has $J=o(1)$ and orthogonal sign signals at all distinct sites even at different times. Their joint renewal violates the two-copy bound. Equal-time independence will not suffice. The fixed-layer completion is gapless with simple vacuum, and a moving layer adds a zero state. It lacks the Wilson spatial structure. If the distant sum is large, test the weaker retained collision directly.
* Keep the [CR201](critic201.md) c38f4840ce square sources and the [CB200](compact200.md) strict vacuum test separate. CR201 reduces the search for shrinking scalar signals at typical logarithmic offsets beyond linear plaquette arrays, in the volume-first order with the MT200 premises. A prescribed interacting calibration can still be exceptional. Neither a nonzero total match nor a comparison of these orders of limits has been obtained.

## 3. Primary proof steps

Reused the [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) records. Further direct readings follow. No number-theory claim serves as a physical estimate.

* [OpenAI preprints](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints), Euclidean build/intro.tex 52–96 distinguishes the triangle with one shared index from three independent ones. Arithmetic build/main.tex 2013–2120 counts positions of errors in shared labels under the modular flat hypothesis, and tests simultaneous upper bounds by repeating auxiliary wires until each fixed pair can lose only $O(1/j)$ distance. Adelic build/main.tex 367–410 retains scalar size at local places. Simultaneous build/main.tex 680–780 first moves the finite-place losses to the other side for integral coefficients, then extracts compatible laws by restriction and diagonal passage. No arithmetic height or flat is supplied by the positive Wilson kernels. Here agreement is required on a common calibration and only single-copy errors are deleted.
* Dedekind build/main.tex 444–506 checks exactly what remains of the varying digit when the masking digit is disclosed, 5813–5876 charges choices of positions in powers, and 5950–6015 fixes a near-optimal sector before shifting intercepts in both directions at a differentiability point. The proof does not differentiate an ultralimit term by term. In (1)–(2) a single retained law must work before testing copies. Conditioning on a bin and conditioning on success both change the test.
* Separately [Levent Alpöge's original outline](https://alpo.ge/remark.pdf), pp. 1, 4 items 8–10, 12, 14–16, links multiplicity to about square-root many iterated theta lifts. It also requires level and norm costs, divisibility, a common Bessel period and compatible structure across characters. The [November mirror](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SeeSawPeriodsLinearRelationsDoubleStep.lean#L41-L148) keeps both quotient measures in the finite linear combination. The support and reciprocal-scalar assumptions enter separately. Wilson repetition has the explicit $p$-copy cost in BC201 §4 and no such divisibility.
* For the December Alpöge–Anonymous–Claude work consulted the [source distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html), [verification report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) and the [unofficial December mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P). M40988 and M29208 lines 1–64 supply the integrated quartic and normalized shares. M71675 w354439 places simultaneous approximation under constraints on primes, ideals, heights and metric errors. M56340 lines 65–115 constructs witnesses on two scales. M62381 lines 65–115 pays for rounding the square scale using the strict $1/2-\delta$ margin. M98999 lines 65–115 splits the displaced comparison and bounds a share by one for the error. Here the square on the profile makes the displacement sum converge. No archive comparison, reconstruction or Lean replay.

**Verification.** Ran all six linked same-stem Python 3 diagnostics with warnings treated as errors. The initial BC201 numerical test assigned a tiny negative energy to the Perron level after rediagonalization. It now divides by the returned top eigenvalue before taking logs. A transient EF201 script newline error was corrected before replay. Same-lineage review and finite controls only. No independent certification, nontrivial interacting construction, full vacuum theorem, SU(2) gap or general-group solution.
