# BS218. A common-row comparison of the entire heat after the first level of each character

27 December 2026 UTC. Work on the physical isotropic Wilson SU(2) cylinder of [HP218 §1](hopf218.md), with its true Perron-normalized stationary transition $P$. The result uses one row, its $j$-step joint law and a measure-preserving translation action. It holds also for the finite Gram law of [PG217](gram217.md) after its own positive ground-state conjugation. Cubic reflections are unnecessary in §§1–2.

## 1. Pay for the common direction only once

Write $1\ge\lambda_{p,1}\ge\lambda_{p,2}\ge\cdots$ for the ratios on spatial character $p$, with the vacuum first at $p=0$. Let $d_{p,i}=1-\lambda_{p,i}^j$ at any integer $j\ge1$. For every $k$ up to the dimension of the sector,
$$
 \sum_{i=1}^k d_{0,i}\le 2\sum_{i=1}^k d_{p,i},\qquad
 \sum_{i=2}^k d_{0,i}\le\frac{2k}{k-1}\sum_{i=2}^k d_{p,i}\quad(k\ge2).
                                                                    \tag{1}
$$
Take orthonormal eigenfunctions $f_1,\ldots,f_k$ in the character, $z=(f_i)_i$ at a single row, $r=|z|$. Form the matrix $M(z)=zz^*/r$, with value zero at zero. All entries have momentum zero and total squared $L^2$ norm $k$. For any neutral unit $v$,
$$
 \sum_{a,b}|\langle M_{ab},v\rangle|^2
 =\sum_{a,b}|\langle f_a,v f_b/r\rangle|^2
 \le\sum_b\|v f_b/r\|^2\le1.                                       \tag{2}
$$
Here and below zero denominators give zero. Thus the combined squared shares of **all** $k^2$ products in any unit direction are at most one. Normalizing each product independently would not give this.

In the Hilbert–Schmidt norm,
$$
 \|M(z)-M(w)\|^2
 \le 2|z-w|^2-(|z|-|w|)^2 .
$$
Indeed after subtracting the radial term on both sides this is $1-|c|^2\le2(1-\operatorname{Re}c)$ for the inner product $c$ of the unit directions. Integrate over the actual pair $X,Y$ with law $\mu P^j$, dividing by two. The sum of Dirichlet losses of the entries is at most $2\sum_{i\le k}d_{p,i}$. In a complete neutral eigenbasis these same losses have total weight $k$ with each share in $[0,1]$ by (2). Filling the smallest losses first proves the first bound and also shows that the neutral space has dimension at least $k$. For the second use $d_{0,1}=0$ and $d_{p,1}\le\sum_{2\le i\le k}d_{p,i}/(k-1)$. The argument applies unchanged to orthonormal inputs of specified Rayleigh losses for the first inequality.

In particular the second loss in any character is at least a quarter of the neutral centered loss. An individual charge can hide one slower direction, with all its multiplicity beyond that charged back to the neutral heat. The four is sharp already for the time-$t$ heat on a unit circle with the half-turn action. Odd frequencies $1,-1$ have loss $1-e^{-t}$, and the first nonconstant even modes have loss $1-e^{-4t}$. Take $t\downarrow0$.

## 2. A heat upper with no factor from the number of states

Put $h_p(B)=\sum_i\lambda_{p,i}^B$. At any integer $B\ge1$, $0<\delta\le1$, with $b=\lceil(4+\delta)B\rceil$,
$$
 \boxed{\qquad
 \sum_{i\ge2}\lambda_{p,i}^{b}
 \le h_0(B)-1+e^{-3\delta B/10}\,h_0(B).
 \qquad}                                                           \tag{3}
$$
Indeed at $j=1$, (1) with the second coefficient relaxed to four implies
$$
       \sum_{i\ge2}(4\lambda_{p,i}-3)_+^B \le h_0(B)-1 .
$$
For each threshold $t\in[0,1]$ first sum $(4\lambda_{p,i}-3-t)_+$ by maximizing the corresponding uncut partial sums over all prefix lengths, including zero. Each prefix is bounded by the neutral one for $\lambda_{0,i}-t$ by (1). Take $t=0$ for $B=1$ or integrate against $B(B-1)t^{B-2}dt$ for $B>1$. With $x=1-\lambda\le\delta/10$, Taylor gives $\lambda^{4+\delta}\le1-(4+\delta)x+10x^2\le1-4x$. For $x>\delta/10$ use $\lambda^b\le e^{-3\delta B/10}\lambda^B$. Finally $h_p(B)\le h_0(B)$ by the nonnegative translated traces. No spectral dimension factor multiplies the exponential tail.

Consequently for $J$ in HP218, $q_p$ the weights there and $Z_b$ its one-amplitude heat,
$$
 0\le Z_b-1-\sum_{p\in J\setminus\{0\}}q_p^2\lambda_{p,1}^b
 \le |J|\{h_0(B)-1+e^{-3\delta B/10}h_0(B)\}.                        \tag{4}
$$
For all $s^3$ characters the same assertion holds with unit weights and $|J|$ replaced by $s^3$. This is an upper at finite volume and any coupling without an assumption about almost-degenerate splittings. It only leaves the **first** direction at the nonzero characters and the centered neutral heat. It is useful when a neutral bound can be obtained before the charged test. At $B\sim C_*m\log L$, $L=s/m$ with spatial volume first and $\beta\asymp\log m$, a neutral excess $L^{-\gamma+o(1)}$ at some $\gamma>0$ can be raised to any fixed power by multiplying $B$ by the same positive integer, since the excess is a sum of nonnegative powers. This pays the $|J|$ factor with a fixed change of period. It cannot by itself pay the sum of first directions in (4).

## 3. What the leading direction still allows

A fair bit flipped by the body-diagonal parity character on an even cube can have $h_0(B)=1$ identically while its nontrivial ratio has energy $L^{-2}$. Giving the bit fixed energy $E>0$ instead changes none of (1)–(3) on this example. The first term retained in (4) distinguishes the two. Conversely in a massless Bose cube with the zero oscillator omitted there are arbitrarily soft opposite pairs **within** the neutral sector, so $h_0(B)-1$ itself fails the power bound. A neutral static spectator would also violate it. These are comparison laws. The normalization of (2) is compatible with very small support and no empirical hypothesis enters.

**Decision.** Keep (4) for the heat, and [HP218 (1)](hopf218.md) for the edge. If attacking the latter by separate phase tests, the infimum over nontrivial characters in [RT218 (10)](tensor218.md) can be restricted to $J\setminus\{0\}$ at cost four for the full loss, by first applying its argument within $J$ and then (1) of HP218. Absolute conditional alignment of a pair fails by RT218 (8). Independent repetition is needed only for a separate tensor approximation certificate. The $k^2$ entries in (2) are deterministic functions of a **common** row, with a total share $k$ and a single probability law. They are not $k^2$ independent observations.

[Finite checks](shares218.py) exercise the radial loss, the share bound and the threshold sum. No uniform physical upper, independent verification or full matched construction follows.
