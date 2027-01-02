#!/bin/bash
# validation: at t=0 the direct quadratic form must equal -G'/2G + pair term
./con 3 1 0.2 1 0 10 0.002 3 5 400 5 -1
./con 3 1 0.2 1 0 10 0.001 3 5 400 6 -1
./con 3 1 0.2 1 0 10 0.004 3 60 100 5 -1
