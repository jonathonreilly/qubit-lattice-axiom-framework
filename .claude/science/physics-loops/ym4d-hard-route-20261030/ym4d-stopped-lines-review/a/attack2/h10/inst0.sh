echo "# unrelaxed small instantons, centre of the window: classical Mtilde on C"
for r in 1.5 2 3; do ./inst0 8 2 $r inst0-8-2-$r.bin; ./hhf 3 8 2 0 1 0 0 12 -999 inst0-8-2-$r.bin | tail -2; done
echo "# h dependence at finite beta, trivial pin (3,1), beta=2.5"
./fk 3 1 0.0 1 0.4 2.5 0.006 3.0 6 400 21 | tail -3
./fk 3 1 0.0 1 0.8 2.5 0.006 3.0 6 400 21 | tail -3
