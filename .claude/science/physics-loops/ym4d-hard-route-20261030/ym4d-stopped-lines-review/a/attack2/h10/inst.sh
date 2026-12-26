for r in 1.5 2 3 4 6; do ./inst 8 2 $r inst-8-2-$r.bin; ./hhf 1 8 2 0 1 0 0 12 -999 inst-8-2-$r.bin | tail -1; ./hhf 3 8 2 0 1 0 0 12 -999 inst-8-2-$r.bin | tail -2; done
