# The cost of waiting after a small stress measurement

Research note on the gap, based on ffcbeae54. Conditional support.
The new estimate concerns the excited states in [row 2576, §8](plan-2569-P-astra63.md).
The iteration is checked in [HeatDelay.lean](../lean/heat/HeatDelay.lean).
The analytic estimates below are hand proofs. No independent reviewer has checked this note.

## Claim and scope

In the notation of 2576, take one fixed phase, \(W=\partial_2 T_{03}-\partial_3 T_{02}\),
\(y=t^5\|e^{-tH}W(0)\Omega\|>0\). Measure lengths in units of \(t\).
Write \(F(x)=t^5W(tx)\) and use \(H\) below for the rescaled Hamiltonian.
Suppose \(\|P_u F(0)P_u\|\le M(1+u)^d\) for all \(u>0\), where
\(P_u=1_{[0,u]}(H)\), \(M\ge y\) and \(d\) is fixed. For example use the
envelope from 2576 (6.1), enlarged by a fixed constant.
Write \(A=1+\log(M/y)\). With the local hypotheses below I get
\[
    \|e^{-sH}F(0)e^{-sH}\| \le C y
    \quad\text{for}\quad \log s\ge C' A^{1/3}.                   \tag{1}
\]
Constants can depend on d and fixed test functions. They do not depend on the
two readings, the physical spacing or the length of an array.
The square root in 2576 (8.1) becomes a cube root. This estimate does
not supply a small reading. It does not assume a Yang–Mills gap.

Use the positive energy cone, unitary translations \(U(b,X)\) with
time factor \(e^{ibH}\), a simple vacuum, spatial clustering and the
locality and smooth-domain hypotheses in 2576 §5.1. We need the domain preserved by the fields, products and the
smoothed inverse below. In particular we use the inverse argument of
[VT Lemma 1](opus56-free-e.md) and its spatial extension in
[CCLIII.2](../ym4d-method-transfer-astra63/transfer.md), as inputs.
These are assumptions on a continuum representation. I have not rebuilt
them from the Wilson measure. The same estimate works for any Hermitian
field with these properties and the same dimensionless bounds.

## A local test over a sphere

As in 2576 (8.3), smear \(F\) in real time at spatial zero with a fixed
Gaussian cut off smoothly at \(r_0=K\sqrt A\), equal to the Gaussian through
\(r_0/2\), and normalize to unit integral. Write \(V\) for this Hermitian
smear and \(g\) for its density. We use
\[
  \|VP_1\|\le C M,\quad \|V\Omega\|\le C y,\quad
                \int |b|g(b)\,db\le C.                            \tag{2}
\]
Indeed between unit energy shells j,k, integrating by parts N times after
extracting the central phase gives the bound
\(C_N M (2+j+k)^d(1+|j-k|)^{-N}\) times the sum of the first N derivative
norms in \(L^1\), including order zero. The residual generators have norm at
most one. Sum the output for inputs through one with \(N>d+2\).
The cutoff changes these derivative norms of the test by at most
\(C_N e^{-2A}\) in the norm of the difference, taking K large. The uncut
Gaussian multiplier on positive energy is at most \(C e^{-E}\).
This gives (2) since \(M e^{-2A}\le y\).

For \(r\ge4r_0\), take a product probability density \(p_r\) in spacetime
supported in \(|b|+|X|<r/2\), bounded below by \(c/r^4\) on the ball of
radius \(r/8\) in that norm. Use a flat exponential bump in time as in VT.
With translated operators \(V_x=U(x)VU(x)^*\), put
\[
 R=(1+\lambda\int V_x^2 p_r(x)\,dx)^{-1},\quad D=1-R,\qquad
                         \lambda=c_0/y^2 .
\]
By the stated inverse input, \(0\le D\le1\), D is local within radius r,
and \(\omega(D)\le\lambda\|V\Omega\|^2\le1/32\) for fixed small \(c_0\).
For any unit \(\zeta,\psi\), \(\psi\in P_1\mathcal H\),
\[
   r^{-4}\int_{|b|+|X|\le r/8}
       |\langle R\zeta,U(b,X)V\psi\rangle|^2\,db\,dX\le C y^2 .  \tag{3}
\]
Move the translated field to the left, use Schwarz and
\(\int\|V_x R\zeta\|^2p_r(x)\,dx=\langle\zeta,(R-R^2)\zeta\rangle/\lambda\).
Approximation of the bra from the domain suffices.

For any unit \(\eta\) of finite mean energy E and \(s\ge r\), some
\(|b|\le2s,\ |X|\le 2s\) obey
\[
 \langle U(b,X)\eta,D U(b,X)\eta\rangle
                     \le 1/32+C r\sqrt{E/s}.                     \tag{4}
\]
Here is the scaling argument, following VT Lemma 2. Average D with a
smooth spacetime probability of radius \(r/16\), then translate in space.
Let p be its expectation in \(\eta\). On a grid of spacing \(4r\) the
averaged operators \(D_i\) commute at different sites, including after
small displacements. For \(L=H\pm P_j\ge0\) the commutators \(B_i=i[L,D_i]\)
are bounded by \(C/r\) by differentiating the smear. Conjugating L by
\(\prod_i e^{ia_iD_i}\) on a finite grid adds the linear terms \(a_i B_i\)
with error bounded by \((C/r)\sum a_i^2\), by integrating conjugations of
\(B_i\) and using commutation at distinct sites. Choose each \(a_i\)
opposite to \(\langle B_i\rangle\) with magnitude \(r|\langle B_i\rangle|/(2C)\).
Positivity and \(\langle L\rangle\le2E\) give
\(\sum|\langle B_i\rangle|^2\le C E/r\). One may first cut the state
off in energy and pass to the limit. Subtract the two choices of sign,
average the grid origin over a cell of volume \((4r)^3\), and sum j.
Thus \(\int_{\mathbb R^3}|\nabla p|^2\le C E r^2\).
For the spherical average m this gives
\(\int_s^\infty u^2|m'(u)|^2du\le CEr^2\).
Clustering gives \(m(\infty)=\omega(D)\), first on local polynomial
vectors by commuting D through them at large separation, then by density.
Schwarz with \(\int_s^\infty u^{-2}du=1/s\) proves (4) on taking a
member of the average. The translation sign is immaterial.

## A disk reaching the chosen translate

Define \(G(s)=\|e^{-sH}VP_1\|\), \(Z(s)=\log^+(G(s)/y)\), with zero
at \(G(s)=0\). Put \(z_0=Z(0)\), \(z_{n+1}=Z(2^n)\), \(D_0=0\),
\(D_{n+1}=\tfrac34D_n+z_n-z_{n+1}\). The subscript distinguishes
these real numbers from the operator D. The sequence z is nonnegative
and decreasing in the weak sense.

Take \(s=2^n,\ u=r/s\le1\), with \(r\ge4r_0\). If \(z_{n+1}>0\),
choose a unit \(\psi\) through energy one with
\(L=\|e^{-sH}V\psi\|\ge G(s)/2\) and put \(\eta=e^{-sH}V\psi/L\).
The mean energy in this vector satisfies
\[
 sE\le\log\langle\eta,e^{sH}\eta\rangle
     \le\log 4+2(z_n-z_{n+1}).
\]
This follows by Jensen on the energy law, since the exponential moment
is bounded by \(G(s/2)^2/L^2\). For n zero use \(G(0)\) instead.
Let a be the positive part of the left side of (4) minus \(1/32\).
Thus \(a^2\le B^2 u^2(1+z_n-z_{n+1})\) for some fixed \(B\ge1\).
If \(a\le1/2\), (4) at the chosen translate implies
\[
 |\langle R\zeta,U(b,X)e^{-sH}V\psi\rangle|\ge G(s)/5            \tag{5}
\]
with \(\zeta=U(b,X)\eta\), since \(1-1/32-1/2=15/32\).

We need to use (3) for this translate without losing the estimate
on preceding heights in 2576 (8.5). Combine its disk with the six
null directions in CCLIII.1 as follows. Take \(\mu=c_*u\le1/4\)
with \(c_*>0\) sufficiently small. On the circle set
\(h(\theta)=c_\mu (|\theta|-\mu)_+^2,\ -\pi\le\theta\le\pi\),
with mean one. Put
\[
 \Phi(w)=i\int_{-\pi}^{\pi}\frac{e^{i\theta}+w}{e^{i\theta}-w}
                         h(\theta)\frac{d\theta}{2\pi}.
\]
It maps the disk into the upper half-plane, takes 0 to i, and its
continuous boundary has imaginary part h. Its modulus is uniformly bounded.
Indeed the first derivative of h has uniformly bounded variation, so its
Fourier coefficients are \(O((1+|k|)^{-2})\) by two integrations by parts.
On the open arc \(|\theta|<\mu\) the boundary is real with
\(|\Phi(e^{i\theta})|\le C\mu\). The value at angle zero vanishes by
evenness. The derivative in the arc is bounded by integrating h against
\(\frac12\csc^2((v-\theta)/2)\) in the boundary formula with variable v.
The quadratic zero of h cancels the singularity.

Write \(v_j=(1,\pm e_i)\) for the six null vectors. Take
\(Y=s/6,\ A_{\pm i}=b/6\pm X_i/2\), so
\(\sum A_j v_j=(b,X)\), \(\sum Y v_j=(s,0)\).
Choose six independent uniform numbers \(p_j\) in \([-\epsilon r,\epsilon r]\)
for a fixed small \(\epsilon>0\). Use
\[
 c_j=(A_j-p_j)/Y,\qquad
 f_j(w)=p_j+Y(1+c_j^2)w/(1+c_j w),\qquad
                   \Xi=\sum_j f_j(\Phi)v_j .
\]
All \(c_j\) are bounded independently of s. At the center
\(\Xi=(b+is,X)\) for every choice. In the disk its imaginary part
is future timelike. Off the real arc each imaginary coefficient on the
boundary is \(Y(1+c_j^2)h/|1+c_j\Phi|^2\ge c s h\) for fixed \(c>0\).
The sum therefore has time component minus spatial norm at least \(c' s h\).
This follows by subtracting the same lower bound from all six coefficients.
On the real arc take first \(\epsilon\), then \(c_*\), small. There
\(|f_j|\le\epsilon r+C s\mu\) and \(\partial f_j/\partial p_j=1+O(\mu)\)
lies between \(1/2\) and 2 by direct differentiation. Hence \(\Xi\)
is real in the ball of (3). At each such angle its density is bounded
by \(C r^{-4}\), conditioning on two coordinates and changing variables
in four linearly independent directions. These choices also keep every
denominator nonzero on the closed disk.

Apply the subharmonic mean inequality to the logarithm of the modulus of
\(\langle R\zeta,U(\Xi)V\psi\rangle\), then average over the six numbers.
This scalar is holomorphic by the joint spectral theorem and continuous
to the boundary by dominated convergence. One can regularize the logarithm
by adding a positive constant to the modulus and pass down to zero.
At the center use (5). On the real arc (3) and Jensen bound the mean
logarithm by \(\log y+C\). On the remaining arc the cone gives the
upper bound \(\log y+Z(c' s h)\). Subtract \(\log y+Z(s)\) to get
\[
   (\mu/\pi)Z(s)\le C+
      \int [Z(c' s h(\theta))-Z(s)]_+
                                   \frac{d\theta}{2\pi},            \tag{6}
\]
where the integral excludes the real arc. Each drop \(z_i-z_{i+1}\)
for \(0\le i\le n\) is needed only when
\(c' s h(\theta)\le2^i\), by rounding the height down to the preceding
dyadic point, or to zero below one. The measure of these angles outside
the arc is at most \(C2^{(i-n)/2}\). Since \(1/\sqrt 2<3/4\), (6)
gives \(u z_{n+1}\le B(1+D_{n+1})\) after enlarging B.
For \(z_{n+1}=0\) take \(a=0\) directly. This proves the two analytic
inequalities used in the Lean predicate `SphereDisk`.

## Descent and return to the field

Take start minimal with \(2^{\rm start}\ge8 B r_0\sqrt{1+z_0}\).
For n at least start, \(\rho=4r_0/2^n\) meets the size constraint.
In particular \({\rm start}=O(1+\log A)\) since \(z_0\le C A\).
The Lean proof chooses \(u=(2B\sqrt{1+D_{n+1}})^{-1}\).
Writing \(S_i=z_i+D_i\), one has \(S_i-S_{i+1}=D_i/4\).
While \(z_i>8B^2\), for \(i\ge{\rm start}+1\),
\[
           S_i^2\le 4608 B^4(S_i-S_{i+1})^3 .
\]
Backwards induction in `HeatDelay.cost` shows that
\(z_{{\rm start}+m+1}>8B^2\) entails
\((m+1)^3\le343\cdot4608 B^4 z_0\). This treats abrupt drops too.
For a separate check, when \(S_i>0\) the difference of cube roots
is at least \((S_i-S_{i+1})/(3S_i^{2/3})\), hence at least
\(1/(3(4608 B^4)^{1/3})\) on every such step. The discrete bound
has room even after allowing for the final index.

By monotonicity \(G(s)\le C y\) for \(\log s\ge C' A^{1/3}\).
Take a fixed \(0<e<1\) with \(2e\int |b|g(b)db<1/2\).
On the band through e, averaging conjugations of
\(P_e e^{-sH}F(0)e^{-sH}P_e\) against g changes this operator
by at most half its norm, since \(\|(U(b,0)-1)P_e\|\le e|b|\).
The averaged block costs at most \(G(s)\). Blocks with either leg
above e cost at most \(C M e^{-s e/2}\) in sum for \(s\ge2\),
by reserving half the heat there and summing unit shells using the band bound.
Enlarging the constant in (1) absorbs these blocks because \(M/y=e^{A-1}\).

With the additional row comparison 2576 (4.1), undoing the units gives
\[
  T^5 d_n(T,\rho_* T)^{1/(4n)}
        \le C (T/t)^5 y(t),\qquad \log(T/t)\ge C' A^{1/3}
\]
for all lengths \(n\ge1\) at that comparison's fixed aspect ratio.
If the gapless lower bound on the row limit from 2569 holds, take equality
in this last size condition. For \(x=\log^+(1/y(t))\) this gives
\(x\le C+C'(1+\log^+M+x)^{1/3}\).
For \(x>2C\), cubing shows \(x^3\le 8(C')^3(1+\log^+M+x)\).
If \(x\ge1+\log^+M\) this bounds x by a constant. Otherwise it gives
\(x\le C''(1+\log^+M)^{1/3}\). The same conclusion holds for small x.
Constant nonzero normalized radiation satisfies this bound. A Yang–Mills
estimate forcing a deeper dip in the same phase is open. No claim here
compares this route with ones assuming null energy bounds.
