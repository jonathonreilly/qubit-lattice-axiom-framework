# Claims to break: the slab bound (F) of row 2055

Folder: (SSD)/Mac Storage/Work/Codex/ym4d/review-b
N = record/library/gap-driftcal-astra62.md (row 2055, SU(2) Wilson action, weight exp(beta * sum of half traces); author only).
"End slices" (pins) x, z sit at distance b on either side of a middle slice w. d_i is the derivative in one link of x.

C1. Input (F), N L102-109, asks for ONE array h_ji for EVERY pair of end slices, with row and column sums <= 1/16 and entries <= 1/(16 b^3),
    at a physical thickness b = b_0 L^k with b_0 fixed, for infinitely many k. Along these k the bare coupling beta_k goes to infinity.
    Condition (4) (N, about L85) and the finite version with a net of end slices, (17), have the same quantifier over end slices.

C2. For a gauge invariant f(w) that is a polynomial of low degree in each link, (F) gives |d_i E_xz f| <= sum_j h_ji E_Q |d_j f|.
    So a measured response divided by max_j E|d_j f| is a lower bound for a column sum of h.

C3. If a 2 x 2 patch of parallel links on a smooth end slice is multiplied by -1, the response of the middle slice to turning one of these four links
    is larger than the ordinary response by a factor of order beta. Numbers: SU(2) slab 6^3, b = 2 and 3, quotient 4.5, 9.2, 14.5, 22.5 at beta = 2.5, 4, 6, 9
    (work/t7/gauge.c, gauge_even.c, slab.c, output gauge.out). Two-dimensional O(4) model, with four reversed spins in the end row and b chosen so that the
    ordinary response stays near 0.10 (b = 6, 11, 23, 48 at beta = 1.6, 1.9, 2.2, 2.5): quotient 1.6, 2.3, 3.4, 4.7 (work/t7/o4.c, line.out).

C4. Hence (F) is false at all large k, for every fixed b_0, unless the continuum limit has no state of finite energy at all. A mass gap does not rescue it.

C5. The theorem of N, "(F) implies neutral purity", is itself correct: (1)-(5) and (10)-(13).

C6. Corollary G-BN-N (record/library/gap-crux-after-bn-fable.md L113; definition of a_k in its Section 5) takes the same supremum over end slices. At N of physical size
    its hypothesis (H_N) should fail at large beta as well, on end slices with such patches at a fixed spacing. (Argued only.)
