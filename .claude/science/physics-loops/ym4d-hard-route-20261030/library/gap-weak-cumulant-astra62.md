## Repo search

**CITED.** At checkout `763c2d38a`, the target-specific prior note is absent. The November 8 digest covers main and PRs 10114, 10133, 10134 and 10141. I checked the nearest hits. Main's `out-lsc.md` 572–580 bounds a last-scale integral at an admitted coupling. PR 10141's `ag1.md` 1173–1194 needs the history estimates and threshold as inputs. Its `fp1.md` 142–168 and `tp1.md` 71–88, 342–358 treat flat fibres and free curvature. PR 10114's `RTARGET.md` 695–711 gives a covariance bound at the trivial background. Its `K4MATCH.md` 538–550 leaves interacting matching open. A search for the release's window and pair-tie identifiers in the YM4D research and soft-route paths, on those refs and PR 10144, found no match. Registry R12 asks for transport from order-one coupling. The related H-C4c entry concerns a remainder column. Neither owns this terminal pair. [Lead's search](prior/repo-search-2026-11-08.md) · [Registry](open-registry.md)

**CITED.** Row 1842 supplies the sharp cutoff for the old window and the obstruction at the step. Row 1839 gives the band in bare Wilson units. The present target is the two-source estimate in the pair calibration. I use the public text of Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, on Tadeusz Bałaban's method. The outline and CA-I downloaded at `31a47c543775` have the same Git blobs at `2bc0658f91d2`. Local `GapChain/Stage0.lean` 9–15 identifies the imported YM4 Lean release as `3932084a9b82`. [Row 1842](gap-weak-floor-astra62.md) · [Band ledger](gap-band-ledger-opus.md) · [Release import](../lean/gapchain/GapChain/Stage0.lean#L9-L15)

## Plan

1. Check the prior-work note, repository search, and open rows for overlap.
2. Read the floor result and band ledger. Locate the exact cumulant statement, bump geometry, and constants in the indexed sources and Lean release.
3. Derive and test a bound at the prescribed separation. Record each condition and the proof status of each step.
4. Compute the floor that the bound permits, state the remaining step hypothesis, and update the ladder.

## The pair that calibration reads

**CITED.** Write $G=g^{-2}$, $P=G+2B$ and $n=P^{1/95}$. At a passage of positive depth $K$, $G<x=x_K\le P$. For every torus of side $s\ge\exp((\log P)^3)$, the release takes a radial tent of support radius $99n/100$, flat to radius $99n/200$. The second tent is its translate by $7n/2$ on axis zero. Let $S$ be their Wilson Ursell function and $J$ their inverse-eighth kernel. The consumer uses a real $S$, $a=9/\pi^4$, $J\ge10^{-8}/16$, and
$$
|x^2 S-\alpha_K^2 aJ|\le C x^{-1/100}.
$$
Its response theorem gives $|\alpha_K-1|\le c x^{-1/2}$, with $c=6C_*/[(3/4)\,\mathrm{slopeConst}(L)]$. The proof then bounds $|\sqrt{aJ/S}/x-1|$. It uses only two insertions and the given two tents. [Shapes](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/ParameterData/ShapesOfAPair.lean#L6-L14) · [Consumer](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/TotalDensitiesGiveASystem/TheTieOfThePairsToTheMeasureProof.lean#L248-L318)

