# T14: the smallest D with Phi(D; beta) <= 1/100 for 0 <= beta <= 17/20 (23 Dec, second pass)

Question: section 1.1 used Phi(D) <= 409.6 e^(-D/6) <= 1/100 for D >= 64. The attacker h1 says that D >= 22 already follows from (2008) alone.

Rules, derived by hand:
- S(t;B) = Tr P_B^t - 1, g = log(1+S). For integers t >= a: S(t;B) <= S(a;B)^(t/a), because all eigenvalues except the top one are below 1.
- (1957): for a < b <= h, one spatial side b -> h, the other two fixed. Write F(t;s) = log Z. Symmetry F(a;h) = F(h;a). Power norms in the changed direction: b F(h;a) <= h F(b;a). And F(b;h) = F(h;b) >= h e(b), e = log of the top eigenvalue. Subtract: b g(a;h) - a g(b;h) <= h g(a;b). With x = S(a;h), S(b;h) <= x^(b/a), y = S(a;b): b log(1+x) - a log(1+x^(b/a)) <= h log(1+y). OK.
- Phi(D) = 8[2F0-F1] + 4[2F1-F2] + 2[2F2-F3] + [2F3-F4], and each bracket is 2g(D;B_k) - g(2D;B_k), between 0 and 2g(D;B_k), B_k = k sides 2D and 3-k sides D.
  So 0 <= Phi(D) <= 16 g(D;D^3) + 8 g(D;2D,D,D) + 4 g(D;2D,2D,D) + 2 g(D;(2D)^3).

Program dp14.c (my own, dynamic programme over times 2..24 and sides 3..48, all roundings upward): start S(2;3^3) = 0.00813.
Result: Phi(21) <= 0.01141, Phi(22) <= 0.009760, Phi(23) <= 0.00832, Phi(24) <= 0.00710. An earlier run with a looser root solver gives values below 1/100 for all D from 23 to 34.
The attacker's program gives 0.009758 for D = 22. Agreement.
So D >= 22 is confirmed at D = 22 to 34 by dp14 (log `dp14-34.log`). For D = 35 to 57, `bridge.py` uses the values S(m;(2m)^3), m = 17 to 28, from that log and only the two rules above (one box comparison, then more time steps); it gives Phi(35) <= 0.0041 and smaller values after that (`bridge.log`). For D >= 58 the formula 136 e^(-D/6) from (2017) is enough.
