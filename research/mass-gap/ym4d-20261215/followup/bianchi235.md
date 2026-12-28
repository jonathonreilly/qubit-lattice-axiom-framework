# SB235. Resolving the signed response by a face operator

28 December 2026 UTC. Keep $h,J,Z,B,v,L,W$ of [SC235](signed235.md) on the same isotropic pure SU(2) Wilson sequences with all four bases. For cyclic traversals of each face, define a nonnegative operator $\mathcal A$ on the full quaternion output below. At flat links it has infinite-volume symbol $d$ on the whole embedded imaginary two-form space, including the part missed by the curl. It is an auxiliary operator on faces of the four-dimensional lattice. Its spectrum is unrelated by any assumption here to the physical transfer spectrum.

For a fixed smooth real $f$ on $[0,64]$ put
$$
 \begin{aligned}
 \mathcal R_m(f)&=\beta E\langle h,f(\mathcal A)Z\rangle/W,\\
 \Xi(f)&=4\int f(d)\left(\tfrac54+\frac4d+
            \frac{2\sum_\mu\sin^2 k_\mu}{d^2}\right)\frac{d^4k}{(2\pi)^4},\\
 a_m&=\|L\|^2/W,\qquad
 e_m=a_m+\beta\|Jv\|^2/W-(1+32I).
 \end{aligned}
$$
On all [HH234](horizontal234.md) sequences,
$$
 \boxed{\quad \mathcal R_m(f)=-\Xi(f)-f(0)e_m+o_f(1+a_m),
                  \qquad\liminf_m e_m\ge0.\quad}                 \tag{1}
$$
In particular with $a_m$ bounded the entire undetermined term on these smooth tests acts by evaluation at zero. This does not assert a total-variation bound or the existence of a zero eigenvalue. For a fixed smooth $0\le\chi\le1$ equal to one through $1/2$ and zero from one onwards, take $\chi_\epsilon(s)=\chi(s/\epsilon)$. Then for **every** fixed $0<\epsilon<1$,
$$
 \limsup_m \mathcal R_m(\chi_\epsilon)\le-\Xi(\chi_\epsilon),
 \qquad \Xi(\chi_\epsilon)=\frac{3\epsilon}{2\pi^2}\int_0^1\chi(t)\,dt
                       +o(\epsilon) .                             \tag{2}
$$
Thus the negative response is required even on a test supported exactly in $\mathcal A\le\epsilon$. The limits take $m$ first.

## 1. A nonlinear identity with a linear action on the face field

For $i<j$ use the two paths $A=U_i(x)U_j(x+i)$, $B'=U_j(x)U_i(x+j)$ between opposite corners, and put $F_{ij}=A-B'$. Extend by antisymmetry. If $R_c$ denotes the prefix from $x$ to the chosen corner along the cyclic word $A(B')^{-1}$, the map
$$
    (\mathcal I Y)_{p,c}=R_c^{-1}Y_p(B')^{-1}R_c/2
$$
is an isometry and $h=\mathcal I F$. Define $S Y$ by the real scalar product of each $Y_p$ with $(A+B')/2$. In pinned boxes one may include pure pin faces to complete boundary cubes. Their action adds a field-independent constant, and all derivatives use free links only. On each three-cube having all six faces present define
$$
 (D Y)_{ijk}(x)=\sum_{\rm cyc(i,j,k)}\left[
 U_i(x)Y_{jk}(x+i)-Y_{jk}(x)U_i(x+j+k)\right],\qquad i<j<k .
$$
Exactly $S F=0$ by equality of the path norms and $D F=0$ by cancellation of each of the six ordered length-three paths. This Bianchi identity uses noncommuting products, with the endpoint on the final link essential. Compare Simon Catterall and Anosh Joseph, [§2.7 (42)](https://arxiv.org/pdf/1108.1503), on the forward Bianchi identity in a different lattice model. Here everything follows by expansion.

Set
$$
 \mathcal A=JJ^*+\mathcal I(D^*D+S^*S)\mathcal I^*
                        +(1-\mathcal I\mathcal I^*).
$$
It is positive semidefinite with norm below 64. The six terms per cube and four incident cubes per face give $\|D\|^2\le24$. Also $\|S\|\le1$ and $\|J\|^2\le24$. The exact identities give $\mathcal A h=JJ^*h$. Thus for $p(s)=(f(s)-f(0))/s$,
$$
 W[\mathcal R_m(f)-f(0)\mathcal R_m(1)]
           =E\operatorname{div}\big(J^*p(\mathcal A)Z\big).         \tag{3}
$$
Indeed move one factor $\mathcal A$ onto $h$, then use $J^*h=\nabla V$ and Wilson integration by parts. There is no commutation of $JJ^*$ with the other summands.

At the flat field $J=\mathcal I T$ where $T=-g\wedge$ on imaginary links, and $D=-g\wedge$ on all quaternion faces. On imaginary faces $TT^*+D^*D=d\mathbf1$ by the exterior algebra identity, or by choosing the first complex coordinate along $g$. Real faces have the additional identity from $S^*S$ and the complement of the embedding has eigenvalue one. In particular $J^*p(\mathcal A)=p(d)J^*$ at flat links.

## 2. The smooth spectral test

For fixed polynomial $p$ and bounded $a_m$ apply the preceding weak derivative calculation to (3). The terms with a derivative on $Z$ see exactly the same horizontal multiplier $p(d)T^*$ as before. Those with a derivative on $J^*p(\mathcal A)$ vanish after freezing. Indeed after tracing over link tangents that derivative is a linear functional on face outputs invariant under simultaneous constant color conjugation at identity links. It annihilates the imaginary quaternions. At constant velocities each face word has zero first derivative there, so its second derivative is purely imaginary by the unit norm. This reasoning does not need reflection covariance of the extension away from flat fields. The remaining contraction is the averaged four-corner one of the preceding Fourier calculation. Consequently (3) divided by $W$ tends to
$$
   -4\int p(d)\left(d+4+|1-e^{ik_1}|^2+
                                 8\sin^2 k_1/d\right)\frac{d^4k}{(2\pi)^4}
       =-\Xi(f-f(0)).
$$
Use permutation symmetry in the last step.

For uniformity approximate $p$ in Chebyshev polynomials $T_n$ of $M=\mathcal A/32-1$. The cosine coefficients of $p(32(1+\cos\theta))$ decay faster than every inverse power by repeated integration by parts on the circle. The matrix norm of $T_n(M)$ is at most one, and its derivative in any one unit link coordinate has norm $O((1+n)^2)$ independently of the volume. In fact the recurrence gives, for $n\ge1$,
$$
  \partial T_n(M)=U_{n-1}(M)\partial M+
       2\sum_{j=1}^{n-1} U_{n-1-j}(M)(\partial M)T_j(M),
$$
where $U_l(\cos\theta)=\sin((l+1)\theta)/\sin\theta$ has norm at most $l+1$ and $\partial M$ is bounded by local incidence. In local product frames the same bounds with constants apply to $J^*T_n(M)$.

Each output and input pair in this last matrix or its derivative has distance at most $C(1+n)$. Each row or column therefore encounters at most $C(1+n)^4$ partners even on thin tori or pinned domains. In the trace in (3) a term differentiating the matrix costs at most $C(1+n)^2$ times a local sum of squared velocities at the input face, including the frame correction. A derivative on $Z$ costs a constant times this sum plus a constant times the sum over pairs of face links of $|v_i||L_{kj}|$, with $j$ the traced output link. Summing and using Cauchy bounds the absolute integrated divergence by
$$
           C(1+n)^6 W(1+\sqrt{a_m}).
$$
Thus the series converges uniformly after this normalization. At each finite size it also represents (3) by convergence of the differentiated matrices. This proves the smooth extension for bounded $a_m$ and bounds the right side of (3) by $O_f(W(1+\sqrt{a_m}))$ for all $a_m$.

By RG233, $\mathcal R_m(1)=-2-a_m-\beta\|Jv\|^2/W+o(1)$, and $\Xi(1)=3+32I$. This proves (1) along bounded-cost subsequences and along $a_m\to\infty$ by the last bound, hence on all sequences. The lower on $e_m$ follows from the two positive costs in HH234 and the preceding calculation. For (2), subsequences with $a_m\to\infty$ have limit minus infinity. For the small-$\epsilon$ coefficient use $d=|k|^2+O(|k|^4)$ near zero so the full density factor before normalized measure is $24/|k|^2+O(1)$. Spherical integration in four dimensions gives (2).

**Decision.** The part orthogonal to ordinary curl no longer has to be left uncontrolled at every fixed frequency. Test a strict lower over the negative value in (2) at one fixed small scale, or a joint estimate against the positive excess $e_m$. A bound that discards $O(\epsilon)$ after multiplying by $\beta$ may discard the entire required contribution. CF234 bounds a vertex Laplacian and supplies no direct spectral lower on $\mathcal A$. No physical transfer heat estimate, vacuum selection or total matching follows.

[Finite controls](bianchi235.py) verify the cubic identity, the flat complement and the order of matrix derivatives. They reject changing the final endpoint and commuting matrices in the divergence. Same-family working argument and hostile reading only. No independent or formal verification. Searches for Wilson covariant exterior difference and plaquette Bianchi on main found no matches. The open PR search surfaced #10172 concerning a distinct use of Bianchi. The external identity above was read at its source. No supersymmetry or external analytic estimate is used.
