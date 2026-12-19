# `agy-exercise/` — Companion Code, Exact Certificates & Standalone Lean 4.36 File

Companion artifact directory for `library/gap-crux-exercise-agy.md` (Exercise at the Crux & Laddered Attack on the 4D $SU(2)$ Intermediate-Coupling Bridge).

## Contents

1. `APPROACH_REGISTRY.md` — Step 7 route inventory, governance classification, kill verdicts, ranking, and stop/reopen conditions.
2. `test_star_decimation.py` & `star_decimation_results.json` — Pre-registered Step 8 Run P1 (Route R4): exact combinatorial MRV/branch-and-bound test of 1-in-4 plaquette partitions on $(\mathbb{Z}/L\mathbb{Z})^4$ ($L \in \{2, 3, 4\}$) and initial TV-oscillation vs. quadratic-slope evaluation (preserved unchanged per `SKILL.md` L611–628).
3. `verify_exercise_certificates.py` & `exercise_certificates_results.json` — Step 8 Run P2, Follow-up Run P1b & Adversarial Audit Suite: exact `fractions.Fraction` and pure-integer verification suite for all seven mathematical certificate families (`Proposition 3.2`, `Theorem 8.1(A)-(B)` & `Prop 8.1c`, `Check 1919` repairs, `Lemma 8.2a`/`Theorem 8.2`/`Prop 8.2b`/`Lemma 8.2c`, `Theorem 8.3`, `Proposition 8.4a`, and `Theorem 8.4b` including all `4608` rational quaternion $O(4)$ star incidences on $(\mathbb{Z}/4\mathbb{Z})^4$), plus explicit negative/boundary checks.
4. `emit_and_verify_lean.py` & `CruxExerciseAgy.lean` — Deterministic emitter, bit-exact Python dual verifier, and standalone Lean 4.36.0 file (`358` lines, `import Init` only, `decide +kernel`, zero `sorry`/`axiom`/`native_decide`/`Int`/`Float`, max structural recursion depth `23`, SHA-256 prefix `334e4a11bb3b5b9a`).

## Deterministic Rerun Commands

From `.claude/science/physics-loops/ym4d-hard-route-20261030/`:

```sh
python3 -I -B agy-exercise/test_star_decimation.py
python3 -I -B agy-exercise/verify_exercise_certificates.py
python3 -I -B agy-exercise/emit_and_verify_lean.py
```

On the Mac mini Lean 4.36.0 host (`GOAL.md` L17):

```sh
lean -j1 -M 4000 agy-exercise/CruxExerciseAgy.lean
```
