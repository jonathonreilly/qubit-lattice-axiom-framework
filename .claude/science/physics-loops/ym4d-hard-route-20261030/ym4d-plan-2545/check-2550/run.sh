#!/bin/zsh
# usage: run.sh script.py args...   (one BLAS thread, low priority)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1
PY=/usr/local/bin/python3; [ -x /opt/homebrew/bin/python3 ] && PY=/opt/homebrew/bin/python3
exec nice -n 10 $PY -I "$@"
