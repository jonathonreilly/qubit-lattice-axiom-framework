# Repo search

Research note for FINISH row 1974 at `cb92ebdd6`. The target-specific prior
note is absent at this pin. The lead's November 8 digest covers main and PRs
10114, 10133, 10134 and 10141. Its nearest named transfer result concerns one
Wilson-loop correlation at one time step. Row 1968 gives the positive erasure
and leaves its marked-cut estimate (14) open. Row 1971 checks row 1968.

The first question is whether the good and bad histories in (14) can give
more information than their sum. The second is whether the prescribed
marking lets one control either term directly for the Wilson law.

**CITED.** I checked PR 10114, `MASS_GAP_LOCAL_BLOCK_ASTRA.md` 106–169
(one positive one-step correlation), PR 10133, `MASS_GAP_CROSSOVER_REDUCTION.md`
77–86 (open decay estimate), and PR 10134, `mass-gap-interface.md` I1–I4
(nonzero excitation). PR 10141, `research/ym4d/library/fp1.md` 303–311,
controls a classical block field by its curl. On main, row 697,
`research/mass-gap/library/gap-crux-restate.md` 90–106, controls a spectral
tail by a **cubic** pressure defect. The companion `gap-phys-seed.md`
115–128 gives a necessary size for a physical seed. These hits concern
different estimates. Row 1151 supplies the diagram expansion. Row 1689
supplies the projector variance argument. FINISH, the library, the registry
(including TWO-PER and WMIX-SLICE), and the Lean tree lead to row 1968 for
this particular update. The ladder and the November 30 band ledger still
list open physical-scale estimates. [Row 1968, (1)–(16)](gap-direction-astra62.md)
· [Purity card](gap-purity-crux-card.md) · [Registry](open-registry.md)
· [Band ledger](gap-band-ledger-opus.md) · [SU(2) ladder](ladders/SU2.md)

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as authors
of their text, give the Wilson transfer construction. Their outline
588–599 and 31871–31882 distinguishes polynomial decay from spectral
exclusion. Complete account I, 3204–3222, says “no mass gap is asserted.”
The local classical estimates of items 4.12–4.19 have a different domain.
Credit Tadeusz Bałaban for the ultraviolet method. No infrared bound from
his papers enters here. [Outline index](sa-index/chunk-01.md)
· [Obligations](sa-index/obligations.md) · [Account index](sa-index/ca-4.12-4.19/README.md)
· [Outline](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L31871)
· [Complete account I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L3204)

## The part of the block gap fixed exactly by each success

**PROVED by hand, using the marked operator in row 1968.** Work on one of
its finite cubes with positive good-pattern mass. Write $b=n/2$. A
success at centre $j$ leaves 64 equally likely choices of central
pairings. Given the other data, all 64 give the same midpoint ray. On
the subspace of functions with zero mean given the data with these
choices removed, the exact optimal Poincaré constant is $b^3/n^3=1/8$.
This applies with all the successes present at once.

Here are the details. In row 1968 the support of a success consists of
completed families. Within each family $P_j=c_j|h\rangle\langle h|$,
where $h=b_0\otimes b_0$ and $b_0$ has eight nonzero entries, all of
modulus $1/\sqrt8$. The two sextets are distinguished by their edge-copy
labels. The old pairs are part of the family. $c_j$ is constant within
it. Acting on an allowed basis label, $P_j^{1/2}$ therefore returns a
fixed vector times an entry of modulus $1/8$. Different choices change
only its sign. All other patch factors commute and use disjoint data.
The final linear map $T_0^sV$ preserves proportionality, including
possible zero columns. Dropping a zero column drops its whole family.
The event $G$ reads only the flags. After conditioning on $G$ the
64 choices are still uniform, independent over successful centres
given the remaining data. Their individual values do not change $R$.

Call the remaining data $B$. This keeps each flag, every count, every
pairing at failures, and the old pairs at successes. Identify the 64
choices with the group of six binary digits by a fixed local enumeration.
Let this group at $j$ translate the six digits when $F_j=1$ and act
trivially when $F_j=0$. These maps preserve the marked probability.
For each translated cube $C$ they preserve the exterior sigma-field
as a sigma-field. If the centre is outside $C$, both its flag and its
pairing are read there, so the translation is known from exterior
data. If the centre is inside $C$, the translation fixes the exterior
pointwise, also when its flag is retained at a crossing patch.
Conditional expectation $E_C$ given the exterior thus commutes with
every translation.

Decompose $L^2(\pi_G)$ into characters of the finite product of these
groups. This follows by averaging against the signs of each character.
Their sums vanish in pairs for distinct characters, and summing all
character projections returns the identity. The trivial component is
exactly the space of functions of $B$. If a character is nontrivial
at $j$ and $C$ contains $j$, $E_C$ annihilates its component. In fact
a translation with character $-1$ fixes the exterior. For other cubes
$E_C$ is an orthogonal projection. Exactly $b^3$ of the $n^3$ translates
contain $j$. Hence $I-Q_G$, with $Q_G=\mathbb E_C E_C$, has quadratic
form at least $1/8$ times the squared norm on every nontrivial component.

The bound is attained. Some $j$ has $\Pr(F_j=1\mid G)>0$ when every good
pattern has a success. Take one nontrivial binary character at that $j$
times $\mathbf1_{F_j=1}$, extended by zero at failure. It has mean zero.
For $j\notin C$ the exterior reads the function. For $j\in C$ its
conditional mean is zero. Its eigenvalue for $I-Q_G$ is exactly $1/8$.
This also proves that the second bound of (14) requires $D_G\le1/32$.

Write $g_B$ for the best Poincaré constant on nonconstant functions of
$B$ (infinite for a constant-only space). For these functions the
exterior condition can discard the binary digits it sees. Indeed it
sees a digit only at an exterior centre whose success flag it also
sees. Given the other data that digit is independent and uniform.
Consequently the optimal constant for the full chain is exactly
$\min(g_B,1/8)$. The ray cost $D_G$ is unchanged on deleting the digits.
This proves the first bound on an explicit subspace of the actual
calibrated law. All possible slower modes belong to the remaining data.
