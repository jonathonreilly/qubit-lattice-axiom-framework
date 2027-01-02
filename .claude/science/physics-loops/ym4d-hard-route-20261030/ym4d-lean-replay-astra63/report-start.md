# Lean witness re-selection replay

I pinned [the release](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317) at `c1bb5a5566b2bad9d593980d470439f815895317` in `release/`. All project sources are under `release/lean/`. The local branch is `feature/witness-reselection`. The requested changes are recorded in [edits.patch](edits.patch).

## Reproduction record

The [command transcript](commands.md) includes the setup from the first action, source inspections, test attempts, and exact output or links to unabridged output files. It is split out here because it includes long source listings. The working directory for shell commands is the workspace root unless changed in the command. The Lean toolchain is the installed `leanprover--lean4---v4.32.0`. Its bin directory comes first on PATH. `REPLAY_ROOT` points at the workspace, `XDG_CACHE_HOME` at `_cache`, `MATHLIB_CACHE_DIR` at `_cache/mathlib` and `TMPDIR` at `_tmp/`.

- The [clone](build-clone.log) and [checkout](build-checkout.log) were followed by [verification of all 37,673 manifest entries](build-manifest.log). The manifest is at the repository root.
- The [locked packages](build-packages.log) include Mathlib `81a5d257c8e410db227a6665ed08f64fea08e997`. [Cache download](build-cache.log) unpacked the files. The timing utility failed a sandboxed system lookup. A [second cache check](build-cache-confirm.log) completed successfully.
- The four default targets cover 37,657 local modules. The proposed changes affect 18 modules and their reverse import closure contains 2,349 modules including those 18. See the [import graph summary](build-graph-before.log), [second count using per-module transitive bitsets](build-closure-count.log) and [downstream list](downstream-before.txt).
- Both Challenge modules contain an explicit `sorry` in the pinned source. The Solution modules declare the same names separately, so the checks for each Challenge and each Solution must run in separate environments. The two challenge statements stay unchanged.

## Unmodified release

```sh
cd release/lean && source "$REPLAY_ROOT/_out/env.sh" && lake --no-ansi build
```

[Lake transcript](build-before.log) · [Serial compiler invocations](build-usage.log) · [Compiler timing and RSS in MiB](build-worker-before-1.log)

The installed Lake did not expose a jobs flag. I set `LEAN_NUM_THREADS=1` for Lake and serialized compiler calls with a file lock. Lean has up to three internal threads and a 4,600 MiB memory limit. A [stock import probe](build-mathlib-probe.log) for the full Mathlib umbrella exceeded this limit. This was a separate probe. The first 424 project files used the installed compiler directly. Subsequent Lake invocations use a local serial frontend linked to that toolchain by its Lean compiler and `leanc`. It elaborates the commands, waits for the kernel results with kernel checks enabled, and writes Lean's module, index and C outputs. Its import cache is confined to one immutable build, with each header's own ordered import closure. The cache is drained between revisions. No release proof is substituted. The frontend and memory helper live outside the release.

- A diagnostic comparison initially found per-file suggestion indexes retained by the worker. Resetting the indexes gave [14 byte-for-byte agreements with the stock executable](build-driver-8.log) for all three output formats.
- [A larger test](build-driver2-3.log) matched 17 project modules and then exceeded the cap on a separate Mathlib stress case. The [next test](build-driver3-3.log) passed all 17 comparisons and the full-Mathlib stress case. It kept top-level name and constant headers together in memory and left the underlying declarations and proofs intact. The [switch](build-worker-switch-3.log) records the executable hash.
- I prepared the [seven-file candidates](build-candidates-2.log) and [calendar candidates](build-candidates-clock-1.log) outside the repository while the baseline ran. No candidate was installed before the baseline. The calendar proof retains the dependent indices via the prediction parameter of `engageWithCustodyFactor`. It uses `HEq` for the rolls and other fields whose types depend on earlier choices.
