import os
import re
from html.parser import HTMLParser

BASE = "~/ym4d-lead/carbon-port2/_out/dl"

PDFS = [
    (f"{BASE}/s1-4ym/p3.pdf", f"{BASE}/s1-4ym/p3.txt"),
    (f"{BASE}/s2-zenodo-24196600/extracted/creelie-4Y-M-cc68297/papers/4Y-MPaper.pdf", f"{BASE}/s2-zenodo-24196600/s2_v520.txt"),
    (f"{BASE}/s2-zenodo-24147967/extracted/creelie-4Y-M-857591f/papers/4Y-MPaper.pdf", f"{BASE}/s2-zenodo-24147967/s2_v500.txt"),
    (f"{BASE}/s2-zenodo-24117822/extracted/creelie-4Y-M-1dc1c11/papers/YangMills.pdf", f"{BASE}/s2-zenodo-24117822/s2_v4471.txt"),
]

def extract_pdf(src, dst):
    try:
        import fitz
        doc = fitz.open(src)
        with open(dst, "w", encoding="utf-8") as f:
            for i, page in enumerate(doc, 1):
                f.write(f"\n=== PAGE {i} ===\n")
                f.write(page.get_text("text"))
        print(f"fitz: {os.path.basename(dst)} ({len(doc)} pages)")
        return
    except Exception as e:
        print(f"fitz unavailable ({e}), trying pypdf")
    import pypdf
    reader = pypdf.PdfReader(src)
    with open(dst, "w", encoding="utf-8") as f:
        for i, page in enumerate(reader.pages, 1):
            f.write(f"\n=== PAGE {i} ===\n")
            f.write(page.extract_text() or "")
    print(f"pypdf: {os.path.basename(dst)} ({len(reader.pages)} pages)")

class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip = 0
        self.parts = []
    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "svg"):
            self.skip += 1
        elif tag in ("p", "div", "h1", "h2", "h3", "h4", "li", "br", "tr", "section"):
            self.parts.append("\n")
    def handle_endtag(self, tag):
        if tag in ("script", "style", "svg") and self.skip > 0:
            self.skip -= 1
    def handle_data(self, data):
        if self.skip == 0:
            self.parts.append(data)

def extract_html(src, dst):
    with open(src, "r", encoding="utf-8", errors="replace") as f:
        raw = f.read()
    parser = TextExtractor()
    parser.feed(raw)
    txt = "".join(parser.parts)
    txt = re.sub(r"\n{3,}", "\n\n", txt)
    with open(dst, "w", encoding="utf-8") as f:
        f.write(txt)
    print(f"html: {os.path.basename(dst)} ({len(txt)} chars)")

if __name__ == "__main__":
    for src, dst in PDFS:
        extract_pdf(src, dst)
    extract_html(f"{BASE}/s5-valency/work.html", f"{BASE}/s5-valency/work.txt")
