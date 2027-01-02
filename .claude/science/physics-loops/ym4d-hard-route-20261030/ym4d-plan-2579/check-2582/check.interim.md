# Check C of run L (row 2581), FINISH row 2582

Checker: Claude Opus 5.6, fresh session, not the author (author gpt-6.3-astra).
Marked return: LANE/library/plan-2579-L-astra63.md (called L below, cited as L:line), files in LANE/ym4d-plan-2579/L-2581/.
PLAN = LANE/library/next-plan-2579-astra63.md. Check 0 = LANE/library/next-plan-2579-astra63-check.md, used at its stated scope and not re-checked.

STATUS (interim, being completed): the primary sources and the whole return are read; every displayed step has one hand re-derivation; no error found so far. Lean replay, own finite checks, second look at the critical points and the rule sections are still to come.

INTERIM VERDICTS (ARGUED by hand, to be replaced by the final table)
- Controls L:15-21: HOLD. (2), (3), (1), (4): HOLD, conditional on the imports. (5)-(11), (6a), (6), (7): HOLD, conditional.
- (12) => (13), (14): HOLD as a conditional implication; (12) itself is not proved by anyone.
- (15), (16)-(24), (30): HOLD. The size of P_j, P_j^all and J_* is NOT evaluated: they may be zero.
- (25)-(27), (26): HOLD for large beta, box of side ceil(beta), any exterior. Local lattice statement only.
- Ward example L:495-514: HOLD at the level of the flux equations only.
- (28), (29): HOLD as implications; the case (28) is guessed by the author.
- L, U, the gap: OPEN. First unpaid step: L:555-561.
- Provisional kinds: K1 none, K2 none; no repair eligible; U not authorized.
