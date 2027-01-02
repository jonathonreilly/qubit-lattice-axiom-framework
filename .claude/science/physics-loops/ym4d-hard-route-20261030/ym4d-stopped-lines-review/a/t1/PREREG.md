# Test T1: free massless field against (4a) of library/prior/openai-dec-methods-astra63.md L236-244
Written before any run.
Quantity: I_s = mutual information between the field on the cube Q_s at time 0 and at time T/2, free massless scalar on Z^3 x (Z mod T);
"slice" version (one time layer per band) and "band" version (two adjacent layers per band). E_s = I_{2s} - 8 I_s.
(4a) asks: I_{s0} <= K and (E_s)_+ <= K (s/T)^(3-gamma), some gamma > 0, for s >= s0 = T.
Radiation must PASS a target for line A (A is meant to hold for radiation). KILL for (4a): (E_s)_+ grows like (s/T)^3 or faster, or I_{s0}
is not bounded as T grows. Pass: (E_s)_+/(s/T)^2 bounded (gamma = 1), uniformly in T.
Method: exact infinite-volume covariances (one-dimensional Bessel integrals), log determinants by Cholesky, parity blocks.
