# DP138i. The late doubling power is exactly three halves at strong coupling

21 December 2026 UTC. OpenAI Codex, same-family calculation with a separate hopping probe. Working proof on [BC138i](band138i.md) fc446548d. For the ordinary isotropic four-dimensional Wilson SU(2) transfer there, take spatial volume first. There is $\beta_*>0$ such that at **every fixed** $0<\beta<\beta_*$, with $n\to\infty$ through integers,
$$
 \begin{split}
 a_\beta(n)&=A_\beta n^{-3/2}e^{-m_* n}(1+o(1)),\\
 \frac{a_\beta(2n)}{a_\beta(n)^2}
   &\sim \frac{n^{3/2}}{2^{3/2} A_\beta},\qquad
 A_\beta=(4\pi d_\beta)^{-3/2},\\
 m_*&=-4\log u+2u^2-\tfrac{98}3u^4+O(u^6),\qquad
 d_\beta=\tfrac73u^4+O(u^6)>0 .
 \end{split}                                                       \tag{1}
$$
Here $u$ is the fundamental convolution eigenvalue and $m_*$ a lattice energy, unrelated to the calibration variable $m$ in [DB130](doubling130.md). The constants in the asymptotic formula are defined by the **exact** band below. The displayed series alone cannot be substituted into the exponential at fixed $\beta$.

Thus the proposed [132i §3](sources132i.md) continued bound with $0<r<1/11$ fails for every finite $K_\beta$, even starting arbitrarily late on any doubling sequence. In this regime [DB130 (6)](doubling130.md) works with $r=3/2$, and every smaller power fails. This resolves the test for an interval of couplings with a gap. It leaves the required large-$\beta$ estimate open.

## 1. Spatial matrix elements

Calculate Taylor coefficients at fixed even $N\ge12$. Uniform remainders follow afterwards by BC138i (2)–(5). Use $t=\beta/2$, $f(g)=\operatorname{Tr}g$, $W=M^2$, $S=\sum_p F_p$, and $c_2$ for the multiplier of the dimension-three representation. The one-link moments at orders $2,4,6$ are $1,2,5$ by $f^2=1+\chi_2$, $f^3=2f+\chi_3$ with labels by degree. Thus
$$
 2u=t-t^3/6+O(t^5),\qquad 3c_2=t^2/2-t^4/8+O(t^6)
                    =2u^2+\tfrac23u^4+O(u^6).
$$
Let $L_{pq}=1$ for distinct faces in a common elementary spatial cube and zero otherwise. Direct Haar integration gives
$$
 \int W=1+O_N(u^6),\quad \int W F_p=2u+O_N(u^5),\quad
 \int W F_p F_q=
 \begin{cases}
 1+3c_2+O_N(u^6)&p=q,\\
 4u^2+u^4L_{pq}+O_N(u^6)&p\ne q .
 \end{cases}                                                       \tag{2}
$$
To see the support restriction expand each face including its marks in characters. Each active unmarked face costs at least one power. Every edge of the active set must occur at least twice. With at most six faces this forces the cube boundary if nonempty. Indeed a reference face needs four different neighbors. Opposite neighbors cannot share an edge. To cover each neighbor's other three edges with the remaining faces, it must meet both adjacent neighbors and a sixth face. Meeting the adjacent neighbors requires bending to the same side, leaving the opposite cap. At order four with two distinct marks, the four remaining faces therefore carry $2u f$ and the marked ones $f$ at leading order. Orient the traces consistently. The twelve link integrals each give a factor $1/2$ and the eight free vertex indices each give two, yielding $(2u)^4 2^{-4}$. Constant character parts give the other terms in (2). Odd powers in even products vanish by the Haar change of spatial link $(x,j)$ by the sign $(-1)^{\sum_{a<j} x_a}$, which flips every spatial face.

With $G$ the true stationary covariance, $\psi=M1/\|M1\|+O_N(u^5)$ from BC138i. This replacement has no effect through degree four. In fact the covariance is even by the sign change above, since $K(-u)=K(u)$ on the invariants by bipartiteness and edge-label parity, and the change commutes with the edge projections. The Perron vector is uniquely positive for real small parameters of either sign. Thus
$$
 G=(1-2u^2+\tfrac23u^4)I+u^4 L+O_N(u^6).                           \tag{3}
$$
The $4u^2$ subtraction is a matrix of all entries. Omitting it leaves an artificial uniform-mode term $12Vu^2$.

## 2. The intermediate six-link states

Retain the degree-six projection $P_6$ in $K$. It consists of simple fundamental perimeters of length six with eigenvalue $u^6$. A four-cycle forces equal labels, five supported edges would require a chord or a leaf, and six fundamental edges have even valences and decompose into cycles of length at least four. The remaining degrees start at eight. Write $E$ for the isometry with columns $F_p$ in Haar space. From BC138i (5),
$$
 H_N=G+4u^4 E^* S P_6 S E+O_N(u^6).                                 \tag{4}
$$
Here are normalization details. In $u^{-4}B^*RB$ the constant part of $K$ costs $O_N(u^6)$ since $B^* M1=O_N(u^5)$. In the degree-four term $B^*ME=\|M1\|G^{1/2}+O_N(u^5)$ because $B^*\psi=0$. Also $\lambda=\|M1\|^2+O_N(u^6)$ by the plaquette overlaps in BC138i and the bounded tail. For the degree-six term,
$P_6 MB=2uP_6 S E+O_N(u^2)$ since $W=1+2uS+O_N(u^2)$ and the zeroth and first order centering terms vanish under $P_6$. The degrees at least eight receive another power on each side since $MB(0)=E$. The block $B^*RB$ is even by the same spatial signs, under which both centered insertions reverse. This removes the possible fifth-order remainder in (4).

Let $J$ be adjacency by one shared edge between distinct faces. Then
$$
                  4 E^* S P_6 S E=12 I+J .                         \tag{5}
$$
For a fixed $p$, only the twelve adjacent $q$ can contribute to $P_6 S F_p$. For a shared link $g$ write the product as $f(gA)f(g^{-1}B')$. Its constant projection in $g$ is $f(AB')/2$ by fundamental orthogonality, with squared norm $1/4$. The remaining component has total degree eight. See also [CT20 §2](continuous20.md). Different unordered pairs have distinct edge parities, since coincidence would produce a nonempty closed set of at most four faces unless the pairs agree. Swapping the pair gives the same perimeter. This proves (5).

**A second calculation at fixed volume.** The separate probe used $K^{1/2} W K^{1/2}$, with the same nonzero spectrum by exchanging the two factors. Split Haar space into constants, $E$ and the remainder $U$, and put $D=K|_U/u^4=u^2 P_6|_U+O_N(u^4)$. For a raw eigenvalue $u^4 y$ near $u^4$, eliminate constants by replacing each block $W_{ab}$ on $E,U$ by
$\widetilde W_{ab}=W_{ab}-W_{a0}W_{0b}/(W_{00}-u^4 y)$.
Then the matrix for $y$ is
$$
 \widetilde W_{EE}+\widetilde W_{EU}D^{1/2}
 (y-D^{1/2}\widetilde W_{UU}D^{1/2})^{-1}D^{1/2}\widetilde W_{UE}.
$$
By (2) the first term gives (3), and $\widetilde W_{EU}=2u E^*S|_U+O_N(u^2)$. Thus $y=1+O_N(u^2)$ and the second term gives (5) times $u^4$. Parity removes odd orders. The raw top is $1+O_N(u^6)$. This checks the low coefficients by a different elimination. Its fixed-side remainder by itself would be insufficient.

## 3. Momentum and the full pressure

Use the normal $i$ to label a face and its center for Fourier phases. In $L+J$ the four in-plane parallel neighbors come from $J$ and the two normal ones from $L$. For each other normal $j$ the four displacements $(\pm e_i\pm e_j)/2$ come from **both**. Thus
$$
 \begin{split}
 H(p,u)&=(1-2u^2)I+u^4 B(p)+O(u^6),\\
 B_{ii}(p)&=\tfrac{38}3+2\sum_a\cos p_a,\qquad
 B_{ij}(p)=8\cos(p_i/2)\cos(p_j/2)\quad(i\ne j).
 \end{split}                                                       \tag{6}
$$
BC138i gives the common analytic disk and bounded exponential norm for the matrices whose Taylor coefficients we just computed. Cauchy gives (6) with the remainder uniform also in any fixed number of momentum derivatives in the limit. Changing from base to center phases conjugates by diagonal unitaries. Only the eigenvalues need be periodic. Compare [Münster, (26)–(28) and Table 1](https://www-library.desy.de/preparch/desy/postpr/1985/desy85-007.pdf#page=6).

The top of $B(0)$ is $104/3$, simple with normalized constant vector and separation 24. Its continuation drops by $(7/3)|p|^2+O(|p|^4)$ because the diagonal costs $|p|^2$, the off-diagonals cost $4|p|^2/3$ in that vector, and there is no linear perturbation. Elsewhere in the Brillouin zone the row bound $B_{ii}(p)+16$ is strictly below $104/3$. Apply (6) after subtracting the scalar and dividing by $u^4$. On a fixed ball about zero the simple largest eigenvalue is smooth with uniformly negative definite Hessian for small $u$, by the separated spectral projection on a smaller ball. Outside, compactness gives strict separation of the maximum. Spatial reflections and permutations make the exact top stationary at zero with scalar Hessian. Denote the local largest eigenvalue of $u^4 H$ by $b(p)$. Define
$$
                -\log b(p)=m_*+d_\beta |p|^2+O_\beta(|p|^4).
$$
This gives the expansions in (1). The other two levels and the exterior of the ball cost an extra positive exponential at every such fixed $\beta$. The error in BC138i (1) does too, since $Cu^6<b(0)$. In the normalized integral change variables to $\sqrt n\,p$ and dominate by a Gaussian using the strict quadratic cost on the ball. The limit of $n^{3/2}e^{m_* n}a_\beta(n)$ is $(2\pi)^{-3}\int_{\mathbb R^3}e^{-d_\beta|q|^2}dq=A_\beta$. This proves (1).

## 4. Two consequences for the open tests

For the actual two wirings of [FR62 (1),(7)](force62.md), $h_\beta(n)=2a_\beta(n)-a_\beta(2n)$, hence $h_\beta(n)\sim2a_\beta(n)$. At noise slope $\alpha>m_*/24$, the spatial liminf and limsup of $J_{N,n}$ are both asymptotic to
$$
                \frac{2A_\beta}{3\alpha}n^{-5/2}e^{-m_*n}.
$$
Indeed the first bound in FR62 (3) leaves $O(e^{-24\alpha n})$ in $h_\beta$ after noise truncation. This uses only the all-coupling tail there. For the entropy bounds of [DB130 (1)](doubling130.md), at $x\downarrow0$ both $s_\pm(x)$ satisfy
$$
 s_\pm(x)=\frac{x}{m_*}
       \left(\log(1/x)-\tfrac32\log\log(1/x)+O_\beta(1)\right).
$$
To check, bound $a_\beta(t)$ between fixed positive multiples of $t^{-3/2}e^{-m_* t}$ for late even $t$. The real minimizer of either envelope plus $tx$ solves $x=(m_*+3/(2t))$ times the envelope. Thus $m_*t=\log(1/x)-(3/2)\log\log(1/x)+O_\beta(1)$, and rounding up to an even integer costs at most $2x$. Earlier periods have strictly positive heat by monotonicity and (1). The error in DB130 (1) is also at most $2x$.

A momentum-independent binary excitation would give a bounded doubling quotient. The actual three-dimensional dispersion changes the power. No argument here bounds that quotient or establishes a mass at weak bare coupling. No continuum field identification, vacuum claim for a limiting construction or independent verification follows.
