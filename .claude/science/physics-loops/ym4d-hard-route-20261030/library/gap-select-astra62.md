# Repo search

FINISH row 1948, at `2799f43ad`. The lead's 8 November search of main
and PRs 10114, 10133, 10134 and 10141 found ultraviolet and witness
results. The row-specific prior file is absent at this revision.
I checked those refs for the proposed log-harmonic test. Main
connects a pressure difference to a thermal sum. PR 10114 gives a
one-step plaquette witness and leaves the infrared estimate open.
The registry's TWO-PER concerns transport of purity, and O-holonomy
concerns admitted ultraviolet backgrounds.
[Lead search](prior/repo-search-2026-11-08.md) · [Main, §3.1](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/8b11ae2bb9/research/mass-gap/library/gap-crux-restate.md) · [PR witness, lines 106–149](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f76f6c649c/.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_LOCAL_BLOCK_ASTRA.md#L106-L149)

**CITED.** The closest lane results give the pinned slab law (1283),
the Haar commutator distribution (1135), and smoothing along long
paths (1145). Rows 1915/1917 develop the contours of van Enter and
Shlosman for TWIN. Rows 1921–1925 match probes of the weight and
approximate free-box laws. K2-TWIN (1927/1929) rules out a thermal
transport estimate. The band ledger, SU2 ladder and recorded results
through 1945 leave the Wilson seed open. Row 1945 has no result at this pin.
Check 1946 retains the SPIN defect floor at every stated size and
the bound on the remaining coupling interval at uniformly large sizes. [Slab, (11)](gap-solve32-astra62.md) ·
[Commutator law](gap-slab-a-astra.md) · [SPIN check](gap-staple-interval-fable-check-astra62.md)

Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of
their text, follow Tadeusz Bałaban's ultraviolet method. Their
outline 12787–12796 treats an adjoint derivative at a supplied
background. Lines 31871–31882 describe the extra gap input. CA-I
2697–2713 gives the scope of reconstruction, and 46670–46691 uses
a Lie bracket in a quadratic form. I use their one-link formula
(GL3) in §5. [Outline at the requested revision](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2197-L2231) · [Complete account I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L2697-L2713)

**Result.** A loop commutator tests all angular modes in a pinned
log interaction. Wilson passes and all three named twins fail.
The sign of this test and exact low log modes still allow a fixed
four-dimensional SU(2) action that fails both seed inequalities.
A test of the magnitude identifies the fundamental Wilson interaction.
The proofs below are by hand.

For (PUR-io), fix a physical side $\ell$ divisible by 1024. Neutral
purity must reach $457/625$ at time $\lfloor m/512\rfloor$ on
infinitely many calibrated cubes $m=\ell L^k$. For (CUB-SEED),
fix a positive even $n_0$ and $q\ge256$. The required upper bound
is $\Phi_q(N)\le(q-1)/81$ at infinitely many of the release
witnesses, with $N=n_0 L^K$. [Purity crux card](gap-purity-crux-card.md) ·
[Definition of CubicSeedAlong](../ym4d-term/GapChain/CubicSeed.lean)

## 1. A common measurement for the four laws

**PROVED.** Write a temporal link as a unit quaternion. Given the
spatial fields on the two adjacent slices, a spatial edge from one spin
to the next has logarithmic interaction
$$
             F(u\mathbin{\cdot} R_e v),\qquad R_e v=X_e vY_e^{-1}.
$$
Here $X_e,Y_e$ are the two spatial links and $F(t)=\log w(t)$.
A mixed plaquette gives this factor by taking its real trace. The
law determines the centered bond kernel. Indeed, with the other
temporal links fixed, the log density of an adjacent pair is this
bond plus two one-site terms and a constant. Subtract the Haar
mean in each argument in turn. Only the centered bond survives.
Each time link occurs only in this slab. In the three-dimensional
O(4) spin model the bond is a multiple of $u\cdot v$, so $R_e=I$.
For the circle model the edge map is a circle rotation.

At each site use $L^2(G,dg)$ with probability Haar measure. From
each log-kernel column subtract its Haar mean. Let the other endpoint
vary and take the closed linear span of these columns. Call it
$\mathcal H_F$. Thus it is determined by the interaction. Rotating
a site transports this space unitarily. For two based spatial loops
$P,Q$, follow the path $PQP^{-1}Q^{-1}$ on both slices. If their
two commutators are $A,B$, the resulting rotation is
$Rz=AzB^{-1}$. Its pullback or its inverse gives the same least
displacement
$$
 D_F(P,Q)=\inf_{f\in\mathcal H_F,\ \|f\|_2=1}
                   \|f\circ R-f\|_2.                                      \tag{1}
$$
Use nonconstant interactions. A change of gauge at the base conjugates
the operator by a unitary. Thus (1) is a statistic of the pinned
interaction, invariant under gauge transformations of both slices.

For Wilson, take $F(t)=\beta t$, $\beta>0$. The release uses
$-\beta(1-t)$. A positive constant factor $c$ in the weight
cancels from the normalized law and all eigenvalue ratios. It adds
$\log c$ to the pressure per face on both tori, so it cancels in
the cubic defect. All coefficient comparisons below
use the representative with zero Haar log mean. Multiplying each
comparison weight by $e^{-\beta}$ also matches the release constant.
The Wilson columns span precisely the four coordinate functions.
For unit quaternions $z$, the greatest possible value of $z\cdot AzB^{-1}$ is
$\cos(\alpha-\gamma)$, where $\alpha,\gamma\in[0,\pi]$ are the class
angles of $A,B$. Indeed conjugating one imaginary axis into the
other maximizes their dot product. This also holds at a central
element by continuity. The Haar covariance of the four coordinates is
$I/4$ by symmetry, so the function-space and vector-space least
displacements agree. Hence
$$
             D_F=2|\sin((\alpha-\gamma)/2)|
                  \ \ge\ |\operatorname{Re}A-\operatorname{Re}B|.           \tag{2}
$$
Choose edge-disjoint petals with private edges on each slice, for
example two square plaquettes in opposite quadrants of a spatial
coordinate plane on sides at least six. With all other links fixed,
four such edges, one per petal per slice, have a strictly positive
joint density against product Haar. Each enters its holonomy once,
so the four holonomies also have a density. Independent Haar
commutators have continuously distributed real parts. To see this,
write a first quaternion as $\cos a+\mathbf n\sin a$. For a Haar
second quaternion $c$,
$$
 \operatorname{Re}[\cos a+\mathbf n\sin a,c]
       =1-2\sin^2 a\,|\operatorname{proj}_{\mathbf n^\perp}\operatorname{Im}c|^2 .
$$
Quaternion conjugation rotates $\operatorname{Im}c$ by $2a$ about
$\mathbf n$, which gives the identity by taking the dot product with
$c$. The squared length of the projection onto a real two-plane is
uniform on $[0,1]$ for the uniform three-sphere. Polar coordinates
in its two orthogonal planes give a surface element proportional to
$\sin t\cos t\,dt$ times the two angle measures. Integrate the
conditional uniform density on $[1-2\sin^2a,1]$ against
$(2/\pi)\sin^2a\,da$. The density at $x\in(-1,1)$ is
$1-\arccos(x)/\pi$, bounded by one. This is the real-trace form of
row 1135's law. Absolute continuity now gives $D_F>0$ almost surely
for Wilson, at every positive coupling, including the middle band.

For the spin twin every loop transport is the identity. In the
four-dimensional Wilson circle model the two loop transports are
rotations about the same circle and commute for every pin. Both
have $D_F=0$ identically, at every positive coupling. This proves
the U(1) comparison directly on its Wilson action. It requires no
masslessness or finite-torus photon estimate.

## 2. Which interactions pass

**PROVED.** Expand the real, continuous central function $F$ in the
SU(2) characters
$$
 U_k(\cos a)=\frac{\sin((k+1)a)}{\sin a},\qquad k=0,1,\ldots .
$$
The spin is $k/2$. Let $S_F$ contain the positive indices with
nonzero coefficient. For the two disjoint petals in §1 and *any*
continuous strictly positive plaquette weight on a finite torus,
$$
 D_F>0\text{ almost surely}
 \quad\Longleftrightarrow\quad
 S_F\text{ is a nonempty finite set of odd integers}.                    \tag{3}
$$
The statement assumes $F$ is nonconstant. In particular, among such
interactions the logarithms that pass are exactly a constant plus a
nonzero odd polynomial in the half-trace.

Haar integration for class functions
reduces character orthogonality and completeness to the ordinary sine
basis on $[0,\pi]$, with weight $(2/\pi)\sin^2a$ before cancelling
the denominators. The character $U_k$ is the trace of the action on
homogeneous polynomials of degree $k$ in two complex variables.
The diagonal group has weights $-k,-k+2,\ldots,k$. The two
infinitesimal raising and lowering operators connect consecutive
monomials with nonzero coefficients, which proves irreducibility.
Translates of this character span its matrix coefficients. Indeed
Haar averaging two entries of irreducibles gives zero for unequal
representations and the two Kronecker deltas divided by $k+1$ for
equal ones. This follows by averaging a matrix unit between the
representations, then taking its trace in the equal case. Thus the
integral operator with kernel $F(u\cdot v)$ has exactly these
coefficient spaces, for $k\in S_F$, in its closed range after
centering. Equivalently, integrate a column against each matrix entry
to isolate that space. The character expansion converges in $L^2$,
which suffices for closed spans. Real and complex least displacements
agree by splitting a test function into its real and imaginary parts.

On the $k$-space the left and right weights are independent, so the
eigenvalues of the loop action have the form
$$
      \exp(i(m\alpha+n\gamma)),\qquad m,n=-k,-k+2,\ldots,k .
$$
The sign convention on the right permutes these values. Each even
$k\ge2$ has the pair $(0,0)$. Thus **each** word in the two pin
fields fixes a nonconstant function in that space, even when the
word is chosen after seeing the pins. The function can depend on
the word. For finitely many odd $k$, the resonance
sets $m\alpha+n\gamma\in2\pi\mathbb Z$ are finitely many line
segments in the angle square. The pair has a density there by §1.
Away from the lines a finite minimum is positive. For unbounded odd
$k$, the eigenvalues include all
$e^{i((2j+1)\alpha+\gamma)}$, $j\in\mathbb Z$. Almost surely
$\alpha/\pi$ is irrational. The powers of $e^{2i\alpha}$ are
dense in the circle. Their closed subgroup is infinite, so it has
nonzero angles arbitrarily close to zero. Their multiples approximate
every angle. The least displacement is zero. Finally, the recurrence
$U_{k+1}=2xU_k-U_{k-1}$ identifies the finite odd character spans
with the odd polynomials of bounded degree. This proves (3).

For the specified narrow well $F(t)=J((1+t)/2)^p$, $J>0$,
$p\ge2$, its even part is nonconstant (the coefficient of $t^2$
is positive). At least one positive even $k$ occurs. Thus (1)
vanishes for **every** pin of the actual TWIN, including at its
transition. Together with §1, this gives a single test, with the same
full-range definition, that distinguishes Wilson from all three
specified twins.

**PROVED, size of the Wilson signal.** At the elementary petals in
§1, fix the lower slice and all edges except one private upper edge
per petal. Use outer parallel edges that share no plaquette. Their
conditional densities are independent sphere tilts
$e^{h\cdot u}/Z$ with $|h|\le6\beta$. Each of six plaquettes
contributes one unit vector to the field before multiplication by
$\beta$. Relative to Haar, each density is at most
$$
 M_\beta=(3\pi^3/8)e^{1/2}(1+6\beta)^{3/2}.
$$
In fact the cap of angular radius $r=(1+|h|)^{-1/2}$ about the
maximum has mass at least $8r^3/(3\pi^3)$ by
$\sin a\ge2a/\pi$. The weight there is at least
$e^{|h|-1/2}$ by $\cos a\ge1-a^2/2$. Multiplication by fixed
links and inversion preserve Haar. The joint upper-petal density is
therefore at most $M_\beta^2$. Under product Haar the commutator
trace density is at most one, by §1. For any fixed lower pair this
gives
$$
 \Pr\{D_F\le s\mid \text{the fixed edges}\}\le 2 M_\beta^2s,
 \qquad
 \Pr\{D_F>1/(4M_\beta^2)\mid \text{the fixed edges}\}\ge1/2 .            \tag{4}
$$
The constants are uniform in torus size and on each bounded positive
coupling interval. The two-slice law comes from row 1283. That row's
test uses a single plaquette on the four coordinates of a quaternion.
Here the commutator and the full range of the logarithmic interaction
are both essential.

## 3. A four-dimensional SU(2) counterexample to sufficiency

**PROVED, using the hand contour and transfer lemmas cited below.**
Fix a Wilson coupling $b>0$ and an integer $d\ge1$. There are
analytic, strictly positive, strictly increasing plaquette weights
$w_p$, for all sufficiently large integers $p$, with all of the
following properties.

1. The lattice, group and boundary conditions are those of the
   untwisted four-dimensional SU(2) Wilson theory. The weights have
   positive type and admit the positive transfer in every direction.
2. $w_p(x)w_p(-x)=1$ holds for every half-trace $x$. The logarithm
   is an odd polynomial. Its character coefficients through degree
   $d$ agree **exactly** with those of $bx$, including the constant.
   In particular (1) is positive almost surely on each of the two
   tori. The same statement holds along the coupling path below.
3. At the chosen weight the cubic inequality fails, strictly, for
   **every** side $N\ge3$ and every integer enlargement $q\ge256$.
   At the same weight the neutral purity is below $2/3$ on all
   cubes with $4\mid m,\ m\ge2^{70}$, by §4. All degrees of freedom
   are ordinary SU(2) gauge links.

### Construction

Let $\nu$ be probability Haar in the half-trace coordinate. Let
$P_d$ be class-function orthogonal projection onto
$U_0,\ldots,U_d$ in $L^2(\nu)$. Write
$$
 \phi_p(x)=((1+x)/2)^p,\quad
 \psi_p(x)=\phi_p(x)-\phi_p(-x),\quad
 V_p=\psi_p-P_d\psi_p,\qquad w_{p,J}(x)=\exp(bx+JV_p(x)).                \tag{5}
$$
The original TWIN uses $\phi_p$. The subtraction at the opposite
cap gives oddness. The finite projection fixes the measured modes.
Expanding $(1+x)^p-(1-x)^p$ leaves positive multiples of odd
powers of $x$. Since $2x$ is the fundamental character, its powers
are tensor product characters with nonnegative multiplicities.
Projection removes entire summands. Thus $V_p$ has nonnegative
character coefficients, all above $d$. In particular
$|V_p(x)|\le V_p(1)\le\psi_p(1)=1$, by the trace bound for
unitaries. The exponential series gives a positive-type kernel for
every $J\ge0$. Indeed powers and positive sums of Gram kernels are
Gram kernels, and the series converges uniformly.

Put $a_p=\|P_d\psi_p\|_\infty+\|(P_d\psi_p)'\|_\infty$. For fixed
$d$, $a_p=O_d(p^{-3/2})$. To see this, write
$y=(1+x)/2$. Its density is
$(8/\pi)\sqrt{y(1-y)}$. Bound $y^p\le e^{-p(1-y)}$ and integrate
$\sqrt{1-y}$. Each of the finitely many projection coefficients is
bounded by $\|U_k\|_\infty\int|\psi_p|\,d\nu$. The fixed
polynomials and their first derivatives are bounded. This proves the
claim and also $\|V_p\|_1=O_d(p^{-3/2})$.

### The contour comparison with its changed denominator

Let $M\ge4096$ be an even side, $v=M^4$, and
$f_M(J)=v^{-1}\log Z_M(w_{p,J})$. Use the tight, intermediate
and loose face labels of row 1915, in that order. Their ranges are
$1-x\le4/p$, $4/p<1-x\le17/p$, and $1-x>17/p$. A cell is tight or loose
when all its faces have that label. Every other cell is bad.
Let $\delta$ be the chessboard norm of the bad cell. The following
bound holds with $b,d$ fixed, uniformly in all these sides and
$0\le J\le2\log p$.
$$
                 \delta\le C_{b,d}p^{-135/1024}.                          \tag{6}
$$

Under product Haar a plaquette is Haar, and both $bx$ and $V_p$ are odd. Jensen therefore gives
$Z_M\ge1$, even though the new action has a negative cap. Gauge-fix
a spanning tree as in row 1917. Restrict the $3v+1$ other links to
angle at most $r=1/(80\sqrt p)$. Every face has angle at most
$4r$, so $1-y\le4r^2=1/(1600p)$. In this set $bx\ge0$ and
$$
 V_p\ge1-1/1600-(1600p)^{-p}-a_p\ge399/400
$$
for large $p$. Its one-link Haar mass is at least
$c p^{-3/2}$, $c=1/(5\cdot80^3)$, by the cap bound in row
1917. The denominator per site is at least
$\max(1,(c p^{-3/2})^{3+1/v}e^{\Gamma J})$,
$\Gamma=6(399/400)$.

In the numerator $V_p\le\phi_p+a_p$ and $bx\le b$.
Thus each copied pattern costs at most $e^{6b+6Ja_p}$ times
the original *unnormalized bound per site*. This factor is bounded
on the stated interval. For specificity, the old bound uses a Haar
factor $(43p^{-3/2})^h$ and an energy $A$ per site. Optimizing
$e^{AJ}/\max(1,(c p^{-3/2})^{3+1/v}e^{\Gamma J})$ gives
$(c p^{-3/2})^{-g}$, $g=(3+1/v)A/\Gamma$, since
$0<A<\Gamma$. For a mixed choice of $k=1,\ldots,23$ classes
the checked hand bounds are $h\ge511(k+1)/4096$ and
$g\le93k/736$. For an all-ordered pattern with an intermediate
class, $h\ge1533/512$, $g\le93/32$.
In both cases $h-g\ge45/512$. These are the counts from §3.6 of
row 1915 and items 4–5 of row 1917. Only the constant in the Haar
cap denominator has changed. Summing the finitely many pattern
bounds proves (6). The counting input is the graph proof of PEEL in row 1917. [Original contours](gap-middle-fable.md) ·
[Hand PEEL and bounds](gap-middle-fable-check-astra62.md)

Write $T,H,B$ for the fractions of tight, loose and bad cells,
respectively. The site-reflection chessboard argument applies to
any positive central weight by factoring it across the mirror.
The unchanged contour count PAIR in rows 1915/1917 gives
$$
 \mathbb E B\le\delta,\qquad
 \mathbb E(TH)\le4u+32u^2+8M u^{M/2},\qquad u=6400\delta
$$
when $u\le1/400$. Both upper bounds tend to zero as $p\to\infty$
uniformly in $M,J$ in (6). For the last term, the ratio of its
values at $M+2$ and $M$ is $(1+2/M)u<1$.

### The negative cap and the jump in the pressure slope

Let $E=(6v)^{-1}\sum_s V_p(x_s)$, summing over faces. A tight
face has $V_p\ge1/8-(2/p)^p-a_p\ge1/9$ for large $p$, using the
tight-face estimate of row 1917. On a loose face
$V_p\le1/4000+a_p$. A face lies in four cells and a cell has 24
faces. Thus the fraction of tight faces is at least $T$, and the
fraction of loose faces is at least $H$. The correct bounds with
the negative cap are
$$
            (10/9)T-1\le E\le T+B+1/4000+a_p .                           \tag{7}
$$
For each fixed $p,J$, the positive transfer gives a common
thermodynamic pressure $f(J)$. In detail, the logarithm per site
decreases in each period by monotonicity of the power norms of a
positive spectrum. It is bounded below by zero by Jensen, so its
limit as all periods grow is its infimum. Convexity and differentiation
in finite volume give $f_M'=6\mathbb E E$. At each differentiability
point $J>0$, $E\to f'(J)/6$ in probability as $M\to\infty$.
For the upper tail the exponential Markov exponent per site is
$f_M(J+h)-f_M(J)-6h(f'(J)/6+\epsilon)$. Fix a small $h>0$ to
make its limit negative. Use $-h$ for the lower tail.

Suppose $1/32\le f'(J)/6\le1/16$ at such a point in
$(0,2\log p)$. Choose $p$ with $a_p\le1/1000$. On
$B\le1/1000$ and $|E-f'(J)/6|\le1/1000$, (7) gives
$T\ge1/40$ and $H\ge1/30$. Indeed the lower bound for $T$
is $1/32-3/1000-1/4000>1/40$, and its upper bound is
$(9/10)(1+1/16+1/1000)$. Subtract the latter and $1/1000$
from one for the bound on $H$. The event has limiting lower
probability at least $1-1000\sup_{M,J}\delta$. Hence for large
$p$, $\liminf_M\mathbb E(TH)\ge1/2400$. This contradicts PAIR
once its uniform upper bound is smaller than that number.

For every fixed $J_0$, the slope is small on $[0,J_0]$ for large
$p$. Condition on all but one link of a plaquette. Each of the six
incident log weights has absolute value at most $b+J_0$. The
conditional density is at most $e^{12(b+J_0)}$ against Haar.
It follows that $|f_M'|\le6e^{12(b+J_0)}\|V_p\|_1\to0$ uniformly.
The finite-volume Lipschitz bound passes to $f$.
At $J=2\log p$, the tree lower bound gives
$$
 f(J)\ge\Gamma J+3\log c-\tfrac92\log p .
$$
Since $f(0)\le6b$ and $\Gamma-9/4>3/8$, the secant from zero
exceeds $3/8$ for large $p$. There are differentiability points
below $2\log p$ with slopes above $3/8$. This uses the monotone
one-sided derivatives of a finite convex function, which integrate
to its increments. The interval $[3/16,3/8]$ is forbidden at
differentiability points. Taking the supremum of the lower-slope
points before $2\log p$ gives $J_p$ with
$$
 f'_-(J_p)\le3/16<3/8\le f'_+(J_p),\qquad J_p\to\infty .                \tag{8}
$$
Set $w_p=w_{p,J_p}$. Since $\psi'_p\ge0$ and
$J_p a_p\to0$, the derivative of $\log w_p$ is at least
$b-J_pa_p>0$ on the entire trace interval. This also proves
strict increase in a neighbourhood of $J_p$.

### Why the cubic inequality fails at every size

**PROVED from (8) and the cited transfer lemmas.** At fixed spatial
shape the transfer kernel is the product of the one-bond Gram kernels
from (5), averaged over vertex gauges and multiplied on both sides by
the positive spatial half weight. Simultaneous gauge invariance lets
one average both Gram features. The resulting kernel is positive
semidefinite, continuous and strictly positive pointwise. Its Gram
features have bounded diagonal integral, hence its feature map from
the slice $L^2$ space is Hilbert–Schmidt and the transfer is trace
class. Taking the absolute value of a real sign-changing top vector
strictly increases its quadratic form. A nonnegative top vector is
strictly positive by the kernel, so orthogonality gives a simple top. Its
positive top vector is centre neutral by simplicity and invariance.
Integrating around a time circle gives the periodic partition
function. The kernel varies continuously in $J$ in sup norm on
each fixed box. These facts verify (TM-gen) for (5). Fixed-period thermal traces
are continuous in $J$ by their cyclic kernel integrals and the
positive continuous vacuum norm. This is the argument of row 1917,
lines 133–146.

Write $s_t$ for the full trace of the normalized transfer at time
$t$, less the top contribution one. If
$s_N((2N)^3)<1/5041$ at $J_p$, this strict inequality holds with
a common margin in a neighbourhood. Lemma REG now gives differentiability
of $f$ there, contrary to (8). Its observable here is $V_p$,
which has absolute value at most one. A layer with this insertion
has kernel bounded in absolute value by the positive transfer kernel.
These are the insertion and continuity hypotheses of REG. Its proof
uses Theorem S on dyadic sides to bound the sum of covariances in
$f_M''$, uniformly on the neighbourhood. [Lemma REG](gap-crux-fp.md) ·
[Theorem S](gap-crux-restate.md)

Put $p_M=M^{-4}\log Z_M$ and
$\Phi_q(N)=q^4N^4(p_N-p_{qN})$. Theorem D(b) gives
$\log(1+s_N((2N)^3))\le\Phi_2(N)$. The period monotonicity above
gives $p_{qN}\le p_{2N}$ for integers $q\ge2$. Thus
$$
 \frac{\Phi_q(N)}{q^4}\ \ge\ \frac{1}{16}\log(1+1/5041)
 \quad(N\ge3,\ q\ge2).                                                     \tag{9}
$$
For $q\ge256$, $16(q-1)/(81q^4)<16/(81\cdot256^3)<1/5042$,
and $1/5042\le\log(1+1/5041)$ by integration. This is a strict
failure at the constant in `CubicSeedAlong`. The same fixed weight
$w_p$ works on all the tori in (9).

## 4. A direct finite-volume test of neutral purity

**PROVED.** There is also a choice of (5) at which both input
inequalities fail *at a prescribed pair of sides*. This argument
measures fluctuations of spatial plaquettes in an ordinary periodic
cube and bounds the spectrum from that variance.

First take an even cube side $M\ge4096$. At each site take the
indicator of tightness of the spatial $(1,2)$ face based there.
Let $Y$ be the average of these indicators over the four-cube.
Every tight cell counts one and every loose cell counts zero.
Consequently $T\le Y\le T+B$ and $Y(1-Y)\le TH+B$.

For large $p$ there is a $J_{p,M}\in(0,2\log p)$ such that
$\mathbb E Y=1/2$. At zero the one-link density bound
$e^{12b}$ times the Haar mass of the tight cap tends to zero.
At $2\log p$, the secant bound in finite volume gives
$$
 6\mathbb E E=f'_M(2\log p)\ge
 \Gamma+\frac{(3+1/v)\log(c p^{-3/2})-6b}{2\log p}.
$$
Its limiting lower bound, uniform for $M\ge4096$, is at least
$\Gamma-(3/4)(3+4096^{-4})>7/2$. By (7) and (6),
$\mathbb E Y\ge\mathbb E T>1/2$ there for large $p$.
Continuity gives the required point. Choose $p$ so large that the
upper bounds for $\mathbb E(TH)+\mathbb E B$ are less than $1/20$.
At *every* such choice of the tuning point,
$$
                 \operatorname{Var}_{\rm per}Y>1/5.                       \tag{10}
$$

Write $P_0$ for the average of the eight spatial centre flips
$C_z$, and use the same time period $M$. Each
$Z_z=\operatorname{Tr}(C_z T_{\rm tr}^M)$ is a positive integral
of transfer kernels with the last slice joined to the flipped first
slice. Here $T_{\rm tr}$ denotes the transfer, distinct from the
tight-cell fraction. Also $Z_z\le Z_0$, since $C_z$ is unitary
and $T_{\rm tr}^M$ is positive trace class. Here $Z_0$ is the
untwisted partition function. The projected law of the
centre-invariant spatial observable is the mixture of these eight
positive laws with probabilities $Z_z/\sum_z Z_z$, by expansion of
$P_0$. Ordinary periodic fields have probability at least $1/8$
in this mixture. The conditional variance formula and (10) yield
$$
                 \operatorname{Var}_{\rm neutral}Y>1/40.                  \tag{11}
$$

Here is a bound in the other direction. Let $O$ be the spatial
average in one slice, a multiplication operator with $0\le O\le1$
which commutes with every $C_z$. Then $Y=M^{-1}\sum_{h=0}^{M-1}O_h$.
Use either the ordinary trace or its neutral restriction. Let
$r_i$ be the eigenvalue ratios to the top, $r_0=1$, and
$s_t=\sum_{i>0}r_i^t$ in the chosen trace. Suppose for an integer
$a\ge1$ that $M\ge512a$ and $s_a\le1/2$. Center $O$ by
its vacuum mean and call the resulting operator $A$.
Then $A_{00}=0$ and $\|A\|\le1$. For $0\le h\le M/2$,
its time-pair expectation is
$$
 \frac{\sum_{i,j}r_i^{M-h}r_j^h|A_{ij}|^2}{1+s_M}
 \ \le\ r_1^h+r_1^{M-h}+s_{M-h}.
$$
For the two mixed terms use the squared row or column norm at the
top. For the term with two excited indices, sum the squared row
norms with weights $r_i^{M-h}$. At $h=0$, the zero-th power
is the identity. The formula follows by inserting slice
multiplication in the transfer trace. In the projected trace $O$
preserves the sector, so both indices lie in it. Time reversal of
the pair gives the same number at $M-h$.
Since $s_{ka}\le s_a^k$ for $k\ge1$, the last two terms sum
to at most $2^{-255}$. The first is at most
$2^{-\lfloor h/a\rfloor}$. Average over all separations and use
that the variance is at most the second moment around the vacuum
mean. This gives
$$
             \operatorname{Var}Y\le 4a/M+2^{-255}<1/40 .                  \tag{12}
$$
The geometric sum in this bound is
$\sum_{h\ge0}2^{-\lfloor h/a\rfloor}=2a$.

Take $a=\lfloor M/512\rfloor$ in the neutral trace. Its purity is
bounded above by its largest normalized eigenvalue $1/(1+s_a)$,
since the sum of squared probabilities is at most their maximum.
A pass at $457/625$ would give $s_a\le168/457<1/2$, contradicting
(11)–(12). In fact (11) implies $s_a>1/2$ and the purity is
strictly below $2/3$.

Now prescribe $N\ge3$, $q\ge256$, with $M=2qN\ge4096$.
Use the same $w_{p,J_{p,M}}$ on the smaller cube, the larger
cube and the purity box. If $\Phi_q(N)\le(q-1)/81$, the
abstract transfer result CS gives $s_N(M^3)\le1/2$ in the
*ordinary* trace. Its hypotheses are positive rectangular trace
spectra and symmetry under coordinate exchange, both proved above.
Since $M\ge512N$, (12) would contradict (10). Thus this one
weight fails both finite-volume thresholds. Its low log coefficients
still match Wilson exactly. [CS, §2.3](gap-term-repair-fable.md) ·
[Abstract cubic transfer theorem](../ym4d-term/GapChain/CubicDefect.lean)

### A first-order transition rules out the neutral purity threshold

**PROVED.** Consider an isotropic positive central SU(2) plaquette
weight $\exp(F_0+JV)$ with continuous $F_0,V$, $|V|\le1$, and
positive type on an open interval of $J$. If the infinite-volume
pressure has a kink at $J_*$, then on **every** spatial cube with
$4\mid m$ and $m\ge2^{70}$,
$$
 s^+_{\lfloor m/512\rfloor}>1/2,\qquad
 \mathrm{purity}_{\lfloor m/512\rfloor}<2/3<457/625.                      \tag{13}
$$
This applies to (5) at the single coupling $J_p$. It also applies
to the **original** TWIN at its transition, for every well power
in its theorem. For a proof it is enough to treat two positive
ensembles. One is periodic. The other sums over all twists.

The finite spectral input is row 1161, lines 213–227. On the cube
in (13), if $s_a^+\le1/2$ for $3\le a\le m/512$, at time $m/2$
either the full periodic excess is below $2^{-19}$ or the sum of
the eight **electric-neutral** magnetic sectors, with one periodic
vacuum subtracted, is below $2^{-18}$. The cited hand proof uses
Fourier inversion over the centre, positive sector traces in all
four frames, the sector comparison (3) of that row, and the
multiplicity in its (4). Each applies to the stated class. [Finite
spectral lemma, including (3)–(5)](gap-solve9-astra62.md) ·
[Check, S12](gap-solve9-check-opus.md)

- A magnetic twist changes the sign of the plaquette argument on a
  fixed spatial stack. In its time frame this changes only the two
  positive spatial half weights in the transfer. The same product of
  Gram kernels gives a positive trace-class operator in every static
  magnetic box. Its strictly positive kernel again makes the top
  simple and centre neutral. A temporal twist inserts the product of
  the specified centre flips in its trace. To move a stack by a coboundary, change
  the sign of the integration links in that cochain. This preserves
  Haar measure. Thus the same twisted integral can be read in any
  frame, including rectangles with an odd time period.
- Fourier inversion of positive twisted integrals bounds each
  projected trace by the trace in electric index zero at the same
  magnetic index. To erase the latter magnetic twist, sum temporal
  bits first. In a crossed frame the one old temporal bit incident
  to its time axis projects onto an even eigenspace. On that
  eigenspace the other seam involutions have eigenvalues of modulus
  one and commute with the positive transfer. Removing these
  involutions bounds the trace from above. This erases the old
  magnetic bits incident to the crossed axis. Repeating erases all
  magnetic bits and retains the original temporal sum. This proves
  the comparison with the periodic neutral trace at the same period.
  Taking high powers also bounds each eigenvalue by the periodic top.
- Write $m_{ij}$ for the magnetic bits in a spatial frame and $\chi$
  for its electric character. If $\sum_j m_{ij}\chi_j=1$ modulo two,
  translate by one site along $i$ and move the displaced stacks back
  by centre flips on their swept strips. After one full period these
  strips form precisely the flip planes $\prod_j C_j^{m_{ij}}$.
  The weight is the same on every face, so the compensated translation
  commutes with the transfer. Raising it to the even period gives $-I$
  on each real eigenspace of positive eigenvalue in this sector.
  Taking determinants gives even multiplicity. These are the
  compensated translations of ’t Hooft used in row 1161.

All remaining steps in the finite spectral lemma concern these spectra
and the finite Fourier transform. This application uses the hand
proof. The separate Stage 4 formalization specializes to Wilson.
[Stage 4, §4 of its check](lean-gap-chain-stage4-check-opus.md)

Write $W=(1/8)\sum_k Z^k$ for the second ensemble, summing all
64 twists. In each time frame its transfer is the direct sum of the
eight static magnetic transfers restricted to electric index zero.
This follows by summing the three temporal bits. Its norm is the
ordinary vacuum eigenvalue $\lambda_0$. The periodic neutral block
contains this vacuum and the sector comparison bounds every block.
The ensemble is positive and invariant under coordinate permutation.
On a cube of side $D$, representatives of the six twist bits change
at most $6D^2$ faces. Thus, with $B_J=\|F_0+JV\|_\infty$,
$$
 Z^0/8\le W\le8 e^{12 B_J D^2}Z^0 .
$$
Both pressures per site tend to the same $f(J)$. Their one-sided
slopes in the limit therefore agree.

Here is the extension of REG to $W$. Suppose its normalized
thermal excess is below $1/5041$ at time $n$ on $(2n)^3$ at $J_*$.
On this finite box it is continuous, by the twist integrals and
the continuous positive vacuum norm. On a neighbourhood choose
$c<1$ greater than $5041$ times this excess. Theorem S-w applies
to the positive symmetric trace just described. Its lower pressure
bound on rectangles follows from the ordinary periodic vacuum and
the positive lower bound of the plaquette weight. On $D=2^{i+1}n$
it bounds the first excited eigenvalue ratio by $\rho=c^{1/n}<1$
and the excess at time $D/2$ by $\sigma_D=c^{2^i}/5041$, uniformly
on the neighbourhood. [Theorem S-w, §8.4](gap-flux-exercise.md)

In each twisted integral insert $V$ evaluated on the **signed**
plaquette holonomy. Its sum is conjugate to $J$. Moving a twist stack
by a change of link variables moves this sign with the holonomy.
To compute a pair of insertions, place the temporal seam outside
the two insertion layers. In each static block an insertion in a
layer has a kernel bounded in absolute value by that block's
positive kernel. Its operator norm is therefore at most the block
norm, hence at most $\lambda_0$. A simultaneous centre flip on two
successive slices leaves every plaquette trace invariant. Thus the
insertion preserves the neutral sector. Integrating the layers gives
the same trace formula on the direct sum. For example, at
cyclic layer distance $j\ge2$ the numerator is
$\mathrm{Tr}(T_A T^{j-1}T_B T^{D-j-1})$. These are all the operator
hypotheses in Lemma COV. Its vacuum-plus-excited expansion bounds
the absolute covariance by $2(1+\sigma_D)\rho^{j-1}+5\sigma_D$ for
$2\le j\le D/2$. At distances zero and one the covariance is at
most one in absolute value under the positive twist mixture.

For any two plaquettes choose the direction of their greatest
cyclic base-point separation as time. The measure and signed
insertions above permit this in all four directions. The shell of
distance $j$ has at most $(2j+1)^4-(2j-1)^4$ sites. Differentiating
$D^{-4}\log W$ twice gives the sum of covariances per site. It is
bounded uniformly by a constant times
$1+\sum_{j\ge2}j^3\rho^{j-1}+D^4\sigma_D$, whose supremum is finite.
The symmetric second difference of the pressure is therefore at
most a constant times the square of its step. Pass to its limit
$f$ and divide by the step. Convexity gives zero jump at $J_*$.
The same conclusion for the periodic ensemble is REG in §3.
[Lemma COV and Lemma REG](gap-crux-fp.md)

Either alternative of the finite spectral lemma would contradict
the kink. This proves (13).

There is a necessary condition on the actual Wilson law as well.
A purity pass on one such cube at $\beta$ implies that, for every
continuous central $|V|\le1$ such that $e^{\beta x+JV}$ has
positive type near $J=0$, the pressure in $J$ has a locally
Lipschitz derivative there. Indeed, the pass implies $s_a^+<1/2$,
so one of the two strict thermal seeds holds at zero. Its bound
persists on a neighbourhood for that perturbation. The bounded
second derivatives just proved make $f(J)-CJ^2/2$ concave there
for some $C$, by passing the finite-volume concavity inequalities
to the limit. Together with convexity of $f$, this gives
$0\le f'(y)-f'(x)\le C(y-x)$ for $x<y$ after the same
second-difference test gives differentiability.

## 5. A quantitative test on the two physical tori

**PROVED.** The magnitude in (1) reads more than its sign. Consider
the open rectangle of commutator angles
$$
 {\cal R}=\{|\alpha-\pi/6|<\pi/96,\quad|\gamma-\pi/2|<\pi/96\}.
$$
For the Wilson logarithm, $D_F>1/2$ throughout this rectangle.
Indeed $|\gamma-\alpha|>5\pi/16$ there, and
$2\sin(t/2)\ge2t/\pi$ on $0\le t\le\pi$. If any positive even
index occurs in $F$, then $D_F=0$. If an odd index $k\ge3$
occurs, its weights include $(3,-1)$, so throughout the rectangle
$$
 D_F\le |e^{i(3\alpha-\gamma)}-1|\le |3\alpha-\gamma|
       <\pi/24<1/4 .
$$
Consequently, among nonconstant continuous central SU(2) log weights
the event $\{(\alpha,\gamma)\in{\cal R},\, D_F>1/2\}$ has positive
probability on the petals **if and only if** $F(x)=c+b x$ with
$b\ne0$. Strict positivity of the original density gives every open
set of the four Haar holonomies positive probability. The spin and
circle models have identity commutators. Thus this quantitative
test rejects the coexistence weights in (5). Indeed, for large
$p$ the largest odd power of $x$ in $\psi_p$ has degree greater
than $d$. Projection leaves that leading term and $J_p>0$.

The same rectangle can be used at elementary scale on any bounded
coupling interval $0<\beta\le b_*$. Conditional on all but the four
private edges, at most 24 action terms of absolute value at most
$b_*$ affect the density. The density against four independent
Haar variables is therefore at least $e^{-48b_*}$. The Haar mass
of the rectangle is at least $(\pi/384)^2$, as computed below.

There is also a lower probability bound independent of cutoff on
Wilson tori of physical size. In the smaller torus of side $N$ use square
petals in opposite quadrants, based at the origin, of side
$r=\lfloor N/8\rfloor$. Use the same paths on the torus of side $qN$.
Select alternate links on the outer horizontal side of each square.
Use complementary horizontal-coordinate parities on the two time
slices. The selected segments on a slice have distinct transverse
coordinates separated by $2r$. Links on the same straight line
cannot share a plaquette. A time plaquette can pair horizontal links
on the two slices only at identical spatial coordinates. Thus no
plaquette contains two selected links. Each path uses at least
$m=\lfloor r/2\rfloor$ of them.

Condition on the unselected links. At coupling $\beta>0$, the four
holonomies are independent and each has a density within $\eta$ of
one, where
$$
 \eta=\sum_{j\ge2} j^2\exp[-(j-1)m/(1+6\beta)] .
$$
This is the one-link Fourier multiplier estimate and the path product
bound of row 1145, (1)–(3). Each selected link has a translated
sphere-tilt law of size at most $6\beta$. Its multiplier of dimension
$j$ has norm at most $\exp[-(j-1)/(1+6\beta)]$. Independence multiplies
the norms. Fourier inversion costs at most $j^2$. Fixed intervening
rotations and path reversal preserve these bounds. For
$m/(1+6\beta)\ge1$ the series is bounded by an absolute constant
times its first exponential. Row 1145 derives the multiplier from
(GL3) of Ethan Sussman and Levent Alpoge, with Claude and Codex,
outline lines 2197–2231. [Path estimates](gap-solve2-astra62.md) ·
[Check of the estimates](gap-solve2-check-opus.md)

Under four independent Haar holonomies the two commutator angles
have independent densities $(1-a/\pi)\sin a$ by §1. On each of the
two intervals in $\mathcal R$ this density exceeds $1/8$. Indeed
$\sin a\ge2\min(a,\pi-a)/\pi$, and on the first interval
$1-a/\pi>1/2$, on the second $1-a/\pi>1/3$.
The joint conditional density of the four holonomies is at least
$(1-\eta)^4$ for $\eta<1$. It follows on **both** tori that
$$
 \Pr_{\rm Wilson}\{(\alpha,\gamma)\in{\cal R},\ D_F>1/2
          \mid\text{unselected links}\}
 \ \ge\ \tfrac12(\pi/384)^2                                              \tag{14}
$$
for all sufficiently large $N$ when $\beta=O(\log N)$. In particular
along the chosen first-passage witnesses the release slope
$\beta_K/(K\log L)\to11/(3\pi^2)$ gives this hypothesis for
$N=n_0 L^K$. The paths and the rectangle are fixed before taking
the cutoff limit. [Release slope](../lean/gapchain/GapChain/PurIo.lean) · [Fixed-observable witnesses](../lean/gapchain/GapChain/Stage0.lean)

The same bound shows a limit of the information in these paths.
For any function of the four raw holonomies bounded in absolute
value by one, its expectation on either torus differs from its
product-Haar expectation by at most $(1+\eta)^4-1$. The difference
between the two expectations is therefore at most twice this error.
Even after integration over $0<\beta\le\beta_K$ and multiplication
by $N^4$, the error tends to zero when $\beta_K=O(\log N)$.
This comparison uses the same function on both tori. Let $\bar x_D$
be the mean half-trace over the $6D^4$ elementary plaquettes.
Direct differentiation gives
$$
 \partial_\beta\Phi_q(N)=6q^4N^4
      (\mathbb E_{N^4}\bar x_N-\mathbb E_{(qN)^4}\bar x_{qN}).
$$
This identity involves the elementary plaquettes. The long-loop
estimate supplies no bound on their signed difference.

There is a direct comparison at a coexistence weight. For any fixed
positive continuous weight let $\epsilon=(\min w/\max w)^6>0$.
Each selected link has conditional density at least $\epsilon$
against Haar, since it occurs in six factors. Split each independent
conditional law as $\epsilon\,\nu+(1-\epsilon)\mu_i$, using group
Haar for $\nu$ here. Whenever any factor in a path is Haar, its
product with all the other independent factors is Haar. Thus the
joint law of the four raw holonomies is within $4(1-\epsilon)^m$ in
total variation of four independent Haar variables, also conditionally.
This holds as the sides grow for the fixed weight $w_p$ that fails
both seeds. In particular, applying the Wilson **four-coordinate**
formula to the raw holonomies of this model would give the same
limiting angle signal. Its own log interaction has the extra modes
seen on $\mathcal R$.

## 6. The missing harmonic appears after one exact spin integral

**PROVED.** For the bare Wilson action the same test on the columns
of the Boltzmann weight gives zero. More generally,
if $F=c+P$ with $P$ any nonzero odd polynomial, the even part of
$e^F$ is $e^c\cosh P$. It is nonconstant, so the centered columns
of the **weight** contain an even block. For each loop rotation its
two axes give a zero-weight vector that it fixes.

There is an obstruction within logarithmic interactions as well.
Integrate the middle spin of two Wilson bonds at coupling $b>0$,
retaining the outer spins as variables. After rotations, the exact effective log
interaction of the outer endpoints is
$$
 F_2(t)=\log Z(b\sqrt{2+2t}),\qquad
 Z(s)=\int_{-1}^1 e^{s x}\,d\nu(x),\qquad t=u\cdot v .
$$
Here $x$ is the real coordinate, with the same Haar marginal
$\nu$ as above. Its degree-two coefficient is strictly negative.
To prove it, put $A(s)=(\log Z)'(s)$. Integration by parts of
$e^{s x}(1-x^2)^{3/2}$ on $[-1,1]$ gives
$A(s)/s=(1-\mathbb E_s x^2)/3$. Pairing the signs of $x$ shows that
$d\mathbb E_s x^2/ds$ equals the covariance of $|x|^2$ and
$|x|\tanh(s|x|)$ under the tilted absolute-value law. For $s>0$
both functions are strictly increasing. Their covariance is positive
by the double-integral formula with two independent draws. Thus
$F_2'(t)=b^2 A(s)/s$ is strictly decreasing and $F_2''(t)<0$ on the
interior. The even Taylor series for $Z$ gives smoothness at $t=-1$.
Since $U_2(t)=4t^2-1$,
$$
 [(1-t^2)^{5/2}]''=5(1-t^2)^{1/2}U_2(t).
$$
Two integrations by parts give
$$
 \int F_2 U_2\,d\nu=\frac{2}{5\pi}\int_{-1}^1
       (1-t^2)^{5/2}F_2''(t)\,dt<0 .
$$
The endpoint terms vanish.
The sphere-tilt concavity itself is prior work.
[Earlier concavity proof, Theorem 1, Step 1](gap-band-tool-neon.md)

This two-bond integral occurs in the pinned Wilson slab. At a
temporal spin, fix four of its six transported neighbours in
opposite pairs and leave the two other neighbours free. The four
fixed fields cancel. Choose the two free neighbours on opposite
sides of the site so they have no direct bond. Their other incident
bonds add only one-site terms when the rest is pinned. Centering in
both variables removes these terms. At this pin each rotation has
zero least displacement on the centered columns of the central
two-bond kernel. The degree-two projection remains nonzero on a
neighbourhood of the pin by continuity. Exact cancellation
itself is only a special pin. This rules out propagation by demanding
absence of every nonconstant even mode after each such integration.

## 7. Which data can be held close at the transition

**PROVED.** Fix $b>0,d\ge1$ as in §3. At its fixed transition
the same sequence $w_p$ satisfies all three limits below. All
norms of a one-face function use probability Haar measure.

- $\log w_p\to bx$ in $L^r$ for every finite $r\ge1$.
- $w_p\to e^{bx}$ and $w_p^{-1}\to e^{-bx}$ in $L^r$ for $1\le r<2$.
  Their $L^2$ distances stay bounded away from zero.
- On each fixed finite set of unpinned faces of $\mathbb Z^4$, the
  joint link law converges in total variation to the Wilson law
  with free boundary.

For the log estimate use the Haar density in §3 with $pr$ in place
of $p$. It gives $\|\psi_p\|_r=O_r(p^{-3/(2r)})$. Since
$J_p\le2\log p$ and $a_p=O_d(p^{-3/2})$, the result follows.

For the two other limits we need the location of the kink to a
bounded error. Put $Q=(3/4)\log(p\log p)$ and let $P(w)$ be the
pressure per site with weight $w$. For the original narrow well,
row 1921, (4) and (7), gives
$$
 P(e^{Q\phi_p})\le3\log21,\qquad
 H_p(s):=\int(e^{s\phi_p}-1)d\nu\le20 e^s/(ps)^{3/2}\quad(s\ge1).
$$
Since $V_p\le\phi_p+a_p$, this gives $0\le f(Q)\le C_1(b,d)$
for large $p$. To bound $f(J)$ below at $1\le J\le2\log p$, use the
tree from §3 with radius $r=1/(80\sqrt{pJ})$. On it
$J\phi_p\ge J-1/1600$ by Bernoulli, the negative cap costs at most
$J(1600pJ)^{-p}$, and the projection costs at most $Ja_p$. The
one-link Haar mass is at least $c(pJ)^{-3/2}$. Thus
$f(J)\ge6J-(9/2)\log(pJ)-C_2$ for a fixed $C_2$ and large $p$.
At $Q+C$ this is at least $6C-C_2-(9/2)\log2$ for every fixed
$C>0$ once $p$ is large enough. Jensen gives $f(Q-C)\ge0$.
The secants from $Q-C$ to $Q$ and from $Q$ to $Q+C$ now give
$f'_+(Q-C)<3/16$ and $f'_-(Q+C)>3/8$ if $C$ is chosen sufficiently
large. By (8),
$$
                         J_p=Q+O_{b,d}(1).                                \tag{15}
$$
This extends row 1921's location bound to the odd, projected log
weight. [Pressure and Haar bounds](gap-middle-number-astra62.md) ·
[Check of (4) and (7)](gap-middle-number-astra62-check-opus.md)

Write $J=J_p$ and $g(x)=e^{J\phi_p(x)}-1+e^{J\phi_p(-x)}-1$.
Then $|e^{J\psi_p}-1|\le g$. For $z\ge0$ and $r\ge1$,
$(e^z-1)^r\le e^{rz}-1$, by $(1+t)^r\ge1+t^r$.
Thus $\|g\|_r^r\le2^r H_p(rJ)\to0$ for $r<2$ by (15).
The background $e^{bx-JP_d\psi_p}$ tends uniformly to $e^{bx}$.
At $r=2$ use the cap $1-(1+x)/2\le1/(2pJ)$. Its Haar mass is at
least a fixed multiple of $(pJ)^{-3/2}$ by the sphere density, and
$JV_p\ge J-1$ there for large $p$. By (15),
$e^{2J}(pJ)^{-3/2}$ is bounded below by a positive constant.
This proves the claimed $L^2$ lower bound. Reflection $x\mapsto-x$
gives the corresponding statements for the reciprocals.

For the last limit put $v_1=\|g\|_1,\ v_\infty=\|g\|_\infty$.
The bound on $H_p(J)$ and $e^J-1\le v_\infty\le2e^J$ give
$\sqrt{v_1/v_\infty}\to0$ and $\sqrt{v_1v_\infty}=O_{b,d}(1)$.
For any nonempty subset of $s$ faces in the free box, row 1924's
Lemma FREE gives at least $(s+1)/2$ faces whose marked links
integrate successively against Haar. Bounding the other factors
by $v_\infty$ yields
$$
 \int\prod_{i=1}^s g(x_i)\,dU
       \le \sqrt{v_1/v_\infty}\,(v_1v_\infty)^{s/2}.
$$
Expand the finite product of $e^{J\psi_p}=1+(e^{J\psi_p}-1)$.
The sum of absolute integrals of all nonempty terms tends to zero,
also after multiplying by the bounded background on every face.
The background product converges uniformly to the Wilson product.
Thus the densities converge in $L^1$ before normalization. The
limiting normalizing constant is positive, which proves total
variation convergence. This uses only the proved free-box counting
lemma. No periodic boundary identification is made in this limit.
[Lemma FREE and Corollary FREE-f](gap-middle-arch-fable.md)

**PROVED, scope of the obstruction.** Consider implications on
positive-type, strictly positive, increasing analytic SU(2)
plaquette weights. Permit as hypotheses the sign test (3), the
identity $w(x)w(-x)=1$, exact values of finitely many **log**
character coefficients, and any open conditions at Wilson in
the norm topologies or free-box laws just specified, taken finitely
many at a time.
No such implication that accepts $e^{bx}$ can guarantee either
finite-volume seed on sufficiently large admissible lattice sides,
even when the physical side can be chosen after the tests pass.
For large $p$ all the hypotheses hold at the same $w_p$.
Equations (9) and (13) exclude both seeds on their respective ranges. Along a prescribed list of positive couplings
one may choose $p$ anew at each cutoff, after the finite tests and
their tolerances are fixed. This last construction compares
actions at the same sizes. The release calibration pertains to
the actual Wilson action.

## Summary

**PROVED.** The commutator of two pinned loop transports displaces
every active mode of a Wilson log bond almost surely. Each of the
three named twins has zero least displacement. On a fixed angle
rectangle the displacement exceeds $1/2$ with cutoff-independent
positive probability on both Wilson tori. This sharper test singles
out precisely the fundamental log interaction. Integrating even
one spin in a two-bond chain creates a nonzero even mode.

**PROVED.** At one first-order transition the comparison action
passes the sign test, matches the finite log coefficients exactly,
and lies inside any prescribed open Wilson tests in §7 once $p$ is
large enough. On that **one weight** the cubic threshold
fails at every $N\ge3,\ q\ge256$. Neutral purity is strictly below
$2/3$ on every $4\mid m,\ m\ge2^{70}$. The neutral bound also holds
for the original TWIN at its transition.

**ARGUED.** The angle window identifies the microscopic Wilson
interaction at physical loop size. It gives no bound on the
difference of elementary action densities needed in the cubic
defect, or on the excited neutral trace of Wilson. Both Wilson
entries and the middle band remain open. All new proofs here are
by hand. No numerical calculation or new Lean check enters them.
This is research text and grants no status.

RESULT: Three-twin separation for the 4D SU(2) Wilson measure. A positive-type SU(2) family passes the qualitative separation, exactly matches any finite set of Wilson log modes, and fails both seed thresholds at one fixed coexistence weight. The quantitative angle test characterizes the fundamental log weight. Neither (PUR-io) nor (CUB-SEED) is proved for Wilson.
