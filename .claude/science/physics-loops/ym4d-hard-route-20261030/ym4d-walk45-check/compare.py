"""Build prices from independent counts, then compare the author's text tables.

Usage: python3 compare.py SCRATCH. The comparison never imports the source row.
"""
from collections import Counter
import json
from pathlib import Path
import sys


def maxima(vectors):
    return sorted(v for v in vectors if not any(
        w != v and all(y >= x for x, y in zip(v, w)) for w in vectors))


def main(scratch):
    geometry = json.loads((scratch/'geometry.json').read_text())
    arc_w = geometry['arc_witnesses']
    through, rev = geometry['links'], geometry['reverse']
    nodes = [list(range(i,i+6)) for i in range(0,192,6)]
    def parity_axis(point):
        axis, = [j for j,x in enumerate(point) if x%2]
        return sum(((x//2)%2)<<j for j,x in enumerate(point)),axis
    hole_tags = [parity_axis(p) for p in geometry['root_links']]
    node_tags = [(pc,j) for pc in range(16) for j in range(4) if (pc,j) not in hole_tags]
    assert len(through)==32 and all(rev[rev[i]]==i for i in range(192))
    for links in through:
        assert len(set(links))==12 and set(links)=={rev[a] for a in links}
    source = Path(__file__).resolve().parents[1]/'ym4d-walk45'

    record = {}
    for line in (scratch/'arcs.out').read_text().splitlines():
        fields = line.split()
        if fields[0]=='orbit':
            rep = geometry['arc_reps'][int(fields[1])]
            record[rep] = {name: {} for name in ('C','O','N','D')}
        else:
            r, nclosed, collision = map(int,fields[1:])
            c, d = {'ordinary':('C','O'), 'marked':('N','D')}[fields[0]]
            record[rep][c][2*r] = nclosed
            record[rep][d][r] = collision
    def value(a, name, i):
        if name in ('C','N') and i%2:
            return 0  # the two selected colours bipartition G
        return record[arc_w[a][0]][name][i]
    def total(group,name,i):
        return sum(value(a,name,i) for a in group)

    assert len(geometry['link_reps'])==1
    zero = tuple(map(int,(scratch/'marks.out').read_text().splitlines()[0].split()[1:]))
    hist = Counter()
    for row in (scratch/'profiles-0.tsv').read_text().splitlines()[1:]:
        *v, multiplicity = map(int,row.split())
        hist[tuple(v)] += multiplicity
    def summarize(length):
        width = length//2
        realized = {p[:width] for p in hist if any(p[:width])}
        number = sum(sum(p[:width])*count for p,count in hist.items())+sum(zero[:width])
        return realized, maxima(realized), number

    # Derive every finite and tail price before reading comparison tables.
    def rooted(name,n):
        return max(max(2*total(o,name,n) for o in nodes), max(total(g,name,n) for g in through))
    def tail(name,r):
        return max(max(sum(value(a,name,r)+value(rev[a],name,r) for a in o) for o in nodes),
                   max(total(g,name,r) for g in through))
    def h_tail(r):
        return 2*max(total(g,'D',r) for g in through)
    pricing = {}
    for r,m in [(10,12),(11,14)]:
        profiles, pareto, number = summarize(m)
        p = dict(S={n:rooted('C',n) for n in range(2,24,2)}, DS=tail('O',12),
                 Z={n:rooted('N',n) for n in range(2,2*r,2)}, DZ=tail('D',r),
                 HC={n:h_tail(n//2) for n in range(m+2,2*r,2)}, DH=h_tail(r), V=pareto)
        pricing[r] = p
        print('r',r,'short mark length',m,'realized count profiles',len(profiles),
              'rooted words',number,'maxima',pareto)
        print('S',list(p['S'].values()),'DS',p['DS'])
        print('Z',list(p['Z'].values()),'DZ',p['DZ'],'HC',p['HC'],'DH',p['DH'])
    (scratch/'prices.json').write_text(json.dumps(pricing))
    print('nonempty realized marks through 14 at one link',sum(hist.values()))
    print('zero mark',zero)

    # Check both the correspondence of arc IDs and all stored entries.
    seen_arcs, seen_links = set(), set()
    for line in (source/'classes.out').read_text().splitlines():
        w = line.split()
        i = int(w[1])
        if w[0]=='REV':
            assert (rev[i],i//6)==(int(w[2]),int(w[4]))
            seen_arcs.add(i)
        else:
            assert sorted(through[i])==sorted(map(int,w[2:]))
            seen_links.add(i)
    assert seen_arcs==set(range(192)) and seen_links==set(range(32))
    for name, separator, closed, collision, depth in [
        ('ord.out','Dord','C','O',12),('marked10.out','N0','N','D',10),
        ('marked11.out','N0','N','D',11)]:
        seen = set()
        for line in (source/name).read_text().splitlines():
            f = line.split()
            a = int(f[1])
            j = f.index(separator)
            if closed=='C':
                assert f[2]=='C'
                cc, dd = f[3:j], f[j+1:]
            else:
                assert (int(f[f.index('pc')+1]),int(f[f.index('ax')+1]))==node_tags[a//6]
                assert f[f.index('D')-2]=='k' and int(f[f.index('D')-1])==a%6
                dd, cc = f[f.index('D')+1:j], f[j+1:]
            assert len(cc)==(22 if closed=='C' else 2*depth-1) and len(dd)==depth
            assert list(map(int,cc))==[value(a,closed,n) for n in range(2,2+len(cc))]
            assert list(map(int,dd))==[value(a,collision,r) for r in range(1,depth+1)]
            seen.add(a)
        assert seen==set(range(192))
        print(name,'all 192 rows agree')
    for m in (12,14):
        profiles, pareto, number = summarize(m)
        seen, logged = set(), []
        for line in (source/f'hvec{m}.out').read_text().splitlines():
            w = line.split()
            if w[0]=='L':
                i = int(w[1]); seen.add(i)
                assert (int(w[w.index('pc')+1]),int(w[w.index('ax')+1]))==hole_tags[i]
                expected = [zero[n//2-1] if n%2==0 else 0 for n in range(2,m+1)]
                assert int(w[w.index('words')+1])==number
                assert int(w[w.index('marks')+1])==len(profiles)+1
                assert list(map(int,w[w.index('ZERO')+1:]))==expected
                for n in range(2,m+1,2):
                    assert total(through[i],'N',n)==zero[n//2-1]
                    assert total(through[i],'C',n)==zero[n//2-1]+sum(
                        p[n//2-1]*count for p,count in hist.items())
            elif w[0]=='V':
                assert all(int(x)==0 for x in w[2::2])
                logged.append(tuple(map(int,w[1::2])))
            else:
                assert w==['DISTINCT',str(len(profiles)),'MAXIMAL',str(len(pareto))]
        assert seen==set(range(32)) and sorted(logged)==pareto
        print(f'hvec{m}.out','all 32 roots and both maximal vectors agree')
    for d,c,last in [('O','C',12),('D','N',11)]:
        for o in nodes:
            for r in range(1,last+1):
                assert total(o,d,r)==6*5**r+16*sum((r-i)*5**(r-i-1)*total(o,c,2*i)
                                                    for i in range(2,r))
    for name, ran in [('C',range(4,24,2)),('N',range(4,24,2)),('D',range(1,12)),('O',[12])]:
        sums = {tuple(total(o,name,r) for r in ran) for o in nodes}
        assert len(sums)==1
        print('per selected node',name,*sums.pop())
    print('all count comparisons passed')


if __name__=='__main__':
    main(Path(sys.argv[1]))
