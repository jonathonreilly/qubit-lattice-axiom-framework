# Test of (1965), record/ym4d-method-transfer-astra63/transfer.md L34311-34325 (written before running)
Z2 gauge model on the 3^3 torus, plaquette weights 1+q_p s_p, 0<=q_p<=1 (nonnegative, central, positive type).
Z(q) = sum over closed mod-2 surfaces D of prod_{p in D} q_p = (1/2) sum_{t in {0,1}^3} sum_{27 dual spins} ..., computed exactly.
Statement S (as in the file): Z <= prod_z Zunif(w at the three plaquettes with new index z)^(1/27), new index of a plaquette based at v in directions i,j = v-e_i-e_j mod 3.
Statement C (my correction): Z <= prod over 27 cubes and 8 corners of Zunif(w at the three faces of the cube at that corner)^(1/216).
Prediction by hand: S fails for q=1 on the six faces of one cube, q=0 elsewhere (Z=2, right side 2^(2/3)=1.587); C holds there (right side 2^(1.407)).
Then random weights: S may fail, C must never fail. One failure of C kills the correction.
