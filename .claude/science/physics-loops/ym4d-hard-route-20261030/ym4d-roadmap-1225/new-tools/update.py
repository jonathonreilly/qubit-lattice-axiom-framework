"""Bookkeeping for the new application-note pass and additions to the report."""
from pathlib import Path
import csv,re
def keys(name):
 rows=[r['file'] for r in csv.DictReader(open(name),delimiter='\t')]
 assert len(rows)==len(set(rows))
 return set(rows)
a=keys('work/judgments.tsv')
b=keys('work/extra-judgments.tsv')
assert not a&b and b==keys('work/extra.tsv') and b<=keys('work/screen.tsv')
print(len(a|b),'distinct selected summaries')
text=Path('attack.md').read_text()
print('summary words including prompt',len(text.split('## Work\n')[0].split()))
links=set(re.findall(r'\]\(([^)]+)\)',text))
missing=[x for x in links if not Path(x).is_file()]
print('current links',len(links),'missing',missing)
assert not missing
