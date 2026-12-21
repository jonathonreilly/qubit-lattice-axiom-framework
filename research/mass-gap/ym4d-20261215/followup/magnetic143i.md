# MG143i. A mean-square comparison for entire arrays of magnetic readings

21 December 2026 UTC. Working proof on [RB143i](blocking143i.md) and [GL143i](gaussian143i.md). This strengthens the local comparison for the explicit thermal bound. Independent checking open.

## 1. Statement

Use GL143i's notation, Wilson SU(2) and probability Haar. A tile side $q$ may be rounded **up** to a multiple of any fixed integer in that proof. Let $P$ be the coarse side, $V=P^4$, $q\mid P$, with $P\ge4q$. Let the coarse field have any changed probability of relative entropy $o(V)$ against the exact stopped law. Gauge on the separate axial trees of GL143i §2. For each base site use the three oriented spatial faces $23,31,12$ (negate the imaginary part for the reverse face). Transport their rescaled imaginary parts to a chosen spatial anchor at that time, by paths of at most $3A$ steps. Here $A$ is fixed, and the paths and faces under comparison must be internal to their tile. Call the array in the tree gauge $U$. Each entry has three real colors. Clip each color **vector** by metric projection on the radius-$M$ ball, writing the result as $U^M$.

Let $G$ be the centered three-color periodic Gaussian curl on side $P$ of [GL143i (5)](gaussian143i.md) for this instance, restricted to these magnetic entries, with **no** transports. There is a coupling with
$$
       V^{-1}\mathbb E\|U^M-G\|^2
              \ \le\ o_{A,M}(1)+\epsilon(M),\quad
                      \epsilon(M)\longrightarrow0 .                  \tag{1}
$$
The norm sums over the selected entries, each used at most once. First let $\beta\to\infty$ with the fixed margin of RB143i. One may restrict further to any fixed positive density of entries with the corresponding density loss. The anchor frames will be randomized in the application. The tree used to prove (1) need not be measurable from a single slab.

## 2. Entropy comparison in the charts

Under both probabilities classify tiles as in GL143i §3. Keep the axial logarithms $A_e$ of the good tiles. On each bad tile insert an independent draw from that tile's open Gaussian with exponent $Q$. Write $Z$ for this array of real free edge coordinates and $\Gamma$ for the product of all the open Gaussians. Under the reference output law, for any specified subset $J$ of bad tiles the subprobability of $Z$ with exactly that subset is bounded as a measure by
$$
       e^{o(V)}\,\left(e^{-d b t^2}/J_q\right)^{|J|}\Gamma .            \tag{2}
$$
Indeed use precisely the good-tile upper integral before (6) of GL143i, keeping arbitrary nonnegative tests of the good coordinates and fresh bad coordinates. All discarded crossing links have Haar mass one, the retained good densities are bounded above by their Gaussian integrands times $e^{o(V)}$, and the internal bad charge is paid before their integrals are dropped. Divide by the lower normalizer in §4 there. The cost $o(V)$ is uniform over subsets. Since $b t^2\gg q^4\log b$, summing also after multiplication by $e^{q^4|J|}$ costs only $e^{o(V)}$.

Data processing gives entropy $o(V)$ for the changed augmented observation against the reference one. The entropy inequality applied to $q^4|J|$ gives $q^4 E|J|=o(V)$ under the changed law. Also the changed law of $Z$ has relative entropy $o(V)$ against $\Gamma$, by the upper density bound after summing (2). No lower density bound on any flag event enters.

We recall a finite Gaussian coupling argument to specify the quantitative implication used here. In standard normal coordinates a law $\xi$ of finite entropy against $\gamma$ can be coupled with squared distance at most $2D(\xi\Vert\gamma)$. In one dimension use the increasing transport $T$ from the standard normal. For smooth positive target density the change of variables and Gaussian integration by parts give
$$
 D(\xi\Vert\gamma)
    = E_\gamma\left[\tfrac12(T-x)^2+T'-1-\log T'\right].
$$
One can first take smooth relative densities constant and positive off a compact set, bounded above and below. Their quantiles have linear growth and the formula follows by truncating the integral. To approximate, clip the relative density to $[1/j,j]$, set it to one outside $[-j,j]$, normalize and smooth the compact perturbation by convolution, normalizing again. Dominated convergence for the entropy integrand, then weak compactness of the couplings and lower semicontinuity of cost give the inequality. For vectors draw successive conditional quantiles using fresh independent normal coordinates and sum the entropy chain. Quantiles are measurable via rational thresholds.

Whiten the open Gaussian coordinates and apply this argument. The map back to **curls** has operator norm at most $1/\sqrt a$ by GL143i §2. Thus the open additive curls of $Z$ are coupled with those of $\Gamma$ with total squared error $o(V)$ in expectation. On good tiles the transported $U$ differ from those additive curls by $O_A(\sqrt b\,q^2 t^2)=o(1)$ per entry, by the product expansion in GL143i §3 including the path and its inverse. Clipping is nonexpansive. On bad tiles compare clipped vectors at squared cost at most $4M^2$ per face, and use the bad volume estimate. This proves the corresponding comparison with the clipped open Gaussian.

## 3. Open to periodic in one coupling

Embed the open curls by zero on all missing faces on side $P$. For the periodic law first truncate the rows at $w$ as in GL143i. As in its §5 the direct sum of the open curl spaces and the periodic curl space have a common subspace of codimension $O(Vw/q)$ in both where their quadratic forms agree. Explicitly, set to zero potential columns touching cuts or crossing them, take the image, then require vanishing of the omitted periodic rows. The number of discarded columns and extra row constraints gives the codimension bound. Every retained row uses only internal faces, and the direct terms agree.

On either space the inverse covariance-form construction gives the covariance on the common subspace plus a positive semidefinite remainder of rank at most the codimension. In whitened coordinates this is orthogonal projection and its complement. The covariance bound is $1/a$. Couple by taking the same Gaussian on the common subspace and adding separate independent remainders. The expected squared cost is $O(Vw/q)$. Removing the truncation changes the periodic covariance by $o(1)$ in operator norm. Its positive square root also changes by $o(1)$ there by uniform polynomial approximation on a fixed compact interval, so using the same standard normals costs $o(V)$. Join the couplings by conditioning on the intermediate variables. Finally remove clipping from the periodic Gaussian using its uniformly bounded one-site variances, with mean squared tail tending uniformly to zero. This gives (1).

## 4. Frames and noise

The measured output at a spatial patch consists of its transported entries **in the original field**, clipped as above and then all rotated by one independent uniform adjoint rotation at its anchor. Use a different rotation for each patch and each observed time. Conditional on the field the genuine transport and the tree-gauge transport differ by exactly one rotation at that anchor. Hence this array has exactly the distribution of $U^M$ with independent rotations, also independent of the coupling in (1). The construction of the measured output uses no tree information outside the patch. Fresh independent normal noises of variance $\sigma^2>0$ per real coordinate can be added after rotation. All draws can be made independently on disjoint input time slabs by RB143i §4.

Here is the entropy continuity estimate used with (1). All entropies of real vectors below are differential entropies, with natural logarithms. Suppose a real $N$-vector $X$ is coupled to a centered Gaussian $Y$ with covariance bounded by $C I$ and $E\|X-Y\|^2\le N e$. For independent noise $Z_\sigma$ of covariance $\sigma^2 I$ and Gaussian law,
$$
  \left|h(X+Z_\sigma)-h(Y+Z_\sigma)\right|
               \le N C_{C,\sigma}(\sqrt e+e).                       \tag{3}
$$
By conditioning on the coupling and projecting, the divergence of the first law against the second is at most $N e/(2\sigma^2)$, the average cost of the two shifted noise laws. The difference of cross entropies against the second law costs at most $N(2\sqrt{C e}+e)/(2\sigma^2)$ by expanding its quadratic log density. This proves (3). All these entropies are finite by the noise and second moments.

For a lower on the measured entropy one can condition on the independent rotations in the tree-gauge realization and undo them, since noise is isotropic. For an upper, discretize each rotation to operator accuracy $\delta$ using a net of size at most $(C_0/\delta)^9$ by gridding its nine entries. Condition on the net indices, undo the representatives and pay their discrete entropy. The remaining rotations have distance at most $\delta$ from identity. They add $O_C(\delta^2)$ to the mean squared error per coordinate up to a constant factor, using the Gaussian second moment. Conditioning on the indices leaves the unrotated coupling law unchanged. Thus (3) applies in both directions with an extra upper price of $9\log(C_0/\delta)$ per patch and $O_{C,\sigma}(\delta+\delta^2)$ per coordinate. At fixed $\sigma$ first take the patch volume large at fixed $\delta$, then $\delta\downarrow0$. This step is necessary since independently rotating **each plaquette** would lose the linear magnetic information.
