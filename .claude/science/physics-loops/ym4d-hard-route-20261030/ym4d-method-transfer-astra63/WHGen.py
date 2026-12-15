from WHE import *
from ZKGen import check,emit
import sys
def make(stem):
 S=(D/'WardRank51x1.lean').read_text()
 S=S[:S.index('theorem component0')].replace('R2456.WardRank51x1','R2456.'+stem)
 S+=('\n'.join(re.findall('^def row(?:3|6|7|10|11) : .*$',(D/'WardRank51x1.lean').read_text(),re.M))+'\n')
 S+=source[source.index('def cycleSum'):source.index('-- Single contraction')]
 S+='\n'.join(re.findall('^def srow.*$',source,re.M))+'\n'
 for i,t in enumerate(sol):
  eq,den=re.search(r'theorem minv'+str(i)+r' : (.*) = (\d+)\*X '+str(i)+r' :=',rows).groups()
  assert (160*t).denominator==1
  S+=check(f'previous{i}','160*('+eq.replace('mrow','srow')+f') = ({160*t}:Int)*96*{den}')
 A=rows[rows.index('def fEat'):rows.index('def fJa')].replace('def fEat','def oldpat')
 S+=re.sub(r'X (\d+)',lambda m:'('+str(sol[int(m[1])]*160)+')',A)+'\n'
 S+=(D/'WHForceRules.txt').read_text()
 emit(stem,S)
if __name__=='__main__':make(sys.argv[1])
