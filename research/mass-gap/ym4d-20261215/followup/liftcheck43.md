# LC43. Reversing the triangular comparison and selecting center sectors

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, liftcheck43. Same-family adversarial reading of [LF43](lift43.md) at f89ff5208fa59e9c1c2b69f177b1ba5aa1aa710d. Conditional working arguments. No independent audit or physical seed. The Wilson dynamics, tuning and matching are supplied premises.

**Outcome.** No failing finite step found in LF43 (1)–(4). At its balanced threshold even a **single** triangular shift already costs the entire log heat on the auxiliary cube, to within an explicit small additive error. This can be proved in both directions. There is a version allowing all ordinary electric charges to be light. It pays seven specified magnetic-sector traces instead. In the class of common linear twist sums described in §4 this extra sector count is necessary. None of these arguments establishes either input on the proposed Wilson trajectory.

## 1. The common partition

Use the ordinary isotropic four-dimensional pure Wilson SU(2) action, probability Haar, positive finite coupling and the transfer normalization of LF43. Multiply the half trace inside a plaquette action by the sign of a closed binary face cochain. Two cochains differing by a coboundary give identical integrals by changing link signs. On a torus with an ordered period basis let $W_\tau$ be the integral in flux class $\tau=(\tau_{ij})_{i<j}$, with the six bits measured on the period two-tori. Write $W=W_{\mathbf0}$. Pair the six edges of the four axis labels into the three pairs of disjoint edges $P_i=\{0i,jk\}$, $\{i,j,k\}=\{1,2,3\}$. For **one fixed** $c\in\mathbb F_2^3$ define
$$
 W^c=\frac18\sum_{\tau\in\mathbb F_2^6}
 (-1)^{\sum_i c_i\tau_{0i}\tau_{jk}} W_\tau .                    \tag{1}
$$
All-zero $c$ averages twists with the indicated normalization. All-one $c$ uses the binary Pfaffian sign. Mixed choices keep the labeled basis, including on skew tori.

For a rectangular torus, read along any axis $r$. Use the three incident bits $a$ as electric twists and the three opposite edges, paired with them, as magnetic bits $m$. Relabel the entries of $c$ by the same pairs. Write $T_m$ for the one-step transfer with tangential magnetic seam pattern $m$ repeated on every layer. This is a positive operator by the positive Wilson crossing kernel with gauge projection and the positive half weights. Flat spatial flips $S_a$ commute with it. A closing flip inserts exactly the electric seam. Thus on the physical spaces
$$
 \Pi_e=\tfrac18\sum_a(-1)^{a\cdot e}S_a,\qquad
 W^c(t;B)=\sum_m\operatorname{Tr}(T_m^t\Pi_{c\odot m}),              \tag{2}
$$
where $\odot$ is componentwise product. These are integer eigenvalue multiplicities in **all four** orientations. The ordinary neutral block occurs once. For each $m$ any electric sector trace is at most its neutral trace, by the nonnegative twisted integrals and the triangle inequality. For rectangles
$$
                 W/8\le W^c\le W^{000}\le8W.                       \tag{3}
$$
The lower bound retains the ordinary neutral projector and its identity-twist term. For the upper bound delete all twists incident on one axis by the unitary trace bound with the tangential signs held fixed. Repeat with the remaining axes as in [A19 §2](adjoint19.md). This never assumes that all six twists become electric in one orientation. Long roots in (3) show that the top in (2) equals the ordinary $\lambda_B$. At least one top vector is the ordinary neutral Perron vector. Possible other top vectors are charged to the heat.

On a spatial cube of side $v$ put $M^c_t(v)=W^c(t;v^3)/\lambda_v^t$. Write $d=2\log M^c_{s/2}(s)-\log M^c_s(s)$ and $X=W^c(s,s,s,s)$. The pressure and shift inequalities (4)–(7) also hold with $W^c$ replaced by ordinary $W$ throughout. For $s\ge8$ a multiple of four and even $n\ge s$,
$$
 \log M^c_{s/2}(n)\le (2n/s-1)^3d,\qquad
 0\le \log X-s^4 n^{-3}\log\lambda_n\le15d.                         \tag{4}
$$
Indeed the three double transpositions together with the identity act transitively on axes while preserving each opposite pair. Thus shrinking **any** one side to $s/2$ gives the same partition, even for mixed $c$. The log pressure per site is increasing and convex in each inverse period by the sequence norms in (2). From the cube, after pressure drop $x$, extending another side to $v$ adds at most $(1-s/v)(d/s^4+x)$ by the secant from inverse lengths $1/s$ to $2/s$, using monotonicity in the previously extended sides. Three steps to $n$ and one to infinity multiply $d/s^4+x$ by at most $2(2-s/n)^3$. Comparing also to the one-short-side pressure gives (4).

Consequently $d\le 1/4096$ implies
$$
 \operatorname{Tr}(\Pi_0 (T_0/\lambda_n)^{n/2})-1
      \le M^c_{n/2}(n)-1 \le 2^{-n/s}.                            \tag{5}
$$
Here $\Pi_0$ is the ordinary flat-neutral projection and $T_0$ the ordinary transfer at side $n$. To see the iteration, the excess at $s/2$ on side $2s$ is at most $e^{27d}-1\le28d$. Square the tail excluding one top, giving $d_{2s}\le 2(28d)^2\le2048d^2$. Thus $2048d_r\le2^{-r/s}$ at dyadic $r/s$. At largest such $r\le n$ apply (4) again and power the tail by $n/r$. Using just $W/8\le W_{\rm neutral}\le W$ in LF43 would suffice for a bounded extra short-heat cost but would introduce a fixed error in this iteration.

## 2. A two-sided bound on each shift

Take $4\mid b$, $b\ge4$, $k=\lfloor(n/b)^{1/4}\rfloor\ge2$, $N=k^4b$, $s=k^3b$. Choose **any** $j_i$ coprime to $k$ and set $h_i=Nj_i/k^i$. The time-shifted period lattice has generators $(b,h)$ and $N e_i$. Use a triangular basis as follows. Project first on spatial coordinate 1. The image is $s\mathbb Z$ since $\gcd(h_1,N)=s$. Choose a generator with first coordinate $s$, for example by Bézout. In the kernel, the coefficient of $(b,h)$ must be a multiple of $k$. After eliminating coordinate 1 the remaining generators are $(kb,kh_2,kh_3)$ and the two pure $N$ periods. The same argument uses $\gcd(kh_2,N)=\gcd(k^2 h_3,N)=s$ successively, leaving pure time $k^3 b=s$. All choices give a lattice basis by splitting off the image generator at each step. Label its vectors by their pivot axes. Removing a shift replaces that vector by its pure axial part and leaves the other generators unchanged. Volume is $s^4=bN^3$.

Let $X_h$ be (1) for this triangular basis, with the same $c$. For the ordinary case $X_h$ is the ordinary shifted partition. At $0\le d\le1/4096$,
$$
 (1-8d^2)X\le |X_h|\le X.                                         \tag{6}
$$
The absolute value allows signs in (1). The ordinary $X_h$ is positive.

**Why the skew cuts work.** At a cut where the period is $(v,H)$ and all other generators are tangential, the transverse slice is itself a three-torus. Represent each tangential flux $m$ by a closed face pattern $B_m$ on it. Translation by $H$ is homotopic to the identity, so $B_m+U_H B_m$ is the coboundary of a link sign pattern $\eta$. Glue by translation and that link sign. In face variables use $B_m$ on every tangential layer and $\eta$ on the mixed faces at closure, with all other mixed signs zero. The cube equations at the join are precisely $\delta\eta=B_m+U_H B_m$ with the pullback convention for $U_H$. Adding a flat sign to $\eta$ changes the three mixed periods by its three holonomies, since each mixed period surface crosses the seam in its tangential cycle. Thus there is a choice with zero mixed flux, and the other seven choices enumerate exactly the other classes. This uses $H^1(\mathbb T^3,\mathbb F_2)=\mathbb F_2^3$, $H^2(\mathbb T^d,\mathbb F_2)=\bigwedge^2\mathbb F_2^d$, equivalently the product cell decomposition with one vertex and one edge per circle.

The resulting closure $J_m$ for zero mixed flux is a measure-preserving relabeling and link sign on the slice. It preserves the tangential weights by the coboundary equation and the simultaneous crossing kernel by translation and paired signs. It commutes with each flat sign modulo vertex gauge, hence on physical states. Averaging the other closures yields exactly the projector of (2) with $J_m$ inserted. Therefore the skew partition is $\operatorname{Tr}D^v J$ where $D$ is the positive direct sum on those sectors and $J$ is a commuting real orthogonal operator. All slices are finite tori with positive Wilson convolution and bounded half weights. Removing $J$ gives the pure axial period, with the labels of (1) unchanged. No claim like (3) on a fully skew torus is needed.

**Reverse the cuts.** Begin at the pure cube and insert the triangular shifts in order 3, 2, 1. Immediately before a step the current partition is $Y=\operatorname{Tr}D^s>0$ in the axis about to become skew. The same transverse operator satisfies
$$
 H=\operatorname{Tr}D^{s/2}\le (Xe^d)^{1/2}
$$
by deleting all already inserted shifts on this shortened torus, leaving a pure rectangle. The shortened axis has a pure generator, so all those deletions are still allowed. If $Y\ge (1-\epsilon)X$, the largest normalized weight at $s/2$ is at least the sum of squared weights $Y/H^2\ge(1-\epsilon)e^{-d}$. Thus the top is simple for the errors below and the tail at $s$ is at most
$$
 H^2[1-(1-\epsilon)e^{-d}]^2\le Xe^d(d+\epsilon)^2.
$$
A real commuting orthogonal closure acts by $+1$ or $-1$ on the simple top. The absolute trace falls by at most twice that tail. Before the last step each intermediate torus has an untouched axial generator orthogonal to the remaining generators. Its trace is positive by (2) in that axis with the transverse construction above. No identification of a skew-slice Perron vector with an ordinary state is used. Starting at $\epsilon=0$, three increments of at most $2e^d(d+8d^2)^2$ sum to less than $8d^2$ for $0<d\le1/4096$. The zero case is immediate. This proves (6).

In particular, for $q_h^c=X_h/W^c(b;N^3)$,
$$
 \frac{1-8d^2}{M_b^c(N)}\le |q_h^c|\le
 \frac{\exp(15d)}{M_b^c(N)},\qquad
 \log M_b(n)\le \log8+(n/N)^3\big[\log(1/|q_h^c|)+15d\big].         \tag{7}
$$
The last heat is **ordinary**. Use (4) at $N$ and $n$, monotonicity of the common pressure from $N$ to $n$, and (3) only at the end. Omit $\log8$ for the ordinary comparison. Thus at aligned $N$, proving a polynomial lower bound for one contrast at the threshold is equivalent up to constants to bounding the short heat on that same cube. For $n>N$ the last bound is one-way. A signed average over different $h$ could cancel. For ordinary positive $q_h$, LF43's average satisfies the same squeeze.

## 3. Bounded measurements and the remaining inputs

For $c=000$ or $111$ the weight in (1) is basis independent. For the latter, the Pfaffian over $\mathbb F_2$ is the determinant of the alternating matrix, since its square is that determinant and binary scalars square to themselves. Unimodular basis changes preserve it. Thus we may evaluate the shifted numerator in the original time basis by the preceding $J_m$ construction. For mixed $c$, (6)–(7) use the specified triangular basis. A different signed read below handles the basis change.

At either period $t=b$ or $t=s/2$ use opposite endpoints on a positive ensemble summing over the eight magnetic patterns, with joint density proportional to $A_m(x,y)^2$ against counting and product Haar, where $A_m=T_m^{t/2}$ denotes the integrated kernel. The magnetic probabilities are proportional to their actual full partition sums. Let $B_m$ now denote the signed kernel of $T_m^{t/2}\Pi_{c\odot m}$. Accept with probability
$$
 \frac{B_m(x,y)^2}{8^{-1}\sum_a A_m(x,S_a y)^2}\in[0,1].
$$
This follows by the character average and Cauchy. The resulting kernel observables below can be evaluated on the exact $B_m^2$ law by **also randomizing $y$ by a fresh uniform flat flip** after acceptance. Indeed acceptance is orbit invariant and randomizing replaces $A_m^2$ in the proposal density by the denominator. Success is $W^c(t)/\sum_m\operatorname{Tr}T_m^t\ge1/64$ by (3) and twist deletion. This is an expected proposal cost, without an efficiency assertion for exact sampling or integration.

Regard $B$ as one block-diagonal real symmetric kernel on the disjoint union of magnetic slices. For $c=000,111$ at $t=b$ put $u=B(x,y)$ and $v=B(x,J y)$ using the relabeling on the second endpoint. The mean of $2uv/(u^2+v^2)$ on the accepted law is $q_h^c$, since $(x,y)\mapsto(y,J^{-1}x)$ exchanges the two values, preserves measure and converts the averaged numerator into $uv$. For any $c$ at $t=s/2$ take two independent accepted pairs, $u=B(x,y)B(x',y')$, $v=B(x,y')B(x',y)$. The same read has mean $e^{-d}$ by exchanging the two second endpoints, including their magnetic labels. Both reads are in $[-1,1]$ with value zero for a zero denominator. The affine rescaling by adding one and halving is in $[0,1]$. A signed mean with magnitude at least $\rho$ costs at most $\lceil1/(\eta\epsilon^2\rho^2)\rceil$ independent accepted groups for relative accuracy $\epsilon$ and failure probability $\eta$ by variance and Chebyshev. The ordinary nonnegative read retains LF43's sharper $1/\rho$ cost. If using a random shared shift for a square, use fresh circles conditional on that shift.

There is also a **single signed mean for every $c$**. At $t=b$ on the original positive proposal before acceptance, choose a fresh uniform electric $a$. Let $g_h(a,m)$ be the sign in (1) evaluated after changing the original time basis to the specified triangular basis. Explicitly a change of period columns by $L$ takes the alternating flux matrix to $L^{\mathsf T}\tau L$ modulo two. Set $u=A_m(x,y)$, $v=A_m(x,S_aJ_m y)$ and read $g_h(a,m)2uv/(u^2+v^2)$. Its mean is
$$
 \xi_h=\frac{X_h}{\sum_m\operatorname{Tr}T_m^b}
       =q_h^c\frac{W^c(b;N^3)}{\sum_m\operatorname{Tr}T_m^b}.
$$
This follows from the same exchange with the measure-preserving closure, now for each $a,m$ separately. Thus $|q_h^c|/64\le|\xi_h|\le|q_h^c|$. One can replace $|q_h^c|$ by $|\xi_h|$ in the **upper bound for the short heat** in (7) and use the signed sample cost above. This avoids a ratio of estimated expectations.

On the LF43 tuning $a\downarrow0$, $L=an\to\infty$, $ab\sim C_*\log L$, infinite time first, suppose at each cutoff $d\le1/4096$ and $|q_h^c|\ge L^{-K}$ for fixed finite $K$. Then (7) bounds the original short heat by a power of $L$ and (5) eliminates the long **neutral** tail on the original side. Every centered contractible local gauge-invariant mark has neutral prediction since its support misses a representative of each flat seam. Its $n/2$ return therefore vanishes by (5). With all [RF42](rare42.md) hypotheses and nontrivial total positive-time matching of such bounded marks, the conditional edge $3/C_*$ and simple vacuum follow on that matched space. There is no conclusion on unmatched charged sectors or existence of a continuum theory.

## 4. Why this construction must pay for seven sectors

Consider real coefficients $f(\tau)$ in a common linear sum $\tfrac18\sum f(\tau)W_\tau$. In every orientation require that for each fixed $m$ the electric Fourier coefficients $p_m(e)=8^{-1}\sum_a f(a,m)(-1)^{a\cdot e}$ are nonnegative, and that $p_0(e)=1_{e=0}$. These are requirements on coefficients, without assuming the Wilson traces are linearly independent. Then $f$ is a convex combination of the eight signs in (1).

Indeed $f=1$ on every star, meaning any edge set incident on a common vertex. In a row with a single magnetic edge, $f(0,m)=1$ so $p_m$ is a probability. Turning on just the electric edge to either endpoint of that magnetic edge gives another star, so the corresponding two bits of $e$ vanish almost surely. Turning on both edges still gives value one. This proves $f=1$ also on triangles. Every magnetic pattern lies in a triangle, hence every row now has total one. Whenever $m_i=0$, all magnetic edges touch the endpoint of the paired electric edge. Turning on that single electric edge preserves the star value one, forcing $e_i=0$ almost surely. In any orientation an edge whose opposite is absent can therefore be erased without changing $f$. Only the three opposite-pair products remain. Evaluate that function in the time row with $m=(1,1,1)$. Fourier inversion there gives exactly the claimed convex combination with weights $p_{111}(c)$.

In particular all seven additional magnetic rows have unit total weight. Integer multiplicities require a point mass in the last row. If full permutation invariance is also required, only $000$ and $111$ survive among point masses. The result does not exclude simultaneous nonlinear extrapolation as in [J9](joint9.md), or a new Wilson inequality relating the selected spectra. No bound for the seven traces from the ordinary neutral seed alone has been derived.

## 5. Trading magnetic inputs for ordinary charged lower witnesses

Here is one situation where the seven new terms can all be estimated. Assume $s\ge16$ divisible by eight. On the ordinary spatial cube of side $s$ suppose
$$
 \operatorname{Tr}\Pi_0 R^{s/4}-1\le\delta,\qquad
 \operatorname{Tr}\Pi_e R^s\ge1-\eta\quad(e\ne0),\qquad
 R=T_0/\lambda_s,\quad \delta,\eta\ge0.
$$
Then for every $c$
$$
 d\le 2\left[\delta^2+56(1+\delta)^{2/3}(\delta^4+\eta)^{1/3}\right]. \tag{8}
$$
Indeed the neutral excess at $s$ is at most $\delta^4$ by powering. Every electric trace there is bounded by the neutral one by the triangle inequality, so each is within $\delta^4+\eta$ of one. Inverting the electric Fourier expansion, every nonidentity electric twist on the four-cube is at most $8(\delta^4+\eta)\lambda_s^s$. Every nonzero magnetic pattern without electric twists has the same upper bound. Keep one of its edges, delete all bits incident to the other two vertices by the unitary trace bound, then use cubic symmetry to read this surviving edge as electric. At time $s/4$ the same magnetic trace normalized by $\lambda_s^{s/4}$ is at most $8(1+\delta)$ by deletion and the neutral comparison. Interpolate the normalized **unprojected magnetic trace** to time $s/2$ by Hölder, with weights $2/3,1/3$ on $s/4,s$. Each selected sector costs at most that trace. Sum seven of them, include the neutral excess at most $\delta^2$, then use $d\le2\log M^c_{s/2}(s)$.

For example $\delta\le10^{-5}$ and $\eta\le10^{-18}$ suffice for the threshold. Under [CW36 §1](charge36.md) at $\beta\ge10^4s$, its seven orthogonal trials give $\eta\le 513/\beta$ by Bernoulli's inequality, hence eventually the required charged lower bounds as $\beta\to\infty$. In this regime the ordinary LF43 threshold fails because the ordinary heat at $s$ is at least $8-7\eta$. The neutral premise at $s/4$ remains unproved. No claim places the desired tuning in that coupling range. This alternative is useful precisely when the charges nearly saturate. In general neither a charge lower bound nor a magnetic suppression may be discarded.

## 6. Controls and sources

A free massless oscillator of energy $2\pi/(as)$ in the ordinary neutral sector already gives $d\ge\log(1+e^{-\pi})>1/4096$ by the top weight bound. If parity makes its first excitation charged, its second gives $\log(1+e^{-2\pi})>1/4096$. At the opposite extreme a twist table proportional to $1_{\tau=0}$ gives eight ordinary flat charge weights of equal size, with only one contribution in (2). A constant twist table gives eight equal contributions for $000$ and just one for $111$. These are algebraic limiting controls, without a Wilson realization claim. A translation-invariant extra **neutral** label doubles every heat, costs $\log2$ in $d$ and leaves the shift ratio unchanged. LF43's oriented chain control also survives the reverse comparison. The shifted orbits have length $k^3$ in time laps and count $N^3/k^3=s^3$. The purely spatial orbits keep their original lengths. With $r=e^{-a/\sqrt L}$ at that control's tuning, $r^{s/2}$ decays faster than any power while $r^b\to1$, so a balanced seed alone cannot lower-bound $q$ by a power in that class.

In LF43 the exchange of the two endpoint kernels is measure preserving even if the shift has order greater than two. In the thermal momentum expansion the dyadic average of the primitive roots at modulus $2^\ell$ is $1$ for labels $0$ and $-1$ for labels $2^{\ell-1}$ modulo $2^\ell$, zero elsewhere by the geometric sum over odd residues. Dropping the negative term would overestimate a contrast used as a lower witness. For every common heat, $M_t^{-2}\le M_{2t}/M_t^2\le M_t^{-1}$ follows from $1\le M_{2t}\le M_t$. These directions and the factor $(n/N)^3$ in (7) matter.

Read LF43, [PT9](plateau9.md), J9, [A19](adjoint19.md) §2, [L29](lift29.md) §1, RF42, the round43 digest and main methodology rules. For the discrete sign precedent see Ofer Aharony, Nathan Seiberg and Yuji Tachikawa, [Reading between the lines of four-dimensional gauge theories](https://arxiv.org/pdf/1305.0318), pp. 42–43, on the electric projection associated with magnetic charges and a discrete theta parameter. The finite transfer and coefficient arguments above are direct. The ordinary shifted-boundary source is credited in LF43. Targeted main and open-PR searches for “neutral heat”, “Wilson” with “shifted boundary”, and “Yang-Mills” with “neutral” turned up no such implication in the returned material, including the broad framework draft #10139. Literature searches covered Wilson electric twists, shifted thermal boundary conditions and discrete theta projections. These are bounded searches. No arithmetic or empirical claim is used. [Finite diagnostics](liftcheck43.py) and their [output](LIFTCHECK43.txt) exercise the signs, shifts, sector constraints and controls, without testing the physical hypotheses.

## 7. The growing seed and a quantitative converse

Lead43, after [FW43 §6](fan43.md). On **every** sequence of seed sides $s$ divisible by eight with $s,\beta\to\infty$, $s\le\beta^{3/2-\epsilon}$ for some fixed $0<\epsilon<1/2$, the second hypothesis of §5 holds with $\eta=o(1)$. Indeed each individual charged trial at side $s$ gives a contribution at least $(1-d_*)^s$ in its own trace. Thus eventually the *sole* input
$$
                 \operatorname{Tr}\Pi_0 R_s^{s/4}-1\le 10^{-5}     \tag{9}
$$
suffices on that side. Here and below $R_v$ is the ordinary normalized transfer on the spatial cube of side $v$ at the same coupling. By (8) and (5) the one-step operator norm on the ordinary neutral vacuum complement at **every** larger even side $n$ is at most $2^{-2/s}$. Take a single eigenvalue there to power $n/2$ and use positivity. In particular every normalized neutral centered direction loses at least $1-2^{-2k/s}$ in $k$ steps, even after any wait. No auxiliary short-period estimate or triangular sampler is necessary for this consequence.

If $a\to0$ and $as\to r\in(0,\infty)$, the resulting conditional edge is $2\log(2)/r$ on the ordinary neutral cutoff complement and hence on a nontrivial total matched local space of such marks. The stationary temporal limit is taken first, the estimate is uniform in $n\ge s$, and for $ak\to t>0$ the return factor is at most $e^{-2t\log(2)/r}$ in the limit. At $a=1/m$, $\liminf\beta_m/m>0$ as required in the RH41 application, the entire fixed-$r$ seed range is covered. This does not certify those couplings or (9).

Conversely suppose along the proposed tuning a centered neutral matched mark has positive limiting spectral mass in $[0,E]$ for some finite $E\ge0$, with positive-time Gram convergence, uniformly bounded norms and $an\to\infty$. Then (9) must **fail eventually** along every such sequence with $\limsup as<2\log(2)/E$, interpreting that quotient as infinity for $E=0$. Otherwise pass to the good subsequence and use a continuous test equal to one on $[0,E]$ with compact support strictly below the common cutoff edge. Positive-time matching passes its integral by polynomial approximation in $e^{-x}$ with zero constant, a contradiction. In particular a seed at vanishing physical size would force every centered matched local mark to have zero positive-time norm. This gives a constraint on the heat hypothesis from nontrivial matching itself. It leaves an actual small neutral heat at a sufficiently large fixed physical size open, including states with tiny overlap on selected probes.
