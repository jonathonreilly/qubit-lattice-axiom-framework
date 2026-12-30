# Picks: heat and one-box notes, checked for A, C and D

30 December 2026, Opus 5.6. "Followed" = I re-derived the steps by hand. "Read" = no error seen, not re-derived. "Mine" = my own step, checked by nobody else. No script of the notes was run. V = s^3, G_n = log Tr R^n, D(t) = 2G_t - G_2t.

## 1. Results

1. **None of these notes gives A, C or D, alone or together.** Every inequality below that is proved is also true, in its analogous form, for a free massless field or for any reversible positive chain. C and the premise of D are false for that field. So no combination of these statements alone can give them. A further input that light violates is needed.
2. **No step failed in what I followed.** The main claims of heat212c, hopf218, tensor120, orientation141, period142, hard54, pair66, incident94 and shares218 hold (inputs named below).
3. **Best item: heat212c.md.** It turns D into a statement about a local diffusion on two neighbouring rows, with no frozen links and no volume remainder. For D its equation (2) is ten times better in time than its boxed (1) (section 2, mine).
4. **Second: tensor120.md.** It turns D into forgetting of one bit under heat-bath sweeps, averaged over the true prefixes. It needs no bound for worst-case frozen links.
5. **hopf218 does not help D.** An exact inequality (mine) shows that passing to its s+2 momenta lowers the log heat by at most 3 log s.
6. **No threshold here beats log(7/6).** In the ordinary trace each one is a stronger demand on the same cube. In a free-boson test the boxes need 3 to 10^9 times our volume.

## 2. heat212c.md: HOLDS (followed, all of sections 2 to 4)

**Claim (1).** Any beta > 0, s >= 4, b >= 1 bonds, any B with t = 0.0301 B > 0.0535: Tr P^B <= Z(t - 0.0535). Here Z(t) = Tr e^{-tA} on gauge invariants, and A = (1/max(1,beta)) sum_e grad_e* grad_e for the true stationary law of b+1 rows with their time links.

**Checked.**
- Bridge identity and density h_u h_{1-u} (:29-35); -G' = H/beta (:39); gradient cost 1-2u+14u^2+a u(1-u) (:46); prefix sums and heat (:51-55); gauge average (:59).
- Commutator argument for (4): both moment identities, 8e_p, M_2 <= 656+16e_p, -Delta log mu <= 18 beta also at b = 1 (:75-104).
- Closing arithmetic (:109-114): 24 bV e^{-168t} against at most 16.7 V e^{-168t}.
- Own numerical test of (3) on a circle analogue (beta = 1 and 4, a = 2 and 20): passes. The run at beta = 20 broke down numerically and says nothing.
- Not checked: the transfer to GA30.5 (:116).

**For A, C, D.**
- C: nothing. The bound compares two heats at proportional times. The diffusion trace has no exchange of time and space axes, and that exchange is what heat170i lives on.
- D: a sufficient condition. The massless field satisfies (1). Its pair rates are e^E - 1 (:118), so its Z also behaves like s^3/t^3.

**Mine, for D.** Use (2) (:26) with a = 2, not (1). Then c_2 = arctan(sqrt 3)/sqrt 12 = 0.3023, and

  G_n <= log Z(0.3023 n) + 13 s^3 e^{-0.6046 n} (for n >= 5).

At n = C log s with C > 5 the last term tends to 0. So **D follows from log Z(0.302 C log s) <= s^d**, C > 5, ten times more time than in (1).

**Mine, sketch.** At fixed beta a log-Sobolev inequality for the stationary two-row law, uniform in s, gives log Z(t) <= C s^3 e^{-ct} by hypercontractivity, from the start bound log sup p_{t0} <= C_beta s^3. That gives D. It is a test on the true stationary law only. It is not known beyond strong coupling.

## 3. hopf218.md: (1), (2), (5) HOLD (followed)

**Claim (1).** On any periodic cube, any beta, any step j: the loss g(j) = 1 - ||P^j|| on centred states lies between g_J(j)/4 and g_J(j). J is the s axis momenta, plus two order-two momenta for even s.

**Checked.** Norm and Lipschitz constant 2 of the Hopf map; the momenta 0 and (2p_1,0,0) of the two components (:26); 2 g_J <= 8 E(f) (:33). (2) and (5) follow. Not checked: (3) (needs gram217, adhesion216) and the sharpness examples (:83-86).

**Scope.** It uses only translations, reflections and reversibility. Light satisfies it.

**Does it improve C s^3 n^(-p) for D? No (mine, two lines).** Every translated trace Tr U_g K^n is an integral of a positive kernel, so it is >= 0. Averaging over g, with the identity term e^{G_n}:

  log Tr_{p=0} K^n >= G_n - 3 log s.

- The log heat on zero momentum alone, and so on J, equals G_n up to 3 log s. A bound C s^3 n^(-p) stays what it is.
- "s+2 momenta" are s+2 sectors, not s+2 modes. In a free field all pairs (k,-k) sit in sector 0, so that sector already holds about s^3/n^3 of log heat.
- Light has both properties (loss seen on J, heat s^3 n^-3), and D fails for it. So no entropy or counting argument from these two facts alone can give D.
- The same line gives an equivalence: for d > 0, D holds if and only if it holds on zero momentum.

**Where it does help.** In arguments about one slow state on a finite cube, that state may be taken at an axis or order-two momentum, at the cost of a factor 4 in the loss. It also helps when G_n is O(log s) or smaller.

## 4. shares218.md: (1), (3), (4) HOLD (followed)

- For each character p and k >= 2, the first k-1 centred neutral losses sum to at most 4 times the losses 2..k in p.
- (3): sum_{i>=2} lambda_{p,i}^b <= h_0(B) - 1 + e^{-3 delta B/10} h_0(B), with b = ceil((4+delta)B).
- So a nonzero momentum can hide only **one** level below a quarter of the neutral gap.
- With hopf218: a gap on a cube needs the zero-momentum heat plus one first level at each other momentum of J, instead of s^3 full sectors. This says more than either note alone, but only for finite-cube gaps. For D it is empty, by section 3.
- It uses only translations and reversibility, so light satisfies it.

## 5. tensor120.md: (1) HOLDS given the plaquette moment E beta h_p <= C (followed, sections 1 and 2)

**Claim.** L >= 128, s and L multiples of 4, k = floor(L/64), N >= 2: sqrt(G_L) <= sqrt(Sigma_N) + eps sqrt(Sigma_1), with eps = 4 exp(-(k-1)^2/(N-1)) and Sigma_1 <= C(V + log(2+beta)). Sigma_N sums, over the revealed bits of one row, the autocorrelation of the bit after 2N reversible sweeps with the earlier bits frozen.

**Checked.** G <= I(Y;B) (:26); chain rule and chi-square; support argument, 18k layers < L/2 (:33-35); polynomial (:39-44); fine-bit cost and integration by parts (:60-71). The coarse bits need PR118 (2) (:57), not opened. tails138.md (1), which the reader of report-B followed, gives the same moment. Not checked: section 3, and the limits in section 4.

**For A, C, D.** A, C: nothing. Light satisfies (1), and its Sigma_N falls only like a power of N.

**D, mine.** Fix beta, L = C log s, and N - 1 = floor(2(k-1)^2/((3-d) log s)). Then eps^2 Sigma_1 <= C' s^d. So D follows if Sigma_N <= C' s^3 e^{-gamma N} for some gamma > 0, once C^2 > 2048 (3-d)^2/gamma. Any fixed exponential forgetting per sweep is enough, **on average over true prefixes**. Report-B lists a claim (critic195.md) that bounds uniform over frozen links fail at large beta. This form does not need them. The forgetting itself is unproved and is a dynamic form of the gap.

## 6. orientation141, period142, common140p, hard54: thresholds

- **orientation141.md (2)**: HOLDS (followed, both cases, given critic141.md section 1). r = BC/A - 1 <= 1/316 gives min(O,D') - 1 <= 7r/(1-8r) <= 1/44. O is the ordinary trace on (2M)^3 at time M, and D' the signed twist sum. I also followed the enlargement step critic141.md (5). (5) of orientation141 (:95) not checked. critic142.md improves 1/316 to 1/108 (read; arithmetic checked).
- **period142.md (1), (2)**: HOLD (followed, given critic142.md section 1). Six sets, signs and all table rows recomputed: correct. Needs M >= 1024.
- **common140p.md (1)**: H = 8D_1 + 7D_2 <= 4.2e-5. Identity (2) followed; the rest uses scalar140p, plateau9 and envelope140, not opened. Stopped: when B = C it asks D(M) <= 2.8e-6, about 55,000 times stricter than our 0.154.
- **hard54.md (1)**: HOLDS (followed). Excess <= 1/44 at M >= 1024. (6) recomputed on a grid (smallest slack 0.031). Passing (6) forces our test, so it can only be harder. Sampling parts not checked.

**Against ours.** Ours allows an excess of about 0.08 at time s on side 2s (0.0839 for one level), from s = 4.
- If one of these tests passes through the **ordinary** sum O, the excess is at most 1/44 = 0.023, and ours passes on the same cube.
- They can pass alone only if electric flux is nearly free while neutral states are heavy. I expect that for no confining box (argued, not proved).

Free boson of mass 1 on a periodic cube (my sums):

| Test | Side needed (1/mass) | Volume relative to ours |
|---|---|---|
| ours, log(7/6) | 9.05 | 1 |
| orbit263, 41/50 (large M only) | 8.4 | 0.73 |
| hard54, 1/44 | 12.2 | 3.3 |
| critic142, r <= 1/108 | 16.1 | 10 |
| orientation141, r <= 1/316 | 18.6 | 18 |
| common140p | 34 | 207 |
| period142, k = 3 (.906) | 55 | 1,350 |
| period142, k = 4 (.876) | 78 | 5,600 |
| period142, k = 32 (.637) | 930 | 10^8 |

With glueballs and flux strings added (rough model, masses from memory), our side is about 3.5/sqrt(sigma). The r tests need at least 1.8 to 3 times our volume. In that model a test at our threshold on the **neutral** trace alone would save only a factor 2 in volume.

**Possible extension (mine, not proved).** The signed sum D' of critic141.md has a positive spectrum with one vacuum in every direction, and its sign is invariant under every unimodular change of the periods. Those look like the only inputs of our one-box proof (as summarised in 2667.md, 1.1), so log(7/6) should also work with D' in place of Z. I expect no smaller box from it.

## 7. force62, pair66, incident94: identities for the defect

- **force62.md (1), (2)**: HOLD (followed). D_B = 3s^3 * integral of d(t) dt, with d(t) half the mean squared difference of two conditional forces at one link; d(t) <= 3/(t + 1/(12 beta)). (2) alone gives the trivial s^3 log beta. (3), (4) read only. (7) restates D as exponential decay of a local force difference. (6) is critic62 again.
- **pair66.md (1), (2), (3)**: HOLD (followed). At fixed beta the sum of squared ordered predictions of odd local marks is <= C I(d), and (d-k) I(d) <= 2(G_2k - G_4d). (5), (6) read.
- **incident94.md (1), (2)**: HOLD (followed). The useful line is (2) (:26): sum_{j=m+1}^{L-1} q_j <= G_m - G_L, for every beta and side, with q_j = I(X_1; X_j | X_0). It is simpler and stronger than pair66 (3).

**Direction.** pair66 and incident94 bound information **by** the loss of heat, so they are lower bounds on the heat. C needs the opposite. A reverse bound G_4d <= K (G_d - G_4d) would give only a power law, and light satisfies it with its own K. To beat light, K must be below light's value, and nothing here controls that constant.

**Together (mine).** incident94 (2) with heat170i.md (taken as given), m = d/2, L = 4d, d <= s: q_d <= C log(1+beta) s^3 d^(-1.215). This improves the claim of tree85.md, about s^3/d as quoted in report-A. Light has d^(-4), so it is locality information, not C.

## 8. all250.md with noise249.md: no use for A, C, D

- **noise249.md (1) existence, (2) upper, (7)**: HOLD (followed). Tr P^{3n} <= Tr Q^n <= Tr P^n, where Q acts on records of random directions.
- **all250.md (2), (3)**: the upper half of (3) and section 5 followed; sections 2 to 4 (score bounds, repair of bad faces) read only.
- Stopped there because Q has the same heat as P up to a factor 3 in time. D for Q is D for P with a new constant. C loses more in the factor 3 than it could gain.
- At fixed beta and s to infinity the error n N e^{-c beta K^{4/3}} of all250 (:15) is not small at fixed K. K must grow like (log s/beta)^{3/4}. noise249 (7) has no such error.

## 9. Do several together say more?

- hopf218 + shares218: yes, for the gap of one finite cube (section 4). Not for D.
- incident94 + heat170i: yes, a better information bound (section 7). Not for C.
- heat212c and tensor120: two separate sufficient conditions for D. I found no way to feed one into the other: the first is about the diffusion of a two-row law, the second about sweeps on a pinned circle.
- pair66 + tensor120: tensor120 bounds G **above** by squared ordered predictions of row bits, and pair66 bounds squared ordered predictions of odd marks **above** by the heat loss. To close the loop one must bound the first kind of prediction by the second with a constant better than light's. I tried and have no such step.

## 10. Recommendation

Use heat212c (2) with a = 2 as the form of D to attack: show log Z(0.302 C log s) <= s^d for the two-row law at one fixed beta. Keep incident94 (2) and hopf218 (1) with shares218 (1) as tools. Drop the threshold notes, all250 and noise249 for A, C and D.
