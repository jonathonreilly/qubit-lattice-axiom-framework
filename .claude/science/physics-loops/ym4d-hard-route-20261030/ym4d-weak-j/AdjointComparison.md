# Returning to the particular sums in (J)

This rederives the part of row 2070 used by the growing-side proof.
Keep its alphabet, cutoffs, local sign sums and six period tests.
Let $H=h$ or $Lh$ and let $b$ be its corresponding bare root.
Write $x=jH$, $N=x^4$, and $e_j=j^4H^{-32}$. Use $j=m$ and $qm$,
where $m<h^5a_K$ and $a_K=\max_{i=0,1} b_{K+i}^{-3/16}$.
Thus $j\le qH^5$ and $N\le q^4H^{24}$ eventually.
[Definitions (2), (4), (12), (13)](../library/gap-onecell-astra62.md#L276)

## Quadrature and the omitted configurations

Take row 2070's $D=\lceil12\max_i b_{K+i}\rceil+
\lceil\log_2(24(Lh)^{40})\rceil$, with the maximum over $i=0,1$, and
$k=3D+1$. Haar on the unit quaternions has uniform squared first
complex radius in $[0,1]$ and two independent uniform phases.
The phase grid has $2k$ possible multiples of $\pi/k$ in each phase,
with the indices of the same parity. A nonzero Fourier frequency
surviving this average has sum of absolute indices at least $2k$.
Indeed the dual frequencies are multiples of $k$ with the two
multipliers of the same parity. At zero frequency a monomial of
total degree at most $6D$ leaves a radial polynomial of degree at most
$3D$. The $\lceil k/2\rceil$ Gauss rule is exact on it. Thus the common
positive rule $\nu$ integrates every such link polynomial. Simultaneous
addition of $k$ to the two indices pairs opposite SU(2) nodes equally.

For each $0\le c_p\le\max_i b_{K+i}$ use
$e^{-2c_p}\sum_{l=0}^D[c_p(1+w_p)]^l/l!$, where $w_p=\operatorname{tr}U_p/2$.
Its relative missing mass is the Poisson upper tail of mean at most $D/6$.
Exponential Markov bounds this by $(e/6)^{D+1}<2^{-D-1}$.
Hence the multiplicative log error per face is at most $2^{-D}$.
The product degree on a link is at most $6D$. Its exact integral agrees
under both measures, so the two exact exponential log masses differ by
at most $6N2^{-D}\le e_j/4$. This uses the signed Wilson trace through
a positive polynomial, including all fields.
[Original cubature and its check](../library/gap-blockstep3-check-opus.md#L114)

Let $\sigma=11/(6\pi^2)$ and $r_0=\max(3,\lceil20480/\sigma\rceil)$.
The full-tail slope at the release roots gives $b\ge\sigma\log H$
eventually. Join plaquettes that share an elementary three-cube.
The degree is at most $20$. Depth-first traversal of a rooted spanning
tree gives at most $80^{l-1}$ connected $l$-sets at a specified face.
The four possible up/down-word factor per new face bounds the Catalan
count. For a prescribed set $S$ the Haar Wilson law obeys

$$
 {\mathbb E}\exp[(b/4)\textstyle\sum_{p\in S}a_p]\le 2^{3|S|/4}.
$$

In one time direction halve the electric couplings in $S$.
After dividing by the one-bond scalar the positive transfer at each
layer is dominated by its homogeneous counterpart, by the multiplier
argument in [the periodic cube proof](PeriodicCube.md). Trace Hölder
with exponent equal to the period bounds the product of the layer
operators by the product of their Schatten norms. Each norm is bounded
by the homogeneous norm by positive operator order. Each changed face
costs at most $2^{3/2}$ in the scalars. Take Hölder with exponent four
over the four time directions. A plaquette is electric twice, giving
the stated exponent. For the discrete Wilson law the same moment costs
in addition at most $\exp(12N2^{-D})\le2$, by applying the log comparison
to its numerator and denominator. No indicator was integrated by quadrature.
[Full-tail calibration](../library/sa-ym4-lean-trajectory-check-astra62.md#L32)

Require $\sum_{p\in S}a_p\le r_0/16$ on every connected $r_0$-set.
The discrete failure probability is bounded by
$12N80^{r_0-1}2^{3r_0/4}e^{-br_0/64}$.
Since $\sigma r_0/64\ge320$, it is at most $e_j/2$ on the late tail.
Here $e_j\le q^4H^{-12}$. Project to adjoint links and retain every
background having some periodic lift satisfying this test. This can
only reduce the failure probability. Its log-mass loss is at most $e_j$.
For such a lift, every connected $l$-set with $l\ge r_0$ has total
action at most $l/4$. Traverse its spanning tree twice, split the
walk into pieces of at most $r_0-1$ steps, and extend each piece
inside the set to size $r_0$. There are at most $4l/r_0$ pieces.

## Integrating the signs

At a retained background choose a passing lift. Flipping signs on
edges flips precisely a plaquette coboundary $v$. On a domain $X$
the normalized sign sum is exactly the product of
$2^{-\operatorname{rank}\delta_1(X)}$, the passing lift's Wilson
weight, and $\sum_{v\ {\rm exact}}\prod_{p\in v} e^{-2b w_p}$.
This follows by counting the equal fibres of the coboundary map.
Temporarily sum all closed $v$ with extra factor $z^{|v|}$,
$0\le z\le1$. Connected occupied components are closed separately.
A nonzero torus period requires a component of size at least $r_0$
once $x>4M_0$, $M_0=2(r_0+2)+4$. A smaller component fits in a
contractible box and misses a translate of each coordinate test torus.
The six periods test the six coordinate two-classes, by tensoring the
circle cochain complexes. On an open box every closed two-cochain is exact.
Deleting a specified long component preserves closure and its weight
relative to the erased configuration is at most $(z e^{-b})^{|v_{\rm comp}|}$
by the action bound. Summation over roots and shapes bounds the loss
in the log at $z=1$ on restoring exactness by $24N(240e^{-b})^{r_0}$
eventually. Thus no twist sector is added to the answer.

For a face $p$ let $Y$ be the intersection of $X$ with the vertex box
of radius $r_0+2$ about its lower corner. Compare the closed gases on
$X,Y$ by two independent samples. If their occupied union at $p$ has
fewer than $r_0$ faces, exchange the two colours on that component.
All affected cube checks in $X$ agree with those in $Y$. This involution
cancels the difference of their occupation indicators. A larger component
of $l$ faces has at most $3^l$ colour lists. Its deletion in both gases
is injective for a fixed coloured set. Its signed plaquette trace counted
with multiplicity is at least $l-2\sum_D a_p\ge l/2$. Thus their
occupation probabilities differ by at most
$2(240ze^{-b})^{r_0}$ eventually. This argument also holds at an
open boundary. Integrate the sum of occupation probabilities against
$dz/z$ to recover each log partition. Replacing each occupation by
the one in its local intersection costs at most
$2\#\{\text{faces}\}(240e^{-b})^{r_0}/r_0$ in each log.

In row 2070's $B_{b,x}(R)$ take all translates of open boxes with
$M_0$ or $M_0-1$ vertices per direction and take their mixed difference.
In one direction the two lengths admit equally many placements with any
specified proper clip of the local intersection containing $p$.
They differ by one placement for the full interval. The count factors
in four directions. This retains exactly one full local value at each
face, and likewise its bare action. The sign rank on an open box is
$E-V+1$ by exactness and connectedness. Its mixed difference is three
per site. The torus rank is $4N-(N-1)-4=3N-3$ by the four one-periods.
Hence for every retained background the torus sign log is
$3\log2+B_{b,x}(R)$ up to $C_{r_0}N(240e^{-b})^{r_0}$, with $C_{r_0}$
finite and fixed by the $16N$ boxes of bounded size. The slope makes
this at most $e_j$ eventually. This is the local sign argument of
row 2070, based on the Mack–Petkova split.

The paired cubature nodes have the uniform conditional sign law under
the reference measure. Integrate the preceding pointwise estimate
over the retained adjoint fields with their original weights.
For $F_b(x)-(3\log2+\log\mathcal Z^{[K]}_{b,x})$ the error interval
is $[-5e_j/4,9e_j/4]$, from quadrature, restriction and the sign log.
Its width is $7e_j/2$. Since $e_{qm}=Qe_m$, the two raw cubic
contrasts differ from their adjoint contrasts by the same constant
$3(Q-1)\log2$ and by errors bounded by $7Qe_m/2$ at their own mesh.
Subtract at the two cutoffs. In row 2075's full missing range this gives

$$
 \big|(\Phi_{K+1}-\Phi_K)(m)-\Delta\mathcal P^{[K]}(m)\big|
       \le \tfrac72(1+L^{-32})Qm^4h^{-32}.                       \tag{A}
$$

The large cube has its own sum in every step. The cancellation of a
repeated adjoint configuration was never used.
