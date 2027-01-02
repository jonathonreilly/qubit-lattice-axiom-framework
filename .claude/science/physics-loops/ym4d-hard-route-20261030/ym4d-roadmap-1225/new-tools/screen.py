"""Inventory and triage. No mathematical inference from keywords."""
import csv, re, hashlib, pathlib, collections
P = pathlib.Path
sha=lambda b:hashlib.sha256(b).hexdigest()
rows=list(csv.DictReader(P("drafts/new-tools.tsv").open(), delimiter="\t"))
base=P("_tools/tools")
index=(base.parent/"INDEX.md").read_text()
old={p.name for p in base.glob("*.md")}-{r["file"] for r in rows}
assert len(set(r["file"] for r in rows))==len(rows)
# Search for mechanisms, not subject labels. Use the statements and limits
# independently of suggestions already in the library.
axes={
 "scale":r'approximate|rigidi|perturb|upgrade|scale|bootstrap|renorm|coars|extrapolat|decimat|iteration|recursive|recursion|amplif|doubl|accurac|stability|residual',
 "uniform":r'uniform|arbitrary|all (?:sizes?|times?|parameters?|couplings?)|volume.independent|dimension.free|nonperturb|Gibbs|stationary|monoton|convex|mixing|correlation|coupling|Poincar|positive kernel|density bound|susceptib',
 "symmetry":r'non.?commut|commutator|symmetr|character|conjug|rotation|gauge|holonom|twist|spin|quaternion|SU\(2\)|Haar|representation|Lie (?:algebra|group)|charged|invarian|\baxis\b|reflec',
 "reduce":r'comput|compress|truncate|truncation|discreti|finite (?:set|test|dimens|witness|verif|rank|check)|spectral|rank|entropy|certificate|coars|cutoff|approximation|matrix product|resolvent|observ|recover|label|predict|projection',
 "compare":r'compar|model|interpol|perturb|dominat|gaug|transport|replacement|surrogate|coupl|telescop|sandwich|gaussian|rearrang|embedd|duality|equival|stochastic|correspond|preserv|transplant|majori'
}
axes={k:re.compile(v,re.I) for k,v in axes.items()}
focus=re.compile(r'plaquett|holonom|gauge theor|lattice gauge|Wilson (?:measure|loop|action|weight|law)|mass gap|SU\(2\)|noncommuting symmetr|stiffness|Yang.{1,5}Mills|purity|transfer (?:operator|matrix|trace|kernel|spectrum)|opposite slic|doubled (?:trace|period)|fourth trace|Hilbert.Schmidt|Hellinger|two.slic|slab (?:kernel|operator)|periodic trace|positive transfer|gauge.invariant|half.shift|helicity|boundary predict|excited trace|trace defect',re.I)
bucket=[
 ("bare", r'plaquett|holonom|Wilson |lattice gauge|staple|spin cutoff|quaternion|SU\(2\)|Haar|Lie group|compact group'),
 ("initial", r'purity|trace defect|transfer (?:matrix|operator|kernel|trace)|excited trace|pressure|periodic|exponential decay|spectral gap|mass gap|winding|slab|heat kernel|mixing time'),
 ("orientation", r'commutat|symmetr|conjuga|Haar|representations?|invariant|rotat|twist|reflection|character|symplectic|equivariant'),
 ("sufficiency", r'informati|predict|observ|label|entropy|Hellinger|conditional|posteri|fidelity|replica|recover|martingale|coarse|mutual|probability|variance'),
 ("comparison", r'model|Gibbs|dominat|compar|interpol|coupl|Gaussian|transport|perturb|replacement|sandwich|duality|Poincar|stochastic'),
 ("closure", r'multi.scale|bootstrap|iteration|iterat|scale|amplif|recursive|recursion|stability|rigidity|uniform|local.to.global|perturb|approximat|residual'),
 ("cost",r'compress|dimension|comput|certif|truncat|rank|algorithm|projection|counting|spectral|operator|matrix|matrices|eigen|finite|Fourier|flatt|complexity|graph|bound|estimate|polynomial time')
]
bucket=[(k,re.compile(v,re.I)) for k,v in bucket]
special={}
for verdict,names in [
  ("flow","line-holonomy-2026-12-26-b10 electric-trace-cutoff slice-spin-tail"),
  ("prediction","coarse-transfer-loss amplitude-prefix midpoint-wedge"),
  ("turn","turned-doubling half-shift half-shift-purity short-side-defect purity-powers"),
  ("group","commutator-tail loop-axis-variance plaquette-pinning commutator-law-2026-12-25-b17 shared-commutator-trace augmented-current"),
  ("alternate","two-axes-2026-12-25-b13 midpoint-flux noisy-boundary-patches trace-windows binary-trace-secants boundary-erasure-trace clip-gap plaquette-moments paired-seam-bounds surviving-zeros")
]:
 for f in names.split(): special[f+".md"]=verdict
out=[]; strongest=[]; sums=collections.Counter()
for r in rows:
 f=r["file"]
 b=(base/f).read_bytes()
 s=b.decode()
 assert "tools/"+f in index
 # The full TSV plus the library's core. Do not amplify boilerplate at the end.
 core=s.partition("## Tried on")[0].split("---",2)[-1]
 cue=" ".join([r["name"],r["does"],r["use when"]])
 primary=[k for k,v in axes.items() if v.search(cue)]
 secondary=[k for k,v in axes.items() if k not in primary and v.search(core)]
 why=next((k for k,v in bucket if v.search(cue)), "domain")
 tag=special.get(f,why)
 focus_word=focus.search(cue+' '+core)
 if focus_word: strongest.append((f,focus_word[0],r["does"],r["use when"]))
 sums.update(primary)
 out.append([f,r['kind'],tag,','.join(primary),','.join(secondary),focus_word[0] if focus_word else '',sha(b)])
assert set(special)<=set(r["file"] for r in rows)
for name,header,table in [
 ("screen",["file","kind","triage","index hits","additional core hits","close hit","sha256"],out),
 ("near",["file","hit","does","use when"],strongest)]:
 with open("work/"+name+".tsv","w") as fd:
  w=csv.writer(fd,delimiter="\t",lineterminator="\n")
  w.writerow(header); w.writerows(table)
print(len(out),"new",len(old),"remaining",len(strongest),"close hits")
print("index",dict(sums))
print("triage",dict(sorted(collections.Counter(r[2] for r in out).items())))
with open("work/inputs.sha256","w") as fd:
 for f in ("drafts/new-tools.tsv","drafts/tool-sweep.md","drafts/arxiv-scan-2026-12-25.md","_tools/INDEX.md","record/library/cmtev-skeleton-r1.md","record/FINISH.md"):
  print(sha(P(f).read_bytes()),f,file=fd)
