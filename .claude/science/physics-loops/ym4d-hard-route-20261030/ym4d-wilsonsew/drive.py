import sys, time, json, oneloop
# usage: drive.py Ds ratio d1 d2 ...  [--mu2 a,b,c]
args = sys.argv[1:]
mu2s = ()
if '--mu2' in args:
    i = args.index('--mu2'); mu2s = tuple(float(x) for x in args[i+1].split(',')); args = args[:i]
Ds = int(args[0]); ratio = int(args[1])
for d in [int(x) for x in args[2:]]:
    t0 = time.time(); r = oneloop.run(d, ratio*d, Ds, mu2s); r['sec'] = round(time.time()-t0, 1)
    print(json.dumps(r), flush=True)
