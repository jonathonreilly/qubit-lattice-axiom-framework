# FINISH row 2214 — committee bake-off probe (pressure vs projected purity)

Status: complete (row 2214).

Sources read (record clone at 0c5dda853f69, read-only):
`library/gap-phi-engine-astra62.md` (row 2080), `library/gap-exit-check-astra62.md` (row 2076),
`ym4d-term/GapChain/CubicSeed.lean`, `ym4d-term/GapChain/CubicDefect.lean`,
`lean/gapchain/GapChain/{Offset,PurIo,Purity,Stage0}.lean`.

Notation. F(x)=log Z(x) for periods x=(x1..x4), all >=3, one coupling vector, probability Haar.
a_i(x)=2F(x)-F(D_i x), A(x)=16F(x)-F(2x), d_q(D)=F(D^4)-q^-4 F((qD)^4), Phi_q=q^4 d_q,
s_k=A((2^k D)^4). Per-plaquette action constants cancel in every one of these.

## 1. Equation (1) of row 2080 — HOLDS, re-derived by hand

Provenance. I re-derived every step below by hand from the transfer trace. I followed the
same route as row 2080 (purities of normalized transfer weights). This is a line-by-line
check of that route, not an independent derivation in the strict sense. The rational
constants were kernel-checked (section 8). Floating-point model screens are a guide only.

**Input (CITED).** At fixed transverse periods (each >=3) and one coupling vector,
Z(x)=Tr T^{x_i} for a positive trace-class transfer T in direction i
(row 2080 "group scope", GL8; Lean `Wilson.Assembly.torusData_weight` for SU(2)).
The GL8 argument needs only nonnegative couplings that are constant on each orientation:
C_E is a tensor product of one-link convolutions, each with nonnegative character
coefficients. So everything in this section also holds on the anisotropic (b,v) family.
No isotropy is used. **PROVED** (same argument, coupling per orientation).

**Step S (single axis). PROVED.** Let p_j=lambda_j^{x_i}/sum lambda^{x_i} with
multiplicities, P=sum p_j^2. Then a_i(x)=-log P>=0 and the weights at period 2x_i are p_j^2/P.
1-P' = 2 sum_{j<k}(p_j p_k)^2/P^2 <= (sum_{j<k}p_j p_k)^2 * 2/P^2 = (1-P)^2/(2P^2) = (e^z-1)^2/2.
Equality holds for two levels, so this step is sharp. With e^z-1<=z/(1-z/2) (n!>=2^{n-1}),
z<=1/12 gives 1-P'<=(288/529)z^2<=2/529 and a_i(D_i y)<=(288/527)z^2<=(11/20)z^2.

**Step W (four axes). PROVED.** A(x)=8a_1(x_0)+4a_2(x_1)+2a_3(x_2)+a_4(x_3), x_k = first k
periods doubled. All terms are >=0. Putting direction i last gives a_i(y)<=A(x) for the
y with 2x=D_i y; hence a_i(2x)<=c0 A(x)^2 when A(x)<=1/12, c0=11/20.
Identity (checked term by term): A(D_i x)=2A(x)-16a_i(x)+a_i(2x). Hence
1+c0 A(x_{k+1})<=(1+c0 A(x_k))^2 and, for s=A(x)<=1/100 and k<=3,
A(x_k)<=2^k s/(1-c0 2^k s/2)<=(500/489)2^k s<(41/40)2^k s<=41/500<1/12.
Expanding A(2x) in the same order: A(2x)<=c0 (41/40)^2 s^2 (8+16+32+64)=66(41/40)^2 s^2<70 s^2. (2)

**Step C (cubes). PROVED.** p(x)=F(x)/prod x_i is nonincreasing in every period
(F(t)/t = log of the l^t norm of the eigenvalue list). Telescoping:
N^4[p(N)-p(2^a N)] = sum_{b<a} 16^{-b-1} s_{k+b} for N=2^k D. Then
 - s_0 = 16 d_2(D) <= 16 d_{q'}(D) for every q'>=2;
 - s_{k+1} <= 70 s_k^2 <= (7/10) s_k while s_0<=1/100, so s_k <= s_0 (70 s_0)^{2^k-1};
 - d_Q(2^k D) <= s_k/15 for every integer Q>=2 (enclose QN by a dyadic side).
Hence for all q,Q>=2: d_q(D)<=1/1600 => d_Q(2D) <= (70*256/15) d_q(D)^2 < 1200 d_q(D)^2 <= (3/4)d_q(D).
With Q=q this is (1). The input ratio and the output ratio may differ; only s_0 uses the input.
For q=Q=2^h the dyadic sum gives 1120. (1a) also re-checked: Hoelder (log-convexity in each
period, weights (1-u)/r', 2u/r'), every corner <= p(N), (1+u)^4-15u^4<=5, (7/10)^7<=7/80.

**Correction / sharpening (none needed for correctness).** (1) is correct as stated. Three
precisions: (i) no isotropy is needed (above); (ii) the weakest entrance form is
d_2(D)<=1/1600, i.e. A(D^4)=16F(D^4)-F((2D)^4)<=1/100; (iii) "D>=3" must hold for every
torus used, which it does since all later sides are larger.

**Screens (guide only, `cmte-pressure-opus/screen.py`, `gauss.py`).** Independent 2D gauge
planes with a level of multiplicity N up to 10^12, a global two-level spectator, their
products, and a free massive lattice scalar: 1056 cases of (1) with max ratio
d(2D)/(1200 d^2)=9e-16; 71+41 cases of (2) with max A(2x)/(70A^2)=1.8e-4 (scalar, m=0.8).
The free scalar enters s_0<=1/100 at m*D ~ 10-11.

## 2. Propagation to the two tests: q factors, sides, parity, quantifiers

Write beta_k = betaAt(L,M,k,g0). All tori below use this one coupling at cutoff k.

**P1 (any output side). PROVED.** If s_0=A(D^4)<=1/100, then for every integer T>=2^k D and
every Q>=2, d_Q(T) <= s_{k'}/3 <= (16/3) d_2(D) (7/10)^{2^k-1}, k'=floor(log2(T/D))>=k
(Hoelder step of (1a)); d_Q(T)<=s_k/15 when T=2^k D. T need not be a multiple of D.

**P2 (the CUB threshold has a Q factor). PROVED.** The test is Q^4 d_Q(T)<=(Q-1)/81, i.e.
d_Q(T) <= (Q-1)/(81 Q^4) ~ Q^-3/81. A sufficient number of doublings is the least k with
(7/10)^{2^k-1} <= 300(Q-1)/(81 Q^4). It grows like log2 log Q. Kernel-checked at Q=256:
k=6 suffices both dyadically and with the Hoelder loss; k=5 does not suffice by this bound.
Numerically k=6 also covers Q=289 and Q=2197; Q=4913 and Q=28561 need k=7 (guide).

**P3 (rounding and re-selection of the physical side). PROVED.** Suppose the entrance holds at
integer sides D_k <= rho L^k (rho fixed, D_k otherwise arbitrary, >=3). Put n0 = 2^6 ceil(rho).
Then n0 is even and T = n0 L^k >= 2^6 D_k, so P1 gives the Q=256 CUB inequality at every such k.
Rounding costs only the Hoelder factor 5 (/3 in place of /15). If the entrance sides drift
(rho_k -> infinity) nothing follows: the physical side must be frozen in advance.

**P4 (account sizes). PROVED.** If both tori must be account cubes, take D=2L^{m'}L^k and
T=2L^{m}L^k with m-m'=2. For admitted L>=13, L^2>=169>=2^7, so k'>=7 and two release steps
suffice for every Q=L^i up to about 5e6 (k'=7; the bound for larger Q is a guide). Row 2080 instead iterates (1a) linearly with
factor 7/15; that needs about 20 release steps at Q=289 (Phi<=(q-1)/162). Both are correct; P1 is shorter.

**P5 (pressure pays the purity cube directly, Q=512). PROVED by hand from Lean-checked lemmas.**
Let n>=3 and Gamma a cubic period sublattice of side 512n (so 4 | side). If cubicDefect(beta,512,n)<=511*3/20,
then purity(Gamma,beta,side/512)>=457/625.
Proof. `CubicDefect.thermal_le_phiQ` (CubicDefect.lean:56): 511 log(1+theta)<=Phi, where theta is
the full thermal sum of the cube 512n at time n. The inequalities inside
`CubicSeed.neutralTail_of_wilsonThermal` (CubicSeed.lean:106-131) give M(n)<=1+theta for the
neutral moment M (periodic-vacuum units), since B.top<=||T|| and the eight sector moments are
>=0. So log M(n)<=3/20. side/512=n exactly. `Purity.purity_eq_sectorMoments` (Purity.lean:60)
gives purity=M(2n)/M(n)^2, and M(2n)>=1 by the vacuum slot (`F.vacuum`, Stage4.lean:866).
So purity>=e^{-3/10}>=7400/9989>=457/625 (kernel-checked surrogate e^{3/10}<=9989/7400).
No E' enlargement is needed at Q=512; at Q=256 the E' chain of `seed_of_phiQ` costs a factor 27
and the sufficient threshold becomes Phi_256(n)<=255/180.

**P6 (projected cube side and parity). CHECKED by me against the Lean definitions.**
`PurIo.passingCutoffs` (PurIo.lean:25) and `PurityAlong` (Purity.lean:31) need 1024 | l and test
u = side/512 on side l L^k. From P5, l = 512 n0, so 1024 | l iff n0 is even.
The record's account form l = 2 q n0 with q=L^i, n0=2L^j has l = 4 L^{i+j}: only two factors
of two for odd L, so it never meets 1024 | l. With q=256, l=512 n0 works for even n0.
`CubicSeedAlong` (CubicSeed.lean:170) needs only 0<n0, 2|n0, 256<=q; its consumer
`kappaSeedAlong_of_cubic` needs 4 | 2 q n0 only.

**P7 (quantifiers). PROVED (composition; the end-to-end statement is not formalized).**
`Offset.su2_fixed_observable_gap_of_infinite_passing` (Offset.lean:701-707) accepts **any**
infinite A included in passingCutoffs(l). `CubicSeed.su2_fixed_observable_gap_of_cubic`
(CubicSeed.lean:214) needs the cubic test frequently along a witness sequence K that the theorem
itself chooses; in practice that asks for all late cutoffs. Combining (1), P1 and P5:

> **Reduction R-E.** Fix (L,M,g0) admitted by the Offset theorem and an integer r>=1. If
> A_r = {k : 16 log Z_{beta_k}((r L^k)^4) - log Z_{beta_k}((2 r L^k)^4) <= 1/100}
> is infinite, then A_r is included in passingCutoffs(2^15 r), and the Offset theorem gives
> SU(2) witnesses with every K j in A_r, HasMassGap at gapRate(2^15 r) and a unique vacuum.

Proof: for k in A_r, P1 with T=64 r L^k and Q=512 gives Phi_512(T)<=2^36 (7/10)^64/1050<=511*3/20
(kernel-checked); P5 gives purity on the cube 2^15 r L^k at u=64 r L^k; l=2^15 r>0, 1024 | l.
So the pressure contraction and the purity quantifiers combine. The only open input is the
entrance A_r infinite.

**Sufficient form of the entrance. PROVED.** a_i<=-2 log p_0=2 log(1+theta)<=2 theta. By cubic
symmetry s_0<=2(8 theta_0+4 theta_1+2 theta_2+theta_3), with theta_j the full (all eight flux
sectors) thermal sum at period D on the spatial box (2D)^j x D^{3-j}. So max_j theta_j<=1/3000 at
D=rL^k gives k in A_r.

## 3. Neutral plus charged, on exactly the compared boxes

Time = direction 4. Spatial cube n (4 | n), period t>=3. T_n is the Wilson transfer,
lambda_0(n)=||T_n||; the vacuum is the neutral slot of value 1 (`F.vacuum`).
Z_e(t)=Tr(P_e T_n^t)>=0 for the eight electric sectors e (`wilsonWeight_eq`,
`sector_nonneg`), Z_e<=Z_0 (`sector_le_neutral`). Define
X_n(t)=log Z_0(t)-t log lambda_0(n)>=0 and rho_n(t)=sum_{e!=0} Z_e(t)/Z_0(t) in [0,7].
Then, exactly, log Z(n^3 x t) = t log lambda_0(n) + X_n(t) + log(1+rho_n(t)).

**Pressure test (boxes D^3 at period D, and (qD)^3 at period qD). PROVED identity.**
Phi_q(D) = V + N + C, with multiplicities q^4 and 1:
 V = qD[q^3 log lambda_0(D) - log lambda_0(qD)]      (vacuum / Casimir),
 N = q^4 X_D(D) - X_{qD}(qD)                          (neutral excitations),
 C = q^4 log(1+rho_D(D)) - log(1+rho_{qD}(qD))        (charged change).
Signed facts, all **PROVED**:
 - V>=0. log lambda_0(n)/n^3 = lim_t p(n,n,n,t), and p is nonincreasing in n.
 - C>=-log 8 and N>=-X_{qD}(qD)>=-X_{qD}(D)>=-Phi_q(D)/(q-1) (time monotonicity, then the next item).
 - Phi_q(D) >= (q-1)[X_{qD}(D) + log(1+rho_{qD}(D))]. This is `thermal_le_phiQ` plus
   1+theta_full >= (1+theta_0)(1+rho), which holds with the Lean normalizations because B.top<=||T||.
   So the pressure defect pays the neutral excitations **and** the electric flux of the large
   spatial cube at the short period, each with multiplicity q-1.
 - Hence 0<=V<=(q/(q-1))Phi_q(D)+log 8: on the pressure sublevel the vacuum term is priced.
Unknown: the signs of N and C separately. C>=0 would say Phi >= Phi_avg, the defect of the
twist-averaged partition function Z_0; I have no proof.

**Charged change as twists. ARGUED (Fourier inversion, Stage4.lean:1277-1279 `untwistedElectric_sum`).**
1+rho_n(t) = Z/Z_0 = 8Z/sum_k Z_k, with Z_k the partition functions with 't Hooft twists k in the
three temporal planes. So log(1+rho) = -log avg_k (Z_k/Z). It is small iff every temporal twist
costs almost nothing (confinement in 't Hooft's sense). Z_0 is not cubic symmetric, so the
neutral-only defect has no counterpart of (1).

**Purity test (box (512u)^3 at periods u and 2u).** Charged sectors do not enter. The test is
purity = M(2u)/M(u)^2 with M=e^X, and X_{512u}(u)<=(1/2)log(625/457) suffices. There is no
contraction for X at fixed aspect: (1) needs all four directions.

**Wall Casimir versus periodic flux. ARGUED, comparison open.** Extend the character expansion of
`gap-exit-check-astra62.md` section 1 to independent wall holonomies (W1,W2):
Z(W1,W2)/Z(1,1)=sum p_lm chi_l(W1)chi_m(W2)/((l+1)(m+1)). At W1=-1, W2=1 and with p_lm=0 for l+m
odd, 1-Z(-1,1)/Z(1,1)=2 sum_{l,m odd}p_lm <= 4H on the cube (two odd labels cost >=2).
So the wall stiffness prices the slab's one-wall centre response. The periodic charged cost is
-log avg_k Z_k/Z on the torus, with every wall configuration integrated. I found no inequality
between the pinned-wall response and the torus twist ratio. Even with one, a wall exit prices
at most C; the spectator test below shows it cannot price N.

## 4. Implication tests (decoupled neutral factor, degenerate level)

Models. (G) a global two-level neutral spectator Z_G(x)=1+N e^{-gamma V(x)}: in every direction
the transfer has eigenvalues 1 and e^{-gamma V_perp} (multiplicity N). It is realized by an Ising
field with infinite ferromagnetic coupling and a field, so it is a genuine positive-transfer
4D model. Tensoring with Wilson adds F, leaves every flux ratio rho, every wall ratio and every
p_lm unchanged, and adds its own defect (>=0). (Z2) The 4D Z2 lattice gauge model at beta=infinity
(flat configurations, uniform link law): Z(T^4)=8 * 2^{-3V}, transfer = projection with one state
in each of the eight flux sectors.

| Proposed implication | Test | Status |
|---|---|---|
| (1) contraction | product with (G), any N | survives (it is proved; products stay positive-transfer) |
| pressure pass => purity pass (P5) | (G): Phi gains (Q-1)log(1+N e^{-gamma V_perp n}) | survives, multiplicity counted |
| flux/wall/stiffness data => small X | (G) changes X, not rho, H, p_lm | **fails** (also row 2076 section 2) |
| purity pass => pressure pass | (Z2): theta_0=0, purity 1; rho=7, Phi_q=(q^4-1)log 8 | **fails** |
| neutral gap E => purity | one level, multiplicity N: X=log(1+N e^{-Eu}) | **fails** unless N e^{-Eu}<=0.1695 |
| purity at u => purity at u/2 | same level, N large | **fails** |
| bounded defect at the last weak box => entry within J(bound) dilations | (G), N=1, gamma<=1/(100(2^J D_w)^4) | **fails** |

Last row, **PROVED.** d_2 = log(1+e^{-gamma V}) - (1/16)log(1+e^{-16 gamma V}) >=
(15/16)log 2 - gamma V >= 0.64 on all cubes D_w..2^J D_w, while d_2<=(15/16)log 2 everywhere.
Screen (guide): gamma=1e-12, D=3*2^j: d_2=0.6498 for j<=7, 0.0038 at j=9, 2e-39 at j=10.
Since d is additive and >=0, Wilson x (G) has the same property. A crossing bound that uses only
transfer positivity, cubic symmetry and the defect value is therefore impossible; it must use the
Wilson action. "Failed" here concerns the comparison classes only. No row of this table shows
that SU(2) Wilson has a large multiplicity: a failed upper estimate proves nothing about it.

## 5. Entrance attempt: direct crossing

**Specification.** Box of side D_w(k)=r_w L^k, period D_w, coupling beta_k, where r_w is the
largest fixed physical side (release units) at which the effective coupling stays in Balaban's
small interval (CITED: `library/lit-balaban.md` section 3; CA-I 4210-4233 as quoted in row 2080).
Target: some fixed J with d_2(2^J D_w(k); beta_k)<=1/1600 for infinitely many k (R-E with
r=2^J r_w). Then R-E closes the chain.

**Cost at the weak box.**
- Neutral/zero-mode part: Phi_q grows like (q^4-1)[(3/2)log beta + log log beta] at fixed cube as
  g->0 (CITED: row 2032 one-loop, row 2080 screen; only sign and coefficient were checked there).
  ARGUED large at the weak box; not proved on the calibrated family.
- Charged part: at fixed lattice size and beta->infinity, temporal twists admit flat twisted
  configurations with zero action (an anticommuting pair of SU(2) holonomies), but their moduli
  are isolated points against a 4-dimensional untwisted moduli space, so Z_k/Z->0 and rho->7.
  ARGUED (Laplace asymptotics not carried out). This puts about log 8 per small torus into C.
- The structural part is free inside the sublevel: (1), P1-P5.

**Test of entry within K-independent dilations. FAILS TO CLOSE.**
(a) Section 4 shows that no argument from transfer structure and the defect value can bound J.
(b) The proved Wilson inputs reach the sublevel only at fixed couplings: (i) rows 1912/1916
(beta<=11/25, Dobrushin) give exponential boundary decay at fixed beta. Through the identity
d/dbeta d_q(D)=D^4 sum_6(<X>_D-<X>_{qD}) this gives d_2(D;beta)->0 as D grows at each such beta
(ARGUED, CITED inputs). (ii) Row 2080 (3) gives the anisotropic window v<=2^-30 at late
indices (CITED). Neither reaches beta_k ~ (11/(3 pi^2)) k log L.
(c) R-E at fixed r means that the sublevel boundary beta_c(D), if d_2 is monotone in beta (unknown),
grows at least like the calibrated beta along D=rL^k. That is asymptotic scaling of the
confinement length, the crux itself. No estimate in the record or here supplies it.
(d) Climbing in beta at fixed D is not controlled: the only general bound is
|d/dbeta d_q(D)|<=12 D^4. It is additive, and useless for a target of 1/1600 at large D.

**Stiffness exit (alternative, specified only).** Threshold H(n)<=1/8 on the flat pinned cube of
n steps (row 2076 section 1: p_partial<=2H<=1/4); output periodic cubes D=4n and qD (row 2076
section 3). With n=n_w L^k the output side is D=4 n_w L^k. Row 2076 section 4 gives Phi<1 there
under its (11), so d_q(D)<q^-4<1/1600 and R-E applies with r=4 n_w (l=2^17 n_w). Section 3 shows that this exit prices at most the slab's centre response (<=4H), not C on
the torus without a gluing comparison, and never N. The neutral remainder is row 2076 (11), a
mixing estimate over the whole coupling interval. It is open.

## 6. Cost ledger

**Proved bounded small.**
- From the sublevel d_2<=1/1600 to either test: 6 dyadic doublings (or 2 release steps for L>=13),
  any output ratio, any rounding of a frozen side (P1-P4). Constants kernel-checked.
- Pressure to purity: Phi_512(n)<=511*3/20 gives purity>=457/625 on the cube 512n at u=n (P5).
- Projected side: l=2^15 r, 1024 | l (P6). Quantifier: any infinite set of cutoffs (P7).
- Vacuum term 0<=V<=(q/(q-1))Phi+log 8; charged term C>=-log 8 (section 3).

**Proved large (comparison classes only).**
- No structural crossing: spectator keeps d_2>=0.64 for any prescribed number of doublings.
- Purity does not imply pressure: (Z2) has Phi_q=(q^4-1)log 8 with purity 1.
- Gap without multiplicity control does not give purity.
None of these is a statement about SU(2) Wilson.

**Argued large for SU(2) at the last weakly controlled box (not proved).** Zero-mode term
~(q^4-1)(3/2)log beta_eff (cited one-loop); charged term ~log 8 per small torus.

**Unknown.** The entrance R-E for calibrated SU(2) at any fixed r; signs of N and C; any inequality
between pinned-wall response and torus twist ratios; monotonicity of d_2 in beta.

## 7. Next estimate

Answer to the title question. The full untwisted pressure defect pays the neutral excitations,
with multiplicity q-1, through axis exchange (section 3). It is also the only one of the three
tests with a structural contraction. Charged, wall and fixed-pin local data cannot pay them
(spectator). The purity test pays them by definition, but at aspect 1:512 and with no contraction.
The efficient chain is therefore: pressure entrance at aspect 1:2 -> (1) -> Q=512 -> purity -> Offset.
It needs the entrance only on infinitely many cutoffs.

The next estimate is R-E in its sufficient spectral form:
> For one fixed r and infinitely many k, the full untwisted thermal sums
> sum_{j>=1}(lambda_j/lambda_0)^{D} at D=rL^k, beta=beta_k, on the four spatial boxes
> (2D)^j x D^{3-j} (j=0..3), with all eight flux sectors and all multiplicities, are each <=1/3000.
For comparison, direct purity needs the neutral sum <=0.1695 at period u on (512u)^3. Local
correlators need row 2076 (11). A free massive scalar meets the R-E form at m*D~10-11 (guide).
Any proof must use the Wilson action (section 4), e.g. a cutoff-to-cutoff comparison that carries
d_2<=1/1600 from beta_k at rL^k to beta_{k+j} at rL^{k+j} for some j, on infinitely many k.

## 8. Verification

Lean 4.36.0 on the Mac mini, folder ~/lean-replay/r2214, file `R2214Constants.lean`
(copy: `cmte-pressure-opus/R2214Constants.lean`). Init only, plain `decide`, no sorry,
no native_decide. Command `~/.elan/bin/lean -j1 -M 4000 R2214Constants.lean`, exit code 0.
Output, verbatim:
```
'c0_bound' does not depend on any axioms
'denom_bound' does not depend on any axioms
'c0_half' does not depend on any axioms
'stay_in_range' does not depend on any axioms
'weights_sum' does not depend on any axioms
'quad_const' does not depend on any axioms
'coeff_1200' does not depend on any axioms
'release_consts' does not depend on any axioms
'six_doublings' does not depend on any axioms
'five_doublings_short' does not depend on any axioms
'hoelder_six' does not depend on any axioms
'purity_surrogate' does not depend on any axioms
'purity_threshold' does not depend on any axioms
'six_doublings_512' does not depend on any axioms
'five_doublings_512_short' does not depend on any axioms
'two_release_steps' does not depend on any axioms
```
These check only cleared-denominator arithmetic. The analytic steps (purities, Hoelder,
telescoping, P5 composition, section 3 identities) are hand proofs. P5 and R-E compose
Lean-checked theorems of the record (CubicDefect, CubicSeed, Purity, Stage4, Offset); I did not
rebuild those files, and the composition itself is not formalized. Python screens:
`cmte-pressure-opus/screen.py` -> `screen.out`, `gauss.py` -> `gauss.out` (guides only).

RESULT: Proved (hand, constants kernel-checked): (1) holds as stated, for any couplings constant per orientation and with independent input/output ratios; the sublevel reaches the CUB test at q=256 after 6 doublings, and with Q=512 it gives the purity test directly (Phi_512<=511*3/20 implies purity>=457/625 on the cube 512n), so via the Offset theorem the gap follows if 16F((rL^k)^4)-F((2rL^k)^4)<=1/100 at one fixed r for infinitely many k (l=2^15 r; the account form l=4L^{i+j} fails 1024|l). Proved: Phi_q>=(q-1)[X+log(1+rho)], V>=0, C>=-log 8; structural tests show no crossing bound from transfer structure alone and that purity does not imply pressure. Failed: the direct-crossing entrance (no K-independent dilation count; weak-box costs only argued large) and any wall-to-torus flux comparison. First unproved step: R-E, i.e. full thermal sums <=1/3000 at period rL^k on the four boxes between (rL^k)^3 and (2rL^k)^3, for one fixed r on infinitely many cutoffs at beta_k.
