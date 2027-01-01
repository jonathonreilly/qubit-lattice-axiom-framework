# Variance comparisons on Wilson time layers

**The mass gap remains open.** The calculation concerns the periodic
SU(2) Wilson model and the fixed scalar sector of the
[supplied construction](../gapchain/RECEIPT-final.md).
It gives a way to prove a gap from a lower bound on a single shell of
time layers. The bound proved here holds uniformly in the side of the
box for tests with a fixed set of spatial link labels. The step to all
spatial supports at a suitable rate in the mesh remains open.

## What to prove next

Write $a_j$ for `mesh L K j`, $\beta_j$ for `betaAt L M (K j) g₀` and
$V_{j,v}$ for `volumeSide L (K j) v`. Use the same witnesses
$K,v_*,\nu,S,X_2,X_4$ throughout. The variable $v$ indexing the
periodic boxes below is free to grow at each fixed $j$.

[ChannelResult](ChannelResult.lean) proves `su2_channel_result` with
the quantifiers of `FixedObservableLimit`. For all sufficiently large
odd $L$ it supplies a reference parameter $M$ and a positive threshold.
For every reference coupling strictly between zero and that threshold,
it supplies the witnesses above with richness. For the resulting scalar
theory **each** row below suffices for a gap $m>0$. The physical
mass $m$ must be fixed before the cutoff and volume quantifiers.

| Finite-cube hypothesis | Parameter to use at $j$ | Transfer |
| --- | --- | --- |
| `ChannelPoincare`, defined in section 2 | $\delta=e^{2ma_j}-1$ | [channel_motion_gap](ChannelRate.lean) |
| `Radial`, defined in section 3 | $r=e^{ma_j}$ | [channel_gap](ChannelLimit.lean) |
| `ChannelFloor`, a simpler sufficient comparison | $x=ma_j$ | [channel_floor_gap](ChannelScale.lean) |

In each row require the estimate at $\beta_j$ **for infinitely many**
$j$ and, for each such $j$, **for all sufficiently large** $v$ at
$V_{j,v}$. The threshold in $v$ may depend on $j$. The proofs give

$$
 \|T(t)\psi\|\le e^{-mt}\|\psi\|\qquad(t\ge0,\ \psi\perp\Omega)
$$

on the reconstruction of the centred positive-time separated scalar
tensors, and uniqueness of the time-invariant vacuum up to scalar
multiples. [ChannelConclusion](ChannelConclusion.lean) packages the
last two implications. None of the rows has been proved with the
displayed physical quantifiers. The proofs make no assertion that
the three hypotheses are equivalent.

## 1. Conditioning with the actual action

Let $\mu$ be the periodic Wilson law on the four-dimensional cube of
side $V\ge2$. Use $\beta>0$ and product Haar probability $\lambda$.
The action convention is the sum of $1-\operatorname{tr}(U_p)/2$ over
geometric plaquettes. All test functions below are continuous and
real unless explicitly complex. Write $\langle f,g\rangle=E_\mu[fg]$,
$\|f\|_2^2=\langle f,f\rangle$. Each time layer $i$ carries a spatial
slice and the temporal gauges for the step from $i-1$ to $i$.

Fix a temporal origin $b$. Let $d$ be cyclic distance from $b$ and let
a shell of radius $k$ consist of all layers with $d=k$. The centre
is a singleton, as is the antipode on an even circle. Other nonempty
shells have two layers. Empty shells beyond the last radius cause
no problem. [ChannelRadius](ChannelRadius.lean)
proves the one-step bound on $d$ including the periodic seam.

For an interior $D$ let $F(z,y)$ replace the layers of $z$ in $D$
by those of $y$. For $W$ the unnormalised Wilson density put

$$
 p_z(y)=\frac{W(F(z,y))}{\int W(F(z,v))\,d\lambda(v)},\qquad
 A_D f(z)=\int p_z(y) f(F(z,y))\,d\lambda(y).
$$

Positivity and compactness give a continuous mean with positive
denominator. Exchanging any chosen layers of two Haar fields preserves
their joint law. Inserting the fill under the integral gives
$\langle A_D f,g\rangle=\langle f,g\rangle$ for $g$ reading only
the complement. In particular $EA_Df=Ef$. See
[ChannelSwap](ChannelSwap.lean), [ChannelMean](ChannelMean.lean) and
[ChannelProject](ChannelProject.lean).

Take $D=\{d<k\}$. If $f$ reads $d\le k$, then $A_D f$ reads only
$d=k$. Indeed, when $z,u$ agree on the shell, each factor in

$$
 W(F(z,y)) W(F(u,w)) = W(F(z,w)) W(F(u,y))
$$

either stays fixed or exchanges places with the other copy's factor.
A temporal plaquette touches only adjacent times. A plaquette that
reaches the interior from outside has its exterior data on the shell.
The identity for the two denominators and numerators gives the stated
support. [ChannelShell](ChannelShell.lean) proves this for any nonnegative
integer height changing by at most one along a time step. This argument uses
the joint gauge and slice variables before smearing.

## 2. A Poincaré inequality on the outer shell

For $D=\{d<k+1\}$, start from an exterior $z$ and consider a finite
family of other exteriors $u_i$ with real weights $w_i$. Write

$$
 s_i(y)=w_i\,\frac{p_{u_i}(y)-p_z(y)}{\sqrt{p_z(y)}}.
$$

Allow a family precisely when its Gram matrix in $L^2(\lambda)$
is bounded above by the identity. Equivalently, every real vector $t$
satisfies $\|\sum_i t_i s_i\|_2^2\le\sum_i t_i^2$ with the Haar norm
here. A sufficient test is that every absolute row sum of the matrix
is at most one, proved in [ChannelRows](ChannelRows.lean).

Let $g$ be a centred function of shell $k+1$. A continuous majorant
$H$ must satisfy, for every $z$ and every allowed family at $z$,

$$
 H(z)\ \ge\ \sum_i w_i^2\big(g(u_i)-g(z)\big)^2. \tag{1}
$$

This formulation avoids any measurable selection of maximizing moves.
The empty family forces $H\ge0$. [ChannelMotion](ChannelMotion.lean)
defines `ChannelPoincare β V δ` as

$$
 \delta\, E_\mu g^2 \le E_\mu H \tag{2}
$$

for **every** $b,k,g,H$ as above. Both laws in this test are fixed
by the Wilson action. The expectation of $H$ is in the full periodic
law. The Gram matrix uses conditional densities with a common Haar
reference.

Here is why (2) works. For $f$ centred on shell $k$ set $g=A_D f$.
The support result puts $g$ on the required outer shell.
The scalar product of $s_i$ with $\sqrt{p_z}(f-g(z))$ in Haar space
is exactly $w_i(g(u_i)-g(z))$. By the Gram bound, (1) holds with
$H=A_D(f^2)-g^2$. Its mean is $\|f\|_2^2-\|g\|_2^2$. Consequently

$$
 (1+\delta)\|g\|_2^2\le\|f\|_2^2.
$$

[ChannelPDF](ChannelPDF.lean), [ChannelScore](ChannelScore.lean) and
[ChannelFrame](ChannelFrame.lean) prove the density, residual and
Bessel identities used here. At the requested $\delta$ this gives
one-step contraction $q=e^{-ma_j}$, without a factor counting the
moves. Bounding the Gram matrix of many useful moves is itself an
estimate. Checking the individual diagonal entries alone does not
bound its largest eigenvalue by the same constant.

## 3. From alternating sums to a physical rate

For any starting radius $a$ take one centred function per shell at
radii $a,\ldots,a+n$. Include arbitrary real coefficients in the
summands $f_i$. [ChannelTrain](ChannelTrain.lean) forms

$$
 P=\sum_{i=0}^n f_i,\qquad Q=\sum_{i=0}^n(-1)^{n-i} f_i.
$$

`ChannelFloor β V x` means $x^2\|P\|_2^2\le\|Q\|_2^2$ for every
such choice, including all origins. [Radial](ChannelDecay.lean)
uses the precise comparison

$$
 (r-1)^2\|P\|_2^2\le (r+1)^2\|Q\|_2^2,\qquad r>1. \tag{3}
$$

`ChannelFloor` with $x\ge0$ implies the comparison at $r=e^x$ by
$e^x-1\le x(e^x+1)$. This sufficient step loses a constant.

### Keeping the exact rate

Suppose the norm of the prediction on the next shell is at most
$q\in(0,1)$ times the norm of each centred shell test. For the
current partial sums $P,Q$ keep current shell predictions $G,J$
giving all pairings against the current and later layers. The sum
of the second moments of the summands is $Y$. The invariants are

$$
\begin{aligned}
 (1-q)(\|P\|_2^2+q\|G\|_2^2)&\le(1+q)Y,\\
 (1+q)(\|Q\|_2^2-q\|J\|_2^2)&\ge(1-q)Y.
\end{aligned}
$$

The initial $P,Q,G,J$ all equal the first summand. To append $f$,
project $G,J$ to the next shell, obtaining $U,T$. Replace $P,Q$ by
$P+f,f-Q$ and $G,J$ by $U+f,f-T$. For the first inequality the
increase in slack multiplied by $q$ is

$$
 (1-q)(q^2\|G\|_2^2-\|U\|_2^2)
       +(1+q)\|qf-(1-q)U\|_2^2.
$$

For the second it is

$$
 (1+q)(q^2\|J\|_2^2-\|T\|_2^2)
       +(1-q)\|qf-(1+q)T\|_2^2.
$$

Both are nonnegative. Eliminating $Y$ gives (3) with $r=1/q$.
See [ChannelQuadratic](ChannelQuadratic.lean),
[ChannelRelay](ChannelRelay.lean), [ChannelBounds](ChannelBounds.lean)
and [ChannelRate](ChannelRate.lean).

### Using (3) on its own

Take centred $f$ inside $d\le a$. Put $h_i=A_{\{d<a+i\}}f$.
By section 1 each $h_i$ is a centred shell test and
$\langle h_i,h_j\rangle=\|h_j\|_2^2$ for $i\le j$.
For $n\ge0$ take successive weights

$$
 w_0=1,\quad w_1=r,\quad w_{i+2}=(r^2-1)r^i\ (0\le i<n),
 \qquad w_{n+2}=(r-1)r^n.
$$

Use $f_i=w_i h_i$ in the sums.
The balance $(r+1)^2\|Q\|_2^2-(r-1)^2\|P\|_2^2$ through $n+1$
is $4r(\|h_0\|_2^2-\|h_1\|_2^2)$. The last term subtracts
$4(r-1)^2r^{2n+2}\|h_{n+2}\|_2^2$. Therefore

$$
 (r-1)^2r^{2n+2}\|h_{n+2}\|_2^2\le r\|h_0\|_2^2\le r\|f\|_2^2.
$$

Lean proves this by induction on the weighted sums. A separate hand
check uses orthogonal differences. Expand each $h_i$ as the sum of
$h_j-h_{j+1}$ for $i\le j<n+2$ and $h_{n+2}$. Nested pairings make
these terms pairwise orthogonal. The coefficient magnitudes for the
ordinary and alternating sums on the first difference are both one.
At $1\le j\le n+1$ they are $(r+1)r^{j-1}$ and $(r-1)r^{j-1}$,
by adding the displayed weights. Their balance vanishes. On the
last term they are $2r^{n+1}$ and zero. These give the same balance.

For bounded tests $F$ on $d\le a$ and $G$ on $d\ge a+n+2$,
centre $F$ and pair its last prediction with $G$.
[ChannelBound](ChannelBound.lean) and [ChannelDecay](ChannelDecay.lean)
obtain, at $r=e^t$, $t>0$,

$$
 |\operatorname{Cov}_\mu(F,G)|
 \le \frac{\|F\|_\infty\|G\|_\infty}{e^t-1}e^{-tn}.
$$

### The two limits

[ChannelWord](ChannelWord.lean) includes the predecessor layer of
each word mark. With widths $u,w$, the second word starting $u+n+3$
steps later lies in the required exterior if $2(u+n+w+3)\le V$.
[ChannelWindow](ChannelWindow.lean) handles the offset and short
distances. [ChannelPair](ChannelPair.lean) uses the
[Stage 3b](../gapchain/GapChain/Stage3b.lean) representation of a
pair of smeared monomials. For each fixed separation in lattice
units the volume can be made large enough. The prefactor for the
pair is independent of the separation and the volume.

[ChannelLimit](ChannelLimit.lean) expands a positive-time vector
in its finite support, takes the common volume subsequence given
by `volumeU_tendsto` and uses `volumeU_connected_sum`. The decay
bound now holds for all lattice separations at the fixed cutoff.
The prefactor can depend on the vector and the cutoff.
[Stage 2](../gapchain/GapChain/Stage2.lean) supplies
`massGap_of_expClusters` using the odd separations and physical
rate $m$. This step uses the same $S$ on the whole extraction.
There is no assertion of a cutoff-independent prefactor.

## 4. How far the actual Wilson weights go

For a fixed pair $z,u$, a sufficient comparison with constant $c>0$
is, for every pair of fills $y,w$,

$$
 c W(F(z,w)) W(F(u,y))\le W(F(z,y)) W(F(u,w)). \tag{4}
$$

When this holds for every $z,u$, integration gives $c\,E h\le A_Dh$
for every nonnegative test $h$ reading the interior.
For $c<1$, put $h=(f-s)^2$ for a centred interior test $f$ and
choose $s=A_D f(z)/(1-c)$ at each $z$. Expanding and integrating
gives $\|A_D f\|_2^2\le (1-c)^2\|f\|_2^2$.
See [ChannelMinor](ChannelMinor.lean),
[ChannelMoment](ChannelMoment.lean) and
[ChannelPredict](ChannelPredict.lean).

A radial interior cuts at most two temporal bonds between full layers.
There are $3V^3$ temporal plaquettes per such bond. In (4) all
spatial factors cancel. Away from those bonds the temporal factors
cancel too. The action on a temporal plaquette lies in $[0,2]$.
Two copies at two crossings therefore give $c=e^{-24\beta V^3}$.
[ChannelCuts](ChannelCuts.lean), [ChannelFaces](ChannelFaces.lean),
[ChannelContact](ChannelContact.lean) and
[ChannelArea](ChannelArea.lean) yield the finite-box bound

$$
 \|Q\|_2^2\ge \left(\frac{c}{2-c}\right)^2\|P\|_2^2.
$$

**The best constant in (4) uniform over the radial cuts is exactly
$e^{-24\beta V^3}$.** Put every temporal gauge equal to $1$, all
spatial links equal to $1$ in one copy and all equal to $-1$ in the
other. Choose $D$ to be just the central layer. Interchanging these
interiors changes the action from zero to two on every crossing
temporal plaquette in each copy. There are two crossings even at
$V=2$. This attains the ratio. See [ChannelSigns](ChannelSigns.lean),
[ChannelTight](ChannelTight.lean) and
[channel_ratio_iff](ChannelEnd.lean). The optimum for (3) is
undetermined by this example. It tests a pointwise density comparison,
whereas (3) compares integrated quadratic forms.

### A bound for selected spatial labels

At a crossing from time $i-1$ to $i$, retain the exterior data that
the crossing plaquettes actually see. If $i\in D$, this is the raw
spatial field at $i-1$. Otherwise it is the spatial field at $i$
transformed by the temporal gauges at $i$. These are the two choices
in [channelBorder](ChannelEdge.lean).

Suppose these data for $z,u$ agree outside a set $s$ of spatial
edge labels at each crossing. With the same fill, all but at most
$|s|$ temporal plaquettes agree at each crossing. The proof of (4)
now gives $c=e^{-8\beta |s|}$ for this pair.
[ChannelScoreSize](ChannelScoreSize.lean) proves

$$
 c\,p_u\le p_z,\qquad
 c\int (p_u-p_z)^2/p_z\,d\lambda\le 1-c.
$$

Indeed, integrate (4) first in $w$. For the second inequality
multiply $c\,p_u\le p_z$ by $p_u/p_z$, integrate and expand the
square. A single move to $u$ with weight $\sqrt c$ is thus allowed.
By (1),

$$
 e^{-8\beta |s|}(g(u)-g(z))^2\le H(z).
$$

If $s$ is empty the score has norm zero. Arbitrarily large weights
are then allowed, forcing $g(u)=g(z)$. Thus the two exterior edge
fields determine any test that admits a continuous majorant. See
[ChannelColumn](ChannelColumn.lean) and [ChannelBorder](ChannelBorder.lean).

Suppose now that $g$ reads only spatial links with labels in $s$ and
temporal links at vertices whose **every** incident spatial edge belongs
to $s$. The set of time layers read is unrestricted in this support
condition. For arbitrary $z,u$, copy just those coordinates from $u$
into $z$. The new field has the same value of $g$ as $u$. Both ends
of every spatial edge outside $s$ keep their original temporal gauges.
The preceding inequality therefore holds with $g(u)$ for arbitrary
$z,u$. Integrating over independent $z,u$ proves

$$
 E_\mu H\ge 2e^{-8\beta |s|}E_\mu g^2. \tag{5}
$$

This is [channel_local_poincare](ChannelSupport.lean) with
[channel_spread](ChannelSingle.lean). Taking all spatial labels
recovers the finite-box constant $2e^{-24\beta V^3}$ for (2).
At fixed $\beta$ the local result is uniform in $V$ if $|s|$ is
bounded. The requested class for (2) allows $|s|$ to grow with $V$.
A sum of many translates of a local test can itself use the whole
slice. Applying (5) to its summands separately leaves their cross
terms uncontrolled.

## 5. Upper constraints from a nontrivial limit

[ShortSteps.ceiling](../ShortSteps/Ceiling.lean) uses the rank of the
reconstructed space and continuity at zero time. If every positive
integer were a contraction rate, applying rate $n$ at time $1/n$
and taking the limit would force the orthogonal complement of the
vacuum to vanish. Richness excludes that. This supplies a **finite
upper constraint** on possible rates without assuming a positive gap.

For the witnesses of `su2_channel_result` there is some $M_1>0$
such that at **every sufficiently late** cutoff, on **arbitrarily
large** boxes, [ChannelWitness](ChannelWitness.lean) gives a shell
and a centred test $g$ of positive variance with a continuous $H$
satisfying (1) and

$$
 E_\mu H < (e^{2M_1 a_j}-1) E_\mu g^2.
$$

For every support $s$ in the sense of section 4, this forces
$2e^{-8\beta_j |s|}<e^{2M_1 a_j}-1$ by
[ChannelExtent](ChannelExtent.lean). It does not by itself imply
that $|s|$ diverges, since $\beta_j$ also varies.

For a possibly different $M_2>0$, with the same ordering of the
cutoff and volume quantifiers, there are additive sums $P,Q$ with
$EP=0$, $E P^2>0$ and $E Q^2<(M_2 a_j)^2 E P^2$. For **every**
joint law $\pi$ with both marginals $\mu$ on continuous tests
that changes just one radial parity at a time,

$$
 \frac12 E_\pi[(P(z)-P(u))^2]
       < 2(M_2 a_j)^2 E_\mu P^2 .
$$

Indeed the change in $P$ equals the change in $Q$ up to sign, and
$(Q(z)-Q(u))^2\le 2Q(z)^2+2Q(u)^2$. The origin belongs to the
witness. The parity may depend on the pair. It is parity of cyclic
distance, which matters on an odd circle. The statement does not
require reversibility. See [ChannelParity](ChannelParity.lean),
[ChannelUpdate](ChannelUpdate.lean), [ChannelSlow](ChannelSlow.lean)
and [ChannelDynamics](ChannelDynamics.lean).

These upper constraints are compatible with a positive physical
rate and with zero rate. Proving a lower bound at one sufficiently
small fixed positive mass is the unresolved direction.

## 6. Diagnostic for the constants

The following is a hand check on a different model. No step in the Lean
chain uses it. Consider a finite stationary chain of signs $X_i=\pm1$
with uniform marginals and transition probability $(1+qxy)/2$ from
$x$ to $y$, with $0<q<1$. Reversibility gives
$E[X_i\mid X_{i+1}]=qX_{i+1}$. Repeated conditioning and $X_i^2=1$ give
$E[X_i X_j]=q^{|i-j|}$. For $N$ consecutive signs, the variance per
site of their sum is

$$
 1+2\sum_{d=1}^{N-1}(1-d/N)q^d
 =\frac{1+q}{1-q}-\frac{2q(1-q^N)}{N(1-q)^2}.
$$

The equality follows by multiplying the finite sum by $(1-q)^2$.
Alternating signs replaces $q$ by $-q$. As $N$ tends to infinity
the ratio of alternating to ordinary variances tends to
$((1-q)/(1+q))^2$. Thus a larger universal comparison constant
based solely on this one-step contraction would fail on these chains.

For the single transition, at either exterior sign the change to the
other sign has squared likelihood norm
$q^2(2/(1+q)+2/(1-q))=4q^2/(1-q^2)$. All nonzero changes at that
sign have the same direction. Their total squared weight can reach
the reciprocal of this quantity and cannot exceed it by the Gram
bound. Taking $g(x)=x$, the maximal squared change is therefore
$(1-q^2)/q^2$. This reproduces $\delta=q^{-2}-1$ in section 2.
The sign model has no bearing on the Wilson lower bound itself.

## Scope and replay

The construction is the one credited to Ethan Sussman and Levent
Alpoge, with Claude and Codex as authors of their text in the
[release receipt](../gapchain/RECEIPT-final.md). The proof uses
the repository's [comparison extraction](Comparison.lean),
the cutoff monomial representation and the reconstruction described
above. The [earlier wall calculation](Rooms.md) uses the thermal
pressure. Here the observable is a sum on concentric shells or a
function of the exterior data of one shell. The arguments do not
require assuming a thermal state count. No ordering of the strengths
of the open hypotheses is claimed.

Even if (2) at the desired scale were established, the result here
would cover one scalar sector. The joint local fields, short-distance
identification, and the required properties together in a single
vacuum theory for every group in the
[contract](../../library/cmtev-contract-r8.md#01-done-the-clay-contract)
remain beyond that implication.

Use a new output directory in the lab's Lean 4.33.1 environment.
From this directory run

```sh
python3 -B replay.py --memory 10240 "$TMPDIR/ym-channels-replay"
```

[replay.py](replay.py) checks the pinned ShortSteps source and
Thermal inventory, assembles a single `Check.lean`, invokes Lean
and checks the axiom reports against the expected names. The
[verifier](../ShortSteps/verify.py) allows only `propext`,
`Classical.choice` and `Quot.sound`. The installed Mathlib,
`Formulation.FixedObservableContinuum` and
`YangMills.Construction.TransferOperators.FactsOfTheOperatorsOfACubicTorus`
are trusted imports. This check does not build the standalone roadmap
or recompile those dependencies. The [checkpoint](../../parts/gap--channels.md)
records jobs, hashes and failed attempts. No numerical input enters
the proofs.
