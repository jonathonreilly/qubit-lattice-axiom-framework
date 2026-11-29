lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-11-29T15:28Z

# Row 1801, gap-su2-sheets-fable: Peierls cluster bound for thin frustrated sheets (ladder SU2, rung SW-c)

Started 2026-11-29T03:28:34Z (date -u), at commit a434beae5, by Claude Fable 5.2 at high effort on the Mac mini worker. Not checked by another model. Research-stage working state, no status.

## 0. Plan (written before any reading beyond the row brief)

Target. For 4D SU(2) Wilson at beta in [2, 8], with the exterior integrated: an activity bound

  sum over connected clusters Gamma containing a given plaquette of e^(kappa_bad |Gamma|) P(Gamma frustrated) <= 1/8,

with explicit kappa_bad > 0 and delta_0, uniform in the volume. Or a proof that no such bound holds at some beta in [2, 8], with the consequence for rung S2. Then, if time remains, the persistence radius of the certified CHIMNEY-WELL.

Steps, one per response, each appended here before the next.

1. Repo search and inputs: ladder SU2.md, row 1794 sections 5-7, row 1734, check 1800 if present, crux card section 3.
2. Kill test first: does P(Gamma frustrated) decay like exp(-c beta |Gamma|) with c large enough against the cluster count, or does TW3's n/6 power show a real obstruction?
3. Attack by the chosen method (to be fixed after step 1).
4. U(1) twin and 5D SU(2) reading of each claim.
5. Persistence radius of CHIMNEY-WELL, if time remains.
6. Ladder update and RESULT line.

