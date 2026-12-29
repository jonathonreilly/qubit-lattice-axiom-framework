# Three spatial readings of a single shift

29 December 2026 UTC. Working argument on [HC262 §1](half262.md), [UF255 (1)–(4)](fold255.md) and [WV256 (1)–(2), §2](window256.md). Finite geometry and control checks below. No empirical or framework input. The compact heat and the signed shift lower on the tuning are unproved.

## A finite upper on the ordinary Wilson law

Use the isotropic Wilson SU(2) law of HC262, probability Haar and cost $\beta(1-\mathrm{Tr}U_p/2)$ per positive face. Use the same $0<\beta<\infty$ in all comparisons. Take integer $N\ge2$, $N^3\mid s$, $t\ge4$, $s/N\ge4$. For $a_i$ coprime to $N$ define
$$
 z=s(a_1/N,a_2/N^2,a_3/N^3),\qquad
 d_z=\frac{\mathrm{Tr}\,U_z T_s^t}{\mathrm{Tr}\,T_s^t},
 \qquad G_t(s)=\log\mathrm{Tr}(T_s/\lambda_s)^t .
$$
Here $U_z$ is translation, and $T_s$ the full ordinary transfer on the $s$ cube with both spatial half weights and integrated time links. Positivity of the shifted integral and the positive trace bound give $0<d_z\le1$. Let $I$ denote the raw partition with indicated side lengths, $p_n$ log partition per site on the $n^4$ cube, $P_\infty$ bulk pressure at this coupling. Then
$$
 \boxed{d_z I(t,s,s,s)\le I(N^3t,s/N,s/N,s/N),\qquad
 G_t(s)\le -\log d_z+ts^3(p_n-P_\infty)}
 \qquad(4\le n\le\min(N^3t,s/N)).                                  \tag{1}
$$

Indeed the shifted periods are the three spatial periods and $(t,z)$. In direction one the period lattice projects to $(s/N)\mathbb Z$. In the kernel of this projection the time coefficient must be a multiple of $N$ by coprimality. Thus the remaining periods are the untouched two spatial periods and $(Nt,sa_2/N,sa_3/N^2)$ in the remaining coordinates. A period with first component $s/N$ differs from the pure first-axis period by a translation on this residual quotient. Drop this translation and retain the pure first-axis period. This increases the integral weakly. The transfer used for this drop exists on the skew spatial quotient itself. Spatial half weights are positive multiplication operators. The middle factor is the product kernel of temporal plaquettes with vertex averaging, positive semidefinite by the tensor Gram expansion of the quaternion exponential as in CR141 §1. Translation permutes the spatial vertices and links, preserving the action and Haar measure. Hence the absolute translated trace is bounded by the plain trace. All periods have unchanged local plaquette structure as the nonzero residual time steps are at least four and the spatial steps at least four.

Read direction two, dropping a translation in exactly the same manner. The two unused coordinates now have generator $(N^2t,sa_3/N)$. Direction three finishes the first inequality. The volume has stayed $V=ts^3$. By rectangular pressure monotonicity the right side is at most $e^{Vp_n}$. On the left $\log I(t,s,s,s)=ts^3P_s+G_t(s)$ with $P_s=s^{-3}\log\lambda_s\ge P_\infty$. This proves (1). Using a nonprimitive numerator, for example $a_1=0$, can change the first step to $s$ and removes the claimed factor of $N$ in that step.

## One signed thermal quantity

For dyadic $N$ use the uniform average $\bar d$ over odd residues $a_i$ modulo $N^i$. The same (1) holds with $\bar d$ in place of $d_z$. If $k_i\in\mathbb Z/s$ are the three momentum indices with probabilities from the ordinary positive thermal trace, then
$$
 \bar d=E_t\prod_{i=1}^3
 \left(2{\bf1}_{N^i\mid k_i}-{\bf1}_{N^i/2\mid k_i}\right)>0 .       \tag{2}
$$
Subtract the even-residue Fourier sum from the full one in each coordinate. All factors matter. Uniform momentum on the three cyclic groups makes the right side zero while the unsigned divisibility event has probability $8/N^6$. There are $N^6/8$ shifted integrals. Thus replacing their maximum by their average costs at most $\log(N^6/8)$ on the log scale. The signed lower could still be exponentially small. For even $t$ and a fixed $z$, $d_z$ is the Hellinger affinity of the ordinary opposite-row density $K(X,Y)^2/I(t,s,s,s)$ with its translate in $Y$, $K=T_s^{t/2}$. For a shift of order greater than two the bounded score $2ab/(a^2+b^2)$ with $a=K(X,Y), b=K(X,U_zY)$ is unbiased under the equal mixture of the two densities by direct integration. Already the ordinary pair alone is unbiased. Indeed $(X,Y)\mapsto(U_zY,X)$ preserves product Haar and swaps $a,b$ by symmetry and simultaneous translation invariance of $K$, so both mixture components give the same expectation. No shift involution is required.

**A binary test after integrating both arcs.** Let $H=\prod_{i=1}^3\mathbb Z/N^i$ act on $Y$ by the corresponding shifts. Given $X$ and the $H$-orbit of $Y$ in the ordinary opposite-row law, choose an orbit representative $y$ and give the labels $g\in H$ posterior probabilities $\pi_g\propto K(X,gy)^2$. On nonfree orbits split uniformly over duplicate labels. This is the conditional law because the Haar reference is uniform on the orbit. Put $Q=N^6/8$ and $p_r=\sum_{g\bmod2=r}\pi_g,\ A_r=\sum_{g\bmod2=r}\sqrt{\pi_g}$ for $r\in\mathbb F_2^3$. Reveal the two relative parities $r_1+r_2,r_1+r_3$. The minimum average error in guessing the first bit is $e=E\sum_{\{r,r+\mathbf1\}}\min(p_r,p_{r+\mathbf1})$ with each unordered pair once and $\mathbf1=(1,1,1)$. Relabeling the representative merely permutes these pairs. Then
$$
       2e/Q \ \le\ \bar d
       = E\left[Q^{-1}\sum_r A_r A_{r+\mathbf1}\right]
       \ \le\ 2\sqrt{e(1-e)} .                                      \tag{2a}
$$
Indeed the conditional affinity for shift $a$ is $\sum_g\sqrt{\pi_g\pi_{g+a}}$. In the average over odd shifts each ordered opposite pair of labels occurs once. Use $\sqrt{p_r}\le A_r\le\sqrt{Qp_r}$, then bound each geometric mean below by the smaller weight and apply Cauchy to the lists of smaller and larger weights over pairs and orbits. Thus the log test below is equivalent at power accuracy to a lower on one Bayes error. In particular $e\ge\exp(-S^{\delta+o(1)})$ suffices since $Q$ is polynomial in $S$. The test demands no constant error floor.

## Conditional use for the physical edge and vacuum

Suppose WV256 (1) at dyadic $b,m$ with $A=b/m\to\infty$. Set $n=Jb$ and fix $C_*>0$. Take $N$ the smallest power of two at least $(J A/(C_*\log A))^{1/3}$, $s=Nn$, $S=s/m$, $t=2\lfloor C_*m\log S/2\rfloor$. Eventually $N^2\le b$ so $N^3\mid s$ and $16\mid s$. Also $\log S/\log A\to4/3$ and $1\le N^3t/n\le12$ eventually. WV256 §2 gives $n^4(p_n-P_\infty)\le15\log K$, whence
$$
             G_t(s)\le -\log\bar d +180\log K .                       \tag{3}
$$
In particular if $-\log\bar d\le S^{\delta+o(1)}$, $0\le\delta<3$, $m\ge S^{\delta+\epsilon}$ for fixed $\epsilon>0$, this supplies WV256 (9) at $s'=s$, $B=t$ because $b=o(s)$. For example dyadic $A$ of order $\log m$ meets the size restriction for every fixed $\delta$. On the other hypotheses of WV256 and UF255 this gives simplicity and edge at least $(3-\delta)/C_*$ on a common total matched bounded completion with constants, including the larger stationary cylinders there. The compact test supplies the vacuum comparison separately. No conclusion follows here for every cutoff eigenvector missing from this completion.

## Controls and search

Take the zero-deleted Gaussian spatial lattice oscillators of even total occupation with $q_j=\exp[-2t\,\mathrm{arsinh}(\sqrt{\sum_i\sin^2(\pi j_i/s)})]$, $j\ne0$. For a pair $\pm j$ of distinct momenta let $\theta=2\pi j\cdot z/s$. The translated traces without and with the total parity insertion, normalized by the full unprojected ordinary trace, have factors
$$
        \frac{(1-q_j)^2}{1\mp 2q_j\cos\theta+q_j^2}.
$$
Both factors lie in $(0,1]$, as do the single geometric factors at self-inverse momenta. Add the two products and divide by one plus the unshifted parity mean, which is positive. For $R=\lfloor s/t\rfloor$ take $1\le j_i\le R$. These give distinct pairs and $q_j\ge e^{-2\pi\sqrt3}$. At every fixed $j_2,j_3$ a constant fraction of $j_1$ have $|\cos\theta|\le1/2$, uniformly in the chosen residues, since $a_1$ is a unit and $R/N\to\infty$. Each of these factors is at most $1-c$ with a fixed $c>0$ in both products. Thus
$$
              -\log\bar d\ge c'(s/t)^3-\log2
                         \gtrsim (S/\log S)^3 .
$$
This violates every stated power saving. The proof tolerates a fixed positive multiplier on every massless energy. For a gapped comparison add $h/m$, $h>0$, to each energy. Each translated factor without the parity insertion costs at most $C q_j e^{-ht/m}$ on the log scale for large $m$. The lattice dispersion is bounded below by $c|j|/s$ on centered representatives, so the unshifted sum of $q_j$ is $O((s/t)^3)$. Keeping just this positive product gives $-\log\bar d\le\log2+O(e^{-ht/m}(s/t)^3)$, which has a power saving. An independent static translation-invariant sign changes no $d_z$, doubles every ordinary normalized heat, and fails the compact $K<2$ comparison. These are controls on the test, without assuming Wilson crossing for a projected Gaussian theory.

Search on 29 December 2026 UTC at branch 5e358a0d and main de138ed5. Main and open PR queries for “Korobov lattice rules”, “mixed radix lattice gauge” and “Wilson shifted momentum pressure” gave no matches. Compared HC262, UF255 §2, CR141 §1 and WV256. Leonardo Giusti and Harvey B. Meyer [§II (4)–(6)](https://arxiv.org/pdf/1011.2727#page=2) express the thermal translation characteristic function by a shifted path integral. No thermodynamic Ward identity is imported. Compare Hardeep S. Gill and Christiane Lemieux [§2 (2)–(3)](https://www.math.uwaterloo.ca/~clemieux/papers/jcomp2.pdf#page=3) on rank-one quadrature rules. At unit numerators the reversed generator here is $(1,N,N^2)$ modulo $N^3$. Its last two components are deliberately nonunits so the usual distinct-coordinate condition fails. No discrepancy or integration error theorem is used.

**Decision.** Test the positive signed remainder in (2) on the same tuning, for example through the ordinary half-arc score above. An unsigned lower on the divisibility event cannot replace it. Neither this lower, the auxiliary compact heat test, the interacting total match nor a physical edge on that tuning has been proved.

## Reproducible finite controls

Run with Python 3.9 or later. Projected lattice indices use maximal minors independently of the stepwise basis argument. The zero first numerator breaks the predicted lengths. The Fourier test keeps signs exactly. The circulant matrix has a positive spectrum by strict diagonal dominance. These checks concern the finite claims, with no numerical premise about Wilson scaling.

```python
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

def det(rows):
    if not rows:
        return 1
    return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in rows[1:]])
               for i,x in enumerate(rows[0]))

def projection_steps(n, s, t, numerators):
    # Index of the projected period lattice by maximal minors
    rows = [[s*a//n**(i+1)] + [s*int(i==j) for j in range(3)]
            for i,a in enumerate(numerators)] + [[t,0,0,0]]
    indices = [1]
    for k in range(1,5):
        minors = [det([[r[i] for i in col] for r in rows[:k]])
                  for col in combinations(range(4), k)]
        indices.append(gcd(*minors))
    return [y//x for x,y in zip(indices, indices[1:])]

for n in (2,3,4):
    s,t = 4*n**3,6
    target = [s//n]*3+[t*n**3]
    for a in product(*[[k for k in range(n**j) if gcd(k,n)==1]
                        for j in (1,2,3)]):
        assert projection_steps(n,s,t,a)==target
    assert projection_steps(n,s,t,(0,1,1))!=target

# Sum roots exactly using x^(d/2)=-1 for powers of two
for d in (2,4,8,16,64):
    for k in range(d):
        reduced = [0]*(d//2)
        for a in range(1,d,2):
            e = a*k % d
            reduced[e%(d//2)] += 1 if e<d//2 else -1
        signed = 2*int(k%d==0)-int(k%(d//2)==0)
        assert reduced==[signed*(d//2)] + [0]*(d//2-1)
    assert any((2*int(k%d==0)-int(k%(d//2)==0))<0 for k in range(d))

# A positive symmetric, circulant half-arc kernel. The shift has order 8.
# The trace of the full arc is computed by cyclic convolution.
row = (9,2,1,1,1,1,1,2)
full = [sum(row[i]*row[(j-i)%8] for i in range(8)) for j in range(8)]
for z in (1,2,4):
    score = sum(F(a*a*2*a*row[(i+z)%8], a*a+row[(i+z)%8]**2)
                for i,a in enumerate(row))/full[0]
    assert score==F(full[z],full[0])
assert full[1]!=full[4]

# Direct average over shifts versus grouping by opposite parities.
H = list(product(range(2),range(4),range(8)))
amp = {(i,j,k): 1+3*i+2*j+k for i,j,k in H}
norm = sum(v*v for v in amp.values())
odds = [g for g in H if all(k%2 for k in g)]
direct = F(sum(amp[g]*amp[tuple((x+y)%n for x,y,n in zip(g,a,(2,4,8)))]
               for g in H for a in odds), norm*len(odds))
classes = {r:[amp[g] for g in H if tuple(x%2 for x in g)==r]
           for r in product(range(2),repeat=3)}
paired = [(v,classes[tuple(1-x for x in r)])
          for r,v in classes.items() if r[0]==0]
err = F(sum(min(sum(x*x for x in v),sum(y*y for y in w))
            for v,w in paired),norm)
assert direct==F(2*sum(sum(v)*sum(w) for v,w in paired),norm*len(odds))
assert 2*err/len(odds)<=direct and direct**2<=4*err*(1-err)

# A block of N consecutive indices winds once, even after a phase offset.
# The two arcs below have |cos| <= 1/2.
for n in (16,32,64):
    for a in (1,3,n-1):
        for offset in range(n):
            points = [(a*n*j+offset)%(n*n) for j in range(n)]
            good = sum(n*n<=6*x<=2*n*n or 4*n*n<=6*x<=5*n*n
                       for x in points)
            assert 6*good>=n
print("projection minors, exact Fourier sums, ordinary score and phase arcs agree")
```

