# Strategy Consult on the Four-Dimensional Yang-Mills Campaign (FINISH Row 2086)

- **Queue item:** Q11 (`FINISH.md` row 2086)
- **Model:** Carbon (independent answer; no other `library/gap-next-*.md` read)
- **Credits:** Ethan Sussman and Levent Alpoge (with Claude and Codex) for their account and Lean release (`row 1455`); Tadeusz Balaban for his renormalization-group papers; the OpenAI and `yang-mills-group` authors for their public all-group Lean claim (`row 2062`); prior campaign rows cited by `FINISH.md` number.
- **Labels:** `PROVED`, `CITED`, `ARGUED`, `GUESSED`.

---

## 1. Overall Verdict: Change Course and Scale Down

**Recommendation (`ARGUED`).** **Change course and scale down** from continuous multi-slot reduction loops to a single, hard-gated research stream. Do not continue at the current firehose pace on conditional proof-tree wrappers, and do not stop cold before executing one bounded strong-side sprint (Section 2) and banking two high-value, Lean-verified standalone papers already 80% built in the repository (Section 4).

**Why the current pace has hit diminishing returns (`CITED` / `ARGUED`).**
1. **What is already solved vs what is actually blocking (`CITED`).** Continuum subsequential existence without a mass gap is kernel-checked for $\mathrm{SU}(2)$ `tr F^2` in the Sussman–Alpoge release (`row 1455`) and publicly reported as `REPLAY_PASS` (100,168 Lean declarations, no `sorryAx`) at component Wightman level for compact simple matrix Lie groups in `OpenAI-YM-20261028` (`row 2062`). On the infrared consumer side, `ExpClusters` (`rows 1679, 1681, 1691`), `Theorem S` (`rows 697/699, 1508/1525`), `Theorem CUB` (`rows 1930/1932`), and `(PUR-io)` (`Offset.lean`) are all kernel-checked. Neither ultraviolet existence nor consumer algebra is the bottleneck (`row 2048` §8).
2. **Why ~100 runs this week (`rows 1984–2083`) barely moved the yardstick (`ARGUED`).** Apart from `rows 2016/2017` moving the wide-scope strong endpoint from $0.4838$ to $123/250 = 0.4920$ ($1/2$ for planar periods $\ge 14$), nearly every run in `rows 2030–2083` reshaped conditional implications around an unproved order-one estimate: `STEP-1` chains (`check 2057`), slab-stiffness `P4` rounds (`rows 2060, 2064, 2067, 2068, 2071, 2074, 2076, 2077, 2078, 2083`), polynomial UV intervals (`rows 2065, 2070, 2075, 2079`), and `Form L` encodings (`rows 2066, 2069, 2073`). Those runs exposed genuine traps — opposite-wall Weyl collapse (`check 2074`), $\Theta(b N_t^2)$ rough face starts (`rows 2077, 2078`), neutral-singlet blindness of pure stiffnesses (`check 2076`, resolved structurally in `row 2083`), and exact vanishing of moving internal-cut Fisher gains on unanchored slabs (`row 2083` Theorem 3.1, author-only) — **but zero runs proved a positive non-perturbative step at $\beta \in [1, 5/2]$**.
3. **The structural mathematical wall (`CITED` / `ARGUED`).** Crossing $\beta \in (123/250, y_F)$ requires bounding a 4D non-abelian Gibbs integral where polymer expansions diverge (`rows 836/841, 1908/1914`), $-\log k_d(0, z)$ is non-convex across Gribov horizons and vortices (`rows 1812/1819, 2009/2013`), reflection positivity and Gaussian domination fail to separate $\mathrm{SU}(2)$ from gapless/first-order twins (`rows 1944/1946, 1948/1952, 1953/1958`), and 2D $\mathrm{O}(N)$ soft twists lack a bounded-cost gauge-invariant 4D analogue (`rows 1011, 1016, 1381`).

**Honest probability and realistic best outcome (`GUESSED`).**
- **Full Clay mass gap via current tools (`GUESSED`):** Low ($< 5\%$ over 100–200 runs). Without a genuinely new representation of 4D non-abelian gauge fields at $\beta \in [1, 2.5]$ (e.g. a hidden dual positivity or multiscale surface resummation not yet in the literature), sessions will keep rediscovering equivalent R1 reformulations of the crossover gap.
- **Realistic best outcome (`GUESSED`):** (i) Moving the Lean-verified 4D $\mathrm{SU}(2)$ strong-coupling endpoint into $[0.55, 0.75]$ (and lifting the effective-action ball `(IR-X)` past $1/2$); (ii) settling `row 2079`'s weak-coupling polynomial input `(10)` (aided by inspecting `OpenAI-YM-20261028`); and (iii) publishing two or three fully kernel-verified mathematical physics papers from the lane's proved machinery.

---

## 2. Single Best Technical Direction (20-Run Horizon) and First Three Runs

**Chosen direction (`ARGUED`).** **Computer-assisted character-moment and finite-cluster block certificates in $\beta \in (123/250, 9/10]$**, targeting a substantial jump in the wide-scope 4D $\mathrm{SU}(2)$ strong endpoint $\beta_s$ (from $0.492$ toward $0.58\text{--}0.75$, both for bare Wilson and for `(IR-X)`).

**Why this direction and not the others (`PROVED` / `CITED` / `ARGUED`).**
1. **Why a physical phase transition sits near $\beta \approx 0.94$ on single layers, leaving $(0.492, 0.85]$ wide open (`PROVED` / `CITED` / `ARGUED`).** On a unit slab $N_t = 1$ with flat spatial walls, temporal links $V_x \in \mathrm{SU}(2) \cong S^3$ form the exact 3D $\mathrm{O}(4)$ rotor model $\exp(\beta \sum_{x,\mu} V_x \cdot V_{x+\hat{\mu}})$ (`check 2074` §2, `PROVED`). By Fröhlich–Simon–Spencer (1976, `CITED`), 3D $\mathrm{O}(4)$ undergoes continuous symmetry breaking at finite $\beta_c^{\mathrm{3D\,O(4)}}$ ($\approx 0.936$ numerically, `CITED` `row 1867`). That 1-layer deconfinement transition explains why single-slice Dobrushin (`4 G_3 \approx 1.011`, `rows 1908/1914`) and frame-slice chains (`rows 1983, 1995`) hit a wall near $\beta \approx 1$. **Below $\beta \approx 0.85$, no physical transition exists (`ARGUED`):** the stall of `rows 2016/2017` at $123/250 = 0.4920$ is technical slack from bounding perpendicular 4D staples by worst-case single-link chord constants rather than exact $\mathrm{SU}(2)$ character/polynomial contractions on 3D/4D cells (`row 1854`).
2. **Why not more `P4` / `Phi`-engine rounds (once running `row 2080` and `check 2082` finish) (`ARGUED`).** Five rounds (`rows 2064–2083`) have already reduced the architecture (`row 2083` closes `M4` unconditionally for $\mathcal{M}_{\mathrm{1w}}$), leaving the raw non-convex integral $u_d(\mathbf{1}) - L\mathbb{E}_{P_{d,(L-1)d}}[u_d]$ at $\beta \in [1, 2.5]$, where no analytical lower bound exists and exact 4D quadrature at $d \ge 4$ is infeasible ($> 100$ coupled $\mathrm{SU}(2)$ links).
3. **Why not explicit weak-floor lowering (`FLOOR`) (`CITED` / `ARGUED`).** Checked obstructions (`FL2, FL3, FL3b, FL3c` in `rows 1766–1803`; `rows 1953, 1959, 1962, 1969`) rule out fixed-range action returns, while explicit Balaban multi-scale constants still sit astronomically far above $\beta \sim 2.5$.
4. **Why not asymptotic `Form L` (`M3-L1..L3`) (`CITED` / `ARGUED`).** `Row 2073` eliminated vertex frames cleanly, but bounding the loop $S_{16}$ residual across the crossover scale `M3-L3` faces the same order-one non-abelian barrier; by contrast, **fixed-scale** finite-cell contraction at $\beta \in (0.5, 0.8]$ is finite-dimensional and Lean-certifiable.

**First three runs, deliverables, and kill criteria (`ARGUED`).**
- **Run 1 — Exact rational prototype screen: 3D/4D character-moment block cover vs radius-2 3D bridge Stein corrector.**
  - *Task:* Compare (a) upgrading `row 2016`'s planar $B(Q_{N\times N})$ cover to a 3D/4D cell cover that integrates internal links via exact $\mathrm{SU}(2)$ Bessel/polynomial character moments (`rows 1348, 2055`) rather than worst-case chord triangle inequalities, against (b) `row 2009`'s checked 3D invariant bridge criterion `(12)` (`check 2013`, giving `(M-1r)` directly) equipped with `row 2015/2040`'s finite-support Casimir–Stein corrector. Test at $\beta \in \{27/50, 14/25, 3/5, 13/20\}$.
  - *Deliverable:* Exact Python `Fraction` script reporting contractivity $< 1$ (or $\bar{a}_G < 1/2$) on all even tori with periods $\ge 12$.
  - *Kill criterion:* Kill immediately if neither prototype certifies $\beta_1 \ge 27/50 = 0.54$ within $< 4$ GB RAM and $< 10$ min single-thread runtime.
- **Run 2 — Full hand proof + Lean 4.36.0 kernel certificate at maximal certified $\beta_1 \ge 27/50$.**
  - *Task:* Write the complete wide-scope `Theorem S` seed (or `(M-1r)`) proof at the winning $\beta_1$ and encode the rational enclosure in `Init`-only Lean 4.36.0 (no `native_decide`, explicit binders, Mac mini replay).
  - *Deliverable:* Proved wide-scope strong endpoint $\beta_s = \beta_1 \ge 27/50$ on all even tori with periods $\ge n_0 \le 16$, replayed on the Mac mini.
  - *Kill criterion:* Reject any certificate requiring astronomical box floors ($n_0 > 32$, avoiding vacuous bounds like `row 1889`'s $2^{31}+2$) or exceeding the Mac mini's 16 GB RAM cap.
- **Run 3 — Cross-provider check + effective-action exit ball `(IR-X)` past $1/2$.**
  - *Task:* Cross-provider check of Run 2 (`rule 12`), plus extending `rows 1912/1916`'s effective-action polymer ball ($11/25 = 0.44$) onto the new multi-plaquette cell so blocked effective actions also exit above $1/2$.
  - *Deliverable:* Checked ledger update moving both bare $\beta_s$ and `(IR-X)` above $1/2$.
  - *Kill criterion:* If subsequent 3-run cycles advance $\beta_s$ by $< 0.03$ per cycle, stop strong-edge extensions and pivot completely to Section 4.

---

## 3. What the Lane Is Doing Wrong in Method and Process

1. **The "conditional reduction treadmill" (`ARGUED`).** Over `rows 2032–2083`, the lane repeatedly spent 6-hour max-effort slots rewriting conditional bridges (`(P) -> (A) -> (S)` in `check 2057`; five `P1–P5` slab-stiffness rounds in `rows 2060–2083`) while the core inequality had zero proved instances on 4D $\mathrm{SU}(2)$ tori. Prove a conditional bridge **once**, then block further wrapper rows until a positive bound holds on an interacting 4D test case.
2. **Skipping 15-minute finite toy-model gates before 6-hour proof runs (`CITED` / `ARGUED`).** Multiple rounds ran before elementary counterexamples caught structural flaws: opposite-wall Weyl loss (`rows 2064, 2068` vs `check 2074` / `row 2078`), sharp-pin cubic starts refuted on $n_s = 2$ (`row 2068` vs `check 2074`), $\Theta(b N_t^2)$ full-face start blowup (`rows 2067, 2071, 2077` vs `row 2077` `(7)`, `row 2078` Theorem 2.2), and zero wall Casimir on neutral states (`check 2076`). Require a 30-line check on $2^4$ at $\beta \in \{0, 1, \infty\}$ *before* queuing a full row.
3. **Over-investing in narrow negative obstructions and meta-checks (`CITED` / `ARGUED`).** Heavy compute went to proving obstructions to specific ansätze (`rows 1941–1972, 1983–1991, 2009, 2014`) and then running scope-check rows (`rows 2022, 2023, 2026`) showing each obstruction excluded only its literal premise class. Refuting a narrow ansatz moves neither endpoint.
4. **Prematurely banning fixed-$\beta$ progress (`row 2048` D9) (`ARGUED`).** Decision D9 halted fixed-coupling strong-edge rows because fixed $\beta$ alone cannot reach $\beta_K \to \infty$. Banning the *only* regime with convergent constructive tools left 100% of effort stalled on an uncracked crossover bottleneck with zero incremental milestones.
5. **Under-reading external formalized codebases (`CITED` / `ARGUED`).** `Row 2062` inspected only the 300-line top-level interface of `OpenAI-YM-20261028`, leaving 100,168 kernel-checked declarations unread while five rows (`2065, 2070, 2075, 2079, 2081`) re-derived two-cutoff weak-coupling pressure bounds from partial quotations of unread Balaban papers (`library/lit-balaban.md`).

---

## 4. Higher-Value Uses of These Resources (Publishable & High-Leverage Targets)

1. **Standalone Paper 1 — Computer-Assisted, Lean-4-Verified Mass Gap for 4D $\mathrm{SU}(2)$ Lattice Yang–Mills up to $\beta \ge 1/2$ (and $\beta_s$ from Section 2) (`CITED` / `ARGUED`).**
   - *Assets on file:* Kernel-checked `wilson_theoremS` (`rows 1508/1525`) + kernel-replayed block-cover certificates at $123/250 = 0.492$ and $1/2$ (`rows 2016/2017`, axioms `propext` only).
   - *Work needed (~8–10 runs):* Close the minor consumer-gluing items flagged in `check 2017` (extending even cube sizes cleanly into `Theorem S`), incorporate Run 2's higher $\beta_s$, and write one self-contained manuscript + unified Lean build.
   - *Value:* Published rigorous 4D $\mathrm{SU}(2)$ cluster-expansion mass-gap bounds sit at tiny implicit couplings ($\ll 0.1$). A self-contained, computer-assisted, Lean-kernel-verified 4D $\mathrm{SU}(2)$ mass gap past $\beta = 1/2$ is a concrete, high-visibility mathematical physics publication with zero unproved hypotheses.
2. **Standalone Paper 2 — Universal Center-Free Finite-Volume Mass-Gap Criteria and Quotient-Group Descent for Compact Simple Gauge Theories (`CITED` / `ARGUED`).**
   - *Assets on file:* `Theorem S` and `Theorem CUB` (`rows 697/699, 1930/1932`), general-$G$ `TorusData` + reflection-positive kernel-fidelity / one-wall slice-pinning bounds (`rows 2072, 2078, 2083`), and $\pi_1(G) \ne 0$ bundle-summed torus floors vs universal-cover descent (`row 2048` nodes `Q1, Q2, M1d`; `check 2059` C1, C3, C8, C9).
   - *Work needed (~6–8 runs):* Generalize `TheoremS.lean` / `CubicDefect.lean` instantiation from $\mathrm{SU}(2)$ to arbitrary compact connected simple $G$ in Lean and cross-check `row 2083`'s fidelity bridge.
   - *Value:* Publishable structural theorem valid for all compact simple groups (including centerless $G_2, F_4, E_8$ and quotients $\mathrm{SO}(3), \mathrm{PSU}(N)$), directly usable alongside `OpenAI-YM-20261028`'s all-group existence framework.
3. **High-Leverage Diagnostic (2 cheap reader/replay runs) — Audit Internal RG Modules of `OpenAI-YM-20261028` (`row 2062`) (`ARGUED`).**
   - *Task & Value:* Clone `OpenAI-YM-20261028` (`3456e5e75`) into an isolated scratch folder outside the repo, run a Mac mini kernel replay, and map its internal weak-coupling RG and vacuum-energy declarations against `row 2079`'s polynomial pressure condition `(10)`. Either it supplies already-formalized weak-coupling machinery for all compact simple groups, or it confirms cleanly where its phase-mixture construction stops.

RESULT: Change course and scale down from continuous conditional-reduction loops to one hard-gated 20-run sprint pushing the Lean-verified 4D SU(2) strong-coupling endpoint past 1/2 toward [0.55, 0.75] via character-moment/cluster block certificates (below the 1-layer 3D O(4) transition near 0.94), paired with auditing OpenAI's all-group Lean RG modules and packaging the lane's proved strong-coupling and universal center-free consumer theorems into standalone kernel-verified publications.
