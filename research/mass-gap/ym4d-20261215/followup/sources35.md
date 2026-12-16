# Round 35. Discrimination, sources and next tests

16 December 2026 UTC. Isotropic pure Wilson SU(2) in four dimensions. These are working derivations with named inputs. There is no independent verification, formal verification, solution or novelty claim.

## What the tests can exclude

On the normalized transfer write $T=ab$ for a physical waiting time. For a positive self-adjoint semigroup with generator $H$ on a specified limiting space, a bound $H|_{\Omega^\perp}\ge m>0$ would imply
$$
 \langle v,e^{-(T+D)H}v\rangle\le e^{-mD}\langle v,e^{-TH}v\rangle
 \quad (v\perp\Omega,\ T\ge0,\ D>0).
$$
Already at one fixed $D>0$, any common factor below one valid for every such vector at a fixed finite $T$ rules out spectral support below the corresponding exponent by testing a spectral subinterval. This includes a second zero mode. A signal decreasing like $T^{-5}$ can decay by a factor of 32 on doubling and have ratio tending to one for fixed $D$. A constant in front of the desired exponential, or eventual decay for a selected set of readings, must therefore be handled with the quantifiers in view.

1. [PH35](physical35.md) attacks the full trace at a physical period. A negative exponent in (7) is sufficient on the entire varying cutoff complement. In the wider domains (8) forces many distinct unmatched Fisher zeros on the same sequence as [MC35](matching35.md). A naive elimination of all the zeros cannot give that proof. First priority is a bound on the signed zero contributions at critical width, with the early-zero cost in (1a) included. Alternatively attack the physical pressure without analytic continuation.
2. [QC35](coding35.md) and [LI35](locality35.md) show how local positive energies force pressure. At $T\sim C\log L$ log heat at most $L^{\delta+o(1)}$, $0\le\delta<3$, suffices to exclude $(0,(3-\delta)/C)$ under the stated matching, locality and coverage. The finite ensemble estimate in QC35 also exposes the two commutators for which a direct cutoff bound would be useful. [TP35](theta35.md) controls the remaining error on removing a sparse predictor but does not eliminate that predictor. [GI35](geom35.md) gives a coarser information test and a direct massless violation. The one-string comparison at the end of GI35 §2 uses the same small $m\theta^2/M$ regime as the preceding estimate. Neither test rules out an unseen sector. On the fixed-torus route take the cutoff limit first and only then let the physical torus grow. A bound available only along a joint sequence needs its own justification.
3. [MC35](matching35.md) gives a nonzero reflected norm with the specified imported hypotheses. It treats selection of time-ergodic components, and separately the transverse consequence of the stronger [GA30](activation30.md) hypothesis. The phase decomposition alone does not identify the full local algebra or show that the original mixture has one vacuum. One needs a common matched construction on which the physical upper estimate actually holds.
4. [SC35](contraction35.md) shows the obstruction to conditioning uniformly on sparse pins and tests a specific witness on removing those pins. [DG35](degree35.md) and [SM35](smoothing35.md) exclude high-order readings from having large slow projection on explicit graphs, even in the actual normalized slice norm. Their orthogonality conditions differ. Test the exceptional low-degree readings and the invisible complement next. Suppressing high-degree readings alone is compatible with a gapless factor. For a simple control take a fair extra sign with per-step correlation $e^{-a/L^2}$, independent of the graph and of the original chain. It survives with ratio $e^{-D/L^2}$ on the extra factor while the graph conclusions persist. This is a comparison model only.

## Readings and checks

The ongoing [OpenAI](reading-openai.md), [Alpöge](reading-alpoge.md) and [round 34](sources34.md) records are reused. [GI35 §4](geom35.md) pins the new readings of Euclidean, arithmetic, adelic, simultaneous and Dedekind sources at openai/math d8a83e95f2784780115951f4e26343f0de305676, with locations and limitations. [TP35 §4](theta35.md) separates the original November outline, including the iterated lifts, multiplicity and common-period step, from the December Alpöge–Anonymous–Claude material. The latter used the MIT index and verification pages and an unofficial source mirror at e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92 for M62381, M98999 and M77734. No comparison with the fourteen source archives or Lean replay. No number-theory conclusion is an input.

The individual notes give the additional searches, statements, hypotheses and actual adaptations. They include recent work on sparse conditioning and functional localization in SC35, anisotropic gauge theory in PH35, separate strong-coupling and Higgs limits in MC35, local positive-energy detectors and quantum information in QC35 and low coordinate degree in DG35. All replication and conditioning arguments use the indicated joint law. There is no assumption of fresh independent fields at spatially translated sites.

The lead started from 05464a7ddeedf67555cbdf8a58310850cfff09bb via GitHub and read the live goal, part, research record and evidence. Main rules, settings, research scope and procedure were checked at 8b11ae2bb95e641494fe75ed83d108ee712fa3a9. The launcher had unconfirmed effort and only dispatched and relayed. The research lead and eight fresh workers were explicitly selected as OpenAI GPT-6.3 Astra at max. Five parallel probes covered physical heat, contraction, matching and the two separate arithmetic sources. Three additional probes tested PH35 and SC35, checked the quantum and information arguments, and checked DG35 and developed SM35. All reviews are same-family and selective. The shared scratch area supplied no Git worktree or local lab_ops. One writer integrated by the branch connector.

To replay the small diagnostics in this directory with Python and NumPy, use

```bash
export OPENBLAS_NUM_THREADS=1
for name in theta35 locality35 matching35 physical35 contraction35 geom35 coding35 degree35 smoothing35
do
    python3 "$name.py" | diff -u "${name^^}.txt" - || exit 1
done
```

All nine outputs were reproduced in the integration environment. Floating-point last digits can depend on the numerical libraries. During test development the LI35 zero-frequency commutator check was corrected to use the raw sum before Fourier weighting. The DG35 strict comparisons were corrected for the terminal parity channel, whose sole remaining squared parity is identically one, so both bounds there attain equality. Finite checks test the identities and obstructions indicated in the notes. They supply no continuum estimates.
