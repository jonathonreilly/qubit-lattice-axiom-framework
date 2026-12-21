# GL143i. Local curvature law after stopping at weak coupling

21 December 2026 UTC. Working proof on the representation bounds in [RB143i](blocking143i.md). This step concerns actual normalized probability measures. In particular it allows signed terms in the representation. Independent verification open.

## 1. Statement and representation

Write $V=P^4$. Use the parameters of RB143i, $b\asymp\alpha\to\infty$, $w=\lceil\log^2 b\rceil$, $q=\lceil\log^5 b\rceil$. Request $q\mid P$, $P\ge 4q$. The letter $q$ here denotes a tile side. For a fixed oriented positive face type $i$ let
$$
             X_{x,i}=\exp(-b|\operatorname{Im} U_{x,i}|^2)
$$
with $U_{x,i}$ its holonomy. Take $f_x$ a translate of a fixed real bounded Lipschitz function of finitely many such readings at fixed offsets. Write $\nu$ for the output law and $\nu'$ for any probability with $D(\nu'\Vert\nu)=o(V)$. Then
$$
           V^{-1}\sum_x E_{\nu'} f_x = \mathbb E_{\mathcal G} f_0 + o(1).      \tag{1}
$$
On the right replace $\sqrt b\operatorname{Im} U$ by the three independent colors of the lattice Gaussian curl in §2. Its kinetic matrix can depend on the instance. Uniformity holds over the representations with the fixed constants of RB143i. No estimate on the variation distance of the entire torus is claimed.

Here is the precise input, from OpenAI's [History][H] lines 153–175, [PathActions][P] lines 25–44, 71–96, 126–174 and 197–230, [Activities][A] lines 70–85, 98–141 and [Masks][M] lines 33–42, 71–79, 145–169. Remove the common scalar $\exp(v V)$ throughout. The remaining nonnegative density against product probability Haar is
$$
                e^{-S(U)-E(U)}\,G(U).
$$
The path part $S$ is the average over signed coordinate permutations of the whole action described next, evaluated on the pulled field. Put $z_p$ equal to the chord from 1, so $z_p^2=2(1-\operatorname{ReTr}U_p/2)$. Include the direct term
$$
        b\sum_p \begin{cases}
                    a z_p^2/2 & z_p\le t,\\
                    d t z_p   & z_p>t .
                 \end{cases}                                            \tag{2}
$$
For every output face at base $x$ also include $b|\ell_{x,i}|^2/2$ when **every** chord at base $y$ is at most $t\exp(\operatorname{dist}_\infty(x,y)/\rho)$. The row $\ell$ sums real multiples of imaginary face parts transported to $x$ in the adjoint along prescribed paths. The sum of absolute coefficients weighted by $e^{\sigma(\text{path length}+4)}$ is at most $C$ per row. If $R(0)$ sums the coefficients by input and output face type, then
$$
                      aI+R(0)^*R(0)=I.                                \tag{3}
$$
The remaining path terms have two, three or four transported curvature slots with respective multipliers $1,b,b$. Their masks vanish unless every slot's face has chord at most $t$, since its visited vertices are in the footprint. Hence their combined absolute cost per site is at most
$$
                C'(H^\theta t^2+b t^3+b t^4)=o(1).                    \tag{4}
$$
The regular bound at derivative order zero and the mask give $|E|\le V\alpha^{-11/10}$. Sum the absolute forced bounds over labels, charging each to at least one site in its nonempty support. The result is at most $V e^{-H^{1/5}}$. Dropping all restrictions in the absolute subset sum and using $1+x\le e^x$ gives $|G|\le\exp(V e^{-H^{1/5}})$. With all faces good, $G=1$ since every nonempty term would require a flag. These inequalities require no lower bound on $G$ on any mixed configuration. Positivity of the density follows from the exact pushes. Terms (4), $E$ and the upper on $G$ cost only $o(V)$ in the upper bound and on the all-good lower trial set.

## 2. The Gaussian and the open tiles

Let $D$ be the additive forward curl on real edge fields, one color at a time. Linearizing the transported rows replaces each slot by its input face at the path displacement. Denote the resulting convolution by $R$. Write $S_g$ for the action on real two-cochains induced by a signed permutation $g$, including the shifted base and orientation on reversing an edge. Thus $D$ intertwines the corresponding actions on edges and faces. The kinetic operator and the covariance for one color are
$$
 \begin{split}
 K &= aI+\operatorname{avg}_g S_g^* R^* R S_g,\\
 \widehat{\mathcal G}(p)&=B(p)[B(p)^* K(p)B(p)]^{-1} B(p)^* .
 \end{split}                                                           \tag{5}
$$
Here $B(p)$ is any isometry onto the range of $D(p)$ at $p\ne0$ in the Brillouin zone. Equivalently this is the inverse quadratic form on the curl space, extended by zero. Use normalized Fourier measure. All symbols $K$ have uniformly bounded derivatives of every fixed order by the exponential budget. Also $aI\le K\le C_1 I$ and $K(0)=I$ by (3), since signed permutations at zero act by orthogonal matrices. At $p=0$ assign zero to the covariance. This convention agrees with periodic exact curls and does not remove a positive-measure set.

Tile all four axes by open boxes of $q^4$ vertices. Gauge an axial tree separately in each, rooted at one corner, following coordinates in order. Given the tree links this leaves all other links independent Haar in the reference integral, including crossing links, by left and right invariance. The dependence on tree values disappears by gauge invariance. There are
$$
               d_q=4(q-1)q^3-q^4+1
$$
free internal group variables per tile. Write them as $\exp(A_e/\sqrt b)$ with $A_e\in\mathbb R^3$, extending $A$ by zero on the tree. Let $D_q$ be the curl on internal faces. It is injective on these coordinates. In fact each non-tree link is recovered by the loop of its two root paths and that edge. Commuting the last step across the later coordinate segments uses at most $4q$ squares. The additive reconstruction sums their signed curls. In the group the chord is at most the corresponding sum of chords by conjugation invariance and the triangle inequality. Thus $\|A\|_2\le C q^3\|D_q A\|_2$ in the additive case. We use the same tree and low-rank boundary penalty idea as [TP65 §§1,4](pressure65.md), here without a periodic direction inside a tile.

Retain the direct term on every internal face. For the other squares of rows keep centers at distance at least $3w$ from the vertex boundary in original coordinates, and truncate paths to length at most $w$. Use this rule for each signed channel with its transformed centers. All retained input faces are internal. Write the Gaussian exponent as
$$
      Q(A)=\tfrac a2\|D_q A\|^2+
              \tfrac12\operatorname{avg}_g\sum_{\rm retained}
                       |(R_{\le w} S_g D_q A)_{x,i}|^2 ,
      \qquad
      J_q=c_b^{d_q}\int e^{-Q(A)}\,dA,\quad c_b=(2\pi^2 b^{3/2})^{-1}.
$$
The row notation uses the corresponding translated copy of the tile in each channel. The exponential chart of radius $\pi\sqrt b$ has Haar density $c_b\,\mathrm{sinc}^2(|A_e|/\sqrt b)$. By the tree bound and the convolution bound the matrix of $2Q$ has eigenvalues between $c q^{-6}$ and $C_2$. Here and below this matrix means $Q=A^*M A/2$. In particular $|\log J_q|\le C q^4\log b$, and the covariance of $D_q A$ under this Gaussian has norm at most $1/a$.

## 3. Upper bound including the large fields

Let $Z(h)$ be the integral of the scalar-removed density times $\exp(h\sum_x f_x)$, $|h|\le1$. Classify a tile as bad if **any internal** face has $z_p>t$. A bad tile costs at least $d b t^2$ by (2), with no duplication across tiles. Other direct costs and row squares there can be dropped. Bad crossing faces are allowed. On a good tile the retained row centers pass the whole exponential cutoff since $t\exp((3w-2)/\rho)>2$ for large $b$. This test includes exterior faces. Uniformly, removing longer paths from any retained square costs at most $C b e^{-\sigma w}$, using $|\operatorname{Im}U|\le1$ and the absolute row budget.

On each good tile $|A_e|\le C q\sqrt b\,t$ by the group tree estimate. Throughout this region the retained terms equal $Q$ up to $o(1)$ per site. In detail, for a product of at most $2w+4$ factors with log norms at most $u$, the error from its constant and linear terms is bounded by $C(w+1)^2u^2$ when $(w+1)u=o(1)$, by the product exponential series. Take $u=Cqt$. The linear terms along a transport and its inverse cancel. The errors after multiplying by $\sqrt b$ and then squaring the rescaled rows or chords are $O(b(w+1)^3 u^3)=o(1)$, with the sum over paths already bounded. For a direct chord use the matrix difference from identity with normalized Frobenius norm. For the readings use the Lipschitz function $v\mapsto e^{-|v|^2}$ on each rescaled face. Omitting the bounded observations whose fixed stencil crosses a tile boundary costs $O_f(V/q)$.

Let $F_q$ be the sum of Gaussian readings in one tile with stencil inside. Using the upper Haar density, extending good integrals to the whole chart space and bounding the readings on each bad tile by $q^4\|f\|_\infty$ gives
$$
 Z(h)\le e^{o(V)}
 \left[J_q\,\mathbb E_Q e^{h F_q}
        +\exp(-d b t^2+q^4\|f\|_\infty)\right]^{V/q^4}.               \tag{6}
$$
The bad summand divided by the good one tends to zero since $b t^2\gtrsim H^2\gg q^4\log b$. This bound counts every choice of bad tiles. It does not require even one typical torus to be flag-free.

## 4. Lower normalizer

We claim $\log Z(0)\ge(V/q^4)\log J_q-o(V)$. Pin the crossing links to log norm $\le 1/\sqrt b$ in the tree gauge, costing at most $O(V\log b/q)$ in negative log Haar mass. In each tile add to $Q$ the penalty $q^{20}\sum |A_e|^2/2$ on free links within $6w$ of its boundary. This costs at most
$$
                  C q^3 w\log q=o(q^4)
$$
in log integral. Indeed the penalty has rank $O(q^3 w)$ and after conjugation by $M^{-1/2}$ has norm at most $C q^{26}$. Use the determinant ratio. The penalized variances are at most $C q^6$ everywhere and at most $q^{-20}$ in each penalized coordinate, by viewing the penalty as additional rows. With probability at least $1/2$ per tile, all edge norms are at most $q^6$ and all penalized norms at most one, by second moments and the union bound. Use this product region for a lower integral. The penalty can only decrease the integrand.

There all chords are below $t$ because $\sqrt b\,t$ beats every power of $q$. The Haar Jacobian loss beyond $c_b$ is $o(1)$ per edge. The retained terms have the same uniform expansion with $u=q^6/\sqrt b$. For omitted row centers within $3w$ of a cut, paths up to length $w$ use only the pinned strip or the crossing links. Each input face there has chord $O(1/\sqrt b)$, with no loss from unitary transport. The row cost is $O(1)$ per such center and there are $O(Vw/q)$ of them. The discarded long-path cost over all centers is $o(V)$. Crossing direct terms cost $O(V/q)$. The estimates of §1 now prove the claim, including the factor $2^{-V/q^4}$. This lower trial region is used only to compare integrals.

## 5. The mean and the change of law

In standard normal coordinates the Lipschitz constant of $F_q$ is at most $C_f q^2$ by bounded overlap of stencils and the curl covariance bound. Hence
$$
      \log \mathbb E_Q e^{h F_q}\le h\mathbb E_Q F_q+C_f' h^2 q^4.
$$
One proof uses two independent standard normal vectors $X,Y$. Center by Jensen with $Y$, then integrate the derivative of $F_q$ in normal coordinates on the rotation from $Y$ to $X$ over $[0,\pi/2]$. Jensen in angle reduces to an exponential of a gradient paired with the independent standard normal velocity, with multiplier $\pi h/2$. The moment is bounded by $\exp(\pi^2 h^2\operatorname{Lip}^2/8)$. Approximate by smooth convolution for Lipschitz functions. Combining (6) and the lower normalizer gives
$$
          V^{-1}\log[Z(h)/Z(0)]\le h\,q^{-4}\mathbb E_Q F_q+C_f'h^2+o(1).
$$
Apply the entropy inequality for $\nu'$ in both signs, first at fixed $|h|>0$, then let it decrease to zero.

It remains to identify $q^{-4}\mathbb E_Q F_q$. Embed the internal faces by zero extension into the $q$-periodic face array. Compare first with the periodic Gaussian using the same path truncation. Its curl space and the open curl space have a common subspace of codimension $O(q^3)$ in each. Indeed take curls of potentials vanishing on links touching the boundary and on wrap links. Removing those columns costs only $O(q^3)$ ranks in each map. The open map with all columns has the same image as the tree map by subtracting a vertex gradient. Impose also the vanishing of the periodic omitted rows, costing $O(q^3 w)$ more dimensions. On this common subspace the two quadratic forms agree. Inverting either form on its space changes the inverse on this smaller space, extended by zero, by a matrix of rank at most the codimension. This follows by whitening in the larger space and taking an orthogonal projection. Both covariances have norm at most $1/a$. Their difference therefore has trace norm $O(q^3 w)$. At each fixed offset the sum over absolute covariance entry differences is bounded by this trace norm, by pairing with a signed partial shift. Local covariance matrices consequently agree on average up to $o(1)$.

Removing the row truncation changes the periodic covariance by $O(e^{-\sigma w})$ in operator norm, by the uniform lower bound on the curl space. The periodic covariance entries are Riemann sums for (5). They converge uniformly for each fixed offset by the norm bound near zero and uniform smoothness away from zero. Expectations of our finite bounded continuous readings depend uniformly continuously on covariance in a compact bounded set, by coupling with the positive square root, including singular covariances. The omitted boundary fraction is $o(1)$. This proves (1).

## 6. What changes of input fit

A fine translation-invariant infinite-volume Gibbs law can be restricted to the fine torus sites in an open box, keeping all internal links and drawing wrap links independently Haar. Its entropy against the fine periodic law is $O(\beta(rP)^3)$. Indeed condition on exterior links. The common internal faces cancel and the number of remaining incident or wrap faces is $O((rP)^3)$, each cost in $[0,2\beta]$. Compare the two normalizers too, and use convexity for mixtures. After the same blocking this costs $O(\beta r^3/P)$ per coarse site by data processing. Choose $P$ sufficiently large. The $O_f(1/P)$ fraction of coarse windows touching the seam after enlargement is negligible. By fine translation invariance all other expectations are the same. This applies to multiple readings at any fixed coarse offsets in (1).

For a periodic fine law of side $s$ one may instead tile the auxiliary torus by independent copies, choosing $P$ divisible by $s$. Assign every oriented link to the copy containing its base. Only faces crossing joins change, costing $O(\beta r^4/s)$ per coarse site including the normalizers. The fraction of coarse windows affected is $O_f(r/s)$, by counting grid centers in strips of width $O_f(r)$ along the joins, without a divisibility assumption on $s/r$. Thus the same local conclusions hold when $\beta r^4/s=o(1)$. Neither argument tilts the tested observable by the probability of passing a gate.

The Gaussian identification uses the effective representation. It supplies no approximation of the infrared theory once the stopping coefficient stays bounded. Independent review of the full upper, lower and change-of-law arguments is open.

[H]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/History.lean
[P]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/PathActions.lean
[A]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Activities.lean
[M]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Masks.lean
