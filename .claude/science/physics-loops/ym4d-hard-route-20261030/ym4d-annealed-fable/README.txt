# build: cc -O2 -o pairs pairs.c ; run: ./pairs K SLOT NPASS PASS > h_K_SLOT.txt (slot 0 adjacent, slot 4 parallel; NPASS 1, PASS 0, or split and concatenate)
# then: python3 -I theta.py 10 > theta.out ; python3 -I brute.py > brute.out
