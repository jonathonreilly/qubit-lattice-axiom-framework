#!/usr/bin/env python3
"""Bounded FINISH name/output follow-up; reading, not a mathematical test."""
from pathlib import Path
import re,sys
lane=Path(__file__).resolve().parent.parent
rx=re.compile(sys.argv[1],re.I)
for ln,s in enumerate((lane/'FINISH.md').read_text().splitlines(),1):
 m=re.match(r'^\|\s*(\d+)\s*\|\s*([^|]+)\|',s)
 if not m or not rx.search(s): continue
 parts=re.split(r'RESULT(?:\s*\([^)]*\))?\s*:',s,flags=re.I)
 result=parts[-1] if len(parts)>1 else '[no result marker]'
 print(f'{m[1]} L{ln} {m[2].strip()}: {result[:int(sys.argv[2]) if len(sys.argv)>2 else 550]}')
