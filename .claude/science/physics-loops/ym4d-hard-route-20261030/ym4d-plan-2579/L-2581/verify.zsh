#!/bin/zsh
# Run from the staged workspace root. No build or release verification.
set -eu
set -o pipefail
d=ym4d-L-2581
answer=plan-2579-L.md
lane=.claude/science/physics-loops/ym4d-hard-route-20261030
n=_releases/OpenAI-YM-20261104/lean/YangMills
shasum -a 256 "$lane"/library/next-plan-2579-astra63{,-check}.md "$lane"/library/{next-plan-2569,plan-2569-E,plan-2569-P}-astra63.md "$n"/{CorrelationHierarchy,CutoffTrajectory,Existence,FiniteVolume,FreeFields,LatticeFields,OPECoefficientLaws,PerturbativeMatching,Phases,ScalingLimits,StressTensor,VacuumReconstruction,Wightman,WilsonLattice}.lean "$n"/WilsonProof/{Construction,PublishedLattice}.lean "$n"/PhysicalOPE/{Tree,FusionTree,SingleCluster}.lean "$n"/PerturbativeMatching/Measurement.lean _releases/OpenAI-YM-20261104/lean/FormalConversion.lean > "$d/sources.sha256"
awk 'NR==1 && $1!="e312f0089c26383624ae654e75ec698583843ca8a8d87fe1d79eca66a3d01182"{exit 1} NR==2 && $1!="4746229fbc4b742da17e32c3c8c77882e90fd19fdfd5e57288a662e590227551"{exit 1}END{print NR,"source digests"}' "$d/sources.sha256"
cmp "$d/Lower.lean" "$d/L02.source"
[[ $(cat "$d/L01.exit") == 1 && $(cat "$d/L02.exit") == 0 ]]
[[ ! -s "$d/L01-inventory.log" && ! -s "$d/L02-inventory.log" ]]
if grep -Eq 'sorry|admit|unsafe|native_decide|^axiom ' "$d/Lower.lean" "$d/L02.log"; then exit 1; fi
awk '/^theorem /{if (pending)exit 1; name=$2; k++; pending=1}
   /^#print axioms /{if(!pending||name!=$3)exit 1; pending=0; print "WilsonLower."name}
   END{if (pending || k!=20) exit 1}' "$d/Lower.lean" | cmp - <(cut -d"'" -f2 "$d/L02.log")
for j in 1 2; do
  awk -v n=$j '/^~~~text$/{i++; u=1; next} /^~~~$/{u=0} u && i==n{print}' "$answer" | cmp - "$d/L0$j.log"
done
awk '/^RESULT:/{r++;last=NR} /^CHECKPOINT:/{exit 1} /^~~~/{f++} END{if (r!=1||last!=NR||f!=4)exit 1;print NR,"lines, final RESULT, both transcripts match"}' "$answer"
perl -ne '$a+=()=/\\\[/g; $b+=()=/\\\]/g; $c+=()=/\\\(/g; $d+=()=/\\\)/g; END {die "math delimiters\n" if $a!=$b || $c!=$d; print "$a displays, $c inline formulas\n"}' "$answer"
shasum -a 256 "$answer" "$d"/{run.zsh,verify.zsh,sources.sha256,Lower.lean,preflight.log} "$d"/L0{1,2}.{source,log,exit} > "$d/receipt.sha256"
printf 'L02 source and 20 axiom reports match\n'
