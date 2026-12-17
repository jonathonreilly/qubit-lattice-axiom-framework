# Round 56. What still passes between two sparse observations?

17 December 2026 UTC. [Input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/af17c6fcdba8e3d60a4d59c4f58b032f675482b7) · [prior search and first estimate](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round56.md) · [previous handoff](sources55.md) · [replayed revision](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/02142cafb0a031f122450bcb5417fac1824333a3). The working model is the ordinary pure four-dimensional isotropic Wilson SU(2) action, probability Haar and half trace. No empirical or framework premise. All mathematical estimates here are argued or open. No independent or formal standing. Neither this construction and gap nor the general Yang–Mills problem is solved.

## First attempt on resumption

Fix an integer $k$ **before** choosing the box. On an ordinary thermal circle of period $M$ and spatial side $n=2kM$ take two opposite short segments of length $L$ with the wall links of [SW56 §1](wall56.md), for example the same grid on each or two prescribed shifts. Observe two independent circles, randomly interchanging the second displayed segments by one fair sign. Let $\mathcal D$ be the expected squared posterior sign given only the four wall records, as in [BS56 (1)](bounded56.md). Seek, on the **same sequence used for matching**,
$$
    \limsup\mathcal D<\frac{2s}{(1+s)^2},\qquad
    s=44^{-1/k},\qquad aM\le D<\infty,\qquad a_*+b_*\to0 .
$$
For $k=2$ this asks for less than about $0.22769$ at $n=4M$. Do not substitute the law at a smaller side. [FI56 §1](fixed56.md) permits a bounded physical duration. [BS56 §5](bounded56.md) gives an alternative exponential target for growing durations. The short wall bounds allow, for example, $\log M\asymp\beta\to\infty$, $b\asymp\beta^{1/4-\varepsilon}$ on compatible multiples with $0<\varepsilon<1/4$, and $L$ a sufficiently large multiple of
$$
 b^2\log(2+\beta b)+b^{10}\log(2+\beta b)/\beta+b\log n .
$$
These choices test a possible scaling and do not establish it. Only a vanishing fraction of spacetime links is observed. Their number need not be smaller than one spatial row.

A concrete next route uses the two assignments of [SC56 §1](cost56.md). Condition the two arcs separately and compare their integrated seam weights for the two joins. For the displayed four records let $u,v$ be their two mean joining probabilities with the common tree factors removed. The straight and crossed open-arc partition products agree. Thus the squared posterior is $((u-v)/(u+v))^2$ under the **actual displayed law**. Seek a high-probability ratio bound there with the exceptional part charged by one. For instance if $|\log(u/v)|\le 4/5$ except with probability at most $1/16$, then
$$
       \mathcal D\le1/16+\tanh^2(2/5)<0.208
$$
and the $k=2$ margin holds. This is an open estimate. Comparing one raw assignment of missing links before integration is a serious obstruction. [MT56](menu56.md) gives a vanishing overlap even for a field-dependent choice from a large family of direct exchanges. It does not bound the marginal from below.

## Why the target is discriminating

* [BS56 §2](bounded56.md) switches both completions of every common record before taking the square root. A product of short circles then becomes two long circles conditional on shared labels. This controls all multiplicities. Replacing thermal by stationary probability in this bounded test can miss even a static limit of positive-entry rare bits. At bounded $aM$, a collapsing level defeats the seed. At side $2kM$ the oscillator at frequency $1/n$ alone gives excited heat $(e^{1/2}-1)^{-1}$ at $kM$. A positive fixed-energy bit passes at sufficiently long fixed duration. [FI56 §3](fixed56.md) shows why many fast modes can still spoil the reverse test at a shorter time.
* [OP56 §3](operator56.md) uses simultaneous witnesses on arbitrarily many disjoint arcs before taking a norm limit. It bounds the **whole** normalized transfer by a wall operator in norm, with an even Schatten comparison for all multiplicities. [ST56](stationary56.md) also recovers every ordered slow singular value between two true stationary records on possibly different grids, at arbitrary separation. Its chi-square test uses the unbounded density ratio. Bounds for a few functions of the records are insufficient.
* For the actual kernel estimates start at [WA56 §§2–5](wallalt56.md), including the tilted covariance proof and restoration of both mixed assignments. Negative curvature in §6 rules out omitting the correction. [WS56](wallstrip56.md) shortens the window via [WG56](wallgauge56.md)'s randomized gauge. The all-face exception test itself fails when $\beta=o(b^4\log b)$. To enlarge this range try allowing sparse defects **inside** the convex comparison. At all $\beta\ge2$ the less efficient [SW56](wall56.md) is available. The entropy swap originates in [XS56](swap56.md) after the [DS56](split56.md) split estimate and [CV56](critic56.md)'s hostile test. Soft duplication can preserve the complete slow spectrum despite individual color estimates.
* Under the enlargement and reflection inputs of [HD54](hard54.md), [PE55](period55.md) and [PB55 §5](pinned55.md), the fixed target gives lattice rate at least $(\log44-3.775)/(kM)$. Take volume first at each fixed coupling. Only with nontrivial matching of means and reflected Grams on the same total system and strong continuity does one obtain a simple vacuum and norm loss at least $1-\exp[-\tau(\log44-3.775)/(kD)]$ for every physical increment $\tau>0$, after arbitrary waits. No transfer through an unproved exchange of limits.

## Parallel obligations

[MA56](match56.md) and [MC56](matchcrit56.md) remove a constant harmonic field on the cited chart inputs. Check those dependencies separately. The illustrative bounded local algebra can have simple vacuum and a Gaussian packet with zero edge whose cutoff return ratio tends to one after every divergent physical wait. It is no substitute for the required construction. Guard against unbounded normalization of rare readings and match more than selected packets.

[TT56](tensor56.md) and [WT56](weighted56.md) give a weighted loss on one thermal sign law after a gapped rejection of an endpoint test. [EX56](external56.md) allows exceptional singular directions on interpolated bridges. [PE56](period56.md) uses one common Gaussian observation with fresh redraws and an explicit signed replication cost. [FH56](forest56.md) restores the torus holonomies in a small-coupling heat argument for $0<\beta<1/3$. It gives no large-coupling conclusion.

## Source checks and reproduction

Reused [the OpenAI reading](reading-openai.md) and [the Alpöge reading](reading-alpoge.md). They concern separate methods.

* Revisited the OpenAI primary LaTeX at d8a83e95f2784780115951f4e26343f0de305676 via the exact links in [FR55 §5](fresh55.md). Euclidean ew.tex 38–118 uses two restrictions to control copied and auxiliary labels. Arithmetic main.tex 432–520 needs a minor and divisibility hypotheses, and 6991–7140 uses independent words and a bijection. Adelic 1794–1838 separates simultaneous tests after integer replication. Simultaneous comparison 683–813 uses compatible restrictions, support and finite sums before the limit. Dedekind 444–512 and 6023–6160 retain the pad and one sector while comparing the changed minimizing clause. [TT56 §5](tensor56.md) and BS56 use actual probability weights and keep common labels through all comparisons. They import no arithmetic heights, rank count or zeta assertion.
* Read [Alpöge's remark](https://alpo.ge/remark.pdf), p. 1, p. 3 note 4 and p. 4 items 8–10, 12, 14–16. Multiplicity from iterated theta lifts incurs level and norm costs before common Bessel periods, seesaw and character averaging. Separately [PE56 §5](period56.md) links the December Alpöge–Anonymous–Claude source index, Sutherland report and project-zeros M71675 lines 18–48, M77734 lines 133–154 and M98999 lines 46–129. Those files were read on the **unofficial** Deicyde e4d4ff2f mirror, without archive equivalence or Lean replay. One candidate, a shared cutoff and the displacement error matter. Our common thermal observations likewise require separate conditional integrations and explicit costs. No number-theory claim is assumed.
* Additional locations and failed hypotheses are recorded in the individual notes, including the 2026 Wilson v5 line, tilt and force arguments in DS56, PE56 and FH56, the weighted covariance in WA56, weak Poincaré and projection methods in EX56, nested estimates in TT56 and the divergence calculation in MA56. No novelty claim.

Main rechecked at 8b11ae2bb95e641494fe75ed83d108ee712fa3a9. The lead and every research, proof, reading, computation, hostile review, writing, integration, GitHub, verification and report role were explicitly selected as OpenAI GPT-6.3 Astra at max effort with fresh contexts. Launcher model and effort unconfirmed, dispatch and relay only. One connector writer, fast-forward updates and readback. No local Git checkout or lab_ops preflight. All reviews are same-family.

At the replayed revision all twenty triples were read back, and the outputs matched byte for byte. Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0 were present. Reproduce from this directory with Bash.

~~~bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for n in bounded56 cost56 critic56 external56 fixed56 forest56 match56 matchcrit56 menu56 operator56 period56 split56 stationary56 swap56 tensor56 wall56 wallalt56 wallgauge56 wallstrip56 weighted56
do
  python3 -B "$n.py" | cmp - "${n^^}.txt"
done
~~~

Finite diagnostics only. Earlier test issues included an adjacent selection count in the split probe, a replay against a changing PE56 diagnostic, a misplaced endpoint factor in the ST56 probe, and a spurious normalization factor caught by the OP56 test. The affected cases were corrected and replayed. No critical-path item has independent closure.
