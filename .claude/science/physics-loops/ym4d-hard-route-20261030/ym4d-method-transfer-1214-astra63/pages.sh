set -eu
for f in "$p"/overview.pdf "$p"/preprints/*/paper.pdf; do
 k=$(basename "$(dirname "$f")" | cut -c1)
 [[ "$k" == r ]] && k=O
 n=$(pdfinfo "$f" | awk '/^Pages:/ {print $2}')
 mkdir -p "pdf-$k"
 for ((i=1;i<=n;i++)); do
  pdftotext -f "$i" -l "$i" -nopgbrk -layout "$f" "pdf-$k/$(printf '%03d' "$i").txt"
 done
 echo "$k $n"
done
