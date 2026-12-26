import re,sys
src=sys.argv[1]; raw=sys.argv[2]; out=sys.argv[3]
pat=re.compile(r"(?:^|\s)(def|lemma|theorem|structure|abbrev|inductive|class|alias|opaque|axiom|instance|notation|notation3|macro)\s+([^\s:({\[]+)")
n=0
with open(raw,encoding='utf-8',errors='replace') as f, open(out,'w',encoding='utf-8') as g:
    for line in f:
        line=line.rstrip('\n')
        if not line.startswith(src): continue
        rest=line[len(src)+1:]
        try:
            path,ln,txt=rest.split(':',2)
        except ValueError: continue
        for m in pat.finditer(txt):
            kind,name=m.group(1),m.group(2)
            # skip obvious prose
            pre=txt[:m.start()].strip()
            if pre and not re.match(r"^(@\[.*\]|private|protected|noncomputable|open.*in|set_option.*in|local|scoped|/--.*-/|unsafe|partial|nonrec|\s)*$",pre): continue
            g.write(f"{name}\t{kind}\t{path}:{ln}\t{txt.strip()[:300]}\n"); n+=1
            break
print(n)
