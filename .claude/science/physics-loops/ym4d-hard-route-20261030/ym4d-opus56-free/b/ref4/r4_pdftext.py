import sys, fitz
d = fitz.open(sys.argv[1]); out = open(sys.argv[2], "w", encoding="utf8")
for i, p in enumerate(d): out.write("\n=== page %d ===\n" % (i+1)); out.write(p.get_text())
print(len(d))
