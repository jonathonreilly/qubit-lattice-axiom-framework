# AX211b. A vacuum estimate with three separated directions and arbitrary local amplitudes

26 December 2026 UTC. Working argument. We drop the uniform raw second-norm bound of [MA63 §4](match63.md) for the vacuum test on the volume-first law. A strict physical gap and a nontrivial interacting identification remain open. The estimate below is a **power**, compatible with an entire continuum of energies down to zero.

## 1. The law and the three readings

Use the isotropic four-dimensional pure Wilson SU(2) law with Haar probability and plaquette cost $\beta(1-\operatorname{Tr}U_p/2)$. At each fixed $0<\beta<\infty$ use one spatial volume limit of stationary cylinders as in [MT200 §1](match200.md), possibly with its stated ergodic selection. The finite transfers include both spatial halves, the temporal integrations and division by their own Perron roots. We use the resulting translation invariance, axial symmetries, positive reflected transfers $R_i$ with $R_i[1]=[1]$, and the joint spectrum bound of [MA53 (2)](match53.md),
$$
             |\sin(p_j/2)|\le \sinh(E/2),\qquad j\ne i,
             \qquad E=-\log R_i,
$$
on the **same** infinite law, as hypotheses. Here $p_j$ is the principal one-step momentum, and $E=\infty$ is allowed. We use the cone for every ordered pair, including the fourth axis at energy zero. We do not assume a cone on a finite periodic spatial cube.

Choose a triple $I$ of coordinate axes containing time. Write $\theta_i$ for reflection in the plane through the origin normal to $i$. For a centered local gauge-invariant mark $h$ of finite raw second moment supported with endpoints in $[-w,w]^4$, $w$ a nonnegative integer, split $h=\sum_\sigma h_\sigma$ into the eight simultaneous axial parities on $I$. Let $\nu_{i,\sigma}$ be the positive joint spectral measure of $[\tau_{w e_i}h_\sigma]_i$ in the corresponding Osterwalder–Schrader space. Write $\Pi$ for the raw projection onto all translation invariants. Set
$$
  A(n)=\sum_{i\in I,\sigma}\int e^{-(n-2w)E}\,d\nu_{i,\sigma},
  \qquad D(n)=A(n)-3\|\Pi h\|^2.
$$
For even $n=2w+2l$, $l\ge1$,
$$
 A(n)=\tfrac12\sum_{i\in I}\sum_{u=h,\theta_i h}
            \big\|[\tau_{(w+l)e_i}u]_i\big\|^2 .                  \tag{1}
$$
Count both summands even if equal. The tangential parities commute with the normal shift and are orthogonal projections after reflection. Summing their squared norms removes them. The normal parity sum gives the parallelogram identity. No comparison of norms in different laws occurs.

There are absolute $C,\kappa>0$ such that for **all** integers $N\ge n\ge2w+2$,
$$
                    0\le D(N)\le C(n/N)^\kappa D(n).             \tag{2}
$$
The right side requires just separated norms when $n$ is even. No control of contact terms or of the unshifted raw norms uniformly in $w,\beta$ enters (2).

## 2. Remove the actual atom before summing

Fix a parity and suppress $\sigma$ on the measures. At any displacement with $x_i>2w$ the same raw autocorrelation satisfies
$$
 g(x)=\langle h_\sigma,\tau_x h_\sigma\rangle_{\rm raw}
      =\sigma_i\int e^{-(x_i-2w)E+i p\cdot x_{\perp i}}\,d\nu_i. \tag{3}
$$
This follows by undoing the normal reflection in the inner product, translating the supports and using the transfer for the gap. Raw $L^2$ approximation suffices. Average (3) over large axial lags and a growing box of tangential translations. The left side tends to $\|\Pi h_\sigma\|^2$ by the commuting mean ergodic projections. The right side tends to $\sigma_i\nu_i(E=0)$, since at zero the cone forces **all** tangential momenta to vanish. Thus an odd normal sign kills both, and the same constant can be subtracted from (3) in every representation by restricting to $0<E<\infty$. The infinite energy term already vanishes. The parity projections commute with $\Pi$, so summing removes exactly the term in $D(n)$. This is also the zero-energy issue in [MT200 §3](match200.md).

If the cones are available only inside the chosen triple, the same argument gives its **three-axis** invariant projection instead. Full joint ergodicity need not kill this projection. Independent symmetric bits indexed by the fourth coordinate, constant in the other three, are jointly ergodic and satisfy the three internal cones, yet retain a centered static bit in any chosen direction. This comparison fails the remaining cone.

## 3. A positive sum after cancellation

Write $d\omega_i=e^{-(n-2w)E}\mathbf1_{0<E<\infty}d\nu_i$. We show that a fixed fraction of $\sum_i\omega_i(1)$ lies at $E>\epsilon/n$ for a fixed small absolute $\epsilon>0$. The measures need not agree under permutations of the axes.

If $\sigma_i=-\sigma_j$, equate the two real parts at $x=n(e_i+e_j)$ after subtracting the constant. The integrals of $\cos(np_j)$ against $\omega_i$ and $\cos(np_i)$ against $\omega_j$ sum to zero. The cone makes both cosines at least $1/2$ in the low band and they are bounded below by $-1$ everywhere. All three axes occur in the opposite pairs whenever both signs are present. Summing over those pairs proves the fraction claim with at most twofold multiplicity.

If all three signs coincide, for each $t\ge n$ average over $\pm$ and sum over the six permutations $i,j,k$ of $I$ the differences
$$
        g(te_i+(t+1)e_j\pm te_k)-g((t+1)e_i+te_j\pm te_k).
$$
They cancel pointwise in $t$ by exchanging $i,j$. Use representation **$i$ in both terms**, divide by the common parity, sum through a finite upper limit and take the real part. Sending the limit to infinity gives zero for the sum over permutations of integrals against $\omega_i$ of
$$
 L_n(E,p_j,p_k)=\tfrac12\sum_\pm\operatorname{Re}
        \frac{e^{in(p_j\pm p_k)}(e^{ip_j}-e^{-E})}
             {1-e^{-E+i(p_j\pm p_k)}} .                           \tag{4}
$$
Indeed for $r=e^{-E}\ge1/2$, $|e^{ip_j}-r|\le(1+r^{-1/2})(1-r)$ by the cone. Below $1/2$ the ratio is at most three. Partial sums cost at most twice these constants, so dominated convergence applies even arbitrarily close to zero.

On $0<E\le\epsilon/n$ let $a=p_j/E,d=p_k/E$. Both have absolute value at most $1+O(E^2)$. Taylor expansion with denominator modulus at least $1-e^{-E}$ gives, uniformly,
$$
 L_n=F(a,d)+O(\epsilon),\qquad
 F(a,d)=\tfrac12\sum_\pm\operatorname{Re}\frac{1+ia}{1-i(a\pm d)}.
$$
An individual term can lose its margin. On pairing the two orders with the **same** $i$, put $s=a^2+d^2$, $z=(a^2-d^2)^2$. Direct simplification gives
$$
 F(a,d)+F(d,a)=\frac{2+s-z}{1+2s+z}
             =\tfrac12+\frac{3(1-z)}{2(1+2s+z)} .                 \tag{5}
$$
This is at least $1/2-O(E^2)$, whereas $F(1,0)=0$. Choose $\epsilon$ sufficiently small. The paired multiplier is at least $1/4$ on the low band and at least $-6$ elsewhere. Cancellation forces the claimed positive high fraction. It follows that $D(n)-D(2n)\ge c(1-e^{-\epsilon})D(n)$ for an absolute $c>0$, since the additional weight is $e^{-nE}$. Iterate and use monotonicity to obtain (2).

## 4. What can be matched

Take any sequence $m\to\infty$ of inverse spacings, including specified logarithmic $\beta(m)\asymp\log m$. After spatial volume at each cutoff use centered marks of $w=O(m)$ with (1) bounded for one $n=2w+2l=O(m)$ per family. On the jointly ergodic choices, $D=A$. For $v=[\tau_{(w+q)e_0}h]_0$, $q\ge0$ an integer, the return at a further lag $a\ge0$ is at most $2A(2w+2q+a)$ whenever the latter is defined. This is (1) with $R_i^{a/2}$ included by spectral calculus, also for odd $a$. For $a=\lceil Tm\rceil$ and all sufficiently large fixed $T$, (2) bounds the return by $C_h T^{-\kappa}$ uniformly. Thus on **any** strongly continuous match containing the constant and generated totally by such centered families and the constant, the time vacuum is simple. First pass the fixed positive time returns, then take $T\to\infty$, then use density. With no ergodic choice the same conclusion holds if $\|\Pi h\|\to0$ for each. No agreement between different phase choices follows.

One can form a subsequential Hilbert-space match for any countable list under these norm hypotheses with $q\ge l+\xi m$ for a fixed $\xi>0$ per family. Indeed squared masses above physical energy $K$ cost at most $2A(n)e^{-2\xi K}$. On bounded physical bands the cones bound physical momenta, so changing rounding by a bounded number of steps costs vanishing norm. Extract all rational translated Gram entries together, quotient the null space and complete. The same bounds yield strong continuity, the translation laws and the positive semigroup by density. A positive limiting centered norm is still required for nontriviality. Local products need their own bounds. Identification of an interacting field theory, totality for that theory and a uniform fixed-interval deficit after arbitrary waits are missing. No inference from this doubling estimate gives such a deficit.

## 5. Why two directional bounds are insufficient

Use a separate control, the massless nearest-neighbor Gaussian scalar on the infinite four-dimensional lattice with covariance multiplier $[2\sum_{i=0}^3(1-\cos k_i)]^{-1}$. Its axial return at lag $a$ has tangential multiplier $e^{-a\omega}/(2\sinh\omega)$, $\cosh\omega=1+\sum_{i\ne0}(1-\cos k_i)$, by summing the geometric Fourier series. It has all the cones. Take linear combinations of $m\phi$ on the plane $x_0=x_1=0$ inside a fixed physical square in $x_2,x_3$. The two normal returns are equal, including for the normal reflections. For a fixed finite list of coefficients and positions rounded to the mesh, changing momenta to physical variables gives at separation $T>0$ the limit
$$
  \int |f(q)|^2 W_T(q)\,d^2q,\quad
  W_T(q)=\int_\mathbb R
    \frac{e^{-T\sqrt{s^2+|q|^2}}}{2(2\pi)^3\sqrt{s^2+|q|^2}}\,ds ,
$$
where $f$ is the sum of the corresponding plane waves. Indeed $m\omega(p/m)\ge c|p|$ on the scaled zone by the dispersion and compactness, giving an integrable majorant $C_f e^{-cT|p|/2}/|p|$ in three dimensions for large $m$.

Normalize the indicator of $|q|<e^{-j^2}$ in $L^2(W_{1/j})$. Its squared norm in $L^2(W_j)$ tends to one. On this disk $W_{1/j}\ge c j^2$ by integrating from $|q|$ to one, while $W_{1/j}-W_j\le 2\log j/(2\pi)^3$ by differentiating in $T$ and integrating $1/T$. The plane waves with positions in any open square are total in $L^2(W_{1/j})$. An orthogonal vector times the weight defines a finite measure with an exponential moment by Cauchy, so its Fourier transform is analytic in a strip and vanishes on an open set, forcing the measure to vanish. Use a symmetric square, approximate to $1/j$ and symmetrize to real even functions. This also approximates in $W_j$.

For each such finite sum choose a sufficiently fine mesh $m_j$ to realize both limiting norms at the lags $1/j,j$ to error $1/j$. Monotonicity squeezes every fixed positive physical return to one. With a positive time buffer the centered vectors have limiting squared norm one and zero time loss at every fixed lag. Spatial shifts are continuous too by the cone and concentration at zero energy. This is a spurious second vacuum on the buffered linear span, with no claim of a local product limit. In particular the raw norms cannot stay uniformly bounded by MA63's argument. With an added lattice mass $\mu/m$, $\mu>0$, the physical edge $2m\,\mathrm{arsinh}(\mu/(2m))\to\mu$ excludes this control. Conversely a single massless point mark $m\phi(0)$ passes all three separated bounds, with a return proportional to $T^{-2}$. The gap test must discriminate more strongly.

## 6. Scope and decision

A related comparison of positive representations occurs in Leon Hostetler's [planar preprint](https://hexagonmath.org/pdf/2612.06251v1), version 4.11 via the linked mirror, §1.6, Example 1.17 and Theorem 1.6. The example contrasts the axial and diagonal Stieltjes restrictions. The axis-to-plane result requires the stated planar symmetries, reflection hypotheses and quantitative axial behavior. None is imported as a rotation theorem for our marks. We use three ordinary axial spectral representations and an exact difference cancellation instead.

Use the six separated norms in place of uniform raw control for local renormalized generators. Test the bounded norms and a **nonzero** limiting norm at logarithmic running on one and the same law, with mixed products included as needed. Retire the two-direction version under just these hypotheses. The massless point example leaves the physical rate fully open. [Finite tests](axes211b.py) check the cancellation, paired rational identity and small-energy multipliers. Exploratory same-family review identified the fourth-axis qualification at zero. All arguments and inputs still require independent review.
