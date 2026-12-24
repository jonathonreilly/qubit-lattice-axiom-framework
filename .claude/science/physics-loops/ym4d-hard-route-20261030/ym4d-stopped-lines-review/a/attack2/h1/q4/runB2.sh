#!/bin/zsh
# third node of path 1 once more with new seeds (first result was 3 sigma below the leading-order expectation)
cd "$(dirname "$0")"
until grep -q done runV.out 2>/dev/null; do sleep 3; done
nice ./ym 2 3 3 3 0.46166644 0.85 2500000 100 115 >> runB2.out
nice ./ym 4 3 3 3 0.46166644 0.85 2500000 100 116 >> runB2.out
echo done >> runB2.out
./runC.sh
