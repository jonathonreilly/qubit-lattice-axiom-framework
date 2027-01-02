#!/bin/zsh
set -eu
out=${0:A:h:h}
p=$HOME/ym4d-lead/papers/openai-math-2026-12-14/repo
rev=d8a83e95f2784780115951f4e26343f0de305676
cd "$out/dl"
for file in lean/ComparatorChallenges/Beal.json lean/ComparatorChallenges/Beal.lean lean/formalization.yaml lean/lean-toolchain; do
  fname=${file:t}
  sub="pinned-$fname"
  mkdir "$sub"
  blob=$(GIT_NO_LAZY_FETCH=1 git -C "$p" rev-parse "$rev:$file")
  if curl --silent --show-error --fail --proto '=https' --max-time 60 -o "$sub/$fname" "https://raw.githubusercontent.com/openai/math/$rev/$file"; then
    have=$(git hash-object "$sub/$fname")
    test "$have" = "$blob"
    printf '%s %s\n' "$blob" "$file"
  else
    printf 'raw unavailable %s\n' "$file"
  fi
done
