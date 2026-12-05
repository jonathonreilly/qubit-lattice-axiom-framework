#!/bin/sh
# Reproduces every number used in gap-walk45-repair-fable.md. One thread, peak memory about
# 1 GB (marked 11). Rough times on the laptop: ord 5 s, marked 10 2.5 min, marked 11 13 min,
# hvec 12 10 s, hvec 14 3.5 min. Run from this directory.
set -e
c++ -O2 -std=c++17 -o walk walk.cpp
python3 bip.py
./walk classes > classes.out
./walk ord 23 12 > ord.out
./walk hvec 12 > hvec12.out
./walk marked 10 > marked10.out
./walk hvec 14 > hvec14.out
./walk marked 11 > marked11.out
python3 crosscheck.py marked11.out 11
python3 certify_all.py marked10.out 10 hvec12.out 4 5 3971 20000 493 100000 > cert_45_r10.out
python3 certify_all.py marked10.out 10 hvec12.out 4 5 3971 20000 494 100000 25 36 > cert_45_r10_row2165const.out
python3 certify_all.py marked11.out 11 hvec14.out 4 5 1987 10000 4773 1000000 > cert_45_r11.out
python3 certify_all.py marked11.out 11 hvec14.out 80361 100000 1987 10000 4773 1000000 > cert_endpoint.out
