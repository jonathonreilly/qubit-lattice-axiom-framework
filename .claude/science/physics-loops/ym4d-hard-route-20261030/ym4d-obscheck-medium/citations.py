"""Locate references on the decision surfaces of FINISH row 2026.

Run from any directory. Default output is a line-number concordance, per ID.
With --text, show matching sentences. With --notes, include the research library.
With --direct, match source/check row numbers and file slugs only.
Row numbers, row slugs and aliases are locators. A date can contain a row number.
A hit can be the author row, a reading request, a correction, or another use of a name.
"""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
CASES = {
    "G2": ("1915 1917", r"(?-i:\bTWIN\b)|narrow[- ]well|Lemma PEEL|Corollary LF"),
    "G4": ("1944 1946", r"Theorem SPIN|\bSPIN\b.{0,30}(staple|third twin)|466/441|staple.{0,12}twin"),
    "G5": ("1948 1952", r"fourth twin|TWIN.variant|commutator.{0,24}(transport|test|separat)|purity.{0,8}< 2/3"),
    "G8": ("1672 1675", r"no finite comput|only.{0,18}carry in K|finite.{0,25}cutoff checks|without a carry in K|cannot be computed|ruled out by cost"),
    "S1": ("1072 1074 1075 1908 1914", r"CA[- ]FAIL|4\s*G_?3\b|pinned thin slab|thin[- ]slab|local methods cap|0\.94[-– ]1\.01|1\.0109"),
    "S10": ("1784 1790 1797 1802 1805 1809 1814", r"\bS1\b.{0,40}(drop|retire|stop)|drop.{0,20}\bS1\b|class.zero (period |signed )?contrast"),
    "W1": ("1842 1847", r"2\^28\b|2\^2881|2\^3457|2\^8089|density locality|shorter range|actual.separation pair"),
    "W2": ("1418 1468 1469 1470", r"step certificates|closed by count|ruled out by cost|2\^2803.{0,20}steps|two.sided drift|step.by.step.{0,20}certificat"),
    "W3": ("1766 1769 1793 1795 1796 1798 1799 1803", r"\bFL[- ]?[23](?:[bc])?\b|straight.path.{0,22}(return|exclud)|whole.face.{0,35}(nonlinear|exclud)|\bQC3\b"),
    "W6": ("1901 1913 1922 1926", r"CURV[- ]L|326[ ,]?700|every weak design"),
    "W7": ("1895 1918 1919", r"regular set.{0,20}rare|no weak.{0,35}(order|1 to 10)|weak.reach limit|LOCAL-REG-RARE"),
    "W10": ("1953 1958 1959 1960 1962 1963 1965 1966 1969 1972", r"W-par-LF|AREA-TG|P-AR|return.{0,36}must be global|last local.certificate|fixed.range head"),
    "K5": ("1638 1639 1640 1641 1648 1649", r"\(E1\).{0,30}(stop|spectator)|magnetic.deficit|\(T-down\).{0,20}(reduc|stop)|VIR-down"),
    "K6": ("1674 1680", r"\(N[1-7]\).{0,20}(blind|box|loss|symmetr)|N1.{0,5}N7|factor.blind|bulk.lossy|shrinking.box|symmetry.only"),
    "K8": ("1712 1735", r"\bRK1\b|rank bound.{0,30}(equiv|separate)|ladder RANK"),
    "L2": ("1984 1991", r"ROT-ND|NCYC|quenched mass|reads the linear edge|\bLIN\b.{0,20}(edge|criterion|ceiling)"),
    "L4": ("1990", r"finite[- ](data|quer(y|ies))|finite list of.{0,30}conditional|only.{0,45}transition regularity"),
    "L8": ("1995 2004 2007", r"Theorem OBS|Proposition F2|\bOBS\b.{0,28}(two.well|averag)|all.functions gradient|charged.link (floor|test)|frame artefacts?"),
}

# Some decisions drop the name or row number of the condition they use.
# Add the reviewed locations on the card, ledger and ladders to the name search.
NAMED_SURFACES = {
    "card": "library/gap-purity-crux-card.md",
    "ledger": "library/gap-band-ledger-opus.md",
    "SU2": "library/ladders/SU2.md", "FLOOR": "library/ladders/FLOOR.md",
    "RANK": "library/ladders/RANK.md", "README": "library/ladders/README.md",
}
LOCATIONS = {
    "G2": {"README": [27], "ledger": [237, 241, 259]},
    "G4": {"ledger": [237]}, "G5": {"ledger": [241]},
    "G8": {"card": [28, 36, 39, 44, 57]},
    "S1": {"ledger": [83], "SU2": [71, 73, 75, 77]},
    "S10": {"SU2": [7, 19, 24]},
    "W1": {"SU2": [33, 35, 37], "ledger": [111, 112, 207]},
    "W2": {"FLOOR": [3], "ledger": [17, 112, 136, 190]},
    "W3": {"FLOOR": [8, 9, 10, 11, 12], "ledger": [121, 122, 123, 124, 125, 138, 191],
           "SU2": [9]},
    "W6": {"ledger": [229], "SU2": [75]}, "W7": {"SU2": [11, 75, 77]},
    "W10": {"ledger": [243, 245, 247, 249, 253, 255, 257, 258]},
    "K6": {"card": [38, 39, 44, 46, 47, 48, 49, 51, 53, 55]},
    "K8": {"card": [55], "RANK": [3, 7, 8, 9, 11]},
}


def get_rows():
    rows = {}
    for line in (ROOT / "FINISH.md").read_text().splitlines():
        match = re.match(r"\| (\d+) \| `([^`]+)`", line)
        if match:
            rows[match[1]] = match[2]
    return rows

def surfaces(notes):
    base = ROOT / "library"
    files = [ROOT / "FINISH.md", base / "gap-purity-crux-card.md",
             base / "gap-band-ledger-opus.md", *sorted((base / "ladders").glob("*.md")),
             *sorted(p for p in (ROOT / "briefs").rglob("*") if p.is_file())]
    if notes:
        files += sorted(base.glob("gap-*.md"))
    return [p for p in dict.fromkeys(files) if p.name != "gap-obscheck-medium-astra62.md"]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="*")
    parser.add_argument("--text", action="store_true")
    parser.add_argument("--notes", action="store_true")
    parser.add_argument("--direct", action="store_true")
    args = parser.parse_args()
    rows = get_rows()
    compiled = {}
    for key in args.ids or CASES:
        numbers, aliases = CASES[key]
        numbers = numbers.split()
        slugs = "|".join(re.escape(rows[n]) for n in numbers)
        compiled[key] = re.compile(r"(?<![\w.])(?:" + "|".join(numbers) +
                                   r")(?!\w|\.\d)|" + slugs + ("" if args.direct else "|" + aliases), re.I)
    for p in surfaces(args.notes):
        rel = p.relative_to(ROOT)
        lines = p.read_text(errors="replace").splitlines()
        for key, pattern in compiled.items():
            named = set()
            if not args.direct:
                for section, locations in LOCATIONS.get(key, {}).items():
                    if str(rel) == NAMED_SURFACES[section]:
                        named.update(locations)
            hits = [(i, s) for i, s in enumerate(lines, 1) if s.strip() and (i in named or pattern.search(s))]
            if not hits:
                continue
            if args.text:
                for i, s in hits:
                    if i in named and not pattern.search(s):
                        print(f"{key} {rel}:{i} {s.strip()}")
                        continue
                    for clause in re.split(r"(?<=[.!?])\s+", s):
                        if pattern.search(clause):
                            print(f"{key} {rel}:{i} {clause.strip()}")
            else:
                print(f"{key} {rel} " + ",".join(str(i) for i, _ in hits))

if __name__ == "__main__":
    main()
