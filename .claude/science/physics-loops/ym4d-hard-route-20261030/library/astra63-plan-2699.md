# Where to spend the next day

**Proposed prompt for David Brydges** (my reconstruction, no attribution of views)

> Start with a scale-by-scale comparison that can distinguish Yang–Mills from a massless gauge theory. A fixed-lattice gap can vanish in physical units, a cheap twist can miss neutral excitations, and a split into two implications can hide the hard estimate.
> Find the smallest new estimate that survives those objections. Test it against the strongest counterexample in the record, prove the first useful case, and spend the next day only on lines with a decisive early test.

**ARGUED · Question.** Keep the Jaffe–Witten goal, including nontriviality and the quantifier over groups. For this day ask which *separate* estimate can give control as the cutoff comes off, and what in the last four days puts it within reach. Use the supplied frozen copies. No owner action or purchase needed for this plan.

## Decision for 29 December

**ARGUED.** Put the first three of six assignments on a direct test of ordinary, neutral excitations. Keep a smaller signed alternative. The [2692 split](drafts/push/2692.md#L383) is valid as a sufficient route. Requiring the signed pressure bound at *all* large sizes spends scarce effort defending it even where a light neutral state might spoil it. A compatible pair of bounds at **one** bounded physical size along the required cutoff sequence suffices. Neither an arbitrarily late cold box at each β nor a magnetic test blind to extra degrees of freedom pays that bill.

**PROVED here on paper.** Move the exchange of two copies across the spatial section one band at a time. Normalize each move against its own reflected copy. The heat of the ordinary box is then controlled by how well distant links predict **which of two band positions was used**. An exact reflection removes the even part of this prediction in the interior. The number of moves charges just one power of scale. A propagating Gaussian polarization defeats the needed interior rate. Near coexistence can defeat the endpoint estimate with the interior test passing. The finite Wilson calculation finds strict cancellation even after projecting to zero transverse momentum, with **no uniform lower bound** on the saving.

**GUESS · Priorities.** The [three briefs](#the-three-briefs-in-order) specify the tests and their stop conditions.

1. In the interior, beat \(1/8\) on the average weighted agreement in (I). This gives transmission below \(1/2\) per doubling.
2. Near the ends prove (9) with **any** fixed constant for one family of smoothed predictions. Together (15) gives the required cold box. The continuum step remains conditional on the cited construction and matching assumptions.
3. For 2698, test the extent to which noncommuting holonomies erase the position of a centre sheet, with the unresolved variance explicitly charged in (17).

**ARGUED · Allocation.** Give 2695 and 2690 two sessions apiece to earn more. Redirect 2696 and 2682, protect 2698, keep 2697 short, park 2694 and consolidate the older work. See [line decisions](#what-to-keep-running) and the [six assignments](#how-to-spend-120-sessions). These are spending recommendations, with no jobs launched or stopped.

**Current checkpoint.** The plan and finite first step are complete. No gap, uniform Wilson estimate or Lean run. Next decide whether (13) can save an order-one amount on the actual caps. Strict cancellation at fixed pins, centre data alone and weak-coupling endpoint estimates do not supply it. Frozen input SHA-256 prefixes follow, relative to the supplied index and job files. Findings a2ed9c346499, 2692 66ee52d7e96f, 2690 be486ad3dd88, 2682-one-slice abee22da5fdb, 2694-now fe7c1a603821, 2695-now 6e90da68fb6a, 2696-now 110550b205ad, 2669 c7ebe99ab480, 2668-survey d7751a9fdb5a, new-tools 3afe74cb582b, one-coupling 5a69e34653b7, FINISH 9db8fab450da.

## What the four days change

**CITED.** [Jaffe and Witten, §4, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) asks for a theory with local fields, ultraviolet identification and a positive spectral interval above zero, with finite mass. §5 distinguishes confinement. The supplied [November comparator description](_releases/OpenAI-YM-20261104/README.md) explicitly leaves the gap and uniqueness open. I take no gap or finite-volume comparison from its existence claim. I would use pure Wilson SU(2) first because it has both a testable charge sector and the best documented local estimates here. The main construction below also works without a centre. A result for this one group would leave the others open.

**PROVED · Reading of 2692.** Use the same β and the same section of side \(2s\) throughout, normalized Haar, \(q(U)=\operatorname{Re\,tr}U/2\), weight \(e^{\beta q}\). On the full tensor product of spatial link spaces write \(T=M K P_G M\), with \(M\) the square root of the spatial weight, \(K\) the product of the temporal convolutions and \(P_G\) the orthogonal average over site gauges. \(K\) commutes with \(P_G\) and is positive by expanding the exponential of the quaternion dot product in tensor powers. \(M\) commutes with the projection. The kernel after averaging is strictly positive, continuous and symmetric. The powers used below are trace class by Hilbert–Schmidt factorization. Each centre cut \(C_i\) negates the \(i\)-links crossing one spatial plane and commutes with \(T\), by the spatial plaquettes and simultaneous invariance of each convolution. Write \(C=C_1C_2C_3\). Then
\[
 b=\frac{\operatorname{Tr}T^{2s}}{(\operatorname{Tr}T^s)^2}=e^{-p_0},
 \qquad r=\frac{\operatorname{Tr}CT^s}{\operatorname{Tr}T^s}=e^{-V},
 \qquad P=\log(r^2/b).
\]
The integral makes \(r>0\), spectral signs give \(r\le1\). Thus \(P\le\kappa-\eta,\ V\le\eta/2\) give \(p_0\le\kappa=\log(7/6)\). A single-cut ratio \(r_1\) suffices if \(3(1-r_1)\le1-e^{-\eta/2}\), by the union bound on the commuting signs in this Gibbs state and cubic symmetry.

For the four-axis version write \(Z_a(N)\) for the partition function on the \(N^4\) cube, \(a=0,\mathrm{tw}\), \(F(N)=\log[Z_0(N)/Z_{\rm tw}(N)]\), and \(D_a(N)=16\log Z_a(N)-\log Z_a(2N)\). The correction to \(D_{\rm tw}\) is **\(16F(N)-F(2N)\)**, directly by taking logarithms. To see \(D_0(N)\ge p_0(N)\), take \(s=N\) in the first display. Three successive spatial doublings, each read as time with \(\operatorname{Tr}Y^2\le(\operatorname{Tr}Y)^2\) for positive \(Y\), give \(\log\operatorname{Tr}T^N\le8\log Z_0(N)\). The remaining full trace is \(Z_0(2N)\). These are sufficient implications. The sign bound for all large sizes and couplings and a fact about one possibly very distant box have different quantifiers. Neither factor in the displayed signed calculation supplies the other.

**CITED · Where to stop the finite argument.** [2692 §4a, (11)–(13)](drafts/push/2692.md#L383), [new-tools §4, (9)–(14)](drafts/new-tools.md#L157). At \(p_0\le\kappa\) the latter gives repeated contraction at the **same** β. Indeed if \(a=e^{p_0/2}-1\), the trace list normalized in \(\ell^2\) has top \(x\ge1/(1+a)\), so the next-to-top ratio is at most \((1+a)^2-1\). The quoted double exponential on doubling \(s\) gives a gap of order \(1/s\) in these lattice boxes. For the work below I target \(p_0\le1/46\) directly to avoid any change of mesh. The conditional continuum interface is [one-coupling §§0, 4.1–4.2, Theorem 1](drafts/one-coupling.md#L241), including its T1–T6, T8, T9 and schedule qualifications. Use an unbounded sequence of its β with an even \(s\ge4\), \(s\le A L^{K(\beta)}\) for a **fixed** \(A\), in its own units. This avoids the additional two-cutoff hypothesis in Theorem 2. I have not audited or formalized that interface. An alternative use is to supply its lattice estimate to the reconstruction on a specified matched trajectory with a verified limit passage. Matching two calendars just by the leading logarithm of the spacing is unjustified.

**ARGUED · Choice.** Keep the signed split as an alternative, especially the single-vortex half. I would drop the requirement of proving (SB) throughout the crossover. It spends effort where a light scalar could make the estimate fail without obstructing a gap at a larger fixed size. I would also drop the requirement of first proving confinement. A change of replica boundary condition detects neutral states directly. The proposed cut is between **transmission through an ordinary region** and **transmission along the boundary of the changed region**. Only the second has a branch defect. A test on an intact plaquette alone misses it. The two tasks below use different field laws, and no logical independence between them is assumed.

## First calculation for attack 1 · compare two moving boundaries

**CITED · Precedents and the change.** The one-wall integral and equal-wall covariance are in [2669 §4.6](drafts/push/2669.md#L455). [Direction 5, front sweep](record/library/gap-band-direction5-fable.md#L186) telescopes *one* partial swap against its complement and explains why that only rephrases the target. [Row 1178, (41)–(42)](record/library/gap-solve18-astra62.md#L504) sums over *all pairs* of prefixes of two sign sheets, in a different aspect ratio. Here I use only **matched neighbouring changes** across a reflection, balance their probabilities exactly, then test the transmission of one bit through a surrounding annulus. There is no estimate of a bare swap expectation from below. That distinction matters even at weak coupling.

### The finite identity

**PROVED.** Take \(s=2h,\ h\ge2\). First use two copies. A time step in each copy has kernel \(K\) between spatial fields, with site averages and the two \(M\)'s. Choose a subset \(A\) of the spatial links. In that step interchange the **upper arguments of the two convolutions** on just those links. In operator notation the step is
\[
 D_A=M^{\otimes2}P_G^{\otimes2} K^{\otimes2} S_A P_G^{\otimes2} M^{\otimes2}
\]
where \(S_A\) exchanges the indicated tensor factors. Two gauge averages keep this prescription exact even at a boundary vertex. They need not commute with \(S_A\). The product convolution does commute with it. Thus \(D_A\) is self-adjoint and has a strictly positive integral kernel, although its spectrum need not be positive. Put \(H=T^{\otimes2}\), \(W_A=H^{(h-1)/2}D_A H^{(h-1)/2}\), and
\[
 G_{AB}=\operatorname{Tr}(W_AW_B)
       =\operatorname{Tr}(D_A H^{h-1}D_B H^{h-1}),\qquad
 v_A=W_A/\sqrt{G_{AA}} .
\]
Use the real Hilbert space of self-adjoint Hilbert–Schmidt operators. Each \(G\) entry is positive by the integral and it is a Gram matrix. For the empty set and full set \(E\), \(D_\varnothing=H,\ D_E=H S_E\); the full exchange commutes with \(H\). Thus \(G_{00}=G_{EE}=(\operatorname{Tr}T^s)^2\) and \(G_{0E}=\operatorname{Tr}T^{2s}\) by tracing a permutation. Hence \(\langle v_0,v_E\rangle=b\). Empty and full both have the prescribed Wilson weights. All intermediate integrals have positive factors with the same two quaternion convolutions per link. Away from the switched arguments the action is unchanged.

There is also a **one-copy** version. Let \(E\) be the links in one centre cut and replace the swap by left multiplication by \(-1\) on \(A\subset E\), using one copy everywhere. The endpoint overlap is now \(r_1\), since the full involution commutes with \(T\). This path has two spatial dimensions instead of three. All the steps up to the endpoint test below apply to both.

For any move \(A\to B\) put the same two choices with weights \(G_{AA}^{-1/2},G_{BB}^{-1/2}\) independently into the two distinguished layers **before normalizing the joint law**. Denote the actual choice at the first layer by \(\sigma=+1,-1\), and at the reflected layer by \(\sigma'\). The four unnormalized masses are \(1,g,g,1\), with \(g=G_{AB}/\sqrt{G_{AA}G_{BB}}\in(0,1]\). Both bits are fair, and
\[
 c_{AB}=\mathbb E\sigma\sigma'=\frac{1-g}{1+g}.
\]
Cut the two ordinary arms at mirror midplanes and keep their joint data \(Y\). For simplicity take \(h\) odd so the \(h-1\) ordinary steps on each arm split equally at spatial sections. Conditional on \(Y\) the halves are independent with the same conditional mean, by the kernel integral read forwards and backwards. Thus, exactly,
\[
 u_{AB}:=\|\mathbb E(\sigma\mid Y)\|_2=\sqrt{c_{AB}},\qquad
 \angle(v_A,v_B)=2\arctan u_{AB}.                         \tag{1}
\]
For even \(h\), take \(Y\) at the two pairs of sections on either side of the two middle ordinary steps and use Cauchy–Schwarz to get \(\sqrt{c_{AB}}\le u_{AB}\) with the same norm definition. The reflected means then have equal norms and need not coincide. This inequality is what we use below. The scalar weights in this experiment can equivalently be determined by equalizing the two diagonal probabilities. No assumption of order-one probability for an unweighted defect was made.

For any path from empty to full, the unit-sphere triangle inequality gives
\[
 \arccos b\ \le\ 2\sum_{\rm moves}\arctan u_{AB}
             \ \le\ 2\sum_{\rm moves}u_{AB}.                    \tag{2}
\]
For example this follows for two successive angles by resolving both outer unit vectors along the middle one and bounding the transverse inner product from below, then iterating. Replace \(b\) by \(r_1\) on the sign path. In particular a pressure above \(1/46\) forces a total norm at least \(\tfrac12\arccos(e^{-1/46})\) on *every* swap path. There is no cancellation between moves on the right. A long path may turn back. This is a one-sided inequality, with a local positive observable in place of a signed or unbounded insertion.


### Moving a whole band at a time

**PROVED · A sufficient calculation with two types of shells.** Use a spatial axis \(x\) along the centre cut in the sign experiment. In both experiments the other two spatial axes will stay fully periodic. Write
\[
 L_{\rm box}=2s=M_0 m,\qquad M_0=64\,2^J,\quad m\ge64\ {\rm even}.
\]
Here \(L_{\rm box}\) is the fine side, unrelated to the block factor \(L\) in the cited interface. Use \(H\) and \(h=s/2\) as above. In this choice \(h\) is even and we use the inequality in (1). At stage \(k\) change all the links of \(E\) with base \(x\in[km,(k+1)m)\), after those with \(0\le x<km\). This makes **one choice for the whole band**, including the transverse torus. At the changed time step center the square in the \((t,x)\) plane at the middle of this band, with \(x=(k+1/2)m\), shifting by at most one lattice unit if necessary. The other plane of variable switching is at \(x=0\). Take the maximum norm in these two coordinates and the full transverse torus. The radii are
\[
 R_j=2^{j+1}m,\quad 0\le j\le J,\qquad R_J=L_{\rm box}/32 .
\]
For \(X_j\) keep a collar of all variable locations within three steps of radius \(R_j\). Place links at their midpoints and the site gauge averages at their sites on the special layer. The interactions have range at most two in these coordinates. Distances between collars exceed this, the binary choice is entirely inside the first collar and the two separating sections \(Y\) of the reflected experiment are outside the last. Periodic distances cause no crossing of the other arm. One may work directly with the integral for \(D_A\) with *two* Haar site variables at each vertex. The only factors using the bit are its scalar weight and the changed convolutions. They all lie inside. Conditioning on the collar separates the two sides by direct factorization.

Form in this actual balanced law
\[
 f_j=\mathbb E(\sigma\mid X_j),\qquad
 K_j f=\mathbb E[f(X_j)\mid X_{j+1}],\qquad
 q_j=\|K_j\|_{L^2_0\to L^2_0}.
\]
The mean-zero spaces use the true marginals, including the integrations on both sides of the annulus, which I call the caps. The Markov property gives \(f_{j+1}=K_j f_j\) and \(u_{AB}\le\|f_J\|_2\). In particular \(u_{AB}\le\prod_{j<J}q_j\). One can use a smaller norm on any specified subspace containing the incoming contrast, for instance functions invariant under simultaneous replica exchange and the transverse translations that preserve the experiment. One can also bound the norm of several consecutive operators together. All these norms are at most one. For the one-copy path choose a fixed representative of the centre plane when describing symmetries.

There are just two interior geometries away from one possible crossing. Let \(d=m\min(k+1/2,M_0-k-1/2)\). If \(R_{j+1}+10<d\), the annulus sees **one** switch in a circuit about its hole. Both possible positions of the moving end are inside. Call this type I. If \(R_j-10>d\), it sees **zero net** switches, type O. The rest may be counted at cost one. Indeed \(d\) is a half-integer multiple of \(m\) and all radii are multiples of \(m\), so there is at most one such annulus. To verify the geometry, intersect the distinguished time layer with a square circuit. The two intersections have different gluing precisely in I. Between circuits the gluing is constant on each of the two strips. Where all incident links agree on the gluing, absorb one site average into the other by Haar invariance, obtaining the ordinary temporal links with that identification. Equivalently keep the two averages and permute their copy names consistently on each chart. Two switches can be removed by relabelling the upper half, with the corresponding change of boundary variables. One cannot remove a single switch by this operation. Thus I for swaps is ordinary Wilson on the connected double cover of this annulus. O is two disconnected copies **in the annulus only**. For signs the change of variables is the flat centre cut on that half, and I has the centre sign through the circuit times the spatial cycle normal to the cut. The equivalences describe local weights. The caps on O can still strongly couple the copies.

If there are \(j<J\) initial I shells then \(d\le R_{j+1}+10\), so at most \(16\,2^j\) moves have this \(j\), counting both ends. At most \(64\,2^J\) moves have \(j=J\). Suppose for now the factors are at most \(q\) on I and \(p\) on O. Then
\[
 \sum u_{AB}\le64(2q)^J+
        16\sum_{j=0}^{J-1}(2q)^j p^{J-1-j}.                     \tag{3}
\]
This is why it matters which law is used. Any \(p<1\) suffices in the ordinary geometry. The gain beyond counting has to come on I, where one needs \(2q<1\). Only one power of the dilation is charged. Taking the number of microscopic plaquettes as the number of moves would give a completely different test.

**PROVED · A version allowing bad scales and growing transverse area.** It suffices to bound the *products* over each run of \(l\) consecutive I or O shells in a move by \(Bq^l\) or \(Bp^l\), respectively, with \(B\ge1\). Include the possible crossing at cost one as before. Then multiply (3) by \(B^2\). A subexponential loss in \(J\) in \(B\) is harmless for strict fixed \(2q,p<1\). For example the first \(o(J)\) layers may lose all contraction. One can alternatively use \(m=m(J,\beta)\) on a physical scale increasing with \(J\). **Choose \(J\) first, then remove the cutoff.** No uniformity in an unbounded physical side at fixed cutoff is required. For some finite \(J\) one needs twice the resulting right side below \(\arccos(e^{-1/46})\) on a sequence in the stated size range. For signs use \(\arccos(1-(1-e^{-\eta/2})/3)\) instead and match the signed estimate on that box. This is a drawing of the targets in physical units, with no quantitative identification of the S3 clock presumed.

**PROVED · Two checks on the norm.** This is maximal correlation, the supremum of absolute covariance over centered unit \(L^2\) functions on the two collars. It tensorizes with **maximum** for independent pairs. Decompose each \(L^2\) into constants and their orthogonal complement. The product conditional expectation is a tensor product, block diagonal in the subsets of nonconstant coordinates, with norms bounded by the products on those subsets. A single coordinate gives the reverse inequality. This is the reason to use this norm on a transverse torus. Product structure for Wilson columns is not claimed. In contrast, even a small nonzero log cross ratio of each identical column adds over columns. And even independent columns *conditional on a common bit* can reveal the bit with near certainty, by averaging bounded readings whose two means differ and applying the variance bound for that average. This is why I allow early shells to fail and do not tensorize after dropping the caps.

**CITED · Scope.** [2615 §§5.2–5.3](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L791) already multiplies shell contractions. Its Theorem F uses cut four-dimensional shells, arbitrary lateral pins and the count \(8^j\) for changed boundary cells. Equations (1)–(3) use two complete transverse periods, reflection in time, a particular probability law and a different count. [2685 §§1–2](drafts/push/2685-check.md#L11) checks S3 and S′ at their stated scope. They give neither \(q<1/2\) on I nor a useful uniform \(p\) on O here. In particular treating every annulus as two unaltered Wilson systems would erase the very switch under test.


### Removing the even modes exactly

**PROVED · This is the version I would attack.** Make a harmless mesh choice in the preceding sweep. Sort the spatial links by **midpoint**, using the half-open intervals between
\[
 z_k=km+(-1)^k/4,\qquad 0\le k\le M_0.
\]
The endpoints agree modulo the period. There are no ties. These boundaries replace the base-point assignment above. They move by less than two links relative to it. The margin 10, the classification by \(d\), and the count in (3) are unchanged. The map \(x\mapsto (2k+1)m-x\) exchanges the two thresholds of a move. A reflection taking a directed link to a negative one uses the inverse. Center the time coordinate at the lower endpoint \(t=0\) of the seam \(0\to1\).

Suppose the first \(j\ge1\) shells are I. In the entire inner square up through \(X_j\), reflect in this spatial midpoint and exchange the two copies on the upper side \(t\ge1\), including the upper gauge variables of the seam. Call the involution \(R\). For signs use the centre cut on the upper side. The second, fixed end of the interval is absent. Reflection changes a left interval into a right interval, and acting on the upper side complements the gluing. The two local integrals for the move are thus exchanged **without their scalar weights**. Every ordinary term is preserved, including spatial plaquettes, since the centre cut is flat or the replicas are identical. At a reversed edge simultaneous inversion preserves the convolution. In the I annuli the shared weight is invariant under simultaneous \(R\) on the two boundaries.

Take the positive density on this inner region with the bit choices given **equal coefficients**. Write \(a(x),b'(x)\) for the two integrated contributions on \(X_j=x\), and \(w(x)>0\) for the exterior integral with all the *actual* weights outside, including the other bit. Then \(a(Rx)=b'(x)\). Replace the outer cap by \((w+w\circ R)/2\). Denote this new symmetric probability law by \(\nu\), and let \(\mu\) have the equal coefficients but the old \(w\). These are auxiliary integrals computable from the same experiments. In \(\nu\) the bit is fair and its prediction at each intervening surface is odd under \(R\). Consequently
\[
 H_j(x)=\frac{a(x)-b'(x)}{a(x)+b'(x)},\qquad
 z^2:=E_\mu H_j^2=E_\nu H_j^2,\qquad
 z\le\prod_{i<j}\|K_i^\nu\|_{\mathrm{odd}} .                  \tag{4}
\]
The first equality of expectations uses evenness, and the last bound is successive conditional expectation starting at the innermost surface. Here and below a restriction to odd functions uses **the joint reflection and upper transformation**, not charge conjugation or the swap of the whole pair. No symmetry of the actual outer cap is needed.

To return to the fair experiment let the two original positive coefficients be proportional to \(1+\delta,1-\delta\). Fairness gives \(\delta=-E_\mu H_j\). The actual surface density relative to that of \(\mu\) is \((1+\delta H_j)/(1-\delta^2)\) and the actual prediction is \((H_j+\delta)/(1+\delta H_j)\). Thus
\[
 \|f_j\|_2^2=\frac{E_\mu[(H_j+\delta)^2/(1+\delta H_j)]}{1-\delta^2}
 \le \frac{z^2}{(1-z)(1-z^2)}
\]
when \(z<1\). For \(z\le1/2\) use the displayed bound and for larger \(z\) use \(\|f_j\|\le1\). In both cases \(\|f_j\|\le2z\). The cost is **one factor two for the entire run**, even when the original diagonal masses are arbitrarily unequal. Apply (3) with this extra two, the odd operator products on I, and the old centered products on O. For \(j=0\) just use the original bound. There is no change of cap between successive I steps.

**PROVED · The remaining angular problem.** For an I shell let \(\pi,\lambda\) be its inner and outer marginals under \(\nu\) and \(k(x,y)\) its joint density relative to \(\pi\otimes\lambda\). These spaces are compact at fixed lattice size. The weights are continuous and strictly positive. Put
\[
 D(x,y)=\tfrac12[k(x,y)-k(Rx,y)] .
\]
Its operator norm on all of \(L^2\) equals the odd norm in (4), by the even and odd decomposition. Always \(\|D\|\le\||D|\|\le1\), with absolute value here **entry by entry**. The second bound follows by domination by the average of the two Markov densities and Jensen's inequality. Define
\[
 B(x,x')=\int D(x,y)D(x',y)\,d\lambda(y).
\]
A concrete upper test for \(\|D\|^2\) is
\[
   \int |B(x,x')|\,l(x')\,d\pi(x')\le Q^2 l(x),\qquad l>0 .   \tag{5}
\]
Indeed use \(2|g(x)g(x')|\le g(x)^2 l(x')/l(x)+g(x')^2 l(x)/l(x')\) in the quadratic form. A trial positive \(l\) is enough, without the highest eigenfunction. The absolute value is taken **after** integrating the common boundary. This keeps cancellation between two orientations. Sharpness of (5) is not assumed. If it loses to exceptional pins, test an operator power or estimate the \(L^2\) norm itself.

### A Wilson calculation · the signs really cancel

**PROVED · Finite size, swap I.** For the square annuli above, with transverse periods divisible by four, at each fixed geometry and for all positive β outside a discrete exceptional set,
\[
                         \|D\| < \||D|\| .                 \tag{6}
\]
This holds with arbitrary strictly positive continuous symmetric cap weights. It gives **no size-independent factor**. The proof finds a negative product of signs around a rectangle in the boundary kernel. It also gives a test of any proposed positive representation of that kernel.

Use as separator the tangential links of the exact square of integer radius \(r\) times the transverse torus, and similarly at \(r'=2r\). In the I region this is legitimate in the doubled lattice described above. The seam segments are away from both ends, so the two site averages at each seam vertex there reduce to one vertical link and a private Haar integral. More explicitly the endpoint of an upper seam link and the lower one at the same vertex see the same copy assignment on every incident crossing face in that neighbourhood. In each assigned pair the two gauge variables occur only through their relative product, which has Haar measure. Use these variables also on the adjoining cap faces, retaining the assignment for the cap. The transformation \(R\) identifies the lifted links by reflection below and reflection with exchange above. Tangential square links are a separator since no elementary face meets both strict sides of a square boundary. One can use these thinner separators throughout the I run of (4), including its last surface, before the unused crossing. Equivalently, for thick collars the kernel between their facing boundaries has the same argument with the corresponding radii and positive single-end factors.

Let \(K(X,Y)\) be the annular integral with tangential data \(X,Y\), omitting factors confined to either pinned boundary. The sign of \(D\) is the sign of
\[
        d(X,Y)=K(X,Y)-K(RX,Y).
\]
Indeed the two cap integrals and the change to product marginals only multiply by positive one-variable functions invariant under \(R\). The **bare** \(d\) is real analytic in the boundary links and β by the exponential series on a finite product, odd at either end and invariant under simultaneous transverse translation \(U\) by one lattice unit. Cap translation invariance is unnecessary.

Choose \(X\) with \(RX=U^2X\) as follows. On a flat face \(x=r\) in local coordinates, at \(t=-2\), on the first lift, change one transverse \(u\)-link to \(-1\) at fixed \(u\) and at each \(v=0\bmod 4\) in the other transverse direction. Put the same pattern shifted by two at the reflected face \(x=-r\). All other inner data are identity. The square can be trivialized in the negative-time patch, and identity data extend throughout the permutation cover. Take the \(uv\) plaquette on the first face with lower \(v=0\) containing the selected link. Its normalized trace is \(-1\), whereas the reflected plaquette has \(+1\). Let \(W(Y)\) be the same plaquette trace on the outer face \(x=r'\).

**The coefficient.** Set \(n=r'-r\). In
\[
                      \int W(Y)d(X,Y)\,dY
\]
with product Haar on the outer links, all powers of β below \(4n\) vanish and the coefficient of \(\beta^{4n}\) is \(-2\,256^{-n}\). Here are the details.

* Between radii \(i,i+1\), use as graph vertices the radial links from radius \(i\) to \(i+1\). A crossing plaquette joins its two radial links. On each straight side they are neighbours along the side or along one transverse direction. At a corner one face joins the two outgoing links at that corner. Thus the graph is a subdivided square circuit (one position per outgoing link, with the two positions at each corner joined), times the transverse torus, lifted round the cut. In particular it is simple with no cycles shorter than four. No radial link belongs to any other layer. This description also follows by classifying an elementary square by the minimum and maximum of \(\max(|x|,|t|)\) on its vertices.
* Expand only the crossing weights first. By central sign change at a radial link, edges with odd powers have even incidence. If the occupied graph is a forest, successively integrate leaf links. A leaf occurs in only a power of one trace and Haar invariance gives a constant independent of both tangential fields. In particular total order below four at any layer disconnects the two boundaries after integration. Its term, summed over the remaining choices at their prescribed **layer orders**, contributes zero to the difference by reflecting the detached inner part. At total order \(4n\) the only transmitting terms have one four-cycle at each layer, no other factors from the series, and each edge used once.
* On the outside face the four measured edges must each occur again by Haar sign symmetry. They are away from corners and each has a unique crossing face into the next square. They force the straight tube over that plaquette. Integrating the four radial variables gives \(4^{-3}\) times the product of the two normalized plaquette traces. In fact successive integrations use \(\int q(AU)q(U^{-1}B)dU=q(AB)/4\) three times, then \(\int q(AUBU^{-1})dU=q(A)q(B)\). For the first identity use the covariance \(I/4\) of a uniform unit quaternion, and for the second average the rotated vector part to zero. Integrating the squared outer trace gives another \(1/4\). This leaves precisely the same test one layer in. Induction gives \(256^{-n}\) times the inner trace difference. Neither a higher power of a single face nor a disconnected vacuum term contributes to this coefficient.

Consequently the row \(d(X,\cdot)\) is nonzero outside a discrete set in β. So is the row at \(UX\). A nonzero analytic row has zero set of Haar measure zero here. For completeness, in a local rectangle of analytic coordinates, slice in the last variable. Unless the function vanishes on the rectangle, some Taylor coefficient in that variable is a nonzero analytic function of the other coordinates. Induction and the isolated zeros in one variable give the assertion by Fubini, using countably many charts and analytic continuation on the connected product. The same argument applies to the full kernel.

If the product of the two rows had constant sign almost everywhere, then so would the product of the rows at \(UX,U^2X\), with the same sign by translation. The rows at \(X,U^2X\) would have the same sign almost everywhere. They are negatives by \(RX=U^2X\). Thus two columns give opposite signs for the products. All four strict signs persist on open sets, of positive measure for any of the caps under consideration.

Finally a compact integral operator with this negative rectangle and nonzero kernel almost everywhere cannot have norm equal to its entrywise absolute kernel. For equality take real unit maximizing singular functions at the two ends. Their moduli would maximize the positive pairing, so are positive almost everywhere by the singular equations. Equality in the integral triangle inequality would factor the sign as a row sign times a column sign almost everywhere. Fubini on the open rectangle contradicts that factorization. This proves (6).

**PROVED · The cancellation survives projection to zero transverse momentum.** This matters because the actual bit cannot excite an isolated nonzero transverse momentum. Average over the group of translations of both transverse coordinates and the global exchange of copies. Write \(\Pi\) for its orthogonal average on either surface. The swap caps here have these symmetries, which commute with \(R\). The operator \(\bar D=\Pi D\Pi\) has kernel obtained by averaging in just \(Y\), by simultaneous invariance. The claim is (6) with both occurrences of \(D\) replaced by \(\bar D\), still allowing a discrete exceptional set for each fixed geometry. Use \(\bar d\) for the corresponding average of the bare difference. The multiplying cap factors remain positive and invariant. We need a new rectangle, since the previous pair of rows would project to the same row.

On the two faces at \(x=\pm r\), at \(t=-2,-4\), put one \(u\)-link per face per time at the same transverse coordinate on the first lift. All other data are identity. Take a fixed unit imaginary quaternion \(i_0\) and let \(U(a)=a+i_0\sqrt{1-a^2}\). At the first time put \(U(a),U(-a)\) on the positive and negative faces, respectively, and at the second put \(U(b_1),U(-b_1)\). Call the result \(X(a,b_1)\). Then \(R X(a,b_1)=X(-a,-b_1)\). At each of those two times use as outer test the average of all \(uv\) plaquette traces on the positive face over transverse positions and both lifts. Call the resulting two integrals against \(\bar d(X(a,b_1),Y)dY\) the vector \(I(a,b_1)\). The tests are invariant so we can use the bare tube computation. Each modified link occurs in exactly two test plaquettes on its face. Thus, with \(N=L_{\rm box}\),
\[
 I(0,0)=0,\qquad I'(0,0)=
 \frac{2}{N^2}\,256^{-n}\beta^{4n}\,\mathrm{Id}_{2}
             +O(\beta^{4n+1})
\]
as \(\beta\to0\). Differentiating the coefficients is legitimate by local analyticity. The determinant of this derivative is therefore nonzero off a discrete set. At any such β take a sufficiently small circle around the origin. The derivative lower bound and the \(o(\|(a,b_1)\|)\) remainder show that **every** row on this circle is nonzero.

Follow a semicircle. Its endpoint rows are negatives. If no negative rectangle existed, the sign of each row relative to the initial row would be constant almost everywhere in the column, by analyticity and the absence of a rectangle. That sign is locally constant along the path, by testing at any one column where both are nonzero and using continuity. This is impossible. Apply the singular-function argument above to \(\bar D\). The averaging can equivalently be done on the quotient, since these kernels act only on the invariant functions.

**Limits of the calculation.** The chosen pins can be exceedingly rare, and the nonzero series coefficient can be exceedingly small. Neither analytic continuation nor strictness gives an infrared rate. The proof uses an actual Wilson convolution throughout a tube, the unmodified spatial weights and the transverse translation of the *same* action. A similar argument can work in abelian models. Even a strict saving on the invariant sector can be too small to matter. The projected kernel still contains more than the one incoming prediction.


### A second way into the norm, in the actual Wilson action

**PROVED · A radial estimate with no constant to compute on O.** Here is a way to make the other half of the cut a problem about a sum of layer observables. It uses the conditional heat calculation of [2688 §§23, 25](drafts/push/2688.md#L1023). There is no stationary transfer in the radial variable. Use the loss of prediction variance, which telescopes even in a nonstationary geometry. The surrounding field law is essential.

Take an annulus of radii \(r,2r\) of either type with its specified caps. Use the following input to it, only when the input is nonzero. On O use the actual \(f_i\) at the inner collar divided by its \(L^2\) norm. On I use the analogous prediction of the bit in the one symmetric law of (4) for this whole run, again normalized. Denote the resulting real variable by \(F\), centered and of norm one. Write \(Y_*\) for the outer collar and \(v=\|E(F\mid Y_*)\|_2\). These are tests of specified functions. The corresponding one-step factors \(v\) can replace the operator norms in (3)–(4) by successive conditional expectation. For a zero prediction the rest of that chain costs zero.

Fit \(n\ge r/32\) intermediate disjoint collars \(S_i\) of width six (distance at most three from their middle), middles 16 steps apart and at least 16 steps from either end. For example \(r+16i\), \(1\le i\le\lfloor r/16\rfloor-1\) works for \(r\ge128\). Let \(g_i=E(F\mid S_i)\) and let \(g_{n+1}=E(F\mid Y_*)\). The Markov property gives
\[
 d_i=\|g_i\|^2-\|g_{i+1}\|^2=\|g_i-g_{i+1}\|^2,\qquad
 \sum_{i=1}^n d_i\le1-v^2 .
\]
On these collars use ordinary links, or their lifts, joining the two local site variables as above. The neighbouring faces are all Wilson faces. Given the complement of \(S_i\), smooth \(g_i\) for time \(1/(18\beta)\) by its own conditional Langevin heat. Call the result \(h_i\). For \(\beta>0\), with unit quaternion tangent lengths,
\[
 E(h_i\mid S_i^c)=E(g_i\mid S_i^c),\qquad
 E\sum_e|\nabla_e h_i|^2\le18\beta\, d_i .                  \tag{7}
\]
The gradients include the neighbours on which the heat kernel depends. They have disjoint lists for distinct \(i\).

For clarity, with outside data \(y\), negative log weight \(V_y\) and heat \(Q_t=\exp[t(\Delta-\nabla V_y\cdot\nabla)]\), the invariant measure gives the first identity by integration by parts. For \(a_y=\operatorname{Var}(g_i\mid y)\), the integrated gradient energy through time \(t\) is at most \(a_y/2\) by differentiating the squared centered norm. The energy is decreasing by self-adjointness, so the final internal energy is at most \(a_y/(2t)\). The mixed Hessian between the two sets has operator norm at most \(18\beta\). A link is in at most six faces, with three other links each and mixed derivatives bounded by β by multiplicativity of the quaternion norm. Apply the row and column sum bound to the matrix of block norms. The same count applies on the double cover. Differentiating the heat equation in the exterior variables gives the integral of
\(-Q_{t-u}[(\nabla_y\nabla V_y)\nabla Q_u g_i]\)
from zero to \(t\). The initial function has no exterior dependence. This is Duhamel's formula on a compact product, obtained also by differentiating the smooth heat equation and solving the inhomogeneous problem with zero initial data. Contraction and Cauchy–Schwarz give outside energy at most \((18\beta)^2 t a_y/2\). Insert the chosen time and average. The exterior contains the next collar, so \(E a_y\le E|g_i-g_{i+1}|^2\), proving (7).

Consequently the particular average \(H_r=n^{-1}\sum h_i\) satisfies
\[
        \operatorname{Var} H_r\ge v^2,\qquad
        \mathcal D(H_r):=E\sum_e|\nabla_e H_r|^2
                     \le (18\beta/n^2)(1-v^2).               \tag{8}
\]
In fact each \(h_i\) has exactly the same prediction on \(Y_*\) as \(F\), and zero mean. This removes the approximation error of smoothing. Disjoint gradient lists give the other assertion. The argument uses the local four-link potential, including the *spatial* plaquettes, even where the copies change places. For a hidden-field perturbation the conditional generator after eliminating that field need not have this stencil or Hessian. For periodic unequal plaquette couplings the worst coupling enters (7), and the translation argument for (6) can also fail. This is where the examples in [2668 §2.12, especially Theorem 15](drafts/push/2668.md#L658), [2672 §6c](drafts/push/2672.md#L1040) and [2688 §25](drafts/push/2688.md#L1200) matter. The transfer and positivity statements alone do not discriminate.

**PROVED · Consequence.** A bound on this one class of averages
\[
                     \operatorname{Var} H_r\le
                 C\,\frac{n^2}{18\beta}\,\mathcal D(H_r)      \tag{9}
\]
gives \(v\le\sqrt{C/(1+C)}\). Any finite uniform \(C\) suffices on O. On I this particular sufficient estimate would need \(C<1/3\) or additional savings. A statement about a single smoothed collar with \(n\) in place of \(n^2\) in (9) for its variance would also suffice after averaging the inequalities, by Jensen. I have no reason to assume a bound over every function of a four-dimensional torus. In particular a slowly moving global topological variable need not overlap \(H_r\).


## Which estimate a massless field breaks

**PROVED · The I estimate alone fails for a propagating photon control.** The distinction from simply citing a hot box is that the following uses **only the middle half of the moves**, where there are no O shells. Even the product bound on the actual odd predictions, through these I shells, would be wrong in this example.

Use real link potentials with action
\[
 \tfrac12\sum_{\square}(dA)^2+
 \tfrac{\mu^2}2\sum_{\rm links} A^2,\qquad \mu=1/L_{\rm box},
\]
on the same four-torus. This is a Gaussian vector field with a vanishing Proca regulator, used as a control. There is no claim that it is compact Wilson U(1). Write \(N=L_{\rm box}\). The transfer has exactly the form used in the sweep, with \(K\) unit-variance Gaussian convolution and \(P_G\) replaced on each side by averaging under the gradient of independent site Gaussians of variance \(1/(2\mu^2)\). The difference of the two site fields has variance \(1/\mu^2\), giving the temporal link integral. \(M\) supplies half the spatial action including the mass. The two averages commute with \(K\) and are self-adjoint. They need not be projections for the Gram argument. The reflection, independent upper exchange, locality with the auxiliary variables retained, and (1)–(4) all apply. Inside the seam charts the pair of averages can be joined by the same difference rule.

Take bands \(A,B\) ending at \(N/4,3N/4\), with the quarter-step convention above. Every intervening move has \(d>R_J+10\). If the I product is at most \(B_J q^J\) with \(2q<1\) and \(\log B_J=o(J)\), the angle between these two vectors is at most \(2 M_0 B_J q^J\) by (1),(2),(4) with the factor two for the actual law and \(M_0/2\) moves. This tends to zero.

Here is a uniform positive lower bound on that angle. Project onto the \(v\)-component of the spatial potential, constant in \(v\) and in one real normalized Fourier mode of frequency \(2\pi k/N\) in \(u\), for a sufficiently large **fixed** positive integer \(k\). This component is orthogonal to gradients. Its two curl terms give just its \(x\)-difference and \(u\)-difference, since cross terms with a \(v\)-difference sum to zero. It remains a separate factor even in every partial gluing, which depends on \(x\) alone for this component. Its temporal transfer is scalar Gaussian, with squared mass
\[
       \omega^2=N^{-2}+4\sin^2(\pi k/N).
\]
In the two copies use sum and difference coordinates normalized by \(\sqrt 2\). The difference is a field on the \((t,x)\) torus with minus signs on precisely the interchanged temporal edges. Other independent factors can only decrease the normalized Gram overlap by Cauchy–Schwarz. This really is a transverse wave. For \(x\)-momentum \(p\) the time recurrence away from a source is \(2\cosh E=2+\omega^2+4\sin^2(p/2)\), with energies tending to zero at small momenta. At \(k\ne0\) the \(uv\) curvature sees the wave. The same argument applies if this sector is a spectator in a product and the swap reads **all** fields.

On this scalar factor split each ordinary middle temporal bond into two Gaussian increments of variance \(1/2\) and condition on their midpoint. With \(h\) even there is a middle bond in each ordinary arm. Their midpoint arrays are a reflection cut. In a matched experiment \(AA\) the density there is the square of the half-integral divided by its integral, by reflection, and similarly for \(BB\). Hence the affinity (integral of the square root of the product) of those laws equals the normalized Gram entry for this factor. The midpoint values given site values are the averages of the neighbours plus independent variance \(1/4\) noise.

Choose \(f\) a nonnegative unit \(\ell^2\) sample of a fixed smooth nonzero bump supported in \([7/16,9/16]\) of the \(x\)-period. Thus \(\|f\|_\infty\le C/\sqrt N\) and \(\sum|\nabla f|^2\le C/N^2\) by bounded derivative and the lower bound on a subinterval. Let \(X,Y\) here denote the two midpoint fields paired with \(f\). I claim that for large \(N\),
\[
   E_{AA}XY\ge c_k N,\quad E_{BB}XY\le-c_k N,\qquad
   E X^2+E Y^2\le C_k N
                                                               \tag{10}
\]
in the respective laws. In particular the two measurement laws cannot become equal.

To see this, write the covariance on sites as the integral with weight \(e^{-\omega^2 w}\,dw\) of the signed nearest-neighbour heat kernel with unit rate in each directed edge. This is the inverse by differentiation, since the signed Laplacian is a sum of squared differences. Expanding the exponential gives ordinary independent walks in \(x,t\) with the product of signs of the traversed bonds. For the four pairs entering the midpoint average the time separations \(l\) are \(h,h\pm1\) modulo \(s=2h\). From one time arm to the other the number of passages over the two distinguished layers is odd. If the \(x\)-walk stays in \([3N/8,5N/8]\), all these signs are plus for \(AA\) and their product is minus for \(BB\). In each case the desired signed lower bound at time \(w\) is the ordinary time kernel at \(l\) times at least \(1-Cw/N^2\). Indeed \(\langle f,e^{w\Delta_x}f\rangle\ge1-w\|\nabla f\|^2\). Paths leaving the interval cost at most twice \(\|f\|_1\|f\|_\infty\) times the worst exit probability starting on the support. This is \(O(w/N^2)\) by stopping the lifted walk at displacement \(N/16\) (up to rounding) and using its squared displacement minus \(2w\) martingale. Time and space walks are independent before attaching signs.

For the time kernel its weighted integral is
\[
 G_l=\frac{e^{-\alpha l}+e^{-\alpha(s-l)}}{2\sinh\alpha\,(1-e^{-\alpha s})},
 \qquad 2\cosh\alpha=2+\omega^2,\quad 0\le l\le s .
\]
The formula follows by summing the geometric images of the decaying solution of the stated recurrence with a unit source. The integral with an extra \(w\) is \(-\partial_{\omega^2}G_l\). Put \(a=\sqrt{1+4\pi^2 k^2}\). Since \(N\alpha\to a\), \(G_l/N\) has a strictly positive finite limit for \(l=h,h\pm1\), and \(G_0/N\) is bounded. Logarithmic differentiation using \(d\alpha/d\omega^2=1/(2\sinh\alpha)\) gives
\[
 \frac{-\partial_{\omega^2}\log G_l}{N^2}
 \ \longrightarrow\ \frac{1}{2a}
       \left(\frac14+\frac1a+\frac{1}{2(e^{a/2}-1)}\right).
\]
Choose \(k\) so the right side times the previous absolute \(C\) is below \(1/2\). This proves the cross bounds. Diagonal variances follow by dropping signs and using \(G_0+1/4\). This proves (10).

Of the two variables \((X+Y)/\sqrt N,(X-Y)/\sqrt N\), at least one has variances differing between the laws by a fixed positive amount, by subtraction. Both variances are bounded, so the expectations of its cosine differ by a fixed positive amount by the centered Gaussian formula \(e^{-\operatorname{Var}/2}\). For any bounded-by-one test this difference is at most \(2\sqrt{1-\mathrm{affinity}^2}\) by Cauchy–Schwarz on the sum and difference of the square roots of the densities. The angle therefore stays bounded below independently of \(J\) at sufficiently large \(N\). This contradicts the middle-only bound. In this control a large enough gain on the odd shell is impossible even if the endpoint inference on O is never used.

**PROVED · Different failure at the ends.** For a simple check of the opposite logical direction take ferromagnetic Ising spins in four dimensions with weight 1 per agreeing bond, \(\exp(-N^6)\) per disagreeing bond, and two copies with partial swaps of the temporal bonds by whole \(x\)-bands. Use site exchange instead of link exchange. For any pair of partial layers, the combined graph is connected if a layer is mixed. Indeed each ordinary arm is connected within each replica, and straight and exchanged bonds on one interface join all four pieces. At \(00\) and \(EE\) there are two components and at \(0E\) one. Thus the matched masses tend uniformly to 2 for mixed layers, to 4 at the two endpoints, with total error at most \(2^{2sN^3}e^{-N^6}\). Middle angles vanish, but the very first move has \(g\to1/\sqrt2\) and **only O shells**. Its posterior cannot contract by any uniform \(p<1\) over \(J\) shells as \(J\) grows. For the I prediction version the symmetrized inner choices on a mixed-to-mixed move have identical two constant configurations on their outer surface at zero cost. More explicitly, the interior containing a mixed layer connects both replicas on both sides, and exterior components all meet its surface. The two allowed all-equal assignments are invariant under \(R\). Both numerator coefficients in \(H_j\) agree on these assignments up to the same exponentially small absolute error. The symmetrized exterior gives the other assignments only exponentially small total joint weight by the same count, with actual scalar weights bounded since both diagonal masses tend to 2. Hence \(\|H_j\|_{L^2(\nu)}\) is exponentially small for every nonempty I run. This example concerns the **unnormalized incoming bit**, not the full odd norm at every radius. It illustrates why a statement about the bulk of the sweep alone can miss coexistence. It is a size-dependent control, not a fixed pure gauge action.


## A quantitative test for the next calculation

**PROVED · Turning the norm into decisions on sets.** For one step of (4) take \(f\) to be the incoming prediction divided by its norm, \(v=\|K^\nu f\|\), \(g=K^\nu f/v\) where both denominators are nonzero. Thus \(E f^2=E g^2=1,\ E fg=v\). For a zero step the transmission is already zero. With the actual joint distribution of the two collars in \(\nu\), put
\[
 A_t=\{f^2>t\},\quad B_t=\{g^2>t\},\quad
 T_*=\int_0^\infty
  \big[\Pr(A_t,B_t,fg>0)-\Pr(A_t,B_t,fg<0)\big]\,dt .
\]
The sign of each decision is known from the two *inner* partition integrals with equal coefficients, before integrating the outer cap. Its size can be computed in the same inner integral, with the normalizing second moment taken in the specified law. In particular these are decisions on the same bit. Then
\[
               v\le \tfrac13+\tfrac43 T_* .                    \tag{11}
\]
Indeed, for \(a\ge b_0\ge0\) and \(\epsilon=\pm1\),
\[
 \epsilon a b_0\le (a^2+b_0^2)/6+(4/3)\epsilon b_0^2 .
\]
Six times the slack is \((a-3b_0)^2\) for agreement, \((a-b_0)(a+7b_0)\) for disagreement. Use the larger and smaller absolute readings, and integrate the nested indicators to get the smaller square. This proves (11) with **no count of levels and no area factor**. One can equally bound \(T_*\) by \(c\) by showing that the signed probability in brackets is at most \(c\sqrt{\Pr(A_t)\Pr(B_t)}\) at every \(t\), then using Cauchy–Schwarz. The integrated test tolerates failures at individual thresholds.

The \(1/8\) test below has a sharp limitation. Let \(g\) be a fair sign, and independently take \(f/g=1/3,3,-1\) with probabilities \(27/32,3/32,2/32\). The norms are one, \(E[f\mid g]=g/2\), and \(T_*=1/8\). All pointwise slacks vanish. Even the posterior restriction by itself allows this example. Generate a fair bit conditional on \(f\) with mean \(f/3\), independently of \(g\) given \(f\). Normalizing the successive predictions recovers \(f,g\). This is an abstract extremizer, with no assertion of Wilson realizability.

**PROVED · A loss budget for using (11).** In a nonzero I run set
\[
 t_i=\tfrac13+\tfrac43 T_{*,i},\qquad
 z\le\prod_{i<j} v_i\le
 \left(\tfrac13+\frac{4}{3j}\sum_{i<j}T_{*,i}\right)^j .     \tag{12}
\]
This uses the geometric–arithmetic mean inequality on nonnegative \(t_i\). If
\(\sum_{i<j}T_{*,i}\le (1/8-\epsilon)j+e_J,\ e_J\ge0,\ e_J=o(J)\)
for a fixed \(0<\epsilon<1/8\), take \(q=1/2-4\epsilon/3\) and \(B_J=\exp(4e_J/(3q))\) in (3), since \((1+x/j)^j\le e^x\). A zero transmission needs no test. There is no assertion that a small \(v\) implies this test. A second, sometimes better upper bound follows by subtracting the exact expected pointwise slack in (11). A substantial excess of nearly equal positive readings can make (11) poor.


## The three briefs in order

**ARGUED · Common convention for the first two.** Use the swap path, midpoint assignment and actual caps above. For each large integer \(J\) take an unbounded subsequence of the allowed β in the one-coupling interface. Write \(d_\beta=L^{K(\beta)}\). Start with \(m\) the next even integer at least \(\max(64,(J+1)^2 d_\beta)\). More generally the two workers may choose the **same** \(m\) between that value and twice it. This polynomial in \(J\) is my choice to let an early part of the run absorb growth in transverse area. Neither it nor the constants 64 and 32 are physical predictions. Demand the estimates on the same boxes. A bound for all sufficiently large β with a threshold depending on \(J\) would do. A theorem with explicit constants on just one \(J\) meeting (3) wins immediately. This is a search for sufficient estimates. There is no converse from a gap to these particular estimates.

### 1 · Bound agreement on successive square boundaries of the double cover

**GUESS I.** For some \(\epsilon>0\) and \(0\le e_J=o(J)\), independent of β and the move, on every nonzero I run prove or refute
\[
          \sum_{i<j} T_{*,i}\ \le\ (1/8-\epsilon)j+e_J.       \tag{I}
\]
Use the one symmetrized law for this entire run. Normalize the two readings as in (11) at each step. If \(s_i\) is the expected slack of the scalar inequality in (11), it is sufficient to get the same bound after replacing each \(T_{*,i}\) by \(T_{*,i}-3s_i/4\). That last version just tests the mean of the actual \(v_i\). Prefer a genuine bound on the two signed set probabilities. Even the stronger assertion about all odd functions is a means to this goal only.

**ARGUED · Why first.** A field that survives in the interior can be neutral under every ordinary centre test. Here its transverse fluctuations affect two different positive integrals, with the local seam cost divided out. The Gaussian calculation above contradicts even the resulting I rate. Seek a quantitative loss in propagating **orientation** in a common fluctuating non-Abelian background. The Wilson spatial faces couple transverse plaquette orientations through the same links as the radial transport. A free Maxwell polarization has no such random color rotation. Rotation of a single open color by itself proves nothing for an invariant function. The calculation (6) exhibits cancellation after the invariant projection, (11) specifies how much has to remain in the measure seen by the bit, and (3) gives its payoff.

**First work, including the next two sessions.** The change from an endpoint trace to (1)–(4), the tube and projection calculation (6), the two controls and the set calculation (11)–(12) are my first step. Next separate the two probabilities at every threshold into centre and continuous parts. Write a link on the cover as \(s_e U_e\) by choosing one lift of each adjoint link. Fixing the latter leaves signs with exact weights \(\prod_p\exp(\beta q(U_p)\prod_{e\in p}s_e)\) in the annulus, and the original cap factors. This follows face by face. Keep the signs **on both surfaces** until the subtraction is made. For a signed indicator \(a_t=1_{A_t}\operatorname{sgn}f\) and \(b_t\) defined likewise, condition on all adjoint links. Tabulate the two terms
\[
 \int E[E(a_t\mid{\rm Ad})E(b_t\mid{\rm Ad})]\,dt,\qquad
 \int E[\operatorname{Cov}(a_t,b_t\mid{\rm Ad})]\,dt .        \tag{13}
\]
Their sum is exact by conditioning. In parallel try (5) on the projected kernel for **blocks** of shells. For each attempted upper bound keep the comparison after replacing the signed kernel by its absolute value alongside it. A gain that is lost on taking absolute values needs a surviving signed calculation.

**Stop test.** By session two require an inequality for (13) retaining the actual cap weights, or a bounded trial weight in (5) with a saving on a positive fraction of the weighted rows, independent of transverse multiplicity. A bound from the sign sum alone which leaves the first term at one fails even on adjoint readings. An absolute loss proportional to the inverse number of plaquettes, or a gain only from fixing the rare pins of (6), kills that implementation. A lower witness to (I) must use the incoming bit and violate the rate by order \(J\) along arbitrarily large \(J\). A slow, unrelated singular function kills only the stronger operator route. If (I) fails, retain (4) and test for loss in normalization at the first surface or in several steps together. Do not keep computing strong-coupling coefficients.

### 2 · Make the ordinary annulus lose a fraction of a particular fluctuation

**GUESS O.** With the actual balanced law, use the precise smoothed \(H_r\) of (7)–(9) on an O shell. Prove or refute that for a fixed finite \(C\), (9) holds except at \(o(J)\) shells per move, uniformly in the moves and the qualifying β. Ignore a zero prediction from then on. This is a quadratic inequality for one family of functions of intermediate links. There is no assumed lower bound on the first excited energy, no requirement on a Wilson loop of arbitrary shape, and no demand for a Poincaré constant on the whole field space.

**ARGUED · Why.** The case \(j=0\) cannot be paid for by improving I. A macroscopically readable sector, including a mixture of ordered phases with a second eigenvalue tending to the first, need not have a propagating massless particle. Such a sector can remember the bit across the ordinary annulus with almost no local variation. The proposed input is a detectable response to Wilson link noise in the actual invariant observable. It need not exclude a free photon on its own. The nearly frozen control explains what this half is meant to exclude. Equations (7)–(9) remove the need for a sharp dynamical constant and the need to impose arbitrary boundary data.

**PROVED · First test.** Freeze the complement of the open annular region between the two end collars, keeping every gradient in (8) inside. Let \(Q_t^{\rm ann}\) be conditional Wilson Langevin heat on that region, averaged over the actual exterior in inner products. For \(t=n^2/(18\beta)\), it suffices that
\[
 \langle H_r,(1-Q_t^{\rm ann})H_r\rangle
                       \ge \delta\operatorname{Var}H_r       \tag{14}
\]
with any fixed positive \(\delta\). Indeed the left side is at most \(t\mathcal D(H_r)\) by integration of the decreasing heat energy or \(1-e^{-x}\le x\). This gives (9) with \(C=1/\delta\). In stationary conditional evolution the left side is half the mean squared change. It is at most the expected conditional variance given the exterior, by positivity of the conditional semigroup. Thus (14) is a stronger test with an immediate static obstruction.

**First two sessions and stop test.** Bound the share of the variance left after fixing the exterior, first in the end move and then with both ends enclosed. Use the product Wilson law in the interior only, retaining the joint exterior law. Compare against the massive Gaussian regression on the same shell, including its transverse zero mode, and a mixture of two ordered phases. If the static share goes to zero, kill (14) on that family. If the proposed heat proof loses a factor diverging with \(r\), β or \(N/r\), or would also certify the frozen example by stencil and tensorization alone, release the worker after two sessions. The direct target (9) survives failure of (14). A divergent quotient \(18\beta\operatorname{Var}H_r/(n^2\mathcal D(H_r))\) on a positive fraction of the steps in actual O runs would defeat the stated uniform target. No polynomial mixing assertion for all observables should be substituted.

**PROVED · Joint payoff.** From O take \(p=\sqrt{C/(1+C)}<1\) and charge \(p^{-o(J)}\) for missing steps (increase \(C\) to at least 1). Combine with (12) in (3) and the single factor two from (4). If \(B_J\ge1\) dominates the two subexponential prefactors, then
\[
  \arccos b\le 4 B_J^2
     \left[64(2q)^J+16\sum_{j=0}^{J-1}(2q)^j p^{J-1-j}\right].   \tag{15}
\]
The sum is at most \(J\max(2q,p)^{J-1}\). Hence some **fixed** \(J\) works, giving \(s\le A d_\beta\) for a fixed finite \(A\) on that subsequence. This is the finite part of the recommendation. For scale only, if one could take \(q=1/4,p=1/2,B_J=1,J=14\), the right side is \(4(64+32J)2^{-J}=1/8\). Then \(b\ge1-1/128=127/128>46/47\ge e^{-1/46}\), by the elementary cosine and exponential bounds. These are illustrative numbers only.


### 3 · Try to erase the position of a single centre sheet by noncommuting holonomies

**ARGUED · Insurance for 2698.** Use the single-cut version of the same experiment, with the cut in direction \(u\) and its moving boundary in \(x\). It still needs the sign-path version of O and the signed pressure estimate on the resulting boxes, with a common fixed margin \(\eta>0\). It is worth trying because a flat connection here has a specifically non-Abelian way to forget an orientation. Ordinary periodic flat fields on a swap cover have no required anticommuting pair. I would run this with much less time than the swap calculation.

**PROVED · First step.** On an I outer square use tangential data on its surface, as in the thin separator construction for (6). At a base point on the lower ray \(x=0,t=-r'\) in local coordinates, let \(A\) be the holonomy around that square and \(B\) around a full \(u\)-period. Keep the other transverse coordinate fixed. Reflection with the upper centre cut takes \((A,B)\) to \((A^{-1},B)\). The angular loop uses no \(u\)-links, and the \(u\)-loop is below the seam. A change of the gauge at the base point conjugates both. The same transformation rules hold if one first runs gradient descent on the surface with energy \(\sum_p(1-\xi_p q(U_p))\), where \(\xi_p\) are the prescribed face signs. The cut and reflection together preserve this energy and the product metric. The smooth equivariant flow on the compact group product is invertible at every finite time.

The angular circle times the \(u\)-circle has sign product \(-1\). If its area in faces is \(a_0\) and its signed energy is \(S\), then in quaternion lengths
\[
 \|1+ABA^{-1}B^{-1}\|\le \sqrt{2a_0 S}.                      \tag{16}
\]
Cut open the two circles to a rectangle based at the loop origin. Its boundary word is the commutator up to orientation. Build the rectangle one row of faces at a time and one face at a time within each row. Each new boundary replaces a connected old edge path by the rest of a face. Transporting to the origin expresses the change as a conjugated face word or its inverse. The central signs multiply to \(-1\). Apply \(\|1-UV\|\le\|1-U\|+\|1-V\|\), then \(\|1-U\|^2=2(1-q(U))\) and Cauchy–Schwarz. This proves (16) also on a flowed configuration.

At zero energy \(BA B^{-1}=-A=A^{-1}\), since invariance of trace forces \(q(A)=0\). Such a surface exists. Put constant anticommuting unit imaginary quaternions on the links of one cut in each circle, identity elsewhere, at all values of the remaining coordinate. The unique negative crossing per two-torus can be placed at the prescribed seam. In an abelian field the left side of (16) is always 2. For any \(A,B\) in SU(2),
\[
 \|BA B^{-1}-A^{-1}\|\le \|1+ABA^{-1}B^{-1}\|.
\]
The right side equals \(\|BA B^{-1}+A\|\), and replacing \(+A\) by \(-A^{-1}\) removes just the scalar part of that sum. Thus a conjugation-invariant, reflection-odd statistic of this pair is zero on the flat set and quantitatively small near it if it is regular. Other data, e.g. a third holonomy or the spatial distribution of curvature, have not been eliminated.

**GUESS · Exact target.** In a sign I step with the same law convention as (4) let \(h=K^\nu f\) for the normalized incoming bit, with **no** division by its outgoing norm. Use the pair above after flow for time \((r')^2/64\) in unit link metric. Let \(\psi(A,B)=E_\nu[h\mid A,B]\). It is invariant under simultaneous conjugation and odd under \(A\mapsto A^{-1}\), by the two symmetries. At each finite geometry one may use a smooth version, since the flow is a diffeomorphism, the two loop products have private links, and the cap densities are smooth and positive. Take \(L(B)\) to be the Lipschitz constant of \(\psi(\cdot,B)\) in chord distance. Prove or refute on all but \(o(J)\) I steps per move
\[
 E_\nu[(h-\psi)^2]+\tfrac14 E_\nu\!\left[
 L(B)^2\,\|1+ABA^{-1}B^{-1}\|^2\right] \le (1/2-\gamma)^2,
                       \qquad 0<\gamma<1/2.                   \tag{17}
\]
Indeed \(2|\psi|=|\psi(BA B^{-1},B)-\psi(A^{-1},B)|\), so (17) bounds \(v^2\) by orthogonality. One can use the thin surfaces for I and transfer to the thick O collars across the unused crossing. This gives (15) for \(r_1\) with the different angular target stated after (3). The required new input is concentration **and regularity of the conditional response**, with the part invisible to a pair accounted for. Bare small plaquette energy at large β is entirely inadequate in (16).

**Two-session test.** Compute the orthogonal residual before optimizing the flow. Use all transverse translates of the chosen pair as separate readings of the same \(h\). For two such projections \(\psi_1,\psi_2\) of equal norm, \(\|h-\psi_1\|^2\ge\|\psi_1-\psi_2\|^2/4\) by the triangle inequality and symmetry. Also \(\|h\|^2=\langle f,h\rangle\) can be bounded below by the squared covariance of \(f\) with any centered unit outer test. A residual already at \(1/4\), or a regularity cost above the budget, defeats the single-step version. Require a uniform argument for a nontrivial share of the variance or a bound on the residual by the second session. Stop if the only small term is the flat-set calculation or if the flow estimate grows like the microscopic area. A failure of this particular two-loop projection leaves the cheap-vortex question open.


## What to keep running

**ARGUED · Decisions for the remaining allowance.** These are proposed reallocations. I did not change jobs. The [findings index](drafts/push/README.md) is the map. In particular items [18](drafts/push/README.md#L48) and [31](drafts/push/README.md#L95) motivate a photon test and the signed alternative. [32](drafts/push/README.md#L102) needs a cost of removing the twist. [34](drafts/push/README.md#L111) makes the exact spatial interaction relevant. None provides the intermediate-scale numerical inequality used here.

| Running line | Decision and reason |
|---|---|
| [2695 §§35, 39, 54](drafts/2695-now.md#L1303) | **Two more sessions** on the last proposal, integrating adjacent time columns with the same spatial staples before comparing signed and long closures. The perturbation estimate preserves a margin supplied from elsewhere. It does not produce one, and comparison at every expansion order can be defeated by negligible orders. |
| [2696 §§14, 23–25, 29.3](drafts/2696-now.md#L1368) | **Move to 1**, keeping the continuous field in (13). Even success in erasing a parity report on zero winding can leave the within-report mixedness in (29) untouched. Stop enlarging exact finite local parity representations. |
| [2697 brief](record/FINISH.md#L2805) | **Keep its short independent attempt** if available. Count \(D_{\rm tw}\le12\) as evidence for a method only if it identifies a term that can be reduced further. The target for doubling needs a margin below \(\log(7/6)\) and the correction \(16F-F(2N)\). No result presumed. |
| [2698 brief](record/FINISH.md#L2806) | **Keep**, with priority over more perturbative work on the signed pressure. Require the same physical size and cutoff sequence as the pressure bound. Try 3 if its independent route stalls. No result presumed. |
| [2690 §§109–110, 115, 121–123](drafts/push/2690.md#L14843) | **Stop deriving entrances.** Authorize just the two-session search below for actual constants. The ordinary half-shift test still needs short-time heat and control over the relevant sectors. The propagating example in §123 is a warning against dropping electric data. |
| [2694 §§31, 34–35](drafts/2694-now.md#L3582) | **Park** the mirror test, and avoid a duplicate restart of 2693. The mixed example has a propagating photon despite the small reading. The terminating threshold search does not supply its missing physical input. |
| [2682 §§513–516](drafts/push/2682-one-slice.md#L1182) | **Stop as a separate search**, transfer its force and noise methods to 2. The single-slice sensitivity test is valuable. The charged inference and the relevant noise response in (1411)–(1415) still have hypotheses that a new detector alone will not prove. |

**CITED · Older scope.** I used the [assignment ledger](record/FINISH.md#L2729) and the [2668 survey, table and limitations](drafts/push/2668-survey.md#L21) for the older work. The following judgments concern the last identifiable tasks, with no certification or inference of failure from unavailable later sessions.

| Older line | ARGUED · Decision and reason |
|---|---|
| [2621](record/FINISH.md#L2729) | **Merge** integrated signed response (541) into the short 2695 test only if it controls a term after the subtraction. Drop the pointwise version. |
| [2633](record/FINISH.md#L2741) | **Park** the coupled O(4) sheets. A box on the anisotropic face would still need transport to the isotropic trajectory. |
| [2636](record/FINISH.md#L2744) | **Stop** the reread. A bound on the top-density variation (397)–(399) is a real target, but the missing order-one estimate is no easier to test than (9). |
| [2638](record/FINISH.md#L2746) | **Merge** the integrated speed comparison (414)–(415) with 2621. Pay separately only for a strict improvement that changes the accessible scale on the common trajectory. |
| [2654](record/FINISH.md#L2762) | **Park** the broad search. Reopen for an actual bound on (910) or (1618) with the diagonal reflection cases justified. |
| [2663](record/FINISH.md#L2771) | **Park** the thin-to-square continuation. Deleting a strip at the join in §114 needs a quantitative cost at the difficult shape. The thin torus alone cannot supply it. |
| [2681](record/FINISH.md#L2789) | **Stop** the general monotone search. Restart only with a signed change per scale that can be tested against a propagating field. |
| [2683](record/FINISH.md#L2791) | **Stop** the open call for another direction. Use the time for a different derivation of one consequential estimate. |

## How to spend 120 sessions

**ARGUED · Six concurrent assignments with a ceiling of twenty 45-minute sessions each.** That is fifteen hours of wall time at full concurrency, leaving room for handoffs before 23:00 UTC on 29 December if started promptly. The extra independently paced 2697 attempt is outside this allocation. No new account, purchase or external communication is needed.

| Assignment | First two sessions, including a decision | Up to eighteen more only after a positive test |
|---|---|---|
| 1 | 2696 on the two terms of (13), starting with the adjoint term | Prove the integrated inequality with an explicit loss budget over the actual runs. |
| 2 | Attack 1 independently through (5) and the projected kernel, retaining both orientations | Block several shells, compare against the two-cap weights and bound the exceptional rows in \(L^2\). |
| 3 | Attack 2 on the static obstruction to (14), using the force calculation from 2682 | Develop (9) on the specific collar averages. Send any useful gain on I to assignment 1. |
| 4 | 2698 on (16)–(17) or its own more advanced same-size vortex mechanism | On success handle the sign version of O and check compatibility with the signed margin. Release if neither side has a mechanism. |
| 5 | 2695 on integrated column cancellation | Keep only for a bound on the unperturbed ratio. Otherwise try the change in the two terms of (13) under exact integration of a shared spatial staple. |
| 6 | 2690 on a numerical inequality with hypotheses actually proved at the same size, or an early exit | Use a different derivation, e.g. cut the two-copy integral into quadrants and contract in the transverse direction. Try to falsify the surviving bound in an invariant low mode before using it. |

At each two-session decision require the exact remaining factor, its dependence on β, radius and transverse size, and the control it fails on. If a test fails, move that capacity to a surviving calculation with a separate named unknown. If no estimate survives, spend the next pair constructing a counterexample to the **specific** lost inference, with the true caps or a proved comparison to them. Do not fund a general search for more countermodels. Use the later sparse sessions on the first inequality that survives, followed by a different derivation and kernel checks where available. A repeat run of the same method would not supply an independent check.


## Status of the evidence

**PROVED** in this note means a written argument at the stated finite or conditional scope. **CITED** identifies an input or an author's reported scope in the supplied material. A source marked author-only there remains so. The only external statement used to frame the goal is the cited Clay problem. The calculations here are analytic, with no Monte Carlo or floating-point inference. [BandChecks.lean](work/BandChecks.lean) records elementary Boolean and rational checks for the rectangle, three cuts, (11) and the illustrative budget. **Unrun** because Lean is unavailable here. No kernel verification is claimed for that file or the analytic arguments.

**FAILED · Uniform step.** I cannot turn the nonzero finite coefficient in (6) into a saving on a fixed fraction of the actual measure, or prove (I), (9) uniformly, (17), or a compatible signed pressure margin. These failures leave the proposed methods open. They give no impossibility theorem for Wilson theory.

RESULT: Plan complete. Try the double-cover agreement bound first and the ordinary collar variance bound alongside it. The finite reduction and two distinct failure tests are written out. The uniform Wilson estimates and the mass gap remain open.
