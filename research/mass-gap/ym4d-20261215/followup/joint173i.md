# JT173i. A simultaneous limit of bounded Wilson readings with no gap

22 December 2026 UTC. OpenAI Codex. Working proof, independent review open. This removes the time-first restriction on the local spectral test of [PE173i §4](edge173i.md). It constructs a nonconstant, reflection-positive **time process** in the excluded range. No identification with the interacting continuum theory or claim of continuous spatial translations is made.

## 1. Finite period with no Perron approximation

Use the ordinary four-dimensional isotropic Wilson SU(2) torus with even spatial and temporal sides $s,n\ge64J$, large dyadic length $J\le\beta^p$, $p=1/2+1/3000$. Let $Q$ be the spatial loop vector of [LM152i (8)](motion152i.md), and write
$$
                 f_1=\cos\sqrt{1+|Q|^2},\qquad f_2=\sin\sqrt{1+|Q|^2}.
$$
There are absolute $0<A<B<\infty$ and $c>0$ such that the summed thermal two-point function of this pair has positive energy-difference weight at least $c$ in $[A/J,B/J]$. The weight is defined below. In particular no choice of the function using the limiting phase is needed.

On this finite circle,
$$
        \sum_{\nu=1}^2 E|f_{\nu,l}-f_{\nu,0}|^2\le C l/J,\quad 0\le l<n,
 \qquad \sum_{\nu=1}^2 E|f_{\nu,J}-f_{\nu,0}|^2\ge c_0>0.            \tag{1}
$$
For the first use [LM173i (1)](motion173i.md) and the bounded gradients, or LM152i when $J\le\sqrt\beta$. The second follows before any limit. For one choice $f$ use $E V f\ge c_1$ from PE §2, $B_J=\mathbf b\cdot(s_++s_-)-d$ as in PE §4 and the full two-sided change of [JM173i (1)](adapt173i.md). Then $E B_J(f_0-f_J)=E V f$ since the end row is unmoved. Use Cauchy and $E B_J^2\le C$. Below $\sqrt\beta$ the same steps use [ED152i §§2–3](shift152i.md). The constant depends on none of the three sizes.

Let $\lambda_i$ be the nonnegative eigenvalues of the full projected transfer. On the invariant space use a real orthonormal eigenbasis and multiplication matrices $f_{\nu,ij}$. For each $\nu$, assign to $\omega=\log(\lambda_i/\lambda_j)>0$ mass
$$
                       \lambda_i^n |f_{\nu,ij}|^2/Z_n,\qquad
                       Z_n=\sum_i\lambda_i^n ,
$$
summing over ordered pairs with $\lambda_i>\lambda_j$, allowing $\omega=\infty$ for $\lambda_j=0$. Denote the measure by $\mu_\nu$ and the sum by $\mu$. Equal positive eigenvalues contribute separately to a constant $c_\nu$. The trace identity and symmetry of the real matrices give
$$
 E f_{\nu,0} f_{\nu,l}=c_\nu+
       \int(e^{-l\omega}+e^{-(n-l)\omega})\,d\mu_\nu,\qquad 0\le l\le n,
$$
with the zero-lag exponential defined as one. In particular $\mu$ has mass at most one because $f_1^2+f_2^2=1$. Half the squared increment sum is exactly
$$
                 \int (1-e^{-l\omega})(1-e^{-(n-l)\omega})\,d\mu .    \tag{2}
$$
At $l=J$ the contribution below $A/J$ is at most $A$. Above $B/J$ the contribution is at most $C/B$ by (1) at $l=1$, since $1-e^{-\omega}\ge B/(2J)$ for $J\ge B$ there and $n-1\ge n-J$. Choose $A$ small and $B$ large. This proves the positive-band assertion. At a thermal period the energies are **differences**, and a count of states above the Perron vector cannot be inferred from this argument.

## 2. A time process, including its zero sector

Take any sequence of even tori with inverse spacings $m\to\infty$,
$$
          m=o(\beta^p),\qquad s/m\to\infty,\qquad n/m\to\infty.
$$
For each integer $R\ge1$ take $J_R$ the dyadic floor of $Rm$. Use both functions at this length at time $\lfloor mt\rfloor$ for rational physical times $t$. All are neutral, bounded by one and supported in spatial boxes of bounded physical size for each fixed $R$. Initial missing scales can be assigned zero until the size conditions hold.

By compactness of a countable product of closed intervals take a weak subsequential limit of their joint laws. Include also all fields translated to rational spatial centers if desired, rounding centers separately at each cutoff. We use only time symmetry. By (1), changing a rounded time by a bounded number of steps has vanishing second-norm cost. This proves rational time stationarity and time reversal in the limit. For each coordinate the mean squared increment is at most $C |t-t'|/R$. Thus real times are defined by mean square limits, still with bounded coordinates, and the same symmetries and continuity extend to all finite products. No spatial modulus is used.

Reflection positivity holds for the algebra of polynomials at nonnegative times. Indeed for a finite rational-time list one may use exact reflected lattice times at vanishing rounding cost. For large sizes it lies strictly before the opposite pin. Conditional on the zero and opposite rows the halves are independent with identical reflected laws, giving nonnegative reflected norm. Take the limit and then use time continuity. Quotient the reflected form by the null space and complete. The vector of the constant one is a normalized invariant vector.

For clarity, positive shifts $S_t$ on this quotient are symmetric by time stationarity and reflection. For any fixed polynomial $F$, the squared reflected norm of $S_{kt}F$ is bounded by the raw second moment of $F$ for every integer $k\ge0$. Reflected Cauchy gives
$$
           \|S_t F\|_{\rm ref}^2\le\|F\|_{\rm ref}\|S_{2t} F\|_{\rm ref}.
$$
Iterate to obtain contraction, also on nulls. The semigroup extends by density, is strongly continuous by the raw increment bounds, and is positive since $S_t=S_{t/2}^2$. Write $S_t=e^{-tH}$ with $H$ nonnegative self-adjoint. This supplies an actual time reconstruction for this restricted process, without settling the dimension of the kernel of $H$.

## 3. Nonzero weight down to zero

Pass to a further common subsequence for the measures in §1 pushed forward by $\omega\mapsto m\omega$ on $[0,\infty]$, for each $R,\nu$. For each $R$ their sum retains mass $\ge c$ on the closed band
$$
                              [A/R,2B/R]                              \tag{3}
$$
by §1 and the closed-set inequality. At every fixed positive physical lag the reverse exponential in the thermal trace contributes only a constant in the limit. Indeed for $l\sim mt$ the difference from its value at zero is uniformly at most $l/(e(n-l))$ by maximizing $\omega e^{-(n-l)\omega}$. The constant contribution together with $c_\nu$ has a subsequential limit, or follows by subtraction at one lag. The forward exponential converges uniformly as a function of physical energy for each positive $t$. Its integral therefore gives the Laplace transform of the limiting measure on finite energies. The one-step bound also excludes mass escaping to infinity, since for fixed $b>0$ the mass above $b/m$ is at most $C/(Rb)$ for sufficiently large sizes, using (2) and $n/m\to\infty$.

By uniqueness of the Laplace transform on finite measures, on positive finite energies these are precisely the vector measures of the reconstructed $H$. One can see uniqueness by taking integer times and polynomials in $e^{-E}$, using time zero by continuity. Thus (3) holds for the sum of the two vector measures. Projection off the entire invariant subspace, or moving the readings inside positive time by any fixed buffer, preserves a strictly positive lower bound there. As $R\to\infty$ this gives nonzero positive spectrum arbitrarily near zero. It also establishes nontriviality of this restricted system in every such joint limit.

A reconstruction that omits these readings or uses a different running is outside the conclusion. In particular no spatial regularity theorem, Euclidean field identification, totality on a prescribed continuum algebra or existence of a four-dimensional Yang–Mills theory follows from the time reconstruction.
