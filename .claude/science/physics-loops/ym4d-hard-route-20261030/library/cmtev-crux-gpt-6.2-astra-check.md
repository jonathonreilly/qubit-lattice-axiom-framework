Provenance (lead): grok-4.7 --reasoning-effort xhigh, laptop grok CLI, 2026-12-10, FINISH row 2420; copied unchanged from ~/ym4d-lead/grok-check-crux-astra/check.md (home and tmp paths masked); not an audit.

# Check of row 2417 (cmtev-crux-gpt-6.2-astra)

Provenance: Grok 4.7, reasoning effort xhigh (FINISH row 2420: `grok-4.7 --reasoning-effort xhigh`), lane commit 78e5722c42ee1c0e0fd25e6e4e25fc01da2bc47e (branch lead-wmix; Physics origin/main 8b11ae2bb95e641494fe75ed83d108ee712fa3a9), not an audit.

The note under test is `library/cmtev-crux-gpt-6.2-astra.md`. Its own provenance line says gpt-6.2-astra, max effort, commit `747eddd26567119ab8a8d0855ace235d064e1a45`, not an audit. No earlier check of row 2417 was read. Row 2420 is this check.

## Orientation

Read from Physics `origin/main` `8b11ae2`: local `AGENTS.md`, `origin/ai/execution:AGENTS.md`, `docs/ai_methodology/SCIENCE_WORKFLOW.md`, and `.claude/commands/framework-refresher.md`. `docs/audit/data/axiom_premise_nodes.json` has no `minimal_axioms` object, so there was no memo path to open. This check adds no physical axiom. Authorities used: the crux note, `committee/V-opus/brief-crux.txt`, `library/cmtev-contract-r8.md` section 0 (including the definitions of Reduction and Strictly weaker at lines 49–50), FINISH rules 13(d) and 14, `GapChain/SeedStatement.lean` lines 24–37, `SeedConsumer.lean` lines 130–139, `Stage0.lean` lines 150–151, 243 and 305–309, and `CampaignArch.lean` lines 40–62. The cited surface count was read at `library/gap-w-astra62.md` lines 83–88.

## Verdicts on the named claims

**(5), the cancellation on every fixed aligned SA side: HOLDS.**

**(8), the interacting exterior extension: HOLDS.**

**(9)–(10), the full electric twist as a restoration cost on \(O(D^2(\log D)^2)\) plaquettes: HOLDS.**

**Five Lean tests: HOLDS.**

**(1), absolute values: HOLDS as a failure of that bound.** It rejects only that bound.

**Thinning the Wilson weights in order to enter (8): HOLDS as a failure of that split.** It rejects only that split.

**(12) is equivalent to `SeedSA`, hence to the SA seed used by rows 2344 and 2348.** It is not strictly weaker. The row earns credit at scope. It does not earn progress.

No negative result in the note rejects more than the exact statement it tests.

The first unproved step is (12).

## What was replayed

The standalone source in the note, SHA-256 `9d5ba51b0df99f4d35fb692ac9d3d6a615644f23e4344d4669d7552a3e2ecc76`, matches the file replayed in the r2420 scratch folder byte for byte. It contains `decide` only. It contains neither `sorry` nor `native_decide`. Launch was with free memory at 71 percent, above the 40 percent bar. The kernel was Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, one worker, 4000 MB. Exit code 0. The axiom output, verbatim:

```text
'CruxV.small_geometry' does not depend on any axioms
'CruxV.covered_geometry' does not depend on any axioms
'CruxV.toy_center' does not depend on any axioms
'CruxV.four_sites' does not depend on any axioms
'CruxV.seam_geometry' does not depend on any axioms
```

`small_geometry` is one transverse 4-cycle extruded along a circle of length 3, area 12. `covered_geometry` is eight such cycles on the side-6 cover, each of area 24. `toy_center` is the rational identity \((2^{12})^{16}=(2^{24})^8=2^{192}\) and the strict positivity of the disjoint-copy centering against the cover value \((2^{24}+1)^8\). `four_sites` is \((2-1)^4=1\), \((3+1)^4=256\), \((4+1)^4=625\), and \(256\cdot 4^4=65536>50625=625\cdot 3^4\), i.e. \(1/16\), \(256/81\), \(625/256\), with the adjoint sum strictly above the repeated-doublet sum. `seam_geometry` is the \(3^4\) incidence test: 27 joins, 27 twist faces, all retained, 54 deleted, and two retained line faces at each join. These are the five finite statements. The kernel checked those statements. It did not check (1), (5), (8), (9) or (10).

## Constants re-derived

**Coupling on the family. CITED, then used as \(\beta\asymp\log D\).** `CampaignArch.lean` lines 56–62 state that `betaAt(L,M,k,g₀)/(k\log L)` converges on the whole sequence to \(11/(3\pi^2)\), by the subsequence-extraction lemma applied to every infinite set of cutoffs. With \(D=r L^k\), \(\log D=\log r+k\log L\), so \(\beta/\log D\to 11/(3\pi^2)\). The crux uses this on every late \(k\), which is what that theorem says. This check did not replay that file.

**Haar and Bessel ratio. PROVED.** Class density \(2\sin^2\theta/\pi\) on \([0,\pi]\). For \(\beta\ge 1\) and \(n\ge 1\), under the density proportional to \(e^{\beta x}(1-x^2)^{n-1/2}\) on \((-1,1)\), integration of the derivative of \(e^{\beta x}(1-x^2)^{n+1/2}\) gives \((2n+1)u_n=\beta\,\mathbb E(1-x^2)\) with \(u_n=\mathbb E[x]\). Then \(\mathbb E(1-x^2)\le 1-u_n^2\), so \(1-u_n\ge a/(2a+\beta)\) with \(a=n+1/2\). For \(a\ge 3/2\) and \(\beta\ge 1\), \(6a/(8a-3)\le 1\), hence \(1-u_n\ge 3/(8\beta)\). Therefore \(a_d\le q^{d-1}\) with \(q=\exp[-3/(8\beta)]\). The same identity on the circle, now with \(a=n+1/2\ge 1/2\), gives \(I_{n+1}/I_n\le\exp[-1/(4\beta)]\).

**Square map. PROVED.** Folding \(\theta\mapsto 2\theta\) into \([0,\pi]\) pushes the class density to \((2/\pi)\sin^2(\phi/2)\,d\phi\). Dividing by the Haar class density gives \(\rho(v)=1/[2(1+x(v))]\). Thus \(\rho(I)=1/4\) and \(\int\rho=1\). For fixed finite convolution power, \(H_P\to 1/4\) and \(a_d\to 1\). The cap \(\theta\le(1+\beta)^{-1/2}\) has Haar mass at least a constant times \((1+\beta)^{-3/2}\) and \(w\ge e^{-1/2}\) there, so \(K=1/c\le C(1+\beta)^{3/2}\).

**Surface factor. PROVED, with one cited integer.** \(\chi_d(-U)=(-1)^{d-1}\chi_d(U)\). The frequencies of \(\chi_d(g^2)\) are \(2(d-1-2i)\theta\). Against \(2\sin^2\theta/\pi\), the constant term integrates to 1 and the frequency-\(\pm 2\) pair integrates to \(-1\), so \(\int R_d(g^2)\,dg=(\varepsilon_d/d)I\) with \(\varepsilon_d=(-1)^{d-1}\). A torus has Euler characteristic 0, so its masked integral is \(\sum_d a_d^F\). Each crosscap multiplies by \(\varepsilon_d/d\) and by \(a_d\) to the power of the added faces. Row 1127 lines 86–88 state a projective plane of \(32+4\) band squares and \(4+16+32\) cap squares, total 88, and net \(F=n^2+94\). The arithmetic \(88-2+8=94\) checks. This check did not re-tile that Möbius band square by square. Every limit below uses only that the number of added faces is a fixed finite integer. Replacing 94 by any other fixed positive integer leaves \(\log(4/3)\) and the shape of (3) unchanged.

**Fold weights. PROVED.** Let \(Z_j\) be the partition function of a 4-torus with \(j\) sides equal to \(2D\) and the others equal to \(D\). Then
\[
\sum_{j=0}^{3} 2^{3-j}\bigl(2\log Z_j-\log Z_{j+1}\bigr)=16\log Z_0-\log Z_4.
\]
The weights are \(8,4,2,1\) and sum to 15. With \(\theta\ge 0\), the summand is at most \(2\log(1+\theta_j(D))\).

**Electric Fourier identity. PROVED.** For the \((\mathbb Z/2)^3\) action, \(\frac18\sum_v Z^v\) is the neutral trace. The top eigenvalue is simple and neutral because the Wilson kernel is strictly positive, so Perron–Frobenius supplies a positive eigenfunction and every central sign preserves it. Hence \(1+\theta=(1+\theta^{\mathrm{neu}})/\bar z\).

## (1), absolute values

**PROVED.** The bound fails on the late SA ray, and only that bound fails.

The base surface is a longitudinal circle times the boundary of a unit square, so \(F=4D\). In the connected 16-sheet cover the longitudinal loop is the only sheet-changing cycle, and the total lifted area is \(16F\). The preimage is eight tori of area \(2F\). On the side-3 model the kernel count is 12 faces downstairs and eight components of 24 upstairs.

With \(u=H(F)^{16}\) and \(v=H(2F)^8\), the guard-empty observable \(O=\mathbf 1_{\mathrm{guard\ empty}}(\mathbf 1_{\mathrm{hit}}-1+1/v)\) integrates to \(u/v-1\) on the disconnected cover and to 0 on the connected cover. Since \(0\le a_d\le 1\), \(H(2F)\le H(F)\), so \(u/v-1\ge H(F)^8-1\ge 8a_2^F=8a_2^{4D}\).

A fixed projective plane has nonempty proper subsets of integral zero. Sixteen copies have signed hit weight \(\alpha=H_P^{16}-1\). Eventually \(H_P\to 1/4\), so \(-\alpha\ge 1/2\). Packing \(m\ge c_1 D^4\) translates with disjoint guards, and expanding \(\prod(1-2\mathbf 1_{E_i})\), gives
\[
\sum_A|\nu(A)|\ge 8a_2^{4D}K^{-16 q_T}\bigl(1+2|\alpha|K^{-16 q_0}\bigr)^m,
\]
with \(q_T\le 24F\) and \(q_0\le 24 m_0\). The test function is bounded by 1, because each factor \(1-2\mathbf 1_E\) is \(\pm 1\) and \(0<1/v\le 1\). Each removed plaquette obeys \(f\le K\), so restoring it costs at most \(K\). The exponent 24 is \((3/2)\cdot 16\): \(K\le C(1+\beta)^{3/2}\) raised to \(16 q_0\). Eventually \(a_2\ge 1/2\), and
\[
\log(\mathrm{RHS})\ge c_2 D^4(1+\beta)^{-24 q_0}-C_2 D\log(2+\beta).
\]
On \(\beta=O(\log D)\) this tends to infinity. So no bound \(\sum|\nu|\le 1-e^{-1/100}\) holds on the late tail.

The total mass is \(\sum\nu=1-e^{-\Phi_2}\). A large \(\ell^1\) norm leaves that mass free. (1) is a counterexample to the absolute-value test on this support space. It is not a counterexample to \(\Phi_2\le 1/100\).

## (2) and (3), signed subsums

**PROVED, at the scope written: one explicit class of surfaces, not the full fold and not the full twist.**

The polygon has \(s\asymp D^4\) disjoint surgery sites and \(F/s\to h_0^2\) with \(h_0=8(R+1)\). The Möbius inversion on a degree-2 connected surface keeps only the full face set. The resulting
\[
H_j=1+\sum_{d\ge 2}a_d^F(\varepsilon_d a_d^{94}/d)^j
\]
is the torus-plus-\(j\)-crosscaps formula. The adjoint, \(d=3\), \(\varepsilon_3=1\), contributes \(a_3^F(1+a_3^{94}/3)^s\). Since \(a_3\to 1\) and \(F/s\) stays bounded, its logarithm is \(s[\log(4/3)+o(1)]\). Odd \(d\ge 3\) contributes at most \(4/3\) per site. Even \(d\) contributes at most 1. For a word of length at least 2, \(|t_*|\le 1/4\), and the resummed nonlinear terms are at most \((5/4)^s\). The cover logarithm is at most \((17/16)^s\). Both bases are strictly below \(4/3\), so
\[
s^{-1}\log W_D\to\log(4/3)
\]
and \(W_D>0\) eventually. This is a subsum of the logarithmic fold.

For (3), a word of cost \(n=\sum(d_i-1)\) numbers at most \(2^{n-1}\) compositions, with \(b_*\le\exp[-3Fn/(8\beta)]\) and \(\prod d_i\le 2^n\). The tail \(n\ge\lfloor(\log_2\beta)/2\rfloor\) is at most \(C\exp[-c F\log\beta/\beta]\). Short words with \(A_*<1/2\) cost at most \(2^{-F}\). Short words with \(A_*\ge 1/2\) obey \((1-|t_*|)^s\le\exp[-2^{-94}s/\sqrt\beta]\). With \(s\asymp D^4\) and \(\beta\asymp\log D\), all three are absorbed by
\[
|V_D|\le C\exp\Bigl[-c_3 D^4\frac{\log\log D}{\log D}\Bigr].
\]
The logarithm is natural: it is the logarithm in \(\exp[-3/(8\beta)]\). This pays the indicated subsum of one twist. It does not pay \(-\log z_v\).

## (5), the cancellation

**PROVED.**

The four rim links are the only links shared by each patch and the punctured torus. Vertex gauges reduce a connected four-link rim to one holonomy, so the integrated patch is a central function \(K_i\). Its character multipliers satisfy \(b_{i,1}=1\) and \(|b_{i,d}|\le 1\). Finite Möbius inversion on the faces of \(G\) reduces the interval sum to the full punctured torus plus every patch. A proper subset of the punctured torus forces the trivial character along a dual path, and that term has logarithmic difference zero. The surviving term is
\[
16\log\Bigl(1+\sum_{d\ge 2}z_d\Bigr)-4\log\Bigl(1+\sum_{d\ge 2}z_d^4\Bigr).
\]
The coefficient 4 is the number of components upstairs: the deck group has order 16 and the two sheet-changing cycles generate a subgroup of order 4. Each component is a degree-4 cover, which produces the fourth power. Since \(F-s\asymp D^4\) (because \(F/s\to h_0^2\ge 64\)) and \(F/\beta\to\infty\),
\[
\sum_{d\ge 2}|z_d|\le q^{F-s}/(1-q^{F-s})\to 0.
\]
For \(|x|\le 1/2\), \(|\log(1+x)|\le 2|x|\). Therefore the whole interval sums to at most \(C\exp[-c_4 D^4/\log D]\). The \(2^s\) surfaces of (2) sit inside the interval, so the other supports in the interval sum to \(-W_D\) plus that error. The identity is at the original Wilson weight.

The two-rim annulus is a separate **PROVED** local fact. \(K_{\mathrm{ann}}(g,h)=\int f^{*4}(g u h^{-1} u^{-1})\,du\) has Haar marginals, while
\[
\int\!\!\int K_{\mathrm{ann}}(g,h)\chi_d(g)\chi_d(h)\,dg\,dh=a_d^4\to 1
\]
for every \(d\ge 2\). Replacing that patch by the product of its marginals kills a correlation that tends to 1. That is a failure of the replacement. It gives no lower bound on a four-dimensional excitation.

## (8), interacting exterior

**PROVED.** One explicit sufficient choice is \(c_5=1/240\), \(c_6=3/32\), \(C=1\): if \(m\log(2m)\le b/(240\beta)\) and \(\beta\ge 1\), then the interval sum is at most \(\exp[-3b/(32\beta)]\). The note claims existence of some positive constants. These values meet that claim.

A spanning tree of the face-adjacency graph has one link per tree edge, shared by exactly two faces of \(B\). An exterior plaquette that uses the link erases that edge. Each surviving component is a disk. Conditioning on every other link and integrating a leaf convolves the component to \(f^{*b_i}(U_i)\), or to the constant 1 if any face in the component is replaced by 1. Upstairs, unique path lifting gives sixteen disjoint disks.

The character bound gives \(\|f^{*b_i}-1\|_\infty\le\sum_{n\ge 1}(n+1)^2 e^{-a b_i n}\) with \(a=3/(8\beta)\). The sum equals \(r(4-3r+r^2)/(1-r)^3\) at \(r=e^{-a b_i}\). On \(r\le e^{-1}\) the coefficient is at most \(12.003\), so the sum is at most \(13 e^{-a b_i}\). For sixteen factors and \(a b_i\ge\log 26\), the product deviates from 1 by at most \(91082\,e^{-a b_i}\).

Call a component long when \(a b_i\ge 2\log(1000(m+1))\). On the polydisk \(|z_i|\le 1/(8m\eta_i)\), the long deviation product stays inside \(|w-1|\le e^{1/8}-1\). The logarithm is analytic there and bounded by 1. Cauchy's formula on radius \(R_i-1\) bounds the mixed difference by \(\prod(R_i-1)^{-1}\). Summing the at most \(2^m\) short patterns produces an error \(O(m\log(2m))\) in the exponent of \(e^{-ab}\). The coefficient \(1/240\) absorbs that error into half of \(ab=3b/(8\beta)\), and it also forces at least one long component. The same bound applies to each logarithm in the fold and to \(g_v\). The factor 20 in front of the exponential is absorbed once \(b/\beta\ge 240\log 2\), which the hypothesis gives.

On the SA ray, \(b=F-s\asymp D^4\) and \(\beta\asymp\log D\). Any \(m\le c D^4/(\log D)^2\) with \(c\) small enough satisfies the hypothesis. Exterior faces that avoid the surviving tree links are unrestricted and may sit at the full Wilson weight.

**The thinning test. PROVED, and only this split fails.** Write \(w=e^{-2\beta}+(w-e^{-2\beta})\). The constant piece has conditional probability \(e^{-\beta(1+x)}\). The cap of radius \(\beta^{-1/2}\) gives \(\log Z\ge -C D^4\log(2+\beta)\). The probability of \(\varepsilon D^4\) negative-trace plaquettes is at most \(\exp[-\varepsilon\beta D^4+C D^4\log(2+\beta)]\). Among nonnegative-trace plaquettes the expected number of constant labels is at most \(6D^4 e^{-\beta}\). Thus the constant-label density tends to 0 in probability. Each link meets 6 plaquettes, so a tree link has 4 exterior plaquettes. Each constant face has 4 links and covers at most 4 joins. Hence at most \(4N_0\) joins survive, \(m/b\to 1\) in probability, and the hypothesis of (8) fails for this split. A smaller nonnegative constant piece only lowers the number of survivors. This is a failure of this restoration. (8) itself stands, and the seed is untouched.

## (9) and (10)

**PROVED.**

Set \(\ell=\lceil(8\beta/3)(p+3)\log D\rceil\). Then \(3\ell/(8\beta)\ge(p+3)\log D\), so \(\|f^{*\ell}-1\|_\infty\le C D^{-p-3}\). The same bound holds for \(f^{*\ell}(-{\cdot})\), because \(|\varepsilon_d a_d^\ell|=a_d^\ell\).

Place one temporal stack for each spatial direction on its own time slice. Changing the sign of every spatial \(i\)-link based at \(x_i=0\) on the intermediate time slices flips an even number of links on every spatial plaquette: a plaquette in an \(i\)-plane based at \(x_i=0\) contains two such links, and a plaquette that crosses the periodic seam contains none. Only the temporal \(0i\) plaquettes at the two ends of the interval change. The slice stack is a legitimate picture of the physical twist.

At each transverse position, keep a line of \(\ell\) successive \(0i\) faces and delete the other temporal plaquettes on the joining temporal links. There are four such plaquettes per join. With \(A_i=\prod_{h\neq i}n_h\le(2D)^2\) and three directions, \(\sum A_i\le 12 D^2\), so the deletion has size at most \(48\ell D^2\). Since \(\beta\sim(11/(3\pi^2))\log D\), one has \(\ell=O_p((\log D)^2)\) and the deletion is \(O_p(D^2(\log D)^2)\). Reflecting the deleted set across time at most doubles the count. Every twist face is kept. A positive-density set of coordinate \(0i\)-tori remains intact and meets the twist stack once, so the masked twist is topologically nontrivial.

Conditioning on all links outside the joins, the line integrates to \(f^{*\ell}(\pm g)\). Each factor lies in \([1-\eta,1+\eta]\). The product of at most \(12 D^2\) ratios is \(1+O(D^{-p-1})\), uniformly in the exterior. Therefore \(|\log\tilde z_{j,v}|\le C_p D^{-p}\).

Restoring the deleted plaquettes multiplies by the ratio \(A_{j,v}\) of their Wilson weights. Because every \(\tilde z_{j,v}\) lies in \([e^{-\varepsilon},e^{\varepsilon}]\) with the same \(\varepsilon\),
\[
|\log\bar z_j-\log\bar A_j|\le C_p D^{-p}.
\]
That is (10). The elementary bound \(e^{-2\beta|J|}\le W_J\le 1\) costs \(2\beta|J|\) in the logarithm and does not fit a fixed entrance budget. The note says so.

The masked charged fraction equals \(1-\frac18\sum_v\tilde z_{j,v}\) by the same finite Fourier identity, and is \(O(D^{-p})\). This is a bound on the masked lattice. The physical neutral trace is not bounded here.

**(11) implies the seed. PROVED as an implication. The hypothesis is open.** From \(1+\theta=(1+\theta^{\mathrm{neu}})/\bar z\) and (10),
\[
\log(1+\theta_j)\le\log(1+\theta_j^{\mathrm{neu}})-\log\bar A_j+\varepsilon.
\]
Summing the weights costs \(15\varepsilon\). Once \(15 C_p D^{-p}\le 1/1000\),
\[
\sum_j w_j\log(1+\theta_j)\le 1/250+1/1000=1/200.
\]
The fold upper bound then gives \(\Phi_2\le 2\cdot(1/200)=1/100\). Both the restoration cost and \(\theta^{\mathrm{neu}}\) in (11) are unproved. An upper bound on the seam at physical size is still an upper bound on the twist free energy, up to the error in (9).

## (12) against SeedSA

**PROVED: (12) is equivalent to `SeedSA`. It is not strictly weaker. The comparison is not open.**

`SeedStatement.lean` lines 26–37 define
\[
\mathrm{Phi2}(\beta,D)=16\log Z(D^4)-\log Z((2D)^4),
\]
and `SeedSA L M g₀ r` as the statement that
\[
\mathrm{Phi2}(\mathrm{betaAt}(L,M,k,g_0), r L^k)\le 1/100
\]
for infinitely many \(k\). Row 2344 states this, and the consumer `su2_fixed_observable_gap_of_seed` (lines 133–138) takes this entrance as its hypothesis. That is the E(r) of those rows: the entrance at the aligned side \(D=r L^k\), not at an unspecified smaller side.

In the note, \(P_D\) is the sum of the logarithmic Möbius coefficients \(d(S)\) over \(B\subseteq S\subseteq B\cup G\), and \(R_D\) is the sum over every other support. Finite inclusion-exclusion gives \(\Phi_2(D;\beta)=P_D+R_D\) exactly, at every \(D\) for which the patches fit. Therefore
\[
R_D\le 1/100-P_D\quad\Longleftrightarrow\quad\Phi_2(D;\beta)\le 1/100.
\]
The patches fit for every sufficiently large integer \(D\), hence for every sufficiently large \(k\) along \(D_k=r L^k\). The two sets of cutoffs differ by a finite set. One is infinite if and only if the other is. So for each fixed admissible \((L,M,g_0)\) and each fixed integer \(r\ge 1\), (12) holds if and only if `SeedSA L M g₀ r` holds.

Contract r8, line 50: \(N\) is strictly weaker than \(O\) only when \(O\) implies \(N\) and the converse fails on the stated class. The converse holds. (12) is not strictly weaker. Smallness of \(P_D\) from (5) does not open a gap between the two inequalities: the same \(P_D\) is subtracted on both sides.

The brief's prose sentence that allows some lattice side \(3\le D\le r/a\), rather than the side \(r/a\) itself, is a different statement. (12) implies that sentence. Rows 2344 and 2348 do not use that sentence. They use `SeedSA`.

## Other proved claims in the note

**Group comparison. PROVED.** The growth (2) uses the real three-dimensional representation and the negative doublet square. On the circle, one crosscap kills every charged mode because \(\int z^{2n}\,dz=0\) for \(n\neq 0\), and the undecorated torus correction tends to 0 on \(\beta\asymp\log D\). The deletion estimate (9) transfers to the circle's eight sign twists with \(\ell=\lceil 4\beta(p+3)\log D\rceil\), by the ratio bound above. The same surface calculation embeds in a four-coordinate sublattice of a five-dimensional lattice, so it does not separate four-dimensional confinement from a five-dimensional comparison. Reflection positivity and a weight close to Wilson do not supply the coefficients \(I_d/I_1\).

**Normalization. PROVED.** A mask-independent constant added to every \(D(A)\) is killed by inclusion-exclusion on every nonempty support. A factor \(c\) on each connected torus shifts the full fold by \(16\log c-\log c=15\log c\).

**The equality \(\Phi_2=P_D+R_D\). PROVED. The inequality (12) is not proved.**

## What the result earns

Rule 13(d), as copied into contract r8 section 0.3(a): a reduction is progress only if its new input is proved, or a check shows that the new input is strictly weaker than the old one. The new input (12) is unproved and equivalent to `SeedSA`. The sufficient condition (11) is unproved, and it implies the seed, so it is not a weakening. Neither input records progress.

Section 0.2(b) credits a proved statement at its scope, including inside work that 0.3(a) does not record as progress. Section 0.2(d) credits a falsifier at its scope and says that it does not disprove the target in general. Section 0.3(a) says that each proved statement in the same work keeps its own scope.

This row therefore earns credit at scope for (1), (2), (3), (5), (8), (9), (10), the two-rim replacement failure, the constant-piece failure, the group and normalization statements, and the implication from (11) to \(\Phi_2\le 1/100\). It earns no progress, no milestone, no movement of either endpoint, and no case of the mass gap. It does not earn nothing: the proved statements are not discarded by the failure of the seed.

## Scope of the negative results

(1) rejects the inequality \(\sum_A|\nu(A)|\le 1-e^{-1/100}\) for the common-support expansion on the late SA ray. It does not reject \(\Phi_2\le 1/100\), `SeedSA`, (5), or (8).

The constant-piece split rejects the claim that \(w=e^{-2\beta}+(w-e^{-2\beta})\) puts the tree into the hypothesis of (8). It does not reject (8), and it does not reject every restoration.

The four-site test does the opposite of a rejection: \(256/81>625/256\), so the repeated doublet does not overtake the adjoint.

Neither negative result is a counterexample to E(r). Under rule 14(a) a falsifier becomes a test only when it is used to reject, discard, kill, park or deny credit. Used that way, it still needs rule 14(b) before it rejects anything. As stated in the note, neither one reaches past the method it names.

RESULT: (5), (8) and (9)–(10) HOLD on every fixed aligned SA side; the five Lean tests HOLD on Lean 4.36.0 with no axioms; (1) and the constant-piece thinning HOLD as failures of those two methods and reject nothing further. (12) is equivalent to SeedSA, so the row earns credit at scope and not progress. The first unproved step is (12), that is SeedSA itself: Phi_2(r L^k; betaAt) ≤ 1/100 for infinitely many k.
