#!/bin/sh
# Second guide check of the height-one strong-coupling formula at a smaller coupling (row 2235). Added after run_checks.sh.
cd "$(dirname "$0")"
until [ -f run_checks.done ]; do sleep 15; done
nice ./slab 4 1 0.25 5000 4000000 3005 >> run_checks.jsonl
echo done > run_checks2.done
