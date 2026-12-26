"""Second, claim-specific disposition of the near.tsv summaries followed by remaining decay-and-gaps summaries.
Not an audit of the claims or an assertion that no other use exists.
"""
import collections, csv
groups = [
('analytic','Needs a sufficiently short path avoiding partition zeros on the same box family.',[209]),
('flow', 'Analytic rotation and long-line damping. Used or extended in §§2–3. Inverse cost fails at physical flow time.',[37,71,72,73,74,75,144]),
('turn', 'Parity and axis change. Used or improved in §4. Need the initial unshifted purity.',[59,60,171]),
('midpoint', 'Test the cost of a noncommuting exchange against the Wilson law. Addressed in §§5–8.',[21,113,207,215]),
('bit', 'Used in §9. Still need bounded-event control and trace tightness.',[143]),
('transport', 'Needs initial trace, overlap or pressure margin. Propagation tested in §4.',[9,13,29,41,44,87,94,118,138]),
('curvature', 'Needs sign and size of actual changes of rectangular traces or normalized kernels.',[30,31,35,137,168,170]),
('trace', 'Needs uniform summable tail, reflected operator or trial-space estimates at physical time.',[10,12,25,34,36,49,78,81,92,95,116,123,127,165,174,178,194,204,220,233,247,248,250,251,254]),
('dynamics', 'Needs independent contraction, conductance or sensitivity estimates for the correct measure.',[7,51,67,68,69,86,97,106,115,125,129,133,156,166,167,177,186,192,197,198,201,205,206,214,221,240,241,246,249,255,265]),
('interaction', 'Needs small two-end response or conditional costs. No sign from the reduction alone.',[3,8,17,52,61,66,85,102,103,117,124,141,142,154,163,202,244,264]),
('labels', 'Needs control of residual modes or label dependence. See §§3,9.',[18,33,46,56,58,70,80,90,96,157,227]),
('charged', 'Control of selected channels leaves a neutral spectrum, a conditional trace or a different sector.',[15,43,91,130,131,132,134,135,139,147,182,224,262]),
('refresh', 'Central walk, axis, or independent residual estimate needs a refresh in the interacting bridge.',[5,16,23,136,150,151,173,232]),
('stiffness', 'Effective twist or Hessian estimate needs a comparison to the full thermal trace.',[6,24,99,159,160,180]),
('local', 'Local, heat-perturbed or auxiliary field quantity. No control of neutral physical correlations.',[53,54,76,111,112,114,152,164,258]),
('warning', 'Counterexample or adverse overlap indicates a missing visibility or transport hypothesis.',[32,63,82,93,98,126,145]),
('structure', 'Needs a representation, positivity, factorization, or symmetry absent from the supplied Wilson data.',[4,14,19,20,26,27,28,39,55,62,64,77,83,100,108,109,110,120,128,140,148,155,158,161,162,176,179,181,184,185,187,188,189,191,195,196,199,200,203,210,213,217,222,228,229,231,234,235,237,239,243,245,252,253,256,257]),
('different', 'Target is another model, direction of implication, or observable with no identified bridge to the seed.',[1,2,11,22,38,40,42,45,47,48,50,57,65,79,84,88,89,101,104,105,107,119,121,122,146,149,153,169,172,175,183,190,193,208,211,212,216,218,219,223,225,226,230,236,238,242,259,260,261,263]),
]
rows=list(csv.DictReader(open('work/near.tsv'),delimiter='\t'))
picked={r['file'] for r in rows}
rows.extend(r for r in csv.DictReader(open('drafts/new-tools.tsv'), delimiter='\t')
            if r['kind']=='decay-and-gaps' and r['file'] not in picked)
decisions={}
for tag,reason,indices in groups:
 for i in indices:
  assert i not in decisions, i
  decisions[i]=(tag,reason)
assert set(decisions)==set(range(1,len(rows)+1)),set(decisions)^set(range(1,len(rows)+1))
with open('work/judgments.tsv','w') as f:
 out=csv.writer(f,delimiter='\t',lineterminator='\n')
 out.writerow(['id','file','disposition','test or missing input'])
 for i,row in enumerate(rows,1): out.writerow([i,row['file'],*decisions[i]])
print(len(rows), 'summaries')
print(dict(collections.Counter(x[0] for x in decisions.values())))
