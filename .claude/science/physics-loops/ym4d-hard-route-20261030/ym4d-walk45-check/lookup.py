"""Query R(l,h,n) from a replay's complete per-mark file, in doubled Z^4 coordinates.

Example: python3 lookup.py SCRATCH '[0,0,1,0]' '[]'
The seven results are for n=2,4,...,14. Odd lengths vanish.
"""
import json
import mmap
from pathlib import Path
import struct
import sys

from geometry import colour, residue


RECORD = struct.Struct('=28H7I')
EMPTY = (0,)*7


class Lookup:
    def __init__(self, scratch):
        self.geometry = json.loads((scratch/'geometry.json').read_text())
        self.labels = {tuple(p):i for i,p in enumerate(self.geometry['labels'],1)}
        self.roots = {residue(v):i for i,v in enumerate(self.geometry['root_links'])}
        assert self.geometry['link_reps']==[0]
        with (scratch/'per-mark-0.bin').open('rb') as f:
            self.index=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)
        assert len(self.index)%RECORD.size==0

    def vector(self, root, mark):
        i=self.roots[residue(root)]
        _, (perm, signs, shifts), delta=self.geometry['link_witnesses'][i]
        base=self.geometry['root_links'][i]
        ids=[]
        for p in mark:
            if len(p)!=4 or colour(p)<2:
                raise ValueError('a mark is a set of unselected link midpoints')
            preimage=[0]*4
            for j in range(4):
                translation=2*shifts[j]+delta[j]+root[j]-base[j]
                preimage[perm[j]]=signs[j]*(p[j]-translation)
            label=self.labels.get(tuple(preimage))
            if label is None:
                return EMPTY
            ids.append(label)
        if len(set(ids))!=len(ids):
            raise ValueError('use distinct links in the mark')
        if len(ids)>28:
            return EMPTY
        wanted=tuple(sorted(ids,reverse=True)+[0]*(28-len(ids)))
        left,right=0,len(self.index)//RECORD.size
        while left<right:
            mid=(left+right)//2
            entry=RECORD.unpack_from(self.index,mid*RECORD.size)
            if entry[:28]==wanted:
                return entry[28:]
            if entry[:28]<wanted:
                left=mid+1
            else:
                right=mid
        return EMPTY


if __name__=='__main__':
    db=Lookup(Path(sys.argv[1]))
    try:
        print(*db.vector(json.loads(sys.argv[2]), json.loads(sys.argv[3])))
    finally:
        db.index.close()
