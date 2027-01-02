# Check 0 of the row 2579 plan (FINISH row 2580)

Checker: Claude Opus 5.6, fresh session, nonauthor (author: gpt-6.3-astra). Started 2026-12-22.
Object: `LANE/library/next-plan-2579-astra63.md` (PLAN) and `LANE/ym4d-plan-2579/`.
Status: IN PROGRESS. Everything below the line is working state until the RESULT line exists.

Paths: LANE = `./.claude/science/physics-loops/ym4d-hard-route-20261030`, `library/` is relative to LANE,
N = `./_releases/OpenAI-YM-20261104/lean/YangMills`, YM = its sibling `YM`.

---

## Working register (interim, will be replaced by the final text)

Derivations finished by this checker so far, each redone from the cited sources. No mathematical error found yet.

1. (D), signs: the intermediate momentum q gets e^{-tau E - i q.x}, so K_eps selects q = k and gives 1/(E - k0). (p-k)^2 = k^2 = (1-lambda^2)s/4 < 0. T(v,v) = J(a,a), a = (v0, i v), a.a = -s/4 independent of n.
2. (5.1), (5.2): pulled-back rest test sG/4, a = |G|^2/16, power t^12. Bounded overlap plus finiteness of rho at 0 gives sum 4^{-i} S_i < infinity.
3. (5.3): bin bounds 2^{-4|i-h|} S_i; the squared discount of P (6.3) at D = 2 is 2^{-4(j-h)}; triangle inequality for indices.
4. W: tail i > 3n is O(2^{-2n}); min-sum at least 1; column sums at most C log(1+S_i); every long prefix. Abel summation gives the log(2+N) lower bound, L contradicts U.
5. a_0 = 2/pi^2 rederived by Wick contraction from F^2 F^2 with Theta = -F^2/(4 l); same normalization reproduces 3 dim(g)/pi^4 for the trace pair.
6. (5.6): c_0 = a_0 |S^3| b_4 / 4; errors t^4 h^alpha and t^2 h^2.
7. 5.4: density f_eps smooth because lambda n are polar coordinates; |q| - k0 >= c eps; Fourier series in 7 variables gives an operator bound.
8. (5.8)-(5.13): exponents and the direction of the transport law checked; d_i summable; (5.7) follows by summing 2^{3i-j}.
9. (5.14): three domains give 2^{-3(j-i)} d_i, eps^{-m} t^2 d_j, eps^{-m} t^2 d_j.
10. 5.8: contact ambiguity is a point mass killed by the angular test; scalar profiles correct.
11. All 16 kernel statements read: finite algebra only. Not yet replayed.

Still to do: record audit (R, T, I, E, P rounds; gates; registry), written rebuild of (5.5), kernel replay, own kernel file, final verdict table.
