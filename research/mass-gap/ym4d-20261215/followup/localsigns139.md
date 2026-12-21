# LS139. A local choice of signs for the complete projected Wilson heat

21 December 2026. Working finite-volume argument on the isotropic four-dimensional pure SU(2) Wilson model, probability Haar, face cost $\beta h=\beta(1-\operatorname{ReTr}U_p/2)$. No empirical input. Independent verification is open.

## 1. Estimate at the physical test, before any gap assumption

On a periodic spatial rectangle with sides at least eight and volume $V$ write $T$ for the actual transfer with spatial half weights and temporal links integrated, $\lambda$ for its Perron value, $K=P_0T/\lambda$ for the neutral transfer, $Z_0(t)=\operatorname{Tr}K^t$. As in [NP137 §1](project137.md), $P_0$ averages the eight spatial flat signs. Vertex gauge projection is included. The time period $t$ is even and at least four.

Sections 2–3 construct a symmetric nonnegative kernel $L$ on **SO(3) links**. It uses one selected sign per plaquette, local tests, and the three spatial period checks. There is no fluctuating sign sum or independently chosen magnetic sector in $L$. With $\lambda_L$ its own spectral radius, for large $\beta$ and absolute $C$ put
$$
 \rho=C V\beta^{2a} e^{-a\beta},\qquad
 a=3\ \text{for radius one},\qquad a=4\ \text{for radius three}.
$$
For $\rho<1$,
$$
 1-\rho\le\lambda_L/\lambda\le1,\qquad
 1-t\rho\le
 \frac{\operatorname{Tr}(L/\lambda_L)^t}{Z_0(t)}
 \le (1-\rho)^{-t}.                                                \tag{1}
$$
In particular, at the **actual** first finite crossing of [CQ111 (5)](calibrate111.md), on all four [G4](four138.md) shapes with $n=O(m)$ and $t=O(m)$, $t\rho=o(1)$. Indeed [MP112 §2](match112.md) gives $\beta\ge(4/c_0)\log m-O(1)$ with $c_0=1+20(1-\cos(\pi/8))<2.6$. Thus $t\rho\le m^{4-4a/c_0+o(1)}$. The same calculation applies to the phase calibration on its distinct premises. No prior bound on $Z_0$ is used. In particular a fixed margin below $5/4$ for the new heat at $t=M$ suffices for G4.

The comparison differs from [A19 §§2–3](adjoint19.md) and [S19](sharpen19.md). Requiring the preferred sign at every face of an unconstrained adjoint model costs a global event which can be exponentially small by [O19 (1)](obstruction19.md). Here signs can give **negative** effective plaquette traces. All probability estimates are in the true Wilson laws. Compare the adjoint wall reconstruction [NW124](neutral124.md) and the collar reconstruction [FD126](match126.md). Neither wall padding nor a change of period is used here.

## 2. An action bound for all orientations

For any set $S$ of faces in the ordinary torus and $0\le u<1$,
$$
 E\exp\big(u\beta\textstyle\sum_{p\in S}h_p\big)
       \le (1-u)^{-2|S|}.                                         \tag{2}
$$
In the neutral circle, with the actual flat sign included on every marked crossing, the same bound holds with one prefactor eight. It also holds with factor one in the ordinary stationary cylinder for a fixed finite set.

Here are details combining [S19.1](sharpen19.md) and [TM138](tails138.md). Weaken just the marked couplings to $(1-u)\beta$. In a direction of length $b$, let $D_j$ be the full positive tangential multiplier in layer $j$ and $C_j$ its outgoing time interaction. The latter is a positive operator by the exponential Gram expansion and commuting gauge projection, including for unequal positive link couplings. Factor $D_j^{1/2} C_j D_{j+1}^{1/2}$ at $C_j^{1/2}$. Trace Hölder and then Schatten Hölder bound the partition by
$$
 \prod_j\prod_{i\in\{j,j+1\}}
 \left[\operatorname{Tr}\big((D_i^{1/2} C_j D_i^{1/2})^b\big)\right]^{1/(2b)}.
$$
In time first, a flat closing twist is just an additional unitary of norm one, movable to the closing step since tangential costs are invariant. Products of twists on distinct steps collapse to their sum over $\mathbb F_2$, also for the weakened couplings. This takes care of the tilted numerator in the neutral case. The unweakened projected denominator is at least one eighth of the ordinary partition by positivity of the eight twisted integrals.

Each factor now repeats one crossing and one adjacent layer throughout that axis. Its weighted mean count of weakened faces in each orientation is unchanged. Repeat in the other axes. Previously obtained translation symmetries persist, so terminal tori have a constant coupling per orientation. Change each weakened orientation from $\beta$ to $(1-u)\beta$ in turn. Taking an incident axis as time, the common-weight Gaussian tilt in TM138's one-crossing proof gives $\gamma E h_p\le2$ at each intermediate coupling $\gamma$ of that orientation. The other couplings are positive and constant by orientation, so the two endpoint weights of the cut are identical in each mixture component as required there. Integrating the negative log-partition derivative costs at most $-2\log(1-u)$ per weakened face. Averaging logs proves (2) even when orientations are mixed. Take ordinary period to infinity at fixed side and coupling for the stationary assertion.

## 3. A fixed-radius decision in each row and crossing

Use binary cochains, with coboundary $d$ computed modulo two. Choose arbitrary measurable SU(2) representatives of projective links. Write $r_p$ for the half trace in these representatives. A correction bit $b_p$ gives effective cost $h_p(b)=1-(-1)^{b_p}r_p$. The reference representatives are only coordinates.

* In a spatial row the possible corrections $b$ are precisely exact two-cochains. For each spatial face take the ball of graph radius $r=1$ or $3$, with two faces adjacent when in the same spatial cube. Minimize the sum of costs on the ball over bits satisfying $db=0$ on every cube wholly in the ball. Keep only the central bit. Assemble the decisions into $\widehat b$. Reject the row unless $\widehat b$ is exact. Equivalently check all cube parities and the three coordinate two-torus periods, by cellular cohomology of the three-torus.
* On a crossing fix the two accepted outputs $\widehat b_-,\widehat b_+$. The time faces correspond to spatial bonds. Their allowed correction $c$ satisfies
$$
                       dc=\widehat b_-+\widehat b_+.
$$
  Use adjacency by common spatial square, the chosen radius, and impose these equations just on wholly contained squares when minimizing on each ball. Keep the central bit. Reject the crossing unless the assembled $\widehat c$ satisfies the displayed equation everywhere. All three periods of the residual flat one-cochain are allowed.

Reject any tied local minimum. For product Haar the ties are null. They require a nontrivial signed linear combination of distinct plaquette half traces to vanish. These real analytic functions on the original link group are not identically zero, by pairwise orthogonality using an unshared link. Arbitrary representative choices only add a finite union of sign choices to this null test. Changes of representatives translate each feasible affine space and preserve the selected effective costs, as do vertex rotations. Time reversal swaps the rows and inverts temporal links without changing the half traces, the crossing equation or the minimizations. At radius one, fixing the central bit leaves separate parity tests on the incident constraints, which share no further variables. Each can be satisfied by the preferred signs, or by changing a least absolute trace if required.

For each accepted row $A$ put $D(A)=\exp[-(\beta/2)\sum h_p(\widehat b)]$, zero on rejection. With $H$ the projective time links,
$$
 L(A,B)=2^{-3V}D(A)D(B)
          \int 1_{\rm accepted}\exp[-\beta\textstyle\sum h_p(\widehat c)]\,dH .
                                                                    \tag{3}
$$
All Haar measures are probabilities. The local decisions and the parity checks have bounded range except for the three spatial period tests. In particular the formula does not need a global optimization.

To see the normalization, the fibre of lifts with the selected exact spatial correction is one orbit of flat one-cochains, of dimension $V-1+3=V+2$. Its Haar fraction is $\alpha=2^{2-2V}$. On accepted rows embed by $Uf(x)=\alpha^{-1/2}1_{\rm selected}(x) f(\operatorname{Ad}x)$, with zero extension. The temporal vertex signs supply all exact one-cochains and the eight projector labels supply each period once. For fixed endpoint lifts the allowed crossing corrections therefore have uniform reference mass $2^{-V-2}$ apiece. Moving either endpoint within its orbit permutes these choices. The product $\alpha 2^{-V-2}=2^{-3V}$ is exactly the factor in (3), as in A19's fibre computation. Thus $S=U(L/\lambda)U^*$ on the original space is obtained by retaining just the selected paths in $K$, with
$$
                       0\le S(x,y)\le K(x,y)
$$
pointwise, without an operator-order assertion. In particular $\|S\|\le1$. The compact symmetric nonnegative kernel has spectral radius equal to its largest eigenvalue by the absolute-value Rayleigh bound. No positivity of its quadratic form is needed. If desired use $L^2$ as the positive operator for pairs of steps.

## 4. Error on the actual path measure

At a spatial mistake compare the local minimizer with the true correction. In their disagreement set let $C$ be the connected component containing the center. Toggling $C$ alone in the minimizer keeps every imposed equation, since all disagreements meeting any one equation lie in the same component. Each changed face has the two costs summing to two. Optimality therefore implies
$$
                       \sum_{p\in C} h_p^{\rm true}\ge |C|.          \tag{4}
$$
An exactness rejection without a wrong central decision is impossible. At radius one the two cubes incident to the central face each require another disagreement, and these are distinct. Thus $|C|\ge3$. At radius three either the component reaches the boundary and has at least four members or it obeys every incident cube constraint, giving a nonempty even dual graph, of size at least four. On a crossing with both spatial corrections right the identical toggle gives (4), now with at least five members at either radius. The four distinct spatial squares incident to the center bond each require a different additional bond. If a temporal choice is ambiguous because a spatial correction was wrong, charge the spatial failure first.

There are at most a constant number of possible components per center since the radius is fixed. By (2) with $u=1-1/\beta$ the cost for each specified set of size $k$ is at most $8(\beta^2 e^{1-\beta})^k$. This gives the error $\rho$ in §1 for one step including its two endpoints, in the full projected circle and in the stationary path weighted by the Perron vector at both ends. In the latter case inserting a flat sign before weighting the step just changes variables at the second end, by invariance of that vector. Thus the ordinary stationary moment bound applies to the effective costs.

For the unit Perron vector $\psi$ of the original transfer, $\langle\psi,S\psi\rangle\ge1-\rho$. Moreover
$$
       (1-t\rho)Z_0(t)\le\operatorname{Tr}S^t\le Z_0(t)
$$
by the path union bound with a projector at each crossing. This proves (1). For $t=2j$, pointwise kernel domination for powers also gives
$$
 \|K^j-U(L/\lambda_L)^j U^*\|_{\rm HS}/\sqrt{Z_0(t)}
          \le\sqrt{t\rho}+(1-\rho)^{-j}-1 .                        \tag{5}
$$
Indeed $(b-a)^2\le b^2-a^2$ for $0\le a\le b$ gives the first term before renormalizing, then use the top comparison. For $8\mid t$, both $j$th powers are positive semidefinite. At bounded heat (5) tends to zero in absolute norm at the calibration. In particular every unit neutral vector with $K^j$ norm bounded below still has nonvanishing power norm under the embedded comparison, without a lower bound on the probability of its support. Norms on subspaces are controlled, including vectors selected after prior waits. This does not give a uniform estimate over all positive times or all volumes from a fixed finite comparison.

### Uniform power and state estimates, without bounded heat

The heat factor in (5) can be avoided in **operator norm**. Separate the spatial error $\rho_s=C V\beta^{2a}e^{-a\beta}$ and crossing error $\rho_c=C V\beta^{10}e^{-5\beta}$. Enlarge $C$ in (1) to cover their sum. Write $E$ for multiplication by the selected spatial set and $D=I-E$. For every integer $b\ge1$ and $\rho_s+\rho_c<1$,
$$
 \begin{split}
 \|K^{1/2}DK^{1/2}\|&\le\rho_s,\qquad
 \|EKE-S\|\le\rho_c,\\
 \|K^b-U(L/\lambda_L)^bU^*\|
       &\le 2\sqrt{\rho_s}+2b(\rho_s+\rho_c).                    \tag{6}
 \end{split}
$$
In particular this tends to zero for every bounded physical duration at the calibration, including at radius one.

For a prescribed set $F$ of $k$ spatial faces let $W=\exp(u\beta\sum_F h_p)$ be multiplication on the row, $0<u<1$. The exact estimate
$$
 \|R^{1/2}WR^{1/2}\|=\|W^{1/2}RW^{1/2}\|\le (1-u)^{-2k},\qquad R=T/\lambda,
                                                                    \tag{7}
$$
follows by applying (2) in the ordinary torus to **all repetitions of the same set at every time**, then taking long trace roots at fixed spatial side and coupling. The ordinary normalized trace tends to one. The weighted transfer is positive semidefinite with finite trace, and the equality is by the two products of an operator and its adjoint. This is a bound on the entire physical space, also on the neutral restriction. It gives, for every unit row state $f$ in the spectral interval $[r_*,1]$ of $R$, $r_*>0$,
$$
                     \int W |f|^2\le (1-u)^{-2k}/r_* .
$$
Here use $f=R^{1/2}g$, $\|g\|\le r_*^{-1/2}$. In particular arbitrary prior waits and renormalization within the interval preserve the estimate. No reflection in a spatial direction of the selected state was assumed. For each possible witness in (4), dominate its indicator by $e^{-u\beta k}W$, take $u=1-1/\beta$, and sum. This proves the first bound in (6). The same argument holds for the full $R$. For any unit $f$, $\|Df\|\le\sqrt{\rho_s}+\langle f,(I-R)f\rangle^{1/2}$ by splitting off $R^{1/2}f$.

For a prescribed temporal set in one crossing, weaken its couplings to $(1-u)\beta$ and divide the modified step by the **original** $\lambda$. Its norm is at most $(1-u)^{-2k}$ by the same repetitions, using the ordinary trace. The step still commutes with the projector, and the projected modified kernel is the integral with the actual effective time costs tilted. Pointwise, $0\le EKE-S$ is bounded by the sum of these projected kernels times $e^{-u\beta k}$ over all crossing witnesses. Testing against absolute values gives the second operator bound. This uses the affine equation of §3 with both endpoint decisions already correct.

The positive eigenvalues of $EKE$ equal those of $K^{1/2}E K^{1/2}$ with multiplicity. By the variational principle every ordered positive eigenvalue of $S$ differs from the corresponding value of $K$ by at most $\rho_s+\rho_c$, padding by zero. Negative eigenvalues of $S$ have absolute value at most $\rho_c$. This also gives $1-\lambda_L/\lambda\le\rho_s+\rho_c$. Remove the $b+1$ masks in $(EKE)^b$ successively. The two end costs are at most $\|DK\|\le\sqrt{\rho_s}$ each. Each internal cost is bounded by $\|K D K\|\le\rho_s$, with contractions on either side. Replacing the crossing costs at most $b\rho_c$ by telescoping. Renormalization costs at most $1-(\lambda_L/\lambda)^b$. This proves (6).

For example, any neutral level with $m(-\log r_i)=O(1)$ has a corresponding positive level of the normalized comparison with physical energy differing by $o(1)$, and conversely. The estimate is insensitive to the level's overlap with a chosen reading. An approximate rate at a fixed physical increment can be tested on **every normalized survivor**, however long it has already waited, since (6) is an operator norm statement for the increment. This does not compare two renormalized histories evolved separately over unbounded waits. Nor are the full-box errors uniform as $V\to\infty$ at fixed coupling. For (7) and a union over a fixed list of local witnesses only the size of that list is paid, regardless of the containing torus. A passage from the finite heat test to infinite volume still requires the propagation and stationary arguments in G4 and [NF138](match138.md).

## 5. Consequence for the sign of the determinant

Take the projected circle on the same box as [FD138](lifts138.md). For just the **two complete antipodal projective rows**, let $p_A$ be the squared operator norm of the entrywise root of their joint density against product projective Haar. Then
$$
 Z_0(t)^{-1/2}\le\sqrt{p_A}\le Z_0(t)^{-1/2}+2\sqrt{\rho}.          \tag{8}
$$
The left inequality is data processing for the optimal product affinity. For the right, lift each row separately, uniformly on its selected orbit, using an arbitrary fallback at rejection. The original two-row law is invariant under independent flat cochains on both rows (vertex signs and the two separate projections). On the submeasure where both original rows are selected the product lifting is exact. The remaining probability is at most $2\rho$, so total variation is at most $2\rho$. The root error in second norm is at most $2\sqrt\rho$. Apply FD138 (2). This is a same-period, two-sided comparison without an earlier heat margin.

One can instead draw the full projective path of (3) in its normalized periodic law, then restore the uniform admissible lifts. Explicitly draw the spatial orbits uniformly and independently, solve the prescribed crossing corrections by temporal signs and projector bits, and draw uniformly within each such fibre. By the constant multiplicities this gives the original projected path conditioned on simultaneous success. It differs by at most $t\rho$ in TV. To use [FR138](finite138.md), move the flat labels from inside each strip to a seam in the adjacent gap by row sign changes **before** reading its products. This map pushes the unconditioned path to the original two-seam law by invariance of Haar and the uniform reference labels. Consequently the finite record laws differ by at most $t\rho$, with no likelihood-ratio bound at prescribed rare symbols required.

For either pair of finite record laws let $B,B'$ be the entrywise roots, $C=B^*B$, $C'=B'^*B'$. Then $\|C-C'\|_1\le2\sqrt{2t\rho}$ by Hilbert–Schmidt Cauchy. Accordingly (5) of FD138 changes by $O(\sqrt{t\rho})$, using $A_3=1-3\operatorname{Tr} C^2+2\operatorname{Tr} C^3$ and telescoping. The determinant (1) there changes by at most $(5/4)\|C-C'\|_1$. Indeed along the segment of positive trace-one matrices all factors of the determinant have absolute value at most one, hence the adjugate has norm at most one even at a zero. For $k$ independent copies the joint TV cost is at most $kt\rho$. This remains a population statement. Sampling the projective law can be expensive and sharing one path among copies is invalid.

**Decision.** Retain the projected test on the four shapes with the local sign choice. It removes an unresolved global preference estimate for replacing the transfer by a model with only projective link variables. It does not justify the cosh model, deleting negative traces, omitting the magnetic checks or comparing arbitrary fixed exterior pins. The remaining target is a strict upper $\operatorname{Tr}(L/\lambda_L)^M<5/4$ with a uniform margin at the same couplings, or a direct bound on the signed score. A slow continuous mode is still fatal. With no sign error at all, a parity-even massless oscillator level of energy $4\pi/n$ contributes $e^{-4\pi M/n}>1/4$, while a lone energy $\mu/m$ passes for $\mu M/m>\log4$. The physical gap, nontrivial interacting match, full vacuum and general group question remain open.

[Exact controls](localsigns139.py) test the fibre counts, toggle, dropping a period factor, nonpositive quadratic form, power comparison and a rare two-state mode. They do not check the analytic bounds independently. The binary representative freedom is classical. See Andrei Alexandru and Richard W. Haymaker, [§2, equations (1)–(6)](https://arxiv.org/pdf/hep-lat/0108004#page=3), on the periodic representative change and six-face link flip. The parity and torus period checks and the neutral seam count were kept explicitly above. No simulation result or universality assumption is used.
