# Sweep B: what was still live in the four stopped runs (working notes)

R1 = record/ym4d-two-slab-astra63 (row 2459), R2 = record/ym4d-two-slab-b-astra63 (2465),
R3 = record/ym4d-cube-attack-astra63 (2470), R4 = record/ym4d-link-cov-astra63 (2474).
sol = solution.md, cp = CHECKPOINT.md. Line numbers are file lines.

## R1 (notes while reading)
- sol 64-97 "What is missing on the cube": all entries are sufficient conditions, "None has been verified for the actual theory" (74).
- sol 20896 "ARGUED remaining difficulty" fixed-cutoff residual a_inf=0: exchange of tail intersection with adjoining the infinite past; not done.
- sol 15751-15753 (907) Hessian-tail bound: "I have not obtained (907) or another tail bound".
- sol 13074 subvolume bound I=o(L^3) would give a_inf=0 at fixed cutoff. Not done.
- sol 20903-20918 (1210)-(1211) aspect threshold k >= C H^3 log(e+log H). "Both inputs are unproved".
- PROVED IR: sol 15896 (917), 16235 (936), 16342 (943) M(T)<=C T^-theta (represented history + S; theta tiny; photons T^-3 satisfy it).
- PROVED fixed cutoff, no S: sol 8838 (482), 8855ff (483), 12484-12500 (702), 12603 (708), 18066 (1040).
- PROVED under S: sol 18058 (1039) E>=|p|, 18222 (1051) lower edge sqrt(Delta^2+|p|^2), Delta unknown.

## R2 (notes while reading)
- sol.md on file ENDS at sec 131 / eq (792) (line 13695). cp claims secs 132-210, eqs (793)-(1100) "written and reread" (cp 104-186). Those proofs are NOT in the record; only cp digests. grep over review-a finds no other copy.
- cp 186-187: "New major proof secs 211ff ready for fixed accuracy disjoint T-odd, spatially invariant only ... Thus (1101) true bare error C(alpha_raw+e^-P^D) ... No proof alpha small." not written anywhere else.
- cp 180-181 secs 206ff "research plan, no new proof yet": signed (1037) tolerating invariant information; "Physical problem still open".
- cp 188 failures: no (54),(32),(124),(131),(240), no o(P) pressure.
- sol 83, 529, 601, 1728, 1996, 2252, 4880, 6551, 7790, 7974, 8279, 11364, 12543, 12608, 12698: all "unproved input" statements = pure criteria.
- Barriers: sol 4234-4243 (sec 36), 4320-4409 (sec 38) transfer+cone+gap+small scalar covariances do not give TV; sol 4883-4965 (sec 43) pinned Wilson fails.
- PROVED IR, actual Wilson, all beta, all n>=4, no S: sol 12872 (738) 0<=F(n)=log Z(n)-f n^4 <= C beta n^{3-xi}; sol 12860-13185. Only positivity in axial and 2 diagonal transfers enters (12874) so it holds for U(1) too.
- sol 4965-4992 (268),(269); 5070 (273) momentum-space bound C_F/(beta |1-e^{i theta}|^2) no S; "infrared upper bound permitting a massless singularity" (5093).
- Under S: sol 13190-13207 (760),(761); 4125 (232); 5096ff (274),(275) TV of patches; 13631 (788),(789).

## R1 additions
- Phrase search now complete (18000-20900 added). New limitation passages: sol 18226, 18456 ("I have no argument determining which infimum occurs"), 18517 (failed extension to a whole vertical plane), 18604, 18888 (only an upper bound on the physical mass), 21132.
- sol 92: (917) excludes the residual after the cutoff limit "without estimating this tail", so the Hessian-tail input (907) at 15751-15753 is moot.
- R1's a_inf (sol 6328-6352) is the residual thermal log trace per volume, lim p*p1(p). R3/R4's coefficient (R3 sol 5300, R4 sol 11593-11598) is lim t^2 p1(t). The second vanishing is the stronger statement. Both are zero for photons and conformal theories.
- PROVED, no S: sol 9574-9583 (535), 9703-9720 (543)-(544), 12314-12316 (691).

## R3 (notes)
- sol 17693-17705 (1094), 17556-17565 (1086), 17677-17684 (1093), 17757-17765 (1099): response tests. Open: 17688, 17744, 17776 (last line of the file). cp 5, 7.
- sol 16925-16942 (1046) one overlap test per doubling; converse 17013; missing 17015; cp 17.
- sol 17030-17036 (1052), 17366-17371 (1072), 17387-17389 (1074); cp 11 and 13 want the constant K removed for D itself.
- sol 15123, 17481-17488 (1082), 17522: additive two-period obstruction.
- sol 5655-5661 (364), 5701; 13276-13291 (796)-(797), 13401: conditional locality.
- sol 8826, 11620, 11625: near-lightlike count; band count (706) has no bound; the nonabelian grade gap gives only local estimates (11724-11781).
- sol 14427-14434 (882), 14524: small low-energy matrix elements of the stress-tensor derivative give a gap; "I do not have (882) for SU(2)".
- sol 1574-1582, 1679: two artificial systems, equal at short distance beyond all powers, opposite infrared.
- About 28 checkpoint entries plan only "actual Wilson dynamics", "real IR input" or similar (cp 17, 21, 25, 33, 83, 85, 93, 97, 107, 111, 133, 161, 173, 177, 181, 183, 201, 205, 207, 211, 219, 221, 225, 227, 231, 235, 245, 253; 83 and 211 are borderline). None names a mechanism.

## R4 (notes)
- sol 12220-12229 (798'), 12523-12535 (817'), 12540-12546 (818'), 13059-13067 (850'): first-gap implications. Open: 12373, 12633.
- sol 13091-13177 (852')-(858'): zero-momentum version, norm estimates only, no final implication. cp 252, 255.
- sol 12764-12766, 12844, 12885-12893 (840'), 12932: central sectors. cp 237, 240, 243, 246.
- sol 1865-1877 (127'), 2006: other spatial weight with the same SU(2) temporal transfer defeats transfer-only arguments.
- sol 11593-11615 (765'): residual coefficient equals a state count at the light cone.

## Comparison theories
- Words photon, Higgs, Banks, flavour, vortex, 't Hooft, string tension, monopole, instanton: zero hits in all eight files.
- Massless comparisons that do occur: a free Gaussian field (R1 sol 1066, R2 sol 606), and in R3 sec 18 the free two-polarization sum with fluxes (free Maxwell theory on the torus, sol 1586-1615). It is the infrared part of the artificial system that fails the cube test (sol 1660-1677) while keeping period exchange, integer multiplicities, nonnegative translation traces and the short-distance formulas (sol 1574-1582).

# FINAL FINDINGS (A-E)

**None of the live steps is worth a long run.** Each is a restatement of the crux, a looser sufficient condition, or a fact that free photons also satisfy. No run names an infrared input specific to pure SU(2).

**Conventions**
- Folder: `(SSD)/Mac Storage/Work/Codex/ym4d/review-a/record/`. R1 = `ym4d-two-slab-astra63`, R2 = `ym4d-two-slab-b-astra63`, R3 = `ym4d-cube-attack-astra63`, R4 = `ym4d-link-cov-astra63`.
- "sol" is `solution.md` and "cp" is `CHECKPOINT.md`, followed by line numbers.
- "PROVED" is the author's label; I checked no proofs. Comparisons with gapless theories are my reasoning unless a line is cited.
- D(s)→0 (R3) and 𝒞 (R4) are those runs' success statements. Each is claimed to give the gap, conditional on the unrefereed draft `build.md`.

**Missing record:** R2's sol stops at §131 (line 13695). Its cp 104–186 calls §§132–210 written, but only digests of them exist in review-a.

## A and B. Named steps not carried out

No step uses an input specific to pure SU(2); step 4 has only a hint of one.

1. **Response lower bound** (R3 sol 17693–17705; variants 17556–17565, 17757–17765; cp 5, 7).
   - Statement: let Y_L = log Z_L − (1/16) log Z_2L = Phi/16, and y_L the mean plaquette trace on L⁴. Show that δ ≤ Y_L ≤ A implies 6L⁴(y_L − y_2L) ≥ w(log(p/P₀)) on fine meshes at physical sizes p ≥ P₀, with w positive, nonincreasing and ∫w = ∞.
   - Status: not done (17688, 17744, 17776).
   - Gives: D→0, with nothing else missing beyond the drafts.
   - B: the statement discriminates, since at an infrared fixed point Y_L freezes and the response dies like a power of p. But it is the crux as a derivative. Its only input, asymptotic freedom, is shared by many-flavour SU(3) and adjoint-Higgs SU(2).

2. **First gap in one box** (R4 sol 12523–12535, 13059–13067; many-box form 12220–12229; cp 213).
   - Statement: at one large t, with B, C ≥ 2t and S = 2+t+B+C, show t·E₂(t;B,C) ≥ C* log S. It is enough that every mode with energy ≤ C* log S/t is even under reflection of the t circle.
   - Status: not done (12373, 12633; also R3 sol 13401).
   - Gives: 𝒞 by itself.
   - B: photons and conformal theories fail it, because t·E₂ stays bounded. But it assumes a gap, and no way to prove it is named.

3. **"Zero momentum" instead of "even" in step 2** (R4 cp 252, 255; sol 13091–13177).
   - Statement: if every mode with energy ≤ C log S/t has P_t = 0, then 𝒞.
   - Status: partly done. Norm estimates (853')–(858') are written; the residual operator on 2r sparse centres is not handled.
   - Gives: failure forces a mode with P_t ≠ 0 and E ≤ C log S/t. Excluding that mode is the gap again.
   - B: no. A photon with E = |P_t| = 2π/t is such a mode. Only reflection positivity, crossing and analyticity are used.

4. **Remove central-sector offsets** (R4 cp 237, 243; sol 12766, 12885–12893, 12932).
   - Statement: show that every central summand of the algebra generated by short-interval operators is invariant under complex conjugation, using "SU2 order two" or an anomaly.
   - Status: not done; tilted-normal attempts failed (cp 246).
   - Gives: E ≥ |P| in every sector, which R3 sol 11199–11203 already claims on large sections. The whole gap is still missing.
   - B: no, photons satisfy E ≥ |P|. "Order two" was never turned into an argument.

5. **Exclude the additive two-period obstruction** (R3 cp 9, 11, 13; sol 15123, 17481–17488, 17366–17371).
   - Statement: assuming ∫Π dlog s < ∞ (Π = s⁴p₁, p₁ the one-period pressure), show D₁(t) = o(t^(−9/2)) as t→0 for the limiting density. Alternatively, show that test (1052) gives D→0 for every constant K.
   - Status: not done (15123, 17522).
   - Gives: D→0, but only under hypotheses that are themselves unproved.
   - B: no. Massless theories violate those hypotheses, so the step never meets them.

6. **Conditional locality with a time strip unobserved** (R3 sol 5655–5661, 5701; sharper form 13276–13291, 13401).
   - Statement: in a fixed physical box, predict hidden links from local observations that omit one time strip, with mean total-variation error ≤ ε*.
   - Status: not done.
   - Gives: the cube test only together with first gaps. R4 sol 12220–12229 claims that first gaps suffice alone, so this is superseded.
   - B: no, it is a fixed-volume statement.

7. **One overlap test per doubling** (R3 sol 16925–16942, 17015; cp 17; similar inputs R1 sol 66–70, 8235–8243).
   - Statement: at s = 2^j s₀ and L = K√(1+j), on the box (s, Ls, 2s or Ls, Ls), shifting one of two opposite slices by √3·s changes their joint law, modulo a sign, by at most 1/16 for all large j.
   - Status: not done.
   - Gives: D→0, and is equivalent to it (17013).
   - B: it discriminates only because it restates the crux.

8. **Exclude many small energies by comparing box shapes** (R1 cp 481; sol 20903–20918).
   - Statement: find one box, at bounded physical size, with aspect k = L/t ≥ C H³ log(e + log H), where H = Z(t,L,L,L)/λ₀^t.
   - Status: not started.
   - Gives: exponential forgetting of the shift.
   - B: trace comparisons alone cannot do it. The free photon sum satisfies the same exchange and positivity identities (R3 sol 1574–1615), with H ≈ exp(ck³).

9. **Zero residual entropy at fixed cutoff** (R1 sol 13074, 20896; cp 473).
   - Statement: show that the information between an L³ box and the rest of one time slice is o(L³). A stronger matched version asks for a subexponential count of near-lightlike states at one energy density (R3 sol 8826; R4 sol 11615).
   - Status: not done. R1 sol 15893–15897 proves the first only after the cutoff limit.
   - Gives: no extensive zero-temperature entropy. The whole gap is still missing.
   - B: no, photons and conformal theories have none either.

10. **One-slab covariance test** (R2 cp 186–187).
    - Statement: let α be the largest covariance between any function of the neighbouring slices and a function of four slices that is odd under the half-period time shift and invariant under space translations. Show α is small. The planned (1101) bounds the full-slab shift error by C(α + e^(−P^D)).
    - Status: digest only; "No proof α small".
    - Gives: a small two-slab shift error at that size.
    - B: a criterion that photons should fail; no input is named.

## C. Strongest infrared estimates labelled PROVED

**No extra hypothesis, fixed cutoff:**
- R2 sol 12867–12872: 0 ≤ log Z(n) − f·n⁴ ≤ Cβn^(3−ξ) for every β > 0 and n ≥ 4, so Phi(n) ≤ 16Cβn^(3−ξ). It uses only plaquette positivity and geometry.
- R1 sol 12486–12496, 18062–18068: energy ≥ momentum, in lattice form, in every translation-invariant Gibbs state.
- R1 sol 9703–9720: a fixed patch forgets a half-space at distance j at rate j^(−1/2+ε), up to translation invariants.
- R1 sol 8833–8853 and R2 sol 5069–5074: plaquette spectral density ≤ C/|1−e^(ip)|², uniformly in volume. R2 sol 5093 says this permits "a massless singularity".

**Uniform in the cutoff, but conditional on the represented November history and its schedule condition S:**
- R1 sol 16336–16342, R2 sol 13189–13204: log excess ≤ CP^(3−θ), and shifted-slab overlap ≥ exp(−CP^(3−θ)).
- R1 sol 18055–18060, 18222, 18456: E ≥ |p|, with exact lower edge √(Δ²+|p|²). Whether Δ > 0 is undetermined.
- R1 sol 20456–20467: a fixed box forgets a relative shift s like |s|/P² against a whole slab, and |s|/P³ against another box.

Photons satisfy the analogue of every estimate above. None excludes Δ = 0.

## D. Judgement

**None.** Steps 1, 2 and 7 are the crux or the gap in other words. Steps 3, 4 and 9 lead to facts photons share. Steps 5, 6 and 10 only rearrange sufficient conditions, and 8 has no usable input.

The author's own examples point the same way. Two artificial systems agree at short distance beyond all powers, yet one passes the cube test and the other, with a free-photon infrared part, fails it (R3 sol 1574–1582, 1660–1677). Changing only the spatial weight, with the same SU(2) time transfer, defeats transfer-only arguments (R4 sol 1865–1877, 2006).

Over 25 entries in R3's cp give the next step as "actual Wilson dynamics" or "real IR input" (e.g. 17, 85, 173, 205), never with a mechanism. If a new infrared mechanism appears, steps 1 and 2 are the cleanest targets for it.

## E. Not read

- I read all four checkpoints, all headings, and the passages found by phrase searches over the full solution files. Most proof text between those passages is unread, so a step phrased without the search words could be missed.
- Not opened: Lean, Ruby, TSV and log files. The cited drafts (`build.md`, the row 2466 solution) were not reviewed.
- I did not look outside review-a, where R2's missing sections may still exist.
