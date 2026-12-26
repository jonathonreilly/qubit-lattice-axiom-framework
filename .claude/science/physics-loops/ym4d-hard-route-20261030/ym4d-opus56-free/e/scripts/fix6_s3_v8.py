import sys
p = "work/section3-v7.md"
s = open(p, encoding="utf-8").read()
i = s.index("*The crux in this form.* The infinite-volume limit")
head = s[:i]
new = r'''*The crux in this form.* The infinite-volume limit of the construction is a mixture of vacuum sectors. Let S'(t) be its two-point function of T_{0j} at Euclidean time distance t. Fix one integer
L > max(4,d) and put a = L/(L-4). By Corollary 5 a mass gap in at least half of the sectors follows from one inequality for one number:

> **(VT-crux)** For one infinite-volume limit of the construction there is one distance t_0 >= 1 with S'(t_0) <= (c/2) t_0^{-8a}.

Compared with the crux in the brief: it asks nothing about the number of states in a box, it keeps the separation in time, no vacuum sector has to be selected, and it lives in the continuum, so the cutoff is gone. It has three
costs. It needs the two-point function for all large volumes, where Phi needs one box. It needs the continuum theory as input. And the threshold is absurdly small. The proof gives eps_L of the size exp(-C K^3 log K) with the
constant K = 2K_L of Lemma 6. The third referee counted: for L = 5 this is less than exp(-2*10^27). So if the gap is m, the inequality starts to hold only at a distance of about 10^28/m, and the interval that the theorem then gives
is much smaller than m. The criterion is a statement of principle and not a numerical test.

*Tests.* The proof works word for word for the free Maxwell field and for a product with a massless factor, and it would work for a Coulomb phase of an adjoint Higgs theory. There t^8 S(t) tends to a positive constant (proved for Maxwell, where it is
2/pi^4; expected for the Coulomb phase), and the condition fails at every distance. In SU(2) Yang-Mills t^8 S(t) starts, at short distance, near its value for three free gluons, 6/pi^4 = 0.062, and that is above the threshold. Perturbation theory says
that it starts to decrease: c = B(1 - (5 C_A/9) a_s + ...), from Anselmi, hep-th/9702056, and a second source, checked in record/library/opus56-exercise-2537-check-astra63.md, lines 50-66. Nothing I know, in the record or outside, bounds it at
order-one coupling. **I do not have that input, so the attack stops here.** If the release is right, the whole remaining difficulty is the statement that t^8 S(t) becomes small enough at some distance. The input is weaker on its face than what the versions J, 1019
and CXXVII need (an operator norm on all low-energy states). But by Corollary 3 it is equivalent to the gap in the end.

*How to read it (ARGUED).* Theorem VT is for relativistic theories what the inequalities of Simon and Lieb are for Ising-type models: once one correlation function falls below a fixed fraction of its scale-invariant value, it decays exponentially.
Also, t^8 S(t) is a stiffness, the response of the vacuum to a slow local rotation. The proof of the gap in the 2D O(4) model has two halves: a one-loop term makes the stiffness against a twist fall from scale to scale, and a small stiffness implies decay.
Theorem VT is the four-dimensional analogue of the second half. The first half is missing. The stiffness here is of order one and constant for free fields, and its perturbative decrease stays of order one.

*What a finite computation could do (ARGUED).* If all sectors have a common gap m, the inequality holds strictly at a finite t_0. So one lattice together with an effective bound on its distance to the limit would prove the gap. I saw no such effective
bound, and the distance t_0 is out of reach.

*What Corollary 4 adds.* The set of parameters with a gap is open, in any family of theories in the setting with one exponent d, a common ultraviolet bound and a continuous two-point function. For example: suppose that N = 1 super Yang-Mills has a gap, that the
theories with small gluino mass fit the setting (for their bosonic fields, in the vacuum that the mass selects) with one d and one bound S <= C(1+t^{-2d}), and that S is upper semicontinuous at mass zero for each t. Then a gap survives for small gluino mass. To
reach pure Yang-Mills by such a path one also needs that the set is closed, and that is the crux again.

*Remarks.*
1. No bound on the number of low states is needed. For given L the constant eps_L does not depend on N(E), C or d. The number of particle species enters only through the size of S and W.
2. A gapless theory in this setting cannot have a stress tensor that fades out in the infrared (Corollary 6). This is the contrapositive and is PROVED here in the setting.
3. On a lattice with continuous time only time translations have a local generator. On the Wilson lattice the generator is minus the log of the transfer matrix, which has no known local density. So neither the theorem nor its proof applies there directly.
4. *Sharper forms (sections AT and AU of the same run, not refereed).* Corollary 3 holds with the curl of p in place of p and 10 in place of 8, and the gap is equivalent to t^5 G(t) -> 0, where G(t) is the integral over x of the vacuum two-point function of T_12 at time
   distance t. This G is what lattice groups measure for the mass of the tensor glueball. (One distance is enough for the curl, by the proof of Corollary 2. For G it is not: a very small mass can hide from G at one time.)
5. The record continues from AQ to GD (another 11,000 lines, unrefereed; I read AR to AY, BC, BD, BN to BR, the end of GC and GD, parts of BS to CF, the headings and the checkpoint file). Under further assumptions it derives what a gapless alternative must look
   like on long windows of scales: either a limit with divergent normalisation or a four-dimensional conformal theory with a stress tensor. Its own verdict is that nothing in the reconstruction excludes either.
6. *Three more criteria in the same run that FINISH.md does not report* (its author's marks; not refereed).
   (a) AV, AX and BN to BR: a criterion on the pressure of the Wilson theory at low temperature. See 3.6.
   (b) BS, under the coarse extra bound (BS.1). In a gapless sector the logarithm of the number of states with energy density up to K v^4 is at least c v^3 per unit volume, already among the states with zero momentum and trivial electric character, for most scales v.
   (c) BT to CF, under a compactness hypothesis at fixed period. A gap follows if a certain conditional mutual information between one plaquette and the links at distance L is o((a/L)^3). For distances 1 << L/a <= beta^theta the run proves that it is exactly of the order (a/L)^3.
   The constants inherit the very small constants of AQ. Like (VT-crux), these are statements that hold if there is a gap, and none of them is proved for Yang-Mills.

### 3.6 One temperature is enough: the crux in terms of partition functions

This puts the crux into the language of the brief, the partition functions of the original Wilson lattices. The result is that a bound that grows like the volume of the box is good enough, if its coefficient is small at one low temperature.

*What it rests on.* Sections AT to AW and BN to BR of run 2467 (the same build file, lines 4119-4470 and 6006-6333), which nobody has refereed, and through them the construction of November. I re-derived AV (an exact inequality on the lattice) and AW (a local test
for a gapless sector), and I read AT, AU and BN to BR. The record asks that the pressure, divided by T^4, vanishes in a logarithmic mean over all low temperatures. New here is that **one** temperature is enough, and Lemma B.

*Definitions.* Take the Wilson lattices of the construction: spacing a, spatial torus of physical side P, bare coupling beta(a,P), transfer operator T = M Pi/||M||, where Pi projects on gauge-invariant functions. Put

  Z_{a,P}(t) = Tr T^{t/a},   f(t) = liminf_{P -> infinity} liminf_{a -> 0} P^{-3} log Z_{a,P}(t).

So log Z_{a,P}(t) is the logarithm of the Wilson partition function of the box t x P^3, without the ground state energy of the spatial box, and f(t) is the pressure at temperature 1/t divided by the temperature. f does not increase with t. For free photons
t^3 f(t) = pi^2/45 at every t.

*The inequality behind it (AV.1).* Divide the spatial torus into n equal cells with even sides, and let A_i be operators on the links strictly inside one cell with sum_i A_i A_i* <= 1. Then ( sum_i Tr(T^{L-r} A_i* T^r A_i)/Tr T^L )^n <= Tr T^r/Tr T^L. So a local operation that
does not lower the entropy and creates an excitation of energy below 1/r forces a pressure. The proof is reflection positivity in the walls of the cells.

*Cited result (C) (BR.3 with AW.8).* In a vacuum sector let W(v) = ||P_v L_12(0) Omega|| with L_12 = d_1 p_2 - d_2 p_1. For an integer D call j >= 1 good if W(2^{-j}) > 0 and W(2^{-k}) <= 2^{D(j-k)} W(2^{-j}) for all 0 <= k < j. Let mu be the probability measure on the
sectors, and g_j the measure of the set of sectors that have no gap and in which j is good. There are numbers b, C_1, and for each large D numbers c_D in (0,1] and j_D, such that for 0 < sigma <= 1 and j >= j_D

  c_D g_j - C_1 sigma >= 2q > 0 with q <= 1 implies (b 2^j)^3 f(sigma 2^j/8) >= log(1 + q^2/4).

**Theorem P (PROVED from (C) and (AW.1)).** For each theta > 0 there are c > 0 and t_* such that: if

  (P)  t^3 f(t) <= c t^{-theta} for **one** t >= t_*,

then more than half of the vacuum sectors, in the measure mu, have a gap. c and t_* depend only on theta and on the common ultraviolet constants of the construction.

*Proof.* Suppose that the sectors without a gap have measure g >= 1/2. In such a sector put a_j = log_2(2^{-3j} W(1)/W(2^{-j})). Then a_0 = 0. By (AW.1), a_j does not decrease with j, because W(v)/v^3 does not decrease with v, and a_j <= 3j + C with a common C, because W(1) is bounded and
W(v) >= c v^6 for small v (this is the curl form of Theorem VT, read backwards). The index j is good if and only if h_j = a_j - (D-3) j is at most h_k for every k < j. So the running minimum of h falls only at good indices, each time by at most D - 3. At an index I it is at
least -(D-3) I, since a_j >= 0. At J > I it is at most h_J <= 3J + C - (D-3) J. Hence at most (3J + C)/(D-3) of the indices in (I,J] are not good.

For I >= 1 let J be the smallest integer with J >= (1 + theta/3) I. Then J - I >= theta I/3 and J <= (1 + theta/3) I + 1, so (3J + C)/(J - I) is bounded in terms of theta and C. Choose D so large that at most a quarter of the indices in (I,J] are not good, for every I >= 1 and every sector
without a gap. Averaging over the sectors and over the window, there is j in (I,J] with g_j >= (3/4) g >= 3/8. Put sigma = min(1, c_D/(8 C_1)). Then c_D g_j - C_1 sigma >= c_D/4, and (C) with q = c_D/8 gives (b 2^j)^3 f(sigma 2^j/8) >= eta := log(1 + c_D^2/256), if I >= j_D.
As f does not increase and j <= J,

  f(sigma 2^I/8) >= f(sigma 2^j/8) >= eta b^{-3} 2^{-3J} >= (eta b^{-3}/8) 2^{-(3+theta) I}.

Now let (P) hold at t, and let I be the smallest integer with s := sigma 2^I/8 >= t. Then s < 2t, and f(s) <= f(t) <= c t^{-3-theta} <= c (2/s)^{3+theta} = c (16/sigma)^{3+theta} 2^{-(3+theta) I}. If c is small enough this contradicts the lower bound, for every t so large that I >= max(1, j_D). So g < 1/2. QED

**Lemma B (PROVED: one box is enough to check (P)).** Fix the lattice spacing and the coupling. Let Z(t;P^3) be the plain Wilson partition function of the periodic box with sides t, P, P, P, phi the free energy log Z per site in the limit of large boxes, and F(t;P^3) = log Z(t;P^3) - (number of sites) phi.
Then P^{-3} F(t;P^3) >= 0 does not increase with P, and P'^{-3} log Tr T^{t/a} for the spatial box P'^3 is at most P^{-3} F(t;P^3) for every P <= P'. Hence f(t) <= P^{-3} liminf_{P'} liminf_a F(t;P^3), for every P, with F taken at the coupling beta(a,P').

*Proof.* In each of the four directions the partition function is the trace of the n-th power of a nonnegative trace-class operator, where n is the number of sites in that direction, and (Tr tau^n)^{1/n} does not increase with n. So log Z per site does not increase when a side grows; its limit is phi, and
F >= 0. This gives the first claim. For the second, log ||M|| for the spatial box P'^3 is the limit of (1/n) log Z(n a;P'^3), so it is at least phi (P'/a)^3, and log Tr T^{t/a} = log Z(t;P'^3) - (t/a) log ||M|| <= F(t;P'^3). QED

*In the notation of the brief* F(D;D^3) = log Z(D) - D^4 phi, and Phi(D) = 16 F(D;D^3) - F(2D;(2D)^3). So the crux of the brief implies (P): if Phi(D) <= 1/100 at one physical size for all small a, then F(t;t^3) falls to zero exponentially along t = 2^k D, and Lemma B with P = t gives (P). In the other
direction (P) allows much more. For one t and one P it asks for

  F(t;P^3) <= c t^{-theta} (P/t)^3 for all small a,

and the right side grows like the volume. **So (P) is a weaker input than the inequality in the brief, and it still gives a gap (if the construction and the cited sections are right).** The second test in the brief ("a bound that grows with the box does not count, however slowly it grows") is right for Phi. For (P)
it is too strict: the total number of excitations in the box may be large, only their density must be small. *U(1) test:* photons have F(t;P^3) >= (pi^2/45)(P/t)^3 at every t, so (P) fails there. The step that uses this is (C), the lower bound for the pressure of a gapless sector.

*What it does not do.* c is as small as eps_L, for the same reason. (P) concerns the lattices at a very low temperature, where one expects t^3 f(t) to be exponentially small. I have no way to bound the pressure of the Wilson theory from above at order-one coupling, and the attack stops at the same place.
'''
s = head + new
open(p, "w", encoding="utf-8").write(s)
print("ok", len(s))
