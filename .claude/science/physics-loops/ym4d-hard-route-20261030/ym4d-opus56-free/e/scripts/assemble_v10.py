import io, os
parts = ['work/v9-part1.md', 'work/section3-v10.md', 'work/v9-part4-5.md', 'work/v9-part6-9.md', 'work/v9-appA.md', 'work/v9-part10-11.md']
new = {'work/v9-part1.md': 'work/v10-part1.md', 'work/v9-part4-5.md': 'work/v10-part4-5.md', 'work/v9-part6-9.md': 'work/v10-part6-9.md',
       'work/v9-appA.md': 'work/v10-appA.md', 'work/v9-part10-11.md': 'work/v10-part10-12.md'}
parts = [new[p] if p in new and os.path.exists(new[p]) else p for p in parts]
out = '\n\n'.join(io.open(p, encoding='utf-8').read().strip('\n') for p in parts) + '\n'
for line in io.open('work/v10-placeholders.txt', encoding='utf-8').read().split('\n'):
    if '|||' in line:
        k, v = line.split('|||', 1)
        n = out.count(k)
        print(k, n)
        out = out.replace(k, v.replace('\\n', '\n'))
assert '@@' not in out, out[out.index('@@'):][:80]
io.open('work/attack-v10.md', 'w', encoding='utf-8').write(out)
io.open('attack.md', 'w', encoding='utf-8').write(out)
print(parts, len(out))
