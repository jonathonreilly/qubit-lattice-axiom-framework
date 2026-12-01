"""Verify the source bytes and print FINISH records for row 2059. Bookkeeping only."""

import argparse
import hashlib
from pathlib import Path
import re
import subprocess


PIN = "2da7e433d16cec824aebf643d5a4ac4a106ddbfc"
SKELETON = "library/gap-crux-skeleton-combined.md"
# The three comparison digests are recorded in library/gap-sdcyl-ca-astra.md.
ACCOUNT = {
    "YM4_sketch_500.tex": "d7f77d4da3eb23038250c52468a341281d9ba86b4af21d3371d208a2537d4b6f",
    "theorem_0_complete_account_raw_I.tex":
        "4cb5cb5e0af8dbddbee207926621300350e018c6cf1d6567a753167ce10e6e93",
    "theorem_0_complete_account_raw_II.tex":
        "6a1f74b05f74ba44a2186c11fb08e139178d86b15c1494a95c434212944b2b8f",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("account_dir", type=Path, help="directory of the supplied TeX sources")
    parser.add_argument("--row", type=int, action="append", help="print the full pinned row (repeatable)")
    args = parser.parse_args()
    lane = Path(__file__).resolve().parent.parent
    prefix = subprocess.check_output(
        ["git", "rev-parse", "--show-prefix"], cwd=lane, text=True
    ).strip()

    def pinned(path):
        return subprocess.check_output(["git", "show", f"{PIN}:{prefix}{path}"], cwd=lane)

    if (lane / SKELETON).read_bytes() != pinned(SKELETON):
        raise SystemExit(f"Source differs from pin: {SKELETON}")
    print(f"Skeleton matches {PIN[:9]}")
    for name, expected in ACCOUNT.items():
        digest = hashlib.sha256()
        with (args.account_dir / name).open("rb") as source:
            for chunk in iter(lambda: source.read(1 << 16), b""):
                digest.update(chunk)
        if digest.hexdigest() != expected:
            raise SystemExit(f"Source digest differs: {name}")
        print(f"SHA-256 matches for {name}")

    rows = set(args.row or [692, 1028, 1455, 1672, 1675, 1681, 1691, 1932, 2048, 2053, 2059])
    for number, line in enumerate(pinned("FINISH.md").decode().splitlines(), start=1):
        match = re.match(r"^\| (\d+) \| \x60([^\x60]+)\x60 \|", line)
        if match and int(match[1]) in rows:
            print(f"FINISH.md:{number} {line}" if args.row else f"FINISH.md:{number} row {match[1]} {match[2]}")
            rows.remove(int(match[1]))
    if rows:
        raise SystemExit(f"Rows absent at the pin: {sorted(rows)}")


if __name__ == "__main__":
    main()
