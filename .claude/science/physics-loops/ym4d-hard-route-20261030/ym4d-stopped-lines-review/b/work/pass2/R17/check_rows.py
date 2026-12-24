# For every FINISH.md:<line> in R17.md: does the log row at that line occur in the same line of R17.md?
import sys, re
root = sys.argv[1]
log = open(root + '/record/FINISH.md', encoding='utf-8', errors='replace').read().split('\n')
src = open(root + '/work/pass2/R17.md', encoding='utf-8').read().split('\n')
n = bad = 0
for ln, line in enumerate(src, 1):
    for m in re.finditer(r'FINISH\.md:(\d+(?:[\u2013-]\d+)?(?:, \d+(?:[\u2013-]\d+)?)*)', line):
        for part in m.group(1).split(', '):
            a, *b = re.split('[\u2013-]', part)
            for k in ([int(a)] + [int(x) for x in b]):
                r = re.match(r'\| *([0-9A-Za-z/]+)', log[k - 1])
                row = r.group(1) if r else '?'
                n += 1
                nums = re.findall(r'\d+', row)
                hit = any(re.search(r'(?<!\d)' + x + r'(?!\d)', line) for x in nums)
                rng = any(int(x) <= int(nums[0]) <= int(y) for x, y in re.findall(r'(\d{4})\u2013(\d{4})', line)) if nums else False
                if not (hit or rng):
                    bad += 1; print(ln, 'FINISH.md:%d' % k, 'is row', row, '|', line[max(0, m.start() - 90):m.end()])
print('log references', n, 'without the row number in the same line', bad)
