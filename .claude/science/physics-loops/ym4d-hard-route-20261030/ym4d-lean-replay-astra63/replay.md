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

`build-transcript-split.log` finished with exit status 0.

### Separate kernel readback

The [auxiliary checker](recheck/KernelPass.lean) uses the pinned `Lean.Environment.replay` in a separate process, outside Lake. Its input is the raw `.olean` files and a dependency order. It builds a fresh base with `Lean.finalizeImport` at trust level zero, checks that requested targets are absent there, rejects project axiom or sorry declarations, and resubmits the safe declarations to the kernel. This is another data path to the same Lean kernel. Lean's replay API excludes unsafe and partial definitions and compares generated constructors and recursors. The log lists exclusions by name. A [first 100-file check](build-recheck-before-first100-3.log) completed with 4,764 entries and 9 exclusions. The two placeholder challenges are outside this proof check.

### Checking the import cache and build coverage

- The [coverage sample](build-coverage-sample-1.log) checked 1,000 compiler successes against their actual `.ilean` module names and imports, Lake output hashes, traces, C outputs and nonempty `.olean` files. The direct imports matched the corresponding source headers.
- To keep the memory and time cost of large imports manageable, I tested cold reads and changes in import order outside the release. [Driver 4](build-driver4-3.log) again matched all 17 reference outputs. For [driver 5](build-driver5-2.log) and [driver 6](build-driver6-4.log) I compared the cache directly with the installed `Lean.finalizeImport`. The test requires the same number of constants and indices, identical module indices for every key and the exact same `ConstantInfo` objects. The last test passed 23 complete table comparisons and 20 byte comparisons of all three file formats, including the original 14 direct compiler samples. All auxiliary experiments and failed attempts are in [the command transcript](commands.md).
- The [selected worker](build-worker-switch-6.log) uses [this Lean frontend](driver6/Driver.lean). It remaps retained constants to the current module order, removes departed modules, and resolves duplicate names in the current order. The cache retains no proofs from an earlier version of a file. This is a customized build invocation of the installed Lean libraries. A stock unmodified CLI run over the whole graph has not been performed.

The [later frontend test](build-driver7-2.log) recompiled 27 existing modules including ten with more than 10,000 transitive imports each. All 27 produced identical `.olean`, `.ilean` and C files to their respective earlier builds. The [worker selected at 20:07 UTC](build-worker-switch-7.log) also retains partial results of Lean's ordered simplifier and instance folds. [The Lean code](driver7/Driver.lean) uses only an identical ordered prefix of contributing modules for these two pure folds. It leaves the kernel and source proof commands unchanged. [Lake's parent memory samples](build-parent-memory.log) supplement the worker's RSS measurements.

Lake alternates branches with different import sets. [Driver 8](driver8/Driver.lean) keeps separate small and full-Mathlib index and frequency caches, with copy-on-write empty extension vectors. The [interleaved test](build-driver8-2.log) passed 29 `Lean.finalizeImport` comparisons and gave 26 byte-identical sets of module outputs, including the 14 direct samples. [Activation](build-worker-switch-8.log) was at 20:31 UTC.

### First unmodified build failure

At 20:50 UTC on Dec 15, the first default build encountered the following diagnostic in `YM.Planned.PrimaryIntegral295.Lumos.blaze`. This was before any edit. [The full invocation and output](build-before.log) start at line 5366. [The worker log](build-worker-before-1.log) records a peak of 5,205,999,616 bytes when the memory check terminated the process. The process had a 4,600 MiB limit and was over it at termination. Lake continued to work on independent modules.

```text
error: YM/Planned/PRIMARY_INTEGRAL_295/Lumos.lean:38:6: (kernel) excessive memory consumption detected
info: stdout:
Lean worker exited before completion


error: Lean exited with code 250
```

A [cold, single-threaded retry](build-low-Lumos-1.log) reduced startup RSS to 489 MiB. The same unmodified file still ran out of memory, overshooting the limit to 5,478,236,160 bytes at termination. I lowered the limit for the next probe to 4,100 MiB. A local [temporary file paging test](build-paging-io-test-1.log) verified all stored words after each of four writeback and readback passes.

The first [disk-backed attempt](build-paged-Lumos-1.log) stayed below the intended RSS cap but spent nearly all its time faulting pages from storage. It did not finish. A direct signal to the local trial process was denied by the sandbox. I interrupted its own terminal session (exit 130) and confirmed the trial had stopped. I kept the original Lake job running. The revised allocator writes dirty pages and remaps the same file offset so the OS can keep clean pages in the file cache. [Serial](build-paging-io-test-3.log) and [concurrent](build-paging-io-test-4.log) byte comparisons checked this operation. The temporary file is created inside the workspace and unlinked immediately after opening.

The [second paging trial](build-paged3-Lumos-1.log) still had 13.85 seconds user time versus 358.91 seconds system time. I interrupted this trial via its terminal (exit 130) and verified the worker was gone. [Private mapping test](build-paging-io-test-5.log) compared every byte from two writers across 12 remaps. A revised [local allocator](paged4/io.c) stops only its own mutators while it writes, reads back, compares and privately remaps populated 32 MiB blocks.
