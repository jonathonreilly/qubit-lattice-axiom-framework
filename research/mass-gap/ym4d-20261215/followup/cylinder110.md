# CY110. A second visible phase forces exponentially small splitting

20 December 2026 UTC. Working argument on the Wilson inputs below. Same-family adverse readings, independent and formal verification open. No empirical input or assumed running. The upper on heat in this note is a **hypothesis**.

## 1. A threshold with no strict margin if the match moves

Use isotropic pure four-dimensional Wilson SU(2), probability Haar and plaquette exponent $\beta$ times half trace, $0<\beta<\infty$. Write $m=1/a\to\infty$ for inverse spacing. At each coupling take infinite volume first as in [MI107](mixtures107.md). Assume [PE55 §1](period55.md) and the component inputs of [PH70 §1](phase70.md) and [MA63](match63.md), in particular stationary Gibbs components invariant under signed permutations of all four axes, and MA63 (1) on each. Separately use an ordinary periodic spatial cube of even side $s$, $S=s/m\to\infty$. Let $R$ be its stationary transfer with temporal links integrated and both spatial half weights, divided by its true Perron value $\lambda_s$. In row probability coordinates the first eigenvector is $1$ and the eigenvalues are
$$
 1=r_0>r_1\ge r_2\ge\cdots\ge0,\qquad
 G_s(B)=\log\operatorname{Tr}R^B,\quad
 d=\log\lambda_s-s^3p,\quad 0\le d\le 14G_s(s/2)/s ,
$$
where $p$ is infinite-volume pressure in the same convention. The bound for $d$ is PE55 (1). All transfer computations include the full physical spectrum. The kernel extended to raw rows kills gauge noninvariants. Fix even $B$ with $B/m\sim C_*\log S$, $0<C_*<\infty$.

**Finite-volume implication along a sequence.** Suppose for some $\alpha>0$
$$
                e^{G_s(B)}\le 2+O(S^{-\alpha}).                    \tag{1}
$$
Suppose two of the specified components, allowed to vary with cutoff, have means of a real $[0,1]$ gauge-invariant reading in a box of widths $\le Wm$ differing by at least $\delta>0$ uniformly. $W,\delta$ are fixed. Then for some fixed $c>0$,
$$
             \boxed{\quad sd+1-r_1^s\le O(e^{-c S}).\quad}          \tag{2}
$$
There is no assumption that the components are related by a symmetry interchanging them. The proof uses both the four-cube and a periodic insertion that retains the component close to the Perron vector.

**Matched consequence.** Use the total matched completion, dyadic running, phase inputs and uniformly integrable raw squares of [MC107](match107x.md) and MI107, with constants and buffered local generators. It suffices along a subsequence of that match that
$$
           e^{G_s(B)}\le 2+\epsilon_S,\qquad
          \epsilon_S\ge0,\qquad S^k\epsilon_S\to0
                         \quad\text{for every fixed }k>0 .          \tag{3}
$$
In particular $G_s(B)\le\log2$ is allowed. One may use $e^{-\Delta}\ge 1/2-\epsilon_S$ instead, $\Delta=2G_s(B)-G_s(2B)$, since $G_s(B)\le\Delta$ and a constant factor in the error is harmless.

Either the vacuum is simple or the matched completion is entirely static of dimension two. Thus **one nonstatic matched reading**, such as a positive limiting reflected return difference at two fixed positive delays, suffices with (3) for a simple vacuum. The positive spectrum on the indicated match is bounded below by $3/C_*$ by MC107 (1),(7) and MI107 §2. With simplicity this bounds the norm on the whole vacuum complement over every fixed physical increment $D>0$ by $e^{-3D/C_*}$, including every normalized survivor after arbitrary waits in that completion. Without any motion witness even the strict margin $e^{-\Delta}\ge 1/2+e^{-o(S)}$ suffices for simplicity, where the positive added quantity has log magnitude $o(S)$. These statements weaken the margin in [round 109 (1)](sources109-slow.md). Neither the heat hypothesis nor the nonstatic match is established.

## 2. Two isolated low eigenvalues

Symmetrize the reading over the finite group of all signed permutations about a lattice center, enlarging its box by a fixed factor. Its two means $c_i$ are unchanged. Use the same centered box of even width $w=O(m)$ in all axes, including a margin. For each component take the nonnegative unit boundary vector $\ell_i$ from PE55 (2), with extension reproducing the entire history in the interior of a spatial half-side box. In stationary row law $\pi$ and path law $P_s$,
$$
 \langle\ell_i,R^t\ell_i\rangle\ge e^{-td},\qquad
 \left\|\sqrt{d\widehat\mu_{i,[0,w]}/dP_{s,[0,w]}}-\ell_i(X_e)\right\|_2
       \le\sqrt{wd},\quad e=0,w .                                  \tag{4}
$$
These use the two endpoint entropy bounds. Translate the grid into the common inner box when choosing the extensions. We have $sd=O(1)$ by (1). Distinct means give $\|\ell_1-\ell_2\|\ge c_\delta$ eventually, by (4) at the initial endpoint and the total variation bound by the distance of square roots. Positivity then bounds the least eigenvalue of their Gram matrix away from zero. The form of $I-R^t$ on their span has norm $\le C_\delta t d$ by (4) and form Cauchy. Minimax gives $1-r_1^t\le C_\delta t d$. In particular with $v=B/s$,
$$
   r_1^B\ge1-O(v),\qquad
   \sum_{k\ge2}r_k^B=O(v+S^{-\alpha}),\qquad r_2^m\le e^{-c_0}.     \tag{5}
$$
The last bound uses $B/m\sim C_*\log S$. Also $-\log r_1\le C d$ by $Bd=o(1)$. Thus $r_1$ is simple, $r_1^s$ is bounded below, and for $t\ge s/100$ the trace on the remaining modes is $O(e^{-c_1 S})$ by (5) and $r_2^{t-B}$. Write $e_0=1,e_1$ for real low eigenvectors and $\Pi$ for their projection. The two $\ell_i$ have squared errors $O(md)=o(1)$ outside $\Pi$ by (4) at one step and $1-r_2\ge c/m$. Constants below may depend on the fixed hypotheses, never on the number of lattice sites or the choice of a bounded mark.

## 3. A rotated correlation bounds every transition mark

Let $A$ denote the normalized transfer of a slab of width $u\le s/32$ with any real mark of modulus at most one supported strictly inside the slab and a spatial box of widths at most $s/32$. It has kernel dominated in absolute value by $R^u$, so $\|A\|\le1$. One can freely translate its spatial support. Then
$$
 (1-r_1^s)^2\big(|A_{01}|^2+|A_{10}|^2\big)\le C e^{-c_2 S},
 \qquad A_{ij}=\langle e_i,Ae_j\rangle .                            \tag{6}
$$
In particular this will apply to **entire products** of earlier layer indicators, with or without gaps. No independence hypothesis on those layers is needed.

On the ordinary $s^4$ torus put a second copy reflected in time (operator $A^*$) at spatial displacement $x$ in the first coordinate and at temporal displacement $t$ measured between the beginnings of the slabs. Choose even $x$ nearest $s/2$. Use three even $t=t_0-h,t_0,t_0+h$ with $t_0$ nearest even to $s/2$ and $h$ nearest even to $s/6$. In the time trace the gaps are $t-u$ and $s-t-u$. Divide the marked integral by $\lambda_s^s$. Deleting higher modes on both gaps costs $O(e^{-c_1 S})$ by trace norm and (5). Every translation acts on the simple real eigenspace of $r_1$ by a sign. The even spatial displacement therefore acts trivially there. In this trace the two diagonal terms are independent of $t$. The other terms, up to interchanging the labels, are
$$
             |A_{01}|^2 r_1^{t-u}+|A_{10}|^2 r_1^{s-t-u}.
$$
Take the second difference with step $h$. Both coefficients are bounded below by $c(1-r_1^s)^2$ since $r_1^s$ is bounded below and $h\ge s/7$ eventually. In the first spatial direction as transfer axis, the same integral has two fixed marks with fixed gaps of order $s$. The variation in $t$ is just an even transverse translation of the second mark. The rotated two-mode trace is constant, again with error $O(e^{-c_1 S})$. The Perron normalization and eigenvalues are identical by isotropy of the unmarked four-cube. This proves (6) even for nonsymmetric $A$. Dropping the reflection of the second copy in time would lose the squares.

If $1-r_1^s<e^{-c_2S/4}$ we already have the splitting part of (2). In the other case we have
$$
                         |A_{01}|+|A_{10}|\le C e^{-c_3S}.           \tag{7}
$$
We handle the almost degenerate first case separately below.

## 4. Selecting the bases and testing many layers

Put $J$ odd with $J\sim \kappa S$, $\kappa>0$ a small constant to be chosen. Use the symmetrized reading on a centered $J^4$ grid at even stride $D$ of order $s/(100J)$, with support width $w$. Choose $D$ nearest even to that value. We can require $D-w\ge Km$ with $K$ as large a fixed constant as needed by taking $\kappa$ small. The entire grid including margins fits in a cube of width $s/32$. Its one-time layer mean $U$ averages $J^3$ readings. In either component
$$
                       E_i|U-c_i|^2\le C J^{-2}.                   \tag{8}
$$
Indeed use MA63 (1) with stride $D$ and integrate the time angle. The density in spatial angles is bounded by $C/\max |q_j|$. The squared normalized multiplier is at most one with integral $J^{-3}$. Split at maximum angle $1/J$ as in [PV109 (4)](phase109.md). Importantly the slab for a single layer still has width $w$, so (4) costs only $O(\sqrt{wd})=o(1)$.

Let $F$ be the slab transfer marked by $U$, self-adjoint by center reflection. In each $\ell_i$ its quadratic form is $c_i+o(1)$ by (4), since the two endpoint roots approximate the same path root. Moreover the two $\ell_i$ have inner product $o(1)$. The two path roots have this property by splitting at the midpoint of the two means and using (8) and Cauchy, then use (4). Their two-dimensional projections have the same properties. Thus the compression $F'= \Pi F\Pi$ has eigenvalue separation at least $\delta/2$ eventually.

In the case of (7), use the eigenbasis $e_0,e_1$ of $R$. For the indicator that $U$ is on the first component's side of the midpoint, the symmetric compression has diagonal entries in the two projected $\ell_i$ tending to one and zero, and off-diagonal tending to zero. For the latter, compare against $\ell_1(X_0)\ell_2(X_w)$ under $P_s$ and use (4) and the path-root overlap. The same calculation applies to $F$ with diagonals $c_i$. After orthonormalizing the projected roots, which changes them by $o(1)$, $F'$ is diagonal up to $o(1)$ in that basis. By (7) it is also diagonal up to $o(1)$ in the transfer eigenbasis. The eigenvalue separation implies agreement of the bases up to permutation, signs and $o(1)$ in norm, by the two-dimensional eigenvector equations.

In the remaining case $1-r_1^s<e^{-c_2 S/4}$ use an orthonormal real eigenbasis of $F'$. This too agrees with the two roots as above. In this basis (7) still holds with a possibly smaller exponent, for **every** slab mark of §3. To see it, the compression $A'=\Pi A\Pi$ satisfies
$$
                  \|F'A'-A'F'\|_{\rm HS}^2=O(e^{-c_4S}).           \tag{9}
$$
Indeed compare four marks, two $F$'s, $A$ and its time reflection $A^*$, on the $s^4$ torus. Place the beginnings of their enclosing boxes at four evenly spaced first spatial coordinates, rounded to even integers. Use even translations from one common spatial origin. Give them any permutation of four similarly spaced even temporal coordinates, with the same internal offsets for each fixed mark. Choose boxes of width $\le s/32$ in each direction with the spatial locations fixed. In the time trace the gaps are all $\ge s/8$ eventually. Delete higher modes and replace the low powers by the identity on the plane, at exponentially small cost by (5) and the present bound on $1-r_1^s$. The result is the trace of the ordered product of the four compressed marks. Computed with the first spatial coordinate as time, the answer is insensitive up to exponentially small error to these permutations, because each change is an even transverse translation of each fixed mark. This argument uses translations acting as identity on the low plane, without requiring the chosen basis to consist of transfer eigenvectors. Expanding the squared commutator gives four traces of such words with coefficients summing to zero. This proves (9), and the two distinct eigenvalues of $F'$ give the off-diagonal estimate. Choices of boxes with a constant extra lattice step of margin are harmless here and in §3.

In both cases write $\phi_0,\phi_1$ for the chosen basis, assigning signs and component labels so $\|\phi_j-\ell_j\|=o(1)$, indexing the two components now by $0,1$. In the case (7) take $\phi_0=1$. Then for both $j$, uniformly for any layer at the same relative position,
$$
 H_j=\text{slab marked by }1_{\{|U-c_j|\ge\delta/4\}},
          \qquad |\langle\phi_j,H_j\phi_j\rangle|=o(1)              \tag{10}
$$
by (4),(8). Choose the same spatial position throughout the following single grid. All estimates for a translated grid on $\phi_0=1$ are identical. In the almost degenerate case the basis need not be translation invariant. We use only **even** spatial translations there unless otherwise indicated below.

### Exponential cost for a wrong majority

Fix $j$, and impose the event in (10) at any $k$ selected layers. In transfer order start with $\phi_j$, apply the successive $H_j$ separated by the actual unmarked powers, and include exterior pads to the ends of an enclosing slab of length at most $s/32$. For the recursion allow padding only after the last selected layer if it fits, or simply end with the low matrix element. For any intermediate prefix, its opposite low component is $O(e^{-c_5S})$ by (7) or (9), since the product with its gaps is one bounded mark. In the almost degenerate case any extra low-plane rotation by a free power through length $s$ costs $O(e^{-c_2 S/4})$. In the other case free powers are diagonal contractions.

More explicitly, for a prefix vector $z$ just before the next selected layer write $a=|\langle\phi_j,z\rangle|$ and $b=\|(I-\Pi)z\|$. Including the next selected layer and following gap gives
$$
         a'\le o(1)a+b+O(e^{-c_5S}),\qquad
         b'\le e^{-c_0K}(a+b+O(e^{-c_5S})).
$$
All prefixes have norm at most one. For the last layer only the first inequality is needed. Initial free pads give $a\le1$, $b=0$. Given any fixed small $\rho>0$, choose $K$ large enough and then $S$ large enough so $a+2b/\rho$ contracts by at most $\rho$ plus $O_\rho(e^{-c_5S})$. Thus the absolute diagonal element for the intersection is at most $\rho^k+C_\rho e^{-c_5S}$. The exponent $c_5>0$ depends on the gaps of order $s$ in the rotated estimates and can be fixed independently of $\rho,K,\kappa$.

Let $D_j$ be the event of at least $\delta J/8$ bad layers. Its indicator has a multilinear expansion in the $J$ bad indicators. The coefficients at degree $k$ are alternating sums over subsets of $k$ elements, hence bounded by $2^k$, and vanish below degree $\lceil\delta J/8\rceil$. Therefore the absolute value of its **signed** diagonal element with $\phi_j$ at both ends is bounded by
$$
                  3^J(\rho^{\delta J/8}+C_\rho e^{-c_5S})
                        =O(e^{-c_6S}).                             \tag{11}
$$
Choose $\rho$ first, then $K$, then $\kappa$ sufficiently small. The estimate holds with the grid padded to a longer slab up to length $s$, since only exterior low powers are added. Here one uses the preceding off-diagonal bound before adding these exterior powers. The estimate does not use a union bound for signed probabilities.

## 5. Pressure with a periodic test

Let $L=s/2$. In each $L^4$ cell use centers with each coordinate $a_0=\lfloor L/4\rfloor$ or $L-a_0$ relative to the cell origin. At each center put the symmetric grid and use the same multiplier, one if its grand mean is on the side of $c_0$ of the midpoint of $c_0,c_1$ and $e^{-S}$ otherwise. Ties can be assigned to either side. The wrong decision for component $j$ implies $D_j$, since otherwise the grand mean differs by at most $\delta/4+\delta/8$ from $c_j$.

There is a parity issue when $L$ is odd. In fact all translations fix the two low vectors for large $S$. For either component, $\langle\ell_i,V_y\ell_{1-i}\rangle=o(1)$ for a unit shift $y$ by the same layer test on the intersection of the two boxes and (4). Since the two projected roots exhaust the plane up to $o(1)$, the two nonnegative diagonal overlaps then tend to one. The trace of the translation on this plane must tend to two and is exactly zero if the sign is negative. This contradiction proves the assertion. The overlap argument works in both cases. Hence the same low diagonal estimates apply at all spatial placements.

On spatial side $s$ take the one-cell transfer $M$ in time of width $L$, including all these multipliers, normalized by $\lambda_s^L$. It is positive semidefinite. Reflection about the cell midpoint writes it as $A R^{L-2\lfloor L/2\rfloor}A^*$ with a possible one-step unmarked center, and each multiplier is invariant under reflection of its grid including the local reading. The placement and Wilson action have this symmetry in every axis. The outer ends are unmarked for at least $s/16$ steps up to rounding. In particular
$$
             \operatorname{Tr}((I-\Pi)M)=O(e^{-c_7 S})
$$
by cyclicity and the high trace estimate on the two pads. The intervening transfer has norm at most one. For signed endpoints the total discrepancy with absolute endpoints on **all paths** of length $L$ is
$$
 b_j=\langle|\phi_j|,R^L|\phi_j|\rangle
           -\langle\phi_j,R^L\phi_j\rangle\ge0.                    \tag{12}
$$
It bounds the discrepancy on any multiplier between zero and one by positivity of the raw path law. In the almost degenerate case $b_j\le1-r_1^L$ is exponentially small. Otherwise $b_0=0$, and
$$
 b_1\le (1-r_1^L)|\langle 1,|\phi_1|\rangle|^2=o(sd).
$$
Indeed all eigenvalues off the vacuum are at most $r_1$ and $1-r_1^L=O(sd)$ by minimax. Also $|\phi_1|$ is close to the nonnegative $\ell_1$ and $\ell_1$ is asymptotically orthogonal to $\phi_0=1$.

Apply (12) **after** (11). On absolute endpoints we may bound a wrong decision by $D_j$. For $j=0$ use the union over the bounded number of grids in a slab, and for $j=1$ bound the entire product by one grid multiplier. Thus, with $E_S=O(e^{-c_8 S})+o(1)sd$,
$$
             1-\|M\|\le 1-\langle\phi_0,M\phi_0\rangle\le E_S,
     \qquad 0\le\operatorname{Tr}M-\|M\|\le E_S .                   \tag{13}
$$
In the first estimate $\langle\phi_0,R^L\phi_0\rangle$ equals one or is exponentially close. The second uses the high trace and $\langle\phi_1,M\phi_1\rangle\le E_S$. The small multiple of $sd$ in (13) is essential. Comparison against absolute endpoints separately on each summand of (11) would multiply it by an exponential factor.

Use the reciprocal-side secant of [PE55 (1)](period55.md) **on the marked integrals**. For detail, take all periods multiples of $L$. Along any axis there is a positive trace-class one-cell transfer by the same factorization and the unmarked pads. Its $k$th trace power is the integral at period $kL$. Hence pressure is increasing and convex in the reciprocal period by the log sum of positive powers, also on the discrete set by restriction. For fixed other sides, at period infinity use the top eigenvalue. In the time direction with other sides $s$, infinite-time pressure is
$$
           P_0=s^{-3}\big(\log\lambda_s+L^{-1}\log\|M\|\big),
$$
and at time $L$ the pressure is $P_*=P_0+(Ls^3)^{-1}\log(\operatorname{Tr}M/\|M\|)$. With one spatial side shortened to $L$ and the other periods at least $s$, pressure is at most $P_*$ by axis symmetry and monotonicity. Thus at fixed very large time extending each spatial side from $s$ to the same large period at most doubles the deficit from $P_*$ by the secant through $1/s,2/s$. The initial pressure is at least $P_0$. The final marked integral is bounded by the unmarked one. Sending that large period to infinity at fixed coupling and fixed cell gives $P_0-p\le7(P_*-P_0)$. In particular
$$
      sd\le -2\log\|M\|+14\log(\operatorname{Tr}M/\|M\|).
$$
No identification of a marked infinite-volume state with either component is needed. By (13) absorb the $o(1)sd$ and then use minimax once more. This proves (2).


## 6. The entire matched vacuum space

If the vacuum is nonsimple, totality and MI107 (2) give a centered generator with strictly positive limiting variance of its component means. Clip at a fixed large level and take a real or imaginary part, passing to a subsequence. Indeed conditional expectation is a contraction in the raw square norm and uniform integrability makes the change uniformly small. Rescale to $[0,1]$. Two component means must be separated by a fixed $\delta>0$ at each cutoff, since the mean squared difference of two independent component means is twice the variance. Use components satisfying the required inputs. Only these two need to be chosen and no lower bound on their individual mixture weights is imposed.

Apply (2). The corresponding $r_1^B$ is at least $1-O((B/s)e^{-c S})$. In particular $G_s(B)\ge\log2-O((B/s)e^{-c S})$. This already excludes the indicated strict purity margin since $\Delta\ge G_s(B)$. Under (3),
$$
       r_2^B\le\sum_{k\ge2}r_k^B
         \le\epsilon_S+O((B/s)e^{-cS}),\qquad  r_2^m\longrightarrow0 .       \tag{14}
$$
The last assertion follows by taking each fixed power in (3) and then increasing that power.

We justify why this kills **all** nonstatic matched readings. For a bounded local buffered family $f$ in a fixed physical width class, write $A_f$ for its normalized slab transfer of width $w'=O(m)$. Reflected returns at a delay $n=\lfloor mT\rfloor$, $T>0$ fixed, of any specified component are within
$$
      2\|f\|_\infty^2\sqrt{(2w'+n)d}
$$
of $\langle A_f\ell,R^n A_f\ell\rangle$ with the corresponding orientation of $A_f$ and that component's PE55 vector. Indeed place the two marks on the two sides of the gap inside the common spatial half-box. Replace the extension path density by the product of the two endpoint roots using (4) at length $2w'+n$ and Cauchy on the two differences. Integrating the outer slabs gives the indicated expression with $\|A_f\|\le\|f\|_\infty$. The **same** extension works at both delays. Choose the slab start at the reflection plane before translating the later copy, leaving any time buffer in $A_f$.

For $0<T_1<T_2$ the norm of $R^{n_1}-R^{n_2}$ is at most $(1-r_1^{n_2})+r_2^{n_1}=o(1)$ by (2),(14). Thus the difference of the two returns tends to zero uniformly on bounded marks and in the phase. Integrate, clip the original generators as above using contraction of reflected norms, take the matched limits at these fixed delays and use spectral positivity. The function $e^{-T_1E}-e^{-T_2E}$ is strictly positive on all $0<E<\infty$. Totality leaves only the kernel. By [PV109 (1)–(2)](phase109.md) its dimension is at most two since $G_s(B)+Bd\le\log2+o(1)$. This proves the alternatives in §1. No exchange of a limit at growing physical time with the matching limit is used.

A second way to apply (2) is to disprove the exponentially small splitting or the pressure estimate on the proposed sequence. Under (1), a lower on either quantity subexponential in $S$ would exclude the two distinguishable phases. At one fixed coupling and spacing one must separately verify the assumptions on the growing spatial sides. A small cutoff gap invisible to every matched reading is not excluded by the reasoning in this section.

## 7. Adverse cases, sources and next test

* Two rigid colorings of unit weight on all tori have log heat $\log2$, pressure $p=0$ and only static readings. They are a singular comparison outside Wilson. The motion or strict-margin qualification cannot simply be erased from the last inference. A two-level spectral list with second physical rate $1/S$ passes (3) by itself and has $1-r_1^s=1-e^{-1}$. Under the stated Wilson hypotheses it **cannot** represent two distinguishable limiting phases. Spectrum alone does not give the overlap, the slab geometry or the isotropic comparison.
* Adjoin an independent massive free Bose gas of mass $\mu$ to two static colors. For large enough $C_*$ the excess over two in the unlogged heat is polynomially small by [MC107 §4](match107x.md). It is at least order $e^{-\mu B/m}$ from a single zero-momentum oscillator, so (3) fails. Thus a merely polynomial tolerance would lose (14). A free massless Bose gas with the zero oscillator removed already has $G_s(B)\ge c(S/\log S)^3$ by [GA30](activation30.md#limits-and-discrimination). A single massive gas passes (3) with $\epsilon_S=0$ for sufficiently large $C_*$.
* In (6) the reflection and the second difference are essential. In (9) the four marks must be separated along **both** axes. In (11) a positive error added for each signed intersection would not survive the expansion. In (13) using only a constant upper on $b_1/(sd)$ would generally lose absorption. [Finite checks](cylinder110.py) and [output](CYLINDER110.txt) test these interfaces. They are algebraic controls outside the proof.

The nearest literature comparison located was Christian Borgs and John Z. Imbrie, [Crossover finite-size scaling at first-order transitions](https://uva.theopenscholar.com/files/john-imbrie/files/borgsfss2a.pdf), especially the proof of Theorem 2.1, (2.28)–(2.31), and the separate contour and interface hypotheses. There the two-eigenvalue expansion uses a reduced matrix in the transition regime. We import neither a contour expansion nor an interface tension, and do not obtain a tension or an asymptotic formula. The secant argument here uses the positivity proof in §5 on the marked cells, extending the unmarked computation in [MX46 §1](mixcritic46.md). The essential infinite-volume inputs are credited in §1 and still require independent review.

**Decision.** Under the named hypotheses one may now aim for (3) and one nonstatic product without first proving an inverse-power saving below $\log2$. Test the signed conditional terms in [CP110 (3)](period110.md) at that precision. Try to falsify the order comparison for four projected marks and the full marked secant at unequal sides. The heat bound itself and a nontrivial total Yang–Mills construction remain open.
