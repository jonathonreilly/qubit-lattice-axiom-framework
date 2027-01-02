# Theorem FT-phys(b): gap and string tension of the WHOLE theory at one fixed physical size, uniformly in the cutoff

24 December 2026. Written by the subagent `ftp2` (original: `work_k/ftp2/ftp2.md`). This is the final version: the repairs asked for by the referee `ref33` (`work_k/ref33/report.md`, F1 to F8) are worked in, and section 14 contains two additions that are his. It is Theorem FT6 of `attack.md`. The scripts are in `work_k/ftp2/scripts`.

**Sources.** CYM = `work_k/lit/src/ymg_informal/main.txt` (p. = page, l. = line of the text file). ftp_final.md = `work_k/own/flux/ftp_final.md` (Theorem 1, which is Theorem FT5 of attack.md, and sections 2-6; the older file `work_k/ftp/ftp.md` has the same numbers of lemmas and formulas). attack.md = section 2 and Appendix E (Theorem FT, Lemma E1). ref24 = `work_k/ref24/report.md`.
**Marks.** PROVED = proved here, relative to the inputs that are named. CITED = taken from the named place, not checked by me. ARGUED = reasons, no complete proof. NUMERICAL, GUESS as usual.
**Constants.** *Absolute* constants are numbers. All other constants C, c depend only on the data of CYM's first plateau (smoothing index J_0, block ratio L_0 = L(J_0), kernels, exponents, noise constant kappa). These data are chosen before betabar (ftp_final.md 1.2). So no constant depends on N, on betabar or on the torus, unless this is said.

## 0. The result in short

Pure SU(2) lattice gauge theory with Wilson action; two long directions with L_1, L_2 sites, two short ones with S sites; one unit of 't Hooft flux through the short plane. a_0 = 1 is the scale at which the running coupling of CYM is betabar; S = s/a_N with s = 4 ceil((log betabar)^4); the bare coupling beta_N(betabar) is the one of Theorem 1 of ftp_final.md.

**Proved** (Theorem 2 in section 1.4, relative to (I), (II'), (III')). There are betabar_0 and C_* such that for all betabar >= betabar_0 and **all N >= 0**, with L_* = e^{C_* betabar} a_0 and sigma_* = e^{-C_* betabar}/a_0^2:

- *One number.* Z_1(l,l)/Z_0(l,l) >= e^{-C_f betabar} for the boxes l = 2^k·4S, 8 <= 2^k <= betabar^2, uniformly in N and k.
- *Whole theory.* For all L_2 a_N >= L_* the largest eigenvalue of the full transfer operator T(L_2) is simple, it lies in the sector C_2 = +1, and the gap of the whole theory is >= 1/(4 s a_0).
- *String tension.* One unit of electric flux on a circle of length L >= C betabar s a_0 has an energy >= sigma_* L. Every rectangular Wilson loop in the plane (1,2) is at most e^{-sigma_* · area} in infinite volume. sigma_* does not depend on N.
- *Limit N -> infinity.* All bounds are uniform in N and pass to every limit point (section 1.4 (b3) says in which sense). The energy of the electric flux per length stays between two positive numbers, and the block fields have non-trivial limit laws (section 14). It is not proved that the correlations of Polyakov loops do not vanish in the limit.

It is a theorem at weak coupling on all scales, with two short sides that are tiny in units of 1/Lambda; the gap of the whole theory needs a second long side >= L_*, which is much longer than 1/Lambda, or infinite. It is no step towards four long directions.

**What it rests on.** (I) the one-step estimates of CYM in the list of ftp_final.md, section 2, two of which (A10, A11) CYM gives only in prose, and six more printed statements, which are elementary (section 1.3). (II') ftp_final.md's convention (C1), and the choice that the first plateau of the schedule contains all levels j with L_0^j <= betabar; CYM allows this choice. (III') the hypothesis (TW) of ftp_final.md for rectangular tori whose sides are *arbitrary* multiples of s. Nothing else: no gap, no decay and no flow beyond Theorem 1 and these.

**The proof in four steps.**

1. *One number decides* (section 2). If rho = Z_1(l,l)/Z_0(l,l) >= 52 y_k in one box l = 2^k n, y_k = the double exponentially small cap of Lemma E1, then lam_1^-(L) <= e^{-1.9 rho L/l^2} lam_1^+(L) for all L >= l. So a lower bound for rho that does not depend on l is enough.
2. *Flags are rare, uniformly in N and in the volume* (section 5). Let m be the level where a smooth half-instanton of size s stops having large plaquettes: (s/a_m)^2 t_m is about a constant. The probability that a given plaquette at level m is larger than eps t_m is <= exp(-c varpi_m^2). Proof: chessboard estimate for the conditional probability given the fine field. Reflection positivity fails in the short directions, because of the twist; one step of the chessboard goes **from the class {34} to the untwisted class**. The price is the ratio Z_untwisted/Z_{34} to the power 1/(number of cells in the plane (1,2)); this is harmless.
3. *Surgery at level m* (sections 4 and 6). On a field without plaquettes larger than eps t_m one can glue in, inside a block of side 5s in the plane (1,2), an explicit smooth field that changes the twist {34} into {12,34}. The density at level m is an explicit positive function there. The surgery costs a factor e^{-C betabar}, wherever the block stands, uniformly in the volume and in N. So Z_1 >= e^{-C_f betabar} Z_0.
4. *Conclusion* (sections 7-9): transfer matrices.

**Changes against the plan of the brief.** Step 1 of the brief (transfer matrix bounds with the gap) and step 3 (comparison of chains with K_m = 0) are replaced by the chessboard estimate; it needs no gap, no last integral and no second chain. In step 2 of the brief "no flag" is not enough: with one threshold, a field without flags can itself contain a half-instanton, so the walls need not be nearly flat. One needs plaquettes <= eps t_m with a small constant eps; the chessboard gives this at no extra cost.

**Weakest point.** (III'), that is the audit of CYM in ftp_final.md. Inside this file: Lemma 5.2 (reflection covariance and conditional independence of the composite block kernel). CYM states and uses these two facts itself (p.340 l.20681-20700).

**Probabilities** (my own; each one given the parts above it and the inputs (I), (II'), (III'), Theorem 1).

| part | probability that it is right as written, up to repairs of constants |
|---|---|
| Proposition 2.1 (Corollary FT2) | 0.995 |
| section 4 (geometry; also checked numerically) | 0.99 |
| Proposition 5.4 (flags are rare: Lemma 5.2, chessboard across the twist classes) | 0.965 |
| Proposition 6.1 = (b0) (surgery) | 0.98 |
| (b1) and (b2) (gap of the whole theory, flux energy, Wilson loops) | 0.99 |
| (b3) (uniform clustering, limits) | 0.99 |
| **all of Theorem 2, given the inputs** | **0.92** |
| (III') follows from the printed proofs, given that (TW) of ftp_final.md does for bounded ratios of the sides | 0.98 |
| (TW) follows from the printed proofs (number of ftp_final.md) | 0.90 |
| together: Theorem 2 follows from the printed proofs of CYM | 0.81 |
| the printed estimates of CYM are correct | not assessed |

---

## 1. Setting and statement

### 1.1 Boxes and sectors (as in ftp_final.md 1.1)

r(u) = |u - 1| for unit quaternions u. T is the torus with (L_1,L_2,S,S) sites, tau a twist class, here ∅, {34} or {12,34}, eta a cochain of class tau, and

    Z_tau(T;beta) = int dV exp( - (beta/2) sum_p r(eta_p V_p)^2 ) ,   Z_0 = Z_{34} ,  Z_1 = Z_{12,34} ,  Z_∅ = Z without twist.        (1.1)

E_∅, E_0, P_∅, P_0 are the expectations and probabilities of the classes ∅ and {34}. For the sectors C_2 = ±1 of the electric flux in the direction 2

    Z^±(L_1,L_2) = (Z_0 ± Z_1)/2 = sum_j lam_j^±(L_2)^{L_1} ,    symmetric in L_1, L_2 ,    lam_1^± > 0        (1.2)

(ftp_final.md (1.2)). T(L_2) is the transfer operator in the direction 1. Put rho(l) = Z_1(l,l)/Z_0(l,l), a number in (0,1], and Y^±(t;L) = sum_{j>=2} (lam_j^±(L)/lam_1^±(L))^t.
*Units.* In sections 2, 7, 8, 9 and in the statement of Proposition 6.1 the lengths l, L, L_i and n = 4S are numbers of fine lattice sites. In sections 3 and 5 the sides l and s of the box are physical lengths (a_0 = 1), and n_j (later n) is the number of sites at level j. The boxes are the same: l = 2^k·4S fine sites = 2^k·4s physical. In section 4 and in the proof of Proposition 6.1 the geometry is measured in the spacing of the working level, where the short sides are q = s/a_j.

### 1.2 Levels (as in ftp_final.md 1.2, 4.1)

a_0 = 1, a_{j-1} = L_j a_j, L_j odd and >= 3; bh_j = betabar + b log(1/a_j); r_j = (log bh_j)^2, varpi_j = exp((log log bh_j)^2), t_j = bh_j^{-1/2} varpi_j, delta_j = bh_j^{-11/10}, w_j = exp(-varpi_j^{1/5}).
lam = log betabar, s = 4 ceil(lam^4), S = s/a_N, nu' = 1/100, C_3 = (2 betabar)^{nu'}, and with c_2 = a_*/240, a_* the smallest support exponent of the schedule,

    e_j = exp( - c_2 s/(a_j r_j) ) <= exp(-4 c_2 lam^2) .        (1.3)

V^{(N)} is the fine field, V^{(j)} the block field at level j <= N. For the class tau on T let rho_j^tau(V) be the density of V^{(j)} with respect to the product Haar measure on all links of level j, normalized to int rho_j^tau = Z_tau(T;beta_N). (I write rho_j^tau for densities and rho(l) for the ratio (Z_1/Z_0)(l,l).)

### 1.3 Hypotheses

**(I)** The one-step estimates P1-P27 and A1-A11 of ftp_final.md, section 2 (A10 and A11 are given by CYM in prose only; A11 is used in (3.1), A10 in Lemma 3.1), and six more printed statements (Q4 is not needed, see Lemma 5.1; and that the law of the tags does not contain the coupling is implicit in p.37 l.2057-2094, because the tests use the fields and fixed numbers only):

| no. | statement | place |
|---|---|---|
| Q1 | the block kernel, averaged over trees and tags, is covariant under gauge transformations, translations of the coarse lattice and the signed coordinate group H (reflections included); the conditional averages of functions of V^{(j)} given V^{(N)} are covariant under translations and reflections | p.38 l.2109-2113 (gauge transformations and H); p.340 l.20679-20683 (translations and reflections) |
| Q2 | a coarse link depends on the fine links, tags and noises within a distance C(J+1) coarse spacings; the radii of successive kernels add | p.37 l.2043-2090 (patches of side (2J+6)L); p.340 l.20683-20690 |
| Q3 | for disjoint dependence regions the sampled choices are conditionally independent given the fine field | p.37 l.2091-2094; p.340 l.20691-20693 |
| Q4 | neighbouring thresholds: 1/2 <= t_{j-1}/t_j <= 2 | p.38 l.2150-2151 |
| Q5 | c_d >= c_J > 0 and b_f >= c_J > 0 in the clipped base action | p.40 l.2244-2247, p.45 l.2566-2569 |
| Q6 | J_j - J_{j-1} in {0,1}; every plateau may be prolonged | p.198 l.12110, p.196 l.11981-11983 |

**(II')** (C1) of ftp_final.md (discrete choices once, on the infinite lattice), and: the first plateau of the schedule is so long that J_j = J_0, L_j = L_0 for all levels j with L_0^j <= betabar. By Q6 this is a possible choice: the reference sequence and the plateaus are fixed after betabar and before the bare coupling (p.194 l.11877-11890, p.196 l.11979-11984). The constants of the first plateau do not depend on its length. Theorem 1, the spacings a_N and the bare couplings beta_N are taken for a schedule of this kind; its proof uses constants of the first plateau and the printed conditions on the later stages only.

**(III')** The hypothesis (TW) of ftp_final.md, section 3.3 (start, one step and local rule for real data, with M1-M3), for all pairs (T,tau) such that the four physical sides of T are *arbitrary* positive multiples of s and tau is ∅, one plane, or two disjoint planes; with the printed constants, which do not depend on the period (p.39 l.2190-2196, p.46 l.2629).
*Remark.* ftp_final.md fixes a finite set K_0 of ratios. K_0 enters there only in the constant K^4 of (4.9) and in section 5, not in (TW), Lemma 4.2, (4.6) or Proposition 4.3. In the audit only the shortest side is used. I use the ratios up to 4 betabar^2, and only the tori with the physical sides (l,l,s,s), l = 2^k·4s, and the classes ∅, {34}, {12,34}. (For (b1) to (b3) alone the one value 2^k = 2^{k_*} is enough.)

**Theorem 1** of ftp_final.md is used in the form: R^±(4S;8S;beta_N) <= 0.0198 for betabar >= betabar_0 and all N. By Lemma E1 of attack.md, applied with n = 4S, every eigenvalue lam_j^±(L_2), j >= 2, is <= e^{-1/(4S)} lam_1^±(L_2) for all L_2 >= 8S.

### 1.4 The theorem

**Theorem 2.** Assume (I), (II'), (III'). There are a constant C_f of the first plateau and a number betabar_0 such that for all betabar >= betabar_0 and **all N >= 0**, with s, S and the bare coupling beta_N as in Theorem 1, the following holds. Put C_* = C_f + 1, sigma_* = e^{-C_* betabar}/a_0^2, L_* = e^{C_* betabar} a_0, and l_* = 4 s 2^{k_*} a_0 with the power of two 2^{k_*} in [C_f betabar + 3, 2 C_f betabar + 6).

(b0) rho(l) >= e^{-C_f betabar} for every l = 2^k·4S with 8 <= 2^k <= betabar^2.

(b1) For all integers L_2 with L_2 a_N >= L_* the largest eigenvalue of T(L_2) on the whole space is simple and lies in the sector C_2 = +1; every other eigenvalue is at most e^{-1/(4S)} times it. So the gap of the whole theory is >= 1/(4 s a_0). For every delta in (0,1) and betabar >= betabar_0(delta) it is even >= (1-delta) pi/(s a_0).

(b2) For all integers L_2 with L_2 a_N >= l_*: lam_1^-(L_2) <= exp(-sigma_* a_N^2 L_2) lam_1^+(L_2). So the energy E(L) = a_N^{-1} log(lam_1^+/lam_1^-)(L/a_N) of one unit of electric flux on a circle of physical length L satisfies E(L) >= sigma_* L for L >= l_*.
In infinite volume (L_1, L_2 -> infinity) every rectangular loop with sides R_1, R_2 (physical units) in a plane (1,2) has |<(1/2) tr U_C>| <= exp(-sigma_* R_1 R_2).

(b3) *Limits.* Let omega_N be the infinite volume state on Z^2 x (Z/S)^2, the limit of E_0 on the boxes L x L x S x S for L -> infinity (it exists). An *observable of size h* is a sequence A = (A_N) of measurable gauge invariant functions with |A_N| <= 1, A_N depending only on the links with |x_1|, |x_2| <= h/a_N, h independent of N. Let tau_x be the shift by the physical distance x in the direction 1 or 2.
 (i) For observables A, B of size h, all N and x >= 2h + 2a_N: |omega_N(A_N tau_xB_N) - omega_N(A_N) omega_N(B_N)| <= exp(-(x - 2h - 2a_N)/(4 s a_0)).
 (ii) For t >= l_* let omega_{N,t} be the state on the circle of length t in the direction 1, infinite in the direction 2. If A, B are observables that depend on |x_2| <= h/a_N only and change their sign under the centre transformation C_1, then |omega_{N,t}(A_N tau_xB_N)| <= exp(-sigma_* t (x - 2h - 2a_N)) for shifts x >= 2h + 2a_N in the direction 2. For the Polyakov loops p of the fine field: 0 < omega_{N,t}(p tau_xp) <= e^{-sigma_* t(x-x_0)} omega_{N,t}(p tau_{x_0}p) for x >= x_0 > 0, x and x_0 in a_NZ.
 As all numbers are bounded and the bounds do not depend on N, every sequence of N has a subsequence on which these numbers converge for any countable family of observables and shifts, and **every such limit satisfies the same bounds**. Examples: A_N = E[F(V^{(j)}) | fine field] for a bounded gauge invariant function F of finitely many block links of a fixed level j. So every weak limit point of the laws of the block fields clusters exponentially with a rate >= 1/(4 s a_0), and block Polyakov loops of length t at the distance x have a correlation <= e^{-sigma_* t (x - const a_j)}.

Status: PROVED relative to (I), (II'), (III') and Theorem 1.
I do not claim that the limit N -> infinity exists: CYM's convergence statement is for the cubic periodic torus.

---

## 2. One number decides (Corollary FT2)

**Caps.** Let n = 4S and a_j = 2^j n in this section (these a_j are box sides, not spacings). By Theorem 1, R^±(n;2n) <= 0.0198 <= 0.164. So the table in the proof of Lemma E1 (attack.md) applies to Z^+ and to Z^-. With

    y_3 = 5.05·10^{-5} ,  y_{j+1} = (2.1 y_j)^2 ,   that is   y_j = (1/4.41) exp( - 1.0512 · 2^j )  (j >= 3) ,        (2.1)

it says: Y^±(a_j;L) <= y_j for 2n <= L <= (3/2) a_j, and Y^±(a_j;L) <= 2.1 y_j for 2n <= L <= 3 a_j, for all j >= 3.
(4.41 y_{j+1} = (4.41 y_j)^2 and log(4.41 y_3) = -8.4097 = -1.0512·8. For j = 3 the first bound is the last row of the table, the second one the step X = 2.1 y.)

**Proposition 2.1 (PROVED; the brief's Corollary FT2, checked).** Let k >= 3, l = a_k and rho = rho(l) >= 52 y_k. Then for all integers L >= l

    lam_1^-(L) <= exp( - 1.9 rho L/l^2 ) lam_1^+(L) .        (2.2)

*Proof.* Put r(t;L) = Z^-(t,L)/Z^+(t,L), symmetric in t and L, and r_j = r(a_j;a_j).
(A) For h >= b: Z^-(h,a) = sum lam_i^-(a)^h <= (sum lam_i^-(a)^b)^{h/b}, and Z^+(h,a) >= lam_1^+(a)^h = [Z^+(b,a)/(1+Y^+(b;a))]^{h/b}. So r(h;a) <= [r(b;a)(1+Y^+(b;a))]^{h/b}.
(B) Double one side of a_j x a_j, use the symmetry, double the other side: r_{j+1} <= r_j^4 (1+y_j)^4 (1+2.1y_j)^2, because Y^+(a_j;a_j) <= y_j and Y^+(a_j;2a_j) <= 2.1 y_j. So log r_{j+1} <= 4 (log r_j + 2.05 y_j), and by iteration

    4^{-i} log r_{k+i} <= log r_k + 2.05 sum_{i' >= 0} 4^{-i'} y_{k+i'} <= log r_k + 2.06 y_k .

Z^± = (Z_0 ± Z_1)/2 gives r_k = (1-rho)/(1+rho), so log r_k <= -2 rho. (If r_k = 0 there is nothing to prove; lam_1^- > 0 excludes it.)
(C) Let a_j <= L < 2a_j, j >= k. By (A) and the symmetry r(a_j;L) = r(L;a_j) <= [r_j(1+y_j)]^{L/a_j}. Also Z^-(a_j,L) >= lam_1^-(L)^{a_j} and Z^+(a_j,L) = lam_1^+(L)^{a_j}(1+Y^+(a_j;L)) <= lam_1^+(L)^{a_j}(1+2.1y_j). So

    log( lam_1^-(L)/lam_1^+(L) ) <= (1/a_j) [ (L/a_j)(log r_j + y_j) + 2.1 y_j ] <= (L/a_j^2)( log r_j + 3.1 y_j ) .

With a_j^2 = 4^{j-k} l^2 and (B) the right side is <= (L/l^2)( -2 rho + 2.06 y_k + 3.1 y_k ) <= -(L/l^2)(2 rho - 5.2 y_k) <= -1.9 rho L/l^2. QED

So one lower bound for rho(l) that does not depend on l is enough: y_k falls double exponentially in k, and 2^k may be as large as a power of betabar.

---

## 3. What is used from the renormalization group

Everything in this section is on tori T with physical sides (l,l,s,s), l = 2^k·4s, 2^k <= betabar^2, and for the three classes tau = ∅, {34}, {12,34}. n_j = l^2 s^2/a_j^4 is the number of sites at level j. As in ftp_final.md, all chains start with the same bare coupling beta_N.

### 3.1 Facts

- **(D1)** (ftp_final.md, Proposition 4.3 and (TW)) The chain on (T,tau) is admitted from level N to level 0: the coupling beta_j^tau is in the band [bh_j/2, 2 bh_j], and rho_j^tau has exactly the form (7.4) with norm(E_j) <= delta_j, norm(K_j) <= w_j and a scalar v_j^tau. This is an identity between functions; every step preserves the integral (ftp_final.md, Lemma 3.3).
- **(D2)** (ftp_final.md (4.6), for T against T_*, used twice) For two classes tau, tau' on T and every level j

      |beta_j^tau - beta_j^{tau'}| <= 8 C_3 e_j ,     norm( sigma E_j^tau - sigma E_j^{tau'} ) <= 8 C_3 e_j delta_j ,        (3.1)

  sigma = the part of the short labels (complete support in a box of physical side <= s/20 - 2a_j); a label that is not short has a cover number d_{r_j}(X) > ell_j >= s/(120 a_j r_j) (ftp_final.md, Lemma 4.1).
- **(D3)** rho_j^tau >= 0 almost everywhere: it is the density of the image of the positive Wilson measure under positive kernels (CYM p.340 l.20679-20683; compare p.197 l.12077).

**Lemma 3.1 (scalars at every level; PROVED relative to ftp_final.md section 4).** |v_j^tau - v_j^{tau'}| <= C bh_j^{3 nu'} e_j for all 0 <= j <= N. So n_j |v_j^tau - v_j^{tau'}| -> 0 for betabar -> infinity, uniformly in j with a_j >= 1/betabar, in N, and in l <= betabar^3.
*Proof.* This is F2 of ref24 for the twisted tori. By (3.3) of ftp_final.md and v_N = 0, v_j = sum_{i=j}^{N-1} (a_j/a_i)^4 g_{i+1}. The proof of Proposition 4.4 in ftp_final.md gives |g_{i+1}^tau - g_{i+1}^*| <= C_4 (4C_3+1) bh_{i+1}^{nu'} e_i for each class; here * is the torus T_*. Put x = (a_j r_j)/(a_i r_i) >= 2^{i-j}, so that e_i = e_j^x. As bh_{i+1} <= 2^{i+1-j} bh_j, one has r_i <= r_j (1+i-j)^2, so (a_j/a_i)^4 <= x^4 (1+i-j)^8, and bh_{i+1}^{nu'} <= 2·2^{(i-j)nu'} bh_j^{nu'}. By (1.3) e_j is as small as we like, so e_j^{x-1} beats all the other factors, and the sum over i is at most twice its first term. With C_3 <= (2 bh_j)^{nu'} the first claim follows. n_j <= betabar^6 s^2 betabar^4 is a power of betabar, and e_j <= exp(-4 c_2 lam^2) is smaller than every power. QED

### 3.2 Bounds that follow from (7.4)

A_base(V) = (average over channels of) sum_p [ (c_d/2) r(U_p)^2 + (1/2)|(ell_U k(U))_p|^2 ], U the lift of V, U_p = eta_pV_p. "No flag at level j" means r(eta_pV_p) <= t_j for all p. Let c_a = min(1/2, c_d/2, b_f).

**Lemma 3.2 (PROVED relative to (D1), (D3)).** Let betabar >= betabar_0, j a level of the first plateau.
(a) For all fields 0 <= rho_j^tau(V) <= exp( v_j^tau n_j + 2 n_j - c_a beta_j^tau sum_p min(r(eta_pV_p), t_j)^2 ).
(b) If V has no flag, rho_j^tau(V) = exp( v_j^tau n_j - beta_j^tau A_base(V) - sum_i I_i(V) ), I_i the terms beta C_3r_3, beta C_4r_4, C_2r_2, E_i of (7.4).
(c) If r(eta_pV_p) <= 4 bh_j^{-1/2} for all p, then rho_j^tau(V) >= exp( v_j^tau n_j - C n_j ).
*Proof.* As Lemma 5.1 of ftp_final.md, which is written there for j = 0. The terms with their indicators satisfy sum_i |1_{G_i}I_i| <= C n_j (beta_j t_j^3 + beta_j t_j^4 + Ups_j t_j^2 + delta_j) <= n_j on all fields, because beta_j t_j^3 <= 2 bh_j^{-1/2} varpi_j^3. The sum over the admissible families is 1 if there is no flag, and at most e^{n_j w_j} <= e^{n_j} in absolute value always.
The clipped action is >= sum_p u(r_p), u(r) = c_d r^2/2 for r <= t_j and b_f t_j r for r > t_j; so u(r) >= c_a min(r,t_j)^2. This gives (a). (b) is Lemma 5.1 (b) of ftp_final.md. In (c) there is no flag, since varpi_j >= 4, and beta_j A_base <= 2 bh_j · C n_j · 16/bh_j. QED

For the Wilson density at level N (v_N = 0, A = A_W = (1/2) sum r^2, no other terms) all three statements are trivial.

---

## 4. Geometry: gluing in half a unit of topological charge

This section is elementary and has explicit constants. q >= 60 is a multiple of 4 (later q = s/a_j), B^+ = {0,...,5q}^2 x (Z/q)^2, and eta = -1 on the plaquettes (x;3,4) with x_3 = x_4 = q-1, eta = 1 on all others.
*The covering picture.* W = {0,...,5q}^2 x Z^2 is the cover of B^+. Lifts: U(x,mu) = z(x,mu) V(x,mu) with z(x,4) = (-1)^{floor(x_3/q)} if x_4 = -1 mod q, z = 1 on all other links. Then U_p = eta_pV_p, and

    U(x+qe_3,mu) = chi_3(x) U(x,mu) chi_3(x+e_mu) ,  chi_3(x) = (-1)^{floor(x_4/q)} ,     U(x+qe_4,mu) = U(x,mu) .        (4.1)

A field or function on W with values in SU(2) or su(2) is called *twisted periodic* if a shift by qe_3 acts as Ad(i sigma_1) and a shift by qe_4 as Ad(i sigma_2). Let G: W -> SU(2) satisfy

    G(x+qe_3) = i sigma_1 G(x) chi_3(x) ,     G(x+qe_4) = i sigma_2 G(x) .        (4.2)

(The two rules are compatible, because i sigma_1 i sigma_2 = - i sigma_2 i sigma_1 and chi_3(x+qe_4) = -chi_3(x).) Then U -> W, W(x,mu) = G(x)U(x,mu)G(x+e_mu)^{-1}, is a bijection between the fields with (4.1) and the twisted periodic fields, and r(W_p) = r(eta_pV_p).

**Lemma 4.1 (a good gauge near the flat twisted field; PROVED).** Let r(eta_pV_p) <= t' for all plaquettes of B^+ and q^2 t' <= c_9 := 1/4000. Then there is G with (4.2) such that W(x,mu) = e^{iX(x,mu)·sigma}, X twisted periodic, |X| <= 60 q t'.
(An axial gauge gives only q^2 t'. The bound of order q t' is needed in Lemma 4.3.)
*Proof.* Let o = (o_1,o_2,0,0), o_1 = o_2 the integer part of 5q/2, and o_g = o + g for g = q n_3 e_3 + q n_4 e_4. For two points let C(a,b) be the path that changes the coordinates one after the other in the order 1, 2, 3, 4, and U(C) the transport along C.
*(i) One base point.* The loop C(o_g,x), (x,x+e_mu), C(o_g,x+e_mu)^{-1} bounds at most |x-o_g|_1 plaquettes. If |x_i - (o_g)_i| <= q for i = 3, 4, this number is <= 8q. So G_g(x) := om_g U(C(o_g,x)), om_g in SU(2), satisfies |G_g(x)U(x,mu)G_g(x+e_mu)^{-1} - 1| <= 8 q t'.
*(ii) The constants om_g.* Let H_3, H_4 be the transports from o to o+qe_3 and to o+qe_4 along straight lines. The square over them has q^2 plaquettes, and by (4.1) its boundary has the transport -H_3H_4H_3^{-1}H_4^{-1}. So |H_3H_4 + H_4H_3| <= q^2 t' =: eps_1. By the argument after (5.5) of ftp_final.md there is om_0 in SU(2) with |H_3 - om_0^{-1} i sigma_1 om_0| <= 0.51 eps_1 and |H_4 - om_0^{-1} i sigma_2 om_0| <= 0.75 eps_1. Put om_g = (i sigma_2)^{n_4}(i sigma_1)^{n_3} om_0.
By (4.1), U(C(o_{g+qe_3},x+qe_3)) = chi_3(o_g)U(C(o_g,x))chi_3(x), chi_3(o_g) = (-1)^{n_4}, and om_{g+qe_3} = (-1)^{n_4} i sigma_1 om_g. So G_{g+qe_3}(x+qe_3) = i sigma_1 G_g(x) chi_3(x), and in the same way G_{g+qe_4}(x+qe_4) = i sigma_2 G_g(x).
*(iii) Neighbouring base points.* Let g' = g + qe_i, i = 3 or 4, and |x_j - (o_g)_j|, |x_j - (o_{g'})_j| <= q for j = 3, 4. Moving the straight piece from o_g to o_{g'} through the path C(o_{g'},x) costs at most 6.2 q^2 plaquettes. The transport from o_g to o_{g+qe_3} is H_3, that from o_g to o_{g+qe_4} is (-1)^{n_3}H_4, both by (4.1). With (ii) one finds |om_{g'} U(C(o_g,o_{g'}))^{-1} om_g^{-1} - 1| <= 0.75 eps_1, and so |G_{g'}(x) - G_g(x)| <= 7 q^2 t'. For diagonal neighbours the bound is 14 q^2 t'.
*(iv) The average.* Let Lam(u) = max(0,1-|u|) and psi_g(x) = Lam(x_3/q - n_3) Lam(x_4/q - n_4). Then sum_g psi_g = 1, at most four terms are not zero, and sum_g |psi_g(x+e_mu) - psi_g(x)| <= 2/q. Put M(x) = sum_g psi_g(x) G_g(x) (a quaternion) and G = M/|M|. By (ii) M and G satisfy (4.2). By (iii) |M(x) - G_g(x)| <= 14 q^2 t' <= 0.01 for the g with psi_g(x) > 0, so |M| >= 0.99. As sum_g (psi_g(x) - psi_g(x+e_mu)) = 0,

    M(x)U(x,mu) - M(x+e_mu) = sum_g psi_g(x) [ G_g(x)U(x,mu) - G_g(x+e_mu) ] + sum_g ( psi_g(x) - psi_g(x+e_mu) ) [ G_g(x+e_mu) - G_{g_0}(x+e_mu) ]

is at most 8 q t' + (2/q)·14 q^2 t' = 36 q t' in absolute value. As |u/|u| - v/|v|| <= 2|u-v|/(|u|+|v|), |G(x)U(x,mu) - G(x+e_mu)| <= 36 q t'/0.99 <= 40 q t', and |X| <= 60 q t'. QED

**Lemma 4.2 (an explicit half unit of charge; PROVED).** Let eps_p = -1 for the plaquettes (x;1,2) with x_1 = q/2, x_2 = q, and 1 for all others. There is a twisted periodic field W_c on Z^2 x Z^2 with W_c(x,mu) = 1 unless 0 <= x_1 <= q, 0 <= x_2 <= q, and r(eps_p (W_c)_p) <= C_h/q^2 for all p, C_h = 200.
*Proof.* Let v(y) = ( cos(pi y_4/q), cos(pi y_3/q), sin(pi y_3/q) sin(pi y_4/q) ), y = (x_3,x_4). |v|^2 = 1 + cos^2(pi y_3/q) cos^2(pi y_4/q) is in [1,2], and v(y+qe_3) = diag(1,-1,-1)v(y), v(y+qe_4) = diag(-1,1,-1)v(y). These are Ad(i sigma_1), Ad(i sigma_2); so u = v/|v| is a twisted periodic map into the unit sphere. Put

    g(x) = exp( i pi (x_1/q) u(y)·sigma ) for 0 <= x_1 <= q ,    g = 1 for x_1 <= 0 ,    g = -1 for x_1 >= q .

g is continuous in x_1 and twisted periodic. Let g(x)^{-1}g(x+e_mu) = e^{iY(x,mu)·sigma} for mu = 1, 3, 4. As |dv/dy_i| <= pi/q and |v| >= 1, |Y| <= pi/q. Define

    W_c(x,mu) = exp( i (x_2/q) Y(x,mu)·sigma )  for mu = 1, 3, 4 and 0 <= x_2 <= q,  and 1 for other x_2;
    W_c(x,2) = 1 for x_2 != q ;   for x_2 = q :  W_c(x,2) = g(x)^{-1} if x_1 <= q/2 ,  - g(x)^{-1} if x_1 > q/2 .

For x_1 < 0, for x_1 >= q, for x_2 < 0 and for x_2 > q all links are 1 (for x_1 >= q because g = -1 there and -g^{-1} = 1). *Plaquettes in the directions 1, 3, 4* at the height x_2 = h q: f(h) = product of four factors exp(± i h Y_i) with f(0) = f(1) = 1, because at h = 1 the field is a pure gauge. So f(h) = 1 + i h D + R with |R| <= kap := (1/2)(4 pi/q)^2 e^{4 pi/q}, and f(1) = 1 gives |D| <= kap. So r <= 2 kap <= 195/q^2 for q >= 60.
*Plaquettes with the direction 2:* for 0 <= x_2 < q the value is exp(-iY/q) up to conjugation, r <= pi/q^2. For x_2 = q it is W_c(x,mu)·(± g(x+e_mu)^{-1})·(± g(x)) = ± 1 with W_c(x,mu) = g(x)^{-1}g(x+e_mu), and the sign is -1 exactly for mu = 1, x_1 = q/2. For all other x_2 it is 1. QED

(NUMERICAL, `scripts/geom.c`: q^2 max r = 5.02, 4.98, 4.96, 4.95 for q = 8, 12, 16, 20; the action sum_p r^2/2 is 13.5, while the least possible action of charge 1/2 is pi^2 = 9.87.)

**Lemma 4.3 (surgery; PROVED).** Let r(eta_pV_p) <= t' on B^+ with q^2 t' <= 1/4000, and let t_* >= max(600 t', 800/q^2). Let B = {q,...,4q+1}^2 x (Z/q)^2. There is a field V'' on the links of B^+ with V'' = V on every link that is not a link of B, and r(eta''_pV''_p) <= t_*/4 for all plaquettes of B^+. Here eta'' = eta·eps, eps = -1 on the plaquettes (x;1,2) with x_1 = 5q/2, x_2 = 3q, and 1 on all others.
If W' is a field with W' = V'' outside of B and |W'_l - V''_l| <= t_*/16 on the links of B, then r(eta''_pW'_p) <= t_*/2 for all plaquettes that contain a link of B.
If B^+ is a block in a torus T, eta of class {34} on T, then eta'' is of class {12,34}.
*Proof.* Take G and X from Lemma 4.1 and W_c from Lemma 4.2, shifted by 2q in the directions 1 and 2. Let d(x) be the maximum norm distance of (x_1,x_2) from [2q,3q+1]^2 and theta(x) = min(1, max(0, (d(x)-1)/(q-3))). Put W''(x,mu) = exp(i theta(x) X(x,mu)·sigma) if theta(x) > 0, and W''(x,mu) = W_c(x,mu) if theta(x) = 0. It is twisted periodic. V'' is the field that belongs to it by the bijection above, with the same G. If theta(x) = 1, then W''(x,mu) = W(x,mu). theta(x) < 1 only for d(x) <= q-3, so only links of B are changed.
A plaquette has the base points x, x+e_mu, x+e_nu of its four links. If theta = 0 at all of them, it is a plaquette of W_c, and r(eps_pW''_p) <= 200/q^2 <= t_*/4. Otherwise one base point has d >= 2, so all have d >= 1; there W_c = 1 and eps_p = 1, and

    W''_p = exp(i th_1X_1) exp(i th_2X_2) exp(-i th_3X_3) exp(-i th_4X_4) ,   |X_i| <= xi := 60 q t' ,   th_4 = th_1 ,   |th_i - th_1| <= 1/(q-3) .

For th = 1 this is within t' of 1. So |X_1+X_2-X_3-X_4| <= t' + 8.9 xi^2, and in general |W''_p - 1| <= t' + 17.8 xi^2 + 2 xi/(q-3) <= t' (1 + 17.8·0.9 + 127) <= 150 t' <= t_*/4, because xi^2 = 3600 q^2 t'^2 <= 0.9 t'.
The second claim follows from r(uv) <= r(u)+r(v): four links, each changed by at most t_*/16. eps is closed (it does not depend on x_3, x_4), its product over each (1,2) torus of T is -1 and over the other coordinate tori 1. QED

*Why half a unit.* V'' interpolates between the flat fields of the two twist classes; its topological charge is ±1/2, that is flux in (1,2) times flux in (3,4) (van Baal). This is not used.

*Remark (two constants are necessary; ARGUED, not used).* If q^2 r(eta_pV_p) <= 1/4000 everywhere, the twist cannot change: the gauges G of Lemma 4.1 for two overlapping blocks differ by an almost constant function that commutes with i sigma_1 and i sigma_2 up to small errors, so by ±1, and signs on the overlaps give no twist in the plane (1,2). So a field that changes the twist needs q^2 max r >= const, and the threshold for the old field (t') and for the new one (t_*) must differ by a fixed factor. This is why "no flag" alone (one threshold) does not start the surgery.

---

## 5. Large plaquettes at level m are rare: a chessboard estimate across twist classes

### 5.1 The working level

q_j = s/a_j is a multiple of 4. Let m be the smallest level j with q_j^2 t_j >= 800.

**Lemma 5.1 (PROVED relative to Q4, (II')).** For betabar >= betabar_0: m exists, m >= 1, L_0^{m+1} <= betabar (so the levels 0,...,m+1 belong to the first plateau), bh_m <= 2 betabar, and 800 <= q_m^2 t_m <= 1600 L_0^2.
*Proof.* Put F(j) = q_j^2 t_j. F(0) = s^2 betabar^{-1/2} varpi_0 -> 0 for betabar -> infinity. Let j_1 be the largest j with L_0^{j+1} <= betabar. Then q_{j_1} = s L_0^{j_1} >= s betabar/L_0^2, bh_{j_1} <= betabar + b lam <= 2 betabar, so F(j_1) >= s^2 betabar^2 L_0^{-4} (2 betabar)^{-1/2} >= 800. So 1 <= m <= j_1. F(m) = L_0^2 (t_m/t_{m-1}) F(m-1) <= 2 L_0^2 · 800 by Q4. QED

m does not depend on N. Put j = min(m,N) for the rest of sections 5 and 6 (the *working level*), q = q_j, n = n_j, and

    t_* = t_m  if N >= m ;     t_* = 800/q_N^2  if N < m ;     t' = eps t_* ,   eps = 1/(6.4·10^6 L_0^2) .        (5.1)

In both cases t_* >= t_j (for N < m because F(N) < 800), and

    800 <= q^2 t_* <= 1600 L_0^2 ,     q^2 t' <= 1/4000 ,     600 t' <= t_* .        (5.2)

If N < m, rho_j^tau is the Wilson density itself; (a) of Lemma 3.2 holds with t_* in the place of t_j. For a plaquette p of level j let

    A_p = { r(eta_pV^{(j)}_p) > t' } .

### 5.2 The conditional probability given the fine field

fL := a_j/a_N is an odd integer; the sites of level j are the fine sites with coordinates in fL·Z, and each is the centre of a block of fL^4 fine sites. A *cell* is a box of b^4 blocks. Its boundary planes x_i = (integer + 1/2) fL go through the midpoints of fine links. b is this constant: for N < m, b = 2; for N >= m, b = L_0^{j_0} with the smallest j_0 such that b >= 2 R_c + 6. Here R_c a_j is the radius of the dependence region of one link of level j: by Q2, Q6 and a_{i+1} <= a_i/3 it is at most sum_{i >= j} C (J_0+i-j+2) a_i = R_c a_j. So b is a constant of the first plateau. For large betabar j_0 <= m, and q/b is an even integer.

For a plaquette p of level j in the centre of a cell c let phi_p^tau = P_tau( A_p | V^{(N)} ), the composition of the block kernels of the levels N,...,j+1 applied to the indicator of A_p. If N = j, phi_p is the indicator itself.

**Lemma 5.2.** (a) phi_p^tau is a gauge invariant function, with values in [0,1], of the fine links inside the cell c (for tau != ∅: of the lift of the field to the cell, any lift). As a function on SU(2)^{links of c} it depends on T and tau only through the couplings beta_i^tau, i = j+1,...,N.
(b) For translations by multiples of fL and for the reflections theta in the planes x_i = (integer + 1/2) fL: phi_p^tau(theta U) = phi_{theta p}^tau(U).
(c) If the plaquettes p_c lie in the centres of different cells, P_tau( all A_{p_c} | V^{(N)} ) = prod_c phi_{p_c}^tau.
(d) phi_p^tau <= e·phi_p^{tau'} pointwise, for tau, tau' in {∅, {34}, {12,34}} and betabar >= betabar_0.
*Status.* (a)-(c): CITED for the untwisted torus (Q1-Q3; CYM p.340 uses them for the same purpose, in cells of the same kind). For twisted fields: by Lemmas 3.2-3.4 of ftp_final.md the kernels are the printed rules applied to a lift, two lifts to a cell differ by a gauge transformation, and a cell is embedded (b a_j < s/4). (d): PROVED.
*Proof of (b), the point to check.* A reflection in x_i = (k+1/2) fL maps fL·Z^4 into itself, and also the sites of all levels between j and N, because a_j is an odd multiple of each a_i, i > j. So it is, at each step, a signed permutation about a root combined with a coarse translation, and Q1 applies step by step. r(eta_pV_p) does not depend on the orientation of p.
*Proof of (d).* Given the fine field and the tags, the block links of the levels N-1,...,j are successively independent with the densities k(V_bQ_b^{-1}), k(u) = e^{-beta kappa r(u)^2/2}/Z_{beta kappa}, beta = beta_{i+1}^tau for the links of level i; the law of the tags given the fields does not contain the coupling (p.37 l.2060-2094). Links outside of the dependence region integrate to 1. As 0 <= r^2/2 <= 2, log k changes by at most 4 kappa |beta-beta'| when the coupling changes. The region has at most C (a_j/a_i)^4 links of level i. So by (3.1)

    |log( phi^tau/phi^{tau'} )| <= sum_{i=j}^{N-1} C (a_j/a_i)^4 C_3 e_{i+1} <= 1

for large betabar, by the summation in the proof of Lemma 3.1. QED

### 5.3 The chessboard estimate

T has M_1 = M_2 = 2^{k+2} q/b layers of cells in the directions 1, 2 and M_3 = M_4 = q/b layers in the directions 3, 4; all M_i are even. N_12 = M_1M_2, M = M_1M_2M_3M_4 = n/b^4 = number of cells. Fix p, and place the grid of cells so that p is in the centre of the cell c_0. For every cell c let p_c be the image of p under the successive reflections in the boundary planes that lead from c_0 to c.

**Proposition 5.3 (PROVED relative to Lemma 5.2).**

    P_0(A_p) <= e · ( Z_∅/Z_{34} )^{1/N_12} · P_∅( all A_{p_c} )^{1/M} .        (5.3)

Z_∅, Z_{34} are the partition functions of T with the same bare coupling beta_N.
*Proof.* *Operators.* Let i be a direction. Let H be the L^2 space over the links of a slice x_i = const, w(U) = exp(-(beta_N/2) sum_{p in the slice} r(eta_pU_p)^2), and

    (KK Psi)(U) = int dU' prod_x dg_x exp( - (beta_N/2) sum_{links (x,k) of the slice} r( U_{x,k}^{-1} g_x U'_{x,k} g_{x+e_k}^{-1} )^2 ) Psi(U') .

KK is the product of a convolution operator, whose eigenvalues are >= 0 because all character coefficients of e^{(beta/2) tr u} are >= 0, and of the projection to the gauge invariant functions; the two commute. So KK >= 0, and KK^{1/2} is of trace class (the coefficients decrease faster than exponentially).
Let phi, 0 <= phi <= 1, be a function of the fine links that have both ends in one layer of h = b fL slices. Put T_phi = KK^{1/2} N_phi KK^{1/2}, where the kernel of N_phi is the integral over the inner slices and over the i-links inside the layer of phi times all weights inside the layer. If the cochain is 1 on all plaquettes with an i-link and does not depend on x_i, then

    Z_tau E_tau[ phi^{(0)} phi^{(1)} ... phi^{(M_i-1)} ] = Tr( T_{phi^{(0)}} T_{phi^{(1)}} ... T_{phi^{(M_i-1)}} ) ,        (5.4)

phi^{(k)} a function in the layer k, shifted to the first layer. The kernels are real and the weights are symmetric, so the reflection of a layer in its middle plane turns T_phi into its adjoint. T_1 is self-adjoint. For Schatten norms |Tr(C A_1...A_M)| <= ||C|| ||A_1||_M ... ||A_M||_M, and ||A||_M^M = Tr (AA^*)^{M/2} for even M.
*(1) No twist in the planes (i,·).* From (5.4), ||T_1||_{M_i}^{M_i} = Z_tau and ||T_phi||_{M_i}^{M_i} = Z_tau E_tau[prod_k phi_k], phi_k the image of phi in the layer k under successive reflections:

    E_tau[phi] <= E_tau[ prod_k phi_k ]^{1/M_i} .        (5.5)

This holds for tau = {34} and i = 1, 2, and for tau = ∅ and all i.
*(2) From {34} to ∅ in the direction 3.* By Lemma 3.1 of ftp_final.md the cochain may be moved: let it be -1 on the plaquettes (x;3,4) whose 3-link crosses the plane between the last and the first layer and whose 4-link crosses a fixed plane. Then the slices and the layers carry no twist, and the sign sits in one factor KK: there U_l is replaced by -U_l for the 4-links l that cross the fixed plane. This is KK^{1/2} C KK^{1/2}, C the unitary operator (C Psi)(U) = Psi(U with these links reversed in sign), which commutes with KK. So Z_{34}E_{34}[phi] = Tr( C T_phi T_1^{M_3-1} ) with the operators of the class ∅, and by Hölder

    Z_{34} E_{34}[phi] <= Z_∅ E_∅[ prod_k phi_k ]^{1/M_3} .        (5.6)

Reflection positivity does fail in this direction for the class {34}; (5.6) goes around it.
*(3) Combination.* Start with phi = phi_p^{34}, a function of the links in the cell c_0. (5.5) with i = 1 and then with i = 2 (the product over the first images is a function in one layer of the direction 2), then (5.6), then (5.5) with tau = ∅, i = 4, give

    P_0(A_p) = E_0[phi_p^{34}] <= E_0[ prod_{k_1,k_2} ]^{1/N_12} <= { (Z_∅/Z_{34}) E_∅[ prod_{k_1,k_2,k_3} ]^{1/M_3} }^{1/N_12} <= (Z_∅/Z_{34})^{1/N_12} E_∅[ prod_c phi_c ]^{1/M} .

By Lemma 5.2 (b) phi_c = phi_{p_c}^{34}, by (d) it is <= e phi_{p_c}^∅, and by (c) E_∅[prod_c phi_{p_c}^∅] = P_∅(all A_{p_c}). QED

### 5.4 Rare flags

**Proposition 5.4 (PROVED relative to (I), (II'), (III')).** There is betabar_0 such that for all betabar >= betabar_0, all N >= 0, all l = 2^k·4s with 2^k <= betabar^2 and all plaquettes p of the working level j = min(m,N)

    P_0(A_p) <= exp( - (c_a/4) eps^2 varpi_j^2 ) ,     and     P_0( r(eta_pV^{(j)}_p) <= t' for ALL p ) >= 1/2 .        (5.7)

*Proof.* *(1) All copies are bad: an integral at level j in the class ∅.* On the event {all A_{p_c}} there are M different plaquettes with r > t' = eps t_*. By Lemma 3.2 (a) and beta_j >= bh_j/2, t_* >= t_j,

    Z_∅ P_∅(all A_{p_c}) = int rho_j^∅ 1{all A_{p_c}} <= exp( v n + 2n - c_a (bh_j/2) eps^2 t_j^2 M ) = exp( v n + 2n - (c_a/2) eps^2 varpi_j^2 M ) ,   v = v_j^∅ .

For a lower bound of Z_∅ integrate only over the fields V_l = e^{iX_l·sigma}, |X_l| <= bh_j^{-1/2}. They satisfy the hypothesis of Lemma 3.2 (c), and rho_j^∅ >= 0 elsewhere. Their Haar measure is at least (c bh_j^{-3/2})^{4n}. So Z_∅ >= exp( v n - C n - 6 n log bh_j ). The scalar v cancels, and as M = n/b^4

    P_∅(all A_{p_c})^{1/M} <= exp( - (c_a/2) eps^2 varpi_j^2 + b^4 (C + 6 log bh_j) ) .        (5.8)

*(2) The ratio Z_∅/Z_{34}, at level 0.* Here n_0 = l^2 s^2. By Lemma 3.2 (a) Z_∅ <= exp(v_0^∅ n_0 + 2 n_0). In the class {34} take the fields V_l = e^{iX_l·sigma}V^0_l, |X_l| <= betabar^{-1/2}, V^0 the flat field of ftp_final.md 5.2 (e_1 = e_2 = 1): Z_{34} >= exp( v_0^{34} n_0 - C n_0 - 6 n_0 lam ). By Lemma 3.1 |v_0^∅ - v_0^{34}| <= 1. So Z_∅/Z_{34} <= exp(7 n_0 lam). As N_12 = (l/(b a_j))^2,

    ( Z_∅/Z_{34} )^{1/N_12} <= exp( 7 lam s^2 b^2 a_j^2 ) <= exp( 7 b^2 s^2 lam ) .        (5.9)

(The volume l^2 has disappeared.)
*(3) Together.* By (5.3), P_0(A_p) <= exp( 1 + 7 b^2 s^2 lam + b^4 (C + 6 log bh_j) - (c_a/2) eps^2 varpi_j^2 ). Here s^2 lam = O(lam^9), log bh_j <= lam + 1, b, eps, c_a are constants of the first plateau, and varpi_j^2 >= varpi_0^2 = exp(2 (log lam)^2) is larger than every power of lam. This gives the first claim for betabar >= betabar_0. The number of plaquettes is 6 n = 6 l^2 s^2/a_j^4 <= betabar^{C}, because 1/a_j <= betabar, and exp(-(c_a/4) eps^2 exp(2 (log lam)^2)) is smaller than every power of betabar = e^{lam}. QED

*Remarks.* (1) This is a standard argument: chessboard estimate, energy against entropy. New is only the step (5.6) and the level at which the entropy is counted. A plaquette of level m is an average over many fine links. If one estimated the replicated event on the fine lattice, the crude lower bound of Z would lose a factor beta_N^{-C} for every *fine* site. The renormalization group puts the free energy of all fluctuations between the levels N and m into the scalar v_m, and this cancels in (5.8); what remains is the entropy log bh_m per site of level m, and this is smaller than the energy eps^2 varpi_m^2 of one bad plaquette.
(2) The gap (Theorem 1) is not used in this section.
(3) CYM's partition bounds at a fixed level (p.197 l.12067-12088) are the estimates of (1) and (2) with an unspecified constant C_m; I need the dependence on bh_j, therefore Lemma 3.2.

---

## 6. The surgery: rho(l) >= exp(-C_f betabar)

**Proposition 6.1 (PROVED relative to (I), (II'), (III')).** There are a constant C_f of the first plateau and betabar_0 such that for all betabar >= betabar_0, all N >= 0 and all l = 2^k·4S (in fine lattice units) with 8 <= 2^k <= betabar^2: rho(l) = Z_1(l,l)/Z_0(l,l) >= exp(-C_f betabar).

*Proof.* Work at the level j = min(m,N) on T, with t_*, t', q of (5.1), (5.2). Let eta be the cochain of section 4 (class {34}), and place a block B^+ of side 5q anywhere; this is possible, since the long sides are >= 32 q. Let eta'' be the cochain of Lemma 4.3, of class {12,34}; Z_1 = int rho_j^{(1)}, where rho_j^{(1)} is the density of the class {12,34} for the cochain eta'' (ftp_final.md, Lemma 3.1 (a)), and rho_j^{(0)} is the density of the class {34}. Let

    GG = { V : r(eta_pV_p) <= t' for all plaquettes p of T } .

By (5.7), int_{GG} rho_j^{(0)} dV >= Z_0/2.

*(1) Fields.* For V in GG let V'' be the field of Lemma 4.3 (t_* >= 600 t' and t_* >= 800/q^2 hold by (5.2)), equal to V outside of the links of B. Let N(V'') be the set of the fields W' with W' = V outside of B and |W'_l - V''_l| <= t_*/16 on the links of B. For W' in N(V''): r(eta''_pW'_p) <= t_*/2 for the plaquettes that contain a link of B, and r(eta''_pW'_p) = r(eta_pV_p) <= t' for the others. So for N >= m neither V nor W' has a flag at level m.

*(2) Claim:* there is a number f <= C betabar, which does not depend on V, W', N, l, such that

    rho_j^{(1)}(W') >= e^{-f} rho_j^{(0)}(V)    for all V in GG, W' in N(V'') .        (6.1)

*(3) The claim implies the proposition.* Write V = (V_ext, V_in), V_in = the links of B. Let vol be the Haar measure of the product over the links of B of balls with the chord radius t_*/16. For every V = (V_ext,V_in) in GG (V_ext outside of a null set), by rho_j^{(1)} >= 0 almost everywhere and (6.1),

    int dW_in rho_j^{(1)}(V_ext,W_in) >= int_{N(V'')} dW_in rho_j^{(1)}(V_ext,W_in) >= vol · e^{-f} rho_j^{(0)}(V_ext,V_in) .

The left side does not depend on V_in. So one can multiply by 1_GG and integrate over V_in (a probability measure), and then over V_ext: Z_1 >= vol · e^{-f} int_{GG} rho_j^{(0)} dV >= (1/2) vol e^{-f} Z_0. (No measurable choice of V'' is needed: the outer terms are measurable functions, and the inequality between them holds for every V in GG.)
A ball of chord radius u <= 1 in SU(2) has the Haar measure >= u^3/10. B has at most 10 q^4 sites and 40 q^4 links. By (5.2) q^4 <= C t_*^{-2} <= C t_j^{-2} = C bh_j varpi_j^{-2}, so

    log(1/vol) <= 40 q^4 ( 3 log(16/t_*) + 3 ) <= C bh_j varpi_j^{-2} log bh_j <= betabar .        (6.2)

So rho(l) >= exp(-f - betabar - 1).

*(4) Proof of the claim for N < m.* rho_N is the Wilson density. The plaquettes that contain no link of B have the same value of r in V and W'; there are at most 60 q^4 + C q^3 others, each with r <= t_*/2. So f <= beta_N C q^4 t_*^2 = C·800^2 beta_N <= C betabar.

*(5) Proof of the claim for N >= m.* By Lemma 3.2 (b) both densities are explicit: with the lifts U of V (for eta) and U' of W' (for eta''),

    log rho^{(0)}(V) - log rho^{(1)}(W') = (v^{(0)}-v^{(1)}) n + [ beta^{(1)} A_base(U') - beta^{(0)} A_base(U) ] + sum_i [ I_i^{(1)}(U') - I_i^{(0)}(U) ] ,        (6.3)

all at level m. The terms are bounded one after the other. All constants C belong to the first plateau (Lemma 5.1).
- *Scalars.* |v^{(0)}-v^{(1)}| n <= 1 by Lemma 3.1.
- *Couplings.* |beta^{(1)}-beta^{(0)}| (A_base(U) + sum of the terms |C_3r_3|, |C_4r_4|) <= 8 C_3 e_m C n t_m^2 <= 1.
- *Base action.* For a plaquette p outside of B, U'_p = eta''_pW'_p = eta_pV_p = U_p; and the adjoint transports along paths outside of B are the same for U and U', because there the two lifts differ by a factor ±1 on each link, and Ad(±1) = 1. So (ell_{U'}k(U'))_p - (ell_Uk(U))_p is a sum over paths that touch B, at most C t_m e^{-c dist(p,B)} by the row bounds of ell (exponential weights, p.40 l.2226-2247). As both rows are <= C t_m, |A_base(U') - A_base(U)| <= C t_m^2 |B|, |B| <= 10 q^4 the number of sites of B. By (5.2) beta_m t_m^2 |B| <= C beta_m (q^2 t_m)^2 <= C bh_m.
- *Prescribed terms* beta C_3r_3, beta C_4r_4, C_2r_2. A term whose plaquettes and paths avoid B has the same value for U and U' (same reason; the arrays do not depend on the class: M3 of ftp_final.md). The others sum up to at most C |B| (bh_m t_m^3 + bh_m t_m^4 + Ups_m t_m^2), by the coefficient bounds with exponential weights (p.42 l.2364-2375). As |B| <= C t_m^{-2}, this is <= C bh_m^{1/2} varpi_m^2.
- *Regular terms E_i.* (i) Labels that touch B: sum <= C |B| (1+r_m)^4 delta_m <= 1, for both classes (a label that touches B and has its anchor at the distance D from B has a cover number >= c D/(1+r_m)). (ii) Labels that are not short: sum <= n delta_m e^{-a_* ell_m} <= 1 for each class, ell_m >= s/(120 a_m r_m). (iii) Short labels that do not touch B. The support X_i lies in a box Q_i of side < q/20 which is not contained in B. So Q_i has a distance > q/2 from the plaquettes where eta'' differs from eta: they stand at x_1 = 5q/2, x_2 = 3q, at a distance > q from the complement of B = {q <= x_1, x_2 <= 4q+1}. Therefore the lifts on Q_i can be chosen with the same signs, U' = U on the links of X_i, and the difference is |E_i^{(1)}(U) - E_i^{(0)}(U)|, a difference of two functions on the same space (Lemma 3.4 of ftp_final.md). By (3.1) the sum over these labels is <= n · 8 C_3 e_m delta_m <= 1.

Together f <= C bh_m + C bh_m^{1/2} varpi_m^2 + 8 <= C betabar, because bh_m <= 2 betabar. QED

*Where l and N enter.* Nowhere in f and vol: outside of B the two densities agree up to terms which are n times a number smaller than every power of betabar. So l may be any power of betabar (the proof allows even l <= e^{c lam^2}).

*The size.* The explicit field of Lemma 4.2 has the action 13.5, so I expect that C_f can be taken near 13.5, or near pi^2 with the optimal field, plus o(1). The proof above does not give this: it changes the whole block B and pays the maximal action there. (GUESS, not used.)

---

## 7. Proof of (b0), (b1) and of the first half of (b2)

(b0) is Proposition 6.1.

Let 2^{k_*} in [C_f betabar + 3, 2 C_f betabar + 6) be a power of two, l = 2^{k_*}·4S, l_* = l a_N = 4 s 2^{k_*}. For large betabar 8 <= 2^{k_*} <= betabar^2. By (2.1) and (b0), y_{k_*} <= (1/4.41) e^{-3.15} e^{-C_f betabar} <= 0.01 rho(l) <= rho(l)/52. So Proposition 2.1 applies with k = k_*: for all integers L >= l

    lam_1^-(L) <= e^{-sig L} lam_1^+(L) ,     sig = 1.9 rho(l)/l^2 .        (7.1)

In physical units sig/a_N^2 = 1.9 rho(l)/l_*^2 >= 1.9 e^{-C_f betabar} / (16 s^2 (2C_f betabar+6)^2) >= e^{-(C_f+1) betabar} = sigma_* (a_0 = 1) for betabar >= betabar_0. This is the first half of (b2).

*(b1).* Let L_2 a_N >= L_* = 1/sigma_*. Then L_2 >= l and L_2 >= 8S, and by (7.1) lam_1^-(L_2)/lam_1^+(L_2) <= exp(-sigma_* a_N^2 L_2) <= e^{-a_N}. By Theorem 1 all other eigenvalues in the two sectors are at most e^{-1/(4S)} lam_1^±(L_2), and 1/(4S) = a_N/(4s) <= a_N. So lam_1^+(L_2) is a simple eigenvalue of T(L_2), it lies in the sector C_2 = +1, and all others are at most e^{-1/(4S)} times it. For the sharp form use part (c) of Theorem 1 (gap >= (1-delta) pi/S in each sector for L_2 >= 2k_0(delta)S) and e^{-a_N} <= e^{-pi a_N/s}. QED

---

## 8. The area law on each lattice

**Proposition 8.1 (PROVED relative to (7.1) and the caps of section 2).** Let R_1, R_2 >= 1 be integers and C a rectangle R_1 x R_2 in a plane (1,2). For every L_2 >= l let om_{L_2} be the state of the infinite cylinder (L_1 = infinity). Then limsup_{L_2 -> infinity} |om_{L_2}( (1/2) tr U_C )| <= e^{-sig R_1R_2}.

*Proof.* Lattice units, time = direction 1, R = R_2.
*(1) Static sources.* Let T = w^{1/2} KK w^{1/2} be the transfer operator on the slice with the side L_2 (section 5.3), Om >= 0 its normalized ground state, lam = lam_1^+(L_2). Choose two sites 0 and R e_2 of the slice. On the functions Psi_{ab}(U) with values in C^2 ⊗ C^2 let T_R = w^{1/2} K P_R w^{1/2}, K >= 0 the convolution operator and P_R the projection to the functions that transform under slice gauge transformations g like (g(0) M g(Re_2)^{-1})_{ab}. K and P_R commute, so T_R >= 0. Put (S_ROm)_{ab}(U) = 2^{-1/2} (U_{0 -> R})_{ab} Om(U), U_{0->R} the transport along the straight line. ||S_ROm|| = ||Om|| = 1, because sum_{ab} |U_{ab}|^2 = 2, and S_ROm is in the range of P_R. Writing out the kernels,

    om_{L_2}( (1/2) tr U_C ) = < S_ROm , T_R^{R_1} S_ROm > / lam^{R_1} ,     so    |om_{L_2}( (1/2) tr U_C )| <= ( ||T_R||/lam )^{R_1} .        (8.1)

*(2) Its trace.* For an integer t the trace of T_R^t is the partition function on the torus (t,L_2,S,S), class {34}, with two closed lines in the direction 1 at the distance R:

    ||T_R||^t <= Tr T_R^t = 4 Z_0(t,L_2) E_0[p_0 p_R] ,     p_x = (1/2) tr of the closed line at x_2 = x .        (8.2)

Now take the direction 2 as time. The transfer operator on the slice of length t is the same function T(t); p is multiplication by a function on the slice, |p| <= 1, and it is odd under the centre transformation C_1. With T_± the restrictions of T(t) to the sectors C_1 = ±1

    Z_0(t,L_2) E_0[p_0p_R] = Tr( T_+^{L_2-R} p T_-^R p ) + Tr( T_-^{L_2-R} p T_+^R p ) <= lam_1^-(t)^R Z^+(L_2-R,t) + lam_1^-(t)^{L_2-R} Z^+(R,t) ,

because Tr(A p B p) <= ||A|| Tr(p B p) <= ||A|| Tr B for A, B >= 0.
*(3) t = L_2 = L -> infinity, R fixed.* Let L >= max(l, 16 n, 4R), n = 4S. For a_j <= 3L/4 < 2a_j one has L <= 3 a_j, so Y^+(L-R;L) <= Y^+(a_j;L) <= 1 and Z^+(L-R,L) <= 2 lam_1^+(L)^{L-R}. Further Z^+(R,L) <= Z_0 <= 1, and lam_1^+(L) >= e^{-C' L} with C' = C'(beta_N,S), the expectation of T(L) in the constant function. So with (7.1)

    ||T_R||^L <= 4 lam_1^+(L)^L [ 2 e^{-sig R L} + e^{-sig L(L-R)} e^{C' R L} ] <= 12 lam_1^+(L)^L e^{-sig R L}

for L large. lam_1^+(L) is the number lam of (8.1) for L_2 = L. So ||T_R||/lam <= 12^{1/L} e^{-sig R}, and (8.1) gives |om_L( (1/2) tr U_C )| <= 12^{R_1/L} e^{-sig R_1 R}. Let L -> infinity. QED

With Lemma 9.1 below the limsup is the infinite volume state om_N. In physical units: |omega_N( (1/2) tr U_C )| <= exp(-sigma_* · area). This is the second half of (b2).

*Comment.* The loop of the fine field also has a perimeter factor that tends to 0 for N -> infinity. So for the limit N -> infinity the bound for the Wilson loop is empty, and one has to state the area law for quantities in which the self-energy drops out or for block fields. This is done in (b3)(ii).
*Static potential.* For t >= l put G_t(R) = <p Om_t, (T(t)/lam_1^+(t))^R p Om_t>, the correlation of two Polyakov loops for L_2 = infinity, Om_t the ground state of T(t). p Om_t is in the sector C_1 = -1, so G_t(R) = int e^{-RE} dmu_t(E) with mu_t supported in E >= sig t. So G_t(R) <= e^{-sig t (R-R_0)} G_t(R_0) for R >= R_0 >= 0, and the static potential V_t(R) = -t^{-1} log G_t(R) satisfies

    V_t(R) - V_t(R_0) >= sig (R - R_0)     for all R >= R_0 >= 0 and t >= l .        (8.3)

G_t(R) > 0, because T(t) is injective on the gauge invariant functions (all character coefficients are positive and w > 0).

---

## 9. Infinite volume, and the limit N -> infinity

n = 4S, l and sig as in section 7. For the integers t, L let Ytot(t;L) = sum of (mu/lam_1^+(L))^t over all eigenvalues mu of T(L), in both sectors, except lam_1^+(L) itself.

**Lemma 9.1 (PROVED).** Let A, |A| <= 1, be a measurable gauge invariant function of the links with |x_1|, |x_2| <= h' (lattice units), and let E_{L_1,L_2} be the expectation E_0 on the box L_1 x L_2 x S x S. For L_2 = L >= l let om_L be the state for L_1 = infinity. Then for L -> infinity E_{L,L}[A] and om_L(A) converge to one number om_N(A), and the same number is obtained with the directions 1 and 2 exchanged.
*Proof.* Let T_A be the operator with the kernel of T^{2h'} into which A is inserted, so that E_{L_1,L}[A] = Tr(T^{L_1-2h'}T_A)/Tr T^{L_1}. Its kernel is dominated by the one of T^{2h'} >= 0, so ||T_A|| <= lam^{2h'}, lam = lam_1^+(L). Split T^{L_1-2h'} into its part on the ground state and the rest:

    | E_{L_1,L}[A] - om_L(A) | <= 2 Ytot(L_1-2h';L) ,     om_L(A) = < Om, T_A Om >/lam^{2h'} .        (9.1)

For t >= 3L/4, t >= 8n, L >= l: with a_j <= t < 2a_j, L <= 3a_j, so by section 2 and (7.1)

    Ytot(t;L) <= Y^+(t;L) + (lam_1^-/lam_1^+)^t (1+Y^-(t;L)) <= e^{-t/(2n)} + 2 e^{-sig t L} .        (9.2)

Let L <= L' <= 5L/4, L large. Go from E_{L,L} to E_{L',L} (time = direction 1, side L) and from there to E_{L',L'} (time = direction 2, side L_1 = L'); all times are >= L - 2h' >= (3/4)L'. So |E_{L,L}[A] - E_{L',L'}[A]| <= 8 (e^{-L/(3n)} + 2 e^{-sig L^2/2}), which is summable along L, 5L/4, (5/4)^2 L, .... So the limit exists. By (9.1) with L_1 = L it is also the limit of om_L(A), and by the symmetry of the box the one of the states with the directions exchanged. QED

*Proof of (b3)(i).* Let L a_N >= L_*, h' = the integer part of h/a_N and x' = x/a_N >= 2h'. In the state om_L

    om_L(A tau_{x'}B) - om_L(A) om_L(B) = < Om, T_A ( T^{x'-2h'} - lam^{x'-2h'} |Om><Om| ) T_B Om >/lam^{x'+2h'} ,

at most e^{-(x'-2h')/(4S)} by (b1). Let L -> infinity with Lemma 9.1. The shifts in the direction 2 are treated with the directions exchanged. In physical units (x'-2h')/(4S) >= (x-2h)/(4s).

*Proof of (b3)(ii).* Take the direction 2 as time. The slice is the circle of the length t' = t/a_N >= l in the direction 1; the transfer operator is T(t') and om_{N,t} is its ground state. If B changes its sign under C_1, then C_1T_BC_1 = -T_B and T_BOm is in the sector C_1 = -1. So |om_{N,t}(A tau_{x'}B)| <= (lam_1^-/lam_1^+)(t')^{x'-2h'} <= e^{-sig t'(x'-2h')} <= e^{-sigma_* t (x-2h)}, by (7.1) and sig >= sigma_* a_N^2. The statement on the fine loops is the one before (8.3).

*Limit points.* The left sides are bounded by 1 in absolute value. So for a countable family of observables and shifts a diagonal sequence of N gives convergence of all numbers omega_N(A_N), omega_N(A_N tau_xB_N), omega_{N,t}(A_N tau_xB_N), and the inequalities pass to the limits. For a shift x that is not in a_NZ take the next multiple of a_N; this is why 2a_N was left in (i) and in the first statement of (ii). QED

*Spectral form.* Let A be an observable in 0 <= x_1 <= h/a_N and theta the reflection x_1 -> -x_1. For x >= 0, omega_N(theta A tau_xA) = |<Om,Psi_N>|^2 + int e^{-xE} dmu_N(E), where mu_N has the total mass <= 1 and is supported in E >= 1/(4 s a_0); Psi_N = T_AOm normalized. By Helly's theorem every limit of such functions has the form const + int e^{-xE} dmu(E) for x > 0, with mu supported in [1/(4 s a_0), infinity). So in every limit the Hamiltonian that is reconstructed from a reflection positive family of limits of such observables has no spectrum in (0, 1/(4 s a_0)).

*Block fields.* Let j be a fixed level, N >= j, and let F be a measurable gauge invariant function, |F| <= 1, of the block links V^{(j)} in a fixed bounded region (for the kernels take the couplings of the chain on T_*; any choice in the band is allowed here). A_N = E[F(V^{(j)}) | fine field] is an observable: it is gauge invariant, and it depends only on fine links at a distance <= C(j) a_j from the region, with C(j) independent of N (Lemma 5.2 (a), Q2). For disjoint dependence regions E[F tau_xF'] = omega_N(A_N tau_xA'_N) by Q3. So the laws of (V^{(0)},...,V^{(j)}) under omega_N, which are probability measures on a compact space, have weak limit points, and in each of them block fields cluster exponentially with the rate 1/(4 s a_0) in the directions 1 and 2.
If F = (1/2) tr of the product of the block links along a closed straight line in the direction 1 on the circle of length t, then F, and so A_N, is odd under C_1: multiplying the fine links that cross a plane x_1 = const by -1 is locally a gauge transformation, and the kernel carries it over to the block links. So (b3)(ii) applies to block Polyakov loops (PROVED). I expect that these correlations do not vanish for N -> infinity, because the level j is fixed, so that the bound e^{-sigma_* t x} is an area law with content in the limit; a lower bound for them, uniform in N, is not proved here (ARGUED).

---

## 10. What each step uses from CYM

| step | what is used | place in CYM |
|---|---|---|
| section 2 | nothing directly; Theorem 1 of ftp_final.md for R^±(4S;8S), Lemma E1 of attack.md | - |
| (D1), (D2) | (TW) with P1-P27, A1-A11, in the form of ftp_final.md Proposition 4.3 and (4.6) | list in ftp_final.md, section 2 |
| (D3) | the block kernels are positive and have mass one; the represented density is non-negative | p.37-38 l.2094-2109; p.197 l.12077 |
| Lemma 3.1 | the scalar recursion (3.3) of ftp_final.md and the proof of its Proposition 4.4 (P2, P11 with M2, P12, P14-P16, P24); bh_{i+1} <= 2 bh_i (P26) | p.126-127, p.136, p.169, p.185-186, p.195 l.11964, p.201 |
| Lemma 3.2 | density class (7.4); clipped base action; norms of E and K; empty family exactly without flags; coefficient sums of the arrays; c_d, b_f >= c_J | p.45 l.2520-2590; p.44 l.2488-2513; p.42 l.2364-2375; p.40 l.2236-2254 |
| Lemma 5.1 | example of lengths and thresholds, ratio of neighbouring thresholds, long first plateau | p.195 l.11937-11939; p.38 l.2150-2151; p.196 l.11979-11984 |
| Lemma 5.2 | predictor, tags, kernel with the *current* coupling; covariance, dependence radius, conditional independence of the composition | p.37 l.2034-2100; p.38 l.2107-2113; p.340 l.20679-20700, l.20712-20713; p.198 l.12110 |
| Proposition 5.3 | nothing (reflection positivity of the Wilson action is proved in the form (5.4)); compare p.260-261 l.15830-15890, (23.9), (23.10) | - |
| Proposition 5.4 | Lemma 3.2 at the levels min(m,N) and 0, Lemma 3.1 at level 0 (needed is only: difference of the scalars <= 1 per site) | - |
| Proposition 6.1 | (7.4) as an identity on unflagged fields at level m; (3.1), Lemma 3.1 at level m; exponential weights of ell | p.40 l.2226-2247; as above |
| sections 7-9 | nothing new | - |

Not used: CYM's convergence theorem (sections 17-19) beyond what ftp_final.md uses on T_*; Part II and Part III (p.340 and p.260 are quoted for elementary facts only).

## 11. The questions of the brief, section 5

**Order of the constants.**
1. J_0, L_0, kernels, kappa, exponents, thus C_J, C_L, c_d, b_f, c_a, a_*, c_2 and all C, c (CYM's first plateau; before betabar). The absolute numbers 1/4000, 200, 150, 800.
2. eps = 1/(6.4·10^6 L_0^2), R_c, b (functions of J_0, L_0).
3. C_f, C_* = C_f + 1.
4. betabar_0.
5. betabar >= betabar_0; then s, the reference sequence and the schedule with a first plateau that is long enough; m, q_m, t_*, t'; k_*, l_*, L_*, sigma_*. These depend on betabar, not on N.
6. N >= 0, arbitrary; the bare coupling beta_N(betabar).
7. k with 2^k <= betabar^2, then L_1, L_2.

**Are the bad events functions of the fine field in a bounded slab?** Not the events themselves (tags and noises), but their conditional probabilities phi_p. They read the fine field at a distance <= R_c a_m from p, uniformly in N: the ranges C (J_i+1) a_i of the levels i >= m add up to a constant times a_m, because a_{i+1} <= a_i/3 and J_{i+1} <= J_i + 1. A cell has the side b a_m, b >= 2R_c + 6.

**Where is positivity used, and where the formula (7.4) with signs?**

| place | what is used |
|---|---|
| (5.4)-(5.6) | the Wilson measure and positive kernels only |
| upper bounds for int rho 1{...} and Z_∅ (5.8), (5.9) | (7.4) in absolute value: abs(family sum) <= e^{n w}, abs(sum of the bulk terms) <= n |
| lower bounds for Z_∅ at level m, Z_{34} at level 0 | rho >= 0 everywhere (image of a positive measure), and (7.4) as an identity on a small set of unflagged fields |
| (6.1) | (7.4) as an identity on unflagged fields; there it is an exponential, so positive |
| step (3) of Proposition 6.1 | rho^{(1)} >= 0 outside of the set N(V'') |

The forced terms K_alpha, whose sign is not known, are never used on a set where they matter.

**The scalars.** They occur three times. In (5.8) the scalar v_j^∅ of one torus cancels. In (5.9) the scalars of ∅ and {34} at level 0 occur per site only (power 1/N_12): |difference| <= 1 is enough. In (6.3) n_m |v_m^{(0)} - v_m^{(1)}| is needed: n_m = l^2s^2/a_m^4 is a power of betabar, and the difference is <= C bh_m^{3 nu'} exp(-c_2 s/(a_mr_m)). So l = any power of betabar is allowed.

**U(1).** With a photon there is no gap, so (b1) must fail, and it does: two inputs are not available. (A string tension exists in this geometry for U(1) as well, because the flux cannot spread: for S = 1 the theory is the product of the two-dimensional U(1) gauge theory and two XY models, and a Wilson loop in the plane (1,2) is exactly (I_1(beta)/I_0(beta))^{area}; for every S the centre substitution gives lam_1^- <= tanh(beta S^2)^{L_2} lam_1^+. So (b2) is no sign of confinement in four dimensions.)
(a) *The caps (2.1), that is Theorem 1.* Ad is trivial for U(1), so the twist does not remove the momentum p_3 = p_4 = 0. R^±(n;2n) is not small, Y^+(a_j;L) does not fall, and Proposition 2.1 has no hypothesis. This is the essential point: for U(1) a unit of flux in the plane (1,2) can spread over the whole box, and Z_1(l,l)/Z_0(l,l) is not small at all; a lower bound for it says nothing about a string tension when the sectors have no gap.
(b) *Lemma 4.1 (ii).* H_3H_4 = -H_4H_3 has no solution in U(1): there is no flat field in the class {34}, and the set GG is empty. In section 5 the step (5.9) fails: the least action of the class {34} is beta pi^2/(2S^2) for each site of the plane (1,2), so the price (Z_∅/Z_{34})^{1/N_12} is much larger than the gain.
*Without the twist {34}, for SU(2):* the flat fields in the short directions form a continuous family, so Lemma 4.1 (ii) fails again, and Theorem 1 is not available.

**Any gap, decay or flow beyond CYM and Theorem 1?** No. Theorem 1 enters in section 2 (caps of Z^+), in (b1) and in Lemma 9.1. Sections 3-6 use no spectral information.

## 12. What is weak

### 12.1 Order of weakness

1. **(III') = (TW) of ftp_final.md for all ratios of the sides.** This is an audit of about 160 printed pages, not a proof. Everything that is weak there (M1, M2, unequal sides) is weak here. New is only that the ratio l/s grows like a power of betabar. I found no place in the audit table of ftp_final.md where a ratio of the sides enters; the volume enters through n in Lemma 3.1 and in the union bound, and there every power of betabar is allowed.
2. **The printed estimates of CYM.** Not checked. Here the density (7.4) is used at one intermediate level m (1/a_m = betabar^{1/4-o(1)}) and at level 0. At level m three printed facts carry the proof: the identity (7.4), the caps on E, K, and the quadratic lower bound of the clipped action with the constant c_d or b_f.
3. **Lemma 5.2 (a)-(c).** The covariance of the *composition* of the kernels under reflections in planes between blocks, and the conditional independence, are statements about the construction (trees, tags, minimizers, sampling). CYM states both and uses them in the same way (p.340). For twisted fields I rely on the lifts (ftp_final.md, Lemmas 3.1-3.5). If the predictor broke the reflection symmetry at some place (for example by a tie rule), one would have to replace the tie rule by a random choice.
4. **(II').** That the first plateau may be prolonged up to the level with L_0^j = betabar. CYM says that every plateau can be extended. Without this the constants at level m would be stage constants; the proof would still work if they were bounded by a fixed power of log log bh_m, which one can force by delays.
5. **betabar_0 is not explicit** and astronomically large (eps^2 exp(2 (log log betabar)^2) has to beat (log betabar)^9 with eps about 10^{-7}/L_0^2).

### 12.2 Attempts to break the proof

| attack | answer |
|---|---|
| Reflection positivity fails for the class {34} in the directions 3, 4 | true; only the directions 1, 2 are used in the class {34}. The direction 3 is done by Hölder's inequality with the unitary operator C, and this changes the class to ∅ (5.6); the direction 4 is done in the class ∅ |
| Z_∅/Z_{34} is exponentially large in the volume | yes, up to e^{7 n_0 lam}; but it enters with the power 1/N_12, N_12 = number of cells in the plane (1,2), and the volume l^2 cancels (5.9) |
| At level m the entropy could win: one bad plaquette per cell of b^4 sites costs c eps^2 varpi_m^2, the entropy is 6 b^4 log bh_m | varpi_m^2 = exp(2 (log log bh_m)^2) is larger than every power of log bh_m; b, eps are constants. With a cell of side q (as in the plan "slab of length S") the entropy q^4 log bh_m would win. This is why the short directions have to be cut as well |
| A field without flags may contain a half-instanton at the place of the surgery | excluded by the second constant: q^2 t' <= 1/4000 |
| The new field must join the old one exactly outside of B | theta = 1 there and W'' = W; the gauge transformation G is the same inside and outside |
| Plaquettes of the interpolation: an axial gauge gives X of the size q^2 t', and X·grad(theta) of the size q t', too large | Lemma 4.1: X is at most 60 q t', by averaging the gauges of the base points; then X·grad(theta) = O(t') |
| Labels that surround B see the sign of the twist | then they are not short: cover number >= c q/r_m, weight e^{-a_* c q/r_m}, and the sum over all of them is n times this |
| The scalars of the classes {34} and {12,34} differ | Lemma 3.1 at level m; by the way, at level m both classes have fields without flags, at level 0 only {34} has |
| Step (3) of 6.1 needs a measurable choice of V'' | no: the inequality holds for each V in GG, and its two outer sides are measurable functions |
| The bound is contradicted by Theorem 1 or by Proposition 6.1 of ftp_final.md | no. There Z_1/Z_0 <= exp(-varpi_0^{1/5} + ...) for boxes of bounded size; here Z_1/Z_0 >= e^{-C_f betabar}. Both hold, the true size is about e^{-pi^2 betabar} l^2/s^2 |
| Consistency for large l: rho <= 1, and log r_j <= 4^{j-k}(...) forces rho(l) -> 1 | yes: rho(l) = tanh-like in sig l^2; no contradiction, only a lower bound is used |
| The energy per length sig is tiny; is the statement empty for L_2 < L_*? | for l_* <= L_2 a_N < L_* the order of the sectors is known (lam_1^- < lam_1^+), but the gap of the whole theory may be smaller than 1/(4s). True: there the two sectors are nearly degenerate |

### 12.3 Not claimed

- The existence of the limit N -> infinity with twisted boundary conditions.
- The true size of the string tension. Semiclassical expectation: sigma s^2 about e^{-pi^2 betabar(1/s)}, up to powers. The theorem gives a lower bound e^{-C_* betabar} with a constant that is not computed.
- Any box size that is not small against 1/Lambda; four long directions; other gauge groups. (For SU(N_c) with a twist prime to N_c the same scheme should work with a field of charge 1/N_c in the place of Lemma 4.2; ARGUED, not looked at in detail.)
- An area law for Wilson loops of block fields of finite size R_1 x R_2 in the limit. Proved are the lattice Wilson loops (8.1) and the correlations of Polyakov loops, also for block fields.

### 12.4 The plan of the brief, compared

| step of the brief | what became of it |
|---|---|
| Corollary FT2 | checked: correct (Proposition 2.1) |
| Step 1: local events by transfer matrices with the gap, box of side O(S log betabar) | replaced by section 5.3. The function O, 0 <= O <= 1, the conditional average given the fine field, is as in the brief |
| Step 2: surgery at the level m with s_m about bh_m^{1/4} | done, with changes: two thresholds eps t_m and t_m; no assumption on the walls, since plaquettes <= eps t_m make the field nearly flat in the whole block; the cost is e^{-C bh_m}, not e^{-C bh_m^2 log bh_m}, because B has only C bh_m/varpi_m^2 sites of level m |
| Step 3: P(good) >= 1/2 by a chain with K_m = 0 | not needed. It would also have needed two chains with different thresholds at the same level |
| Step 4 | done: 2^k about C betabar |

## 13. Checks

- By hand: Proposition 2.1 with (2.1); 1.0512·8 = 8.4096; e^{-3.15}/4.41 = 0.0097 < 1/52.
- `scripts/geom.c` (output `scripts/geom.out`), floating point: Lemma 4.2 for q = 4, ..., 20 (q^2 max r <= 5.02, action 13.5 against the bound pi^2 of the continuum, W_c = 1 outside of its support up to 1e-16). Lemma 4.1 and Lemma 4.3 on fields V with small random curvature in a random gauge, q = 4, 8, 12: |X| <= 1.6 q t', the rules (4.2) hold up to 3e-16, the glued field has q^2 max r'' = 5.02 and outside of the core r'' <= 2.2 t', and V'' = V outside of B up to 1e-15.

## 14. Two additions about the limit N -> infinity (from the referee `ref33`; checked)

The bounds of (b3) hold in every limit, but a bound for a correlation function has no content if the function vanishes in the limit. Two statements show that something is left.

**(a) The energy of the electric flux.** The two-sided form of Corollary FT2 (attack.md, (E.8)) says: for l = a_k, k >= 3, r_k = (1-rho(l))/(1+rho(l)) and all integers L >= l (lattice units)

    | log( lam_1^+(L)/lam_1^-(L) ) - (L/l^2) log(1/r_k) | <= 5.2 y_k L/l^2 .                                   (R1)

*Claim (PROVED relative to the same inputs).* For every p >= 1 there is betabar_0(p) such that for all betabar >= betabar_0(p), all N >= 0 and all L >= 4 s lam^{p+1} a_0 with L/a_N an integer: E_N(L) <= e^{-lam^p} L/a_0^2.
*Proof.* Let 2^k <= lam^{p+1} < 2^{k+1}, l = 2^k·4s, n_0 = l^2s^2 = O(lam^{2p+18}).
(1) *rho(l) is small.* On this box every field of the class {12,34} has a flag at level 0: this is Lemma 5.2(b) of ftp_final.md with the ratio K = 4·2^k; its condition c_Ks^2t_0 <= 1/10 holds, since c_K = O(K^2) and s are powers of lam and t_0 = betabar^{-1/2} varpi_0. So by (5.3) of ftp_final.md, whose constants do not depend on K, Z_1 <= 2n_0w_0 exp(v_0^{(1)}n_0 + 1), while Z_0 >= exp(v_0^{(0)}n_0 - Cn_0 - 6n_0lam) (section 5). By Lemma 3.1 |v_0^{(1)} - v_0^{(0)}| n_0 <= 1. So rho(l) <= exp(-varpi_0^{1/5} + 7n_0lam) <= exp(-varpi_0^{1/5}/2), because varpi_0^{1/5} = exp((log lam)^2/5) is larger than every power of lam.
(2) y_k <= exp(-1.05·2^k) <= exp(-0.52 lam^{p+1}).
(3) (R1) in physical units gives for L >= l: E_N(L) <= (L/l^2)( 3 rho(l) + 5.2 y_k ) <= e^{-lam^p} L. QED
As l_* >= 4 s lam^{p+1} for large betabar, for all N and all L >= l_*

    sigma_* L <= E_N(L) <= e^{-(log betabar)^p} L/a_0^2 .                                                     (R2)

So for every sequence N -> infinity there is a subsequence along which E_N(L) converges for all L in the union of the lattices a_jZ, and every limit is positive and finite and satisfies (R2). By (R1) for all k also sigma_N = lim_{L -> infinity} E_N(L)/L exists, and |E_N(L)/L - sigma_N| <= 10.4 y_k/l^2 for all L >= l = 2^k·4s, uniformly in N.

**(b) The laws of the block fields.** Let j be a fixed level and N > j. Given the field of the level j+1 and the tags, the block links of the level j are independent, with the density e^{-beta kappa s(VQ^{-1})}/Z_{beta kappa} <= 1/Z_{beta kappa}, beta <= 2 bh_{j+1} (CYM p.37 l.2095-2104). So for every measurable function F of d block links of the level j and every Borel set M

    P(F in M) <= (Z_{beta kappa})^{-d} Haar(F in M) ,                                                          (R3)

with a constant that depends neither on N nor on the volume. For gauge invariant F this holds for omega_N, too (Lemma 9.1), and for continuous F it passes to every weak limit N -> infinity (first for open sets M). Let F be a non-constant gauge invariant polynomial in the links, for example the trace of a small closed loop of block links. Then {F = c} has Haar measure 0 for every c. So F is not constant in any limit: its variance is positive there. This does not say that correlations at a distance, or those of long block Polyakov loops, do not vanish.
