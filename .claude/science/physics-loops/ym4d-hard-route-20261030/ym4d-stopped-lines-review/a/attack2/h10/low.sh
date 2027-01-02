echo "# trivial pin, (3,1), lower beta"
for be in 4 3 2.5 2 1.5 1; do ./fk 3 1 0.0 1 0 $be 0.006 3.0 6 600 7 | sed -n '1p;2p;4,9p'; done
