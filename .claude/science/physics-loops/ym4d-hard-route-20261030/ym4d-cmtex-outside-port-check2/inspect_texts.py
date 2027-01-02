import re

BASE = "~/ym4d-lead/carbon-port2/_out/dl"

def show_matches(path, patterns, ctx_before=3, ctx_after=25, max_hits=3):
    print(f"\n==================== {path} ====================")
    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    for pat in patterns:
        print(f"\n--- Pattern: {pat} ---")
        rx = re.compile(pat)
        hits = 0
        for idx, line in enumerate(lines):
            if rx.search(line):
                start = max(0, idx - ctx_before)
                end = min(len(lines), idx + ctx_after)
                print(f"[Line {idx+1}]")
                print("".join(lines[start:end]))
                hits += 1
                if hits >= max_hits:
                    break
        if hits == 0:
            print("NO HITS")

if __name__ == "__main__":
    show_matches(f"{BASE}/s1-4ym/p3.txt", [
        r"Theorem 11\.1",
        r"Theorem 11\.2",
        r"Theorem 11\.3",
        r"Theorem 12\.1",
        r"E_D|endpoint condition|pressure-matched",
        r"Corollary 19\.53",
    ], ctx_after=22, max_hits=2)

    show_matches(f"{BASE}/s2-zenodo-24196600/s2_v520.txt", [
        r"Proposition 7\.34",
        r"Theorem 7\.56",
        r"Theorem F",
        r"Proposition 7\.57",
        r"Theorem 7\.59",
        r"Corollary 7\.60",
        r"Proposition 7\.63",
        r"Theorem 7\.65",
        r"Lemma 7\.68",
        r"Theorem 7\.69",
        r"Proposition 7\.70",
        r"Theorem 9\.5|0\.3609",
    ], ctx_after=22, max_hits=1)
