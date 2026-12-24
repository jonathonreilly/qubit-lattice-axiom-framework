# Sheet 4: the sign of the finite-size shift of the mean plaquette

Output folder: `work/pass2/attack/item4/`

Setting. SU(2) Wilson action, u_n(b) = mean of 1 - (1/2) tr U_p on the periodic n^4 lattice at coupling b.
Source: leaf M3-C1 (SIGN) in `record/library/gap-crux-skeleton-combined.md` (row 2048), L777-784, with the discussion at L425-440 and the drafts it cites (`gap-crux-sketch-fable.md`, row 2043);
related: (MONO-Delta) of row 720.

Statement. u_(qn)(b) >= u_n(b) for q = 2 (and other factors), for every late cutoff K, every b in [beta_K, beta_(K+1)], and every n at or above a fixed physical size.

Proposed step. Prove this sign, by an exact comparison of one local mean on two tori. With the checked ultraviolet bound (row 2299) it would bound Phi at every larger physical size, uniformly in the cutoff.

Claimed use. It is strictly weaker than the seed, and it would remove one of the two alternatives (growth of Phi) that the seed has to exclude.
