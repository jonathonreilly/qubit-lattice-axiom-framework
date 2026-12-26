ym4d-consumer-fable (FINISH row 2138)
cc -O2 -o walks walks.c
for s in 0 1 2 3 4 5; do ./walks 12 0 $s > w12_r0_s$s.txt; done
./walks 8 0 -1 > w8_r0.txt ; ./walks 8 1 -1 > w8_r1.txt
python3 -I eval.py 12 w12_r0_s*.txt > eval12.out
python3 -I brute.py > brute.out
