"""Evaluate the actual shell when three transverse momenta are zero or pi."""
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

import numpy as np

from row1906_balls import Ball, P
from row1906_charged_rows import limits
from row1906_grid import main
from row1906_shell import density, inner, pack, source_digest, synthesize, unpack


def signature(path):
    return sha256(source_digest(path).encode()+Path(__file__).read_bytes()).hexdigest()


def transform(data, canonical, reflected, angles):
    if not reflected:
        return data
    re, im = [P]*4,[0]*4
    for j in reflected:
        a,b = angles[canonical[j]]
        re[j],im[j] = -a,b
    unitary = Ball(np.diag(re),np.diag(im),2*len(reflected))
    blocks = [unitary@v@unitary.adj() for v in data]
    if 1 in reflected:
        for i in (3,4,5):
            blocks[i] = blocks[i].scale(-1)
    return blocks


def probe_test(symbols, size, angles, lib):
    centre = (1,size,size,size)
    data = inner(symbols,centre,angles,lib)
    for j in (1,2,3):
        point = tuple((-v)%len(angles) if i==j else v for i,v in enumerate(centre))
        direct = inner(symbols,point,angles,lib)
        transformed = transform(data,centre,[j],angles)
        for i,(v,w) in enumerate(zip(direct,transformed)):
            if (v-w).size > v.err+w.err:
                raise ArithmeticError(f'inner reflection rejected at axis {j}, block {i}')
        print('checked original and reflected inner blocks at axis',j,len(direct),flush=True)


def reflected_projector(symbols, point, size, angles, lib, cache, producer, compatible):
    if any(x%(2*size) not in (0,size) for x in point[1:]):
        raise ValueError('the three transverse momenta must be zero or pi')
    if not getattr(symbols,'tested_inner_reflections',False):
        probe_test(symbols,size,angles,lib)
        symbols.tested_inner_reflections = True
    local = {}
    aliases = []
    for digit in product((-1,0,1),repeat=4):
        limits()
        ell = tuple((x+2*size*a)%len(angles) for x,a in zip(point,digit))
        axes = [j for j in (1,2,3) if ell[j]>len(angles)//2]
        canon = tuple((-v)%len(angles) if j in axes else v for j,v in enumerate(ell))
        if canon not in local:
            path = cache/('canonical-'+'-'.join(map(str,canon))+'.json') if cache else None
            if path and path.is_file():
                record=json.loads(path.read_text())
                if (record['source']!=producer or record['point']!=list(canon)
                        or record['size']!=size):
                    raise ValueError('stale reflected-line checkpoint')
                local[canon]=unpack(record['blocks'])
            else:
                local[canon]=inner(symbols,canon,angles,lib)
                if path:
                    pending=path.with_suffix('.pending')
                    pending.write_text(json.dumps(dict(source=producer,point=canon,size=size,
                                                       blocks=pack(local[canon])),separators=(',',':')))
                    pending.replace(path)
        aliases.append((ell,transform(local[canon],canon,axes,angles)))
    if len(aliases)!=81:
        raise ArithmeticError('incomplete alias set')
    print('inner solves represented',len(local),'distinct of',len(aliases),flush=True)
    fine=synthesize(symbols,aliases,point,angles)
    outer=symbols.at(tuple(3*x for x in point),angles,border=True)
    border=[outer[k] for k in ('S','S1','S2','A','D','E','C','N')]
    border[5]=outer['E']-outer['A'].scale(1,243)
    border[6]=outer['C']-outer['C0'].scale(2,243)
    return density([v+w for v,w in zip(fine,border)],lib)


if __name__=='__main__':
    main(projector=reflected_projector,digest=signature)
