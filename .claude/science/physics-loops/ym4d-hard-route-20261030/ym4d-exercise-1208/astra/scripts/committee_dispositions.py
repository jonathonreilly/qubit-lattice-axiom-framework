"""Keep the recorded outcome and the applicable step-6 judgment for each late probe."""
import csv
import re
from pathlib import Path

OUTPUT = Path(__file__).resolve().parent
LANE = OUTPUT.parents[2]
PHASES = [
    (2197, "A–E", "Use the checked effective-action class only after proving membership for the actual marginal. Proposal screening alone supplies no membership."),
    (2221, "F", "Retain each probe on its stated observables and limits. The full field-domain and common-rate obligations remain for a scalar or stress-word route."),
    (2242, "G", "A port needs the same dynamics, normalization and family. Geometry and algebraic identities do not extend a physical scale interval without a bound."),
    (2259, "H", "Use each signed estimate with its boundary, phase and measure hypotheses. Entry at the selected Wilson parameter still requires verification."),
    (2279, "I", "Preserve the source's sector, state and signed variance. A check of the conditional implication supplies no entrance or phase identification."),
    (2297, "J", "Separate the qualified phase-selection result from an unconditional neutral gap. A twist or a replica identity need not bound all neutral weight."),
    (2308, "K", "The weak anchor, thresholds and growth results apply on the source's own calibrated family. Preserve any explicit check and its restrictions."),
    (2317, "L", "Keep the proven period or running estimate on its stated interval. A single endpoint does not give passage across the band."),
    (2321, "M", "Keep the slab, spatial-trace and selected-vacuum conclusions local to their hypotheses. Check multiplicity and order of limits before using them."),
    (2324, "N", "Distinguish estimates on a tested stress or pinned subspace from a lower spectral bound on the complement."),
    (2329, "O", "Retain the recorded source/cut counterexample in its stated class. Require a slab or Wilson input that escapes that specific comparison."),
    (2335, "P", "Preserve the seed quantifiers. The high-energy estimate, local boundary hypothesis or cluster check leaves the named infrared obligation."),
    (2337, "Q", "An electric-sector identity does not determine the neutral low-energy trace. Apply the owner's screening rules as recorded."),
    (2339, "R", "Identity-field or off-family estimates cannot supply the same-family entrance without a bound on the remaining term."),
    (2340, "S", "The pause and triggers are owner decisions. They supply no scientific estimate."),
    (2343, "T/U", "Separate the kernel-first procedure from a gauge-theory mechanism. Use only the verified theorem domains."),
    (2352, "U", "The kernel seed has a scalar consumer. Account for the independent W and B obligations and the failed literal comparator in 2352."),
]
ROW = re.compile(r"^\|\s*(\d+)\s*\|\s*([^|]+)\|")
with (OUTPUT / "committee_dispositions.tsv").open("w", newline="") as dest:
    out = csv.writer(dest, delimiter="\t", lineterminator="\n")
    out.writerow(["row", "FINISH line", "phase grouping", "probe", "recorded result or ending",
                  "kill labels mentioned in this row (context in source)", "2355 scope judgment"])
    with (LANE / "FINISH.md").open() as src:
        for line_number, line in enumerate(src, 1):
            match = ROW.match(line)
            if not match or not 2189 <= int(match[1]) <= 2352:
                continue
            row = int(match[1])
            _, phase, reading = next(item for item in PHASES if row <= item[0])
            found = re.search(r"\bRESULT\b", line)
            outcome = line[found.start():] if found else line[-700:]
            labels = sorted(set(re.findall(r"\bK[1-4]\b", line)))
            out.writerow([row, line_number, phase, match[2].strip(" \x60"), outcome.strip(" |\n"),
                          ", ".join(labels), reading])

