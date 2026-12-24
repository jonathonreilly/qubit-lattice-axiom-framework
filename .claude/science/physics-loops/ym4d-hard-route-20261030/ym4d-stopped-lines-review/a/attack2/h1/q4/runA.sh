#!/bin/zsh
# path 1 (primary): spatial coupling 0.85, temporal coupling at the quadrature nodes
cd "$(dirname "$0")"
for a in "0.81838977 101" "0.68686955 103"; do set -- ${=a}
 nice ./ym 2 3 3 3 $1 0.85 2500000 100 $2 >> runA.out
 nice ./ym 4 3 3 3 $1 0.85 2500000 100 $(( $2 + 1 )) >> runA.out
done
echo done1 >> runA.out
