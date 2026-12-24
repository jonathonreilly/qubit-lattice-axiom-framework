#!/bin/zsh
# path 2: all couplings equal, less statistics
cd "$(dirname "$0")"
for a in "0.81838977 201" "0.68686955 203" "0.46166644 205"; do set -- ${=a}
 nice ./ym 2 3 3 3 $1 $1 1000000 50 $2 >> runC.out
 nice ./ym 4 3 3 3 $1 $1 1000000 50 $(( $2 + 1 )) >> runC.out
done
echo done >> runC.out
