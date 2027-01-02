import io
p="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/work/pass3/P4_spending_advice.md"
s=io.open(p,encoding="utf-8").read()
i=s.index("5. **Is there something better to pay for first**")
j=s.index("## Rules")
s=s[:i]+"5. If you come across something better to pay for first while you answer 1 to 4, name it, but only if it is concrete: a statement, a file, a line, a cost. Do not search for it.\n\n"+s[j:]
io.open(p,"w",encoding="utf-8").write(s)
