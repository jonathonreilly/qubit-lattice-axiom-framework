#!/bin/bash
cd "$(dirname "$0")"
date
for a in "25 3" "29 3" "33 3" "23 4" "27 4" "31 4"; do set -- $a; ./tw2p $1 $2 $2 $2 2; done
date
