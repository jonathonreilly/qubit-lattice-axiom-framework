# VG264. A quadratic bound on the static part of local Wilson readings across Gibbs laws

29 December 2026 UTC. Working mathematics from the same OpenAI model family as the [round 263 inputs](median263.md). [Finite controls](vacuum264.py) only. Independent review and formal verification remain open.

Use the isotropic pure Wilson SU(2) law on the four-dimensional integer lattice, probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face. All comparisons between laws use the **same** $0<\beta<\infty$ at each cutoff. Here stationary means invariant under all lattice translations. A Gibbs law satisfies the finite-window Wilson conditional distributions (DLR). Section 1 imposes no heat, uniqueness or scale condition.

## 1. Imported geometry at fixed coupling

Use [PH70 §1](phase70.md), including the axial result [CU52 §§1–3](continuum52.md) and the [OpenAI two-slab argument (702)–(708)](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/65a58dd12f9765c646245edb9d7faff672a9a409/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md#gluing). They already give all coordinate-swap symmetries and reflection positivities for every stationary Wilson Gibbs law $\nu$. The quantitative result [QR129i](rigidity129i.md) concerns a different finite-volume question. The hypotheses in PH70 matter when comparing unrelated infinite-volume limits. We record the interface check here.

After reversing one coordinate take $a=t-u$. On a $tu$ square write $g_+,g_-$ for the two paths between its middle vertices oriented the same way. With standard four-normal measure on $\xi$ the factors $\exp(\sqrt\beta\,g_\pm\cdot\xi-\beta)$ integrate jointly to $e^{-\beta(1-g_+\cdot g_-)}$, the correct plaquette weight. The separating record contains these Gaussian marks and the two spectator link types in the plane. The conditional means of the marks are $\sqrt\beta(g_++g_-)$, with covariance identity. Alternating reflected strips of fixed width $b\ge2$ are joined independently given their common records. The joined law has tangential translation symmetry and period $2b$ in every ordinary axis. The half-spaces are reflected independent copies given the record at zero.

In (704)–(705) the original divergence rate $d$ against independent references bounds the conditional cost for one strip in a tangential cube of side $D$ by $bD^3 d$. Exclude the entering plane, include the exit plane, use either orientation. For the lower on the original box divergence, tile disjoint copies of the new entries with entering data enlarged a fixed distance in the previous record. Reducing the conditioning lowers the costs. Then exhaust the entering plane. For the upper on the joined divergence, reveal the entire past. By the construction this uses only the whole entering plane and costs at most $b(D+O(b+1))^3 d$ per strip, allowing a change of base under reflection. The mean log weights agree per period by counting each Gaussian factor separately. In (706)–(707) the starting cost against the finite free weight is a boundary cost by DLR and bounded Gaussian shifts. The joined cost against that weight is therefore subextensive.

In particular the joined raw law $\lambda_b$ is DLR. For any finite link patch and finite exterior list containing its plaquette neighbors, pack a positive density of period-aligned translates with disjoint enlarged sets. In the reference the conditional patch laws given all other links factor. Conditional relative entropy dominates the sum of the marginal conditional costs. Reducing conditioning to the respective exterior lists preserves the reference kernels. All these expected costs agree by periodicity. Their sum is subextensive, so each is zero. Exhaust the exterior. Now average all translates modulo the common period to give a stationary Gibbs law $\bar\lambda_b$. As in PH70, $d\lambda_b/d\bar\lambda_b$ is bounded and fixed by the $2b$-th power of a unit axial translation. CU52 makes it jointly invariant. Thus $\lambda_b$ itself is stationary. Any finite list of raw links, including both supports of a reflected product, can be translated inside the original strip for sufficiently large $b$. Agreement there gives the requested raw reflection symmetries and positivities. We use no rate for approximating $\nu$ by a torus.

## 2. The atom of the raw translation measure

In each stationary Gibbs law let $\Pi$ denote conditional expectation on joint translation invariants. We use [MA53 (2)](match53.md) and [MT200 §§2–4](match200.md) with the geometry just obtained. Here is the dependence of the required bounds. The normalized positive axial contraction $R$ on reflected vectors has $R[1]=[1]$. At $x$ in its spectrum, a tangential unit translation of angle $p$ satisfies $\sqrt x|1-e^{ip}|\le1-x$ by the axial and swap proof in MA53 §1. It applies to every ordered pair. For a gauge-invariant $L^2$ reading $f$ in an even $\ell$-cube, translate its near face to time zero and denote the reflected vector by $Vf$. By CU52 the raw time-invariant projection is $\Pi$ and $\Pi\theta f=\Pi f$ for time reflection $\theta$. Cesàro averages of the raw reflected lags therefore give
$$
       \|1_{\{1\}}(R)Vf\|^2=\|\Pi f\|_2^2 .
$$
Extra nonnegative time translation preserves this identity.

We need only the single-mark part of MT200. In its (4) the raw translation measure off the atom is bounded in probability Haar angles by
$$
 D_f(q)\le C\ell^4[1+(\ell |q|_\infty)^{-2}]\|f\|_2^2.                \tag{1}
$$
Indeed the conditional axial Fourier coefficients beyond the support width are spectral moments with total variation at most one in the conditional normalization. The cone gives the $O(\ell)$ conditional density in each other axis when a retained angle exceeds a fixed small multiple of $1/\ell$. Away from zero in the varying axis the geometric sum gives the same bound. For an axially odd mark the separated coefficients in that axis are nonpositive even after any tangential translation polynomial. Fejér sums at zero then bound the entire conditional density by $O(\ell)$. At least half this conditional mass lies off a sufficiently narrow axial strip about zero. On that part the other three angles have the preceding successive bounds, giving $O(\ell^4)$ for the odd mark everywhere. Near the joint origin split $f$ into even and odd parts in a maximizing axis $i$. Apply the odd estimate also to $(\tau_{\ell e_i}-\tau_{-\ell e_i})f_{\rm even}$, dividing by $4\sin^2(\ell q_i)$ on this region. This is the axial part of MT200's argument. No array lemma is needed.

With inverse spacing $m$, the positive band $(0,E]$ of $-m\log R$ has squared weight at most $C(\ell E/m)^2\|f\|_2^2$ by MT200 (5). The cone confines the spatial angles to $O(E/m)$ when $E/m$ is small. Average over $\lceil m/E\rceil$ time steps, whose reflected multiplier is at least $e^{-1}$ there. In the raw norm comparison subtract the identical atom first and integrate (1) as in MT200. This yields (6a) there by Laplace integration. In particular, for any sequence of **ergodic** stationary Gibbs laws at fixed cutoffs, the [SH229 §3](shell229.md) buffered completion with uniformly bounded raw second norms on fixed physical boxes has simple vacuum. This is [MA63](match63.md) with the wider choice of input laws. On the [UV235 §§1–3](outside235.md) trajectory, given its construction and uniform Gibbs-law comparisons, one can take any such ergodic choices in the ordinary subsequence construction. Its fixed-stage positive spectral weight survives. This selection changes the law. The unselected comparison follows below under a further heat assumption.

## 3. A second power for arbitrary raw units

On one dyadic spatial cube of side $n$, use the ordinary Wilson transfer $T_n$ with both spatial half actions and temporal links integrated, $R_n=T_n/\lambda_n$ with its actual Perron value. Assume one of the [VM263 §1](median263.md) bounds
$$
 \operatorname{Tr} R_n^{an}\le K,\qquad
 a=9/32,\quad 1<K<2,
 \qquad\text{or}\qquad a=1/2,\quad 1<K<8/7^{7/8}.
$$
Use $n$ sufficiently large for the specified powers to be even integers. Use its [VP263](vac263.md) and [VI263](vac263extra.md) comparisons including their finite angular inputs. For every stationary Wilson Gibbs law $\mu$ and every $L^2(\mu)$ reading $f$ in a dyadic even $\ell$-cube, $\ell\le n$, we claim
$$
     \boxed{\quad \operatorname{Var}_\mu(\Pi f)
             \le A_K (\ell/n)^2\operatorname{Var}_\mu(f) .\quad}    \tag{2}
$$
First take gauge-invariant readings. All norms here are raw. Constants can depend on the indicated geometric bounds. First, the bounded-test conclusion of VM263 (1) holds with the same uniformity on $\mu$. In its contradiction proof the only uses of the original infinite law are the conditioning, concentration and pressure comparison. Conditioning on any positive-probability invariant event leaves a stationary DLR law by exterior approximation, hence §§1–2 apply again. VM263 (4) uses precisely the separated covariance from MT200 (6a) with the common invariant pairing. VI263 (2)–(3) use only the conditional DLR seam cost and stationarity on that side. The other law in the proof stays the ordinary comparison cylinder and torus. This permits exactly the same contradiction for varying stationary Gibbs laws without any common construction of them.

Fix a dyadic $D\ge4 C_K$ with $D\ge2$, where $C_K$ is the first VM263 constant. For $\ell\le n/(2D)$ put $N=n/(2D)$. Center a real $f$ and average all translates by $\{0,\ldots,N-1\}^4$, obtaining $Y$ supported in a cube of side $n/D$. Its projection is $\Pi f$. The squared multiplier of the average is bounded by $\prod_i\min(1,C/(N|q_i|)^2)$. In (1) set $t=Nq$. The integral of the rescaled product times $1+|t|_\infty^{-2}$ is bounded uniformly, by four-dimensional integrability at zero and the product tails. Hence
$$
   E|Y-\Pi f|^2\le C[(\ell/N)^4+(\ell/N)^2] E|f|^2 .
$$
At a median $c$ of $Y$, both events $Y\le c$ and $Y\ge c$ have probability at least $1/2$. Apply the first VM263 bound **at side $n/D$** to each indicator. Their conditional probabilities given the invariants are each at least $1/4$ almost surely. Thus $|\Pi f-c|^2\le 4\Pi(|Y-\Pi f|^2)$. Integrate and minimize over constant centerings to get (2). For larger $\ell$ use contraction. Split real and imaginary parts for complex readings. Gauge averaging is optional in (2) since invariant events are exterior measurable and every stationary DLR law is invariant under finitely supported changes of gauge. Averaging $f$ over its vertex gauges preserves $\Pi f$ and decreases variance.

The finite band including zero for a centered gauge-invariant $f$ consequently has squared weight at most
$$
       C_K[(\ell/n)^2+(\ell E/m)^2]\|f\|_2^2 .                         \tag{3}
$$
For $m=o(n)$ this gives simplicity on the unselected all-family completion as in VI263. Use fixed physical delays in the matched reflected Grams, then send the delay to infinity using MT200 (6a). Vanishing exact-cutoff atoms alone would miss collapsing positive energies.

## 4. Which singular readings transfer between laws?

Take any two stationary Wilson Gibbs laws at this coupling. Write $p,q$ for their $\ell$-box densities against product Haar, and put $a_\ell=\min(1,A_K(\ell/n)^2)$. We use the following normalization for Hellinger distance and triangular discrimination.
$$
     H^2=\int(\sqrt p-\sqrt q)^2\le
     \Delta=\int\frac{(p-q)^2}{p+q}\le 2a_\ell.                    \tag{4}
$$
Indeed under the equal mixture of the full laws their two Radon–Nikodym densities are invariant by stationarity. Their difference has modulus at most two and mean zero. Thus the squared difference of expectations of $f$ is at most $4\operatorname{Var}(\Pi f)$ under this mixture. Apply (2) and choose $f=(p-q)/(p+q)$, zero at a common zero. Its mean under the mixture is zero and its second moment is $\Delta/2$. The bound for $H$ follows pointwise.

For any sequence of common readings on fixed physical boxes with $m=o(n)$, a uniform second norm under one law and sup norm $o(n/m)$ suffice to transfer all **fixed reflected Grams and means** to any other stationary Gibbs choices at the same cutoffs. Indeed
$$
       |\|f\|_{2,p}-\|f\|_{2,q}|\le \|f\|_\infty H .
$$
Enclose both readings, their reflected copies and any fixed translated copies involved in a dyadic cube of side $O(m)$. Use the inequality on their sums and polarize. Each retained product must itself satisfy the two norm requirements as a reading. In particular $1_B/\sqrt{p(B)}$ is allowed when $p(B)\gg(m/n)^2$ in the sense that the ratio tends to infinity. Then $q(B)/p(B)\to1$ as well. A total variation error of order $m/n$ alone would require $p(B)$ much larger than $m/n$ for the same inference.

Thus fixed-stage bounded families such as the finite-radius observables in UV235 §3, with a common choice of functions, have the same ordinary matched subspace along the same subsequence for all these laws. If centering or normalization is done separately, it transfers when obtained from these convergent moments with denominators bounded away from zero at the fixed stage. The constant and all time translates are included. This does not identify the subspace with an interacting continuum theory or prove that all raw units lie in it.

**Changing a prior.** Let a kernel $W$ take an input label to the local record law of a measurably chosen stationary Wilson Gibbs state. For any label prior $P$, the full mixture $\mu$ is again stationary Gibbs. For every $f$,
$$
  \operatorname{Var}_P(W f)\le\operatorname{Var}_\mu(\Pi f)
                 \le a_\ell\operatorname{Var}_{PW} f .
$$
For the first inequality apply conditional Jensen to translation averages given the label. Their expectations there equal $Wf$ and the averages converge in mixture second norm to $\Pi f$. By duality against $dQ/dP-1$ this gives
$\chi^2(QW\Vert PW)\le a_\ell\chi^2(Q\Vert P)$.
The same bound holds with relative entropy in natural logs for finite input entropy. Following the method of Yury Polyanskiy and Yihong Wu, [Theorem 3 and Appendix A.2](https://arxiv.org/pdf/1508.06025v4#page=24), apply the estimate for **every** intermediate prior $P_t=(P+tQ)/(1+t)$ and integrate
$$
           D(Q\Vert P)=\int_0^\infty\chi^2(Q\Vert P_t)\,\frac{dt}{1+t} .
$$
The extra factor $1/(1+t)$ corrects the displayed (78) in the linked preprint. For $z=dQ/dP$, the integrand against $dP\,dt$ is $(z-1)^2/[(1+t)^2(1+tz)]$. With $u=t/(1+t)$ this integrates to
$\int_0^1 (1-u)(z-1)^2/[1+u(z-1)]\,du=z\log z-z+1$
by the integral Taylor formula, also at $z=0$ by direct integration. Use Tonelli. For $P=(1/2,1/2)$ and $Q=(1,0)$ one has $\chi^2(Q\Vert P_t)=1/(1+2t)$. Its unweighted integral diverges, whereas the weighted integral is $\log 2$. Conditioning a prior on a label event of probability $r>0$ costs at most $a_\ell\log(1/r)$ locally. This use of relative entropy leaves disjoint pure input labels to (4). The binary comparison in [their Appendix B](https://arxiv.org/pdf/1508.06025v4#page=28) uses $\Delta/2$ at equal weights.

## 5. Controls and scope

* The exponent in (2) is attainable in the corresponding averaging problem. In four dimensions take the centered massless lattice Gaussian of [MT200 §6](match200.md) and shift by an independent constant $\pm1/n$ with equal probabilities. The two shifts preserve its nearest-neighbor gradient specification. The conditional mean at one site is the neighbor average, and the local conditional precision is the Dirichlet Laplacian, by multiplying the covariance by the lattice Laplacian. The centered field is mixing because its integrable Fourier density gives vanishing translated cross covariances for any finite Gaussian lists. The sign is invariant and recovered by averaging. The normalized $\ell^4$ block mean has conditional variance comparable to $\ell^{-2}$ by (1)'s rescaling with the massless multiplier and the matching lower on a small frequency cube of side $c/\ell$. Its invariant variance is $n^{-2}$. In fact the two shifts have local $H^2=O((\ell/n)^2)$. Extend the mean difference $2/n$ on the block linearly to zero across an $\ell$-wide collar. Its squared gradient sum is $O(\ell^2/n^2)$. Conditional on the exterior of the larger box the two Gaussian densities obtained by shifting one field by this finite extension have equal precision, and completing the square gives affinity $\exp(-\sum|\nabla h|^2/8)$ for that extension $h$. Restrict to the inner box, which can only increase affinity. A fixed positive mass in the centered Gaussian gives a positive edge, zero invariant variance and block variance of order $\ell^{-4}$ instead. No Gaussian compact heat assumption has been used.
* The amplitude endpoint need not transfer by (4). Compare a stationary bit of probabilities $r=J^{-2}$ and $2r$ at two times, retaining it with probability $s\in(0,1)$ and otherwise refreshing it independently with its own stationary law. Here $J$ tends to infinity. Each law has a positive transition gap. The two pair distributions have $\Delta=O(J^{-2})$, by $\Delta\le\int|p-q|$ and the mass off the all-zero record. Yet the return of $J1_{\{1\}}$ differs by $s+O(J^{-2})$. Thus even a fixed positive loss does not justify passing arbitrary common singular representatives by (4). This tests a probability inference only.
* A frozen extra sign contributes another exact vacuum. Its compact trace is two, outside both strict tests. A massless spectrum can pass the late heat test as in [VP263 §4](vac263.md). The estimates in this note give no exponential loss on the positive band.

**Sources and decision.** For the entropy step compare Aernout van Enter and Evgeny Verbitskiy, [Theorem 3.1 and proof](https://arxiv.org/pdf/math-ph/0410052#page=5). They require zero specific relative entropy and convergence of conditional probabilities at the candidate law's typical configurations. Their finite-alphabet comparison motivates the check of the conditional laws. The two-slab argument in §1 uses the finite Wilson range directly with Haar measure. Searches of the active record and open PRs for periodic DLR, swap positivity and triangular discrimination led to the internal overlaps identified above and no matching open PR in those queries. No priority claim. Test the actual compact upper on the same running as the nonstatic match and inspect the complementary raw events at or below mass $(m/n)^2$. Simplicity without selecting a law or assuming the compact upper, total interacting identification and the physical edge remain open.
