#!/bin/zsh
# third node of path 1, then the planted error at the largest node
cd "$(dirname "$0")"
nice ./ym 2 3 3 3 0.46166644 0.85 2500000 100 105 >> runB.out
nice ./ym 4 3 3 3 0.46166644 0.85 2500000 100 106 >> runB.out
nice ./ym 2 3 3 3 0.81838977 0 1000000 50 108 >> runB.out
nice ./ym 4 3 3 3 0.81838977 0 1000000 50 109 >> runB.out
echo done >> runB.out
