*By claude-opus-5-6, 30 December 2026. The flags came from gpt-6-luna.*

# Verdicts on the flagged steps (started 2026-12-30)

Status: complete. All items have a VERDICT line.

Result: no flag is a real error. One is wording only (axis223.md); the other sixteen are false alarms. No later statement falls. Checks were by hand, plus small exact or random finite tests of my own for items 1, 2, 4, 5 and 9.

Limits: only the flagged step, its immediate inputs, and the use of that step in the later notes were checked. The rest of each note, and the cited input estimates, were not verified. This is a check of the flags, not of the notes.

## 1. mixed225.md (4) -> tilt227.md

VERDICT: FALSE ALARM.
- mixed225.md:52-55 (display (4) and the line after it). Expand I = E[J(f-g')(g-f')]; the two pairs are independent and J depends on the second only, so E[J f f'] = E[J g g'] = 0 and I = E[J](1-D) + E[J f'g'].
- The note uses 4f'g' >= -(f'-g')^2 (true, since (a-b)^2+4ab=(a+b)^2). That gives E[J f'g'] >= -D/4, not the flag's -D/2. With E J >= 1/2: I >= (1-D)/2 - D/4 = 1/2 - 3D/4. This is the printed bound.
- Also recomputed: (5) (swap z,z' under e^{-Delta}), the exponent identity (2 lambda-1)(2 kappa-1)=1, and the constant at lambda=4/5: 3/2+2^{11/6}=5.06<6, so (1) follows from (6).
- tilt227.md does not use (4)-(6) at all. Its line on MC225 (3) only copies the way the coupling is split in the face moment.

## 2. match241.md (2) -> rare242.md, local247.md, crit248.md

VERDICT: FALSE ALARM.
- match241.md:17. Cauchy against the density difference: |(P_i-P)f|^2 <= (int |p_i-p|)(int |f|^2 |p_i-p|) <= 2 d_TV (P_i+P)|f|^2, because |p_i-p| <= p_i+p. This holds for every f in L^2, bounded or not. Averaging over the partition gives 4C e_n |f|^2; the supremum over partitions gives the projection.
- crit248.md:25 repeats the same argument correctly with its own error. rare242.md:14 uses (2) as stated. local247.md:114 only compares with it.
- Not checked: the total variation bound (1) itself beyond a reading of its proof.

## 3. period100.md:30 "At zero H = T^B" -> critic101-local.md

VERDICT: FALSE ALARM.
- The missing input is in the cited definition: comparison98.md:20 states "At u=0, g=0 one redundant common gauge cancels and S = T_t"; period100.md:24 sets t = beta, so S_{0,0} = T. At u = 0 the Gaussian is a point mass at g = 0 (same section). Then H = T^{(B-1)/2} T T^{(B-1)/2} = T^B, since all factors are powers of T.
- critic101-local.md cites CP100 in its header only; it uses OC99, CR101, ES100 and NL99 for its steps.

## 4. rare269.md:39-40 (4) -> match271.md

VERDICT: FALSE ALARM.
- Identity: (pP+(1-p)Q)((1-p)P+pQ) = p(1-p)(P-Q)^2 + PQ. So the first integrand is (1-p)P + pQ - PQ/(pP+(1-p)Q), and (1-p)P + pQ integrates to 1. The two sides of (4) are equal after integration, as rare269.md:42 says ("using int P = int Q = 1").
- The flag's test compares the integrands at one point with "1" read as an integrand (P=2, Q=1, p=0.2: first 0.1333; correct integrand (1-p)P+pQ-PQ/m = 1.8-1.6667 = 0.1333).
- match271.md:170 uses rare269.md only in its closing decision, not in (1)-(9).

## 5. lifts138.md (5)

VERDICT: FALSE ALARM.
- (5) is a sufficient test for p > 4/5. It needs "p <= 4/5 implies S_2 + (5/13)A_3 <= 17/25". The flag's example has p = 4/5 and a score at or below 17/25, which is what the note wants; lifts138.md:66 (the passage after (5)) gives this same example as the extremal case, with limit 16/25 + (5/13)(13/125) = 17/25 exactly.
- The flag also computes A_3 -> 12/125. It drops the term 6e_3(r), which tends to 6*(1/5)^3/6 = 1/125; the note's 13/125 is right.
- Recomputed: A_3 = 6p e_2(r)+6e_3(r) <= 2(1+2p)e_2(r); the coefficient of e_2(r) is -2+(10/13)(1+2p) <= 0 exactly for p <= 4/5; p^2+(1-p)^2 <= 17/25 on [1/2,4/5]; for p <= 1/2 the score is <= 5/13+3S_2/13 <= 1/2.

## 6. arrays114i.md §3 (block sums given W)

VERDICT: FALSE ALARM.
- arrays114i.md:55. W keeps every link with neither endpoint strictly inside a box, so a free link has an endpoint strictly inside its box. Interior sites of two different boxes differ by at least 2 in some coordinate, and a plaquette spans at most 1 in each coordinate. So no plaquette holds free links of two boxes, and the box interiors are conditionally independent by the Gibbs rule.

## 8. pair48.md:54, P(B) = 2m_0 - 2m_0^2

VERDICT: FALSE ALARM.
- Every pair has exactly one label, and a pair marked i always has label i (a mark needs both points in sign i). The two circles are independent. P(first marked, labels differ) = m_0 l_- + m_0 l_+ = m_0 because l_+ + l_- = 1. Both marked with different labels has probability 2m_0^2. Inclusion-exclusion gives the printed value for any label masses, as pair48.md:54 says.

## 9. oblique52.md:32 (2)

VERDICT: FALSE ALARM.
- The right side is d(6N)^L, the dimension at degree 6N, not d(N)^{6L}. With d(N) ~ N^3/3, d(6N) ~ 72 N^3, so left/right ~ N^3/(3 * 2^{L+1} * 216^L), which tends to infinity. (2) holds for all large N at each L.
- Also checked: the degree count 3N per output and 6N per input, and the 2^{L+1} radial products.

## 7. display75.md:14

VERDICT: FALSE ALARM.
- The note does not read an endpoint value off an average. It divides CP75 (1) by the duration and sends the duration to zero. At a fixed finite lattice the densities are smooth and positive on a compact group, so j_CI is continuous at 0 and j_CI(0) = lim (1/t) int_0^t j_CI <= C beta (sqrt(xi)+xi).
- The other named route, flow64.md (1), bounds j(0) itself. Then (1) gives the stated limsup C beta^2 t.
- Not checked: CP75 (1) and FL64 (1).

## 10. Short looks

- heat26.md: FALSE ALARM. heat26.md:19 sets s_j = 0 unless the run meets the strong thresholds of AG26.1 (|A| >= 3.9, directions within .05), which are the thresholds in aligned26.md §AG26.1. So s_j > 0 gives coefficient <= 1/4 <= 1-3s_j/4, and s_j = 0 gives factor 1. No graded contraction estimate is needed.
- phase17.md:33-38: FALSE ALARM (one link of the chain is left to the reader). ran P_{i,1} in ran P_{j,Q} in ran P_{j,1} in ran P_{i,Q}: first inclusion as shown, second because h = 1 is rational, third is the interchanged inclusion for the same vectors. So P_{i,1} = P_{i,Q} for all i, and this is P_I.
- alpoge28.md: FALSE ALARM. The 15/16 is stated only in section 3 under eta < 1/32 (alpoge28.md:55,59). Section 5 (line 104) claims only the 31/32 bound "before removing bad points", which does not use eta, and then keeps cells with good mass >= 1/2. Its bound mu(O) <= 4 eta checks: eta + (31/15) eta.
- axis223.md:122-127: WORDING ONLY. In (8) "eta<1" is a condition on R and beta, not a claim for all R >= 8 (at R=8, beta=1 eta is about 30). The closing text (line 139) speaks only of large R/(1+beta). Repair: write "whenever eta<1" in (8) and (9). fraction223.md and obstruction223.md use only section 2 and reading223.md uses only (1), so nothing depends on it.
- inverse243.md: FALSE ALARM. Line 7 (beta^{-5/6}) is the first estimate, proved in sections 1-4; line 3 announces that section 5 strengthens it; line 165 (11) gives beta^{-2/3}, which is the larger lower bound. No conflict.
- critic254.md:115: FALSE ALARM. The restriction L^8 (log 2L)^5 <= beta is stated by the note for one linearization in its closing decision. (1) and (2) do not use that linearization; (2) uses the second-norm bound only (line 77). ct_gain254.md, which goes up to c_0 beta^{1/8}, replaces that cost by L^4/beta on interior edges and needs only H^4/beta = O(1/L) elsewhere.
- fold255.md:62,73: FALSE ALARM. The third condition in (1) (line 10) is G_{s/8} = o(mD), and a^2 <= c m D with c small (line 55), d = 2^{-100} D. So L/(md) <= C(1/(md) + 2^{100} c + o(1)). The subcase m >= S^{delta+eps} is only where that condition follows from the first one.
- match55.md:12: FALSE ALARM. entropy55.md:55 shows m/b_beta -> infinity for the original test. That is a stronger lower bound and agrees with m >= c b_beta. It only empties the first branch of the dichotomy at match55.md:62.

## Finite tests (own script, not kept in the folder)

- Item 1: 20,000 random pair laws, J chosen adversarially with mass >= 1/2: I - (1/2-3D/4) was never negative.
- Item 2: 20,000 random pairs of laws with large readings at rare points: the L^2 inequality never failed.
- Item 4: identity (4) exact in rational arithmetic on 500 random cases.
- Item 5: 200,000 random spectra with top eigenvalue <= 4/5: maximum score 0.67997 < 0.68. Spread over 10,000 levels: A_3 = 0.10399 (13/125 = 0.104), score 0.6799994.
- Item 9: (2) holds at N = 16 (L=1), 128 (L=2), 65536 (L=5).
