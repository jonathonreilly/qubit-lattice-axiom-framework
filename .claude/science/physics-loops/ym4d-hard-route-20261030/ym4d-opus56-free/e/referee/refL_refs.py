# spot check of the line references in the table of section 3.7 (does the quoted equation tag sit at / near the quoted line?)
import re
T='record/ym4d-method-transfer-astra63/transfer.md'
L=open(T,encoding='utf-8').read().split('\n')
want=[(940,17216),(953,17382),(1698,29437),(1704,29650),(1713,29787),(1803,31267),(1804,31274),(2405,42870),(2411,42934),(2412,42944),
(1718,29851),(1730,30051),(1743,30232),(1744,30259),(1822,31518),(2410,42925),(2460,43843),(2462,43907),(2736,48923),(2707,48495),(2820,50139),(2821,50147),(2846,50498)]
for tag,ln in want:
    pat='\\tag{%d}'%tag
    hits=[i+1 for i,s in enumerate(L) if pat in s]
    near=min(hits,key=lambda h:abs(h-ln)) if hits else None
    print('(%d) quoted line %d; tag found at line(s) %s; distance %s'%(tag,ln,hits[:4],None if near is None else near-ln))
