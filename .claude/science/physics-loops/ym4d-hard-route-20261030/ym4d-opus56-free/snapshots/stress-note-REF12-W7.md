> Row 2603, snapshot of 2026-12-24T16:45Z of a run that is still going. Author: Claude Opus 5.6 at max effort. NOT CHECKED by another model.

# REF12: hostile referee of Appendix I (Theorem W7, one excitation energy on one torus)

Started 24 December 2026. Object: `notes/parts-new/I-onetorus.md` (version of 11:12, 22329 bytes), with `notes/parts-new/C-sign.md` lines 6-58.
Labels: CORRECT / GAP (repairable, repair given) / WRONG.

## 0. Log
- read COMMON2.md, TASK-REF12.md, I-onetorus.md, C-sign.md 1-75.

- read notes/SR-infrared.md, scratch-main/W7-own.md (sources of the appendix).

## 1. First pass by hand (to be confirmed by numbers and by a second reading below)

### I.2, Theorem SR0
- Two readings of F(r,Y,2r,2r): r e(Y) + h(r;(Y,2r,2r)) = Y e(r) + h(Y;(r,2r,2r)). e = l x + k: the l-terms cancel (r l Y = Y l r). (I.2) CORRECT; k(Y) >= 0 enters with the right sign (it is subtracted).
- C.0(b)(2) re-derived with two spectator sides (c,d): boxes that occur are (a,2a;c,d) = (1,2), (2,1), (1,4), (4,1), (2,4), (4,2) with (c,d) fixed.
  F(1,2)=F(2,1) => 2e(1)-e(2) = h(1;2)-h(2;1); 2F(1,4)-F(2,4) = 4[2e(1)-e(2)] + 2h(4;1) - h(4;2) <= 4h(1;2) since h(4;1) <= h(2;1). Only the exchange of the two varying sides is used. So c = Y arbitrary is allowed. CORRECT.
  t(1;4) <= 2u(1+2u) for u <= .06: polynomial inequality 2u^2-4u^3-u^4 >= (2u+4u^2)^2(4u+6u^2+4u^3+u^4), at .06: .00632 >= .00474. CORRECT.
- factor for three doublings from 1/90: .011111 -> .022716 -> .047496 -> .104016, ratio 9.3614; 9.3614^2 = 87.64 <= 87.7 <= 90. CORRECT.
- Y = 2^j r > 2a means Y >= 4a, so max(Y,4a) = Y: leaving this side is consistent. CORRECT.
- Corollary: S(Y) <= e^{-(Y-1)E_2} S(1), u <= exp(.005 + 4.54e-5) - 1 = .005058. CORRECT.

### I.3, Lemma I.1
- J_00 = T_00, J_01 = -i T_01 (T_01 = momentum density = T^{01}), J_11 = -T_11 with O(X) = e^{XH} O e^{-XH}, d_X = -i d_t: both conservation laws come out. CORRECT.
- a<T_00> = -l - k/M; a<T_11> = l + k_1 (pressure = -dE_0/(a dM)); sum = -(k/M + |k_1|). CORRECT.
- flux: s = +-M/2 sides give -(M/2) g_10 - (M/2) g_10 = -M g_10; the X g_11 terms cancel by periodicity. Subtraction of <J_ab><J_01>: a constant tensor gives a divergence-free v everywhere, no flux, so connected = full (also when <T_01> != 0). CORRECT.
- W for X < 0: <pi_{M/2}Om, e^{-|X|H'}P pi_0 Om> is the complex conjugate of the correctly ordered function; it is real at s = M/2 because e^{iP_1 M/2} = +-1. CORRECT (one line missing in the text).

### I.4
- Lemma I.2 re-derived: CORRECT (|R+z| >= |z| in the right half plane because Im R and Im z have the same sign; points +-ir: R -> 0).
- Lemma I.3: 512 = 256 x 2; CORRECT. Theorem W7 arithmetic: CORRECT (512 x 200 = 102400; K/2 = 10 + kappa = 3 + kappa + 7).


## 2. First serious finding: hypothesis (T3) is not covered by I.7 and is indispensable
- (T3) says: the energy counted by Z (E_0(w), and its derivative) is the integral of the SAME T that enters (T1), (T2), (T4). I.7 lists the citations for (P), (St), (T1), (T2), (T4) and "the identity (I.3)", but none for (T3).
- The record says the opposite of a proof: build.md L34920 (Lemma 1055): "There is no assertion that H-Q is scalar on the whole list"; Theorem 1056 (2248): H = Q - q_w only on the cyclic space of a ground vector, with q_w/V = <w,D w>, q_w not compared with the ground energy of the trace; L35035: "The charge Q has not been substituted for the Hamiltonian in an arbitrary thermal trace. That substitution could lose sectors or introduce an uncontrolled sector-dependent energy shift."; L35041: "The periodic trace is the whole trace, even if the translation generator differs from this charge by an operator commuting with the local fields." (2254), (2255) are only the SECOND equality of (I.3) (a statement about T alone), not the first inequality k(M)/M <= -a<T_00+T_11>.
- Without (T3) the theorem is false: take Z = Z_1 Z_2, T = T_1 x 1, theory 1 massive, theory 2 a decoupled photon (E_2 M = min(g^2/8, pi^2/(2g^2)) >= M^{1-kappa}, kappa > 1, M large). (P), (St), (T1), (T2), (T4) and (I.6) hold, no gap. Only (T3) fails.  -> to be written out below.

- Literature (standard searches so far): the four-torus identity is printed as eq. (4.26), (4.27) of Giusti-Meyer, https://arxiv.org/abs/1211.6669 (JHEP 01 (2013) 140): L_0 <Tbar_01 T_01>_c - L_1 <Ttilde_01 T_01>_c = <T_00> - <T_11>, insertions at a physical distance. (I.3) second equality is its limit L_0 -> infinity. This is the reference to give, next to 1110.3136. Meyer https://arxiv.org/abs/0905.1663 has finite-volume corrections of thermodynamics from the smallest screening mass (exchange of axes); no gap criterion. No finite-size criterion for a gap in relativistic QFT found (3 searches).

