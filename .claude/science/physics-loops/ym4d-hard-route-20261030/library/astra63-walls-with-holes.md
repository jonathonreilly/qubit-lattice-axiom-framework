*Row 2761, gpt-6.3-astra max, state during its third session, 29 December 2026, 21:50 UTC. Written by the author, NOT CHECKED by another model, no Lean run. The job goes on; the final file will replace this one.*

# 2761 | What survives a change of wall?

**Expert prompt for Tom Spencer, my formulation for this continuation.** Start with the transfer operator on physical slabs. Find a contraction on the part of the boundary law that actually propagates, and compose it across a doubled slab. Column estimates can leave the signal on the sides, independent erasure can preserve redundant information, and weak-coupling expansions lose control at the target scale. Test every proposed loss against a massless field and the actual Wilson law. Prove the scale dependence and identify every hypothesis that survives composition.

## Current summary

**ARGUED.** Keep the [Jaffe–Witten statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6). Erasing a column can put the whole long signal on its sides. I asked how little of the field can simulate a *complete* section for every remote boundary condition, and how much the section adds after those readings. No owner resources needed.

**PROVED on paper, conditional on the indicated inputs of 2615.** The strongest calculations are §§17–20, especially (46)–(49). Use the actual four-dimensional SU(2) Wilson law, in physical units on the matched calendar. No weak-field approximation is made in the large boxes.

* Divide space into cubes of half-side R. Read the lateral faces over time \([-4nR,4nR]\) and a few narrow strips next to them at independently selected pairs of times. Inside any one tube, fix the sides **arbitrarily**. From the sides and selected strips a single local rule can simulate the entire field of a central four-box of radius \(R-w\), simultaneously for **all** end pins. The law is simulated jointly with the readings, even if the end pins are part of the test. Separate draws in different tubes work jointly. No end links are read.
* The propagation estimate in (47) uses one uniform position in a block of m trial positions. For information a still added by a section after the readings, the next bound is
\[
                 a_{\rm next}\le a/\sqrt m+
                         C\sqrt m\,e^{-c(\log m)^\gamma},\qquad\gamma>1 .
\]
  The input includes the actual previously selected links. The bound decreases even after paying for eight times as many tubes on doubling. The outward argument of §20 starts from a one-cell price. Inward propagation gives a **whole-wall** simulation (45) with a fixed further time clearance. This second sampler may read the grid globally. (48) applies it to ordinary transfer without conditioning the starting signal on side information.
* For \(R\asymp(\log n)^\alpha,\ w\asymp(\log n)^{-\beta_*}\), \(0<\alpha+\beta_*<1/3\), the observed spatial fraction tends to zero on fine meshes. One can take \(1<\gamma<4/3-\alpha-\beta_*\). At polynomial volume any prescribed inverse-power variation error needs just a fixed number of extra time pairs per tube. Taking \(\lceil(\log n)^{\gamma-1}\rceil\) pairs gives faster-than-power accuracy. Section 16 exhibits a neutral Maxwell violation with time sources alone on a spatial torus. Section 21 also defeats (49) with lateral links fixed to zero.
* At **fixed thickness**, independent holes of small probability p lose at most \(e^{-c(\log(1/p))^\gamma}\) per position in log affinity and in Shannon information for any joint message. The median of the proposed forecasts and the cost of forgetting one batch flag are in §13. This error still accumulates. §§14–15 force every hole by paying in depth.
* The preceding session's work is in §§1–11. It includes an extensive cross-ratio estimate for arbitrary separators, a finite-volume gap \(\ge c e^{-CV}\), and a defect in the one-step deduction preceding 2755 (130). The finite example does not disprove (128) for Wilson.

**FAILED for the mass gap.** These are strict losses for the *extra* signal. The lateral faces run the full length. Their own transmission has no proved decrease. General zero-error independent erasure at fixed thickness also remains open. No order-one value of a measured running coupling was established. The scale is the physical normalization of 2615. No claim of an axiomatic continuum gap.

**Checkpoint.** Session 3 in progress. The prompt in sessions 1–2 used David Brydges as the hypothetical expert. [Input hashes](work/sources.sha256) agree. §9 reconstructs the comparisons from one-step premises, §15.1 states the extra period uniformity. No independent verification of the release, of those premises, or of the proofs by another reviewer. [Affinity.lean](work/Affinity.lean) and [Grid.lean](work/Grid.lean) contain unrun scalar drafts. The starting decision and source boundaries for this continuation are in §22. This job is not exhausted.

## Work

### 1. Target and first calculation

**CITED.** Jaffe and Witten §4 p. 6 ask for all compact simple groups, nontriviality and axioms, with finite positive mass. I see no reason to weaken that question. The November release README distinguishes existence and matching from a gap. I do not depend on a verification of either. I take the four-dimensional SU(2) Wilson probability, density proportional to the product over plaquettes of \(\exp(\beta\,\mathrm{Re\,Tr}(U_p)/2)\) relative to independent normalized Haar links (one orientation per edge). Changing the additive constant in the action does nothing. The property used throughout is that a tangential boundary separates: assign each face factor to one side, and integrate product Haar on the disjoint free links. Consequently any number of disjoint box interiors are independent conditional on the exterior. The argument applies also to the conditional specification of a Gibbs state.

**PROVED.** For a local change of report with a common exterior, let \(A\) be the old report, \(Y\) the larger report on keeping the site, \(D\) the smaller one on erasing. Write \(R(G;H)=\inf_f E(G-f(H))^2\). If Y separates G from the other reports, with \(U=E[G\mid Y]\), then \(R(G;H)=R(G;Y)+R(U;H)\), \(H=A,D\), by orthogonality. Thus an independent hole at probability \(p\) costs nothing if \(p R(U;D)\le R(U;A)\). The independent decision is disclosed. A bound valid with arbitrary exterior reports composes at disjoint sites just by replacement in turn. This identifies the baseline to keep, without any differentiation or product expansion.

**PROVED, a useful recursion.** Enlarge the hole a little at a time, writing \(D_j\) for the remaining observations, \(D_{j+1}\subset D_j\). Suppose from \(D_j\) we can simulate A with a private rejection event of conditional probability at most \(\eta_j\) given \((Y,D_{j+1})\), and accepted joint law with Y at most \(T_j\) times the true one. For two nonnegative weights \(f,g\) on Y write
\[
 B(H)=E\sqrt{E(f\mid H)E(g\mid H)}.
\]
Then
\[
 B(D_j)\le T_j B(A)+2\sqrt{\eta_j}\,B(D_{j+1}).
\]
Indeed put \(a=E(f\mid D_j),\,c=E(g\mid D_j)\). The full proposal for A has a common kernel K at these data. Conditional accepted measures have densities \(a u,c v\) against K, with \(u,v\in[0,1]\). Where \(ac>0\) their affinity is at least \(\sqrt{ac}\int (u+v-1)dK\). The deficit from \(\sqrt{ac}\) is bounded by \(\sqrt{a_{\rm rej}c}+\sqrt{a c_{\rm rej}}\), using \(1-\int u\le\sqrt{1-\int u}\) and the analogous inequality for v. This holds also at zeros. Integrate and use Cauchy conditional on \(D_{j+1}\) and the rejection bound. Forgetting \(D_j\) can only raise the accepted affinity by Cauchy, and domination bounds it by \(T_j B(A)\).

**FAILED, direct conversion.** A multiplicative affinity estimate does not give the *difference* from the affinity on Y when f and g overlap. For squared error, a bad draw with small U might face good draws under the same report with very large U. Bounding rejection weighted by the square on its own draw leaves the other square uncharged. Row 2755 §38 warned about this. The new feature to exploit is a succession of annuli with arbitrarily narrow widths in a bounded buffer.


### 2. A defect in an input that matters here

**FAILED deduction, [2755 §35.1](drafts/push/2755.md#L474), just before (130).** The argument gives a term
\[
  2\mu(\mu[b\mid V]\,z),\qquad z=\mu[g\mid V].
\]
It uses \(2\mu(bg)\) instead. These need not agree. The acceptance test of §35.2 also sees the hidden free caps in \(B^0\), so its measurability on the announced data has not been established.

**PROVED finite check.** Use trivial common data, \(w=1\), \(P(V=1)=a=1/512\). Take \(F=0\) for \(V=0\), and on \(V=1\) take \(F=63,-1\) with probabilities \(1/64,63/64\). Put \(G=F,\ f=F/\sqrt{63a}\), so \(g=f^2\). Let the middle and next sections carry F, let the proposal at \(V=1\) give 63 and at \(V=0\) give 0, and reject just on \(F=-1\). The accepted joint law is a submeasure of the original with price 1. The rejection mean is below \(1/256\). Here \(u=0,\ d_*=1\) since \(E[f\mid V]=0\), and \(r_*=\gamma_*=1/64\). The left term without the factor 2 is \(63/64\), not \(1/64\), and the right side of (130) is \(1/8\). Rejection can use a local copy of F in a hidden cap. This is a counterexample to the one-step inference, **not** a counterexample on Wilson or to (128). In particular here the source is concentrated in the rejection cube, unlike the terminal source in (128). The fourth-moment calculation (121) uses the unweighted \(\mu b\) and does not have this defect.


### 3. Local physical input, with a narrowing buffer

**CITED as explicit hypotheses, not verified here.** Use [2615 §4.4](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L443) on a fixed sufficiently large reference four-torus. In lattice units \(a_0=d_N\) is one physical unit, mesh \(1/a_0\). The reference side is \(\mathcal P a_0\) with fixed allowed \(\mathcal P\). Take \(\beta=\beta_N(\mathcal P_0)\), or any of the matched \(\beta_N(\mathcal P')\) for which the same reference chain is available. Use the slowly growing calendar specified there. In particular \(b(t)=\bar b+g_0\log(a_0/t)\), \(g_0=11/(3\pi^2)\), \(\beta=O(1+\log a_0)\). I take as inputs:

* Theorem S′ of §4.5, a log cross-ratio bound \(b(t)^D(\varrho/t)^{3+\epsilon}\) between concentric cubical shells of radii R and \(R+t\) with \(2t,R+t\le\varrho\le\mathcal P a_0/8\), \(1\le t\le a_0\), \(b(t)\) sufficiently large and \(b(t)^2\ge\log\mathcal P\).
* Proposition F.2 and its tower locality in [Appendix F.2](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L1916). For site lists \(X,Y,Z\) with \(d_\infty(X,Y)\ge h\), retain original Z, draw the tower from its \(h/5\) neighbourhood, and replace the links at X by a draw conditional on that tower in the reference law. On the original three lists, for the resulting law Q and the true law P,
\[
 Q(E)\le C e^{C_0}\big(P(E)+e^{-4\Lambda}\big)^\theta,\qquad
 C_0\le C b_m|\mathsf A_m|,\quad
 1/\theta\le C(n+1)1000^n b_{m'}^2,\quad 0<\theta\le1/4.
\]
Here \(\mathsf A_m\) is the coarse X list, \(\Lambda\ge1\), \(m,m',n\) as below. Only this direction is needed. This follows in the notation of F.2 because the conditional draw has exactly the X marginal given the tower, independent of Y there. No test on the extra tower variables is asserted.
* The first input uses (I0)–(I6). For the second, plain (I2),(I4) are insufficient. One needs their common-data versions F.1(a),(b) and the statement on extra outputs, derived there from (R1)–(R5),(R4′) in Appendix D, in addition to the chain, density, majorant, sparsity and weighted erasure assumptions. Use (I7) for the same coupling on a different fixed reference period, including the late-level threshold for the bounded shift. The uniform family (I8) is needed only to claim coverage of arbitrary large bare couplings with the corresponding unit, which I do not require. No S″, pins touching the comparison lists in the shell estimate, matched stress insertions or assertion about the value of the renormalized coupling is used. These are conditional physical-scale results. I rederive the local estimates from these two cited comparisons; I have not re-proved the renormalization group inputs.

**PROVED given those inputs.** Work in bounded physical boxes. A list of observations A in a reference box may use the whole wall. Let the links of A to be simulated be M. There is an outer cube containing M, a distance at least \(4h\) from its bases to the boundary. Keep the tangential boundary and the remainder of A. Take Z to contain the bases of remaining observations within \(2h\) of M, and Y the other bases and those of the boundary. X is the set of bases of M. Where a base is shared with retained directions put it in Z as well. The tower contains the original Z links, so a shared direction is unchanged. The simulation is allowed the original remainder and all links out to \(h/5\) from Z. Tests use only A and the boundary. Exterior observations can be reinstated using the true exterior conditional law given this boundary. The simulation reads strictly inside it apart from the unchanged observations. This rederives the part of the local construction in 2755 needed here.

More quantitatively let \(j\ge1\), \(h=\lfloor c a_0/j^2\rfloor\), with c small, and use a further padding of at least \(h\) outside the test cube. Use \(h\ge10\). For all the levels in use \(b(h)\asymp 1+\log j\) with constants allowed to depend on c, and c can make the lower bound arbitrarily large. By S′ the kernel on the entire test cube given **any** exterior of the padded cube, compared with its reference marginal, has density in
\[
                   [e^{-C j^{12}},e^{C j^{12}}].                 \tag{1}
\]
Indeed take \(t=h,\epsilon=1\), and \(\varrho\) bounded in physical units. The log bound is \(C j^8(1+\log j)^D\le C'j^{12}\). The cross ratio is unchanged by multiplying either endpoint law by a density. Integrating the cross-ratio inequalities first against the two other endpoints bounds the joint density relative to the marginal product in both directions. Extend from the inner shell to its whole inside by the common conditional kernel. The finite Wilson density is positive and continuous and the specification depends only on the boundary. This explains uniformity, including for arbitrary outside conditions on a much larger lattice.

Here is the price in F.2 with an index that increases as the available space decreases. The level spacings are \(a_i=d_N/d_i\), \(b_i=b(a_i)\). Starting from N take as many fine steps as fit within \(\sum (w_i+2)a_{i-1}\le h/20\), \(w_i=\lceil b_i^{90}(8\Lambda+b_i^2)\rceil\), down to \(m'\), then as many thin steps with \(w_i=\lceil b_i^{2000}\rceil\) in a second \(h/20\) down to m. Each spacing ratio \(l_i\ge3\) tends to infinity, \(l_i\le\log\log b_i\) late. The sums including one more step are bounded by twice their coarsest terms at late levels since \(b_{i+1}/b_i\to1\). The used spacing \(a_m\le h\) follows from the last step or \(a_N=1\); hence all levels are late by small c. Failing the next-step tests yields
\[
 a_m\ge h/(C b_m^{2001}),\qquad a_{m'}\ge h/(C b_{m'}^{93}\Lambda).
\]
Consequently \(b_m\le 2b(h)+C,\ b_{m'}\le 2b(h)+C+2g_0\log\Lambda\) by absorbing a fixed multiple of \(\log b\) in \(b/2+C\). Also \(l_m^n\le a_m/a_{m'}\le C b_{m'}^{93}\Lambda\), \(n=m'-m\), using monotonicity of the calendar. Count the entire coarse reference torus to get \(C_0\le C j^8(1+\log j)^{8005}\le C' j^{12}\). Choose c so small that \(\log(1000)/\log l_m<1/200\) at every used level. For \(\Lambda\ge j\) this gives
\[
                         \theta\ge c_1\Lambda^{-1/50} .            \tag{2}
\]
Indeed \(1000^n\le(C b_{m'}^{93}\Lambda)^{1/200}\), and the remaining logarithmic powers are absorbed. The estimates allow \(n=0\).

Choose \(\Lambda_j=L j^{20}\), \(L\ge1\) a fixed sufficiently large constant. On the *reference* A and boundary list reject where the proposal density relative to truth exceeds \(e^{\Lambda_j}\) (also any singular part). The true probability of that set is at most \(e^{-\Lambda_j}\). F.2 and (2) make its proposal mass at most \(C\exp(Cj^{12}-c_1\Lambda_j^{49/50})\). Transfer both the input to the randomized test and the true list by (1). The accepted list costs at most \(e^{\Lambda_j+2Cj^{12}}\) times truth and rejection has conditional probability at most \(C\exp(2Cj^{12}-c_1\Lambda_j^{49/50})\) given the padded exterior. These statements hold jointly with exterior variables. To see the joint domination even for tests also using the wall portion between the two boundaries, first disintegrate the reference accepted inequality on the unchanged test boundary. Within it the Gibbs law is the same for all exterior fields. Thus the accepted-list comparison can actually use \(e^{\Lambda_j}\) alone. Only the **mean** rejection uses padding. In particular we may use
\[
            T_j=\exp(2L j^{20}),\qquad
            \eta_j=\exp(-c_2 L^{49/50}j^{98/5}).                   \tag{3}
\]
The test is private to a proof. No observation is selected or modified using its outcome.


### 4. Independent holes in a test of two laws

**PROVED under §3.** A is the full section of spatial links at time zero. In a slab \(|t|\le 5r\), erase the entire column meeting \(|x-x_*|_\infty\le r\), for fixed physical r. All links here and below have both ends in the slab. Let \(D_1\) denote the surviving slab. Let W contain the entire exterior of the open four-cube of radius \(4r\) at this point including its boundary. Arbitrary remote data in W may be supplied in common to all experiments, and observations outside this cube need not fill a slab, provided the unchanged part of A and the local rims specified below are available. For all nonnegative integrable \(f,g\) of W, simultaneously,
\[
             \boxed{ B_{f,g}(D_1)\ \le\ K(r) B_{f,g}(A). }          \tag{4}
\]
The constant is finite independent of the mesh, the rest of the wall and the two laws. The same comparison holds for arbitrary two mixtures of exterior pins, using affinity of their two report laws, with no default vacuum distribution required. Indeed take the prior giving their sum divided by two and the weights to be their densities against that prior. One can even use fixed pins. Formula (1) bounds the test-cube law for each pin and all subsequent estimates disintegrate on boundaries separated from those pins. On an intact trial allow observation of the \(4r\) boundary, denoted Y, and the unchanged wall outside. If the two hypotheses give disjoint laws there, the intact affinity vanishes. An **independent** public Bernoulli hole of probability \(p\le 1/(2K)\) therefore gives affinity at most half the original. The choice uses no links, including on exceptional configurations.

**Proof.** Put \(r_1=r,\ r_{j+1}=r_j+32c/j^2\) in physical units, c small enough that every radius is below \(2r\). Let \(D_j\) erase to radius \(r_j\). In the old A simulate all spatial links based at radius at most \(r_j+2c/j^2\). Use the test cube of radius \(r_j+10c/j^2\) and padding out to \(r_j+14c/j^2\). Round radii down in lattice units. Up to \(J=\lfloor\sqrt{c a_0/20}\rfloor\), the gaps absorb all integer endpoints. The retained bases near the simulated patch are more than \(h/5\) plus two links from the missing region of \(D_j\), even after including crossing links. Thus \(D_j\) supplies the proposal. \(D_{j+1}\) and W are exterior to the padded cube. Section 1 gives
\[
 B(D_1)\le\sum_{j=1}^J T_j\prod_{i<j}2\sqrt{\eta_i}\ B(A)
                   +\prod_{i\le J}2\sqrt{\eta_i}\ B(D_{J+1}).     \tag{5}
\]
For the last hole fill all missing spatial links on the thin wall by product Haar independently of the retained ones. The joint law with W is dominated by \(e^{C_r(1+\beta)a_0^3}\) times the true joint law for this list: condition first on every other link, count at most six incident faces per link and bound the oscillation of each log factor by \(2\beta\). Forgetting data increases affinity. Hence this same factor bounds \(B(D_{J+1})/B(A)\) in the sense of inequalities, including at zero. For \(J=0\) the same argument works directly.

Now \(\sum_{i<j}i^{98/5}\ge c_3 j^{103/5}\) for \(j\ge2\), by using the last half of the sum. This power **exceeds 20**. The series in (5) converges, and the last product absorbs even \(\exp(C_r(1+\log a_0)a_0^3)\) since \(J\) grows like \(\sqrt{a_0}\). This proves (4). The summability uses increasing truncation thresholds in successively thinner comparison regions. One fixed rejection threshold would not suffice.

**PROVED, many-site version for specified alternatives.** Use disjoint \(4r\) cubes, and two deterministic exterior conditions. At each site compare the law of that cube's part of A with the law on the surviving part of the slab. Use common exterior wall links in both experiments, and the \(4r\) tangential shell at retained sites. If exterior wall values differ the new affinity is already zero. Otherwise let d be the number of differing shell values. Given the exterior, multiply the affinities of the local reports because the interiors are independent. The independent public masks contribute an arithmetic mean of affinities at each site, since their probabilities are identical in both experiments. At a differing shell that mean is at most \(pK\) times the old affinity by (4); at an equal shell the old local affinity is one. Extra links only lower the new affinity. Consequently
\[
                B_{\rm punctured}\le(pK)^d B_{\rm thin}.           \tag{6}
\]
For the local version of (4) use just the cube portions of the lists, with boundary links assigned to the exterior. Wall links crossing the shell have fixed external portions or are among the unchanged links. The proof needs only the simulation, the retained data covering what is not simulated, and the nesting for (5). It applies with this restriction. If the slab outside the cubes gives other distinguishing data (6) may of course be trivial. For a pair of **product** laws on the pins the same calculation works on sites where the two pin laws are mutually singular and on others where they coincide, with identical common external wall data and conditional product fillings. This does not assume the Wilson marginal on the pins is a product.

**FAILED extension by naive mixing.** Affinity can increase when labels of the pin alternatives are forgotten. Applying (6) to fixed pin pairs and integrating is not an upper bound on the affinity of two arbitrary mixtures. Nor does a report revealing an individual shell usually identify a remote sign. The next question is how to use (5) without multiplying an error by the number of sites.


### 5. From a patch to a complete wall and back to the same estimate

**PROVED under §3.** Write \(\mathcal I(H)=-\log B(H)\) for two probability laws on reports. I use multiplicative affinity inequalities if either side has zero affinity. A loss of at most k in \(\mathcal I\) means \(B(\text{new})\le e^k B(\text{old})\). The two starting measures can be arbitrary mixtures of different pins. They must have the ordinary Wilson specification in the boxes to be used, for instance any two measures tilted by different nonnegative functions of a remote exterior. This freedom is important for reuse.

#### 5.1. Clearing a list

**PROVED.** Use four-dimensional distances between bases in this paragraph. For any fixed radius u and sufficiently small fixed \(v>0\), one may replace *any list* A with a sublist of
\[
                  A^{+v}\setminus Q_u^\circ                         \tag{7}
\]
at a cost \(k(u,v)<\infty\) uniform in the mesh. Enlarging a list here permits all directions at its nearby bases. One can keep exactly the unchanged links and add only links near retained links needed for simulation. Use a valid ordinary specification on \(Q_{4u}\) with a little slack. Additional common observations outside \(Q_{4u}\) can be carried along, including an arbitrary fixed function of exterior variables.

To prove it, take the construction of (5) with \(r_1=u\), \(c\ll v,u\), and use four-cubes instead of vertical columns. Let \(D_j\) consist of A and the links in its v-neighbourhood restricted in both cases to bases outside the open \(r_j\) cube. For M take the links of A based in the \(r_j+2c/j^2\) cube. The test boundary is farther than \(4h\) from M, the Z bases of the unchanged list are outside M's cube, and the tower input lies in \(D_j\). The next \(D_{j+1}\) avoids the padded cube. Thus the same proof works, using the crude terminal cost \(\exp(C_u(1+\beta)a_0^4)\), absorbed since \(103/10>4\). The assertion about adding only links near retained ones follows by using for \(D_1\) the unchanged list at step 1 and the union of the later such lists and their required neighbourhoods, with the same convention at each j. In particular no expansion is necessary where there are no observations. A bounded range of coarse meshes can instead use the direct Haar bound, deleting without expansion. Nothing presumes a spatial Markov property of a marginalized wall.

For later use here is the covering argument in detail. Partition the lattice at a small fixed physical pitch s into cells of that order (integer widths between \(s a_0/2\) and \(2s a_0\), grouping a short final interval with its neighbour). Use \(u=4s\) at a cell centre. Colour cells whose \(Q_{4u}\)'s meet with different colours. The number of neighbours is bounded by an absolute constant, by counting disjoint cells in a cube of side \(O(s)\); greedy colouring therefore needs at most a fixed q colours. A periodic mesh can be coloured in exactly the same way. Choose \(qv<s/10\), including rounding slack on fine meshes. In one colour one incurs at most v expansion, even processing the cells consecutively: areas of possible change in different cells of this colour are disjoint and separated by more than v. Across all colours every final base has an ancestor in the initial list within \(qv\). Follow such a base backwards. At the colour of its own cell that ancestry would have to be outside the \(4s\) cube but within \(qv\) of the final base, impossible. Thus **no base survives in any cell scheduled for clearing**. This argument applies to an arbitrarily shaped finite set of cells, without processing any other cells. The price is k times their number. Use fine meshes for this construction. When \(a_0\) is bounded, the same counting with the incident plaquette bound costs a fixed constant per unit region. For a later application in which all bases disappear it suffices to schedule all cells within s of the original list.

For example, if the full thin wall on a spatial torus has physical sides \(L_i\) bounded below by \(\ell>0\), and the two laws have the ordinary specification throughout a fixed open strip \(|t|<\tau\), choose s small in terms of \(\tau,\ell\). The entire wall disappears after at most \(C_{\tau,\ell}L_1 L_2 L_3\) such operations. Hence
\[
                  \boxed{\mathcal I(A)\le C_{\tau,\ell} L_1L_2L_3.} \tag{8}
\]
No hypothesis on the law at the ends, aspect ratio, or spectrum. Affinity one at the empty list is the terminal condition. This gives an upper bound on how well the full wall can distinguish even two optimally chosen remote alternatives. It charges every observed side. The \(3+\epsilon\) in the corresponding comparable-side transfer bound of [2615 §4.5, S3](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L727) becomes 3 below. No uniformity in \(\tau\downarrow0\) is intended.

#### 5.2. A doubling rule with a two-dimensional error

**PROVED.** Here is a version that takes a bound at one size as its input. Use a fixed physical unit b small enough that the boxes below fit in the ordinary strip (say \(100b<\tau\)). On fine meshes take b to be rounded down to an integer number of links, still between half its nominal length and the nominal length. Use half-open cubes of bases. Define \(H(m)\) for side \(m b\), \(m\ge1\) integer, as the least uniform nonnegative price of the following replacement in arbitrary sufficiently large spatial tori or boxes:

* Start with any list on the thin wall, and optionally additional link reports at spatial distance at least \(3b\) from the tile. Require ordinary specification in the strip over the tile and its \(3b\) neighbourhood, under both laws. Use embedded neighbourhoods and no extra pin inside. The optional reports can also be outside the strip, with common remote functions allowed if separated from all test cubes.
* Keep the list outside the tile. Inside, replace the thin list by all links in the **inside border** of spatial width b and time range \([-b,b]\). Membership uses bases. No other additions are allowed.

Finiteness \(H(m)\le C(m+1)^3\) follows by the covering argument. Schedule all cells meeting the spatial tile at \(|t|\le b/2\) **except** those wholly in the inside border and staying within it, taking \(s\ll b\). Equivalently just schedule all cells meeting the spatial core at distance \(>b\) from the edge, in this time range. They stay away from the exterior, so the original outside links remain, no added links reach outside, and every added link is at time at most b. Insert the remaining allowed links by monotonicity. This works also for empty cores.

Use the same definition at both sizes, with a maximum over smaller sides as made precise below. For \(m\ge 20\) use eight inset children of side \((m-8)b\), concentric in the respective octants. Their outside gaps are \(4b\) and their mutual gaps at least \(8b\). Previous child borders are admissible common data. Instead of requiring monotonicity of H, one may from the outset use the nondecreasing envelope
\[
                   H_*(m)=\max_{1\le n\le m} H(n).
\]
The cost is at most \(8H_*(m)\). Residual observations inside the parent lie in a fixed-width neighbourhood of a bounded number of spatial faces, with time extent at most b. Clear those at distance \(>b\) from the parent edge, scheduling all cells meeting this part of the residual set **and its s-neighbourhood**, restricted to the spatial core (schedule cells intersecting the core). There are at most \(C(m+1)^2\) by counting two long and two bounded coordinates. Use \(s<b/1000\). No exterior links are affected. Near the parent edge only the thin original list could reach the unscheduled border with additions, since the child reports start at \(4b\) and motion is \(<s\). Thus even near the edge the allowed time range is respected. All residual core reports are gone by the ancestry argument. For any smaller parent \(n\le 2m\), split into half-open octants of integer lengths differing by at most one, and use inset cubes of side \((\lfloor n/2\rfloor-8)b\) in them. The spare width changes by at most b. Bounded small sizes use the direct finite bound. The resulting exact statement is
\[
       \boxed{ H_*(2m)\le 8 H_*(m)+C(m+1)^2. }                      \tag{10}
\]
Thus the estimate iterates with a summable error after division by \(m^3\). In particular
\[
 \frac{H_*(2^k m)}{(2^k m)^3}
    \le \frac{H_*(m)}{m^3}+\frac{C'}{m},\qquad k\ge1 .
\]
Along each such ray the normalized prices actually converge: add the tail of the summable error to the successive normalized numbers to get a decreasing nonnegative sequence. The price measures worst-case log affinity. No strict decrease of the price **per unit wall volume** follows.


### 6. Consequence for the unconditioned neutral transfer

**PROVED under §3.** Let T be the one-time-step Wilson kernel on spatial links with product Haar reference. Put half the spatial face weights on each end and integrate the time links between them. Time reversal interchanges the ends, preserving Haar and the real plaquette traces. T is symmetric with strictly positive continuous kernel. Multiplying kernels exactly integrates intermediate spatial sections. No positivity of its nonleading eigenvalues is needed here. For \(n/a_0\ge\tau>0\), \(L_i\ge\ell>0,\ V=L_1L_2L_3\), I obtain
\[
 \boxed{\quad
 \sup_{x,x',y,y'}\log
    \frac{T^n(x,y)T^n(x',y')}{T^n(x,y')T^n(x',y)}
              \le C_{\tau,\ell} V .\quad}                         \tag{11}
\]
For \(n=2s\), pin the two ends at \(x,x\) or at \(y,y\). The two middle laws have densities \(T^s(x,z)^2/T^{2s}(x,x)\) and its y version. Their affinity is precisely
\[
               \frac{T^{2s}(x,y)}
                    {\sqrt{T^{2s}(x,x)T^{2s}(y,y)}} .
\]
It lies between \(e^{-C V}\) and one by (8) and Cauchy. Divide by both diagonal factors before taking the four-entry ratio. A uniform cross-ratio bound persists upon multiplying by a positive kernel on either side: multiply the pointwise inequality by the two additional kernels and integrate the intermediate indices. Thus use \(s=\lfloor n/2\rfloor\) and strip width less than \(\tau/3\) for \(n\ge2\). At one step with \(1/a_0\ge\tau\), the bare coupling and \(a_0\) are bounded in terms of \(\tau\); bounding the oscillation of the time faces directly suffices. This also handles coarse nondegenerate spatial lattices by counting faces with multiplicity. All constants in (11) are independent of aspect ratio at the stated lower side bound.

**PROVED, two consequences.** Write \(\lambda_0\) for the largest eigenvalue and \(\phi\) for a strictly positive normalized eigenfunction in spatial Haar \(L^2\). To see existence directly, the integral operator is compact by finite-rank approximation of its continuous kernel on a compact product (partition each factor into sets of small diameter). The largest absolute Rayleigh quotient equals the norm for a symmetric operator by polarization and rescaling. Taking absolute values of the maximizing functions makes the quotient positive and at least as large. For unit \(u_j\) approaching this maximum \(\lambda_0\), \(\|Tu_j-\lambda_0u_j\|\to0\) by expansion; compactness gives a converging subsequence. The eigenfunction is continuous and strictly positive by the kernel. Put \(\pi=\phi^2\,d{\rm Haar}\), \(p_n(x,y)=T^n(x,y)/(\lambda_0^n\phi(x)\phi(y))\). This kernel is symmetric and stochastic against \(\pi\). Integrating (11) with the two extra variables gives
\[
             e^{-C V}\le p_n(x,y)\le e^{C V}.
\]
Subtract \(e^{-C V}\) times the stationary projection and divide by \(1-e^{-C V}\) (increase C if needed). The resulting stochastic symmetric kernel contracts \(L^2(\pi)\) by conditional Jensen. Hence every nonconstant transfer eigenmode satisfies
\[
 (|\lambda|/\lambda_0)^n\le1-e^{-C V},\qquad
        -a_0\log(|\lambda|/\lambda_0)\ge (a_0/n)e^{-C V}.           \tag{12}
\]
This proves simplicity as well. Take \(n=\lceil\tau a_0\rceil\). The strict loss applies to the full neutral space with **no** side observations and survives refinement at fixed physical volume. For \(n=2s\) also
\[
        \int p_{2s}(x,x)d\pi(x)=\iint p_s(x,y)^2d\pi(x)d\pi(y)
                  \le e^{C V}.
\]
By Bessel on any finite orthonormal family of eigenfunctions, the number of modes with physical decay energy \(\le E\), counting multiplicity, is at most \(\exp(C V+2sE/a_0)\). This includes the constant. Both results apply before any passage to a continuum subsequence.

**ARGUED, scope.** On doubling all spatial sides the proved area price is multiplied by eight. In particular (12) allows exponentially small gaps in the volume. The improvement is an exact extensive bound, and a local rule feeding the same bound at the next size. It supplies no positive lower bound as \(V\to\infty\). A bounded finite-state factor at fixed physical pitch with bounded local face energies has the same area estimate by direct counting, independently of its correlation length. Appending it to the Wilson field would add the two log prices for product pins. This is why the size dependence matters even when the sides have been fully paid for.


### 7. Free light fails the local rule even on a flat wall

**PROVED.** This control does not use a hidden one-dimensional mode in a conducting annulus. Take a finite contractible four-dimensional box, for example \([-20r,20r]^4\), with free real Maxwell density proportional to \(\exp(-\|dA\|^2/2)\) modulo gradients. Here d is the oriented plaquette sum. A curl-free cochain on the box is a gradient by path integration, commuting successive coordinate steps through faces. Pin a spanning tree to zero, first spanning the connected surviving slab of §4. Thus restrictions to the surviving links do not acquire information from a remote gauge fixing. The conclusion holds also with only loop readings there. Use a sequence of meshes \(a\to0\) dividing r.

There are two alternatives formed by tilting the **same** Gaussian law by positive, even, gauge-invariant functions of W, such that the ratio in (4) is arbitrarily large. In fact at a sufficiently fine fixed mesh *no finite constant* works. This also violates the independent-mask inequality with any fixed positive chance of an erased column, even if an intact site is allowed to disclose everything. The alternatives can be extremely rare under the untilted law. The statement is about the uniform estimate over all exterior weights.

#### 7.1. A harmonic displacement

**PROVED.** Label space coordinates 1,2,3 and time 4. We need a harmonic polynomial h in four real variables approximating \((x_1^2-x_3^2)/2\) in a small closed ball about the centre (radius \(r/5\)), and zero on
\[
 K_2=\{ |t|\le 6r,\quad 3r/4\le |x|_\infty\le 21r\}
\]
with errors at most \(\epsilon\) through order two. For completeness, let K be this union. Its complement is connected: the central passage opens at top and bottom and the ball leaves room to go around it. Work in the finite product of copies of \(C(K)\) for the derivatives of order at most two. If the specified jet were outside the closed linear span of harmonic polynomial jets, a continuous linear functional separating them would annihilate those polynomials (Hahn–Banach). Here is also the extension argument used in this invocation: on the span of the closed subspace and the specified jet give the jet value one, bounded by inverse distance to the subspace. A real linear functional bounded by \(M\|\cdot\|\) extends across one additional vector v by choosing its value between the supremum of \(l(u)-M\|u-v\|\) and the infimum of \(M\|w+v\|-l(w)\) on the old subspace; the triangle inequality orders the endpoints. Taking a maximal extension gives the functional on the product.

Apply that functional to the x jet of \(|x-y|^{-2}\). The resulting real analytic function off K vanishes for y sufficiently distant: expand in homogeneous x degrees about zero, converging with two derivatives on K by the geometric series for the inverse quadratic denominator when \(|y|\) is sufficiently large. Each homogeneous term is harmonic by the Laplace equation degree by degree. Locally in y the same series about any point off K has positive radius uniformly on K. Analyticity therefore propagates zero along paths by overlapping balls. Now take a smooth compactly supported function equal to the desired polynomial near the ball and zero near \(K_2\). Its Laplacian is supported away from K. Convolution of its negative Laplacian with \(|x|^{-2}/(2|S^3|)\) gives back the function: integrate twice by parts outside a small ball using harmonicity, the normal derivative flux of magnitude \(2|S^3|\), and the vanishing \(O(\delta)\) boundary term at radius \(\delta\) from the undifferentiated kernel. The jets on K are thus uniform limits of linear combinations of the jets just annihilated, a contradiction.

Use an exactly discrete harmonic polynomial \(h_a\) converging coefficientwise to h at fixed degree. Indeed the centered lattice Laplacian divided by \(a^2\) is \(\Delta+E_a\), with \(E_a\) lowering degree by at least four and having coefficients \(O(a^2)\) on each fixed polynomial space. A right inverse R of \(\Delta\) raising degree by two is obtained by twice integrating in \(x_1\) with zero integration constants (operator J) and summing \(J\sum_{k\ge0}(-\Delta_{\perp}J)^k\); this terminates by degree in the other variables. Subtract \(R(I+E_a R)^{-1}E_a h\) from h, with the inverse again a finite geometric series. This gives the claimed polynomial.

Put on links \(B_1=\nabla_2^- h_a,\ B_2=-\nabla_1^- h_a,\ B_3=B_4=0\), where \(\nabla_j^- h_a(z)=h_a(z)-h_a(z-a e_j)\) without division. Backward divergence vanishes by commutation. On interior links \(d^*dB=0\): expanding the face sums gives the negative lattice Laplacian of each component plus the forward derivative of the backward divergence. Only boundary links of the large box can therefore occur in \(\langle dB,dA\rangle\). The linear functional is gauge invariant and supported on W. On the central ball \((dB)_{12}/a^2\) approximates \(-1\) with error at most \(2\epsilon+o(1)\), and on the surviving slab with some slack all components of B and dB are bounded respectively by \(C\epsilon a\) and \(C\epsilon a^2\), for sufficiently fine mesh depending on h. These follow by taking differences, using convergence of the derivatives on compact sets. The outer boundary in this example is remote from the test cube. I do not require the tilt to be on just one time half.

#### 7.2. The actual observation norms

**PROVED.** The energy norm on the quotient is \(\|dB\|\). For any linear report H let \(q_H\) be the smallest energy norm among displacements giving the same report as B, using the stated gauge when needed. Whiten the finite Gaussian by choosing an energy-orthonormal basis. Orthogonal projection off the kernel of the report then gives this minimum, and the observed laws of shifts zero and \(sB\) have affinity \(\exp(-s^2 q_H^2/8)\) by completing the square. If a scalar linear test of the report has variance at most M and shift b under B, then \(q_H\ge |b|/\sqrt M\) by Cauchy.

For the surviving slab \(q_{D_1}\le C_r\epsilon\). Multiply B by a smooth cutoff equal to one on the surviving links, supported where the preceding small bounds hold, using slack between \(3r/4\) and r and between \(5r\) and \(6r\). Restrict to the finite box, with no exterior jumps in the free action. The face sums of the product are bounded by \(C_r\epsilon a^2\) by the difference rule and there are \(O_r(a^{-4})\) faces. The prescribed tree convention preserves the report since the two displacements agree also on the tree paths in that slab.

For the full thin wall, \(q_A\ge c_r>0\) independently of small \(\epsilon\). Take a nonnegative smooth weight w of positive integral supported in the central spatial ball of radius \(r/10\). Test
\[
        L_0(A)=a\sum_x w(x)(dA)_{12}(x,0).
\]
The shift has magnitude bounded below by a positive constant by the Riemann sum and the sign on the ball. Its variance is bounded independently of a. To check this last, write \(L_0\) as the average of \(L_t\) over \(0\le t\le r/10\) plus the average of \(L_0-L_t\). The first is a linear combination of face variables with coefficients \(O_r(a^2)\). Telescope the differences in time. The alternating sum of curls around each elementary 124 cube vanishes by edge cancellation, so each time difference of a 12 face is a signed sum of spatial differences of 14 and 24 faces. Move the spatial differences onto w by summation by parts. Each coefficient is again \(O_w(a^2)\), since the fraction of averaging times using a given step is at most one. Thus the squared coefficient norm is bounded. The vector of all curls is standard Gaussian on the linear range of d by the energy norm definition, so projection bounds the variance by that squared norm.

Choose \(\epsilon\) and then one mesh giving \(q_A>q_{D_1}\). Use the unshifted law and the equal mixture of its shifts by \(\pm s B\), with exterior density
\[
                e^{-s^2\|dB\|^2/2}\cosh(s\langle dB,dA\rangle).
\]
By concavity and subadditivity of square root, affinity to the mixture lies between the single-shift affinity and \(\sqrt2\) times that value. Even a report of just \(|L_0|\) on the old wall gives the needed exponential upper bound by the same scalar calculation (the likelihood is even). Therefore \(B(D_1)/B(A)\ge 2^{-1/2}\exp(s^2(q_A^2-q_{D_1}^2)/8)\to\infty\). With an independent hole of probability p the new affinity is at least \(p B(D_1)\). This failure involves neither a chosen mask nor a charged observable. For the complete-wall version (8) one may also use a harmonic displacement with a nonzero central flux and allow arbitrary exterior pins. The uniform-in-weight obstruction uses noncompact amplitudes. It is not a proof that every massless *compact* sector fails this test.


#### 7.3. Failure with a time buffer alone

**PROVED.** For the tile price one can put the sources on time ends only. Take the spatial tile well inside the approximation region, for example \([-10r,10r)^3\), its border of width \(b\le r\), and time range \([-b,b]\). There are no outside reports. On a very large periodic space prescribe the scalar \(h_a\) at two adjacent time levels 0 and a over the spatial cube of radius \(20r\), with arbitrary continuation outside. Extend it in both time directions by the lattice Laplace equation, which solves for the next level with coefficient one. The result agrees with the polynomial wherever the backwards dependence cone (at most one more spatial step per time level) fits. Form the same B from spatial differences. The tilt in a long finite time strip uses only end sections since the divergence and harmonic identities now hold everywhere in space. Use the real gauge law with the flat spatial periods removed on one end section, subtracting the corresponding constant cochain from the displacement if needed. Alternatively use a contractible, larger free spatial box: initialize the **spatial one-form** B on two consecutive sections by the adjoint spatial curl of spatial 12 face values \(h_a\) cut off away from the cube, with sign chosen to give the preceding B. The adjoint of the face sum gives precisely the two backward differences in the interior (reverse its sign if necessary). The initial spatial divergences vanish, as the curl of a gradient vanishes. Extend the spatial forms by
\[
 B(t+a)-2B(t)+B(t-a)=d_{\rm sp}^*d_{\rm sp}B(t),\qquad B_4=0.
\]
Divergence stays zero. This gives \(d^*d B=0\) on all links except spatial links at the two ends, by expanding the temporal faces. In the interior it is the scalar harmonic recursion componentwise; even using two spatial steps of dependence per time step leaves ample room through \(|t|\le 2r\). Take ends beyond \(100b\). This latter construction uses no period adjustment and the free-box quotient of §7. The inside-border report has the small-norm extension by the cutoff there, and the thin tile has the same flux witness. Thus the local price used in (10) really fails for light with separated time sources. For this test choose tree gauge first on the connected border. If the outer torus convention is used instead, take contractible local loop reports, so a constant cochain has no effect. The free-box version suffices.

### 8. Independent masks with the actual exterior integrated out

**PROVED under §3.** There is a many-site bound for general mixtures stronger in scope than (6). Keep the disjoint sites of §4. Let \(P_0,P_1\) be *any* two exterior reweightings of the Wilson law, possibly correlating all sites. Use the same independent Bernoulli mask under both, and let \(B_p\) denote the affinity of the two punctured slab laws including the public mask. Let \(A\) denote the complete thin wall. Then
\[
 \boxed{\quad B_p\le (1+p(K-1))^N B(A).\quad}                       \tag{13}
\]
Here increase \(K\) to be at least one. For a fixed set J of holes apply (4) successively at these sites, making just the local additions of §5.1 or keeping the local part of \(D_1\) in each test cube. Reports already added are external in the next operation. No extra reports are needed at unchanged sites. The resulting observation is contained in the punctured slab, so its bound \(K^{|J|} B(A)\) applies also to that slab. Conditional on each mask the same two laws are being used. Sum with the true binomial weights to get (13). In particular, for any \(a>0\), if the old affinity is at most \(e^{-aN}\), a sufficiently small **fixed positive** p keeps it below \(e^{-aN/2}\), without any information in the choice. This covers arbitrarily dependent mixtures. There is no guarantee on non-extensive exponents by (13) alone.

There is a strict factor for a second class. Suppose the two alternatives are supported on disjoint sets of shell records which differ on at least \(d\) sites for **every** cross pair. For precision one can use arbitrary measurable finite-valued labels of each local tangential \(4r\) boundary and their two support sets. An intact site shows that label. Masks with fewer than d holes have affinity zero. Therefore
\[
  \boxed{\quad B_p\le B(A)
       \sum_{j=d}^N {N\choose j}(pK)^j(1-p)^{N-j} .\quad}            \tag{14}
\]
If \(d\ge \rho N,\ 0<\rho\le1\), choose \(0<p\le K^{-1}4^{-1/\rho}\). The factor is then at most \(2^{-N}\). An example is to condition on at most a quarter versus at least three quarters positive signs among local neutral plaquette readings in hidden caps. At finite mesh disjoint such readings can have either sign on open link sets, so both events have positive ordinary probability. No assertion about their probability in the continuum is used. These need not be product alternatives. The factor in (14) relative to the **old** affinity, including even tiny old affinities, uses the Wilson comparison. The absolute bound by the probability of a large mask alone would not give it.

For an actual binary variable of prior probabilities \(\pi_0,\pi_1\) under the two-event experiment, if \(q=P(1\mid H)\), then \(E\sqrt{q(1-q)}=\sqrt{\pi_0\pi_1}B(H)\), by cancellation of the posterior denominator. This is a normalized posterior score and uses no labelled pair of field samples as public data. The optimal error \(E\min(q,1-q)\) is at most this score, and \(E q(1-q)\) lies between its square and half of it by Jensen and \(0\le\sqrt{q(1-q)}\le1/2\). Thus (13)–(14) are estimates for actual decisions. The extensive exponent and separated records are sufficient regimes with quantitative conclusions, not assumptions made in (7)–(12). For a general near-perfectly predicted sign whose error vanishes slowly, neither regime is established.


### 9. Rebuilding the two comparison inputs on just the fixed reference torus

**PROVED conditionally.** Here is a derivation to move the boundary of §3 down to the single-step assumptions. It is included because a supremum over arbitrary pins with a common list would be much stronger than what those arguments give. Only a **polynomial** small-padding price on one reference torus is needed. The argument below replaces use of S′ in (1) and derives the event bound as well. The imported statements that remain are the calendar and (I0)–(I7) of [2615 §4.4–4.5](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L443) with (I2),(I4) in the common-data forms [F.1 including the extra-output remark](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L1895). In particular the validity of those strengthened one-step estimates on the chosen chain is a premise, not inferred from unconditional mixing. The arguments with three lists and interlaced shells are reconstructions of that author's methods. No new claim of a derivation from the public Lean trees.

#### 9.1. The lists and the one-step estimates

Use the choices of m, \(m'\), \(w_i\) of §3, now for any admissible h with \(b(h)\) sufficiently large. Push X, Y, Z down separately: replace each set by the coarser blocks touching endpoints of its based links enlarged by \(w_i\) coarser blocks. For clarity write \(X_i,Y_i,Z_i\) for the *link data* on those sets at level i. Denote by \(X_i^+,Y_i^+\) the links in blocks touching the respective endpoints enlarged instead by \(\lfloor w_i/10\rfloor\); \(Z_i^+\) uses links with both endpoints in the analogous enlargement by \(\lceil w_i/20\rceil\). At m use the original level-m lists. Thus \(Z_i\subset Z_i^+\) as observations. Each descent moves at most \((w_i+2)a_{i-1}\) and their sum is at most \(h/10\). In particular the X and Y choices stay separated by more than \(10w_i\) blocks where needed, since \(w_i a_{i-1}\le h/20\). The lower fields used to form the common tower \(S_i=(Z_m,Z_{m+1}^+,\ldots,Z_i^+)\) can be generated locally: the (I0) reading distance \((\log b_i)a_i\) is swallowed by the next enlargement. Taking also the extra neighbourhoods for endpoint blocks puts the whole read inside \(h/5\). These are statements about generating the joint law of the selected links with the local block kernels (including shared seeds at adjacent blocks), not independence of adjacent links.

Use a downward arrow in *resolution* to generate coarse fields; in the reverse direction let \(K_i\) draw
\[
 Z_i^+\mid Z_{i-1},\qquad
 X_i^+\mid X_{i-1},Z_{i-1},Z_i^+,\qquad
 Y_i^+\mid Y_{i-1},Z_{i-1},Z_i^+ ,
\]
using the true conditionals, with independent last two draws. Write P for true-chain expectation with the level understood. Let \(p_i\) be the true law of \((X_i,Y_i,S_i)\) and \(q_i\) the law resampling X and Y independently conditional on \(S_i\), preserving both marginals with \(S_i\).

The fine-step hypothesis F.1(b) bounds mean total variation for replaced inside versus distant data by \(3|\mathcal D|\exp(-w/b_i^{81})\) when conditioning on coarse links covering the w enlargement and optionally the internal links of a fixed union of blocks. The extra-output clause permits the remaining distant coarse links and their descendants. Use width \(\lfloor w_i/3\rfloor\) on X and Y with the fixed \(Z_i^+\) and then on the enlarged Z without fixed data. Outside coarse links beyond the conditioning lists are distant by the block reading range. Thus for \(0\le H_i\le1\) on the three unexpanded lists, \(H_{i-1}=K_iH_i\),
\[
 |p_i H_i-p_{i-1}H_{i-1}|\le 3\delta_i,\qquad
 |q_i H_i-q_{i-1}H_{i-1}|\le 7\delta_i,\quad
 \delta_i=3(\mathcal P d_i)^4 e^{-\lfloor w_i/3\rfloor/b_i^{81}} .
\]
For the second inequality first attach the preceding X and Y lists independently using their respective true joint laws with the tower. The two replacements cost \(2\delta_i\). The marginal of \(Z_i^+\) with the preceding tower costs another \(\delta_i\) to replace by the first kernel. For each of the two preceding lists its conditional law given the tower and \(Z_i^+\) can now lose \(Z_i^+\) at cost \(2\delta_i\) averaged against that kernel: compare its joint law to the product using the Z replacement and then compare the two conditioning marginals. This proves the stated total. Since \(\log d_i=O(b_i)\) and \(b_i\) grows by at least a positive constant per step, the fine widths give \(\sum_{i>m'}7\delta_i\le e^{-4\Lambda}\) by a geometric bound at sufficiently late levels.

At thin steps write \(\Phi\) for the positive majorant in (I3) with the same lower kernels. For any list D let \(\psi_D=dP_D/d\Phi_D\) and \(v_D=\min(1,\psi_D)\). Then \(\psi_D\le 1+e^{-b_i^3}\), \(E_P v_D^{-1}\le3\) by integration. A conditional law of B given D changes from \(\Phi\) to P by the factor \(\psi_{B,D}/\psi_D\). In this calculation the common-data exchange F.1(a) compares the before and after expectations of any test in \([0,1]\) under normalized \(\Phi\), each by at most four times the square root of the other. Its inside reaches \(w_i/10\), its exterior starts beyond \(w_i/2\), conditioning on coarse data covering width \(w_i\) and optionally the fixed \(Z_i^+\). The extra-output clause is needed when carrying coarser history. Here \(b_i^{2000}\le w_i\le d_{i-1}\) by the collar budget.

For G in \([0,1]\) on the enlarged lists and any coarser history L made by the chain including the preceding lists,
\[
                        E_P G \le C(E_P K_iG)^{1/40}.                \tag{15}
\]
Multiply G by V, the product of v for L and the three input-output tuples of the displayed kernels. Dominate P by \(2\Phi\). Exchange X, Y and then Z, integrating each new draw before making the next exchange. The X and Y exchanges keep the enlarged common list fixed. After their integrations the Z exchange needs no fixed fine data. This costs three square roots. In the resulting reverse kernels made with \(\Phi\), each output-tuple v converts its kernel to at most twice the true kernel, and the L factor similarly converts the starting law. Thus \(E_P GV\le C(E_P K_iG)^{1/8}\). By the inverse first moments \(P(V<e^{-z})\le 12 e^{-z/4}\). Take \(z=-\log(E_P K_iG)/10\), by a limit at zero. This also works using just X or just Y with the true common data kept (include them in L for the density conversion), or just Z with no fine side lists used.

In the reverse inequality let W here denote the product of v on the three **input** tuples and \(\exp[-b_i^2(k_X+k_Y+k_Z)]\), using the three original level-i location sets for (I6). Each count is readable on its corresponding enlarged list. To see this, detecting more than \(\lceil b_i^4\rceil\) points joined by steps at most \(\lceil b_i^{40}\rceil\) needs at most that many steps from a specified point, plus the \(2b_i\) search and face slack, within \(b_i^{45}\). For G on just the unexpanded lists,
\[
                  E_P K_i(G W)\le C(E_P G)^{1/16}.                 \tag{16}
\]
Replace the starting law by \(\Phi\) and use the input v factors to convert the true kernels to at most twice the majorant kernels. Undo the three exchanges in reverse order. Apply (I6) to the union, since the sum of counts dominates the union count and G now uses only original lists. This last square root gives \(1/16\). The distinction between the domains of (15) and (16) is essential.

#### 9.2. Composing without losing a factor of the coupling at every step

At m let the artificial law start with \(Z_m\) true and the two sides independent given it. At cost \(e^{C_0}\) either way this equals the true coarse law in the sense of domination: the conditional log-density oscillation for X links outside Z is at most \(C b_m |X_m|\) by (I1), even given all other links, and averaging preserves the bounds. Let R be the law obtained by following this start with \(K_i\) up to \(m'\), with all enlarged lists retained, and P the corresponding true law. Iteration from the last step gives
\[
 P H\le C(e^{C_0} R H)^{40^{-n}},\qquad
 R(G W_{\rm all})\le C e^{C_0}(P G)^{16^{-n}}.                       \tag{17}
\]
H may use all the history; G uses just the final unexpanded lists. \(W_{\rm all}\) multiplies the n weights of (16). The constants are bounded by geometric sums of powers, and after integrating the last step the reverse weighted test is again on unexpanded lists.

Form Q using the true full common tower S up to \(m'\). Given S, start the two sides independently with their true conditionals given S, then draw each enlarged next side from its true law given the preceding unexpanded side and S. By induction the joint law of each preceding side, next enlarged side and S is true. In particular the top projection is \(q_{m'}\). Each of the \(6n\) factors in \(W_{\rm all}\) has its true marginal under Q. By (I5), \(E_P e^{k_X}\le2\) and likewise for the others: sets of total size l of contributing components have at most \(l/b_i^4\) components. Encode roots in the torus and walks of total length at most \(2l\) in the joining graph. This gives at most \(\exp(C l\log b_i+C l/b_i^2)\) choices including component sizes, using \(\log\mathcal P\le b_i^2\). The simultaneous bad-point cost \(e^{-l H_i^{1/6}}\) with \(H_i=e^{(\log\log b_i)^2}\) beats this and \(e^l\) for \(l>b_i^4\). Thus Hölder and the bounds on v give \(E_Q W_{\rm all}^{-1/(6(n+1)b_{m'}^2)}\le3\).

For clarity, the change of law Q/R costs only an exponential in n in the **reciprocal exponent**. Factor the density into the common tower density ratio and two lists of ratios of starting and transition laws given S versus the kernels of R. Each ratio J is a conditional density ratio of the form \(D/D_0\), where D is the true joint density relative to the following hybrid and \(D_0\) the corresponding conditioning marginal ratio. For an X transition at i take the true law of \((X_{i-1},S_i)\), draw \(X_i^+\) by the artificial X kernel and the later common levels by their Z kernels. For the start take the true pair \((X_m,Z_m)\) and draw the remaining common levels by Z kernels. For the common tower itself just use those kernels throughout and \(D_0=1\). Similarly for Y. By (15), stripping off the later common levels then the indicated transition, the true law of any event is at most C times its hybrid probability to \(\eta=40^{-(n+1)}\); this holds also for the marginals. Thus under truth \(P(D>z)\le Cz^{-\eta}\), \(P(D<1/z)\le 1/z\) for \(z\ge1\), also for \(D_0\). Integrating tails and applying Cauchy gives bounded moments of \(J^{\pm\eta/4}\). These marginal calculations hold also under Q. Hölder over the \(2n+3\) factors bounds both moments of \(dQ/dR\) of orders \(\pm\eta_1,\ \eta_1=\eta/(4(2n+3))\), under both P and Q. The density bookkeeping uses the positive joint densities on the distinct link lists in the reference chain, counting shared links once, as in 2615 F.2 step 3.

For \(z\ge0\) split (17) on \(dQ/dR\ge e^{-z}\) in the first inequality and on \(dQ/dR\le e^z,\ W_{\rm all}\ge e^{-z}\) in the second. With \(\eta'=1/(6(n+1)b_{m'}^2)\) this yields
\[
 PG\le C e^{-\eta_1 z}+C(e^{C_0+z}QG)^{40^{-n}},\qquad
 QG\le C e^{-\eta_1 z}+3e^{-\eta'z}+C e^{C_0+2z}(PG)^{16^{-n}}.
\]
Take \(z=-\log(QG)/2\) and \(z=-16^{-n}\log(PG)/4\) respectively. Restoring the fine steps gives the event estimate of §3 **both ways** with \(\theta=16^{-n}\min(\eta_1,\eta')/4\), whose reciprocal is at most \(C(n+1)1000^n b_{m'}^2\). This calculation does not convert a bound averaged over common links into one uniform in those links.


#### 9.3. Recovering the small-padding estimate from the no-common-list case

**PROVED conditionally, a shorter parameter choice for this application.** Fix a radius cap in physical units well inside the reference torus and let \(K_t\) be the supremum of the log shell cross ratios of width t within this cap. Cross ratios of a positive kernel cannot increase by composing with other positive kernels on either side, by the integration argument in §6. Thus \(K_t\) decreases with t. Write \(\lambda=a_0/t\). For \(\lambda\) sufficiently large I claim \(K_t\le\lambda^6\). This is enough for (1).

Induct on t, taking \(M=2\lceil\lambda^{1/10}\rceil,\ s=\lfloor t/3\rfloor\). If \(s<M\), then \(a_0\le C\lambda^{11/10}\). The face count in a shell of width one gives \(K_t\le C(1+\log a_0)a_0^3\le\lambda^6\) by enlarging the lower threshold on \(\lambda\). Otherwise put \(h=\lfloor s/M\rfloor\ge t/(8M)\). Shorten the outer interval if needed to \(2s+Mh\). Put M+1 interlaced tangential surfaces between its ends, spacing h and clearance s. In the unpinned torus their law R is a Markov chain with density against the individual marginals equal to the product of the adjacent pair densities \(h_j\), by shell separation. Let P be the joint law of even and odd lists and Q the product of those two marginals. Write \(\varphi=dP/dQ\). For independent interlaced chains e and f with law R,
\[
 F=\log\frac{\varphi(e_{\rm ev},e_{\rm od})\varphi(f_{\rm ev},f_{\rm od})}
                {\varphi(e_{\rm ev},f_{\rm od})\varphi(f_{\rm ev},e_{\rm od})}
\]
is a sum of the M adjacent log cross ratios, by cancellation of the same-side marginals. Integrating the corresponding inequalities over an independent pair of lists from Q gives \(|\log\varphi|\le MK_h\le\lambda^8=:\Lambda\) by induction and large \(\lambda\).

For specified endpoints \(x,y\) write \(R_{xy}\) for the pinned chain. Its density relative to R is the product of the two end-window pair densities divided by the full endpoint pair density, again by separation. Hence its relative entropy is at most \(2K_s+K_{\rm end}\), where \(K_{\rm end}\) denotes the cross-ratio supremum for precisely those two radii. Each individual log pair density is bounded by its own cross-ratio supremum by integrating against the marginals. Under \(R_{xy}\otimes R_{x'y'}\) the expectation of the reciprocal of **each** adjacent cross ratio equals the crossed endpoint partition product divided by the uncrossed one: swap the two tails starting at that edge in the defining integrals. Jensen on each edge and averaging show that the endpoint log cross ratio is at most \(E_{\rm pinned} F/M\). For \(q=10^6\), apply Jensen to the log of the exponential divided by the change-of-law density, then take the supremum over endpoints. Cauchy under \(R\otimes R\) separates the two numerator factors from the denominators and then the two denominators from one another. The result is
\[
 (q-2)K_{\rm end}\le4K_s+
       \log E_P\varphi^{2q/M}+\tfrac12\log E_Q\varphi^{-4q/M}.       \tag{18}
\]
Indeed the numerator factors are independent and the crossed lists individually have law Q.

Use §9.2 with common list empty for these separated sets (allow all based directions, testing the tangential ones). Here \(b_m,b_{m'}=O(1+\log\lambda)\) from the spacing bounds of §3. Counting even the whole coarse torus gives \(C_0\le C(\lambda M)^4(1+\log\lambda)^{8005}\le\lambda^5\) eventually. Since \(l_m\to\infty\), (24) as rederived in §3 gives \(1/\theta\le\lambda^{1/20}\) eventually: use \(1000^n\le (C b_{m'}^{93}\lambda^8)^{\log(1000)/\log l_m}\). For \(0\le z\le\Lambda\), \(Q(\log\varphi>z)\le e^{-z}\) and \(P(-\log\varphi>z)\le e^{-z}\). The two event inequalities now bound the opposite tails by \(C e^{C_0-\theta z}\); past \(\Lambda\) they vanish. Integrating with exponent at most \(\theta/2\) bounds each log moment in (18) by \(C+C_0\); \(4q/M\le\theta/2\) for large \(\lambda\). Finally \(K_s\le(4\lambda)^6\). Since \(4\cdot 4^6<q-2\), (18) closes the induction. All thresholds concern only the fixed reference period, calendar and admissible coupling shift. Insert \(t=\lfloor c a_0/j^2\rfloor\) to get (1). This completes the derivation from the indicated one-step hypotheses. It uses no large-period comparison as an input.


### 10. Arbitrary separators and ordinary periodic partition functions

**PROVED under §9.** The same removal argument yields (11) with **different** types of boundary at the two ends. Suppose that the faces of a finite Wilson region factor across a link separator S, with boundary data x on one side and y on the other. Require a free fixed physical neighbourhood of S in the ordinary specification, with enough room for the covering cubes of §5, and let m count cells meeting a one-pitch neighbourhood of S. After integrating each side write \(Z(x,y)=\int l_x(z)r_y(z)\,dz\) with z the separator links. Split factors living solely on S either way. For the two pin pairs \(x,y\) and \(x',y'\), clearing S gives a lower bound \(e^{-k m}\) on their affinity. On the other hand
\[
 \int\sqrt{l_x r_y l_{x'} r_{y'}}\le\sqrt{Z(x,y')Z(x',y)}
\]
by pairing the crossed factors. Hence the cross ratio is at most \(e^{2km}\). This proves, for example, \(K(R,R+t)\le C_\tau(1+R/a_0)^3\) in lattice units for \(t/a_0\ge\tau\), by using a shell at fixed physical distance inside the gap. No smoothness of the separator is required. The covering number, not the volume of a bounding box, is what enters. This use of Cauchy also gives a derivation of (11) without the equal-end reflection.

**PROVED, a physical size recursion for a partition observable.** For even periods on an ordinary four-torus write \(Z(B,t)\) for its partition function with three spatial sides B and time period t, now all lengths in physical units with admissible lattice multiples understood. Define
\[
        P(B,t)=2\log Z(B,t)-\log Z(B,2t),\qquad
        p(B,t)=P(B,t)/|B| ,
\]
where \(|B|\) is spatial volume. This removes the arbitrary constant per unit four-volume. When all sides are at least a fixed \(\ell>0\), one has
\[
                0\le p(B,t)\le C_\ell,\qquad
     |p((2L,B'),t)-p((L,B'),t)|\le C'_\ell\, t/L .                   \tag{19}
\]
Here \(B'\) denotes the other two spatial periods. To see the first bound use \(Z(B,t)/\lambda_0^{t a_0}=\int p_{t a_0}(x,x)d\pi(x)\) in the notation of §6. The integral is at most \(e^{C|B|}\) and at least one by writing the even power as a square and using Jensen. Moreover \(Z(B,2t)\le Z(B,t)^2\): apply Cauchy in the intermediate section to the two half-period kernels to bound \(T^{t a_0}(x,y)^2\) by the product of its two diagonal entries and integrate. For the second bound simply expand all four logs. The exact difference before dividing by \(2L|B'|\) is
\[
   P((2L,B'),t)-2P((L,B'),t)
       = P((2t,B'),L)-2P((t,B'),L).
\]
This equality uses the same bare coupling on the four tori. The right side is bounded in absolute value by \(2C_\ell t|B'|\) by using the first bound with a different time axis. In particular the densities on cubes of sides \(2^j L\) at fixed t converge with error \(\le 6 C_\ell t/(2^j L)\) from the j-th cube, by three changes of axis per doubling and a geometric sum. The error is uniform through refinement. This makes no interchange of continuum limits and does not assert a unique limit over different calendars or starting sides.

**FAILED for a spectral threshold.** At \(t\) proportional to L the right side of (19) is order one in **density**. The finite-volume gap in (12) is too small to make the thermal correction small at such t. Neither the cross-ratio estimate nor (19) bounds a lowest neutral energy away from zero as L increases.


### 11. Independent holes for arbitrary signals at almost linear count

**PROVED under §9.** There is a stronger use of the narrowing buffer. The original true links used in the rejection *probability* can be confined to a thin annulus. Consequently many proposals can be tried on the same slab. There is no need to find out which ones succeeded.

Use the full thin wall A and N fixed sites with disjoint \(4r\) cubes as in §4. Let B be the full slab \(|t|\le 5r\). Let D be the ordinary slab with independent holes of radius r all the way through, including their locations. Take a real \(G\) measurable off all the open \(4r\) cubes. For every \(3/4<\alpha<1,\ 0<\delta\le 1/2\) one can take
\[
 \boxed{\quad p=\exp[-C_\alpha(1+\log(N/\delta))^\alpha],
   \qquad
   \|E[G\mid D]\|_2^2\ \ge\ \|E[G\mid A]\|_2^2-\delta\|G\|_4^2 .\quad} \tag{20}
\]
Here \(N\ge1\). The masks are independent of **all** links. The cutoff and lateral volume do not enter the constant. With \(|G|\le M\) the last term may in particular be \(\delta M^2\). For \(\delta=N^{-k}\) at any fixed \(k>0\), \(N\ge2\) and \(\delta\le1/2\), the expected count is \(N^{1-o(1)}\). Since the variance of the count is at most its mean, the ratio to its mean tends to one in probability. This is a full-wall result with fixed physical thickness, no conditioning on lateral sides beyond the slab and no recovery assumption for a sparse array. The same argument covers two walls with disjoint cubes. The price for an arbitrary unbounded square-integrable G can instead be expressed by truncation below.

#### 11.1. Equal widths and many local proposals

Here are the exponents in detail. In §9.3 one can replace 6 by \(3+\epsilon\), \(0<\epsilon<1\), taking \(M=2\lceil\lambda^{\epsilon/10}\rceil\) there. In the base case \(O((1+\log\lambda)\lambda^{3+3\epsilon/10})\) suffices. Use the same \(\Lambda=\lambda^8\) since \(M K_h\le M (8\lambda M)^{3+\epsilon}\). In the interlaced case count only the X list. Each shell thickened by \(h/10\) has at most \(C(a_0/a_m)^3(h/a_m)\) level-m sites by subtraction of cubical volumes, with \(a_m\le h\). Thus \(C_0\le C M(\lambda M)^3(1+\log\lambda)^{8005}\le\lambda^{3+\epsilon/2}\) eventually. Take \(1/\theta\le\lambda^{\epsilon/20}\) since \(l_m\to\infty\). The orders in (18) still fit, and \(4\cdot4^{3+\epsilon}<q-2\). This proves the improved small-padding bound. For a **single flat patch** with comparison width h the same count without M gives \(C_0\le C_\epsilon (a_0/h)^{3+\epsilon}\).

Fix small \(\epsilon>0\), to be decreased in terms of \(\alpha\). Take a large \(\Lambda\) and
\[
         n=\lfloor\Lambda^{1/(3+2\epsilon)}\rfloor,\qquad
         h=\lfloor c a_0/n\rfloor .
\]
Take c sufficiently small in terms of r and \(\epsilon\); all following boxes fit inside \(3r\). If \(h<20\), direct Haar replacement of the missing wall links has log price \(C_r(1+\log a_0)a_0^3\le C'_r(1+\log n)n^3\le\Lambda\) for sufficiently large \(\Lambda\), and no rejection. In the other case take n radii \(R_i\) in lattice units starting at \(\lfloor r a_0\rfloor\) with successive gaps \(32h\). At radius \(R_i\) simulate the spatial links of the old wall based within \(R_i+2h\), use the test cube of radius \(R_i+10h\), padding to \(R_i+14h\), and the original wall outside the simulated patch. All proposals are available from the same hole report. No retained near-rim link touches the omitted column.

As in §3, but using the preceding improved count, both \(C_0\) and the padding log price are \(O_\epsilon(n^{3+\epsilon})\). Take
\[
     0<\xi<\epsilon/(3+2\epsilon),\quad
     \gamma=1-\xi+1/(3+2\epsilon).
\]
With small enough c the spacing estimate gives \(1/\theta\le C_\xi\Lambda^\xi\), by taking \(\log(1000)/\log l_m<\xi/2\) and absorbing fixed powers of \(\log\Lambda\). Thus \(n^{3+\epsilon}=o(\Lambda^{1-\xi})\). Thresholding at \(e^\Lambda\) gives accepted domination \(T=e^{2\Lambda}\) including the unchanged common observations and any exterior tests, and mean rejection \(\eta\le\exp[-c_\xi\Lambda^{1-\xi}]\) given the exterior of the respective padded cube.

**Crucial localization.** Compute the reference rejection test from the density on the proposed patch, the retained part of the thin wall in the test cube and its tangential boundary. All old wall links inside the patch have been replaced. To generate a proposal one reads the near-rim enlargement only. These inputs, the retained wall portion and the test boundary all have four-dimensional radii between \(R_i\) and \(R_i+12h\) (use \(h\ge20\)). The tower and conditional reference draw use fresh randomness. Therefore the actual *rejection event* uses only the true field in that annulus and private randomness; the proposal's values deep inside depend on no true field there. The acceptance proof does not condition on the true fields of the other annuli. To bound simultaneous rejection of any specified m proposals, condition on the exterior of the innermost one's padded cube, keeping the other coins. All other specified rejection events are then measurable. Integrate from inside to outside. This gives \(\eta^m\), also conditionally on the full \(4r\) exterior. By a subset union bound the probability of more than \(n/4\) rejections is at most
\[
             2^n\eta^{n/4}\le \exp(-c'\Lambda^\gamma)=:e_* .       \tag{21}
\]
No independence assertion about the original annuli or the values produced on acceptance was used. Importantly \(\gamma\) can be chosen **larger than \(1/\alpha\)**.

#### 11.2. Charging to the actual fallback and taking a median

Include as C all reports exterior to the current \(4r\) cube, in particular the original wall there or the observations already substituted at previous sites. Use as Y the pair of C and the tangential \(4r\) boundary. In the current old observation O keep C and the local wall. Use for the hole H just C, the unchanged wall links needed and the available rims inside, and for the intact choice use Y. These reports are contained in the final slab with the indicated local choice. Any link crossing the boundary from its exterior is assigned to C. The old, hole and simulation observations inside the cube are separated from G by Y via face factorization, including after conditioning on unrelated independent masks. Write \(U=E[G\mid Y]\), \(a=E[G\mid O]\). Thus for the current site
\[
        R(G;O)-R(G;Y)=E(U-a)^2=:d,\qquad
        R(G;H)-R(G;Y)=R(U;H).                                      \tag{22}
\]
For \(|G|\le M\) use the median of the n values of a on the simulated lists, using a bounded version of a on all inputs, including any null set. On the event of at most \(n/4\) rejections, at least \(n/4\) **accepted** predictions are at least as far from U as the median: use the half on the far side of it. Thus the squared median discrepancy is at most \(4/n\) times the sum of accepted squared discrepancies. On the remaining event use \(4M^2\). The median uses no acceptance information, and randomized estimators are admissible upper bounds on optimal risk because the coins are independent given H. Each accepted discrepancy has expectation at most \(T d\), by the accepted law comparison on exactly Y and O. In particular, with no prediction required on rejected fields,
\[
                 R(U;H)\le 4T d+4M^2 e_*.                          \tag{23}
\]
The no-rejection case uses the single Haar proposal with the same looser constants. The same median proof for the convex score \((z-s)_+\) uses the majority of votes \(1_{\{a\ge s\}}\), paying at most \(2M e_*\) instead of \(4M^2e_*\) when \(|s|\le M\). Indeed the optimal loss relative to Y at O is the expected \(|U-s|\) on a wrong vote, obtained by conditioning on O and maximizing \(E[(U-s)\,\text{vote}]\). A wrong majority on the good event requires at least \(n/4\) accepted wrong votes. Outside the displayed threshold range the score is affine or zero.

For an independent Bernoulli choice with \(4pT\le1\), (22)–(23) bound the increase of risk at the site by \(4p M^2 e_*\). Other sites' reduced reports are outside the current cube. Iterate with their actual laws; at the end enlarge to the entire allowed slab. The earlier local reports can all be recovered from the final slab and the independent masks. This gives
\[
          \|E[G\mid A]\|_2^2-\|E[G\mid D]\|_2^2
                      \le 4Np M^2 e_* .                            \tag{24}
\]
For a general square-integrable G and its clipping \(G_M\), the difference on the left is bounded by \(4Np M^2 e_*+4\|G\|_2\|G-G_M\|_2\), by Cauchy and contractivity of each conditional expectation. For finite nonzero fourth norm take \(M=8\|G\|_4/\delta\), so \(\|G-G_M\|_2\le\|G\|_4^2/M\). Choose \(\Lambda=C(1+\log(N/\delta))^\alpha\) so (21) is at most \(\delta^3/(512N)\), then choose the constant in p for \(4p e^{2\Lambda}\le1\). This proves (20). Zero input needs no clipping.

**PROVED, a fixed-mask version of the rate.** Equation (23) itself gives the following near-linear local estimate without any density choice. For \(0<d\le M^2\), choose \(\Lambda=C_\alpha(1+\log(M^2/d))^\alpha\). Then
\[
       R(U;H)\le d\,\exp[C'_\alpha(1+\log(M^2/d))^\alpha].
\]
At \(d=0\) send \(\Lambda\to\infty\). The loss factor for positive d is subpolynomial in \(M^2/d\), but unbounded. It cannot be silently replaced by a constant in (22). The current gain over a single rejection test comes from (21), not a different assumption about the posterior.


#### 11.3. A relative version for every local square-integrable source

**PROVED under §9.** Suppose G is supported in a fixed physical box with a fixed positive clearance to all the slabs and comparison cubes. Enclose the source by an outer box still separated from those data, and take the tangential links on its boundary as the report L. Then for every such G in \(L^2\), with a change to the constant in (20) depending on the two box sizes,
\[
        \boxed{\quad
         \|E[G\mid D]\|_2^2\ge \|E[G\mid A]\|_2^2
                                    -\delta\operatorname{Var}G .\quad} \tag{25}
\]
In fact the source box law given L has density bounded by \(e^{C}\) against its ordinary marginal, by the two-shell cross ratio in §10, integrating the other endpoints as in (1). Consequently \(G'=E[G-EG\mid L]\) is bounded by \(e^{C/2}\sqrt{\operatorname{Var}G}\) by Cauchy under the conditional law. Predictions of \(G'\) on either report equal those of \(G-EG\) by separation. Use (24) on this bounded exterior source and restore the identical constant. For growing source boxes the change to C cannot be treated as uniform. This argument localizes a source before predicting it; it would not justify substituting the full wall as the source box at no cost.

**PROVED, relation to moving walls.** If a nearer complete cut \(A_-\) separates G from the slab, the loss relative to that cut is at most
\[
 \big(\|E[G\mid A_-]\|_2^2-\|E[G\mid A]\|_2^2\big)
                  +\delta\operatorname{Var}G
\]
in the setting of (25); for (20) replace the last term accordingly. The loss is nonnegative by the separating property and Jensen. This comparison allows the actual field under the independent mask, without a selected-posterior correction. It has an explicit additive error even for a slowly moving cut.

#### 11.4. Why the number of sites remains

**PROVED, a useful distinction.** Put proposals on an unbounded sequence of radii increasing outwards with summable widths as in (5) (truncate at the mesh and add an exact Haar proposal). Let \(E_i\) be rejection at i, \(a_i\) the corresponding trial forecast. If one had the private flags, the first accepted estimate would have squared error at most
\[
                   d\sum_j T_j\prod_{i<j}\eta_i
\]
with the corresponding terminal term. Indeed the discrepancy of trial j, its acceptance, Y and the exterior common observations are all exterior to the preceding padded cubes after using the simulated inner links, with coins independent. Integrate earlier rejections from inside out. This recovers a constant by (3). When the flags are hidden, the issue is precise. For two independent fields given H with a common proposal seed, the discrepancy of a trial on one copy may be charged on the earlier rejections of the **other** copy. Those two fields have been conditioned to agree on H. The annulus integration just used is then unjustified. The median argument only charges a bounded error there and keeps the resulting probability (21). This is the first missing step in making (23) linear with a constant.

**GUESS for continuation.** At fixed H use the two independent fillings, reusing the same simulated list. For the ordered trials let \(j\) be the first index accepted by both. On this event \(|U-U'|^2\le 2|U-a_j|^2+2|U'-a_j|^2\). Track the crossed quantity
\[
 E\left[ |U-a_j|^2\,1_{\{\text{trial }j\text{ accepted on copy 1}\}}
                 \prod_{i\in I} P(E_i'\mid H,\text{seeds, earlier rejections on copy 2})\right]
\]
where the conditional probabilities are taken successively in I, a subset of earlier indices. A bound decaying fast enough in \(|I|\) relative to \(T_jd\), when most earlier rejections are on copy 2, would be new. Test first on a single true pair in the observed radial buffer. Neither conditional independence given H nor the shell estimate without common pins proves it. The finite example in §2 warns against replacing a product of conditional expectations by an expectation of a product here.


#### 11.5. Prescribing the count and comparing to a small prediction

**PROVED.** Uniformly order the sites independently of the field. The expected prediction square using the first m holes decreases with m by nesting for each ordering; its total possible drop is at most \(\operatorname{Var}G\). An independent binomial count K of mean \(Np\) in that ordering gives the Bernoulli experiment. At \(m=\lfloor Np/2\rfloor\), the prediction is therefore at least the Bernoulli value minus \(P(K<Np/2)\operatorname{Var}G\). This probability is at most \(\exp[-(1-\log 2)Np/2]\), by applying Markov to \(2^{-K}\), of mean \((1-p/2)^N\). Thus for polynomially small \(\delta=N^{-k}\) the extra term is smaller than any power of \(1/N\) for all sufficiently large N.

In particular, on any sequence on which a centered local reading has thin-wall prediction square at least \(N^{-b}\operatorname{Var}G\) with fixed b, setting \(k>b\) in (25) preserves at least \(1-o(1)\) of **that prediction square**, even at the prescribed count. This implication does not assume or prove a power law for Yang–Mills. If a slow signal of that strength exists, a large number of independent holes can no longer be used to destroy it at this pitch. A smaller number of surviving observations, or a quantitative bound on what they can jointly carry, would be needed to force a gap.


### 12. Reading boundaries and checks of session 1

**CITED, outside source read directly.** Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), §4 p. 6, definition, finite mass requirement and existence-and-gap statement. The prompts are original formulations. No statement by Michael Aizenman or David Brydges is used. No outside paper known only through the record is invoked. The elementary geometric-mean, change-of-law, partition and Gaussian arguments and the harmonic approximation argument are given above.

**CITED, supplied record read at these places.** The [source hashes](work/sources.sha256) identify the local inputs. These are sources for the argument or its question, not certificates.

* Claude Opus 5.6, [Unwinding, (K-unif) and the mass gap](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L433), §4.4 calendar and (I0)–(I6), interlaced windows, widths and (22)–(27), composition and induction; §4.5 S′, (I7),(I8), S1, S3; [Appendix F.1–F.2](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L1895), especially the extra-output remark, expanded common list, (F.1)–(F.6) and Proposition F.2. The assumptions in those statements are taken conditionally. Appendix D's derivation of F.1, Appendix E's compatibility and the underlying release are known here through this input, not independently checked. The fixed-reference argument in §9 uses the one-step forms on the selected chain, including the tower implementation and list densities.
* Astra, [The tools that came after the sweeps, tried on the field](drafts/push/2755.md#L148), row 2755 §§26.1–26.3 on the reference proposal, §29 on comparison with light, §33.1 (119)–(122), [§35](drafts/push/2755.md#L454) (128)–(133) and localization, §§36–38 on decisions, calibration, the slab and the relay, §40 on scope. This supplied the geometries and the rejection problem. No conclusion of that row is used as a theorem. The flat harmonic example here is a different experiment.
* Astra, [What to try next: a fresh look](drafts/push/2752.md), row 2752 §§37–38, (137)–(140), independent deletion and change in density, as motivation. No assumption from its stress-tensor construction is used.
* OpenAI, [Wilson Yang–Mills comparators](_releases/OpenAI-YM-20261104/README.md), “What the comparators verify,” for scope only. The local [findings index](drafts/push/README.md) entries on centre tests, wall and pressure work, and headings and selected passages of Astra [2703](drafts/push/2703.md) §§30–31 were orientation only. No claim about their verification or about priority.

**ARGUED, status.** One mathematical work file and one unrun [Lean companion](work/Affinity.lean) covering scalar overlap, a finite check of the defect, the majority count and loss, the site arithmetic and the dyadic normalization. No Lean run or kernel certificate. No numerical experiment, external send, release edit or repository operation. The mathematical derivations are conditional paper proofs subject to review. First open step and the proposed continuation are in §11.4. No exhaustion claim.


### 13. The uncertainty of an intact site can be subtracted

**PROVED, conditional on the fixed reference inputs in §9.** In this section use either one wall or a pair as in §11, N disjoint sites in total. As before, the slab can have full columns erased independently. The two measures can be arbitrary probability laws on the exterior of the comparison cubes, filled in with the ordinary conditional Wilson laws. Take
\[
               1<\gamma<4/3,\qquad
        \epsilon(p)=\exp\{-c(\log(1/p))^\gamma\},\qquad 0<p\le p_0 .
\]
The constants depend on the pitch and the inputs, not on the two alternatives, the volume or the mesh. Then
\[
       \boxed{ B(D)\le \exp[N\epsilon(p)] B(A) .}                   \tag{26}
\]
D includes the independent masks. Thus the increase of log affinity per position is smaller than **every** power of the density as the density goes to zero. In (13) it was first order. This applies even at exponentially small affinities. For example, an exponent per position a, for small positive a, survives with at least half its value at a fixed density
\(\exp[-C(1+\log(1/a))^{1/\gamma}]\), much bigger than a. There is no assumption about independence of the two laws across sites. A different result, for Shannon information in *any* source, follows below.

#### 13.1. The local list of trials

Here are details of the inputs used in this continuation. I use the one-step hypotheses as specified in §9, in particular the common-data versions of the mean and square-root comparisons and the permission to keep other coarse outputs. Neither a uniform bound with common pins nor a comparison of events on a whole common tower is assumed. The physical unit and the growth of the calendar are those of §§3,9. The source revisions agree with the [inventory](work/sources.sha256). For the following arguments it suffices to work under S′ and the projected F.2 on the fixed reference torus, with the stated locality and spacing estimates. These are the two intermediate conclusions derived conditionally in §9. I give the local calculation explicitly since exactly what may be left in the conditioning is important here.

At the current site keep C exterior to the open \(4r\) cube, including old observations there. Let O be C plus the old thin wall inside. Take Y to be C and the tangential \(4r\) boundary. Under each law the kernels of the interior given Y are identical, by assigning every plaquette on the boundary to one of the two sides. Let \(H_0\) be C and the part of the punctured slab available inside the cube. For each successive batch j of trials move the start of the hole further out, within a total extra radial allowance less than r. Write \(H_j\) for C and that same slab portion with the enlarged spatial column removed. It is enough to use only the wall and required rims inside these reports. Y is available on an intact choice. All coins are independent of the field before any trials are made.

Choose constants \(\kappa,\xi>0\) small enough that
\[
  1-\xi+1/(3+2\kappa)>\gamma,\qquad
              1-\xi>(3+\kappa)/(3+2\kappa).
\]
Use thresholds \(L_j=2^j L\) for j starting at zero, \(n_j=\lfloor L_j^{1/(3+2\kappa)}\rfloor\) trials and lattice widths
\[
             h_j=\left\lfloor c_0a_0/((j+1)^2 n_j)\right\rfloor .
\]
Each batch uses \(32n_j h_j\) further links of radial allowance. Choose \(c_0\) small enough for the sum to fit, and L large enough in terms of the fixed constants. Use an initial radius \(\lfloor ra_0\rfloor\). If \(h_j<20\), stop with an exact independent Haar fill of the missing thin wall, keeping its remainder. Its log domination cost is at most \(C_r(1+\log a_0)a_0^3\), since each missing positive link meets at most six faces of log oscillation at most \(2\beta\). Here \(a_0<20(j+1)^2 n_j/c_0\), so the cost is below \(2 L_j\) uniformly in j for L large. The geometric increase of \(L_j\) absorbs fixed powers of \(j+1\). There is such a terminal step at every mesh.

At any nonterminal j, start trials at radii R separated by \(32h_j\), starting with the current radius. Simulate all old spatial links based out to \(R+2h_j\). The comparison cube, padding and common list have outer radius \(R+10h_j\), outer radius \(R+14h_j\) and width \(2h_j\) beyond the simulated patch, respectively. With \(h=h_j\) the tower used to generate the patch reads within \(h/5\) of the common list. The remaining wall and comparison boundary not on the common list are separated from the patch by at least h. Within the comparison cube, the reference proposed law Q on the patch, retained wall and tangential boundary is obtained by independently drawing the patch given the common tower. Thus one may test precisely these links with F.2.

For clarity on uniformity, the maximal steps in (22) of 2615 use widths \(\lceil b_i^{90}(8L_j+b_i^2)\rceil\) and \(\lceil b_i^{2000}\rceil\), each family costing at most \(h/20\). Failure at the next step, summing a geometrically decreasing tail and using \(l_i\le\log\log b_i\), gives \(h/a_m\le C b_m^{2001}\), \(h/a_{m'}\le C L_j b_{m'}^{93}\). Hence both b's are \(O(1+\log L_j)\), by substituting into \(b_i=b(h)+g_0\log(h/a_i)\) and absorbing \(C\log b_i\). The \(h/10\) enlargement of the flat patch meets at most \(C_r(a_0/a_m)^3(h/a_m)\) blocks. Therefore the log prefactor in F.2 and the S′ log price for the padding are at most \(C_\kappa(a_0/h)^{3+\kappa}\), taking a smaller positive exponent in S′ to absorb logarithms. The reciprocal power in F.2 is at most \(C_\xi L_j^\xi\), since
\(l_m^{m'-m}\le C L_j b_{m'}^{93}\) and the minimum \(l_m\) can be made sufficiently large. For the event of density \(dQ/dP_{\rm ref}>e^{L_j}\) include any singular part. Its true mass is at most \(e^{-L_j}\), so its proposal mass is bounded by
\[
      C\exp\{C_\kappa(a_0/h)^{3+\kappa}-c_\xi L_j^{1-\xi}\}.
\]
The price of passing to the actual field conditional on the padded exterior is at most another \(\exp[C_\kappa(a_0/h)^{3+\kappa}]\), by integrating the two-shell cross ratio against the remaining endpoints and keeping the common kernel inside the inner shell. The estimate applies to the whole local field used to generate the randomization. These log prices are \(o(L_j^{1-\xi})\) uniformly, by the strict exponent inequality above. On acceptance, domination on O and Y follows by disintegrating the reference inequality on the unchanged test boundary. The free interior kernel given that boundary is the same under every exterior and the test uses no links beyond it. This avoids conditioning the mean rejection bound on that touching boundary.

Consequently, with \(T_j=e^{2L_j}\), each accepted joint law of Y and its simulated O is at most \(T_j\) times the ordinary law of Y and O. This holds also with any remote variables retained. Acceptance is private. The true field needed to determine the rejection, once the coins are included, lies at four-dimensional radii between R and \(R+12h_j\). This uses the fact that the simulated patch replaces **all** old wall links up to its cutoff. Given the padded exterior the chance of rejection is at most \(e^{-c L_j^{1-\xi}}\). For any subset of trials in the batch, integrate first the innermost one. The others use only its padded exterior and fresh coins, so the simultaneous rejection bound is the product of these upper bounds. This works conditional on \((Y,H_{j+1})\), since the next hole omits the whole padded cube. The union bound over at most \(2^{n_j}\) subsets now gives
\[
  P(E_j\mid Y,H_{j+1})\le \rho_j=\exp(-c_1 L_j^\gamma),
 \quad E_j=\{\text{more than a quarter of batch j rejected}\}.       \tag{27}
\]
The terminal trial has \(\rho_j=0\). In particular the entire simulated list of O's, without the flags, can be generated from \(H_j\) and coins. No relation between the two exterior measures was used.

#### 13.2. The price of forgetting one flag

**PROVED.** Use the average of the two exterior laws as prior and write f and g for the two densities on Y, after marginalizing any remote data not in Y. The conditional kernels generating the reports from Y are the same under both laws. Thus the affinity of any such report F is \(B(F)=E\sqrt{E(f\mid F)E(g\mid F)}\). Write \(b=B(Y)\) and \(d=B(O)-b\ge0\). For a number \(t>0\) introduce the nonnegative loss
\[
          l(f,g;t)=\tfrac12(ft+g/t)-\sqrt{fg}.
\]
For F the minimum expected loss among F-based t's is \(B(F)-b\), with infima understood throughout. Indeed minimize the conditional first two terms at \(t=\sqrt{E(g\mid F)/E(f\mid F)}\); clip to \([1/M,M]\) and pass to the limit. The conditional minima decrease and are dominated at \(M\ge1\) by the integrable conditional value at 1.

First supply the single flag \(1_{E_j}\) in addition to \(H_j\) and all fresh coins of this batch. On its good value, take the median of the n positive t's obtained by applying one clipped O-based rule to the simulated O's. The loss decreases then increases in t, allowing either part to be empty. At least half the t's are on the side of the median away from a minimizer. At least a quarter are there and accepted. Thus the good contribution to expected loss is at most four times the average accepted loss, hence at most \(4T_j d\) in the clipping limit. On the bad value use the rule for \(H_{j+1}\); (27) charges at most \(\rho_j[B(H_{j+1})-b]\). The terminal case just uses the Haar proposal.

Now forget the flag. At fixed \(H_j\) and coins, let \(a_0,a_1\) denote the two submasses of f on good and bad and \(c_0,c_1\) those of g. The increase in affinity is at most
\(\sqrt{a_1c_0}+\sqrt{a_0c_1}\) by expanding the product under the square root and using subadditivity. Integrate first given \(H_{j+1}\) and use Cauchy and (27). The resulting price is at most \(2\sqrt{\rho_j}B(H_{j+1})\). The independent coins alone change no affinity. Thus, for \(x_j=B(H_j)-b\),
\[
 x_j\le4T_j d+3\sqrt{\rho_j}\,x_{j+1}+2\sqrt{\rho_j}\,b .         \tag{28}
\]
In contrast to (5), the potentially large factor multiplies only the *extra* overlap beyond Y. In particular no error is paid on arbitrary common mass at the scale of \(T_j\).

At large L the product of \(3\sqrt{\rho_j}\) with \(8T_{j+1}\) is at most \(T_j\), because \(\gamma>1\). Backward substitution starting at the finite terminal step gives
\[
           B(H_0)-b\le8e^{2L}d+e^{-c_2 L^\gamma} b .                \tag{29}
\]
For the last term use, for instance, \(3\sqrt{\rho_j}\le1/2\) and sum the geometric series after bounding \(2\sqrt{\rho_j}\le e^{-c_2 L^\gamma}/2\). This argument includes \(b=0\) and \(d=0\). If \(d=0\), sending L to infinity gives equality of H and Y affinities.

Use Y at an intact site, \(H_0\) otherwise. Take \(L=\log(1/p)/4\) and \(p_0\) small enough for \(8p e^{2L}\le1/2\). Since the choice is public and independent the new affinity satisfies
\[
  B_{\rm new}\le B(O)-\tfrac12[B(O)-B(Y)]+p e^{-c_2L^\gamma}B(Y).
                                                                    \tag{30}
\]
Carry forward the chosen reports. Earlier choices can be conditioned on, and their observations are external to the next cube. Each resulting report is recoverable from the eventual observed slab and masks. Sum over choices, drop the nonpositive term and use \(1+x\le e^x\). Extra observations can only decrease affinity by conditional Cauchy. This proves (26). The result keeps its form for the next disjoint collection with the same spacing.

#### 13.3. The full posterior on an arbitrary alphabet

**PROVED.** Let G now be a *single remote variable of arbitrary finite alphabet*, with any number of letters. It may be randomized from the exterior. Put
\[
  I(G;F)=E\sum_s P(G=s\mid F)\log\frac{P(G=s\mid F)}{P(G=s)}
\]
in nats, ignoring zero-prior letters. Under the actual Wilson law, or any exterior mixture with the ordinary filling,
\[
           \boxed{ I(G;D)\ \ge\ I(G;A)-N\epsilon(p) . }             \tag{31}
\]
This is one bound on the whole joint source, with no factor for its length or number of messages. In particular it holds for any finite quantization of all the exterior links simultaneously. Taking the supremum over finite quantizations gives the same inequality with mutual information so defined for a general source. It also holds conditional on arbitrary extra exterior observations, by disintegration. Finiteness at a fixed mesh for reports and separated exterior follows, for example, by bounding the density of the report given the exterior above and below relative to Haar via the finitely many incident plaquettes. Common exterior information, if added to both sides, can instead be conditioned upon.

Here is the argument. Write u for the probability vector given Y, and v for any probability vector forecast based on F. Use the loss
\[
  D(u\Vert v)=\sum_s l_s(u_s,v_s),\qquad
  l_s(a,b)=a\log(a/b)-a+b .
\]
Take \(l_s(0,b)=b\) and infinite loss for \(a>0,b=0\). The terms are nonnegative by \(\log t\le t-1\). The optimum at F is the conditional average vector \(E(u\mid F)\), since replacing this forecast by v adds the expected divergence of that average from v. This calculation expands the logarithms and conditions on F. By separation the average is the posterior given F. The minimum loss is \(I(G;Y)-I(G;F)\).

On the good value of the same flag, take **a coordinatewise median** of the n simulated O posteriors, obtaining a nonnegative vector w. Use a strictly positive smoothing of each posterior first, mixing in a fraction \(\zeta>0\) of the uniform vector. This increases optimal expected loss by at most \(-\log(1-\zeta)\). For each coordinate separately \(l_s\) decreases then increases in its second argument. At least a quarter of the trials are accepted and on its far side. These subsets may vary between coordinates. Sum the bounds and normalize w by its mass S. The divergence after normalization differs from the sum before by \(1-S+\log S\le0\). Thus on letting \(\zeta\) decrease to zero the good contribution is at most \(4T_j[I(G;Y)-I(G;O)]\). The bad contribution using the next posterior is at most \(\rho_j[I(G;Y)-I(G;H_{j+1})]\) by (27).

Forgetting a binary flag of mean \(q\le\rho_j\le1/2\) now costs at most
\(h(q)=-q\log q-(1-q)\log(1-q)\le h(\rho_j)\). Indeed the information added is the average reduction in the entropy of that flag upon learning G, given the report and coins, by expanding the joint probabilities in either order. The first entropy is at most the unconditional entropy by concavity, and the second is nonnegative. Equivalently, a predictor without the flag can use a mixture of the two rules. This is the only additive price. For \(x_j=I(G;Y)-I(G;H_j)\) and \(d=I(G;Y)-I(G;O)\) the result is
\[
              x_j\le4T_j d+\rho_j x_{j+1}+h(\rho_j).
\]
The terminal case uses no flag. Since \(h(q)\le q(1+\log(1/q))\), the substitution in (29) gives \(x_0\le8e^{2L}d+e^{-c_3 L^\gamma}\). In particular the loss in information at an independent choice is at most \(-d/2+p e^{-c_3 L^\gamma}\). Summing this one-step inequality gives (31). Disjointness and separation are used just as in (30). This is a different use of the trial list from multiplying the one-patch errors of (86).

**PROVED, fixed count.** The same estimates hold up to small explicit corrections for a uniformly chosen fixed number \(m=\lfloor Np/2\rfloor\) of holes. Couple masks by a uniform order as in §11.5. The affinity averaged at count k increases with k, so in (26) divide by \(1-e^{-c_4Np}\), where \(c_4=(1-\log 2)/2\). Information decreases with k, so in (31) subtract also \(e^{-c_4Np}I(G;B)\) with B the full slab. This follows by first including the count and then averaging conditional on it, since it has the same law under both alternatives or is independent of G. When G lies beyond a fixed further physical buffer, \(I(G;B)\) is bounded by a constant times the physical wall volume. Indeed take two parallel separators, one on either side, at fixed positive distances from the slab in the buffer. For any two pin pairs clear these separating sections inside the buffer between slab and pins, using §10. This bounds every cross ratio between the slab and the pins by \(e^{CV}\), by taking the slab as one boundary. The two sections have \(O(V)\) covering cells. Normalizing in the slab variable and averaging the other pin then bounds the likelihood of the slab given G relative to its marginal by \(e^{CV}\). Integrate its logarithm. This last bound requires clearance from the whole slab, whereas the single-site proof needs only the stated local exterior condition.

**FAILED for exact dominance.** In (30) the two terms after \(B(O)\) have opposite signs. The positive one can dominate if \(B(O)-B(Y)\) is very small. The same problem is present for (31) even if one takes an arbitrarily small *fixed* p. The order of the small-density error is useful for extensive information. The number N continues to matter for a single weak signal.

### 14. Doubling with a decreasing total error, including all prescribed holes

**PROVED under §13.1.** There is a deterministic-mask consequence. The trial decisions used below are independent of the field, including at positions tested more than once. The final slab need disclose no trial decisions. Every prescribed hole can be left open. We pay in depth.

Here is a version of the result with explicit input and output. Use physical lengths throughout, with the same link units as in §3. Fix r, a tube half-width \(a=7r\) and a time increment \(s=12r\), rounding a and s to integer link counts. Use disjoint spatial cubes of radius a, with a fixed amount of slack between them. Let N count the tubes. Take a full spatial section A at time zero and a slab of half-depth \(ns\), \(n\ge1\). In D remove **all links meeting the spatial columns of radius r throughout the slab**. Take any two exterior laws with ordinary Wilson conditional fillings in the tubes, and any common reports outside the tubes. More precisely, include the lateral tangential tube boundaries among the exterior variables, together with the end sections at \(\pm ns\). Use the fixed exterior specification for each filling. Neither law may tilt any free link of that open tube. Extra reports may be functions of the stated exterior. Start with the old wall, including its exterior part, plus any such reports. A and D below include the latter in common. For sufficiently fine meshes the following results hold uniformly. One may round the spacing out and the hole in if necessary. For a bounded range of coarser nondegenerate meshes choose the spacing in links to maintain the indicated separations and use the Haar step of §13.1.

For any \(1<\gamma<4/3\) and constants depending on r and the physical inputs one has
\[
   \boxed{\quad B(D)\le\exp[N f_n]B(A),\qquad
        f_n\le C\exp[-c(\log(2+n))^\gamma].\quad}                 \tag{32}
\]
In particular \(f_n\) is smaller than every inverse power of n for large n. This controls the ratio even if the old discrimination is almost perfect. It holds for arbitrary mixtures and arbitrary dependencies between the tube ends. Here is the information version, for any finite message G in the exterior and any joint law on the exterior and G with the ordinary fillings. Write \(W\) for this exterior **field**, excluding the message itself. Without any alphabet factor in the additive cost, for all \(0<p\le p_0\),
\[
 \boxed{ I(G;A)-I(G;D)\ \le\ 2N\epsilon(p)/p^2
                   +\min(1,N(1-p^2)^n)\, I(G;W). }                \tag{33}
\]
In the usual slab experiment the last information can instead be replaced by the information in the full slab plus any common reports. Thus with positive physical clearance at the two time ends and no extra reports it can be replaced by \(C V\), V spatial volume. One can also use the entropy of G. The information result extends by quantization if the indicated upper bound is finite. For \(p=n^{-1/4}\) at large n, the two factors on the right apart from N and the information are at most \(C e^{-c(\log n)^\gamma}\) and \(e^{-\sqrt n}\) respectively. The statements work also on two disjoint slabs with N the combined count. At a scale comparable with the wall side the *total* errors then go to zero faster than any inverse power of that side, including on a positive fraction of the wall in physical pitch cells.

#### 14.1. A local operation one can repeat

**PROVED.** At one tube retain all its lateral tangential links from \(-ns\) to \(ns\) from the start. They belong to D. Adding them can only decrease affinity or increase information, so for (32)–(33) the price of revealing them is in the **final observation**, not in an assumed conditioning of the old signal. Do this also for all other tubes. In the current tube use the following sequence of reports, leaving the other reports C unchanged.

* \(F_0\) includes the full middle cross-section inside the tube.
* \(F_j\), \(1\le j\le n\), includes the two full spatial cross-sections inside the tube at times \(\pm js\), with **no** earlier cross-section needed. All include C and the lateral links.
* H includes the common data and the punctured slab portion in the tube. At any j below n, the old local reports in \(F_j\) occupying the one or two comparison cubes are ordinary flat wall lists. Their remaining parts and all lateral links are outside the open \(4r\) cubes. If the local choice is a hole at every one of these cross-sections, H contains everything announced on this outcome.

Given \(F_{j+1}\), the region between its two cross-sections is separated from the remote exterior by them and the lateral links. A spatial boundary edge on a cube face is a boundary variable. Edges going from that face towards the exterior belong to the exterior. Any face using an edge strictly in the interior lies in the closed tube segment. This gives the separation by product Haar and the plaquette factors, even at corners. It follows that \(F_{j+1}\) can generate \(F_j\) and **any** of the intact or mixed local reports at stage j using a kernel independent of the hypothesis or message. In particular one need not place a new comparison in a region with old inside pins. It is important that the lateral links are at radius a and the local comparisons fit **strictly inside** that radius. The old intermediate cross-sections are discarded on moving the pair. The case \(j=0\) uses just one cross-section.

Apply (30) at each of the two positions with independent Bernoulli p. At zero use one actual and one dummy Bernoulli coin. At a success of both coins, of probability \(q=p^2\), enlarge the report to H. On every other outcome replace the old announcements by \(F_{j+1}\), allowed by the preceding separation. The input C and all the lateral links are part of every observation. The probability q is constant under both alternatives and for every G. Therefore
\[
 \begin{split}
   q B(H)+(1-q)B(F_{j+1})&\le e^{2\epsilon(p)} B(F_j),\\
   q I(G;H)+(1-q)I(G;F_{j+1})&\ge I(G;F_j)-2\epsilon(p).
 \end{split}                                                        \tag{34}
\]
For the single position the dummy failure is harmless by the same separation. In the two-position operation the first announcement is exterior to the second comparison. The estimates apply with it present. The addition of H or the generation from \(F_{j+1}\) comes **after** these inequalities, not as an extra conditioning of the proposal. Thus the two time halves do not have to be independent, even given the old wall.

#### 14.2. Exact recurrence for the price

**PROVED.** Let \(z_n\) be the smallest uniform number in \([0,1]\) such that
\[
                        B(F_0)\ge (1-z_n) B(H)
\]
in the single-tube setting, **with the lateral reports on both sides**. Include in the class a pair of starting cross-sections already separated by at least s, with an additional ns of depth beyond each of them and ordinary specification throughout. For pairs the same operation moves each outward by s. It is also harmless for H to include any additional reports in the punctured region. This class is invariant when the next stage is used as the start. The complete punctured report H for that stage still covers all local successes. Alternatively keep the two starting times and the two end times as four explicit parameters. The free interval between the two starts only gets longer. No change to the width or the location of the prescribed column is made.

Put \(z_0=1\) as an upper bound. From (34), with \(\epsilon=\epsilon(p)\),
\[
   z_{m+1}\le 1-e^{-2\epsilon}+(1-q)e^{-2\epsilon} z_m
            \le 2\epsilon+(1-q)z_m .
\]
For the last step use nonnegativity of terminal affinity. This works also at zero affinity, without division. Consequently
\[
 \boxed{\quad z_{2m}\le (1-p^2)^m z_m+2\epsilon(p)/p^2.\quad}        \tag{35}
\]
There is also a fixed bound \(z_n\le1-K^{-2}\) for \(n\ge1\), after increasing the local K of (4). Indeed use (4) at each initial patch, retaining all the old section beyond the affected portion until its own turn. Announcements on the two patches suffice on H. Equivalently take a fixed allowed p in (34) and use only its first term. Thus \(f_n=-\log(1-z_n)\) is bounded. Iteration from zero with \(p=n^{-1/4}\) gives \(z_n\le e^{-\sqrt n}+2\sqrt n\epsilon(n^{-1/4})\) for large n. For \(z\le1/2\), \(-\log(1-z)\le2z\) by integration. This gives (32) at one tube. Change the tubes one at a time. All previous observations are exterior to the next one. The identical estimate therefore multiplies, and enlarging to D finishes (32).

Here is a literal size step for total error. Take at most \(A_0 m^3\) positions at depth m, with \(A_0>0\) fixed. The normalized count may stay the same when the spatial sides and depth double. For \(u_m=A_0m^3z_m\), (35) gives
\[
       u_{2m}\le8e^{-\sqrt m}u_m+16 A_0 m^{7/2}\epsilon(m^{-1/4}).
                                                                    \tag{36}
\]
Thus one can feed in a budget \(u_m\le m^{-k}\) for any fixed \(k>0\) and obtain \(u_{2m}\le(2m)^{-k}\) at every sufficiently large m. The input holds eventually from the bound starting at zero. The total log price is at most \(2u_m\) there. Equivalently, keeping the envelope \(C A_0 m^3 e^{-c(\log m)^\gamma}\) with a sufficiently small c, its successive ratio at doubling tends to zero, since \((\log(2m))^\gamma-(\log m)^\gamma\) tends to infinity. This is a decreasing error on the whole experiment. The price in (10) alone did not give this.

#### 14.3. Information and ordinary prediction

**PROVED.** For (33) one can avoid charging the full initial information for every tube. Set up a separate length-n list of independent trial coins at each tube. Move the current unresolved pair as in (34), keeping H on its first success and ending with the two terminal sections if there is no success. Proceed to the next tube, always with the actual earlier reports. Condition on previous coin outcomes, which are independent of the field and G. The second inequality of (34) loses at most \(2\epsilon(p)\) per active trial, and the expected number of trials at each site is at most \(\sum_{j=0}^{n-1}(1-q)^j\le1/q\). At the end, on success in all tubes the result is supplied by D. On at least one failure its information is bounded by the information in W by separation, or by that in the full slab and common reports by inclusion. The probability of this branch is at most \(N(1-q)^n\). Average over the independent coins. This proves (33). In particular for sources beyond a free physical buffer one can take n growing like \(\exp[C(1+\log((2+N+V)/\delta))^{1/\gamma}]\) for absolute error \(\delta\le1/2\). No bound on the number of source values is required here.

There is an analogous unconditional quadratic statement without an information calculation. For \(|G|\le M\), (23) or the one-batch median of §13.1 gives
\[
 E|E(G\mid D)|^2\ge E|E(G\mid A)|^2
    -C N M^2\epsilon(p)/p^2-\min(1,N(1-p^2)^n)\operatorname{Var}G.    \tag{37}
\]
Indeed the bounded rule on bad trials costs at most \(4M^2\rho_0\), and on good trials charge \(4T_0\) times the original squared loss to the intact site as in (22). Choose p as in (30), replace the information in (34) by the prediction square and repeat the stopping argument. On the failed branch subtract the constant prediction from the upper bound. For any square-integrable source localized in a fixed, separated physical box the bound applies with \(M^2\le C\operatorname{Var}G\): center it, project it onto an enclosing boundary in the buffer, and use the conditional density bound from concentric shells as in (25). This uses one such bound on the original source. There is no uniform bound by its variance established for an arbitrary growing or joint source in (37).

**PROVED, relative to a moving complete wall.** If a nearer full cut L separates the source from D and A, then, in (37) without any extra reports and with the indicated error e, 
\[
   E|E(G\mid L)-E(G\mid D)|^2
       \le E|E(G\mid L)-E(G\mid A)|^2+e .
\]
Indeed the two predictions are projections of the one at L. All side readings needed above are already part of D. This inequality compares ordinary unconditional observations and uses no chosen sample of favorable Wilson fields. A fixed positive fraction of the spatial volume can be deleted, by placing the tubes at fixed pitch. Any subset, including any independent mask at a fixed density, works by inclusion. At n growing with side, it is the error, rather than the thickness, that is small.

### 15. Almost the entire section can be removed

**PROVED conditional on the period-uniform inputs below.** There is room to grow the holes. The time-like sides can occupy a vanishing **spatial** fraction. Here and below a grid reading can include all directions of the field within its spatial width for the entire time interval. It is a substantial observation.

Choose
\[
   \alpha,\beta_*>0,\quad \nu=\alpha+\beta_*<1/3,\qquad
      1<\gamma<4/3-\nu .
\]
Either exponent can also be zero. For n large set, in physical units,
\[
   R\asymp(\log n)^\alpha,\qquad
   w\asymp(\log n)^{-\beta_*},\qquad
   s\asymp 4R,\qquad s\ge 3R,\qquad w<R/4.                       \tag{38}
\]
For definiteness make the spatial torus from identical cubes of side 2R with integer lattice half-side, use \(s=4R\), and denote the number of cubes by N. The planes on which cubes meet are the spatial grid. D reports only links meeting the closed spatial w-neighbourhood of these planes, over times \([-ns,ns]\), with a link of slack for rounding. A reports the **entire** ordinary section at zero. Both can include common exterior data as in §14. On sufficiently fine meshes with \(a_0w\ge 4\) the spatial fraction of links available at any fixed time is at most \(Cw/R\), tending to zero for \(\nu>0\). For \(a_0w<4\) use the rounded grid with fraction at most \(C(w+1/a_0)/R\). One may also just set \(\beta_*=0,\alpha>0\) to have a growing pitch, fixed width and vanishing fraction uniformly at fine fixed cutoffs. For the fraction, project to each of the three coordinate circles. There are at most \(2wa_0+O(1)\) bases per \(2Ra_0\) in that direction, and one takes a union over directions.

For all ordinary fillings with arbitrary exterior mixtures, the following hold with constants independent of n, the mesh, N and the alternatives. Write \(\Theta_n=C\exp[-c(\log n)^\gamma]\), increasing C or decreasing c as needed.
\[
 \boxed{\begin{split}
 B(D)&\le e^{N\Theta_n}B(A),\\
 I(G;D)&\ge I(G;A)-N\Theta_n
                   -\min(1,N e^{-\sqrt n})\,I(G;W),\\
 \|E(G\mid D)\|_2^2&\ge\|E(G\mid A)\|_2^2-N M^2\Theta_n
                 -\min(1,N e^{-\sqrt n})\operatorname{Var}G
                    \quad (|G|\le M).
 \end{split}}                                                     \tag{39}
\]
The substitutions in (33) and (37) are allowed. G can use the whole remote field, with the respective qualifications in those inequalities. N and the source information can grow by any fixed powers of n and the errors still decrease faster than any inverse power. For example one can take a spatial side \(2nR\), depth \(4nR\) on each side of the report, and a remote source a fixed further physical distance away. One may instead make the depth subpolynomial in the spatial side by taking \(\log n\) a sufficiently large multiple of \((\log(2+N))^{1/\gamma}\) for a specified polynomial accuracy. This last geometry can keep the new observation close to the old one on the scale of the source distance.

There is a more precise spacing convention for a literal dyadic sequence of boxes. Round the desired half-pitch up in links to a power of two, choose initial spatial periods in links that are powers of two, and double all periods. This keeps whole tiles as soon as the period is large enough. Take a desired physical depth T proportional to the side and \(n=\lfloor T/(4R)\rfloor\) with \(R\asymp(\log T)^\alpha\), \(w\asymp(\log T)^{-\beta_*}\). Then \(\log n\sim\log T\). Use the largest common interior time interval and complete D by the additional grid links up to T, if desired. The choice of periods is an example, not an input to (35).

#### 15.1. Reference size and the single-step assumptions

**CITED as hypotheses.** Use precisely the calendar, (I0)–(I6) with the common versions F.1(a),(b) including extra outputs, and (I7) with F.1, on the growing reference periods \(\mathcal P\asymp 1+R\), taking an allowed multiple of four at least \(64(1+R)\). Constants and late-level thresholds must be uniform there. This is the part of the 2615 hypotheses concerning changes of period, not needed for a single reference alone. No (I8) is required on the chosen sequence of bare couplings. No comparison at fixed pins touching the sides is used.

**PROVED from these premises.** Here is why the reconstruction of §9 works at the required parameters even when \(\mathcal P\) varies. At width h in links we use \(b(h)^2\ge\log\mathcal P\), with \(b(h)\) sufficiently large. In (15)–(17) the exchange constants and the inverse first moments are absolute. The volume factor in the sum of the mean comparison errors has logarithm \(4\log(\mathcal P d_i)\le4b_i^2+C b_i\) at all used levels. Hence the geometric sum is still absorbed in \(e^{-4\Lambda}\) by the fine widths. The same bound on the logarithm gives the component-root count in §9.2. The coarse-list count is local, in terms of the actual radius, not the period.

Specifically put \(\varrho\) equal to an integer upper bound of order \(Ra_0\) on the test radii, large enough to include padding and twice the widths, at most \(\mathcal P a_0/8\). For shell width t set \(\lambda=\varrho/t\). In (18) take an even number \(2\lceil\lambda^{\kappa/10}\rceil\) of windows, where \(0<\kappa<1\). In the base case \(\varrho\le C\lambda^{1+\kappa/10}\) and \(\beta\le C(1+\log\lambda)\), since \(a_0\le C\varrho\). Thus counting faces at one layer suffices for \(K_t\le\lambda^{3+\kappa}\) for large \(\lambda\). Otherwise write M for the window count. The shorter spacings \(h'\ge t/(8M)\) obey the same late-level and log-period conditions. The level-size calculation of §3 gives \(b_m,b_{m'}=O(1+\log\lambda)\) at \(\Lambda=\lambda^8\). Indeed \(a_0/h'\le C\lambda M\). Counting shell thickenings of order \(h'\) gives \(C_0\le C M(\lambda M)^3(1+\log\lambda)^{8005}\le\lambda^{3+\kappa/2}\). The spacing ratio and growth of \(l_m\) give \(1/\theta\le\lambda^{\kappa/20}\), by taking the lower threshold for \(b(t)\) large and using (24) of 2615 as in §9.3. Interlacing, the endpoint swaps and the logarithmic moment bound (18) then close with \(4\cdot4^{3+\kappa}<10^6-2\). This gives the needed bound on the log padding price. The flat-list count at a single width h gives the same upper bound \(C(\varrho/h)^{3+\kappa}\) for the F.2 prefactor in logarithms. These estimates use no concentration assumption for pins drawn at a growing size.

#### 15.2. Where the spare power comes from

**PROVED.** Choose \(d,\xi,\kappa>0\) such that
\[
     1-\xi+d>\gamma,\qquad (3+\kappa)(\nu+d)<1-\xi .
\]
This is possible by the strict restriction on \(\gamma\). At a single cross-section take \(p=n^{-1/4}\), \(L=\log(1/p)/4\), \(L_j=2^j L\), and use the batch sizes and widths
\[
    n_j=\lfloor L_j^d\rfloor,\qquad
    h_j=\lfloor c_0 w a_0/((j+1)^2 n_j)\rfloor .                    \tag{40}
\]
Start at radius \(\lfloor(R-w)a_0\rfloor\). Keep lateral tangential links out of every simulated list. With \(32c_0\sum_{j\ge0}(j+1)^{-2}<1/4\) all tests fit with room to spare inside the four-cube of radius R. The thin spatial links outside each simulated patch and every true input to the proposal are available on D. The intact report can use that R boundary and all other exterior data. Its portion on the lateral faces is already available. The next pair of sections is separated as in §14.1.

For \(h_j\ge20\), \(b(h_j)\ge \bar b+g_0\log(n_j/(c_0w))\) is eventually large and its square exceeds \(\log\mathcal P=O(1+\log\log n)\), since \(d>0\). Also
\[
           \varrho/h_j\le C (j+1)^2 L_j^{\nu+d}.
\]
Thus both log prices in §15.1 are \(o(L_j^{1-\xi})\) uniformly. The power calculation of §13.1 uses only \(b_{m'}=O(1+\log L_j)\) here, and gives \(1/\theta\le C L_j^\xi\). This proves the single-trial rejection bound \(e^{-c L_j^{1-\xi}}\). Multiplying over a quarter of the trials gives (27) at exponent \(\gamma\). For \(h_j<20\) the Haar terminal price in logarithms is at most
\[
       C(1+\log a_0)(Ra_0)^3
         \le C(1+\log L_j)(j+1)^6 L_j^{3(\nu+d)}\le 2 L_j .
\]
Use the whole free part of the section if necessary. If a grid is thinner than a few lattice links this step needs no common rim. On all meshes the only required clearance for the local comparison is inside the tube, and the small-width regime terminates on the actual lattice.

Use (28) and its entropy and squared-loss versions, then the paired step (34). Although the physical radius varies between experiments, it is **fixed over all stages of one experiment**. This proves (39) from the recurrence with \((1-p^2)^n\le e^{-\sqrt n}\), absorbing powers of n times \(e^{-c(\log n)^\gamma}\) by reducing c. For the geometry at the faces, use the tangential links of every face shared by two cells as the common exterior. Each other spatial link is assigned to the unique closed cell containing its relative interior away from shared faces. A time link over a spatial boundary vertex is a lateral link. Every plaquette is contained in a closed cell times the time interval and any assignment of a shared plaquette to one side gives the same conditional independence. Reports in other cells are therefore legitimate for every replacement. The grid is deterministic. The additional numerical powers in (40) are not a postulated improvement of the renormalization group estimates.

**PROVED, reuse at a larger pitch.** To apply a size budget at a new radius it would be incorrect just to identify the two actual suprema \(z_m(R,w)\) and \(z_m(2R,w)\). A uniform version of (35) avoids this issue. For integer m let the class at m contain all \(1\le R\le K(\log m)^\alpha\), \(K^{-1}(\log m)^{-\beta_*}\le w<R/4\), with fixed K, and the paired starts. Use the proof of (40) with m as large parameter. For every member of the class at \(2m\) the same proof works at m with \(2K\), since the logarithmic ratio tends to one. To avoid changing any constant on iteration, split by scales instead. For a budget propagated from m to \(2m\), use (35) on the old class and initialize newly eligible geometries by the bound starting from zero over the first m steps of their \(2m\) experiment. Both initializations are bounded by \(C e^{-c(\log m)^\gamma}\), with C and c chosen once for \(2K\). On the second m steps the right side is at most \(e^{-\sqrt m}\) times this bound plus \(2\sqrt m\,e^{-c_0(\log m)^\gamma}\). Choosing \(c<c_0/2\) gives the same budget with m replaced by \(2m\) for all sufficiently large m. At fixed R and w there is no initialization of new geometries and (35) is literal. In both cases an area factor of eight is absorbed in the decreasing total budget. This argument is for transmission through the missing part in the presence of the announced grid.

### 16. Light fails the grid estimate on a spatial torus, with time sources alone

**PROVED.** For every fixed geometry of (39) with a nonempty open channel in a grid cell, the free real Maxwell field admits even, gauge-invariant reweightings on *just the time ends* for which the grid affinity tends to one and the middle affinity tends to zero along fine meshes. With a binary message the corresponding information losses approach \(\log 2\). In particular the decreasing error in (36)–(39) distinguishes these two theories. The test allows very large remote displacements. No conclusion that Maxwell fails for typical small sources or that this excludes every massless theory is intended.

Here are details addressing a possible finite-volume issue in using §7. A polynomial on the covering space need not be periodic. Fix a spatial three-torus of side L tiled by the cubes, take the time interval strictly larger than the slab on both ends, and work first on the infinite cylinder. Let K be the union of a small closed four-ball at the spatial centre of one cell, time zero, and the closed spatial grid thickened a little beyond its observed width, for times in a slightly extended slab. Keep a gap around the ball and keep all open channels nonempty. The complement of K is connected. Each channel reaches a time end, the ball leaves room to pass, and beyond the slab all the channels communicate. Use a local coordinate chart centred on the ball. We claim that the jet through order two of \((x_1^2-x_3^2)/2\) on the ball and zero on the thickened grid is uniformly approximable there by finite real combinations of
\[
       1,\quad t,\quad e^{i k\cdot x\,+\, |k|t},\quad
       e^{i k\cdot x\,-\, |k|t},\qquad
               0\ne k\in(2\pi/L)\mathbb Z^3 ,
\]
using real and imaginary parts.

**Proof of the approximation.** The following construction gives the kernel needed for the separation argument in §7.1. Normalize the four-dimensional fundamental solution of the negative Laplacian as there. For \(z=(x,t)\), form
\[
  2|S^3|\,\Gamma(z)=|z|^{-2}
   +\lim_{M\to\infty}\sum_{0<|j|_\infty\le M}
        \big(|(x+Lj,t)|^{-2}-|Lj|^{-2}\big).
\]
Pair j and \(-j\). The sum of the two remainders is \(O_K(|j|^{-4})\) on any bounded set away from the poles, by Taylor expansion to first order with the linear terms cancelling. The same series converges with derivatives and is analytic there. For instance expand each inverse quadratic in a geometric series on a small complex neighbourhood of the bounded set, treating the finitely many near poles separately. The paired tail is uniformly summable there with the same bound. The limit is periodic in each spatial variable. In shifting the symmetric finite sum by a period only two opposite faces remain. At corresponding points their squared denominators differ by \(O(M)\) on compact sets and are each at least \(c M^2\), so \(O(M^2)\) pairs give \(O(M^{-1})\). Near a pole there is one fundamental solution plus a regular harmonic function. Also \(\Gamma=O(1+|t|)\) at infinity uniformly on a spatial period. Indeed the absolute derivative in t is bounded by a constant times \(\sum_j |t|/(|x+Lj|^2+t^2)^2\), bounded for \(|t|\ge1\) by separating \(|j|\lesssim 1+|t|/L\) and successive dyadic shells.

The spatial Fourier coefficients away from time zero solve \(u_k''=|k|^2u_k\), by integration by parts. The growth bound eliminates the growing exponential at each end, leaving just the decaying one there and an affine function for zero frequency. On any interval strictly farther along that end than a fixed nonzero time the expansion converges uniformly with two derivatives, since the coefficients at the fixed time are bounded and further propagation multiplies by an exponentially decreasing factor. To recall why the expansion represents the function, a continuous periodic difference with all Fourier coefficients zero has zero convolutions with the products of the one-dimensional kernels \(m^{-1}|\sum_{j=0}^{m-1}e^{ij\theta}|^2\). Each has normalized integral one, is nonnegative and is uniformly \(O(1/m)\) off any neighbourhood of zero by the geometric sum. Uniform continuity makes the convolutions converge to the difference itself.

Now a continuous linear functional on the jet space annihilating the displayed modes annihilates the z jets on K of \(\Gamma(z-y)\) when y is beyond either time end of K. As a function of y off K this evaluation is real analytic, by the uniform local series just proved. It vanishes on the connected complement by continuation along paths. Multiply the desired polynomial by a smooth cutoff supported strictly in the chart away from the grid and equal to one near the ball. The negative Laplacian of the product is supported off K. Its convolution with \(\Gamma\) gives the product, by the small-sphere integration by parts of §7.1, periodicity and compact time support of the product. So the functional annihilates the desired jets too. The separation argument of §7.1 proves the claim.

**Discrete field and laws.** Take a finite approximating sum with error \(\delta\) in the jets. On meshes of spacing h dividing the period replace \(|k|\) in the time exponentials by the positive \(\omega_h\) with
\[
         \cosh(h\omega_h)-1=\sum_{j=1}^3(1-\cos(h k_j)).
\]
The second-difference equation is then exact, and Taylor expansion gives \(\omega_h\to|k|\). This yields an exactly harmonic periodic \(h_0\) with the required approximations as the mesh is refined. Form the link displacement B by the two unscaled backward differences of \(h_0\) in §7.1. Its spatial mean vanishes at each time. Its divergence is zero and \(d^*d B=0\) except on spatial links at the two time ends. No spatial boundary terms occur.

For precision take the free Maxwell Gaussian on this finite strip modulo gradients, with the three spatial means fixed to zero on the first end. The energy is definite on this quotient. A closed cochain lifted to the spatial cover is a gradient by commuting steps across faces. The potential's changes over periods are constants, equalling the corresponding cycle sums. Those are independent of the transverse coordinates and time by the same face identities, hence zero by the means. The potential descends. One can use only loop readings on the complete wall, and even give all grid links in a tree gauge using a tree first spanning the connected observed grid. A gauge change along that tree does not use paths off the grid for grid links. The fixed-end convention imposes no constraint on an open interior tube.

Let \(q_D,q_A\) be the minimum matching energy norms of §7.2. Multiplying B by a smooth spacetime cutoff equal to one on the grid report and vanishing outside the thickened grid gives a displacement matching all observed grid data, with zero first-end means. Its face values are \(O(\delta h^2)\) for sufficiently small h, by the small first and second derivatives there. Since the geometry is fixed, \(q_D\le C\delta\). Meanwhile the spatially smoothed 12 flux in the ball on the full section has shift bounded away from zero, since its curl divided by \(h^2\) approaches \(-1\) there up to \(2\delta\). The variance is bounded independently of h by averaging in time and moving the spatial differences onto the test function in the 124 cube identity, exactly as in §7.2. Thus \(q_A\ge c>0\). Constants in this paragraph may depend on the geometry. The choice of the approximation comes **after** fixing n and its grid. For lattice geometries one can first choose commensurate physical lengths in the permitted ranges, then refine along multiples preserving them. On a given sequence of meshes one may also take spatial periods tending to L and rescale the finite spatial frequencies accordingly, using the slack in the sets and the same convergences.

Compare the unshifted Gaussian with the equal mixture of its two shifts \(\pm vB\). The change of density is \(e^{-v^2\|dB\|^2/2}\cosh(v\langle dB,dU\rangle)\) for field U. The linear form depends only on the end links and annihilates gradients. Thus the alternatives really have the same ordinary conditional fillings, even with no extra information about the sides at the start. The Gaussian calculation gives
\[
              B(D)\ge e^{-v^2 C^2\delta^2/8},\qquad
              B(A)\le\sqrt2\,e^{-v^2 c^2/8}.
\]
The latter holds even for the absolute smoothed flux alone. Send \(v\to\infty\), taking \(\delta\le v^{-2}\) and then sufficiently fine meshes. This violates (32) or (39) for any finite log price. Under equal prior, the posterior of a binary label has \(E\sqrt{q(1-q)}=B/2\). At the grid it thus tends to \(1/2\) in probability, and at the section its distance to \(\{0,1\}\) tends to zero, by strictness of the respective extrema. Boundedness and continuity give the asserted information loss and prediction-square loss tending to one for the sign. If a source in the field itself is desired, use the sign forecast from the time ends. Its predictions agree by the end likelihood. For (31) on a single independently deleted column the erased branch in this example loses almost the full bit. Even granting perfect knowledge on the other branch costs order p, violating the smaller error there. This is a control on the specific uniform comparison, not an argument that a compact critical sector is impossible.

### 17. What the middle still adds **after** reading the grid

**PROVED under §§13.1, 15.1.** The difference in (39) can be strengthened to **conditional** information, and there is a uniform simulation consequence. This is useful because high information in a second observation alone need not mean it can substitute for the first.

Use the same geometries. For a time source take an arbitrary prior on the two full time sections a fixed positive physical clearance beyond the slab. Fill the intervening region by the ordinary law. Equivalently one can use any remote source G with this separation. The report below uses only links in D. It comprises

1. the entire tangential lateral surfaces between the spatial cells, including their time links, for the duration of the slab,
2. independently in each cell at each pair of times \(\pm is\), \(1\le i<n\), a public coin. On heads include the grid links in that cell within time R of either of those times. On tails take none of these additional links.

Call this report J, including the coins. The probability of heads is \(u=q/(1+q)\), where \(q=p^2\), \(p=n^{-1/4}\). The planes of the grid themselves are never missing. In the fixed-hole version keep the exterior portion of the old section as well, and use the whole punctured portion within each local comparison cube for the additional readings. These are all pure lists of actual links. Do not include unselected ribbon links when conditioning on J. Put \(V=\) spatial volume and take n sufficiently large. Then
\[
  \boxed{\quad I(G;A\mid J)\le
       N\left(CV e^{-c\sqrt n}+C e^{-c(\log n)^\gamma}\right)
                         =:\Delta_n .\quad}                         \tag{41}
\]
For a finite alphabet and arbitrary exterior inputs as in §14 one can instead put the entropy of G in place of \(CV\). With time clearance and any two laws on the remote pins one also has
\[
 \boxed{\quad E_{\rm coins}\log\frac{B(J_{\rm links})}
                     {B(J_{\rm links},A)}\le\Delta_n .\quad}        \tag{42}
\]
In (42) each affinity is at the fixed coin realization. This is an expectation of the log of the ratio. It makes no assertion about an exchange of log and averaging. In (41) one uses the conditional posterior with the actual link values on J. A consequence for bounded G is an unconditional squared difference of at most \(2M^2\Delta_n\) between its forecasts from J and from \((J,A)\), for \(|G|\le M\), by the divergence bound proved in §17.3.

#### 17.1. A local contraction that includes the change of posterior

**PROVED.** Work in one tube. Write \(X_0\) for the middle cross-section and \(X_i\) for the pair at \(\pm is\). Denote by \(V_i\) the additional link list on heads at i. In C keep the lateral links, any other reports outside this tube including the previously restored cross-sections at other sites, and the selected \(V_k\) with \(k>i\). At this step fix the future coin values, not the link values. All these reports are outside the two open comparison cubes at i. The time intervals of the additional lists are disjoint. The source and C satisfy two separations:

* With no \(V_i\) announced, \(X_i\) and the sides separate \(X_{i-1}\) from G.
* With \(V_i\) announced, use \(X_{i+1}\) and the sides instead. Future links of C may straddle \(X_{i+1}\). Given its tangential sections they are a list in the closed inside and a list in the closed outside. Conditioning on these two lists preserves the separation, by multiplying the two independent conditional densities by the respective restrictions. The same statement follows by disintegration. No exterior function of a mixture of hidden inside and outside variables is inserted.

All statements about independence here follow by splitting the plaquette density on the two cuts, including the side faces. This explains why the future readings are raw lists.

Use \(a=I(G;X_{i+1}\mid C)\), \(d=a-I(G;X_i\mid C)\), \(x=I(G;X_{i+1}\mid C,V_i)\). All three are nonnegative, d by separation. These quantities average over C. The local paired comparison in (34) uses **only** the local rim portion \(V_i\) on its success branch. It does not require the full H of §14. Indeed the local successful reports are contained in \((C,V_i)\), and every other choice is simulated from \((C,X_{i+1})\). Expanding the conditional informations by the joint entropy identity gives
\[
                 q x\le d+2\epsilon(p).                             \tag{43}
\]
In detail, \(I(G;V_i\mid C)=a-x\) because \(V_i\) is screened by \(C,X_{i+1}\), and (34) bounds \(q(a-x)+(1-q)a\) below by \(a-d-2\epsilon(p)\). The comparison uses all previous conditioning only as permitted common observations. This derivation takes the actual posterior *after* revealing \(V_i\).

The coin in J is a new, independent coin, with no dependence on any link or any acceptance flag. By the two separations the average information supplied by \(X_{i-1}\) on top of the new C is at most
\[
   (1-u)(a-d)+u x\le(1-u)a+2(1-u)\epsilon(p),\qquad
                       u=q/(1+q).                                 \tag{44}
\]
One indexing detail is essential. A step from \(X_{i+1}\) to \(X_{i-1}\) spends **two** intervals. For a direct iteration take just every second i, ending at \(i=1\), with the other readings omitted. Alternatively (and for the report stated above), on tails use \(X_i\) itself with information \(a-d\), and on heads use **also** \(X_i\) with information at most x by the second separation. The latter holds because \(X_i,V_i\) are both inside \(X_{i+1}\). Thus (44) holds with \(X_i\) as the output on both choices. This advances by one. The next trial at \(i-1\) uses C enlarged by the selected \(V_i\), which lies outside its comparison cubes. At the end \(X_1\) screens \(X_0\) with the selected data, since the recorded links at 1 split over its two sides. In particular no loss of two intervals is being counted as a one-interval iteration.

Start from \(I(G;X_n\mid C)\le CV\) by the full slab bound in §13.3 for time-separated sources. At every step average (44) over the already fixed later coins. After \(n-1\) steps the bound is
\[
          (1-u)^{n-1} CV+ 2\epsilon(p)/q .
\]
For arbitrary exterior inputs use the entropy upper bound at the start. Now expose the missing \(X_0\)'s successively for all cells, applying this argument with all other J readings and prior cells' restored \(X_0\)'s in C. The chain rule adds the resulting bounds. For finite variables that rule follows by factoring the joint conditional likelihood into successive ones and adding the logarithms. Equivalently use the differences of conditional entropies of G, which telescope even for general link observations. This proves (41), with \(u\ge 1/(2\sqrt n)\). It also proves the result for a general source by finite quantizations, or directly when the displayed relative entropies are finite by the same density calculation. In particular it applies to every finite prior on remote pins, the case needed in §17.3.

#### 17.2. Loss in log affinity with the common report retained

**PROVED.** Use the same C and fix later coins. Write
\[
         b=B(C,X_{i+1}),\quad t=B(C,X_i)/b,\quad
         s_1=B(C,V_i)/b,\quad a=\log(B(C)/b).
\]
Here the remote-pin clearance makes all affinities positive. Generating a common report by a common kernel raises affinity by Cauchy, so \(t,s_1\ge1\). The first comparison in (34) with the local success list gives
\[
                  \log t\ge q\log s_1-2\epsilon(p)
\]
by concavity of log. On tails the remaining log ratio for \(X_i\) relative to C is \(a-\log t\). On heads it is
\(\log[B(C,V_i)/B(C,V_i,X_i)]\le\log s_1\)
by separation through \(X_{i+1}\), even with the selected future readings as above. Average with \(u=q/(1+q)\) to obtain exactly the recursion (44) for the log ratio. At the terminal stage the ratio in logarithms is at most \(CV\) by the full slab likelihood comparison. At the initial stage \(X_1\) can generate the middle section given the selected links. Sum over sites by telescoping the log ratios. This proves (42). It controls the extra evidence carried by the whole wall for an arbitrary fixed pair of hypotheses after charging the grid.

**PROVED, a scale step for this stronger quantity.** For k successive stages in one tube, at a single allowed u, (44) gives output at most \((1-u)^k\) times the input plus \(2\epsilon(p)/q\), for either quantity. In particular the output after k stages is a valid input to the next k stages with their actual future observations. This is a contraction of the conditional information itself, with a floor at the stated error. For \(p=k^{-1/4}\) at both stages the multiplier is at most \(e^{-\sqrt k/2}\). For a dyadic family one may actually use different probabilities in the blocks of k stages. Number the stages from the outside toward the middle and use consecutive blocks of lengths \(1,2,4,\ldots\), using any permitted small p on the first bounded blocks. For a fixed geometry the later block is allowed its own p. At changing pitches as in (38), use the last two comparable blocks only, with their own p, and the full slab bound for the initial value. Thus even a polynomial increase in the number of tubes or in the terminal information is absorbed. The estimate is applied to the original conditional Wilson law, with the previously announced links still present.

#### 17.3. One simulator for the whole section, uniformly over the pins

**PROVED.** On each finite Wilson lattice with the time clearance, there is **one** randomized kernel K reading J and producing the missing middle links, such that for every pair y of remote time pins
\[
  \boxed{\quad D_{\rm KL}\big(P_y(J,A)\ \Vert\ P_y(J)K(A\mid J)\big)
                        \le 2\Delta_n .\quad}                      \tag{45}
\]
Already visible middle links are copied exactly. In particular under any choice of remote law the joint distribution with *all* remote information is simulated in total variation to error at most \(\sqrt{\Delta_n}\). To read only D use independent coins on the indicated list, run K and keep the desired output. The joint guarantee in (45) is with the selected readings J. It does **not** assert a correct joint simulation with all the unused D links, or equality to the actual missing sample. The construction is existential and can involve a prohibitively large finite prior.

Here is a proof including the uniformity. Omit the copied links from the output coordinates. For each coin pattern use product Haar on the distinct reported and output links, and the known probabilities for the patterns. The densities \(f_y(j,a)\) and marginals \(g_y(j)\) are continuous and strictly positive jointly in the pins and the links. They come from integrating and normalizing a finite positive continuous product. At this fixed lattice they are bounded above and away from zero uniformly by compactness. There is no assertion of a cutoff-independent lower bound in this step. Write \(k_y=f_y/g_y\) and for a prior \(\pi\) put \(k_\pi=(\int f_y\,d\pi)/(\int g_y\,d\pi)\). These ratios obey common positive lower and upper bounds. Define the loss
\[
             L_y(k)=\int f_y\log(k_y/k).
\]
For a finite set of possible pins, maximize
\(F(\pi)=\sum_y\pi_y L_y(k_\pi)\)
over its simplex, where \(F\le\Delta_n\) by (41) with the message equal to the pin index. This is continuous on a compact simplex. The derivative at a maximum \(\pi_*\) toward a point mass at any member y is \(L_y(k_{\pi_*})-F(\pi_*)\). Indeed the derivative of the log mixture kernel integrates to zero against \(f_{\pi_*}\): at each j it integrates against \(k_{\pi_*}\) to the derivative of its mass one. Finite bounded densities justify the differentiation. This one-sided derivative is nonpositive. So the same mixture rule works on the whole finite set.

For all mixture kernels used here the functions \(y\mapsto L_y(k)\) are uniformly equicontinuous. Bound the change in \(\int f_y\log k\) by the common bound for \(|\log k|\) times the integral of the change in \(f_y\), and use uniform continuity for the other term. Take a finite net fine enough to lose at most \(\Delta_n>0\) and use its maximizing prior. This proves (45) for all y. An arbitrary extra positive tolerance could replace the second \(\Delta_n\). K is a posterior sampler for this single prior. The method uses neither the actual pin nor the chosen target.

For the variation bound, integrate the conditional bounds with the remote law using separation, and take the event where the first density exceeds the second. Grouping either distribution into the event and its complement lowers divergence, by Jensen for \(x\log x\). Binary divergence with second probability v has second derivative in the first probability x equal to \(1/[x(1-x)]\ge4\), and value and derivative zero at v. It is at least \(2(x-v)^2\), with endpoint cases by limits. The probability difference of the chosen event is total variation, proving the bound. For the posterior statement after (42), the distance between conditional expectations of a function bounded by M is at most \(2M\) times the posterior variation distance. Square and integrate the same inequality for the posterior laws of G given \((A,J)\) and J. Their mean divergence is (41).

**PROVED, physical interpretation.** For every remote decision problem with loss in \([0,1]\), one may use the complete-section rule on the simulated output at worst additional expected loss \(\sqrt{\Delta_n}\), simultaneously for all priors. Indeed the difference of expectations of a bounded [0,1] function is at most variation by integrating its level sets. In particular a whole list of middle-section readings can be generated jointly, preserving their predictions as an experiment even if no one supplied a preferred scalar direction in advance. This is stronger than comparing the information totals in (39). It handles the posterior at the cost of the independent selection of extra ribbons. Their expected number per tube is \((n-1)u\), while the lateral faces still run the full length.

**PROVED, light control for the simulation.** In §16 the two remote laws approach variation distance one on A and zero on D. The former follows since twice optimal equal-prior error is the integral of the smaller density, at most the affinity. For the latter apply Cauchy to \(|\sqrt f-\sqrt g|(\sqrt f+\sqrt g)\) to bound variation by \(\sqrt{1-B^2}\). Adding independent coins or applying a kernel cannot increase variation, by testing functions in \([0,1]\). A single simulator from D with uniform error below, say, \(1/4\) would contradict the triangle inequality. Taking the end clearance positive costs nothing in the harmonic construction.

### 18. One independently located pair of ribbons per block

**PROVED.** The number of extra readings in §17 can be reduced substantially. For polynomially growing volume and any prescribed inverse power accuracy, **a fixed number per tube suffices**. For simultaneous faster-than-power accuracy it suffices to take
\[
                      k=\lceil(\log n)^{\gamma-1}\rceil
\]
pairs per tube. There is no rare branch with many readings. Keep the full lateral links. Divide the indices \(1,\ldots,n-1\) into k consecutive blocks of length at least \(m=\lfloor(n-1)/k\rfloor\). In each block choose exactly one index uniformly and independently of all other choices and the field. At that index reveal the same pair of ribbons as in §17. Use this as J from now on. The locations are public. Equations (41), (42) and (45) hold with \(\Delta_n\) replaced by
\[
      \boxed{\quad \Delta_{n,k}=
       N\left[ CV\,(m q)^{-k}+4\epsilon(p)/q\right],\qquad
      q=p^2,\quad p=n^{-1/4},\quad mq\ge2 .\quad}                    \tag{46}
\]
The constants in the exponent of \(\epsilon(p)\) include the powers of four from (40). As before, a finite message entropy can replace \(CV\) for conditional information. A pair of ribbons need only include the union of the retained old thin pieces and the rims required by the simulators. In (40) these lie within a time distance at most \(C w/(\log n)^d\) of the selected times, with lattice rounding. This follows because the tower reads only within \(h_j/5\) of a flat list, \(h_j\le h_0\), and a terminal Haar trial reads no such rim. In particular full extra time windows of half-width R are not required. Leave all links on the faces between cells unchanged.

**Proof.** Work from the outermost block inward. Consider one block \(l,\ldots,h\). Keep C and all later choices fixed in the sense of §17.1. In particular no candidate in the current block has yet been reported. Put \(a_i=I(G;X_i\mid C)\). The same C is used throughout this block. The numbers \(a_i\) increase with i by separation. For each possible selected index i, (43) and the separation at \(X_{i+1}\) give
\[
        q I(G;X_l\mid C,V_i)\le a_{i+1}-a_i+2\epsilon(p).
\]
The inside reading \(X_l\) may be \(X_i\) itself. There is no conditional independence assumption across the potential locations. Sum over i and divide by \(q(h-l+1)\). The expected output at the inner edge, **with the new pair in the conditioning**, is at most
\[
                  (m q)^{-1} a_{h+1}+ 2\epsilon(p)/q .              \tag{47}
\]
For log affinity take \(a_i=\log[B(C)/B(C,X_i)]\). In §17.2 one has \(\log t=a_{i+1}-a_i\), and the new log ratio at \(X_l\) given \(C,V_i\) is bounded by \(\log s_1\). This gives (47) unchanged. The conditioning for the next block is exactly the enlarged C just used, and the edge index l is its outer input. Iterate the geometric recursion, use \(mq\ge2\), then telescope over tubes and apply §17.3. This proves (46).

For the growing k displayed above, \(mq\ge n^{1/3}\) eventually, so \((mq)^{-k}\le e^{-(\log n)^\gamma/3}\). For k fixed, \((mq)^{-k}\le(2k)^k n^{-k/2}\) eventually. Thus whenever \(NV\le Cn^b\), any fixed \(k>2(b+2a)\) gives total variation error \(o(n^{-a})\) in (45), using \(V\) bounded below. All these conclusions include both sides of an arbitrary joint report and the complete middle section. In the fixed-width, fixed-pitch version the geometry can be kept identical for doubling indefinitely. For example, on adding a block of m further trials to m previous ones, the *conditional* input at their common edge is charged at most \(1/\sqrt m\) times in the next block with \(p=m^{-1/4}\), plus \(2\sqrt m\,\epsilon(m^{-1/4})\). Even with eight times as many cells this multiplies the previous part of the budget by at most \(8/\sqrt m\). This improvement is from summing the actual gains before inserting the new reading. Simply conditioning the Bernoulli experiment on a rare small count would not prove (46).

### 19. What this says about the ordinary Wilson transfer

**PROVED, conditional on the same hypotheses.** The comparison can be read without fixing any side data in the starting transfer. Use the stationary probability transfer \(P_t\) of §6, in physical time t on the lattice, and start at a spatial section y at time \(-t\), \(t\ge ns+\tau\) with fixed \(\tau>0\). Let \(Q_y\) be the law of the sparse J in §18, integrating the other time end. There is a single K for all y with
\[
        \sup_y \| P_t(y,\cdot)-Q_y K\|_{\rm TV}\le\sqrt{\Delta_{n,k}} .
                                                                    \tag{48}
\]
Indeed condition also on the spatial section at time t. The factors of the positive ground state in the stationary transfer cancel through all intermediate joins. The conditional density is precisely the Wilson bridge with the two sections pinned. Formula (45) holds at fixed pins. Integrate the future pin with its ordinary distribution and forget J to obtain (48). The same K works for all such mixtures at the stated pin locations. The kernel may depend on the geometry and cutoff.

For example, for an actual real nonconstant transfer eigenfunction f with eigenvalue at time t equal to \(\lambda\ne0\), normalize \(\|f\|_\infty=1\). It has a continuous representative because the transfer has a continuous kernel. Then
\[
           \sup_y |Q_y(Kf)-\lambda f(y)|\le 2\sqrt{\Delta_{n,k}}.
\]
This uniform bound allows a function whose maximum is attained on an extremely rare set. It does not compare the error with its second norm. More generally if \(\delta(P)=\sup_{y,y'}\|P_y-P_{y'}\|_{\rm TV}\), then
\[
              \delta(P_t)\le\delta(Q)+2\sqrt{\Delta_{n,k}},
          \qquad \delta(Q)\le\delta(P_{t-ns}).
\]
The first inequality follows by the triangle inequality and applying the same kernel K. The second uses the intervening complete section at the near end of the slab and ordinary Markov evolution. Thus the uniform distinction of any two initial sections is preserved to small error by the sparse experiment when the two complete-cut values are close. This is an estimate of what the *unconditioned* transfer can put on the indicated set of links. No bound away from one for \(\delta(Q)\) at growing sizes follows.

**FAILED as a mass-gap argument.** Although the spatial fraction can vanish, each lateral face stretches for time \(2ns\). At pitch R the number of fixed physical cells needed just to cover those faces can be of order \(Vns/R\), larger than the cost of covering the original spatial section. Counting on those faces with §5 loses the advantage. A small bound on the information **left after** reading the faces is compatible with the entire slow signal being on them. In particular a prediction of a single bounded source can be stable under a large number of changes of position of this grid. The calculations do not make two such predictions independent.

### 20. Running the information estimate outward gives a local simulator

**PROVED.** The volume prefactor and the nonlocal K in (45) can both be removed for a slightly different output. This version allows **every fixed lateral pin** and **every fixed pair of end pins**, with no extra time clearance at all. It concerns a four-dimensional bulk region.

Take a single tube of spatial half-side R, times \([-ns,ns]\), \(s=4R\), as in (38). Write S for all lateral tangential links, Y for the free parts of the two end sections, and U for **all links in the closed four-cube of radius \(R-w\)** at its centre. Suppose \(a_0 w\ge 4\) for the separated version, with enough integer slack for the strict inclusions below. One may instead fix w positive as R grows. Use the ribbon lists \(V_i\) for \(2\le i\le n-1\). Divide these indices into k blocks of minimum length \(m=\lfloor(n-2)/k\rfloor\), draw one uniform index per block independently, and report their lists and locations as J. Here S is supplied separately. Put \(q=n^{-1/2}\), \(m q\ge2\). There are a constant C and arbitrarily small fixed \(\kappa>0\) as in §15.2 such that with
\[
              b_{n,k}=C(1+R/w)^{3+\kappa}(mq)^{-k}
                                +4\epsilon(n^{-1/4})/q ,
\]
the following facts hold.

* For **each** fixed S and every prior on Y with the ordinary Wilson filling, \(I(U;Y\mid J,S)\le b_{n,k}\), where the conditioning on S denotes this fixed value. The same upper bound holds for the extra information in any outside field whose effect inside the tube passes through the prescribed boundary.
* There is a Borel kernel \(K_{\rm loc}\) using just this tube's S and J such that for **all** compatible lateral and end pins z,y,
\[
    \boxed{\quad
    D_{\rm KL}\big(P_{z,y}(J,U)\ \Vert\
                  P_{z,y}(J) K_{\rm loc}(z,J;dU)\big)\le 2b_{n,k}.
          \quad}                                                   \tag{49}
\]
Here no end links are read. One can take independent samplers for N tubes with disjoint open interiors and the ordinary joint conditional specification. Retain the actual exterior including the sides and all selected J's. The divergence for the **joint** output of all the U's, including their joint law with that exterior and those J's, is at most \(2N b_{n,k}\). The total variation error is at most \(\sqrt{N b_{n,k}}\).
* With the choice of k of §18 the bound per cell goes to zero faster than every inverse power of n. The union of the central boxes contains all but \(O(w/R)\) of the middle spatial section in the tiling, with the rounding convention above. The omitted portion at time zero is important. This is a local sampler for the bulk. For a joint simulation of the **whole** middle including its discrepancies at touching seams one can use the global kernel in §17 with the time clearance there.

**Proof of the starting bound.** At fixed S, even after fixing the two \(X_1\) sections at \(\pm s\), the conditional distribution of U has density at most \(\exp[C(1+R/w)^{3+\kappa}]\) relative to a fixed reference law. To see this, the concentric cube at radius \(R-w/2\) is inside the unpinned region. Conditional on its boundary the filling is ordinary. For the reference price take a smaller spacing in the free annulus if necessary. In detail, put \(P=\mathcal P\asymp 1+R\) as in §15.1, choose \(B=\max(B_{\kappa/4},\sqrt{\log P})\) with a sufficiently large fixed lower threshold, and use the smaller of \(w/8\) and \(\exp[-(B-\bar b)/g_0]\) as physical spacing, rounded down in links. With a positive integer spacing one has \(b(t)\ge B\). In units of this spacing the radius is at most
\[
      C(1+R/w)\exp[C\sqrt{\log(2+R)}]\le C_\eta(1+R/w)^{1+\eta}
\]
for every fixed \(\eta>0\) in (38), since w is bounded above. Apply §15.1 with exponent \(\kappa/4\) and choose \(\eta\) small enough. Bounded ratios use a still smaller fixed spacing to ensure the large threshold for \(\lambda\). If the rounding gives zero, \(Ra_0\) is bounded by the same expression, so direct counting on a shell of one link, with \(\beta\le C(1+\log a_0)\), gives the asserted log price. All bounded small cases are absorbed by increasing C. Integrate the shell cross ratio and use the identical inside kernel. This gives both the upper and reciprocal density bounds, uniformly through conditioning on \(X_1\) and the fixed S. Averaging the denominator over \(X_1\) thus gives
\[
                 I(U;X_1\mid S=z)\le C(1+R/w)^{3+\kappa}.
\]
There is no need to pin the grid or to use a conditional comparison *on* the sides of a shell. The available four-dimensional clearance of U is exactly what permits this initialization.

**Proof of the outward step.** Keep the arbitrary fixed S throughout and take G to be U. In contrast with §17, now keep in C the selected lists **nearer the centre**, at earlier blocks. The source is inside the earlier section. The two outer arms can have a coupled end law. Factoring plaquettes at a pair of cuts makes their joint exterior conditionally independent of the centre given the two sections and S. This works for arbitrary end mixtures, since a fixed-end normalization can be absorbed into the mixing weights. Any earlier recorded lists crossing a cut split as inside and outside link lists there. In particular for a block \(l,\ldots,h\), setting \(a_i=I(U;X_i\mid C,S=z)\), the numbers now decrease with i. All of C is outside the current test cubes.

Use the same local replacement of \(X_i\) but simulate the nonsuccess branches from \(X_{i-1}\) and C. The entire test, including its intact boundaries, is on the exterior side of this pair. Its conditional distribution there can depend on the prior on Y, which is allowed. Only the inside source U must be screened. The argument for (43) now gives
\[
   q I(U;X_{i-1}\mid C,V_i,S=z)\le a_{i-1}-a_i+2\epsilon(p).
\]
Indeed the gain on disclosing \(V_i\) subtracts from \(a_{i-1}\) by the same separation. The left hand side can be lowered by replacing \(X_{i-1}\) by \(X_h\) because both \(V_i,X_h\) are generated on its exterior. Averaging over i in the block gives output at h bounded by \(a_{l-1}/(mq)+2\epsilon(p)/q\). At the last block the terminal end pins Y are screened by \(X_{n-1}\) with the earlier reports, including any crossing link list split on that last section. The geometric sum proves the asserted conditional information. One can start with finite priors on Y. All information calculations with continuous U then follow either by finite quantization or by integrating the strictly positive finite-lattice densities. The estimates are uniform, even for a point mass on a rough lateral field.

**One rule for all pins.** Apply the mixture construction of §17.3 to the family of local output laws for Y at each fixed lateral value. For simultaneous measurability, the density and equicontinuity bounds used there hold over the compact product of *both* sets of pins, assigning shared edge links to S. Take a finite net in the pair of pin spaces, the product of two finite nets. For each net value of S choose its maximizing prior on the finite end set, make the mixture kernel there, and use it throughout the corresponding nearest-net cell of S, resolving ties by list order. Equicontinuity in both pins for all these kernels permits a loss of at most \(b_{n,k}\). This is a Borel rule and proves (49). Conditional on the whole exterior, the interiors have a product law by the plaquette factorization. The choices and the new private draws are independent across tubes. The log density ratio for the product adds, so integration over the actual exterior gives the stated joint divergence. This also explains why neither independent end pins nor any spatial regularity of the exterior is required.

**PROVED, what is reusable.** In this direction the initialization is a one-cell price and (47) a one-cell recurrence with actual revealed strips. The output controls a fresh exterior variable with arbitrary law on the far boundary, including the one supplied by adjoining further Wilson boxes. On appending a block of m positions, with \(p=m^{-1/4}\) whenever the geometry is in the size class of §15, the previous input cost is divided by \(\sqrt m\) and the new additive cost is \(2\sqrt m\,\epsilon(p)\). This is uniform over the fixed lateral data. The eightfold area increase is absorbed once m is large. It is unnecessary to postulate a small price for the first block. The calibration is conditional on the one-step comparison inputs, not on the existence of a gap.

### 21. A fixed lateral field for the light control

**PROVED.** The local assertion (49) also distinguishes free noncompact light. One can keep **all lateral links identically zero** in the control. Here the displacement must obey the actual lateral equations and cannot use tilts on that boundary.

Use a spatial cube \([0,2R]^3\), reflected into a periodic torus of side \(4R\) in every spatial direction. In §16 take the thickened grid along the faces of all eight reflected boxes, for the whole time range containing the possible extra ribbons with slack but stopping strictly short of the two end times. This is possible since the last chosen time is at most \((n-1)s\) in absolute value and the half-width is at most R. Use a small central ball inside the original box and its seven reflected images. Prescribe the jets on these balls by reflecting the original polynomial evenly in coordinates 1 and 2 and oddly in coordinate 3, and prescribe zero near the grid. The complement is again connected by the open time ends. The approximation proof of §16 applies to the sum of eight disjoint cutoffs. Average the resulting harmonic function over the eight reflections with the indicated signs. This preserves the errors, enforces the parities at both faces in each direction by periodicity, and commutes with the discrete frequency substitution there.

Use lattice spacing h with \(2R/h\) integral. Sample the discrete harmonic function at centres of spatial 12 faces, writing \(H(z)=h_0(z+h(e_1+e_2)/2)\). On positive links put
\[
 B_1(z)=H(z)-H(z-he_2),\qquad
 B_2(z)=-H(z)+H(z-he_1),\qquad B_3=B_4=0 .
\]
On a face normal to coordinate 1 the two values in \(B_2\) are equal by the even reflection, so the tangential displacement is zero. The same holds with 1 and 2 exchanged. At a face normal to 3 both values vanish by oddness. Thus all fixed lateral links have exactly zero shift. Every incident plaquette of a free link away from the time ends lies in the closed tube, including for links going normally into the cube from its side. Hence the full lattice identity \(d^*d B=0\) remains true there. Midpoint sampling leaves the jet and energy estimates of §16 unchanged.

For this contractible box quotient by gradients with potential constant on the lateral boundary. These are exactly the null directions with the lateral links zero, by path integration and connectedness of that boundary. On each time end the linear functional in the Gaussian tilt uses its spatial links only, since the other spatial boundary links have zero field. Its pairing annihilates the allowed gradients. One may use gauge representatives determined first on the connected side strip throughout the selected time region, with all fixed lateral links already zero. A forest extending from the fixed boundary to the strip vertices sets its tree links to zero by the permitted gradients. Extend it to remaining vertices afterwards. The strip can have several time components, all attached to the fixed lateral boundary. To fix the end sections independently of the interior, first use separate trees from the boundary in each time end as well, disjoint from those strips. This choice does not add a hidden bulk reading to the reports. Equivalently use relative path readings to the fixed boundary. The filling at fixed ends in this gauge is the free Maxwell specification on the quotient, since the gauge constraints are linear with constant Jacobian and the end tilt is invariant.

A smooth cutoff equal to one over all possible ribbon locations and supported in the small-jet region still preserves the zero lateral links. Consequently even the union of those ribbon readings has matching energy at most \(C\delta\) in norm. The central absolute flux in U gives a positive lower bound independent of \(\delta\). Take the same two time-end laws as in §16, then \(v\to\infty,\ \delta\le v^{-2}\), and the mesh sufficiently fine for each choice. The J laws approach variation distance zero while the U laws approach distance one. A local K working for every fixed pair of ends would also work on these mixtures by integration. Thus it cannot have uniformly small variation error. This argument tests the local rule, with its side conditioning and its actual time choices, rather than merely testing the unpinned analogue.

### 22. The next decision and sources

**FAILED route in this continuation.** I first tried to bound the bad proposal probability of one filling when the visible data are drawn from a second filling with arbitrary exterior weights. The density comparison F.2 is for the original common list. In the backward estimate (F.2) of its proof, the erasure count is for three original lists. Testing the entire common tower would also read fields producing the earlier levels. Their pullback need not be supported in the list on which that erasure estimate is being applied. Nor does a change of prior in one copy preserve the law of the other conditional filling at the shared data. The flag estimate (28) and the sum over trial positions (47) avoid those two steps. They do not validate them.

**GUESS for continuation.** The outstanding physical question is transmission along the network of lateral faces. A narrower test is now possible. Fix the sides of a single tube and put a prior on the two time ends. From (49) the central U and the ends Y communicate, up to the small conditional error, through just k random ribbon pairs J. The exact identity
\[
 I(U;Y\mid S)= I(U;Y\mid J,S)+I(U;J\mid S)-I(U;J\mid Y,S)
\]
follows by expanding \(I(U;(Y,J)\mid S)\) in both orders. The first term is controlled uniformly. The first unproved step on this route is a uniform small upper bound on the **difference** of the last two terms, even for a single fixed-pitch tube at increasing depth. Bounding only the middle term could charge ordinary short-range noise. One experiment to try is to place independent pairs in two separated blocks and compare the two orders of conditioning. Each pair may already account for the same long signal, so independence of the times cannot justify adding two gains. Even a solution of that fixed-side problem would require a further estimate after the sides are integrated. No proof that the grid loses the slow neutral mode is claimed.

**CITED, outside source used in the two sessions.** Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), §4, p. 6, paragraphs defining the gap, requiring finite mass and stating Yang–Mills Existence and Mass Gap. Read directly. No outside paper known only through the record is used as a theorem. The expert prompt is my own. The information, approximation, Gaussian, variational and simulation arguments used here are supplied in the text.

**CITED, record and reading boundaries.** The first session's list in §12 identifies the sources for §§1–11, including 2752, 2755, 2615 and the release README. For the continuation the mathematical inputs and ideas used directly were as follows.

* Claude Opus 5.6 and contributors credited there, [Unwinding, (K-unif) and the mass gap](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L433), §4.4 calendar, (I0)–(I6), interlacing and (22)–(24), §4.5 S′ and (I7), [Appendix F.1–F.2](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L1895) including the remark on extra outputs and the restrictions on the tests in the backward direction. Read the indicated input statements and comparison arguments directly. For the failed extension also consulted Appendix C.4–C.5, D.1 (R4), D.5 and D.7–D.8 on the majorant and two-copy exchanges. Their underlying release and notebook proofs were not checked. The one-step hypotheses, including the strengthened common-data assumptions, remain conditional.
* Astra, [The tools that came after the sweeps, tried on the field](drafts/push/2755.md#L148), §26.1–26.2 on the reference kernel and projected tests, §33.1, §35.1, §§37–38 on the posterior, fixed slabs and the relay counterexample. Read directly. In particular the iteration in §§17–20 uses the ordinary conditional information, with a new comparison at each stage. It does not use (128). The motivating deletion derivative of Astra, [What to try next: a fresh look](drafts/push/2752.md), §§37–38 was consulted in session 1. No result about stress tensors, critical exponents or ordering of candidate theories enters the proof.
* The previous calculations in this same job are retained above. The [source inventory](work/sources.sha256) was checked by a script after the standard checksum tool rejected its single-space format. All seven file digests agreed. No mathematical library entry was needed for the new derivations.

**ARGUED, status.** Session 2 changed this file and added [work/Grid.lean](work/Grid.lean) for finite scalar parts of the flag, normalization, conditional step, repeated blocks and averaging over a position. [work/Affinity.lean](work/Affinity.lean) is the earlier draft. Both unrun. No claim of a Lean certificate or of independent validation of the paper arguments. No numerical experiment, modification of the record, repository change or external submission. The paper proof of the grid estimates is conditional, and the side contribution above remains open.

### 23. Reopening the side problem

**ARGUED.** The Clay target still earns its place. The stronger intermediate question is which information can cross both halves after accounting for every observation on which the argument relies. I will look for a way of removing the extra ribbon observations of §20 and of paying for an independent mask with the actual change in the posterior. These are distinct from the ultimate removal of the lateral signal. The seven digests agree at resumption. The repository-specific physics-loop workflow and its external project documents are inapplicable here. I use the brief's labels, single checkpoint and local-only delivery.
