#!/bin/zsh
set -eu
out=${0:A:h:h}
base=$HOME/ym4d-lead
p=$base/papers/openai-math-2026-12-14/repo
d=$base/papers/openai-math-2026-12-12/repo
l=$base/clone/.claude/science/physics-loops/ym4d-hard-route-20261030
cd "$out/scratch"
{
for dir in "$p" "$d" "$base/clone"; do printf '%s ' "${dir#$base/}";git -C "$dir" rev-parse HEAD;done
} > versions.txt
(
cd "$p"
for f in README.md history.md CONTENTS.md overview.pdf lean/docs/385.md lean/ComparatorChallenges/* preprints/*/{README.md,paper.pdf,build/main.tex} preprints/Beal*/verification/README.md preprints/The*/verification/computations/README.md;do
 if [[ -f $f ]]; then
 g=$(git rev-parse HEAD:$f)
 test "$g" = "$(git hash-object "$f")"
 printf '%s\t%s\n' "$g" "$f"
 fi
done
cd "$d"
for f in preprints/{Arithmetic-tensor-*,Adelic-comparison-*,The-abc-*,The-extended-Riemann-*,Vojtas-*}/build/main.tex; do
 g=$(git -C "$p" rev-parse HEAD:$f)
 test "$g" = "$(git hash-object "$f")"
 printf '%s\t%s\n' "$g" "$f"
done
) > source-objects.tsv
shasum -a 256 "$l"/{GOAL.md,FINISH.md,library/cmtev-contract-r8.md,library/cmtev-skeleton-r1.md} "$base/method-transfer-2456/_out/reading.md" "$base/grok-testcheck/dl/jw-official/yangmills.pdf" > other-hashes.txt
cd "$p/lean"
find OAI/NumberTheory/Beal -type f -name '*.lean' | LC_ALL=C sort > "$out/scratch/modules.txt"
while read -r file;do git hash-object "$file";done < "$out/scratch/modules.txt" > "$out/scratch/module-hashes.txt"
paste "$out/scratch/module-hashes.txt" "$out/scratch/modules.txt" > "$out/scratch/lean-hashes.tsv"
git ls-tree -r HEAD OAI/NumberTheory/Beal | awk '{print $3 "\t" $4}' | LC_ALL=C sort -k2 > "$out/scratch/tree.tsv"
cmp "$out/scratch/lean-hashes.tsv" "$out/scratch/tree.tsv"
wc -l "$out/scratch/lean-hashes.tsv"
