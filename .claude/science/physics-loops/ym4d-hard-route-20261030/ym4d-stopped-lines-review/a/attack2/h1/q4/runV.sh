#!/bin/zsh
# one-layer box (E K) at the three nodes, for V = E K^2/(E K)^2 - 1
cd "$(dirname "$0")"
nice ./ym 2 3 3 3 0.46166644 0.85 2500000 100 401 1 >> runV.out
nice ./ym 2 3 3 3 0.68686955 0.85 2500000 100 402 1 >> runV.out
nice ./ym 2 3 3 3 0.81838977 0.85 2500000 100 403 1 >> runV.out
echo done >> runV.out
