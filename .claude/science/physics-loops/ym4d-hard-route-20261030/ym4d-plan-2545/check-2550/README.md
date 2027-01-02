# check-2550: scratch files of check 2c (FINISH row 2550)

- `PREREGISTRATION.txt`: tests G1 to G6 and their failure criteria.
- `run.sh`: runs a Python script at low priority with one BLAS thread. `num/`: scripts. `logs/`: one log per script.
- `num/arc.c`: SU(2) arc in 3+1 dimensions. Build: `cc -O3 -o arc arc.c -lm`. Arguments: spatial side, arc length, beta, end rows (e equilibrium, h Haar, c cold), sweeps, seed. The first log used `4 4 beta e 4000 7`.
- `num/chain2.py` takes the folder `num` as its argument.
- `lean/run-lean.sh File.lean`: Lean 4.36.0, one job at a time, needs 40 percent free memory. `lean/failed/`: logs of first versions that did not compile. `lean/AuthorCutPrice.lean` is an unchanged copy of the author's file.
- `logs/chess2d.log` holds the one flagged case of G5. `logs/chess2d_probe.log` and `logs/chess2d_fix.log` explain it.
- `logs/chain.log` and `logs/chess2d_probe.log` had an absolute folder path removed. Nothing else in the logs was edited.
