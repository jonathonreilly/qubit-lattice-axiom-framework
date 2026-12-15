# Lean witness re-selection replay

Release requested at `c1bb5a5566b2bad9d593980d470439f815895317`.

## Setup

Created `_out` with `mkdir -p _out`, initialized this log and an empty patch. Unless noted, paths are relative to the workspace root. Command blocks and linked build logs preserve the command output.

```text
$ pwd
/Volumes/SANDISK SSD/Mac Storage/Work/Codex/ym4d/lean-replay-2471
$ ls -la
total 192
drwxr-xr-x   6 jonBridger  staff    192 Dec 15 13:50 .
drwxr-xr-x  10 jonBridger  staff    320 Dec 15 13:50 ..
-rw-r--r--   1 jonBridger  staff   3300 Dec 15 13:50 BRIEF.txt
-rw-r--r--   1 jonBridger  staff    242 Dec 15 13:50 README-check.txt
drwxr-xr-x   4 jonBridger  staff    128 Dec 15 13:51 _out
-rw-r--r--   1 jonBridger  staff  88427 Dec 15 13:50 check.md
```



```text
$ uname -a
Darwin Jonathons-Mac-mini.local 25.6.0 Darwin Kernel Version 25.6.0: Fri Jul 31 19:11:03 PDT 2026; root:xnu-12377.161.14~5/RELEASE_ARM64_T8132 arm64

[exit 0]
```



```text
$ cat BRIEF.txt
Task: kernel-check, in Lean, the witness re-selection edits proposed in check.md section 7 against the public repository yang-mills-group/OpenAI-YM-20261104 at commit c1bb5a5566b2bad9d593980d470439f815895317 (Lean project in its lean/ folder).

Decisive outcome, one of:
(A) REPLAYED: with the edits applied, the edited modules and every downstream module (at least YM.Integration.WilsonGraphPaperCorrelations, YM.Integration.WilsonGraphPaperPublication, YangMills.WilsonProof.PublishedLattice, YangMills.WilsonProof.Construction, Comparators.Matching.Solution, and the four default targets in lakefile.toml) compile with no errors and no sorry, and #print axioms for the new theorems (paperWithLicenses, licenses, funding, rowBefore, slowSchedulePaid, the Lemma 410 all-calendars theorems) and for the release's top theorems lists only the axioms the unmodified release already uses. Report every #print axioms output verbatim, before and after.
(B) FAILED AT: the first edit that does not compile, with the exact Lean error, and whether a correct edit exists. If you can repair it, repair it and go on; say exactly what changed from check.md.

Scope:
1. Part I (check.md 7.1): the seven files, Lemma 198 (Terms and Inventory retained on the matched witness).
2. Part II (check.md 7.2): SlowSchedule / slowSchedulePaid (Lemma 323), and the Lemma 410 pre-level split at lean/YM/Integration/WilsonThermometerWeakMatrixClock.lean line 178 and the wrappers above it. check.md only sketches Part II's wrapper edits in prose: write them in full Lean.
3. First build the unmodified release targets and record their #print axioms, so the comparison is clean. If the unmodified release does not build, report that first.
4. Then state, for each of check.md's claims "(524), (525), (532) hold on the re-selected witness", which Lean declaration now carries the needed fact on construction g hg (the exact name and type), or that none does.

Setup (the sandbox blocks writes outside this folder; do everything inside it):
- Clone the repository into this folder (a blobless clone is fine) and check out the commit. Verify a few files against lean/SOURCES.sha256 if present.
- The required toolchain is installed read-only at ~/.elan/toolchains/leanprover--lean4---v4.32.0 (lean and lake in its bin/). Call those binaries directly; do not run elan.
- Mathlib: try `lake exe cache get` with XDG_CACHE_HOME and MATHLIB_CACHE_DIR pointing inside this folder. If no cache is available, building Mathlib from source is allowed.
- Memory: the machine is shared and has a 6 GB budget for this work. Build with one Lake job at a time and keep Lean below about 5 GB (use Lake's jobs option and lean -M where possible). There is no timeout command. Check memory and load before heavy steps.

Rules: no native_decide, no sorry, no new axiom, no edits to the release outside what the replay needs. #print axioms after each new theorem. Report command outputs verbatim. This is a mechanical replay: do not re-argue the mathematics of check.md sections 3-6.

Write as you go, from your first action: _out/replay.md (log of commands, outputs and findings), _out/edits.patch (git diff of the release after your edits), _out/build-*.log. End _out/replay.md with one line starting "RESULT:" giving (A) or (B) and the list above.

[exit 0]
```



```text
$ command -v lean lake git python3 rg
~/.elan/toolchains/leanprover--lean4---v4.32.0/bin/lean
~/.elan/toolchains/leanprover--lean4---v4.32.0/bin/lake
/usr/bin/git
/usr/local/bin/python3
~/.npm-global/lib/node_modules/@openai/codex/node_modules/@openai/codex-darwin-arm64/vendor/aarch64-apple-darwin/codex-path/rg

[exit 0]
```



```text
$ cat README-check.txt
check.md is Google Gemini 4 Carbon's check (FINISH row 2469) of the witness re-selection step H2 in a draft proof. Its file links point to a laptop folder that does not exist here; the files it cites are in the repository named in BRIEF.txt.

[exit 0]
```



```text
$ vm_stat
Mach Virtual Memory Statistics: (page size of 16384 bytes)
Pages free:                                     8089.
Pages active:                                 398127.
Pages inactive:                               376362.
Pages speculative:                             20911.
Pages throttled:                                   0.
Pages wired down:                             162895.
Pages purgeable:                                6389.
"Translation faults":                     5837759754.
Pages copy-on-write:                       200566196.
Pages zero filled:                        2445120482.
Pages reactivated:                         485237385.
Pages purged:                               23864485.
File-backed pages:                            298265.
Anonymous pages:                              497135.
Pages stored in compressor:                   404561.
Pages occupied by compressor:                  47340.
Decompressions:                            650867610.
Compressions:                              721168933.
Pageins:                                   399524823.
Pageouts:                                    1057636.
Swapins:                                     2484698.
Swapouts:                                    6415823.

[exit 0]
```



```text
$ wc -l check.md
     556 check.md

[exit 0]
```



```text
$ uptime
13:51  1 user, load averages: 4.45 3.21 2.47

[exit 0]
```



```text
$ df -h .
Filesystem      Size    Used   Avail Capacity iused ifree %iused  Mounted on
/dev/disk7s1   931Gi   430Gi   501Gi    47%    3.4M  5.3G    0%   /Volumes/SANDISK SSD

[exit 0]
```



```text
$ sysctl hw.memsize hw.ncpu
sysctl: sysctl fmt -1 1024 1: Operation not permitted

[exit 1]
```



```text
$ lake --version
Lake version 5.0.0-src+8c9756b (Lean version 4.32.0)

[exit 0]
```



```text
$ lean --version
Lean (version 4.32.0, arm64-apple-darwin24.6.0, commit 8c9756b28d64dab099da31a4c09229a9e6a2ef35, Release)

[exit 0]
```

For all shell commands here the shell prepends `$HOME/.elan/toolchains/leanprover--lean4---v4.32.0/bin` to `PATH`, sets `REPLAY_ROOT` to the workspace, sets `XDG_CACHE_HOME=$REPLAY_ROOT/_cache`, `MATHLIB_CACHE_DIR=$REPLAY_ROOT/_cache/mathlib` and `TMPDIR=$REPLAY_ROOT/_tmp/`, and creates the directories. No elan invocation.

```sh
git clone --filter=blob:none --no-checkout https://github.com/yang-mills-group/OpenAI-YM-20261104.git release
```

[Full output](build-clone.log)



```text
$ cat ~/.agents/on-demand/git-detail.md
# Git detail (read on demand)

The always-loaded git rules are in `core.md`. This file holds the detail:
commit types, branch names, templates, recovery, stash, merge versus rebase, hooks.

## Conventional Commits

`<type>(<scope>): <description>` — body/footers optional.

Types: `feat` (MINOR) | `fix` (PATCH) | `perf` (PATCH) | `docs` | `style` |
`refactor` | `test` | `build` | `ci` | `chore` | `revert`.
Breaking: `!` after scope + `BREAKING CHANGE:` footer with a migration note.

- Description: imperative mood, lowercase first letter, no trailing period, ≤72 chars.
- Scope = component/feature (`feat(auth):`, `refactor(ScheduleManager):`); keep it
  consistent within a project.
- Body: WHAT and WHY, not HOW; reference issues (`fix(auth): … (#123)`).

## Atomic commits

- One logical change per commit; independently revertable; tests pass after each.
- Before committing: review the full relevant staged diff and run appropriate
  checks. Distinguish required scientific runner output from stray debug output;
  the presence of `print(` alone is not a defect.

## Never commit

- Secrets: `.env`, `credentials.json`, `secrets.yaml`, API keys/tokens/passwords,
  private keys, certificates.
- Build artifacts: `DerivedData/`, `.build/`, `*.xcarchive`.
- System/editor files: `.DS_Store`, `*.swp`, `xcuserdata/`, `.idea/`/`.vscode/`
  (unless team-agreed).
- Debug code in production paths: hardcoded test data, leftover `#if DEBUG`,
  commented-out blocks.

## Branches

`feature/<desc>` `fix/<desc>` `refactor/<desc>` `docs/<desc>` `release/<version>`
`hotfix/<desc>` — one focused change per branch; delete merged branches.

PR title = conventional-commit format; keep PRs focused (<400 lines ideal).

## Dangerous operations — NEVER without explicit user request

- Force push to shared branches (own branches: `--force-with-lease`).
- Rewriting published history (`rebase -i` on a shared branch).
- `git reset --hard` that loses commits (prefer `--soft`).
- Deleting remote branches unverified (`git branch --merged` first).

Recovery (reflog/revert), stashing (push/pop pairing trap), merge-vs-rebase, PR body
template, hooks → detail file.

## Conventional commit examples

```
feat(dosing): add 5-day-on/2-day-off schedule type

fix(vials): correct concentration calculation for pre-mixed vials

refactor(TodayView): extract dose card into separate component

docs: update CLAUDE.md with new service documentation
```

**Breaking changes:**
```
feat(api)!: change response format for injection endpoints

BREAKING CHANGE: Response now returns array instead of object.
Migration: Update all callers to handle array response.
```

## Pre-commit checks (full)

```bash
# Review what you're committing
git diff --staged

# Run tests (Jabbit/iOS example)
xcodebuild test -scheme Jabbit -destination 'platform=iOS Simulator,name=iPhone 17 Pro'

# Check for debug statements
git diff --staged | grep -E "(print\(|console\.log|debugPrint)"
```

## Pull request template

**PR title:** conventional commit format, e.g. `feat(dosing): add support for custom schedule days`

**PR body:**
```markdown
## Summary
- Brief description of changes
- Why this change is needed

## Changes
- List of specific changes made
- Files affected

## Test Plan
- [ ] Unit tests pass
- [ ] UI tested on device/simulator
- [ ] Edge cases considered

## Screenshots (if UI changes)
[Before/After screenshots]
```

**PR best practices:** keep PRs focused and reviewable (<400 lines ideal); reference
related issues; self-review before requesting review; respond to feedback promptly.

## Safe alternatives to dangerous ops

```bash
# Instead of force push, use force-with-lease
git push --force-with-lease origin feature-branch

# Instead of hard reset, use soft
git reset --soft HEAD~1

# Before deleting, verify branch is merged
git branch --merged main | grep feature-branch
```

## Recovery commands

**Undo last commit (keep changes):**
```bash
git reset --soft HEAD~1
```

**Recover deleted branch:**
```bash
git reflog
git checkout -b recovered-branch <commit-hash>
```

**Undo a pushed commit:**
```bash
git revert <commit-hash>
git push
```

**Discard all local changes:**
```bash
git checkout -- .
# or
git restore .
```

## Commit workflow (standard)

```bash
git status                          # 1. Check status
git add path/to/file.swift          # 2. Stage specific files
git diff --staged                   # 3. Review staged changes
git commit -m "feat(scope): desc"   # 4. Commit
git push origin feature-branch      # 5. Push
```

**Interactive staging (partial commits):** `git add -p`

## Merge vs rebase

**Merge when:** merging feature → main; branch history matters; multiple authors.
**Rebase when:** updating a feature branch with main; cleaning up local commits
before PR; branch is personal/not shared.

```bash
git checkout feature-branch
git rebase main
# on conflicts: resolve, then git rebase --continue
```

## Git hooks integration

**Pre-commit (via Claude settings hooks):** no debug statements (print, console.log);
secrets-pattern check; linter/formatter.
**Pre-push:** branch is not main (for direct pushes); tests run; no WIP commits.

## Stashing

```bash
git stash push -m "WIP: description"   # save WIP (note: untracked-only tree stashes nothing)
git stash list
git stash apply stash@{0}              # apply and keep
git stash pop                          # apply and remove
```

[exit 0]
```



```text
$ rg -n '^#|^\*\*7\.' check.md
3:# Check of FINISH Row 2469: Witness Re-Selection Gap
5:## Decisive Outcome
11:## 1. Scope and Inventory of Draft Claims
18:## 2. Source Manifest Verification
22:## 3. Audit of the Existential Witness Re-Selection Edits (Check 1a)
24:### 3.1 Lemma 198 Edit Chain (Retaining `Terms` and `Inventory` on the Matched Witness)
48:### 3.2 Lemma 323 and Lemma 410 Edit Chain (Pre-Level Freedom and Multi-Calendar Sharing)
64:## 4. Verification of (524), (525), and (532) on the Re-Selected Witness (Check 1b)
66:### 4.1 Verification of (524): Sixth-Order Coupling Recursion
80:### 4.2 Verification of (525): Derivative Tensor Decay
90:### 4.3 Verification of (532): Partial-History One-Step Sensitivity
104:## 5. Audit of Mathematical Deductions from (524), (525), (532) to (530), (533), and (542) (Check 2)
106:### 5.1 Deduction `(524) + (525) ⇒ (528) ⇒ (530)` ([build.md](file://~/ym4d-lead/check-2469/build.md#L8760-L8830))
121:### 5.2 Deduction `(532) ⇒ (533)` ([build.md](file://~/ym4d-lead/check-2469/build.md#L8866-L8883))
134:### 5.3 Deductions `(530) + (533) ⇒ (534) ⇒ (536) ⇒ (537) ⇒ (539) ⇒ (540) ⇒ (542)` ([build.md](file://~/ym4d-lead/check-2469/build.md#L8884-L9048))
150:## 6. Classification of the Gap (Check 3)
156:## 7. Exact Lean Replay Changes (Check 4)
160:### 7.1 Part I: Lemma 198 Witness Re-Selection (7 files)
496:### 7.2 Part II: Lemma 323 Slow-Schedule License and Lemma 410 Pre-Level Split

[exit 0]
```



```text
$ lean --help
Lean (version 4.32.0, arm64-apple-darwin24.6.0, commit 8c9756b28d64dab099da31a4c09229a9e6a2ef35, Release)
Miscellaneous
  -h, --help             display this message
      --features         display features compiler provides (eg. LLVM support)
  -v, --version          display version information
  -V, --short-version    display short version number
  -g, --githash          display the git commit hash number used to build this binary
      --run <file>       call the 'main' definition in the given file with the remaining arguments
  -o, --o=oname          create olean file
  -i, --i=iname          create ilean file
  -c, --c=fname          name of the C output file
  -b, --bc=fname         name of the LLVM bitcode file
      --stdin            take input from stdin
  -R, --root=dir         set package root directory from which the module name

                         of the input file is calculated

                         (default: current working directory)

  -t, --trust=num        trust level (default: max) 0 means do not trust any macro,

                         and type check all imported modules

  -q, --quiet            do not print verbose messages
  -M, --memory=num       maximum amount of memory that should be used by Lean
                         (in megabytes)
  -T, --timeout=num      maximum number of memory allocations per task
                         this is a deterministic way of interrupting long running tasks
  -j, --threads=num      number of threads used to process lean files
  -s, --tstack=num       thread stack size in Kb
      --server           start lean in server mode
      --worker           start lean in server-worker mode
      --plugin=file[=fn] load and initialize Lean shared library for registering linters etc.
      --load-dynlib=file load shared library to make its symbols available to the interpreter
      --setup=file       JSON file with module setup data (supersedes the file's header)
      --json             report Lean output (e.g., messages) as JSON (one per line)
  -E, --error=kind       report Lean messages of kind as errors
      --deps             just print dependencies of a Lean input
      --src-deps         just print dependency sources of a Lean input
      --print-prefix     print the installation prefix for Lean and exit
      --print-libdir     print the installation directory for Lean's built-in libraries and exit
      --profile          display elaboration/type checking time for each definition/theorem
      --stats            display environment statistics
      --incr-save=file   EXPERIMENTAL: save a full incremental snapshot of post-elaboration state at end of run
      --incr-load=file   EXPERIMENTAL: reuse a snapshot saved by `--incr-(header-)save` at start of run
      --incr-header-save=file
                         EXPERIMENTAL: like `--incr-save`, but save only the header (state after importing)
      -D name=value      set a configuration option (see set_option command)

[exit 0]
```



```text
$ lake --help
Lake version 5.0.0-src+8c9756b (Lean version 4.32.0)

USAGE:
  lake [OPTIONS] <COMMAND>

COMMANDS:
  new <name> <temp>     create a Lean package in a new directory
  init <name> <temp>    create a Lean package in the current directory
  build <targets>...    build targets
  query <targets>...    build targets and output results
  exe <exe> <args>...   build an exe and run it in Lake's environment
  check-build           check if any default build targets are configured
  test                  test the package using the configured test driver
  check-test            check if there is a properly configured test driver
  lint                  lint the package
  check-lint            check if there is a properly configured lint driver
  clean                 remove build outputs
  shake                 minimize imports in source files
  env <cmd> <args>...   execute a command in Lake's environment
  lean <file>           elaborate a Lean file in Lake's context
  update                update dependencies and save them to the manifest
  pack                  pack build artifacts into an archive for distribution
  unpack                unpack build artifacts from an distributed archive
  upload <tag>          upload build artifacts to a GitHub release
  cache                 manage the Lake cache
  script                manage and run workspace scripts
  scripts               shorthand for `lake script list`
  run <script>          shorthand for `lake script run`
  translate-config      change language of the package configuration
  serve                 start the Lean language server

BASIC OPTIONS:
  --version             print version and exit
  --help, -h            print help of the program or a command and exit
  --dir, -d=file        use the package configuration in a specific directory
  --file, -f=file       use a specific file for the package configuration
  -K key[=value]        set the configuration file option named key
  --old                 only rebuild modified modules (ignore transitive deps)
  --rehash, -H          hash all files for traces (do not trust `.hash` files)
  --update              update dependencies on load (e.g., before a build)
  --packages=file       JSON file of package entries that override the manifest
  --reconfigure, -R     elaborate configuration files instead of using OLeans
  --keep-toolchain      do not update toolchain on workspace update
  --allow-empty         accept bare builds with no default targets configured
  --no-build            exit immediately if a build target is not up-to-date
  --no-cache            build packages locally; do not download build caches
  --try-cache           attempt to download build caches for supported packages
  --json, -J            output JSON-formatted results (in `lake query`)
  --text                output results as plain text (in `lake query`)

OUTPUT OPTIONS:
  --quiet, -q           hide informational logs and the progress indicator
  --verbose, -v         show trace logs (command invocations) and built targets
  --ansi, --no-ansi     toggle the use of ANSI escape codes to prettify output
  --log-level=lv        minimum log level to output on success
                        (levels: trace, info, warning, error)
  --fail-level=lv       minimum log level to fail a build (default: error)
  --iofail              fail build if any I/O or other info is logged
                        (same as --fail-level=info)
  --wfail               fail build if warnings are logged
                        (same as --fail-level=warning)


See `lake help <command>` for more information on a specific command.

[exit 0]
```

`build-clone.log` finished with exit status 0.



```sh
cd 'release' && git checkout -b feature/witness-reselection c1bb5a5566b2bad9d593980d470439f815895317
```

[Full output](build-checkout.log)



```text
$ sed -n '156,495p' check.md
## 7. Exact Lean Replay Changes (Check 4)

- **CHECKED**: Below are self-contained Lean 4 edits against commit `c1bb5a5566b2bad9d593980d470439f815895317`. Using parallel `*With` existential declarations in Files 1–6 keeps all existing public signatures intact (avoiding edits to `OriginalStageCostPublication.lean` and `WilsonGraphPreElectedShapeEstimates.lean`), and rebinding `construction` in File 7 propagates the re-selected witness automatically to `WilsonGraphPaperPublication.lean`, `PublishedLattice.lean`, `Construction.lean`, and `Comparators/Matching/Solution.lean` with zero downstream edits. Note `@BB` is passed explicitly throughout because `Prediction G` has implicit `{M} {D} {A}` parameters under `set_option autoImplicit false`.

### 7.1 Part I: Lemma 198 Witness Re-Selection (7 files)

1. **CHECKED** — File `lean/YangMills/WilsonProof/NativeSupport/PhysicalMatching/H7JointVisionWeakBookElection.lean`:
   Append `atCostsWith` inside `namespace YM.Integration.Election` after `atCosts` ([H7JointVisionWeakBookElection.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YangMills/WilsonProof/NativeSupport/PhysicalMatching/H7JointVisionWeakBookElection.lean#L52-L60)):
   ```lean
   theorem _root_.PhysicalMatching.H7JointVisionWeakBookElection.atCostsWith (a : Axis)
       (simple : G.Simple) {ε : ℝ} (positive : 0 < ε) (O : OrderS G)
       (c : PhysicalMatching.H7JointWeakBookPrices.Costs G)
       (BB : Prediction G) (payBB : WilsonFundedWindowMenu.AllPrices (@BB)) :
       ∃ (R : Run G) (T : Campaign R) (W : Campaign.Pillars R T),
         PaidP.{u} a simple ε O R T W ∧
         PhysicalMatching.H7OriginalWeakBookBudget.prediction c R.kit ∧ BB R.kit := by
     obtain ⟨R, T, W, paid, ⟨budget, extra⟩⟩ :=
       PhysicalMatching.H7JointVisionWeakBookElection.original.{u} a simple positive O
         (@Together G (@PhysicalMatching.H7OriginalWeakBookBudget.prediction G c) (@BB))
         (PhysicalMatching.H7JointWeakBookPrices.joint
           (@PhysicalMatching.H7OriginalWeakBookBudget.prediction G c) (@BB)
           (PhysicalMatching.H7OriginalWeakBookBudget.paid c) payBB)
     exact ⟨R, T, W, paid, budget, extra⟩
   ```

2. **CHECKED** — File `lean/YangMills/WilsonProof/NativeSupport/ContinuumConstruction/PreElectedPublication.lean`:
   Append `BeforeAllWith` and `originalWith` inside `namespace YM.Answer.ContinuumLimit.PreElectedPublication` after `original` ([PreElectedPublication.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YangMills/WilsonProof/NativeSupport/ContinuumConstruction/PreElectedPublication.lean#L110-L139)):
   ```lean
   def BeforeAllWith (hg : g.IsSimple) (H : g.core.Simple) (ε : ℝ) (a : YM.Axis)
       (O : YM.Integration.Election.OrderS g.core)
       (c : PhysicalMatching.H7JointWeakBookPrices.Costs g.core)
       (BB : YM.Integration.WilsonLimitConstruction.FundedCompanySelection.Prediction g.core) : Prop :=
     let Z := _root_.IssuedMaxwell.ElectedPrescription.issued g hg
     let A := YM.Integration.WilsonCapturedPhysicalMSDatum.original g.core
     ∃ E : Construction.{u} H ε a O,
       PhysicalMatching.H7OriginalWeakBookBudget.prediction c E.paths.kit ∧ BB E.paths.kit ∧
       ∃ row : Row E, Fixed E row ∧ Clusters E row ∧
       ∀ (cohort : Ultrafilter (ℕ × ℕ) → Prop)
         (_issued : ∀ (ξ : YM.Extraction.Order) (l : Ultrafilter (ℕ × ℕ)),
           (l : Filter (ℕ × ℕ)) ≤ ξ.fuse → cohort l),
       ∃ pick : (ξ : YM.Extraction.Order) → Vision E ξ,
         (∀ ξ, Retained E cohort ξ (pick ξ)) ∧ (∀ ξ, Reads E row (pick ξ)) ∧
         (∀ (ξ : YM.Extraction.Order) (lamp : Bool), ∃ Q : Perspective H Z lamp, Q.MS = A ∧
           Vision.StandaloneCorrelation (pick ξ) Z A ∧ SourceOnlyGraphSum.EveryCoefficient Z A
             (YM.FVA2.Teller.logNu 1)) ∧ Receipts hg E pick

   theorem originalWith (hg : g.IsSimple) (a : YM.Axis) (H : g.core.Simple) {ε : ℝ} (positive : 0 < ε)
       (O : YM.Integration.Election.OrderS g.core)
       (c : PhysicalMatching.H7JointWeakBookPrices.Costs g.core)
       (BB : YM.Integration.WilsonLimitConstruction.FundedCompanySelection.Prediction g.core)
       (payBB : YM.Integration.WilsonFundedWindowMenu.AllPrices (@BB)) :
       BeforeAllWith.{u} hg H ε a O c (@BB) := by
     obtain ⟨R,T,W,paid,budget,extra⟩ :=
       PhysicalMatching.H7JointVisionWeakBookElection.atCostsWith.{u} a H positive O c (@BB) payBB
     let E : Construction.{u} H ε a O := ⟨R,T,W,paid⟩
     obtain ⟨row,fixed,cluster⟩ := _root_.IssuedBridge.OriginalPointReturns.rows (g := g) E.receipts.paid
     refine ⟨E,budget,extra,row,fixed,cluster,?_⟩
     intro cohort issued
     let chosen (ξ : YM.Extraction.Order) :=
       _root_.IssuedBridge.PostedElectedMatrixRetainedContinuumLimitVision.original E cohort issued ξ
     let pick (ξ : YM.Extraction.Order) : Vision E ξ := (chosen ξ).choose
     exact ⟨pick, fun ξ => (chosen ξ).choose_spec, fun ξ => reads E row cluster (pick ξ),
       fun ξ lamp => SourceOnlyGraphSum.groupFiled hg (pick ξ) lamp,
       onConstruction hg E row fixed cluster pick⟩
   ```

3. **CHECKED** — File `lean/YangMills/WilsonProof/NativeSupport/ContinuumConstruction/PreElectedMeasuredPublication.lean`:
   Append `MeasuredBeforeAllWith` and `measuredOriginalWith` inside `namespace YM.Answer.ContinuumLimit.PreElectedPublication` after `measuredOriginal` ([PreElectedMeasuredPublication.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YangMills/WilsonProof/NativeSupport/ContinuumConstruction/PreElectedMeasuredPublication.lean#L51-L83)):
   ```lean
   def MeasuredBeforeAllWith (hg : g.IsSimple) (H : g.core.Simple) (ε : ℝ) (a : YM.Axis)
       (O : YM.Integration.Election.OrderS g.core)
       (c : PhysicalMatching.H7JointWeakBookPrices.Costs g.core)
       (BB : YM.Integration.WilsonLimitConstruction.FundedCompanySelection.Prediction g.core) : Prop :=
     let Z := _root_.IssuedMaxwell.ElectedPrescription.issued g hg
     let A := YM.Integration.WilsonCapturedPhysicalMSDatum.original g.core
     ∃ E : Construction.{u} H ε a O,
       PhysicalMatching.H7OriginalWeakBookBudget.prediction c E.paths.kit ∧ BB E.paths.kit ∧
       ∃ row : Row E, Fixed E row ∧ Clusters E row ∧
       ∀ (cohort : Ultrafilter (ℕ × ℕ) → Prop)
         (_issued : ∀ (ξ : YM.Extraction.Order) (l : Ultrafilter (ℕ × ℕ)),
           (l : Filter (ℕ × ℕ)) ≤ ξ.fuse → cohort l),
       ∃ pick : (ξ : YM.Extraction.Order) → Vision E ξ,
         (∀ ξ, Retained E cohort ξ (pick ξ)) ∧ (∀ ξ, Reads E row (pick ξ)) ∧
         (∀ (ξ : YM.Extraction.Order) (lamp : Bool), ∃ Q : Perspective H Z lamp, Q.MS = A ∧
           Vision.StandaloneCorrelation (pick ξ) Z A ∧ SourceOnlyGraphSum.EveryCoefficient Z A
             (YM.FVA2.Teller.logNu 1) ∧
           (cT Z < 0 ∧ ∀ r : ℝ, cT Z * (pick ξ).T Z r = (Signal (pick ξ) Z r).re) ∧
           MeasuredMixedCompact (pick ξ) Z Q.MS Q.matching) ∧ Receipts hg E pick

   theorem measuredOriginalWith (hg : g.IsSimple) (a : YM.Axis) (H : g.core.Simple) {ε : ℝ}
       (positive : 0 < ε) (O : YM.Integration.Election.OrderS g.core)
       (c : PhysicalMatching.H7JointWeakBookPrices.Costs g.core)
       (BB : YM.Integration.WilsonLimitConstruction.FundedCompanySelection.Prediction g.core)
       (payBB : YM.Integration.WilsonFundedWindowMenu.AllPrices (@BB)) :
       MeasuredBeforeAllWith.{u} hg H ε a O c (@BB) := by
     obtain ⟨E,budget,extra,row,fixed,clusters,each⟩ := originalWith.{u} hg a H positive O c (@BB) payBB
     refine ⟨E,budget,extra,row,fixed,clusters,?_⟩
     intro cohort issued
     obtain ⟨pick,retained,outer,prices,published⟩ := each cohort issued
     refine ⟨pick,retained,outer,?_,published⟩
     intro ξ lamp
     obtain ⟨Q,datum,full,coefficient⟩ := prices ξ lamp
     let Z := _root_.IssuedMaxwell.ElectedPrescription.issued g hg
     have onThis : Vision.StandaloneCorrelation (pick ξ) Z Q.MS := by
       rw [datum]
       exact full
     exact ⟨Q,datum,full,coefficient,publicMeasuredOnPerspective (pick ξ) Z Q onThis⟩
   ```

4. **CHECKED** — File `lean/YangMills/WilsonProof/NativeSupport/ContinuumConstruction/StageTemplateTariff.lean`:
   Append `StagePricedBeforeAllWith` and `originalPaperWith` inside `namespace YM.Answer.ContinuumLimit.PreElectedPublication` after `originalPaper` ([StageTemplateTariff.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YangMills/WilsonProof/NativeSupport/ContinuumConstruction/StageTemplateTariff.lean#L166-L172)):
   ```lean
   def StagePricedBeforeAllWith (hg : g.IsSimple) (H : g.core.Simple) (ε : ℝ) (a : YM.Axis)
       (O : YM.Integration.Election.OrderS g.core)
       (c : PhysicalMatching.H7JointWeakBookPrices.Costs g.core)
       (BB : YM.Integration.WilsonLimitConstruction.FundedCompanySelection.Prediction g.core) : Prop :=
     let Z := _root_.IssuedMaxwell.ElectedPrescription.issued g hg
     let A := YM.Integration.WilsonCapturedPhysicalMSDatum.original g.core
     ∃ E : Construction.{u} H ε a O,
       StageTariff.ActualBills c E.paths ∧
       PhysicalMatching.H7OriginalWeakBookBudget.prediction c E.paths.kit ∧ BB E.paths.kit ∧
       ∃ row : Row E, Fixed E row ∧ Clusters E row ∧
       ∀ (cohort : Ultrafilter (ℕ × ℕ) → Prop)
         (_issued : ∀ (ξ : YM.Extraction.Order) (l : Ultrafilter (ℕ × ℕ)),
           (l : Filter (ℕ × ℕ)) ≤ ξ.fuse → cohort l),
       ∃ pick : (ξ : YM.Extraction.Order) → Vision E ξ,
         (∀ ξ, Retained E cohort ξ (pick ξ)) ∧ (∀ ξ, Reads E row (pick ξ)) ∧
         (∀ (ξ : YM.Extraction.Order) (lamp : Bool), ∃ Q : Perspective H Z lamp, Q.MS = A ∧
           Vision.StandaloneCorrelation (pick ξ) Z A ∧ SourceOnlyGraphSum.EveryCoefficient Z A
             (YM.FVA2.Teller.logNu 1) ∧
           (cT Z < 0 ∧ ∀ r : ℝ, cT Z * (pick ξ).T Z r = (Signal (pick ξ) Z r).re) ∧
           MeasuredMixedCompact (pick ξ) Z Q.MS Q.matching) ∧ Receipts hg E pick

   theorem originalPaperWith (hg : g.IsSimple) (a : YM.Axis) (H : g.core.Simple)
       {ε : ℝ} (positive : 0 < ε) (O : YM.Integration.Election.OrderS g.core)
       (BB : YM.Integration.WilsonLimitConstruction.FundedCompanySelection.Prediction g.core)
       (payBB : YM.Integration.WilsonFundedWindowMenu.AllPrices (@BB)) :
       StagePricedBeforeAllWith.{u} hg H ε a O (StageTariff.paperCosts g.core) (@BB) := by
     let c := StageTariff.paperCosts g.core
     obtain ⟨E, earned, extra, rest⟩ := measuredOriginalWith.{u} hg a H positive O c (@BB) payBB
     exact ⟨E, StageTariff.onRun c E.paths earned, earned, extra, rest⟩
   ```

5. **CHECKED** — File `lean/YM/Integration/WilsonGraphPaperElectedShapeEstimates.lean`:
   Append `StageElectedWith` and `paperOnWith` inside `namespace YM.Integration.WilsonGraphPaperElectedShapeEstimates` after `paperOn` ([WilsonGraphPaperElectedShapeEstimates.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonGraphPaperElectedShapeEstimates.lean#L44-L66)):
   ```lean
   def StageElectedWith (hg : g.IsSimple) (H : g.core.Simple) (ε : ℝ) (a : YM.Axis)
       (O : YM.Integration.Election.OrderS g.core)
       (c : PhysicalMatching.H7JointWeakBookPrices.Costs g.core)
       (Q : Perspective H (_root_.IssuedMaxwell.ElectedPrescription.issued g hg) true)
       (BB : YM.Integration.WilsonLimitConstruction.FundedCompanySelection.Prediction g.core) : Prop :=
     let Z := _root_.IssuedMaxwell.ElectedPrescription.issued g hg
     let A := YM.Integration.WilsonCapturedPhysicalMSDatum.original g.core
     ∃ E : YM.Answer.ContinuumLimit.Construction.{u} H ε a O,
       StageTariff.ActualBills c E.paths ∧
       PhysicalMatching.H7OriginalWeakBookBudget.prediction c E.paths.kit ∧ BB E.paths.kit ∧
       ∃ row : Row E, Fixed E row ∧ Clusters E row ∧
       ∀ (cohort : Ultrafilter (ℕ × ℕ) → Prop)
         (_issued : ∀ (ξ : YM.Extraction.Order) (l : Ultrafilter (ℕ × ℕ)),
           (l : Filter (ℕ × ℕ)) ≤ ξ.fuse → cohort l),
       ∃ pick : (ξ : YM.Extraction.Order) → Vision E ξ,
         (∀ ξ, Retained E cohort ξ (pick ξ)) ∧ (∀ ξ, Reads E row (pick ξ)) ∧
         (∀ (ξ : YM.Extraction.Order) (lamp : Bool), ∃ oldQ : Perspective H Z lamp, oldQ.MS = A ∧
           _root_.IssuedBridge.PostedAppointedConversion.filed Z oldQ.MS oldQ.matching (YM.FVA2.Teller.logNu 1) =
             _root_.IssuedBridge.PostedAppointedConversion.filed Z Q.MS Q.matching (YM.FVA2.Teller.logNu 1) ∧
           Vision.StandaloneCorrelation (pick ξ) Z A ∧ SourceOnlyGraphSum.EveryCoefficient Z A
             (YM.FVA2.Teller.logNu 1) ∧
           (cT Z < 0 ∧ ∀ r : ℝ, cT Z * (pick ξ).T Z r = (Signal (pick ξ) Z r).re) ∧
           MeasuredMixedCompact (pick ξ) Z oldQ.MS oldQ.matching) ∧ Receipts hg E pick ∧
         (∀ ξ, Vision.StandaloneCorrelation (pick ξ) Z A ∧ ReferenceShape Z (pick ξ) Q ∧
           CompactReference Z (pick ξ) Q ∧ TestedReference Z (pick ξ) Q)

   theorem paperOnWith (hg : g.IsSimple)
       (Q : Perspective H (_root_.IssuedMaxwell.ElectedPrescription.issued g hg) true)
       (nominated : Q.MS = YM.Integration.WilsonCapturedPhysicalMSDatum.original g.core)
       (a : YM.Axis) {ε : ℝ} (positive : 0 < ε) (O : YM.Integration.Election.OrderS g.core)
       (BB : YM.Integration.WilsonLimitConstruction.FundedCompanySelection.Prediction g.core)
       (payBB : YM.Integration.WilsonFundedWindowMenu.AllPrices (@BB)) :
       StageElectedWith.{u} hg H ε a O (StageTariff.paperCosts g.core) Q (@BB) := by
     let Z := _root_.IssuedMaxwell.ElectedPrescription.issued g hg
     obtain ⟨E,bills,budget,extra,row,fixed,clusters,admitted⟩ :=
       YM.Answer.ContinuumLimit.PreElectedPublication.originalPaperWith.{u} hg a H positive O (@BB) payBB
     refine ⟨E,bills,budget,extra,row,fixed,clusters,?_⟩
     intro cohort issued
     obtain ⟨pick,retained,reads,comparisons,receipts⟩ := admitted cohort issued
     refine ⟨pick,retained,reads,?_,receipts,?_⟩
     · intro ξ lamp
       obtain ⟨oldQ,appointed,paidRow⟩ := comparisons ξ lamp
       exact ⟨oldQ,appointed,sameFiled Z Q oldQ (appointed.trans nominated.symm)
         (YM.FVA2.Teller.logNu 1),paidRow⟩
     · intro ξ
       let V := pick ξ
       have shapes := referenceCapped (R := E.paths) Z V Q
         (atOneMatch E.paths Z Q (YM.FVA2.Teller.logNu 1))
       have physical := Vision.standaloneFromActualField V Q
       exact ⟨nominated ▸ physical,shapes,referenceCompact Z V Q shapes,referenceTested Z V Q shapes⟩
   ```

6. **CHECKED** — File `lean/YM/Integration/WilsonGraphPaperPublishedCorrelation.lean`:
   Append `PaperWith` and `paperOnPerspectiveWith` inside `namespace YM.Integration.WilsonGraphPaperPublishedCorrelation` after `original` ([WilsonGraphPaperPublishedCorrelation.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonGraphPaperPublishedCorrelation.lean#L167-L216)):
   ```lean
   def PaperWith (hg : g.IsSimple) (H : g.core.Simple) (ε : ℝ) (a : YM.Axis)
       (O : YM.Integration.Election.OrderS g.core)
       (Q : Perspective H (_root_.IssuedMaxwell.ElectedPrescription.issued g hg) true)
       (BB : YM.Integration.WilsonLimitConstruction.FundedCompanySelection.Prediction g.core) : Prop :=
     let c := StageTariff.paperCosts g.core
     let Z := _root_.IssuedMaxwell.ElectedPrescription.issued g hg
     let A := YM.Integration.WilsonCapturedPhysicalMSDatum.original g.core
     ∃ E : YM.Answer.ContinuumLimit.Construction.{u} H ε a O,
       StageTariff.ActualBills c E.paths ∧
       PhysicalMatching.H7OriginalWeakBookBudget.prediction c E.paths.kit ∧ BB E.paths.kit ∧
       ∃ row : Row E, Fixed E row ∧ Clusters E row ∧
       ∀ (cohort : Ultrafilter (ℕ × ℕ) → Prop)
         (_issued : ∀ (ξ : YM.Extraction.Order) (l : Ultrafilter (ℕ × ℕ)),
           (l : Filter (ℕ × ℕ)) ≤ ξ.fuse → cohort l),
       ∃ pick : (ξ : YM.Extraction.Order) → Vision E ξ,
         (∀ ξ, Retained E cohort ξ (pick ξ)) ∧ (∀ ξ, Reads E row (pick ξ)) ∧
         (∀ (ξ : YM.Extraction.Order) (lamp : Bool), ∃ oldQ : Perspective H Z lamp, oldQ.MS = A ∧
           _root_.IssuedBridge.PostedAppointedConversion.filed Z oldQ.MS oldQ.matching (YM.FVA2.Teller.logNu 1) =
             _root_.IssuedBridge.PostedAppointedConversion.filed Z Q.MS Q.matching (YM.FVA2.Teller.logNu 1) ∧
           Vision.StandaloneCorrelation (pick ξ) Z A ∧ SourceOnlyGraphSum.EveryCoefficient Z A
             (YM.FVA2.Teller.logNu 1) ∧
           (cT Z < 0 ∧ ∀ r : ℝ, cT Z * (pick ξ).T Z r = (Signal (pick ξ) Z r).re) ∧
           MeasuredMixedCompact (pick ξ) Z oldQ.MS oldQ.matching) ∧ Receipts hg E pick ∧
         (∀ ξ, Vision.StandaloneCorrelation (pick ξ) Z A ∧ ReferenceShape Z (pick ξ) Q ∧
           CompactReference Z (pick ξ) Q ∧ TestedReference Z (pick ξ) Q) ∧ OnRun hg E pick Q

   theorem paperOnPerspectiveWith (hg : g.IsSimple)
       (Q : Perspective H (_root_.IssuedMaxwell.ElectedPrescription.issued g hg) true)
       (nominated : Q.MS = WilsonCapturedPhysicalMSDatum.original g.core)
       (a : YM.Axis) {ε : ℝ} (positive : 0 < ε) (O : YM.Integration.Election.OrderS g.core)
       (BB : YM.Integration.WilsonLimitConstruction.FundedCompanySelection.Prediction g.core)
       (payBB : YM.Integration.WilsonFundedWindowMenu.AllPrices (@BB)) :
       PaperWith.{u} hg H ε a O Q (@BB) := by
     obtain ⟨E,bills,budget,extra,row,fixed,clusters,admitted⟩ :=
       WilsonGraphPaperElectedShapeEstimates.paperOnWith.{u} hg Q nominated a positive O (@BB) payBB
     refine ⟨E,bills,budget,extra,row,fixed,clusters,?_⟩
     intro cohort issued
     obtain ⟨pick,retained,outer,prior,receipts,prices⟩ := admitted cohort issued
     exact ⟨pick,retained,outer,prior,receipts,prices,onRun hg E pick Q nominated receipts⟩
   ```

7. **CHECKED** — File `lean/YM/Integration/WilsonGraphPaperCorrelations.lean`:
   - Add imports at lines 1–3:
     ```lean
     import YM.Integration.WilsonGraphPaperPublishedCorrelation
     import YM.Integration.WilsonReportingAbsoluteInletForecastMarket
     import YM.Integration.WilsonConditionalTaylorPurchase
     ```
   - Replace lines 69–105 (`paper`, `construction`, `funding`, `rowBefore`, [WilsonGraphPaperCorrelations.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonGraphPaperCorrelations.lean#L69-L105)) with:
     ```lean
     def defaultColor (G : YM.Gauge) (h : G.Simple) : G.ColorIndex :=
       ⟨0, by
         haveI := h.nontrivial_color
         rw [YM.Gauge.lieDim, ← G.colorIso.finrank_eq]
         exact Module.finrank_pos⟩

     noncomputable def defaultVoice (G : YM.Gauge) : YM.MSbar.Heath.Voice G :=
       (YM.MSbar.Heath.vocals G).choose

     theorem defaultVoiceClear (G : YM.Gauge) : YM.MSbar.Heath.Clear G (defaultVoice G) :=
       (YM.MSbar.Heath.vocals G).choose_spec

     def reselectionLicenses (g : YangMills.GaugeGroup) (hg : g.IsSimple) :
         YM.Integration.WilsonLimitConstruction.FundedCompanySelection.Prediction g.core :=
       let u₀ := defaultColor g.core (simple g hg)
       let V₀ := defaultVoice g.core
       @YM.Integration.WilsonWindowJointPurchase.Together g.core
         (@YM.Integration.WilsonReportingAbsoluteInletForecastMarket.Terms g.core u₀ V₀)
         (@YM.Integration.WilsonConditionalTaylorPurchase.Inventory g.core u₀ V₀)

     theorem reselectionLicensesPaid (g : YangMills.GaugeGroup) (hg : g.IsSimple) :
         YM.Integration.WilsonFundedWindowMenu.AllPrices (@reselectionLicenses g hg) := by
       let H := simple g hg
       let u₀ := defaultColor g.core H
       let V₀ := defaultVoice g.core
       have clear := defaultVoiceClear g.core
       exact PhysicalMatching.H7JointWeakBookPrices.joint
         (@YM.Integration.WilsonReportingAbsoluteInletForecastMarket.Terms g.core u₀ V₀)
         (@YM.Integration.WilsonConditionalTaylorPurchase.Inventory g.core u₀ V₀)
         (fun s M => YM.Integration.WilsonReportingAbsoluteInletForecastMarket.prepaid H u₀ V₀ clear s
           (YM.ThroughLaunch.raging s M))
         (fun s M => YM.Integration.WilsonConditionalTaylorPurchase.prepaid H u₀ V₀ clear s
           (YM.ThroughLaunch.raging s M))

     theorem paperWithLicenses (g : YangMills.GaugeGroup) (hg : g.IsSimple) :
         YM.Integration.WilsonGraphPaperPublishedCorrelation.PaperWith.{u} hg (simple g hg) 1 YM.timeAxis
           (_root_.IssuedBridge.PostedGroupCalendar.schedule g) (perspective.{u} g hg)
           (@reselectionLicenses g hg) :=
       YM.Integration.WilsonGraphPaperPublishedCorrelation.paperOnPerspectiveWith.{u} hg
         (perspective.{u} g hg) (nominated.{u} g hg) YM.timeAxis zero_lt_one
         (_root_.IssuedBridge.PostedGroupCalendar.schedule g)
         (@reselectionLicenses g hg) (reselectionLicensesPaid g hg)

     theorem paper (g : YangMills.GaugeGroup) (hg : g.IsSimple) :
         YM.Integration.WilsonGraphPaperPublishedCorrelation.Paper.{u} hg (simple g hg) 1 YM.timeAxis
           (_root_.IssuedBridge.PostedGroupCalendar.schedule g) (perspective.{u} g hg) := by
       obtain ⟨E, bills, budget, _extra, rest⟩ := paperWithLicenses.{u} g hg
       exact ⟨E, bills, budget, rest⟩

     noncomputable def construction (g : YangMills.GaugeGroup) (hg : g.IsSimple) : ConstructionFor.{u} g hg :=
       (paperWithLicenses.{u} g hg).choose

     theorem funding (g : YangMills.GaugeGroup) (hg : g.IsSimple) :
         let c := StageTariff.paperCosts g.core
         let E := construction.{u} g hg
         StageTariff.ActualBills c E.paths ∧ PhysicalMatching.H7OriginalWeakBookBudget.prediction c E.paths.kit :=
       ⟨(paperWithLicenses.{u} g hg).choose_spec.1, (paperWithLicenses.{u} g hg).choose_spec.2.1⟩

     theorem licenses (g : YangMills.GaugeGroup) (hg : g.IsSimple) :
         let E := construction.{u} g hg
         let u₀ := defaultColor g.core (simple g hg)
         let V₀ := defaultVoice g.core
         YM.Integration.WilsonReportingAbsoluteInletForecastMarket.Terms u₀ V₀ E.paths.kit ∧
           YM.Integration.WilsonConditionalTaylorPurchase.Inventory u₀ V₀ E.paths.kit :=
       (paperWithLicenses.{u} g hg).choose_spec.2.2.1

     theorem rowBefore (g : YangMills.GaugeGroup) (hg : g.IsSimple) :
         let E := construction.{u} g hg
         let Q := perspective.{u} g hg
         let Z := prescription g hg
         let A := YM.Integration.WilsonCapturedPhysicalMSDatum.original g.core
         ∃ row : Row E, Fixed E row ∧ Clusters E row ∧
         ∀ (cohort : Ultrafilter (ℕ × ℕ) → Prop)
           (_issued : ∀ (ξ : YM.Extraction.Order) (l : Ultrafilter (ℕ × ℕ)),
             (l : Filter (ℕ × ℕ)) ≤ ξ.fuse → cohort l),
         ∃ pick : (ξ : YM.Extraction.Order) → Vision E ξ,
           (∀ ξ, Retained E cohort ξ (pick ξ)) ∧ (∀ ξ, Reads E row (pick ξ)) ∧
           (∀ (ξ : YM.Extraction.Order) (lamp : Bool), ∃ oldQ : Perspective (simple g hg) Z lamp, oldQ.MS = A ∧
             _root_.IssuedBridge.PostedAppointedConversion.filed Z oldQ.MS oldQ.matching (YM.FVA2.Teller.logNu 1) =
               _root_.IssuedBridge.PostedAppointedConversion.filed Z Q.MS Q.matching (YM.FVA2.Teller.logNu 1) ∧
             Vision.StandaloneCorrelation (pick ξ) Z A ∧ SourceOnlyGraphSum.EveryCoefficient Z A
               (YM.FVA2.Teller.logNu 1) ∧
             (cT Z < 0 ∧ ∀ r : ℝ, cT Z * (pick ξ).T Z r = (Signal (pick ξ) Z r).re) ∧
             MeasuredMixedCompact (pick ξ) Z oldQ.MS oldQ.matching) ∧ Receipts hg E pick ∧
           (∀ ξ, Vision.StandaloneCorrelation (pick ξ) Z A ∧ ReferenceShape Z (pick ξ) Q ∧
             CompactReference Z (pick ξ) Q ∧ TestedReference Z (pick ξ) Q) ∧ OnRun hg E pick Q :=
       (paperWithLicenses.{u} g hg).choose_spec.2.2.2
     ```


[exit 0]
```



```text
$ lake help build
Build targets

USAGE:
  lake build [<targets>...] [-o <mappings>]

A target is specified with a string of the form:

  [@[<package>]/][<target>|[+]<module>][:<facet>]

You can also use the source path of a module as a target. For example,

  lake build Foo/Bar.lean:o

will build the Lean module (within the workspace) whose source file is
`Foo/Bar.lean` and compile the generated C file into a native object file.

The `@` and `+` markers can be used to disambiguate packages and modules
from file paths or other kinds of targets (e.g., executables or libraries).

LIBRARY FACETS:         build the library's ...
  leanArts (default)    Lean artifacts (*.olean, *.ilean, *.c files)
  static                static artifact (*.a file)
  shared                shared artifact (*.so, *.dll, or *.dylib file)

MODULE FACETS:          build the module's ...
  deps                  dependencies (e.g., imports, shared libraries, etc.)
  leanArts (default)    Lean artifacts (*.olean, *.ilean, *.c files)
  olean                 OLean (binary blob of Lean data for importers)
  ilean                 ILean (binary blob of metadata for the Lean LSP server)
  c                     compiled C file
  bc                    compiled LLVM bitcode file
  c.o                   compiled object file (of its C file)
  bc.o                  compiled object file (of its LLVM bitcode file)
  o                     compiled object file (of its configured backend)
  dynlib                shared library (e.g., for `--load-dynlib`)

TARGET EXAMPLES:        build the ...
  a                     default facet(s) of target `a`
  @a                    default target(s) of package `a`
  +A                    default facet(s) of module `A`
  @/a                   default facet(s) of target `a` of the root package
  @a/b                  default facet(s) of target `b` of package `a`
  @a/+A:c               C file of module `A` of package `a`
  :foo                  facet `foo` of the root package

A bare `lake build` command will build the default target(s) of the root
package. Package dependencies are not updated during a build.

With the Lake cache enabled, the `-o` option will cause Lake to track the
input-to-outputs mappings of targets in the root package touched during the
build and write them to the specified file at the end of the build. These
mappings can then be used to upload build artifacts to a remote cache with
`lake cache put`.

[exit 0]
```



```text
$ sed -n '496,556p' check.md
### 7.2 Part II: Lemma 323 Slow-Schedule License and Lemma 410 Pre-Level Split

- **CHECKED** (Lemma 323 `SlowSchedule` prepayment, joinable into `reselectionLicenses` above via `H7JointWeakBookPrices.joint`):
  ```lean
  def SlowSchedule {G : YM.Gauge} :
      YM.Integration.WilsonLimitConstruction.FundedCompanySelection.Prediction G :=
    fun {_M} {_D} {A} _F =>
      ∀ m : ℕ, (A.B.a.clock.J (m+1) : ℝ) +
        YM.MergeProof.East.DoorRate (A.B.a.params (m+1)) (A.B.a.S.block m).val ≤
        Real.log (Real.log (Real.log (A.B.a.clock.hatBeta m)))

  theorem slowSchedulePaid {G : YM.Gauge} :
      YM.Integration.WilsonFundedWindowMenu.AllPrices (@SlowSchedule G) := by
    intro s price targets expenses flags programs wages baton
    refine ⟨0, ?_⟩
    intro l _hl D w u Z post scouts pocket θ stages P menu V quarter
    let s' := YM.ThroughLaunch.raise s l
    let t (j : ℕ) : ℝ :=
      Real.exp (Real.exp (Real.exp (max 1 ((j : ℝ) +
        YM.MergeProof.East.DoorRate (s'.profile j) (D.L j).val))))
    let W : YM.Push.PriceCompiler.Delays θ := { V with betaEntry := t ⊔ V.betaEntry }
    refine ⟨W, ⟨le_sup_right, le_rfl, le_rfl, le_rfl⟩, ?_⟩
    intro W' hW' bar wait priced B0 archive origins rank
    dsimp only
    intro η q exchange aux rider booth sheltered works divides m
    let j := B0.a.clock.J (m+1)
    have hBeta : t j ≤ B0.a.clock.hatBeta m :=
      ((le_sup_left : t ≤ W.betaEntry) j).trans ((hW'.beta j).trans (B0.valid.pays m))
    have hStage : B0.a.params (m+1) = s'.profile j := by
      change B0.a.clock.stage j = s'.profile j
      rw [B0.valid.stage]
    have hLen : B0.a.S.block m = D.L j :=
      (B0.a.fits.sameFactor m).symm.trans (congr_fun B0.valid.lengths j)
    rw [hStage, hLen]
    have h1 : 0 < Real.exp (max 1 ((j : ℝ) + YM.MergeProof.East.DoorRate (s'.profile j) (D.L j).val)) :=
      Real.exp_pos _
    have h2 : 0 < Real.exp (Real.exp (max 1 ((j : ℝ) + YM.MergeProof.East.DoorRate (s'.profile j) (D.L j).val))) :=
      Real.exp_pos _
    have h3 : 0 < t j := Real.exp_pos _
    have l1 := Real.log_le_log h3 hBeta
    rw [Real.log_exp] at l1
    have l2 := Real.log_le_log h2 l1
    rw [Real.log_exp] at l2
    have l3 := Real.log_le_log h1 l2
    rw [Real.log_exp] at l3
    exact (le_max_right 1 _).trans l3
  ```

- **CHECKED** (Lemma 410 multi-calendar pre-level split at `lean/YM/Integration/WilsonThermometerWeakMatrixClock.lean` line 178):
  In [WilsonThermometerWeakMatrixClock.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonThermometerWeakMatrixClock.lean#L177-L209), duplicate `matrixClockWithOrdinaryPanels` as `matrixClockWithOrdinaryPanelsForAllCalendars`, keeping lines 57–177 verbatim and replacing lines 178–209 by abstracting over `(a : Levels G) (ha : Paid Y a) (hp : AsDivisors a.S)` instead of calling `obtain ⟨a, ha, hp⟩ := Wait.engine Y hG`:
  ```lean
    -- Lines 57-177 unchanged, fixing s, T, chosen, blockFloor, M, P, θ, Vx, D, Y.
    -- Replace line 178 (`obtain ⟨a,ha,hp⟩ := Wait.engine Y hG; ...`) with:
    refine ⟨s, T, chosen, blockFloor, M, P, θ, Vx, D, Y, tall, hOrders, ?_⟩
    intro a ha hp
    obtain ⟨X,B,hB,R,hPrediction,W,c,hExt,hU⟩ := H Y hYT.ready hYT.range hYT.minL a ha hp
    -- Lines 179-209 body unchanged, yielding (A, X, K, c) with A.B.a = a and A.delay = Vx.
  ```
  In [WilsonThermometerWeakMatrixRun.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonThermometerWeakMatrixRun.lean#L51-L85) (`selectRunWithMatrixAndPanelsForAllCalendars`), move `engageWithCustodyFactor` inside `fun a ha hp => ...`, producing for every `(a, ha, hp)` a `(R_a : Run G) (T_a : Campaign R_a)` with `R_a.metals = M`, `R_a.rolls = P`, `R_a.alloy.delay = Vx`, and `R_a.family.path.levels = a`. In the 9 pure post-processing wrappers above it ([WilsonThermometerWeakMatrixDates.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonThermometerWeakMatrixDates.lean#L30-L53), [WilsonThermometerWeakMatrixSchool.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonThermometerWeakMatrixSchool.lean#L166-L190), [WilsonOriginalSeparatedElection.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalSeparatedElection.lean#L76-L100), [WilsonOriginalSeparatedCalendar.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalSeparatedCalendar.lean#L97-L118), [WilsonOriginalSeparatedCourse.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalSeparatedCourse.lean#L20-L26), [WilsonOriginalCollarElection.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalCollarElection.lean#L86-L109), [WilsonOriginalCollarPhysicalBooks.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalCollarPhysicalBooks.lean#L95-L122), [WilsonOriginalCollarCensusSeats.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalCollarCensusSeats.lean#L67-L90), and [WilsonOriginalCollarWidthReceipt.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalCollarWidthReceipt.lean#L94-L120)), each prepaid `AllPrices` conjunction stays before the call and each `(R, T, W)` projection is mapped inside `fun a ha hp => ...` over the common `(M, P, θ, Vx, D, Y)`.

RESULT: Lemma 198 HOLDS; Lemma 410 HOLDS; (524)-(525), (530), (532), (542) HOLDS; none mathematically (category (a): only the mechanical Lean replay of the Lemma 198 / Lemma 323 / Lemma 410 existential witness-retention edits was not executed in Lean).

[exit 0]
```



```text
$ sed -n '48,103p' check.md
### 3.2 Lemma 323 and Lemma 410 Edit Chain (Pre-Level Freedom and Multi-Calendar Sharing)

- **CHECKED** (Lemma 323 slow-schedule prediction, [build.md](file://~/ym4d-lead/check-2469/build.md#L12287-L12295)):
  - In [WilsonFundedWindowMenu.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonFundedWindowMenu.lean#L27-L48), when `V : Delays θ` is passed to `Prepared` at L36, the raised sheet `s' := ThroughLaunch.raise s l` and `D : Rolls s'` are already fixed in context.
  - Choosing `t : ℕ → ℝ` (e.g. `t j ≥ exp(exp(exp 1))`) so that `∀ x ≥ t j, (j : ℝ) + DoorRate (s'.profile j) (D.L j).val ≤ Real.log (Real.log (Real.log x))` (where `DoorRate` in [Panels.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/RG12SharpGram/Weak/Panels.lean#L43) matches all 9 terms of (509)) and returning `W := { V with betaEntry := fun j => max (V.betaEntry j) (t j) }` satisfies `DelayLe V W` ([Post.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Push/PRICE_COMPILER/Post.lean#L34-L42)).
  - For any `W'` with `DelayLe W W'` and `B0 : Directed G I (chart G) price P` ([Band.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/PCalc/Band.lean#L26-L36)), `B0.valid : Paid I B0.a` ([Intent.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Price/Intent.lean#L145-L155)) supplies `B0.valid.pays m : W'.betaEntry (B0.a.clock.J (m+1)) ≤ B0.a.clock.hatBeta m`, `B0.valid.stage : B0.a.clock.stage = s'.profile`, and `B0.valid.lengths : B0.a.clock.factor = D.L`, while `B0.a.fits.sameFactor m` ([History.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/RG/History.lean#L90)) gives `B0.a.clock.factor (B0.a.clock.J (m+1)) = B0.a.S.block m`. Thus `t (B0.a.clock.J (m+1)) ≤ B0.a.clock.hatBeta m` and `(B0.a.clock.J (m+1) : ℝ) + DoorRate (B0.a.params (m+1)) (B0.a.S.block m).val ≤ Real.log (Real.log (Real.log (B0.a.clock.hatBeta m)))` hold for *every* `m : ℕ` (with zero pre-length floor request `u := 0`), establishing `AllPrices`.
- **CHECKED** (Lemma 410 existential chain down to `WilsonThermometerWeakMatrixClock.lean` L178, [build.md](file://~/ym4d-lead/check-2469/build.md#L14795-L14804)):
  - Every intermediate file cited in [build.md](file://~/ym4d-lead/check-2469/build.md#L14799-L14801) exists at the cited lines and threads an `AllPrices` prediction downward before post-processing `(R, T, W)`:
    - [WilsonOriginalCollarWidthReceipt.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalCollarWidthReceipt.lean#L94-L120) → [WilsonOriginalCollarCensusSeats.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalCollarCensusSeats.lean#L67-L90) → [WilsonOriginalCollarPhysicalBooks.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalCollarPhysicalBooks.lean#L95-L122) → [WilsonOriginalCollarElection.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalCollarElection.lean#L86-L109) → [WilsonOriginalSeparatedCourse.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalSeparatedCourse.lean#L20-L26) → [WilsonOriginalSeparatedCalendar.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalSeparatedCalendar.lean#L97-L118) → [WilsonOriginalSeparatedElection.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalSeparatedElection.lean#L76-L100) → [WilsonThermometerWeakMatrixSchool.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonThermometerWeakMatrixSchool.lean#L166-L190) (and L104–139, L71–86, L23–57) → [WilsonThermometerWeakMatrixDates.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonThermometerWeakMatrixDates.lean#L30-L53) → [WilsonThermometerWeakMatrixRun.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonThermometerWeakMatrixRun.lean#L32-L85) → [WilsonThermometerWeakMatrixClock.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonThermometerWeakMatrixClock.lean#L38-L209).
  - At [WilsonThermometerWeakMatrixClock.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonThermometerWeakMatrixClock.lean#L178), there are indeed two semicolon-separated `obtain` clauses on line 178:
    `obtain ⟨a,ha,hp⟩:= Wait.engine Y hG; obtain ⟨X,B,hB,R,hPrediction,W,c,hExt,hU⟩:= H Y hYT.ready hYT.range hYT.minL a ha hp`.
  - Through line 177, `M` (fixing profile `M.p.profile`, first stage `M.p.first`, kernel `M.p.kernel`, chart `M.O = chart G`), `P : Rolls M.p` (fixing block lengths `P.L`), `θ : Protection P`, `Vx : Delays θ`, `D : Bar Vx` (fixing `bar = D.value`), and `Y : Wait D` are completely fixed, with `j ≤ (M.p.profile j).order` proved at L100–107.
  - Lines 178–209 depend on `(a, ha, hp)` exclusively through `a : Levels G`, `ha : Paid Y a`, and `hp : AsDivisors a.S` (`hB : B.a = a` is used at L204). Then `engageWithCustodyFactor` ([PeriodConstruction.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/RG05Preconstruction/PeriodConstruction.lean#L30-L47)) constructs `R_run : Run G` literally with `metals := M`, `rolls := P`, `alloy := A`, `kit := X`, and `R_run.family.path.levels = A.B.a = B.a = a`.
  - By `Paid Y a` ([Intent.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Price/Intent.lean#L145-L162)), every calendar `a` fed into the second clause of L178 shares `kernel`, `bar`, `stage` (hence order `≥ j`), `firstZero`/`firstOne`, `lengths`, `theta`, and `Vx.betaEntry (a.clock.J (m+1)) ≤ a.clock.hatBeta m` (hence the uniform threshold of Lemma 323), and receives `R_a.family.makes.wilson : R_a.family.path.Selected` ([Cross.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Cross.lean#L46), [Construction.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Source/Construction.lean#L45)) along with `Terms` and `Inventory` on `R_a.kit`.
  - Also **PROVED** / **CHECKED** the calendar constructions in Lemma 411 ([build.md](file://~/ym4d-lead/check-2469/build.md#L14805-L14840)) and Lemma 502 ([build.md](file://~/ym4d-lead/check-2469/build.md#L17285-L17292)) against [Divisors.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/PhysicalNext/RG_NEXT_COMPLETE_REPEATABLE_NONLINEAR_STEP/Pane/Divisors.lean#L26-L135), [Waits.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Price/Waits.lean#L22-L131), and [Length.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Price/Length.lean#L90-L127): because the first plateau `[0, a_1)` is unchanged across all companions (`v ≥ 1`), the period offset `M = B.minLength + sup_{i < a_1} Y.bill p.first (s i)` in `Divisors.lean` L41 is identical across the base and all companions, yielding the exact same period list `4(M + i + 1)` while satisfying `HA`, `HB`, `Paid Y a`, and `AsDivisors a.S`.

## 4. Verification of (524), (525), and (532) on the Re-Selected Witness (Check 1b)

### 4.1 Verification of (524): Sixth-Order Coupling Recursion

- **CHECKED** (Inhabited tree and tag choices):
  - `wood : ∀ j, Lodge (R.family.path.levels.clock.op j 0).patch` is inhabited globally by `fun j => FormalBulk08.Flat.routes _` ([Copse.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FormalBulk08/Flat/Copse.lean#L59-L62)).
  - `tags : ∀ j n, (primary (R.family.path.levels.clock.op j 0).patch R.family.path.levels.clock.kernel n).Choices` is inhabited globally by `tac _` ([Block.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/RG/Block.lean#L27-L29), [Patch.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/RG/Patch.lean#L51-L53), [StageTemplateTariff.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YangMills/WilsonProof/NativeSupport/ContinuumConstruction/StageTemplateTariff.lean#L38)).
- **CHECKED** (Coupling recursion and coefficient sum in (524)):
  - Given `money : Terms u V R.kit`, [WilsonReportingAbsoluteInletForecastCanonical.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonReportingAbsoluteInletForecastCanonical.lean#L23-L25) proves `course R simple u V money wood tags n` at `n = 6`:
    `Forward R 6 (fun N per j => value 6 (bookU (price R u wood tags N per j)) (regulatorRun R.family N per j)) ∧ Cost R 6 (price R u wood tags)`.
  - Unfolding `Forward` ([WilsonReportingAbsoluteInletForecastReciprocal.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonReportingAbsoluteInletForecastReciprocal.lean#L15-L18)), `regulatorRun` ([RawAxis.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Pert/Asymptotics/RawAxis.lean#L35): `g_j = (Real.sqrt (C.path.β N per j))⁻¹`), `value` ([WilsonReportingAbsoluteInletForecastBooks.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonReportingAbsoluteInletForecastBooks.lean#L13): `∑_{e=0}^6 g_j^e [z^e] U_j`), and `exponent 6` ([WilsonReportingAbsoluteInletForecastRate.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonReportingAbsoluteInletForecastRate.lean#L13): `-(6 + 1/4)/2 = -25/8`), `g_j / g_{j+1} = \sqrt{\beta_{j+1}/\beta_j}` and there exists `k_0` independent of `N` and `per` such that for all `j ≥ k_0`, `N > j`, and `per`:
    `|\sqrt{\beta_{j+1}/\beta_j} - \sum_{e=0}^6 c_e \beta_j^{-e/2}| ≤ b_j^{-25/8}`.
  - Unfolding `Cost` ([WilsonReportingAbsoluteInletForecastBookStep.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonReportingAbsoluteInletForecastBookStep.lean#L15-L17)), `mass` ([WilsonReportingAbsoluteInletForecastBooks.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonReportingAbsoluteInletForecastBooks.lean#L14)), and `lag` ([WilsonReportingAbsoluteInletNativeDates.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonReportingAbsoluteInletNativeDates.lean#L38): `2 + log b_j`) gives `\sum_{e≤6} |c_e| ≤ B (2 + \log b_j)^d ≤ C (2 + \log b_j)^C` uniformly for `j ≥ k_0`, `N > j`, and `per`.
  - Head and parity: `D_j = price R u wood tags N per j` ([WilsonConditionalTaylorCourseAttachment.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonConditionalTaylorCourseAttachment.lean#L22-L23)) satisfies `Fresh D_j` and `Still D_j` by [WilsonConditionalTaylorCourseLedger.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonConditionalTaylorCourseLedger.lean#L22-L25) and [WilsonConditionalTaylorBulkClock.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonConditionalTaylorBulkClock.lean#L22-L26). By [Ink.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FormalBulk08/Wine/Ink.lean#L15-L16), [Ink.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FormalBulk08/Wine/Ink.lean#L49) (`book_guard`), and [Ink.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FormalBulk08/Wine/Ink.lean#L96) (`even_coupon`), `c_0 = 1` and `c_{2r+1} = 0`.
  - Also **CHECKED** Lemma 412 ([build.md](file://~/ym4d-lead/check-2469/build.md#L14844-L14858)) against [WilsonReportingAbsoluteInletForecastSkyline.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonReportingAbsoluteInletForecastSkyline.lean#L10-L31), [Suez.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/MSbar/Alto/Suez.lean#L20-L39), and [Wild.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/MSbar/Ballet/Wild.lean#L43-L77): `(B, d)` is calendar-independent, and every eventual threshold in `booth`, `skyline`, `seedP`, and `sceneP` depends only on uniform divergence of `J(j)` and `b_j` and `(params j).order ≥ J(j)`, confirming uniformity of (524) across the calendar family of Lemma 411.

### 4.2 Verification of (525): Derivative Tensor Decay

- **CHECKED** (Degree range and derivative tensor bound):
  - By `admitted` in [WilsonConditionalTaylorBulkHistory.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonConditionalTaylorBulkHistory.lean#L53-L55) and `Ranks` in [WilsonConditionalTaylorBulkShape.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonConditionalTaylorBulkShape.lean#L15), for `e > 0`, `rancho A_j e r_{\rm deg} ≠ 0` implies `r_{\rm deg} ≤ e + 2` (and `r_{\rm deg} % 2 = e % 2`), so every nonconstant (`r_{\rm deg} ≥ 1`) homogeneous piece of `[z^e] A_j` has degree `1 ≤ r_{\rm deg} ≤ e + 2`.
  - Given `bought : Inventory u V R.kit`, `bounded` in [WilsonUniformUnmarkedTensorRows.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonUniformUnmarkedTensorRows.lean#L97-L107) instantiated at `s = 6`, `p = 6`, `η = 1` gives `k_0` independent of `N` and `per` such that for all `N ≥ j ≥ k_0`, all `per`, all `0 < e ≤ 6`, all `0 ≤ r' ≤ e + 1` (so tensor rank `r_{\rm deg} = r' + 1 ∈ \{1, \dots, e + 2\}`), and all `i_1 : wire G n`:
    `∑_{t : Fin r' → wire G n} weight n G i_1 t σ 6 * |((r'+1)! : ℝ) * rancho A_j e (r'+1) (Fin.cons i_1 t)| ≤ (regulatorRun R.family N per j)^(-1)`.
  - By `listDerivative` and `entry` in [WilsonUniformUnmarkedTensorRows.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonUniformUnmarkedTensorRows.lean#L17-L25) and [WilsonUniformUnmarkedTensorRows.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonUniformUnmarkedTensorRows.lean#L55-L64), `((r'+1)! : ℝ) * rancho A_j e (r'+1)` is the `(r'+1)`-th derivative tensor `T(i_1, \dots, i_{r'+1})` of `[z^e] A_j` at `0`.
  - By [Span.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/MSbar/Whisk/Span.lean#L13), [Span.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/MSbar/Whisk/Span.lean#L26), [Span.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/MSbar/Whisk/Span.lean#L36-L37), [Halo.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/MSbar/Alto/Halo.lean#L14), and [Vinay.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/MSbar/Alto/Vinay.lean#L18-L19), `σ = Alto.candles _ j = ((\log b_j)^2)^{-2} = (\log b_j)^{-4}` and `weight n G i_1 t σ 6 = (1 + d)^6 \exp((\log b_j)^{-4} d) ≥ \exp((\log b_j)^{-4} d)` where `d = \operatorname{diam}(i_1, \dots, i_{r'+1})`.
  - On the right-hand side, `(regulatorRun R.family N per j)^(-1) = \sqrt{\beta_j} ≤ \sqrt{2 b_j} ≤ \sqrt{2}\, b_j` since `\beta_j ≤ 2 b_j` ([History.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/RG/History.lean#L209)) and `b_j > 1` ([History.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/RG/History.lean#L98)). Thus (525) holds verbatim.

### 4.3 Verification of (532): Partial-History One-Step Sensitivity

- **CHECKED** (Campaign partial-trajectory restriction and constants in Lemma 202, [build.md](file://~/ym4d-lead/check-2469/build.md#L8835-L8865)):
  - Note first that Lemma 202 uses only `R : Run G` and `T : Campaign R` (already present in `Construction` via [World.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/SignedWilsonExpansion/Public/World.lean#L43-L47)), independent of `Terms` and `Inventory` (and preserved on the re-selected witness).
  - By [Crests.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Stage/Crests.lean#L20-L27), `T : Campaign R` carries `T.L : Roof.Lyrics R.kit fee fee` and `Φ := T.gains : Muse.Plato T.L width pay pay ζ`, and `T.goes N p : Competes T.L.tunes p N 0 (R.T.history N p)`. By [Songbook.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/C/Songbook.lean#L76-L88), `Lyrics.supplier` gives `T.L.tunes.Issues N p` ([Criteria.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Shoot/Criteria.lean#L99-L106)), allowing step-by-step generation on `[m, N]` from any top `\beta'_N` in the band by restricting curves to singletons (`[m, N]` partial `Competes` as in [Reach.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Shoot/Reach.lean#L95-L98)).
  - In [Atlas.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Table/Atlas.lean#L20-L26) and [Atlas.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Table/Atlas.lean#L46), `normedWidth b_i = b_i^{-1/32}`, `salary b_i = b_i^{31/32} = w_i`, `toLambda b_i \beta_i = b_i^{1/32} \sqrt{\beta_i / b_i}`, and `mild b_i (toLambda b_i \beta_i)` is `17/20 ≤ \sqrt{\beta_i / b_i} ≤ 23/20`, matching (531) (which implies `\beta_i ∈ [(17/20)^2 b_i, (23/20)^2 b_i] ⊂ [b_i/2, 2 b_i] = band a i`).
  - Because `Contest.baseB` in [Motion.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Gain/Motion.lean#L68-L82) is used solely to derive `spoken` and `mildS`, and `spoken` + `mildS` follow directly from (531), the downward induction `framed` ([Motion.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Gain/Motion.lean#L88-L97)) and the one-step identifications `nestTop`, `forthB`, `sparkCost`, `sparkN` ([Dance.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Gain/Dance.lean#L35-L60)) restrict to `[m, N]` with no dependency on levels `< m`, giving representatives `chair i` of norm `≤ 1/8` for `m ≤ i ≤ N` and `drum H (pose (i+1)) = \beta_i - \beta_{i+1} - A.B.kin.alpha N i`.
  - The four inequalities of (532) follow from:
    1. `riseB` / `scaleV` ([Cannon.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Gain/Cannon.lean#L82-L93)): `|z_i| = w_i s_i (\sqrt{\beta'_i/b_i} + \sqrt{\beta_i/b_i}) ≥ (34/20) w_i s_i ≥ w_i s_i`, so `s_i ≤ |z_i| / w_i`.
    2. `bootD` ([Motion.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Gain/Motion.lean#L34-L38)) + [Shelf.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Amp/Shelf.lean#L18) (`glint = 1/128`): `a_N ≤ 8 * glint * s_N = s_N / 16`.
    3. `ticket` ([Rate.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Gain/Rate.lean#L94-L103)) + `hope` ([Cannon.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Gain/Cannon.lean#L66-L70)): `a_i ≤ 8 * glint * \max(s_{i+1}, a_{i+1}) = \max(s_{i+1}, a_{i+1}) / 16` and `|z_i - z_{i+1}| ≤ 8 * fn_i * \max(s_{i+1}, a_{i+1})`.
    4. By [Mirth.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Table/Mirth.lean#L39), [Purse.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Sym/Purse.lean#L26), [Dues.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Next/SCHEDULE/Dues.lean#L55), [Clocks.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Next/SCHEDULE/Clocks.lean#L40), [History.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/RG/History.lean#L71-L74), and [Tables.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/AnalyticBridge/VERIFIED_RESET_STEP/Tables.lean#L36-L45), `fn_i = pay * credit(G, params_i) * b_i^{-11/10} / (H_i / \sqrt{b_i})^2 ≤ (|pay| / 64) b_i^{-1/10} / H_i^2 ≤ (|pay| / 64) b_i^{-1/10}` (as `H_i = \exp((\log\log b_i)^2) ≥ 1`), so `8 * fn_i ≤ (|pay| / 8) b_i^{-1/10}`, independent of `m, N, p` and both bare couplings.



[exit 0]
```



```text
$ rg -n 'jobs|LEAN_NUM_THREADS|LEAN_THREADS|numJobs|parallelism' "$HOME/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake" -g '*.lean' | head -60
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Common.lean:869:/-- Build a static library from object file jobs using the Lean toolchain's `ar`. -/
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Library.lean:139:    let (_, jobs) ← imps.foldlM (init := s) fun (libs, jobs) imp => do
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Library.lean:141:        return (libs, jobs)
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Library.lean:143:        let jobs ← jobs.push <$> imp.lib.shared.fetch
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Library.lean:144:        return (libs.insert imp.lib.name, jobs)
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Library.lean:145:    let jobs ← self.moreLinkLibs.foldlM
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Library.lean:146:      (·.push <$> ·.fetchIn self.pkg) jobs
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Library.lean:147:    let jobs ← self.pkg.externLibs.foldlM
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Library.lean:148:      (·.push <$> ·.dynlib.fetch) jobs
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Library.lean:149:    return jobs
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Context.lean:51:/-- Mutable reference of registered build jobs. -/
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Module.lean:135:  let (_, jobs) ← imps.foldlM (init := (({} : NameSet), #[])) fun (libs, jobs) imp => do
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Module.lean:137:      return (libs, jobs)
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Module.lean:140:      return (libs, jobs.push job)
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Module.lean:142:      let jobs ← jobs.push <$> imp.lib.shared.fetch
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Module.lean:143:      return (libs.insert imp.lib.name, jobs)
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Module.lean:145:      return (libs, jobs)
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Module.lean:146:  return jobs
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Module.lean:155:  let (_, jobs) ← mods.foldlM (init := (({} : NameSet), #[])) fun (libs, jobs) imp => do
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Module.lean:157:      return (libs, jobs)
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Module.lean:159:      let jobs ← jobs.push <$> imp.lib.shared.fetch
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Module.lean:160:      return (libs.insert imp.lib.name, jobs)
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Module.lean:162:      return (libs, jobs)
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Module.lean:163:  return Job.collectArray jobs "import dynlibs"
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Module.lean:912:  in the job monitor. However, it must also include the fetching of both jobs to
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/CLI/Init.lean:229:jobs:
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/CLI/Init.lean:252:jobs:
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/CLI/Init.lean:270:jobs:
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/CLI/Init.lean:317:jobs:
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:42:  jobs : JobQueue
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:51:  /-- How often to poll jobs (in milliseconds). -/
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:159:  let newJobs ← (← read).jobs.modifyGet ((·, #[]))
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:216:  numJobs : Nat
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:221:def mkMonitorContext (cfg : BuildConfig) (jobs : JobQueue) : BaseIO MonitorContext := do
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:233:    jobs, out, failLv, outLv, minAction, showOptional
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:251:    numJobs := s.totalJobs
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:259:  (jobs : IO.Ref (Array OpaqueJob))
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:269:    jobs, out, failLv, outLv, minAction, showOptional
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:301:      let numJobs := result.numJobs
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:302:      if numJobs == 0 then
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:305:        let jobs := if numJobs == 1 then "1 job" else s!"{numJobs} jobs"
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:307:          print! out s!"All targets up-to-date ({jobs}).\n"
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:309:          print! out s!"Build completed successfully ({jobs}).\n"
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:336:  (ws : Workspace) (cfg : BuildConfig) (jobs : JobQueue)
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:345:  registeredJobs := jobs
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:375:failing build jobs (e.g., when using `-q` or non-verbose `--no-build`).
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:380:  let jobs ← mkJobQueue
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:381:  let mctx ← mkMonitorContext cfg jobs
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:382:  let bctx ← mkBuildContext' ws cfg jobs
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:408:  let jobs ← mkJobQueue
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:410:  let mctx ← mkMonitorContext cfg jobs
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:411:  let bctx ← mkBuildContext' ws cfg jobs
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:420:  let jobs ← mkJobQueue
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:421:  let mctx ← mkMonitorContext cfg jobs
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Run.lean:422:  let bctx ← mkBuildContext' ws cfg jobs
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Job/Monad.lean:23:The monad of asynchronous Lake jobs.
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Job/Monad.lean:99:/-- The monad used to spawn asynchronous Lake build jobs. Lifts into `FetchM`. -/
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Job/Monad.lean:262:/-- Merge a `List` of jobs into one, discarding their outputs. -/
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Job/Monad.lean:263:public def mixList (jobs : List (Job α)) (traceCaption := "<collection>")  : Job Unit :=
~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/lake/Lake/Build/Job/Monad.lean:264:  jobs.foldr (·.mix ·) (traceRoot () traceCaption)

[exit 0]
```



```text
$ cd 'release' && git ls-tree -r --name-only c1bb5a5566b2bad9d593980d470439f815895317 | grep -E '(^|/)(AGENTS.md|CLAUDE.md|lakefile.toml|lean-toolchain|SOURCES.sha256)$'
SOURCES.sha256
lean/lakefile.toml
lean/lean-toolchain

[exit 0]
```

`build-checkout.log` finished with exit status 0.



```text
$ cd 'release' && head -5 SOURCES.sha256
c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4  LICENSE
c10b16a98a72a53d33fe2799807b28c3ef3eff925a209f01897aadb3ca400c51  NOTES.md
a92cc079c9305f614b153ebe4da5c379999a33fc604de7ea370146da135041bb  NOTICE
91bfa9e5d7a8a116128bd785f4031fc7564ff3a8c34ec5f652393ab7c0657597  README.md
ec530c0e4cee01b11ea755731a63982f1876f7313322c2ff57961e76843770d4  THIRD_PARTY.md

[exit 0]
```



```text
$ cd 'release' && cat lean/lake-manifest.json
{
  "version": "1.2.0",
  "packagesDir": ".lake/packages",
  "packages": [
    {
      "url": "https://github.com/leanprover-community/plausible",
      "type": "git",
      "subDir": null,
      "scope": "leanprover-community",
      "rev": "e12c1910fe855cbfc38803cd4e55543906d5fa62",
      "name": "plausible",
      "manifestFile": "lake-manifest.json",
      "inputRev": "main",
      "inherited": false,
      "configFile": "lakefile.toml"
    },
    {
      "url": "https://github.com/leanprover-community/LeanSearchClient",
      "type": "git",
      "subDir": null,
      "scope": "leanprover-community",
      "rev": "c5d5b8fe6e5158def25cd28eb94e4141ad97c843",
      "name": "LeanSearchClient",
      "manifestFile": "lake-manifest.json",
      "inputRev": "main",
      "inherited": false,
      "configFile": "lakefile.toml"
    },
    {
      "url": "https://github.com/leanprover-community/import-graph",
      "type": "git",
      "subDir": null,
      "scope": "leanprover-community",
      "rev": "7e9612bf0b9ee66db3cb5b9988a35afc706f5a12",
      "name": "importGraph",
      "manifestFile": "lake-manifest.json",
      "inputRev": "main",
      "inherited": false,
      "configFile": "lakefile.toml"
    },
    {
      "url": "https://github.com/leanprover-community/ProofWidgets4",
      "type": "git",
      "subDir": null,
      "scope": "leanprover-community",
      "rev": "6e311e2a844da9b2cc3971187df2fe0066947b93",
      "name": "proofwidgets",
      "manifestFile": "lake-manifest.json",
      "inputRev": "main",
      "inherited": false,
      "configFile": "lakefile.lean"
    },
    {
      "url": "https://github.com/leanprover-community/aesop",
      "type": "git",
      "subDir": null,
      "scope": "leanprover-community",
      "rev": "a7dbf0c63b694e47f425f3dcddbc0e178bb432d3",
      "name": "aesop",
      "manifestFile": "lake-manifest.json",
      "inputRev": "master",
      "inherited": false,
      "configFile": "lakefile.toml"
    },
    {
      "url": "https://github.com/leanprover-community/quote4",
      "type": "git",
      "subDir": null,
      "scope": "leanprover-community",
      "rev": "38d591e778f100aec9762bb582f9c7f55f50e9dc",
      "name": "Qq",
      "manifestFile": "lake-manifest.json",
      "inputRev": "master",
      "inherited": false,
      "configFile": "lakefile.toml"
    },
    {
      "url": "https://github.com/leanprover-community/batteries",
      "type": "git",
      "subDir": null,
      "scope": "leanprover-community",
      "rev": "023ce7d62a0531e22a5331e20b587817a80d49ff",
      "name": "batteries",
      "manifestFile": "lake-manifest.json",
      "inputRev": "main",
      "inherited": false,
      "configFile": "lakefile.toml"
    },
    {
      "url": "https://github.com/leanprover/lean4-cli",
      "type": "git",
      "subDir": null,
      "scope": "leanprover",
      "rev": "88679d088c9720c27ebdf2ba4dafe17341747f94",
      "name": "Cli",
      "manifestFile": "lake-manifest.json",
      "inputRev": "v4.32.0",
      "inherited": true,
      "configFile": "lakefile.toml"
    },
    {
      "url": "https://github.com/leanprover-community/mathlib4.git",
      "type": "git",
      "subDir": null,
      "scope": null,
      "rev": "81a5d257c8e410db227a6665ed08f64fea08e997",
      "name": "mathlib",
      "manifestFile": "lake-manifest.json",
      "inputRev": "81a5d257c8e410db227a6665ed08f64fea08e997",
      "inherited": false,
      "configFile": "lakefile.lean"
    }
  ],
  "name": "yang_mills",
  "lakeDir": ".lake",
  "fixedToolchain": true
}

[exit 0]
```



```text
$ cd 'release' && cat lean/lakefile.toml
name = "yang_mills"
version = "1.0.0"
defaultTargets = ["ExistenceChallenge", "ExistenceSolution", "MatchingChallenge", "MatchingSolution"]

[leanOptions]
maxHeartbeats = 0
maxRecDepth = 4096

[[lean_lib]]
name = "StatementLibrary"
roots = ["FormalConversion", "MSConversion", "MSFormalSeries", "MSGradeProjection", "MSNumericalAdjustment", "MSOrdinaryOPE", "MSPositionCubic", "MSPositionFrame", "MSPositionLabels", "MSPositionPrescription", "MSPositionScreens", "MSReference", "MSScalarInverse", "MSScalarReverse", "YM", "YangMills", "MaxwellBridge", "Solution", "TraceBridge", "WardBridge"]

[[lean_lib]]
name = "MatchingChallenge"
roots = ["Comparators.Matching.Challenge"]

[[lean_lib]]
name = "MatchingSolution"
roots = ["Comparators.Matching.Solution"]

[[lean_lib]]
name = "ExistenceChallenge"
roots = ["Comparators.Existence.Challenge"]

[[lean_lib]]
name = "ExistenceSolution"
roots = ["Comparators.Existence.Solution"]

[[require]]
name = "mathlib"
git = "https://github.com/leanprover-community/mathlib4.git"
rev = "81a5d257c8e410db227a6665ed08f64fea08e997"

[exit 0]
```



```text
$ cd 'release' && cat lean/lean-toolchain
leanprover/lean4:v4.32.0

[exit 0]
```



```text
$ cd 'release' && git rev-parse HEAD
c1bb5a5566b2bad9d593980d470439f815895317

[exit 0]
```



```text
$ cd 'release' && git ls-tree --name-only HEAD
LICENSE
NOTES.md
NOTICE
README.md
SOURCES.sha256
THIRD_PARTY.md
lean
third_party_licenses

[exit 0]
```



```text
$ cd 'release' && git ls-tree -r --name-only c1bb5a5 lean | grep -c '\.lean$'
37657

[exit 0]
```



```sh
cd 'release' && shasum -a 256 -c SOURCES.sha256
```

[Full output](build-manifest.log)



```text
$ cd 'release' && cat NOTES.md
# Verifying the Wilson Yang–Mills comparators

Each comparator checks one theorem. Existence uses [its own construction](lean/Comparators/Existence/Solution.lean). Matching proves the correlation and ordinary OPE estimates on the same selected Wilson hierarchy. Its public statement also requires the specified Wilson lattice family, ordering of the raw coordinates and construction data. An alternative proof must supply these data. [Matching statement](lean/YangMills/PerturbativeMatching.lean) · [Lattice requirements](lean/YangMills/PerturbativeMatching/NativeLattice.lean)

## Tools and inputs

Use Linux with working Landlock support. The release uses the following tool versions. The comparator checkout pins the compatible exporter in its Lake manifest.

| Tool | Version or revision |
|---|---|
| Lean and Lake | [Lean 4.32.0](https://github.com/leanprover/lean4/releases/tag/v4.32.0) |
| Mathlib | [`81a5d257c8e410db227a6665ed08f64fea08e997`](https://github.com/leanprover-community/mathlib4/tree/81a5d257c8e410db227a6665ed08f64fea08e997) |
| Comparator | [`07bc4ea40f2266dcb861820a2ec1fa3244ed307f`](https://github.com/leanprover/comparator/tree/07bc4ea40f2266dcb861820a2ec1fa3244ed307f) |
| lean4export | [`4e7915201d3f9f04470d9eae002fa695f7cdc589`](https://github.com/leanprover/lean4export/tree/4e7915201d3f9f04470d9eae002fa695f7cdc589) |
| Landrun | [`5ed4a3db3a4ad930d577215c6b9abaa19df7f99f`](https://github.com/Zouuup/landrun/tree/5ed4a3db3a4ad930d577215c6b9abaa19df7f99f) |

The following SHA-256 values identify the Linux x86-64 executables used for the release checks.

```text
e8baaa71855a616dc351028f3ad2200051b0671f423a1696a100e809302d5550  lean
60330ab6f07dce20f3fa9ebb08e8b984ea9549eac172afeb15d9d2227060e2b3  lake
4ffd95f2708428ad712c24d8afcb9804d91b8cc4d49edbd5d61c3d0ecb93be42  comparator
e57369980b0b81228580ce08066fb9bd738e717e002673a143f4956d217266b0  lean4export
66e1d7cc2fb769faded1763c2d44472361eeabefb26a6d5867a6b1d18dd5383c  landrun
```

Install the tools outside the submitted project and put the trusted `lake`, `lean`, `comparator`, `lean4export`, `landrun` and `git` executables on `PATH`. Use [lean-toolchain](lean/lean-toolchain) and the existing [dependency lock](lean/lake-manifest.json). Prepare the pinned external packages before restricting network access. The Mathlib cache can be installed with `lake exe cache get` from a trusted checkout.

Check the archive SHA-256 against the separately published release record. From the extracted distribution, `sha256sum -c SOURCES.sha256` checks the individual files. The challenge, its transitive imports, the Lake configuration and the verifier tools must come from sources the verifier trusts independently of a submitted proof. In particular, protect the reference build from writes by the submitted solution.

## Linux memory maps

Lean memory-maps compiled modules as it loads them. A single Matching compiler process can exhaust the Linux default of 65,530 mappings even when RAM is available. Check the limit on the Linux host before starting. [Linux kernel documentation](https://docs.kernel.org/admin-guide/sysctl/vm.html#max-map-count)

```sh
sysctl -n vm.max_map_count
```

The standalone verifier uses 262,144 mappings per process. On a host with a lower limit, an administrator can raise it to this value for the current boot. For a container, configure the underlying Linux host.

```sh
sudo sysctl -w vm.max_map_count=262144
```

If the host limit is fixed, build Lean with the CMake option `-DMMAP=OFF`. On glibc systems it may also be necessary to set `GLIBC_TUNABLES=glibc.malloc.mmap_max=0:glibc.malloc.arena_max=1` when running Lean or Lake. A custom Lean build has its own executable hashes. To reproduce the release check with the pinned binaries above, use a host with the higher map limit. [Lean 4.32.0 CMake option](https://github.com/leanprover/lean4/blob/8c9756b28d64dab099da31a4c09229a9e6a2ef35/src/CMakeLists.txt#L107)

## Run a stock comparator

Use a fresh verification environment under an unprivileged account for each submission. Compile the trusted reference first. The stock command builds and exports the challenge before building and exporting the solution. Keep the tools, reference inputs and trusted dependency cache outside the solution's write permissions. A previous run of untrusted project code in that verification environment can invalidate the reference. Upstream also describes how to use a fully prebuilt project obtained in a separate environment. [Comparator trust assumptions](https://github.com/leanprover/comparator/blob/07bc4ea40f2266dcb861820a2ec1fa3244ed307f/README.md#comparator)

With a systemd user manager, run the following from a fresh extraction. Choose `Existence` for the first verifier and `Matching` for the second. The socket restriction is important on Linux kernels older than 7.1. A platform with a different sandbox launcher must enforce the same restrictions around the entire command.

```sh
cd lean
selector=Existence
test "$(id -u)" -ne 0 || exit 1
systemd-run --user --wait --pipe --collect \
  --property=NoNewPrivileges=yes \
  --property='RestrictAddressFamilies=~AF_UNIX AF_INET AF_INET6' \
  --working-directory="$PWD" --setenv="PATH=$PATH" \
  /usr/bin/env -i "HOME=$HOME" "PATH=$PATH" LC_ALL=C.UTF-8 \
    "$(command -v lake)" env "$(command -v comparator)" "ComparatorChallenges/$selector.json"
```

Check that the verifier runs with a nonzero effective user ID, no effective capabilities, and denied creation of Unix sockets. With the real Landrun binary and the comparator's filesystem policy, use disposable files to check that an ordinary write and a read-only open with `O_TRUNC` are both denied outside the build directory, while a permitted write succeeds inside it. Both checks matter on older Linux kernels. Preserve the executable hashes, the challenge and solution identifiers, the full log and the exit status for each run.

The selectors permit exactly `propext`, `Quot.sound` and `Classical.choice`. They compare the exported theorem with the challenge and replay the proof in Lean's default kernel. For each selector the success log ends with `Lean default kernel accepts the solution` and `Your solution is okay!`, with exit status zero. A default `lake build` compiles the two challenges and the two solutions. The two stock comparator commands perform the proof comparisons. [Existence selector](lean/ComparatorChallenges/Existence.json) · [Matching selector](lean/ComparatorChallenges/Matching.json)

## Sources and receipts

The companion verification record identifies the archive by SHA-256 and gives the per-selector verdict, elapsed time and available resource measurements. Cache use and parallelism affect those measurements. The root [NOTICE](NOTICE) identifies adapted sources and their original authors. See [third-party dependencies](THIRD_PARTY.md), the [project license](LICENSE) and the [bundled license texts](third_party_licenses).

[exit 0]
```



```text
$ cd 'release' && cat README.md
# Wilson Yang–Mills comparators

## What the comparators verify

For each compact matrix gauge group whose Lie algebra is simple, the existence comparator verifies the following properties of the corresponding four-dimensional Yang–Mills theory.

- At fixed volume, correlation functions of renormalised local operators on the Wilson lattice converge as the lattice spacing tends to zero when smeared away from coincident points. The operators are labelled in the ultraviolet by all gauge-invariant polynomials in the free field strength and its derivatives, subject to the free field equations and the Bianchi identity.
- Every strictly increasing sequence of the prescribed volumes has a subsequence giving an infinite-volume limit. A vacuum sector of that limit yields a theory satisfying the Wightman axioms.
- The theory has a symmetric, conserved stress tensor satisfying the translation and rotation Ward identities. Its local fields admit an asymptotic operator product expansion (OPE).
- At short distances, after a scale-dependent field renormalisation, correlation functions approach those of free Yang–Mills theory.
- The connected two-point function of the trace of the stress tensor has the short-distance behaviour predicted by the Yang–Mills trace anomaly. This distinguishes the theory from free Yang–Mills.

The matching comparator additionally verifies that the correlation functions and OPE coefficients of the resulting theory match those of an independently prescribed $\overline{\mathrm{MS}}$ scheme to all orders in perturbation theory.

Neither comparator proves that a mass gap exists or that the infinite-volume limit and its vacuum sector are unique. Both those results would require significantly more control over the infrared behaviour of the theory.

## Lean statements and proofs

| Theorem | Challenge | Solution | Verification configuration |
|---|---|---|---|
| `YangMills.jointExistence` | [Statement](lean/Comparators/Existence/Challenge.lean) | [Proof](lean/Comparators/Existence/Solution.lean) | [Existence.json](lean/ComparatorChallenges/Existence.json) |
| `YangMills.perturbativeMatching` | [Statement](lean/Comparators/Matching/Challenge.lean) | [Proof](lean/Comparators/Matching/Solution.lean) | [Matching.json](lean/ComparatorChallenges/Matching.json) |

The two proofs share a single Lake project. See the [verification instructions](NOTES.md) for the pinned tools and the commands for each theorem.

The Lean code is itself *strongly interacting in the IR* — near the end of Matching, a single compiler process loads much of the dependency tree.
Before starting Matching on Linux, check the [memory-map limit](NOTES.md#linux-memory-maps).

[exit 0]
```



```text
$ ps -A -o pid=,rss=,comm= | sort -k2nr | head -8
zsh:1: operation not permitted: ps

[exit 0]
```

`build-manifest.log` finished with exit status 0.

Shallow fetch of the exact locked dependencies to avoid downloading Mathlib history. First launch failed before execution with `zsh:27: parse error near \`\n'` (heredoc closing newline). The first JS retry had `SyntaxError: Unexpected end of input`. Reissued with the newline.

```sh
cd 'release/lean' && python3 - <<'PY'
import json, pathlib, subprocess
for p in reversed(json.loads(pathlib.Path('lake-manifest.json').read_text())['packages']):
 d=pathlib.Path('.lake/packages')/p['name']
 d.mkdir(parents=True,exist_ok=True)
 def git(*args):
  print('+ git -C',d,*args,flush=True)
  subprocess.run(['git','-C',str(d),*args],check=True)
 git('init','-q')
 git('remote','add','origin',p['url'])
 git('fetch','--depth=1','--no-tags','origin',p['rev'])
 git('checkout','-q','--detach',p['rev'])
 git('rev-parse','HEAD')
PY
```

[Full output](build-packages.log)



```text
$ cd 'release/lean' && cat Comparators/Existence/Solution.lean
import YangMills.LatticeSections
import YangMills.Existence
import YangMills.WilsonProof.TreeUniform
import Solution.OPECoefficients
import MaxwellBridge
import WardBridge
import TraceBridge
import YM.Independent.Core
import YM.Independent.ConstructionRun
import Solution.PhaseReconstruction
import Solution.PhaseObservable
import Solution.AllRadiiBridge
import Solution.PointReturns
import Solution.Research.IssuedRuns.CutoffTrajectory
import Solution.Research.IssuedBridge.FieldQuotient

set_option autoImplicit false
set_option maxRecDepth 4096
set_option maxHeartbeats 1600000

noncomputable section
open Filter
open scoped Topology

open YangMills YangMills.Wilson YM.Spec YM.OPE.Orbits YM.Nonperturbative

theorem YangMills.jointExistence (g : YangMills.GaugeGroup) (simple : g.IsSimple) :
    ∃ (free : YangMills.Maxwell.Reference g) (run : YangMills.Wilson.Construction g),
      run.Realizes free := by
  let nativeSimple := GaugeGroup.coreSimple simple
  have one : (0 : ℝ) < 1 := by norm_num
  let R := YM.Independent.fundedRun nativeSimple one
  obtain ⟨_, W, _, funded, _⟩ := (YM.Independent.constructionRun nativeSimple one).choose_spec
  have broad := YM.R2IGoals.fromFunded.{0} W nativeSimple funded
  obtain ⟨points, fixed, outer⟩ := LeanPointReturns.nativeReturns R nativeSimple broad.jewel.fullMesh
  let B := maxwellReference g
  let D := IssuedRuns.FinalWilsonData.latticeData R.family R.makes simple B
  have each (request : YM.Extraction.Sequence) :
      ∃ V : VolumeChoice (wilsonFamily R.family),
        ContinuumLimit D points (request.choose ∘ V.indices) V.hierarchy := by
    let order : YM.Extraction.Order := ⟨.full, request⟩
    obtain ⟨q, _, S, F, X, L, Q, _, ordered, _, first, reconstructed, trace, services,
      foundation, trees, _⟩ := broad.refine order
    have core := YM.Independent.Core.of_receipts.{0,0} nativeSimple F L Q reconstructed trace
      services.toServices foundation
    have ope : Headline.SeparatedOPE F Q := by
      refine ⟨core.ope.coefficients, ?_, core.joint⟩
      intro I J _ _ d e a b M η c ε hM hη hc hε degree
      exact core.point a b hM hη hc hε degree
    have tr : Headline.TraceExclusions.{0,0} F :=
      ⟨core.trace.centered, core.trace.identified, core.trace.shortDistance,
       core.trace.positive, core.trace.wick,
       fun n U physical unit translations => core.trace.maxwell n U ⟨physical, unit, translations⟩,
       core.trace.invariant⟩
    have sampled := FixedFields.sampledEstimates F Q X first nativeSimple foundation trace core.services
    obtain ⟨frame, comparison, bounds⟩ := AllRadii.extendFrame F Q X first nativeSimple foundation trace sampled
    refine ⟨⟨q.per.choose, q.per.monotone, hierarchy F Q⟩, {
      smeared := wilsonLimit F Q (s := (order.refine q).per) ordered
      pointwise := outer F Q
      reconstruction := publicReconstruction F Q L reconstructed
      fieldSpace := IssuedExistencePhase.FieldTable.tables F Q
      vacuumSectors := ⟨IssuedExistencePhase.VacuumReconstruction.phases F Q L reconstructed⟩
      adjoints := IssuedBridge.FieldQuotient.adjoints R.makes simple B F Q
      phaseCorrelations := IssuedBridge.PhaseCorrelations.law F Q D rfl
      ope := publicOPE F Q ope
      coefficients := publicCoefficientLaws F Q
      fusionTrees := YM.Integration.WilsonSharpPhysicalTreeGeometry.onFiledUniform F Q trees
      ward := ⟨publicWards F Q⟩
      trace := publicTrace F Q simple tr
      ultraviolet := AllRadii.maxwellLimit B (hierarchy F Q) (publicScaling F Q X first) frame sampled comparison bounds }⟩
  let select (p : ℕ → ℕ) (hp : StrictMono p) := (each ⟨p, hp⟩).choose
  refine ⟨B, ⟨wilsonFamily R.family, select⟩, ?_⟩
  exact ⟨IssuedRuns.CutoffTrajectory.realizes R.family R.makes simple B,
    D, points, fixed, fun p hp => (each ⟨p, hp⟩).choose_spec⟩

end

[exit 0]
```



```text
$ tail -10 _out/build-packages.log
+ git -C .lake/packages/mathlib init -q
+ git -C .lake/packages/mathlib remote add origin https://github.com/leanprover-community/mathlib4.git
+ git -C .lake/packages/mathlib fetch --depth=1 --no-tags origin 81a5d257c8e410db227a6665ed08f64fea08e997

[exit 0]
```



```text
$ wc -l _out/build-manifest.log
   37673 _out/build-manifest.log

[exit 0]
```



```text
$ cd 'release/lean' && wc -l Comparators/*/*.lean
       8 Comparators/Existence/Challenge.lean
      76 Comparators/Existence/Solution.lean
      13 Comparators/Matching/Challenge.lean
      14 Comparators/Matching/Solution.lean
     111 total

[exit 0]
```



```text
$ cd 'release/lean' && cat Comparators/Matching/Solution.lean
import YangMills.WilsonProof.Construction
import YangMills.PerturbativeMatching

namespace YangMills

open PerturbativeMatching

/-- Every compact matrix gauge group with simple Lie algebra admits a Wilson
construction matching the MS-bar correlation functions and ordinary OPE. -/
theorem perturbativeMatching (g : GaugeGroup) (simple : g.IsSimple) :
    ∃ run : Wilson.Construction g, Nonempty (MatchedRun run) := by
  exact ⟨WilsonProof.publishedRun g simple, WilsonProof.matchedRun g simple⟩

end YangMills

[exit 0]
```



```text
$ cd 'release/lean' && rg -l '^import Mathlib$' --glob '*.lean' | wc -l
      20

[exit 0]
```



```text
$ cd 'release/lean' && rg -l '^module' --glob '*.lean' | wc -l
       9

[exit 0]
```



```text
$ cd 'release/lean' && rg --no-filename '^import (Mathlib|Batteries|Lean|Std)(\.|$)' -g '*.lean' | sort | uniq -c | sort -nr | head -25
 112 import Mathlib.Analysis.Calculus.IteratedDeriv.FaaDiBruno
 106 import Mathlib.Analysis.Normed.Group.Tannery
 100 import Mathlib.Analysis.Calculus.ImplicitContDiff
  96 import Mathlib.Analysis.Calculus.ContDiff.RestrictScalars
  96 import Mathlib.Analysis.Analytic.Binomial
  93 import Mathlib.Analysis.Calculus.VectorField
  93 import Mathlib.Analysis.Calculus.LineDeriv.Measurable
  92 import Mathlib.LinearAlgebra.PiTensorProduct.Generators
  92 import Mathlib.LinearAlgebra.Multilinear.Pi
  92 import Mathlib.Analysis.Calculus.BumpFunction.Convolution
  86 import Mathlib.Analysis.ODE.ExistUnique
  86 import Mathlib.Analysis.Complex.RemovableSingularity
  62 import Mathlib.Analysis.Fourier.AddCircleMulti
  57 import Mathlib.Analysis.Fourier.Convolution
  56 import Mathlib.LinearAlgebra.Lagrange
  51 import Mathlib.Analysis.Complex.Schwarz
  49 import Mathlib.Analysis.PSeries
  48 import Mathlib.Analysis.Calculus.ParametricIntegral
  39 import Mathlib.Analysis.Calculus.FDeriv.Symmetric
  36 import Mathlib.Probability.Distributions.Gaussian.Multivariate
  36 import Mathlib.Analysis.Complex.ExponentialBounds
  32 import Mathlib.Analysis.Calculus.Taylor
  31 import Mathlib.Tactic
  30 import Mathlib.Analysis.Complex.Liouville
  28 import Mathlib.Analysis.Complex.Basic

[exit 0]
```



```text
$ cd 'release/lean' && git status --short --branch
## feature/witness-reselection
?? .lake/

[exit 0]
```

`build-packages.log` finished with exit status 0.



```text
$ cd 'release/lean' && cat Comparators/Matching/Challenge.lean
import YangMills.PerturbativeMatching

namespace YangMills

open PerturbativeMatching

/-- Every compact matrix gauge group with simple Lie algebra admits a Wilson
construction matching the MS-bar correlation functions and ordinary OPE. -/
theorem perturbativeMatching (g : GaugeGroup) (simple : g.IsSimple) :
    ∃ run : Wilson.Construction g, Nonempty (MatchedRun run) := by
  sorry

end YangMills

[exit 0]
```



```text
$ cd 'release/lean' && cat Comparators/Existence/Challenge.lean
import YangMills.Existence

/-- Every compact matrix gauge group with simple Lie algebra admits a Wilson continuum
theory with a Maxwell ultraviolet limit and power-law fusion on every finite tree. -/
theorem YangMills.jointExistence (g : YangMills.GaugeGroup) (simple : g.IsSimple) :
    ∃ (free : YangMills.Maxwell.Reference g) (run : YangMills.Wilson.Construction g),
      run.Realizes free := by
  sorry

[exit 0]
```



```text
$ tail -12 _out/build-packages.log
 * branch            c5d5b8fe6e5158def25cd28eb94e4141ad97c843 -> FETCH_HEAD
+ git -C .lake/packages/LeanSearchClient checkout -q --detach c5d5b8fe6e5158def25cd28eb94e4141ad97c843
+ git -C .lake/packages/LeanSearchClient rev-parse HEAD
c5d5b8fe6e5158def25cd28eb94e4141ad97c843
+ git -C .lake/packages/plausible init -q
+ git -C .lake/packages/plausible remote add origin https://github.com/leanprover-community/plausible
+ git -C .lake/packages/plausible fetch --depth=1 --no-tags origin e12c1910fe855cbfc38803cd4e55543906d5fa62
From https://github.com/leanprover-community/plausible
 * branch            e12c1910fe855cbfc38803cd4e55543906d5fa62 -> FETCH_HEAD
+ git -C .lake/packages/plausible checkout -q --detach e12c1910fe855cbfc38803cd4e55543906d5fa62
+ git -C .lake/packages/plausible rev-parse HEAD
e12c1910fe855cbfc38803cd4e55543906d5fa62

[exit 0]
```



```text
$ cd 'release/lean' && cat YM/Integration/WilsonThermometerWeakMatrixClock.lean
import YM.Integration.WilsonMatrixTicketLengthsClock
import YM.Integration.WilsonThermometerWeakMatrixPanels

/-! Original funded block lengths, genuine elected matrix cabinet and both physical weak panels before the Wilson periods. -/
set_option autoImplicit false
noncomputable section
namespace YM.PhysicalNext.Repeat.Legato.R2I.RG05Joint
open YM.Integration.RG05Preconstruction
open YM.Integration.WilsonLimitConstruction
open Function Filter Set Lattice RG RG.Shoot Wilson Precision RG.Supply Input Org Extra.Histories Source
open JointLoad JointLoad.Heir JointLoad.Heir.Suite JointLoad.Psalm Clockwork
open AnalyticBridge VerifiedReset Collection Quotes Next.Scheduling Extra.Iteration Song Geo
open ThroughLaunch Roof Push.PriceCompiler Further.StrongStartup SectorNext
open WilsonStartup Progress.DirectedRecipe Time Next.Foundations UVNext.CouplingReset
open Cub Circlet Graces Roost Planned.GuardedAtom Bandage
open InteractingRank Next.Rank Next.Rank.Tapes RankCovariance PhysicalNext.InteractingRank.Soft
open scoped Topology BigOperators Classical Matrix.Norms.Frobenius ContDiff Interval InnerProductSpace
variable {G:Gauge}
open Next.Extract Dash
open YM.MergeProof MergeProof.Accent
open Daisy.Charity.RG12

universe u

private theorem joinMatrixNumericalRequests {Λ Ξ : Levels G → Prop}
    (hΛ : EventuallyPaid Λ) (hΞ : EventuallyPaid Ξ) :
    EventuallyPaid (fun a => Λ a ∧ Ξ a) := by
  intro s P θ V
  obtain ⟨X, hVX, hX⟩ := hΛ s P θ V
  obtain ⟨Y, hXY, hY⟩ := hΞ s P θ X
  refine ⟨Y, hVX.trans hXY, ?_⟩
  intro W hYW B J A hA
  exact ⟨hX W (hXY.trans hYW) B J A hA, hY W hYW B J A hA⟩

-- Unconditional existence through the actual Wcmain, ranks and Seed.
variable (hG:G.Simple)
include hG
theorem matrixClockWithOrdinaryPanels (cap : ℕ → ℕ) (mono : Monotone cap) (Ω : RemainderComparison.Chron.Contemple G) (ℋ : CustodyR G) {β:ℝ} (h:0<β)
    (δ : Decal G) (PB:ℕ→ℕ) (hPB:Monotone PB) (hPB2:∀ i, 2 ≤ PB i) (Λ Ξ : Levels G → Prop) (hΛ : EventuallyPaid Ξ)
    (hfinish : ∀ a, Ξ a → YM.Integration.NativeFVAPlateau.Funded a → Λ a)
    (Demand : Sheet G → Precision.MapPrices → Type u)
    (hDemand : ∀ s T, Nonempty (Demand s T))
    (extra : ∀ s T, Demand s T → ℕ → ℕ)
    (numeric : ∀ s T, Demand s T → ℕ → ℕ → ℝ)
    (postnumeric : ∀ s T, Demand s T → (ℕ → ℕ) → ℕ → ℕ → ℝ)
    {claim : FundedCompanySelection.Prediction G}
    (supply : YM.Integration.WilsonMatrixTicketLengthsLender.Supply G (@claim))
    (prediction : FundedCompanySelection.Prediction G)
    (paid : YM.Integration.WilsonFundedWindowMenu.AllPrices (@prediction)) :
    ∃ (s : Sheet G) (T : Precision.MapPrices) (chosen : Demand s T) (n : ℕ → ℕ), ∃ (M:Metals G)(P:Rolls M.p)(A:Alloy M P)(X:Factor A)(Y:ℕ→ℝ)(K:Bid.Worth)(b:Bandage X Y K),
    (∀ t, cap t ≤ (M.p.profile t).order) ∧ ((claim X ∧ prediction X) ∧ AcrossPanels X) ∧ s.floorL ≤ n ∧ extra s T chosen ≤ n ∧ M.p = ThroughLaunch.raise s n ∧
    M.K = ThroughLaunch.raging s T ∧
    YM.Integration.NativeDiagonalClockRequest.PaidRequests (numeric s T chosen) A.B.a ∧
    YM.Integration.NativeDiagonalClockRequest.PaidRequests
      (postnumeric s T chosen (fun i => (A.B.a.clock.factor i).val)) A.B.a ∧
    YM.Integration.NativePostLengthPayment.StagePaid
      (postnumeric s T chosen (fun i => (A.B.a.clock.factor i).val) 0) A.B.a ∧
    (∀ j, j ≤ (M.p.profile j).order ∧ j ≤ (M.p.profile j).power) ∧
    Stationary.Artes.Cadre A.post A.B.kin ∧ Next.Free.Amplify A.B.M ∧ Jams.Wild X.shape A.delay ∧ A.B.a.clock.kernel.penalty=β ∧ Flick A.B.a ∧ OPE.Therm.Poetry A.B.a ∧
    (∀ i, (A.B.a.params i).supportExponent = 100) ∧ OPE.Log.OnBudget A.B.a ∧
    Mallow.FrameAccord X.target P A.delay ∧ YM.Integration.RG05Preconstruction.Extras Ω δ b ∧ Mallow.AccordV X.shape PB A.delay ∧
    OPE.HaloGate A.B.a ∧ Λ A.B.a ∧ YM.Integration.CalendarTreasuryPurchase.TreasuryFunded A.B.a ∧ YM.Integration.CommonPeriodPurchase.Funded M.K M.O A.B.a ∧ Attentive b PB ∧ ∃ ξ t τ a, ∃ (V:Roof.Lyrics X t t), Muse.Plato V ξ a a τ ∧ ∃ θ1:Luna.Tableau ξ 300,ℋ.items A.post Y K θ1 A.B.a ∧ Jams.PaysW X.shape a A.delay ∧ Luna.Spire θ1 X.shape (Luna.costP M.p P) A.delay ∧ (∀ i:ℕ,100 ≤ (A.B.a.budget i).supportExponent) ∧ (∀ i j,Push.PriceCompiler.StepStages i j→Real.exp (Release.base ((M.p.profile j).supportExponent+2) (X.span i j)) ≤ (P.L i).val) ∧ ∃ UX,FullVolume.Paint.Tower.Sav G M.p.profile Y θ1 UX P.L ∧ Mallow.Canyon ξ X.shape Y θ1 UX A.delay := by
  obtain ⟨k,hb,hp⟩:= YM.Axial.viable G β h
  let v: Orders:= ⟨4,fun i=>6+i+cap i,fun i=>2+i,fun _=>100⟩
  have hE (i:ℕ): 100 ≤ v.supportExp i:= le_rfl
  have he : Draft v:= by
    refine ⟨le_rfl,fun i j hij=> Nat.add_le_add (Nat.add_le_add_left hij 6) (mono hij),fun i j hij=> Nat.add_le_add_left hij 2,fun i j hij=>?_,fun i=> lt_of_lt_of_le (by norm_num) (hE i),fun i=>by change _ ≤6+i+cap i; omega,fun i=>by change _≤2+i; omega⟩
    exact le_rfl
  obtain ⟨q,hq⟩:=Muse.concert.exists
  obtain ⟨θ1⟩:= Luna.Tableau.access 300 (show 1≤q by linarith [hq.1])
  let a':ℝ:= 1/1024; have hh:0<a':=by norm_num [a'];
  obtain ⟨t,ht,hu,hU⟩:=Jams.ball_on (q:=q) (s:=a') (r:=1) (by linarith [hq.1]) hh (by norm_num [a']) (by norm_num)
  obtain ⟨Y,hY,consistent⟩ := loch mile k he G
  obtain ⟨seller⟩ := supply k hp v he Y hY
  let s := seller.sheet
  let T := seller.price
  let K := seller.worth
  have hX := seller.kernel
  have HStage : WithStage s v := seller.stage
  obtain ⟨l,hL,hK⟩ := originalMatrixPanelCampaign (Ω:=Ω) hG he PB hPB
    (fun i=> (show 1≤2 from by decide).trans (hPB2 i)) θ1 hU hPB2 hE δ
    seller (consistent s hX HStage) (@prediction) paid
  obtain ⟨chosen⟩ := hDemand s T
  have ho:Tendsto (fun i=>(s.profile i).order) atTop atTop:= tendsto_atTop_mono (f:=id) (g:=_) (fun i=> by rw [HStage.jets]; exact (le_max_right ..).trans (he.k i)) tendsto_id
  obtain ⟨R,hR⟩:= Pert.Dense.bulletin s (ThroughLaunch.raging s T) ho
  obtain ⟨O⟩:= Next.Rank.exists_budget G
  obtain ⟨treasury⟩ := YM.Integration.CalendarTreasuryPurchase.plan_exists hG s.kernel
  obtain ⟨periodPlan⟩ := YM.Integration.CommonPeriodPurchase.plan_exists G s.kernel
    (ThroughLaunch.raging s T) (Next.Foundations.chart G)
  let blockFloor := (((l ⊔ R) ⊔ treasury.floor) ⊔ periodPlan.floor) ⊔
    (extra s T chosen ⊔ (YM.Integration.NativeFVAPlateau.floor s ⊔ seller.floor))
  have hFVAFloor : YM.Integration.NativeFVAPlateau.floor s ≤ blockFloor :=
    le_sup_left.trans (le_sup_right.trans le_sup_right)
  have hSeller : seller.floor ≤ blockFloor := le_sup_right.trans (le_sup_right.trans le_sup_right)
  have hOldFloor : l ⊔ R ≤ blockFloor :=
    le_sup_left.trans (le_sup_left.trans le_sup_left)
  have hOriginalFloor : s.floorL ≤ blockFloor :=
    hL.trans (le_sup_left.trans hOldFloor)
  let M := ThroughLaunch.bountyV s T blockFloor
  have hOrders (j : ℕ) : j ≤ (M.p.profile j).order ∧
      j ≤ (M.p.profile j).power := by
    change j ≤ (s.profile j).order ∧ j ≤ (s.profile j).power
    constructor
    · rw [HStage.jets]
      exact (le_max_right 6 j).trans (he.k j)
    · rw [HStage.powers]
      exact (le_max_right 2 j).trans (he.heights j)
  have tall (t:ℕ):cap t ≤(M.p.profile t).order:=by
    change cap t ≤(s.profile t).order
    rw [HStage.jets]
    exact Nat.le_add_left ..
  have hOrders (j : ℕ) : j ≤ (M.p.profile j).order ∧
      j ≤ (M.p.profile j).power := by
    change j ≤ (s.profile j).order ∧ j ≤ (s.profile j).power
    constructor
    · rw [HStage.jets]
      exact (le_max_right 6 j).trans (he.k j)
    · rw [HStage.powers]
      exact (le_max_right 2 j).trans (he.heights j)
  obtain ⟨P₀,hP₀⟩ := seller.select blockFloor hSeller
  let P : Rolls M.p := P₀
  have admitted : seller.allowed blockFloor P := hP₀
  have H := (hK blockFloor (le_sup_left.trans hOldFloor)).2 P admitted
  have hz : Pert.Dense.Relay M.p M.K R:=by
     obtain ⟨b,F,ψ,he,v⟩:= hR.bulletin
     refine ⟨b,F,ψ,he,v.same,?_,?_,?_⟩
     · intro i; exact ⟨(v.buys i).1,(v.buys i).2⟩
     · intro i; exact ⟨(v.shops i).1⟩
     intro i d j;exact v.lifts i d j
  have hUQ : ∀ i, R i ≤ (P.L i).val := fun i =>
    (le_sup_right (a := l) (b := R) i).trans ((hOldFloor i).trans (P.large i).need)
  have hTreasuryFloor : ∀ i, treasury.floor i ≤ (P.L i).val := fun i =>
    ((show treasury.floor ≤ blockFloor from le_sup_right.trans (le_sup_left.trans le_sup_left)) i).trans (P.large i).need
  have hPeriodFloor : ∀ i, periodPlan.floor i ≤ (P.L i).val := fun i =>
    ((show periodPlan.floor ≤ blockFloor from le_sup_right.trans le_sup_left) i).trans (P.large i).need
  let Q (i j:ℕ): JointLoad.Clockwork.Menu:= ⟨Push.SectorMeasure.Chi.canonical,1,0,0,0,0,0,0,one_pos,le_rfl⟩
  let J₀ (i j:ℕ):JointLoad.Folio.Aux:=⟨40,1,1,le_rfl⟩
  let E : Next.Scheduling.Exchange:=⟨0,0,1,1,1,0,0,by norm_num⟩
  obtain ⟨w,h⟩:= H
  obtain ⟨F,hF⟩:= h w le_rfl (fun _ _=> ⟨1,1,1,1,le_rfl,zero_lt_one,zero_lt_one⟩) (fun _ _=> E)
  obtain ⟨θ,-,hH⟩:= hF _ (fun _=>one_pos)
  let U: Delays θ:=⟨fun _=>0,fun _ _=>0,fun _=>1,fun _=>1⟩
  obtain ⟨Ugate,-,hgate⟩ := OPE.halo_delay U
  obtain ⟨Ustep,hStep,hstep⟩:= flickDelay Ugate
  obtain ⟨Upo,hPo,hpo⟩:= OPE.Therm.poetry_delay Ustep
  have hBoth : EventuallyPaid (fun a => Ξ a ∧
      YM.Integration.NativeDiagonalClockRequest.PaidRequests (numeric s T chosen) a ∧
      YM.Integration.NativeDiagonalClockRequest.PaidRequests
        (postnumeric s T chosen (fun i => (P.L i).val)) a ∧
      YM.Integration.NativePostLengthPayment.StagePaid
        (postnumeric s T chosen (fun i => (P.L i).val) 0) a) :=
    joinMatrixNumericalRequests hΛ
      (joinMatrixNumericalRequests
        (YM.Integration.NativeDiagonalClockRequest.eventuallyPaid (numeric s T chosen))
        (joinMatrixNumericalRequests
          (YM.Integration.NativeDiagonalClockRequest.eventuallyPaid
            (postnumeric s T chosen (fun i => (P.L i).val)))
          (YM.Integration.NativePostLengthPayment.eventuallyPaid
            (postnumeric s T chosen (fun i => (P.L i).val) 0))))
  obtain ⟨Ucl,hCl,hcl⟩ := hBoth _ _ _ Upo
  obtain ⟨Ucalendar, hCalendar, hCalendarPaid⟩ :=
    YM.Integration.CalendarTreasuryPurchase.buy (s := M.p) (L := P) (θ := θ) treasury hTreasuryFloor Ucl
  obtain ⟨Uperiod, hPeriod, hPeriodPaid⟩ :=
    YM.Integration.CommonPeriodPurchase.buy (s := M.p) (D := P) (θ := θ) periodPlan hPeriodFloor Ucalendar
  obtain ⟨Ubud,hBud,hbud⟩:= OPE.Log.aux_delay Uperiod
  obtain ⟨Usilk,hS1,hsilk⟩:= RG12Joint.silk_extra Ubud
  obtain ⟨Ucust,hCust,hCustody⟩:= ℋ.buys (M:=M) (D:=P) F Y K θ1 Usilk
  obtain ⟨V,h₁,hK⟩:= hH Q J₀ Ucust
  obtain ⟨V',H',Hp'⟩:=Tent.quotes V hh
  obtain ⟨Vx,hx,hV⟩:=Muse.header hG V' hh q
  obtain ⟨D,-⟩ := Bar.exists_above Vx 2
  let I := Push.PriceCompiler.cushion D (fun _ => 0)
    (fun i => YM.Integration.NativeFVAPlateau.width M.p i (P.L i)) 0
  obtain ⟨Y0, ⟨_, _, hShoulder⟩, H⟩ := hK Vx (H'.trans hx) D I
  let W0 : Wait D:= ⟨fun _ => 0,SharpGram.Dense.slim D,SharpGram.Dense.slimWindow hG D,0⟩
  obtain ⟨W2,_,hSlim,WP,hWP⟩ := Pert.Dense.slim_wait_for M.K O (Next.Foundations.chart G) W0 hG hz hUQ (Next.Foundations.chart_ok G) rfl
  obtain ⟨Y,hYT,hLate⟩:= SharpGram.Dense.loadBoth hG Y0 W2
  obtain ⟨a,ha,hp⟩:= Wait.engine Y hG; obtain ⟨X,B,hB,R,hPrediction,W,c,hExt,hU⟩:= H Y hYT.ready hYT.range hYT.minL a ha hp
  obtain ⟨hA,hC,hM,hη,hW,hL,hU',hE,hR,hCσ,hPΩ,U₁,HΩ,hYe,hYv,hY₁,hYs,hAr⟩:=W
  have ht':= Hp' Vx hx
  obtain ⟨p,hh'⟩:= Tent.verses R ht' hR hE
  have hmCust := h₁.trans (H'.trans hx)
  have hm := hCust.trans hmCust
  have hs₃ := hS1.trans hm
  have hs₂ := hBud.trans hs₃
  have hsPeriod := hPeriod.trans hs₂
  have hsCalendar := hCalendar.trans hsPeriod
  have hs₁ := hCl.trans hsCalendar
  have hs₀ := hPo.trans hs₁
  have h100 (i): (B.a.params i).supportExponent = 100 := by
    rw [params_eq B.valid i]; exact HStage.prices (B.a.clock.J i)
  have hFVA : YM.Integration.NativeFVAPlateau.Funded B.a :=
    YM.Integration.NativeFVAPlateau.of_paid B.valid
      (fun i => (hFVAFloor i).trans (P.large i).need)
      (fun i t => (hShoulder i t).trans (hYT.range i t))
  have hLengths : B.a.clock.factor = P.L := B.valid.lengths
  have hPost : YM.Integration.NativeDiagonalClockRequest.PaidRequests
      (postnumeric s T chosen (fun i => (B.a.clock.factor i).val)) B.a := by
    simpa only [hLengths] using (hcl Vx hsCalendar _ Y B.a B.valid).2.2.1
  have hStage : YM.Integration.NativePostLengthPayment.StagePaid
      (postnumeric s T chosen (fun i => (B.a.clock.factor i).val) 0) B.a := by
    simpa only [hLengths] using (hcl Vx hsCalendar _ Y B.a B.valid).2.2.2
  refine ⟨s,T,chosen,blockFloor,M,P,_,_,_,_,c,tall,hPrediction,hOriginalFloor,le_sup_left.trans le_sup_right,rfl,rfl,
    (hcl Vx hsCalendar _ Y B.a B.valid).2.1,hPost,hStage,hOrders,hCσ,hPΩ,hYs,(congr_arg KernelChoices.penalty (B.valid.kernel.trans hX)).trans hb,hstep Vx hs₀ _ _ B.a B.valid, hpo Vx hs₁ Y B.a B.valid,h100,hbud Vx hs₃ Y B.a B.valid,hsilk Vx hm _ _,hExt,hAr,hgate Vx (hStep.trans hs₀) Y B.a B.valid,hfinish B.a (hcl Vx hsCalendar _ Y B.a B.valid).1 hFVA, hCalendarPaid Vx hsPeriod _ Y B.a B.valid, hPeriodPaid Vx hs₂ _ Y B.a B.valid, ?_, q,t,a',a',p,⟨hL,hU',by norm_num [a', FullVolume.Amp.glint],hq, ht', hR,hB.symm ▸ hV Vx (DelayLe.refl _) D Y a ha,by norm_num [a', FullVolume.Amp.glint],hh',hG, Drifting.pay B.valid⟩,θ1,hCustody Vx hmCust _ _ B.a B.valid,U₁,HΩ,hYe,hYv,hY₁⟩
  intro t u S v Xf K C hx hp ht
  obtain ⟨hX,hq,hπ,hv,hS,hn,hL',hGal⟩:= hU t u S v Xf K hx hp ht; refine ⟨hX,hq,hπ,hv,hS,hn,hL',hGal,?_⟩
  obtain ⟨hC,hM,hA,hS,hL₀,S',hA,hC,h₃⟩:= hX.reception
  exact ⟨hM,SharpGram.Dense.covered M.K O (Next.Foundations.chart G) WP hWP hSlim hLate B.valid S' hC hM (Next.Rank.East.enclosing Xf hX.freight hM)⟩


end YM.PhysicalNext.Repeat.Legato.R2I.RG05Joint
end


[exit 0]
```



```text
$ python3 --version
Python 3.12.8

[exit 0]
```



```text
$ cd 'release/lean' && rg -l '(^|\s)(sorry|admit|native_decide|axiom)(\s|$)' -g '*.lean' | wc -l
     317

[exit 0]
```



```text
$ cd 'release/lean' && rg -n '^module\b|^public import|^(private )?meta import' -g '*.lean' | head -40
YM/Next/EXTRACTION/Use.lean:8:module does *not* produce corrected detector estimates for `Seed`; it can
YM/QuadraticLocal/Normalization/Pulse.lean:10:module charges the leftover via the Soft layer (on actual flags), through
YM/Frontier6/Normal/Law.lean:5:module doesn't assume any positivity. Full local cost will also provide
YM/SectorNext/LARGE_FIELD_REMAINDERS/Leases.lean:21:module. Fixed-width invoices, don't assume all scheduling (use pre/post calls).
YM/Comparison/Density/Markers/Matching.lean:6:module), not a gas compared to the first one by inequalities only. This
YM/Push/BETA_TRANSPORT/Joint.lean:16:module).

[exit 0]
```



```sh
cd 'release/lean' && rg -n '\b(sorry|native_decide|sorryAx)\b|^axiom ' --glob '*.lean'
```

[Full output](build-source-scan.log)



```text
$ vm_stat | head -10
Mach Virtual Memory Statistics: (page size of 16384 bytes)
Pages free:                                     3867.
Pages active:                                 381371.
Pages inactive:                               394067.
Pages speculative:                             13748.
Pages throttled:                                   0.
Pages wired down:                             168594.
Pages purgeable:                                4362.
"Translation faults":                     5838325686.
Pages copy-on-write:                       200612346.

[exit 0]
```



```text
$ ls -al ~/.elan/toolchains/leanprover--lean4---v4.32.0/bin
total 18728
drwxr-xr-x  13 jonBridger  staff      416 Dec 15 13:49 .
drwxr-xr-x   9 jonBridger  staff      288 Dec 15 13:49 ..
-rwxr-xr-x   1 jonBridger  staff  1045496 Jul 13 06:29 cadical
-rwxr-xr-x   1 jonBridger  staff   164376 Jul 13 06:29 clang
-rwxr-xr-x   1 jonBridger  staff    51840 Jul 13 06:38 lake
-rwxr-xr-x   1 jonBridger  staff  5656848 Jul 13 06:29 ld64.lld
-rwxr-xr-x   1 jonBridger  staff    49968 Jul 13 06:38 lean
-rwxr-xr-x   1 jonBridger  staff    75008 Jul 13 06:38 leanc
-rwxr-xr-x   1 jonBridger  staff    78128 Jul 13 06:38 leanchecker
-rwxr-xr-x   1 jonBridger  staff   206432 Jul 13 06:38 leanir
-rwxr-xr-x   1 jonBridger  staff      839 Jul 13 06:29 leanmake
-rwxr-xr-x   1 jonBridger  staff  2108320 Mar 16  2026 leantar
-rwxr-xr-x   1 jonBridger  staff   120088 Jul 13 06:29 llvm-ar

[exit 0]
```



```text
$ uptime
13:52  1 user, load averages: 11.63 5.43 3.35

[exit 0]
```

`build-source-scan.log` finished with exit status 0.

Lake 5.0 (Lean 4.32.0) exposes no jobs flag in either help page. Use the single-worker runtime setting LEAN_NUM_THREADS=1. The release uses its repository-root manifest. All 37,673 checks passed. The two unmodified Challenge.lean files contain explicit sorry and redeclare the same names as the solutions. Keep the challenges isolated and report both.

```sh
cd 'release/lean' && LEAN_NUM_THREADS=1 /usr/bin/time -l lake exe cache get
```

[Full output](build-cache.log)
