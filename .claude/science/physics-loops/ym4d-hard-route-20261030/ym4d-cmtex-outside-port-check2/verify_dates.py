import json
import os
import re
import subprocess

ROOT = "~/ym4d-lead/carbon-port2"
DL = os.path.join(ROOT, "_out", "dl")
LANE_REL = ".claude/science/physics-loops/ym4d-hard-route-20261030"
LANE = os.path.join(ROOT, LANE_REL)


def run_git(repo, args):
    out = subprocess.check_output(["git", "-C", repo] + args, text=True)
    return out.strip()


print("=== 1. S1 CROSSREF (v1..v4) ===")
for v in ["v1", "v2", "v3", "v4"]:
    p = os.path.join(DL, "s1-crossref", f"{v}.json")
    with open(p) as f:
        d = json.load(f)["message"]
    posted = d.get("posted", {}).get("date-parts", [])
    created = d.get("created", {}).get("date-time", "")
    deposited = d.get("deposited", {}).get("date-time", "")
    abstr = re.sub(r"\s+", " ", d.get("abstract", ""))
    has_63_32 = "63/32" in abstr or "one box" in abstr.lower()
    print(f"S1 {v}: posted={posted} created={created} deposited={deposited} has_one_box_63_32={has_63_32}")
    if v in ("v3", "v4"):
        print(f"  abstract({v}): {abstr[:400]}...")

print("\n=== 2. S1 4Y-M GIT DATES ===")
s1_repo = os.path.join(DL, "s1-4ym", "repo")
print("First commit:", run_git(s1_repo, ["log", "--reverse", "--format=%H | author=%ai | committer=%ci | %s", "-n", "1"]))
print("HEAD commit:", run_git(s1_repo, ["log", "-n", "1", "--format=%H | author=%ai | committer=%ci | %s"]))
print("PDF history:")
print(run_git(s1_repo, ["log", "--stat", "--format=%H | author=%ai | committer=%ci | %s", "--", "Proof-of-Yang-Mills-Mass-Gap-Quasi-Lee-Yang.pdf", "papers/"]))

s1_files = [
    "YangMills/StrongCoupling/StarThreshold.lean",
    "YangMills/CentreTwists.lean",
    "YangMills/TwoSources.lean",
    "YangMills/TwistForms.lean",
    "YangMills/TwistComplete.lean",
    "YangMills/StarTower.lean",
    "YangMills/FixedBox.lean",
    "YangMills/FixedExponent.lean",
    "YangMills/TwistedBox.lean",
    "YangMills/OneBox.lean",
    "YangMills/OrbitBound.lean",
    "YangMills/RefinementBound.lean",
    "YangMills/ClosureConjecture.lean",
    "YangMills/BaseBox.lean",
    "YangMills/CombinedFlow.lean",
    "YangMills/LargerDisc.lean",
    "YangMills/CubeContinuations.lean",
]
for fp in s1_files:
    try:
        added = run_git(s1_repo, ["log", "--diff-filter=A", "--format=%h | %ai | %ci | %s", "--", fp])
        if not added:
            # try find matching file
            matches = run_git(s1_repo, ["ls-files", f"*{os.path.basename(fp)}"]).splitlines()
            for m in matches:
                added = run_git(s1_repo, ["log", "--diff-filter=A", "--format=%h | %ai | %ci | %s", "--", m])
                print(f"  {m}: ADDED {added}")
        else:
            print(f"  {fp}: ADDED {added}")
    except Exception as e:
        print(f"  {fp}: ERR {e}")

print("\n=== 3. S2 ZENODO HISTORY ===")
hits_all = []
total_hits = None
for pg in [1, 2, 3, 4]:
    p = os.path.join(DL, "s2-zenodo-history", f"page{pg}.json")
    with open(p) as f:
        d = json.load(f)
    if total_hits is None:
        total_hits = d.get("hits", {}).get("total")
    for h in d.get("hits", {}).get("hits", []):
        ver = h.get("metadata", {}).get("version", "")
        pub = h.get("metadata", {}).get("publication_date", "")
        hits_all.append((h.get("id"), ver, h.get("created"), pub, h.get("title", "")[:60]))
print(f"Total versions in Zenodo concept 23444338: {total_hits}, fetched: {len(hits_all)}")
for rec in hits_all:
    if any(k in str(rec[1]) for k in ["1.0", "4.30", "4.37", "4.47", "5.0", "5.1", "5.2", "5.3"]) or rec == hits_all[0] or rec == hits_all[-1]:
        print(" ", rec)

print("\n=== 4. S3 GITHUB RELEASES & TAGS ===")
s3_repo = os.path.join(DL, "s3-entroptics", "repo")
with open(os.path.join(DL, "s3-releases", "releases.json")) as f:
    rels = json.load(f)
for r in rels:
    print(f"  tag={r['tag_name']} created_at={r['created_at']} published_at={r['published_at']} target={r['target_commitish']}")
print("S3 tags in git:")
print(run_git(s3_repo, ["for-each-ref", "--sort=creatordate", "--format=%(refname:short) | %(objectname:short) | %(creatordate:iso8601)", "refs/tags"]))
print("Diff v0.3.0..HEAD on 05-bootstrap.md:", len(run_git(s3_repo, ["diff", "v0.3.0", "HEAD", "--", "research/paper/v3/05-bootstrap.md"])), "chars")
print("Diff v0.4.0..HEAD on OpenAIConfig.lean & OpenAIBridgeGroups.lean:",
      len(run_git(s3_repo, ["diff", "v0.4.0", "HEAD", "--", "formal/lean/Entroptics/OpenAIConfig.lean", "formal/lean/Entroptics/OpenAIBridgeGroups.lean"])), "chars")
print("First appearance of '16\\\\log Z' or 'D_\\\\beta' in S3 git:")
print(run_git(s3_repo, ["log", "-S", "16\\log Z", "--reverse", "--format=%h | %ai | %ci | %s", "-n", "3"]))

print("\n=== 5. S4 GIT & ZENODO ===")
s4_repo = os.path.join(DL, "s4-note", "repo")
print(run_git(s4_repo, ["log", "--format=%H | author=%ai | committer=%ci | %s"]))
with open(os.path.join(DL, "s4-zenodo", "record-24450219.json")) as f:
    z4 = json.load(f)
print("S4 Zenodo 24450219: created=", z4.get("created"), "updated=", z4.get("updated"),
      "pub_date=", z4.get("metadata", {}).get("publication_date"), "version=", z4.get("metadata", {}).get("version"))

print("\n=== 6. S5 VALENCY HTML DATES ===")
with open(os.path.join(DL, "s5-valency", "work.html"), errors="ignore") as f:
    html5 = f.read(300000)
for pat in [r"Published[^<]{0,80}", r"updated[^<]{0,80}", r"2026-11-\d\d[^\"'<]{0,30}"]:
    ms = sorted(set(re.findall(pat, html5)))
    print(f"  pattern {pat}: {ms[:8]}")

print("\n=== 7. TEAM DATES (FINISH.md <= 2443 & git log --diff-filter=A) ===")
target_rows = {
    667, 697, 699, 705, 707, 731, 732, 836, 1161, 1218, 1295, 1311,
    1592, 1687, 1948, 1953, 2080, 2206, 2214, 2245, 2260, 2281, 2297,
    2313, 2325, 2336, 2337, 2339, 2344, 2348, 2417, 2418, 2421, 2424,
    2431, 2432, 2433, 2434, 2437, 2441, 2442, 2443
}
with open(os.path.join(LANE, "FINISH.md")) as f:
    for line in f:
        m = re.match(r"^\|\s*(\d+)\s*\|", line)
        if m:
            rnum = int(m.group(1))
            if rnum > 2443:
                continue
            if rnum in target_rows:
                cols = [c.strip() for c in line.strip().split("|")[1:-1]]
                # find timestamps and library file refs in row
                ts = re.findall(r"2026-\d\d-\d\d(?:[T ]\d\d:\d\d(?::\d\d)?Z?)?", line)
                libs = re.findall(r"(?:library/[A-Za-z0-9_./-]+\.md|[A-Za-z0-9_./-]+\.lean)", line)
                print(f"  row {rnum}: title={cols[1][:55] if len(cols)>1 else ''} | ts={ts} | files={libs[:4]}")

team_files = [
    f"{LANE_REL}/library/gap-crux-restate.md",
    f"{LANE_REL}/library/gap-flux-exercise.md",
    f"{LANE_REL}/library/gap-blockcrit-opus.md",
    f"{LANE_REL}/library/prior/gap-purity-prior-reductions-luna.md",
    f"{LANE_REL}/library/gap-seed-shape.md",
    f"{LANE_REL}/library/cmte-pressure-opus.md",
    f"{LANE_REL}/library/cmteh-thermalport-astra62.md",
    f"{LANE_REL}/library/cmtei-checkthermalport-opus.md",
    f"{LANE_REL}/library/cmtej-neutralprop.md",
    f"{LANE_REL}/library/cmtej-checkneutralprop-astra62.md",
    f"{LANE_REL}/library/cmteo-check-sources.md",
    f"{LANE_REL}/library/cmteq-low-energy-complement.md",
    f"{LANE_REL}/library/cmter-crux-grok-4.7.md",
    f"{LANE_REL}/library/cmtev-crux-gpt-6.2-astra.md",
    f"{LANE_REL}/library/cmtev-crux-grok-4.7.md",
    f"{LANE_REL}/library/cmtev-skeleton-r1.md",
    f"{LANE_REL}/library/cmtew-crux-fable-5-2.md",
    f"{LANE_REL}/library/cmtew-crux-carbon.md",
    f"{LANE_REL}/library/cmtew-crux-carbon-check.md",
    f"{LANE_REL}/library/cmtew-crux-fable-5-2-check.md",
    f"{LANE_REL}/library/cmtew-crux-gpt-6.3-astra.md",
    f"{LANE_REL}/ym4d-cmteu-kernel-seed/GapChain/SeedStatement.lean",
    f"{LANE_REL}/ym4d-cmtew-crux-fable/GapChain/OneFoldSA.lean",
]
print("\nTeam git --diff-filter=A (UTC):")
env_utc = dict(os.environ, TZ="UTC")
for tf in team_files:
    out = subprocess.check_output(
        ["git", "-C", ROOT, "log", "--diff-filter=A", "--date=iso-strict-local", "--format=%h | author=%ad | committer=%cd | %s", "--", tf],
        text=True,
        env=env_utc,
    ).strip()
    print(f"  {os.path.basename(tf)}: {out}")
