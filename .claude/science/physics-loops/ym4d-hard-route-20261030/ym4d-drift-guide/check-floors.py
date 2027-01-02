# Separate scalar reduction of every decision's two endpoint floors.
import csv, math, statistics, zipfile
from io import TextIOWrapper
from itertools import product

def ratio(rows,num,den,mult):
    x=statistics.fmean(row[num] for row in rows)
    return x/math.sqrt(mult*statistics.fmean(row[den] for row in rows))

def interval(rows,num,den,mult):
    r=ratio(rows,num,den,mult)
    leave=[ratio(rows[:i]+rows[i+1:],num,den,mult) for i in range(len(rows))]
    se=statistics.stdev(leave)*(len(rows)-1)/math.sqrt(len(rows))
    return (r-5*se,r+5*se)

for prefix in ('','temper-'):
    maximum=0
    with zipfile.ZipFile(prefix+'blocks.zip') as arc, open(prefix+'decisions.tsv') as inp:
        table=list(csv.DictReader(inp,delimiter='\t'))
        for cell in table:
            b,n,l=map(int,[cell[k] for k in ['beta100','N','L']])
            raw=[]
            for h,g in product(range(2),repeat=2):
                stem=f'b{b}_n{n}_l{l}_h{h}_g{g}.csv'
                with arc.open(stem) as file:
                    raw.append([list(map(float,row)) for row in csv.reader(TextIOWrapper(file))])
            rough=cell['weight']=='rough'
            allfour=cell['representative']=='all'
            den=(6 if allfour else 5) if rough else 3
            scale=4 if allfour and not rough else 1
            floors=[]
            for end in range(2):
                num=(9 if rough else 7)+end
                strongest=0.
                for which in range(4):
                    intervals=[interval([r for r in group if int(r[2])==which],num,den,scale) for group in raw]
                    if max(lo for lo,hi in intervals)<=min(hi for lo,hi in intervals):
                        strongest=max(strongest,min(max(0.,a,-b) for a,b in intervals))
                floors.append(strongest)
            vals=floors+[4*math.prod(floors)]
            for actual,field in zip(vals,('A_floor','B_floor','fourAB_floor')):
                maximum=max(maximum,abs(actual-float(cell[field])))
    assert maximum<1.e-10 and len(table)==(28 if prefix else 108)
    print(f'{prefix or "main-"}independent scalar floor check: {len(table)} rows; largest difference {maximum:.3g}')
