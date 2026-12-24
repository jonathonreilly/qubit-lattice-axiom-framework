#!/bin/bash
# T21: the checker's Monte Carlo programs, run again with another seed (77). One process at a time.
H=../../attack2/h10
date
$H/con 3 1 0.2 1 0 10 0.004 8 25 60 77 -1
$H/con 3 1 0.2 1 0 3 0.004 8 25 60 77 -1
$H/fk 3 1 0.0 1 0 10 0.008 4.0 5 800 77
$H/topo 6 2.3 100000 3 20 77
$H/topo 8 2.4 60000 5 20 77
$H/topo 12 2.5 40000 10 20 77
date
echo finished
