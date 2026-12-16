# Round 38. What the 62 further statements suggest testing

16 December 2026 UTC. Exploratory research on normalized isotropic four-dimensional pure Wilson SU(2). The most direct new test for a hidden neutral direction is [WD38 (1)](wind38.md) together with [AR38 (1), (4)](artin38.md) and [MX38 (1)](mixed38.md). No positive lower spectral edge, complete matched continuum construction or unique vacuum is proved.

## Source coverage

The [Roelof van Dijk status](https://x.com/roelof_vandijk/status/2133296951106158694) was read through a [public mirror](https://teapawt.net/roelof_vandijk/status/2133296951106158694). Both links were followed to the [MIT further-theorems page](https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html) and [Andrew V. Sutherland's readable edition](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14). The latter was read directly at that revision. Its [README](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/README.md#further-theorems-in-the-source) distinguishes the additional results identified in the source from the 41 announced statements. The extra list and its standalone formulations are editorial selections. The attribution of the underlying work is Levent Alpöge, an anonymous collaborator and Claude. This edition is distinct from the original outline, the project-zeros files read earlier and OpenAI's arithmetic tensor work. See [sources37](sources37.md) for those separate proof passages and the earlier numerical lead.

The [index](INDEX38.tsv) lists the 62 entries in README order, with the declaration location and first listed project file relative to the pinned root. We read all 60 standalone statement files and the two additional conditional Artin declarations in their source. The index was checked against the fetched files. Selected proof passages, including line ranges and limits of interpretation, are recorded in the individual notes below. No full proof replay, formal Wilson check, dependency audit of every declaration, or byte comparison with the original release archives was performed. None of the Wilson deductions here uses the truth of a number-theoretic claim.

| Entries | What to keep track of in the proof | Wilson test and scope |
|---|---|---|
| 1–9, 28 | Height normalization before orbit counting, use of one common pair witnessing two dependencies | [DY38 §§3–5](dynamics38.md). Projective defects lose a common rate. A shared tilt can transfer a time-zero exclusion to up to four scalar field insertions under additional open relativistic matching hypotheses. |
| 10–22 | A single threshold, finite reference data, anchors kept through a change of coordinates | [AN38 §§1–4](anchors38.md). A based winding remains fixed during spatial averaging. In the CE37 joint limit adjoining the three static winding variables produces at least eight isometric copies of local time evolution with the same positive spectral support. |
| 23–26 | Recovery of positivity for signed orders in common representation data | [AR38 §5](artin38.md), [WD38](wind38.md), [MX38](mixed38.md). A single return law tests the character losses, with separate costs for even extremely unequal rates. Merely passing the tests is compatible with either neutral outcome. |
| 27 | Choice of regular charts, control of exceptional parts | [FR38](frames38.md). Largest minors and one-link conditional estimates bound the operator and log heat cost of deleting specified singular color frames, including on rare slow inputs. This resolves only that specific possible obstruction. |
| 29–36, 56–59 | Overlapping finite differences, reconstruction and polynomial exceptions | [FD38](finite38.md). Diagonal reflection tests the part of a several-time word shared across space. An open half-box heat assumption excludes common moving signals. Diffuse massless weight can survive. |
| 37–49 | Exceptional sets, interval scales and uniform control of the remainder | [SI38](sieve38.md). One set of exceptional positions works for every normalized wait on one slow input. The lowest overlap costs a logarithm. The required heat or information input is open. |
| 50–55, 60–62 | Complementary pairings, vanishing subsums and normalization in exceptional cases | [SU38 §§1–4](sums38.md). Gauge averaging removes a first-order change. Even fixed overlapping macroscopic rectangular networks lose stationary variance at the CE37 crossing under its stated inputs and observation scale. The denser crossing network escapes that estimate. |

## What would change the conclusion

For spatial side $n$, coupling $\beta\ge10^4 n$, spacing $a$, $ab\to\tau>0$ and $L=an\to\infty$, let $\Gamma$ be the neutral loss above constants for the normalized $b$-step transfer. If $\liminf\Gamma>0$, WD38 requires the largest of the seven leading charged losses to be at most $C\exp(-c\sqrt{\beta L})$. It requires the ninth loss, counting the vacuum first, to be within relative $O(1/(\beta L))$ of $\Gamma$. At $n/\beta\to0$ the based winding deficit must be at its ultraviolet order $n/\beta$ and the CE37 winding extension reduces exactly to eight copies. These necessary conditions are stronger than the prior polynomial upper bounds on those losses.

A lower bound for a leading loss with negative logarithm $o(\sqrt{\beta L})$, a deficit asymptotically larger than $n/\beta$, or an appropriate joint rate violation could force the neutral **cutoff** loss down. Even then it is essential to test which direction survives local matching. Conversely, estimating these windings alone cannot rule out a gapless local sector. The shared moving signal and normalized tiny-output tests show distinct ways information can be lost. The direct positive target is still a fixed physical loss after all waits on the entire vacuum complement, with the zero-energy subspace tested separately. Work on the [GA30 heat test](activation30.md#limits-and-discrimination), its exponent improvements and the matched multipoint reconstruction must continue on the same sequence. The controls leave open either physical outcome. The sampled observables and scaling regimes are model choices. No physical measurement is used as proof evidence.

## Reproduction and provenance

Continued directly from [82371ccd](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/82371ccdd0ea9029e46177a05aa77247dd953527), with the same branch and main-rules basis as [sources37](sources37.md). The model and effort of the dispatch-only launcher were unconfirmed. The actual research lead was lead37, explicitly selected OpenAI GPT-6.3 Astra at max in a fresh context. All further workers were explicitly selected with that same model and effort in fresh contexts. Dynamics38, anchors38, finite38, sieve38 and sums38 read source groups and developed tests. Fdcheck38, sicheck38 and dncheck38 challenged and extended those arguments. Lead37 handled the resolution and Artin groups, source index, integration, computation checks, writes and reporting. Archeck38, losscheck38 and wcheck38 challenged and extended the rate arguments. All are same-family, with no independent standing. The correction to the sampling calculation in FR38 specifies relative variance. The relative second moment is larger by one.

Run in this directory in Bash under the environment in sources37. The nine additional programs were compared against the logs, as were the thirteen earlier programs. They test finite identities, estimates and failure cases. They cannot certify a continuum inference.

~~~bash
set -eo pipefail
export OPENBLAS_NUM_THREADS=1
for file in frames38 anchors38 sieve38 finite38 sums38 dynamics38 artin38 wind38 mixed38
do
  log=$(echo "$file" | tr 'a-z' 'A-Z')
  python3 "$file.py" | diff -u "$log.txt" -
done
~~~
