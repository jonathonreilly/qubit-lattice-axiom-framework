import sys
from pypdf import PdfReader
path, first, last, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
r = PdfReader(path)
with open(out, "w") as f:
    for i in range(first - 1, min(last, len(r.pages))):
        f.write(f"\n===== page {i+1} =====\n")
        f.write(r.pages[i].extract_text() or "")
print(len(r.pages))
