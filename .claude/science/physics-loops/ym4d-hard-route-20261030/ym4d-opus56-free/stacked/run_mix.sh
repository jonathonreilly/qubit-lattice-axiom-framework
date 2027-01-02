#!/bin/bash
# mixed fundamental-adjoint action, beta_a/beta_f = r = -1/4, twist in three planes (GUIDE); prediction at N/2: b * V^2 b^2 Cov -> c_1 - 6 X
./mcgenr 3 2 2 2 30 4000000 0123 11 -0.25
./mcgenr 3 2 2 2 60 4000000 0123 12 -0.25
./mcgenr 3 1 1 1 30 8000000 0123 13 -0.25
./mcgenr 3 1 1 1 60 8000000 0123 14 -0.25
./mcgenr 3 2 2 2 10 4000000 0123 15 0
