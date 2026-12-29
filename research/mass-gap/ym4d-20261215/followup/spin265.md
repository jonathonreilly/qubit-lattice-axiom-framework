# SP265. The purity after prescribing Wilson link representations

29 December 2026 UTC. Same-lineage working proof. [Finite controls](spin265.py). Use the supplied ordinary SU(2) model, [CE264 §§1–4](exchange264.md) and its inputs. No gap, vacuum selection or empirical premise.

## 1. A Fourier coefficient on a single circle

Write $Q_L=\operatorname{Tr}T^L$, with the time links integrated in $T$ and both spatial half actions included. Take $s,L\ge\beta^4$ with both periods divisible by eight as in CE264 on a spatial cube of side $s$ and a time circle of length $L$. In the full row space, let $\Pi_d$ select the isotypical summand of a chosen link indexed by SU(2) dimension $d=1,2,\ldots$. This summand has dimension $d^2$ for that link. With probability Haar and left translations $U(r)$,
$$
 \Pi_d=d\int\chi_d(r)U(r)\,dr,\qquad
 \chi_d(\exp(\theta X))=\sin(d\theta)/\sin\theta
$$
for a unit imaginary quaternion $X$. This is character orthogonality on the left regular representation. Equivalently, the degree $d-1$ spherical harmonics on the unit three-sphere have projector kernel $d\chi_d(xy^{-1})$ in probability measure. These projections commute with all row gauges. No commutation with $T$ is required.

Place $k=o(\log\beta)$ such projections on possibly different rows. The link tails must have pairwise cyclic maximum distance at least $4B$ in **spacetime**, $B=\lfloor\beta^{1/40}\rfloor$. Take their time-ordered trace with ordinary powers of $T$ in the intervening gaps, divided by $Q_L$, and call this number $W_L(\mathbf d)$. Simultaneous projections on a row commute. With $v$ from CE264 (5), put
$$
 a_0=3-v\ge1,\qquad f(y)=\sqrt{2/\pi}\,a_0^{-3/2}e^{-y^2/(2a_0)},
 \qquad w_d=d^2\beta^{-3/2}f(d/\sqrt\beta).
$$
Uniformly in all the dimensions there exist absolute $C,\gamma>0$ such that
$$
 \left|W_L(\mathbf d)\prod_i\frac{\beta^{3/2}}{d_i^2}
       -\prod_i f(d_i/\sqrt\beta)\right|\le C^k\beta^{-\gamma}.           \tag{1}
$$
In particular, for any range with $k+\sum_i d_i^2/\beta=o(\log\beta)$,
$$
                  W_L(\mathbf d)=(1+o(1))\prod_i w_{d_i}.               \tag{2}
$$
This allows all dimensions up to any fixed multiple of $\sqrt\beta$, including $d=1$. We will only use positivity for one or two rows. A general ordered product need not be a joint probability.

**Proof.** At a cut keep the incoming arc unchanged and left-rotate only the outgoing link. Inverting $r$ if necessary leaves the character integral unchanged. Write $a,b$ for the real and imaginary parts of the sum of the five outgoing face words with the weights of CE264 §3, **for one star only**. Then $a^2+|b|^2\le9$. Put
$$
 h=\beta(3-a),\quad h'(r)=\beta(3-a\operatorname{Re}r+b\cdot\operatorname{Im}r),\quad
 Y_d=\beta^{3/2}\int(\chi_d(r)/d)e^{h-h'(r)}\,dr .
$$
The scaled ordered trace in (1) is exactly $E_L\prod_iY_{d_i}$. Each factor is invariant under conjugating its own star, so the independent local frames in CE264 are allowed. The triangle inequality for the two linear functionals gives, for $0\le\theta\le\pi$,
$$
 h+h'(r)\ge6\beta(1-\cos(\theta/2))\ge(3/2)\beta(1-\cos\theta).
$$
For $0<\eta=1/400$, use $h-h'\le(1+\eta)h-\eta(h+h')$ and $|\chi_d|\le d$. The integral of the resulting angular Gaussian, with Haar radial density $(2/\pi)\sin^2\theta$, gives $|Y_d|\le C e^{(1+\eta)h}$. The part with $\theta>K\sqrt{\log\beta/\beta}$ has the additional factor $O(\beta^{-10})$ for a sufficiently large fixed $K$. The disjoint cube charge in CE264 §3 gives
$$
 E_L e^{(1+1/100)\sum_i h_i}\le C^k .
$$
This uses the original circle even when the prescribed dimensions have extremely small probabilities.

On the local coupling of CE264 §4, outside probability $O(k\beta^{-1/200})$, in the local frames $a_i=3+O(\beta^{-1}\log\beta)$ and $\sqrt\beta b_i=Z_i+O(\beta^{-1/500})$, where the reference $Z_i$ are independent three-dimensional centered Gaussians with covariance $vI$ and $|Z_i|=O(\sqrt{\log\beta})$ on this event. The coupling there only needs the disjoint boxes with central stars, and applies to the given spacetime placements. At $r=\exp(x/\sqrt\beta)$, $|x|\le K\sqrt{\log\beta}$, the exponent is
$$
       -3|x|^2/2-Z_i\cdot x+O(\beta^{-1/500}\sqrt{\log\beta}+\beta^{-1}\log^2\beta).
$$
The scaled Haar element times the normalized character is exactly
$$
  (2\pi^2)^{-1}\operatorname{sinc}(|x|/\sqrt\beta)
         \operatorname{sinc}(d_i |x|/\sqrt\beta)\,d^3x,
  \qquad \operatorname{sinc}(u)=\sin(u)/u
$$
with value one at zero for sinc. Use an **absolute** error here since the second sinc changes sign. Dropping the first sinc and replacing the exponent as above costs at most $C^k k\beta^{-1/600}$ in expectation on this event. Indeed the unrestricted reference integral of the absolute envelope in each variable is $C e^{|Z_i|^2/6}$ by completing the square. Its product has bounded $(1+1/400)$-moment to the power $k$ since $v\le2$. The reference tail after expectation is $O(C^k k\beta^{-10})$ by $a_0\ge1$ and increasing $K$. The two losses on the exceptional event are at most
$C^k(k\beta^{-1/200})^{1/401}$ by Hölder and the preceding moment margins. Thus one may take, for instance, $\gamma=10^{-6}$.

Averaging the untruncated reference integrals over the independent $Z_i$ leaves one factor
$$
 \frac1{2\pi^2}\int_{\mathbb R^3}e^{-a_0 |x|^2/2}
          \operatorname{sinc}(d|x|/\sqrt\beta)\,d^3x=f(d/\sqrt\beta).
$$
This follows by averaging a plane wave over its direction and taking the three ordinary Gaussian integrals. This proves (1). In (2) the main term after scaling is at least $\exp[-O(k+\sum_i d_i^2/\beta)]$, so the error is relative. The constants obey $\int_0^\infty y^2 f(y)\,dy=1$ and $\int_0^\infty y^2f(y)^2\,dy=c_*$ of CE264 (5).

## 2. Tails with the same normalization

For one projection, $p_d=W_L(d)$ satisfies
$$
  \sum_d p_d(d^2-1)=3\beta E_L a-\beta^2 E_L |b|^2\le9\beta .             \tag{3}
$$
In fact for the entire cyclic trace with the $k$ rotations one has
$$
 |W_L(\mathbf d)|\le C^k\prod_i d_i^2\beta^{-3/2}
                  e^{-c\,d_i\min(d_i/\beta,1)}.                         \tag{4}
$$
To see this, use $F(\boldsymbol\theta)=E_L\prod_i e^{h_i-h'_i(\exp(\theta_i X_i))}$ for arbitrary fixed unit generators. Ordinary gauges at the tails make the trace central in each argument separately. It is entire, even and $2\pi$-periodic in each angle by the finite real-field integral and continuation. With $|\theta_i|\le\pi$,
$$
 |F(\boldsymbol\theta+i\mathbf t)|\le C^k
      \prod_i e^{3\beta(\cosh t_i-1)-c\beta\theta_i^2}.
$$
Indeed continuation adds at most $3\beta(\cosh t_i-1)$ to the real exponent at each star. Then use the angular estimate in §1. In each variable $W_L$ applies the functional
$$
                   F\mapsto\frac{d}{i\pi}\int_{-\pi}^{\pi}
                     F(\theta)\sin\theta\,e^{id\theta}\,d\theta
$$
by evenness and Haar integration. Below $d=\sqrt\beta$ keep the original character bound. Above this threshold shift to $\theta+it$ with $t=\min(d/(6\beta),1/6)$. The sides cancel by periodicity. Using $\cosh t-1\le t^2$ and $|\sin(\theta+it)|\le C(|\theta|+t)$ gives the factor
$$
 C d(\beta^{-1}+t\beta^{-1/2})e^{-dt/2}
       \le C' d^2\beta^{-3/2} e^{-dt/2}.
$$
Together these yield (4). For $k=1$, $F(\theta)=\sum p_d\chi_d(\theta)/d$ by gauge invariance of the reduced link. By (4) one can differentiate twice at zero. The result for $-3F''(0)$, using rotational symmetry of $b$, is (3). In particular individual tails can be summed without taking a physical or spatial limit before the estimate.

## 3. Conditioning and the slowest mode

Put $\rho=T^M/Q_M$, $P=\operatorname{Tr}\rho^2$. Fix a separated spatial set of $k$ links as in CE264. For a nonempty set $C$ of tuples in any uniform range of (2), let $\Pi_C$ be the sum of their product projectors, $p_C=\operatorname{Tr}\rho\Pi_C$ and $r_C=\sqrt\rho\Pi_C\sqrt\rho$. For two such sets $C,D$ on the same links,
$$
 \begin{split}
  p_C&=(1+o(1))\sum_{\mathbf d\in C}\prod_i w_{d_i},\\
  \operatorname{Tr}(\rho^2\Pi_C)&=(1+o(1))Pp_C,\\
  \operatorname{Tr}(\rho\Pi_C\rho\Pi_D)&=(1+o(1))Pp_Cp_D.               \tag{5}
 \end{split}
$$
Apply (2) on the ordinary $M$ circle and the ordinary $2M$ circle, with one cut or two opposite cuts. The last two readings divide by $Q_{2M}$ before multiplying by $P=Q_{2M}/Q_M^2$. Sum the uniform relative errors against positive reference weights. In particular
$$
   \frac{\|r_C-p_C\rho\|_2^2}{p_C^2 P}=o(1),\qquad
   \operatorname{Tr}[(\Pi_C\rho\Pi_C/p_C)^2]=(1+o(1))P .               \tag{6}
$$
The norm is Hilbert–Schmidt. Expand its square and use (5). For the purity use cyclicity. This covers even the all-singlet event. It is a coherent projection onto a union. Measuring the tuple and then discarding it instead removes the off-diagonal terms in (5), giving purity $(1+o(1))P\sum_{\mathbf d\in C}p_{\mathbf d}^2/p_C^2$. A growing union of typical single-link dimensions can make that extra factor tend to zero. Selecting a tuple using other correlated observations is outside (5).

On $s=2M$, $M/m\to A_0\in(0,\infty)$ on [UV235](outside235.md), a strict limiting lower above $41/50$ on any one coherent purity in (6) suffices for [OR263 (1)](orbit263.md), including normalized survivors after every wait. The implication still needs stationary time first, then spatial volume at fixed cutoff and convergent means and translated positive-time Grams on a total matched completion with constants. A lone small eigenvalue of the thermal density can have little Hilbert–Schmidt leverage. Equation (6) alone gives no operator bound on arbitrarily selected subspaces. Neither a purity lower nor the interacting identification follows from the local expansion.

## 4. An obstruction to combining erasures

For any integer $t\ge1$ set $N=2t+1$ and take a prime $q>N$. For $a=0,1$ let $u_a$ be the normalized uniform positive sum of basis words $(p(1),\ldots,p(N))$ over polynomials in $\mathbb F_q$ of degree at most $t$ with $p(0)=a$. The two sums are disjoint. For any set $S$ of at most $t$ sites,
$$
       \operatorname{Tr}_{S^c}|u_a\rangle\langle u_b|
             =\mathbf1_{a=b}I_S/q^{|S|}.                                \tag{7}
$$
Indeed agreement on the complement forces equal polynomials by interpolation at $t+1$ points. On $S$, prescribing values in addition to $p(0)$ gives exactly $q^{t-|S|}$ choices by the Vandermonde rank. Thus **every** local operator on any such $S$ compresses to a scalar on the code. The complements can all carry the encoded bit and any two of them intersect.

Let $H$ project onto the two-dimensional code and $u_+=(u_0+u_1)/\sqrt2$. Use $R=\lambda H+(1-\lambda)|u_+\rangle\langle u_+|$, $\lambda=e^{-1/m^2}$. This transfer is positive semidefinite, entrywise nonnegative and strictly positive between occupied words. Its Perron eigenvalue is simple. With $M/m\to A_0$ the physical gap $m(-\log\lambda)$ tends to zero and the purity $(1+\lambda^{2M})/(1+\lambda^M)^2$ tends to $1/2$. The same code with $\lambda=0$ gives purity one and identical local data. For either transfer and any nonzero local projection $\Pi$ on $S$, $\sqrt\rho\Pi\sqrt\rho=(\operatorname{Tr}_S\Pi/q^{|S|})\rho$ exactly. Tensoring this control with another model preserves that model's representation probabilities when projectors ignore the extra registers. Each normalized projected purity acquires the full extra factor. Taking two independent fields squares purities. Repeating the same projection on the same state instead gives $\Pi^2=\Pi$. These are finite algebraic controls. The code transfer is nonlocal and gives no counterexample to Wilson locality or its crossed pressure inequalities.

## Readings

* Main code search “Wilson Casimir cutoff purity” and open PR search “Wilson Casimir cutoff” returned no matches. Pasquale Calabrese, Jérôme Dubail and Sara Murciano, [§§4.3, 5, equations (5.7)–(5.12)](https://arxiv.org/pdf/2106.15946#page=19), obtain dimension-squared Gaussian weights in a Wess–Zumino–Witten calculation with center saddles. Here the action estimate in §1 suppresses the second center and the sinc is kept uniformly inside the integral. No WZW asymptotic enters.
* Richard Cleve, Daniel Gottesman and Hoi-Kwong Lo, [polynomial encoding (5), proof of Theorem 5](https://arxiv.org/pdf/quant-ph/9901025#page=3), fix the highest coefficient. In (7) the constant is fixed and the evaluation points are nonzero. Compare OpenAI's [abelian code cuts, lines 6991–7088](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7088). The two affine cosets have the same cut ranks. The additional complement interpolation in (7) also kills all local transition matrices between them.
* OpenAI's [activation for powers, lines 5813–5876](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L5813-L5876) charges the choices of rare positions and takes scale limits on common profiles. Here the absolute error is first uniform in the prescribed tuple. Only then do we sum over a union with positive weights. Separately, the December Alpöge–Anonymous–Claude [M62381, lines 116–186](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L116-L186) absorbs logarithmic powers in the slack of a square-scale bound. In (2) both the number of insertions and the squared frequencies spend the same power margin. Unofficial mirror as in [the source record](reading-alpoge.md), without a Lean replay or archive comparison. No number-theoretic assertion enters.
