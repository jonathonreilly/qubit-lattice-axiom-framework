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

The [private allocator trial](build-paged4-Lumos-1.log) got further in the unchanged file. At 21:23 UTC, a measurement using `proc_pid_rusage`, including compressed allocations, revealed a large discrepancy. Both measurements are in [the transcript](commands.md).

```text
Trial 84220 MiB 2914 user/sys CPU seconds [39.0, 105.08] faults/pageins 27050873 1167395
RSS and physical footprint MiB 2914 9575 virtual MiB 449321
```

I interrupted this trial immediately on detecting that the broader footprint exceeded 6 GB (terminal exit 130), verified that it was gone and added [footprint measurements](measures.py) for the normal compiler. The earlier measurements using just RSS and Lean's memory limit cannot establish compliance under the broader measure. No output from an interrupted attempt is used as a successful compilation. A separate [term scanner](recheck/Scan.lean) checks project declaration types and bodies directly for placeholders in addition to the compiler warnings and the axiom reports.

I tested and enabled [a process budget guard](guard.c) for normal Lake work, with Lean's own cap lowered to 4,400 MiB. Its [four output comparisons](build-driver9-2.log) passed. [Another allocator trial](build-paged5-Lumos-1.log) recorded peaks of 3,815 MiB RSS and 3,419 MiB process footprint up to the last periodic report. Machine-wide compression still increased rapidly. I stopped it (exit 130) as progress dropped to 0.08 seconds of user CPU in 12 seconds. [A small writeback experiment](build-pressure-5d.log) showed allocations released only on final unmapping. I switched to [isolated temporary mappings](paged7/io.c) and added a further check of machine-wide anonymous and compressed memory growth. [The small repeat test](build-pressure-7b.log) and [a byte check with two writers](build-paging-io-test-9.log) passed. These experiments did not change any release files.

The guards ended [trial 7](build-paged7-Lumos-1.log) at 4,538 MiB RSS and 4,507 MiB footprint (exit 88) and [trial 8](build-paged8-Lumos-1.log) after 707.832 seconds at 2,414 MiB of machine-wide compressor growth (exit 89). I abandoned the disk-backed heap. None of these trials supplied build outputs.

I isolated expensive definitional-equality checks outside the release. [Diagnostic probes](build-driver9-Lumos-facts1.log) timed out twice at `whnf` with a deliberately reduced heartbeat cap. Lean printed messages for the failed test names as well. Those messages do not establish theorems. Experiments changing the order on a few other names, or across all definitions, did not complete successfully. See [the transcript](commands.md) and `build-order*.log`.

The [first successful kernel run](build-order2-Lumos-2.log) on this source used a broad set of unfolding priorities. It then exited 1 on a file comparison because no previous Lumos.olean existed. I [preserved those outputs](build-order2-artifacts.log) for comparison. The [readback program](isolate/Isolate.lean) reads those five raw proofs, rejects placeholders, and resubmits them to the installed kernel in a separate environment with trust level zero. Earlier narrowing attempts [1](build-isolate-search-1.log) and [2](build-isolate-search-2.log) had problems with the cumulative heartbeat count and memory. [Attempt 3](build-isolate-search-3.log) uses a fresh thread per serial test. It narrowed the 1,864 candidates to two. Omitting either hit the test cap. With both, all five passed again with no heartbeat limit.

The [single-file frontend](loworder/Driver.lean) changes only the in-memory `ReducibilityHints` fields for two definitions before assembling the input environment. Lean 4.32.0 documents their role in `src/lean/Lean/Declaration.lean:17–43`. The type and body pointers are checked for identity. This is a change to the kernel's choice of which definition to unfold first. No installed library, dependency file, theorem type, proof term or kernel binary was edited. The special frontend rejects other module names. Later imports use the original dependencies. [Lake worker log](build-memory-retry-20261215-170517-935898.log). The hash comparison below is against the first successful probe. There was no stock output to compare for this particular module.

### Single-file comparison using two reduction hints

```sh
export LEAN_PATH=$(cat _out/lean-path.txt) && cd release/lean && REPLAY_COMPARE=1 LEAN_NUM_THREADS=2 python3 "$REPLAY_ROOT/_out/solo.py" "$REPLAY_ROOT/_out/loworder/Driver" YM/Planned/PRIMARY_INTEGRAL_295/Lumos
```

[Full output](build-loworder-Lumos-1.log)

`build-loworder-Lumos-1.log` finished with exit status 0.

The original Lake run had already failed at this module. I drained the worker at a module boundary and interrupted Lake (exit 130) to retry the unchanged module.

```sh
cd 'release/lean' && source "$REPLAY_ROOT/_out/env.sh" && lake --no-ansi build YM.Planned.PRIMARY_INTEGRAL_295.Lumos
```

[Full output](build-before-Lumos.log)

`build-before-Lumos.log` finished with exit status 0.



```text
$ vm_stat | head -n 8
Mach Virtual Memory Statistics: (page size of 16384 bytes)
Pages free:                                    59031.
Pages active:                                 354359.
Pages inactive:                               342781.
Pages speculative:                             19232.
Pages throttled:                                   0.
Pages wired down:                             166146.
Pages purgeable:                                1726.

[exit 0]
```



```text
$ uptime
17:05  1 user, load averages: 2.09 4.30 4.26

[exit 0]
```



```text
$ rg -n 'unfolding order:|checked with|kernel \(|::replay-exit|Process exit' _out/build-memory-retry-*.log
6:unfolding order: ContinuousLinearMap.opNorm regular 9 -> abbrev, same type and value pointers
7:unfolding order: ContinuousLinearMap.flip regular 23 -> abbrev, same type and value pointers
11:checked with Lean.finalizeImport: 853571 indices, 467187 constants
25:kernel (5 constants) Δ=3461ms rss=2556 peak=3099
30:::replay-exit 0
32:Process exit 0 resource.struct_rusage(ru_utime=3.226366, ru_stime=0.7587039999999999, ru_maxrss=3249717248, ru_ixrss=0, ru_idrss=0, ru_isrss=0, ru_minflt=375380, ru_majflt=0, ru_nswap=0, ru_inblock=0, ru_oublock=0, ru_msgsnd=0, ru_msgrcv=0, ru_nsignals=0, ru_nvcsw=676, ru_nivcsw=1360)

[exit 0]
```



```text
$ python3 - <<'PY'
from pathlib import Path
from hashlib import sha256
root=Path("release/lean/.lake/build")
for suffix,folder in (("olean","lib/lean"),("ilean","lib/lean"),("c","ir")):
 a=root/folder/("YM/Planned/PRIMARY_INTEGRAL_295/Lumos."+suffix)
 b=Path("_tmp/lumos-comparison/probe."+suffix)
 print(sha256(a.read_bytes()).hexdigest(),str(a))
 print(sha256(b.read_bytes()).hexdigest(),str(b))
 assert a.read_bytes()==b.read_bytes()
PY
595d63c7fe98df1e9d9d817a4eedac20abdbb4f923eee5d51a72ba314a492165 release/lean/.lake/build/lib/lean/YM/Planned/PRIMARY_INTEGRAL_295/Lumos.olean
595d63c7fe98df1e9d9d817a4eedac20abdbb4f923eee5d51a72ba314a492165 _tmp/lumos-comparison/probe.olean
4888b9a8ad5ca06db588fad7e588735eba8c5caff093919d62ddd8971f1dbfc0 release/lean/.lake/build/lib/lean/YM/Planned/PRIMARY_INTEGRAL_295/Lumos.ilean
4888b9a8ad5ca06db588fad7e588735eba8c5caff093919d62ddd8971f1dbfc0 _tmp/lumos-comparison/probe.ilean
f886140bcf883793361a93e7227c25c16533543627b1ab7aa2eebf08cf94a5d7 release/lean/.lake/build/ir/YM/Planned/PRIMARY_INTEGRAL_295/Lumos.c
f886140bcf883793361a93e7227c25c16533543627b1ab7aa2eebf08cf94a5d7 _tmp/lumos-comparison/probe.c

[exit 0]
```

Resumed all four default targets, still at the unmodified release.

```sh
cd 'release/lean' && source "$REPLAY_ROOT/_out/env.sh" && lake --no-ansi build
```

[Full output](build-before-retry-1.log)

### Checking the cost of the editor index

The [timing probe](build-profile-standard1.log) first compared sources by relative path. The eighth file's .olean differed by 80 bytes. The probe had used a relative path for a warning where Lake used an absolute path. Its .ilean and C files matched. Repeating with the same path as Lake reproduced all three outputs exactly, including that module. The [first run of the revised frontend](build-driver10-4.log) passed 22 comparisons before the import guard refused to recompile an already-imported module. The remaining [three comparisons in a fresh process](build-driver10-5.log) passed, including three full table checks. Driver 10 was selected at 22:11 UTC.

The [revised Lean frontend](driver10/Driver.lean) looks up the module before projecting the module name when producing editor references. This change is downstream of kernel checking and .olean generation. On the seven modules compared successfully in both tests, the mean time to collect references fell from about 418 ms to 16 ms. The lookup agrees with Lean's original function by a kernel-checked proof. Early attempts needed a visible function body and a conversion from ModuleIdx to Nat. The [first](build-driver10-1.log) and [second](build-driver10-2.log) failed diagnostic scripts produced the following output respectively. These were both failed compilations of the external helper.

```text
'_private.Driver.0.Lean.Server.replayModuleEq' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'_private.Driver.0.Lean.Server.replayModuleEq' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
```

[Successful helper compilation](build-driver10-3.log)

```text
'_private.Driver.0.Lean.Server.replayModuleEq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[Driver 11](driver11/Driver.lean) schedules the independent simplifier and instance folds within one compilation. It checks the identity of the ordered input vectors and installs the results in the original order. The worker still accepts only one Lean source at a time. All [25 file comparisons](build-driver11-2.log) passed before [selection](build-worker-switch-11.log). The lookup equality in this build printed the following [output](build-driver11-1.log).

```text
'_private.Driver.0.Lean.Server.replayModuleEq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Checking references in serialized proof terms.

```sh
export LEAN_PATH=$(cat _out/lean-path.txt) && cd release/lean && LEAN_NUM_THREADS=1 python3 "$REPLAY_ROOT/_out/solo.py" "$REPLAY_ROOT/_out/recheck/AxiomWalk" ../../_out/recheck/before-smoke-{deps,project,required}.list
```

[Full output](build-walk-before-smoke-1.log)

`build-walk-before-smoke-1.log` finished with exit status 0.

[The raw dependency walk](recheck/AxiomWalk.lean) loads the compiled types and values with extension data removed and builds a graph of the constants actually referenced. This is separate from the precomputed per-module lists used by Lean 4.32.0's `#print axioms`. On the first available release example it visited 36,043 declarations and 1,040,723 edges. [The comparison](build-validate-smoke-1.log) with its release trace passed.

The [name-probe syntax test](build-name-probe-2.log) uses only `import Lean`, so its messages carry no evidence about the release. The first attempt ran out of memory at a 640 MiB limit. I retested in a drained worker with a higher limit. The actual absence check is [WitnessBefore.lean](audits/WitnessBefore.lean), importing the unmodified matching solution.

After about 5,400 project files I measured higher retained memory between compilations. The [allocator instrumentation](driver12/pages.c) calls mimalloc's free-memory collection function after the first file and every 40 files and logs the measured effects. The [build](build-driver12-1.log) checks that the Lean source and generated C are unchanged from driver 11. [Three further comparisons](build-driver12-2.log) were byte-identical before the switch at 22:36 UTC.

On larger closures the compiler was repeatedly evicting all file pages without reaching its low memory target. [Driver 13](driver13/pages.c) leaves more of the read-only data resident between steps, retaining the same process cap and kernel. [The build](build-driver13-1.log) verified that the Lean and generated C code were identical to driver 11. [Nine further comparisons](build-driver13-2.log) passed before selection.

[Driver 14](driver14/Driver.lean) caches JSON decoding by the exact bytes of each setup entry and builds a fresh artifact map for each module. This avoids decoding the same long file paths repeatedly. The [helper](driver14/split.c) falls back to Lean's ordinary reader on unsupported JSON layouts. [Two decodes for each of 11 large setup files](build-json-bench-2.log) matched the installed reader. [Ten more setup comparisons and ten byte comparisons](build-driver14-2.log) passed before selection at 23:13 UTC. The [helper build](build-driver14-1.log) printed the following.

```text
'_private.Driver.0.Lean.Server.replayModuleEq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The memory guard stopped a warm pass on `YM.RG08.Fete.Olds`. The [fresh retry](build-memory-retry-20261215-185648-676740.log) used the same unmodified source, setup and kernel. Lake accepted the result.

```text
budget guard RSS 3983 footprint 4511 MiB
✔ [16228/16290] Built YM.RG08.Fete.Olds (128s)
```

[Driver 15](driver15/Driver.lean) prepares two independent arrays for the same Lean invocation while reconstructing the import maps. It joins the tasks before any eviction. It shares an array only after verifying identity of every server and main input. It copies the header of a public module to keep its flag local and interns module keys. The [comparison](build-driver15-4.log) verified all table entries against Lean.finalizeImport, compared the setup with Lean's installed reader, and matched each .olean, .ilean and .c file byte for byte on 15 modules. Selected on 2026-12-16 at 00:02 UTC. The [first](build-driver15-1.log) and [second](build-driver15-2.log) harness compilations needed a type annotation and a binder rename. The [third](build-driver15-3.log) passed. Their helper theorem outputs follow in order.

```text
Driver.lean:604:26: error(lean.invalidField): Invalid field notation: Type of
  mod
is not known; cannot resolve field `serverData?`
'_private.Driver.0.Lean.Server.replayModuleEq' depends on axioms: [propext, Classical.choice, Quot.sound]
Driver.lean:110:11: error: mutable variable `dict` cannot be shadowed
'_private.Driver.0.Lean.Server.replayModuleEq' depends on axioms: [propext, Classical.choice, Quot.sound]
'_private.Driver.0.Lean.Server.replayModuleEq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[Driver 16](driver16/pages.c) uses mimalloc's direct OS allocation option for future segments and records its commit sizes. This is local to one process. [The build](build-driver16-1.log) compared the Lean sources and generated C byte for byte with driver 15. [Five additional module comparisons](build-driver16-2.log) passed before the switch at 00:44 UTC.

```text
'_private.Driver.0.Lean.Server.replayModuleEq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The alternate allocator caused repeated memory-guard stops in warm runs. I reverted the local process option and kept the verified Lean compiler.

```sh
python3 _out/solo.py python3 _out/switch.py driver15
```

[Full output](build-return-driver15-1.log)

`build-return-driver15-1.log` finished with exit status 0.
The independent OS footprint guard, which continued to work, stopped the alternate allocator on 11 files. Its own allocator commit counter also wrapped. I excluded that counter as evidence and restored driver 15. Each failed pass exited 88 and the unchanged source passed in a fresh process. Here are the exact Lake lines and individual logs.

[Retry log](build-memory-retry-20261215-194742-841930.log)

```text
⚠ [16812/16837] Built YM.FullVolume.Relay.Anchors (57s)
```

[Retry log](build-memory-retry-20261215-195319-657779.log)

```text
✔ [16856/16859] Built YM.FullVolume.Fares.Fio (49s)
```

[Retry log](build-memory-retry-20261215-195714-857802.log)

```text
✔ [16897/16934] Built YM.RG12.Shadows.Fare (51s)
```

[Retry log](build-memory-retry-20261215-195937-830141.log)

```text
✔ [16937/16945] Built YM.RG12.Shadows.Team (55s)
```

[Retry log](build-memory-retry-20261215-200250-797107.log)

```text
✔ [17003/17027] Built YM.Frontier6.Multi.Scene.Botan (38s)
```

[Retry log](build-memory-retry-20261215-200443-229502.log)

```text
✔ [17033/17054] Built YM.Frontier6.Multi.Bonds.With (38s)
```

[Retry log](build-memory-retry-20261215-200638-247976.log)

```text
✔ [17072/17087] Built YM.Frontier6.Exact.AnchorDual (36s)
```

[Retry log](build-memory-retry-20261215-200830-493554.log)

```text
✔ [17112/17224] Built YM.Frontier6.Multi.Diff.Perturb (42s)
```

[Retry log](build-memory-retry-20261215-201052-247656.log)

```text
✔ [17150/17244] Built YM.OPE.Log.Silken (35s)
```

[Retry log](build-memory-retry-20261215-201246-185755.log)

```text
✔ [17180/17263] Built YM.OPE.Log.Spill (38s)
```

[Retry log](build-memory-retry-20261215-201442-714792.log)

```text
⚠ [17216/17279] Built YM.Frontier6.Bouquet.Truth.Worship (37s)
```


From 01:18 UTC the [local forwarding client](client/launch.c) runs the same locked compiler and passes Lean messages through. It avoids launching the Python interpreter for ordinary successful commands. [The isolated test](build-client-2.log) compared actual messages and outputs for a valid file and an intentional type error outside the release. Both exit codes and all bytes matched. The existing Python client still handles control commands and [its retry functions](client/finish.py) handle any nonzero result. [Installation receipt](build-client-3.log).

The cold retry started at 497 MiB and ran out of memory as well. The next isolated trial passed with one in-memory unfolding hint for List.foldr. I interrupted the failed default build at a module boundary for this retry of the same source.

```sh
cd 'release/lean' && source "$REPLAY_ROOT/_out/env.sh" && lake --no-ansi build YM.RG08.Bands.Crest
```

[Full output](build-before-Crest.log)

`build-before-Crest.log` finished with exit status 0.

Resuming all four unmodified default targets after Lake accepted Crest.

```sh
cd 'release/lean' && source "$REPLAY_ROOT/_out/env.sh" && lake --no-ansi build
```

[Full output](build-before-retry-2.log)

The [ordinary retry](build-memory-retry-20261215-204341-004882.log) and [cold single-threaded retry](build-cold-Crest-1.log) did not pass. The [isolated trial](build-hint-Crest2.log) and [Lake invocation](build-memory-retry-20261215-204742-277530.log) used only the List.foldr hint in the fresh process for this one file. I checked identical types and values by pointer, all import table entries through Lean.finalizeImport, and binary outputs against the trial. The interrupted [default target run](build-before-retry-1.log) returned exit 1 after the interrupt at the [locked boundary](build-lock-Crest.log). The terminal printed `^C`.

```text
$ python3 - <<'PY'
from pathlib import Path
import hashlib
o=Path('_out')
lake=(o/'build-before-retry-1.log').read_text().splitlines()
i=next(i for i,s in enumerate(lake) if s.startswith('error: YM/RG08/Bands/Crest.lean:60:6:'))
print(*lake[i:i+4],sep='\n')
for l in (o/'build-memory-retry-20261215-204742-277530.log').read_text().splitlines():
 if l.startswith(('unfolding order:','checked with Lean.','kernel (','Process exit ')):print(l)
for ext,folder in [('olean','lib/lean'),('ilean','lib/lean'),('c','ir')]:
 p=Path('release/lean/.lake/build')/folder/('YM/RG08/Bands/Crest.'+ext)
 t=Path('_tmp/test-Crest2')/('trial.'+ext)
 for q in [t,p]:print(hashlib.sha256(q.read_bytes()).hexdigest(),q)
 assert t.read_bytes()==p.read_bytes()
PY
error: YM/RG08/Bands/Crest.lean:60:6: (kernel) excessive memory consumption detected
info: stderr:
Low-memory process failed. See /Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471/_out/build-memory-retry-20261215-204341-004882.log
error: Lean exited with code 250
unfolding order: List.foldr regular 1 -> abbrev, same type and value pointers
checked with Lean.finalizeImport: 880231 indices, 476451 constants
kernel (18 constants) Δ=11026ms rss=1019 peak=3091
Process exit 0 resource.struct_rusage(ru_utime=2.067832, ru_stime=1.7626339999999998, ru_maxrss=3241508864, ru_ixrss=0, ru_idrss=0, ru_isrss=0, ru_minflt=334365, ru_majflt=78240, ru_nswap=0, ru_inblock=0, ru_oublock=0, ru_msgsnd=0, ru_msgrcv=0, ru_nsignals=0, ru_nvcsw=1876, ru_nivcsw=46441)
a3a4a0258015151fef5d5351e23fae2e62f8d9eda6995dbf283288740cbb4d44 _tmp/test-Crest2/trial.olean
a3a4a0258015151fef5d5351e23fae2e62f8d9eda6995dbf283288740cbb4d44 release/lean/.lake/build/lib/lean/YM/RG08/Bands/Crest.olean
3466185d0c9aee6d195233d7f514d6dd374145170bc47fb1a2fec57a74da8f02 _tmp/test-Crest2/trial.ilean
3466185d0c9aee6d195233d7f514d6dd374145170bc47fb1a2fec57a74da8f02 release/lean/.lake/build/lib/lean/YM/RG08/Bands/Crest.ilean
37ec340f2a575cea55993d9dbe0c835f01d7b4da14671b141bd1e9ee6775bd09 _tmp/test-Crest2/trial.c
37ec340f2a575cea55993d9dbe0c835f01d7b4da14671b141bd1e9ee6775bd09 release/lean/.lake/build/ir/YM/RG08/Bands/Crest.c

[exit 0]
```

After a kernel memory error I interrupted the failed Lake run at a module boundary (terminal exit 1). Retrying the unmodified module in a fresh process.

```sh
cd 'release/lean' && source "$REPLAY_ROOT/_out/env.sh" && lake --no-ansi build YM.XSpace.OnShell
```

[Full output](build-before-OnShell.log)

`build-before-OnShell.log` finished with exit status 0.

Resuming all four unmodified targets.

```sh
cd 'release/lean' && source "$REPLAY_ROOT/_out/env.sh" && lake --no-ansi build
```

[Full output](build-before-retry-3.log)

The [first cold pass](build-memory-retry-20261215-211033-893241.log) failed in the kernel. I compared the successful [single-threaded trial](build-cold-OnShell1.log) with the Lake invocation. I kept all original unfolding priorities. Subsequent ordinary retries start in this configuration. [Launcher change](build-route-OnShell-1.log).

```text
$ python3 _out/fresh.py OnShell1 build-before-retry-2.log YM.XSpace.OnShell
error: YM/XSpace/OnShell.lean:59:6: (kernel) excessive memory consumption detected
info: stderr:
Low-memory process failed. See /Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471/_out/build-memory-retry-20261215-211033-893241.log
error: Lean exited with code 250
Retry logs build-memory-retry-20261215-211033-893241.log build-memory-retry-20261215-211531-146126.log
checked with Lean.finalizeImport: 810840 indices, 431766 constants
start elaboration Δ=1832ms rss=467 peak=3053
kernel (38 constants) Δ=34869ms rss=3039 peak=3053
Process exit 0 resource.struct_rusage(ru_utime=33.86941, ru_stime=1.187437, ru_maxrss=3214802944, ru_ixrss=0, ru_idrss=0, ru_isrss=0, ru_minflt=486228, ru_majflt=0, ru_nswap=0, ru_inblock=0, ru_oublock=0, ru_msgsnd=0, ru_msgrcv=0, ru_nsignals=0, ru_nvcsw=6, ru_nivcsw=3601)
98e96e6f5088bcbca57677567b62073d5650dae57fa896a3b3137f2bf550f330 _tmp/test-OnShell1/trial.olean
98e96e6f5088bcbca57677567b62073d5650dae57fa896a3b3137f2bf550f330 release/lean/.lake/build/lib/lean/YM/XSpace/OnShell.olean
6017dc682c7f25ffee568761e077bd3320e556cb64f2ef57e09c7d2700502453 _tmp/test-OnShell1/trial.ilean
6017dc682c7f25ffee568761e077bd3320e556cb64f2ef57e09c7d2700502453 release/lean/.lake/build/lib/lean/YM/XSpace/OnShell.ilean
2f4b077b1d3e27f4ea776fe2ee698c5623adce5992e2e9c474e252d92fadf838 _tmp/test-OnShell1/trial.c
2f4b077b1d3e27f4ea776fe2ee698c5623adce5992e2e9c474e252d92fadf838 release/lean/.lake/build/ir/YM/XSpace/OnShell.c

[exit 0]
```

The suffix of the other `OnShell` file, `YangMills.WilsonProof.NativeSupport.YM.XSpace.OnShell`, matched the same cold-start setting once. [It passed](build-memory-retry-20261215-211713-318137.log) with unchanged reduction priorities. I [qualified the special paths](build-route-precise-1.log) by the project root. The only files built with different reduction priorities so far are `YM.Planned.PRIMARY_INTEGRAL_295.Lumos` and `YM.RG08.Bands.Crest`.

Both unmodified Challenge targets have now built, with the expected warnings. I ran their axiom queries separately with the installed stock Lean executable while the Solution builds were paused.

```sh
python3 _out/solo.py sh -c 'python3 _out/audit.py before ec1 ExistenceChallenge && python3 _out/audit.py before mc1 MatchingChallenge'
```

[Full output](build-audit-before-challenges-1.log)

`build-audit-before-challenges-1.log` finished with exit status 0.

These are the original Challenge imports only. I saved the exact corresponding command-log slices separately for validation.

```text
$ python3 - <<'PY'
from pathlib import Path
p=Path('_out')
s=(p/'build-audit-before-challenges-1.log').read_bytes()
a=s.index(b'\nExistenceChallenge axiom commands ')+1
b=s.index(b'\nMatchingChallenge axiom commands ')+1
c=s.index(b'\nexit 0 wall ')+1
for tag,block in [('ec1',s[a:b]),('mc1',s[b:c])]:
 dest=p/('build-audit-before-'+tag+'.log')
 data=(p/('build-audit-before-'+tag+'-stdout.log')).read_bytes()
 assert block.endswith(data) and b'Lean status 0\n' in block
 with dest.open('xb') as f:f.write(block)
 print(data.decode(),end='')
PY
YangMills.jointExistence : ∀ (g : YangMills.GaugeGroup), g.IsSimple → ∃ free run, run.Realizes free
'YangMills.jointExistence' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
YangMills.perturbativeMatching : ∀ (g : YangMills.GaugeGroup),
  g.IsSimple → ∃ run, Nonempty (YangMills.PerturbativeMatching.MatchedRun run)
'YangMills.perturbativeMatching' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]

[exit 0]
```

The [fresh invocation index](retry-index.md) links the full logs for the dedicated jobs and guard retries, including any failed passes. Each cold retry operates on the same source and Lake setup.

On larger import sets frequent page evictions cost over 200 ms per module. [Driver 17](driver17/pages.c) adjusts the eviction thresholds between warm steps, preserving the RSS and physical footprint guard and leaving over 1 GiB at the start of elaboration. Its [Lean and generated C](build-driver17-1.log) matched driver 15. [All ten original setup comparisons and module output comparisons](build-driver17-2.log) passed. The launcher selected it at 04:22 UTC.

```text
'_private.Driver.0.Lean.Server.replayModuleEq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The unmodified `YM.Integration.FVA1Physical.MixedResets.LessonVac` hit the guard before elaboration. The [fresh retry](build-memory-retry-20261216-000120-350013.log) succeeded with the original unfolding priorities. In [driver 18](driver18/Driver.lean) the import step can drop resident mapped pages during large batches of changes in symbol counts. The [one-shot variant](cold18/Driver.lean) has the same paging changes. [Both compiled](build-driver18-1.log). The [comparison run](build-driver18-2.log) matched the Lake setup and all three output formats for each of the following files.

```text
'_private.Driver.0.Lean.Server.replayModuleEq' depends on axioms: [propext, Classical.choice, Quot.sound]
identical YM/Integration/FVA1Physical/MixedResets/LessonVac .olean .ilean .c
identical YM/QuadraticLocal/Rebirth/Reprints .olean .ilean .c
identical YM/QuadraticLocal/Rebirth/Tax .olean .ilean .c
Selected /Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471/_out/driver18/Driver sha256 40767a4fc6b1be6a6ef91a6e10fc109ff7a7029999ce98bcb429704a8dfa7fee
```

### Drafts and further unmodified build checks

The [seven-file draft](draft-part1.patch) and [full draft](draft-proposed.patch) were rendered outside the release. The latter includes the literal schedule code (including the `Delays` spelling), the joined prediction, and complete candidate proofs for the calendar wrappers. [Git applicability test](build-draft-1.log) passed. These are initial drafts with **no Lean verdict**. The checkout diff in `edits.patch` remains separate.

[Fresh launcher setup](build-route-18.log) selected the one-shot version with paging. The unmodified [Produce retry](build-memory-retry-20261216-001811-485673.log) completed successfully with ordinary unfolding priorities. [Driver 19](driver19/Driver.lean) overlaps the same two immutable folds for namespace visibility and specialization with map construction. A [harness build error](build-driver19-1.log) required moving the projection inside the `unsafe` expression, matching the installed `getModuleEntries` call. [Rebuild](build-driver19-2.log) and [18 original setup and output comparisons](build-driver19-3.log) passed. Both compilations of the harness printed

```text
'_private.Driver.0.Lean.Server.replayModuleEq' depends on axioms: [propext, Classical.choice, Quot.sound]
'_private.Driver.0.Lean.Server.replayModuleEq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The first cold worker with the new scheduling hit the guard at 4,516 MiB while assembling 19,632 imports of `YM.QuadraticLocal.Perspective.Grand`. [Worker log](build-worker-before-1.log). I restored driver 18 for the next worker during the automatic [single-file retry](build-memory-retry-20261216-003523-975054.log).

The fresh Grand retry passed with ordinary priorities. [Driver 20](driver20/Driver.lean) brings down the working set before starting the overlapping folds on a large initial import. In selected nested array folds it avoids passing empty rows through the interpreter. Entries in each row and their order are unchanged. All indexable imported-entry arrays in the environment retain the original empty rows. See [the generator](sparse.py) and the registration code excerpts in [commands.md](commands.md) for the specific Batteries and Mathlib folds. The [build](build-driver20-1.log) printed

```text
'_private.Driver.0.Lean.Server.replayModuleEq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[All 14 setup comparisons and all 14 sets of three byte comparisons](build-driver20-2.log) passed before selection at 05:38 UTC. The six comparable warm samples showed reduced extension time, but no material change in total import time between 19 and 20. No compiler proof errors were suppressed.

On long warm sequences, the compiler spent up to 192 ms per file releasing mapped pages in a 40-file sample. [The new eviction order](driver21/pages.c) ranks groups of immutable mappings by the observed reduction in resident memory. It still visits every region when necessary. The [build](build-driver21-1.log) compared the Lean source and generated C byte for byte against driver 20. [Thirteen full byte comparisons](build-driver21-2.log) then passed on original LocalLTE files. The launcher selected this version at 06:12 UTC. The harness printed

```text
'_private.Driver.0.Lean.Server.replayModuleEq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The next unmodified module failure was `YM.Qlocal.Skating.Bohem`. The initial and [fresh](build-memory-retry-20261216-023211-350727.log) passes stopped in the memory guard. A [lower Lean limit](build-diag-Bohem2.log) during elaboration exposed the exact kernel error on `YM.Qlocal.Skating.Rune.census`. The first [diagnostic harness](build-diag-Bohem1.log) needed a conversion from Nat to USize.

```text
$ python3 - <<'PY'
from pathlib import Path
p=Path('_out')
s=(p/'build-before-retry-3.log').read_text().splitlines()
i=next(i for i,l in enumerate(s) if 'Building YM.Qlocal.Skating.Bohem ' in l)
print(*s[i:i+5],sep='\n')
w=(p/'build-worker-before-1.log').read_text().splitlines()
k=next(i for i,l in enumerate(w) if l.startswith('setup YM.Qlocal.Skating.Bohem '))
print(*[l for l in w[k:k+18] if l.startswith('budget guard ')],sep='\n')
for f in ('build-memory-retry-20261216-023211-350727.log','build-diag-Bohem2.log'):
 print(f)
 print(*[l for l in (p/f).read_text().splitlines() if l.startswith(('budget guard ','libc++abi:', '{"caption":"","data":"(kernel)'))],sep='\n')
PY
✖ [25194/25232] Building YM.Qlocal.Skating.Bohem (133s)
trace: .> LEAN_PATH=/Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471/release/lean/.lake/packages/Cli/.lake/build/lib/lean:/Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471/release/lean/.lake/packages/batteries/.lake/build/lib/lean:/Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471/release/lean/.lake/packages/Qq/.lake/build/lib/lean:/Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471/release/lean/.lake/packages/aesop/.lake/build/lib/lean:/Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471/release/lean/.lake/packages/proofwidgets/.lake/build/lib/lean:/Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471/release/lean/.lake/packages/importGraph/.lake/build/lib/lean:/Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471/release/lean/.lake/packages/LeanSearchClient/.lake/build/lib/lean:/Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471/release/lean/.lake/packages/plausible/.lake/build/lib/lean:/Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471/release/lean/.lake/packages/mathlib/.lake/build/lib/lean:/Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471/release/lean/.lake/build/lib/lean /Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471/_toolchain/bin/lean /Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471/release/lean/YM/Qlocal/Skating/Bohem.lean -o /Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471/release/lean/.lake/build/lib/lean/YM/Qlocal/Skating/Bohem.olean -i /Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471/release/lean/.lake/build/lib/lean/YM/Qlocal/Skating/Bohem.ilean -c /Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471/release/lean/.lake/build/ir/YM/Qlocal/Skating/Bohem.c --setup /Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471/release/lean/.lake/build/ir/YM/Qlocal/Skating/Bohem.setup.json --json
info: stderr:
Low-memory process failed. See /Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471/_out/build-memory-retry-20261216-023211-350727.log
error: Lean exited with code 88
budget guard RSS 4059 footprint 4511 MiB
build-memory-retry-20261216-023211-350727.log
budget guard RSS 3795 footprint 4511 MiB
build-diag-Bohem2.log
libc++abi: terminating due to uncaught exception of type lean::memory_exception: excessive memory consumption detected at 'interpreter' (potential solution: increase memory consumption threshold)
{"caption":"","data":"(kernel) excessive memory consumption detected","endPos":{"column":12,"line":74},"fileName":"/Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471/release/lean/YM/Qlocal/Skating/Bohem.lean","isSilent":false,"keepFullRange":false,"kind":"[anonymous]","pos":{"column":6,"line":74},"severity":"error"}

[exit 0]
```

Read back the raw proof from the first successful trial. Check the candidate set, try the original order under a diagnostic heartbeat cap, narrow the set, then retry the final selection without that test cap.

```sh
export LEAN_PATH=$(cat _out/lean-path.txt) && cd release/lean && LEAN_NUM_THREADS=1 python3 "$REPLAY_ROOT/_out/solo.py" "$REPLAY_ROOT/_out/one-proof/Isolate" ../../_tmp/test-Bohem5/trial.olean 750000 YM.Qlocal.Skating.Rune.born,YM.Qlocal.Versal.Freshet.sprout,YM.Qlocal.Versal.Pad.bark,YM.Qlocal.Versal.Freshet.marsh .lake/build/ir/YM/Qlocal/Skating/Bohem.setup.json ../../_out/required-before.txt YM.Qlocal.Skating.Rune.census
```

[Full output](build-one-proof-Bohem1.log)

`build-one-proof-Bohem1.log` finished with exit status 0.

[Changing only Rune.born](build-hint-Bohem3.log) did not avoid the guard. [Both Leaf projections](build-hint-Bohem4.log) already had the tested priority and that attempt also exceeded the cap. A [four-definition trial](build-hint-Bohem5.log) compiled all 93 constants and returned zero. A separate, exploratory [projection testing harness](build-bohem-probe-1.log) failed to compile and was never used for evidence. With the actual output of the successful trial available, the [raw proof readback](one-proof/Isolate.lean) could use `census` itself. The unmodified priority run timed out at the diagnostic heartbeat cap. One in-memory priority change sufficed for the raw proof.
 
```text
Read 19111 imported modules before replay, elapsed_ms=7570 rss_MiB=1383 peak_MiB=1383
Lean.finalizeImport, trustLevel=0, 1008974 constants, elapsed_ms=33105 rss_MiB=1902 peak_MiB=2677
raw theorem YM.Qlocal.Skating.Rune.census
candidate count 4, heartbeat cap 750000
passed raw proof initial n=4 ms=20, elapsed_ms=33560 rss_MiB=1216 peak_MiB=2677
timeout YM.Qlocal.Skating.Rune.census hb=5+5453722 unaltered n=0 ms=186, elapsed_ms=33746 rss_MiB=1228 peak_MiB=2677
passed raw proof repeat n=4 ms=16, elapsed_ms=33762 rss_MiB=1228 peak_MiB=2677
timeout YM.Qlocal.Skating.Rune.census hb=14+5449906 left n=2 ms=179, elapsed_ms=33941 rss_MiB=1229 peak_MiB=2677
passed raw proof right n=2 ms=16, elapsed_ms=33965 rss_MiB=1228 peak_MiB=2677
passed raw proof left n=1 ms=17, elapsed_ms=33982 rss_MiB=1228 peak_MiB=2677
selected #[YM.Qlocal.Versal.Pad.bark]
passed raw proof final n=1 ms=16, elapsed_ms=33998 rss_MiB=1229 peak_MiB=2677
timeout YM.Qlocal.Skating.Rune.census hb=5+5453722 without YM.Qlocal.Versal.Pad.bark n=0 ms=168, elapsed_ms=34166 rss_MiB=1229 peak_MiB=2677
passed raw proof no heartbeat limit n=1 ms=17, elapsed_ms=34183 rss_MiB=1229 peak_MiB=2677
```

After a kernel memory error I interrupted the failed Lake run at a module boundary (terminal exit 1). Retrying the unmodified module in a fresh process.

```sh
cd 'release/lean' && source "$REPLAY_ROOT/_out/env.sh" && lake --no-ansi build YM.Qlocal.Skating.Bohem
```

[Full output](build-before-Bohem.log)

`build-before-Bohem.log` finished with exit status 0.

Resuming all four unmodified targets.

```sh
cd 'release/lean' && source "$REPLAY_ROOT/_out/env.sh" && lake --no-ansi build
```

[Full output](build-before-retry-4.log)

[The single adjustment](build-hint-Bohem6.log) was enough for the whole file. [Launcher](build-route-hint-Bohem6.log) applies it solely to Bohem. The standalone Lake target succeeded. The following compares the outputs with the out-of-tree trials, including the one that used four priorities.

```text
$ python3 _out/fresh.py Bohem6 build-before-retry-3.log YM.Qlocal.Skating.Bohem && python3 - <<'PY'
from pathlib import Path
for ext in ('olean','ilean','c'):
 a,b=[Path('_tmp/test-Bohem'+tag+'/trial.'+ext).read_bytes() for tag in ('5','6')]
 assert a==b
 print('identical Bohem5 Bohem6',ext,len(a))
PY
✖ [25194/25232] Building YM.Qlocal.Skating.Bohem (133s)
info: stderr:
Low-memory process failed. See /Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471/_out/build-memory-retry-20261216-023211-350727.log
error: Lean exited with code 88
Retry logs build-memory-retry-20261216-023211-350727.log build-memory-retry-20261216-025234-594125.log
unfolding order: YM.Qlocal.Versal.Pad.bark regular 51 -> abbrev, same type and value pointers
checked with Lean.finalizeImport: 2488979 indices, 1008974 constants
start elaboration Δ=72458ms rss=1017 peak=3651
kernel (93 constants) Δ=79553ms rss=2037 peak=3651
Process exit 0 resource.struct_rusage(ru_utime=13.422888, ru_stime=9.963428, ru_maxrss=3828482048, ru_ixrss=0, ru_idrss=0, ru_isrss=0, ru_minflt=711248, ru_majflt=439928, ru_nswap=0, ru_inblock=0, ru_oublock=0, ru_msgsnd=0, ru_msgrcv=0, ru_nsignals=0, ru_nvcsw=28167, ru_nivcsw=366020)
0c0baa7ba4bb7ed6db7f1f464a154bc044827eaca082bedccb13249552266363 _tmp/test-Bohem6/trial.olean
0c0baa7ba4bb7ed6db7f1f464a154bc044827eaca082bedccb13249552266363 release/lean/.lake/build/lib/lean/YM/Qlocal/Skating/Bohem.olean
a425dae00419781496b06186653bb496aec9d6f44ba1c46c0bb2361001413be3 _tmp/test-Bohem6/trial.ilean
a425dae00419781496b06186653bb496aec9d6f44ba1c46c0bb2361001413be3 release/lean/.lake/build/lib/lean/YM/Qlocal/Skating/Bohem.ilean
58dc94d856b2802c8931f590e174ba5e722d2122349df2493850d635970ffd06 _tmp/test-Bohem6/trial.c
58dc94d856b2802c8931f590e174ba5e722d2122349df2493850d635970ffd06 release/lean/.lake/build/ir/YM/Qlocal/Skating/Bohem.c
identical Bohem5 Bohem6 olean 2845816
identical Bohem5 Bohem6 ilean 20313
identical Bohem5 Bohem6 c 2132290

[exit 0]
```

The fifth unresolved baseline attempt was `YM.SchemeConversionRG11.FirstW.Ship.Amend`, reported by Lake at lines 36675–36679 of [retry 4](build-before-retry-4.log). The memory guard stopped the initial cold retry. A second check at a smaller 2,600 MiB Lean cap localized the problem to `YM.RG11.FirstW.Deck.remote_mark`, still on the unmodified source.

```text
$ grep 'budget guard' _out/build-memory-retry-20261216-035048-435106.log && grep '"severity":"error"' _out/build-diag-Amend1.log
budget guard RSS 4524 footprint 4332 MiB
{"caption":"","data":"(kernel) excessive memory consumption detected","endPos":{"column":17,"line":56},"fileName":"/Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471/release/lean/YM/SchemeConversionRG11/FirstW/Ship/Amend.lean","isSilent":false,"keepFullRange":false,"kind":"[anonymous]","pos":{"column":6,"line":56},"severity":"error"}

[exit 0]
```

Read back the raw proof from the first successful trial. Check the candidate set, try the original order under a diagnostic heartbeat cap, narrow the set, then retry the final selection without that test cap.

```sh
export LEAN_PATH=$(cat _out/lean-path.txt) && cd release/lean && LEAN_NUM_THREADS=1 python3 "$REPLAY_ROOT/_out/solo.py" "$REPLAY_ROOT/_out/proof-regular/Isolate" ../../_tmp/test-Amend13/trial.olean 750000 DFunLike.coe .lake/build/ir/YM/SchemeConversionRG11/FirstW/Ship/Amend.setup.json ../../_out/required-before.txt YM.RG11.FirstW.Deck.remote_mark
```

[Full output](build-one-proof-Amend1.log)

`build-one-proof-Amend1.log` finished with exit status 0.

Retrying unchanged `Amend` with an isolated fresh compiler and the unfolding order tested above. The failed default run ended via interruption with the compiler idle at a module boundary. [Lock record](build-lock-Amend.log).

```sh
cd 'release/lean' && source "$REPLAY_ROOT/_out/env.sh" && lake --no-ansi build YM.SchemeConversionRG11.FirstW.Ship.Amend
```

[Full output](build-before-Amend.log)

`build-before-Amend.log` finished with exit status 0.

Resuming all four unmodified defaults.

```sh
cd 'release/lean' && source "$REPLAY_ROOT/_out/env.sh" && lake --no-ansi build
```

[Full output](build-before-retry-5.log)

`Amend` is resolved. Broad trials [2](build-hint-Amend2.log), [3](build-hint-Amend3.log), [4](build-hint-Amend4.log) and [5](build-hint-Amend5.log) reached the memory guard. Two smaller-cap diagnostics [6](build-probe-Amend6.log) and [7](build-probe-Amend7.log) ended with a memory exception. With the diagnostic `maxHeartbeats` set to 11000, Lean's retained theorem value was available as input after a deterministic timeout. [8](build-probe-Amend8.log) and [9](build-probe-Amend9.log) replayed the seven required same-file constants in a clean header and tested possible priorities. An initial subterm probe [10](build-probe-Amend10.log) hit the guard because the temporary heartbeat setting reset before the pure query. [11](build-probe-Amend11.log) and [12](build-probe-Amend12.log) located the costly comparison under `hb` at the coercion of a linear map. These diagnostics wrote no compiler artifacts. The fresh unmodified [trial](build-hint-Amend13.log) and Lake used `DFunLike.coe` with regular height 1 instead of `abbrev`, permitting Lean to compare the arguments before unfolding the definition. The [separate kernel readback](build-one-proof-Amend1.log) used [_out/proof-regular/Isolate.lean](proof-regular/Isolate.lean) and passed the original proof from the successful trial with no heartbeat limit. The released files remain unchanged.

```text
$ python3 _out/fresh.py Amend13 build-before-retry-4.log YM.SchemeConversionRG11.FirstW.Ship.Amend && tail -n 2 _out/build-before-Amend.log
✖ [26321/26406] Building YM.SchemeConversionRG11.FirstW.Ship.Amend (55s)
info: stderr:
Low-memory process failed. See /Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471/_out/build-memory-retry-20261216-035048-435106.log
error: Lean exited with code 88
Retry logs build-memory-retry-20261216-035048-435106.log build-memory-retry-20261216-041133-063479.log
unfolding order: DFunLike.coe abbrev -> regular 1, same type and value pointers
checked with Lean.finalizeImport: 906110 indices, 502635 constants
start elaboration Δ=2364ms rss=519 peak=3121
kernel (21 constants) Δ=3685ms rss=1082 peak=3121
Process exit 0 resource.struct_rusage(ru_utime=2.694549, ru_stime=0.8819239999999999, ru_maxrss=3272867840, ru_ixrss=0, ru_idrss=0, ru_isrss=0, ru_minflt=432031, ru_majflt=0, ru_nswap=0, ru_inblock=0, ru_oublock=0, ru_msgsnd=0, ru_msgrcv=0, ru_nsignals=0, ru_nvcsw=1881, ru_nivcsw=992)
662f6b09ba2d5a8b92783849e2330b5f7466c44dcd7b7b337ff713d5aeccb1fc _tmp/test-Amend13/trial.olean
662f6b09ba2d5a8b92783849e2330b5f7466c44dcd7b7b337ff713d5aeccb1fc release/lean/.lake/build/lib/lean/YM/SchemeConversionRG11/FirstW/Ship/Amend.olean
399001bba73646ef0242d182935046c2b8084dbc3bbf2bfa5e604e97746c4d1e _tmp/test-Amend13/trial.ilean
399001bba73646ef0242d182935046c2b8084dbc3bbf2bfa5e604e97746c4d1e release/lean/.lake/build/lib/lean/YM/SchemeConversionRG11/FirstW/Ship/Amend.ilean
2e5d89abbb29715c744ab553c48566cc885537692361f8ef8d34f9f0ea063d46 _tmp/test-Amend13/trial.c
2e5d89abbb29715c744ab553c48566cc885537692361f8ef8d34f9f0ea063d46 release/lean/.lake/build/ir/YM/SchemeConversionRG11/FirstW/Ship/Amend.c
✔ [4386/4386] Built YM.SchemeConversionRG11.FirstW.Ship.Amend (3.9s)
Build completed successfully (4386 jobs).

[exit 0]
```
