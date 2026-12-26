# Checks that each phrase quoted in ../refute-f.md stands at the cited line of its source (read-only).
import os
B = "(SSD)/Mac Storage/Work/Codex/ym4d/review-a/record/"
P = {"S": "ym4d-link-cov-astra63/solution.md", "D": "ym4d-fresh-attack-astra63/build.md",
     "R": "ym4d-cube-test-astra63/solution.md", "T": "ym4d-method-transfer-astra63/transfer.md",
     "FINISH": "FINISH.md", "FREE": "library/opus56-free-b.md", "BZ": "library/check-november-pressure-carbon.md",
     "SK": "library/gap-crux-skeleton-max.md", "N3": "library/gap-next3-max.md", "PU": "library/gap-purity-strategy-mine-fable.md"}
Q = [("S", 4115, 4115, "one ordinary thermal representative as in D §575, with its common field limits"),
     ("S", 4120, 4128, "the full spectral gap conclusion of D Theorem 953"), ("S", 4113, 4128, "tag{258'}"),
     ("S", 4458, 4458, "a genuine restriction"), ("S", 4781, 4797, "tag{301'}"),
     ("D", 7, 7, "has not been replayed"), ("D", 30942, 30942, "uniqueness among continuum limits"),
     ("D", 31538, 31538, "no first-gap or stress-spectrum hypothesis"), ("D", 31741, 31749, "No claim of cyclicity"),
     ("D", 33642, 33642, "The vacuum need not be simple"), ("D", 33781, 33781, "I do not have (2165), or even the first"),
     ("D", 55159, 55159, "by this proof"), ("D", 30253, 30292, "An empty slot contributes exactly one"),
     ("D", 33743, 33747, "tag{2163}"), ("D", 33757, 33762, "tag{2165}"), ("D", 33605, 33609, "tag{2153}"),
     ("D", 26662, 26700, "tag{1689}"), ("D", 26690, 26700, "tag{1691}"),
     ("T", 30430, 30437, "tag{1757}"), ("T", 30483, 30483, "at one sufficiently large length"),
     ("T", 42862, 42927, "tag{2406}"), ("T", 42862, 42927, "tag{2410}"), ("T", 30043, 30053, "tag{1730}"),
     ("T", 30250, 30261, "tag{1744}"), ("T", 31509, 31520, "tag{1822}"), ("T", 30432, 30432, "unreviewed"),
     ("T", 42864, 42864, "conditional and unreviewed"), ("T", 30485, 30485, "T\\log T"),
     ("FINISH", 2581, 2581, "STOPPED 2026-12-16"), ("FINISH", 2581, 2581, "not DONE"),
     ("FREE", 484, 485, "I found no"), ("FREE", 530, 530, "does not exclude light states that occur only in larger boxes"),
     ("BZ", 359, 359, "20.1"), ("SK", 82, 82, "at one temperature"), ("N3", 327, 327, "thermal pressure"),
     ("PU", 28, 28, "at one temperature")]
cache = {}
bad = 0
for k, a, b, s in Q:
    if k not in cache:
        with open(os.path.join(B, P[k]), encoding="utf-8") as f: cache[k] = f.read().split("\n")
    ok = s in "\n".join(cache[k][a-1:b])
    bad += not ok
    print("ok " if ok else "BAD", k, a, b, s)
print("bad:", bad, "of", len(Q))
