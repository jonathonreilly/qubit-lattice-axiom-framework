# CO210b. Conditional correlations of complete spatial colors at large coupling

26 December 2026 UTC. Working obstruction on the supplied isotropic pure four-dimensional Wilson SU(2) model. This tests a proposed way to prove the return deficit of [SD209b (1)](schedules209b.md). It does **not** rule out that deficit.

## 1. Which comparison fails

Use probability Haar, cost $\beta h_p=\beta(1-\operatorname{Tr}U_p/2)$, finite spatial torus of side $s$, infinite stationary time. The row chain is the one from the full positive transfer including both spatial halves and temporal Haar, divided by its actual top eigenvalue and conjugated by its positive ground state. Retain the temporal links in the path law.

Partition **all** spatial columns into nonempty classes $A_i$ so two different columns in a class never share a spatial plaquette. The partition is deterministic, with arbitrarily many classes and no periodic coloring requirement. For $i\ne j$ condition on $F_{ij}$, all variables outside those two classes including temporal links. Let $M_{ij}$ be the maximal correlation of the two entire classes in this conditional law, the norm between their centered function spaces, and $M_{ii}=0$. Then for every $\epsilon>0$,
$$
       \lambda_{\max}(M)\ \ge\ 2-\epsilon                      \tag{1}
$$
almost surely for all $s\ge s_0(\epsilon)$ and $\beta\ge\beta_0(\epsilon)$, uniformly in the partition. This also holds for the matrix of entrywise means and of essential suprema. At a fixed finite side each $M_{ij}$ is constant almost surely. In fact its definition is measurable by a countable dense family of cylinder tests, and invariant under simultaneous time shift by equivariance of conditional laws. The finite-side row chain mixes by the strictly positive continuous kernel on a compact space with bounded positive Perron function. Filling each transport layer independently given the rows preserves ergodicity. There are finitely many pairs at this side.

Jonathan Leake and Shayan Oveis Gharan, [Theorems 1.3–1.4, printed p. 3 and §5.2 pp. 23–24](https://arxiv.org/pdf/2510.06549v3#page=5), treat connected finite partite complexes. At a codimension-two pin their bipartite walk has off-diagonal blocks the two conditional expectations, so its second eigenvalue is the centered norm. They maximize over pins in each entry of the symmetric influence matrix. A largest eigenvalue at most $1-\eta$, $\eta>0$, gives a bound $(1-\eta)/[(k-1)\eta]$ for links of codimension $k\ge2$. Their construction rescales by the component Perron vector and uses the missing row mass for absorption. Even allowing asymmetric substochastic $W$ with $M_{ij}\le\sqrt{W_{ij}W_{ji}}$ would give $\lambda_{\max}(M)\le1$, by summing $2M_{ij}z_i z_j\le W_{ij}z_i^2+W_{ji}z_j^2$ over $i<j$ for nonnegative $z$. We test these hypotheses directly. No finite-complex theorem is assumed for continuous spins or infinite paths.

## 2. Local control without a uniform pin assumption

Use a fixed large contractible four-box, with an extra margin for all incident faces. At any face the unconditional expectation of $h_p$ is $O(\log(2+\beta)/\beta)$ uniformly in the side at $\beta\ge1$. Indeed on a time torus of length $n\ge4$ restricting each link to a chord cap of radius $\beta^{-1/2}$ around identity costs at most $C s^3n\log(2+\beta)$ in negative log probability under product Haar. Each plaquette chord is at most $4\beta^{-1/2}$ there and $h_p$ is half its square. Thus $-\log Z$ has that same upper order for the unnormalized action integral. Relative entropy against product Haar gives $\beta E\sum h_p\le-\log Z$. Translate in each orientation separately and take stationary time at fixed side.

For every pair of classes meeting the test support, simultaneously on the enlarged box, take
$$
              E[h_p\mid F_{ij}]\le r=\beta^{-7/8}.
$$
This event has probability tending to one by Markov and a union bound, since only boundedly many classes meet the fixed support. Fix one pair there. Write $E$ for the conditional expectation at this exterior and $\rho=M_{ij}$. If $\rho>1-\delta$ we will simply use Cauchy in (3) below. Otherwise, with fixed $0<\delta<1$, there is an exterior-dependent gauge in which every needed link has
$$
                     E|U-I|^2\le C_{\rm box,\delta}r .            \tag{2}
$$
Indeed a mixed spatial face has one active link of each class. Its chord is $|X-Y|$ where $X,Y$ are unit quaternions, each a single active link up to inversion and held isometries. Coordinatewise maximal correlation gives
$$
 E|X-Y|^2\ge |EX-EY|^2+(1-\rho)(\operatorname{Var}X+\operatorname{Var}Y).
$$
A spatial face with just one active link directly compares it with a held staple. Choose one such single or mixed face for each active link, enlarging the box first. Normalizing its mean gives a deterministic unit anchor with mean square error $O_\delta(r)$ by these bounds. Keep held links as their own anchors. Each anchor plaquette in the box is within $O_\delta(\sqrt r)$ of identity by the triangle inequality. Trivialize the anchors on a spanning tree. Every remaining anchor loop fills with boundedly many plaquettes in the contractible box. Multiplication and conjugation preserve chord distance, proving (2). All changes of variables are fixed given the exterior.

## 3. Signed scores and the absolute comparison

For real finitely supported coefficients $a,b$ on spatial links of the two respective classes in the inner box, set
$$
    (da)_{\mu\nu}(x)=a_\mu(x)+a_\nu(x+\hat\mu)-a_\mu(x+\hat\nu)-a_\nu(x).
$$
Extend by zero including all temporal components. We claim, for fixed box and unit coefficient vectors,
$$
 |\langle da,db\rangle|\le
             (\rho+\delta)\|da\|\|db\|+o_{\rm box,\delta}(1).       \tag{3}
$$
Only the case $\rho\le1-\delta$ needs work. In the gauge from (2) take left derivatives in a common unit imaginary quaternion direction with coefficients $a$ or $b$. For $H$ the action on all incident faces put $Z_a=D_aH/\sqrt\beta$. Conditional Haar integration by parts, first conditioning off the finite support, gives
$$
 Z_a\perp L^2(A_j),\qquad
 E Z_a Z_b=\beta^{-1}E D_aD_b H=\langle da,db\rangle+o(1)
$$
and the same second formula for equal arguments. The Hessian of each $h_p$ at identity is the product of the oriented sums, and (2) controls the error by smoothness. Also $E Z_a^4\le3\|D_a^2H/\beta\|_\infty E Z_a^2=O(1)$ by applying the same identity to $Z_a^3$. These statements use only finite action differences.

In conditional $L^2$, $Z_a$ is within $o(1)$ of the sum of a function of each class. To verify this with only (2), linearize the score in the ambient quaternion entries at identity. Its constant there vanishes, and its linear part is $L=f(A_i)+g(A_j)$ with held terms assigned to either summand. Taylor bounds give
$$
 E|Z_a-L|\le C\sqrt\beta\,r,\qquad E(f^2+g^2)\le C\beta r.
$$
Clip both summands to $[-m,m]$, $m=\beta^{1/8}$. Their sum $L_m$ has modulus at most $\min(2m,|L|)$ by oddness and the Lipschitz bound. Clipping occurs on a set $D$ of probability $O(\beta r/m^2)=o(1)$. On $D$ one has $|Z_a-L_m|\le2|Z_a|+|Z_a-L|$ and everywhere $|Z_a-L_m|\le |Z_a|+2m$. Hence
$$
 |Z_a-L_m|\le 2|Z_a|\mathbf1_{D\cup\{|Z_a|>2m\}}+\min(4m,|Z_a-L|).
$$
Its second moment tends to zero by the fourth moment and $m\sqrt\beta\,r=o(1)$. Center the sum. The estimates are uniform by finite support.

Write $P,Q$ for the two projections onto centered class spaces. Their sum of ranges is closed since $\rho<1$. Within it the vectors orthogonal to the second and first spaces respectively are $(1-Q)f$ and $(1-P)g$ for $f,g$ in the first and second. With $T=P|_{\operatorname{ran}Q}$ their inner product is
$$
 -\langle (1-TT^*)^{1/2}f,T(1-T^*T)^{1/2}g\rangle .
$$
Expand and commute through $T$ by polynomial approximation. The two outer square-root norms are exactly the residual norms. Project $Z_a,Z_b$ onto the sum. Orthogonality to the opposite space persists, their projection errors are $o(1)$, and $\|T\|=\rho$. This proves (3).

## 4. A transverse test and decision

Truncate a time-independent spatial wave $a(x)=(-1)^{x_1+x_2+x_3}(1,-1,0)$ to an inner box of side $L$ in all four directions. Let $a_i$ denote its restriction to class $i$ and $z_i=\|da_i\|$. In the interior the three spatial curls are $(4,2,-2)$ times the sign. A spatial face sees at most one link in each class, and each spatial link belongs to four spatial plaquettes. Temporal derivatives occur only at the ends. Hence
$$
 \|da\|^2=24L^4+O(L^3),\qquad \sum_i z_i^2=8L^4+O(L^3).
$$
By (3) the first quantity is at most $(1+\lambda_{\max}(M)+C_L\delta)\sum_i z_i^2+o_{L,\delta}(1)$. Choose $L$ large, then $\delta$ small, then $\beta$ large. The simultaneous exterior event has positive probability, proving (1) by ergodicity. No large-side limit precedes the uniform estimate.

This defeats even the entrywise mean version for the full raw conditional classes. The scores use an exterior frame. The absolute matrix loses the orientation signs, and the high wave is **not** an exhibited slow physical mode. A longitudinal alternating wave has zero bulk curl. No conclusion follows here about an estimate restricted to transferable, gauge-invariant low-frequency vectors, a changing spatial partition, or a direct inequality retaining the signs. Keep the complete projections, but test their *signed* cross terms on time-averaged slow vectors before taking individual norms. A uniform return loss at the cost in SD209b is still required, including arbitrarily long waits and the volume-first and refinement limits. No match or vacuum uniqueness follows.

[Finite checks](colors210b.py) concern the curl, clipping and angle identities only. Independent review open.
