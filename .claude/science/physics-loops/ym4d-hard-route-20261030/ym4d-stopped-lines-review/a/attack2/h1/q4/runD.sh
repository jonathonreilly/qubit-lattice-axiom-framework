#!/bin/zsh
# third and last measurement of node 3 of path 1, after path 2
cd "$(dirname "$0")"
until grep -q done runC.out 2>/dev/null; do sleep 3; done
nice ./ym 2 3 3 3 0.46166644 0.85 2500000 100 117 >> runD.out
nice ./ym 4 3 3 3 0.46166644 0.85 2500000 100 118 >> runD.out
echo done >> runD.out
