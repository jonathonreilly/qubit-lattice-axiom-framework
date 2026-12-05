# Repo search

**CITED.** The lead's 8 November search, §11, found a positive one-step
Wilson plaquette correlation in PR 10114, equations (5)–(11). I read
the proof at f76f6c649. PR 10133 has the same blob. Their
massgap_block_injectivity check identifies the stationary marginal of a
half-space construction. On main at 8b11ae2bb, row 700, §7, obtains
clustering from a seed. The closest hit is row 814, Route A. It matches
finitely many scalar moments of two abstract positive transfers. Check
824 confirms the interpolation. Below the starting transfer is the
Wilson transfer, the marked function is a fixed plaquette test, and
the matched data are whole functions of the starting field.
[Lead's search](prior/repo-search-2026-11-08.md#11-w1w2w5-witness-matching) ·
[Row 814](gap-shape-exercise-astra.md#route-a-a-scalar-spectral-certificate-in-place-of-twists) ·
[Check 824](gap-shape-check-opus.md#3-route-a-a1-and-its-operator-realization)

I searched the YM4D and mass-gap sources on main and PRs 10114, 10133,
10134, 10141 and 10144 for the repaired statement, the Wilson slice
marginal and finite transfer tests. The search returned the marginal
check on 10114/10133 and no matching finite-test theorem. I also
searched the pinned library, registry and Lean tree for finite histories, moment matching and
transfer compression. The registry gave no competing owner for this
target. The target-specific prior note and row 1984's output are absent
at the pin. Row 1984 owns the nonlinear (DIA) step. Rows 1982, 1983,
1985 and 1987 settle the time-distance correction, the quenched
certificate and the two earlier annealed obstructions. Row 1985
also gives the rate cap $m\le-\log a_\beta$. Row 859, line 279,
already proposes the ground-state time chain used here.
[Row 1967, §§4–6](gap-direction-fable.md#4-decision) ·
[Check 1983](gap-direction-fable-check-astra62.md#section-5-the-threshold-the-seed-and-the-tests) ·
[Row 1985](gap-m1r-astra62.md#summary) ·
[Check 1987](gap-m1r-astra62-check-opus.md#answers)

## Result for row 1990

Codex research at commit 4e88687b1. **(M-1r) remains open.** Its rate $m>0$
must work for every pair of bounded local spatial gauge-invariant
tests at one rational $\beta>1011/1000$, uniformly over even tori with
sufficiently large periods. Its time distance is $\min(t,T-t)$.

**PROVED, hand argument.** Fix *any* finite $\beta>0$ and any spatial
three-torus with even periods at least four. Send the time period to
infinity on this fixed base. Let $\pi$ be the resulting Wilson slice
law, $P$ its Markov transition, and $p(x,y)$ its density relative to
$\pi(dy)$. Fix one elementary spatial plaquette $p_0$. Use the same
test on every volume,

$$
 F(x)=\sqrt{2+\operatorname{Re}U_{p_0}(x)},\qquad f=F-\pi F .
$$

For **every finite list** $S$ of bounded real gauge-invariant slice
functions and **every** $0<a<1$, there exists a Markov transition $Q$
on these very slice configurations with the following properties.

1. Its stationary law is exactly $\pi$. Its real analytic, symmetric
   density satisfies $0<q(x,y)<2p(x,y)$ everywhere. It has an
   injective positive transfer on gauge-invariant functions and a
   simple top eigenvalue. It respects spatial translations, the signed
   coordinate permutations preserving the periods, local gauge
   invariance, and the spatial center symmetries specified below.
2. For every $u\in S$, $Qu(x)=Pu(x)$ for **every** starting field
   $x$. In particular one can preserve the exact conditional law of
   any finite history of finitely many bins, at any specified finite
   time separations.
3. For some $a<z<1$ and $c>0$ the stationary autocovariance of the
   **same $F$** under $Q$ is at least $c z^t$ for all integers
   $t\ge0$. Both $c$ and $z$ may depend on the box and on $S$.

The observable is bounded and real analytic. The theorem also holds,
in a separate construction, for the indicator of positive plaquette
trace. In particular, if $\mathcal C(P,S)$ is the family of transitions
in items 1 and 2, then even in each fixed box

$$
 \sup_{Q\in\mathcal C(P,S)}
 \limsup_{t\to\infty}\langle f,Q^t f\rangle_\pi^{1/t}=1 .
$$

Item 3 gives the lower bound, and contractivity gives the upper bound.
This rules out a rate certificate whose only measured dynamical input is any
finite list of such exact conditional expectations, and whose other
premises are the slice marginal, symmetries and transfer properties
above. The number, support and choice of tests may depend on the box.
Taking a finite sequence of signed or nonlinear functions of previous
answers is allowed. A separate result below gives the direction of
the rate error for finite time compressions **on Wilson itself**.

## 1. The Wilson transition and a visible infinite spectrum

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as
authors of their text, give the transfer trace in outline lines
2313–2336 and the gauge projection of the product crossing kernel at
2834–2860. Lines 588–599 distinguish decay from a gap in spectral
support. CA-I 2706–2710 sets aside clustering and a mass gap.
CA-I 54986–54995 uses Bałaban's preparatory stage theorem from
CMP 122a. That estimate concerns another step. The outline index,
chunks 01–03 and obligations, and the CA §4.12–4.19 index, chunk 10,
locate these passages.
[Outline, transfer](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2313-L2336) ·
[Outline, crossing kernel](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2834-L2860) ·
[Complete account, scope](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L2704-L2712) ·
[Bałaban input](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L54986-L54995)

**PROVED.** Write $X=(S^3)^E$ for the spatial link space in unit
quaternions, with product Haar probability $dx$. Write $x$ also for
its concatenated real coordinate vector. Let
$M(x)=\exp[(\beta/2)\sum_b\operatorname{Re}U_b(x)]$, where $b$ runs
over spatial plaquettes. With normalized Haar $dg$ on vertex gauges,
the symmetric transfer on a slab has kernel relative to $dy$

$$
 k(x,y)=M(x)M(y)\int \exp(\beta\,x\cdot gy)\,dg.                 \tag{1}
$$

Indeed, the real trace of a temporal plaquette in Wilson's convention
is the inner product of the two spatial unit quaternions after
transport by the end temporal links. Integrating those links gives the
vertex average in (1). The factors $M$ supply one spatial weight when
two consecutive slabs meet. This gives the periodic path integral by
multiplication and trace, also on rectangular tori. Simultaneous gauge
changes preserve the unaveraged dot product. Thus the average in (1)
equals the independent gauge averages in both variables.

The kernel is strictly positive, continuous and symmetric on compact
$X^2$. Its operator $K$ is Hilbert–Schmidt. On real gauge-invariant
$L^2(dx)$ its quadratic form on $u$ is

$$
 \sum_{j\ge0}\frac{\beta^j}{j!}
       \left\|\int M(x)u(x)x^{\otimes j}\,dx\right\|^2 .        \tag{2}
$$

The exponential series converges absolutely uniformly on $X^2$.
If (2) vanishes, $Mu$ integrates to zero against every coordinate
polynomial. These polynomials contain the constants and separate
points of $X$. Stone–Weierstrass and density of continuous functions
in $L^2(dx)$ give $Mu=0$, then $u=0$. This proves injectivity as
well as positivity at every $\beta>0$.

The compact spectral theorem gives a top eigenvector at
$\lambda_0=\|K\|>0$. Taking its absolute value cannot lower its
Rayleigh quotient. The eigenvalue equation makes this nonnegative
maximizer $\psi$ continuous and positive everywhere. Normalize
$\int\psi^2 dx=1$. A real top eigenvector orthogonal to $\psi$ would
change sign on two sets of positive measure. Taking its absolute
value would then strictly increase the quotient since $k>0$. Thus
$\lambda_0$ is simple. Define

$$
 d\pi(x)=\psi(x)^2 dx,\qquad
 p(x,y)=\frac{k(x,y)}{\lambda_0\psi(x)\psi(y)} .                \tag{3}
$$

The eigenvalue equation normalizes each row. Multiplication by $\psi$
conjugates $P$ on $L^2(\pi)$ to $K/\lambda_0$ on $L^2(dx)$.
On the centered physical space $r=\|P\|_{\mathbf1^\perp}<1$ by
compactness and simplicity. This inequality is at fixed spatial size.

The eigenfunction equation also gives analyticity. In ambient real
coordinates $M$ is the exponential of a polynomial, quaternion
conjugation is linear, and the exponential in (1) has a power series
converging uniformly on bounded complex coordinate sets. Integration
against $dg$ and against an $L^2$ input preserves the resulting local
power series. Thus $\psi$ and every nonzero-eigenvalue eigenfunction
are real analytic on $X$. The positive $\psi$ permits division in
(3). Put $d=\min_{X^2}p>0$.

For fixed $t$, the periodic expectations converge to the stationary
ones in (3). Indeed the normalized transfer to the power $T-t$ tends
in trace norm to the projection on constants. For $T-t\ge2$ its
centered trace norm is at most
$r^{T-t-2}\sum_{j>0}r_j^2$, where the $r_j$ are its excited
eigenvalues with multiplicity and the sum is finite by the
Hilbert–Schmidt bound. Inserting bounded slice multipliers under
the trace gives in particular
$\lim_{T\to\infty}\operatorname{Cov}_T(F,F\circ\tau_t)=\langle f,P^tf\rangle_\pi$,
with $T$ even.

Let $\Gamma$ be the finite group generated by the spatial
translations, the signed coordinate permutations preserving the
periods, and multiplication of links by a flat center sign field
(the sign product is $+1$ around each plaquette). Each action
preserves (1) under simultaneous application to $x,y$, hence
preserves $\psi$ by simplicity and normalization. For a spatial
reflection the reversed links are inverted in both dot-product
arguments, which preserves their inner product. Write $f_{\rm s}$
for the average of $f$ under $\Gamma$.

Both $f$ and $f_{\rm s}$ have infinitely many distinct positive
eigenvalues in their spectral support. Here the mark itself is
analytic, so continuity of eigenfunctions alone does not decide
this point. Set all links to the identity except one edge of $p_0$,
which is $(\cos\theta,\sin\theta,0,0)$. Each plaquette in the orbit
that contains this edge has real part $\cos\theta$. The others have
real part one. Thus on this curve each centered test, the mark or
its orbit average, equals $A+B\sqrt{2+\cos\theta}$ for real
$\theta$, with $A$ constant and $B>0$.

Write $c(x,y)=\int\exp(\beta\,x\cdot gy)\,dg$. For every
$u\in L^2(\pi)$, (1) and the equation for $\psi$ give

$$
 Pu(x)=N_u(x)/N_1(x),\qquad
 N_u(x)=\int c(x,y)M(y)\psi(y)u(y)\,dy .
$$

On the curve just specified $N_u$ is **entire in complex $\theta$**.
On each closed complex disk the integrand is bounded by a constant
times $M(y)\psi(y)|u(y)|$. This is integrable by Cauchy–Schwarz, so
termwise integration of the local power series is valid on smaller
disks. $N_1$ is strictly positive on the real axis. If
either test had finite spectral support, injectivity would put it
in the range of $P$ by inverting its finitely many eigenvalues.
Equality to $Pu$ would hold everywhere by continuity and full
support of $\pi$. The identity theorem would then give

$$
 (N_u-A N_1)^2=B^2(2+\cos\theta)N_1^2
 \quad\hbox{on the complex plane}.
$$

The factor $2+\cos\theta$ has a simple zero at
$\pi+i\log(2+\sqrt3)$, since its cosine is $-2$ and its sine is
nonzero. The right side has odd vanishing order there, even if
$N_1$ vanishes there. The left side has even order. Neither side
is identically zero. This contradiction proves the claim.

For the positive-trace indicator, the same curve instead gives a
jump at $\pi/2$, also after averaging. Points on each side with all
signs strict have open neighborhoods with those readings. Full
support precludes a continuous representative, while $Pu$ is
continuous. This establishes the separate version for the indicator.

**Consequence on the actual law.** Take any nonempty finite set
$J$ of nonnegative integer lags, any positive integer stride $b$, and the space
$V_J=\operatorname{span}\{P^j f:j\in J\}$. Its Gram matrix is
nonsingular. A linear relation would give a polynomial that vanishes
at infinitely many spectral points. Let $r_f$ be the largest point
of the support of $f$. It is a positive eigenvalue with nonzero
weight, by compactness. On $V_J$ the largest Rayleigh quotient
$q_J$ of $P^b$ satisfies

$$
 0<q_J<r_f^b,\qquad
 \langle f,P^{bn} f\rangle\ge \|\operatorname{Proj}_{r_f}f\|^2
                              r_f^{bn}.                         \tag{4}
$$

Every nonzero vector in $V_J$ is a polynomial in $P$ applied to $f$.
A polynomial cannot vanish at every one of the infinitely many
support points below $r_f$. Its Rayleigh quotient is therefore
strictly below $r_f^b$, and the maximum on the finite-dimensional
unit sphere is attained. No finite prefactor makes $q_J^n$ an upper
bound for this Wilson autocovariance at all $n$. Likewise the
matrices $[\langle f,P^{i+j} f\rangle]_{0\le i,j<D}$ have rank $D$
for every $D$. A realization $u^\top A^n v$ with a fixed $k$ by $k$
matrix, even signed, has rank at most $k$ since its matrix of
moments factors through $\mathbb R^k$. This also rules out an exact
finite-state hidden Markov description of the plaquette reading.
Indeed, if $\nu_i$ are the stationary weights of the hidden states
and $m_i$ the centered emission means, the moment at lag $n>0$ is
$\sum_{ij}\nu_i m_i (A^n)_{ij}m_j$ by conditioning on both states.
Starting the Wilson Gram entries at lag two leaves them positive
definite since $P$ is injective.

## 2. A bounded invariant function under finite linear constraints

**PROVED.** Given finitely many real $L^2(\pi)$ functions
$\ell_1,\ldots,\ell_m$ and $\eta>0$, there is a gauge- and
$\Gamma$-invariant real analytic $h$ with

$$
 |h|\le1,\qquad \pi(h\ell_i)=0\quad(1\le i\le m),\qquad
 \pi(h^2)>1-\eta .                                                \tag{5}
$$

It suffices to use polynomials in $Y$, the mean spatial plaquette
real trace. The law of $Y$ has no atoms. In fact $Y$ is a
nonconstant coordinate polynomial on $X$ by the one-edge example
above. Stereographic coordinates, one chart per factor $S^3$, miss
only a Haar-null set and turn $Y$ into a rational function with
nonzero denominator. For each real $c$, the numerator of $Y-c$ is
a nonzero polynomial since the chart is dense. Its zero set has
Lebesgue measure zero. For this last fact, induct on the number of
variables. As a polynomial in the last variable it has finitely many
roots outside the zero set of a nonzero coefficient. Fubini gives
the assertion. Haar on this chart has a smooth density,
and $\pi$ has a positive density relative to Haar.

Partition the range of $Y$ into $N$ consecutive bins of equal
$\pi$-mass. The distribution function is continuous, so these
quantiles exist. Seek a step function of $Y$ with values $d_j$ in
$[-1,1]$. The orthogonality conditions in (5) give at most $m$
homogeneous linear equations in the $N$ values. Start all values at
zero. Whenever more than $m$ coordinates are strictly inside their
intervals, move in a nonzero null vector supported on those
coordinates until a further coordinate reaches an endpoint. This
keeps the old endpoints fixed and the constraints exact. The result
$h_0$ has $\pi h_0^2\ge1-m/N$. Choose $N$ large enough to leave
strict slack for (5).

To make $h$ analytic, interpolate the jumps on shrinking intervals
of $Y$. Their mass tends to zero. Approximate the resulting bounded
continuous functions uniformly by polynomials on $[-1,1]$. This
gives polynomials $h_n(Y)$ with $h_n\to h_0$ in $L^2(\pi)$ and
$\|h_n\|_\infty\le1+o(1)$. The map
$L(u)=(\pi(u\ell_i))_i$ sends polynomials in $Y$ into a
finite-dimensional space. Choose polynomials whose images form a
basis of that image. In this basis the coordinates of $L(h_n)$
tend to zero by Cauchy–Schwarz. Subtract the same linear
combination of the chosen polynomials. This makes all constraints
exact and costs $o(1)$ in sup norm. Divide by the larger of one
and the new sup norm. The limit in $L^2$ is still $h_0$, which
proves (5). No estimate on the degree is required.

## 3. Proof of the obstruction for upper bounds

All inner products below use $\pi$. Adjoin $\mathbf1$ to $S$ and
take its real span. Use the centered $\Gamma$-invariant physical
space for the spectral construction. In that space choose
$D>\dim S$ distinct positive eigenvalues $r_j$ at which
$f_{\rm s}$ has weight. Write $e_j$ for the normalized projection
of $f_{\rm s}$ at $r_j$. These vectors are real analytic and
orthonormal. In particular
$\langle f,e_j\rangle=\langle f_{\rm s},e_j\rangle\ne0$. Let $E_0$ be their span,
$P_0=P|_{E_0}$, and take a real unit vector
$v\in E_0\cap S^\perp$. Then

$$
 G(z)=\langle f,(z-P_0)^{-1}v\rangle
     =\sum_j\frac{\langle f,e_j\rangle\langle e_j,v\rangle}{z-r_j}
                                                                  \tag{6}
$$

is a nonzero rational function. At least one pole has nonzero
residue, and the poles are distinct. Choose $b$ above $a$, above
$r$, and above every real zero of $G$ below one, with $b<1$.
Choose $b<s<1$.

**A positive approximation to the kernel.** Given any $\delta>0$,
there is a finite real Gram kernel
$B(x,y)=\sum_{\alpha} A_\alpha(x)A_\alpha(y)$ with
$\|B-p\|_\infty<\delta$. In (1) truncate the exponential after a
finite degree. Each degree in the dot product is a Gram kernel of
the tensor coordinates in (2). Average the features over vertex
gauges separately in each variable. Multiply each feature by
$M/(\sqrt{\lambda_0}\psi)$. These factors are bounded, and uniform
convergence of the original series gives the stated approximation.
The features are real analytic and physical. Averaging the kernel
over simultaneous $\Gamma$ actions preserves the error and the
finite Gram form, with all resulting features included. It makes
$B$ commute with the spatial symmetries.

Take $\delta$ so small that
$s(1-\delta)>b$ and $\Delta=(1-s)d-s\delta>0$, with $d$ from
(3). In (5) impose the finite set of constraints

$$
 h\perp \mathbf1,\quad h\perp E_0,\quad
 h\perp A_\alpha u \quad(u\text{ in a basis of }S+E_0).
$$

Choose $\pi h^2>b/[s(1-\delta)]$. Let $M_h$ denote multiplication
by $h$, and put

$$
 D_h=s M_h B M_h,\qquad R=P+D_h .
$$

Here $D_h\ge0$ as a form and $D_h(S+E_0)=0$. The density of $R$
lies between $\Delta$ and $2p-\Delta$ since $|B(x,y)|\le p(x,y)+\delta$.
It is a Markov density since $D_h\mathbf1=0$. For
$g_0=h^2\ge0$, positivity of $P$ on the centered space gives
$\langle g_0,Pg_0\rangle\ge(\pi g_0)^2$. The uniform error in $B$
costs at most $\delta(\pi g_0)^2$. Thus

$$
 \frac{\langle h,Rh\rangle}{\|h\|^2}
 \ \ge\ \frac{s\langle h^2,Bh^2\rangle}{\pi h^2}
 \ \ge\ s(1-\delta)\pi h^2>b.                                    \tag{7}
$$

**Make the slow mode visible.** The centered invariant space splits
orthogonally as $E_0\oplus J$, where $J$ denotes its complement
*within this space*. On that decomposition $R=P_0\oplus A$ for a
compact positive operator $A$ on $J$. The vector $h$ belongs to
$J$. Take a real unit top eigenvector $g$ of $A$ at
$\lambda=\|A\|>b$, by (7). The strictly positive Markov density
gives $\lambda<1$ by the simplicity argument of §1. Put $w=D_hg$.
It is bounded, real analytic, $\Gamma$-invariant and orthogonal to
$S+E_0$. Moreover

$$
 \langle w,g\rangle=\lambda-\langle g,Pg\rangle
                   \ge\lambda-r>0.                               \tag{8}
$$

For $\sigma=+1,-1$ put

$$
 Q_\sigma=R+\sigma\epsilon(v\otimes w+w\otimes v),
 \qquad (u\otimes v)y=u\langle v,y\rangle .                      \tag{9}
$$

Both signs preserve $S$'s answers and the constant. To check the
form on the **whole** physical space, let $r_{\min}=\min_j r_j>0$.
For every $y$,

$$
 |\langle v,y\rangle|^2\le r_{\min}^{-1}\langle y,Py\rangle,\qquad
 |\langle w,y\rangle|^2\le\langle g,D_hg\rangle\langle y,D_hy\rangle .
$$

The first inequality follows from the spectral projection onto
$E_0$ and $\|v\|=1$. The second is Cauchy–Schwarz for the positive
form of $D_h$. Choose $\epsilon>0$ so small that
$\epsilon\sqrt{\langle g,D_hg\rangle/r_{\min}}<1$ and
$2\epsilon\|v\|_\infty\|w\|_\infty<\Delta$.
The inequality $2xy\le x^2+y^2$ then bounds the perturbing form
in absolute value by a factor strictly below one times the form of
$R$. This gives positivity and injectivity for both signs. Their
densities are symmetric, analytic and strictly between $0$ and
$2p$. They have the same stationary probability $\pi$, simple top
eigenvalue one, and all the stated spatial symmetries. Orthogonality
in (5) and (9) gives equality of their answers on $S$ as pointwise
integrals.

For $z>\lambda$ set

$$
 H_v(z)=\langle v,(z-P_0)^{-1}v\rangle,\qquad
 H_w(z)=\langle w,(z-A)^{-1}w\rangle .
$$

Both functions are positive, continuous and strictly decreasing.
The first has a finite positive limit at $\lambda$ because
$r<\lambda$. By (8) the second is at least
$|\langle g,w\rangle|^2/(z-\lambda)$. Both tend to zero as
$z\to\infty$ by the spectral theorem. Hence there is a root
$z>\lambda$ of $\epsilon^2 H_v(z)H_w(z)=1$. At this same $z$ each
$Q_\sigma$ has the centered eigenvector

$$
 V_\sigma=\sigma\epsilon H_w(z)(z-P_0)^{-1}v+(z-A)^{-1}w.        \tag{10}
$$

Indeed the $E_0$ component of the eigenvector equation after
multiplication by $z-P_0$ is $\sigma\epsilon H_w(z)v$.
The $J$ component after multiplication by $z-A$ is
$\epsilon^2 H_w(z)H_v(z)w=w$. A stationary Markov transition is
an $L^2(\pi)$ contraction by Jensen's inequality, and its top
eigenvalue is simple here. Thus $\lambda<z<1$.

The two overlaps in (10) differ by $2\epsilon H_w(z)G(z)$, which
is nonzero by the choice of $b$. Choose a sign for which
$\langle f,V_\sigma\rangle\ne0$. The positive spectral measure of
$f$ under $Q=Q_\sigma$ gives, for all integers $t\ge0$,

$$
 \langle f,Q^t f\rangle\ge
 \frac{|\langle f,V_\sigma\rangle|^2}{\|V_\sigma\|^2}\,z^t .
                                                                    \tag{11}
$$

This proves all three assertions. In particular the slow mode can
be read with the four links of the original marked plaquette.

## 4. Which annealed arguments this excludes

**PROVED.** Let $B_1,\ldots,B_k$ be any finite measurable partition
of the physical slice. For a word $i_1,\ldots,i_H$ its conditional
probability given $X_0=x$ is the nested expression

$$
 P\big({\bf1}_{B_{i_1}}P({\bf1}_{B_{i_2}}\cdots
                 P({\bf1}_{B_{i_H}})\cdots)\big)(x).
$$

Add to $S$ every input to $P$ occurring in these expressions, for
all words of length at most $H$. These are finitely many bounded
physical functions. Substitute $Q$ from the inside out. All returned
functions agree everywhere. Gaps between observations can be filled
with the constant multiplier one. Products of any specified finite
dictionary of bounded real functions work by the same recursion.
Linearity gives *every nonlinear statistic* of the finite binned
history. Reversibility gives the same result backwards in time.
Conditionally on the present state the two sides are independent by
the Markov factorization, so both histories can be read together.

The cells can cover the **whole** physical slice at any prescribed
resolution. For example, use the sum of link chord distances, minimized
over vertex gauges, as the distance between orbits. The gauge action
is by isometries of a compact space, so disjoint compact orbits have
positive distance, and a finite cover by balls gives a finite Borel
partition of arbitrarily small diameter. Equal word probabilities
even give a coupling of the two length-$H$ histories, given any
starting field, with matching cells at every time. Draw the common
word, then draw one history from each of the two conditional laws
on it. The distance at each observation time is at most the cell
diameter. For a finite adaptive procedure, run it on $P$ and put
its finitely many chosen inputs in $S$. Induction on its
answers gives exactly the same choices for $Q$.

To test a uniform rate, take increasing even spatial cubes. The list
$S_\Lambda$ and the horizon may grow by any finite amount on each
one. Apply the theorem there with $a_\Lambda\uparrow1$. The comparison
family still has strictly positive transfer densities and the same
marked $F$ on every cube. If its periodic covariances satisfied
(M-1r) with some common $m>0$, first fix a cube with
$z_\Lambda>e^{-m}$. For each fixed $t$ send the even $T$ to infinity.
The operator of $Q$ is Hilbert–Schmidt since its density is bounded.
Define its time-circle law by normalizing the product of the
transition densities against $\prod d\pi$. The trace limit of §1 applies.
Equation (11) would give $c_\Lambda z_\Lambda^t\le C(F,F)e^{-mt}$
for all $t$. This fails even for a prefactor chosen separately on
that cube. Only $t<T/2$ is needed. The matched data refer to the
stationary cylinder. The proof takes the time limit separately for
each transition.

The proof covers signed predictions, nonlinear histories and
predictions obtained by multiplying the measured matrices. For instance
(4) already defeats iteration at the fitted Rayleigh rate on the
Wilson cylinder. The stronger indistinguishability theorem defeats
any finite-data choice of a slower positive rate valid throughout
the stated class. It makes no independence comparison of two full
slices and assigns no weight to a spatial walk.

## 5. A Wilson input that the comparison must lose

**PROVED.** There is a direct way to see what information is missing.
Set $D(x,x')=\sum_e|x_e-x'_e|$ for the raw link configurations,
and use its orbit distance for physical cells. For every $y$,

$$
 |\log p(x,y)-\log p(x',y)|\le 2\beta D(x,x').                 \tag{12}
$$

Indeed each exponent in $c(x,y)$ changes by at most
$\beta D(x,x')$, since each transported link is a unit quaternion.
The same ratio bound holds for $N_1(x)$ by positive integration.
The Perron equation gives $p(x,y)=\lambda_0 c(x,y)/[N_1(x)N_1(y)]$.
Taking log ratios proves (12). Separate gauge
invariance allows minimization over gauges. This refines the
link-count variation proof in equations (2)–(4) of the PR 10114
note to a chord-distance estimate for the normalized transition.

Take a finite physical partition of diameter at most $h$ per cell.
Discard null cells in the $L^2$ argument. Let $\Pi$ be conditional
expectation on its cells and let $P_{\rm c}$ denote the restriction
of $P$ to the centered physical space. For $x,x'$ in one cell and
any $u\in L^2(\pi)$, (12) gives

$$
 |Pu(x)-Pu(x')|\le (e^{2\beta h}-1)P|u|(x).
$$

Average $x'$ within that cell. Jensen and stationarity yield
$\|(I-\Pi)P\|\le e^{2\beta h}-1$. Let $s_h$ be the supremum of
$\|Pv\|_2/\|v\|_2$ over nonzero centered cell-constant $v$, or
zero if there is none. These quantities on the finite space are
determined by $\pi$ and the functions $P{\bf1}_{B_i}$. Since $\Pi$
is an orthogonal projection preserving the mean and $P$ is
self-adjoint, $\|\Pi P_{\rm c}\|=\|P_{\rm c}\Pi\|=s_h$ on
the centered space. The Pythagorean identity gives

$$
 s_h^2\ \le\ r^2\ \le\ s_h^2+(e^{2\beta h}-1)^2 .              \tag{13}
$$

Thus a comparison which matches these queries **and** obeys (12)
would have its centered norm bounded by the same right side. On a
fixed box $r<1$. Choose $h$ with
$(e^{2\beta h}-1)^2<1-r^2$, then choose $a$ above the square root
of the right side of (13). The $Q$ of §3 at this $a$ necessarily
violates (12). This identifies one exact Wilson constraint lost by
the construction.

The constants in (12)–(13) use the *sum* distance. A finite cover
by closed product cells of per-link diameter $h/|E|$ projects to
compact sets of orbit diameter at most $h$. Assign overlaps to the
first set containing the orbit. No box-uniform bound away
from one for the numbers $s_h$ is proved here. Existence of a common
$h$ and a strict uniform margin in (13) is equivalent to a uniform
centered gap on these stationary cylinders at fixed $\beta$. The upper
bound gives one direction, and $s_h\le r$ with $h$ arbitrarily small
gives the other. This comparison delimits the obstruction. It supplies no
mass estimate or finite-temperature trace bound.

## Scope, prior rows and twins

**CITED.** Rows 814/824 also give the tilted single-spin Poincaré
bound. Rows 834/857 and 1867 treat uniformity for a fixed layer
exterior. Row 936 writes the covariant cut model. Rows 845 and
1858 concern response and persistence along block updates. Row 1949
bounds the change of partition function at reduced plaquette
couplings. Row 859, lines 277 and 621–625, proposes the frustration
bootstrap. None of these is a bound on the unanswered part of the
stationary time transfer in (13). The Lean file LemmaM1.lean bounds
a Hilbert–Schmidt norm under its hypotheses. Transfer.lean contains
the compact-kernel framework, and PurIo.lean gives conditional
cutoff selection. This row uses no Lean result for the obstruction.
[Row 834](gap-arealaw2-opus.md) · [Check 857](gap-arealaw2-check-astra.md) ·
[Row 1867](gap-band-mid-fable.md) · [Row 936](gap-cuttyp-max.md) ·
[Row 845](gap-annealed-opus.md) · [Row 1858](gap-strong-typical-fable.md) ·
[Row 1949](gap-wpar-fable.md) · [Row 859](gap-brainstorm-max.md) ·
[Lean transfer](../lean/gapchain/GapChain/Transfer.lean) ·
[Lean lemma M1](../lean/gapchain/GapChain/LemmaM1.lean) ·
[Lean purity](../lean/gapchain/GapChain/PurIo.lean)

**PROVED, twin test.** For compact $U(1)$ use the normalized real
trace $\cos\theta$ and the mark $\sqrt{2+\cos\theta_{p_0}}$.
Formula (1) uses unit vectors in $\mathbb R^2$. Tensor powers of
their coordinates still span the polynomial algebra, so (2) is
injective. The same one-edge circle, simple complex zero and orbit
average give the infinitely many visible modes. The mean plaquette
cosine has no atoms by the rational circle chart. The group of
flat sign flips still acts, and §§2–5 apply. In five-dimensional
$SU(2)$ the slice has four directions. The elementary plaquette has
four distinct links, the one-edge specialization still changes its
trace, and the dot product in (1) still sums over all spatial links.
The Gram, symmetry and finite-constraint proofs are unchanged.
This obstruction also applies to three-dimensional compact $U(1)$
with its two-dimensional slice. It supplies no group or dimension
selection for the purity crux.
[Crux card, §3](gap-purity-crux-card.md#3-the-test-for-new)

**ARGUED, scope of (k1)–(k6).** The proof integrates spatial links
through the Wilson time transfer. It uses neither a pinned spin
correlation nor a rare flat box. For (k2), coexistence alone gives
no fixed-coupling phase weights on ordinary periodic boxes. Here
the comparison has one simple stationary top state on each spatial
box, and (10) identifies the marked excited mode. No transition
location or claim of masslessness enters the $U(1)$ or five-dimensional
tests. Applying the finite-data argument to a standalone spin twin
would require a spin observable with the
stated spectral support. The constructed $Q$ preserves the actual
spatial marginal and the stated symmetries. It need not have a
spatially local Wilson action, interchange time with space, or
satisfy reflection positivity in spatial cuts. A proof using those
facts or an all-input estimate such as (12) has premises outside
the excluded class. Supplying the full microscopic two-slice joint
law and the Markov property would fix the transition by conditioning.

**GUESSED.** The unmodified plaquette real trace may also have
infinite spectral support at every isotropic $\beta>0$. Its one-edge
restriction is $\cos\theta$, which is entire. The branch-point
argument in §1 decides the analytic square-root mark and gives no
conclusion for the unmodified trace.

## Summary

**PROVED by hand, author only.** Every finite time compression in
(4) underestimates the actual Wilson decay factor of a specified
local analytic observable. Even exact conditional answers for any
finite family of tests, including arbitrarily long finite binned
histories, admit an arbitrarily slow mode visible in that observable
on the same slice space. The true Wilson logarithmic variation bound
(12) gives the explicit remainder (13). Its finite-space term has
no uniform margin here.

The proof uses finite-volume Haar integration, ordinary real and
complex analysis, and the compact self-adjoint spectral theorem.
No computed proof step, numerical run or Lean certificate enters.
Independent review is pending. This research text grants no status.

RESULT: (M-1r) remains open. Finite conditional time-transfer data alone cannot certify a positive common rate, even with the exact Wilson slice law, spatial symmetries and a fixed local analytic plaquette observable.
