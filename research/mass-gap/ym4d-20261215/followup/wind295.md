# TW295. A thick SU(2) tube carrying an odd center character has small one-step norm

30 December 2026 UTC. Working Wilson estimate conditional on [ST227 (2)](tilt227.md) for the spatial tail. [Finite diagnostics](wind295.py). Same-lineage scrutiny only. No empirical input.

## 1. A distinction from the discrete cube

Take the stationary ordinary pure isotropic four-dimensional SU(2) Wilson theory, probability Haar, positive face cost $\beta h_p$, $h_p=1-\operatorname{Tr}U_p/2$, $\beta\ge2$, spatial torus of side $s$ divisible by eight. Take infinite time first at fixed side and coupling. Keep all temporal links when conditioning. Write $P$ for the invariant Markov transfer with both spatial halves, time-link integration, Perron divisor and vacuum conjugation. Norms are in the actual stationary row law.

Consider the tube in one spatial row consisting of a full longitudinal circle and an $a\times b$ rectangle of transverse vertices without transverse wrap, including **all** internal links. Take $1\le a,b\le s-2$, $N=ab$, $d=\max(a,b)$. Let $F$ be any square-integrable gauge-invariant function of these links which changes sign on multiplying the $N$ longitudinal links at one cut by $-1$. This holds at every other cut by a central gauge transformation between the cuts. The hypothesis fixes only the character, allowing arbitrary common dependence on transverse links, all plaquettes in the tube, detours and products. No list of paths or coefficient bound is required.

For integer $2\le t\le s-3$, place $B=\lfloor s/(t+3)\rfloor$ blocks, each of $t$ longitudinal bonds and $t+1$ sections on that rectangle, with at least three bonds between successive blocks. For absolute positive constants,
$$
 \boxed{\qquad \|PF\|\le \eta\|F\|,\qquad
 \eta=\exp\left[-\frac B2\exp\{-C(\beta N/t+N d^2 t)\}\right]
                  +C e^{-cBNt}.\qquad}                               \tag{1}
$$
Consequently $\|1_{[\lambda,1]}(P) F\|\le\eta\|F\|/\lambda$ for every $\lambda>0$. For **any** centered invariant unit $v$ normalized after any prior wait, any integer $M\ge1$, $q=\|P^M v\|^2>0$,
$$
          |\langle F,P^M v/\sqrt q\rangle|
                           \le \eta\|F\|/\sqrt q .                     \tag{2}
$$
Here self-adjointness moves one step to $F$. The bound controls every normalized late direction with $q\ge1/2$, even if its original weight was arbitrarily small.

At $\beta\asymp\log m$, $M/m\to A>0$, all $s\ge c_0 m$ in this family and $Nd=o(\sqrt\beta)$, choose $t=\lceil\sqrt\beta/d\rceil$. Then $\eta\le C\exp[-s^{1-o(1)}]$ uniformly. This includes square transverse side $o(\beta^{1/6})$. The estimate also holds for a longer support with **only these blocks** required to have the stated structure. More precisely require no dependence on links leaving a block laterally, allow dependence on its two end cuts to the next sections, and require oddness at the outgoing cut of each block. Away from the blocks the support can be arbitrary. Use its actual number $B$ of disjoint separated blocks in (1). This includes some observables of **zero total winding**, such as the product of two winding traces in separated tubes, or a contractible loop with one long leg in the blocks and the return leg away from them.

## 2. A finite order rotation inside each block

Condition on everything except the internal spatial links of the blocks at row zero. The conditional measures are independent across blocks since no face meets two. Within one block write $w(x)$ for the strictly positive conditional density against product Haar. It includes **every** incident face, in particular the two temporal ones per link. Its logarithmic gradients below are individual round gradients at the actual sample.

Use a common transverse comb tree in each section. Number the first transverse coordinate $1,\ldots,a$ and fix a column $j$ as spine. Join each horizontal row to the spine by its horizontal edges and use the vertical edges of the spine. Join the resulting trees by the longitudinal line through the bottom of the spine. Root the full tree at the initial point of that line. Let $G_v$ be the tree transport to $v$ from the root. For an oriented internal link $e=vw$ put $H_e=G_v x_e G_w^{-1}$. All tree values $H_e$ are one.

For a fixed unit imaginary quaternion $z$ let $d_l=\exp(\pi l z/t)$ in section $0\le l\le t$. Transform the internal links by
$$
            (Tx)_{vw}=h_v x_{vw}h_w^{-1},\qquad
            h_v=G_v^{-1}d_l G_v .
$$
Product Haar is preserved. In tree coordinates the nonroot $G_v$ and nontree $H_e$ are independent Haar under the reference measure, by successive multiplication or inversion. The operation sends $G_v$ to $d_l^{-1}G_v$ and leaves every $H_e$ unchanged. Thus $T^{2t}=I$. These facts persist if we minimize $\sum_e |1-H_e|^2$ over the $a$ comb choices with first-index tie breaking. Indeed every candidate sum is invariant under internal vertex gauges, since its loop products change by common conjugation. Each choice region is carried onto itself.

On the first and final sections $h_v=1,-1$ respectively. Extending the gauge by identity off the block, its only extra effect on the observed links is the outgoing cut sign. Hence $F(Tx)=-F(x)$. This holds also for arbitrary measurable invariant tests by taking invariant representatives, then using equivalence to Haar and the preserving maps. The rotation can depend on the sample. Its sign on the observable is exact, not a linearization.

### Cost of this rotation

Writing $\Delta^2=\sum_e|(Tx)_e-x_e|^2$, we have
$$
 \Delta^2\le C\left(N/t+d^2\sum_{p\ {\rm internal}}h_p\right).          \tag{3}
$$
Indeed in the original tree frames each difference has norm $|d_l H_e d_{l'}^{-1}-H_e|\le 2|1-H_e|+|d_l-d_{l'}|$. The second term is at most $\pi/t$ on $Nt$ longitudinal links and vanishes on the others. For a transverse chord the fundamental loop, up to conjugation and reversal, bounds a one-square-wide strip from its column to the spine, of length at most $d$. Each transverse face occurs in at most $d$ such strips. For a longitudinal chord the loop bounds the ribbon swept out by the transverse tree path from the spine base to its site, of at most $2d$ faces. A horizontal tooth face occurs at most $a$ times. A vertical spine face may occur $N$ times, but only for the one spine at that column. Averaging **these bounds** over the $a$ choices gives multiplicity at most $N/a=b$ there. For a strip or ribbon of $l$ squares, telescope their boundary holonomies, successively cancelling shared edges with transports to the same base. Bi-invariance and Cauchy bound the squared chord by $2l$ times the sum of $h_p$ on it. The minimizing tree costs at most this average, proving (3).

Call the block good if both
$$
 \beta\sum_{p\ {\rm internal}} h_p\le K Nt,\qquad
 \beta^{-1}\sum_{e\ {\rm internal}}|\nabla_e\log w|^2\le K Nt,
$$
with a sufficiently large fixed $K$. Interpolate all internal links to their transformed values by shortest individual geodesics. Their total squared speed is at most $\pi^2\Delta^2/4$. The second derivative of the log density along this path has absolute value at most $C\beta\Delta^2$. For each incident face use the square of the sum of its four speeds, then sum using at most six incidences per link. Cauchy on the initial gradient and (3) now give
$$
                w(Tx)\ge\delta w(x),\qquad
         \delta=\exp[-C(\beta N/t+N d^2t)]                         \tag{4}
$$
on good inputs. This charges all outside faces without requiring small action on prescribed neighboring rows.

## 3. Cancellation before taking absolute values

For any invariant test $g$ on the previous row, average the conditional integral of $\bar g F$ over independent cyclic powers of $T$ in every block. Its integrand against the Haar reference now has factor $\bar g F$ times a product of local alternating averages of the density. For one orbit put $w_l=w(T^lx)$ with indices modulo $2t$. By shifting once,
$$
 \left|\sum_l(-1)^l w_l\right|
   \le\tfrac12\sum_l|w_l-w_{l+1}|
   =\sum_l w_l-\sum_l\min(w_l,w_{l+1})
   \le\sum_l w_l(1-\delta\,1_{\rm good}(T^lx)).
$$
Use $|F|$ invariant under each rotation to undo the unsigned averages. With $G$ the number of good blocks, this yields on the **original** stationary law
$$
                  |\langle g,PF\rangle|
                    \le E[|g||F|(1-\delta)^G].                      \tag{5}
$$
No independence of the flags in the unconditional law is presumed. On $G\ge B/2$ Cauchy gives the first term of (1). Otherwise either the total internal spatial action or the total squared score divided by $\beta$ exceeds $KBNt/4$.

**Spatial tail.** Call the first event $E$. It is invariant and uses at most $C BNt$ distinct spatial faces. As in [AC245](aggregate245.md), the trace of $(1_E P1_E)^l$ at $8\mid l$ is at most $\operatorname{Tr}(P^l)e^{-c l BNt}$ by exponential Markov at exponent $1/2$ on the union of the faces in the $l$ rows and ST227 (2). Here $K$ is larger than an absolute multiple of the ST227 constant. The Perron conjugations cancel around the period. At fixed cutoff the unmarked trace has $l$th root tending to one. Take roots and use positivity to get $\|1_E P1_E\|\le e^{-cBNt}$. Since $P^2\le P$, $\|P1_E\|^2\le\|1_E P1_E\|$. Thus the expectation of $|g||F|1_E$ is at most $e^{-cBNt/2}\|g\|\|F\|$, using the two consecutive rows. The tail is charged in transfer norm even if the test selects the exceptional configurations.

**Score tail.** Split the internal links into at most 13 fixed classes sharing no face within a class, by greedy coloring of the same-row graph of degree at most 12. Condition off one class. This keeps $g$ fixed. Its spins are independent tilted spheres with density proportional to $e^{\kappa m_0\cdot x}$, $0\le\kappa\le6\beta$, $|m_0|=1$. Their actual log scores satisfy
$$
        |\nabla_e\log w|^2/\beta
            =\kappa^2(1-(m_0\cdot x)^2)/\beta\le12\kappa(1-m_0\cdot x).
$$
The exponential moment at $1/24$ is therefore bounded by an absolute constant. In polar coordinates $v=1-m_0\cdot x$ the ratio of integrals is bounded by
$$
 \frac{\int_0^2 e^{-\kappa v/2}\sqrt{v(2-v)}\,dv}
      {\int_0^2 e^{-\kappa v}\sqrt{v(2-v)}\,dv}\le C,
$$
since both integrals are comparable to $(1+\kappa)^{-3/2}$ by restricting below $1/(1+\kappa)$ for the lower. Apply exponential Markov within each class and sum, enlarging $K$ once. For the second event $D$ we get $E[|g|^2 1_D]\le C e^{-cBNt}\|g\|^2$. Cauchy against $F$ completes (1). This distinct charge for the score tail avoids moving an arbitrary previous-row test to the current row.

## 4. Simultaneous cancellation with different exceptional blocks

There is a stronger conclusion than applying (1) separately to each term. Fix the $B$ block maps, with the same tree rule independent of the observable. Let $\mathcal V_r$ be the closed linear span of invariant row readings, each of which changes sign under $T_i$ in at least $B-r$ blocks. The other blocks, and the choices of exceptional positions, are unrestricted and can differ from term to term. Only the sign transformation is needed. For $0\le r<B$,
$$
  \boxed{\quad \|P|_{\mathcal V_r}\|\le
     \Pr\{\operatorname{Bin}(\lfloor B/2\rfloor,\delta/2)\le r\}
                   +C e^{-cBNt} .\quad}                            \tag{6}
$$
In particular when $B\delta\to\infty$, $r\le B\delta/16$, this is $O(\exp[-c' B\delta])$. This is a norm bound on arbitrary linear combinations even with large cancellations in their original representation. For example at the logarithmic tuning and transverse widths of §1, one may take $r=\lfloor s^{1-\epsilon}\rfloor$ for any fixed $0<\epsilon<1$ and $B$ of order $s/t$.

At fixed exterior split each local law into a paired submeasure and a residual. With $dx$ the local product Haar take
$$
        \sigma(dx)=\tfrac12\min\{w(x),w(Tx)\}\,dx,\qquad
        \mu_{\rm pair}=\sigma+T_*\sigma\le w\,dx .
$$
The second term has density at $x$ at most $w(x)/2$ by Haar preservation. The paired part annihilates every odd reading. Expand the product of these two possibilities in all blocks. A term having more than $r$ paired factors integrates **every** summand in a finite linear combination to zero, since at least one of its odd blocks is paired. The factor $g$ is fixed. Now take absolute values of the combined reading only in the remaining terms. Relative to the original conditional law the retained density equals the chance of at most $r$ successes in independent trials at the realized sites, with probabilities $d\mu_{\rm pair}/(w\,dx)$. Each good input supplies at least $\delta/2$ by (4). On $G\ge B/2$ this gives the binomial tail. Use the same two exceptional estimates as in §3 elsewhere and take the Hilbert closure. The exponential version follows by Markov applied to $2^{-J}$ for the binomial count $J$.

The loss of one degree in each paired factor is exact. For a single two-point biased sign with paired mass $p=2\min(\mu(+),\mu(-))$ the remaining law has one sign. The all-odd product on independent copies has mean of magnitude $(1-p)^B$. If the signs instead share one common value the even product is identically one. Merely repeating the same conditional sample would erase none of the common label. Also the number of terms matters if only *separate* estimates are available. In the binary model with sign mean $1-p$, the squared projection of the constant onto the span of products with at least $B-r$ odd factors is exactly
$$
          \Pr\{\operatorname{Bin}(B,1-(1-p)^2)\le r\}.
$$
Indeed use the local orthonormal basis of the unit sign and its orthogonal complement. This span consists of components having at least $B-r$ sign factors by the two invertible triangular expansions. The local squared projection onto the sign is $(1-p)^2$. In particular allowing many more than $Bp$ exceptions can destroy the bound for general products even though each individual product has small mean.

For tensor replication with $n$ independent Wilson paths, use the product transfer and the same normalized laws in each copy. A simple tensor with one factor of (1) per copy has image norm at most $\eta^n$ times its norm, also on the corresponding Hilbert tensor subspace. More generally use $nB$ blocks in (6) if the number of uncharged positions is controlled only **across** copies. The score moment multiplies at fixed exterior, and the trace bound uses the product of the ordinary partition ratios, so both costs in the exponent are linear in $n$. This holds at $n=\lceil\sqrt M\rceil$ as well. Choosing a successful pairing once and copying that choice does not give a binomial count. Using the same path twice can give an even observable such as the square of a real odd mark with positive expectation.

## 5. Source comparison and failure tests

Continued the saved [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) readings. The source references below were examined at the linked locations. Only the Wilson estimates named above enter the proof.

* In the OpenAI original LaTeX, [Euclidean 56–116](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L56-L116) separates a common bit from independent wires on a triangle, and warns that a cut average fails direct-sum additivity. [Arithmetic 6991–7078](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7078) treats the tensor of a finite abelian subgroup with unit coefficients. The rank across a cut is the product of the two projection sizes divided by the subgroup size. The allowed cyclic maps here commute across blocks. Their parity labels form such finite binary words, but the actual orbit weights are positive real numbers. We used an exact pair in each coordinate to annihilate the **whole** high-weight subspace in (6).
* [Adelic 406–467](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L406-L467) subtracts the product inequality at all places from the weighted log norms, charging the total expected local gaps by a height. There is no arithmetic product inequality for the conditional densities in (5). Both actual tails in §3 must be estimated. [Simultaneous 9210–9285](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9210-L9285) first fixes the truncation and selects total multidegrees in a power, paying at most a constant times the log number of blocks per copy before taking further limits. In [Dedekind 6050–6122](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6050-L6122) a common sector is fixed before place comparisons, with a minimum clause selected after lowering and its maximizing facet taken before lowering. In (6) keep the **same** paired set before optimizing over all exceptional locations. Selecting a favorable set separately for each summand would invalidate the cancellation of a combined input. There is no degree-count charge here because every set of size above the threshold kills the simultaneous subspace.
* Separately Levent Alpöge’s [original note](https://alpo.ge/remark.pdf#page=4), pp. 1, 3 n. 4 and 4 items 8–10, 12 and 14–16, outlines square-root-length theta lifting with multiplicity, norms and level costs, a common Bessel period via seesaw, and additional averaging over Hecke characters. The common quantity here is an integral at fixed exterior. The overlap in (4) gives the guaranteed cancellation in each useful block. Neither divisibility nor automorphic orthogonality is available.
* For the December Alpöge–Anonymous–Claude release, revisited the [distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). Used Deicyde’s **unofficial** mirror for [M40988 1–45](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L1-L45), [M29208 1–66](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M29208.lean#L1-L66), [M62381 1–98](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L1-L98) and [M98999 82–149](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M98999.lean#L82-L149). These define the integrated quartic profile and nonnegative Frobenius shares of sum at most one, pass a Galois-field comparison through the ceiling of a square root with exponent below one half, and use nonnegativity to enlarge the finite set while dropping the bounded share separately for displacement. Here the paired and residual measures must both stay nonnegative. The probability below threshold in (6) is charged after the exact cancellations. No archive equivalence check, Lean replay or number-theoretic theorem is claimed.

Sourav Chatterjee, [Theorem 3.1 and proof pp. 10–12](https://arxiv.org/pdf/2602.00436#page=10), introduces edge phases with product Haar reference using a central circle and Haar invariance, then conditions the phase of a rectangular Wilson loop on the base links and the phases outside one direction. That proof is for three dimensions with free boundary and a full central circle. SU(2) lacks that circle. Our tree rotations are noncentral between the two end planes, and (3) pays for the resulting internal holonomies. A main and open PR search for Wilson tube holonomy and Wilson center twist charged tube returned no matches. Compared [SC35](contraction35.md) and [LP292](paths292.md). The new range concerns arbitrary odd readings with all transverse links and no private-link list.

**Controls and decision.** [CU295](cubic295.md) retains all charged signs. Its discrete group has no intermediate rotation and its size does not grow. Even (6) cannot exclude a hidden neutral factor. Tensor the row law with the independent free Bose modes of [GA30.5](activation30.md#limits-and-discrimination). Contraction of the extra transfer preserves (1) on the charged subspace tensored with its entire Hilbert space. Giving that factor a fixed positive mass or taking its zero-deleted massless version changes no such bound. The first massless momentum has fixed-interval return tending to one as the physical side grows and the full free heat violates GA30.5. A static independent bit also survives. These product laws are controls only.

Thus the narrow odd detours of CU295 cannot approximate late SU(2) outputs at the stated tuning, even allowing many exceptions. A negligible initial overlap could still matter after renormalization, but then the normalized survivor must escape this subspace by (2). Keep the ordinary projected heat and the [PP295](pairs295.md) lower on the remaining states. Try a transverse comparison in which charge can move between several tubes, or a neutral signal with a lower bound on its odd components at disjoint local cuts. Neither a uniform bound on the full vacuum complement nor total nontrivial matching, vacuum simplicity or a physical edge has been obtained.
