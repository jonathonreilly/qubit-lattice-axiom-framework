# Round 323 handoff, 2 January 2027 UTC

OpenAI Codex. [Scope and source search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round323.md) at fde7679fe, starting lane 1bed478bec5343f2ef1067a773128dd49b8c98e0, main de138ed5e845d9bce916d6c91d4e20b413fc55f6. The provenance label was supplied by the owner. Exact runtime model and effort were not independently confirmed. No framework input. All original claims here are working arguments. Independent review, formal verification and the continuum goal remain open.

## Result to check

Take probability Haar, one cost $\beta(1-\operatorname{Tr}U_p/2)$ per elementary square, periodic isotropic four-dimensional SU(2), even spatial side $s$ in lattice units and the projected transfer divided by its own positive top eigenvalue. For fixed $0<\nu\le1/4$, the proposed bound in the window $\beta^{1.99}\le s\le\beta^{9/4-\nu}$ is
$$
     0<s E_\chi\le\beta^{-\nu+o(1)}
$$
in every nonempty character of the three spatial center flips. These are **upper** bounds on winding energies. They imply $Z_{s/2}\ge8-o(1)$ and ordinary purity at most $1/8+o(1)$. At $s=2t$, $4\mid t$, each [PB322](physical322.md) normalization and every integer lag $1\le l\le t/4$ then has $E_\mu\min(\log D_f,4)\ge 2$ eventually. This excludes the desired strict upper in that range. The [ordinary crossings](frontier142.md) have $\limsup_j \log b_j/\log(2j)\le4/9$ without assuming monotonicity in the coupling.

The proof path is short to state.

1. [ET323](electric323.md) at 5ba6f5da3a23551cb840c5beb5c2ba1cc854b7e3. Use §§2–3 for transport and weighted increments on the periodic trace. Use §9 for the single-rectangle estimate specialized from JP176i and PR176i. The trial on a grid, common row cutoff, stationary transfer and seven characters are in §§6–8. The cap comparison in §1 only needs the full normalized heat. The first powers reached $2.001$.
2. [MS323](scales323.md) at 966c90debd00c75f4aa4e242a9e0c57681927f7e. Repeat comparisons by reflection at each doubling. Restrict outer connectors to inward slabs while making comparisons. An extra independent point on each inner arm permits cancellation of its leading rotation. Two distant derivatives require keeping both adjacent factors at each affected joint together. A single short backup length reaches every fixed exponent below $15/7$ in the stated upper range.
3. [NF323](nested323.md) at f734fd6e43be5f81e2c7d96d352c1bc0a9c6b43e. Use MS §§1–6 for the estimates and the symmetric grid prescription of MS §7. At a fixed finite number of lengths, charge the baseline cost of each child to its parent. Attenuate only the top product. The expected loss needs no decorrelation of failures. This gives the window above, **excluding** its limiting power $9/4$.

A separate logarithmic obstruction in ET §1 uses the upper in [Yan Ru Pei, Theorem 1.1](https://hexagonmath.org/pdf/2701.01119v1#page=2) with the unverified Hypothesis 2.2, at the specified small physical sides. This premise enters none of the three polynomial calculations. A slow winding can disappear from the local algebra. These upper estimates do not refute a local gap, prove the required lower, or select a nontrivial limit.

## Challenges and failures

Three OpenAI Codex readers, same family, separate contexts, examined draft portions by read-only dispatch. The first covered the original strip construction assuming the rectangle input. The second covered the original winding through the single charge on the preceding inputs. The third reconstructed the reflected slabs and joint derivative bounds in MS §§2–6 on the indicated ET inputs. The final recursion and the seven-sector conclusion have no outside check. The scope of the original grid rectangle assertion was made explicit and the cost required on irregular pairs was specified. No verdict or standing follows.

[Electric controls](electric323.py) and [output](ELECTRIC323.txt) at 44aa40c05 include an enumerated projected circle with a negative twisted direction, a finite exponential feature, shared rail cancellation, the path schedule, a nine-state control of all three pins and the original powers. [Nested controls](nested323.py) and [output](NESTED323.txt) at f734fd6e4 include a matrix mutation keeping a stale endpoint, overlap counts, 512 joint patterns and rational powers. Omitting child counts underpays in 191 patterns. The controls passed. They are finite algebra, with no trajectory fits.

The documented Python 3.12 replay with --compare **exited 1**. It ran all 292 listed diagnostics to completion. At that point its inventory missed 1,664 top-level files including electric323.py. Fourteen of the 267 reports differed, six in Python version and eight in floating output. Used Python 3.12.8, SymPy 1.14.0, NumPy 2.3.5 and SciPy 1.17.0. The saved version headers say 3.12.16. Ran the 1,663 remaining top-level files and 178 nested files separately, all exit zero. The later nested323.py was run directly. No historical logs or replay lists were changed. The old brief builder is outside that suite. Jobs ran serially under the numeric lock with inherited niceness 10, one BLAS thread and a per-process memory watcher. No physics proof is certified by those runs.

## Next decision

Challenge the cancellations in MS (8)–(10), then NF (6) and (8)–(11) with all failures on one field. Varying only the transverse width cannot reduce both $WB/\beta^2$ and $W^2/(\beta B^2)$ at $W=\beta^{5/4}$ since their product with the first repeated is one. Any improvement along this route needs a new comparison or a gain on the differentiated runs. Even reaching higher polynomial powers would leave logarithmic running open. For the actual gap target keep the absolute upper at a sufficiently large fixed physical side on the same matched trajectory. Check survival of the total local words and an unselected simple vacuum separately. See [the active part](../../../../.claude/science/physics-loops/ym4d-gap-20261215/parts/gap.md).
