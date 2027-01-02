import io
src = io.open('work/v9-part1.md', encoding='utf-8').read()
i = src.index("## 0. Bottom line")
j = src.index("## 1. Attacks considered, and the choice")
sec0 = io.open('work/sec0-v10.md', encoding='utf-8').read().strip('\n') + '\n\n'
src = src[:i] + sec0 + src[j:]
def rep(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)
rep("""| A7 | Cheaper one-box criteria | small gains only | sections 2.2 and 4 |""", """| A7 | Cheaper one-box criteria | done, small gains only | Sections 2.2 and 4. Proposition W2 limits the thresholds; in a simple model that leaves about ten percent of the box size to gain (GUIDE) |
| A8 | Raise the strong-coupling end | an overlooked proof in the record, up to beta = 17/20; refereed here, holds after one repair | Section 4.5. It does not touch the crux, which is at large beta |""")
rep("""I first believed that the record had not tried this. That was wrong: three runs of December did, and the present plans of the project use criteria of this kind (3.0, 3.7).""", """I first believed that the record had not tried this. That was wrong: three runs of December did, and the present plans of the project use criteria of this kind (3.0, 3.7).
So the second half of the work went into finding, checking and comparing what these runs contain. That turned out to be worth more than my own variants (Section 0).""")
rep("""(Theorem 36 of row 2463 gives 1/85 in place of 1/120 for large u; the same computation then allows -log P <= 1/65.)""", """(With Proposition G of Section 4.4 in place of (E4), -log P <= 1/59 is enough, for every u >= 1: it gives x(1-x) <= 0.00841 and a = x/(1-x) <= 0.0086, where a is the excited sum of time 2u on (3u)^3. The table below was computed with 1/91.)""")
io.open('work/v10-part1.md', 'w', encoding='utf-8').write(src)
print(len(src))
