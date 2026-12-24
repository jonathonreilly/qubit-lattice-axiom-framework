import sys
p = "work/section3-v7.md"
s = open(p, encoding="utf-8").read()
def rep(old, new):
    global s
    n = s.count(old)
    if n != 1:
        print("count", n, "for:", old[:90]); sys.exit(1)
    s = s.replace(old, new)
rep("*The inequality behind it (AV.1).* Divide the spatial torus into n equal cells with even sides, and let A_i be operators on the links strictly inside one cell with sum_i A_i A_i* <= 1.",
    "*The inequality behind it (AV.1).* Divide the spatial torus into n equal cells, an even number in each direction, and let A_i be operators on the links strictly inside one cell with sum_i A_i A_i* <= 1.")
rep("So a local operation that\ndoes not lower the entropy and creates an excitation of energy below 1/r forces a pressure.",
    "Read (ARGUED): a local operation that\ndoes not lower the entropy and creates an excitation of energy below 1/r forces a pressure at temperature 1/r.")
rep("So the crux of the brief implies (P): if Phi(D) <= 1/100 at one physical size for all small a, then F(t;t^3) falls to zero exponentially along t = 2^k D, and Lemma B with P = t gives (P).",
    "So the crux of the brief implies (P): if Phi(D) <= 1/100 at one physical size for all small a (at the couplings of the construction), then Phi(2D) <= 70 Phi(D)^2 makes F(t;t^3) fall to zero exponentially along t = 2^k D, and Lemma B with P = t gives (P).")
open(p, "w", encoding="utf-8").write(s)
print("ok")
