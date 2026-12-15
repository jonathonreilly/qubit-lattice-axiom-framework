# Filling the first residual before taking its norm

OpenAI Codex adversarial worker, 15 December 2026. A conditional Wilson estimate. The gain over [mixed12](mixed12.md) comes from replacing the previous *coefficient* by a signed field sum and testing that field once more. In particular the argument does not prove extra decay of an arbitrary smooth field average on its own.

## Inputs and result

Use the normalized isotropic four-dimensional Wilson $SU(2)$ law of [chain12](chain12.md), with its lattice tree, $k=12$ and the same pair of packets. Assume the following bound in the law being tested on the patch, for each coordinate rectangle of sides $u,v$ used below, including elementary faces:
$$
           \|1-U_{u,v}\|_{128}\le C\sqrt{uv}/\lambda,
                        \qquad \lambda=\sqrt\beta .              \tag{F13.1}
$$
A fixed constant $C$ suffices. The largest lengths needed are a fixed multiple of $R$. Require the local link integration identities of [signed11](signed11.md) for all the finite tests below. These identities use only the local Wilson factors, so pass also to weak limits at fixed parameters on patches with no wrapping. Every derivative and coefficient is a bounded continuous function there. No rate of convergence in volume at varying coupling is assumed.

For fixed $0<e<1/14$, dyadic $m$ sufficiently large and $\lambda\ge m^{3/2+e}$, let $R$ be $m^{5/4}$ rounded up dyadically. Use the patch of chain12 with a fixed number of steps $N=14$ and ample margin for two expansions, e.g. radius $(100N+1000)R$ and outer grid larger by a fixed dyadic factor. Work with no probability cutoff. The two bounded marks have a positive connected covariance bounded below by a constant at separation at least $m$. Thus if (F13.1) holds for any given seed parameters in a local thermodynamic limit satisfying (L9.1) of [local9](local9.md), uniformly in those parameters, every such passing seed at sufficiently large $n$ satisfies $\beta\le C_\epsilon n^{3+\epsilon}$ for each $\epsilon>0$. As in chain12, choose $2e<\epsilon$ and the first dyadic $m\ge An$ with fixed $A$ sufficiently large. This implication does not import (F13.1) on a finite torus from a differently normalized measure.

All $\lesssim$ signs allow fixed powers of $\log(2m)$. We use fixed-order Hölder throughout. Products have at most 20 random factors when the planar and path estimates below are used as units. Norms through order 32 on these units suffice, using at most order 64 for their proofs by products of two deviations, with (F13.1) leaving room to spare.

## Original expansion

Use $K,w,s_x,a_x,F,X,Y$ of chain12. Write $Q_x=\langle q_x,F\rangle$ for any singleton residual from that proof, a signed field average on scale $R$ with coefficients $O(R^{-4})$ and first differences $O(R^{-5})$. Here $Q_x$ is a scalar, distinct from a plaquette holonomy. The rectangle sorting and aligned planar proof of [stokes11](stokes11.md) give
$$
 \|a_x\|_p\lesssim s_x/\lambda,\qquad
 \left\|\sum_{v\in S} F_{ij}(v)\right\|_p\lesssim t+t^2/\lambda
     \lesssim t,\qquad
 \|Q_x\|_p\lesssim R^{-1},\qquad p\le32 .                       \tag{F13.2}
$$
Here $S$ is any aligned planar square of dyadic side $t\lesssim R$. Indeed sorting paths in a side-$t$ cell costs $O(t/\lambda)$ in all needed norms by (F13.1). Each internal square correction in scaled field units has norm $O(t^2/\lambda)$ by Hölder. The areas add at each level. The last bound follows by successive means in the plane as in (S11.1), without a maximum over centers.

In both expansions below every continuing transport insertion at $y$ costs $s_y/\lambda$ in Hölder. Summing it after a kernel costs $\lesssim D=R/\lambda$ by $\sup K*s\lesssim R$. This notation means a bound by $D$ up to logs. Thus the original chain at depth $j\ge1$ has total absolute coefficient norm after summation at most
$$
                       \lesssim (m^3/\lambda)D^{j-1}.
$$
The proof of chain12 goes through using this bound instead of $T\delta^{j-1}$ and $D$ instead of $\delta$. To be explicit, a removed intermediate site with weight $s_y/\lambda$ still costs $D$ by the two-kernel inequality of (C12.3). For the packet frame term use (M12.5) of mixed12, replacing $a$ by $Cs/\lambda$ and the pointwise cutoff by Hölder on the product. The same weighted convolution proof applies since $\sup K*s\lesssim R$. There are no cutoff derivatives. The costs external to the initial chain are bounded by
$$
 m^2(m/R)^{12}+m^3/\lambda^2+m/\lambda .
$$
At the singleton steps the real parts, local packet derivative, packet frame derivative, last coefficient derivative and the two earlier coefficient derivatives cost in total at most, up to logs,
$$
 m^3 R/\lambda^3+ m/\lambda +m^3/\lambda^2
            +m^3/\lambda^2 +m^3/\lambda^2 + m^3R/\lambda^3 .
$$
For the last term use the inflated seam bound following (M12.5). The terminal cost is $\lesssim (m^3/\lambda)D^{N-1}$. Residuals at depths $j\ge2$ cost $\lesssim m^3 D/(\lambda R)=m^3/\lambda^2$. The only unresolved expression at this point is a sum with deterministic coefficients $O(w(x))$, bounded multiplicity and summands
$$
                            \mathbb E[Y B_x Q_x].                 \tag{F13.3}
$$
Here $B_x$ is a component of one of the two signed transport coefficients in (W11.4).

## Deterministic fillings and linearization

For these coefficients there are deterministic bounded signed color coefficients $c_{xv}$, allowing repeated faces in a list $L_x$, with
$$
       B_x=\lambda^{-1}\sum_{v\in L_x} c_{xv}\cdot F_v+E_x,
                  \qquad \|E_x\|_p\lesssim s_x^2/\lambda^2 ,
                     \quad p\le 16 .                            \tag{F13.4}
$$
The list consists of at most logarithmically many up to fixed powers of the logarithm planar rectangles in the side-$O(s_x)$ neighborhood, counting all elementary faces of each rectangle. We justify the choice of frames and the error.

Linearize the bounded words in (W11.4) around identity, retaining imaginary deviations, with quadratic error by Hölder and the unit quaternion real-part identity. For one local edge compare the two forward paths from their smallest common cell corner to its head, one via its tail and one via the tree. Sort each monotone list of coordinate segments to the same canonical path. Every intermediate path stays in the common cell. Every swap gives one rectangular boundary with possible sign rooted by the preceding path. There are $O(\log^2(2m))$ swaps and each rectangle costs $O(s_x/\lambda)$ in norm. To first order their imaginary parts add, with error $\lesssim s_x^2/\lambda^2$. The frame at a rectangle corner may be changed to its tree frame at the same cost for this first-order estimate. Indeed after removing the common prefix, the discrepancy loop sorts at cost $O(s_x/\lambda)$ since the sum of square roots of segment lengths of either path is $O(\sqrt{s_x})$, and conjugation acts on the deviation only. Corner changes around a boundary add only a bounded number of segments.

To fill a nonaligned rectangle, subdivide its basepoint set by the planar dyadic grid of that common cell. Recurse on the intersections until reaching full aligned squares. At scale $t$ only $O(1+s_x/t)$ partial cells and their boundedly many children occur, by perimeter counting. Each split at the two midlines is the same boundary cancellation as in stokes11, also for unequal widths or heights by the same side words, omitting empty children. Product errors per parent cost $O(t^2/\lambda^2)$ in unscaled units. Moving a child's boundary into its tree frame costs at most $O(s_x t/\lambda^2)$ by the same path comparison. Both errors sum to $\lesssim s_x^2/\lambda^2$. Fill full aligned squares by the signed version of (F13.2), whose error relative to the imaginary boundary in unscaled units is $\lesssim t^2/\lambda^2$. This proves (F13.4). Terms already involving a rooted face could instead use that face directly.

Define the nonnegative incidence weight
$$
 P(v)=\sum_x w(x)\#\{v\text{ in } L_x\}.
$$
It satisfies
$$
           \sum_v P(v)\lesssim m^4,\qquad \sup K*P\lesssim m^2. \tag{F13.5}
$$
Indeed $\sum w s^2\lesssim m^4$ by (T12.2) and $s_x\le C(m+|x|)$, summing shells against $w$. For a shell of radius $d$ about the convolution center $u$, group the originating $x$ with $|x-u|\asymp d$ (including the origin in the first shell). For $s_x\ll d$ the list contributes $O(s_x^2 d^{-3})$ up to logs. When $d\ge m$ use the global first bound, and for $d<m$ use $w\le 1/m$, $s_x\lesssim d$ in this group and $O(d^4)$ sites. For $s_x\gtrsim d$ the kernel sums to a constant on each planar rectangle. Within distance $O(s)$ of $u$, the number of $x$ with $s_x=s$ is $O(s^3)$ by the seam count. Their weight is $O(1/m)$ for $s=O(m)$ and $O(m^5/s^6)$ for $s\gg m$ by the grid offset. Sum over dyadic scales. This proves (F13.5).

The error $E_x$ paired with $Q_x$ costs $\lesssim m^4/(\lambda^2R)$. We retain the signs on the remaining elementary fields $F_v$.

## The new singleton chain

Apply the singleton Ward and cube expansion to each $F_v$ in (F13.4) with multiplier $YQ_x$. Continue exactly as in chain12, retaining this multiplier and differentiating it at every step. The starting weight in absolute value is bounded by $P(v)/\lambda$. At step $j$ with $j$ subsequent transport factors ($j=0$ initially), the last location is denoted by $y$, with $y=v$ for $j=0$. Costs below omit factors $D^j$ or lesser nonnegative powers of $D$ for bounds involving retained factors. All constants include fixed multiplicities. Where $Q_x$ varies with $x$, upper bounds on its individual norms or derivative norms are taken uniformly in $x$ **before** summing into $P$.

The new smooth residual, real-part remainder and unexpanded terminal ($j=N$) now cost respectively
$$
         \lesssim m^4/(\lambda R^2),\qquad
         \lesssim m^4/\lambda^3,\qquad
         \lesssim m^4 D^N/(\lambda R).
$$
In particular both residual factors were bounded in the same Wilson law by Hölder. The local part of the packet derivative costs $\lesssim m^4/(\lambda R m^2)$. The local part of the $Q_x$ derivative costs $\lesssim m^4/(\lambda R^4)$, since the coefficient supremum is $O(R^{-4})$, $\|db_y\|_1\lesssim1$ and the error against a bounded coefficient costs at most $\lesssim\sum_z K(z-y)s_z/\lambda\lesssim D$, as for the packet. All these local bounds include the Ward factor $1/\lambda$ in front of the derivative.

For the derivative of a transport coefficient there is nothing at $j=0$. The derivative of the last factor at a later step has the same-color zero, giving cost $\lesssim m^4/(\lambda^2 R)$ by (W11.7). For an earlier factor at $i$ retain $v,i,y$, removing all other factors as in (C12.3). Its cost is bounded by
$$
 \frac{C}{\lambda^3 R}\sum_{v,i,y}P(v)K(i-v)K(y-i)s_y H_i(y)
                    \lesssim m^4/\lambda^3
$$
up to logs by the uniform bound $\sum_{i,y}K(i-v)K(y-i)s_y H_i(y)\lesssim R$ proved in the reserve after (M12.5). The three inverse powers of $\lambda$ are the linearization, derivative and retained last transport. There is no derivative on the deterministic filling itself.

### Frame derivatives

For a path edge $u$ define $S_g(u)$ to be the sum of the deterministic coefficients $g(z)$ times the signed rooted field $F_z$ over basepoints whose paths traverse $u$, component by component. For the packet and residual,
$$
 \sum_u\|S_f(u)\|_p\lesssim m^2+mR,\qquad
 \sum_u\sup_x\|S_{q_x}(u)\|_p\lesssim1,\qquad p\le16 .           \tag{F13.6}
$$
To see this, for each generation of child side $t$ decompose the sum according to the child cells whose entrance segment uses $u$. Each full child contributes for $O(t)$ edges. A path uses an edge at most once. For a test of size $O(A)$ with coefficient bound $B$ and first differences $O(B/A)$, the restricted signed sum on one child of side $t\le A$ costs $\lesssim B t^3$ by the same aligned planar proof as (F13.2): there are $t^2$ transverse planes, a leading square of cost $O(t)$ per plane, and mean corrections at finer side $h$ with coefficients $O(B h/A)$ on $O((t/h)^2)$ squares. For $t\ge A$ partition into aligned side-$A$ cells meeting the support. Thus with $A=m$, $B=O(m^{-2})$ the packet costs $\lesssim m^2$ per smaller generation after counting $O((m/t)^4)$ children. Larger generations cost $\lesssim tm$. For $A=R$, $B=O(R^{-4})$, count all children in the whole patch to cover every $x$ simultaneously, giving the second assertion. Constant-factor enlargements are harmless.

By (W11.2) the frame derivative against $g$ is a sum of commutators with these signed sums, weighted by $O(K(y-u))$. For fixed $u$, summing the chain including this kernel costs $\lesssim m^2 D^j/\lambda$ by (F13.5) and $\sup K*s\lesssim R$ successively starting with $v$. The Ward prefactor is still needed. By (F13.6) the two frame terms therefore cost
$$
          \lesssim \frac{m^2(m^2+mR)}{\lambda^2 R},
                \qquad \lesssim \frac{m^2}{\lambda^2}.
$$
Summing absolute individual fields before forming the descendant sums would lose a power of the scale.

## Conclusion and tests

All costs are $\lesssim m^{-e}$ at the stated scales. The integrating factor for the characteristic equation and independent color averages on the same field as in chain12 give the claim. At zero slack the new double residual and the $m^3/\lambda^2$ terms remain of order one in these estimates. Crossing below this threshold requires additional cancellation, in particular in the quadratic terms produced by differentiating a multiplier or expanding a cube. Even this bound is far from the physical regime of interest. There is no proof of matching or a physical lower spectral edge here.

The [finite checks](fill13.py) exercise the powers, planar recursion counts, offspring sums and negative controls. In the linear massless exact-form control the transport errors vanish already in the first equation. The common multiplier here is differentiated in the original normalized law. Independent copies would cost up to their number times the characteristic error, while repeated insertions in this calculation share a sample and incur the derivative terms above.
