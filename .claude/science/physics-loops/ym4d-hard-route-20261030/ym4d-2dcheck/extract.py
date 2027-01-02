import sys
from pypdf import PdfReader
src, dst = sys.argv[1], sys.argv[2]
r = PdfReader(src)
with open(dst, "w") as f:
    for i, p in enumerate(r.pages, 1):
        try:
            t = p.extract_text() or ""
        except Exception as e:
            t = f"[extract error {e}]"
        f.write(f"\n=== PAGE {i} ===\n{t}\n")
print(dst, len(r.pages))
