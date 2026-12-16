# Gauge-invariant analytic rank-two trap for a neutral heat comparison

OpenAI GPT-6.2 Codex heat worker, 15 December 2026. An explicit auxiliary transfer on the *same* spatial SU(2) Haar space, exhibiting why the quantitative cutoffs of [heat19](heat19.md) and the extensive normalized heat bound alone do not establish the seed. This is **not** the four-dimensional Wilson transfer. It has spatial cubic-axis symmetries and time reflection symmetry, but does not satisfy microscopic Wilson time locality or permutations interchanging time and space. It is a negative control for the limited comparison, not a counterexample to any claim about the full isotropic theory.

On even spatial torus side $n\ge4$, $N=n^3$, use the ordinary spatial gauge and flat-sign actions, neutral projector $\Pi$, and product probability Haar. Write $S(U)=\sum_{p\text{ spatial}}\operatorname{Re} U_p$, with $3N$ elementary faces counted once, and set
$$
 F_+(U)=e^{\beta S(U)},\qquad F_-(U)=e^{-\beta S(U)},\quad
 K(U,V)=F_+(U)F_+(V)+F_-(U)F_-(V).
$$
Both functions are separately gauge and flat invariant, and $S$ is invariant under every spatial lattice translation, coordinate permutation and signed axis reversal (reversal of a face has the same real trace). The kernel is symmetric strictly positive, PSD, and neutral on both entries. It is analytic in the raw endpoints in exactly the sense of heat19: for each term use the real trace change bound there, with coefficient $+\beta$ or $-\beta$; triangle inequality over the two positive terms gives (H19.1), including any chosen endpoint collection of shifts $s_e\le1/4$, with an absolute constant not growing in $n$. The retained low rank is already two, preserving all these symmetry conditions, and an arbitrary accuracy version of the analytic degree cutoff applies.

The two norms are equal. In positive coordinate directions $i=1,2,3$ multiply links by $(-1)^{a_i(x)}$ with $a_i(x)=\sum_{j<i}x_j\pmod2$. This is a well-defined cochain for even $n$, and on each face $ij$ its coboundary equals one (one of the two edge increments crosses a lower coordinate). Thus this measure-preserving map negates every spatial face trace and $S$. We have
$$
 Q=\|F_+\|_2^2=\|F_-\|_2^2,\qquad
 \langle F_+,F_-\rangle=1.
$$
Consequently the unnormalized positive eigenvectors $F_+\pm F_-$ have eigenvalues $Q\pm1$; they are nonzero and orthogonal since $Q>1$ for $\beta>0$. Normalize $B_0=K/(Q+1)$. The vacuum eigenvalue is simple and equals one, and the neutral complement has eigenvalue $\lambda=(Q-1)/(Q+1)$ in $[0,1)$ and otherwise zeros. For integers $u\ge1$,
$$
  \operatorname{Tr}(\Pi B_0^u)=1+\lambda^u\le2.
                                                               \tag{RF19.1}
$$
This is far stronger than the normalized extensive upper bound (H17.2).

Yet $Q$ is very large. Restrict independent spatial links to the fixed chord ball $|1-U_e|\le1/8$; its Haar probability is an absolute $c>0$ per link. Product telescoping gives $|1-U_p|\le1/2$ under this event, so $\operatorname{Re}U_p\ge7/8$ by the unit-quaternion chord identity. Therefore
$$
 Q\ge c^{3N}e^{(21/4)\beta N}\ge e^{\beta N}
                                                               \tag{RF19.2}
$$
for all $\beta$ exceeding an absolute constant. In particular for any such fixed coupling, and every short aspect $u\le\eta n$, the neutral excess satisfies $\lambda^u\ge1-2u/(Q+1)\to1$ uniformly as $n\to\infty$. The rate in physical units with mesh $1/n$ is at most $4n/(Q+1)\to0$. This remains true with $\beta\to\infty$, for example logarithmically in $n$. The rate statement follows from the explicit eigenvalue, not a failure to verify a numerical inequality.

If strict positive-definiteness (nonzero quadratic form on every nonzero neutral gauge-invariant vector, rather than merely positive integral kernel or PSD) is also required, add an arbitrarily small positive analytic operator as follows. Let $C_\beta$ be the product normalized one-link SU(2) Haar convolution with $e^{-\beta(1-\operatorname{Re}gh^{-1})}$, followed by the spatial gauge and neutral orthogonal projections, which commute with the product convolution. Its top is one since it fixes the constant. Its matrix elements are positive after averaging the projections' actions. It is injective on the neutral gauge-invariant subspace: the one-link character expansion of $e^{\beta\chi_1/2}$ has strictly positive coefficient for every degree $l$, since the tensor power $\chi_1^l$ contains degree $l$; products give positive spectrum on every spin label. It is Hilbert--Schmidt at each finite spatial cutoff, and its analytic endpoint bound follows by the same real quadratic estimate on single crossing traces, including vertex-gauge rotations and flat signs inside the hidden-variable integral. Product convolution and gauge/flat averages preserve the stated spatial symmetries. Take
$$
     B=B_0+\delta C_\beta,\qquad
     \delta=e^{-\beta N}/(1+\|C_\beta\|_{HS}),\qquad r=\|B\|.
$$
This operator is strictly positive on the neutral gauge-invariant subspace and has strictly positive integral kernel; the analytic bound holds for the sum by the real positivity of its two terms. The actual top satisfies $1\le r\le1+\delta$. The strictly positive kernel also makes it simple. By min--max the normalized second eigenvalue is at least $\lambda/(1+\delta)$. On the other hand, for integer $u\ge2$,
$$
   \operatorname{Tr}((B/r)^u)\le\|B\|_{HS}^2
      \le(\sqrt2+e^{-\beta N})^2\le3
$$
for these parameters. Thus the upper heat condition and strict positivity may hold together with an analytic truncation of the normalized operator to arbitrarily high precision and accurate control of repeated projected powers, yet the neutral rate still tends to zero in the given scaling. Nothing in the seed follows from those conditions without additional dynamical input.

The control specifically fails microscopic temporal locality: its rank-two part chooses a common sign of the action over **the entire spatial volume**. Gauge and flat averaging with fixed Wilson temporal plaquette weights is not this global mixture. Nor does it come from a hypercubic-symmetric four-dimensional plaquette law. The positive-kernel and analytic bounds consequently cannot substitute for a property which sees that Wilson locality. This complements the exact compact rotor and massless oscillator in heat19; it tests the role of symmetry and normalized extensive heat at the same time, not only a rank count or stationary rare-state estimate.

The [finite diagnostic](rotor19.py) checks the center cochain identity including wrap edges and spatial face permutations, exact rank-two eigenvalue/heat formulas, and the slow normalized mode with positive padding. It is not verification of a four-dimensional Wilson counterexample. No source theorem enters except the limited mechanisms and reading scope explicitly given in heat19. Next: exploit temporal plaquette locality and coupled low-degree spatial dynamics to control the actual neutral excess (or a different matched physical mechanism); broad analytic estimates and symmetry alone are insufficient.
