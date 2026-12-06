import sys, time, json, oneloop
# usage: fixedn.py Ds n d1 d2 ...
Ds = int(sys.argv[1]); n = int(sys.argv[2])
for d in [int(x) for x in sys.argv[3:]]:
    t0 = time.time(); r = oneloop.run(d, n, Ds); r['sec'] = round(time.time()-t0, 1)
    print(json.dumps(r), flush=True)
