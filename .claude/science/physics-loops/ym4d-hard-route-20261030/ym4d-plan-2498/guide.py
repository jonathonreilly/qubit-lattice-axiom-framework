"""GUIDE only, never a proof. Test the dispatch statistics before A and B.
Fixed thresholds 1/16 and 8. Predeclared diagnostics at J=16,32,64
* for P=1 the middle fraction should equal one
* for P=t^2 the high fraction should exceed .8 at the shortest prefix and rise
* for P=exp(-t) the low fraction should exceed .8 at the shortest prefix and rise
* the last two finite samples should not be used to assert an infinite tail
"""
import math

for name, profile in [
    ("radiation", lambda t: 1.0),
    ("inverse_square_pressure", lambda t: t*t),
    ("decreasing", lambda t: math.exp(-t)),
]:
    for length in (16, 32, 64):
        values = [2*profile(2**i) - profile(2**(i+1))/8 for i in range(length)]
        counts = (sum(v < 1/16 for v in values),
                  sum(1/16 <= v <= 8 for v in values),
                  sum(8 < v for v in values))
        print(name, length, *(round(v/length, 5) for v in counts))
