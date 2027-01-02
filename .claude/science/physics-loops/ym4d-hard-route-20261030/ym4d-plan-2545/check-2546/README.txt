Scratch files for ../check.md (FINISH row 2546). Numerics are guides only. Compiled programs are not kept.

Build:  clang -O2 -o NAME NAME.c -framework Accelerate     (run with nice and one BLAS thread)
Lean:   ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 lean -j1 -M 4000 FILE

PREREGISTRATION.txt          models and failure criteria F1-F5, written before the runs
packet_check.py              hashes, fenced briefs and display numbers of PLAN
CheckA..E.lean, lean-*.log   exact finite work and its axiom output; lean-preflight.log: memory and process check
rerun/                       the author's Price.lean and Circle.lean, rerun here
u1gauge.c, u1-*.log          U(1) lattice runs; run_u1.sh gives the later command lines
u1ksign.c, u1-ksign.log      same program, also printing k_j relative to the cost |W_j|^2
su2plaq.c, su2-C.log         SU(2) one-plaquette runs; arguments: grid links beta_t beta_s L n mark c
spectral_hp.py, spectral-hp.log   (18)-(20) at 16 and 50 digits; resolves the F1 event
gaussrow.py, gauss-D1.log    exact rational Gaussian rows
collective.py, gauss-D3.log  collective force on a long ring (gauss-D2.log: ring too short, not used)
ring23.py, ring-E.log        the control (23); right sides there stop at 4000 modes
ring23_limits.py, ring-E-limits.log   (23) with the mesh limit first, then the period; 10^6 modes
jump.c, jump-N1.log          UNCHECKED argument N1
farrow.py, farrow-N2.log     UNCHECKED argument N2
failed/                      Lean attempts that did not pass; not used
absolute/                    superseded runs with residuals scaled by S_0; not used
