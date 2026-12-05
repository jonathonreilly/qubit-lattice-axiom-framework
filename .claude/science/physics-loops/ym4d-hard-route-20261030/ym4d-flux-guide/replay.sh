#!/bin/sh
# Run through locked.sh. With SCRATCH, archive new production before replay.
set -eu
if test "$#" -eq 1; then
    python3 archive.py "$1" .
    python3 full.py "$1/full" .
fi
python3 analyze.py blocks .
python3 full.py full-blocks .
python3 sums.py sums-batches.zip .
python3 verify.py
