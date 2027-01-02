"""Turn an arXiv LaTeXML page into plain text, keeping the TeX of every formula.

Usage: python3 -I html2txt.py INPUT.html OUTPUT.txt
Reads the input as data only (html.parser from the standard library).
"""
import sys
from html.parser import HTMLParser


class Extract(HTMLParser):
    BLOCK = {"p", "div", "section", "h1", "h2", "h3", "h4", "h5", "li", "tr", "table", "figure"}
    SKIP = {"script", "style", "nav", "head"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []
        self.skip = 0
        self.math = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in self.SKIP:
            self.skip += 1
        if tag == "math":
            self.math += 1
            if not self.skip:
                self.out.append(" $" + (a.get("alttext") or "") + "$ ")
        if tag in self.BLOCK and not self.math:
            self.out.append("\n")

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.skip:
            self.skip -= 1
        if tag == "math" and self.math:
            self.math -= 1
        if tag in self.BLOCK and not self.math:
            self.out.append("\n")

    def handle_data(self, data):
        if not self.skip and not self.math:
            self.out.append(data)


def main():
    src, dst = sys.argv[1], sys.argv[2]
    with open(src, encoding="utf-8", errors="replace") as f:
        page = f.read()
    p = Extract()
    p.feed(page)
    lines = [" ".join(x.split()) for x in "".join(p.out).split("\n")]
    text, blank = [], False
    for x in lines:
        if x:
            text.append(x)
            blank = False
        elif not blank:
            text.append("")
            blank = True
    with open(dst, "w", encoding="utf-8") as f:
        f.write("\n".join(text))
    print(len(page), "->", sum(len(x) + 1 for x in text), "characters,", len(text), "lines")


main()
