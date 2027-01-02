# Picks for slow states: what the listed notes give for B and E

30 December 2026, Opus 5.6. One reader; nobody has checked this text. The notes were read as data; none of their scripts was run. Labels: HOLDS = I followed every step; GIVEN X = holds if X does, X not checked; MINE = not in the notes; ARGUED = no proof; GUIDE = numbers only.

## Result

1. **No note, and no combination of them, gives B.** None improves the common direction of the plaquette energies by a power of s.
2. **E gets one clean property that holds: visible178i.md, first range.** At every coupling, every state of energy below κ(b) is in the span of readings on any fixed grid of walls of spacing b. For fixed β I have a much shorter proof and a better κ (MINE, below).
3. **Light satisfies all of it.** The proofs that bear on energies use nothing special to SU(2) (I checked the ingredients, I did not rewrite each proof). U(1) at large β has a massless photon (Guth; Fröhlich–Spencer; from memory). So these statements are true together in a world with light, and no conjunction of them can exclude it. This includes visible178i.md at all b at once with screen178i.md.
4. **Already on file:** match63.md (= ph1.md Lemma 5, power two), and the power in alt190.md (= the |x|^{-6} bound for differences of plaquette energies, 2753 §§21.1 and 36.3, full version).
5. **Remark on our 2770, table in H.2.** M^{-4} for the five differences is right for raw faces, whose centres differ. For energies averaged to a common centre 2753 §36.3 already gives M^{-6}, at every β.
6. **Two next steps that light does not pass or that use what light lacks** (MINE, ARGUED): the screening estimate with walls of ONE orientation only; and energy conservation at zero momentum, which would turn the bound on differences into two of the four missing powers for B.
7. No step was found that fails. Two notes are about a different operator (strings234.md §§1–4, field234.md).

## 1. visible178i.md with screen178i.md

**Claim** (visible178i.md:7–18). Fix β > 0. Volume and period go to infinity first, along ordinary even tori. H = −log T on the reflected space. The grid is fixed in time, with spacings in [b,2b], b ≥ 4. W = closed span of all gauge-invariant readings of the links in the grid planes (time links included) at times ≥ 0. Then 1_{[0,κ)}(H) ⊆ W, with κ = c·exp(−Cb⁶) at every β, and κ = c/b if b⁵log(2+β) ≤ c₀β and β is large.

**First range: HOLDS.** What I followed:
- the energy tail tails138.md (1), re-derived: E exp(uβΣh) ≤ (1−2u)^{-|F|} for every β and volume;
- the alignment inequality screen178i.md:58–62, where the frame change on the walls depends on the walls only, so it is common to both copies;
- the marking of single steps and the exchange (screen178i.md:46–52, 64–71);
- visible178i.md (2): the two-sided exchange reverses F_t−F'_t at fixed exterior. The reflected factor lies in the exterior, so an average over the exterior is enough;
- §3: W reduces T, and t → ∞ for fixed F before density. No amplitude hypothesis enters.

**Second range: GIVEN** tensor124.md §3, bridge124.md §3 and gauss176i.md (1). Read, not followed. It needs β ≥ Cb⁵, so it says nothing for β ≤ 4.

**MINE, PROVED: simpler and better at fixed β.** Let N be the largest number of hidden spatial links per row in one box (N ≤ 24b³). In one time step replace the hidden output links y by those of the other copy, y'. Only the N time faces per copy that contain them change, each by at most 2β. So the crossed weight is at least e^{-4βN} times the straight weight, whatever the fields are. Every step is marked with probability ≥ ε = e^{-4βN}. The rest of the proof is as in the note, and T has norm ≤ (1−ε)^{1/2} on the complement of W. So

 κ(b) ≥ ½·exp(−4βN) ≥ ½·exp(−96βb³).

No tail bound, no frames, no b ≥ 4, any compact group, any finite torus as well. "Walls" may be any set whose complement splits into bounded pieces. With the note: κ ≥ c·exp(−C·min(b⁶, βb³)).
GUIDE: Ising rows on rings of 5 and 6 sites. The norm on the complement was 0.35, 0.37, 0.06 where it is not trivial; the bound (0.996 or more) holds and is far from sharp.
ARGUED: at a first-order transition of a neighbouring action a hidden box can hold either phase, and tunnelling costs e^{-σb³}. So b³ in the exponent cannot be improved by an argument that also covers those actions.

**For B. MINE, PROVED, no power gained.** In the box s×(2s)³ let Ŝ(t) = E[S(t) | walls]. Given the walls the boxes are independent, and the exchange on both arcs gives

 Cov(S(0),S(s/2)) = Cov(Ŝ(0),Ŝ(s/2)) + O(s³b³(1−ε)^{s/2−1}).

So for b up to c(log s/β)^{1/3} the whole quantity in B is carried by the walls. This is an equality, so the size stays what it was; light does the same.

**Does "every b" plus screening restrict light? No.**
- The proof is the same for U(1).
- A direct look: for free photons the grid is a box of perfect conductors, whose hidden modes start at energy about 1/b. That is the second range. A photon of momentum k is seen by every grid with b ≪ 1/k.
- The span statement is weak for light. Two parallel planes already see almost every one-photon state (ARGUED); bands178i.md (2) claims this for the actual field at weak coupling.

**Where light would fail (MINE, ARGUED).** Keep the walls of one orientation only, x₁ ∈ bZ. The span statement still holds for light. The screening estimate does not: between two conducting plates the mode with A₁ constant across the slab is a massless three-dimensional field. Given all links in the plates, hidden correlations of light then decay like a power, at every b. The walls of the other two orientations kill exactly this mode, which is why the grid never notices light. So the target is:

> **(Plates)** for one b: conditional on all links in the planes x₁ ∈ bZ, the average size of the correlations between hidden links decays exponentially in time.

At b = 1 the hidden links of each slab form a three-dimensional model of unit quaternions s with action βΣ s_x·(L s_y R^{-1}), the plates' links L, R being drawn from the true law (contraction35.md:95 has the same system). It is a statement about confinement, close to the area law for loops of width b. It excludes the photon, not a massless scalar, whose value on the plates pins it. So it is neither the gap nor implied by it. Unproved; expected to be easy only at small β.

## 2. alt190.md

**Claim** (alt190.md:14–25). β ≥ 1, volume first. For combinations of the six plaquette energies of a four-cube with coefficients summing to zero at each cell: ∫E^{-3}dμ ≤ C·(raw variance) for one time layer, E^{-2} for arbitrary future layers. The core is (8): at almost every spatial momentum p the mass below energy h is ≤ Ch³.

**HOLDS GIVEN** reflection positivity in diagonal planes for these limits. The note takes it from rigidity129i.md (read, not checked). Our record has it for every translation-invariant state (am1-port.md §8, cited in 2770), and that suffices. I followed (2) through match63.md, and (4)–(9), (1). The key step (5) is short and correct: oddness under the exchange of two axes makes all lag coefficients nonpositive, and the difference at small angle is bounded by one term near (π,π), which carries a factor d². The one-face bound also follows from tails138.md. Not followed: §5 (little-oh) and the second half of §6.
GUIDE: for three free photons on 12⁴, (5) holds at all tested momenta and is nearly an equality (0.172 against 0.181 at d = 0.52).

**Use.** For a fixed centred difference the cone |p| ≤ CE adds h³, so its mass below h is O(h⁶), the power on file. New are the form at each momentum, without a logarithm, and the short proof.
For B: it excludes the common direction, the only one B is about. At zero momentum it gives s³·s^{-3} = s⁰ for differences, where light has s^{-2} or less.
Light satisfies it with room: h⁵ in place of h³.

**MINE, ARGUED: energy conservation as the bridge to B.** For light the slice total of (time faces − space faces) is the energy, up to lattice errors, so it creates no zero-momentum state. GUIDE (free photons, 24³ × 80, infinite-volume pattern): the ratio of its covariance to that of S is 0.034, 0.0058, 0.0020, 0.0010 at t = 4, 6, 8, 10, so it falls about as t^{-4}. In the interacting theory the conserved energy contains part of the common direction (trace anomaly):

> **(Conservation)** there is r(β) ≠ 0 such that S_time − S_space + rS (space faces averaged over the two rows of the step) has zero-momentum mass ≤ Ch³ per volume below energy h.

With the known bound on S_time − S_space this gives Cov(S(0),S(t)) ≤ C r^{-2}·V·t^{-3}, that is s⁰ in place of s²: two of the four missing powers, at every β with r ≠ 0. What makes it attractive: r is the running of the coupling. It vanishes for light, and it should vanish at a critical coupling, where B is false. So this step uses what Wilson's action has and its neighbours lack.
Open: (Conservation) itself; the last two powers, which need t^{-5} for differences; and the passage from infinite volume to the box s×(2s)³, where diagonal reflections are missing. The record uses anisotropy coefficients elsewhere; I did not search whether this use is on file.

## 3. spatial189i.md with link188i.md

**Claims.** Reading O = W(X)·(a_e−c_e): the difference of the two time-face forces at one link e, times any function |W| ≤ 1 of the whole row. Volume first, b = min(β,β²):
- spatial189i.md (3): mass of O below energy h ≤ C b h^{5/2};
- (6): ≤ C b (wh)⁴ for a mark of width w;
- (4): every invariant unit state g of energy ≤ h has E|∇_e Pg| ≤ C√b·h^{5/4};
- link188i.md §4: the vectors τ₁O_W span exactly the complement of the invariant states.

**HOLDS GIVEN** the momentum cone (match53.md (2), which needs diagonal positivity) and, for §4, the row independence of link188i.md §3. Followed: the double centring and Σ_y|R(y)|² ≤ Cβ²; the inverse first moment (5); the band count h·h^{3/2}; (6); link188i.md (3), (5)–(7). Read only: the small-β improvement (spatial189i.md:50) and the entropy joining (link188i.md:56–68). The finite form (1) needs no diagonal positivity and holds in the boxes of B.

**Use for E:** a real delocalisation statement. A state of energy h responds to any single link by at most h^{5/4}, and it must respond to some.
**For B: nothing, for a structural reason.** All these marks are odd in time. Their correlations are second time differences, so they do not see the part of Cov(S(0),S(s/2)) that is constant in time. That part is exactly the variance of the level speeds, which Proposition 11 of 2770 uses.
Light: one photon gives h⁴ for local W, and I expect the same for all W. So 5/2 is not sharp, but nothing is excluded.

## 4. match63.md

**Claim** (match63.md:11–19). At one jointly ergodic law with all reflections: every centred local reading of width w has translation density ≤ Cb²/max sin²(q_j/2), hence mass ≤ Cb²(wh)² below energy h. **HOLDS GIVEN** the cone; (3)–(6) and the integration followed with their constants. Already on file. It is the C/|k|² of B, for all local readings.
**For E:** a state of energy h has overlap at most Cwh with anything read in a box of width w, so it is spread over a region of size at least c/h. A free massless scalar saturates the power (the note says so); light has h⁴.

## 5. contraction35.md and degree35.md

**contraction35.md (1): HOLDS**, followed in full (β ≥ 1, finite slice, no limit). Its proof contains the most reusable tool of the list. If an event B on one row has conditional probability ≤ p given the two neighbouring rows, for all their values, then every state with transfer eigenvalue ≥ ρ has mass ≤ ρ^{-2}p on B. So low states are typical for every such local event, with no counting of states. The note applies it to a lower bound c/(β+h²) for the colour Laplacian between two planes. That bound is false for U(1) in the adjoint transports. But it concerns fields, not energies: an SU(2) field that looks like three photons at short distance passes it, and so does an added massless scalar (contraction35.md:106).
**(3): HOLDS.** Every low state sees the product along a straight path of length k ≫ β as uniform, independent of all links off the path. This is the perimeter effect; light has it too. §2 (pinned planes) read only.
**degree35.md (1), (2): HOLD**; (3) not followed. The same for a graph of long paths. It says what low states cannot be: functions of long unsmeared products. Nothing for B.

## 6. strings234.md, field234.md

**strings234.md:5.** Its "slow band" is that of the heat-bath operator H = Σ(1−P_i) on the four-dimensional field, not of the transfer matrix. So §§1–4 say nothing about states of low energy; stopped there. §5 (7) is about the transfer: centred functions of long paths have ‖TF‖∞ ≤ Cε. HOLDS; same content as contraction35.md (3).
**field234.md:3.** The band of the weighted Hodge operator on one-forms, again not states. It could meet B only through a representation of covariances by that operator, and its content (low one-forms avoid fields with parallel plaquette pairs) is the colour statement above. Stopped after §1.

## 7. detect64.md

**Claim** (detect64.md:9–18): if some limit law has spectrum in (0,E], then liminf j^{1/B} ≥ e^{-E}, with j the mean squared score difference per link on the ordinary circle. **HOLDS GIVEN** flow64.md (3), which writes j as a squared gradient (§§2–4 followed, §5 read). It is a criterion: the gap is equivalent to exponential decay of j, and only a power is known. For light j decays like a power. link188i.md §4 is the stronger form. No gain for B.

## 8. Together

A state of energy ≤ h at any β is: readable on walls of spacing c(log(1/h)/β)^{1/3}; spread over size ≥ c/h; changed by any one link by ≤ C√b·h^{5/4}; typical for every event that is rare given both neighbour rows; blind to long raw paths; and seen by differences of the plaquette energies only with weight h³ per momentum. That is a fair portrait of a low state, and it is a portrait of a photon. The parts add up as a description. They do not combine into an exclusion.

Worth work: (Conservation) for B, (Plates) for E. The band principle of contraction35.md and the short proof in section 1 are ready tools.
