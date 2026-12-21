# RG141. Two reflected Wilson tables approximate the full thermal spectrum

21 December 2026 UTC. Working argument on the supplied model. Independent verification is open. We give a finite approximation with a uniform operator error, including on rare directions, and a relative error on the heat itself. The upper on the leading measured deficit at the physical crossing remains open.

## 1. The geometry and the bound

Take pure isotropic four-dimensional Wilson SU(2), probability Haar and face cost $\beta h_p=\beta(1-\operatorname{ReTr}U_p/2)$ for $\beta>0$. Use a spatial torus with sides at least four and volume $V$. The positive self-adjoint physical transfer $R$ includes both spatial half weights and integration of the time links, hence gauge projection. Divide it by its own ordinary Perron root. Let $P$ be identity or the commuting eight-sign flat spatial average, which preserves the Perron vector. Both $R$ and $P$ preserve positivity of functions. For $M=4q$, use
$$
 Z=\operatorname{Tr}P R^M,\qquad p=1/Z,\qquad
 w_j=\lambda_j^M/Z,
$$
where $\lambda_1=1\ge\lambda_2\ge\cdots$ are the retained transfer eigenvalues. All lists include multiplicities and are padded by zeros.

On **one** $M$ circle use the two opposite choices of strip orientation in §3. For each orientation the table contains $K^2$ joint probabilities under its normalized circle law, with no conditioning on success. From them form two $K$ by $K$ positive semidefinite matrices $G_+,G_-$, and let $s_j$ be the singular values of $G_+^{1/2}G_-^{1/2}$. There is no search for a common reference letter, lower bound on any letter probability or stationary sample in this test. For the constructions below,
$$
 \boxed{\begin{aligned}
   (1-\epsilon)^4p\le s_1^4&\le p,\qquad
   \sup_j|s_j-p^{1/4}\lambda_j^q|\le\epsilon p^{1/4},\\
   \sum_j |s_j^4-w_j|&\le 4\cdot8^{1/4}\epsilon,\qquad
   \sum_{j>K} w_j\le 8\epsilon^4 .
 \end{aligned}}                                                     \tag{1}
$$
In the ordinary case replace both eights by ones. In particular $Z\le s_1^{-4}$ and the lower bound on $Z$ is $(1-\epsilon)^4 s_1^{-4}$. The estimates on a vanishing excess $Z-1$ are additive when $Z$ stays bounded.

Choose integers $d,k,r\ge1$ with $q=kd+2r$. Two options are available.

* At every coupling take $d=1$, $W=V+\log(2+\beta)$. Then $\log K\le C W+\log k$ and $\epsilon=e^{-kW}$. This version uses the ordinary plaquette moment of [TM138 (1)](tails138.md). We give the one-step construction below.
* On [DF138 §§1–3](discrete138.md)'s strip inputs, including [DS138 §1](dense138.md) and [CG137 (8)–(9)](period137.md), use its original discretized corner rule, $d=1+\lceil C_0h^2\log(2\beta)\rceil$, at least three boxes per axis and $2\le h\le c_0(\beta/\log(2\beta))^{1/8}$ with sufficiently small $c_0$ and large $\beta,C_0$. Then
$$
 \log K\le C(1+V\log^2(2\beta)/h^2)+\log k,\qquad
                    \epsilon=2^{-k}.                                \tag{2}
$$
For this option take $8\mid M$ and $k$ even. For $M\asymp m$, $V\asymp m^3$, $\beta\to\infty$ polynomially bounded, take $h$ of order the smaller of the admissible upper and $m^{1/5}$, and $k\asymp M/d$ with $kd\le q-2$. Then $\log K=o(V)$ and $k\to\infty$. This result uses a joint estimate on failures, beyond a mean code length.

## 2. Failure at many cuts

One strip of width $d$ has nonnegative kernels $S_b$ of rank at most one for the successful letters $b$, and a nonnegative failure kernel $D$,
$$
                 R^d=D+\sum_b S_b .
$$
The kernels include the same divisor as $R^d$. Marking in reverse time, with inverted reversed links and the same rule, gives the adjoints. We will prove that under the **ordinary** unmarked torus law, any prescribed $n$ nonoverlapping strips, allowing shared end rows and either orientation with independent private coins, satisfy
$$
               \Pr(\text{all fail})\le \delta^n,\qquad
    \delta=e^{-W}\ \text{or}\ 1/2.                                  \tag{3}
$$
Only tori of period at least four are needed. TM138 gives
$E\exp(u\beta\sum_{p\in F}h_p)\le(1-2u)^{-|F|}$ for distinct faces and $0\le u<1/2$.

**One step.** Use the tree coding and positive expansion as in [AS140 §2](area140m.md), now on a periodic row and with the actual time links. Fix the starting row $X$ on an axial tree by a measurable vertex rotation $g(X)$. In the frame of this row the temporal factors are products of $e^{\beta(x\cdot y-1)}$, where $x$ is the rotated starting link and $y$ is the opposite link of $Y$ transported by the time links into that frame. The integrated transformation on $Y$ is by the product of $g(X)$ and the Haar time-link variables. Changing these integration variables by the fixed rotations makes their reference law independent of $X$. The spatial half factors are invariant.

Use cells of width $\Delta=\min(1,\beta^{-1/2})$ in the four ambient coordinates of every unit quaternion. Report the two indices at each crossing pair. Write $x=c+\Delta u$, $y=e+\Delta v$ with lower corners $c,e$ and coordinates of $u,v$ in $[0,1)$. Report independent Poisson counts $n_i$ of means $\beta\Delta^2 u_i v_i$ given the links. The weight of the face and the counts equals
$$
 e^{\beta(c\cdot e-1)}
 e^{\beta\Delta u\cdot e} e^{\beta\Delta c\cdot v}
 \prod_{i=1}^4\frac{(\beta\Delta^2)^{n_i}u_i^{n_i}v_i^{n_i}}{n_i!}.
$$
At each report this separates into two factors including the individual cell restrictions. Integrating the transformed time links affects only the $Y$ factor. Thus each report has rank at most one.

The tree contains all nonwrapping links of axis 1, those of axis 2 at first coordinate zero and those of axis 3 at both earlier coordinates zero. Complete the nonwrapping links by elementary squares, first on the base plane and then in direction 1. For each direction record one wrap at the transverse origin and propagate it by elementary squares in the transverse nonwrapping grid. Tree values are known. Use a fixed unit representative of each nonempty cell. For a new link predict by closing the known three representatives to identity. The chord error from the actual link is at most $6\Delta+\sqrt{2h_p}$ for the closing face. Predict the opposed links from the starting ones, using their temporal faces. Report signed differences of the cell indices from the predictions with unary magnitudes. Each closing face is used a bounded number of times. The three initial wraps cost $O(\log(2+\beta))$ bits. With unary counts the prefix length therefore satisfies
$$
       \ell\le C\left(W+\beta\sum_{p\in J}h_p+\sum_i n_i\right)
$$
for a deterministic $O(V)$-face list $J$, by $1+\sqrt{\beta h_p}\le 2+\beta h_p$. In a stack each face occurs in at most two such lists after removing repetitions within a list. For sufficiently small absolute $t>0$, first use the independent conditional count moments with means at most one, then TM138 at $2Ct$. This gives $E e^{t\sum\ell}\le e^{C' n W}$. Reject $\ell>L$ for $L=\lceil(C'+1)W/t\rceil$. Markov proves (3), and there are at most $2^L$ successful strings.

**Shorter code.** Here the strips use only layers $1,\ldots,d-1$ and private coins. To justify the product in (3), let $J$ be all faces internal to those layers. For any sufficiently large fixed $A$ one can choose the parameters of DF138 so that
$$
 E_{\rm coins}[\ell\mid\text{field}]
 \le C(1+V\log^2(2\beta)/h^2)
            + C\beta^{D_0}\sum_{p\in J}1_{\{\beta h_p>A\log(2\beta)\}}. \tag{4}
$$
Here $D_0$ is an absolute exponent independent of $A$, and constants may depend on $A$. Here are the details of lifting its length argument.

1. Increase the chord threshold in CG137 (8) to detect only chords above $\sqrt{2A\log(2\beta)/\beta}$, adjusting its small constant in the mesh range. A failed cap uses such a face in the surrounding box pair, since the comparison path fills with $O(h^2)$ unit squares. The rounded reference error is absorbed in the cap slack. The initial face replacement agrees exactly on a small actual face by the affine cutoff. Thus every initial exceptional test charges a listed face, with at most polynomial multiplicity in $h$ including all incident enlargements. This count uses only a box and its bounded number of neighbors.
2. For each initial dyadic disclosure the conditional tail beyond level $j$ is at most $\min(1,C b L_* 2^{-j})$ by DF138 (3), for $b\le4$ coordinates and polynomial Lipschitz bound $L_*$ in $\beta$. Its conditional expected level is $O_A(\log(2\beta))$ at a charged site and zero elsewhere. A later queue visit, conditional on the field and prior transcript, instead has probability $\le2\beta^{-B_0}$ of disclosure, with $B_0$ arbitrarily large. Use the smaller of that probability and the same dyadic bound, bounded by their geometric mean. There are at most four visits per face and at most four added coordinates per discharged face. Mesh bits are $O_A(\log(2\beta))$ each. For the last expansion, the corresponding geometric mean is $\sqrt{2a_j C b L_*}\,2^{-l/2}$ beyond level $l$ at radius $j$, with $b\le C(1+j)^3$ and $a_j$ of DS138 (3). The exponential in $(d-1+j)/h^2$ there absorbs the polynomial weights in the radius sum and any fixed inverse power of $\beta$ by increasing $C_0$. All these bounds are uniform through the earlier transcript.
3. The deterministic coarse cells cost $O_A(V\log^2(2\beta)/h^2)$. In DF138's product coding of flags the all-zero charges total $O_A(1+V\beta^{-2})$ by choosing its exponent large. A one costs at most $O_A(\log(2\beta)+\log(2+j))$ at radius $j$, covered by the same sums. The initial charged sites and their enlargements cost at most a fixed polynomial in $h,\log(2\beta)$ per witness. Thus $D_0$ may be chosen first, since increasing the fixed thresholds changes the multiplicative constants and the exponents in the fine mesh resolution but only the constants in its bit length. This proves (4) without any independence of the flags.

The face sets of different strips are disjoint, and $|J|\le C Vd$. In expanding the product of (4) over strips, a selection of $l$ witness faces, one from each of $l$ different strips, has probability at most $[2(2\beta)^{-A/4}]^l$ by TM138 at $1/4$. Apply conditional independence of the private coins first. Taking $A$ sufficiently large compared to $D_0$ absorbs $d,h^2$ and gives
$E\prod\ell\le[C'(1+V\log^2(2\beta)/h^2)]^n$.
Reject above twice the bracket, rounded up. This proves (3) for the second code.

## 3. Stopping and reading two Gram matrices

A marginal Markov estimate alone would allow all failures to be one common Bernoulli event of probability $\delta$. The proof of (3) uses the moment on every selected list before applying a length cutoff. It does not condition that moment on any pinned field or on any previous failure.

Equation (3) implies $\|D\|\le\delta$. Indeed apply it to $\operatorname{Tr}(D^*D)^l$ on the ordinary circle of length $2dl$. The denominator $\operatorname{Tr}R^{2dl}$ tends to one at fixed cutoff by the simple Perron top and compactness. Take $2l$-th roots. The strips are successive pieces of one path.

Place $k$ strips consecutively in each quarter between two gaps of $r$ steps. Record only the first successful index $i$ and its string $b$, or failure if none. Put $A=P R^r$. Before thermal normalization the kernels at label $a=(i,b)$ and at total failure are
$$
 B_a=A D^{i-1} S_b R^{(k-i)d} A,\qquad
 B_*=A D^k A,\qquad B_*+\sum_a B_a=P R^q .
$$
Each $B_a$ has rank at most one. Use a projection in **each** gap, averaging raw weights before normalization. Every projected gap is outside all marks. The same unmarked circle results from summing the labels, by commutation and $P^2=P$. Reversing the whole quarter, including its stopping order, implements $B_a^*$. We have $K\le k2^L$ with the respective length bounds. Put
$$
 X=PR^q/Z^{1/4},\qquad Y_a=B_a/Z^{1/4},\qquad Y=\sum_a Y_a .
$$
In operator and Schatten norms, respectively,
$$
 \|X-Y\|\le\epsilon p^{1/4},\qquad
 \|X-Y\|_4\le 8^{1/4}\epsilon,\qquad \epsilon=\delta^k.             \tag{5}
$$
The first bound follows from $\|D\|$. For the second, remove the two orthogonal projections in $B_*$ by Schatten contraction. The fourth power of the resulting norm is the ordinary trace with $4k$ failures in alternating quarters. Apply (3) and $\operatorname{Tr}R^M/Z\le8$ from [NP137 §1](project137.md). The latter ratio is one for ordinary heat. No estimate conditional on the projected signs was used.

For $U^+_{ab}$ use the ordered labels $a,a,b,b$ in the four quarters with orientations $+,-,+,-$. For $U^-_{ab}$ use $-,+,-,+$. A minus sign here means reversal of a quarter. Use independent coins in each. Include failures in the normalization and discard them from both tables. Then
$$
 U^+_{ab}=\operatorname{Tr}(Y_aY_a^*Y_bY_b^*),\qquad
 U^-_{ab}=\operatorname{Tr}(Y_a^*Y_aY_b^*Y_b).
$$
Set $v_a=(U^+_{aa})^{1/4}=(U^-_{aa})^{1/4}$. Omit zero rows. The matrices are
$$
               (G_\pm)_{ab}=\sqrt{U^\pm_{ab}/(v_av_b)}.            \tag{6}
$$
Factor $Y_a=f_a g_a^*$ with nonnegative vectors of equal squared norms $v_a$. Then (6) gives exactly their two Gram matrices, since all overlaps are nonnegative. The polar decompositions of the two column maps give the asserted singular values of $Y$. Alternation matters for nonsymmetric letters.

Since $0\le Y\le X$ **on kernels**, $\|Y\|\le\|X\|$ by testing absolute functions and $\|Y\|_4\le\|X\|_4=1$ by the four-kernel trace. The first line of (1) follows by (5) and singular-value minimax. Put $H=X^*X$, $J=Y^*Y$. Then $\|H-J\|_2\le2\|X-Y\|_4$ by Schatten Hölder. The ordered eigenvalue lists of $H,J$ have squared distance at most $\|H-J\|_2^2$, by the trace rearrangement inequality applied to $\operatorname{Tr}HJ$ (expand in their two bases and use doubly substochastic squared overlaps). Cauchy on the differences of squares gives the first sum in (1). For the tail compress $X$ on the left off the range of $Y$. Its fourth norm is bounded by that of $X-Y$ and its $j$-th singular value is at least that of $X$ at $j+K$ by minimax. This proves (1).

In particular a unit state on the chosen sector, however obtained by an earlier wait and renormalization, sees operator error at most $\epsilon$ when $PR^q$ is replaced by $\sum B_a$. If one further omits a set of letters of marginal **circle** mass $z$, the additional operator error is at most $(Zz)^{1/4}$. Its fourth power is bounded by the trace with all four marks in that set, divided in probability units by $p$, and imposing only the first mark costs $z$. The relative importance of a rare direction cannot be inferred from stationary mass by this argument.

## 4. Precision, tests and remaining estimate

For a conservative sampling bound use independent complete circles, with the required signs and coins. With failure probability at most $\xi$, all frequencies in both tables have absolute error at most $u\in(0,1/2)$ using
$$
       \left\lceil\log(4K^2/\xi)/(2u^2)\right\rceil
$$
draws per orientation by Hoeffding and a union bound. Retain all nonnegative positive semidefinite Gram pairs with common diagonals in $[0,1]$ whose predicted probabilities are within $u$ of these frequencies. No division by a selected small frequency is required.

Any two feasible pairs give singular lists within $3K u^{1/16}$ in supremum norm. Indeed for one entry let $c,c'$ be the possible Gram values, $v=v_av_b$ and $v'$ their corresponding products of diagonals, ordered $v\ge v'$. Their fourth powers differ by at most $4u$ by the two individual diagonal probabilities. Thus $v-v'\le(4u)^{1/4}$, $c^2\le v$, $c'^2\le v'$ and $|vc^2-v'c'^2|\le2u$. For $v\le\sqrt{2u}$ use the first size bound. Otherwise dividing by $v$ gives $|c^2-c'^2|\le\sqrt{2u}+(4u)^{1/4}$. In either case $|c-c'|\le2u^{1/8}$. The Gram matrices therefore differ in norm by at most $2K u^{1/8}$. For positive matrices square roots differ in norm by at most the square root of this bound. Indeed add a scalar identity to order the matrices, use monotonicity of the square root by integrating $T(T+tI)^{-1}$ against $dt/(\pi\sqrt t)$, then scalar comparison. Each square root has norm at most $\sqrt K$. Telescope the two factors and apply minimax.

Consequently the draw count for fixed additive accuracy on $s_1$ is polynomial in $K$ even with arbitrarily rare positive labels. The same holds for fixed relative accuracy when $8^{1/4}\epsilon\le1/2$, since $\|Y\|_4\ge1/2$ gives $s_1\ge1/(2K^{1/4})$. This counts exact independent draws only. A Haar proposal with all flat signs drawn before weighting can cost up to $e^{12\beta M V}$ proposals in expectation per draw. Exact strip integrals and the matrix feasibility calculation are separate costs. Within one trial identifications are measured coincidences. Copying the first report into the second slot or normalizing after requiring a match changes (6). Requiring a specified coincidence on $b$ independent circles multiplies its probability $z$ to $z^b$, with mean waiting time $z^{-b}$ for that batch. Duplicated fields give no such experiment.

**Ordinary test.** On $M\times(2M)^3$, $M\ge64$, require
$$
                           s_1^4\ge625/626 .                          \tag{7}
$$
This suffices for [OC140 (1)](ordinary140.md). On its other hypotheses and [AP138](application138.md)'s actual finite crossing with $M/m\to A_0\in(0,\infty)$, it would imply centered contraction by $e^{-T/(5A_0)}$ on the strictly buffered common completion over any physical increment $T>0$ after any earlier wait. Use space first at each cutoff, then the common fixed-window refinement. A strict margin on $p$ implies (7) when $\epsilon\to0$.

**All multiples of a half-period.** In fact for every integer $l\ge1$ put $H_l=\operatorname{Tr}P R^{lM/2}/Z^{l/2}$. On the same measured pair of tables,
$$
  (1-8^{1/(2l)}\epsilon)_+^{2l} H_l
       \le \operatorname{Tr}[(G_+G_-)^l]=\sum_j s_j^{2l}\le H_l .       \tag{8}
$$
Indeed $H_l=\|X\|_{2l}^{2l}$. Bound $\|X-Y\|_{2l}$ as in (5), this time using (3) for $2lk$ failures on the **ordinary** circle of length $2lq$. Removing the two projections costs at most $8^{1/(2l)}$ in the relative norm since all unmarked twists have positive integrals and the identity term is in the average. Thus $\|X-Y\|_{2l}\le8^{1/(2l)}\epsilon\|X\|_{2l}$. The lower estimate follows from the triangle inequality. For the upper replace $Y,Y^*$ by $X$ in the nonnegative cyclic trace. The other lengths are used only in the proof. The relative tolerance degrades with $l$. For ordinary heat use one instead of eight.

**Projected test.** At the same shape recover $s_j$ in the projected short-time orientation. Let $x=C/B$ be the ratio of the raw projected partitions with a long axis as time to the one with the short axis as time, as in [CP140 §1](common140p.md). Mix the two labels with equal priors **before** Wilson weighting. Their probabilities now have ratio $x$. Condition on the short label for both tables, retaining its actual conditional law. Each projected sum lies between one eighth and one times the common ordinary partition, by positivity of all twists and the projector bound. Thus $1/8\le x\le8$ and obtaining one short draw from fresh mixed trials costs at most nine trials in expectation. No independence between a field and its weighted label enters.

Use $T_G=\operatorname{Tr}[(G_+G_-)^4]$ and $S=H_4$. At $M\ge1024$,
$$
                             x\le(1+1/316)T_G                         \tag{9}
$$
implies $x/S-1\le1/316$ by (8). Hence [the two-orientation argument (1)–(4)](orientation141.md) and [CR141 §2](critic141.md) give a unit-coefficient excess at most $1/44$ on their premises. At $64\le M<1024$ use $1/358$ instead of $1/316$. At the actual crossing and $M/m\to A_0>0$ finite, with the other inputs there, the first test eventually would give centered contraction at least as strong as $e^{-T/(100A_0)}$ after any prior wait. Separately $15T_G\ge(1-1/400000)(1+14x)$ suffices for CP140 (4) on its hypotheses. For direct projected excess bounds use (1) at each of [EC140](envelope140.md)'s shapes.

**Discrete theta option.** With the separate [CR141 (1)–(4)](critic141.md) argument, draw the magnetic bits $b$ and electric bits with their uniform prior before Wilson weighting on the same torus. Let $\pi_0=\Pr(b=0)$, let $\bar s$ be the mean of its Pfaffian sign and use the projected Gram pair conditional on $b=0$. Split the electric prior among the unmarked gaps as in §3 and use their sum for the sign. CR141 gives $\pi_0\ge1/8$. Its theta heat, including the vacuum, is exactly $\bar s/(\pi_0 p)$ since $\bar s/\pi_0$ is the theta sum divided by the magnetically untwisted projected partition. Thus
$$
 \frac{(1-\epsilon)^4\bar s}{\pi_0 s_1^4}
       \le 1+u_{\rm theta}\le \frac{\bar s}{\pi_0 s_1^4}.            \tag{10}
$$
This directly tests its threshold $1+d_{\rm theta}$ with no loss from a purity estimate. Obtaining the conditional tables costs at most eight mixed draws in expectation per accepted draw. All signed sectors enter through the scalar ratio. Treating a charged projector as a nonnegative kernel in (6) would be invalid.

**Controls.** Let a positive two-state transfer have Perron unit vector $(\sqrt{1-a},\sqrt a)$, and eigenvalue $\lambda$ on its complement, $0<a<1$. For $M=m$, $\lambda=1-m^{-2}$ and $a$ tending to zero arbitrarily fast, $p\to1/2$ and $S\to1/2$. The normalized centered direction returns $\lambda^m\to1$ after every prior wait. The exponentially accurate finite reduction still detects it. It would be lost if one retained only visits of appreciable stationary probability in a calculation that renormalized the retained subchain. If $\lambda=(1+10/m)^{-1}$ then $p\to1/(1+e^{-10})$, passing (7) eventually for vanishing error. Projecting away a charged doublet's antisymmetric direction removes its contribution exactly. One neutral level of energy $\le4\pi/(2M)$ already prevents (7), as $e^{-2\pi}>1/625$. At the [GA30](activation30.md) period $M/m\sim C_*\log S_{\rm phys}$ the zero-deleted massless gas has order $(S_{\rm phys}/\log S_{\rm phys})^3$ nonzero modes with thermal energy at most one. Its log heat violates the sublinear target while (2)'s rank budget on $V=(m S_{\rm phys})^3$, $h\le m^{1/5}$ still allows that many log units. These are spectral controls outside the Wilson specification.

**Decision.** Keep (6) as a two-sided test with quantitative truncation even on the rare directions. At the finite crossing bound the top singular weight in (7), or the signed difference in (9), using the actual two reflected probability tables. The product failure bound only controls the omitted terms. An unobserved two-state factor would still invalidate the conclusion if the claimed separator failed to separate it. Neither the required weight, an interacting total continuum match nor a vacuum on that theory follows here.

## 5. Targeted sources

Compared [the saved OpenAI reading](reading-openai.md), DF138, [PF138i §3](pins138i.md), [MR140](match140m.md), [CL140](collision140m.md), AS140, OC140, CP140 and [TC140](triple140.md). Searches of the default branch and open PRs on Wilson Perron localization, Gram letters, collision Grams and separating thermal records yielded no substitute. A returned [PR 8770](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/8770) concerns runner caches. The following selected OpenAI TeX arguments at revision d8a83e95f2784780115951f4e26343f0de305676 motivate the accounting. No arithmetic or spectral-price theorem is assumed.

* [Euclidean geometry, exact.tex 146–210][e] shares each long port name over replicas while retaining the individual keys and ordered operand streams. The first success index is included in each reported label. Its cost adds $\log k$ even though the strip code is common.
* [Arithmetic tensor geometry, main.tex 2408–2461][a] first regularizes each target's powered cosine at its own width before combining and separating a finite family. Section 3 keeps a single common success list for both matrices. The repeated coincidence cost survives taking roots.
* [Adelic comparison, main.tex 14373–14458][h] uses pairwise corrections for the metric comparison and bounded-ambiguity labels for fibers of linear digit boxes. Here there is no bounded ambiguity for a general weighted row. Exact rank-one factors and both end orders supply (6).
* [Simultaneous comparison, main.tex 996–1043][s] passes through all scales in a common law by a monotone first-order limit for integral tensors. No height bound or monotone loss parameter is available for reweighted Wilson rows. The simultaneous bound here is (5) on the same marked kernel before taking singular values.
* [Dedekind zeta application, main.tex 7340–7412][z] removes a known difference and obtains triangular carries from earlier digits while the new tensor remains independent. In (3) only the private coins have that independence given the field. The Wilson moment on the combined witness list supplies the missing estimate for the links.

For a recent comparison outside gauge theory, Angelos Pelecanos, Xinyu Tan, Ewin Tang and John Wright, [Theorem 8.2 and its proof, pp. 38–39](https://arxiv.org/pdf/2504.02785#page=38), combine a spectral cutoff with simultaneous moment estimates on the residual subnormalized quantum state. Their measurement model and sample complexity do not apply here. We keep subnormalization after the first successful strip and recover both Grams by fourth-order coincidences. [Exact rational controls](tensor141.py) test the orientation, normalization, failure products, projection and rare directions. They do not verify the analytic inputs.

[e]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/exact.tex#L146-L210
[a]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2408-L2461
[h]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14373-L14458
[s]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L996-L1043
[z]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7340-L7412
