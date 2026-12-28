# Extract of row 2682 (gpt-6.3-astra max, after four sessions, 28 December 2026): summary and sections 379 to 392

**Expert prompt, imagined for Jürg Fröhlich**

Start with a finite box and derive a constraint on its full low-energy
spectrum from the pure gauge measure. Test it on an emergent Maxwell
field with heavy charges. Centre twists can miss neutral states, local
tests can miss the scale of emergence, and an entropy threshold alone
leaves its own hypothesis open. Prove a cutoff-uniform separation or
construct a counterexample to the proposed method.

# A photon at the physical scale

## Current summary

**Question check and aim, ARGUED.** Keep the Clay target. A continuum
of neutral states can reach zero without a particle pole (§1).
The narrower aim here is to test whether heavy charges can protect
an emergent photon carrying the electric centre. The mass gap
remains open. No purchase, account or owner action is needed.

**Change of direction, §379.** On a spatial Klein bottle times a
circle, a temporal centre twist forces a magnetic winding for
an oriented circle photon. Use the winding direction as time.
Now the same twist is spatial. The abelian field must have odd
total magnetic charge on **every** spatial section. Measure
within this sector. Its exponentially small production probability
drops out. The parity proof assumes coupling by half a unit of
curvature. It does not assign magnetic charge to raw SU(2) links.

**PROVED, finite Wilson inequality (§386).** Take two nonnegative
slab kernels \(K_0,A\), for instance ordinary propagation and
one marked by a positive real weight on the same links. Write
\(H=K_0^*K_0/{\rm Tr}(K_0^*K_0)\), \(c={\rm Tr}H^2\).
Six positive joining integrals give
\[
 \frac{c({\rm Tr}(HA))^2-{\rm Tr}(HAHA)}{{\rm Tr}(A^* A)}
 \ \le\ (2\sqrt2+2)
 \left(\frac{{\rm Tr}H^3-c^2}{c}\right)^{1/4}.
\]
The proof uses normalized columns of \(K_0\). No small coupling,
low-state count, decay or cutoff estimate is an input.

**What this excludes (§§380, 384–390).** An isolated odd integer
spin in the forced sector already fails one of three half-turn
signs under the stated heat and character hypotheses. For a
stronger test I constructed sixteen smooth shifts which return
every orbital position to itself and rotate the spin by a
prescribed angle everywhere. In the particle model each velocity
tends to zero. With a finite leading multiplet including any
nonzero integer spin, the rotational response in §388 gives a
strictly positive limiting left side and a zero right side,
even if scalar states mask every negative character. Equations
(1110), (1115) give a finite tolerance. These are **PROVED
exclusions of specified response data**. The model includes
harmonic flux, the opposite-charge image and massless radiation.
Section 390 bounds the relative entropy of a path reweighting
needed to evade the single-spin sign. Sections 381–383 give
a separate test resolving responses of order \(1/L\).

**First limitation.** The link source (1116) has the required
smooth classical normalization. Its quantum matching is unproved.
The exclusion applies when the specified heat and response data
are part of the photon proposal. A photon pole alone supplies
neither. A scalar charge passes the whole positive transfer test
in an explicit model (§391). It lacks the full four-dimensional
Wilson law. Hidden photons and other centre assignments remain.

**Next, without a source (§392).** At physical time \(L\), let
\(\pi_L\) be the fraction of the flat-even twisted trace at zero
momentum in the two freely translating directions. A massive
mobile scalar with the kinetic form of §392.2 requires
\(\pi_L\le C/L\), even with arbitrary spectator interactions
of the specified kind. The proof moves many orthogonal trial
states at once, cancelling the linear momentum costs. Showing
\(L\pi_L\) unbounded after refinement in actual SU(2) would
rule this out. That estimate (1122) and the earlier sublinear
twist cost (1079) are open.

**Status.** This continuation starts at §379 and does not rely on
the unverified renormalization inputs of §357.1. Earlier work is
retained below. [ForcedSector.lean](work/ForcedSector.lean) has
19 proposed finite lemmas, **unrun**. No Lean kernel verification,
independent review or literature priority is claimed.

## 1. The question and the test

**Expert prompt, imagined for Jürg Fröhlich**

Start with a quantitative test of an emergent Maxwell field on a finite torus. Derive its compulsory response to probes that exist in the microscopic theory, then try to contradict it using an exact identity of the pure gauge measure. Centre twists alone can miss a neutral photon, tensor prices can lose the dynamics, and a low-temperature trace bound already needs the hard estimate. If the probes cannot distinguish the two worlds, prove how far that failure extends. Track every constant through cutoff removal.

**CITED.** Jaffe and Witten, [§4, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6)
([Clay problem page](https://www.claymath.org/millennium/yang-mills-the-maths-gap/)).
The question is well posed as a target. To see the logical issue with a
pole test, multiplication by energy on the direct sum of a zero-energy
vacuum and L²((0,1),dE) has no positive eigenvalues and has spectrum
arbitrarily close to zero (**PROVED** by taking unit vectors supported
in arbitrarily small intervals). This is a spectral example only.

## 379. Put the rare particle in the spatial problem

**Aim.** Retain the glide in §369. Use the single \(C_b\) insertion
for a photon with ordinary, oriented circle gauge group, at zero
theta. Change the transfer direction. In the new problem the particle
which used to be exponentially rare has to be present **everywhere
in time**. One can ask about its rotations, its dispersion and its
response to a slowly varied field, dividing out its *own* rest
energy. The size of its production amplitude drops out.

**Relation to earlier work, CITED for scope.** [2678, Theorem 7 and
Corollary 4](drafts/push/2678.md#L159) use the compulsory winding
and a transfer along the glide. [2684, §§39–40](drafts/push/2684.md#L2159)
test the sign of the first magnetic winding coefficients in an
orientable spatial torus flux multiplet. That test allows positive
bosonic determinant sign. I will instead transfer **along the
compulsory winding**, and test, in particular, an integer-spin
bosonic proposal. There is no determinant or asymptotic formula for
a tunnelling entry in the hypotheses.

### 379.1 Which partition function?

Work first in lattice units on a three-dimensional spatial section
\(M\). Its cover has coordinates \(x,y,h\) of periods \(2X,Y,H\),
respectively. Use the free glide identification
\[
                G(x,y,h)=(x+X,y,1-h).
\]
All lengths are integers at least four. The fourth direction \(s\)
is an ordinary circle of period \(n\). Set a bit \(B=1\) on the
\(yh\) faces with lower \(y=h=0\) at every \(x,s\), zero elsewhere.
Use \((-1)^B\) in front of the half-trace in the Wilson exponent.
Each cube has even incidence with these faces, including across
the glide. Reversing a face has no effect on the sign or half-trace.

**PROVED.** With \(y\) as time this is the ordinary glide transfer
closed by \(C_b\), since a minus on those time faces is precisely
a minus on the \(h\) links at one join. With \(s\) as time it is
the trace of the \(n\)-th power of a fixed transfer with *spatial*
signs \(B\). Both descriptions integrate identical factors on
identical links. In the notation of §369 the old \(y\) is now \(s\)
and the old time is now \(y\).

**PROVED for the putative abelian field.** Suppose the circle
connection couples to these signs by half a unit of curvature.
Write face strengths \(F\) in turns, with
\[
        F=da+\tfrac12\widetilde B+k,\qquad k\text{ integral}.
                                                               \tag{1080}
\]
Here \(a\) is a real lift on links and \(\widetilde B\) is any
integer lift on oriented faces. This includes principal branches
and independently summed integer lifts. On *each* spatial section
\(dF\) is integral. The total signed charge in a fundamental
block of cubes of width \(X\) is odd. Indeed the \(yh\) face
sum \(f\) at its first end lies in \(\mathbb Z+1/2\). The last
end has sum \(-f\) by the glide. The other two pairs of faces
cancel, so summing \(dF\) gives \(-2f\). Changing the initial
end can change the integer and preserves its parity. On the
oriented cover a single unit in this block has an image of the
opposite sign. Magnetic charge here is a pseudoscalar.

A field with no such charges cannot obey (1080). A field with
mobile heavy charges can. This argument neither defines a
monopole on an arbitrary SU(2) field nor proves that only one
particle survives. The latter is a low-temperature alternative
to test. Gauging charge conjugation can change (1080), as in
[2678, Proposition 6](drafts/push/2678.md#L185).

### 379.2 Project away the two freely translating coordinates

**PROVED for pure SU(2), without a photon hypothesis.** Write \(T_B\)
for the \(s\)-transfer, on spatial links with product Haar probability.
It has kernel
\[
 \sqrt{V_B(u)V_B(v)}
 \int\prod_z dg_z\,
 \exp\!\left\{\frac{\beta}{2}\sum_{e:z\to w}
               {\rm Tr}(u_e g_w v_e^{-1}g_z^{-1})\right\},
\quad
 V_B(u)=\exp\!\left\{\frac{\beta}{2}
           \sum_f(-1)^{B_f}{\rm Tr}\,u_{\partial f}\right\}.
\]
Choose one orientation per edge. This symmetric continuous kernel
is strictly positive. Independent gauge averaging is automatic
by changes of the \(g_z\). In what follows it suffices to take
even powers of the self-adjoint transfer.

Let \(P\) be the projection averaging multiplication of the links
by every flat bit field, including vertex signs. It is an average
of measure-preserving maps. A spatial isometry \(g\) for which
\(gB-B=d\lambda_g\bmod 2\) has a lift on the link space, the
geometric relabelling followed by signs \((-1)^{\lambda_g}\).
Use the induced action on functions, with inverse argument.
It commutes with \(T_B\) because the signs on matched time faces
cancel and the spatial signs have been restored. It normalizes
the flat group. On \(P\) the lift is unique and products are
exact, since any two corrections differ by a flat field.

Use translations \(A\) in \(x,y\), of periods \(2X,Y\), and
the three proper half-turns \(r_x,r_y,r_h\) about the coordinate
axes through \((0,1/2,1/2)\). They negate the other two centred
coordinates. They descend because reversing \(x\) changes \(X\)
to \(-X\) modulo \(2X\), and commute with the glide. The rotations
and \(x\)-translations preserve the actual stack. Moving it one
step in \(y\) is repaired by negating the \(h\)-edge at \(h=0\)
on the intervening \(y\)-layer for all \(x\). Its two incident
\(xh\) contributions per such face cancel also at the glide.
This constructs all required corrections. In particular no
choice of a lift in a continuum bundle enters the measurement.

Put
\[
 \Pi=\frac1{|A|}\sum_{a\in A} U_a P,\qquad
 D_i(n)=
 \frac{{\rm Tr}(U_{r_i}\Pi T_B^n)}
      {{\rm Tr}(\Pi T_B^n)}\quad (i=x,y,h).                     \tag{1081}
\]
The range of \(\Pi\) is the flat-even, zero-\(x,y\)-momentum
space. The rotations normalize \(A\) on \(P\), so act there
as commuting involutions with \(r_xr_y=r_h\). For even \(n\ge2\),
\[
                         0<D_i(n)\le1 .                         \tag{1082}
\]
Indeed both traces are finite sums with positive coefficients
of positive cyclic kernel integrals. The integral identity
follows by splitting into two Hilbert–Schmidt factors. The
upper bound follows by taking the trace in simultaneous
eigenstates with \(T_B^n\ge0\). The same proof allows cycling
through different positive Wilson slabs, with common flat
projection and translations inserted at the joins, for the
strict lower sign. No upper bound of one is inferred for
a ratio of general different slabs.

All constants in (1082) are exact, independent of sizes, coupling
and lattice spacing. The projection is important. A rotation
of an unprojected thermal particle gas can have a very small
trace just from moving the positions. Projecting the two free
translations costs no sign and removes this dilution for \(r_h\).
The test uses the three normalized numbers within one twisted
sector. Its denominator can be exponentially small compared
with the untwisted partition function.


## 380. A test even for bosons with positive winding sign

### 380.1 A finite error budget

**PROVED.** Use the range of \(\Pi\) and energies defined by even-step
transfer, with any common subtraction. Let \(K\) be the positive
trace-class heat operator there at one of the allowed times. Suppose
a \(d\)-dimensional simultaneous rotation subspace \(W\), with projection
\(P_W\), has characters \(c_i={\rm Tr}_W U_{r_i}\). For any \(w>0\),
\[
 \begin{split}
 \epsilon &= w^{-1}\|P_W K P_W-wP_W\|_1,\qquad
 b=w^{-1}{\rm Tr}((1-P_W)K),\\
                   \epsilon+b &> \max_i(-c_i)
                           \quad\text{if some }c_i<0 .          \tag{1083}
 \end{split}
\]
Here the subscript 1 is trace norm. The two diagonal blocks give
the entire trace against a symmetry. The deviation of the first
from \(w c_i\) is at most \(w\epsilon\), and the second contributes
at most \(wb\). Use (1082). No invariance of \(W\) under the energy
is required. Equivalently, the four nonnegative thermal weights
\(q_0,q_x,q_y,q_h\) on the characters \(+++\), \(+--\), \(-+-\),
\(--+\) satisfy
\[
             q_0+q_i> q_j+q_k \qquad (\{i,j,k\}=\{x,y,h\}).
                                                               \tag{1084}
\]
The bounds persist weakly in every pointwise limit. In (1083)
one can instead use approximations to the three traces and the
ordinary heat mass without matching any vectors.

**PROVED exclusion.** An integer-spin \(j\) representation has
dimension \(d=2j+1\), and trace \(\sum_{m=-j}^j(-1)^m=(-1)^j\)
on every proper half-turn, by the rotation weights defining the
spin. Allow tensoring by an arbitrary common one-dimensional
character of the three rotations. Its signs \(s_i\) obey
\(s_xs_ys_h=1\). If \(j\) is odd then at least one \(c_i=-1\).
Thus \(\epsilon+b\le1\) is impossible on a finite lattice. In
particular if the \(d\) levels in a spectral band occupy an interval
of width \(\delta\), take \(w\) the largest band weight at physical
time \(t\). The outside heat mass in units of \(w\) must exceed
\[
                          1-d(1-e^{-t\delta}).                 \tag{1085}
\]
The same estimate works with \(d-1\) instead of \(d\) if that
largest weight is attained, by omitting it in the error. One
cannot have \(t\delta\to0\) and a vanishing outside mass. At
zero width, one extra state at the common energy can saturate
the *limiting* test. Counting the sign of a boson loop would
miss the distinction between a scalar and a vector.

For instance the vector triple alone with the ordinary phases
has the three nontrivial characters once each. Multiplication by
a nontrivial sign character can put the invariant vector in this
triple, so the mere presence of the positive ground vector would
then be an insufficient test. Inequality (1084) still fails.
Adding one appropriately transforming scalar makes the four
characters the regular representation, which permutes four
points. For even \(j=2k\), with trivial phases the multiplicities
are \(k+1,k,k,k\), one fixed point plus \(k\) regular orbits.
Thus this particular obstruction ends at an explicit boundary.

### 380.2 Seeing the contradiction before the last orbital level freezes

**PROVED.** Consider the following more general heat proposal on
the projected space. Up to a common scalar and an error, its
lowest charged term is a spin \(j\) times an orbital operator
\(K_o\ge0\) of trace one. The orbital actions of \(r_x,r_y,r_h\)
are \(J,J,I\), respectively, for an involution \(J\). This is the
action on a signed remaining height coordinate after projecting
the two planar translations. Allow the same signs \(s_i\) as
above. Put \(p={\rm Tr}(J K_o)\). The three spin-weighted traces
with ordinary mass \(d\) are
\[
        (-1)^j (s_x p,\ s_y p,\ s_h).                           \tag{1086}
\]
If \(j\) is odd and \(p>0\), at least one trace is \(\le -p\).
If \(s_h=1\), that trace can be taken \(\le-1\), with **no**
hypothesis on \(p\). Thus in the mass-\(d\) normalization a
common absolute trace error smaller than \(p\) (respectively
one) is impossible. In ordinary normalized ratios divide the
tolerances by \(d\). This uses only the three listed numbers.
If there is no sign convention for which they approximate
Wilson data to those errors, changing phases of individual
states cannot help.

With a whole list of spins of the same orbital law and no extra
signs, normalized spin weights \(w_j\ge0\) per polarization, the
\(r_h\) test is simply
\[
                 \sum_{j\ {\rm even}} w_j
                       \ \ge\ \sum_{j\ {\rm odd}} w_j           \tag{1087}
\]
in the limit. It holds whenever the total mass
\(\sum(2j+1)w_j\) is finite and nonzero and the proposed normalized
trace is exact there. The proof is summation of (1086). Neither
the sum nor the single-multiplet bound requires a fermionic
magnetic charge.

**Scope.** (1080) supplies a reason to look for this spectrum
only if the ordinary magnetic coupling survives. The representation,
its heat fractions and its spin content are independent physical
hypotheses to test. All statements to this point concern the
unmodified plaquette weight on the specified quotient with a
centre background. There is no inference that a particle of
any given spin is present in pure Wilson theory.


## 381. A bound for a response which changes sign on reversal

**Aim.** The half-turn characters leave even spins. A different
signature of spin is a transverse current between a particle
at rest and the first nonzero momentum. The signal of interest
is of order \(1/L\). Just proving that an off-diagonal entry
goes to zero would discard the signal. The following estimate
retains its order. It is useful on ordinary transfers too.

**PROVED.** On \(L^2(d\mu)\) let \(K\) be a real symmetric integral
operator of norm at most one with nonnegative kernel and spectrum
in \([0,1]\). In the Wilson application use any even number of
steps of \(T_B\) divided by its operator norm. A measurement of
this interval with real values in \([-1,1]\), changing sign
under path reversal, gives after integrating the interior a
kernel \(B\) with
\[
      B(y,x)=-B(x,y),\qquad |B(x,y)|\le K(x,y).                 \tag{1088}
\]
Here and below \(B\) with kernel arguments denotes an insertion,
distinct from the face signs of §379. This assertion follows by
reversing all the time links and using the symmetric end factors.
No locality, resolution or translation property of the measurement
is needed. The following inequalities hold for *all* kernels
(1088). Write
\[
        D_m(B)=\sum_{\ell=0}^{m-1}K^\ell B K^{m-1-\ell}.
\]
For unit vectors \(v,u\), possibly complex, and integer \(m\ge1\),
\[
 \boxed{\quad
 |\langle v,D_m(B)u\rangle|^2
     \le 2e^3 m\, \langle |v|,K^m |u|\rangle .
       \quad}                                                   \tag{1089}
\]
The conclusion is uniform over the observation. One can replace
\(B\) in different summands by different kernels obeying (1088).

*Proof.* Put \(b=B/K\) where defined, zero elsewhere. For
\(|z|\le1\) real let \(K_z(x,y)=K(x,y)e^{zb(x,y)}\).
The norm of \(B\) is at most one by domination. For unit \(f\)
set \(a=\|(I-K)f\|\). Then
\(\|Kf\|^2\le 1-a^2\), by \(0\le K\le1\) as operators.
Skew-adjointness gives
\[
 \|(K+zB)f\|^2
 \le 1-a^2+2|z|a+z^2\le1+2z^2 .
\]
The kernel remainder is bounded in absolute value by
\((e/2)z^2 K(x,y)\) by Taylor's integral remainder. Hence
\(\|K_z\|\le 1+3z^2\). Under the positive path measure with
product kernels \(K\) and end weights \(|v|,|u|\), let \(S\)
be the sum of the \(m\) scores \(b\). Its unnormalized exponential
moments at \(z=\pm m^{-1/2}\) are at most \(e^3\) by multiplying
the norm bounds. Since \(s^2\le e^s+e^{-s}\), its unnormalized
second moment is at most \(2e^3 m\). The absolute value in
(1089) is at most the integral of \(|S|\), with the **sum
taken before the absolute value**. Cauchy–Schwarz gives (1089).
All integrals are dominated by finite multiples of the unmarked
integral at fixed \(m\). The proof allows a new \(b\) at every
step. □

**PROVED extension.** One can use real unbounded interval
scores with finite conditional integrals, if the interval kernel
weighted by \(e^{zb}\) on actual histories has norm
\(\le e^{Cz^2}\) for both signs and sufficiently small \(|z|\),
uniformly. Then (1089) holds with \(2e^C\) for large \(m\),
by the identical path argument. For bounded scores the inserted
kernel alone suffices by (1088). In particular one need not
assume an exponential estimate for the *microscopic* probe
if its conditional mean obeys (1088). A polarization into real
and imaginary parts permits complex combinations, with the
constants multiplied accordingly.

### 381.1 A useful spectral version

Let \(\eta\downarrow0\). Take any two \(K\)-invariant spaces
\(V,W\) of bounded dimension with spectrum in
\([1-C_0\eta^2,1]\). Put
\(M_B=P_V B|_W\). Then
\[
   \|M_B\|=O(\eta), \qquad
   \langle |v|,|u|\rangle=o(1)
    \ \Longrightarrow\
    \langle v,Bu\rangle=o(\eta)
     \quad (v\in V,\ u\in W,\ \|u\|=\|v\|=1).                   \tag{1090}
\]
**PROVED.** In eigenbases take \(m=\lfloor c/\eta^2\rfloor\)
with \(c>0\) small enough that \(c C_0\le1/4\).
Each entry of \(D_m\) is the corresponding entry of \(B\)
times a sum of \(m\) products at least \(1-m C_0\eta^2\)
each. Equation (1089) gives the first estimate using bounded
dimension, with \(c\) now fixed. For the second, use any
\(0<\tau\le c\) and \(m=\lfloor\tau/\eta^2\rfloor\). On these
two spaces
\[
 \|P_V D_m(B)|_W-m M_B\|
             \le m(m-1) C_0\eta^2\|M_B\| .
\]
This follows by subtracting each of the two powers from the
identity in turn. Also
\[
 \langle |v|,K^m|u|\rangle
       \le\langle |v|,|u|\rangle+C_0 m\eta^2
\]
by Cauchy–Schwarz for \(I-K^m\). Indeed each modulus has form
value at most that of the original vector since the kernel of
\(K^m\) is nonnegative, and both original form values are at
most \(C_0m\eta^2\). A norm estimate of order \(m\eta^2\) on
a single modulus would require more.

At this point (1089) alone can lose the desired little-oh.
Use the exponential moment in its proof **before** taking the
second moment. If \(q=\langle |v|,K^m|u|\rangle\), Jensen on
the normalized path gives
\[
   |\langle v,D_m(B)u\rangle|
     \le \sqrt m\,q\log(2e^3/q),                               \tag{1091}
\]
with value zero at zero. Indeed the unnormalized integral of
\(e^{|S|/\sqrt m}\) is at most \(2e^3\). Divide by \(m\eta\).
After taking the upper limit at fixed \(\tau\), the error in
replacing \(D_m/m\) by \(M_B\), divided by \(\eta\), is
\(O(\tau)\). The main term is bounded by
\(O(\sqrt\tau\log(2/\tau))\), using monotonicity of
\(q\log(2e^3/q)\) on \([0,1]\) and \(q\le o(1)+C_0\tau\).
Let \(\tau\downarrow0\). This proves (1090) even for
non-eigenvector choices of the disjoint pair. All constants
are independent of the total number of other levels. The
same proof covers the stated exponential-moment extension.


## 382. A common polarization at two different momenta

**PROVED.** Let a finite abelian translation group \(A\) act by
measure-preserving maps on the configuration space, commuting
with \(K\) of §381. It is enough that this hold on functions
invariant under an additional group of measure-preserving maps,
such as the flat fields in §379. Those functions are closed
under modulus, and the corrected translations there preserve
modulus. Use complex Hilbert space with the real structure
of complex conjugation. Make these spectral hypotheses along
a sequence.

* In the zero-momentum space the top \(d\) states \(W\) have
  eigenvalues at least \(1-C_0\eta^2\), with \(d\) fixed.
  On their orthogonal complement **in that momentum** the
  eigenvalues are at most \(1-\gamma\), with
  \(\eta^2/\gamma\to0\).
* In a single nontrivial character space take an invariant
  space \(V\) with eigenvalues at least \(1-C_0\eta^2\).
  The character and the translation group may vary. The
  relevant spectral conditions are on the transfer with any
  extra group invariance imposed as above.

Then \(\dim_{\mathbb C}V\le d\) eventually. If the dimension
equals \(d\), there are real orthonormal bases of \(W\) and
complex orthonormal bases of \(V\) in which **all** of the
following matrices are diagonal up to \(o(1)\), uniformly
over the stated classes:
\[
   P_V M_f|_W,\quad |f|\le1,\qquad
   \eta^{-1}P_V B|_W,\quad B\text{ satisfying (1088)}.          \tag{1092}
\]
Here \(M_f\) is multiplication by a bounded slice function.
The second class includes complex linear combinations of a
bounded number of real probes with uniformly bounded coefficients.
For the same conclusions in smaller dimension assume also
a separation on the complement of \(V\) in its character space,
of the same order as required at zero momentum (the two
\(\gamma\)'s may differ). Then the rectangular matrices
have at most one entry of nonvanishing size per column,
with different such columns using different rows. Replacing the second class by
the exponential-moment extension with common constants works
as well. In particular for **any pair** \(C,D\) from (1092)
in **any** real orthonormal basis of \(W\),
\[
                    \|C^*D-(C^*D)^{\mathsf T}\|=o(1).         \tag{1093}
\]
The transpose is ordinary transpose, without conjugation.
This formulation does not name the basis of \(V\). The norm
of the skew part under real orthogonal changes on \(W\) is
unchanged. For a complex choice on \(W\) use transpose relative
to its original real structure, or use the basis-independent
commutator consequence below.

*Proof.* If needed pass to a subsequence of fixed dimension
\(r\le d+1\) in the second bullet, taking \(d+1\) orthogonal
eigenvectors if the dimension is larger. Every unit vector \(z\)
in either space has \(|z|\) at zero momentum. Since the kernel
is nonnegative,
\[
    \gamma\|(1-P_W)|z|\|^2
       \le \langle |z|,(1-K)|z|\rangle
       \le \langle z,(1-K)z\rangle\le C_0\eta^2 .               \tag{1094}
\]
The same assertion for any real unit vector in \(W\) will
supply a positive basis without any trace bound.

Choose a real orthonormal basis of \(W\) and a complex one
of \(V\). At each configuration form the vectors of evaluations
\(w\in\mathbb R^d,v\in\mathbb C^r\). Divide both by
\(R=(|w|^2+|v|^2)^{1/2}\) and use the measure \(R^2d\mu\)
of mass \(d+r\), ignoring \(R=0\). Take a weak limit of these
finite measures on the compact unit sphere. Denote the new
coordinates again by \(w,v\). Both second moment matrices
are identity, by integration of continuous functions.
For every real coefficient vector \(a\), \(|a\cdot w|\)
is a real linear form in \(w\) on the support. The same holds
for \(|b\cdot v|\) for every complex \(b\). Indeed the
projection coefficients given by integrating against each
\(w_i\) converge, and the squared residual tends to zero
by (1094). Continuity extends the identity to the support,
for each choice. No uniform pointwise statement about the
original configurations is being used.

Consequently there are at most \(d\) distinct **positive rays**
of nonzero \(w\) in this support. To see it, the real linear
forms restricted to the support are closed under positive
part and pairwise minimum. For any finite set of distinct
rays and a selected one, for each other ray choose a linear
form positive on the selected ray and nonpositive on the
other, possible also for opposite rays. The minimum of
their positive parts separates that ray from all the others.
More than \(d\) rays would give more than \(d\) independent
functions. Since the moment matrix has rank \(d\), there
are exactly \(d\). The weighted unit directions form the
columns of a square matrix with product with its transpose
equal to \(I_d\), so the directions are orthogonal. Rotate
the real basis accordingly. There is no support point with
\(w=0\), since all \(|v_k|\) would then vanish too.

On ray \(i\), \(w=t e_i\), \(t>0\), and \(v/t\) is a fixed
vector \(b_i\) up to a phase. Indeed all its absolute linear
forms are fixed, determining its rank-at-most-one outer
product by polarization. Since the integral of \(t^2\)
on that ray is one,
\[
                         \sum_{i=1}^d b_i b_i^*=I_r .           \tag{1095}
\]
In particular \(r\le d\). If \(r=d\), a unitary basis change
makes \(|v_i|=w_i\) on the support. Thus in the original
spaces, in these changed bases, \(\langle |v_j|,|w_i|\rangle
\to0\) for \(i\ne j\), by integration of a continuous function.
Equation (1090) proves (1092), and the multiplication bound
is direct. This already proves (1093) when \(r=d\).

For \(r<d\) a further argument would be needed if the second
space were an arbitrarily selected subspace of a degenerate
eigenspace. Indeed (1095) by itself is a tight frame and
need not consist of orthogonal vectors.


Use the additional separation stipulated for this case.
For a complex scalar \(z\) and real \(w\) let \(F(z,w)\)
project \(z\) onto the closed disk of radius \(w_+\).
It commutes with multiplying \(z\) by a phase and is
homogeneous under positive real scaling of both arguments.
The distance between two outputs is at most
\(|z-z'|+|w-w'|\), by nonexpansion of projection onto a
fixed disk and the radial formula. Thus for a basis member
\(v_k\) and a zero-momentum member \(w_i\),
\[
       \langle F,(I-K)F\rangle
        \le 2\langle v_k,(I-K)v_k\rangle+
            2\langle w_i,(I-K)w_i\rangle,\quad F=F(v_k,w_i).
\]
For this inequality one can ground-transform \(K\) first.
In the Wilson setting divide all functions by the strictly
positive invariant top vector, and weight the measure by its
square. The resulting kernel is stochastic, the form is half
the integral of squared differences, and homogeneity undoes
the transform. More generally no top vector is needed. For
\(0<\alpha<1\) choose a strictly positive \(L^2\) function
\(g\) on the probability space and use \(h=(1-\alpha K)^{-1}g
\ge g\). Dividing by \(h\) and weighting by \(h^2\) makes
\(\alpha K\) substochastic. Its form adds the integral of
the missing row mass times the squared modulus, which obeys
the same bound since \(|F|\le |v_k|\). Return to the original
space and send \(\alpha\uparrow1\). This proof uses probability
or sigma-finite reference spaces.

By its character and the extra separation, \(F\) is within
\(o(1)\) of \(V\). On the limiting sphere the same projection
argument as for (1094) puts \(F\) in the span of the \(v_k\).
Since (1095) implies \(\|b_i\|\le1\), this function is just
\(v_k\) on ray \(i\), zero elsewhere. Each nonzero \(b_i\)
therefore supplies a separate orthogonal direction in that
span. There are at most \(r\) such rays, and at least \(r\)
by (1095), hence exactly \(r\) with orthonormal vectors.
The preceding disjointness proof applies. Any failure of a
uniform conclusion would admit a subsequence on which the
corresponding best error stays positive, contrary to this
extraction. This proves the assertions. □

**PROVED qualifications and extensions.**

1. Without the additional separation in smaller dimension one
   can always *complete* the space along a subsequence on finite
   compact transfers. Adjoin the next eigenstate of that
   character whenever its rescaled deficit \((1-\lambda)/\eta^2\)
   stays bounded along a further subsequence. Otherwise that
   ratio diverges. Stop by dimension \(d\), using the first
   part of the proof to exclude \(d+1\). This does not authorize
   (1093) for a selected proper subspace. A projection onto a
   single oblique line in a two-dimensional space can destroy
   diagonality.
2. In the same real basis on \(W\), all the matrices \(C^*D\)
   coming from **any fixed finite set** of the tested momenta
   are diagonal up to \(o(1)\). Indeed the limiting rays of
   \(w\) come from the same zero-momentum subspace, or one
   can include all the \(v\)'s in the common sphere construction.
   In particular every pair of these products has commutator
   of norm \(o(1)\), even if the basis of \(W\) is subsequently
   changed by a complex unitary.
3. Under real half-turn symmetries one also has a permutation
   constraint. Any operator on configurations normalizing the
   translations and preserving \(K\), implemented by relabelling,
   takes the limiting \(w\) basis to itself up to permutation.
   Indeed the negative parts tend to zero and the limiting
   matrix is nonnegative orthogonal. Thus it permutes the
   limiting diagonal entries of all products in item 2.

This argument uses the positive-basis idea of §83.2. Here the
gaps may shrink, no bound on the sum over high energies is
needed, and the entries changing sign on time reversal are
resolved *after division by the small momentum*. The thin
support restrictions in §302 are absent.


## 383. Two measurements which no choice of spin basis can repair

**PROVED, conditional exclusion.** Use the zero band \(W\)
of §382 and two entire low bands \(V_+,V_-\) at a character
and its distinct conjugate, interchanged by complex conjugation.
Use either choice in (1092) twice, with real probes on real
functions, writing \(C_\pm,D_\pm\) for the two measured maps
from \(W\). Form the operator on \(W\)
\[
                   U=C_+^*D_+ + C_-^*D_- .
\]
Then in **any complex orthonormal basis**, with no real
convention required in an effective description,
\[
                            \|U-U^*\|\longrightarrow0 .        \tag{1096}
\]
Indeed in the real basis on \(W\) this sum is real by conjugacy.
Each term is symmetric up to \(o(1)\) by (1093). The conclusion
is invariant under all unitary basis changes, including an
unknown identification of magnetic states with effective states.
Using both momenta matters. Making a single complex generator
diagonal by a complex unitary need not keep its real structure.

For example suppose that in suitable identifications of the
three \(d\)-dimensional spaces the predictions are
\[
 C_+=C_-=c I+o(1),\qquad
 D_+=D_-=b J+o(1),\quad
 c,b\in\mathbb R\setminus\{0\},\quad J^*=-J\ne0 .              \tag{1097}
\]
These are incompatible since \(U-U^*\to4cbJ\). More generally
it is only this last nonzero skew part which matters. If each
of the four norm errors is at most \(\rho\) then the skew norm
is at least
\[
         4|cb|\|J\|-4\rho(|c|+|b|\|J\|+\rho).                  \tag{1098}
\]
Expand the two products and bound the error of taking their
skew parts by twice their norm errors. A strictly positive
right hand side fixed along the sequence suffices. Replacing
\(J\) by a direct sum with an arbitrarily large fixed zero
block cannot save this test. Unlike (1086), the obstruction
has no cancellation between spins if the responses retain a
nonzero block. The energy and visibility hypotheses remain.

### 383.1 The macroscopic version, without bounded microscopic probes

**PROVED.** Suppose \(\dim V_\pm=d\) as in §382. The same
conclusion (1096) holds for the following *first variations*.
Allow two families \(S_a(\theta)\), \(a=1,2\), of real
positivity-preserving operators on the full link space
for \(-\theta_0<\theta<\theta_0\). A different positive scalar
normalization for each operator at each cutoff and each
parameter is allowed. Work in the ordered physical limits at
**fixed** \(\theta\), then take \(\theta\to0\). Require

* the norms are bounded along the sequence at each fixed
  parameter,
* \(P_W S_a(\theta)|_W\) has a limit differentiable at zero
  with value a positive multiple of identity, and
* the limits of \(P_{V_\pm} S_a(\theta)|_W\) vanish at zero
  and have derivatives \(C_\pm,D_\pm\), respectively.

Use compatible identifications of the spaces, which may be
complex unitary. Only a sequence of positive parameters tending
to zero and their negatives with the indicated expansions
is needed. For the \(W,W\) blocks it suffices instead to have
distance \(o(|\theta|)\) from a bounded scalar matrix in
upper physical limit.

Indeed use the real, asymptotically positive frames \(w_i\)
of §382 and their partners at the two momenta,
\(\||v_{\pm,j}|-w_j\|_2=o(1)\), choosing conjugate frames.
One can extract limiting changes from any proposed coordinates
by compactness, the same for both families and all parameters.
At every fixed \(\theta\),
\[
 |\langle v_{\pm,j},S_a(\theta)w_i\rangle|
    \le \langle |v_{\pm,j}|,S_a(\theta)|w_i|\rangle
    = \langle w_j,S_a(\theta)w_i\rangle+o(1).                   \tag{1099}
\]
The last equality uses the norm hypothesis at that parameter
only. For \(i\ne j\) the limiting majorant is nonnegative for
both signs of \(\theta\) and zero at zero. Its derivative
there is zero. Thus the first variations are diagonal in the
paired frames, with conjugate entries for opposite momenta.
This proves (1096). The proof makes no exchange of a derivative
with a continuum limit. In particular no boundedness of a
cutoff stress tensor, or Taylor remainder uniform in the
cutoff, is required.

**A normalization available in the pure integral.** A slab may
be built by multiplying the original positive Wilson density
by positive real weights on histories, then integrating to
its ends. Even a real time-odd insertion exponentiated with
either sign works at a fixed cutoff for bounded insertions.
Positive projections at the ends are allowed. If the kernel
is square integrable and nonzero, divide by its Hilbert–Schmidt
norm. This puts the operator norm at most one. The square of
the normalizing factor is the ordinary integral of the slab
joined to its reverse at both ends, with independent interiors.
The remaining requirement that the low blocks have the stated
limits in this normalization is substantive. A very large
common scalar cancels, whereas a very large contribution from
other states can spoil the experiment. One can insert ordinary
positive propagations at both ends before normalizing.

**More than differentiability.** In limit frames, (1099)
also implies for two slabs, writing \(Z_a\) for their zero
blocks and \(Y_a\) for either of their momentum blocks,
\[
      |(Y_1^*Y_2)_{ij}|\le (Z_1^{\mathsf T} Z_2)_{ij}.         \tag{1100}
\]
All entries of the \(Z_a\)'s are nonnegative in these frames.
If each \(Z_a\) differs by at most \(\delta\) in operator
norm from a scalar \(z_a I\), the norm of the skew part
\(U-U^*\) for the paired products at these parameters is
at most
\[
             4(d-1)\delta (|z_1|+|z_2|+\delta).
\]
Indeed the off-diagonal entries of \(Z_1^{\mathsf T}Z_2\)
are at most \(\delta(|z_1|+|z_2|+\delta)\), and the real sum
of the two conjugate products has zero skew diagonal. Use
the row and column sum bounds for the norm. The derivative
argument in (1099) is sharper when both off-diagonal factors
are small. This bound by itself after division by \(\theta^2\)
need not tend to zero.


## 384. An explicit charged spectrum and the scale of the third momentum

**PROVED for a model.** Here are the two momenta and the relative
sizes of the gaps for a heavy magnetic particle with its Coulomb
image, a harmonic flux and massless radiation. The model is an
infrared proposal in the compulsory sector, with specified
approximations. No infrared convergence to it is presumed.

Use physical \(2X=Y=H=L\), measuring \(h\) from the fixed plane
of the marked edge and writing \(s\) for time. In the positively
oriented cover specify the position of the positive charge by
\((x,y,z)\), and that of its negative image by
\((x+L/2,y,-z)\). There is no free sign label on this cover.
The two-dimensional coordinate has periods \(L,L\). A trip
around \(h\) can also change a harmonic flux, so use an unwrapped
height \(z\in\mathbb R\). Here is an explicit flux convention
and its energy. It is part of the model.

On the cover prescribe the \(xy\) flux in turns at \(h=H/2\)
to be \(2k\), \(k\in\mathbb Z\). For \(-H/2<z<H/2\) away
from the image planes the flux on crossing a charge jumps by
its signed unit. It equals \(2k-\operatorname{sgn}z\) between
\(-|z|\) and \(|z|\), \(2k\) elsewhere. Its mean is
\(2k-2z/H\), so the mean field squared, integrated over the
cover, is \(4(z-kH)^2/L^3\). Changing the coordinate chart
by a trip through the end of the interval and relabelling
\(k\) to keep \(z-kH\) continuous gives the real line.
The formula extends by its limits. Below use \(z\) for this
unwrapped variable. The even choice at the other fixed plane
\(h=H/2\) corresponds to no sign on that \(xy\) section,
whose cover is double. The odd choice at \(h=0\) is consistent
with (1080). In lattice terms an \(x\) trip at one of the
endpoints of the marked edge must be closed by crossing that
edge. Sweeping this loop in \(y\) includes the one negative
face. At the opposite plane one can close without that edge.
The flux convention specifies a candidate potential, without
claiming a classification of abelian bundles with sources.

For extra generality retain a periodic image attraction.
Let \(g\) denote the mean-zero Green function of \(-\Delta\)
on the unit cubic three-torus, evaluated away from zero.
We need only the function
\[
      V(u)=g(1/2,0,0)-g(1/2,0,2u).
\]
It is smooth, even, periodic, nonnegative and zero at zero.
For a direct verification put
\(k_t(b)=\sum_{n\in\mathbb Z}(4\pi t)^{-1/2}
 e^{-(b+n)^2/(4t)}\).
The difference is the integral from zero to infinity of
\(k_t(1/2)k_t(0)(k_t(0)-k_t(2u))\).
The Fourier coefficient of \(k_t\) at \(m\) is
\(e^{-4\pi^2m^2t}\) by unfolding the Gaussian. This proves
the sign and exponential convergence with all derivatives
at large \(t\), and integrating nonconstant modes gives the
inverse Laplacian. At zero the first factor decays like
a power times \(e^{-1/(16t)}\), which dominates the power
bounds on all derivatives of the remaining factors from
the Gaussian sums. This also gives \(0\le V(u)\le C u^2\)
globally. For opposite point sources the cross term of
the inverse-Laplacian quadratic form has a minus sign,
separation \((L/2,0,2z)\), and scales as \(1/L\), by
rescaling volume and Laplacian. The constant self-energies
are omitted. Only the explicitly defined difference is
used. Taking its coefficient zero gives a simpler model.

### 384.1 The height spectrum

Use positive mass \(M\), \(\kappa>0,\ b\ge0\) and the
Hamiltonian on \(L^2(\mathbb R,dz)\)
\[
        H_z= -\frac{1}{2M}\partial_z^2+
              \frac{\kappa z^2}{L^3}+\frac bL V(z/L).          \tag{1101}
\]
The level spacing at the bottom is of order \(L^{-3/2}\).
More precisely for each fixed \(n\ge0\),
\[
 L^{3/2} E_n(H_z)\longrightarrow
  (n+\tfrac12)\sqrt{(2\kappa+bV''(0))/M}.                      \tag{1102}
\]
**Proof.** Set \(z=L^{3/4}u\) unitarily. The rescaled potential
\(\kappa u^2+b\sqrt L V(L^{-1/4}u)\) is between
\(\kappa u^2\) and \((\kappa+bC)u^2\) and converges locally
uniformly to \((\kappa+bV''(0)/2)u^2\). The form domain has
square-integrable derivative and \(u f\) square integrable.
Its bounded sets in the form norm are compact in \(L^2\)
up to subsequences, by the \(O(R^{-2})\) tail in squared norm
and interval compactness (approximate by local averages on
a partition, with squared error at most mesh squared times
the derivative integral). Thus the forms have discrete spectra.
The first \(n+1\) oscillator eigenfunctions as trial space
give the upper limit by domination. For the lower limit
extract the first \(n+1\) orthonormal eigenfunctions along
a subsequence realizing the lower limit. The bounds ensure
strong \(L^2\) convergence after extraction and weak derivative
convergence. On every interval the limiting potential integrals
converge on their linear combinations. Lower semicontinuity,
then increasing the interval, bounds the form on the entire
limiting trial space by the limiting \(n\)-th level times
squared norm. The variational principle proves the lower
bound. The oscillator levels used here follow by applying
the raising operator \(-\partial_u+M\omega u\) repeatedly
to \(e^{-M\omega u^2/2}\) for frequency \(\omega\), gaining
\(\omega\) by commutation. The resulting polynomials times
the Gaussian are complete since a function orthogonal to
all of them has zero entire Laplace transform after Gaussian
multiplication, by Taylor expansion and Cauchy–Schwarz.
This proves (1102). The same lower comparison gives a bound
linear in \(n+1/2\) on all rescaled eigenvalues. In particular
the shifted heat trace tends to one for \(t/L^{3/2}\to\infty\),
by the positive limiting first spacing and this tail bound.
The ground is even for large \(L\), since a simple ground
can be taken nonnegative by the absolute-value form inequality
and reflection preserves it.

### 384.2 Include motion, spin and the photon

Take the sum of a common rest energy, \(H_z\),
the planar kinetic energy \(-(\partial_x^2+\partial_y^2)/(2M)\),
and an independent radiation Hamiltonian, with a spin space
of fixed dimension \(d\). For radiation one may take two
oscillators per nonzero momentum \(2\pi k/L,\ k\in\mathbb Z^3\),
of frequency \(2\pi|k|/L\), or their glide-invariant modes
with the constant modes treated separately. Only a unique
invariant oscillator vacuum and an upper bound by this mode
count are used. The shifted heat trace at \(t/L\to\infty\)
tends to one because the logarithm of the product is bounded
by \(\sum_{k\ne0}2e^{-2\pi|k|t/L}/(1-e^{-2\pi t/L})\),
which tends to zero by summing shells. Other discrete fluxes
of positive quadratic costs divided by \(L\) and a unique
zero also obey this estimate with a different tail. Common
energies may include an arbitrary additional \(L\)-dependent
self-energy. These are specified model degrees of freedom,
without a derivation of the neglect of recoil, spin interactions
or further species in Yang–Mills.

Subtract the bottom energy. At zero total planar momentum the
lowest \(d\) states have the orbital ground with no radiation.
Any nonzero momentum carried by radiation already costs at
least \(2\pi/L\). Thus the next level in this momentum has
gap of order \(L^{-3/2}\). At the two momenta
\((\pm 2\pi/L,0)\) the \(d\) low states are again the spin
multiplet with the orbital ground in height and no radiation,
now with energy \(2\pi^2/(M L^2)\). This proves the hypotheses
of §382 with \(\eta=1/L\) at a unit propagation time.
At time \(t=\tau L^2,\ \tau>0\) the shifted heat converges
in the following sense. The trace outside planar motion
times these internal ground spaces tends to zero, since
the whole planar heat trace is the finite Gaussian sum
\(\sum_{\ell\in\mathbb Z^2}e^{-2\pi^2\tau|\ell|^2/M}\).
Thus zero-momentum projection isolates the spin triple of
characters for (1083), even at these times. In the cover
description \(r_x,r_y\) reverse height, \(r_h\) preserves it.
The even ground gives precisely the orbital signs used in
§380, with any extra one-dimensional convention allowed.
The splitting between the translational scale and the
height scale was needed for (1094). A free *third* coordinate
with the same \(L^{-2}\) spacing would not give that argument.

**ARGUED interpretation.** This is one possible large-box
charge spectrum. The particle susceptibility to a flat flux,
interaction with its image, and photon oscillators were included
to show why projecting out two translations and retaining
one bound coordinate can be consistent scale by scale. The
actual number of internal ground states, an infrared particle
with no isolated mass shell, and mixing with electric or
additional magnetic sectors are independent issues. There
is no assumption about an infinite-volume particle pole in
(1082), (1090), (1093) or (1099).


## 385. What a local rotation would predict

**PROVED for specified responses in the model.** Work in the
dimensionless angles \((\xi,\upsilon)=2\pi(x,y)/L\). The constant
and the two functions \(e^{\pm i\xi}\) are unit vectors with
probability Haar measure. In height and radiation take the
ground states throughout. Use planar heat \(E\) with multiplier
\(e^{-\alpha|k|^2}\), \(\alpha>0\), thus an actual time
\(\alpha M L^2/(2\pi^2)\). Let \(J\) be a real skew generator
of rotations about \(h\) on the spin space. For integer spin
\(j\) its eigenvalues are \(i m,\ -j\le m\le j\).
The following are precise probes of a candidate theory.

* A scalar pulse multiplies by \(1+a\cos\xi\), \(0<|a|<1\).
  Its linear version replaces \(a\) by the parameter \(\theta\).
* A shear pulse acts by
  \[
  (U_\theta f)(\xi,\upsilon)=
    \exp\!\left(\tfrac{\theta}{2}\cos\xi\,J\right)
                   f(\xi,\upsilon+\theta\sin\xi).                \tag{1101a}
  \]
  This is the flow of the velocity \(\sin\xi\,\partial_\upsilon\)
  with spin transported by its local angular velocity.
  Indeed the antisymmetric part of the velocity gradient
  rotates the plane at \(\cos\xi/2\), constant on a trajectory
  of this flow. The Jacobian is one, and the spin factor is
  orthogonal. This fixes the convention for \(J\), with a
  reversal of its sign permitted. The nonzero spin response
  is a **hypothesis** about the coupling to a shear.

Sandwich both pulses by \(E\). Include shifted ordinary heat
for the other degrees of freedom on both sides. The norms
are at most \(1+|a|\) and one. The zero blocks have values
\(I\) at zero and zero first derivatives. The two derivatives
out to either momentum are
\[
                  C_\pm=\tfrac12e^{-\alpha}I,\qquad
                  D_\pm=\tfrac14e^{-\alpha}J .                 \tag{1102a}
\]
Indeed the derivative of the displacement kills a constant,
whereas \(\cos\xi\) has both Fourier coefficients \(1/2\).
A common positive smooth scalar normalization with nonzero
value at zero merely rescales these coefficients. This proves
a violation of (1096) for **every nonzero integer spin**, even
in a fixed mixture with scalars or other spins. For the slab
form of the test all derivatives are computed on the limiting
model only.

One may instead use two infinitesimal time-odd responses. Replace
the scalar by unitary transport of half-densities for
\(\dot\xi=\sin\xi,\ \dot\upsilon=0\). If \(\phi_\theta\)
is its circle flow, take
\(\sqrt{\phi_\theta'(\xi)} f(\phi_\theta(\xi),\upsilon)\).
It is positive, unitary and has derivative
\(\sin\xi\,\partial_\xi+\cos\xi/2\). This gives \(C_\pm=
e^{-\alpha}I/4\). Only a nonzero longitudinal coefficient
and nonzero local rotation coefficient are important.

**ARGUED physical scope.** A way to seek these responses on
links is through a smooth lapse weighting a spatially varying
rest energy and a real Euclidean shear coupling to momentum
density. The contribution from an intrinsic rotation is what
is tested. The coordinate expression (1101a) is a model of
the transport of a particle with a frame. A nonsymmetric
deformation need not act on a given effective sector by this
formula. In particular the full response to varying an
external metric can include contributions from the vacuum,
other orbitals or the apparatus implementing the seam. A
rigid isometry of the periodic fine lattice does not supply
(1101a). The next section makes the required matching much
smaller, using only scalar partition functions.


## 386. Six positive integrals suffice, with a finite error bound

**Main finite result, PROVED.** The preceding development suggests
a simpler experiment. Combine the two sources **in one slab**.
The following inequality uses no spectral assumptions on Wilson
theory. It applies at every cutoff, without taking a thin region,
a derivative, a momentum difference or a large power.

Use a nonzero real Hilbert–Schmidt kernel \(K_0\ge0\), and any
other real Hilbert–Schmidt kernel \(A\ge0\) between the same
ends. These signs mean nonnegative kernels. Put
\(H_0=K_0^*K_0,\ H=H_0/{\rm Tr}H_0\), and measure
\[
 \begin{array}{lll}
    {\rm Tr}H_0,& {\rm Tr}H_0^2,&{\rm Tr}H_0^3,\\
    {\rm Tr}(H_0 A),&{\rm Tr}(H_0 A H_0 A),&{\rm Tr}(A^* A).
 \end{array}                                                     \tag{1103}
\]
Thus \(A\) goes in the **same** direction twice in the fifth
experiment and in opposite directions in the sixth. Define
\[
   c={\rm Tr}H^2,\quad v={\rm Tr}H^3-c^2,\quad
   t={\rm Tr}(HA),\quad s={\rm Tr}(HAHA),\quad B_2={\rm Tr}(A^*A).
\]
Then \(c>0,\ v\ge0\), and
\[
 \boxed{\displaystyle
      c t^2-s\ \le\ (2\sqrt2+2)\,B_2\,(v/c)^{1/4}.}             \tag{1104}
\]
In particular the constants do not grow with the number of links,
the number of levels, a volume or a coupling. All dependence on
\(K_0,A\) is through the six integrals. A positive rescaling of
either slab makes no difference to the test when divided by
\(B_2>0\).

### 386.1 Proof by normalized columns

Let \(K=K_0/\|K_0\|_{\rm HS}\), \(l(x)=\|K(\cdot,x)\|_2\)
and let \(\nu(dx)=l(x)^2\mu(dx)\), a probability. On the
support in use write \(u_x=K(\cdot,x)/l(x)\). With
\(h(x,y)=\langle u_x,u_y\rangle\) one has \(0\le h\le1\).
Set \(a(x,y)=A(x,y)/(l(x)l(y))\) there. Zero columns contribute
nothing to \(t,s\), and
\(\int a^2\,d\nu\,d\nu\le B_2\). In the next formulas every
variable is integrated independently with law \(\nu\).
The kernels give
\[
 \begin{split}
  c&=\mathbb E h(x,y)^2,\qquad t=\mathbb E a(x,y)h(x,y),\\
  s&=\mathbb E a(x,y)a(z,w)h(y,z)h(w,x).
 \end{split}                                                     \tag{1105}
\]
Hilbert–Schmidt composition justifies the traces, or first
integrate nonnegative kernels by Tonelli and use the norm
bounds. Write \(\lambda=\|H\|\), \(\delta=\lambda-c\).
With the eigenvalues \(\lambda_i\ge0\) of \(H\) as probability
weights, their mean is \(c\) and variance \(v\). Consequently
\[
                0\le\delta,\qquad c\delta^2\le v                \tag{1106}
\]
by keeping just a largest eigenvalue of the compact operator.
The positive column vectors have
\[
  \mathbb E h(x,y)=\|K l\|^2\le\lambda,\qquad
  0\le r(x):=\mathbb E_z h(x,z)^2=\|K^*u_x\|^2\le\lambda .
\]
Hence \(\mathbb E h(1-h)\le\delta\) and
\(\mathbb E(r-c)^2\le c\delta\).

Set \(b(x)=\mathbb E_y a(x,y)h(x,y)\). Then \(b\ge0\),
\(\mathbb E b=t,\ \mathbb E b^2\le B_2\).
In the expression for \(s\) insert the factors \(h(x,y)\)
and \(h(z,w)\), decreasing the integral. Replace
\(h(y,z)h(w,x)\) there by \(h(x,z)^2\). The absolute error
of the integrand apart from the two \(a h\) factors is at most
\[
      \sqrt{2(1-h(x,y))}+\sqrt{2(1-h(z,w))},
\]
by the distance formula for unit vectors. By Cauchy–Schwarz,
\(\mathbb E a h\sqrt{1-h}\le\sqrt{B_2\delta}\), and
\(t\le\sqrt{B_2}\). Therefore
\[
       s\ge \mathbb E b(x)b(z)h(x,z)^2-2\sqrt{2\delta}\,B_2 .
\]
The squared kernel is a Gram kernel for \(u_x\otimes u_x\).
Its quadratic form on \(b-t\) is nonnegative. Expanding gives
\[
 \mathbb E b(x)b(z)h(x,z)^2
 \ge c t^2+2t\,\mathbb E b(x)(r(x)-c)
 \ge c t^2-2B_2\sqrt{c\delta}.
\]
Use \(c\le1\) and (1106) to finish (1104). □

This proof also explains why normalizing \(A\) by its trace
against \(H\) alone can be dangerous. Large entries connecting
to the discarded columns are allowed to cost as much as the
last integral in (1103).

### 386.2 Direct realization in the gauge integral

**PROVED.** Take \(K_0=\Pi T_B^{n_0}\) of §379, with any positive
integer \(n_0\), in the compulsory magnetic sector. Take \(A\)
to be any second slab, with arbitrary bounded nonnegative real
weight on its histories and optional averages \(\Pi\) at
either end. It can have different length. The kernel is square
integrable on compact link space by boundedness. All products
in (1103) are ordinary integrals with sums of relabelled joins,
flat signs and the spatial plaquette background. Reversal of
a slab transposes its end kernel. No magnetic particle has
to be identified on any configuration. For example, an
exponential of a bounded real function of the links times
any additional nonnegative detector is permitted, with a new
function at each mesh. Arbitrary common factors of the pure
transfer or of the detector cancel. There is no need to prove
that the denominator of (1081) has a particular asymptotic
relative to the ordinary torus.

In fact the inequality applies to *any* spatial quotient or
the ordinary periodic torus and any pair of such positive
slabs. It also applies if reflection positivity is only
available on a coarser set of planes. It uses a single
positive integration over the complete shared field. The
special role of the glide is to make it possible for a
charged term to be leading there.


## 387. A fixed, finite violation, including even spins

**PROVED for the charged model.** No infinitesimal response,
two-momentum comparison, or identification of basis vectors
is necessary for the following exclusion. Use the model of
§384 with the spin space a finite sum of integer-spin
representations, of total dimension \(d\). Subtract the common
bottom energy. Let \(K_0\) be propagation for \(\tau L^2\),
\(\tau>0\), with projection to total \(x,y\) momentum zero.
Let \(A\) have the same projected propagation on either side
of the pulse
\[
                  (1+a\cos\xi)\,U_\theta,\qquad
                   0<|a|<1,\quad 0<|\theta|j_{\max}/2\le |a| .
                                                               \tag{1107}
\]
Here \(U_\theta\) is (1101a). Take \(j_{\max}>0\) the largest
spin present. We calculate the **six proposed numbers**.
The pulse is allowed in the comparison Hamiltonian. That it
comes from a nonnegative gauge integral is exactly what the
test will disprove.

The shifted projected propagation converges to the bottom
projection \(P\) of rank \(d\) in trace-norm error by §384.2.
More explicitly the norm of its difference from its own
bottom projection tends to zero in trace norm, even though
the spaces vary. The product rule with pulse norm at most
\(1+|a|\) therefore gives the following limits for the
six numbers, in the indicated normalizations:
\[
 \begin{split}
       &{\rm Tr}H_0,\ {\rm Tr}H_0^2,\ {\rm Tr}H_0^3\to d,
                  \qquad c\to 1/d,\quad v\to0,\\
       &t\to d^{-1}{\rm tr}\,M,\qquad
        s\to d^{-2}{\rm tr}\,M^2,\qquad B_2\to{\rm tr}\,M^*M,\\
       &M=\int_0^{2\pi}(1+a\cos\xi)
            \exp\big((\theta/2)\cos\xi\,J\big)\frac{d\xi}{2\pi}.
 \end{split}                                                     \tag{1108}
\]
The shear of the argument has no effect on the entering
constant mode. Motion, height and radiation contribute unit
ground overlaps. In particular a scalar rest cost of any
size cancels. Identical limits for these ratios suffice
even with other dynamics.

List the rotation weights \(m\) with multiplicity, set
\(r_m=m\theta/2\), and put \(x=\cos\xi\) for a uniform angle.
By symmetry the corresponding eigenvalue of \(M\) is
\[
        A_m+iB_m=\mathbb E\cos(r_m x)
                    +ia\,\mathbb E x\sin(r_m x).
\]
The weights come in opposite pairs or are zero. For
\(|r_m|\le |a|<1\),
\[
   0\le1-A_m\le r_m^2/4,\qquad
      |B_m|\ge (5/12)|a r_m| .
\]
Indeed \(1-\cos u\le u^2/2\) and integrating this inequality
gives \(|\sin u-u|\le |u|^3/6\). Use
\(\mathbb E x^2=1/2\). Also \(|A_m+iB_m|\le1\) since the
averaging weight is a probability. With \(\bar A\) the mean
of the \(A_m\)'s, the limiting left hand side of (1104) is
\[
 \begin{split}
  \frac{1}{d^2}\left(\sum_m B_m^2-\sum_m(A_m-\bar A)^2\right)
   &\ge\frac1{d^2}\sum_m
            \left(\frac{25}{144}a^2 r_m^2-\frac{r_m^4}{16}\right)\\
   &\ge \frac{a^2\theta^2}{36d^2}\sum_m m^2>0 .                 \tag{1109}
 \end{split}
\]
In the first step replace \(\bar A\) by one to increase
the subtracted sum. Thus the prediction violates (1104).

**A finite tolerance.** Set
\[
       g=\frac{a^2\theta^2}{36d^3}\sum_m m^2,\qquad
       F=(ct^2-s)/B_2 .
\]
The proposed limiting \(F\) is at least \(g>0\), since
\(0<{\rm tr}\,M^*M\le d\). At **any single box** the two
predictions
\[
         F\ge g/2,\qquad
         v/c < \big[g/(4\sqrt2+4)\big]^4                       \tag{1110}
\]
are incompatible with the pure gauge measure. They are
jointly true for all sufficiently large finite \(L\) in the
model. This proves a separation by two dimensionless numbers
with a cutoff-independent tolerance depending only on the
chosen pulse and the rotation weights. The tolerance can
be very small. It is independent of \(M\) in (1101), the
monopole production amplitude and the photon stiffness.
The physical size needed for an asymptotic formula to have
that tolerance is not given by (1110).

**Range.** One can replace \(J\) by any real skew matrix,
using its paired frequencies in place of \(m\) and their
maximum in (1107). This follows by diagonalizing the normal
matrix over \(\mathbb C\), with conjugate eigenpairs by
reality. The test detects continuous orthogonal transport
of any nontrivial internal multiplet under this pulse.
It allows arbitrarily many fixed extra scalar states. A
zero-momentum, order-\(L^{-2}\) spin splitting which persists
over \(\tau L^2\), or an extra heat contribution at this
scale, can change the first three integrals. The finite
inequality remains the appropriate test in that case.


## 388. A closed sequence of weak shifts rotates the spin alone

**Improvement.** The scalar detector in (1107), identification
of individual form factors, and even the hierarchy of orbital
levels are avoidable in a useful case. A finite sequence of
shifts of the spatial frame has identity final map on every
position. Its rotation of the spin can be any prescribed angle,
the same at every position. This gives a sign test with one
ordinary positive integral in a single-spin model. For mixed
spins use §386 again.

### 388.1 Exact synthesis

**PROVED.** Use dimensionless coordinates \(\xi,\upsilon\)
as in §385. For a smooth increasing circle diffeomorphism
\(\phi\) and a periodic smooth real function \(v\), use the
two transports
\[
 \begin{split}
     (L_\phi f)(\xi,\upsilon)&=\sqrt{\phi'(\xi)}
                              f(\phi(\xi),\upsilon),\\
     (D_v f)(\xi,\upsilon)&=\exp(v'(\xi)J/2)
                              f(\xi,\upsilon+v(\xi)).
 \end{split}                                                     \tag{1111}
\]
They are unitary. The first is longitudinal transport of a
half-density with zero local rotation. The second is the
transverse rule of §385. A different common nonzero rotation
coefficient works with a rescaling below. The identity
\[
      L_\phi D_v L_\phi^{-1}D_{-v\circ\phi}
       = \exp\!\left(\tfrac12
                   v'(\phi(\xi))(1-\phi'(\xi))J\right)         \tag{1112}
\]
follows by substitution. The Jacobians cancel, and both
displacements in the second coordinate cancel exactly.
The right hand side is a multiplication, with no derivatives
of the wave function.

Fix \(0<e<1\). For \(b(\xi)=\cos\xi\) or \(\sin\xi\),
and \(\sigma=\pm1\), choose
\[
      \phi'(\xi)=1+\sigma e b(\xi),\qquad
      v'(\phi(\xi))=\sigma k\big(b(\xi)-\sigma e/2\big).       \tag{1113}
\]
Use \(\phi(\xi)=\xi+\sigma e\sin\xi\) for cosine,
\(\phi(\xi)=\xi-\sigma e\cos\xi\) for sine. Both are
orientation preserving smooth lifts of circle maps.
The proposed derivative of \(v\) has mean zero in its
**own** variable. In fact averaging
\((b-\sigma e/2)(1+\sigma e b)\) in \(\xi\) gives zero.
Thus a periodic smooth primitive exists, with arbitrary
additive constant. Under \(\xi\mapsto \xi+\pi\) the two
choices of sign of \(\phi\) are interchanged up to translation.
These are measurements on the oriented spatial cover. There
is an important descent condition, addressed just below.

For each \(b\), multiplying (1112) at the two signs gives
\(\exp(-ke b(\xi)^2 J)\). Multiply the cosine and sine
results. The final operator on the entire orbital space is
\[
                I_{\rm orbital}\otimes\exp(\varphi J),
                  \qquad k=-\varphi/e .                        \tag{1114}
\]
There are sixteen factors (1111), including the inverses.
Neither the choice of mass nor any small-displacement
expansion enters this identity.

**Descent to the glide.** An individual source on \(M\)
has to descend during the experiment, not just at the end.
The first harmonics in (1113) along the **double** \(x\)
circle need not do so. One repair is to use
\(b=\cos(2\xi),\sin(2\xi)\), with the displacement
\(\phi-\xi\) divided by two and the arguments of its
trigonometric functions doubled. Then
\(\phi(\xi+\pi)=\phi(\xi)+\pi\), and \(v'\) has zero
integral in every half-period, so take \(v\) of period
\(\pi\). All sixteen maps, velocities and frame rotations
commute with the glide. The mean and square identities
are identical, so (1114) holds unchanged. Use this repair
also for a single-valued geometric realization of §385
or §387, replacing \(a\cos\xi\) by \(a\cos(2\xi)\) and the
displacement by \((\theta/2)\sin(2\xi)\). The two momenta
in that version are \((\pm4\pi/L,0)\), with planar heat
multiplier \(e^{-4\alpha}\). The integrated matrix (1108)
is identical. An alternative is to interchange \(x,y\) in
the planar construction and vary the sources along the
ordinary \(y\) circle, reversing the convention for \(J\)
if necessary. No lift-sensitive microscopic detector is
needed for the repaired proposal.

### 388.2 A sign and a test that also sees mixtures

**PROVED for the specified response.** Suppose the normalized
heat in the compulsory sector factors as an orbital and
spectator heat with the spin identity. Suppose a pulse acts
as (1114), with identity on spectators, to the accuracy of the
trace ratios being tested. With one spin \(j\ge1\), insert the
pulse in a thermal trace. Its ratio to the unmarked trace is
\[
       \frac{1}{2j+1}\sum_{m=-j}^j e^{im\varphi}
       =\frac{\sin((2j+1)\varphi/2)}{(2j+1)\sin(\varphi/2)}.
\]
The equality is the finite geometric sum. At
\(\varphi=3\pi/(2j+1)\) this is strictly negative.
No zero-momentum projection is needed for the ideal identity.
A positive multiplicative renormalization at either end can
never give that sign. With projected ends one obtains the
same answer. An error smaller than the absolute value of the
displayed ratio in the chosen normalization still contradicts
positivity. A decoupled sector of arbitrary heat multiplicities
cancels if it has exactly the same response in numerator
and denominator. A charged sector is needed because ordinary
vacuum dominance would otherwise test the vacuum's rotation.

For a fixed mixture of spins with a common orbital ground,
use the projection and times of §387. For the slab containing
the loop, (1108) now has \(M=e^{\varphi J}\) and \(B_2\to d\).
For \(0<|\varphi| j_{\max}\le1\), set \(r_m=m\varphi\).
Since \(\sin^2 r_m\ge25r_m^2/36\) and
\((1-\cos r_m)^2\le r_m^2/4\), the same variance calculation
as in (1109) gives
\[
              \lim F\ \ge\
               \frac{4\varphi^2}{9d^3}\sum_m m^2>0 .           \tag{1115}
\]
So even when **all rotation traces are nonnegative** because
of extra scalars, the six-integral test excludes the stipulated
response. The hypotheses can be stated entirely with those
six numbers by (1110), using the right hand side of (1115)
for \(g\). If the rotation is trivial on the whole leading
space, \(F\to0\) and this test passes.

### 388.3 There is time for smooth pulses

**PROVED in the particle model.** The shifts need not be
instantaneous, or of order one in physical velocity. Give
each of the sixteen factors a physical duration \(w\), where
\(L\ll w\ll L^2\). For example \(w=L^{7/4}\) in fixed units.
For a longitudinal factor use the isotopy
\(\phi_t(\xi)=(1-t)\xi+t\phi(\xi)\) on lifts, \(0\le t\le1\).
Its derivative is uniformly positive. The change acting on
the left on half-densities has generator
\(a_t\partial_\xi+a_t'/2\) with \(a_t=\dot\phi_t/\phi_t'\),
as seen by differentiating \(L_{\phi_t}\).
For its inverse one can reverse the schedule or use the
same construction for \(\phi^{-1}\). For the transverse
shift take \(D_{tv}\). Reparametrizing by a smooth increasing
clock with vanishing end derivatives leaves the end map
unchanged. The physical velocities are bounded by
\(C L/w\) and their first spatial derivatives by \(C/w\).
Thus the velocity tends to zero, while its integrated
spatial derivative remains finite.

Insert actual planar heat during these motions. To be precise
one may subdivide each duration arbitrarily, alternating exact
transport increments with planar heat for the subdivided times.
For an exact smooth initial planar function \(f\) the ideal
intermediate transports have uniformly bounded \(\|\Delta f_t\|_2\)
in angular variables, because there are finitely many smooth
diffeomorphisms, smooth spin matrices and compact time intervals.
The extra error at a heat step of duration \(u\) on that
trajectory is at most
\(2\pi^2 u\,\|\Delta f_t\|_2/(M L^2)\), by Fourier expansion
and \(1-e^{-q}\le q\) for \(q\ge0\). The other factors are
contractions. Telescoping therefore gives total error
\(O_f(w/L^2)\), uniformly in the subdivision. The same is
true for any strong limit of this protocol. The inserted
shifted spectator and height heats are contractions and
fix their ground states. With projected outer heat of
duration \(\tau L^2\), discard its excited part in trace
norm by §384.2. The remaining constant planar functions
are smooth and finite in number, proving (1108) with
(1114), including the reversed join. For ordinary outer
heat without projection, first truncate the absolutely
summable planar heat series and apply the same argument
to its finitely many modes. This proves the single-spin
sign limit as well. The argument controls a model with
decoupled spectators under the pulses. It does not estimate
their response to a Wilson source.


## 389. How much rotation matching is needed?

### 389.1 A local uniqueness calculation for one integer spin

**PROVED under the following response hypotheses.** In a flat
chart let real half-density wave functions take values in one
real integer-spin \(j\) representation of spatial rotations.
Suppose the infinitesimal shift of the frame by a velocity \(v\)

1. acts by a real skew-adjoint first order differential
   expression with principal part \(v\cdot\nabla\) times identity,
2. has remaining coefficients local, translation independent
   as a rule, linear in \(v\) and its first derivatives and
   covariant under all local proper **three-dimensional** rotations,
3. acts by ordinary translation on constant velocities and
   by the geometric spin action on rigid rotations. Use the
   convention for the sense of the spin action consistent
   with pullback on arguments.

Then the two generators in (1111) are forced, up to the choice
of rotation convention. In fact, by integration by parts on
compactly supported functions the zero-order term must be
\[
                  \tfrac12{\rm div}(v)\,I+C(\nabla v)
\]
with \(C\) real skew. Constant velocities remove a separate
\(v\) term and rigid rotations fix \(C\) on antisymmetric
matrices. For a symmetric tensor \(n n^{\mathsf T}\) take
\(n\) the third unit vector. Its image commutes both with
the circle about \(n\) and the proper half-turn about the
first axis. Complexifying, each axial weight has multiplicity
one, so this image has imaginary diagonal entries \(i c_m\).
Reality implies \(c_{-m}=-c_m\). The half-turn interchanges
the two weight lines, so \(c_{-m}=c_m\). All entries vanish.
Rotate the axis and span the real symmetric matrices by
these tensors. Thus only the local angular velocity remains.
For longitudinal motion it is zero, and for the transverse
motion it is half the derivative in (1111). Solving these
two transport equations gives exactly (1111). □

**Limits.** This uses local rotations in a chart, not an
assertion that the whole glide has a continuous rotation group.
The proof fails for multiple copies allowing skew mixing
of equal weights. The pulse test for a mixture in §388.2
requires the specified response in that case. It also does
not show that a charged sector has a local first-derivative
expansion in a theory with massless radiation. If additional
terms are skew bounded multiplication operators of norm at
most \(C\|\nabla^2 v\|_\infty\) for the physical velocities
of §388.3, their integrated norm is \(O(1/L)\). They do not
change transport on a fixed finite spin space in the limit,
by variation of constants between the unitary evolutions.
A term involving a second derivative of the **wave function**
is outside that statement.

### 389.2 A positive source on the actual Wilson links

**PROVED as a finite construction and a smooth-field check.**
Here is a specific class of histories for testing the missing
matching. Use the descending velocities of §388.1–3.
Write \(a_{\rm lat}\) for spacing. At a site \(z\) choose the
four directed plaquette loops in the \(\mu,\nu\) plane with
that corner, oriented to represent the same oriented area and
based at \(z\). Multiply each holonomy by its face sign.
Average their anti-Hermitian parts \((U-U^*)/2\), and call
the result \(Q_{\mu\nu}\). Use antisymmetric extension.
This is traceless for SU(2) and transforms by conjugation.
In a chart across the glide, reversing an axis reverses
the sign of the appropriate components by reversal of the
loops and relabelling. Flat centre multiplication fixes them.
For Lie algebra matrices put
\(\|Q\|^2=-{\rm Tr}(Q^2)/2\), a real nonnegative quadratic
form. The following multiplier of the original slab is
strictly positive and gauge invariant at every finite mesh:
\[
 \exp\left\{-\frac{\beta}{2}
   \sum_{z,i}\left[
       \left\|Q_{si}(z)-\sum_j V^j(z)Q_{ji}(z)\right\|^2
                           -\|Q_{si}(z)\|^2
               \right]\right\}.                               \tag{1116}
\]
Use sites away from the ends, with a time margin for the
loops. Smooth the shift to zero before the margin. Take
\(V^j\) to be one of the prescribed velocities with either
overall convention for the shift. Products of the specified
finite slabs and their reverses are admissible in (1103).
All these weights are bounded at each finite mesh, with
no claim of a uniform bound on the unnormalized source.

In a smooth gauge chart where the signed plaquettes have
expansion \(I+a_{\rm lat}^2 F_{\mu\nu}+O(a_{\rm lat}^3)\),
\(Q_{\mu\nu}=a_{\rm lat}^2 F_{\mu\nu}+O(a_{\rm lat}^3)\).
For \(U\) near identity in SU(2), its half-trace squared
plus the norm squared of its anti-Hermitian part is one.
The Wilson action divided by \(\beta\) is consequently
\(a_{\rm lat}^4\|F_{\mu\nu}\|^2/2+O(a_{\rm lat}^5)\)
per face. With (1116) the temporal contribution to this
order changes to
\(a_{\rm lat}^4\sum_i\|F_{si}-V^j F_{ji}\|^2/2\)
per site, summing repeated \(j\). This is the curvature
norm using frame legs \(\partial_s-V^j\partial_j,\partial_i\),
with determinant of the frame change one. This verifies
the classical normalization on smooth charts only. One can
reverse the protocol order to match an operator convention.

**FAILED inference.** This check does not control typical
rough links, any normalization of the momentum density,
local terms nonlinear in the shift, or the scalar free
energy of the pulse. In particular, formally discarding a
term quadratic in \(V\) because \(V\to0\) is unsafe.
Even for a single heavy particle a rest cost times
\(w |V|^2\) can be of order \(L^2/w\), which diverges.
A positive field-independent normalization is harmless for
(1104) and the sign, but a position-dependent term of this
size can select different trajectories. No Ward identity
for (1116) on Wilson eigenstates is assumed as a theorem.


## 390. What an interacting particle would have to pay

**Aim.** A spin-independent spectator need not cancel exactly.
The sign test can tolerate strong dependence on the actual
motion. The relevant scale is \(L^2/w\). I give a lower bound
on a relative entropy needed to evade the test, and an explicit
class of interactions for which the cost is too small.

### 390.1 Path assumption and inequality

**PROVED for the stated path description.** Use a single integer
spin \(j\ge1\), the descending protocol (1114) at
\(\varphi=3\pi/(2j+1)\), and the time window of §388.3.
Let
\[
      p_j=\frac{1}{(2j+1)\sin(\varphi/2)}>0,\qquad
      R=L^2/w\longrightarrow\infty .
\]
The following comparison uses a reference probability \(P\)
only for the planar part of a path during the sixteen pulses.
The start can have **any** distribution. Work in the order
that acts on the argument of a test function, so the factors
in the product act on the path from left to right. Over each
of finitely many subintervals apply the exact deterministic
increment of the corresponding transport on positions and
then an independent two-dimensional Gaussian displacement,
reducing each coordinate modulo \(2\pi\). In time units \(w\)
write \(\Delta_i\) for the successive subinterval lengths,
\(\sum_i\Delta_i=16\). Each noise coordinate has variance
\(2D\Delta_i/R\), with \(D=2\pi^2/M>0\), as follows from
planar heat. Use the spin matrix of that deterministic
increment evaluated at the actual incoming position.
Longitudinal factors have no spin, and their positive
half-Jacobians can be included in the scalar weight.

Let \(Q\) be a probability on these paths after allowing all
other degrees of freedom to affect them. If there are extra
variables, use its marginal on these paths. Write \(f\) for
the normalized spin trace of the product of the spin matrices.
Suppose the proposed marked integral divided by a positive
scalar is
\[
                         \mathbb E_Q f+\epsilon_L .
\]
This is an explicit representation hypothesis. The error
can include failures of spin factorization and other sectors.
If this integral is nonnegative and \(|\epsilon_L|\le p_j/4\),
then for a number \(c_*>0\) depending only on the protocol,
spin and \(D\),
\[
        \boxed{\displaystyle
        {\cal D}(Q\Vert P)\ge
          \frac{p_j}{4+2p_j}(c_* R-\log4)-\log2}
                                                               \tag{1117}
\]
for all sufficiently large \(R\). Here \({\cal D}\) is
relative entropy, infinite for a singular part. In particular
a spin-independent reweighting of relative entropy \(o(R)\)
cannot fix the sign. The claim is uniform over the number
and sizes of the time subdivisions. The actual Wilson
measure need not admit this representation.

*Proof.* On the covering plane each position increment has
the form \(x\mapsto x+g_i(x)\) with \(g_i\) periodic and
Lipschitz constant at most \(C\Delta_i\). The incremental
spin angles have this same Lipschitz bound, by the smooth
time-dependent flows on compact parameter intervals.
Equivalently for a transverse interval the angle is the
clock difference times \(v'(\xi)/2\). For a longitudinal
interval, taking the quotient of two maps along the smooth
isotopy gives the asserted bound by the bounded mixed
derivative in time and position. These statements apply
also when a factor is traversed by subdividing its operator
in reverse chronological order on arguments.

For a path and the noiseless trajectory from the same point
write \(E_i\) for the difference on lifts, and \(N_i\) for
the cumulative Gaussian displacement up to step \(i\).
Then
\[
     |E_i|\le \max_k |N_k| + C\sum_{l\le i}\Delta_l |E_{l-1}|,
       \qquad
     \max_i|E_i|\le e^{16C}\max_k|N_k|.
\]
The latter follows by iterating with factors
\(1+C\Delta_l\). Thus the error of the sum of the angles
is at most \(16Ce^{16C}\max_k|N_k|\). The spin generators
are all the same \(J\). By the weight sum the normalized
character is Lipschitz with constant at most \(j\).
For a fixed sufficiently small \(\delta>0\), on
\(\max |N_k|\le\delta\) one therefore has \(f\le-p_j/2\)
from (1114). Alternatively define the good event directly
as \(f\le-p_j/2\), which is observable on the reduced
positions even if the lifts are discarded.

For either sign of a coordinate, the exponential of its
cumulative noise times \(\lambda\) minus half \(\lambda^2\)
times accumulated variance, in the exponent, is a mean-one
martingale by the Gaussian integral. Stopping at the first
crossing of \(\delta/\sqrt2\) or the final step, and optimizing
\(\lambda\) using total variance \(32D/R\), bounds that
crossing probability by \(\exp(-\delta^2 R/(128D))\).
Use the four choices to get \(P(E)\le4e^{-c_*R}\) on
\(E=\{f>-p_j/2\}\), with \(c_*=\delta^2/(128D)\).
On the other hand \(f\le1\) and the nonnegative integral
require
\[
           -p_j/4\le -p_j(1-Q(E))/2 + Q(E).
\]
Thus \(Q(E)\ge p_j/(4+2p_j)\). Jensen on the two parts
of the likelihood ratio gives
\({\cal D}(Q\Vert P)\ge Q(E)\log(1/P(E))-\log2\),
using binary entropy at most \(\log2\). This gives (1117).
The signs and constants remain valid in limits through
subdivisions by the uniform inequalities on the integrals.
No independence under \(Q\) was used. □

### 390.2 Permitted interactions in this test

**PROVED.** A sufficient condition for the opposite entropy
estimate is that after integrating everything else the
unnormalized scalar weight \(G(\text{path})\) satisfies
\(\sup\log G-\inf\log G=o(R)\) in essential bounds. Then
\(dQ/dP=G/\mathbb E_P G\) has log at most the oscillation.
Arbitrarily large path-independent factors are immaterial.
For a fixed \(\tau>0\) unmarked return over \(\tau L^2\)
the planar heat kernel on angular variables has bounded
positive upper and lower constants by its periodized
Gaussian formula (one nearest term suffices for the lower
bound). All the longitudinal Jacobian factors together
have log bounded by \(C\sum\Delta_i\).

For example take \(w=L^{1+\nu}\), \(0<\nu<1/2\).
Arbitrary other fields, including massless oscillators, may
interact during this pulse through a real potential depending
on both paths of absolute size at most \(C/L\) per unit
physical time. Start with their scalar path weight independent
of the planar pulse path, allowing the bounded return ratio
above. Integrating those other fields preserves the upper
and lower multipliers \(e^{\pm16Cw/L}\), by pointwise
comparison before integration. Thus the oscillation is
\(O(1+w/L)=o(L^2/w)\). The sign still fails. The potential
can vary in every subinterval. This example includes
bounded inverse-size forces in the sense of a potential
bound, without any regularity in space. A bound on a
force alone would not give this estimate.

This uses a shorter pulse than the example \(L^{7/4}\)
in §388.3, still with ordinary preparation of order \(L^2\)
if required. It does not bound the full response of a
charged field coupled to a photon. Path weights growing
like \(e^{c L^2/w}\), large random rotations unrelated to
the moving frame, or a new sector of appreciable relative
weight are concrete ways the inference can fail. These
are mathematical escape conditions for this experiment.


## 391. The scalar option and the scope of the obstruction

**PROVED counterexample to an inference from these tests alone.**
The following specifies the family. Keep the entire compulsory
sector particle spectrum of §384 with \(b=0\), finite \(M\),
harmonic flux stiffness \(\kappa>0\), the massless oscillator
spectrum, the two translations, the three geometric half-turns,
projection to their indicated momenta when called for, and the
transport (1111) with **one scalar**. Impose positive gluing
of all nonnegative slabs with these motions, arbitrary durations
and both orders of time. Even allowing arbitrary nonnegative
bounded restrictions at intermediate sections and all products
of the resulting kernels does not contradict that package.
There is a single positive representation for all of it.

Here are details. Use the planar Brownian heat on the angular
torus, a real coordinate \(z\) for (1101), and a real normal
coordinate per real radiation mode. Write the shifted oscillator
transfers in probability coordinates. At frequency \(\omega\)
use the Gaussian transition
\[
           q\ \longmapsto\ e^{-t\omega}q+
                    \sqrt{1-e^{-2t\omega}}\,N(0,1) .           \tag{1118}
\]
The reference measure is standard normal. This is symmetric
by the two-variable normal law. Applying the kernel to
\(e^{u q-u^2/2}\) replaces \(u\) by \(e^{-t\omega}u\),
so the Hermite degrees have precisely the shifted oscillator
eigenvalues. The polynomials are complete by the Gaussian
Laplace argument in §384.1. For height rescale \(z\) so
the square of the ground function is that normal. The
frequency is \(\sqrt{2\kappa/M}\,L^{-3/2}\). The positive
ground transform and the change of units preserve the
height reflection. Planar heat is ordinary addition of a
periodized Gaussian. The common rest energy multiplies the
time kernel by a positive scalar.

For a definite photon list on the glide take on its oriented
cover the real nonconstant divergence-free vector modes,
restricting to fields invariant under pullback by the glide.
On each momentum shell the number of real coordinates is
at most the two-polarization count in §384.2, by pairing
opposite Fourier labels into sines and cosines. All the
indicated translations and half-turns commute with the
glide or normalize it, preserve the shell and act there
by real orthogonal transformations. They thus preserve the
Gaussian law and (1118), and act by pullback, preserving
positivity. There is, for example, an \(x\)-polarized
cosine varying along \(y\) with energy \(2\pi/L\), invariant
under the glide. This is an explicit massless radiation list.
For a finite shell cutoff one can integrate every history
directly. With all shells, the square-integrable kernel at
positive time exists by expanding the independent factors
in Hermite bases. Indeed their squared norms multiply to
\(\prod_\omega(1-e^{-2t\omega})^{-1}<\infty\)
by the shell bound at fixed \(L,t>0\). The partial products
are Cauchy in \(L^2\), since adding coordinates leaves the
conditional mean on old coordinates unchanged and their
squared norms converge. The limit is nonnegative. The
finite-coordinate polynomial basis is complete by density
of cylinder functions, or by conditional expectation onto
an increasing sequence of coordinate sets. One may average
the translations continuously or over mesh subgroups.
For the latter the zero sector can have alias momenta.
Taking the subgroup orders to infinity at fixed \(L\)
removes them by summability of the heat trace.

In these same coordinates, \(D_v\) with \(J=0\) is pure
composition, \(L_\phi\) has positive Jacobian factor,
and \(1+a\cos\xi\) is positive. They preserve the cone.
So do (1118), planar heat, translation averages and positive
restrictions. All admissible cyclic integrals with positive
heat smoothing have the required signs. Kernel comparisons
in §§381–383 hold whenever their own hypotheses are imposed.
The loop (1114) acts as the identity. In (1108) one gets
\(M=1\), \(c\to1,\ F\to0\). This demonstrates the escape
for the complete stated class of single-direction tests,
including the continuous frame shifts. It is more than a
fit of the six unmarked and marked numbers.

**Limits of this comparison.** It is a model of the charged
sector. It is not a construction of one four-dimensional
law in which rotating time into a spatial direction also
gives the prescribed centre response. No ultraviolet Wilson
conditionals, coset of a pure SU(2) transfer, S3 for
unbounded oscillator pins, or continuum limit of a compact
lattice gauge model are claimed. The radiation list in the
comparison has levels going to zero. The absolute bottom
of a forced sector can still have a positive rest cost
relative to a different, unforced sector. No inference
about the untwisted local spectral gap is made from that
list alone.

### 391.1 Controls and the change of question

**ARGUED except for the elementary implications.**

| Control | Exact point at which a proposed general exclusion stops |
|---|---|
| Weak compact U(1) in four dimensions | The same face background and parity calculation work, and a positive charge transfer passes the signs. With a scalar monopole \(J=0\) there is no violation. No nonzero spin response, or light odd-sector multiplet of fixed physical mass on refinement, has been inferred for that theory. |
| Softly broken supersymmetric SU(2) | The pure positive link kernel with all these real source and glide joins has not been supplied for the matter and fermions. One would have to include their reflection and spin lifts. Even if that obstacle were absent, a scalar or a different centre coupling escapes. No sign of a fermion integral is assumed. |
| Three-dimensional noncompact or monopole-free abelian Higgs | With only two spatial coordinates there is no three-cube parity (1080) forcing a particle on every spatial section. Absent monopoles also obstruct the proposed charged path premise. |
| Three-dimensional compact U(1) | Pointlike Euclidean defects do not give this mandatory particle propagating in a fourth direction. No estimate of their physical mass scale follows from the test. |
| Hidden Maxwell sector, or charge-conjugation gauging | Coupling to the specified signs by (1080) need not hold. A vacuum instead of a charged particle can dominate (1103). |
| [2668, §2.12(iv)](drafts/push/2668.md#L753) and the examples in the parallel summary | The sign and six-integral inequalities use a common positive gluing on the stated geometry, including a changed time direction for the interpretation of the background. Where this is available the inequalities apply to deformations as well. They do not separate all those examples from Wilson theory. No spinful charge response is deduced for the examples. The pulse prescription (1116) uses the actual Wilson normalization only for its classical check. |

The Clay question remains the one in §1. In particular neither
an upper bound on the cost of a compulsory charge nor rejection
of a special multiplet would imply a mass gap for neutral states.
The new exclusion targets a photon with heavy charges for which
a positive winding sign by itself gives no contradiction.


## 392. Scalar charges with arbitrary spectator interactions

**Next attack.** Use the compulsory sector also for a spinless
particle. A freely moving massive object has many allowed
momenta at time \(L\), even if its rest energy makes the
whole sector rare. Its position need not be reconstructed.
There is a positive ratio for this, and a one-sided estimate
which survives strong interactions with the other modes.

### 392.1 The zero-momentum fraction

**PROVED.** Work on the same section with \(2X=Y=H=L\)
in physical units. At physical time \(t\), an even number
\(n\) of steps, put
\[
       \pi_L(t)=\frac{{\rm Tr}(\Pi T_B^n)}
                         {{\rm Tr}(P T_B^n)} .                 \tag{1119}
\]
This uses precisely the flat projection \(P\) and the two
translations of §379, with no source. Both sums consist of
positive weights, and \(0<\pi_L\le1\) by projection. In fact
every **individual** planar momentum has heat weight at most
the numerator. Fourier inversion expresses that weight as
the average of the same nonnegative translated traces with
unit phases. Apply the triangle inequality. The estimate
does not give an upper bound on the number of momenta with
appreciable weight.

Here is a sufficient condition for \(\pi_L(L)=O(1/L)\).
Use any Hamiltonian with the translation representation on
the flat-invariant space, finite thermal trace and bottom
bounded below. On a finite Wilson lattice take the negative
logarithm of the normalized even transfer divided by its
duration, with infinite energy on its kernel. Additive
constants are immaterial. Use an orthonormal set \(u_i\)
of zero-momentum energy eigenvectors of energies \(E_i\)
carrying fraction at least \(f>0\) of the numerator. For
each \(m\in\mathbb Z^2\) with
\(|m|_\infty\le\lfloor\sqrt L\rfloor\), suppose there are
orthonormal vectors \(u_{i,m}\) in character \(m\), with
\(u_{i,0}=u_i\). At finite mesh take the two translation
orders greater than \(2\lfloor\sqrt L\rfloor+1\). Suppose
the following *thermal average* condition, with \(C\)
independent of \(L\) and the fine cutoff. Write \(p_i\)
for \(e^{-t E_i}\) normalized on the chosen set. With
\(q_m=2\pi m/L\), require
\[
   \sum_i p_i\left[
   \frac{\langle H\rangle_{u_{i,m}}+\langle H\rangle_{u_{i,-m}}}{2}
                    -E_i\right]\le C|q_m|^2 .                  \tag{1120}
\]
Expectations are quadratic form values. All the averages
used are assumed finite, or one can first take a finite
set satisfying the weight and cost conditions.

Denote the full heat weight of momentum \(m\) by \(Z_m\).
By the spectral theorem and Jensen, the heat in any
normalized trial vector is at least the exponential of
minus \(t\) times its mean energy. Sum on the orthonormal
families, factor out \(e^{-tE_i}\) and apply Jensen to
the two signs and the probabilities \(p_i\) together.
This gives
\[
             (Z_m+Z_{-m})/2\ge f Z_0 e^{-t C |q_m|^2}.
\]
Here \(Z_0\) means zero momentum *in this twisted sector*.
Summing over the symmetric square gives, for \(L\ge1\)
and \(t\le 2L\), \(C\ge0\),
\[
      \boxed{\displaystyle
     \pi_L(t)\le
       \frac{e^{16\pi^2 C}}{f(2\lfloor\sqrt L\rfloor+1)^2}.}    \tag{1121}
\]
Only this finite range of momenta enters. The rounded physical
time \(t\) can in particular tend to \(L\). This reasoning
does not use the heat rank, spin or gap assumptions of §382.

### 392.2 Where the trial states come from

**PROVED for a class of interacting models.** Let the forced
particle have a position on the planar cover of periods
\(L,L\) and allow any number of spectator variables. Assume
the total translations act simultaneously on the position
and spectators, and the unitary \(U_m\) of multiplication
by \(e^{i q_m\cdot x}\) preserves form domains and the flat
projection. Use either sign convention for the momentum
characters. Suppose the form is the sum of
\[
       \frac1{2M}\sum_{\ell=1}^2
        \|(-i\partial_{x_\ell}-{\cal A}_\ell)\psi\|^2
                          \quad\text{and}\quad h_{\rm rest}(\psi)
\]
with \(M\ge M_*>0\), where the potentials commute with
\(U_m\) and \(h_{\rm rest}(U_m\psi)=h_{\rm rest}(\psi)\).
They need not commute with each other or be small. The
operators may act on the spectators. Require translation
invariance of the total form. Then \(u_{i,m}=U_m u_i\)
satisfies (1120) **on every vector** with
\(C=1/(2M_*)\). Indeed the covariant derivative after
conjugation acquires \(q_{m,\ell}\), and the two signs
cancel its cross term. This proof covers a spinless particle
in an arbitrary translation-invariant potential interaction
with radiation for which these domain and trace conditions
hold. It leaves out models in which no such particle
coordinate survives or moving it changes other terms of
the form by more than the bound. In particular it gives
no trial function on the true Wilson links for free.

There is a lattice version with the same constant. Replace
the derivative norm in direction \(\ell\) by
\(\|(S_\ell-I)\psi\|/a\), with \(S_\ell\) a unitary
covariant hop of spacing \(a\), conjugated by \(U_m\)
to \(e^{ia q_{m,\ell}}S_\ell\) up to sign convention.
The average change of the squared norm divided by \(a^2\)
is \(2(1-\cos(a q_{m,\ell})){\rm Re}\langle\psi,S_\ell\psi
\rangle/a^2\le q_{m,\ell}^2\) on unit vectors. Thus the
mass bound is uniform under refinement. This calculation
concerns a hopping term in a Hamiltonian. A plaquette
coupling in a Euclidean action is not such a term in its
transfer logarithm.

**Independent check for the free list.** At \(t=L\), even
without factoring the zero projection through the radiation
modes, the largest momentum weight of the free planar
particle is \(1/\sum_{m\in\mathbb Z^2} e^{-2\pi^2|m|^2/(ML)}\)
as a fraction of its trace. The square in (1121) already
makes this \(O(1/L)\). Convolution with the probability
law of the momentum of independent spectators cannot
increase the largest atom. This checks the power by a
different calculation. The form proof is needed for
interactions.

### 392.3 A source-free target

**GUESS, open for Wilson.** At a fixed aspect after cutoff
removal, try to prove
\[
          \limsup_{L\to\infty} L\,
                  \liminf_{\rm fine}\pi_L(L)=+\infty .         \tag{1122}
\]
Even a slowly growing factor over \(1/L\) would contradict
every proposal obeying (1120) with fixed \(f,C\), including
the scalar example. One can equally well test a continuum
subsequence on which both predictions are required. The
denominator is the cost of the *same* compulsory sector.
This target has no demand on its absolute rarity, no
pulse renormalization and no numerical stiffness threshold.
It uses full translations of the actual section including
the correcting signs. It is stronger in its requirements
on the model than a local photon pole would be.

**FAILED route to (1122).** Positivity of each individual
translated trace makes zero momentum the largest weight.
A normalized planar Gaussian gas in §391 has this property
and fails (1122), including after adding the height and
photon factors. Thus that ordering, and even the positive
transport package of §391, do not settle this estimate.
A calculation would have to use something else. A direct
place to try it is the Wilson sum over temporal links when
the final configurations are displaced by
\((a_x,a_y)\). It would suffice to keep a mean translated
ratio well above \(1/L\). For example a lower bound by a
fixed constant on displacements in a disk of radius
\(\sqrt L\,b(L)\) with \(b(L)\to\infty,\ b(L)=o(\sqrt L)\)
would do, just by the fraction of the planar translations
in the disk. The lower bound can be averaged over that
disk. The central sign on restoring the magnetic background
must be kept inside the integral. A bound paying a fixed
price for every spatial patch does not give even this
shrinking fraction of the translated trace. No such lower
bound is proved here.


## No-Go Discipline Gate for §§379–392

**N1. Quantifiers and alternatives.** The exclusions are of
specified joint response data, at all fine cutoffs or in
ordered limits as stated in each result. The counterexample
in §391 concerns implications from the named single-direction
transfer properties alone. No impossibility result about
arbitrary pure gauge methods is claimed.

| Route | Test and resolution | Status and reason |
|---|---|---|
| Mandatory magnetic sector, flat-even translations, half-turns | For each finite glide test the signs on the full projected heat | ATTEMPTED. (1083) excludes a dominant odd spin even with sign conventions. A scalar and the even-spin character counts in §380 pass that test. |
| Bounded real probe of an interval | Resolve two low bands to first order at small momentum | ATTEMPTED. (1090)–(1098) exclude the specified skew product when the two bands meet the hypotheses. There is no assumed Wilson realization of the probes. |
| Entire positive slabs of arbitrary finite rank or infinite Hilbert–Schmidt rank | Retain just (1103) for every such pair | ATTEMPTED. The nonnegative-column argument forces (1104), violated by (1110) and (1115). This is one universal inequality over the pair, not a classification of feasible data. |
| Continuous shift transport with a spectator weight on the moving path | Vary all probabilities with entropy \(o(L^2/w)\) in the single-spin test | ATTEMPTED. The error budget and binary relative entropy in §390 exclude the whole specified range. Changes outside those hypotheses are open. |
| Infer scalar exclusion using only positive composition, the spectrum and motions of §391 | All products in that family of scalar transfers | ATTEMPTED. The common positive realization in §391 is a counterexample. A second compatible time direction and the actual Wilson density are outside the family. |
| Use the corrected translations at \(t=L\) to go beyond that family | Compare the sector heat weights with (1121) | ATTEMPTED, OPEN for Wilson. There is an upper bound under (1120). The largest-weight observation is compatible with the scalar list by §392.3. |

**N2. Conditional implications.** Denote by A the compulsory
interpretation (1080), by B the spin response data in (1110)
or (1115), by C the scalar trial condition (1120), and by
D the proposed Wilson estimate (1122). These are alternatives
and targets on different objects. No count of independent
missing axioms is intended.

| Pair | Forward | Reverse |
|---|---|---|
| A, B | No spin is fixed by a parity. The scalar model passes the twist interpretation and has trivial spin. | The numerical test of a kernel pair contains no field reconstruction. No such implication is used. |
| A, C | No trial-state upper bound follows just from summing \(dF\). The dynamical implication in Wilson theory is unresolved. | A kinetic term can hold for a free coordinate without a flux interpretation. |
| A, D | The scalar kinetic example fails D. | D is a heat statement. Reconstruction is unresolved. |
| B, C | B does not ask for the momentum cost in C. Their general relation is unresolved. | The scalar kinetic model obeys C with no nontrivial pulse rotation. |
| B, D | B is already inconsistent with positive Wilson slabs. There is no physical implication from an excluded premise being claimed. | D alone supplies no nonzero rotation generator. |
| C, D | They cannot hold on the same sequence with the stated uniform constants by (1121). | The contrapositive exclusion by D uses precisely (1121). |

In particular the real-source matching and the sign violation
are consecutive steps of one argument. The single-spin sign,
finite error inequality and path estimate need not be imposed
together. The perturbation of §389 is an attempt to supply a
physical interpretation of the probes. It is unnecessary for
the mathematical inequality.

**N3. Explicit inputs.** A focused word scan found uses of
“background” for the specified face signs (§§380, 386, 391,
392) and of assumptions for the score, band complement,
heat list, source matching, path description and kinetic form
(§§381–384, 389–392). In (1094) and the smaller-dimension case
one needs the additional separation stated in §382. In (1117)
the positive scalar normalization, path representation and
spin error are inputs. The thermal averages and domain
requirements of (1120) are inputs. Other occurrences deny an
unneeded hypothesis or describe controls. No extra factual
use of the terminology was found. The physical applicability
of these hypotheses remains open.

**N4. Residuals and evidence.** None of the older results
below is used as a negative witness in place of a new proof.

| Source | What that source concerns | Exact match to present exclusion? |
|---|---|---|
| [2678, L159](drafts/push/2678.md#L159) | A long defect in weak lattice U(1) under the twist | No. The spatial parity is rederived in §379, with no claim about spin from that source. |
| [2684, L2159](drafts/push/2684.md#L2159) | Fermion determinant winding sign | No. The integer-spin test uses the charged sector and its own signs. |
| §83.2 | A four-state positive frame with a trace hypothesis | No. A vanishing spacing and the first momentum response require §§381–382. |
| [2668, L753](drafts/push/2668.md#L753) | What remains of deformations with local Wilson data | No. The counterexample for the specified scalar response package is constructed in §391 itself. |
| §§386–388 | All six finite traces and the indicated proposed limiting ratios | Yes. (1104) and (1109) or (1115) are incompatible. |
| §391 | Existence of one common positive model for the scalar gluing tests | Yes, precisely for the transfer properties listed there. |

**N5. Resolution.** At the element level the face signs,
local source and directed position changes are explicit.
At the site level one uses the magnetic parity, sign
corrections and the common positive measure. At the mode
level the proofs cover the indicated full bands, counts
and characters. At block level they apply to arbitrary
positive slabs and normalized joining integrals. At lattice
level they concern the stated finite geometries, including
all cutoffs, with limits taken in the order stated. None
of these is a numerical execution or a claim of a verified
renormalization trajectory.

**N6. Partial closure.** The calculations of phases,
descent, conjugate momenta, mean removal and normalization
retire convention ambiguities. They cannot supply a quantum
response to (1116). The finite-inequality route removes
the derivative and low band imports completely when stated
as a test on six integrals. The scalar form proof removes
a factorization assumption on a bath. It does not remove
the need to bound (1119) in Wilson theory. No proposed
new axiom or primitive is being invoked.

**N7. Strongest objection.** A massive spinless magnetic
object with its full photon cloud could realize the very
dynamics that evades all the shifts. The positive coordinate
system in §391 and charge motions in [2684, §41](drafts/push/2684.md#L2294)
make an exclusion by sign alone implausible. Conversely
the scalar transfer omits the matching of spatial and
temporal plaquette laws on the four-dimensional box. A
Wilson calculation could exploit just that omission by
using the same integration with the time variable changed
as in §379.1 and proving (1122). This is the concrete
unclosed route. It lies outside the scalar counterexample's
domain. Even the nonzero-spin test would not apply to
a sector lacking the tested angular response, except
for the separate half-turn condition of §380.

**N8. Prior echoes.** Searches of the attempt log and notes
for glides, twists, magnetic masses, spin transport, charge
and momentum, and positive frames led back to the torsion,
statistics and positivity arguments distinguished in N4.
The earlier use of the glide to force a winding is retained,
and transferring along that winding removes the small
relative production amplitude. The weak point that survives
is the scalar or unobserved charge response. No previous
decision in the log or in a summary is counted as a proof.
No priority claim is made.

## Current handoff

**Checkpoint.** Continued through §392. The local source
hashes below are SHA-256 prefixes. They locate the inputs,
without ratifying earlier results.

| Input | Prefix |
|---|---|
| attack.md before §379 | e38de783d08e52f9 |
| drafts/push/README.md | ef63b1612cdb6cf1 |
| record/FINISH.md | 44531bfad38494a6 |
| drafts/no-gap-account.md | a86e34ceffef2765 |
| drafts/push/2668.md | 1fdce247e1b6ac41 |
| drafts/push/2678.md | 8fd24f2ce66c3961 |
| drafts/push/2684.md | 9baf782acf6095e0 |
| work/ForcedSector.lean | 0a1a7132afb9c8b6 |

**Checks and limits.** [ForcedSector.lean](work/ForcedSector.lean)
contains 19 proposed finite algebra lemmas. **UNRUN.** Lean
is unavailable here. No kernel check of even these lemmas
is claimed. The proof of (1104) is written mathematics, as
are the spectral, transport and entropy arguments. There
was no numerical simulation or independent review. The
negative-claim checklist above uses the installed no-go
instructions and proof-search reference. Their separate
freshness guide was absent. No PR, audit runner or committed
certificate was produced in this local-only job. No formal
checklist pass is claimed.

**Next decision.** For the scalar route use (1119) at
equal physical aspect, with the corrected spatial
translations left in the final Wilson temporal integral.
The first open estimate is (1122). For spin, deriving a
renormalized response of the pure links to (1116) is
still open. The six-integral result does not need that
derivation to exclude the specified response numbers.
The sublinear twist cost (1079), other centre assignments,
neutral low-energy spectrum and the mass gap remain open.

