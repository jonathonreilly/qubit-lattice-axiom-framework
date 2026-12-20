# MC102. Which scales can retain a pressure-normalized action field?

20 December 2026 UTC. Same-family working derivation on the supplied four-dimensional isotropic Wilson SU(2) model. No framework or empirical premise. The prior phase and pressure inputs and this argument await independent review.

## 1. A one-box test and a count

Use exactly one of [MC101 §1](matching101.md)'s infinite-volume phases per coupling, **before** varying the inverse spacing $m\ge\beta^3$. Keep the same phase throughout a scale comparison. Assume [MA63 §§1–3](match63.md)'s reflections, symmetries, transfers, cone and joint ergodicity. Use [MC101 (1), (2), (8) and §§4–5](matching101.md), including its placement bound for all fixed ordered lists. In particular $F_x$ is $\beta/4$ times the sum of the 24 centered plaquette defects of the unit four-cube, with probability Haar and defect one minus half trace. Write
$$
 \epsilon=\beta^{-2/3}\log(2\beta),\qquad
 D_\beta(r)=m^{-4},\qquad L=m^4 r^2\le1/\epsilon,\qquad A_x=m^4r F_x.
$$
Here $L$ is a normalization, unrelated to spatial side lengths in [GA30](activation30.md).

Tile with four-cubes of even side $b=2\lceil\beta\rceil$. Use their tangential boundary links $\mathcal T$ as in MC101. Rounding $b$ up to an even integer keeps (8) there unchanged, since the proof only needs $b$ large enough for (1) at the shifted couplings. For a block $B$ put $X_B=b^{-2}\sum_{x\in B} F_x$, summing unit cells. Let $W$ be the raw translation spectral density of $E[X_B\mid\mathcal T]$ at stride $b$, in angle coordinates with probability Haar. Put
$$
 h=b/m,\qquad U(t)=\mathop{\rm avg}_{y\in[1,3/2]^4} W(ty),\qquad
 J(t)=U(t)-U(2t),\qquad Z_m=L J(h).                              \tag{1}
$$
The **unconditioned** density of $X_B$ gives exactly the same difference $J$. The box stays away from every coordinate hyperplane.

* Along any $\beta,m\to\infty$ as above, a subsequential nontrivial ordered completion from $A$ exists **if and only if** $\limsup Z_m>0$. In that case there is positive weight on a fixed compact interval of strictly positive physical energies along a subsequence. [MC100 §4](matching100.md) gives a simple vacuum on that completion.
* For large $\beta$ outside an exceptional set of finite Lebesgue measure, for each $T>0$, with $R$ the one-step positive time transfer,
$$
 \sum_{j\ge0}\ \sup_{m\in I_j}
 \left( Z_m + \langle[A],R^{\lceil Tm\rceil}[A]\rangle\right)
 \ \le\ C_T(1+\log\beta),\quad I_j=[2^j\beta^3,2^{j+1}\beta^3).       \tag{2}
$$
Here $[A]$ is the reflected vector of the unit cell abutting the reflection plane. The same count, with a constant depending on the list and compact set, holds for the squared modulus of each fixed ordered point expectation of $A$ on compact sets of strictly ordered configurations, for nonempty lists. In particular, for any fixed positive detection threshold at a fixed buffer only $O(\log\beta)$ intervals can pass it. This allows a prescribed running to hit one such interval at every coupling.

## 2. Pressure at the tested resolution

Conditional independence of distinct interiors gives
$$
 W=W_X-E\operatorname{Var}(X_B\mid\mathcal T)
$$
where $W_X$ is the raw density of $X_B$. Indeed only the coefficient at displacement zero changes. Existence for $X_B$ follows from MA63 (1), so $W\ge0$ a.e. Subtracting the constant preserves all directional differences.

On a box of $n^4$ blocks with $n=\lfloor1/(8h)\rfloor$, apply MC101 (8) at both signs of $r$ on these blocks and zero elsewhere. The right side is $n^4 b^4/m^4\le1$. Bounding the second moment by the two exponential moments gives
$$
 r^2 b^4\int \left|\prod_{\ell=1}^4\sum_{a=0}^{n-1}e^{iaq_\ell}\right|^2
 W(q)\,dq\ \le\ C .
$$
The multiplier inside the modulus has size at least $c n^4$ for $|q|_\infty\le 4h$, by taking real parts in each sum. Hence
$$
                  L h^{-4}\int_{|q|_\infty\le4h}W(q)\,dq\le C.       \tag{3}
$$
The tilt uses the pressure scale in (1). No twice differentiable pressure is needed for (3) or the equivalence.

For the infinite sum over scales only, use that the right derivative of the infinite-volume pressure $p$ is nondecreasing with values in $[-12,0]$, by six defects per site in $[0,2]$. Its derivative $p''$ exists and is finite a.e. and has integral at most 12. Exclude the null failure set and $p''>1$. At every remaining coupling the symmetric second difference of $p$ at half-width $\beta t$ is $(p''(\beta)+o(1))\beta^2 t^2$, by integration of the right derivative. Apply MC101 (8) to $t_B=t c_B/b^2$ on any fixed finite real coefficient array and let $t\to0$. Its left side has quadratic term $\operatorname{Var}(\sum_B c_B E[X_B\mid\mathcal T])/2$ times $t^2$. The right side is bounded to this order by $C(1+\beta^2)t^2\sum c_B^2$. Thus $W\le C(1+\beta^2)$ a.e., by extension to complex coefficients and density of trigonometric polynomials. This crude bound suffices. Singular pressure points are left in the equivalence.

## 3. Comparing the angular boxes

All four block midplane parities of $X_B$ are positive. For any coordinate angle $u$ and the other angles $p'$, [MA63 (3)–(4)](match63.md) or [FA97b §1](faces97b.md) gives the difference
$$
 W(u,p')-W(v,p')=2(\cos u-\cos v)
 \int\frac{1-\lambda^2}{d_\lambda(u)d_\lambda(v)}\,d\nu_{p'}(\lambda),
 \qquad d_\lambda(u)=(1-\lambda)^2+2\lambda(1-\cos u).                \tag{4}
$$
Here $dp'\,d\nu_{p'}$ is the reflected joint spectral measure of $[X_B]$ with $\lambda=R^b$ in that direction. On the joint support $|p'|_\infty\le4s$ with $s=-\log\lambda$, allowing $s=\infty$. This follows from the one-step cone and reduction modulo $2\pi$. In particular $W$ is even and nonincreasing in each absolute angle. The time-side estimate below uses the **undifferenced positive** spectral measure in (4).

For $0<\rho\le1$, $M\ge4$, $Mh\le1$, for a.e. angles with $|q|_\infty\ge\rho h$, $|q'|_\infty\le Mh$, we claim
$$
                W(q)-W(q')\ \le\ C(\rho^{-2}+M^8)J(h).              \tag{5}
$$
Take $a_i=h y_i$, $z_i=2a_i$, $1\le y_i\le3/2$. Write $\Delta(u,v)$ for the nonnegative difference in (4) at a fixed choice of the other coordinates, $0\le u\le v$. For $u\in[\rho h,a_i]$,
$$
 \Delta(u,a_i)\le C\rho^{-2}\Delta(a_i,z_i).
$$
The ratio of the cosine differences is bounded, and $d_\lambda(z_i)/d_\lambda(u)\le C\rho^{-2}$. When another transverse coordinate has modulus at least $h$, one can allow $u=0$ with an absolute constant, since $s\ge h/4$ on the fiber. In the other direction for $z_i\le v\le Mh$,
$$
 \Delta(z_i,v)\le C M^2\Delta(a_i,z_i)
$$
by the cosine ratio and $d_\lambda(a_i)\le d_\lambda(v)$.

For the upper value first decrease each absolute coordinate of $q$ to at most $a_i$. Raise those coordinates to $a_i$ one at a time, starting at one originally at least $\rho h$. At each step the loss is at most the stated factor times the value **after** that step minus $W(z)$, because the vector with the current coordinate at $z_i$ is still coordinatewise at most $z$. Only the first step needs $\rho^{-2}$. This bounds $W(q)-W(z)$ by $C\rho^{-2}(W(a)-W(z))$. For the lower value first increase all coordinates of $|q'|$ to at least $z_i$. Reduce them in turn to $z_i$, using the last comparison with reference upper value $W(a)$. This bounds $W(a)-W(q')$ by $C M^8(W(a)-W(z))$. Add and average in $y$. All intermediate fiber identities hold a.e. by Fubini since the transverse variables are selected independently by coordinate and the fiber formula is continuous off zero. This also permits the comparison when $q'=2q$ by the two separate bounds with reference values. This proves (5).

## 4. All low bands and a converse

Write $\mu_X$ for the reflected measure of $[X_B]$ in $s$ and $\mu_F$ for that of $[F]$ in lattice energy $E=-\log R$. In the fine joint spectral representation of $[F]$ with spatial momentum $p$, the block sum has multiplier
$$
 b^{-2}\left(\sum_{n=0}^{b-1}e^{-nE}\right)
        \prod_{\ell=1}^3\sum_{n=0}^{b-1}e^{in p_\ell}.
$$
Its modulus is at most $b^2$ and at least $c b^2$ on $bE\le\eta$ for an absolute small $\eta>0$, by $|p|_\infty\le4E$. Thus on this interval $\mu_X$ is comparable within absolute constants to $b^4$ times the pushforward of $\mu_F$ by $s=bE$. Both centered vectors have no zero atom by MA63 (2).

Let $0<k\le\eta$, decreasing $\eta$ so $8\eta<1$. In (4) take $u\in[k,3k/2]$, $v=2u$, and integrate over $|p'|_\infty\le4k$. The kernel including the cosine difference is at least $c/k$ on $k/2<s\le k$, and this spatial box covers that band by the cone. Divide the spatial integral by $k^3$ and average over $u$. Applying (5) with $\rho=\min(1,k/h)$ and $M=8\max(1,k/h)$ gives
$$
 k^{-4}\mu_X((k/2,k])\le
 C\left((h/k)^2+(k/h)^8\right)J(h).                                 \tag{6}
$$
Use the dyadic bands $k=\eta 2^{-i}$, $i\ge0$. Multiplying by $(k/h)^4e^{-T k/(2h)}$ leaves a summable geometric series for $k\le h$ and an exponentially summable series above it. Since $m^4/b^4=h^{-4}$ this gives
$$
 \langle[A],R^{\lceil Tm\rceil}[A]\rangle
   \le C_T Z_m + C\,m^4\beta^2\epsilon^{-1}e^{-\eta Tm/b}.            \tag{7}
$$
For $bE>\eta$ we used $\|F\|_\infty\le C\beta$. The remainder tends to zero and its dyadic suprema are summable uniformly for $m\ge\beta^3$. The sum at $k<h$ retains arbitrarily small overlaps at arbitrarily low energies.

Conversely expand $W(hy)-W(2hy)$ one coordinate at a time. By symmetry every direction has the same $\mu_X$. Each transverse angle has modulus in $[h,3h]$, hence $s\ge h/4$. At $h/4\le s\le Kh$ the kernel in (4) is at most $C/h$. Averaging the transverse coordinates costs at most $Ch^{-3}$. For $s>Kh$, $K\ge 2$ fixed and $Kh\le 1$, compare the kernel of $\Delta(u,2u)$ with that of $\Delta(u,\pi)$ for $h\le u\le3h/2$. Their ratio is at most
$$
 C h^2\, d_\lambda(\pi)/d_\lambda(2u)\le C/K^2
$$
since $1-\lambda\ge c Kh$. The nonnegative continuous fiber value at $\pi$ allows $\Delta(u,\pi)\le W(u,p')$. Its average costs at most $C/L$ by (3). Consequently
$$
 Z_m\le C L h^{-4}\mu_X([h/4,Kh])+ C/K^2
      \le C (m^4 r)^2\mu_F([1/(4m),K/m])+ C/K^2.                     \tag{8}
$$
If $\limsup Z_m>0$, choose a finite $K$ first, then extract a subsequence. The indicated compact positive band has positive weight, giving positive return at every fixed $T>0$. By MC100 §4 this supplies a nonzero centered vector on a common ordered subsequence.

If $Z_m\to0$, (7) kills every fixed positive-buffer single insertion. Cut any strictly ordered correlation between its first and second insertions halfway through that gap. Its squared modulus is at most the first reflected squared norm times the remaining reflected squared norm. The latter is bounded on compact ordered sets by MC101 §5. The first is bounded by (7) with any fixed positive $T$ strictly below the minimum gap, allowing lattice rounding and the one-cell offset. The one-point mean is zero. This applies to concatenated reflected words as well, so every centered vector in this completion vanishes. No exchange of the physical long-time and cutoff limits is involved.

## 5. Summing over scales

Write $h_j=b/(2^j\beta^3)$ and $U_j=U(h_j)$, allowing $j=-1$. The sequence $U_j$ is nondecreasing. Throughout $I_j$, $J(h)\le U_{j+1}-U_{j-1}$ and $L U_{j+1}\le C$ by (3), since $h/2\le h_{j+1}\le h$. Thus
$$
 \sup_{I_j} Z_m
 \le C\frac{U_{j+1}-U_{j-1}}{\epsilon+U_{j+1}}
 \le C\log\frac{\epsilon+U_{j+1}}{\epsilon+U_{j-1}}.                 \tag{9}
$$
The sum through any finite $j$ is valid even at a pressure corner. At the other couplings specified in §2, $U_\infty\le C(1+\beta^2)$. Summing by parity gives (2) using (7). The first-factor cut proves the stated ordered extension.

For example, if $0<\alpha_0<\alpha_1$ are fixed, the integral in $\alpha\in[\alpha_0,\alpha_1]$ of the return at $m=e^{\alpha\beta}$ is at most $C_T(\log\beta)/\beta$. Each interval occupies length at most $(\log 2)/\beta$ in $\alpha$. The same estimate holds after taking a supremum over bounded additive changes in $\log m$, with a constant depending on that bound. Along any lacunary sequence of allowed couplings this implies collapse of the ordered space for almost every slope, by summability at countably many positive rational buffers and the first-factor cut. This does not select or exclude a particular calibration.

## 6. Controls and next decision

* Independent centered cells have constant density and $J=0$. The first nonoverlapping return is zero. Replacing the difference by $U$ alone can give a false positive.
* In four continuum Euclidean dimensions the comparison density $1/(M^2+|q|^2)$ gives strict positive contrast on the box in (1) at fixed scale for $M>0$ and $M=0$. The time spectrum at spatial momentum $p$ has energy $\sqrt{M^2+|p|^2}$ with weight $1/(2\sqrt{M^2+|p|^2})$. Thus matching can pass with either edge. These are tests of the contrast, with no claim about Wilson pressure.
* A comparison spectrum with one level at energy 1 and one at $g\in(0,1)$ with weight $\xi>0$ gives return $e^{-T}+\xi e^{-gT}$. The smaller energy controls the tail however small fixed $\xi$ is. Taking $\xi\to0$ first loses that term. If the extra level lies in an independent factor invisible to every word, adding it can cost at most $\log 2$ in log heat even for $g\to0$. The added factor is outside the completion tested here. The full massless Bose example of [GA30, Limits](activation30.md) violates its logarithmic-period heat bound.
* For a prospective running, test the **one** pressure-weighted difference (1) on that running. A lower bound there would establish a surviving ordered action sector under these hypotheses. For a positive edge on that sector [MC101 §5](matching101.md) still needs the phase comparison and [MC98 (3)](matching98.md) at the same coupling and spacing on auxiliary boxes. GA30 alone does not give this comparison. Identification with the intended total space and absence of further vacua there remain open.

**Reading and scope.** Compared [S18, Fourier monotonicity](coarse18.md), [MA63 (3)–(4)](match63.md), [FA97b (2)–(3)](faces97b.md), MC98, MC100, MC101 and GA30. Searches of default-branch files for Wilson susceptibility with dyadic scales and Wilson reflection positivity with frequency, and open PRs for Wilson susceptibility, returned no hits. No priority inference. Ben Krause and Yu-Chen Sun, [Quantitative Convergence for Sparse Ergodic Averages in $L^1$, v2, Theorem 1.4 and Proposition 3.2, pp. 4, 9–12](https://arxiv.org/pdf/2504.12510#page=9), count oscillations at lacunary times for powers with exponent between 1 and $7/6$. Their convolution reduction requires an $\ell^2$ estimate, sparse support and diagonal plus regular remainder in a reflected convolution. The distant-block step on p. 12 subtracts the kernel at the block endpoint using mean zero. Here a block conditional variance is instead an exact constant in frequency. The tested transfer of the method is to count changes between scales after this subtraction. Equation (9) uses positivity to charge a relative change, since the normalization varies between scales. No sparse ergodic theorem applies.


## 7. A failed weakening and exact checks

Dropping the cone from (5) fails even with (4) along every axis. Take the product density
$$
 W_t(q)=\prod_{i=1}^4(t+1-\cos q_i)^{-1},\quad t>0.
$$
Each factor is proportional to the Poisson kernel with $\lambda+\lambda^{-1}=2(1+t)$, $0<\lambda<1$. Its positive spectral rate is independent of the transverse momenta, violating the cone as $t\downarrow0$. At fixed small $h$ the box contrast remains bounded. On a strip with first angle in $[h,3h/2]$ and the other three bounded by $\sqrt t$, the density grows at least as $c_h t^{-3}$. Subtracting the density on $[2h,3h]^4$ leaves divergence on sets of positive measure with $\rho=1$, $M=4$. This is a different field.

The following Python 3 replay uses exact rational arithmetic. A direct covariance sum detects a one-block shift, the Poisson density tests the factor in (4), and the final test evaluates the missing-cone control at one point. Executed with output `block offset, kernel identity, cone deletion`. It does not check the Wilson phase inputs.

```python
from fractions import Fraction as Q
from itertools import product

def d(l, x):
    return 1 - 2*l*x + l*l

def K(l, x):
    return (x-l)/d(l,x)

# Direct time sums for a stationary chain with covariance a^|n|.
for a in [Q(1,3), Q(7,8)]:
    for b in [2, 4, 8]:
        z = sum(a**i for i in range(b))
        for n in range(1,5):
            v = sum(a**abs(b*n+i-j) for i,j in product(range(b),repeat=2))
            assert v == a*(a**b)**(n-1)*z*z
            assert v != a*(a**b)**n*z*z

# Rational cosines of u, 2u, 4u. Compare (4) with the full Poisson kernel.
p = Q(1,128)
x = (1-p*p)/(1+p*p)
y = 2*x*x-1
z = 2*y*y-1
for l in [Q(0), Q(1,3), Q(7,8), Q(255,256)]:
    for u,v in [(x,y),(y,z),(x,z)]:
        diff = 2*(u-v)*(1-l*l)/(d(l,u)*d(l,v))
        assert diff == 2*(K(l,u)-K(l,v)) > 0
        assert (1-l*l)*(1/d(l,u)-1/d(l,v)) == l*diff

# A separable field drops the cone. A fixed bound for (5) must fail.
def w(t, q):
    den = Q(1)
    for c in q:
        den *= t+1-c
    return 1/den

t = (1-x)/2**20
spread = w(t,[x,1,1,1])-w(t,[y]*4)
assert spread > 2**50*w(t,[x]*4)
print("block offset, kernel identity, cone deletion")
```

