"""Third edit: items added before opening review.md."""
import io
P = "(SSD)/Mac Storage/Work/Codex/ym4d/review-b/work/pass2/R17.md"
s = io.open(P, encoding="utf-8").read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


rep(
    "and no row did). (iii) not found later.",
    "and no row did). Mine on (ii): rows 2299 and 2306 now give a finite trace bound that is uniform in the cutoff at each fixed physical size "
    "(through NE:189–193 also for other shapes), so (ii) is no longer an ultraviolet gap; but that bound grows like the fourth power of the size, faster than the "
    "gain in (i), so (i) stays the whole difficulty. (iii) not found later.",
)
rep(
    "**U(1) test.** (F) fails for weak U(1) at every b₀ (section 3, 3.e).\n",
    "**Why the line (F) ended.** CS:1016–1020 parked it until this guide. After the guide no row took (F) up again, and no decision to close it is on file "
    "(searched `row 2055`, `2055`, `(F)` in the log after row 2056). The stop is by neglect, not by a refutation. It is harmless, because (F) contains the neutral "
    "half of the seed.\n\n"
    "**U(1) test.** (F) fails for weak U(1) at every b₀ (section 3, 3.e).\n",
)
s = s.rstrip("\n") + """
- **N9. Sign of the change of Φ along the trajectory on a fixed lattice** (M3-C1, CS:777–784; the identity is CB:291–292). Weaker than the seed, on the trajectory and at the physical length, no guide run after row 2048. Fails: it gives only that the bound on Φ₂ does not grow with the size, and U(1) passes the non-strict form (gap-direction-check-astra.md:19), so it cannot see a gap. The same sign on a fixed lattice is false for the ordered Ising model (gap-mini-neutral2-fable.md:188).
"""
io.open(P, "w", encoding="utf-8").write(s)
print("ok", len(s))
