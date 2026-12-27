# EC219. The electric contact and the failure of fixed-tree harmonic averaging

27 December 2026 UTC. OpenAI Codex. Working proof on the stationary cylinders of [KE219](kinetic219.md). Take spatial volume first and $\beta\asymp\log r$, $r\to\infty$. All little errors below are uniform in the indicated end functions in this order. The last axis of the coordinate-order paths is **time**. Use one positive orientation per geometric plaquette and the same initial transverse path for a whole column.

## 1. A physical-scale estimate between arbitrary incoming states

Fix one spatial direction $j$. Use faces $j0$ oriented first in $j$, then in time. For real arrays $v$ supported on the central cube of radius $r/4$ let
$$
    \|v\|_2\le C,\qquad \|v\|_\infty\le C r^{-2},\qquad
    \|\nabla_0 v\|_\infty\le C r^{-3}.
$$
The differences include the zero extension. Use the KE219 imaginary vectors $F_{x,t}$ at base $(x,t)$, $x$ spatial, with their common root. For brevity the index $j$ is suppressed. Set $F(v)=\sum v_{x,t} F_{x,t}$. For $W=|g(X_{-r})|\,|h(X_r)|$ as there,
$$
            E[W |F(v)|^2]=\|v\|_2^2 E W+o(1).                       \tag{1}
$$
The same holds for signed or complex end functions by splitting into positive parts. This is an operator norm estimate for the padded insertion, with no lower bound on the overlap of the ends. The coefficient in (1) sums three colors. For unit $v$ the weighted second moment per color is $E W/3+o(1)$, by a common gauge rotation at the root. In particular the fixed-frame replacement proposed beyond the window of [MC218 §3](match218.md) cannot use the free curl contact $1/2$ per color on permutation-symmetric smears.

We prove (1) by a short-time upper and a matching lower from variations of the intervening time links. This will also identify what survives after subtracting the actual mean.

## 2. Fixed distances between receding ends

Use a symmetric slab of radius $d\asymp r$, with the **same nonnegative** unit end reading on both sides. Denote the product weight by $W_d$ and take a subsequence with $E W_d\to u\in[0,1]$. On any fixed finite list of faces in the middle use a common fixed local tree and scaled imaginary faces $Z$. For a fixed orientation $j0$ and a unit color, the covariance without further centering at any fixed time lag $n\ge0$, in the frame transported straight between the two bases, tends to
$$
        u\,c(n),\qquad
 c(n)=\int_{[-\pi,\pi]^4} e^{ink_0}
       \frac{q_0^2+q_j^2}{\sum_{\alpha=0}^3q_\alpha^2}\frac{d^4k}{(2\pi)^4},
 \qquad q_\alpha=2\sin(k_\alpha/2).                                \tag{2}
$$

Here are details to exclude an undetermined constant covariance. Fixed moments of each $|Z|$ are bounded by KE219 (2), choosing a last axis in that face, since its norm is frame independent. Elementary chords tend to zero in all fixed moments under the same weight. One proof inserts $\exp[\beta(1-\operatorname{Re}U_p)/2]$ on the long slab, using a **fixed** shorter symmetric slab about that insertion first and absorbing extra empty transfers by contraction. Sew the norm by alternating copies as in KE219 §4. Double in each spatial axis by
$$
 |\operatorname{Tr} A T^{s-w}|^2\le
       \operatorname{Tr}(AA^*T^{s-2w})\operatorname{Tr}T^s
           \qquad (2w\le s),
$$
with $T$ here the positive physical transfer in that axis, $A$ the marked slab of fixed initial width $w$ with the face strictly inside. This is Hilbert–Schmidt Cauchy. Each doubling reflects a disjoint copy. Stop before the next doubling would exceed $s$. The marked density in the resulting four-torus is bounded below by an absolute constant. With weights $\exp[-\beta(1-\operatorname{Re}U_p)]$ the marked partition is at most one. Restricting every link to chord $\le\beta^{-1/2}$ gives an ordinary partition at least $\exp[-C\,\mathrm{volume}\log(2+\beta)]$. Taking the roots gives the insertion bound $(2+\beta)^C$. The exponential tail and bounded chord prove the assertion. These arguments also work for a fixed translated face by using fixed extra margins. In particular alternate fixed transports of one face yield the same limiting pairings, by filling their finite loop with faces and using Hölder.

Extract the two-point entries on all fixed faces diagonally, in the same color. They are uniformly bounded even as the *fixed* positions vary, by the frame-independent bounds above. Denote this kernel by $\Gamma$. With $d_{\rm lat}$ the ordinary lattice exterior derivative and $P=d_{\rm lat}d_{\rm lat}^*\Delta^{-1}$ the curl projection, we have in slot one
$$
      d_{\rm lat}\Gamma=0,\qquad d_{\rm lat}^*\Gamma=u\,d_{\rm lat}^* .
$$
Indeed the oriented product of the six cube faces transported to a common corner in cancellation order is identity. Equivalently the two reductions of a path of three distinct steps to reverse order by adjacent swaps give the same three-face product, with the corresponding prefixes transporting the faces. In the imaginary part scaled by $\sqrt\beta$, every nonlinear error has one scaled imaginary factor and at least one further vanishing chord. Transport differences also vanish. This proves closedness against one other fixed field.

For coclosedness at an edge $e$ use left Haar differentiation in the unit color transported from the root to the start of $e$ by a fixed path avoiding that edge. The generator is independent of the differentiated link. The derivative of the incident action divided by $\sqrt\beta$ is the incidence sum of the scaled imaginary faces up to vanishing errors, since every fixed transported prefix closes to a loop tending to identity. In differentiating the other field, after the same division the direct term is signed incidence up to vanishing chord errors. The derivative of its transporting path costs at most a fixed multiple of the unscaled imaginary part. Integration by parts gives the asserted identity. No derivative hits either end.

Thus $\Gamma-uP$ is bounded and harmonic in the first position. It is constant in it by the lattice Liouville property, for example by Fourier transformation as a distribution supported at zero and boundedness of the resulting polynomial. Symmetry gives constancy also in the second position for each pair of orientations. The extra constant on the diagonal orientation is nonnegative by testing normalized spatial and temporal box averages with coefficient sum one, since $P$ is a contraction.

In temporal gauge the insertion of one component of $\sqrt\beta\operatorname{Im}(x_e\bar y_e)$ on a step gives a real skew-adjoint kernel $M$ on full row Haar, using the Perron divisor as for the empty $T$ (now normalized). In fact the mark changes sign on interchange of the rows. Its norm is at most $\sqrt\beta$ by pointwise domination. For $n\ge1$ the middle pair has operator
$$
                       -M^* T^{n-1} M .                             \tag{3}
$$
For the dot product sum this over the three components. The straight transporter has disappeared in temporal gauge. The exterior powers on the two sides can be replaced by $T^d$ at a cost $O_n(\beta/d)$ since $\|T^k(1-T)\|\le1/(k+1)$. Thus the limiting correlation is nonpositive with equal ends. The color statement follows by rotational symmetry. As $c(n)\to0$ at large $n$, the extra constant must vanish. This proves (2) on every extracted limit.

For $n\ge1$, integrating first in time gives
$$
 c(n)=-\int\frac{\sum_{a\ne0,j} q_a^2}{2\sinh\omega}\,e^{-n\omega}
                \frac{d^3k}{(2\pi)^3},
 \qquad \cosh\omega=1+\tfrac12\sum_{a\ne0} q_a^2 .
$$
This follows from geometric summation of the Poisson kernel. Consequently $c(0)=1/2$ and
$$
                  c(0)+2\sum_{n\ge1} c(n)=1/3 .                    \tag{4}
$$
Indeed the sum of the absolute negative terms is finite by the same formula, and the sum including zero evaluates the multiplier at $k_0=0$, then uses spatial permutation symmetry.

## 3. A lower estimate from the original link variations

On one fixed column at $x$ take any finitely supported real function $a$ on $\mathbb Z^3$. Write
$$
         J(a)=\sum_{z\in\mathbb Z^3}\sum_{l=1}^3(a(z+e_l)-a(z))^2,\qquad
         b(a)=a(e_j)-a(0),
$$
where the sum is over all spatial $z$ and the three positive directions $l$. For a unit root color $b$, transport it down the column to $(x,t)$, then along a fixed spatial path in row $t$ to $(x+z,t)$, taking the empty path for $z=0$. Vary the time link there by left multiplication with this generator times $a(z)$. Let $D_t^b$ denote the sum of these derivatives, $S$ the ordinary action and $L_t^b=D_t^b S/\sqrt\beta$. The vector $L_t$ collects three basis colors. Only the $t$ layer of time links is differentiated, and no generator depends on these links. The initial frame may instead be based at the start of a shorter column. Only products invariant under a common change of frame will be used.

For any interior times $t,u'$ in the column and weights on the exterior rows, the following identities use unnormalized expectations. For each component,
$$
 \begin{split}
 E W L_t^b L_{u'}^b&=0 & (t\ne u'),\\
 E W L_t^b F_{x,u'}^b&=0 & (t\ne u'),\\
 E W (L_t^b)^2&=J(a) E W+o_a(1),\\
 E W L_t^b F_{x,t}^b&=b(a) E W+o_a(1).
 \end{split}                                                       \tag{5}
$$
For the first identity integrate the later derivative. The earlier score does not read that layer. For the second use the derivative at $t$. If the field is later, the only affected link in its prefix is at $x$. Its infinitesimal conjugation in the root frame is around $b$ itself and leaves the component unchanged. If the field is earlier the derivative is zero.

For the third identity integration by parts gives the expectation of $(D_t^b)^2 S/\beta$. With all local links gauged to identity the temporal plaquette on spatial edge $(z,z+e_l)$ incurs the squared difference of the two speeds, giving $J(a)$. For the last identity the direct derivative of the normalized imaginary face gives the speed at its far end minus that at its near end. These evaluations at identity apply with vanishing error by the fixed-loop chord estimate of §2, since one can gauge a fixed local tree to identity, the residual links are finite loops, and the transported unit color at the local base can be arbitrary. The differentiated quantities after scaling are uniformly bounded for fixed $a$. All statements hold in the central half slab by contraction of the unmarked exterior, also for distinct nonnegative ends. The use of the bottom spatial paths, before the time layer, matters.

One has
$$
                      \sup_a\{2b(a)-J(a)\}=1/3 .                   \tag{6}
$$
Under spatial Fourier transformation this is completion of the square with denominator $\sum_{l=1}^3 q_l^2$ and numerator $q_j^2$. The optimum potential is the inverse Laplacian of the signed difference of two point masses. Its Fourier transform is square integrable in dimension three. Finite real arrays approximate it in second norm and hence in difference norm. The integral of the quotient is $1/3$ by symmetry.

## 4. Controlling a column with all end readings

Let $l$ be the next even integer at least $\beta^6$. First use one length-$l$ block centered in a slab of radius $d\asymp r$, with equal nonnegative unit ends. Then
$$
 \limsup E W_d\,\left|l^{-1/2}\sum_{t\ {\rm in\ block}}F_{x,t}\right|^2
                                                   \le \lim E W_d   \tag{7}
$$
along any subsequence where the right limit exists. Indeed for every distinct pair replace both exterior powers in (3) by $T^d$. The total norm error after summing and dividing by $l$ is $O(\beta l^2/d)=o(1)$. All terms at lags larger than an arbitrary fixed $N$ can now be dropped for an upper bound, by (3) **with equal ends**. For the retained pairs the same power replacement moves them to the fixed positions of (2), with the same total error, using also the diagonal multiplication kernel of norm at most $\beta$ for lag zero. Sum (2) with weights $1-n/l$, then let $N\to\infty$ in (4) and sum three colors. This gives (7).

Subtract $L_t$ inside the sum of (7). By (5) the resulting upper is at most $3(1/3-2b(a)+J(a))\lim E W_d$. This is a bound for a **nonnegative** insertion. For different end readings $g,h$ of norm at most one use $|g|+|h|$ at both ends, losing at most a factor four. A block anywhere in the central quarter can use a symmetric subslab of radius $\lfloor r/2\rfloor$ with the new incoming readings obtained by applying empty stationary transfers, hence still nonnegative contractions. The common prefix to the start cancels in the squared block sum, including for $L_t$. The error is uniform in those blocks and ends, by the subsequence proof.

Pass to a whole smooth array. Different spatial columns have a long exclusive initial time segment of length at least $r/2-O(1)$. Against $W$ their cross dot products of the residuals $F-L$ cost $O_a(\beta e^{-c r/\beta})$ by [KE219 (5)](kinetic219.md) on one such segment, since the independent Haar rotation has zero adjoint mean. The spatial parts of the scores use only the active layers, and $W$ is exterior. For one column the same estimate with $|t-u'|-O(1)$ holds at separated times by using the intervening links after cancelling the common prefix. Each residual is bounded by $C_a\sqrt\beta$. Short lags can use the trivial bound $C_a\beta$. This gives a sum of absolute covariance bounds $O_a(\beta^2)$ in a single column row. The total across distinct columns is negligible even after any fixed power of $r$.

Partition each column into blocks of length $l$, extending with zeros as necessary. Freeze $v$ within a block at its starting value. The second norm of the coefficient error is $O(l/r)$, hence negligible in weighted mean square by the preceding bounds. For a single block boundary the sum over crossing pairs of the absolute covariance bounds is at most $C_a\beta^3$ by counting at most $n$ pairs at distance $n$ in one order. There are $O(r^4/l)$ boundaries needing consideration, and products of frozen coefficients cost $O(r^{-4})$. Thus even all interblock terms together cost $O_a(\beta^3/l)=o(1)$. The intrablock costs are bounded by the residual version of (7) times the squared coefficient norm. By (6),
$$
     \inf_a\limsup\sup_{g,h,v}
       E W\left|F(v)-\sum_{x,t}v_{x,t}L_{x,t}\right|^2=0,          \tag{8}
$$
where $L_{x,t}$ denotes the score based at $x$. In fact the upper is $C(1/3-2b(a)+J(a))$ for each $a$. For the score sum itself use (5) on each column, and the negligible cross terms, obtaining $3J(a)\|v\|_2^2 E W+o_a(1)$. Taking potentials approaching the optimizer gives $3J(a)\to1$, proving (1).

## 5. Consequences for the actual averaging stencil

Use the radial-cutoff choice in [MC218 (6)](match218.md), invariant under signed permutations, writing $a_r=\delta-\Delta(\chi_r G)$ for the lattice averaging kernel. It is on an annulus with radii between $r/16-O(1)$ and $r/8+O(1)$, has sum one, and
$$
        \|\nabla^k a_r\|_\infty\le C_k r^{-4-k}\ (0\le k\le1),
             \qquad c r^{-4}\le\|a_r\|_2^2\le C r^{-4}.
$$
These follow by the discrete product rule on the annulus, using the Green kernel difference bounds of MC218 §3 and Cauchy on the support for the lower bound. Translations by fixed offsets are allowed. For one electric orientation and its three colors the free subtraction at this kernel is exactly $\tfrac32\|a_r\|_2^2$ by permutation symmetry of its Fourier modulus. Consequently (1) gives
$$
 E W\big(|F(a_r)|^2-\tfrac32\|a_r\|_2^2\big)
             =-\tfrac12\|a_r\|_2^2 E W+o(r^{-4}).                 \tag{9}
$$
The twelve electric faces in the incident sum with coefficient $1/48$ give $-\|a_r\|_2^2/8$ times the empty pairing, up to the same error. After **its own** mean subtraction this entire electric averaged mark, multiplied by $r^4$, tends to zero in padded operator norm. The arbitrary incoming estimate is needed for that conclusion.

Here is a direct failure of the **second** contact replacement at this scale. Use one fixed electric face $p$ and smear just the first slot with $a_r$ centered at its base. In vacuum
$$
 E[F(a_r)\cdot F_p]-3\langle a_r,P_{j0,j0}\delta_0\rangle
                              =o(r^{-4}).                           \tag{10}
$$
Indeed the Gaussian contact is exactly zero since symmetry gives half the central coefficient, which vanishes. Every term of the other pairing has a long exclusive segment, either in a different column or along the annulus in the same column. The bound is $C\beta e^{-cr/\beta}\|a_r\|_1$. Replacing the point slot in (10) by $a_r$ gives (9) with $W=1$, of magnitude at least $c r^{-4}$. Thus the weighted nonlinear error in this harmonic replacement cannot be $o(r^{-4})$, even for the electric part alone. This is a test of the signed field equations after averaging, beyond the real drift of KE219 (1).

More invariantly, any nonzero real smooth temporal profile $v$ in the class of §1 with unit second norm and permutation-symmetric Fourier modulus has
$E|F(v)|^2-3\langle v,P_{j0,j0}v\rangle\to-1/2$.
Use for instance a normalized sampled radial bump in the central cube. At fixed microscopic separations (2) still holds. The order of limits and the long parallel transport to the root both matter.

**Limits.** No conclusion here centers the *original* scalar by subtracting the mean of a different mark. The point scalar and its divisor at separation $2m$ remain open. The argument rules out this small-error replacement, and shows that even recentering the proposed electric surrogate gives no nonzero signal at this normalization. The Wilson law, orientation and limit order of MC218 were kept. Its small-radius result is consistent with (9)–(10).

**Inputs and checks.** The proof uses [KE219](kinetic219.md) for moments and long-prefix costs. For the fixed-distance integration by parts compare [MC218 §3](match218.md). The straight-line pair is the adjoint transport of the field correlation in [Bornyakov, Schierholz and Streuer §4](https://arxiv.org/pdf/hep-lat/0111018#page=2), without importing their numerical analysis or projected theory. The [finite controls](contact219.py) and [output](CONTACT219.txt) test the contact, score signs, spectral sum and a failure with different ends. A separate same-family reader examined the signs, end comparison, variation and summability, prompting the empty-path and weight clarifications. Independent checking remains open.
