"""Record each tested contour box and independently check the full partition.

The geometry check takes a plain or gzip receipt. Each accepted box carries
its two integer norm ceilings and the identity of the test that passed.
Checking the geometry alone does not verify the analytic bounds in a leaf.
"""
import argparse
from collections import Counter
import ctypes as ct
import gzip
from hashlib import sha256
from itertools import combinations_with_replacement
from math import prod
import os
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from row1906_charged_rows import limits
from row1920_contour import Cover, canonical


GRID = 1024
CAP = {3:(50000,10000),9:(70000,30000)}
PRICE_CEILINGS = {3:(49994,991),9:(70000,6121)}


def boxes():
    bins = [(a,a+128) for a in range(0,GRID,128)]
    return [(ax,*t) for ax in bins for t in combinations_with_replacement(bins,3)]


def children(box):
    sizes = [r-l for l,r in box]
    j = sizes.index(max(sizes))
    l,r = box[j]
    if r-l <= 1:
        raise ValueError('uncovered box at the last mesh level')
    m = (l+r)//2
    return j,tuple(canonical(box[:j]+(s,)+box[j+1:]) for s in ((l,m),(m,r)))


def record(n, library, path):
    vcap,gcap = CAP[n]
    c = Cover(n,10,ct.CDLL(str(library.resolve())),vcap,gcap)
    mode = None
    def capture(fn, tag):
        def wrapped(*args):
            nonlocal mode
            code = fn(*args)
            output = args[-1]
            if code == 0 and output[0] < vcap and output[1] < gcap:
                mode = tag
            return code
        return wrapped
    c.schur = capture(c.schur,'direct')
    c.axial = capture(c.axial,'axial')
    src = Path(__file__).resolve().parent
    signature = sha256(b''.join((src/f).read_bytes() for f in (
        'row1920_contour.py','row1920_contour.c','row1920_fine.c'))+library.read_bytes()).hexdigest()
    with path.open('x',encoding='ascii') as out:
        out.write(f'# partition {n} 10 3 {vcap} {gcap} {signature}\n')
        for index,base in enumerate(boxes()):
            todo = [base]
            seen = set()
            while todo:
                limits()
                box = todo.pop()
                if box in seen:
                    continue
                seen.add(box)
                c.largest.fill(0)
                mode = 'residual'
                if c.check(box):
                    v,g = [int(x)+1 for x in c.largest]
                else:
                    axis,parts = children(box)
                    mode,v,g = f'split{axis}',0,0
                    todo.extend(parts)
                flat = ' '.join(str(x) for pair in box for x in pair)
                out.write(f'{index} {flat} {mode} {v} {g}\n')
            out.flush()
            if (index+1)%120 == 0:
                print('recorded base boxes',index+1,'of 960',flush=True)


def inspect_base(base, rows):
    # Count both physical children at every split. Canonical children that
    # agree by transverse permutation have the same checked volume.
    memo = {}
    def visit(b):
        if b in memo:
            return memo[b]
        if b not in rows:
            raise ValueError(f'missing contour box {b}')
        volume = prod(r-l for l,r in b)
        if rows[b][0].startswith('split'):
            # Decode the stated axis. Form the two physical half boxes
            # before using transverse permutation symmetry on either one.
            j = int(rows[b][0][-1])
            start,end = b[j]
            if end-start <= 1 or (end-start)%2:
                raise ValueError('invalid subdivision of a mesh cell')
            mid = start+(end-start)//2
            left,right = list(b),list(b)
            left[j] = start,mid
            right[j] = mid,end
            pieces = [(x[0],*sorted(x[1:])) for x in (left,right)]
            if sum(visit(x) for x in pieces) != volume:
                raise ValueError('child volumes do not cover the parent')
        memo[b] = volume
        return volume
    volume = visit(base)
    if len(memo) != len(rows):
        raise ValueError('a recorded box is outside the subdivision tree')
    multiplicity = {1:1,2:3,3:6}[len(set(base[1:]))]
    return multiplicity*volume


def write_same(path, body):
    if path.exists():
        if path.read_text(encoding='utf-8') != body:
            raise ValueError(f'previous generated file changed: {path.name}')
    else:
        with path.open('x',encoding='utf-8') as out:
            out.write(body)


def emit_base(directory, n, idx, base, rows):
    def literal(b):
        return '⟨'+','.join(f'({a},{z})' for a,z in b)+'⟩'
    def tree(b):
        tag,v,g = rows[b]
        if tag.startswith('split'):
            j,parts = children(b)
            if j != int(tag[-1]):
                raise ValueError('the recorded axis differs from the replay')
            return f'(.split {j}\n'+tree(parts[0])+'\n'+tree(parts[1])+')'
        method = {'direct':0,'axial':1,'residual':2}[tag]
        return f'(.leaf {literal(b)} {method} {v} {g})'
    vc,gc = PRICE_CEILINGS[n]
    name = f'base{n}_{idx}'
    body = ('import Row1920Partition\nopen Row1920Partition\n'
            'set_option maxRecDepth 20000\nset_option maxHeartbeats 0\n'
            f'private def root : Box := {literal(base)}\n'
            'private def certificate : Tree := '+tree(base)+'\n'
            f'theorem {name} : starts[{idx}]? = some root ∧ '
            f'covers {vc} {gc} certificate root = true := by decide\n'
            f'#print axioms {name}\n')
    write_same(directory/f'N{n}Base{idx:03}.lean',body)


def check_leaf(c, box, mode, v, g):
    axis = np.stack([c.axis(j==0,*span) for j,span in enumerate(box)])
    moments = np.empty((5,4))
    if c.mom(c.n,axis,moments):
        raise ArithmeticError('high-alias intervals failed at a recorded leaf')
    price = np.empty(2)
    if mode == 'direct':
        status = c.schur(c.n,axis,moments,price)
    elif mode == 'axial':
        windows = np.array([c.window(*span) for span in box])
        extra = np.concatenate((c.coarse(*box[0]),c.samples(tuple(box[1:]))))
        status = c.axial(c.n,axis,moments,windows,extra,price)
    else:
        raise ValueError('the elementary replay requires a direct or axial leaf')
    if status!=0 or not (0<price[0]<=v and 0<price[1]<=g):
        raise ArithmeticError('the stated leaf ceilings failed the directed test')


def verify(n, path, lean_dir=None, bound_library=None):
    opener = gzip.open if path.suffix == '.gz' else open
    limits()
    vcap,gcap = CAP[n]
    c = Cover(n,10,ct.CDLL(str(bound_library.resolve())),vcap,gcap) if bound_library else None
    bases = boxes()
    counts = Counter()
    maxima = {}
    total = 0
    idx = 0
    rows = {}
    if lean_dir:
        lean_dir.mkdir(parents=True,exist_ok=True)
        core = Path(__file__).with_name('Row1920Partition.lean')
        write_same(lean_dir/core.name,core.read_text(encoding='utf-8'))
    def finish_base(j, batch):
        volume = inspect_base(bases[j],batch)
        if lean_dir:
            emit_base(lean_dir,n,j,bases[j],batch)
        return volume
    with opener(path,'rt',encoding='ascii') as inp:
        h = inp.readline().split()
        if (len(h)!=8 or h[:7] != ['#','partition',str(n),'10','3',str(vcap),str(gcap)]
                or len(h[7]) != 64):
            raise ValueError('unexpected partition header')
        for line in inp:
            fields = line.split()
            if len(fields)!=12:
                raise ValueError('unexpected partition row')
            j = int(fields[0])
            if j != idx:
                if j != idx+1 or j >= len(bases):
                    raise ValueError('unordered partition base')
                total += finish_base(idx,rows)
                rows = {}
                idx = j
                limits()
            values = list(map(int,fields[1:9]))
            box = tuple(zip(values[::2],values[1::2]))
            mode = fields[9]
            v,g = map(int,fields[10:])
            if (box!=canonical(box) or box in rows or
                    any(not 0 <= l < r <= GRID for l,r in box)):
                raise ValueError('ill-formed or repeated contour box')
            if mode in ('split0','split1','split2','split3'):
                if (v,g)!=(0,0):
                    raise ValueError('a split has an inverse price')
            elif mode in ('direct','axial','residual') and 0<v<=vcap and 0<g<=gcap:
                published_v,published_g = PRICE_CEILINGS[n]
                if v>published_v or g>published_g:
                    raise ValueError('a leaf exceeds an inverse bound used in the integration price')
                if c is not None:
                    check_leaf(c,box,mode,v,g)
                a,b = maxima.get(mode,(0,0))
                maxima[mode] = max(a,v),max(b,g)
            else:
                raise ValueError('wrong test tag or norm price')
            rows[box] = mode,v,g
            counts[mode] += 1
        total += finish_base(idx,rows)
    if idx+1 != len(bases) or total != GRID**4:
        raise ValueError('incomplete four-dimensional contour partition')
    print('size',n,'positive-orthant volume in mesh cells',total,'tested',sum(counts.values()),
          'counts',dict(sorted(counts.items())),'ceilings by test',dict(sorted(maxima.items())),flush=True)
    if c is not None:
        print('rechecked every accepted leaf with directed elementary tests',counts['axial']+counts['direct'],flush=True)
    limits()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--n',required=True,type=int,choices=(3,9))
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument('--library',type=Path,help='evaluate and record boxes before checking')
    mode.add_argument('--check-bounds',type=Path,help='repeat each recorded direct or axial test')
    ap.add_argument('--receipt',required=True,type=Path)
    ap.add_argument('--emit-lean-partition',type=Path)
    args = ap.parse_args()
    if args.library:
        if args.receipt.suffix == '.gz' or args.receipt.exists():
            ap.error('record to a new uncompressed receipt')
        with TemporaryDirectory(prefix='leaf-work-',dir=args.receipt.parent) as work:
            pending = Path(work)/'partition.tsv'
            record(args.n,args.library,pending)
            verify(args.n,pending,args.emit_lean_partition)
            os.link(pending,args.receipt)
    else:
        verify(args.n,args.receipt,args.emit_lean_partition,args.check_bounds)


if __name__=='__main__':
    main()
