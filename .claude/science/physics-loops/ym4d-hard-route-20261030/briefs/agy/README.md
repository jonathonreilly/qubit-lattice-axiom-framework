# How the agy queue works

Owner decision, 2026-11-29: Claude must not launch agy. Reports link Claude-driven, headless agy use to Google account suspensions, and the Antigravity Additional Terms (clause 6) bar "using third party software, tools, or services to access the Service". So the owner starts each agy session in the agy app and pastes [PROMPT.md](PROMPT.md) once. The agy agent then works through [QUEUE.md](QUEUE.md) by itself, and the two sides share work only through this git branch.

**Branch:** `agy/ym4d-queue`. Its local checkout is `~/ym4d-lead/agy-wt`.

**The lead (Claude) maintains the list:**

- Adds an item by appending a new `## Qn [open]` section at the end. Each item has a **Model** line, an **Output** line and a self-contained brief. The brief states the problem and lets the agent choose its method.
- Edits an item only while it is `[open]`, `[hold]` or `[question]`. Answers a question under the item and sets it back to `[open]`.
- Never edits an item that is `[in progress]`.
- Pulls with `--rebase` before every change, and never force-pushes.

**When an item is `[done]`, the lead:**

- copies its output into the lead branch `claude/ym4d-hard-route`;
- records it in `FINISH.md`;
- runs the cross-provider check and any Lean run;
- tells the owner the verdict.

**The agy session:**

- writes only the output files its items name, plus the status tag of the item it works on;
- works only the items whose Model line names its own model;
- stops when its items are done or its quota runs out.

**Rules that stay in force:** one agy session at a time; no paying, upgrading or extra accounts; nothing is posted outside the repository. Headless `agy -p` runs started by Claude, by scripts or by loops are not allowed.
