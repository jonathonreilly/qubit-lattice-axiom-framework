export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for h in 1 2 4 8 16; do nice -n 10 python3 gaussFv.py $h 16 32 64 96; done
nice -n 10 python3 gaussFv.py 32 32 64
