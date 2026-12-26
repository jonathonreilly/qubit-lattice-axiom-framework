import re

BASE = "~/ym4d-lead/carbon-port2/_out/dl"

def find_defs(path, patterns, after=30):
    print(f"\n==================== {path} ====================")
    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    for pat in patterns:
        print(f"\n--- {pat} ---")
        rx = re.compile(pat)
        for i, line in enumerate(lines):
            if rx.search(line):
                print(f"[Line {i+1}]")
                print("".join(lines[max(0, i-2):min(len(lines), i+after)]))
                break

if __name__ == "__main__":
    find_defs(f"{BASE}/s2-zenodo-24196600/s2_v520.txt", [
        r"^Proposition 7\.34",
        r"^Theorem F\.",
        r"^Proposition 7\.57",
        r"^Theorem 7\.59",
        r"^Corollary 7\.60",
        r"^Proposition 7\.63",
        r"^Theorem 7\.65",
        r"^Lemma 7\.68",
        r"^Theorem 7\.69",
        r"^Proposition 7\.70",
        r"0\.3609",
    ], after=25)
    find_defs(f"{BASE}/s2-zenodo-24147967/s2_v500.txt", [
        r"16F",
        r"Theorem 7\.[0-9]+\(the gap closes|eps\(c\) = 12",
        r"centre-twist|flux sectors",
    ], after=12)
    find_defs(f"{BASE}/s2-zenodo-24117822/s2_v4471.txt", [
        r"0\.3609",
        r"16F|delta\(n\)",
    ], after=12)
    find_defs(f"{BASE}/s5-valency/work.txt", [
        r"Proposition 10\.5\b",
        r"Proposition 10\.11\b",
        r"Proposition 10\.16\b",
        r"Proposition 10\.20\b",
        r"Proposition 10\.22\b",
        r"Proposition 10\.30\b",
    ], after=25)
