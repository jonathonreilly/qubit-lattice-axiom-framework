*Row 2761, gpt-6.3-astra max, state after its fourth and last session, 30 December 2026, 02:20 UTC. Written by the author, NOT CHECKED by another model except section 27 (row 2763), no Lean run.*

# 2761 | What survives a change of wall?

**Expert prompt in the style of Michael Aizenman, written for this task.** Win by tracking how much of a physical signal survives two successive walls, including every route around a hole. Test the proposed loss against a massless field and a gauge-invariant Wilson observable. A single column can export its signal to its sides, and field-dependent holes can select easy cases. Start from the exact conditional law, find the strongest loss that survives composition, and prove it or exhibit the Wilson configurations that defeat it.

## Current summary

**ARGUED.** Keep the [Jaffe–Witten goal](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6). Ask what survives a second wall with the side readings still charged. No owner resources needed.

**PROVED on paper subject to the 2615 hypotheses. Exact, independent, positive-volume holes, with an input that doubles (§§38–43).** On the actual SU(2) Wilson law use disjoint spatial cubes of fixed physical half-side r. In a slab about the old wall take n fixed time pitches on either side plus a fixed central interval. Independently of the whole field and of each other, erase columns of half-side \(r/3\) through the entire slab. Give the remaining links and mask. A single randomized map produces the **exact** old wall law jointly with every exterior variable, averaging the mask. This works for any number of columns and every prior on their exterior. Consequently every exterior decision, including quadratic prediction of an arbitrarily rare neutral signal, can be made at least as well on the new report.

The old observation can include together

* the raw thin section except for a spatial margin \(g=n^{-\alpha+o(1)}\) next to each cube boundary, any \(0<\alpha<1/2\),
* **every** spatial link of the actual stochastic block field of (R4) at spacing \(n^{-\alpha+o(1)}\) in physical units, with no missing margin,
* all straight bare Wilson transports of an aligned spatial grid with spacing of order \((1+\log a_0)^2\) fine links, vanishing in physical units. These bare products can be close to Haar.

All sufficiently large physical n and then all sufficiently fine meshes qualify. One can fix those physical dimensions before refinement. The required probability of an intact column is at most \(e^{-kn/2}\), k fixed and positive. The true multiplier \(c_n\) in (96) for a source entering paired intervals with the observed history satisfies
\[
 c_1\le1-k,\qquad c_{2n}\le c_n^2,\qquad
 z_{2n}\le e^{-C(2-2^\lambda)n^\lambda}z_n^2,
 \quad z_n=e^{C n^\lambda}c_n,\quad 2\alpha<\lambda<1.
\]
Use a positive propagated upper bound in place of \(c_n\). Odds \(z_n\) of keeping a site suffice. The proof predicts each possible output density from the sides, fits the rules separately, normalizes, and pays the remainder exactly at intact sites. Equation (100) also controls reweighting by arbitrarily rare end and output events. Free real light fails (87) even for an even central flux and one independent hole. Section 44 gives the tangential surfaces needed and an all-\(L^2\) posterior estimate at one independently chosen straight side. Sections 36–37 give further bounds for stopped observations. I did not assume (128) of row 2755. Section 2 explains a defect in the argument for it.

**FAILED for the full fine wall at fixed depth and for the gap.** If even the raw links of the margin have to be kept on the old wall, (86) still pays \(O_\epsilon(a_0^{2+\epsilon})\) in the exponent, \(a_0\) the number of lattice lengths per physical unit. The sides may carry the whole neutral prediction. No value of a measured running coupling, continuum passage of the estimates or volume-uniform neutral gap is established. The earlier electric-flux result (63) holds with fixed transverse periods. The Wilson counterexample in §33 shows what can go wrong at a transverse join.

**Checkpoint, session 4.** New work in §§35–45 and [Wall.lean](work/Wall.lean). Calendar, (I0)–(I6) with F.1 and extra outputs, (I7) for period changes. Use (R1),(R4) additionally for the entire block wall. No (I8). The [input hashes](work/sources.sha256) still match except the push index, unused this session. The one-step premises are conditional, and all Lean drafts are unrun. See §46 for the next decision and reading boundaries.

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

### 24. A straight lateral wall, with no strip readings

**PROVED on paper, conditional.** One can eliminate the extra readings of (49) at the cost of independently choosing the position of the straight sides. The choice is made once for the **whole length**. There is a quantitative bound on the term at the end of §22. The averaging is over positions and the actual side field. It is essential in this proof. The hypotheses here are the fixed-period ones of §§3 and 9. In particular they do not grow with the time length. I give a direct proof from the local comparisons below.

Here are two geometries in which there is no ambiguity about the ends of the wall.

1. **Closed in time.** Take a spatial cube of half-side B times a time circle. Its outer lateral boundary may be pinned arbitrarily. Use physical units and lengths rounded in lattice links. Mark a time-zero centre and a long ordinary interval about it. Let Y denote the source field, for example a complete cut of a smaller cube at the opposite time. Y can also consist of many links, with an arbitrary law, at times outside that interval and strictly inside spatial radius a. Give the remainder the Wilson conditional law. More precisely, first fix the links Y, possibly also the outer side, and normalize, then mix. One may include the entire field beyond the ordinary interval **within** that radius. Keep \(0<a<A<D<B\) fixed. The target U is every link in a central four-cube of half-side \(u<a/2\). Write \(S_r\) for just the tangential links on the spatial cube boundary of radius \(r\in[A,D]\) throughout the time circle.
2. **Open in time.** Use a finite outer tube with the outer side prescribed, with both ends at times beyond all the trials below. Allow arbitrary prescribed spatial end links in the outer annuli down to radius a and any law on all remaining end links Y. Given these data use the ordinary filling. The same result holds. For unknown outer annular end data give them to the observer separately, or condition on them. This variant requires their values when constructing the rule. The closed version reads no end data at all.

In either case take \(s=4 B\), with rounding, and fit pairs of sections at times \(\pm is\) through \(i=n\) in the ordinary interval, inside the time ends or before the far region. Let \(0<\nu<1/3\), \(L=\lfloor(\log n)^\nu\rfloor\) for large n, and use \(L+1\) decreasing radii \(r_0,\ldots,r_L\) from D to A. The successive widths can be taken between \(c/L\) and \(C/L\). Assume enough links across each to make these cuts distinct. Choose j uniformly from 0 to \(L-1\), independently of everything. The information here and below is in nats.

\[
 \boxed{\quad {1\over L}\sum_{j<L} I(U;Y\mid S_{r_j})
                \le {C\over L}+C\exp[-c(\log n)^\gamma],
             \qquad 1<\gamma<4/3-\nu .\quad}                     \tag{50}
\]
In particular some straight radius works for each law. More usefully, with the position randomized as stated, there is **one** rule k to fill U from the position and the straight side alone, with
\[
 \sup_y D_{\rm KL}\left(P_y(j,S_{r_j},U)\,\Vert\,
              P_y(j,S_{r_j}) k(j,S_{r_j};dU)\right)
                  \le 2C/L+2C e^{-c(\log n)^\gamma}.                \tag{51}
\]
The rule is allowed the fixed data in the geometry. The supremum over y is **outside** the random position average. These statements also hold for the joint test with a message drawn from Y. They control the field in the centre, not just particular predictions. For the closed geometry, the exterior of the outer tube can be integrated with the ordinary Wilson law. In fact, at fixed \(S_r,Y\) the central conditional kernel is independent of all that exterior. A rule using a given prior on Y in the closed geometry can be chosen to use no outer field. Uniformity over arbitrary *unknown* outer pins for the same rule requires separate care, addressed below.

**Separation and the budget.** Set \(C_j\) equal to all the field from the side at \(r_j\) outwards, including that tangential boundary. Assign free edges going inward from the boundary to its inside. Each plaquette lies on one side, with a face using links on both parts only through the boundary. Splitting the product Haar measure and the Wilson density therefore shows that the exterior beyond the side is independent of \((U,Y)\) given \(S_{r_j}\). In the closed case the change from the ordinary measure depends only on Y, including the pinned partition normalization. In the open case all other end pins are fixed and the variable pins are on the inside. Equivalently integrate the outside factor first at fixed side, before mixing. Consequently
\[
       I(U;Y\mid C_j)=I(U;Y\mid S_{r_j}),\qquad
       I(U;C_j)=I(U;S_{r_j}).
\]
The \(C_j\) are nested. This is where time closure or the open-end convention matters. An outside portion correlated with an arbitrary hidden annular end law cannot just be discarded.

For a fixed j use the following consequence of the local comparison, proved in §25. Given the straight sides, take J to be a few additional lists in the band between \(r_j\) and \(r_{j+1}\), at independently chosen pairs of times. Their positions are recorded. Then \(I(U;Y\mid C_j,J)\le e_n=C e^{-c(\log n)^\gamma}\). They can all be computed from \(C_{j+1}\) and independent coins. Applying the chain rule in both orders **before** removing any conditioning gives
\[
 \begin{split}
 I(U;Y\mid S_{r_j})
  &\le I(U;J\mid C_j)+e_n\\
  &\le I(U;C_{j+1})-I(U;C_j)+e_n .                                \tag{52}
 \end{split}
\]
The same right side without \(e_n\) bounds the difference of the last two terms in §22, with the present ensemble and J. We need no sign assumption for that difference. Summation costs at most \(I(U;C_L)\le C\), paid **once**. Indeed choose a fixed free annulus between U and radius a. The density of U given any outside fixed field is bounded by \(e^C\) times its reference law there, by the two-shell bound of §9.3 integrated in the other endpoints and the common inside filling. Integrate the log ratio and subtract the nonnegative divergence of the marginal of U to that reference. This proves (50), without assuming that different trial positions carry different information.

For (51) write the densities of \((j,S_{r_j},U)\) and of its report alone at pins y as \(f_y,g_y\). At one finite mesh they are continuous, strictly positive and bounded on the compact products after fixed links have been deleted. Use the uniform distribution on j times the indicated product Haar measures. For a finite prior \(\pi\) write \(k_\pi=f_\pi/g_\pi\) using the mixtures. The average of the displayed divergences at this rule equals the conditional information in (50). Maximize it over priors on a finite net of y. Differentiation toward a unit mass on any net point y gives its divergence minus that average, since the integral of the derivative of \(\log k_\pi\) against \(f_\pi\) vanishes by conditional normalization. At the maximum this derivative is nonpositive. All the possible \(\log k_\pi\) are uniformly bounded at this mesh, so uniform continuity in y of the densities gives equicontinuity of the divergences. A fine enough net loses at most the quantity in (50). This proves (51). For simultaneous choices as a function of prescribed data one may instead use finite nets also in those data and nearest cells as in §20. There is no limiting net argument in the physical constants.

**PROVED, a stronger uniformity in the closed geometry.** With outer pins z and inner distant pins y unknown, the same rule can in fact work simultaneously for **all** \((z,y)\). Optimize on a net of the pairs. With arbitrary prior on these pairs the exterior beyond \(S_r\) may now depend on Y even given that side. But \(U\perp (z,C_j)\mid (Y,S_{r_j})\) by the same factorization. Hence
\[
 I(U;Y,z\mid S_{r_j})= I(U;C_j\mid S_{r_j})+I(U;Y,z\mid C_j)
\]
with z included in \(C_j\). The first term is zero for fixed z but need not be zero for varying coupled pins. To avoid assuming it vanishes one must control it. In particular a correlated exterior could itself encode y. The elementary proof above with \(C_j\) cannot be used directly for that extension.

**PROVED repair when z varies.** Supply just one more straight wall, \(S_D\), in common. Then the part of \(C_j\) between these two walls has its ordinary annular law given their tangential data, independently of everything else. The part outside D, including z, can be omitted in the telescoping calculation by defining \(C_j\) to be the *closed annulus from \(r_j\) to D only*. For the inner tube the end or source prior given that annulus is arbitrary, just as allowed. Thus (50)–(51) work with the two walls and the supremum over the pair of pins. Alternatively use the single wall and fix the ordinary distribution of the external field given the inner pins, as for a time-local tilt of an otherwise unmodified Wilson torus.

### 25. Clearing a cross-section at the cost of its two-dimensional edge

**PROVED conditionally.** I obtain a better exponent for (50). One can take
\[
                    0<\nu<1/2 .                                    \tag{53}
\]
The term \(e_n\) in (52) can be replaced by \(C\exp(-c n^{1-o(1)})\). This section proves the local comparison and §26 proves the information and prediction bounds. The reason the 2 enters is that the smallest boxes have to follow only the two-dimensional spatial edge of a section. In contrast with §5, a finite price for affinity alone would not suffice. Here one actual randomized replacement works on events with a rare excess of density. All constants below can depend on the fixed enclosing geometry.

Fix a spatial half-side \(R\in[A,D]\), tangential lateral pins throughout, an ordinary interval of length s as above and arbitrary prescribed spatial sections at its ends. Let O consist of the free spatial links of the **full** section halfway through it. Let V be a band, of spatial depth \(w\ge c_*/M\) inside the side, during that interval, \(M\ge 2\). It suffices to use links strictly between the two times. Fix \(c_*>0\), allow an upper bound on w, and use mesh small enough that \(a_0/M\) exceeds a fixed constant. The constant can be chosen just in terms of the fixed geometry and the exponents. Take \(0<\delta<1\). For a kernel generating a proposed O from V, independent of the end pins, write Q for its output law at fixed pins and P for the true law of O. Then, simultaneously for every choice of pins and \(0\le f\le 1\),
\[
          Qf\le e^{C_\delta M^{2+\delta}} P f + C e^{-c M^2}.       \tag{54}
\]
One may take the additive constant as small as any fixed positive number also for bounded M, by replacing M in the construction by a sufficiently large fixed minimum and using suitably fine meshes. A pair of disjoint intervals admits the same assertion by using the procedure below on both sections. This is **not** a bound conditional on the values of V.

#### 25.1. Local prices, including small physical cells

I use the one-step hypotheses in §9, at just one fixed reference period. Here is the parameter calculation to track the dependence on the distance to the side. In physical units a local patch of linear size l has \(c/M\le l\le c_1\), where \(c_1\) is fixed sufficiently small. The test cube and the full padded cube have radii comparable to l. Use comparisons of range h in links, a small fixed multiple of \(la_0\), and \(\Lambda=M^4\). Constants of proportionality can be very small, independent of M. For every small fixed \(\xi>0\) and large M the following bounds are simultaneous for these patches:
\[
  C_0\le M^\xi,\qquad \theta\ge M^{-\xi},\qquad
  \text{log price of the padding}\le M^\xi .                       \tag{55}
\]
For the first two, use the widths and the two maxima in §9. For clarity, failure to fit one further step in each family, the geometric decrease to the finer steps and \(l_i\le\log\log b_i\) give
\(h/a_m\le C b_m^{2001}\), \(h/a_{m'}\le C M^4 b_{m'}^{93}\). Substitution in \(b_i=b(h)+g_0\log(h/a_i)\) gives \(b_m,b_{m'}=O(1+\log M)\). The coarsened list lives in a cube of radius \(O(la_0)\), so even counting its entire four-volume costs \(C b_m(1+la_0/a_m)^4\le C(1+\log M)^{8005}\). Also \(l_m^{m'-m}\le C M^4 b_{m'}^{93}\). Choose the upper cap on h in physical units sufficiently small to make \(\log 1000/\log l_m\) as small as needed. The bound on \(1/\theta\) from (17) and the fine steps then gives (55), absorbing logarithms.

For the last estimate the fixed-size version of (1) alone would give a wrong power. Here are details of the local version of the §9.3 induction. Cap the radii at \(\varrho\asymp l a_0\) with the cap at least twice the required padding. For \(t\le\varrho\) use \(\lambda=M^{\xi/12}\varrho/t\). Then \(a_0/t\le CM\varrho/t\) and \(\log(2+a_0/t)\le C_\xi\log\lambda\). Prove \(K_t\le\lambda^6\) with this cap. In the short case \(\lfloor t/3\rfloor<2\lceil\lambda^{1/10}\rceil\), one layer costs \(C(1+\log a_0)\varrho^3\le C_\xi(1+\log\lambda)\lambda^{33/10}\) by the incident faces. In the other case take \(m_*=2\lceil\lambda^{1/10}\rceil\) windows, spacing \(h'\ge t/(8m_*)\), clearance \(t'=\lfloor t/3\rfloor\). For \(\Lambda'=\lambda^8\) count just the cube of radius \(O(\varrho)\), obtaining \(C_0\le C_\xi(\varrho/h')^4(1+\log\lambda)^{8005}\le\lambda^5\). The same spacing calculation gives \(1/\theta\le\lambda^{1/20}\). The cap on the log likelihood of the interlacing is \(m_* K_{h'}\le\lambda^8\) by induction. To recall the argument, the adjacent pair factors on a chain of concentric shells give the product of the adjacent cross ratios when exchanging the odd lists of two copies. Swapping the tails at one edge in the pinned law gives the reciprocal endpoint cross ratio in expectation. Jensen, averaging the edges, then changing to unpinned copies at entropy cost \(4K_{t'}+2K_{\rm end}\), give (18) by Cauchy. The tails of the log likelihood in its two bad directions are at most \(C\exp(C_0-\theta z)\) up to the cap, by the two unpinned list comparisons applied to events of opposite probability at most \(e^{-z}\). Integrating with \(4\cdot10^6/m_*\le\theta/2\) in (18) costs \(O(1+\lambda^5)\). Since \(4\cdot4^6<10^6-2\), the induction closes. At the required t comparable with \(\varrho\) this is \(O(M^{\xi/2})\). Integrating the cross ratio as in §3 gives the last bound in (55). These uses of (17)–(18) have the same hypotheses as their proofs above. The small cap and fixed reference period ensure the late-level and log-period requirements. No change to the record's RG kernels is needed.

#### 25.2. A covering that respects the edge

Use distances of link bases, and write \(d(x)=R-|x|_\infty\) in the three spatial coordinates. The following details give a bounded number J of colours **independent of M**. Reduce w if necessary to a fixed small multiple of \(1/M\). Take dyadic ranges \(d_k\le d<2d_k\) starting at \(d_0=w/2\), through the centre. For each range choose a maximal \(l_k\)-separated set of spatial bases there, \(l_k=\epsilon_0 d_k\), with a small fixed \(\epsilon_0\). Maximality in this finite set covers all its points to distance \(l_k\). Centre four-cubes at these points on the middle time. Disjoint spatial cubes of radius \(l_k/3\) at this level fit in a layer of volume \(O(d_k)\), so the total count is
\[
                   \sum_k C d_k/l_k^3\le C M^2.                     \tag{56}
\]
Take \(\epsilon_0\) so small that radius \(10 l_k\) stays strictly inside the spatial sides, inside the interval and within the bounds of §25.1. When two such enlarged cubes meet, the depths of their centres differ by at most \(10(l_k+l_{k'})\). Hence their scales are within a fixed factor. Packing bounds the degree of this intersection graph by a constant. Greedy colouring gives J colours, with no such intersections within a colour.

Start with the list O. In colour order, for every centre at this colour remove all current bases in radius \(2l_k\), allowing a new list near the unchanged bases within distance \(\epsilon_1 l_k\) of them, and only near the removed region. More precisely apply the local replacement of §3 to this part of the current list. Use test and padding radii \(5l_k,7l_k\) and \(h=\lfloor\epsilon_1 l_k a_0\rfloor\). Retained bases at distance at most \(2h\) in links from the removed bases form Z. Other retained bases in the test cube and the test boundary are the distant list. Include actual based directions as necessary, projecting tests onto the needed links. Links crossing the test boundary are exterior. The enlarged read for Z stays within \(h/5\) of Z. Thus the next list can consist of the unchanged data and just that enlargement. An empty removed list needs no operation. Rounding can be taken with the radius inequalities stated, by requiring \(l_0 a_0\) large enough and making \(\epsilon_1\) smaller to leave slack. Every added base is outside radius \(2l_k-2\epsilon_1l_k\).

Here is a check that **all** survivors are allowed in V. Trace any final base backwards by moving to a retained ancestor at each change. There are at most J movements, each of size at most \(2\epsilon_1 l_i\) at some level i with the moving point within \(3l_i\) of that centre. Thus \(d_i/2\le d(x)\le 3d_i\) at a movement, after decreasing \(\epsilon_0\). The relative changes of depth are at most \(4\epsilon_1\epsilon_0\) per move. Choose \(\epsilon_1\) so small that depths along a path differ by factors less than 2 and total movement is less than \(l_k/4\) for a final depth in range k. For instance with the factor 2, every \(l_i\le8 l_k\), so it suffices also to have \(16J\epsilon_1<1/4\). If the final depth is at least \(w/2\), a centre on the middle section is within \(l_k\) of its spatial projection. Its time distance is at most the total movement from O. Just after that centre's colour the base on the path would be within \(5l_k/4\) of the centre, which was excluded. The remaining slack from \(w/2\) to w ensures the endpoints and directions lie in the band. All extra locations are deterministic. Run the resulting kernels in reverse order of the list changes to generate O.

#### 25.3. Why the simultaneous proposals still work

It would be wrong to multiply local acceptance probabilities through successive colours. At later colours the earlier tests may be using substituted input. Instead compare **one colour at a time on arbitrary tests** with a sufficiently small additive error.

For a single colour first condition on the entire exterior of the disjoint padded cubes. In each such cube keep the test boundary. Let P be the original law of its test list with that boundary, Q the corresponding proposal law. By the identical conditional filling at this boundary, the same comparison permits all other unchanged data out to the padded exterior. In detail, in the reference model the proposal reads only inside the test cube, the test boundary is unchanged, and given that boundary the outside has the same law in both cases. The actual law for fixed padding pins reweights the reference law of the boundary by a density in \([e^{-M^\xi},e^{M^\xi}]\) by (55). This reweights both laws equally, including the additional conditional exterior given the boundary. Thus the output likelihood on the local list, boundary and intervening unchanged data is the reference likelihood on the test list and boundary. If there is singular mass, put the likelihood at infinity on its support. For \(0\le z\le M^4\) the event of log likelihood above z has reference true probability at most \(e^{-z}\), hence under the actual proposal its probability is at most
\[
                C\exp(2M^\xi-M^{-\xi}z)                             \tag{57}
\]
by the projected F.2 and (55). This is conditional on the **padded exterior**, not on any particular realization of the test boundary. In particular it holds for each of the prescribed end and lateral fields.

The local outcomes at this colour are independent given the padded exterior by factorization and private coins. Truncate each positive part of log likelihood at \(M^4\). Integration of (57) bounds its exponential moment at \(M^{-\xi}/2\) by \(C e^{2M^\xi}\). Sum the logs and use (56). Except for events of proposal probability at most
\[
   C M^2 e^{2M^\xi-M^{4-\xi}}+
       \exp(C M^{2+\xi}-\tfrac12 M^{-\xi}Z),                        \tag{58}
\]
the untruncated likelihood of the joint outcome is at most \(e^Z\). This gives the comparison \(Q f\le e^Z P f+\text{(58)}\) on any test of the old list, after forgetting the extra variables. The bound includes unchanged observations and integrates over the padded exterior. It applies just as well to the two disjoint intervals at once.

Number colours in list-removal order, \(i=1,\ldots,J\). If \(P_i\) is the true law of list i and \(K_i\) generates list \(i-1\) from it, the bound is for \(P_i K_i\) versus \(P_{i-1}\). Set \(Z_i=M^{2+3(J+1-i)\xi}\), \(3(J+1)\xi<\delta\). In bounding \(P_J K_J\cdots K_1 f\), the additive error at i is multiplied by at most \(\exp(\sum_{l>i} Z_l)\). The negative power in the exponent of its second term is \(2+(3(J+1-i)-1)\xi\), strictly larger than all subsequent powers and than \(2+\xi\). The first term absorbs these prices as well. This proves (54), increasing constants for the finite initial range. It is the tail of the **sum** within a colour that allows a two-dimensional cost. Bounding every component separately at the final required probability would spend an extra power of the count.

### 26. An exponential conditional estimate in a form that composes

**PROVED under §25.** Put \(X_i\) for the pair of complete free spatial sections at \(\pm is\), from \(i=1\) to n, in the tube of radius R. In the pair of intervals between \(X_i\) and \(X_{i+1}\), denote the two halfway sections by O and the two bands of §25 by \(V_i\). Choose each pair of bands independently with probability p. The report J consists of the choices and the chosen links. The sides S are fixed at any value. The target U and the far pins or source Y are as in §24. More generally any law on the two outer cuts is allowed if the filling between them is ordinary. Take
\[
    T=\exp(C_\delta M^{2+\delta}),\qquad
    k=\min\{(1-p)/(8T),\ p/20\}.
\]
Then for constants depending on the fixed free region at U,
\[
   \boxed{\qquad I(U;Y\mid J,S)\le C(1-k)^{n-1}.\qquad}            \tag{59}
\]
The same bound holds if Y is the entire \(X_n\). It holds for each S with arbitrary prior inside, including the actual posterior given S. Thus the conditional distribution of S itself is immaterial. In (52) use \(M\asymp L\), \(p=1/2\) and \(\delta>0\) with \((2+\delta)\nu<1\). The right hand side is at most \(C\exp[-c n\exp(-C(\log n)^{(2+\delta)\nu})]\). This proves (50)–(53). We do not have to use a thin-step comparison conditional on S. Every patch in (54) has unpinned padding **inside** S.

#### 26.1. The quantity passed on

For a bounded real function G of U, let C be any raw band lists already recorded at earlier intervals, nearer U, with S implicit. At entry to interval i, use the number
\[
   D_i(C)=E\, {\rm sd}( E[G\mid C,X_i]\mid C).
\]
Here the outer expectation averages the conditional standard deviation, without first squaring it. Write \(C'\) for the report with a new independent choice, including \(V_i\) on heads. I claim
\[
                         D_{i+1}(C')\le(1-k)D_i(C).                 \tag{60}
\]
The argument follows the unweighted idea of [2755 §33.1](drafts/push/2755.md#L307). I give the proof since the difference between a source square and a posterior square was important in §2.

Fix earlier choices and values C by disintegration. The finite products of Haar densities split at each pair of cuts. The section \(X_i\) screens G from the two new intervals and all later fields. The middle O screens it from \(X_{i+1}\) if the bands are not announced. These facts also hold with a joint exterior weight on both arms, since the pair of cuts separates the central time segment from its complement. Put \(F=E[G\mid C,X_i]\). If its conditional variance is zero, both outgoing forecasts are the same constant. Otherwise subtract its conditional mean and divide by its conditional standard deviation to obtain f. Denote conditional expectation given C by E for this calculation. Write
\[
  a(O)=E[f\mid O],\quad u_0=E(f-a)^2,\quad
  d=E\,{\rm sd}(f\mid V_i),\qquad q=E[f^2\mid V_i].
\]
The outgoing normalized deviation is at most \((1-p)\sqrt{1-u_0}+p d\) by the two separations and Jensen. This includes the change of posterior when the bands are present.

At fixed \(X_i,X_{i+1}\), run the proposal of §25 and accept the part of its law dominated by \(T P\). Explicitly take the minimum of the two densities against \(Q+TP\) and accept with its ratio to Q, using private randomness. Densities can be taken measurably in the pins, for instance by using the joint law including the pins and disintegrating its density against the sum. The mean rejection conditional on the cuts is at most \(\eta=1/256\), since (54) bounds the integral of the positive density difference. This statement holds also given C. The unrejected drawing rule for the proposed section \(O'\) reads only \(V_i\) and the fixed S. Let b denote rejection probability given the original field before the coins. Thus \(E b\le\eta\), and also \(E(b f^2)\le\eta\) since f uses just C and \(X_i\).

Take two independent original draws given \(V_i\), then a **common** proposed section. Apply the respective private acceptance tests. On joint acceptance bound the squared difference of the two values of f by twice the sum of their squared discrepancies to \(a(O')\). After averaging, this costs at most \(4T u_0\), by the accepted law with the cuts. On failure use twice the sum of the two squares and the union bound. Each crossed term uses \(E[b\mid V_i]q\) in expectation, since the other original is independent of the test and the common proposal given \(V_i\). Dividing the total by two yields
\[
  1-E(E[f\mid V_i]^2)
       \le 2T u_0+2E(b f^2)+2E(E[b\mid V_i]q).
\]
Here \(E(E[f\mid V_i]^2)\le1-d^2\). Also \(E(\sqrt q-1)^2=2(1-E\sqrt q)\le2(1-d)\), so \(q\le2+2(\sqrt q-1)^2\) bounds the last expectation without its factor two by \(2\eta+4(1-d)\). Hence
\[
                  2T u_0+10(1-d)\ge 1-6\eta\ge1/2 .
\]
The deficit of the outgoing deviation is at least \((1-p)u_0/2+p(1-d)\ge k\). Restore the normalization and average to prove (60). This proof uses no interchange of two conditional moments of b. In particular it does not claim the source-weighted estimate (128).

#### 26.2. Every field in U at once

Take \(\rho\) to be the fixed reference law of U used in §24. The free buffer gives a density \(g_v(X_1)=dP(U\mid X_1,S)/d\rho(v)\) between \(H^{-1}\) and H with \(H=e^C\), uniformly in v up to null sets. This follows from the reciprocal shell comparison on an inner cube unpinned even at \(X_1\). For each v run (60) with initial input \(g_v(X_1)\). The argument for functions of U applies verbatim since this input is on the first cut. At the output the forecasts given \(J,X_n\) and J are precisely the densities of U on these data evaluated at v, by the screening at \(X_1\). Their squared difference in expectation is bounded by \(H^2(1-k)^{n-1}\), since the last conditional standard deviation is at most H and the initial one is at most H. Integrate in v. For two normalized densities f and g with \(g\ge H^{-1}\), integration of \(\log t\le t-1\) gives
\[
                 D(f\Vert g)\le\int(f-g)^2/g\le H\int(f-g)^2 .
\]
This proves (59) with constant \(H^3\) for \(X_n\). Conditional on that pair, the earlier lists and U are screened from Y. Conditional Jensen, or the chain rule for \(I(U;X_n,Y\mid J,S)\), gives the result for Y. All the densities and integrals are on a finite lattice. Equivalently start with finite partitions of U, with the identical bounds for ratios to their reference masses.

**PROVED, doubling.** The quantity in (60) for each v is exactly the input for the next block with the same visible history. At fixed R and w and \(0<p<1\), m more trials multiply its upper bound by \(e^{-km}\). Even at eight times the number of tubes this is at most \(8e^{-km}\) for a summed budget. Fixed \(R,w\) give true exponential decay in physical depth for this observation scheme. The position average in (50) costs an additional \(C/L\) and does not have that rate. It has a different use, developed next.

### 27. Removing the sides for an electric flux

**PROVED on paper under the fixed-reference premises of §9.** Here is a separate conclusion for the ordinary unconditioned transfer. I change the two long directions together and allow the other two periods to be arbitrary above a fixed physical minimum. The coefficient will retain its dependence on their area.

Write x and t for the extensive directions, \(B_2,B_3\) for the periodic transverse lengths and \(A_\perp=B_2 B_3\). Denote the physical x period by L. All lengths are lattice multiples. On the spatial torus let c reverse the sign of every positive x link across one seam, i.e. with the same first coordinate, over the whole transverse torus. This operation commutes with the one-step Wilson transfer T. For \(u=t a_0\) a number of steps and \(K=T^u\), define
\[
      D(L,t)=\sup_{a,b}
        \left|{K(a,b)-K(a,cb)\over K(a,b)+K(a,cb)}\right| .
\]
The supremum is over all spatial pins, including very atypical ones. There are physical constants \(b_0,C,c_0>0\) such that for \(L,t\ge b_0\),
\[
  \boxed{\quad D(L,t)\le
         \exp[-c_0 L t\,e^{-C A_\perp}],\qquad
    E_{\rm odd}(L,B_2,B_3)\ge c_0 L e^{-C A_\perp}.\quad}           \tag{61}
\]
Here \(E_{\rm odd}\) is the lower edge of the **whole** transfer space odd under c, relative to the ordinary vacuum, in physical inverse-length units. The constants are uniform through lattice refinement. No charge self-energy or renormalization of a line operator enters the energy claim. The cost involves the transverse area, even when the x circumference is arbitrarily long. The numerical constants can be very poor.

The proof uses an unbiased comparison in a finite region and then integrates independent signs. The single-window affinity argument is related to [2755 §34.1](drafts/push/2755.md#L393). Here even the local comparison is **uniform in the side and end pins**. We need no good-event hypothesis on the joint exterior of many windows.

#### 27.1. A local insertion with arbitrary exterior

Take a square of side b in the xt plane times the two entire transverse circles. Choose b a fixed positive physical length, with an even link count by rounding. Pin all tangential links at the square boundary. Insert one sheet, multiplying the plaquette variable by \(-1\) in the exponent on every xt face above a specified central elementary xt face. This changes neither the integration measure nor any other face. Denote the two resulting conditional partition functions by \(Z_+, Z_-\), with common factors allowed. Then
\[
                    e^{-C A_\perp}\le Z_-/Z_+\le e^{C A_\perp}.     \tag{62}
\]

**First reduction.** Put the chosen x seam strictly in the middle and the chosen time step away from the ends. Flipping precisely those x links across this seam at times strictly above that step removes the insertion and replaces the top pin b' by \(cb'\). The sides are untouched. A spatial plaquette crossing the seam has two flipped edges, and an xt face has one just at the jump. Thus \(Z_+=K_0(a,b')\), \(Z_-=K_0(a,cb')\) for the ordinary prism kernel at its actual lateral pins. Also \(K_0(ca,cb')=K_0(a,b')\). Split the ordinary kernel on the spatial middle slice z into two factors \(l(a,z)r(z,b')\). It does not matter that the lateral pins can vary in time. Each factor is invariant on flipping both of its section arguments. The affinity of the laws of z with pins \((a,b')\) and \((ca,cb')\) is at most \(Z_-/Z_+\): pair \(l(a,z)\) with \(r(z,cb')\) and the two remaining factors with one another and apply Cauchy to the square roots. The two crossed integrals are equal. Replacing b' by \(cb'\) gives the reciprocal assertion. We need only a lower bound on that affinity.

**How to pay for the seam.** I give the needed local derivation, including why the near-wall observations left by the proof do not cost information. Choose a small fixed physical pitch h much smaller than b and the lower bound on either transverse period. In this paragraph h denotes a physical length, not the lattice width in §9. Consider an arbitrary link list A and a cell well inside the prism, with free margin \(20h\). For any fixed small \(v>0\), one can remove all bases in a four-cube of radius \(4h\) and add bases only within distance v of the retained list near that cube, for a multiplicative increase of at most a constant K in the affinity. Use \(v\ll h\). The two laws can be the two ordinary fillings with their different pins. The following verifies this statement without a conditional comparison on a touching wall.

Use consecutive radii starting at \(4h\) and increasing by \(32c_1/j^2\), \(j=1,2,\ldots\), with \(c_1\) so small that their sum of increments is less than \(h/2\) and \(c_1<v/10\). At trial j let \(d_j=\lfloor c_1 a_0/j^2\rfloor\). Until \(d_j<20\) simulate the part of the **original** list up to the current radius plus \(2d_j\) links. Use test and padding radii the current radius plus \(10d_j,14d_j\) links. Keep the retained list within \(2d_j\) of the simulated part as the common list and draw from the reference conditional law given its tower. The body of the test consists of the original list and the unchanged tangential test boundary. The read is within \(d_j/5\) of the common list and outside the current radius. Thus the report \(D_j\) consisting of the original list and its v-neighbourhood outside the current cube suffices. One can omit all extra links outside the possible read regions (take the union of the still-needed reads); keep these reports nested. In particular \(D_{j+1}\) uses only the padded exterior. This holds in four dimensions even for an already thickened list.

For precision, at \(\Lambda_j=L_0 j^{20}\) the spacing inequalities in §25.1 with \(a_0/d_j=O(j^2)\) give \(b_m=O(1+\log j)\), \(b_{m'}=O(1+\log\Lambda_j)\), \(C_0\le C j^{12}\) counting even the whole coarse reference torus, and \(1/\theta\le C\Lambda_j^{1/50}\) by decreasing \(c_1\). The §9.3 padding cost in logarithms is at most \(C j^{12}\). Cut the proposal density on the test list and its boundary relative to the reference true law at \(e^{\Lambda_j}\). The reference true mass above this cutoff is at most \(e^{-\Lambda_j}\), so F.2 charges proposal mass at most \(C\exp(Cj^{12}-c\Lambda_j^{49/50})\). Transfer the test with its actual unchanged boundary as in §25.3. Thus for large fixed \(L_0\) the accepted law of A costs at most \(T_j=\exp(2L_0 j^{20})\) times its true law, and the rejection probability given \(D_{j+1}\) is at most \(\eta_j=\exp(-c L_0^{49/50}j^{98/5})\) under either law. Only the latter bound needs the free padding.

Write B for affinity. Under the two laws the full unrejected proposals have a common kernel given \(D_j\). Restrict them to acceptance. On the enlarged list with \(D_j\) kept the loss of affinity is at most \(2\sqrt{\eta_j} B(D_{j+1})\). Indeed at fixed report the two acceptance densities relative to that kernel are in \([0,1]\) and the product of their square roots is at least their sum minus one. For the integrated deficit from either submass, bound the rejected fraction by its square root and apply Cauchy conditionally over \(D_{j+1}\). Dropping \(D_j\) increases the remaining affinity, which is at most \(T_j B(A)\) by the two dominations. Hence
\[
                B(D_j)\le T_j B(A)+2\sqrt{\eta_j}B(D_{j+1}).
\]
At the terminal radius use independent Haar for the missing links, with log price at most \(C(1+\log a_0)a_0^4\) by counting incident faces. Iteration costs a bounded total factor because the product up to j has a negative log term of order \(j^{103/5}\), larger than the \(j^{20}\) price, and at termination \(j\asymp\sqrt{a_0}\). Coarse exceptions have bounded face count. This proves the asserted K for any list. It also explains why one cannot simply start by multiplying costs under a posterior with the rim already pinned.

Cover a small fixed neighbourhood of the seam at the middle time by cells of side at most h and at least \(h/2\). Only \(C A_\perp\) cells are needed, since the x and t widths are fixed and the other two periods have positive lower bounds. Colour cells with intersecting \(20h\) neighbourhoods differently. Packing bounds the number q of colours by a fixed constant. Choose \(qv<h/10\). Process the colours as above. The change within a colour can move a surviving base by at most v by following it to its retained ancestor, since the affected regions are disjoint. A base in a scheduled cell after the last colour is impossible: just after that cell's colour its ancestor would have been inside the removed \(4h\) cube. Use slack for lattice rounding. All additions are still close to the original middle time. The final report has no base on the moved seam, even at the added times. The two laws on it are identical, by flipping the same seam at **all** times, including the pins, in the entire prism. Therefore its affinity is one. The starting affinity is at least \(K^{-C A_\perp}\). This proves (62). For a fixed finite range of coarser cutoffs one may instead directly bound the oscillation of the changed plaquettes by \(2\beta a_0^2 A_\perp\).

#### 27.2. Independent placements, with the modulus after the integrations

Pack N disjoint b-squares with a little slack into the xt cylinder, away from the time ends, so \(N\ge c L t\) for sufficiently large L,t. In square i insert a sheet with sign \(\sigma_i\in\{1,-1\}\) as above. Use the joint positive measure on fields and signs obtained by giving every assignment its Wilson Boltzmann weight with these insertions and counting each assignment once. This is an auxiliary sum of integrals. We will return to the ordinary kernel exactly.

For fixed time pins the partition function at an assignment is K for even parity and \(K(a,cb)\) for odd parity. To see this explicitly remove every sheet by flipping x links above its time at its own x coordinate, multiplying the transformations. The top pin receives the product of all the seam flips. On a spatial circle two different seams differ by a site gauge change constant on the arcs between them. Such a gauge change on the top section alone leaves the kernel unchanged by the Haar change of variables on the incoming time links. Thus just the parity remains. Equivalently one can join any two sheet locations by a path of neighbouring xt faces and change the signs of the common primal links along that path at every transverse position. A link between two such faces toggles precisely those faces, as the other incident plaquettes have an even number of sign changes.

Given the whole exterior of the open prisms, and integrating their interiors, the signs are independent by the disjoint face factorization. By (62) each conditional mean has absolute value at most
\[
            q_\perp={1-e^{-C A_\perp}\over1+e^{-C A_\perp}}<1.
\]
The signed-to-total ratio in the joint measure equals the expectation of \(\prod_i\sigma_i\), hence has absolute value at most \(q_\perp^N\). There are equally many sign assignments of each parity, so this ratio is **exactly** the fraction defining D at the original pins. Use \(1-q_\perp\ge e^{-C A_\perp}\). This proves the first half of (61) pointwise, with no remaining observation of a side field. The argument allows extreme pins without a bound comparing them to typical fields. It gives no corresponding estimate if the interiors are read before integrating.

For the energy statement use the two kernels \(K_\pm(a,b)=(K(a,b)\pm K(a,cb))/2\). The ordinary kernel is symmetric and c commutes with it by simultaneous change of variables at all times. Consequently \(K_+\) propagates the even subspace, \(K_-\) the odd one. We have \( |K_-|\le D K_+\) pointwise and \(K_+\ge0\). For any odd square-integrable function f,
\[
       |T^u f|\le D K_+|f|,\qquad
       \|T^u f\|_2\le D\lambda_0^u\|f\|_2
\]
with spatial product Haar norms. Here the positive symmetric kernel T has norm equal to its leading eigenvalue \(\lambda_0\): take absolute values in its Rayleigh quotient and use compactness of the continuous kernel as in §6. This proves the second half even with absolute eigenvalues in the energy definition. The same estimate holds in the stationary normalization by multiplying functions by the positive ground state, which is c-invariant by uniqueness (the integral kernel is strictly positive). No consequence about the even excited energies has been used.

**PROVED size step.** At the same spatial size, the identities \(K_\pm(t+t')=K_\pm(t)K_\pm(t')\) as kernels give
\[
             D(L,t+t')\le D(L,t)D(L,t').
\]
At doubled spatial length we may concatenate **placements**. Define \(d_m\) as the supremum, over all fixed tangential pins on an xt square of side \(2^m b\) times the given transverse torus, of the absolute normalized difference of its two insertion weights. Sheet position in its open interior is immaterial by the joining path above, which does not touch the pinned boundary. Divide into four equal squares, with one insertion location each. Conditional on the internal dividing walls the four relative signs are independent with means bounded by \(d_m\), and the total parity corresponds to the one insertion in the parent. Thus
\[
                  \boxed{d_0\le q_\perp,\qquad d_{m+1}\le d_m^4.} \tag{63}
\]
The supremum permits arbitrary correlations on the newly joined sides. Every output is a legal input. This contraction is initialized at fixed physical size, not by a smallness assumption on a measured observable. It also applies with a fixed magnetic background of face signs that can be removed separately in each such prism by link signs, since these only rename the arbitrary boundary data. I do not need or claim such removability for a nonzero period through the transverse torus.

### 28. What can be tested in the ordinary, untwisted, normalized law

**PROVED.** Let a rectangle in the xt plane be embedded without winding. In the plane choose \(N_i\) disjoint b-squares strictly inside the contour and \(N_o\) strictly outside, all with disjoint open interiors, at least one on each side. They have full transverse cross sections. Join their sheet locations by dual paths without going through any prescribed link of the outer boundary. The contour may be anywhere in the transverse torus. For its normalized fundamental Wilson trace W,
\[
       |E W|\le (q_\perp^{N_i}+q_\perp^{N_o}) E|W| .               \tag{64}
\]
The same statement holds for any integrable function of links outside the open prisms that transforms with the same sign under the joining paths. For example a multiplier constructed from adjoint data **outside** the prisms may be included, even if it depends on all that data. No conditional change of law to an ensemble with a prescribed net twist appears on the left. On a large enough ordinary periodic box one can take \(N_o\ge N_i\ge c\,\mathrm{area}_{xt}\) when both extents are at least a suitable fixed multiple of b. This is an area bound with coefficient \(c e^{-C A_\perp}\), at fixed transverse size. It holds also under arbitrary pins outside a free containing region allowing these placements and joining paths.

**Proof.** Use the auxiliary sign sum of §27 and condition on even parity. Every assignment then has the untwisted partition function: pair the minus signs and change the primal links crossed by the joining paths at every transverse point. Counting intersections modulo two, a path changes W just when its endpoint locations are on opposite sides of the rectangle. This is because a step of the path enters or leaves the rectangle exactly when it crosses one contour edge. The transformation of W is thus by \(\prod_{i\ \rm inside}\sigma_i\), and its absolute value is unchanged. In particular the ordinary expectation equals that of W times this product in the even ensemble. At fixed exterior let v and w be the two products of conditional sign means, inside and outside, computed **before** imposing parity. The conditional expectation of the inside product at even parity is
\[
                   {v+w\over1+vw}.
\]
Indeed its numerator and denominator before cancelling \(1/2\) follow by multiplying by \(1+\prod\sigma_i\). Its modulus is at most \((|v|+|w|)/(1+|vw|)\), by elementary multiplication also for opposite signs. Thus it is at most \(q_\perp^{N_i}+q_\perp^{N_o}\). The observable W is then fixed. Integrate, using the unchanged absolute moment. This proves (64) and the identical assertion for the stated class. Both sides of the contour are needed in this proof.

**PROVED, growing transverse sizes.** For example let \(L,t\asymp H\) and \(A_\perp\le C^{-1}\alpha\log H\) with \(0<\alpha<2\), where C is the constant from (62). Then the exponent in (61) is at least \(c H^{2-\alpha}\). Both transverse periods can tend to infinity. For \(0<\alpha<1\) the lower bound on the odd energy even diverges. Equations (61) and (64) concern the actual law, including integration over side data. They are not a uniform area law in the transverse thermodynamic limit. At isotropic size H the guaranteed exponent \(c H^2 e^{-CH^2}\) instead tends to zero.

### 29. Exact independent erasure for a restricted hole in the actual field

**PROVED under the same hypotheses.** A sign of the gauge field can be lost entirely through a slab with an independent mask, **without any sum of errors, for every decision problem on the exterior**. The hole in this statement removes a twofold ambiguity in a list of SU(2) links, meaning it *leaves* the two possible lifts indistinguishable. It does not erase their adjoint values. Use disjoint spatial annuli between two concentric cubical boundaries of fixed physical radii, with a third midway spatial surface. Include the inner core and the exterior in the lateral data. During a time window W let c act by changing the sign of every spatial link crossing the midway surface on every section of W, with time links unchanged. Take a further arm of length \(n b\) on each side of W. Choose b small enough to fit comparison cells with padding along that surface, and round in links. The original report consists of W, including its entire field, with the exterior lateral data and any common exterior reports. A hole gives the same report modulo c on W. An intact position can also read the two arm ends. In the slab version one may give the entire slab at an intact site, and at a hole the entire slab modulo the same flip extended through both arms. The proof needs only the smaller reports.

For a constant \(0<q<1\), fixed at physical size independently of the mesh, the following probability is allowed at **each** position:
\[
                p_n=1-{2q^n\over1+q^{2n}}.                         \tag{65}
\]
There is a single randomized rule recovering the law of the original report jointly with the remote data, for independent holes of these probabilities chosen independently of **all** links. The conclusion includes priors correlating different sites, different arms and all external sources. Recovery averages over the masks. It does not give a conditional sample agreeing with the actual unobserved orientation. In particular conditional Jensen gives the counterpart of (140) of 2755 for every convex score of any integrable scalar exterior reading.

**A uniform two-way ratio.** In the spatial annulus consider an interval of length b with arbitrary lateral and end fields. Write \(K(a,y)\) for its ordinary kernel. The simultaneous change at both ends is induced by multiplying sites on the inner part of the annulus by the central element, constant in time. Fixed tangential links are unchanged, so \(K(ca,cy)=K(a,y)\). Split on the middle section. The Cauchy argument of §27.1 bounds \(K(a,cy)/K(a,y)\) below by the affinity of the two middle laws for simultaneous end flips. Clear a neighbourhood of the midway surface on that middle section by the local procedure in §27.1. The number of cells is bounded at fixed physical radii and all the cells have free padding. The residual observations are unchanged under the simultaneous flip, so the affinity is bounded below by some \(d>0\), uniformly in **all** pins. This proves the reciprocal bound as well. Take \(q=(1-d)/(1+d)\), decreasing d if necessary. Decomposing the interval kernels into plus and minus parts as in §27, compositions multiply the sign bound even for time-dependent lateral fields. Thus for either arm
\[
       |K_n(a,y)-K_n(a,cy)|\le q^n(K_n(a,y)+K_n(a,cy)).             \tag{66}
\]
No assumption on the law of the lateral field was made. The replacement uses the full list-clearing argument under arbitrary pins, in place of a mean good-edge count.

**Actual mask law and exact kernel.** Give the orbit of W and condition also on all exterior data including the arm ends. The two lifts of W have the same internal Boltzmann weight. Their relative weights are therefore products of the two arm kernels, with a possible choice of which lift is called positive. The group action preserves Haar measure and is free. One can use lexicographic order on the finite link coordinates to choose a representative. By (66) the conditional mean m of the sign has modulus at most \(2q^n/(1+q^{2n})\) by the same two-factor calculation as in (64). In particular the conditional law of that sign **dominates \(p_n\) times a fair sign** at each orbit and all pins.

On a hole output a fair sign. At an intact site draw the sign with probability
\[
               {1\over2}\left(1+{m\over1-p_n}\right)
\]
of the positive lift. This is a genuine probability. The end and lateral data available there and the displayed orbit suffice to compute m by the ordinary arm integrals. Mixture over the independent mask gives exactly the conditional law at that orbit and those pins. Conditional on the common exterior and the orbits the sign laws factor over sites by plaquette factorization. Therefore private draws and independent masks give the correct product, and integration handles every joint exterior law. A smaller requested probability works by the same subtraction. The conditional law of the exterior given the actual masked report is whatever the true joint law dictates. No selected field or private flag is used to define the mask. For the convex comparison apply the old decision to the reconstruction, then average over its private randomization conditional on the new report; conditional expectations of the exterior reading through the reconstruction are projections of the new one.

**PROVED scope.** A closed line crossing the annulus once in the window and returning at a distant time through a supplied exterior can detect such a change. A spatial gauge-invariant function confined to one complete middle slice cannot, because that slice transformation alone is a site gauge transformation. This limitation is substantial for glueball observables. A c-invariant function of the entire central window is also untouched. The corresponding global seam version of (65) follows from (61) and changes an actual winding loop on a single spatial slice. All of these erasures are restricted. They do not prove independent deletion of *every* link in an open column.

### 30. Two tests against free light

#### 30.1. The insertion estimate

**PROVED.** In the real Gaussian Maxwell model on the prism of (62), change the sheet by adding a fixed nonzero real flux h to the indicated oriented curls in the Gaussian action. There is no pointwise bound (62), even on one finite mesh. Fix tangential boundary data such that the mean xt curl on every xt plaquette is z and other curls vanish. Take the boundary values of \(A_t(x)=zx\) in lattice coordinates with the remaining components zero. Expanding the quadratic action around this field, the cross term with a zero-boundary fluctuation is zero by summing the xt curl over the rectangle at each transverse point. Work modulo the zero modes. The fluctuation law is independent of z. With \(N_\perp\) transverse sites, the shifted-to-original ratio is exactly
\[
              C(h)\exp(-N_\perp h z)
\]
at unit stiffness, since the remaining term is a finite Gaussian exponential moment independent of z. In particular the supremum of the absolute normalized difference is one. This also works for the even insertion averaging the two shifts, by the unbounded hyperbolic cosine. Thus even one physical-size loss, uniform over the pins as in (63), fails for the additive field. The \(\mathbb Z_2\) multiplication of twists itself is special to the compact experiment. This comparison does not assert that a Maxwell string in two *compactified spatial directions* has zero energy per unit length, or that a compact critical spectator is excluded.

#### 30.2. The straight-side estimate, with one distant source working for all radii

**PROVED.** In the time-periodic version of §24, free real Maxwell with *zero* outer lateral data can carry nearly a full bit into U while **all** the side fields from A to D together carry almost none. This tests (50) for the random radius and with no open-end data. Here are construction details including the time closure.

Use an outer spatial cube \([0,2B]^3\) and a time circle of period P large enough to contain the ordinary interval and a nonempty open source box beyond it strictly inside spatial radius a. Reflect the spatial cube into periods \(4B\) in each spatial coordinate. On this four-torus let K consist of the complement of eight disjoint open spatial channels through the time circle, together with a small closed four-ball around time zero in each channel. The channels are reflected copies of one cube of half-side strictly between a and A about the spatial centre. The balls lie in the interiors of the corresponding U's. The channel minus its ball is connected and contains an open source box. Use local coordinates centred at the original ball. The desired scalar function equals \(p=(x_1^2-x_3^2)/2\) near the ball, the reflected polynomials with even signs in 1,2 and odd in 3 near the seven other balls, and zero near the rest of K.

I give the approximation argument for this particular disconnected complement. The inverse of the negative Laplacian on mean-zero smooth functions on a rectangular torus is defined by dividing nonzero Fourier coefficients by the squared frequency and setting the zero coefficient to zero. The kernel G solves \(-\Delta G=\delta_0-1/\mathrm{Vol}\). Indeed subtract a smooth cutoff of \(1/(2|S^3||x|^2)\) around the origin. Its negative Laplacian is a point mass plus a smooth function by the small-sphere flux calculation of §7.1. The remaining smooth mean-zero right side has a smooth Fourier solution by integration by parts to arbitrary order. Away from the pole G is real analytic: subtract a local quadratic for the constant Laplacian and use the harmonic ball formula. For clarity that formula on a ball of radius r centred at zero has kernel
\((r^2-|x|^2)/(|S^3|r|x-y|^4)\) against surface measure at y. It follows by Green's identity with the fundamental solution at x minus its image at \(r^2 x/|x|^2\) multiplied by \(r^2/|x|^2\), vanishing on the sphere, or by the limit for x zero. For small x the denominator has a convergent geometric expansion with derivatives, proving the needed local analyticity.

On K take jets through order two. Any continuous linear functional annihilating the jets of all constants and all potentials \(G*f\) with smooth sources supported in the eight source boxes and total integral zero gives, on applying it to \(G(\cdot-y)\), a function of y constant with the **same value** on all source boxes. This follows by differences of smooth unit-mass bumps tending to point evaluations. It is analytic on the complement of K by the local expansions just given, uniformly through the finitely many jet orders on compact sets. It is therefore that same constant in each channel minus its ball. Multiply the desired polynomials by cutoffs supported in the channels and constant one near their balls. Their negative Laplacian has integral zero and is supported in the complement of K. Integrating the functional against this source proves that it annihilates the desired jets. The linear separation argument given in §7.1 proves approximation to arbitrary tolerance. Average the approximant over the spatial reflections with the indicated signs. The source still has the required support and the constant term drops out.

Use commensurate geometry and lattice spacing h tending to zero. Sample the scalar source on spatial 12 face centres (offset in coordinates 1,2 by \(h/2\)). Reflection in 3 forces zero discrete mean. Invert the negative nearest-neighbour Laplacian with the \(h^{-2}\) scaling on the periodic grid. The resulting H has the indicated parities. Its differences through order two divided by the appropriate powers of h converge uniformly to the prescribed continuum approximant's derivatives at the sample locations. Indeed in the finite Fourier cube the positive eigenvalue is \(4h^{-2}\sum_j\sin^2(k_j h/2)\ge c|k|^2\) off the constant by the chord bound for sine. Difference multipliers through two orders divided by this eigenvalue are bounded uniformly since the smallest nonzero frequency is fixed. The sampled coefficients are sums over frequency aliases with phases of modulus one, by summing finite geometric series. The total absolute high-frequency tail tends to zero by the smooth Fourier coefficient bounds, and each fixed multiplier converges. This proves the assertion also for the staggered sampling. Commensurate choices suffice to refute a uniform estimate. Side radii may be rounded arbitrarily inside the band.

As in §21 form the displacement of positive links
\[
  B_1(z)=H(z)-H(z-he_2),\qquad B_2(z)=-H(z)+H(z-he_1),
           \qquad B_3=B_4=0 .
\]
The tangential shifts vanish at the true outer boundary by the parities. The backward divergence is zero by commutation, and \(d^*dB\) is supported only in the original source box on restriction to the original cube, allowing one link of slack. Indeed it is the negative unscaled Laplacian of B, by expanding the face sums. Every face incident to a free link is still present. Thus the tilt by the linear functional \(\langle dB,dA\rangle\) is a function of just the permitted Y. It annihilates gradients. For the zero lateral boundary the null directions are exactly gradients of functions constant on that boundary. Integrate a closed cochain along paths, using elementary faces to interchange steps; its possible remaining time period vanishes on the side and is the same on every parallel line. One can fix a gauge by a forest from the fixed boundary through the whole annulus containing all the reported walls, then extend into the bulk. In the source box one can first use a separate internal tree leaving its root unfixed until the extension. Equivalently use relative path data on the sides and loop data at the source. The action is positive definite on the quotient. These choices use no source data to make the annulus report. They can also be implemented with raw representatives by adding independent gauge variables and give the same inference for the invariant likelihood.

For jet tolerance \(\epsilon\) the displacement on a neighbourhood of all these walls is bounded by \(C h\epsilon\), its curls by \(C h^2\epsilon\) for sufficiently small h. Multiplying by a fixed smooth cutoff supported in that region and equal to one on the walls and outward to the fixed boundary gives a matching displacement of total curl norm at most \(C\epsilon\). It matches also on the determining forest. In the central ball the 12 curl divided by \(h^2\) is within \(2\epsilon+o(1)\) of \(-1\). An even simpler witness than the single-time witness in §7 is the absolute value of \(h^2\sum_z w(z)(dA)_{12}(z)\) with a nonnegative smooth weight in this four-ball of positive integral. Before taking the absolute value its mean shift is bounded away from zero and its variance bounded uniformly: the squared coefficient sum is bounded and the curls form a standard Gaussian on their linear range. Use as alternative laws the original Gaussian and the equal mixture shifted by \(\pm vB\), with prior one half on each law. Their likelihood depends only on Y, by the preceding support computation. Thus the conditional law of U given Y and the sides does not depend on the label. The combined side laws have variation distance tending to zero by Gaussian translation of norm at most \(Cv\epsilon\) (complete the square for affinity, then use Cauchy). The absolute central test distinguishes with error tending to zero by its variance bound. Take \(v\to\infty\), \(\epsilon\le v^{-2}\), then fine enough meshes for each v. For a fair bit the expected distance of its posterior from \(1/2\) is half the variation distance of its two report laws. The optimal binary error is the expected smaller posterior probability. Continuity of binary entropy on the unit interval therefore gives information tending to zero on the union of walls and to \(\log 2\) in U. Apply the chain rule with the binary label and conditional independence given Y to lower bound \(I(U;Y\mid S_r)\) by this information difference. This works for all radii simultaneously. The construction permits very large displacements. It tests the uniformity in the far law, not typical unforced light.

### 31. One deterministic straight wall for every available separation

**PROVED under §9.** There is a useful improvement to the averaging in (50). Work in **one ordinary periodic Wilson law**. Fix U as before and a centre. Let R be at least a fixed physical constant and use embedded straight cubical tubes of half-sides \(r\in[R,2R]\), with slack for a free buffer at U. They go all the way around the time circle. Let \(S_r\) be their tangential boundary alone. Let \(Y_n\) be **the entire field at every spatial position outside the time interval** between the two cuts at \(\pm ns\), including the spatial cut links. Use any fixed physical pitch s sufficiently large for U and the local cells. The two cuts must fit before going round the circle. Take
\[
                  0<\alpha<1/3,\qquad \alpha<\nu<1/2 .
\]
At this cutoff and period there is a deterministic choice of r such that **simultaneously for every sufficiently large n with \(R\le(\log n)^\alpha\)**,
\[
     \boxed{\quad I(U;Y_n\mid S_r)\le
                         C (\log n)^{-\nu}.\quad}                    \tag{67}
\]
In fact outside a fraction at most \(\eta\) of the radii, the bound holds with \(C/\eta\), \(0<\eta<1\). The mesh threshold is fixed, not dependent on n. In a translation-invariant law the same numerical radius works at every translate of U. The whole statement concerns the ordinary posterior. The radius does not depend on the realized field, the source at the remote times, a rarity cutoff on that source or the separation subsequently chosen. The law and therefore the radius can change on changing the box or mesh. In particular this does not assert a single good radius for arbitrary imposed lateral fields.

#### 31.1. The price for a larger tube and the last lattice layer

Here and in §32 the following version of §25 holds. Set
\[
         P=2+r^3+(r/w)^2,
\]
where \(0<w\le c_2\) is the depth of the permissible observed band. For \(a_0 w\ge c_3\) with \(c_3\) sufficiently large, (54) holds with price \(T=\exp(C_\epsilon P^{1+\epsilon})\) and additive error at most \(1/256\), for any fixed \(0<\epsilon<1/2\). Only a **fixed** reference period is needed even as r grows. The rule on the band can use all links at depths less than w, with both endpoints there. At the cutoff there is a second version with **no band at all**,
\[
                 P_{\rm lat}=2+r^3+(r a_0)^2 .                     \tag{68}
\]

**Proof.** Stop increasing the size of the cells in §25.2 once their depth is a fixed small physical length d. Above this depth use one net of fixed scale \(\epsilon_0 d\) for the remaining bulk. Its count is \(O(1+r^3)\). Up to d the volume of a spatial depth layer is \(O(r^2 d_k)\), so the count there is \(O((r/w)^2)\). The packing and ancestry proofs are unchanged with depth capped at d, since the capped depth is 1-Lipschitz. The time movement is bounded by a fixed small fraction of d. In (55)–(58) use \(M=\sqrt P\) increased by a fixed minimum if needed. All local scales l satisfy \(c/M\le l\le c_1\), and the rounding needs only \(a_0l\) sufficiently large, supplied by the lower bound on \(a_0 w\) and a fixed mesh threshold. In particular the volume of any **one** reference cube stays bounded. The lower limit on M in the tail estimates can equivalently be implemented by increasing the constant in \(T\). The proof of (58) uses at most \(CM^2\) terms and its final price with \(\delta=2\epsilon\) is the asserted one.

For (68) first do this at \(w=c_3/a_0\). Its residual links are at that depth and, by the ancestry estimate, at time distance \(O(w)\) from the section. This last fact uses the actual ancestry: each nontrivial movement on a surviving path has scale at most a constant times the final capped depth. For bases of zero depth one can use \(\max(w/2,\min(d,d(x)))\) instead, which is also 1-Lipschitz. There are \(O((1+r a_0)^2)\) such free links by counting the two thin coordinates in lattice units. Include a final operation filling them by independent Haar, with no input. It costs at most \(\exp[C(1+\log a_0)(1+r a_0)^2]\) against the true remaining marginal, by conditioning on every other link and counting six incident plaquettes per link. This is an **outermost** multiplier on the additive errors of §25.3. To make (58) absorb it, use a fixed sufficiently small \(\xi>0\) there, \(M=\sqrt{P_{\rm lat}}\). The smallest negative exponent in the second error after comparison is \(2+2\xi\), whereas the Haar log price is \(O(M^2(1+\log M))\). This proves the assertion after increasing constants. For bounded \(P_{\rm lat}\) direct Haar on the entire section has bounded cost. Shared fixed links are always copied. An identical count works with two arms.

#### 31.2. The simultaneous choice

For the given law let \(C_r\) denote the field on and outside the tube, tangential links included. Write
\[
                 F(r)=I(U;C_r)=I(U;S_r).
\]
The last equality is an exact consequence of plaquette factorization on the closed tube. The same factorization gives \(I(U;Y_n\mid S_r)=I(U;Y_n\mid C_r)\): remove the exterior part of \(Y_n\) first, since even the **joint** interior is screened from all exterior fields. The function F is nonincreasing and bounded between zero and a constant independent of period and mesh, by the fixed free annulus at U. These assertions hold down to \(R/2\), taking the fixed lower limit on R large enough. F is one and the same function for all time separations on this law.

Let \(w_n=R/(\log n)^\nu\), which is eventually small. Use (59) with \(p=1/2\). If \(a_0 w_n\ge c_3\), supply the trial bands for the proof, contained in the closed exterior at \(r-h_n\) with \(h_n=\lceil a_0w_n\rceil/a_0\), increasing the rounding by one link if needed. They cost at most \(F(r-h_n)-F(r)\) by the chain rule as in (52). If \(a_0 w_n<c_3\), instead use (68) with **no** V. Now \(r a_0\le 2c_3(\log n)^\nu\). In either case the relevant P is at most
\[
          C(1+(\log n)^{3\alpha}+(\log n)^{2\nu}).
\]
Choose \(\epsilon\) so small that \(\max(3\alpha,2\nu)(1+\epsilon)<1\). Thus \(k\ge c\exp[-o(\log n)]\) uniformly on the class, and the second error below can be bounded by \(C\exp(-c\sqrt n)\). We have proved for each permitted radius
\[
        I(U;Y_n\mid S_r)
           \le F(r-h_n)-F(r)+C e^{-c\sqrt n},                      \tag{69}
\]
taking \(h_n=0\) on the no-band branch. There is no loss of uniformity at the crossover.

Here is the simultaneous bound on the increments. Work in integer radial indices on \([R/2,2R]\) with rounding. Give a unit edge \(j-1,j\) the mass \(F((j-1)/a_0)-F(j/a_0)\), so the total mass is at most C. Call an endpoint in \([R,2R]\) bad if some interval of m edges ending there has mass greater than \(Km/(R a_0)\). Select the rightmost bad endpoint and one witnessing interval, discard endpoints of the edges in that interval, and continue to the left. The selected edge sets are disjoint, including when two intervals share a vertex. The number of bad endpoints is at most the sum of their lengths, at most \(C R a_0/K\). Thus, increasing the constant for rounding, outside an \(\eta\) fraction every backward interval has mass at most \(C m/(\eta R a_0)\). Apply this at every positive \(h_n\le 2w_n\). This proves (67) with its simultaneous and translation assertions.

**PROVED, ordinary remote predictions.** At each such radius one and the same sampler, the actual conditional law of U given \(S_r\), simulates U jointly with \(S_r,Y_n\) to divergence at most the right side of (67). This is the definition of conditional information. In particular for every \(|G|\le1\) on \(Y_n\),
\[
     E|E(G\mid S_r,U)-E(G\mid S_r)|^2
       \le 2 I(U;Y_n\mid S_r).
\]
Condition on \(S_r,U\) and compare the two posterior laws of \(Y_n\) by binary grouping and the second-derivative bound of §17.3. This is a bound on the additional ability of the entire central box to predict the whole distant field after reading **one** straight wall. It pays for the difference left in §22 in this ensemble. In particular no random strip of links near that wall is supplied. It does not address the ability of the straight wall itself to predict the remote field.

### 32. What (68) gives at a prescribed flat wall, including independent full holes

**PROVED, with a cutoff price.** Let \(K(x,y)\) be the transfer across a time interval of fixed physical length s within a spatial cube of half-side r and arbitrary **fixed** tangential side field. For \(P_{\rm lat}\) in (68), and \(0<\epsilon<1/2\),
\[
 \sup_{x,x',y,y'}\log
       {K(x,y)K(x',y')\over K(x,y')K(x',y)}
              \le C_\epsilon P_{\rm lat}^{1+\epsilon}.              \tag{70}
\]
The geometric requirements are fixed positive spatial and time minima. One may decrease the physical pitch of the comparison cells to fit shorter fixed lengths. As in §31 the reference torus is fixed. This improves the raw three-dimensional face count at fixed physical size. It is not a uniform-in-cutoff bound at fixed pins.

**Proof.** At fixed sides the no-input proposal on the middle slice has exactly the same law Q for all the time pins. By (68) for each pin pair it has a submeasure of mass at least \(1-1/256\) dominated by T times the actual middle law. The two submeasures for any two pin pairs have a common part of mass at least \(1-2/256\), by taking the smaller density against Q. Thus the middle laws have affinity at least \((1-2/256)/T\). Write \(K(x,y)=\int l_x r_y\) on this slice. Cauchy on the crossed factors bounds this affinity above by the square root of the reciprocal cross ratio. This proves (70), with no common-configuration event asserted. A longer interval obeys the same bound by positive composition: multiply the four-entry inequality by the joining kernels for the two extra variables and integrate.

In particular, in a slab with disjoint prescribed columns of these widths and with fixed physical clearance on either side of the middle, even independent deletion of **all** the links of each open column has an exact comparison at density
\[
                 p=\exp[-C'_\epsilon P_{\rm lat}^{1+\epsilon}].    \tag{71}
\]
Retain the tangential lateral faces, or take the columns slightly larger to keep those faces outside the erased region. Conditional on all the exterior including the two time ends of each column the middle law in a column has density proportional to \(K_1(x,z) K_2(z,y)\). Compare it to the corresponding law with a fixed reference pair of ends and the **same actual sides**. For two middle values \(z,z'\), (70) on each half bounds the ratio of the two unnormalized likelihood ratios by \(e^{2C_\epsilon P_{\rm lat}^{1+\epsilon}}\). Integrating to normalize gives domination of p times the reference law by the true law. On an independent hole simulate the middle from the reference, using just the available sides. On an intact choice the ends are known, so use the positive remainder divided by \(1-p\). Conditional averaging over masks reconstructs the full ordinary middle law, jointly with **all exterior data**, by conditional independence of interiors. As in §29, this gives all exterior decision comparisons without a per-site error. At fixed physical r the log cost is \(O_\delta(a_0^{2+\delta})\) for every \(\delta>0\), instead of the direct \(O(a_0^3\log a_0)\). Equation (71) still tends to zero in the limit relevant to the question.

### 33. An actual Wilson obstruction at a transverse join

**PROVED under the same physical hypotheses and for even lattice periods.** There is an important order-of-integration obstruction to using (63) when joining in a *transverse* direction. Even with the physical sizes all fixed, the loss in (61) can be entirely absent if a very thin strip of **adjoint** links is kept inside the arm. The bit here is random under the ordinary periodic **untwisted** Wilson law. It is not a choice of action by the observer. The decoder is adapted from [2703 §§28.1 and 31.1](drafts/push/2703.md#L280). I include its proof and the normalization for this experiment.

Take the spatial periods \(L,B_2,B_3\) of (61), and a time circle with two complementary arms of lengths \(t,t'\), both above the fixed minimum. Give both observers the lower spatial section a and the upper spatial section **modulo** c. Denote this common information by E. For definiteness pick the upper representative b on which the trace around a designated x circle is positive. At zero break ties by a fixed ordering. The zero set has measure zero, since one link is absolutely continuous in SU(2) conditional on the others and a Haar quaternion has zero real part with probability zero. Write \(\sigma=+1\) when b is the actual upper configuration, and \(-1\) otherwise. Thus \(\sigma\) itself is a gauge-invariant winding sign.

At **every** such E, up to null sets, the chances of the two lifts are proportional to \(K_t(a,b)K_{t'}(b,a)\) and \(K_t(a,cb)K_{t'}(cb,a)\). This follows by integrating both open arms and using Haar invariance on the two lifts. Consequently
\[
    |E(\sigma\mid E)|\le m_*={2d\over1+d^2}<1,
      \qquad d=\exp[-c_0 L\min(t,t') e^{-CA_\perp}].                \tag{72}
\]
Here and below \(E(\cdot\mid E)\) means ordinary expectation given the specified common information. At fixed physical period data the lower bound \(v_*=1-m_*^2\) on its conditional variance is **strictly positive uniformly under refinement**. In sufficiently long arms the bit is almost fair.

In one arm read **just** the adjoints on the x circle times the full arm times two transverse paths of \(k_2,k_3\) vertices each. Their positions are prescribed independently of the field. Put \(k=k_2k_3\), and let \(P\le 6k (L a_0)(t a_0+1)\) be an upper bound on the number of internal faces, using the right side itself for P if desired. From E and this report there is an estimator s of the sign such that
\[
               \Pr(s\ne\sigma)\le 2P e^{-\beta k/384}=:e .         \tag{73}
\]
At fixed physical geometry take k a sufficiently large **fixed integer**. Since \(\beta\ge(\bar b+g_0\log a_0)/2\) on the selected sequence, e can be made smaller than any prescribed inverse power of \(a_0\) by choosing k once for that power. Both transverse widths can tend to zero in physical units. One can for instance keep **one single transverse lattice plane**, taking \(k_2=1\) and \(k_3=k\). No lower bound on a measured running coupling is used.

**Face estimate.** For a specified set D of four-cells call each marked if some face of its closure has normalized real trace less than \(1/2\). At large bare coupling the probability all are marked is at most \(e^{-\beta |D|/16}\). To prove this maximize that probability times \(e^{\beta |D|/16}\) over D. Cut on any two opposite site planes. Given their links the two sides have independent fillings, identified under reflection. The event in each closed half depends on just that half. Cauchy on the common data bounds the square by the product for the two reflected copies of the halves; the two new counts sum to twice the old count. Thus both reflections of a maximizer maximize. If the maximum exceeds one start from a required cell. In one direction keep a half beginning at the end of a consecutive required run and reflecting the run, doubling it until at least a half-period is filled; then reflect a filled half. At each subsequent direction use a run of these filled rows, retaining all preceding filled extents. This gives a maximizer requiring every cell. If there are V four-cells, at least \(V/4\) faces are then defective since a face belongs to four cells. Its contribution before the multiplying factor is at most \(\exp(6\beta V-\beta V/8)/Z\). The restriction of all \(4V\) links to quaternion chord distance \(\beta^{-1/2}\) of the identity gives
\[
          Z\ge e^{6\beta V-48 V}(c\beta^{-3/2})^{4V}.
\]
Indeed chord distances add under products, normalized trace deficit is half the chord squared, and the unit three-sphere has volume at least \(c r^3\) in such a small ball by its local graph over the tangent three-ball. These bounds contradict a maximum above one for large \(\beta\). Assigning each specified negative face to its positive base cell costs at most six faces per cell. Thus the probability all j specified faces are negative is at most \(e^{-\beta j/96}\). This proof needed no twisted partition comparison.

**Decoder.** On the indicated subcomplex take any lifts of the adjoint links, using exactly a and b on the two ends. Let v indicate the negative plaquette traces in these lifts and n those in the actual field. Use arithmetic modulo two. The lifts differ by a link sign list l, so \(v+n=dl\), the sum of l around each face. In particular \(dv=dn\) by edge cancellation on cubes. On the end faces v and n agree, because even a global seam changes two links around a crossed spatial face. Among face lists m with \(dm=dv\) and \(m=v\) on the end faces, choose one of minimum count using fixed tie breaking. Evaluate \(m+v\) on the strip of xt faces at one transverse position. Predict the negative lift for odd parity. For \(n+v\) that evaluation equals the true sign bit: the interior edges cancel, the lower lift is exact and the upper loop has just the possible seam. The decision is independent of internal lift choices: they add an edge coboundary zero on the end links to v, which changes neither the minimization data nor the strip sum.

On an error, \(m+n\) has odd evaluation. Split its support into connected components using adjacency through three-cubes of the subcomplex. Every component separately has even count around every cube, since contributing faces on one cube are adjacent. Each is zero on the end faces. Evaluation on the xt strips is constant across the k transverse positions by summing the intervening cube relations, with end faces zero. Thus some component of size \(j\ge k\) has odd evaluation everywhere. It can be toggled in m while preserving both constraints. Minimality forces at least half its faces into n. A face has at most 20 neighbours, so at most \(P20^{2j}\) connected sets of size j occur by a traversal of a spanning tree. At most \(2^j\) choices witness the negative subset. The face estimate and a geometric sum over \(j\ge k\) give (73) after increasing the bare threshold. This derivation is on the ordinary law, **averaged** over E.

**PROVED counterexample to transverse loss with the join data retained.** Take two disjoint such strips, at arbitrarily separated transverse positions. Write their binary outputs as \(s_1,s_2\). Even one gives
\[
  E\,\mathrm{Var}(\sigma\mid E,\text{strip})\le 4 e,\qquad
       E\,\mathrm{Var}(\sigma\mid E)\ge v_* .                      \tag{74}
\]
For the first inequality compare to the estimator. Also, writing \(P_E f=f-E(f\mid E)\),
\[
     \|P_E s_i-P_E\sigma\|_2\le2\sqrt e,\qquad
     {\langle P_Es_1,P_Es_2\rangle\over
        \|P_Es_1\|_2\|P_Es_2\|_2}\ \longrightarrow\ 1 .
\]
This follows from orthogonal projection and the positive lower norm in (74). Thus a uniform contraction strictly below one between such transverse observations **after removal of the common prediction** is false on Wilson. Equivalently, the modulus of the sign posterior, bounded by \(m_*<1\) before the read, has expectation at least \(1-2e\) afterwards. Indeed the optimal binary error is half of one minus that expectation. Even permitting an arbitrary small fixed physical spacing of the two transverse joins does not give a loss. The same construction works along growing sizes by refining far enough at each size that \(e/v_*\to0\). This is a successive choice of cutoffs, not an assertion uniform in correlated volume and mesh limits.

This explains one difficulty of transferring (63) to doubled transverse periods. It is not permissible to keep the crossing adjoints in a conditional sign estimate with the same strict bias bound and only then integrate the common field. This counterexample concerns two long, linked reports with common end data. It is **not** long-range order of ordinary bounded local neutral operators. The conclusion is also consistent with §29: reconstruction on an independent hole there used only the smaller window orbit and the lateral data, and did not promise to keep the correlations with unused adjoints of the intervening arms.

#### 33.1. Failure for exactly the square in (63) with a transverse cut retained

**PROVED.** Choose \(L=t=t'=2^m b\), with even link counts. Give the observers in addition all tangential links at one fixed x plane around the time circle, away from the chosen seam. Call the augmented common report \(E'\). Opening the spatial circle at that plane produces in each arm exactly a square prism as in (63), with the same fixed lateral data on the two vertical faces. The duplicated plane face weights are constants and do not change any ratio. The two top lifts agree on the plane. Thus (72) holds also given \(E'\), with \(d=q_\perp^{4^m}\) by (63). This conditioning costs no probability factor in (73), since that estimate is averaged on the original field.

For each resulting pinned prism define \(Q_0,Q_1\) to be the **probability** laws of the first arm's internal strip adjoints in the ordinary and the one-sheet integral, respectively, using the same representative top pin b in both. Here b as a pin is distinguished from the physical pitch by its argument. Flipping the x seam above the inserted elementary face takes the second integral to the ordinary integral with top cb, preserving every reported adjoint. Hence these are exactly the two observation laws conditional on \(E'\) and the two actual orientations. The other arm only changes the two prior weights. Those weights are each at least \((1-m_*)/2\). The conditional optimal error is the integral of the smaller weighted density, so
\[
       E_{E'}[1-\|Q_0-Q_1\|_{\rm TV}]
                        \le {2e\over 1-m_*}.                         \tag{75}
\]
In particular, write \(Z_0,Z_1\) for the two positive unnormalized weights of this square. When the absolute value is taken **with the strip retained**, the relevant normalized difference is
\[
    D_{\rm keep}={\int |Z_0\,dQ_0-Z_1\,dQ_1|\over Z_0+Z_1}.
\]
One minus this number is at most \(2(1-\|Q_0-Q_1\|_{\rm TV})\), by comparing the two minima after dividing by the sum. Thus its mean tends to one, while \(|Z_0-Z_1|/(Z_0+Z_1)\le q_\perp^{4^m}\) for **every** pin. This disproves the version of the very same square step requiring even one such observed transverse join before the modulus. A full transverse dividing plane contains the strip with \(k_2=1\), so the conclusion holds for that plane as well. It leaves open an estimate exploiting cancellation *during* integration of the join.

#### 33.2. Independent holes in the transverse observation, with a strict loss at every doubling

**PROVED.** This gives an independent-mask experiment with the **opposite** conclusion to preservation of the prediction. Use the ordinary torus and the common data \(E'\) of §33.1. Take \(N=4^m\) squares of physical side b tiling each arm, matching the tilings in the two arms. The period convention is \(L=t=t'=2^m b\). The bit to be predicted is \(\sigma\), or, equivalently, its product with the sign of an x loop on the known lower section. The latter is invariant under the simultaneous spatial centre change at all times. The individual winding operator between the two times still carries electric flux.

The old additional report is one of the thin adjoint strips of (73) in the first arm. At each pair of squares make a public Bernoulli hole with probability p, independently over positions and independently of the whole field. At a hole **no free interior links** of either square times the transverse torus are supplied. Elsewhere one may supply **every adjoint link on the entire four-torus**, including all the dividing walls. The data in \(E'\) are unchanged. Alternatively use only adjoint links on a transverse joining plane, deleting just its intersections with the same open prisms. Denote either new observation including the mask by D. Then with \(q=q_\perp,\ r=2q/(1+q^2)<1\),
\[
 \boxed{\begin{split}
 \|E[\sigma\mid E',\text{old strip}]\|_2^2&\ge 1-4e,\\
 |E[\sigma\mid D]|&\le r^h\quad\text{for a mask with h holes},\\
 \|E[\sigma\mid D]\|_2^2 &\le (1-p+p r^2)^{4^m}.
 \end{split}}                                                      \tag{76}
\]
The coefficient p is arbitrary in \((0,1]\), independent of the cutoff. The upper bound takes its **fourth power** on doubling the x and time lengths at the same transverse periods. It is initialized by a strict loss at one physical square. For fixed m, positive p and sufficiently fine mesh the new prediction is strictly weaker than the old one, although all the extra adjoints outside the holes were allowed. For growing m one can take the thin strip of fixed k at each size and refine sufficiently far there. The squared norm on the old strip then tends to one while the new bound tends to zero. Under the ordinary law \(\sigma\) itself has mean zero by simultaneously changing the spatial seam at all times. Thus (76) concerns the actual unweighted forecast of a bit of variance one, with changes of its posterior included.

**Proof.** The first line is (73) by the squared-error variational property. Fix the mask. In either arm, at its fixed tangential pins, multiply the integrand by **any nonnegative bounded function of the adjoints outside the holes**. This test is invariant under all link sign changes. Repeat the auxiliary sign sum of §27.2 at the h holes only. Every sign assignment still gives exactly the ordinary or the upper-flipped integral *with this same test*, by the transformations along the xt grid. Conditional on the exterior of the h holes the test is fixed. Thus the absolute difference of the two tested integrals is bounded by \(q^h\) times their sum. This holds also at \(h=0\). Since it holds for every test, the two marginal measures \(\mu_+,\mu_-\) on the adjoint readings, **before normalizing either one**, satisfy
\[
              |d\mu_+-d\mu_-|\le q^h(d\mu_++d\mu_-).
\]
Indeed take densities with respect to their sum and test the two violation sets. This step would fail if we conditioned on adjoints *inside* one of these holes. It does not use any independence of the observations on different squares.

Given \(E'\), the actual two sign weights on the joint observations are the products of the two arm measures for the corresponding sign, divided by one common normalizer. If their separate signed ratios are v and w, the posterior mean is \((v+w)/(1+vw)\). Its absolute value is at most \(2q^h/(1+q^{2h})\), by (64)'s algebra and monotonicity on \([0,1]\). For \(0<q<1\),
\[
            \left({q+q^{-1}\over2}\right)^h
                       \le {q^h+q^{-h}\over2}
\]
by convexity for integers \(h\ge1\), also with equality for \(h=0\). Take reciprocals. A smaller report satisfies the same pointwise bound by conditional Jensen because it keeps the mask. Integrating the square over independent choices proves (76).

If every square of **each arm separately** must use an independent coin, take \(h_1,h_2\) the two counts. The same proof gives \(q^{h_1}+q^{h_2}\) pointwise, hence \(4(1-p+p q^2)^N\) for the prediction square. One can also use the paired proof on the subcollection erased in both arms, giving \((1-p^2+p^2r^2)^N\) without a prefactor. Finally, a single joining plane with a thin or thick adjoint neighbourhood can be the original observer too. It includes the decoder when complete, and the upper bound after the specified deletions holds by inclusion. This shows why a transverse cut preserving all the conditioning data and one punctured at independent positions do not obey the same estimate.

**Scope of the counterexample.** The holes in (76) cut an xt report of adjoints. They are full across the transverse directions on which observations are allowed. The common data include an upper orbit, and at the intact positions *extra* fundamental lifts through the arms are not supplied. It is not a counterexample to the proposed independent version of (140) on two conventional thin time walls. It is a proved step for this observer, and a counterexample to any universal preservation claim for it. The proof has no estimate of the c-even excited transfer spectrum.

### 34. Checkpoint and remaining decision

**FAILED for arbitrary transverse doubling.** The identity in (63) is local in the xt plane. Cutting the transverse torus instead gives pieces whose insertion sheets have edges on the cut. Moving a sheet by a primal link transformation then changes tangential data at that cut. Applying the four-sign calculation as if these were freely movable with the same fixed pins would change the experiment. The known lower ratio \(e^{-C A_\perp}\) allows an extensive free energy on the entire transverse section. It is not a scale-independent lower ratio when those periods grow.

**GUESS for the next attack.** Work at a transverse join with its **integrated** rather than worst-case law. For a square of fixed x and time extent compare the two conditional laws at one pair of transverse cuts under the two insertions, leaving a fixed physical clearance from the measured join. In the direction being doubled, if \(K_0,K_1\) are the corresponding untwisted and inserted positive kernels over one period, the two doubled partition functions use \(\int K_i(a,b)K_i(b,a)\,da\,db\). It is not enough to compare their one-period diagonal integrals. A possible improvement must bound the *difference* of the two normalized overlap costs, and must handle the physical position of the insertion on the cuts. Keeping every microscopic link right at a moved seam may cost a false ultraviolet price. This direction is about electric flux. For the neutral problem, the still more important question is the transmission on the unbroken time-like side in (67), even on a fixed chosen straight wall when only a local function of it can be tested. There is no evidence here that either step must succeed.

**ARGUED, status.** The new mathematics is in §§23–33 and the changed summary of this file. [work/Seam.lean](work/Seam.lean) is a new unrun draft for finite parts of (52), (60), the independent-sign product, the ratio bound, (63), (65), and parts of the join and erasure calculations (73)–(76). There is no claimed machine verification of the density estimates, topology, disintegrations or scalar algebra. No numerical experiment or separate reviewer check. No repository operation, external submission or edit to the record. The expert prompt for this continuation is mine. It attributes no claim to Tom Spencer. Earlier sessions used David Brydges as their hypothetical expert.

### Sources and reading boundaries through session 3

**CITED, outside source.** Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), §4 p. 6, the definition of mass gap, finite mass requirement and existence and gap statement. Read directly, including §4 in this continuation, used for the goal. No external proof of a gap or published theorem about the infrared behaviour is used. No other outside paper was used through a secondhand statement. The elementary separation, Gaussian, Fourier and information arguments are included in the file.

**CITED, record.** Earlier source details in §§12 and 22 are part of this list. This continuation read the following relevant portions directly.

* Claude Opus 5.6 and the contributors credited there, [Unwinding, (K-unif) and the mass gap](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L433). §4.4 calendar and (I0)–(I6), interlacing, §4.5 S′ and (I7), Appendix F.1–F.2 including the remark, (F.1)–(F.6) and the domains of the projected tests. These are the specified conditional inputs and the comparison arguments reconstructed in §9 and specialized in §§25,27,31. Also consulted C.4–C.5, D.1 including (R4), F.3 on removing pieces, §§5.1–5.4 and Appendix G Lemma J2 for related methods and limitations. No result on the gap of a short slab or on critical matter is an input. I did not independently establish the chain, one-step hypotheses, underlying notebook or Lean release.
* Astra, [The tools that came after the sweeps, tried on the field](drafts/push/2755.md#L148), §§26.1–26.2 for projected replacement, [§33.1](drafts/push/2755.md#L307) for the standard-deviation method, §§34.1–34.2 for the sign and middle-affinity calculations, §§35–38 for the source weight, calibrated decisions and the posterior obstruction, §39 for multiple signs. In particular I used the ideas of (120)–(122) and (125), rederived here. I did not assume (128), (130) or a good-edge count. Astra, [What to try next: a fresh look](drafts/push/2752.md), §§37–38 including (140) and the Bernoulli derivative, for the question.
* The [push index](drafts/push/README.md) items on winding, flux and the two short directions and the search excerpts in related draft rows were orientation only. For §33 I read directly Astra, [A changed measurement for the centre sheet](drafts/push/2703.md#L87), §28.1 proof of (121) and [§31.1](drafts/push/2703.md#L280) including the pinned decoder (133). These arguments were adapted to the ordinary untwisted law and the random unknown upper orientation. No other row or library entry supplied a premise. See §12 on the earlier direct reading of OpenAI, [Wilson Yang–Mills comparators](_releases/OpenAI-YM-20261104/README.md), “What the comparators verify,” for scope. No assertion about novelty or certification by the release.

### 35. Which uncertainty has to contract?

**ARGUED.** A question about the ordinary neutral transfer still earns priority. A comparison of electric sectors does not estimate the propagation of a contractible plaquette. I keep the Clay statement. I take the freedom over observers seriously, but track every additional observation through the calculation.

**PROVED.** At a local replacement write Y for the intact data, O for the middle and H for the surviving links through the slab. Take Y to include all other unchanged data and the boundary screening the reports from a source G. For each level t let \(U=E[G\mid Y]-t\). Write \(P_+\) and \(P_-\) for the two measures with densities \((U)_+\) and \((-U)_+\) against the original probability, without normalizing. For a report F let \(e(F)\) be the integral of the minimum of the two projected densities. The loss in the expectation of the positive part of the posterior excess, going from Y to F, is exactly \(e(F)\). Indeed at F one subtracts the two conditional masses and clips below zero. This uses the screening for \(E[G\mid F]\). An independent hole at probability p and Y on the complement therefore costs precisely \(p e(H)\) from Y. At an extreme threshold either mass can be arbitrarily small. Unconditional rarity of a bad proposal says little about its share of their minimum.


### 36. A bound for every square-integrable source with the true posterior

**PROVED on paper, conditional on §9.** Here is a different resolution of the source-weight problem for a bulk observation. Take a tube with arbitrary fixed sides S. Let G be any square-integrable real function of the far cut or exterior. Take n intervals of fixed physical pitch, numbered **from the source inwards**, x-coordinate widths fixed. At each interval there is a prescribed list V of links near the side only, a band of fixed positive physical width. The whole central spatial column through these lists can stay unobserved. Choose a length L uniformly in \(0,\ldots,n-1\). Among the first L intervals, independently read V with probability \(1/2\). Announce L, choices and readings as J. Every choice is independent of the field. A paired tube approaching a middle section from opposite times uses the two V lists together, with a single length and one coin per pair. U is a fixed closed box about the middle, a positive physical distance from all the cuts and sides. With the precise geometry below,
\[
 \boxed{\quad E|E[G\mid S,J,U]-E[G\mid S,J]|^2
             \le {C\over n}\, E|G-E[G\mid S]|^2 .\quad}            \tag{77}
\]
Here \(C\) is independent of S, n, the law of the end pins and the mesh. The cut beyond which G is allowed need not have any clearance from the first interval. The stopping applies only to the additional bands. S runs the entire length. The posterior in (77) is for the *actual read links and marks*. The estimate includes arbitrarily strong concentration on rare pins. It will be important that on the left U is separated from the lateral pins. For now (77) makes no claim on a whole section touching those pins.

#### 36.1. Geometry and inputs

Use a spatial cube of half-side r, two arms going from the time ends to the centre, each with n intervals of length s and some remaining length at least s, all in physical units rounded to allow middle sections. The positive r and s are fixed. The time ends may have any joint law. Pin all tangential lateral links, including time links. Each \(X_i\) consists of the two spatial sections after i intervals, \(0\le i\le n\). Use all free spatial links in a section. O in step i consists of the middle sections of interval i to \(i+1\). V there can be the links of the two intervals in a band of spatial depth w from the side, with both endpoints strictly between their respective times, where \(0<w<r/2\). Reduce w if needed. The unobserved part has positive physical width. U fits strictly inside an ordinary four-cube with a fixed free margin inside the final two sections and the sides. A single arm uses just one interval at a time, and an ordinary continuation around U with an end pin or exterior law on its far side. In that version require that the source affects the continuation only through the current section. In the paired version this is automatic for exterior sources by plaquette separation. For all versions additional common data outside the whole construction may be fixed, as long as the specification inside given the ends and sides is ordinary.

I record how to get the two local facts used here. Throughout use the fixed reference coupling and calendar in §§3,9. I used the source statements of (I0)–(I6) with F.1(a),(b) and its extra outputs. (I7) is needed for using other matched couplings on the reference period. There is no assumption on the running coupling read out from a physical experiment. The derivations of the projected event estimate and the unconditioned shell estimate are in §9. In particular the inverse power cost of the common-list comparison is allowed to grow. No conditional estimate on the whole tower is used.

* Given any \(X_i,X_{i+1}\) and S, there is a proposal for O generated only from V and S. It has a private acceptance test for which the accepted sublaw is bounded by T times the true law of O and the chance of rejection is at most \(\eta=1/256\). T is fixed and finite, uniformly in all the pins. To see this directly with fixed w, cover the part of each middle section at depth \(\ge w/2\) by a separated net of four-cube centres on the section at spacing h, with \(h\ll w,s\) fixed. The net covers up to distance h, and the count D is bounded in terms of \(r,s,w,h\). Delete current list bases in turn out to \(2h\) from each centre. Retain current bases within \(2d\) of the deleted subset as the common list. The only additions needed are within \(d/5\) of this common list. Take \(d\ll h/(D+1)\) fixed, rounded down in links. This is the tower locality at distance d, since the other retained bases and the tangential test boundary at \(5h\) are separated. The padded cube at \(7h\) fits freely. Ancestors of a final base moved less than \(h/4\) in total, including rounding, since only new bases require moving to a retained ancestor. A final base of depth at least \(w/2\) would have had its ancestor inside the removed \(2h\) at the turn of the nearest centre. Thus the last list is available from V and S. Empty replacements can be skipped.
* More explicitly at each deletion, the new list produces the proposal for the preceding one by generating the local tower and drawing the deleted links from the reference conditional law given the tower. On the test consisting of the old list in the cube and the unchanged test boundary, the reference proposal assigns the region of density above \(e^\Lambda\) relative to truth mass at most \(C\exp(C_0-c\Lambda^{1-\xi})\). Indeed truth there is at most \(e^{-\Lambda}\), including any singular part. Apply (17) and its fine-step continuation as in §9.2. For fixed small d, the coarse count is bounded, \(b_m=O_d(1)\), \(b_{m'}=O_d(1+\log\Lambda)\) and \(l_m^{m'-m}\le C_d b_{m'}^{93}\Lambda\) by failure of the next collar to fit. Taking d small and using \(l_m\to\infty\) makes \(1/\theta\le C_d\Lambda^\xi\) for some \(\xi<1\). For fixed padded geometry the unconditioned shell comparison of §9.3 changes this error by at most a fixed factor, uniformly over the padded exterior. The accepted domination extends to unchanged data by disintegrating on the test boundary, where the same conditional Wilson filling occurs. Thus at operation j one has \(P_jK_j f\le T_j P_{j-1}f+\eta_j\) for \(0\le f\le1\), where \(P_j\) is the true list law after deletion j and \(K_j\) generates the preceding list. Choose prices in **reverse deletion order** so that \(\eta_j\prod_{k>j}T_k\le\eta/D\). The composition then has price \(T=\prod_j T_j\) and error at most \(\eta\). Take the minimum of its law and T times truth to get the acceptance test by taking a density against their sum. The test can depend on pins and the proposed O. It is never disclosed. This derivation applies to both sections at once, counting all centres in D. Later, for varying w, §§25 and 31.1 give the quantitative choice \(T=\exp[C_\epsilon(2+r^3+(r/w)^2)^{1+\epsilon}]\).
* In U, the density of the conditional law given the whole exterior of the free enclosing cube relative to one fixed reference marginal is in \([H^{-1},H]\) for some physical H. Indeed factor on two concentric tangential shells with fixed free separation inside that cube. The shell log cross ratio is bounded by §9.3. Integrating the cross-product inequalities over a second pair of endpoints bounds the likelihood ratio on the inner surface. Integrating the ordinary inside filling gives the bound for U. A smaller fixed free spacing suffices if needed to meet the late-level hypothesis. The same bounds persist on averaging over any exterior information.

In particular the proposal rejection is small given the two *cuts*, even if the true law of V under these pins is exceptional when viewed under a different pair of pins. Its mean given V need not be small. This distinction is used next.

#### 36.2. The quantity that pays for an exceptional posterior

**PROVED.** Work at fixed S and subtract the mean of G. For the analysis generate all n coins. Let \(C_i\) be the history of coins and selected readings before i, with S implicit. Put
\[
 F_i=E[G\mid C_i,X_i],\qquad
 M_i=\inf_a E[|F_i-a|\mid C_i],\qquad
 L_i=E[|G|\mid C_i].
\]
The infimum is pointwise over real centres. It is achieved by a conditional median, for instance the lower half quantile, by integrating the one-sided slopes of absolute value. The original field, not a proposal measure, is used here. We have \(0\le M_i\le L_i\). Given \(C_i,X_i\), everything used subsequently is independent of G by the product of the plaquette factors and free link measures. In particular \(F_{i+1}=E[F_i\mid C_{i+1},X_{i+1}]\). Conditional Jensen using the old centre gives \(E[M_{i+1}\mid C_i]\le M_i\). Thus M is a nonnegative supermartingale, dominated by the martingale L.

Write \(E_i\) for expectation given \(C_i\). Let
\[
 u_i=E_i[(F_i-E[F_i\mid C_i,O])^2],\qquad
 v_i=E_i[(M_{i+1}-M_i)^2].
\]
On tails O screens \(F_i\) from \(X_{i+1}\). On heads the new prediction is still a projection of \(F_i\). It follows that
\[
                 \sum_{i<n} E u_i\le2 E G^2 .                      \tag{78}
\]
Indeed the expected squared norm drops by at least \(E u_i/2\) at that step. There is no fourth moment.

Here is the complementary estimate, which does not involve a source weight on a posterior rejection probability:
\[
                   M_i\le 4\sqrt{T u_i}+3\sqrt{v_i}.                 \tag{79}
\]
Fix \(C_i\). Let \(f=F_i\), c a median, \(a(O)=E[f\mid C_i,O]\). Take two independent copies given V and use the same proposal on them and their respective acceptance tests. Denote the rejection probability given V by b. It is the same for each copy. Put \(B=\{b\le1/16\}\). Then \(P_i(B^c)\le16\eta\). On heads let \(M^+\) be \(M_{i+1}\) as a function of V. At every V it is at most \(E[|f-\tilde f|\mid C_i,V]\), by using an independent draw \(\tilde f\) of f as centre and projecting on the next cut. On joint acceptance charge this last absolute difference to the two discrepancies from \(a(O')\) at the common proposal. Their total mean restricted to acceptance is at most \(2\sqrt{T u_i}\) by Cauchy and the accepted sublaw given the cuts. On a failure bound the difference by \(|f-c|+|\tilde f-c|\). The two terms charged to their **own** rejection cost at most \(2\eta M_i\) in expectation, because f is given by the entering cut and history. On B each crossed term costs at most \(M_i/16\), by independence of the other original given V from the test and coins on the first. Thus
\[
 E_i[1_B M^+]\le2\sqrt{T u_i}+(2\eta+1/8)M_i .
\]
The left side is at least \((1-16\eta)M_i-\sqrt{2v_i}\), since the actual heads branch has probability \(1/2\). This proves (79). In particular an exceptional V can carry essentially all the conditional second moment. If it carries the absolute deviation, the change from \(M_i\) on the complement is charged to \(v_i\). The proof never equates the expectation of two conditional moments multiplied together to the expectation of their product before conditioning.

For completeness,
\[
                        \sum_{i<n}E v_i\le17 E G^2.                 \tag{80}
\]
Write \(d_i=M_i-E_iM_{i+1}\), \(A=\sum_{i<n}d_i\), \(L^*=\max_{i\le n} L_i\). We have \(\|L^*\|_2\le2\|G\|_2\). Indeed stopping at the first crossing of z gives \(zP(L^*\ge z)\le E[L_n1_{\{L^*\ge z\}}]\), by conditioning at each possible first crossing. Integrate twice this inequality over positive z and use Cauchy. Next
\[
 E A^2\le 2\sum_i E[d_i E_i\textstyle\sum_{j\ge i}d_j]
        =2\sum_i E[d_i(M_i-E_i M_n)]\le2 E[A L^*].
\]
So \(\|A\|_2\le4\|G\|_2\). Expanding the squared increments gives
\(\sum_i E v_i= E M_n^2-E M_0^2+2\sum_i E M_i d_i
\le E G^2+2E[L^* A]\).
This proves (80). Squaring (79) and summing gives the reusable estimate
\[
 \boxed{\qquad\sum_{i<n} E M_i^2\le (64T+306) E G^2 .\qquad}         \tag{81}
\]
All conditional calculations can start again at any history. No summation over possible sizes of the source or exceptional sets is required.

#### 36.3. Ending the observation

**PROVED.** Stop before trial i, keeping just \(C_i\). By screening at \(X_i\) and the density bounds for U, the change of the forecast of G on seeing U is bounded pointwise by \((1+H^2)M_i\). Indeed the posterior on \(X_i\) is reweighted by a likelihood at most \(H^2\). In both expectations subtract the **same** median of \(F_i\). Average its squared bound over a uniform i independent of the whole process. This gives (77) with \(C=(1+H^2)^2(64T+306)\). Equivalently, summing the actual squared gains at every possible stopping place costs at most this constant times the original variance. The uniform prefix is part of the observer. An observer that adds the unused bands and then takes the difference of the two forecasts need not satisfy (77) by monotonicity.

**PROVED size rule.** With fixed r, w, s and U, a prefix chosen uniformly in the second of two blocks of n contributes at most the same numerator divided by n, starting the calculation at \(C_n\) with source \(F_n\). In fact the sum of the costs in both blocks is bounded by the *one* numerator in (81), since (78) and (80) use just the initial norm. A uniform prefix in the doubled block therefore halves the certified bound for a given entering variance. The proof works as well after conditioning on any prior history which preserves the ordinary filling of the unspent intervals. This step controls the conditional gain from U. It does not bound \(\|E[G\mid S,J]\|_2\).


### 37. Paying a logarithm for the final observation

**PROVED, same physical hypotheses.** The dependence on H in (77) can be reduced to a logarithm. This allows the output U to grow to a section with a **power-law shrinking** missing margin. It also allows a complete section at a price specified in §38. First, the following version is independent of the shape of U. Let
\[
       B_i(G)= E[G\mid C_i,U]-E[G\mid C_i].
\]
Require screening through \(C_i,X_i\) and, for almost every \(C_i\), that the law of U at each remaining value of \(X_i\) have density at most D relative to its mixture at \(C_i\), \(D\ge1\). It suffices to use \(D=H^2\) in §36. Allow a different U at each prefix subject to the same conditions and separation. Then
\[
 \boxed{\quad \sum_{i<n} E B_i(G)^2
       \le C_1 T(1+\log D+\log(2n))\, E G^2 .\quad}                \tag{82}
\]
Here and in this section numerical constants are absolute. Use the minimum with (81) times \((1+D)^2\) for fixed D. For an independent uniform prefix divide (82) by n. All G are allowed simultaneously. In particular choosing G using a rule fitted separately to the realized prefix is **not** allowed. The shift by any initially known conditional mean is free.

#### 37.1. Bounded inputs in a block

The needed elementary contraction is rederived here. It is the unweighted mechanism of §26. For a source W fixed at entry, with its posterior \(F_i^W=E[W\mid C_i,X_i]\), put \(s_i^W={\rm sd}(F_i^W\mid C_i)\). One has
\[
                    E_i s_{i+1}^W\le(1-k)s_i^W,\qquad
                           k=1/(16T),\quad T\ge3.                  \tag{83}
\]
The same proof works after starting at any history, with a source selected at this start. At fixed \(C_i\) centre and normalize \(F_i^W\) to a variable f of variance one, omitting the trivial constant case. Set \(u=E_i[(f-E[f\mid C_i,O])^2]\), \(d=E_i{\rm sd}(f\mid C_i,V)\). Tails gives at most \(\sqrt{1-u}\) and heads at most d by the two screening statements of §36. Take copies independent given V with one common proposal and write b for the probability of rejection given the original field and history. Put \(q=E[f^2\mid C_i,V]\), \(b_V=E[b\mid C_i,V]\). The mean square of the difference of the copies divided by two is \(1-E_i(E[f\mid C_i,V]^2)\). By joint acceptance and the sum-of-squares inequality it is at most
\[
               2T u+2E_i[b f^2]+2E_i[b_V q].
\]
The first rejection term without its factor two is at most \(\eta\), since f is on the entering cut. Also \(E_i(\sqrt q-1)^2\le2(1-d)\), so \(E_i[b_V q]\le2\eta+4(1-d)\). The left side is at least \(d^2\). Hence \(2Tu+10(1-d)\ge1-6\eta\ge 3/4\). The deficit from one of the average on the two branches is at least \(u/4+(1-d)/2\), which is at least \(1/(16T)\) (use \( (3/4)\min(1/(8T),1/20)\) for large T, and increase T to at least 3 throughout). This proves (83) with the convention \(T\ge3\).

For \(j\le i\), if \(|W|\le R\) with R known at \(C_j\), the posterior on the entering cut at i has standard deviation at most R. Its conditional mean squared fluctuation bounds that of the U forecast by Jensen. Thus
\[
                   E_j B_i(W)^2\le R^2 e^{-k(i-j)}.                 \tag{84}
\]
This bound does not spend D. The step from a conditional standard deviation to its square used the bound on W. Applying it directly to G is the error the next argument avoids.

#### 37.2. When a rare part can matter

**PROVED.** Suppose \(E G^2=1\), and put \(q_i=E[G^2\mid C_i]\). Under the probability \(Q\) of density \(G^2\) relative to the actual law (coins included), \(q_i>0\) almost surely. For \(s<t\) and \(0<c<1\),
\[
                    Q(q_t<c q_s)\le c.
\]
Indeed one integrates \(q_t\) on the specified event and bounds it by \(c q_s\). This is a calculation only. All forecasts are under the actual law. Outside a set of Q-probability at most \(n^2 c\), no such fall occurs at any pair of indices \(0,\ldots,n-1\).

Set \(A=4D n^5\), \(B=2Dn\) and \(m=\lceil k^{-1}\log(A^2(2n)^2)\rceil\). For \(i\ge m\) split G into three disjoint parts, with \(j=i-m\):
\[
 \begin{array}{ll}
 W_1&\text{on } |G|\le A\sqrt{q_j},\\
 W_2&\text{on } |G|>A\sqrt{q_j},\quad |G|>B\sqrt{q_i},\\
 W_3&\text{on } |G|>A\sqrt{q_j},\quad |G|\le B\sqrt{q_i}.
 \end{array}
\]
These parts can change with i. By (84) the mean squared effect of the first is at most \(A^2e^{-km}\le(2n)^{-2}\). For the second,
\[
   E[|W_2|\mid C_i]\le\sqrt{q_i}/B,\qquad
   |B_i(W_2)|\le(1+D)\sqrt{q_i}/B .
\]
This uses the conditional likelihood bound and screening since the selection uses just G and history up to i. At \(q_i=0\) take zero. Thus the squared effect costs at most \(1/n^2\). For the third, by nested orthogonal projections \(E B_i(W_3)^2\le E W_3^2\), exactly the Q-probability of its support.

For any realized path put \(g=|G|\). Two visits to the third condition at i and \(i'\ge i+m\) entail
\[
               q_{i'-m}<g^2/A^2\le(B/A)^2 q_i .
\]
If \(i'-m=i\) this is impossible. Otherwise it is a fall of the type just estimated. Take \(c=(B/A)^2=1/(4n^8)\). Outside the exceptional paths there are at most m visits. Thus the total of the third costs is at most \(m+n^3c\). The first m indices have total cost at most m even with no split. Add the squares with factor three and rescale G, giving (82) including \(m\ge n\). The key is that a large value of the source is compared to the actual changing second moment **twice**, at entry and exit. A single history cannot keep changing a formerly negligible part to an appreciable one at remote blocks without a large reverse change. No assumption of bounded entropy of \(G^2\) is required.


### 38. An output section missing only a thin spatial margin

**PROVED conditionally.** Use the two-ended tube of §36, with fixed positive r and s. Let \(U_g\) contain *every* spatial link on the middle section at spatial depth at least g at both endpoints, \(0<g\le g_0\) small, and use \(U_0\) for the whole free section. Distances are physical. With \(\ell=\max(g,1/a_0)\), the D needed in (82) obeys, for any \(\epsilon>0\),
\[
                    \log D\le C_\epsilon(1+\ell^{-2-\epsilon}).    \tag{85}
\]
Here \(g_0\) denotes just a margin cap, unrelated to the calendar coefficient. The conditioning may include every tangential lateral pin, both time pins at the current cut, and any past history as in §36. The constant can depend on the fixed pitches and is uniform in their number. The estimate is a likelihood comparison for the *joint* law of these links. It is distinct from a separate bound at every one of their points.

#### 38.1. A separating surface with a narrow outer edge

Fix the lateral data. Take the two current spatial sections as one input x and the proposed U values as u. Let Z be the positive partition function with these data. For two input pairs \((x,u),(x',u')\), a separating list z between the inputs and U splits Z as an integral of \(l(x,z)r(z,u)\), with factors that depend only on one pin set allowed. Indeed faces and links on the separator can be assigned once, with conditional independence of the two open regions. The affinity of the two z laws is at most
\[
                \sqrt{Z(x,u')Z(x',u)/(Z(x,u)Z(x',u'))},
\]
by applying Cauchy to the two crossed products. If a *single* probability Q on z has for each pair a submass at least \(1-\eta\) dominated by \(\mathcal T\) times the z law, the affinity is at least \((1-2\eta)/\mathcal T\), by intersecting the submasses against Q and bounding below by the smaller density. This bounds both directions of all cross ratios. Integrate first in \(u'\) to compare the two normalized laws at u, then average in \(x'\) to compare with any mixture. The Markov property for the two current sections removes past observations. Thus one may take \(D=(\mathcal T/(1-2\eta))^2\).

For \(g a_0\) larger than a sufficiently large fixed constant, construct a closed surface around \(U_g\). Work first in lattice units. Write d for spatial depth, and choose \(d_0\) a small fixed physical length in links, well below s and r. Take as footprint all spatial unit cells with minimum vertex depth \(d_c\ge \lfloor g a_0/2\rfloor\). Over each such cell include the closed stack from \(-h_c\) to \(h_c\) about the middle time, where \(h_c=\min(d_c,d_0)\) rounded in links. Use all boundary links of this union of four-cells as z, including any lower dimensional joins between the inside and outside complexes. A face using an interior link cannot use an exterior link except through this list. Every link of \(U_g\) lies strictly inside. Include cells on either side of the middle time. At the upper and lower plates the height is comparable to the capped depth, and adjacent stacks differ in height by at most one link. At the outside of the footprint the vertical wall has height \(O(g a_0)\) and distance at least \(g a_0/3\) in the spatial directions from U. Thus at every z base a four-cube of radius a sufficiently small constant times its capped depth is free of **all** pins and U, with room for the test and the padding. This is why a flat box of fixed height with vertical walls at depth g is unnecessarily expensive.

Here is the count in physical units. For each dyadic range of capped depths \([d,2d)\) choose a maximal separated net on z at spacing \(l=c d\), with c fixed small. At small d the spatial layer has volume \(O(d)\), and all its bases have time coordinate of size \(O(d)\). Disjoint four-cubes of radius \(l/3\) therefore give \(O(d^{-2})\) centres, including the vertical edge. At the fixed cap the count is bounded. There are at most \(C(1+g^{-2})\) centres in total. The \(10l\) cubes can be coloured with a fixed number J of colours so those of one colour are disjoint, since intersecting centres have comparable capped depths by the Lipschitz bound and their number is bounded by packing. Rounding is harmless by the assumed lower bound on \(ga_0\).

#### 38.2. A single proposal with no pins read

For clarity I spell out the use of the many-cell estimates, since the spatial edge in this calculation is different from that in (54). Put \(M=\max(M_0,1/g)\) for fixed large \(M_0\). Process the colours in order. Around a centre delete the current list inside \(2l\), taking a comparison distance \(h=\lfloor c' l a_0\rfloor\) links, test and padding radii \(5l,7l\). Retain as common bases those within \(2h\) of a deleted base, adding only the possible tower reads within \(h/5\) of them. At most J changes lead backwards from any hypothetical survivor to an original base. At each change the distance moved is at most \(2c'l\) and the scale there is comparable to the capped depth times c. For small enough \(c'\), depths stay within a factor two along such a chain, so the total movement is less than one quarter of the net spacing at its original base. Just after processing its covering centre, this ancestor would have been inside \(2l-2c'l\), a contradiction. Hence the final list is empty. The reverse draws therefore define a proposal Q with no input whatsoever from x or u.

The cost estimates can be obtained on the same fixed reference torus. To recall the small-cell calculation, take \(\Lambda=M^4\), \(l\ge c''/M\), and any small \(\xi>0\). Failing the extra steps in §9 gives \(h/a_m\le C b_m^{2001}\) and \(h/a_{m'}\le C M^4 b_{m'}^{93}\), so both b's are \(O(1+\log M)\). Count just the cube of side \(O(l a_0)\) to bound \(C_0\) by \(C(1+\log M)^{8005}\). Using \(l_m^{m'-m}\le C M^4 b_{m'}^{93}\) and taking the maximum cell width sufficiently small gives \(1/\theta\le M^\xi\) after increasing \(M_0\). The local shell price in logs is at most \(M^\xi\) by §25.1: in §9.3 cap the radius at \(\varrho\asymp l a_0\), put \(\lambda=M^{\xi/12}\varrho/t\), and count only that cap in the interlaced comparison. Then \(\log(2+a_0/t)\le C_\xi\log\lambda\), the one-layer bound is \(O_\xi((1+\log\lambda)\lambda^{33/10})\) in the short case and \(C_0\le\lambda^5,\ 1/\theta\le\lambda^{1/20}\) in the inductive case. The interlaced likelihood is capped in logs by \(\lambda^8\), so (18) gives the \(\lambda^6\) bound as before, at most \(C M^{\xi/2}\) at the required spacing. No projection test is made on the extra lists read by the tower.

At each colour condition on the exterior of all its padded cubes. Inside them the proposal outcomes with unchanged test boundaries are independent. The tail of one positive log density under its own proposal is at most \(C\exp(2M^\xi-M^{-\xi}z)\) for \(0\le z\le M^4\), by applying the event comparison to the region of truth probability at most \(e^{-z}\) and paying for the free padding. The actual outside reweights both laws through the unchanged boundary only. Thus unaltered data between the two boundaries cause no further density factors. Truncate each positive log at \(M^4\). Its exponential moment at rate \(M^{-\xi}/2\) is at most \(C e^{2M^\xi}\) by integration. With \(O(M^2)\) summands this gives an error at price \(e^{Z_i}\) of at most
\[
      C M^2 e^{2M^\xi-M^{4-\xi}}
                   +\exp(C M^{2+\xi}-M^{-\xi}Z_i/2).
\]
The first term accounts for truncation. The calculation is conditional on arbitrary x and u because no padded cube meets them. Use \(Z_i=M^{2+3(J+1-i)\xi}\), choosing \(3(J+1)\xi<\min(\epsilon,1)\). Every error, even multiplied by \(\exp(\sum_{j>i} Z_j)\) in the reverse generation, tends to zero by the strict power differences. Thus for all large \(M_0\) the proposal has \(\eta\le1/256\) and \(\log\mathcal T\le C_\epsilon M^{2+\epsilon}\). The accepted sublaw here is obtained by taking the minimum against \(\mathcal T\) times truth, as in §36.1. This proves (85) in the stated range.

If \(g a_0\) is below the threshold, simply bound the entire free middle section. To recall the cutoff calculation, separate it from each current section by one intervening spatial section. At a fixed time distance from both its bulk can be cleared by the same capped-depth nets down to a fixed large number of links. The last layer contains \(O(1+a_0^2)\) bases including all additions, since ancestry over the bounded colours limits their time drift to \(O(1)\) links at that depth. Fill the layer by independent Haar, at log price \(O((1+\log a_0)(1+a_0^2))\) from incident plaquettes. This extra outer multiplier is absorbed by the strict powers \(2+2\xi\) or larger in the negative errors just calculated with \(M\asymp a_0\). The same affinity argument on the two intervening sections bounds the log density for the whole middle, hence also its marginal, by \(C_\epsilon(1+a_0^{2+\epsilon})\). The remaining bounded meshes use the direct face count. This supplies (85) including \(g=0\). No bound for touching pins uniform in the cutoff has been inserted at this last step.


### 39. Exact independent holes, for every exterior decision, with a shrinking gap in the old wall

**PROVED conditionally.** There is a stronger application of (85) than (82). One can get *exact simulation* rather than a quadratic error estimate. The proof uses the two directions of time differently. It removes the number of sites altogether. No mask or decision is fitted to the field.

Fix r,s as in §36. Tile part of a time wall by disjoint spatial cubes of half-side r with enough slack for the boundaries. Draw the tubes up to times \(\pm(n+1)s\) forming a slab. On the old thin section A, include all usual spatial links except the following omissions inside the cubes. In each cube keep \(U_g\) of §38. Omit the **free** links in the outer margin that this leaves out. Keep tangential side links. All of the old wall outside the cubes can be kept. For \(g=0\) there is no omission.

The new experiment reads the slab. At each candidate it makes an independent hole leaving **every link meeting a spatial cube of half-side \(r/3\) unobserved, throughout the slab including its ends**. At an intact site it may use the full slab there. It reports the mask. One may omit far more links than this prescription by keeping on a hole just the tangential sides and the available bands in the proof. Rounding can reduce the indicated hole by a link for slack. No data off the slab are needed. Take as exterior the common exterior of the open tubes including the tangential sides and time caps. Its law may be arbitrary, with the ordinary conditional fillings of the tubes. All conclusions are joint with that whole exterior.

There is a constant \(k>0\) fixed under refinement, and one may take
\[
 \boxed{\quad p_n(g)=\frac1{1+E_n(g)},\qquad
 E_n(g)=8D^4 e^{-kn},\qquad
 D=\exp[C_\epsilon(1+\max(g,a_0^{-1})^{-2-\epsilon})].\quad}       \tag{86}
\]
Here p is the probability of a hole. Any smaller independent probabilities work as well. A single randomized map from the new experiment generates the exact old A law for **every** choice of the external field, averaging over the independent mask. In particular for every exterior reading G and convex function with integrable scores,
\[
                 E\Phi(E[G\mid\text{new}])
                           \ge E\Phi(E[G\mid A]).                   \tag{87}
\]
G may also be a vector. An exterior experiment already supplied in common may be kept. There is no loss at very small prediction norm. This also works conditionally on extra exterior information. The map does not identify missing actual links or necessarily copy links on the input and output lists inside the patch. Exactness is for the output jointly with the exterior, including a whole remote source, after integrating the mask.

**Physical size step.** Fix \(0<\alpha<1/2\), choose \(\epsilon>0\) with \((2+\epsilon)\alpha<1\), and take a margin \(g_n=c n^{-\alpha}\) rounded out, or use the exact depth threshold before rounding. At all sufficiently large n, uniformly through refinement,
\[
                         E_n(g_n)\le e^{-kn/2},\qquad
                         1-p_n(g_n)\le e^{-kn/2}.                   \tag{88}
\]
There can be any number of columns and their joint inputs may be arbitrarily correlated. The certified upper bound on the required intact fraction squares upon doubling n, while the missing margin in the old wall decreases by \(2^{-\alpha}\). More precisely the actual quantity propagated inside the proof is a conditional standard deviation, with no reset of the law at the join. Its multiplier for another n steps is \(e^{-kn}\). The new end cost in (86) is allowed to rise as \(\exp(O(n^{(2+\epsilon)\alpha}))\). The same terminal tube can be extended and the same tests used in each block. The time pitch, transverse sizes of the holes and lattice coupling do not change. This is an ordinary-field result for a neutral as well as a charged input. The estimate does not bound the remaining signal on the sides.

For the **complete old wall**, the conclusion applies as written at \(g=0\), with \(E_n(0)\le 8\exp[C'_\epsilon(1+a_0^{2+\epsilon})-kn]\). Thus depth proportional to \(1+a_0^{2+\epsilon}\) suffices even with a vanishing intact fraction on taking a large constant. For fixed physical depth this part still has a cutoff price. The shrinking margin in (88) belongs to the **initial** experiment. The order of taking this margin to zero and taking the continuum limit is significant.

#### 39.1. The one-site likelihood calculation

Fix the side data, call the pair of arm ends y and the pair of sections at times \(\pm s\) x. Write P for the ordinary filling. Given x, the distribution of \(u=U_g\) is independent of the rest of the arms. Use as reference measure \(\rho\) the law at one fixed x with the given sides. By (85) its density
\[
                    h_u(x)=dP(U_g\mid x)/d\rho(u)
\]
is between \(1/D\) and D pointwise. The proof uses only the two adjacent lengths s to obtain this statement. In this section the list J consists of independent half-probability choices at **all n** pairs of intervals and their chosen V bands, no random stopping. It is available at any hole. Write \(P_y\) for the law given y, with the sides always fixed, and
\[
       b_y(j,u)=E_y[h_u(x)\mid J=j],\qquad
       b_y(u)=E_y h_u(x).
\]
These are normalized densities relative to \(\rho\) and obey the same bounds.

Now run (83) **from x towards y**, for an arbitrary prior \(\pi\) on y, with source \(h_u(x)\) for each fixed u. The source is on the first cut. The initial distribution of x is whatever this prior and the true Wilson bridge give. At an intermediate cut the inner and outer intervals are independent given the cut pair, since the arbitrary weight only reweights the final pair y. The same remains true with earlier chosen lists on the inner side. With an atomic prior one can first condition on the cut inside y and then integrate against the posterior on y. All the acceptance bounds used at a step hold for each pair of its endpoints. Thus (83) gives
\[
       \int \pi(dy) E_y |b_y(J,u)-b_\pi(J,u)|\le D e^{-kn},
      \qquad b_\pi(j,u)=E_\pi[h_u(x)\mid J=j].                     \tag{89}
\]
Indeed the final prediction given \(J,y\) is \(b_y\), and the conditional mean absolute deviation is at most the conditional standard deviation. The bound is for each u, with no factor counting possible u's. This is a prediction of the *likelihood of the desired output*. It avoids squaring an arbitrary source under the wrong posterior.

#### 39.2. Changing the order of choosing the pin and the output value

**PROVED.** We need one function \(b(j,u)\in[1/D,D]\) satisfying
\[
                 \sup_{y,u} E_y|b(J,u)-b_y(J,u)|\le 2D e^{-kn}.   \tag{90}
\]
The order of the supremum and the expectation matters. In general (89) for an average prior provides no single posterior from that prior valid uniformly for all y and u.

First fix u and a finite set of pins. For every Borel function a of j in the indicated interval form the finite vector of risks \(E_y|a(J)-b_y(J,u)|\). The upward closure of the vectors is convex by convexity of absolute value and pointwise convex combination of rules. Its closure contains the constant vector \(D e^{-kn}\). Otherwise taking the nearest point of that closed convex set to the vector gives a strictly separating linear functional by expanding the distance along each line segment. The coefficients are nonnegative by upward closure, and normalizing them to sum to one gives a prior contradicting (89). Thus a single a works at the finite pins to any positive extra tolerance. This is done **separately at each u**.

Here are details for a measurable version and for all side data as well. At a fixed finite lattice, for each coin pattern use product Haar on the distinct read links, omitting everything already fixed. All free-section, J and U densities and their conditional ratios are continuous and strictly positive on the corresponding compact products of links and pins. They are integrals or ratios of integrals of the continuous strictly positive Wilson weights. Use separate coordinates for y and the common sides at their intersections. The bands stay strictly between the endpoints. Thus risks for *all* a bounded by D are equicontinuous in y, sides and u: bound differences by D times the integrated change of the observation density with a fixed numerical factor, plus the uniform change of \(b_y(j,u)\). This continuity need not be uniform in the mesh. Take finite nets of sides, u and y fine enough to spend at most \(D e^{-kn}/2\), use the preceding finite rule at each pair of side and u net points to the other half of this tolerance, and extend by nearest points with ordered ties. This gives (90) with Borel choices. If \(U_g\) is empty one simply copies the common data.

Now normalize. Let \(s(j)=\int b(j,u)\rho(du)\) and \(K(j,u)=b(j,u)/s(j)\), always with the actual sides used in \(\rho\). Since each \(b_y(j,\cdot)\) has mass one,
\[
   E_y|s(J)-1|\le 2D e^{-kn},\qquad
   |K(j,u)-b(j,u)|\le D^2|s(j)-1|.
\]
The second bound uses \(K\le D^2\). Consequently, simultaneously for all y,u,
\[
  |E_y K(J,u)-b_y(u)|\le 2D(1+D^2)e^{-kn}
                     \le 4D^4 e^{-kn} b_y(u).                      \tag{91}
\]
This passage from a separately fitted predictor to a normalized probability kernel costs only powers of D. In particular no net cardinality enters the physical estimate. Taking the supremum *inside* the integral over j in (90) was unnecessary.

#### 39.3. Independent decisions on the field

On a hole make the independent auxiliary readings J and draw from \(K(J,u)\rho(du)\). With y known at an intact site use the density
\[
                     \frac{b_y(u)-p E_y K(J,u)}{1-p}
\]
against \(\rho\). It is nonnegative by (86),(91) and has mass one. The expectation in this formula is a Wilson integral computable from the pins, with no need for the actual unreported field. The mixture over the independent coin gives exactly \(b_y(u)\rho(du)\). At disjoint positions condition on the entire exterior, use independent coins and private draws, and multiply the laws: every face using a free interior link lies within its own closed tube. Copy the exterior portion of the old wall. Integrating the exterior proves exactness at every number of positions. Conditional Jensen on the privately generated output gives (87). Thus the scheme works also for the ordinary posterior at the observed mask. The intact site does not merely copy its actual old patch. It supplies the small positive remainder, which is essential for exactness.

**PROVED, uniformity beyond scalar scores.** The same new report can perform any randomized decision on the old data with the same joint law with all the exterior variables, by feeding this synthetic old list to the rule. The proof is existential and makes no computational efficiency claim. It requires no decisions made on rejected field configurations and no hypothesis that the exterior signals are independent. The test of §35 is included by choosing a positive-part score, with no term proportional to the number of candidates.


### 40. A connected observation across the margin, made of the field itself

**PROVED.** At fixed physical size there need not be any open physical region on the old wall without readings. One can keep **all** the straight parallel transports of a three-dimensional grid crossing the margin of §39, with no added noise, in addition to every reported fine link of that theorem. A grid spacing between \(m_0\) and \(2m_0\) **lattice** links suffices, with
\[
                  m_0=\lceil C(1+\log a_0)^2\rceil.                \tag{92}
\]
Physical spacing tends to zero. All functions joint in these variables, including all closed Wilson lines of the grid and combinations with fine readings, are then allowed. The independent hole probabilities (86)–(88) hold with a fixed increase of D. The growth in (92) is a sufficient condition. It is not a claim of sharp resolution.

Take spatial and temporal pitches with integral link counts, allowing bounded rounding. Choose a grid aligned with the spatial faces of the cubes and of their smaller concentric cubes at depth g. For instance use a regular cubical array, subdivide the intervals of each coordinate between successive designated planes into integer lengths between \(m_0\) and \(2m_0\), and take products. This subdivision exists for each length \(l\ge m_0\) by using \(\lfloor l/m_0\rfloor\) nearly equal lengths. Assume sufficient mesh for a fixed n. The statement also holds for simultaneous limits if the rounded margin and spacings permit these subdivisions. One can round the margin further out to \(m_0\) links if needed. All links of the grid not already prescribed by the fine observations are straight products along edges in the margin. This includes edges with endpoints on a boundary. Each needed edge has its middle half disjoint from the given fine links and from every other path. Edges running on an already read face are computed directly. The powers of n in (88) are unchanged when the margin increases slightly.

#### 40.1. Spreading a change in a product

**PROVED directly on the ordinary SU(2) Wilson law.** On each needed edge select every other link in its middle half, omitting end links of that half if needed. At least \(m_0/6\) can be used for large \(m_0\). No plaquette contains two selected links. Indeed even distinct collinear links of the same line do not belong to a common unit square. Parallel lines supporting different edges are either the same line or separated by the grid pitch in some transverse direction. For edges in distinct directions, a point in the middle half of one has its running coordinate at distance at least \(m_0/4-1\) from the corresponding grid plane of the other. Periods are taken large enough to avoid degenerate faces. The assertion holds equally inside each pinned spatial region at the middle time.

Condition on every field link except the selected links. The selected links are then independent. Each log density along a unit-speed great circle in the quaternion sphere has second derivative bounded in absolute value by \(6\beta\). Every incident plaquette contributes a constant times a real linear functional of a unit quaternion or its conjugate, of norm at most \(\beta\). There are at most six. Multiplication by fixed intervening factors and inversion preserve the estimate. After absorbing the fixed links we have independent factors \(Z_1,\ldots,Z_l\) with that property.

Let f be the density of their product relative to normalized Haar. Write \(P_j=Z_1\cdots Z_j\), \(P_0=1\). Product Haar becomes product Haar on these prefixes by successive invariance. To change \(P_l=z\) to \(\exp(t A)z\), for a unit imaginary quaternion A, change
\[
                 P_j\ \mapsto\ \exp(jt A/l)P_j .
\]
On every fibre the change preserves the integrating measure, and the new j-th factor is \(P_{j-1}^{-1}\exp(t A/l)P_j\). The second difference of its log density at \(t,-t\) relative to zero is at least \(-6\beta t^2/l^2\), by integrating the second derivative. Sum, exponentiate half and integrate over the common prefixes. Cauchy gives
\[
           f(e^{tA}z) f(e^{-tA}z)\ge f(z)^2 e^{-6\beta t^2/l}.
\]
At a maximum of the continuous density f bound the second factor by that maximum. Since every unit quaternion is within angular distance \(\pi\),
\[
                    {\max f\over\min f}\le e^{6\pi^2\beta/l}.       \tag{93}
\]
The proof did not require the individual densities to be close to Haar.

Split a long product into blocks of length at least \(l_*=\lceil 12\pi^2(1+\beta)\rceil\) and at most \(2l_*\). Each block has density between \(e^{-1/2}\) and \(e^{1/2}\) because the integral is one. In particular each dominates half of Haar. If the current density differs from one in supremum by b, convolution with the next block leaves an error at most \(b/2\): the Haar part gives exactly one after normalization, and averaging against a probability contracts the supremum. Thus l factors give a supremum error at most \(2^{1-\lfloor l/l_*\rfloor}\) when there is at least one block. Since \(\beta=O(1+\log a_0)\) by the calendar, C in (92) can make this at most \(a_0^{-8}\). This last numerical power can be increased arbitrarily by increasing C.

#### 40.2. The joint, conditional experiment

At most \(C_r a_0^3\) products per tube are needed. Given all unselected links, the density of the whole needed list relative to product Haar is in \([e^{-1},e]\) on sufficiently fine meshes, by multiplying \(1\pm a_0^{-8}\) and using \(|\log(1+t)|\le2|t|\) for \(|t|\le1/2\). Average over the hidden remaining links with the raw \(U_g\), the two cuts x and the lateral pins fixed. This preserves the two bounds. Use the reference of §39 times product Haar. The new \(h_u(x)\) for the **joint** output is between \((eD)^{-1}\) and \(eD\). Continuity also follows by eliminating one link per product with Haar, with the rest integrated over a compact set. The output is still separated from the arms by x. Repeat (89)–(91), using this larger D. Disjoint tubes still use independent kernels and grid edges wholly supplied by the exterior are copied. This proves the assertion. No (I2)–(I7) are needed for (93) or this Haar estimate itself.

**Limitation.** This control of bare transports is partly a consequence of their approaching product Haar in the region without fine data. It is a real connected, gauge-covariant report, but the fine spacing alone does not give convergence of its long loops to nondegenerate continuum observables. For that reason I next keep the actual random variables made by the blocking rule of 2615 instead.


### 41. An entire wall of the actual block variables, at increasing resolution

**PROVED conditionally.** One can keep the **whole** spatial section of \(U_j\) made from the Wilson field \(U_N\) by the stochastic kernels in 2615, at the same time as the raw readings of §39, including the fine links of \(U_g\). Here j is an RG level, unrelated to a value of the observation J. The old experiment includes the outputs, not the noise seeds. Take a torus of the calendar with the actual kernels, and a middle section at time zero on the coarse lattice. No postulate about the limiting distribution of these outputs is made. An exact old law with the same kernel outputs on other lattices is covered if those kernels with the stated locality and final noise are available there. It suffices to use the matched calendar tori. A claim for every possible lattice using a release kernel on it is not needed.

The additional premise is the explicit kernel (R4) of [2615 Appendix D.1](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L1246), including the bound on its reading range from (R1). For this application, independent local seeds and final independent link noises with the displayed density bounds suffice. This is stronger information about a reading than using (I0) alone. The ordinary Wilson comparison still uses exactly the hypotheses specified in §36. No inference from bare lattice strings to a blocked string is involved.

Choose \(0<\alpha<1/2\), and let j be the first sufficiently late index with \(d_j\ge n^\alpha\). Require \(N\ge j+1\). For large n,
\[
       d_j=n^{\alpha+o(1)},\qquad
       g=C_*\frac{\log^2(2+d_j)}{d_j}=n^{-\alpha+o(1)}
                                                                  \tag{94}
\]
in physical units. Indeed \(d_{j-1}<n^\alpha\) eventually and \(l_{j-1}\le\log\log b_{j-1}\) late. Up to rounding, the old raw margin here is g. At fixed n all sufficiently fine meshes qualify. At simultaneous limits one needs the displayed level available, and room for the tubes. Then the independent-hole theorem (87) holds for this **joint** old experiment at probability at least \(1-e^{-kn/2}\) for all large n. All implicit constants are uniform in N and the number of tubes under these conditions. The new holes still remove actual raw field columns of fixed positive width. The old blocked section has no strip lacking data. This is a comparison for the true marginal of the specified coarse output, not for an effective Wilson action put in by hand at level j.

#### 41.1. What is local about these variables

By (R4) an output link for step \(i\to i-1\) is made by drawing the finite site tags independently given the input, drawing the finite bond tags independently given those tags and the input, computing a prediction, and multiplying it on the left by independent noise. The latter has density
\[
           Z_i^{-1}\exp[-\beta_i c_p(1-\tfrac12{\rm tr}\,v)]
\]
against Haar. Hence that density lies between \(e^{-2\beta_i c_p}\) and \(e^{2\beta_i c_p}\), using \(e^{-2\beta_i c_p}\le Z_i\le1\). Generate finite tags by independent uniform numbers and cumulative sums in fixed order. Use independent noise variables themselves for noise seeds. The prediction and tags read only within \(C(J(i)+5)/d_{i-1}\) physical units of the base, allowing both endpoints. These statements are just the factorization of the kernel, so sharing a site tag between adjacent predictions causes no additional independence assumption.

The full set of required fine links for each old coarse link, when all seeds are given, is contained in a ball about its base of physical radius
\[
        R_j\le C\sum_{i=j+1}^N (J(i)+5)/d_{i-1}
                         \le C'\log(2+d_j)/d_j .
\]
Indeed \(J(i+1)\le J(i)+1,\ J(0)\) is fixed, \(j=O(\log d_j)\), and \(d_{i-1}\ge3^{i-j-1}d_j\). Take \(C_*\) in (94) large so that \(R_j<g/100\), with room for lattice rounding. Also \(\beta_{j+1}\le2b_{j+1}=O(1+\log d_j)\). These are the only numerical estimates on the block construction used below.

Enlarge the old raw core to a central box of spatial depth at least g and \(|t|\le g/10\), retaining all links with both endpoints there. This is legitimate in (85): on the folded plates the height is at least \(g/2-O(1/a_0)\) up to the fixed cap, so all clearance estimates just decrease by fixed factors. We may also supply all exterior links needed at times \(|t|\le g/10\) that are outside the tubes and on the lateral boundaries. They are available on the new slab even on a hole. After simulating the enlarged experiment one can always project to the requested old section.

Declare a coarse link special if its fine read ball is not contained in the union of the supplied raw regions. Equivalently for the estimate one can mark every base within a sufficiently thick \(O(g)\) neighbourhood of the spatial boundary of a cube. The other coarse links are computable from the enlarged old data and seeds. All the fine links for a special prediction are inside that one tube or in the available slab exterior near it. Leave slack between tubes, for instance a fixed positive spacing. The number of special links at one tube is at most
\[
                  M_j\le C_r(g+d_j^{-1})d_j^3 .
\]
To see this count coarse bases between concentric cubes differing in radius by \(O(g+1/d_j)\), after including one coarse cell of rounding for volume comparison. There are three spatial directions. There is no factor for the total physical area of the wall elsewhere.

#### 41.2. Screening and the only price of the additional outputs

Generate independently of the field the seeds of **all steps**, except the last independent noise for each special link. The generated seeds may be given to the simulator privately, with the same law as in the old experiment. Fix them throughout the one-site proof. Also fix the needed raw exterior portion, which is available. A special prediction is now a Borel function of the central raw filling at that site and the available parameters. Conditional on this filling, all special outputs there have a joint density between \(\exp(\pm2\beta_{j+1}c_p M_j)\) against product Haar, meaning the two reciprocal bounds. The seeds fixed above do not include those last noises. Average over the free central links given the enlarged raw core and the pair x. The same bounds hold. As a result the joint density of enlarged raw core and special outputs against the reference for that core times Haar satisfies the bounds used in (89) with
\[
                 D_{\rm block}= D\exp(2\beta_{j+1}c_p M_j).         \tag{95}
\]
The exterior parameter does not include any hidden end link. No recorded V or other past observation enters the definition of the central output. Given x the output is separated from both arms. Fixing the seeds changes none of their Wilson laws.

There is a measurability issue, since the predictions need not be continuous in the fine fields. Here is a version of (90) that covers it. All densities are Borel by finite integration, normalizing at positive denominators. Take a countable list of step functions of J with values in \([1/D_{\rm block},D_{\rm block}]\), using rational cuts and rational values clipped to this interval in coordinate charts on each of the finitely many coin patterns. Their list is dense in bounded functions of this range for the \(L^1\) norm of product Haar on the reports. Indeed sets approximable in measure by the finite rectangle algebra contain it and are closed under complements and countable unions, by truncation to a finite union first. Approximate finitely many level sets of any bounded function. For fixed parameters and output u, the risk for any such function is continuous in y. The observation density and the numerator of \(b_y(j,u)\) are obtained by integrating continuous Wilson factors depending on y against bounded measurable functions independent of y. At fixed parameters on a finite compact lattice the variation in y is uniformly small by continuity of the Wilson factors and positivity of the integrated denominators. Densities of J are bounded uniformly over y at that mesh. Therefore the finite minimax proof of (89)–(90) first gives a single Borel rule with risk strictly below \(2D_{\rm block}e^{-kn}\) for all y, by taking the y net with smaller tolerance. Approximation by this countable family preserves the strict bound. Select the first member whose risk supremum over a fixed countable dense set of y is strictly below that bound. The selection is Borel jointly in u, the seeds and the other parameters. Continuity in y gives the claimed uniform risk. This argument also works for continuous predictions. It does not require any net in the space of arbitrary Borel functions of the pins.

Apply the normalization and the independent remainder construction. The nonspecial coarse links can now be computed from the raw outputs and the fixed seeds. The special links are among the generated outputs. Multiplication across different sites is legitimate conditional on the seeds and exterior: after fixing the shared seeds the sole unrevealed random factors besides the disjoint Wilson fillings are the independent final noises in the special lists. Average over the seeds to obtain precisely the original joint distribution. This proves (87) at the price (95). Since \(\log D_{\rm block}\le C_\epsilon n^{(2+\epsilon)\alpha+o(1)}+n^{2\alpha+o(1)}=o(n)\) for an allowed \(\epsilon\), (88) follows. One may include the deterministic transports of §40 as well by first taking their conditional density bounds and then the final noise bounds if the spacing conditions hold.

**Scope.** This step is at the original bare coupling throughout. The blocked variables are produced by the same conditional law as in the input, including the noise, with no fitting to the source. It does not show that the coarse section is a Markov separator for the fine field. Nor does exact recovery of its law prove that every continuum observable can be recovered to small *relative* prediction error. The gain is an increasing resolution with no gaps in the blocked report, coexisting with the fine observations and exact independent raw erasures at physical size.


### 42. An input which doubles without a new hypothesis

**PROVED.** Here is a precise recursion including the case of changing resolution. For a pair of n-step arms fix arbitrary tangential sides and take the **positive kernel before normalization**, with any nonzero finite positive measures on the entering and departing pairs of spatial pins, multiplied separately. Thus dependence within either pair is unrestricted. The product of the two measures is reweighted by the arm partition functions and normalized. This includes the start used in (89): the central filling weights the first pair and division by the fixed-y normalizer can be included in the last measure. Let \(c_n\) be the least uniform constant in
\[
 E\,{\rm sd}\big(E[f(X_0)\mid J,X_n]\mid J\big)
                          \le c_n\,{\rm sd}(f(X_0))                  \tag{96}
\]
for the arms oriented in the running direction, with the random bands of §39 and every square-integrable entering signal. The sides are parameters. Take the supremum also over admitted meshes with the same physical cell constants. The cuts here are numbered in running order, which in (89) is the reverse of (77). Then
\[
               c_1\le 1-k,\qquad c_{n+l}\le c_n c_l.               \tag{97}
\]
Indeed (83) gives the first assertion, starting without any previous reports. Integrating the last l intervals gives a positive weight just on the join, so (96) applies to the first n. Given their J, integrate the first n with their actual readings. This gives another finite entering measure on the pair at the join, while the departing measure is unaffected. Under it the input to the remaining block is exactly the first output forecast as a function on the pair. This is because the join pins separate the blocks and future coins are independent. Use (96) on that conditional law and average. These disintegrations work up to null sets and the resulting mixtures are integrable by conditional Jensen. The identification of the output with the new input proves the multiplication. A bound just on the raw information between fixed initial and final labels would not imply this statement.

To quantify one dyadic budget, fix any \(2\alpha<\lambda<1\) in (94), taking \((2+\epsilon)\alpha<\lambda\). For all sufficiently large n, \(8 D_{\rm block}(n)^4\le e^{C n^\lambda}\), also allowing the constant of §40. Let \(z_n=e^{C n^\lambda}c_n\). The proof of (89)–(91) works with \(c_n\) in place of \(e^{-kn}\), using a positive extra tolerance if \(c_n=0\). Alternatively use a propagated upper bound for \(c_n\), initialized by \(1-k>0\). We obtain
\[
 \boxed{\qquad
      z_{2n}\le e^{-C(2-2^\lambda)n^\lambda}z_n^2,\qquad
      \Pr(\text{intact})={z_n\over1+z_n}\ \text{suffices}.
       \qquad}                                                      \tag{98}
\]
Use the positive propagated upper bounds for a literal probability at every n. Thus one starts below one by going to a fixed large physical n, without assuming any input observable has a small expectation. The inequality is for the required *odds* of keeping a column. All the exact exterior comparisons persist under composition since they are implemented by kernels. If the number of available cells grows polynomially, even replacing the independent experiment by deterministic holes everywhere permits simulation in variation with error at most the count times the displayed intact probability. Indeed ignore the branch on which any site was intact and compare the mixture with its all-hole law. Exactness itself has no restriction on the count.

**PROVED, independent local test on the actual Wilson field.** For example take a time pair of full spatial sections as exterior and choose a gauge-invariant target such as any square-integrable function of all their traced plaquettes. Give them their ordinary marginal. The raw slab plus mask dominates the old experiment with the entire block section and the indicated raw links for its quadratic prediction, by (87). One can instead take the prediction of a far reading on those sections. There is no conditional independence between the two sections asserted here. If the source can be predicted mainly from the through-going lateral links, (98) imposes no large loss on its prediction. The price measured here is the extra access to the arms needed for exact reproduction. Its decrease should not be identified with a neutral energy eigenvalue.

### 43. Free light fails the new independent comparison

**PROVED.** I test precisely (87) with its old raw core still present and a *single* hole. An unbounded exterior tilt is allowed on both sides of this test. Fix any of the large n and small g above and the physical tube. The old observer can read every face of a small spatial ball in the middle. The new observer on a hole receives at most all links of the slab outside radius \(r/3\). Let the surrounding free real Maxwell box extend strictly beyond the whole slab and its spatial projection of interest, with exterior sources allowed beyond the time ends and on the outer boundary. One can take the slab as wide spatially as this box. Use the energy \(\frac12\|dA\|^2\) on real link potentials modulo gradients. The kernel of d on a contractible rectangular cell complex consists of gradients, by integration along paths, commuting coordinate steps across faces and cancelling opposite steps. Fix a tree gauge, first spanning the connected surviving slab. Thus reporting the raw survivor links in this gauge uses no hidden path. A gauge-invariant central reading uses only curls. The comparison below gives the intact branch even the entire field.

Here is a direct construction for this geometry. Choose a central closed four-ball wholly inside the channel with its equator in the old core, and a disjoint thick closed set comprising the spatial exterior of a slightly smaller channel for the slab duration with small time slack. Extend its spatial limits beyond the outer box. On their union prescribe the two-jets of \(P=(x_1^2-x_3^2)/2\) on the ball and zero elsewhere. The complementary open set in four-space is connected since the central channel opens beyond the time ends and the ball does not block it.

The harmonic polynomial approximation in §7.1 uses only these properties. To recall the proof, a continuous functional separating the desired jet from the closed span of harmonic polynomial jets in the sup norm exists in case of failure, by the extension argument there. Apply it in x to the jets of \(|x-y|^{-2}\). This gives a real analytic function off the closed union, by the uniformly convergent expansion of the inverse quadratic near each such y. For distant y its expansion in homogeneous x degrees converges with the two derivatives, and each homogeneous term is harmonic by equating degrees after applying the Laplacian. Thus the function vanishes first near infinity and then everywhere in the complement by connectedness. Cut off P smoothly in the channel, equal to P near the ball. Its negative Laplacian is supported in the complement. Convolution with \(|x|^{-2}/(2|S^3|)\) returns the cutoff function by two integrations by parts, as the small-sphere inward flux is one and the remaining boundary term is \(O(\text{radius})\). Integrating the annihilated jets now contradicts separation. This proves approximation to any tolerance \(\delta\).

On a lattice of mesh h adjust the chosen harmonic polynomial to an exactly discrete harmonic one converging coefficientwise at fixed degree. The scaled centred lattice Laplacian is \(\Delta+E_h\), with \(E_h=O(h^2)\) on polynomials, lowering degree by at least four. With J double integration in coordinate 1 with zero constants, \(R=J\sum_{k\ge0}(-\Delta_\perp J)^k\) is a right inverse of \(\Delta\), the sum terminating by transverse degree. Subtract \(R(1+E_hR)^{-1}E_h\) applied to the polynomial. The inverse is a finite series by degree. Call the result L. Use unscaled backward differences and take \(B=(\nabla_2^-L,-\nabla_1^-L,0,0)\). Its backward divergence is zero and \(d^*dB=0\) on interior links by expanding the plaquette sums. Hence the Gaussian shifted by \(vB\) has likelihood \(\exp(v\langle dB,dA\rangle-v^2\|dB\|^2/2)\) depending only on allowed exterior links and invariant under gradients. Its symmetric mixture with the negative shift gives an even likelihood. Both have ordinary conditional fillings in the tube.

For fine enough mesh the shift B on the surviving slab agrees there with a displacement of curl norm at most \(C\delta\): multiply by a smooth cutoff supported in the small-jet region, equal to one on the report. Link and curl magnitudes before cutoff are \(O(h\delta),O(h^2\delta)\) there, so the cutoff curl has the same second bound and there are \(O(h^{-4})\) faces. The gauge adjustment matches on the entire surviving slab by the choice of tree. Completing the square in energy-orthonormal coordinates gives affinity at least \(\exp[-C^2v^2\delta^2/8]\) for the observed shift versus zero, since only the projection off the observation kernel matters. Cauchy applied to the sum and difference of square roots bounds variation by the square root of one minus squared affinity. The symmetric mixture therefore has vanishing variation from zero there when \(v\delta\to0\).

On the thin old core take the absolute value of \(h\sum_x w(x)(dA)_{12}(x,0)\) with nonnegative smooth w of positive integral supported strictly inside the equator. The linear statistic has a shift under B bounded away from zero by the jet estimate and a Riemann sum. Its variance is bounded: first average over a small fixed time interval to obtain face coefficients \(O(h^2)\). Write the difference from that average by telescoping in time. The 124 cube identities express each increment by spatial differences of 14 and 24 curls. Moving the differences onto w gives again \(O(h^2)\) coefficients, since each time step has weight at most one. The squared coefficient sum is bounded, and the curls are standard Gaussian projected on their linear range. Thus with \(\delta\le v^{-2}\), \(v\to\infty\) and sufficiently fine meshes, the absolute statistic distinguishes the two laws with error tending to zero by the variance bound.

With a fair sign label for the unshifted versus the symmetric mixture law, its squared prediction tends to one on the old reading and to zero on the hole. Indeed the mean absolute posterior sign is the total variation distance. If a literal exterior function is required take the sign's posterior mean given the exterior, which has identical forecasts by ordinary conditional filling. Under an independent mask of fixed probability p the upper limit on the new prediction square is at most \(1-p\). This contradicts (87) for every \(p>0\). The shift amplitudes can be very large, and the mesh can depend on n and the shift. This is a failure of the stated uniform experiment for a neutral even reading of noncompact light. It uses no assumption about a Maxwell version of the blocking map, since the old **raw** core alone suffices. The test does not exclude a separate critical compact component.


### 44. What is left on the sides?

#### 44.1. Exact holes with just tangential surfaces and the unpunctured parts of the ends

**PROVED for §§39–40.** On a hole one may replace the whole observation inside the outer tube by the following short list of types of links:

* the outer tangential sides S and the tangential sides \(S'\) at spatial radius \(r/2\), throughout the slab,
* the tangential links of the two time caps in the closed spatial annulus between them.

Choose \(w<r/4\) throughout. These lists determine the boundary of the four-dimensional annulus over the slab. Conditional on this boundary its free field has the ordinary Wilson law independently of the remaining field, including the unknown central parts of the end pins y. Assign each annular face to the annulus and each boundary face just once to check this by factorization. Thus one may privately draw the annular field, use it for all V bands, and carry out the algorithm of §39. This produces exactly the same output law given the exterior. It does not require any access to the actual free annulus on that site. The time caps outside the inner tube are important. The blocked version additionally needs the small set of already specified **exterior** links for special predictions. No disclosure of a stopping depth is necessary in these exact comparisons. Nothing here claims that the generated central section has been coupled to match the actual \(S'\) after omitting \(S'\) from the old report.

#### 44.2. True posterior for an arbitrary square-integrable reading, with only one straight side

**PROVED under §9.** There is also a result for the actual joint law, with no generated readings and no two extra time caps. In one ordinary periodic Wilson law take the closed tubes of §31, a fixed central U with free margin, and \(Y_n\) the *whole* field at all times beyond \(\pm ns\), including both spatial cuts and all spatial positions. Let G be any square-integrable real function of \(Y_n\). Choose a radius uniformly in the integer link radii in \([R,2R]\), independently of the field. Use only the tangential side \(S_r\) around the time circle. Fix
\[
           0<\alpha<1/3,\qquad \alpha<\nu<1/2,\qquad
           R_{\min}\le R\le(\log n)^\alpha .
\]
Use embedded tubes, time cuts before wraparound, s sufficiently large to leave a buffer at U. Then
\[
 \boxed{\quad {\rm avg}_r E|E[G\mid S_r,U]-E[G\mid S_r]|^2
               \le C_\nu(\log n)^{-\nu}\operatorname{Var}(G). \quad} \tag{99}
\]
This includes sources of unbounded fourth norm without an entropy bound on \(G^2\). One common random observer works for all G. The supremum over G is **outside** the average over r. The simultaneous deterministic radius for mutual information in (67) is a different conclusion.

**Proof.** Write \(C_r^{\rm out}\) for the closed exterior of the tube including the tangential side. At fixed r the conditional inside and outside fields are independent given \(S_r\). In particular the change from adding U when starting at \(S_r\) is the conditional average given \(S_r,U\) of the change when starting at \(C_r^{\rm out}\). To see this, \(E[E(G\mid C_r^{\rm out})\mid S_r,U]=E(G\mid S_r)\) by that independence. Squaring and averaging costs at most the latter change. This reasoning also covers a G that uses both inside and outside data jointly.

Given the exterior, run (77) on the two arms to a free neighbourhood of U, using \(n-1\) intervals, with \(w=R/(\log n)^\nu\) and \(w<r/4\) for large n. The arbitrary end prior and the dependence of G on exterior information are allowed. The free buffer at U gives fixed H. The proposal price in §31.1 uses \(P=2+r^3+(r/w)^2\) if \(a_0 w\) is sufficiently large. To see the scaling, cap the Whitney depths of §38.1 at a small fixed physical length. The flat section needs \(O(1+r^3)\) cells at the cap and \(O((r/w)^2)\) below it by the depth-layer count. At smaller \(a_0w\) use no band and the Haar last layer with \(P=2+r^3+(ra_0)^2\). The proof of §38.2 uses only bounded reference cubes and \(O(P)\) cells, with \(M\) replaced by \(\sqrt P\) up to a fixed minimum. In both cases \(T\le\exp(C_\epsilon P^{1+\epsilon})\) for every small fixed \(\epsilon>0\). Since \(P\le C(1+(\log n)^{3\alpha}+(\log n)^{2\nu})\), take \(\max(3\alpha,2\nu)(1+\epsilon)<1\). Thus the right side of (77) averaged over exterior is at most \(C n^{-1/2}\operatorname{Var}G\) eventually. The conditional variance on the right was averaged just once.

For the remaining term let \(F(r)=\operatorname{Var}E[G\mid C_r^{\rm out}]\). It decreases with r, between zero and \(\operatorname{Var}G\). On the band branch all prefix observations use links in \(C_{r-h}^{\rm out}\) for \(h=\lceil a_0 w\rceil/a_0\le2w\), and independent coins. On the other branch take \(h=0\). Inserting the prefix before revealing U, the gain from U alone over the closed exterior is at most the sum of the gain from the prefix and the gain from U after the prefix, by nesting projections. The former is at most \(F(r-h)-F(r)\). Summing over r cancels all but at most \(h a_0\) terms at each end, giving at most \(C(w/R)\operatorname{Var}G\) after averaging. This proves (99). In particular one has a bound on the true conditional posterior even though conditioning on *more* unused fields in the squared difference would have been unjustified.

**FAILED for the unconditioned neutral transfer.** Both the exact experiment and (99) still allow a large common prediction from the side. This is a genuine limitation of the quantity bounded, independent of how accurately one simulates the rest.


### 45. A relative error that survives end reweighting

**PROVED.** A useful output of the same step applies even to end weights which are far from products. It concerns the actual bands J in §39 before passing to the smaller public lists of §44.1. For the exact old variable u of one tube, let \(P_y\) denote the true joint law of J and u at fixed pins and write
\[
                    R_y(dj,du)=P_y(dj) K(j,u)\rho(du).
\]
Use any of the three prices D of §§39–41. Then for **every** nonnegative measurable function W of the pins and the central output,
\[
 \boxed{\quad \int W(y,u)\,|dP_y-dR_y|
                     \le 4D^4 c_n\int W(y,u)\,dP_y .\quad}         \tag{100}
\]
Here use a positive propagated bound on \(c_n\) as in (98). The modulus on the left is taken **before** integrating the observed j. The constants are uniform also in all external parameters fixed before generating J, including any independent seeds treated as in §41.

Indeed (90) and the mass normalization calculation give
\[
   E_y|b_y(J,u)-K(J,u)|\le 2D(1+D^2)c_n
                               \le4D^4 c_n b_y(u).
\]
Integrate against \(W(y,u)\rho(du)\). This proves (100). For an arbitrary measure on y and such a W with true weighted mass Z finite and positive, the two weighted laws after separate normalization are at total variation distance at most \(4D^4c_n\). To check this, put \(\delta=4D^4 c_n\). Their original masses differ by at most \(\delta Z\). Dividing both by Z costs at most \(\delta\) in integrated absolute difference, and changing the second normalization costs at most another \(\delta\). Both densities are positive wherever the same weight is positive. For literal point pins u the pointwise calculation gives the same bound on the law of J with the pin, compared to \(P_y(dj)\) tilted by \(K(j,u)\) and normalized. At Borel coordinates this refers to the specified density versions. Thus one may also glue new positive exterior weights at the two ends and the middle without a reciprocal probability price for the selected event. A weight which tests *the observed bands j as well* is not justified by (100).

For many tubes, fix their exterior and the seeds as before and allow a single nonnegative weight depending simultaneously on the vector of outputs. The integral in j at each such vector of the product difference is bounded by \(\prod_i(1+\delta_i)-1\) times the true density at that vector. Expand each simulated density as the true one plus a difference. Integrate absolute values of all nonempty subset terms over the independent j's and use the pointwise bound just proved. The weighted variation statement follows by the same normalization. This is an **approximation** joint with J. In contrast the exact mixture of §39.3 has no count factor but only reproduces the old outputs with the exterior. In (100) the product formula charges each tube once and is small for polynomially many tubes at (98).


### 46. Next decision and sources

**FAILED for one remaining inference.** Even the estimate with the absolute value in (100) is integrated against the band law, and the numerator W is not allowed to depend on that law's realized band links. In trying to apply it recursively across a transverse join, the next opening can expose exactly the bands of the previous one. That use would change (100). Section 33 is a concrete warning. The dyadic rule (97) instead propagates along the arms with the existing history already included.

**GUESS for continuation.** There is a more specific way to try for complete fine walls than making the margin in (85) smaller. At one tube and fixed sides, keep a time-zero collar v which the hole can actually read, extending inward from the side but well short of the removed column. Let u be the remaining raw middle. Given the pair x one pitch from the middle, write the positive joint density \(p_x(v)p_x(u\mid v)\). The law of x under this conditioning on v is an allowed entering weight in (96), by separation. The useful new calculation would replace a worst-case bound on \(p_x(u\mid v)\) by an *integrated* one-sided domination for the simulation, retaining v. A difficulty is that rare v can occur precisely where the simulation has to supply an extremely unlikely u. The average in (90) cannot simply be taken over v if the output must copy v. Try allowing v to change too, first with two alternative locations for the interface between copied and simulated links. For the gap itself, I would give greater priority to controlling a signal in the remaining side observations, for example by analyzing the transfer between two nonintersecting copies of the annular report of §44.1 with both of their time caps accounted for. There is no proof that either step can be made.

**ARGUED, checks and limits.** This continuation wrote §§35–46, the current summary and [work/Wall.lean](work/Wall.lean). The Lean file is an **unrun draft** of finite inequalities for the median, accumulated variation, block crossing, product bound, normalization, independent mixtures and doubling. No kernel verification of any new theorem. No numerical or Monte Carlo evidence was used. No new review of the earlier authors' RG derivations, release compilation or independent verification of the previous sessions. The one-step hypotheses are used conditionally. The original digest list is single-space delimited, which the local checksum command did not accept. A direct script reading that list found agreement except for the push index, which was not an input in this continuation. No changes to the record. The hypothetical prompt is my own, with no endorsement or quotation implied.

### Sources and reading boundaries through session 4

**CITED, outside source.** Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), §4 p. 6, last two paragraphs before §5 defining the spectral condition, finiteness and the existence-and-gap problem. Read directly for the goal. No other outside paper supplied a statement or idea by direct or secondhand reading. The probability, separation-of-convex-sets, elementary group, harmonic approximation and Gaussian arguments used here are given in the text. No claim on developments outside the supplied record is needed.

**CITED, supplied record.** The bibliographic and reading boundaries in §§12,22 and the source list after §34 remain part of this list for the earlier work. The present continuation used the following.

* Claude Opus 5.6 and the contributors identified there, [Unwinding, (K-unif) and the mass gap](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L433), directly read §4.4 calendar and (I0)–(I6), interlacing in Step 1, [§4.5](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L668) definition and S′ with (I7), [Appendix F.1 and F.2](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L1895) including the extra-output remark and (F.1)–(F.6), [D.1 (R1)](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L1216) and [(R4)](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L1246). Used for the one-step premises, the projected comparison and the actual block outputs. For the existence and properties of that chain my knowledge here is through this record. In particular the source behind (R4), OpenAI, [November Yang–Mills release](_releases/OpenAI-YM-20261104/README.md), RG/Block lines 31–74,118,141 and History lines 79–82,214–218 as identified at D.1, was not independently compiled or checked by me. I do not use a purported result of that release about a mass gap.
* Astra, [The tools that came after the sweeps, tried on the field](drafts/push/2755.md#L148), §§26.1–26.2 on the tested lists, [§33.1](drafts/push/2755.md#L307) for the deviation calculation, [§§35–38](drafts/push/2755.md#L454) for the source weight, (140) and the obstruction at (143). These passages and the geometry at §29 were consulted directly. I used the unweighted mechanism behind (120)–(121), rederived in §37.1. The approximation argument for light is that of §§7,16,21,30 of this file. The earlier use of Astra, [What to try next: a fresh look](drafts/push/2752.md), §§37–38, was for the problem setting, with no equation imported into the new proofs. No library result is used as a premise.

