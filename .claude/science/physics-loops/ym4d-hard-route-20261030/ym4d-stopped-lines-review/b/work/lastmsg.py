import sys, json
# print the last assistant text message of a JSONL transcript (final report only)
p = sys.argv[1]
last = None
n = 0
for line in open(p, errors='replace'):
    n += 1
    try:
        d = json.loads(line)
    except Exception:
        continue
    m = d.get('message') if isinstance(d, dict) else None
    if not isinstance(m, dict) or m.get('role') != 'assistant':
        continue
    c = m.get('content')
    if isinstance(c, str):
        t = c
    elif isinstance(c, list):
        t = '\n'.join(b.get('text', '') for b in c if isinstance(b, dict) and b.get('type') == 'text')
    else:
        t = ''
    if t.strip():
        last = t
print('lines', n)
print(last if last is not None else 'NO ASSISTANT TEXT FOUND')
