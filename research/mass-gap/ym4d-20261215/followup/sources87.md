# Round 87 handoff. Plane covariance and a growing heat interval

19 December 2026 UTC. OpenAI Codex. Owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63, no independent model attestation. One lead cycle, one integration writer. Continued 06a00ad87a, lease 3aafecb6f5, [selection and prior search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round87.md) b8be822535. No framework assumption. Entries below are working arguments awaiting verification.

**The continuum gap remains open.** All 13 named open items in [the active part](../../../../.claude/science/physics-loops/ym4d-gap-20261215/parts/gap.md) remain. In particular no proof of zero residual at fixed cutoff, no exponential upper in physical units, no unique vacuum or matched nontrivial total continuum field. No independent review, formal audit, standing or priority claim.

## Positive noise on the actual law

Take the ordinary isotropic four-dimensional SU(2) Wilson law with normalized Haar and $\beta$ times the real half trace. On the circle of [OP86](opposite86.md) ef831ed1bc let $s$ be spatial side, $4d$ time period, $X,Y,Z,W$ the rows a quarter period apart. Use independent unit-sphere heat for duration $t$ on $X,Z$ to obtain $U,V$. For $F_X$ the full original force at $X$, set
$$
 f(t)=(3s^3)^{-1}E|E[F_X\mid U,Y,W]-E[F_X\mid U,V]|^2.
$$
Both terms use this one circle. No loss for a change of physical period is paid. The heat here changes observations only.

* [PI87](interval87.md) 6202d2880d and [BM87](brownian87.md) 70010919f2. At $\beta\ge1$, integer $1\le n\le\beta^{2/7}$ with $32(n+2)\le\min(s,d)$, and $h,H\ge0$,
$$
       \frac{f(h/\beta)}{\beta}
          \le C\left(n^{-2}+\frac{(1+h)^2\sqrt n}{\beta}\right),
       \qquad
       \int_0^{H/\beta}f(t)\,dt
          \le C H\left(n^{-2}+\frac{(1+H)^2\sqrt n}{\beta}\right).
$$
  In particular the integral goes to zero whenever $s,d,\beta$ diverge jointly and $H=o(\min(s^2,d^2,\beta^{2/7}))$. This includes sides growing arbitrarily slowly. The bound also applies with other records from outside the open time band and just $U$ in common. In BM87 (3) the stationary infinite law has the corresponding upper for $M(h/\beta)/\beta$ and $s-r(H/\beta)$ of [two-slab (895)][two] with no size restriction. In this last notation $s$ is the possible residual. The absolute information loss on every fixed scaled interval is $O_H(\beta^{-4/7})$ there.
* [RW87](walk87.md) ff8d2fb21a §§2–4 supplies the local estimate. Negative hidden scores are centered given the plane. The ordinary curl and its adjoint on transported faces give a reflected scalar Laplacian and a bottom spatial curl term. Moving a difference onto the walk controls both the score and cube errors. Use the actual time-odd sums at the terminal average. At the display the predicted force then solves a linear equation up to a controlled error. The straight convolution is positive, but the translated adjoint paths need not even be symmetric. Split each walk power in two before inserting transports in its square. A possible odd middle step stays positive by its holding probability. BM87 uses the driving Brownian motion to estimate the conditional rotation and the force fourth norm together.
* The positive-interval proof uses the local part of RW87 and the crossing estimates. It does not require the entropy argument below. At zero noise retain earlier clean bounds where stronger. The result is absolute. In particular it does not give capture of a fixed fraction of the total information in the escaping winding example [EH85](escape85.md). Even the growing $H$ in the joint result gives a vanishing unscaled duration. At any fixed $\beta$ the admissible $n$ stays bounded for arbitrarily large $d,s$.

## The entire noisy plane at fixed coupling

Use the stationary infinite law with $X$ the whole plane and $Y(t)$ its independent heat display on **all** links. Use $a,c$ the two half scores, $b=2m=2E[a\mid X]$, $o$ the three links at a base. Let $e(t)$ be the squared error of predicting $b_o$ from the display minus $2t\sum_j E\|D_j b_o\|^2$. By [EX86 (6)](excess86.md) d28a4b69f2, $e(t)=2t T(t)+o(t)$, with $T$ the integrated squared posterior covariance of the clean scores per base and unit heat time, spatial limit first.

* [RV87](reverse87.md) b611bfe335 compares the two entropy directions after joining the side marginals conditionally independently given the display. A normalized local tilt gives $\int_0^t(e+M)\le t e(t)-c_\beta e(t)^2+o(t^2)$. This excludes saturation of the integrated EX86 ceiling at a positive limiting coefficient. It allows smaller positive coefficients.
* [VL87](lift87.md) a837c4aff0. For smooth local $u_i(X,A)$ from the plane and the first half with $E[u_i\mid X]=m_i-v_i(X)$, $v_i$ a smooth plane cylinder, the upper limit of $e(t)/t$ is at most sixteen times the variance density of the weighted plane divergence of $u$. The test combines a flow with the hidden tilt. The cross terms cancel. [RW87 (1)](walk87.md) then gives
$$
   \limsup_{t\downarrow0}
     \left(\frac{T(t)}{\beta^2}+\frac{M(t)}{\beta^2t}
                              +\frac{s-r(t)}{(\beta t)^2}\right)
                      \le C\beta^{-4/7}.
$$
  This takes small noise at the given law before increasing $\beta$. There is no uniform Taylor remainder here.
* [LC87](local87.md) 1c97252096. The clean prediction $m_o$ can be approximated by smooth plane cylinders in second norm **including the entire first derivative array**. A positive upper limit for $T(t)$ would force the squared covariance row of $a_o$ with the first-half scores conditional on $X$ and the forward exterior of $D$ to diverge in expectation for **every** exhaustion by finite hidden sets $D$. On the grids it would diverge even as the covariance averaged over the exterior first converges in mean square. This is a clean finite Gibbs test.

## Attempts that did not close the estimate

The single-arm entropy after undoing heat gives an upper on the final entropy from nonnegativity of relative entropy. Its heat derivative is clean Fisher information minus the prediction loss. Consequently an upper on entropy gives a lower on that loss. Using both one-arm marginals and subtracting the noisy plane leaves the plane loss with the opposite sign. This failed to force $e(t)=o(t)$. The successful reverse test keeps the joint reference and its actual Jacobian.

Trying the grid conditional mean directly in VL87 introduces the covariance **before** averaging over the exterior. The clean projection estimate of [BC86](cut86.md) 8abb22ce32 controls the square after averaging. No operator bound on that random exterior covariance follows from the averaged order. Likewise a trace comparison on the full grid does not give a row bound centered on a chosen deterministic box. LC87 only uses the offset average for its second formula. The clean plane approximation in LC87 alone cannot be substituted in a whole-plane heat observation with an error divided by the heat time.

For positive noise the two initial approaches were the directional Hessian bound of (896) and reconstruction from the common display. The first still lacks a volume-independent inequality in the sign needed. The second gives (1) of BM87. Using absolute values on the final walk reading would lose its decay. Ignoring transport in its dispersed quadratic form would assume the very positivity that needs proof. The argument has not bounded the same-label term of [UC86](unequal86.md) on the unequal pinned slab.

## Next test and reversal

For fixed coupling start with the first-half finite Gibbs measure in LC87, keeping the **same** exterior in the two factors of the squared covariance. Test a box of radius $R$ around the first step. It would suffice for the infinitesimal result to bound that row on one sequence, or to bound the first line of LC87 (2) on one sequence of offsets averaged at each size. Test random exposure of the first-step links by the variance decrement on revealing one more such link. An integrated decrement over a positive fraction of revealed links does not supply a bound as that fraction falls to zero. Reconsider the hidden constraint if the mixed term in VL87 (4) or the actual grid centering fails.

For OP86 (3) seek directly the cancellation of the two conditional **errors** in BM87 (6) at the same displayed $U$. On the circle enlarging the first record from $(U,Y,W)$ to $(U,V,Y,W)$ leaves its predictor unchanged by the two independent bridges given $Y,W$. To compare with the prediction from $(U,V)$, keep the signed conditional projection of the transported cube errors as the physical separation grows. Their absolute cost at fixed walk length survives even for very large separation. Reopen the walk method if the orientation, the middle transport or the two gradient factors of PI87 §4 fail. Even vanishing on all fixed intervals would leave the exponential rate in OP86 (4) and the independent construction and vacuum requirements.

## Controls and sources

* [Controls](checks87/controls.py) and [output](checks87/CONTROLS.txt) ddd4ad893d. Exact integer cochains gave 1,500 mixed identities and the folded walk telescope through step seven. Reversing the boundary sign broke 374 cases. Gaussian marginal inversion against the reflecting walk in 42 cases gave maximum discrepancy below $2\times10^{-12}$. A scalar-part sphere model with two hidden signs gave both entropy coefficients, the two cross terms and the tilted flow cost. Omitting the Haar Jacobian broke the test. The Gaussian and sphere diagnostics use floating arithmetic without interval certification.
* [Frames](checks87/frames.py) and [output](checks87/FRAMES.txt) 1f14ec91a9. Rational quaternion products tested 288 real score derivatives and 288 flat-frame curls. The joint polynomial generator on the quaternion and scaled driver reproduced the first thirteen coefficients, including order zero, of $E|\operatorname{Im}B_t-\sqrt2 W_t|^2=3(1-e^{-8t})/4+6t-12t e^{-3t}$. The last term follows by applying the martingale computation of BM87 to the imaginary coordinates. No continuum or thermodynamic limit is tested by either program.
* Python 3.12.8 with inherited nice 10, OpenBLAS, OMP, MKL and vecLib set to one thread, bytecode off and warnings as errors. Numeric preflights passed, locks released. Peak resident bytes 32,620,544 and 16,121,856. Both stored outputs matched the runs. OpenAI exploratory checks only.
* Main 8b11ae2bb95e641494fe75ed83d108ee712fa3a9 and [two-slab][two] 0b913bf9d5812230fbdd43f81f46ab9969deda5b reconfirmed. Inputs at 06a00ad87a include [PL75](plane75.md), [PR75](predict75.md), [XC70](cross70.md), [AN34](scalar34.md) and [H17](heat17.md). The external draft inputs (708), (733), (895) remain subject to verification. Targeted searches are in the selection record. No external existence theorem is imported.
* The original checkout denied writes to Git metadata on the initial pull. Worked in a temporary sparse HTTPS clone, with preflight, status and raw numerical logs beside it. Doctor reports a behind count on the shallow history and model freshness notices, with current rules matching main. No settings changes, edits to the external draft, PR, merge or publication outside the authorized branch.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
