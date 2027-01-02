import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a))
    s = s.replace(a, b)
rep('CS:437–440', 'CS:438–440')
rep('**`review.md:200` ("No stop at the crux', '**`review.md:199` ("No stop at the crux')
open(p, 'w', encoding='utf-8').write(s)
print('ok', len(s))
