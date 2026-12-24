# Referee F.  Corollary C, outer levels: check of the Cauchy-Schwarz step and of the exponent count on random matrices.
#  sum_{i in O} e^{-(P-t')E_i}(X_t)_ii <= (sum_{i in O} e^{-P E_i})^{1/2} (Tr T^{P-2t'-2s} Y^2)^{1/2},  Y = T^{s/2} X_t T^{s/2},  X_t = A* T^t A,
#  Tr T^{P-2t'-2s} Y^2 = Tr T^{P-2t'-s} X_t T^s X_t   (total time P-2t'-s + t' + s + t' = P: insertions at 0, t, t+s, 2t+s).
# And the boost: the plane {k0 cosh(th) - k1 sinh(th) = E} meets {k0 = E} at k1 = E tanh(th/2).
import math, random
random.seed(5)
mx = 0.0; md = 0.0
for it in range(3000):
    n = random.randint(2, 9)
    E = [0.0]+sorted(random.uniform(0, 3)*random.choice((.05, 1, 3)) for _ in range(n-1))
    A = [[random.gauss(0, 1)*math.exp(-random.uniform(0, 4)) for _ in range(n)] for _ in range(n)]
    t = random.uniform(0.1, 2); tp = t+random.uniform(0, .3); s = random.uniform(.05, 2); P = 2*tp+2*s+random.uniform(0, 5)
    X = [[sum(A[k][i]*math.exp(-t*E[k])*A[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    Y = [[math.exp(-s*(E[i]+E[j])/2)*X[i][j] for j in range(n)] for i in range(n)]
    tr1 = sum(math.exp(-(P-2*tp-2*s)*E[i])*sum(Y[i][j]*Y[j][i] for j in range(n)) for i in range(n))
    tr2 = sum(math.exp(-(P-2*tp-s)*E[i])*X[i][j]*math.exp(-s*E[j])*X[j][i] for i in range(n) for j in range(n))
    md = max(md, abs(tr1-tr2)/tr2)
    O = [i for i in range(n) if random.random() < .6]
    if not O: continue
    l = sum(math.exp(-(P-tp)*E[i])*X[i][i] for i in O)
    r = math.sqrt(sum(math.exp(-P*E[i]) for i in O)*tr1)
    mx = max(mx, l/r)
print('outer levels: max left/right = %.6f (must be <= 1); trace identity, max relative error %.1e' % (mx, md))
w = 0.0
for it in range(10000):
    E = random.uniform(.1, 5); th = random.uniform(-3, 3)
    w = max(w, abs(E*math.cosh(th)-E*math.tanh(th/2)*math.sinh(th)-E)/(E*math.cosh(th)))
print('boost: max relative error of E cosh(th) - E tanh(th/2) sinh(th) = E : %.1e' % w)
