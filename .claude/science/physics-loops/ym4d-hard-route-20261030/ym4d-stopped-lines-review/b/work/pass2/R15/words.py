"""print, for one note, every sentence that contains a word hinting at an open step (reading aid for R15)"""
import sys,re,io
p=sys.argv[1]; cap=int(sys.argv[2]) if len(sys.argv)>2 else 420
W=re.compile(r"\b(open|GUESSED|could|would|alternativ\w*|variant\w*|instead|remain\w*|untested|untried|might|suffic\w*|weaker|missing|unproved|not proved|not tested|not tried|pending|needs?|requires?|if one|one can|one could|does not follow|leave[sn]?|left|unknown|separate|further|next)\b",re.I)
t=io.open(p,encoding="utf-8").read().split("\n")
for k,l in enumerate(t,1):
    if not l.strip(): continue
    l=re.sub(r"\]\([^)]*\)","]",l)
    for s in re.split(r"(?<=[.!?])\s+(?=[A-Z*\[$(])",l):
        if W.search(s): print("%d: %s"%(k,s[:cap]))
