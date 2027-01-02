# Sources to cite

Kept by the lead, started 29 December 2026 (Claude Opus 5.6), at the owner's request: "Make sure we reference the sources for our publication if we get this".
**The mass gap is not proved.** This list exists so that credit is complete on the day a proof is.

**How it is kept.** Every result that is filed here names the outside statements and ideas it uses, and the lead adds them to this list in the same commit. A source goes in when we use it, when it proves something close to a result of ours, or when an idea came from it. Authors, titles and years of the arXiv and journal entries were taken from arXiv and from the DOI records on 29 December 2026; exceptions are marked. We claim no priority. No complete priority search has been made.

## 1. What any proof here would stand on

- **The problem.** Arthur Jaffe and Edward Witten, [Quantum Yang-Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf), the Clay Mathematics Institute's statement.
- **Construction N** (most current routes, among them the threshold theorem). OpenAI, [Wilson Yang-Mills comparators, submission of 4 November 2026](https://github.com/yang-mills-group/OpenAI-YM-20261104), revision c1bb5a5566b2, Apache-2.0; its NOTICE names the Mathlib authors whose text it adapts. Assessment: [Yang-Mills group](https://github.com/yang-mills-group/YM).
- **Construction O** (parts of rows 2453 and 2456). OpenAI, [submission of 27 October 2026](https://github.com/yang-mills-group/OpenAI-YM-20261028), revision 3456e5e75cf8.
- **Construction SA** (the owner's laptop session, item 80, and the earlier seed work). Ethan Sussman and Levent Alpöge, [Yang-Mills LLM experiment](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment), revision 0507d38d206d, continued in [QFT](https://github.com/ethanwsussman/QFT). Its README attributes the new mathematical ideas to Claude under Alpöge's guidance, and describes the work as an extension of Balaban's program. Follow that wording.
- **Balaban's program,** behind the constructions. Cite in every public text:
  - T. Bałaban, [Spaces of regular gauge field configurations on a lattice and gauge fixing conditions](https://doi.org/10.1007/BF01466594), Communications in Mathematical Physics 99 (1985), 75-102.
  - T. Balaban, [The variational problem and background fields in renormalization group method for lattice gauge theories](https://doi.org/10.1007/BF01229381), Communications in Mathematical Physics 102 (1985), 277-309.
  - Tadeusz Bałaban, [Renormalization group approach to lattice gauge field theories I](https://doi.org/10.1007/BF01215223), Communications in Mathematical Physics 109 (1987), 249-301.
  - T. Balaban, [Renormalization group approach to lattice gauge field theories II](https://doi.org/10.1007/BF01239022), Communications in Mathematical Physics 116 (1988), 1-22.
  - T. Bałaban, [Convergent renormalization expansions for lattice gauge theories](https://doi.org/10.1007/BF01217741), Communications in Mathematical Physics 119 (1988), 243-285.
  - T. Balaban, [Large field renormalization I, The basic step of the R operation](https://doi.org/10.1007/BF01257412), Communications in Mathematical Physics 122 (1989), 175-202.
  - Tadeusz Balaban, [Large field renormalization. II. Localization, exponentiation, and bounds for the R operation](https://doi.org/10.1007/BF01238433), Communications in Mathematical Physics 122 (1989), 355-392.
- **Lattice theory, positivity and reconstruction:**
  - Kenneth G. Wilson, [Confinement of quarks](https://doi.org/10.1103/PhysRevD.10.2445), Physical Review D 10 (1974), 2445-2459.
  - Konrad Osterwalder, Robert Schrader, [Axioms for Euclidean Green's functions](https://doi.org/10.1007/BF01645738), Communications in Mathematical Physics 31 (1973), 83-112.
  - Konrad Osterwalder, Robert Schrader, [Axioms for Euclidean Green's functions II](https://doi.org/10.1007/BF01608978), Communications in Mathematical Physics 42 (1975), 281-305.
  - K. Osterwalder, E. Seiler, [Gauge field theories on a lattice](https://doi.org/10.1016/0003-4916(78)90039-8), Annals of Physics 110 (1978), 440-471.
  - M. Lüscher, [Construction of a selfadjoint, strictly positive transfer matrix for Euclidean lattice gauge theories](https://doi.org/10.1007/BF01614090), Communications in Mathematical Physics 54 (1977), 283-292.

## 2. The routes, and what stands next to each

### The threshold theorem (one correlation of the energy-momentum field decides; row 2607, items 76 to 79)

Our statement: with S(t) the two-point function of the momentum density, there is a gap if and only if t^8 S(t) tends to 0.

- **The idea** of applying a local generator to its own density: Kai Xu, [The Chiral Ring and the Mass Gap in Four-Dimensional Super Yang-Mills Theory](https://arxiv.org/abs/2612.20720), arXiv:2612.20720 (2026), section 7 and Appendix E. Named in our proof from the start.
- **Closest results by others, public before our file of 23 December 2026, and to be cited beside the theorem:**
  - Nazeeh Abdul-Hadi, [From the energy density to the full vacuum gap](https://github.com/nazeeh111/open-physics/blob/bc8674e06329415e7b04e124ef47a57aa0d20e52/problems/yang-mills-existence-mass-gap/paper/ward-gap.pdf), preprint, December 2026 (first public revision 12 December 2026, UTC). If m is the lowest energy above the vacuum and M the lowest energy seen by the energy density, then m <= M <= 2m, and 2 is the best factor.
  - [A single shear correlation and the full positive-energy threshold](https://gist.github.com/Magicalliuning/f82c6c8e697f44584fb7d79e40320b01), research note of 12 December 2026 by the account Magicalliuning; the note of Abdul-Hadi names its author as Liuning Peng. The same comparison for one shear component, by real-time charges.
  - *Difference, as far as read.* Both start from an empty energy interval, or from an exponential rate, in one channel. Ours starts from a decay faster than one power. We did not find the power form in the parts we read (Abdul-Hadi: sections 1, 2 and the stability section; the note: its summary, and a search of its Chinese text). Both have an estimate for small low-energy weight that may come close. Our own versions in the record go back to runs started on 12 and 15 December. **Before publication:** compare the three proofs in full, and do not write "first".
- Classical background: K. Fredenhagen, [A remark on the cluster theorem](https://doi.org/10.1007/BF01213409), Communications in Mathematical Physics 97 (1985), 461-463.
- Energy positivity used in rows 10, 11 and 20 of the table in library/opus56-free-e.md, section 3.7:
  - Thomas Hartman, Sandipan Kundu, Amirhossein Tajdini, [Averaged Null Energy Condition from Causality](https://arxiv.org/abs/1610.05308), arXiv:1610.05308 (2016).
  - Thomas Faulkner, Robert G. Leigh, Onkar Parrikar, Huajia Wang, [Modular Hamiltonians for Deformed Half-Spaces and the Averaged Null Energy Condition](https://arxiv.org/abs/1605.08072), arXiv:1605.08072 (2016).
  - Clay Cordova, Shu-Heng Shao, [Light-ray Operators and the BMS Algebra](https://arxiv.org/abs/1810.05706), arXiv:1810.05706 (2018).
  - Horacio Casini, Eduardo Teste, Gonzalo Torroba, [Modular Hamiltonians on the null plane and the Markov property of the vacuum state](https://arxiv.org/abs/1703.10656), arXiv:1703.10656 (2017).
  - Thomas Hartman, Grégoire Mathys, [Averaged Null Energy and the Renormalization Group](https://arxiv.org/abs/2309.14409), arXiv:2309.14409 (2023).
  - Thomas Hartman, Grégoire Mathys, [Light-ray sum rules and the c-anomaly](https://arxiv.org/abs/2405.10137), arXiv:2405.10137 (2024).
  - Thomas Hartman, Grégoire Mathys, Andreas Stergiou, [A Positive Metric on Four-Dimensional QFTs](https://arxiv.org/abs/2611.23370), arXiv:2611.23370 (2026).
- Short-distance formulas and spectral forms used by the plans: M. F. Zoller, K. G. Chetyrkin, [OPE of the energy-momentum tensor correlator in massless QCD](https://arxiv.org/abs/1209.1516), arXiv:1209.1516 (2012); Vladimir Prochazka, Roman Zwicky, [On the Flow of $\Box R$ Weyl-Anomaly](https://arxiv.org/abs/1703.01239), arXiv:1703.01239 (2017); D. Anselmi, [Central functions and their physical implications](https://arxiv.org/abs/hep-th/9702056), arXiv:hep-th/9702056 (1997).

### One cold box gives the gap

The detailed credit list, with places in each work, is library/prior/outside-credit-2026-12-12.md (items 1 to 12, from three separate readings). In short, cite beside ours:

- Ikailo John Sessford's library, versions 0.3.0 to 0.4.1 (November 2026); T. Rayn-McLean's note, version 1.3 (22 November 2026); Zeng's Valency compilation.
- Deep Bhattacharjee, Ushashi Bhattacharya, James Montgomery Lockwood, Tristan Romanov, Ikailo John Sessford, Sanjeevan Singha Roy, [The Yang-Mills Mass Gap from One Bound at One Scale](https://doi.org/10.5281/zenodo.24147967), version 5.0.0 (November 2026), and the same authors' preprint with Lean files.
- OpenAI, [Sharp mass bounds for the two-dimensional O(4) model](https://github.com/openai/math/tree/main/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026), Proposition 2.2.
- Tarun Grover, [Extensions of the Haldane gap proof: higher dimensions, near degeneracy, fermions and tensor-network states](https://arxiv.org/abs/2611.07400), arXiv:2611.07400 (2026), section III.

### Twisted boxes and centre flux

- G. 't Hooft, [A property of electric and magnetic flux in non-Abelian gauge theories](https://doi.org/10.1016/0550-3213(79)90595-9), Nuclear Physics B 153 (1979), 141-160.
- E. T. Tomboulis, L. G. Yaffe, [Finite temperature SU(2) lattice gauge theory](https://doi.org/10.1007/BF01206134), Communications in Mathematical Physics 100 (1985), 313-341.
- Takuya Kanazawa, [Generalizing the Tomboulis-Yaffe Inequality to SU(N) Lattice Gauge Theories and General Classical Spin Systems](https://arxiv.org/abs/0808.3442), arXiv:0808.3442 (2008).
- Yuya Tanizaki, Mithat Ünsal, [Center vortex and confinement in Yang-Mills theory and QCD with anomaly-preserving compactifications](https://arxiv.org/abs/2201.06166), arXiv:2201.06166 (2022).
- Tatsuhiro Misumi, [Glueball bound state and mass gap at weak coupling in SU(2) lattice gauge theory on $\mathbb R^2 \times T^2$ with 't Hooft flux](https://arxiv.org/abs/2612.00849), arXiv:2612.00849 (2026).

### Strong coupling, and the area law

Our endpoint is proved in the record. Cite beside it: Osterwalder and Seiler (section 1); Sky Cao, Ron Nissim, Scott Sheffield, [Dynamical approach to area law for lattice Yang-Mills](https://arxiv.org/abs/2509.04688), arXiv:2509.04688 (2025); Hao Shen, [Anisotropic lattice Yang-Mills: mass gap at semi-strong couplings](https://arxiv.org/abs/2611.39042), arXiv:2611.39042 (2026); Aleksandar Mihajlovic, [SU(2) Yang-Mills: Spectral Bounds, Vacuum Concentration, and Criteria for the Continuum Limit](https://arxiv.org/abs/2611.11534), arXiv:2611.11534 (2026).

### Examples and models that shaped the tests

- A. C. D. van Enter, S. B. Shlosman, [Provable first-order transitions for liquid crystal and lattice gauge models with continuous symmetries](https://arxiv.org/abs/cond-mat/0306362), arXiv:cond-mat/0306362 (2003).
- Sourav Chatterjee, [The leading term of the Yang-Mills free energy](https://arxiv.org/abs/1602.01222), arXiv:1602.01222 (2016).
- Jeffrey Giansiracusa, David Lanners, Tin Sulejmanpasic, [Emergent photons and mechanisms of confinement](https://arxiv.org/abs/2505.00079), arXiv:2505.00079 (2025).
- Tejasvi Singh Tomar, [Area law for three-dimensional U(1) lattice gauge theory with the Wilson action at every coupling](https://arxiv.org/abs/2611.38488), arXiv:2611.38488 (2026).
- Sourav Chatterjee, [A short proof of confinement in three-dimensional lattice gauge theories with a central $\mathrm{U}(1)$](https://arxiv.org/abs/2602.00436), arXiv:2602.00436 (2026).
- Jian Ding, Fenglin Huang, Peng Yang, [Exponential decay for the two-dimensional Heisenberg model](https://arxiv.org/abs/2611.04908), arXiv:2611.04908 (2026).
- Masaki Oshikawa, [Faster-than-power-law decay of order parameter correlations in the two-dimensional RP$^2$ model: a rigorous result by vibe-proving](https://arxiv.org/abs/2610.41256), arXiv:2610.41256 (2026).
- Erich Poppitz, Mithat Unsal, [Conformality or confinement (II): One-flavor CFTs and mixed-representation QCD](https://arxiv.org/abs/0910.1245), arXiv:0910.1245 (2009).
- E. T. Tomboulis, [Confinement for all values of the coupling in four-dimensional SU(2) gauge theory](https://arxiv.org/abs/0707.2179), arXiv:0707.2179 (2007).
- For the worlds without a gap in library/opus56-beyond-light.md (row 2732), several known to its author only through the record or from excerpts:
  - Jürg Fröhlich, Thomas Spencer, [Massless phases and symmetry restoration in abelian gauge theories and spin systems](https://doi.org/10.1007/BF01213610), Communications in Mathematical Physics 83 (1982), 411-454.
  - Alan H. Guth, [Existence proof of a nonconfining phase in four-dimensional U(1) lattice gauge theory](https://doi.org/10.1103/PhysRevD.21.2291), Physical Review D 21 (1980), 2291-2307.
  - Hugo Duminil-Copin, Romain Panis, [New lower bounds for the (near) critical Ising and $\varphi^4$ models' two-point functions](https://arxiv.org/abs/2404.05700), arXiv:2404.05700 (2024).
  - Michael Aizenman, Hugo Duminil-Copin, Vladas Sidoravicius, [Random Currents and Continuity of Ising Model's Spontaneous Magnetization](https://arxiv.org/abs/1311.1937), arXiv:1311.1937 (2013).
  - A. Lubotzky, R. Phillips, P. Sarnak, [Ramanujan graphs](https://doi.org/10.1007/BF02126799), Combinatorica 8 (1988), 261-277.
  - Biagio Lucini, Agostino Patella, Antonio Rago, Enrico Rinaldi, [Infrared conformality and bulk critical points: SU(2) with heavy adjoint quarks](https://arxiv.org/abs/1309.1614), arXiv:1309.1614 (2013).
- For library/astra63-one-sign.md (row 2735). The author used abstracts only, for context, and no step rests on them:
  - Ricardo S. Schor, [Existence of glueballs in strongly coupled lattice gauge theories](https://doi.org/10.1016/0550-3213(83)90609-0), Nuclear Physics B 222 (1983), 71-82.
  - N. Kimura, A. Ukawa, [Energy-momentum dispersion of glueballs and the restoration of Lorentz invariance in lattice gauge theories](https://doi.org/10.1016/0550-3213(82)90081-5), Nuclear Physics B 205 (1982), 637-647.
  - Koichi Seo, Akira Ukawa, [Off-axis plaquette-plaquette correlation functions in a lattice gauge theory](https://doi.org/10.1016/0370-2693(82)90355-0), Physics Letters B 114 (1982), 329-332.
  - Ryuichi Nakayama, [Strong-coupling expansion for off-axis glueball masses in lattice gauge theories](https://doi.org/10.1103/PhysRevD.28.922), Physical Review D 28 (1983), 922-935.
  - German Bernhart, Jan-Frederik Mai, [A Note on the Numerical Evaluation of the Hartman–Watson Density and Distribution Function](https://doi.org/10.1007/978-3-319-09114-3_19), Springer Proceedings in Mathematics & Statistics (2015), 337-345.
- For library/astra63-tools-on-field.md (row 2753): the paper of Cao, Nissim and Sheffield named in this section for the view by layers; and, known to the author only through others,
  - B. Durhuus, J. Fröhlich, [A connection between ν-dimensional Yang-Mills theory and (ν-1)-dimensional, non-linear σ-models](https://doi.org/10.1007/BF01222514), Communications in Mathematical Physics 75 (1980), 103-151.
  - K. Rémondière, [Electric screening in the SU(2) Wilson model with one periodic time step](https://doi.org/10.5281/zenodo.25694870).
  - Z. Khan, [Reducing the Four-Dimensional SU(2) Yang-Mills Mass Gap to a Finite-Box Inequality](https://github.com/zainkhan20078-spec/yang-mills-mass-gap-attempt).
- For library/carbon-gapless-worlds.md (row 2737), beside the papers on the stress tensor named in this section:
  - S. Weinberg, E. Witten, [Limits on massless particles](https://doi.org/10.1016/0370-2693(80)90212-9), Physics Letters B 96 (1980), 59-62.
  - Z. Komargodski, A. Schwimmer, [On Renormalization Group Flows in Four Dimensions](https://arxiv.org/abs/1107.3987).
  - A. Dymarsky, K. Farnsworth, Z. Komargodski, M. A. Luty, V. Prilepina, [Scale Invariance, Conformality, and Generalized Free Fields](https://arxiv.org/abs/1402.6322).
  - D. Karateev, Z. Komargodski, J. Penedones, B. Sahoo, [Trace Anomalies and the Graviton-Dilaton Amplitude](https://arxiv.org/abs/2312.09308).
- For library/astra63-slow-neutral.md (row 2754), for context and precedent:
  - C. H. Llewellyn Smith, N. J. Watson, [The Shifted Coupled Cluster Method: A New Approach to Hamiltonian Lattice Gauge Theories](https://arxiv.org/abs/hep-lat/9212025).
  - N. Datta, T. Kennedy, [Expansions for one quasiparticle states in spin 1/2 systems](https://arxiv.org/abs/cond-mat/0104199).
- For library/astra63-toolkit-new.md (row 2755), leads read by the author of the file; none is used as a black box:
  - J. Wyrwas, [How many channels can light have in a photonic crystal? A bound for every shape: in the mean for all periods, for every plane at short periods](https://doi.org/10.5281/zenodo.25651741).
  - B. Yates, [Conditioning a Gibbs measure on a typical extensive event changes the low spectrum of the heat bath by an exponentially small amount](https://doi.org/10.5281/zenodo.25555998).
  - K. Rémondière, [Two plaquettes on a common link: a loss of correlation uniform in the coupling for SU(2), and none for U(1)](https://doi.org/10.5281/zenodo.25690991).
  - Hexagon preprints, titles as given by that session: G. Zyskind, [Reed–Muller Hashing Achieves the Shannon Rate for Bernoulli Sources](https://hexagonmath.org/2612.09654v1); Y. Watanabe, [When Belief Propagation Converges to the Wrong Decision](https://hexagonmath.org/2612.07532v1); requirebuzz, [All-direction projections of planar Liouville quantum gravity](https://hexagonmath.org/2612.07530v1); S. Kintali, [A Logarithmic-Seed Pseudorandom Generator for Ordered Width-Three Branching Programs at Constant Error](https://hexagonmath.org/2612.09721v2).
- For library/astra63-toolkit-chains.md (row 2756): its section 14 lists the library entries it started from with their papers; most of them were known to the author only through the entries.
- For library/astra63-fresh-look.md (row 2752), section 2.5: the half-shift idea is in Edwin Boston III, [The mass gap of four-dimensional Yang–Mills theory from the Wilson lattice](https://github.com/edwinboston1-svg/Clay-Complete-Yang-Mills-III), 12 December 2026, sections 2.3 and 10.2 to 10.4. Known to the author of the file through our scan of 25 December only; the proof and the table used are our own, and no conclusion of that manuscript is relied on.
- Also for library/astra63-tools-on-field.md, section 13.5, through our library entry only: Alexander Ross Cohen, [A spectral gap for the Langevin dynamics of anisotropic SU(2) lattice Yang–Mills theory in three and four dimensions](https://doi.org/10.5281/zenodo.25644014).
- Also for library/astra63-slow-neutral.md (row 2754), read for comparison or for the geometry of two reflections; no result is imported:
  - J. Greensite, Š. Olejník, M. I. Polikarpov, S. N. Syritsyn, V. I. Zakharov, [Localized eigenmodes of covariant Laplacians in the Yang-Mills vacuum](https://arxiv.org/abs/hep-lat/0504008).
  - M. Biskup, [Reflection Positivity and Phase Transitions in Lattice Spin Models](https://www.math.ucla.edu/~biskup/PDFs/papers/Biskup-Prague-notes.pdf), lecture notes, [arXiv:math-ph/0610025](https://arxiv.org/abs/math-ph/0610025)..
  - R. Fernández, J. Fröhlich, A. D. Sokal, [Random Walks, Critical Phenomena, and Triviality in Quantum Field Theory](https://webspace.science.uu.nl/~ferna107/papers/root.pdf), section 13.4.
  - J. Fröhlich, R. Israel, E. H. Lieb, B. Simon, [Phase transitions and reflection positivity. I. General theory and long range lattice models](https://doi.org/10.1007/BF01940327), Communications in Mathematical Physics 62 (1978), 1-34.
- Also for library/astra63-toolkit-new.md (row 2755), ideas of moving sections and of a common part of two laws:
  - Shuyang Xu, [A superquadratic time scale for magnetization in the critical three-dimensional Ising model](https://doi.org/10.5281/zenodo.25650533), sections 6.2 and 6.3.
  - Shuyang Xu, [A matching field scale for the Kertész line in the three-dimensional Ising model](https://doi.org/10.5281/zenodo.25649165), section 6, Lemma 6.1.
- For library/astra63-leaving-free.md (row 2759), for context only, no result imported:
  - M. Rizik, C. Monahan, A. Shindler, [Renormalization of CP-Violating Pure Gauge Operators in Perturbative QCD Using the Gradient Flow](https://arxiv.org/abs/1810.05637).
  - M. Lüscher, P. Weisz, [Background field technique and renormalization in lattice gauge theory](https://arxiv.org/abs/hep-lat/9504006).
- For library/opus56-gln-method.md (row 2747), beside the repository gln and the sources of the threshold theorem. Its section 10 says for each whether it was read, read in part or only found:
  - Known relatives of its Theorem A, a finite constant that gives a gap:
    - Laurent Miclo, [On hyperboundedness and spectrum of Markov operators](https://doi.org/10.1007/s00222-014-0538-8), Inventiones mathematicae 200 (2014).
    - Feng-Yu wang, [Criteria of Spectral Gap for Markov Operators](https://arxiv.org/abs/1305.4460), arXiv:1305.4460 (2013).
    - Jochen Glück, [Spectral gaps for hyperbounded operators](https://arxiv.org/abs/1802.09422), arXiv:1802.09422 (2018).
    - Aernout C. D. van Enter, [One-sided versus two-sided stochastic descriptions](https://arxiv.org/abs/1812.06155), arXiv:1812.06155 (2018).
    - A Guillin, W Liu, B Nectoux, L Wu, [From one particle to N particles: uniform transport-information and log-Sobolev inequalities for Coulomb gases on the torus](https://arxiv.org/abs/2610.35350), arXiv:2610.35350 (2026).
  - Entropy and the order of scales:
    - Horacio Casini, Eduardo Teste, Gonzalo Torroba, [Markov property of the CFT vacuum and the a-theorem](https://arxiv.org/abs/1704.01870), arXiv:1704.01870 (2017).
    - Horacio Casini, Eduardo Teste, Gonzalo Torroba, [All the entropies on the light-cone](https://arxiv.org/abs/1802.04278), arXiv:1802.04278 (2018).
    - Oliver Johnson, Yurii Suhov, [Entropy and Convergence on Compact Groups](https://doi.org/10.1023/A:1007818830500), Journal of Theoretical Probability 13 (2000).
  - The hierarchical model:
    - V. F. Müller, J. Schiemann, [Convergence of Migdal-Kadanoff iterations: A simple and general proof](https://doi.org/10.1007/BF00419586), Letters in Mathematical Physics 15 (1988).
  - Correlation inequalities for O(n) spins (the paper of Lees was withdrawn by its author and is named for that reason):
    - Garrett S. Sylvester, [The Ginibre inequality](https://doi.org/10.1007/BF01198120), Communications in Mathematical Physics 73 (1980).
    - Peter Orland, [Griffiths Inequalities for some O(n) Classical Spin Models with $n\ge 3$](https://arxiv.org/abs/hep-lat/0205028), arXiv:hep-lat/0205028 (2002).
    - Abdelmalek Abdesselam, [Non-Abelian correlation inequalities and stable determinantal polynomials](https://arxiv.org/abs/2207.07603), arXiv:2207.07603 (2022).
    - Benjamin Lees, [Griffiths inequalities for the $O(N)$-spin model](https://arxiv.org/abs/2205.12928), arXiv:2205.12928 (2022).
  - Confinement in anti-de Sitter space and flow equations there:
    - Riccardo Ciccone, Fabiana De Cesare, Lorenzo Di Pietro, Marco Serone, [Exploring Confinement in Anti-de Sitter Space](https://arxiv.org/abs/2407.06268), arXiv:2407.06268 (2024).
    - Lorenzo Di Pietro, Stefanos R. Kousvos, Marco Meineri, Alessandro Piazza, Marco Serone, Alessandro Vichi, [A Bootstrap Study of Confinement in AdS](https://arxiv.org/abs/2512.00150), arXiv:2512.00150 (2025).
    - Manuel Loparco, Grégoire Mathys, Joao Penedones, Jiaxin Qiao, Xiang Zhao, [QFT as a set of ODEs](https://arxiv.org/abs/2601.04310), arXiv:2601.04310 (2026).
    - Fabiana De Cesare, Manuel Loparco, [QFT as a set of ODEs: higher dimensions](https://arxiv.org/abs/2607.00079), arXiv:2607.00079 (2026).
  - Measured running couplings, used as a guide and never as a proof step:
    - Martin Lüscher, Peter Weisz, Rainer Sommer, Ulli Wolff, [Computation of the Running Coupling in the SU(2) Yang-Mills Theory](https://arxiv.org/abs/hep-lat/9207010), arXiv:hep-lat/9207010 (1992).
    - G. de Divitiis, R. Frezzotti, M. Guagnelli, M. Luescher, R. Petronzio, R. Sommer, P. Weisz, U. Wolff, [Universality and the approach to the continuum limit in lattice gauge theory](https://arxiv.org/abs/hep-lat/9411017), arXiv:hep-lat/9411017 (1994).
    - Stefano Capitani, Martin Lüscher, Rainer Sommer, Hartmut Wittig, [Non-perturbative quark mass renormalization in quenched lattice QCD](https://arxiv.org/abs/hep-lat/9810063), arXiv:hep-lat/9810063 (1998).
    - Jochen Heitger, Hubert Simma, Rainer Sommer, Ulli Wolff, [The Schroedinger functional coupling in quenched QCD at low energies](https://arxiv.org/abs/hep-lat/0110201), arXiv:hep-lat/0110201 (2001).
- For library/astra63-wider.md (row 2765), small boxes and the lattice Hamiltonian (the first two are cited there for context only, the third is the standard form of the Hamiltonian used in its sections 41 to 55, added by the lead): M. Lüscher, [Some analytic results concerning the mass spectrum of Yang-Mills gauge theories on a torus](https://doi.org/10.1016/0550-3213(83)90436-4), Nuclear Physics B 219 (1983), 233-261; Pierre van Baal, Jeffrey Koller, [QCD on a torus, and electric flux energies from tunneling](https://doi.org/10.1016/0003-4916(87)90032-7), Annals of Physics 174 (1987), 299-371; John Kogut, Leonard Susskind, [Hamiltonian formulation of Wilson's lattice gauge theories](https://doi.org/10.1103/PhysRevD.11.395), Physical Review D 11 (1975), 395-408.
- For library/opus56-wider.md (row 2766). Used in proofs: Gaussian domination J. Fröhlich, B. Simon, T. Spencer, [Infrared bounds, phase transitions and continuous symmetry breaking](https://doi.org/10.1007/BF01608557), Communications in Mathematical Physics 50 (1976), 79-95; diamagnetic inequality David Brydges, Jürg Fröhlich, Erhard Seiler, [On the construction of quantized gauge fields. I. General results](https://doi.org/10.1016/0003-4916(79)90098-8), Annals of Physics 121 (1979), 227-284; variance inequality Herm Jan Brascamp, Elliott H. Lieb, [On extensions of the Brunn-Minkowski and Prékopa-Leindler theorems, including inequalities for log concave functions, and with an application to the diffusion equation](https://doi.org/10.1016/0022-1236(76)90004-5), Journal of Functional Analysis 22 (1976), 366-389; convergence of cluster expansions R. Kotecký, D. Preiss, [Cluster expansion for abstract polymer models](https://doi.org/10.1007/BF01211762), Communications in Mathematical Physics 103 (1986), 491-498. Closest earlier results, to be read in full before Theorem A or B is published: Christian Borgs, Erhard Seiler, [Lattice Yang-Mills theory at nonzero temperature and the confinement problem](https://doi.org/10.1007/BF01208780), Communications in Mathematical Physics 91 (1983), 329-380; E. T. Tomboulis, L. G. Yaffe, [Finite temperature SU(2) lattice gauge theory](https://doi.org/10.1007/BF01206134), Communications in Mathematical Physics 100 (1985), 313-341. For the examples: R. Kotecký, S. B. Shlosman, [First-order phase transitions in large entropy lattice models](https://doi.org/10.1007/BF01208713), Communications in Mathematical Physics 83 (1982), 493-515; A. C. D. van Enter, S. B. Shlosman, [Provable first-order transitions for liquid crystal and lattice gauge models with continuous symmetries](https://arxiv.org/abs/cond-mat/0306362), arXiv:cond-mat/0306362 (2003); Marek Biskup, Roman Kotecký, [Phase coexistence of gradient Gibbs states](https://doi.org/10.1007/s00440-006-0013-6), Probability Theory and Related Fields 139 (2007), 1-39; Michael Creutz, [Phase transition in SU(5) lattice gauge theory](https://doi.org/10.1103/PhysRevLett.46.1441), Physical Review Letters 46 (1981), 1441; B. Lucini, M. Teper, U. Wenger, [The deconfinement transition in SU(N) gauge theories](https://arxiv.org/abs/hep-lat/0206029), arXiv:hep-lat/0206029 (2002). Named for the open region: K. Gawedzki, A. Kupiainen, [Continuum limit of the hierarchical O(N) non-linear σ-model](https://doi.org/10.1007/BF01463394), Communications in Mathematical Physics 106 (1986), 533-550; Matías G. Delgadino, Scott A. Smith, [Mass generation for the two dimensional O(N) Linear Sigma Model in the large N limit](https://arxiv.org/abs/2601.19630), arXiv:2601.19630 (2026).
- For library/astra63-tools-on-field.md (row 2753), sessions five and six. Ideas used: Chaoyang Qin, Xiaoming Sun, [Improved Worst-Case Comparison Bounds for Deterministic Median Selection](https://arxiv.org/abs/2612.41261), arXiv:2612.41261 (2026), Lemma 2.2(iii); Syamantak Kumar, Purnamrita Sarkar, Kevin Tian, Yusong Zhu, [Posterior Sampling in Gaussian Mixture Models Beyond the Clusterability Threshold](https://arxiv.org/abs/2612.29319), arXiv:2612.29319 (2026), section 3.2; [Translation-Invariant Gibbs States of the Classical O(N) Model](https://hexagonmath.org/pdf/2612.07648v1), hexagonmath 2612.07648 (not an arXiv number; listed contributor Sayed Barez), section 3.1; OpenAI, [The Gaussian free field limit of the balanced six-vertex model with variance multiplier 1/arcsin(c/2)](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints), section 5.
- For library/opus56-slow-direction.md (row 2770). Used in proofs: positivity of the Wilson transfer matrix and the chessboard estimates, as named in section 1 and in the note itself. Close to it, found by a search and read as abstracts only: Sourav Chatterjee, [A scaling limit of $\mathrm{SU}(2)$ lattice Yang-Mills-Higgs theory](https://arxiv.org/abs/2401.10507), arXiv:2401.10507 (2024); Frederick Rajasekaran, Oren Yakir, Yanxin Zhou, [Gaussian limits of lattice Higgs models with complete symmetry breaking](https://arxiv.org/abs/2603.24555), arXiv:2603.24555 (2026); Sourav Chatterjee, [The leading term of the Yang-Mills free energy](https://arxiv.org/abs/1602.01222), arXiv:1602.01222 (2016).
- For library/opus56-heat-power.md (row 2771). Cited there for the massless phase of U(1), which is why its method cannot give a gap: the two papers on U(1) lattice gauge theory listed above (A. H. Guth; J. Fröhlich and T. Spencer).
- For library/opus56-conservation.md (row 2772). The mechanism of its infrared bound is that of Fröhlich, Simon and Spencer, and a phase without confinement at nonzero temperature is a result of Borgs and Seiler (both listed above for row 2766; the author read only the abstract of the second and proves the form that is used). Named there on the trace anomaly: Zohar Komargodski, Adam Schwimmer, [On Renormalization Group Flows in Four Dimensions](https://arxiv.org/abs/1107.3987), arXiv:1107.3987 (2011).
- For library/carbon-equal-couplings.md (row 2764). Used in proofs: the chessboard estimate of J. Fröhlich, R. Israel, E. H. Lieb, B. Simon, [Phase transitions and reflection positivity. I. General theory and long range lattice models](https://doi.org/10.1007/BF01940327), Communications in Mathematical Physics 62 (1978), 1-34.
- For library/astra63-order-one-full.md.gz (row 2762), sections 81 to 98. Used in proofs: the chessboard estimate and the choice of reflection planes as in M. Biskup, [Reflection Positivity and Phase Transitions in Lattice Spin Models](https://arxiv.org/abs/math-ph/0610025), section 5; Brouwer's fixed point theorem, read in P. Vrana, [Combinatorial and discrete geometry](https://geometria.math.bme.hu/sites/geometria.math.bme.hu/files/users/vranap/combgeo/combinatorial.pdf), Theorem 9.11.
- For the clock of the field-space diffusion and the table of estimates there: Laurent Baulieu, Daniel Zwanziger, [QCD_4 From a Five-Dimensional Point of View](https://arxiv.org/abs/hep-th/9909006), arXiv:hep-th/9909006 (1999); Diego M. Hofman, Juan Maldacena, [Conformal collider physics: Energy and charge correlations](https://arxiv.org/abs/0803.1467), arXiv:0803.1467 (2008); Diego M. Hofman, Daliang Li, David Meltzer, David Poland, Fernando Rejon-Barrera, [A Proof of the Conformal Collider Bounds](https://arxiv.org/abs/1603.03771), arXiv:1603.03771 (2016).
- Goldstein and Guevara, [The mass gap of the three-dimensional Higgs models](https://github.com/marikgoldstein/qed3-mass-gap) (author names from our record).

## 3. Methods taken from other fields

Each entry of the public library [math-tools](https://github.com/jonathonreilly/math-tools) names its source. If a proof uses a tool, cite that source here. In use now: the anonymous repository [gln](https://github.com/constantterm/gln) (rows 2746 and 2747), and OpenAI's [mathematics collection](https://github.com/openai/math).

Works behind the tools tried in library/astra63-toolkit-chains.md (row 2756). Most trials failed or were changed on the way; the file says for each what was used. Titles from arXiv and Hexagon records, those of OpenAI from its collection:

- Afonso S. Bandeira, Yuansi Chen, Almut Rödder, [Mixing of Symmetry-Aware Markov Chains](https://arxiv.org/abs/2612.35953).
- Matthias Schlottbom, [Convergence of diffusion synthetic acceleration in several space dimensions](https://arxiv.org/abs/2612.40690).
- Zhong Tan, Yucong Wang, Yunshun Wu, [Global well-posedness for the no-slip Navier-Stokes equations in a half-plane with measure-valued initial vorticity](https://arxiv.org/abs/2612.40261).
- Žan Bajuk, [Area formula and uniqueness for non-compact curve shortening flow](https://arxiv.org/abs/2612.41310).
- Z. C. Tu, [Absence of Finite-Range Additive Conserved Quantities in the Three-Dimensional Ising Transfer Matrix: A Lorentz-Geometric Approach](https://arxiv.org/abs/2612.32158).
- Haibo Chen, Yang Chen, Xiaoling Liao, Yucai Su, [Central extensions and positive-energy representations of the Lie algebra of generalized Jacobi matrices](https://arxiv.org/abs/2612.40246).
- Noema Nicolussi, Miloš Puđa, [Spectral estimates for Dirichlet-to-Neumann operators on the Royden boundary of infinite graphs](https://arxiv.org/abs/2612.02731).
- Lorenzo Baldi, Khazhgali Kozhasov, Lucas Slot, [Positive polynomials on the sphere: average-case degree bounds for sum-of-squares representations](https://arxiv.org/abs/2612.39852).
- Mark Gladden, [Sparse-port rigidity of calibrated nonlinear diffusions](https://hexagonmath.org/2612.07493v1) and [Positive preimages and terminal-noise obstructions for quantum Gibbs states](https://hexagonmath.org/2612.07494v1).
- Yan Ru Pei, [Gaussian fluctuations of free and ground-state energies in two-dimensional disordered quantum spins](https://hexagonmath.org/2612.05715v1).
- S. Armstrong and others, [balaban-lean](https://github.com/scottnarmstrong/balaban-lean), low-temperature renormalization group for O(N) spin models in Lean 4.
- Anthropic, [formal-math, vp-vnp](https://github.com/anthropics/formal-math/tree/main/vp-vnp).
- OpenAI, [A spectral gap throughout the high-temperature Sherrington-Kirkpatrick phase](https://github.com/openai/math/tree/main/preprints/A-spectral-gap-throughout-the-high-temperature-Sherrington-Kirkpatrick-phase-September-24-2026).
- OpenAI, [Stretched exponential barriers for typical SK initial states](https://github.com/openai/math/tree/main/preprints/Stretched-exponential-barriers-for-typical-SK-initial-states-September-24-2026).
- OpenAI, [An L3 bound for the trilinear Hilbert transform](https://github.com/openai/math/tree/main/preprints/An-L3-bound-for-the-trilinear-Hilbert-transform-October-5-2026).
- OpenAI, [Bounded scalar curvature and smooth extension of four-dimensional Ricci flow](https://github.com/openai/math/tree/main/preprints/Bounded-scalar-curvature-and-smooth-extension-of-four-dimensional-Ricci-flow-September-24-2026).
- OpenAI, [Ordinary two-point correlations of multiplicative functions](https://github.com/openai/math/tree/main/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026).
- OpenAI, [Quantitative Near-Kerr Evolution and Generic C2 Future Inextendibility](https://github.com/openai/math/tree/main/preprints/Quantitative-Near-Kerr-Evolution-and-Generic-C2-Future-Inextendibility-September-23-2026).
- OpenAI, [The Gaussian free field limit of the balanced six-vertex model with variance multiplier 1 over arcsin(c/2)](https://github.com/openai/math/tree/main/preprints/The-Gaussian-free-field-limit-of-the-balanced-six-vertex-model-with-variance-multiplier-1-over-arcsin-c-over-2-September-23-2026).
- OpenAI, [The critical dimension for one-phase Bernoulli minimizers](https://github.com/openai/math/tree/main/preprints/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026).
- OpenAI, [Uniform quasipolynomial-time trace reconstruction](https://github.com/openai/math/tree/main/preprints/Uniform-quasipolynomial-time-trace-reconstruction-October-5-2026).
- OpenAI, [A latest-anchor induction with spectrally compact masks for worst-case trace reconstruction](https://github.com/openai/math/tree/main/preprints/A-latest-anchor-induction-with-spectrally-compact-masks-for-worst-case-trace-reconstruction-October-5-2026).
- OpenAI, [Positive scalar curvature and uniform codimension two width](https://github.com/openai/math/tree/main/preprints/Positive-scalar-curvature-and-uniform-codimension-two-width-September-23-2026).

## 4. Numbers used as a guide, never as a proof step

- Andreas Athenodorou, Michael Teper, [SU(N) gauge theories in 3+1 dimensions: glueball spectrum, string tensions and topology](https://arxiv.org/abs/2106.00364), arXiv:2106.00364 (2021).
- Further sources of numbers stand in the notes that use them.

## 5. Read, and not used

- Lluis Eriksson, [Exact adjoint string breaking](https://doi.org/10.5281/zenodo.25744995), version 2 (December 2026). Row 2750.
- Arshid Shabir, Bobby Eka Gunara, Mir Faizal, [Spectral Convergence and Continuum Gap Persistence in Yang-Mills Theory](https://arxiv.org/abs/2612.30552), arXiv:2612.30552 (2026).
- Yannick Meurice, [Roadmap for proving the Yang--Mills gap with the Tensor Renormalization Group](https://arxiv.org/abs/2612.06189), arXiv:2612.06189 (2026).

## 6. Software and models

- Lean 4 and Mathlib, with the versions in each Lean folder.
- The proofs and checks were written by AI models: Claude (Anthropic), GPT (OpenAI) and Gemini (Google). FINISH.md names the model of each row. A publication must say so.

## 7. To settle before anything is published

1. Take the final proof line by line. Give each cited statement its exact place, and check it against the source.
2. Compare the threshold theorem in full with the two works named in section 2.
3. Make a priority search for each statement that we would call new.
4. Confirm the entries that are marked, and the names taken from our record.
5. Ask the authors of the constructions how they want to be cited.
